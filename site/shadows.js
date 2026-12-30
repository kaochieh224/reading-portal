// 活動件單獨畫光源深度。塔內投影由場景登記，與展示物的種類無關。
import * as THREE from 'three/webgpu';
import { Fn, If, uniform, texture, float, vec2, vec3, vec4, max, min, abs, smoothstep, mix, cos, sin } from 'three/tsl';

const light = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 241);
const matrix = uniform(new THREE.Matrix4()), params = uniform(new THREE.Vector4());
const shadow = new THREE.RenderTarget(4, 4, { depthTexture: new THREE.DepthTexture(4, 4, THREE.FloatType), format: THREE.RedFormat });
const map = texture(shadow.depthTexture);
const samples = Array.from({ length: 12 }, (_, i) => {
  const t = i * 2.39996323, r = Math.sqrt((i + .5) / 12);
  return vec2(Math.cos(t) * r, Math.sin(t) * r);
});

// 以遮擋物和收影面的間距決定半影寬度。旋轉取樣盤由 TAA 積分。
export const occlusion = Fn(([P, jitter, quality]) => {
  const h = matrix.mul(vec4(P, 1)).xyz.toVar(), uv = h.xy.toVar();
  const edge = max(abs(uv.x.sub(.5)), abs(uv.y.sub(.5))).toVar(), amount = float(0).toVar();
  If(edge.lessThan(.5).and(h.z.greaterThan(0)).and(h.z.lessThan(1)), () => {
    const spin = jitter.mul(6.283185), v = vec2(cos(spin), sin(spin)).toVar();
    const tap = (i, radius) => {
      const a = samples[i], d = v.mul(a.x).add(vec2(v.y.negate(), v.x).mul(a.y));
      return h.z.sub(map.sample(uv.add(d.mul(radius))).r).mul(240).toVar();
    };
    const bias = params.x, px = params.y, ds = float(0).toVar(), n = float(.001).toVar();
    for (const i of [0, 3, 6, 9]) {
      const gap = tap(i, px.mul(1.8));
      const k = smoothstep(bias, bias.mul(2), gap).toVar();
      ds.addAssign(max(gap, 0).mul(k)); n.addAssign(k);
    }
    const span = ds.div(n).toVar(), penumbra = min(span.mul(params.z), px.mul(11)).add(px.mul(.84)).toVar();
    const occ = float(0).toVar();
    const filter = i => {
      const d = tap(i, penumbra);
      occ.addAssign(smoothstep(bias, bias.mul(2.2), d));
    };
    for (const i of [0, 2, 5, 7, 10]) filter(i);
    If(quality.greaterThan(1), () => {
      for (const i of [1, 3, 4, 6, 8, 9, 11]) filter(i);
      occ.divAssign(12);
    }).Else(() => { occ.divAssign(5); });
    amount.assign(occ.mul(smoothstep(.5, .46, edge)).mul(mix(.55, .26, smoothstep(.3, 13, span))).mul(params.w));
  });
  return amount;
});

// 省電模式同樣保留動態投影，改成單次抖動的深度比較。
export const contact = Fn(([P, jitter]) => {
  const h = matrix.mul(vec4(P, 1)).xyz.toVar();
  const delta = h.z.sub(map.sample(h.xy.add(vec2(jitter, jitter.oneMinus()).sub(.5).mul(params.y))).r).mul(240);
  const inside = smoothstep(.5, .456, max(abs(h.x.sub(.5)), abs(h.y.sub(.5))));
  return smoothstep(params.x, params.x.mul(3), delta).mul(inside).mul(params.w).mul(.34);
});

function material() {
  return new THREE.MeshBasicNodeMaterial({ colorWrite: false, side: THREE.BackSide, fog: false, toneMapped: false });
}
export function makeShadows(renderer, gate, fins, passage = []) {
  const depth = material(), outer = new THREE.Scene(), tower = new THREE.Scene(), corridor = new THREE.Scene();
  const focus = new THREE.Vector3(), casters = new Set();
  const copy = (scene, src, geo = src.geometry, mat = depth) => {
    const m = src.isInstancedMesh ? new THREE.InstancedMesh(geo, mat, src.count) : new THREE.Mesh(geo, mat);
    if (src.isInstancedMesh) m.instanceMatrix = src.instanceMatrix;
    m.frustumCulled = false; scene.add(m); return m;
  };
  const blade = copy(outer, fins[0]), shoe = copy(outer, fins[1]);
  for (const o of passage) copy(corridor, o);

  // 一次登記一個網格或整組剛體。只複用幾何及實例資料，不動原場景的父子關係與材質。
  function addCaster(root, { geometry, positionNode, update } = {}) {
    const mat = positionNode ? material() : depth, pairs = [];
    if (positionNode) mat.positionNode = positionNode;
    root.traverse(src => {
      if (!src.isMesh) return;
      const m = copy(tower, src, geometry || src.geometry, mat);
      m.matrixAutoUpdate = false;
      pairs.push([src, m]);
    });
    const sync = () => {
      update?.();
      root.updateWorldMatrix(true, true);
      for (const [src, m] of pairs) {
        let parent = src;
        while (parent && parent.visible) parent = parent.parent;
        m.visible = !parent;
        if (!m.visible) continue;
        m.matrix.copy(src.matrixWorld); m.matrixWorldNeedsUpdate = true;
        if (src.isInstancedMesh) { m.instanceMatrix = src.instanceMatrix; m.count = src.count; }
      }
    };
    casters.add(sync);
    return () => {
      if (!casters.delete(sync)) return;
      for (const [, m] of pairs) { m.removeFromParent(); m.dispose?.(); }
      if (positionNode) mat.dispose();
    };
  }
  const gpu = renderer.coordinateSystem === THREE.WebGPUCoordinateSystem;
  const toUV = new THREE.Matrix4().set(.5, 0, 0, .5, 0, -.5, 0, .5, 0, 0, gpu ? 1 : .5, gpu ? 0 : .5, 0, 0, 0, 1);
  light.coordinateSystem = renderer.coordinateSystem;
  function project(zone, quality, camera) {
    if (!zone) return;
    let scene, width;
    if (zone === 2) {
      scene = corridor; width = 100; focus.set(0, 3, -37); light.position.set(-.55, .8, .28);
    } else if (camera.position.z > -14) {
      scene = outer; width = 119; focus.set(0, 23, -4); light.position.set(-.58, .66, .59);
      blade.position.y = shoe.position.y = gate.position.y; shoe.visible = quality > 0;
    } else {
      scene = tower; width = 139; focus.set(0, 33, -74); light.position.set(-.212, .965, -.154);
      for (const sync of casters) sync();
    }
    light.position.setLength(120).add(focus); light.lookAt(focus);
    light.left = light.bottom = -width * .5; light.right = light.top = width * .5;
    light.updateProjectionMatrix(); light.updateMatrixWorld();
    const pixels = quality > 1 ? 2048 : quality ? 1024 : 512;
    shadow.setSize(pixels, pixels);
    matrix.value.copy(toUV).multiply(light.projectionMatrix).multiply(light.matrixWorldInverse);
    params.value.set(width / pixels * .56, 1 / pixels, .073 / width, scene === outer ? 1 : .83);
    if (scene === tower && !casters.size) params.value.w = 0;
    renderer.setRenderTarget(shadow); renderer.render(scene, light);
  }
  return { project, addCaster };
}
