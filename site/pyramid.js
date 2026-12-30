// 金字塔的局部光照與活動扶壁。其他世界沿用各自的材質、光源和後製。
import * as THREE from 'three/webgpu';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { Fn, If, uniform, texture, attribute, uv, normalWorld, positionWorld, vec2, vec3, float, mix, smoothstep, clamp, abs, max, dot, normalize, floor, atan, acos } from 'three/tsl';
import { schedule, stroke, fallout, travelLimit } from './buttress.js';
import { makeShadows } from './shadows.js';
export { occlusion, contact } from './shadows.js';
export const level = uniform(0), zone = uniform(0);
let irradiance, reflection, maximum;
export async function probes(img, quality) {
  maximum = quality;
  [irradiance, reflection] = await Promise.all([
    img('irradiance.jpg', { anisotropy: 1, generateMipmaps: false, minFilter: THREE.LinearFilter }),
    img('reflection.jpg', { anisotropy: 1, wrapS: THREE.RepeatWrapping })
  ]);
}

// XZ 雙線性取樣，樓層之間線性內插。探針存的是上下半球的線性光量，編碼見 probes6.py。
export const indirect = Fn(([P, N]) => {
  const p = P.add(N.mul(.43)).sub(vec3(-60, .4, -138)).div(vec3(120, 69.6, 164)).clamp(0, 1).mul(vec3(31, 15, 39)).toVar();
  const z = floor(p.y).min(14).toVar(), u = vec2(p.x, p.z.add(z.mul(40))).add(.5).div(vec2(32, 1280)).toVar();
  const read = v => {
    const a = texture(irradiance, v).level(0).rgb.toVar();
    return a.mul(a).mul(.30);
  };
  const hemi = q => mix(read(q), read(q.add(vec2(0, 1 / 32))), p.y.sub(z));
  const upper = hemi(u.add(vec2(0, .5))).toVar();
  if (!maximum) return upper;
  const E = upper.toVar();
  If(level.greaterThan(0), () => { E.assign(mix(hemi(u), upper, N.y.mul(.42).add(.5))); });
  return E;
});

export const puddle = Fn(([P, R, rough, sky, dusk]) => {
  const c = sky.toVar();
  If(rough.lessThan(.76), () => {
    const hit = P.add(R.mul(abs(P.z).div(max(abs(R.z), .12)).clamp(4, 65)));
    const d = normalize(hit.sub(vec3(0, 4, 13)));
    const q = vec2(atan(d.x, d.z.negate()).div(2 * Math.PI).add(.5),
      acos(clamp(d.y, -1, 1)).div(Math.PI).clamp(.03, .97).add(1).mul(.25));
    const a = texture(reflection, q).level(rough.mul(5.4).add(.4)).rgb.toVar();
    c.assign(mix(c, a.mul(a).mul(1.5), smoothstep(0, -.5, R.z).mul(smoothstep(-6, 8, P.z)).mul(.92).mul(dusk).mul(smoothstep(.76, .58, rough))));
  });
  return c;
});
export const localSpec = Fn(([P, R, rough, fallback, dusk]) => {
  if (!maximum) return fallback;
  const c = fallback.toVar();
  If(level.greaterThan(0).and(rough.lessThan(.8)), () => {
    const lv = rough.mul(5.4).add(.15).toVar();
    const read = (dir, row) => {
      const d = normalize(dir).toVar(), v = acos(clamp(d.y, -1, 1)).div(Math.PI);
      const pad = rough.mul(.065).add(.004);
      const uv = vec2(atan(d.x, d.z.negate()).div(2 * Math.PI).add(.5), clamp(v, pad, pad.oneMinus()).add(row).mul(.25));
      const a = texture(reflection, uv).level(lv).rgb.toVar();
      return a.mul(a).mul(1.5);
    };
    const inside = smoothstep(-7, -24, P.z).toVar();
    const towards = max(float(.001), abs(R.y)), plane = max(.1, P.y);
    const floorHit = plane.div(towards), wallHit = abs(P.z.add(1)).div(max(.01, abs(R.z)));
    // 水面依反射線與立面交點校正近景位移。高處和側牆只保留近似視差。
    const travel = mix(wallHit, floorHit, smoothstep(-.08, -.4, R.y)).clamp(5, 70);
    const hit = P.add(R.mul(travel)).toVar();
    const facade = i => {
      const eye = vec3(i * 22, 4, i === 0 ? 13 : 14);
      return read(mix(R, normalize(hit.sub(eye)), smoothstep(.3, -.6, R.z).mul(.8)), i + 1);
    };
    const side = smoothstep(.0, 22, abs(P.x));
    const front = facade(0).toVar();
    If(level.greaterThan(1), () => {
      If(P.x.greaterThan(0), () => { front.assign(mix(front, facade(1), side)); })
        .Else(() => { front.assign(mix(front, facade(-1), side)); });
    });
    const local = mix(front, read(R, 3), inside);
    const sky = smoothstep(.32, .8, R.y).mul(inside.oneMinus());
    c.assign(mix(c, local, dusk.mul(.83).mul(sky.mul(.74).oneMinus()).mul(smoothstep(.8, .48, rough))));
  });
  return c;
});

