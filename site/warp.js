// 穿越：蟲洞（以史瓦西式喉管度規逐條追蹤光線）＋三層反向旋轉的巨環
// 出發地與目的地各拍成一張 360 度環境，蟲洞在兩者之間把空間摺起來；頭尾都接回真正的場景，所以整段是同一顆鏡頭
import * as THREE from 'three/webgpu';
import { Fn, If, uniform, texture, cubeTexture, uv, vec2, vec3, vec4, float, int, mix, smoothstep, clamp, max, min, abs, sin, cos, acos, atan, pow, exp, fract, floor, mod, dot, cross, normalize, length, select, step, hash, uint, instanceIndex, positionGeometry, positionWorld, cameraPosition, positionLocal } from 'three/tsl';

const PI = Math.PI, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clampN = (x, a, b) => Math.min(b, Math.max(a, x)), sm = (a, b, x) => { x = clampN((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }, io = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2;
const NL = 512;

/* ---------- 度規：喉管半徑 rho、半長 a、透鏡寬度 M ---------- */
const met = (l, g) => { const q = Math.abs(l) - g.a; if (q <= 0) return [g.rho, 0]; const x = 2 * q / (PI * g.M), at = Math.atan(x); return [g.rho + g.M * (x * at - .5 * Math.log(1 + x * x)), 2 / PI * at * Math.sign(l)]; };
function trace(l0, th, g, out, o) { // 一條光線：回傳總偏折角與喉管停留時間
  const r0 = met(l0, g)[0], b = r0 * Math.sin(th), b2 = b * b, far = Math.max(Math.abs(l0) * 1.02, 11 * g.rho + g.a); let l = l0, p = -Math.cos(th), f = 0, tau = 0;
  for (let i = 0; i < 260; i++) {
    const [r, dr] = met(l, g), h = Math.min(.055 * r + .10 * Math.max(0, Math.abs(l) - g.a), .5 * r + .4); const k1 = b2 * dr / (r * r * r), lm = l + p * h * .5, pm = p + k1 * h * .5, [rm, drm] = met(lm, g); l += pm * h; p += b2 * drm / (rm * rm * rm) * h; f += b / (rm * rm) * h; if (Math.abs(l) < g.a + g.M) tau += h; if (Math.abs(l) > far && l * p > 0) break;
  }
  const r = met(l, g)[0]; out[o] = f + Math.atan2(b / r, Math.abs(p)); out[o + 1] = tau; out[o + 2] = f; out[o + 3] = l > 0 ? 1 : 0;
}

export function makeWarp({ renderer, X, M, place, quality, books, RM, camera }) {
  const N = quality > 1 ? 1536 : quality ? 1280 : 1024, mkC = () => Object.assign(new THREE.WebGLCubeRenderTarget(N, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter }), { isCubeRenderTarget: true });
  const src = mkC(), dst = mkC(), S = new THREE.Scene(), cam = new THREE.PerspectiveCamera(60, 1, .05, 400), CUBES = new Map(), cube = rt => { let c = CUBES.get(rt); if (!c) CUBES.set(rt, c = new THREE.CubeCamera(.1, 2400, rt)); return c; };
  const lutD = new Float32Array(NL * 2 * 4), lut = new THREE.DataTexture(lutD, NL, 2, THREE.RGBAFormat, THREE.FloatType); lut.minFilter = lut.magFilter = THREE.NearestFilter; lut.needsUpdate = true;
  const u = { ax: uniform(V3(0, 0, -1)), rt: uniform(V3(1, 0, 0)), up: uniform(V3(0, 1, 0)), F: uniform(V3(0, 0, -1)), R: uniform(V3(1, 0, 0)), U: uniform(V3(0, 1, 0)), tc: uniform(.1), eS: uniform(1), eD: uniform(1), amt: uniform(1), t: uniform(0), hot: uniform(0), haze: uniform(0), ca: uniform(.004) };

  /* 全螢幕：每個像素查表得到偏折角，再到兩張環境取色 */
  const bg = new THREE.Mesh(new THREE.SphereGeometry(200, 32, 24), new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, toneMapped: false })); bg.frustumCulled = false; bg.renderOrder = -10; S.add(bg);
  const tab = (row, s) => { const x = clamp(s.mul(NL).sub(.5), 0, NL - 1.001).toVar(), i = floor(x), f = x.sub(i); const g = k => texture(lut, vec2(i.add(k).add(.5).div(NL), row.add(.5).div(2))).level(0); return mix(g(0), g(1), f); };
  bg.material.colorNode = Fn(() => {
    const d = normalize(positionWorld.sub(cameraPosition)).toVar(), c = clamp(dot(d, u.ax), -1, 1), th = acos(c).toVar(), e = d.sub(u.ax.mul(c)).toVar(); e.assign(e.div(max(length(e), 1e-5)));
    const inn = step(th, u.tc).toVar(), s = pow(clamp(abs(th.sub(u.tc)).div(select(inn.greaterThan(.5), u.tc, float(PI).sub(u.tc))), 0, 1), 1 / 3).toVar(), L = tab(inn, s).toVar(), id = select(inn.greaterThan(.5), th, float(PI).sub(th)), psi = mix(id, L.x, max(u.amt, inn)).toVar();
    const ex = dot(e, u.rt), ey = dot(e, u.up); const sS = p => cubeTexture(src.texture, u.ax.mul(cos(p).negate()).add(e.mul(sin(p)))).rgb.mul(u.eS), sD = p => cubeTexture(dst.texture, u.F.mul(cos(p)).add(u.R.mul(ex).add(u.U.mul(ey)).mul(sin(p)))).rgb.mul(u.eD);
    const k = u.ca.mul(clamp(L.y.mul(.5).add(abs(psi.sub(id)).mul(.6)), 0, 3)).toVar(); // 色散：越靠近喉管邊緣，紅藍分得越開
    const a = vec3(sS(psi.sub(k)).r, sS(psi).g, sS(psi.add(k)).b), b = vec3(sD(psi.sub(k)).r, sD(psi).g, sD(psi.add(k)).b), col = mix(a, b, inn).toVar();
    // 喉管裡的微光：沿著光線繞行的角度拉成細絲
    const ph = atan(ey, ex), n1 = X.nz3(vec2(ph.mul(1.2732), L.z.mul(.42).sub(u.t.mul(.55))), 1), n2 = X.nz3(vec2(ph.mul(3.8197).add(.4), L.z.mul(.20).sub(u.t.mul(.9))), 1), fil = pow(clamp(n1.x.mul(.5).add(n2.y.mul(.55)).add(.42), 0, 1), 5), tau = float(1).sub(exp(L.y.mul(-.22))), rim = exp(abs(th.sub(u.tc)).mul(-110)).mul(u.hot);
    col.addAssign(mix(vec3(1, .55, .30), vec3(.42, .62, 1.15), clamp(n1.z.mul(.6).add(.5), 0, 1)).mul(fil).mul(tau).mul(u.haze)); col.addAssign(vec3(1, .78, .55).mul(rim)); return clamp(col, 0, 30);
  })();

  /* 三層巨環：碎件從四面八方飛來，組成後反向加速 */
  const RING = [{ r: 1.62, ax: V3(1, .25, 0).normalize(), n: 3 }, { r: 2.12, ax: V3(-.2, 1, .1).normalize(), n: -2 }, { r: 2.74, ax: V3(.8, -.6, 0).normalize(), n: 2 }], SEG = 18, rig = new THREE.Group(), P = []; S.add(rig);
  RING.forEach((R, k) => { for (let i = 0; i < SEG; i++) { const h = n => { const x = Math.sin((k * 31 + i) * 127.1 + n * 311.7) * 43758.5453; return x - Math.floor(x); }; const a = h(1) * PI * 2, q = 7 + h(2) * 9; P.push({ k, i, h: h(3), from: V3(Math.cos(a) * q, Math.sin(a) * q, 5 + h(4) * 12), rot: new THREE.Quaternion().setFromAxisAngle(V3(h(5) - .5, h(6) - .5, h(7) - .5).normalize(), 2 + h(8) * 6) }); } });
  let ringM = null; const WRP = { lamp: vec3(1, .74, .48), env: Fn(([d, r]) => cubeTexture(src.texture, d).level(r.mul(8)).rgb.mul(u.eS)), sun: N => vec3(1, .74, .5).mul(max(dot(N, normalize(uHole.sub(positionWorld))), 0)).mul(uGlow), fog: c => clamp(c, 0, 40) }, uHole = uniform(V3()), uGlow = uniform(0);
  const occ = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 28), new THREE.MeshBasicNodeMaterial({ colorWrite: false })); occ.renderOrder = -5; S.add(occ);
  function arm() { if (ringM) return; const g = new THREE.Group(); place('coil', g, P.map(() => new THREE.Matrix4()), { W: WRP, warm: 1, gA: .8, gain: 3.6 }); rig.add(g); ringM = g.children.slice(); buildBooks(); }

  /* 被吸進去的書與光點（光點是方塊碎屑，跟其他穿越共用的語彙） */
  let bk = null; const NBK = 96, BP = Array.from({ length: NBK }, (_, i) => { const h = n => { const x = Math.sin(i * 91.7 + n * 47.3) * 24634.6345; return x - Math.floor(x); }; return { a: h(1) * 6.283, r: 2.2 + h(2) * 5.5, z: h(3), s: .16 + h(4) * .12, w: h(5) - .5, v: .75 + h(6) * .5, q: new THREE.Quaternion().setFromEuler(new THREE.Euler(h(7) * 6, h(8) * 6, h(9) * 6)), x: V3(h(10) - .5, h(11) - .5, h(12) - .5).normalize() }; });
  function buildBooks() { bk = books().map(b => { const m = new THREE.InstancedMesh(b.geometry, b.material, NBK); m.frustumCulled = false; S.add(m); return m; }); }
  const flow = uniform(0), NV = quality ? 1400 : 500, vx = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }), NV); vx.frustumCulled = false; { const I = new THREE.Matrix4(); for (let i = 0; i < NV; i++) vx.setMatrixAt(i, I); }
  const hh = i => hash(instanceIndex.add(uint(i * 7919 + 3))), uVis = uniform(0), uC = uniform(V3()), life = fract(hh(1).add(flow.mul(hh(2).mul(.5).add(.5)).mul(.16))).toVar(), rad = mix(hh(3).mul(5).add(3.4), .35, pow(life, 1.7)), ang = hh(4).mul(6.2832).add(pow(life, 2.4).mul(7)), dep = mix(hh(5).mul(5).add(-3), -.2, pow(life, 1.4)); // 沿螺旋被捲入
  const vP = uC.add(u.rt.mul(cos(ang).mul(rad))).add(u.up.mul(sin(ang).mul(rad))).sub(u.ax.mul(dep.add(3).mul(life.oneMinus()))), vS = pow(hh(6), 3).mul(.028).add(.006).mul(smoothstep(0, .12, life)).mul(smoothstep(1, .93, life)).mul(uVis);
  vx.material.positionNode = positionGeometry.mul(vS).add(vP); vx.material.colorNode = mix(vec3(1, .62, .34), vec3(.55, .72, 1.1), step(.72, hh(7))).mul(mix(.10, 2.2, pow(hh(8), 5))).mul(uVis); S.add(vx);

  /* ---------- 時間軸（秒） ---------- */
  const LEN = 12.2, K = (t, ...k) => { for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0]) { const a = k[i], b = k[i + 1]; return a[1] + (b[1] - a[1]) * (b[2] || (x => x * x * (3 - 2 * x)))(clampN((t - a[0]) / (b[0] - a[0]), 0, 1)); } return k[k.length - 1][1]; }, inE = x => x ** 2.6, outE = x => 1 - (1 - x) ** 2.8, lin = x => x;
  const st = { on: false, t: 0, q0: new THREE.Quaternion(), q1: new THREE.Quaternion(), fov0: 60, fov1: 60, cu: 0 }, m4 = new THREE.Matrix4(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), qI = new THREE.Quaternion(), va = V3(), vb = V3(), ONE = V3(1, 1, 1);
  function capture(rt, scene, pos, up, pre) { const c = cube(rt); c.position.copy(pos); scene.add(c); pre?.(); const old = renderer.getRenderTarget(); c.update(renderer, scene); scene.remove(c); renderer.setRenderTarget(old); }
  function start({ camera: c0, arrive, expS, expD, dir }) { // dir：蟲洞在鏡頭的哪個方向打開（local）
    arm(); st.on = true; st.t = 0; st.q0.copy(c0.quaternion); st.fov0 = c0.fov; st.fov1 = arrive.fov; const f = V3(0, 0, -1).applyQuaternion(c0.quaternion), up = V3(0, 1, 0).applyQuaternion(c0.quaternion), ax = (dir || V3(0, 0, -1)).clone().applyQuaternion(c0.quaternion).normalize();
    m4.lookAt(V3(), ax, Math.abs(ax.dot(up)) > .95 ? f.clone().multiplyScalar(-Math.sign(ax.dot(up))) : up); st.q1.setFromRotationMatrix(m4); u.ax.value.copy(ax); u.rt.value.set(1, 0, 0).applyQuaternion(st.q1); u.up.value.set(0, 1, 0).applyQuaternion(st.q1);
    const F = arrive.q.clone().sub(arrive.p).normalize(); m4.lookAt(V3(), F, arrive.up); u.F.value.copy(F); u.R.value.setFromMatrixColumn(m4, 0); u.U.value.setFromMatrixColumn(m4, 1); u.eS.value = expS; u.eD.value = expD;
  }
  function tick(dt) {
    const t = st.t = st.t + dt, fz = sm(5.7, 6.05, t) * (1 - sm(7.0, 7.25, t)); // 高潮前的停頓
    st.flow = (st.flow || 0) + dt * (.35 + 1.5 * sm(1, 4, t) + 2.4 * sm(4, 5.6, t) + 9 * sm(7.1, 8.0, t)) * (1 - fz * .985); flow.value = st.flow; u.t.value = st.flow * .5; st.dim = 1 - .62 * sm(2.6, 5.4, t);
    const rho = K(t, [.15, 0], [1.5, 1.12, outE], [2.1, 1], [10.0, 1], [11.9, 0, x => x * x]), l = K(t, [0, 13], [1.6, 11.4], [4.2, 8.4], [5.9, 5.6, outE], [7.15, 5.25, lin], [8.35, 1.35, inE], [9.75, -1.5, lin], [11.9, -17, outE]), g = { rho: Math.max(rho, .0008), a: (.22 + 1.45 * sm(6.9, 8.1, t)) * rho + .0005, M: .42 * rho + .0006 };
    const r0 = met(l, g)[0], tc = Math.abs(l) <= g.a ? PI / 2 : l > 0 ? Math.asin(Math.min(1, g.rho / r0)) : PI - Math.asin(Math.min(1, g.rho / r0)); u.tc.value = tc; u.amt.value = sm(0, .02, rho);
    for (let i = 0; i < NL; i++) { const s = ((i + .5) / NL) ** 3; trace(l, tc + (PI - tc) * s, g, lutD, i * 4); trace(l, tc * (1 - s), g, lutD, (NL + i) * 4); } lut.needsUpdate = true;
    u.hot.value = .9 * sm(.2, 1, t) * (1 - sm(1.6, 3.4, t)) + .10 * sm(3, 5, t) * (l > 0 ? 1 : 0); u.haze.value = (.07 * sm(4, 6, t) + .30 * sm(7, 8.2, t)) * (1 - sm(10, 11.4, t)); u.ca.value = .0022 + .0045 * sm(7.2, 8.6, t) * (1 - sm(9.8, 11, t)); uGlow.value = (.9 * sm(.6, 2, t) + 1.0 * sm(4, 5.6, t)) * (1 - sm(7.6, 8.4, t));

    /* 巨環 */
    va.copy(u.ax.value).multiplyScalar(Math.max(l, 0)); uHole.value.copy(va); uC.value.copy(va); rig.visible = l > .15; occ.visible = l > 1.2 && rho > .02; occ.position.copy(va); occ.scale.setScalar(Math.max(.001, l * Math.sin(Math.min(tc, 1.5)) * .985));
    const spin = 1 - (1 - clampN((t - 2.9) / 3.0, 0, 1)) ** 2.2 * (1 - .0), sp = sm(2.9, 4.6, t) * .35 + spin * .65; rig.position.copy(va); rig.quaternion.copy(st.q1);
    if (ringM && rig.visible) { P.forEach((q, n) => {
      const R = RING[q.k], as = outE(clampN((t - 1.15 - q.k * .28 - q.h * .7) / 1.35, 0, 1)), an = R.n * PI * sp + (l < 4 ? 0 : 0); qa.setFromAxisAngle(R.ax, an); qb.setFromAxisAngle(V3(0, 0, 1), q.i * PI * 2 / SEG + R.n * .35 * st.flow * .4); const sc = R.r / 10; // 環的零件原點在環心，組好後就是完整的一圈
      va.set(10, 0, 0).applyQuaternion(qb).multiplyScalar(sc); vb.copy(q.from); vb.lerp(va, as).sub(va).applyQuaternion(qa); m4.compose(V3(), qI.copy(qa).multiply(qb).multiply(q.rot.clone().slerp(new THREE.Quaternion(), as)), ONE);
      if (as < 1) { m4.identity().makeTranslation(vb.x, vb.y, vb.z).multiply(new THREE.Matrix4().makeRotationFromQuaternion(qa.clone().multiply(qb))).multiply(new THREE.Matrix4().makeTranslation(10 * sc, 0, 0)).multiply(new THREE.Matrix4().makeRotationFromQuaternion(q.rot.clone().slerp(new THREE.Quaternion(), as))).multiply(new THREE.Matrix4().makeTranslation(-10 * sc, 0, 0)); } else m4.makeRotationFromQuaternion(qI.copy(qa).multiply(qb));
      m4.multiply(FLIP).scale(vb.set(sc, sc, sc)); if (as <= 0) m4.makeScale(0, 0, 0); ringM.forEach(m => m.setMatrixAt(n, m4)); }); ringM.forEach(m => m.instanceMatrix.needsUpdate = true); }
    /* 書 */
    uVis.value = sm(.8, 2.4, t) * (l > .2 ? 1 : 0); vx.visible = uVis.value > 0; if (bk) { const vis = sm(1.4, 3, t); BP.forEach((q, i) => { const li = (q.z + st.flow * .055 * q.v) % 1, k = li ** 1.8, r = q.r * (1 - k) + .25 * k, a = q.a + li ** 2.6 * 8, z = (3.2 + q.w * 5) * (1 - li); va.copy(u.rt.value).multiplyScalar(Math.cos(a) * r).addScaledVector(u.up.value, Math.sin(a) * r).addScaledVector(u.ax.value, Math.max(l, 0) - z); const s = q.s * vis * sm(0, .1, li) * (1 - sm(.90, 1, li)); qa.setFromAxisAngle(q.x, st.flow * 1.4 * q.v + i).multiply(q.q); m4.compose(va, qa, vb.set(s, s, s)); bk.forEach(m => m.setMatrixAt(i, m4)); }); bk.forEach(m => { m.instanceMatrix.needsUpdate = true; m.visible = l > .2 && vis > 0; }); }

    /* 鏡頭：轉向洞口 → 停住 → 側滾墜入 → 在另一端回正 */
    qa.copy(st.q0).slerp(st.q1, io(clampN((t - .3) / 2.6, 0, 1))); const roll = -.10 * sm(4, 6, t) - PI * 2 * io(clampN((t - 7.2) / 3.9, 0, 1)) + .10 * sm(9, 11, t); qb.setFromAxisAngle(va.set(0, 0, 1), roll); cam.quaternion.copy(qa).multiply(qb);
    const shake = RM ? 0 : (.0035 * sm(3.6, 5.6, t) + .010 * sm(7.3, 8.2, t) * (1 - sm(9.6, 10.6, t))) * (1 - fz); qb.setFromEuler(new THREE.Euler(Math.sin(t * 31) * shake, Math.sin(t * 27 + 2) * shake, Math.sin(t * 23) * shake * .6)); cam.quaternion.multiply(qb);
    cam.fov = K(t, [0, st.fov0], [2.8, 62], [5.8, 48], [7.1, 44], [8.3, 104, inE], [9.7, 92], [11.7, st.fov1]); st.kick = .10 * sm(4.2, 5.6, t) * (1 - fz) + 1.05 * sm(7.2, 8.2, t) * (1 - sm(9.4, 11.0, t)); st.k = clampN(t / LEN, 0, 1); return t >= LEN;
  }
  const FLIP = new THREE.Matrix4().makeRotationX(PI / 2);
  function draw(aspect) { cam.aspect = aspect; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); return cam; }
  return { S, cam, src, dst, u, st, LEN, capture, start, tick, draw, arm, stop: () => st.on = false };
}
