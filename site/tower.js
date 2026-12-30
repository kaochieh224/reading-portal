// 塔內的螺旋動線：書櫃、電影與紀錄片的展台沿著它錯落上升，鏡頭也走同一條線
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, uv, vec2, vec3, float, smoothstep, positionWorld, normalize } from 'three/tsl';
import * as A from './art.js';
import { objects } from './objects.js';

export const C = [0, -74]; // 塔心
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), M4 = () => new THREE.Matrix4(), clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const SLOT = [[-4.849, .87, .147], [-2.495, .35, .132], [-.009, .35, .133], [2.525, .35, .054], [4.761, 1.22, .01], [-4.859, 2.32, -2.348], [-2.513, 2.1, -2.455], [-.028, 2.1, -2.484], [2.349, 2.32, -2.445], [4.821, 2.1, -2.455], [-3.181, 4.72, -4.756], [-.786, 4.07, -4.842], [1.441, 4.72, -4.711], [3.951, 4.72, -4.728]];

export function layout(nShelf, nFilm, nDoc) {
  const st = []; for (let i = 0; i < nShelf; i++) st.push({ k: 'shelf', i, w: 10.6 }); for (let i = 0; i < Math.ceil(nFilm / 14); i++) st.push({ k: 'film', i, w: 9.0 }); for (let i = 0; i < Math.ceil(nDoc / 14); i++) st.push({ k: 'doc', i, w: 11 });
  const L = st.reduce((s, q) => s + q.w, 0), R = f => 33 - 15 * f, Y = f => 4.2 + 47 * f ** 1.04; let s = 0, ph = .50;
  st.forEach((q, i) => {
    const f = (s + q.w / 2) / L, r = R(f), dph = Math.sqrt(Math.max(1, q.w * q.w - (47 * q.w / L) ** 2)) / r; q.f = f; q.phi = ph + dph / 2; q.r = r; q.y = Y(f); ph += dph; s += q.w;
    const inn = i % 2 && r > 23.5, sd = inn ? -1 : 1, D = q.k === 'shelf' ? 7.0 : 7.9, a = Math.sin(i * 2.3) * .5, rr = r + sd * (D + .5 * Math.sin(i * 1.7)); q.sd = sd; q.out = (i % 2 ? 1 : 0);
    q.pos = V3(rr * Math.sin(q.phi), q.y + (q.k === 'shelf' ? 1.55 + 1.3 * Math.sin(i * 2.4) : -2.3 + (r > 23.5 ? 1.0 : 2.2) * Math.sin(i * 1.9)), C[1] + rr * Math.cos(q.phi)); q.yaw = q.phi + (inn ? 0 : Math.PI) + (q.k === 'shelf' ? .50 : .34) * (inn ? 1 : -1) ;
  });
  return { st, R, Y };
}
const at = (phi, r, y) => [r * Math.sin(phi), y, C[1] + r * Math.cos(phi)];
export function keys({ st }) { // 進門 → 仰望塔頂 → 沿螺旋逐一經過 → 升到玻璃底下回望整座塔
  const K = [[0, 0, 1.2, 118, 0, 20, 0, 46, 0], [.030, -7, .8, 80, 0, 17, 0, 50, .02], [.060, 3, .9, 42, 0, 12, -2, 58, 0], [.085, 0, 2.2, 12, 0, 4.4, -14, 64, 0], [.103, 0, 2.8, -8, 0, 10, -60, 70, 0], [.122, 0, 3.0, -21, 0, 44, -76, 80, 0], [.146, 7, 3.6, -33, 6, 66, -80, 82, .05]];
  const u0 = .172, u1 = .945, L = st.reduce((s, q) => s + q.w, 0); let s = 0;
  st.forEach(q => { q.u = u0 + (u1 - u0) * (s + q.w / 2) / L; s += q.w; const back = (q.k === 'shelf' ? 4.4 : 5.4) / q.r, rc = q.r - q.sd * (q.k === 'shelf' ? .3 : 1.6), p = at(q.phi - back, rc, q.y - back * q.r * .10), t = q.pos; K.push([q.u, ...p, t.x, t.y + (q.k === 'shelf' ? 0 : 3.0), t.z, q.k === 'shelf' ? 56 : 60, q.sd * -.035]); });
  K.push([.968, 9, 58, C[1] + 8, 0, 66, C[1] - 8, 76, .06], [1, 5.5, 62.5, C[1] + 7.5, -3, 0, C[1] - 2, 82, .16]); return K;
}