// 低畫質遠景保留烘焙光和倒角法線。近景才解析細紋、粗糙度及多視點反射。
function distant(X, mn, maps, scales) {
  const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false });
  m.colorNode = X.fog(Fn(() => {
    const P = positionWorld, N = normalize(normalWorld).toVar(), dusk = X.U.day.oneMinus();
    const albedo = maps.D ? attribute('tint', 'vec4').rgb : vec3(...colour(mn));
    const facing = max(dot(N, vec3(-.55, .63, .56)), 0);
    const gain = facing.mul(.38).add(.81);
    if (!maps.D) {
      if (mn === 'lens') return vec3(5.48, 3.58, 2.01).mul(X.U.lines);
      const E = indirect(P, N).add(vec3(.057, .048, .088)).mul(dusk).add(vec3(.42).mul(X.U.day));
      return albedo.mul(E).mul(facing.mul(.89).add(.69));
    }
    const read = name => {
      const s = texture(maps[name], uv()).rgb.toVar(); return s.mul(s).mul(scales[name]);
    };
    const E = read('D').mul(dusk).mul(1.7).add(read('Y').mul(X.U.day));
    const A = read('A').r.mul(X.U.lines).mul(.30);
    const tooth = texture(X.TEX.st, vec2(P.x.add(P.z), P.y).mul(.086)).r;
    return albedo.mul(E.add(vec3(1, .70, .43).mul(A))).mul(gain).mul(tooth.mul(.3).add(.85));
  })());
  return m;
}

const colour = mn => mn === 'conc' || mn === 'precast' ? [.317, .297, .277] : mn === 'sand' ? [.445, .32, .24]
  : mn === 'steel' ? [.174, .155, .13] : [.084, .074, .067];
