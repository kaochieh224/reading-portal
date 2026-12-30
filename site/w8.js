// 世界 8「還沒發生的未來」：一座環狀船塢。人走在環的內側，地板往上彎到頭頂；船塢裡正在造的不是船，是電影裡的日常物件
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, uv, vec2, vec3, vec4, float, uint, mix, smoothstep, clamp, max, min, abs, sin, cos, acos, atan, pow, exp, sqrt, fract, floor, mod, dot, cross, normalize, length, reflect, select, step, hash, positionGeometry, normalGeometry, positionLocal, positionWorld, normalWorld, cameraPosition, instanceIndex, cameraViewMatrix } from 'three/tsl';
import * as A from './art.js';
import { objects } from './objects.js';

export const R0 = 46, C = [0, R0, 0], SUN = new THREE.Vector3(.30, .42, .85).normalize(), PLANET = new THREE.Vector3(.62, .10, -.78).normalize(); // 恆星與行星在宇宙裡的方向；船塢自轉時，換算到環上的方向一直在變
const PI = Math.PI, D2R = PI / 180, V3 = (x, y, z) => new THREE.Vector3(x, y, z), M4 = () => new THREE.Matrix4(), clampN = (x, a, b) => Math.min(b, Math.max(a, x));
export const at = (deg, h, z, o = V3()) => { const p = deg * D2R, r = R0 - h; return o.set(r * Math.sin(p), R0 - r * Math.cos(p), z); };           // 環座標：角度、離地高、橫向
export const upAt = (deg, o = V3()) => o.set(-Math.sin(deg * D2R), Math.cos(deg * D2R), 0);
const seat = (deg, x, h, z, ry = 0) => M4().makeTranslation(0, R0, 0).multiply(M4().makeRotationZ(deg * D2R + x / R0)).multiply(M4().makeTranslation(0, h - R0, z)).multiply(M4().makeRotationY(ry));

/* ---------- 光：行星與恆星的全景、中軸燈脊、穿過環口的斜陽 ---------- */
function world(X, sky, K) {
  const uS = uniform(SUN.clone()), uP = uniform(PLANET.clone()), uA = uniform(new THREE.Vector2(1, 0)), ORANGE = vec3(1, .33, .055);
  const turn = a => { const c = Math.cos(a), s = Math.sin(a); uA.value.set(c, s); [[uS, SUN], [uP, PLANET]].forEach(([u, v]) => u.value.set(v.x * c + v.y * s, v.y * c - v.x * s, v.z)); };
  const skyAt = (q, lv) => { const d = vec3(q.x.mul(uA.x).sub(q.y.mul(uA.y)), q.x.mul(uA.y).add(q.y.mul(uA.x)), q.z).toVar(); const t = texture(sky, vec2(atan(d.x, d.z.negate()).div(2 * PI).add(.5), acos(clamp(d.y, -1, 1)).div(PI))).level(lv).rgb; return t.mul(t).mul(K); };
  const up = P => normalize(vec3(P.x.negate(), float(R0).sub(P.y), 0));
  const spine = Fn(([P, d, r]) => { const o = P.xy.sub(vec2(0, R0)).toVar(), q = d.xy.toVar(), l = length(q).add(1e-4).toVar(), t = dot(o, q).negate().div(l.mul(l)), dist = abs(o.x.mul(q.y).sub(o.y.mul(q.x))).div(l), w = r.mul(16).add(.62).toVar(), z = abs(P.z.add(d.z.mul(t))); return smoothstep(w.mul(1.35), w.mul(.35), dist).mul(step(0, t)).mul(smoothstep(r.mul(9).add(16.6), r.mul(-6).add(15.4), z)).mul(float(5.5).div(r.mul(15).add(1))); });
  const lamp = vec3(1.0, .82, .62);
  const env = Fn(([d_, r]) => { const d = normalize(d_).toVar(), P = positionWorld, u = up(P), k = smoothstep(r.mul(-.5).sub(.05), r.mul(.4).add(.05), dot(d, u)); return mix(vec3(.030, .023, .019), skyAt(d, r.mul(8.2)).mul(1.15), k).add(lamp.mul(spine(P, d, r)).mul(k)); });
  const sun = Fn(([N, P]) => { const L = uS, u = up(P), pe = smoothstep(-.42, .50, dot(uP, u)).mul(smoothstep(-9, 6, P.z.negate()).mul(.55).add(.45)), pl = ORANGE.mul(pow(clamp(dot(N, uP).mul(.62).add(.38), 0, 1), 1.5)).mul(pe).mul(2.1), o = P.xy.sub(vec2(0, R0)).toVar(), a = dot(L.xy, L.xy), b = dot(o, L.xy).toVar(), c = dot(o, o).sub(45.2 * 45.2).toVar(), t = b.negate().add(sqrt(max(b.mul(b).sub(a.mul(c)), 0))).div(a), z = abs(P.z.add(L.z.mul(t))), open = mix(float(1), smoothstep(6.4, 8.6, z), step(c, 0)); return vec3(1.0, .80, .60).mul(max(dot(N, L), 0)).mul(open).mul(.62).add(pl); });
  const fog = c => Fn(() => { const v = positionWorld.sub(cameraPosition), d = length(v); return mix(vec3(.024, .011, .007), clamp(c, 0, 60), exp(d.mul(-.0036))); })();
  return { turn, lamp, env, sun, fog, up, skyAt, spine };
}