export async function media({ X, place, img, M, films, docs, lay, group, COARSE }) {
  const uHov = uniform(-1), W = { lamp: vec3(1, .70, .43), env: X.env, sun: Fn(([N, P]) => X.roseWash(P, N).mul(1.1).add(vec3(.075, .070, .10).mul(N.y.mul(.4).add(.6)))), fog: c => X.fog(c), up: () => vec3(0, 1, 0) };
  const obj = await objects({ X, W, img, uHov, pack: 0, M }), all = [...films, ...docs], items = [], cases = [], LM = [];
  const seats = []; lay.st.forEach(q => { if (q.k === 'shelf') return; const m = M4().makeTranslation(...q.pos.toArray()).multiply(M4().makeRotationY(q.yaw)).multiply(M4().makeRotationZ(.055 * Math.sin(q.i * 2.9 + 1))).multiply(M4().makeRotationX(.03 * Math.sin(q.i * 4.1))); LM.push(m); q.m = m; const n = q.k === 'film' ? films.length : docs.length, list = (q.k === 'film' ? films : docs).slice(q.i * 14, q.i * 14 + 14); const ord = n - q.i * 14 >= 14 ? SLOT : [SLOT[2], SLOT[1], SLOT[3], SLOT[7], SLOT[6], SLOT[8], SLOT[11], SLOT[12], SLOT[0], SLOT[4], SLOT[10], SLOT[13], SLOT[5], SLOT[9]]; list.forEach((o, j) => seats.push({ o, q, s: ord[j], j })); });
  place('ledge', group, LM, { warm: 1, gA: .55, gain: 3.2, rose: 1.0, rim: .2 });
  seats.forEach(({ o, q, s, j }, i) => { const r = A.rng(A.hash(o.id)), sym = obj.pack[o.id], top = s[1] > 4, sz = sym ? (top ? 2.0 + r() * .7 : 1.45 + r() * .35) : top ? 1.65 : 1.38, z = sym ? Math.min(1, sym.z[1] / Math.max(...sym.z)) : 1, h = sz * (sym && z < .38 ? .75 : z) / 2 + .10 + r() * .12, m = q.m.clone().multiply(M4().makeTranslation(s[0], s[1] + h, s[2])).multiply(M4().makeRotationY((r() - .5) * .5)), n = V3(0, 0, 1).transformDirection(q.m), p = V3().setFromMatrixPosition(m); items.push({ o, i, p, n, up: V3(0, 1, 0), sz, sym, m, u: q.u, ph: i * 1.7, s, q }); });
  items.forEach(it => { if (it.sym) { const g = obj.make(it.o.id, it.i, it.sz); g.position.copy(it.p); g.quaternion.setFromRotationMatrix(it.m); it.q0 = g.quaternion.clone(); group.add(it.g = g); } else { it.ci = cases.length; cases.push(it); } });
  const dvd = obj.cases(cases.map(c => ({ o: c.o, sid: c.i, m: c.m.clone().multiply(M4().makeScale(c.sz / 1.15, c.sz / 1.15, c.sz / 1.15)) })), COARSE ? .6 : 1); dvd.meshes.forEach(m => group.add(m));
  { // 台座前的片名
    const CW = 256, CH = 40, NC = 8, nr = Math.ceil(items.length / NC), c = A.canvas(CW * NC, CH * nr), x = c.getContext('2d'); x.fillStyle = '#fff'; x.textBaseline = 'middle'; x.textAlign = 'center'; const ps = [], us = [], ix = [];
    items.forEach((it, i) => { const t = it.o.k === 'f' ? (A.splitFilm(it.o.t)[0] || it.o.t) : it.o.t; let f = 27; do x.font = `700 ${f}px "Noto Sans TC",sans-serif`; while (x.measureText(t).width > CW - 14 && --f > 14); const a = i % NC, b = Math.floor(i / NC); x.fillText(t, (a + .5) * CW, (b + .5) * CH + 1, CW - 12);
      const k = ps.length / 3, base = it.s[1] - .07; [[-1, 1, 0, 0], [1, 1, 1, 0], [-1, -1, 0, 1], [1, -1, 1, 1]].forEach(([dx, dy, u, v]) => { const p = V3(it.s[0] + dx * .70, base - .15 + dy * .109, it.s[2] + .635 - .0).applyMatrix4(it.q.m); ps.push(p.x, p.y, p.z); us.push((a + u) / NC, (b + v) / nr); }); ix.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); });
    const tx = new THREE.CanvasTexture(c); tx.flipY = false; tx.anisotropy = 8; tx.generateMipmaps = true; tx.minFilter = THREE.LinearMipmapLinearFilter; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(ps, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(us, 2)); g.setIndex(ix);
    const m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, fog: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }); m.colorNode = X.fog(vec3(.60, .50, .38).mul(.42).mul(X.U.lines)); m.opacityNode = texture(tx, uv()).a; const pm = new THREE.Mesh(g, m); pm.frustumCulled = false; pm.renderOrder = 2; group.add(pm);
  }
  const mm = M4();
  /* 塔心：從沙地被拔起的混凝土巨塊，繞著光束緩緩升空，到玻璃底下才散去 */
  const ND = COARSE ? 26 : 54, DR = Array.from({ length: ND }, (_, i) => { const r = A.rng(i * 71 + 3); return { a: r() * 6.283, r: 3 + r() ** .7 * 10, y: r() * 74, v: .35 + r() * .55, w: (r() - .5) * .16, s: V3(.5 + r() ** 3 * 3.6, .35 + r() ** 2 * 2.2, .5 + r() ** 3 * 2.6), k: r() * 6 }; });
  const sh = new THREE.Shape([[-.44, -.5], [.44, -.5], [.5, -.44], [.5, .3], [.28, .5], [-.44, .5], [-.5, .44], [-.5, -.44]].map(p => new THREE.Vector2(...p))), bg = new THREE.ExtrudeGeometry(sh, { depth: .9, bevelThickness: .05, bevelSize: .04, bevelSegments: 1 }).translate(0, 0, -.45).scale(2.4, 2.4, 2.4); bg.setAttribute('iR', new THREE.InstancedBufferAttribute(new Float32Array(ND * 2).map((_, i) => i % 2 ? 0 : 1), 2));
  const drift = new THREE.InstancedMesh(bg, X.stoneMat({ mn: 'conc', rose: 1.5, rim: .3 }), ND); drift.frustumCulled = false; group.add(drift); const dq = new THREE.Quaternion(), dp = V3(), ds = V3(), de = new THREE.Euler();
  function rise(t) { DR.forEach((d, i) => { const y = (d.y + t * d.v) % 74, k = clamp(y / 6, 0, 1) * clamp((68 - y) / 8, 0, 1), a = d.a + t * d.w * .35 + y * .03, r = d.r * (1 + .25 * Math.sin(y * .08 + d.k)); dp.set(r * Math.sin(a), y - 2, C[1] + r * Math.cos(a)); dq.setFromEuler(de.set(.25 * Math.sin(d.k + t * .05), d.k + t * d.w * .5, .22 * Math.sin(d.k * 2 + t * .04))); ds.copy(d.s).multiplyScalar(.80 * k + .0001); drift.setMatrixAt(i, mm.compose(dp, dq, ds)); }); drift.instanceMatrix.needsUpdate = true; }
  const v0 = V3(), qa = new THREE.Quaternion(), YA = V3(0, 1, 0), ZERO = M4().makeScale(0, 0, 0); let selC = null;
  function tick(t, cam, sel, dt, RM) {
    if (group.visible) rise(t);
    items.forEach(it => { const g = it.g; if (!g) return; const d = it.p.distanceTo(cam.position), on = sel === it.o.id; it.lift = (it.lift || 0) + ((on ? 1 : 0) - (it.lift || 0)) * (1 - Math.exp(-dt * 3)); g.visible = d < 75; if (!g.visible) return; g.position.copy(it.p).addScaledVector(it.up, Math.sin(t * .6 + it.ph) * .03 * (RM ? 0 : 1) + it.lift * it.sz * .8).addScaledVector(it.n, -it.lift * it.sz * .3); qa.setFromAxisAngle(YA, RM ? .2 : Math.sin(t * .23 + it.ph) * .4); g.quaternion.copy(it.q0).multiply(qa); if (d < 10) g.userData.near?.(); });
    const s = sel ? items.find(i => i.o.id === sel) : null, c = s && !s.sym ? s : null; if (c !== selC) { if (selC) dvd.set(selC.ci, null); if (c) dvd.set(c.ci, ZERO); selC = c; }
  }
  function pick(ray, far = 30) { let b = null; for (const it of items) { const t = v0.copy(it.p).sub(ray.origin).dot(ray.direction); if (t < .4 || t > far) continue; const e = v0.copy(ray.origin).addScaledVector(ray.direction, t).distanceTo(it.p); if (e < it.sz * .52 && (!b || t < b.t)) b = { t, id: it.o.id }; } return b; }
  return { uHov, items, tick, pick, pack: obj.pack, dvd };
}