const moving = [], partsLOD = [];
let shell, buildShell;
function farShell(model, scales, group, X) {
  const pieces = [];
  for (const { im, mn, parts } of partsLOD) {
    if (parts || mn === 'lamp') continue;
    const geo = im.geometry, piece = new THREE.BufferGeometry(), tint = colour(mn);
    piece.setIndex(geo.index);
    for (const key of ['position', 'normal', 'uv']) piece.setAttribute(key, geo.getAttribute(key));
    const attr = new THREE.Uint8BufferAttribute(new Uint8Array(geo.attributes.position.count * 4), 4, true);
    for (let i = 0; i < attr.count; i++) attr.setXYZ(i, ...tint);
    piece.setAttribute('tint', attr); pieces.push(piece);
  }
  const geo = mergeGeometries(pieces), normal = geo.getAttribute('normal');
  // mergeGeometries 會拆掉原本 4 bytes 的交錯格式。WebGPU 的每筆頂點資料必須對齊 4 bytes。
  const packed = new THREE.InterleavedBuffer(new Int8Array(normal.count * 4), 4);
  const n = new THREE.InterleavedBufferAttribute(packed, 3, 0, true);
  for (let i = 0; i < normal.count; i++) n.setXYZ(i, normal.getX(i), normal.getY(i), normal.getZ(i));
  geo.setAttribute('normal', n);
  const batch = new THREE.Mesh(geo, distant(X, 'shell', model, scales));
  batch.name = 'gate:far'; batch.visible = false; group.add(batch); return batch;
}
export function placeGate(X, model, scales, group) {
  const options = { warm: 1, gate: true, gA: .30, gain: 3.2, rim: 1.3, eg: 1.7 };
  const materials = new Map(), far = new Map();
  model.g.traverse(o => {
    if (!o.isMesh) return;
    const name = o.material.name, kit = o.isInstancedMesh, parts = kit ? o.parent.name : '';
    const suffix = parts === 'service' ? '-door' : parts === 'utility' && name === 'lens' ? '-soffit' : '';
    const key = name + (kit ? '-kit' : '') + suffix, mobile = name === 'blade' || name === 'runner';
    const mn = name === 'blade' ? 'conc' : name === 'runner' ? 'steel' : name;
    if (!materials.has(key)) {
      const lm = kit ? {} : { A: model.A, D: model.D, Y: model.Y, k: scales };
      materials.set(key, mn === 'lamp' ? X.lineMat(options) : X.stoneMat({ ...options, ...lm, mn, mobile, service: parts === 'service', utility: parts === 'utility' }));
    }
    if (kit && !far.has(key)) far.set(key, distant(X, mn, {}, scales));
    const geo = o.geometry, mat = materials.get(key);
    const im = kit ? o.clone() : new THREE.InstancedMesh(geo, mat, 1);
    im.material = mat; im.name = 'gate:' + key;
    const rot = new Float32Array(im.count * 2);
    for (let i = 0; i < im.count; i++) rot[i * 2] = 1;
    geo.setAttribute('iR', new THREE.InstancedBufferAttribute(rot, 2));
    im.computeBoundingSphere(); group.add(im);
    if (mobile) {
      moving[name === 'blade' ? 0 : 1] = im;
      im.boundingSphere.radius += travelLimit;
    }
    // 距離超過 44 單位時，低畫質省略小於一像素的壓條與金屬件，保留燈柱和扶壁本體。
    const trim = kit && (parts === 'tread' || parts === 'lightwell' && name !== 'lens' || parts === 'backfix' ||
      parts === 'utility' && name !== 'lens' ||
      parts === 'saddle' && name === 'iron' || parts === 'clamp' && name === 'steel' ||
      parts === 'bulkhead' && (name === 'metal' || name === 'steel') ||
      parts === 'marker' && (name === 'metal' || name === 'steel' || name === 'conc') ||
      parts === 'service' && name === 'steel');
    im.computeBoundingBox();
    partsLOD.push({ im, mn, mat, remote: far.get(key), trim, parts, bounds: im.boundingBox.clone().expandByScalar(mobile ? travelLimit : .01) });
  });
  buildShell = () => farShell(model, scales, group, X);
}

