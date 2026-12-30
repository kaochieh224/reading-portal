// 世界共用工具：鏡頭路徑、點選、過場外框。畫風、材質、光照由各世界自己決定，不要寫進這裡。
import * as THREE from 'three/webgpu';
import { uniform, cubeTexture, vec3, mix, normalize, positionGeometry } from 'three/tsl';

export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = (x, a, b) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
export const rnd = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; // 固定種子亂數

/* 鏡頭路徑。keys 每列 [u, 位置 xyz, 看向 xyz, 視角, 側傾, 上方 xyz（可省略，預設 0,1,0）]，u 由 0 到 1 遞增 */
export function track(keys) {
  const K = keys.map(k => k.length < 12 ? [...k.slice(0, 9), 0, 1, 0] : k);
  return (u, o) => {
    let i = 0; while (i < K.length - 2 && u > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], p = K[Math.max(0, i - 1)], n = K[Math.min(K.length - 1, i + 2)], h = b[0] - a[0], t = clamp((u - a[0]) / h, 0, 1), t2 = t * t, t3 = t2 * t, r = [];
    for (let k = 1; k < 12; k++) { const ma = p === a ? b[k] - a[k] : (b[k] - p[k]) / (b[0] - p[0]) * h, mb = n === b ? b[k] - a[k] : (n[k] - a[k]) / (n[0] - a[0]) * h; r[k] = (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * ma + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * mb; }
    o.p.set(r[1], r[2], r[3]); o.q.set(r[4], r[5], r[6]); o.fov = r[7]; o.roll = r[8]; (o.up ||= V3()).set(r[9], r[10], r[11]).normalize(); return o;
  };
}

/* 把場景、鏡頭與作品位置組成網站認得的世界。slots 每件：
   { o 作品, p 位置, n 面向觀眾的方向, up 上方, sz 點選直徑, seat 底座矩陣, big?, zone?, hero? }，zone 預設是「程度　場景名」
   會移動的作品可在 tick 裡直接改 p／n／up；作品被選取時（id === sel）必須停在原地。 */
export function makeWorld({ id, scene, pose, slots, tick, exp = 1.6, range = 40, uHov = uniform(-1), objPack = {}, labels = ['', '入門', '進階', '深入'], introEnd = .12, grade = null, makeTransit = null, leave = null, skin = null, dispose = null, cams = null }) {
  const v = V3(), e = V3(), tmp = { p: V3(), q: V3(), up: V3(0, 1, 0) }; slots.forEach((q, i) => { q.i = i; });
  const REC = new Map(slots.map(q => [q.o.id, { type: q.o.k === 'b' ? 'book' : 'film', w: id, i: q.i, p: q.p, n: q.n, up: q.up, o: q.o, q, sym: objPack[q.o.id] }]));
  const pick = ray => { let b = null; for (const q of slots) { const t = v.copy(q.p).sub(ray.origin).dot(ray.direction); if (t < .4 || t > range) continue; const d = e.copy(ray.origin).addScaledVector(ray.direction, t).distanceTo(q.p); if (d < q.sz * .55 && (!b || t < b.t)) b = { t, id: q.o.id }; } return b?.id; };
  const uOf = i => { const q = REC.get(i).q; let b = 0, d = 1e9; for (let k = 0; k <= 500; k++) { pose(k / 500, tmp); const x = tmp.p.distanceToSquared(q.p); if (x < d) { d = x; b = k / 500; } } return b; };
  slots.forEach(q => { q.zone ||= q.o.scene ? `${labels[q.o.l]}　${q.o.scene.name}` : ''; });
  const lvAt = u => { if (u < introEnd) return null; pose(u, tmp); let b = null, d = 1e9; for (const q of slots) { const x = tmp.q.distanceToSquared(q.p); if (x < d) { d = x; b = q; } } return b && (b.zone || labels[b.o.l]); };
  return { id, scene, pose, tick, pick, REC, uHov, uOf, lvAt, slots, exp, grade, makeTransit, leave, skin, dispose, objPack, cams };
}

/* 大事件的時鐘：每 every 秒一次、全長 len 秒，在 states 種狀態之間輪替。訪客閱讀作品（sel 不是 null）或減少動態時暫停。
   回傳 { from, to, warn 預兆 0–1, k 變形 0–1, settle 落定 0–1, on } */
export function eventClock({ every = 90, len = 8, states = 3, start = 20 } = {}) {
  let c = start, s = 0; const e = { from: 0, to: 0, warn: 0, k: 0, settle: 0, on: false };
  return (dt, paused) => { if (!paused) c += dt; if (c >= every + len) { c -= every; s = (s + 1) % states; } const t = c - every; e.from = s; e.to = (s + 1) % states; e.on = t >= 0; e.warn = clamp(t / 2, 0, 1); e.k = smooth(2, len - 2, t); e.settle = clamp((t - len + 2) / 2, 0, 1); if (!e.on) e.to = s; return e; };
}

/* 過場外框。離開的 0–2 秒由網站與出發的世界負責，你只要寫 frame(t, dt, st, cam, u)，t 是 2–10 秒，跟世界觀文件的分段表相同。外框負責開始、結束、略過與跟網站的管線接合。
   src／dst 是出發地與目的地的 360 度環境；backdrop 用 u.k 在兩者之間切換：0 完全是出發地，1 完全是目的地。 */
export function makeTransit({ scene, t0 = 2, end = 10, src, dst, begin, frame, near = .05, far = 2400, dispose = null }) {
  const len = end - t0, cam = new THREE.PerspectiveCamera(60, 1, near, far), u = { eS: uniform(1), eD: uniform(1), k: uniform(0) }, st = { on: false, t: 0, k: 0, kick: 0, flash: 0, dim: 1, fov0: 60, fov1: 60, q0: new THREE.Quaternion(), q1: new THREE.Quaternion(), arrive: null };
  const from = d => cubeTexture(src.texture, d).rgb.mul(u.eS), to = d => cubeTexture(dst.texture, d).rgb.mul(u.eD), bm = new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, toneMapped: false }); { const d = normalize(positionGeometry); bm.colorNode = mix(from(d), to(d), u.k); }
  const backdrop = new THREE.Mesh(new THREE.SphereGeometry(100, 48, 32), bm); backdrop.frustumCulled = false; backdrop.renderOrder = -10; scene.add(backdrop); const m = new THREE.Matrix4();
  return {
    S: scene, cam, u, st, LEN: len, custom: true, from, to, backdrop, arm() { }, dispose,
    start({ camera, arrive, expS, expD }) { Object.assign(st, { on: true, t: 0, k: 0, kick: 0, flash: 0, dim: 1, fov0: camera.fov, fov1: arrive.fov, arrive }); st.q0.copy(camera.quaternion); m.lookAt(arrive.p, arrive.q, arrive.up); st.q1.setFromRotationMatrix(m); if (arrive.roll) st.q1.multiply(new THREE.Quaternion().setFromAxisAngle(V3(0, 0, 1), -arrive.roll)); u.eS.value = expS; u.eD.value = expD; u.k.value = 0; cam.position.set(0, 0, 0); cam.quaternion.copy(st.q0); cam.fov = st.fov0; begin?.(st, cam); },
    tick(dt) { st.t = Math.min(st.t + dt, len); st.k = st.t / len; frame(st.t + t0, dt, st, cam, u); if (st.t >= len) { u.k.value = 1; cam.quaternion.copy(st.q1); cam.fov = st.fov1; } backdrop.position.copy(cam.position); return st.t >= len; },
    draw(aspect) { cam.aspect = aspect; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); return cam; }, stop() { st.on = false; }
  };
}