const GAP = 23; // 圓環始終沒有合起來的那一段
export async function build({ KIT, items: list, X, place, model, img, meta, M, rows, books, films, docs, GPU, COARSE, RM, progress }) {
  const { U } = X, S = new THREE.Scene(), IMG = (u, o) => img(u, o), SK = { wrapS: THREE.RepeatWrapping };
  const names = { deck: 'AD', coil: 'AD', spine: 'AD', cradle: 'AD', s8a: 'AD', s8b: 'AD', s8c: 'AD' };
  const [sky] = await Promise.all([IMG('sky8.jpg', SK), ...Object.keys(names).map(async n => { const [g, ...t] = await Promise.all([model(n), ...[...names[n]].map(k => IMG(`${n}_${k}.jpg`))]); M[n] = { g }; [...names[n]].forEach((k, i) => M[n][k] = t[i]); })]);
  const w = world(X, sky, vec3(2.1, 1.72, 1.36)), dome = new THREE.Mesh(new THREE.SphereGeometry(1000, 48, 32), Object.assign(new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, toneMapped: false }), { colorNode: Fn(() => w.skyAt(normalize(positionGeometry), float(0)))() })); dome.renderOrder = -10; dome.frustumCulled = false; S.add(dome);
  const g = new THREE.Group(); S.add(g); const O = { W: w, warm: 1, eg: .55 }; const event = KIT.eventClock({ every: 90, len: 8, states: 2, start: 40 }); let ang = 0, spin = 0;

  /* 船塢本體 */
  place('deck', g, Array.from({ length: 24 }, (_, i) => i).filter(i => i !== GAP).map(i => seat(i * 15, 0, 0, 0)), { ...O, gA: .28, gain: 2.2 });
  place('spine', g, [-12, -4, 4, 12].map(z => M4().makeTranslation(0, R0, z)), { ...O, gA: .20, gain: 5 });

  /* 船位：線圈環抱著正在建造的巨物，緩慢旋轉 */
  const BERTH = [['de57d467', 62, 1], ['f1a02fa9', 150, -1], ['b1c54378', 238, 1], ['dc580713', 326, -1]], ST = Array.from({ length: 18 }, (_, i) => M4().makeRotationX(PI / 2).multiply(M4().makeRotationY(i * PI / 9))), berths = BERTH.map(([id, deg, s]) => { const b = new THREE.Group(); at(deg, 23.5, 0, b.position); b.userData = { s, id }; place('coil', b, ST, { ...O, gA: .8, gain: 4 }); S.add(b); return b; });

  /* 環境敘事：出發前的月台、工作到一半的桌子、最後一株植物 */
  const VG = [['s8a', 6, -1], ['s8b', 154, 1], ['s8c', 312, -1]]; VG.forEach(([n, deg, s]) => place(n, g, [seat(deg, 0, 0, s * 2.35, s < 0 ? 0 : PI)], { ...O, gA: n === 's8a' ? .7 : .8, gain: 4 }));

  /* 對接座：38 件作品，沿路由淺入深 */
  const items = list, LV = ['', '入門', '進階', '深入'], slots = [], N = items.length; let deg = 13, lv = 0; const marks = [];
  items.forEach((o, i) => { if (o.l !== lv) { lv = o.l; if (i) deg += 5; marks.push([deg - 5.2, LV[lv]]); } let s = i % 2 ? 1 : -1; if (Math.abs(deg - 154) < 5.6) s = -1; if (Math.abs(deg - 312) < 5) s = 1; if (deg < 12) s = 1; const big = i % 4 === 2; slots.push({ o, deg, s, big, k: big ? 1.75 : 1.12, sz: big ? 3.3 : 1.72, z: s * (big ? 4.5 : 3.45 + .25 * Math.sin(i * 2.7)), h: big ? 3.15 : 1.98 + .14 * Math.sin(i * 1.9), ph: i * 1.7 }); deg += 7.25; }); // 每四件有一件放大到比人高
  slots.forEach(q => { q.seat = seat(q.deg, 0, 0, q.z, q.s < 0 ? 0 : PI); q.p = at(q.deg, q.h, q.z); q.n = V3(0, 0, -q.s); q.up = upAt(q.deg); });
  place('cradle', g, slots.map(q => q.seat.clone().multiply(M4().makeScale(q.k, q.k, q.k))), { ...O, gA: .9, gain: 3.2 });

  /* 象徵物件（Codex 製作）；還沒完成的先放書或影碟盒 */
  const uHov = uniform(-1), obj = await objects({ X, W: w, img: IMG, uHov, pack: 8, M }); const ids = new Set(Object.keys(obj.pack));
  slots.forEach((q, i) => { q.i = i; const m = ids.has(q.o.id) ? obj.make(q.o.id, i, q.sz) : obj.media(q.o, i, q.sz * .82); q.g = m; S.add(m); });
  berths.forEach(b => { if (!ids.has(b.userData.id)) return; const m = obj.make(b.userData.id, 900, 13.5); b.userData.m = m; m.position.copy(b.position); S.add(m); });

  /* 甲板上的漆字：片名印在對接座前，路段名印在走道中央 */
  {
    const CW = 512, CH = 96, c = A.canvas(CW * 2, CH * 20), x = c.getContext('2d'); x.fillStyle = '#fff'; x.textBaseline = 'middle'; x.textAlign = 'center';
    slots.forEach((q, i) => { let t = q.o.k === 'f' ? (A.splitFilm(q.o.t)[0] || q.o.t) : A.mainTitle(q.o.t), f = 46; do x.font = `700 ${f}px "Noto Sans TC",sans-serif`; while (x.measureText(t).width > CW - 24 && --f > 20); x.fillText(t, (i % 2 + .5) * CW, (Math.floor(i / 2) + .5) * CH, CW - 16); });
    const tx = new THREE.CanvasTexture(c); tx.flipY = false; tx.anisotropy = 8; tx.generateMipmaps = true; tx.minFilter = THREE.LinearMipmapLinearFilter; const mk = (t, o) => { const m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, fog: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }); const a = texture(t, uv()).r, s = texture(X.TEX.st, positionGeometry.xy.mul(o.sc)).toVar(); m.colorNode = w.fog(vec3(.72, .66, .55).mul(s.r.mul(.6).add(.55)).mul(vec3(1, .80, .60)).mul(o.k)); m.opacityNode = a.mul(smoothstep(.30, .52, s.b.add(s.g.mul(.35)))).mul(.92); return m; };
    const ps = [], us = [], ix = [], quad = (m, wd, hh, u0, v0, u1, v1) => { const b = ps.length / 3; [[-1, 1, u0, v0], [1, 1, u1, v0], [-1, -1, u0, v1], [1, -1, u1, v1]].forEach(([a, b2, u, v]) => { const p = V3(a * wd / 2, b2 * hh / 2, 0).applyMatrix4(m); ps.push(p.x, p.y, p.z); us.push(u, v); }); ix.push(b, b + 2, b + 1, b + 1, b + 2, b + 3); };
    slots.forEach((q, i) => { const cx = i % 2, cy = Math.floor(i / 2); quad(seat(q.deg, 0, .008, q.s * 1.52, q.s < 0 ? 0 : PI).multiply(M4().makeRotationX(-PI / 2)), 2.3, .43, cx / 2, cy / 20, (cx + 1) / 2, (cy + 1) / 20); });
    const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(ps, 3)); ge.setAttribute('uv', new THREE.Float32BufferAttribute(us, 2)); ge.setIndex(ix); const pm = new THREE.Mesh(ge, mk(tx, { sc: .5, k: .52 })); pm.frustumCulled = false; pm.renderOrder = 2; S.add(pm);
    const c2 = A.canvas(1024, 768), y = c2.getContext('2d'); y.fillStyle = '#fff'; y.textAlign = 'center'; y.textBaseline = 'middle'; y.font = '700 190px "Noto Sans TC",sans-serif'; ['入門', '進階', '深入'].forEach((t, i) => { y.fillText(t, 512, i * 256 + 128); y.fillRect(150, i * 256 + 20, 724, 6); y.fillRect(150, i * 256 + 232, 724, 6); }); const t2 = new THREE.CanvasTexture(c2); t2.flipY = false; t2.anisotropy = 8; t2.generateMipmaps = true; t2.minFilter = THREE.LinearMipmapLinearFilter;
    ps.length = us.length = ix.length = 0; marks.forEach(([d, t], i) => quad(seat(d, 0, .010, 0, -PI / 2).multiply(M4().makeRotationX(-PI / 2)), 3.4, .85, 0, i / 3, 1, (i + 1) / 3)); const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(ps, 3)); g2.setAttribute('uv', new THREE.Float32BufferAttribute(us, 2)); g2.setIndex(ix); const mm = new THREE.Mesh(g2, mk(t2, { sc: .4, k: .50 })); mm.frustumCulled = false; mm.renderOrder = 2; S.add(mm);
  }
  { // 月台的發車看板停在最後一次翻動
    const c = A.canvas(1024, 272), x = c.getContext('2d'); x.fillStyle = '#e9dcc0'; x.textBaseline = 'middle'; x.font = '700 50px "Noto Sans TC",sans-serif'; [['1984', '往 昨天', '已離站'], ['2001', '往 木星', '已離站'], ['2049', '往 海牆', '延誤'], ['----', '往 明天', '未定']].forEach((t, i) => { const y = 34 + i * 68; x.fillText(t[0], 30, y); x.fillText(t[1], 330, y); x.fillStyle = i > 1 ? '#e8563f' : '#e9dcc0'; x.fillText(t[2], 760, y); x.fillStyle = '#e9dcc0'; }); x.clearRect(0, 32, 1024, 3); [100, 168, 236].forEach(y => x.clearRect(0, y, 1024, 3));
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, fog: false, toneMapped: false }); const q = texture(t, uv()); m.colorNode = w.fog(q.rgb.mul(.42)); m.opacityNode = q.a; const b = new THREE.Mesh(new THREE.PlaneGeometry(2.92, .775), m); b.applyMatrix4(seat(6, 0, 0, -2.35).multiply(M4().makeTranslation(1.45, 2.888, -1.592))); b.renderOrder = 2; S.add(b);
  }
  S.add(motes(X, w, COARSE ? 500 : 1400));

  /* 鏡頭：從環外看見整座船塢，俯衝進去，貼著內壁走一整圈 */
  const KEY = [[0, -40, -25, 60, 14, 40, -8, 58, 0], [.045, -28, -5, 33, 2, 26, -8, 60, .06], [.085, -17, 9.5, 13, 6, 5, -3, 62, .14], [.115, -8, 2.9, 1.2, 7, 1.9, -2.6, 58, 0], [.140, 0, 1.75, .9, 7.4, 1.5, -2.9, 52, 0]];
  { const first = slots[0].deg, last = slots[N - 1].deg, a0 = .165, a1 = .905; for (let i = 0; i < N; i += 1) { const q = slots[i], k = a0 + (a1 - a0) * (q.deg - first) / (last - first), near = i % 2; KEY.push([k, q.deg - (q.big ? 7.2 : 5.2), q.big ? 1.15 : 1.9 + .45 * Math.sin(i * 1.1), -q.s * (q.big ? 1.2 : .8), q.deg + .3, q.big ? 2.75 : 1.85, q.s * (q.big ? 3.3 : 2.5), q.big ? 58 : 50, -q.s * .035]); } KEY.push([.935, 303.5, 1.9, .9, 311.5, 1.7, -3.2, 52, 0], [.965, 316, 5.2, 3.6, 326, 16, -4, 62, .06], [1, 322, 15, 9, 338, 25, -22, 66, .10]); }
  const TR = KEY.map(k => { const p = at(k[1], k[2], k[3]), q = at(k[4], k[5], k[6]), u = upAt(k[1]); return [k[0], p.x, p.y, p.z, q.x, q.y, q.z, k[7], k[8], u.x, u.y]; });
  function pose(u, o) {
    let i = 0; while (i < TR.length - 2 && u > TR[i + 1][0]) i++; const a = TR[i], b = TR[i + 1], p = TR[Math.max(0, i - 1)], n = TR[Math.min(TR.length - 1, i + 2)], h = b[0] - a[0], t0 = clampN((u - a[0]) / h, 0, 1), t = u > .16 && u < .91 ? t0 + (t0 * t0 * (3 - 2 * t0) - t0) * .7 : t0, t2 = t * t, t3 = t2 * t, r = [];
    for (let k = 1; k < 11; k++) { const ma = p === a ? b[k] - a[k] : (b[k] - p[k]) / (b[0] - p[0]) * h, mb = n === b ? b[k] - a[k] : (n[k] - a[k]) / (n[0] - a[0]) * h; r[k] = (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * ma + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * mb; }
    o.p.set(r[1], r[2], r[3]); o.q.set(r[4], r[5], r[6]); o.fov = r[7]; o.roll = r[8]; (o.up ||= V3()).set(r[9], r[10], 0).normalize(); return o;
  }

  const v0 = V3(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), YA = V3(0, 1, 0);
  function tick(t, cam, sel, dt) {
    const E = event(dt, !!sel || RM), rush = E.on ? Math.sin(Math.PI * clampN(E.k, 0, 1)) : 0, v = RM ? 0 : .055 * (1 + 7 * rush); ang += dt * v; spin += dt * (RM ? 0 : 1 + 6 * rush); w.turn(ang);
    dome.position.copy(cam.position); U.day.value = 0; U.lines.value = 1; U.logo.value = 0; U.hell.value = 0; U.sp.value.w = 0;
    berths.forEach((b, i) => { b.rotation.z = spin * .035 * b.userData.s + i; const m = b.userData.m; if (m) m.quaternion.setFromAxisAngle(v0.set(0, .94, .34).normalize(), spin * .055 * b.userData.s + i * 1.3 + 2.4); });
    slots.forEach(q => { const d = q.p.distanceTo(cam.position); const on = sel === q.o.id, sym = ids.has(q.o.id); q.lift = (q.lift || 0) + ((on ? 1 : 0) - (q.lift || 0)) * (1 - Math.exp(-dt * 3)); q.g.visible = d < 62 && (!on || sym); if (!q.g.visible) return; q.g.position.copy(q.p).addScaledVector(q.up, Math.sin(t * .6 + q.ph) * .045 * (RM ? 0 : 1) + q.lift * q.sz * .62).addScaledVector(q.n, -q.lift * q.sz * .25); qa.setFromRotationMatrix(q.seat); qb.setFromAxisAngle(YA, (RM ? .25 : Math.sin(t * .23 + q.ph) * (ids.has(q.o.id) ? .55 : .28)) + .12); q.g.quaternion.copy(qa).multiply(qb); if (d < (q.big ? 20 : 13)) q.g.userData.near?.(); });
  }
  const ray3 = new THREE.Ray();
  function pick(ray) { let b = null; for (const q of slots) { const t = v0.copy(q.p).sub(ray.origin).dot(ray.direction); if (t < .4 || t > 26) continue; const e = v0.copy(ray.origin).addScaledVector(ray.direction, t).distanceTo(q.p); if (e < q.sz * .55 && (!b || t < b.t)) b = { t, id: q.o.id, q }; } return b?.id; }
  const REC = new Map(slots.map(q => [q.o.id, { type: q.o.k === 'b' ? 'book' : 'film', w: 8, i: q.i, p: q.p, n: q.n, up: q.up, o: q.o, q, sym: obj.pack[q.o.id] }]));
  const uOf = id => { const q = REC.get(id).q, o = { p: V3(), q: V3() }; let b = 0, d = 1e9; for (let i = 0; i <= 500; i++) { pose(i / 500, o); const e = o.p.distanceToSquared(q.p); if (e < d) { d = e; b = i / 500; } } return b; };
  const lvAt = u => { pose(u, tmpO); const a = tmpO.p, dg = (Math.atan2(a.x, R0 - a.y) / D2R + 360) % 360; let b = null; if (u < .12) return null; for (const q of slots) if (!b || Math.abs(q.deg - dg - 2) < Math.abs(b.deg - dg - 2)) b = q; return b && `${LV[b.o.l]}　${b.o.scene.name}`; }, tmpO = { p: V3(), q: V3() };
  return { id: 8, turnTo: a => { ang = a; }, event, KEY, scene: S, pose, tick, pick, REC, uHov, uOf, lvAt, slots, dome, exp: 2.15, w, arrive: 0, sky, objPack: obj.pack };
}