function sliders(group, still, reduced) {
  const [blade, runner] = moving, attr = blade.instanceMatrix, data = attr.array;
  attr.setUsage(THREE.DynamicDrawUsage);
  runner.instanceMatrix = attr;
  const rods = schedule(Array.from({ length: blade.count }, (_, i) => data.slice(i * 16 + 12, i * 16 + 15)));
  // 細砂從鋼箍的邊緣震落。共用一批小顆粒，只改矩陣，不重建網格。
  const sand = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false });
  sand.colorNode = vec3(.34, .212, .10);
  const grains = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(1), sand, rods.length * 24);
  grains.name = 'gate:grains'; grains.frustumCulled = false; group.add(grains);
  const mm = new THREE.Matrix4(), random = n => { const k = Math.sin(n * 78.233 + 11.9) * 43758.5453; return k - Math.floor(k); };
  const seeds = Array.from({ length: rods.length * 24 }, (_, i) => [random(i), random(i + 901), random(i + 1853), random(i + 3647)]);
  let time = 0, speed = 1;
  return (t, dt, reading, quality) => {
    if (reduced) { grains.visible = false; return; }
    const step = Math.min(.06, dt);
    speed += ((reading ? 0 : 1) - speed) * (1 - Math.exp(-step * 4.5));
    time = still ? t : time + step * (speed < .003 ? 0 : speed);
    if (!group.visible) return;
    let n = 0;
    for (const a of rods) {
      const base = a.i * 16, k = stroke(a, time);
      data[base + 13] = a.y + k * a.dy;
      data[base + 14] = a.z + k * a.dz;
      const age = fallout(a, time);
      if (age > 2.12) continue;
      for (let i = 0; i < (quality * 12 || 6); i++) {
        const [r, s, u, w] = seeds[a.i * 24 + i], d = age - .24 * r;
        if (d <= 0 || d >= 1.87) continue;
        // 以脫離鋼箍那一刻的位置為起點，落下後不再跟著滑座回彈。
        const release = stroke(a, time - d);
        const y = a.y + release * a.dy, z = a.z + release * a.dz;
        const high = i % 3 === 0, x = a.x + data[base] * (s - .5) + d * (.11 + .39 * u);
        const h = y + (high ? 6.47 : 2.95) * data[base + 5] - .8175 * d * d; // 網頁 1 單位約為 6 公尺
        const depth = z - (high ? 1.48 : .37) * data[base + 10] + d * .23 * r;
        const g = (.0015 + w * .0032) * Math.min(1, (1.87 - d) * 4);
        if (h > .05) grains.setMatrixAt(n++, mm.makeScale(g, g * (1 + d * 2), g).setPosition(x, h, depth));
      }
    }
    attr.needsUpdate = true;
    grains.visible = n > 0; grains.count = n;
    if (n) grains.instanceMatrix.needsUpdate = true;
  };
}

export function setup(renderer, { gate, passage, still, reduced, exhibits }) {
  const slide = sliders(gate, still, reduced);
  const shadows = makeShadows(renderer, gate, moving, passage?.casters);
  exhibits?.attach(shadows.addCaster);
  const view = new THREE.Frustum(), vp = new THREE.Matrix4(), box = new THREE.Box3();
  function project(zone, quality, camera) {
    if (zone === 1) {
      view.setFromProjectionMatrix(vp.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse), renderer.coordinateSystem);
    }
    if (zone === 1 && gate.visible) {
      const z = camera.position.z;
      const far = !quality && z > 44;
      if (far && !shell) shell = buildShell();
      if (shell) shell.visible = far;
      for (const { im, mat, mn, remote, trim, parts, bounds } of partsLOD) {
        if (shell?.visible && !parts && mn !== 'lamp') { im.visible = false; continue; }
        im.material = far && remote ? remote : mat;
        if (far && (parts === 'clamp' || parts === 'saddle' || parts === 'service')) { im.visible = false; continue; }
        im.visible = quality > 1 || (!(trim && z > (quality ? 84 : 44)) &&
          view.intersectsBox(box.copy(bounds).translate(gate.position)));
      }
    }
    // 先投影，主視野以外的物件也可能在畫面內投下影子。
    shadows.project(zone, quality, camera);
    if (zone === 1 && quality < 2) exhibits?.cull(view, quality);
  }
  return { slide, project, restore: exhibits?.restore || (() => {}), addCaster: shadows.addCaster };
}