/* 浮塵：以鏡頭為中心循環的微粒 */
export function motes(X, w, N, o = {}) {
  const box = float(o.box || 16), h = i => hash(instanceIndex.add(uint(i * 7919 + 5))), m = new THREE.SpriteNodeMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
  const q = vec3(h(1), h(2), h(3)).mul(box).add(vec3(X.U.t.mul(.10), X.U.t.mul(.05), X.U.t.mul(.07)).mul(h(4).add(.4))), P = mod(q.sub(cameraPosition).add(box.mul(.5)), box).sub(box.mul(.5)).add(cameraPosition).toVar(); m.positionNode = P; m.scaleNode = pow(h(6), 4).mul(.018).add(.0035);
  const d = length(P.sub(cameraPosition)); m.colorNode = Fn(() => vec4(mix(vec3(1, .55, .24), vec3(.8, .9, 1), step(.7, h(9))).mul(pow(sin(X.U.t.mul(h(7).mul(3).add(1)).add(h(8).mul(6.28))).mul(.5).add(.5), 6).mul(2.4).add(.5)).mul(smoothstep(.5, .05, length(uv().sub(.5)))).mul(smoothstep(.4, 2, d)).mul(smoothstep(8, 4, d)).mul(.16), 1))(); const s = new THREE.Sprite(m); s.count = N; s.frustumCulled = false; s.renderOrder = 8; return s;
}
