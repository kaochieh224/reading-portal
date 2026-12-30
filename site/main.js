import * as THREE from 'three/webgpu';
import { texture as texN, uniform } from 'three/tsl';
import { bloom as bloomN } from 'three/addons/tsl/display/BloomNode.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as X from './mats.js';
import * as A from './art.js';
import { initUI } from './ui.js';

const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, COARSE = matchMedia('(pointer: coarse)').matches, QS = new URLSearchParams(location.search);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (x, a, b) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const ui = initUI({ RM }), U = X.U; ui.progress(.02, '讀取清單');

/* ---------- 資料 ---------- */
const j = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); });
const [rows, meta] = await Promise.all([j('data.json'), j('assets/meta.json')]);
const THEMES = rows[0].themes, ITEMS = rows.slice(1), BY = new Map(ITEMS.map(o => [o.id, o]));
const books = ITEMS.filter(o => o.k === 'b'), films = ITEMS.filter(o => o.k === 'f'), docs = ITEMS.filter(o => o.k === 'd'); ui.setData({ ITEMS, THEMES, books, films, docs, IM: {} });

/* ---------- 渲染器：WebGPU，不支援時退回 WebGL2 ---------- */
let W = innerWidth, H = innerHeight, DPR = Math.min(devicePixelRatio || 1, COARSE ? 1.25 : 1.5);
const renderer = new THREE.WebGPURenderer({ canvas: ui.canvas, antialias: false, powerPreference: 'high-performance', forceWebGL: QS.has('webgl') }); await renderer.init();
const GPU = !!renderer.backend.isWebGPUBackend; document.documentElement.dataset.gpu = GPU ? 'webgpu' : 'webgl2';
const Q = QS.has('q') ? +QS.get('q') : !GPU || COARSE ? 0 : 2; // 畫質：0 省電、1 標準、2 高
renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); renderer.toneMapping = THREE.NoToneMapping;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(45, W / H, .1, 2400);
const Z = { nave0: -17, dz: 7.2, logo: -66, film0: -92, film1: -170, spark: -186, rot: -208 };
const G = { gate: new THREE.Group(), nave: new THREE.Group(), film: new THREE.Group(), rot: new THREE.Group() }; Object.values(G).forEach(g => scene.add(g));
const tex = (img, o = {}) => { const t = new THREE.CanvasTexture(img); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; Object.assign(t, o); return t; };

/* ---------- 載入模型、光照與貼圖 ---------- */
const LM = { gate: 'ADY', shelf: 'AD', arch: 'AD', stele: 'ADY', rose: 'AD', lantern: 'ADY', camp: 'ADY', scaffold: 'ADY' }, IL = new THREE.TextureLoader(), gl = new GLTFLoader(), M = {}; let done = 0; const tick = p => { done++; ui.progress(.05 + .5 * done / 44, '載入場景'); return p; };
const maxT = renderer.backend.isWebGPUBackend ? 8192 : renderer.getContext().getParameter(3379);
const img = async (u, o = {}) => { let t = await IL.loadAsync('assets/' + u); if (t.image.width > maxT) { const c = A.canvas(maxT, Math.round(t.image.height * maxT / t.image.width)); c.getContext('2d').drawImage(t.image, 0, 0, c.width, c.height); t = new THREE.CanvasTexture(c); } t.flipY = false; t.anisotropy = 8; t.colorSpace = THREE.NoColorSpace; Object.assign(t, o); return tick(t); }, RP = { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping };
const model = n => j(`assets/${n}.json`).then(o => gl.parseAsync(Uint8Array.from(atob(o.glb), c => c.charCodeAt(0)).buffer, '')).then(g => { const s = tick(g).scene; s.updateMatrixWorld(true); return s; });
const SK = { wrapS: THREE.RepeatWrapping }, [tg, tgn, tl, tll, tst, tstn, dk, dy, flA, flD, flY, nzT] = await Promise.all([img('ground.jpg', { ...RP, colorSpace: THREE.SRGBColorSpace }), img('ground_n.jpg', RP), img('logo.png', { colorSpace: THREE.SRGBColorSpace }), img('logo_line.png'), img('stone.jpg', RP), img('stone_n.jpg', RP), img('sky_dk.jpg', SK), img('sky_dy.jpg', SK), img('floor_A.jpg'), img('floor_D.jpg'), img('floor_Y.jpg'), img('noise.jpg', RP), ...Object.keys(LM).map(async n => { const [g, ...t] = await Promise.all([model(n), ...[...LM[n]].map(k => img(`${n}_${k}.jpg`))]); M[n] = { g }; [...LM[n]].forEach((k, i) => M[n][k] = t[i]); }), model('book').then(g => M.book = g), model('dvd').then(g => M.dvd = g)]);
ui.progress(.58, '排版封面與畫格');
const ALLT = [...new Set(ITEMS.map(o => o.t + (o.a || '')).join('') + '接著看讀書電影紀錄片→')].join('');
await Promise.race([Promise.all(['700 40px "Noto Sans TC"', '400 20px "Noto Sans TC"', '700 40px "Noto Serif TC"'].map(f => document.fonts.load(f, ALLT))).catch(() => { }), new Promise(r => setTimeout(r, 7000))]);
X.setTex({ surf: tst, st: tst, stn: tstn, g: tg, gn: tgn, logo: tl, logoLine: tll, dk, dy, flA, flD, flY, nz: nzT }); X.setScale({ dk: meta.sky.dk, dy: meta.sky.dy, flA: meta.floor.A, flD: meta.floor.D, flY: meta.floor.Y });

const T = (x, y, z) => new THREE.Matrix4().makeTranslation(x, y, z), RY = a => new THREE.Matrix4().makeRotationY(a), quat = e => new THREE.Quaternion().setFromEuler(e), RO = (x, y, z) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(x, y, z, 'YXZ'));
function place(name, group, mats, o = {}) { // 依材質拆開並實例化；iPh 是漂浮相位、iR 是 Y 軸朝向
  const mm = M[name], iR = new Float32Array(mats.length * 2); mats.forEach((q, i) => { const e = q.elements, a = Math.atan2(-e[2], e[0]); iR[i * 2] = Math.cos(a); iR[i * 2 + 1] = Math.sin(a); });
  mm.g.traverse(m => {
    if (!m.isMesh) return; const geo = m.geometry.clone().applyMatrix4(m.matrixWorld), mn = m.material.name.replace(/\.\d+$/, ''); const mat = mn === 'lamp' ? X.lineMat({ bob: !!o.ph, warm: o.warm, gain: o.gain }) : X.stoneMat({ mn, A: mm.A, D: mm.D, Y: mm.Y, k: meta[name], bob: !!o.ph, ...o });
    geo.setAttribute('iR', new THREE.InstancedBufferAttribute(iR, 2)); if (o.ph) geo.setAttribute('iPh', new THREE.InstancedBufferAttribute(new Float32Array(o.ph), 1)); const im = new THREE.InstancedMesh(geo, mat, mats.length); mats.forEach((q, i) => im.setMatrixAt(i, q)); im.frustumCulled = false; im.name = name + ':' + mn; group.add(im);
  });
}
const chevron = (w, h, t) => { const k = Math.hypot(w, h) / w, H2 = h + t * k, w2 = w * H2 / h, s = new THREE.Shape([[-w2, 0], [0, H2], [w2, 0], [w, 0], [0, h], [-w, 0]].map(p => new THREE.Vector2(...p))); return new THREE.ExtrudeGeometry(s, { depth: .08, bevelEnabled: false }); };

/* ---------- 天空、沙漠 ---------- */
const aq = X.auroraQuad(), dome = new THREE.Mesh(new THREE.SphereGeometry(1000, 48, 32), X.skyMat()); dome.renderOrder = -10; dome.frustumCulled = false; scene.add(dome);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(1900, 1900), X.groundMat(Q > 1)); ground.rotation.x = -Math.PI / 2; ground.position.z = -90; scene.add(ground); const RF = ground.material.userData.rf; if (RF) ground.add(RF.target), RF.target.rotation.set(0, 0, 0);
/* ---------- 巨門 ---------- */
place('gate', G.gate, [T(0, 0, 0)], { gA: .15, gain: .62, rim: .5 });
place('scaffold', G.gate, [T(9.2, 0, 4.6)], { warm: 1, gA: 1, gain: 4 }); G.camp = new THREE.Group(); scene.add(G.camp);
place('camp', G.camp, [T(-9.6, 0, 20).multiply(RY(.55))], { warm: 1, gA: 1, gain: 4 });
place('lantern', G.camp, Array.from({ length: 16 }, (_, i) => { const k = i >> 1, s = i % 2 ? 1 : -1; return T(s * (2.75 + .25 * Math.sin(k * 2.3 + s)), 0, 45 - k * 5.4 + s * .7).multiply(RY((s < 0 ? 0 : Math.PI) + .5 * Math.sin(k * 1.9 + s))); }), { warm: 1, gA: .8, gain: 5 });
const spark = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), X.sparkMat(U.spark = uniform(1))); spark.renderOrder = 7; spark.frustumCulled = false; scene.add(spark);

/* ---------- 書閣：14 座漂浮書架 ---------- */
const ALC = ['設計', '設計', '設計', '藝術與美學', '藝術與美學', '藝術與美學', '人文社科', '人文社科', '人文社科', '文學小說', '文學小說', '文學小說', '創作與職涯', '自我成長與人生'];
const SH_ = ALC.map((n, i) => { const k = i >> 1, side = i % 2 ? -1 : 1, z = Z.nave0 - Z.dz * k, a = .56, th = Math.atan2(-side * Math.cos(a), Math.sin(a)), y = 5.75 + .45 * Math.sin(k * 2.1 + side * 1.3), m = T(side * (6.9 + .4 * Math.sin(k * 1.7)), y, z).multiply(RY(th)).multiply(RO(.02 * Math.sin(i * 3.1), 0, .035 * Math.sin(i * 1.9))); return { n, side, z, m, nrm: V3(0, 0, 1).transformDirection(m), ph: i * 1.37 }; });
place('shelf', G.nave, SH_.map(s => s.m), { ph: SH_.map(s => s.ph), warm: 1, gA: .40, gain: 1.7, wash: 1, rim: .35 });
place('arch', G.nave, Array.from({ length: 6 }, (_, k) => T(0, 0, -13.2 - Z.dz * k)), { gA: .10, gain: .5, wash: 1, rim: .6 });
{ // 山牆上的類別名
  const c = A.canvas(1024, 14 * 128), g = c.getContext('2d'); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 74px "Noto Sans TC",sans-serif'; ALC.forEach((n, i) => g.fillText(n, 512, i * 128 + 66)); const t = tex(c);
  ALC.forEach((n, i) => { const p = new THREE.PlaneGeometry(2.56, .32), uv = p.attributes.uv; for (let q = 0; q < 4; q++) uv.setY(q, (i + 1 - uv.getY(q)) / 14); p.setAttribute('iPh', new THREE.BufferAttribute(new Float32Array(4).fill(SH_[i].ph), 1)); p.applyMatrix4(SH_[i].m.clone().multiply(T(0, 2.65, .012))); const m = new THREE.MeshBasicNodeMaterial({ map: t, transparent: true, depthWrite: false, fog: false }); m.color.set('#c9a063'); m.positionNode = X.bobPos(); const o = new THREE.Mesh(p, m); o.renderOrder = 2; G.nave.add(o); });
}
/* 書的擺放：平放展示與立放穿插，另有幾本離開書架漂在旁邊 */
const REC = new Map(), LAY = [], alcItems = ALC.map(() => []);
{
  const byC = {}; books.forEach(b => (byC[b.c] ||= []).push(b)); const slots = {}; ALC.forEach((c, i) => (slots[c] ||= []).push(i));
  for (const c in byC) byC[c].forEach((b, i) => alcItems[slots[c][i % slots[c].length]].push(b));
  const FL = [-2.175, -.725, .725], dim = b => { const q = A.rng(A.hash((b?.t || b?.f) + 'dim')); return { b: b?.t ? b : null, h: .84 + q() * .24, w: .84 + q() * .14, t: b?.t ? .52 + q() * .55 : .35 + q() * .7 }; }; let fi = 0; const fill = () => ({ ...dim({ f: 'x' + fi++ }), h: .70 + A.rng(fi * 7)() * .30 });
  alcItems.forEach((list, ai) => {
    const rr = A.rng(ai * 97 + 5), NL = list.length > 10 ? 4 : 2, loose = list.slice(-NL); list = list.slice(0, -NL);
    loose.forEach((b, i) => { const s = i % 2 ? 1 : -1, y = -1.7 + i * (4.2 / NL) + rr() * .5; LAY.push({ ...dim(b), ai, ph: ai * 1.37 + 2 + i * 1.9, free: 1, M: T(s * (3.55 + rr() * .7), y, .35 + rr() * 1.0).multiply(RO(-.12 + rr() * .3, -s * (.1 + rr() * .5), (rr() - .5) * .5)) }); });
    const cells = [[], [], [], [], [], []], ORDER = [2, 3, 0, 1, 4, 5]; list.forEach((b, i) => cells[ORDER[i % 6]].push(b));
    cells.forEach((cell, ci) => { // 有名字的書站在前排；其餘是沒有燙字的舊冊，補滿層架
      const r = A.rng(ai * 31 + ci), x0 = ci % 2 ? .05 : -2.29, wide = 2.24, y0 = FL[ci >> 1], d = cell.map(dim), put = (q, x, y, z, e, o = {}) => LAY.push({ ...q, ai, ph: ai * 1.37, y0, M: T(x, y, z).multiply(RO(...e)), ...o });
      const face = r() < .52 && d.length ? d.splice(Math.floor(r() * d.length), 1)[0] : null, row = [...d]; let used = row.reduce((s, q) => s + q.t * .24 + .008, 0) + (face ? face.w * .82 + .14 : 0); const stack = r() < .40; if (stack) used += 1.02; const cap = wide - .05 - (r() < .5 ? .28 : .08);
      while (used < cap - .16) { const q = fill(); row.splice(Math.floor(r() * (row.length + 1)), 0, q); used += q.t * .24 + .008; }
      let x = x0 + .02; const seq = row.map(q => ({ q })); if (face) seq.splice(Math.floor(r() * (seq.length + 1)), 0, { face }); if (stack) seq[r() < .5 ? 'push' : 'unshift']({ stack: 1 });
      seq.forEach((e, k) => {
        if (e.face) { const q = e.face, a = .13; put(q, x + .07 + q.w * .41, y0 + 1.15 * q.h / 2 * Math.cos(a) + .12 * q.t * Math.sin(a) + .004, .02, [-a, 0, 0]); x += q.w * .82 + .14; }
        else if (e.stack) { let y = y0; const n = 2 + Math.floor(r() * 4); for (let i = 0; i < n; i++) { const q = fill(), th = q.t * .24; q.w *= .94; put(q, x + .50 + (r() - .5) * .05, y + th / 2 + .003, -.10 + (r() - .5) * .05, [0, 0, 0], { M: T(x + .50 + (r() - .5) * .05, y + th / 2 + .003, -.12).multiply(RY((r() - .5) * .22)).multiply(RO(Math.PI / 2, 0, Math.PI / 2)) }); y += th + .003; } x += 1.02; }
        else { const q = e.q, th = q.t * .24, last = k === seq.length - 1 && !stack, ln = last ? -.13 : (r() - .5) * .012; put(q, x + th / 2 + (last ? .09 : 0), y0 + 1.15 * q.h / 2 + (last ? .006 : 0) + .003, .30 - .41 * q.w - r() * .05, [0, Math.PI / 2, 0], { M: T(x + th / 2 + (last ? .09 : 0), y0 + 1.15 * q.h / 2 + (last ? .008 : 0) + .003, .28 - .41 * q.w - (q.b ? 0 : r() * .10)).multiply(new THREE.Matrix4().makeRotationZ(last ? .13 : ln)).multiply(RY(Math.PI / 2)) }); x += th + .008; }
      });
    });
  });
}
LAY.sort((a, b) => !a.b - !b.b); const NBK = LAY.filter(q => q.b).length;
const NB = LAY.length, bookMats = [], TS = COARSE ? .5 : 1, FC = 22, FW = 186 * TS, FH = 260 * TS, SC = 42, SW = 97 * TS, SH = 456 * TS;
const NT = NBK + 24, cvF = A.canvas(FC * FW, Math.ceil(NT / FC) * FH), gF = cvF.getContext('2d'), cvS = A.canvas(SC * SW, Math.ceil(NT / SC) * SH), gS = cvS.getContext('2d');
const IB = new Float32Array(NB * 20), ib = new THREE.InstancedInterleavedBuffer(IB, 20), PLAIN = Array.from({ length: 24 }, (_, i) => { const n = NBK + i, bg = A.plainCloth(i); A.drawPlain(gF, n % FC * FW, Math.floor(n / FC) * FH, FW, FH, bg, 0, i); A.drawPlain(gS, n % SC * SW, Math.floor(n / SC) * SH, SW, SH, bg, 1, i); return bg; });
LAY.forEach((q, i) => {
  const n = q.b ? i : NBK + (i * 7) % 24, bg = q.b ? A.coverStyle(q.b).bg : PLAIN[n - NBK]; if (q.b) { A.drawCover(gF, n % FC * FW, Math.floor(n / FC) * FH, FW, FH, q.b); A.drawSpine(gS, n % SC * SW, Math.floor(n / SC) * SH, SW, SH, q.b); } const s = SH_[q.ai], c = new THREE.Color(bg), rn = A.rng(i + 9);
  IB.set([n % FC * FW / cvF.width, Math.floor(n / FC) * FH / cvF.height, FW / cvF.width, FH / cvF.height, n % SC * SW / cvS.width, Math.floor(n / SC) * SH / cvS.height, SW / cvS.width, SH / cvS.height, c.r, c.g, c.b, i, s.nrm.x, s.nrm.y, s.nrm.z, q.ph, q.free ? 0 : 1, 0, rn(), rn()], i * 20);
  const m = s.m.clone().multiply(q.M).multiply(new THREE.Matrix4().makeScale(q.w, q.h, q.t)); bookMats.push(m); if (q.b) REC.set(q.b.id, { type: 'book', i, p: V3(0, 0, 0).applyMatrix4(m), n: s.nrm, side: s.side, ph: q.ph, o: q.b, lay: q });
});
const texF = tex(cvF), texS = tex(cvS), uHovB = uniform(-1); let coverMesh; const bookMeshes = [];
M.book.traverse(m => {
  if (!m.isMesh || m.name.startsWith('open')) return; const part = m.name.includes('cover') ? 0 : m.name.includes('pages') ? 1 : 2, geo = m.geometry.clone().applyMatrix4(m.matrixWorld);
  for (const [n, o, s] of [['iF', 0, 4], ['iS', 4, 4], ['iB', 8, 4], ['iN', 12, 3], ['iPh', 15, 1], ['iC', 16, 4]]) geo.setAttribute(n, new THREE.InterleavedBufferAttribute(ib, s, o));
  const im = new THREE.InstancedMesh(geo, X.bookMat(part, texF, texS, uHovB), NB); bookMats.forEach((q, i) => im.setMatrixAt(i, q)); im.frustumCulled = false; im.computeBoundingSphere(); G.nave.add(im); bookMeshes.push(im); if (part === 0) coverMesh = im;
});
const setBook = (i, m) => bookMeshes.forEach(b => { b.setMatrixAt(i, m); b.instanceMatrix.needsUpdate = true; });

/* ---------- 頭頂：巨大的彩繪玻璃（SCCD Logomark） ---------- */
{
  const g = new THREE.Group(); g.position.set(...X.LOGO.c); g.rotation.x = Math.PI / 4; const S = X.LOGO.R * 2 * 1.04, pg = new THREE.PlaneGeometry(S, S), u = pg.attributes.uv; for (let i = 0; i < 4; i++) u.setY(i, 1 - u.getY(i)); // 正面朝向走道與地面
  for (let i = 5; i >= 0; i--) { const m = new THREE.Mesh(pg, X.logoMat(i)); m.position.z = -i * .10; g.add(m); }
  place('rose', g, [new THREE.Matrix4()], { gA: .10, gain: 1.6, wash: 0, rim: .8 }); G.nave.add(g); G.logo = g;
}
ui.progress(.74, '佈置膠卷');

/* ---------- 電影：膠卷長廊 ---------- */
const genre = {}; films.forEach(f => genre[f.c] = (genre[f.c] || 0) + 1);
const ordered = films.slice().sort((a, b) => genre[b.c] - genre[a.c] || (a.c < b.c ? -1 : a.c > b.c ? 1 : 0)), NF = ordered.length;
const GC = 20, GW = 204, GH = 116, gs = COARSE ? .6 : 1, cvP = A.canvas(GC * GW * gs, Math.ceil(NF / GC) * GH * gs), gP = cvP.getContext('2d'); ordered.forEach((o, i) => A.drawFrame(gP, i % GC * GW * gs, Math.floor(i / GC) * GH * gs, GW * gs, GH * gs, o));
const texP = tex(cvP), uHovF = uniform(-1), uSelF = uniform(-1), filmM = X.filmMat(texP, [GC, Math.ceil(NF / GC)], NF, uHovF, uSelF);
const axis = z => { const t = Z.film0 - z, e = smooth(0, 14, t) * smooth(78, 62, t); return V3(Math.sin(t * .105) * 3.1 * e, 5.4 + Math.sin(t * .071 + .6) * .9 * e - .4 * (1 - e), z); };
const strips = [], NS = 10, PER = Math.ceil(NF / NS), FL = 1.92, HS = 1.34;
for (let s = 0; s < NS; s++) {
  const SEG = 6, side = s < 5 ? -1 : 1, row = s % 5, base = s * PER, cnt = Math.min(PER, NF - base), n = cnt * SEG, pos = [], uv = [], aS = [], aB = [], ix = [];
  const at = t => { const z = Z.film0 - 1.5 - t, a = axis(z), ang = (row - 1.7) * .36 + Math.sin(t * .10 + row * 1.3 + side) * .10, R = 3.9 + .55 * Math.sin(t * .13 + row * 2.1 + side * 1.7), p = V3(a.x + side * Math.cos(ang) * R, Math.max(1.1, a.y + Math.sin(ang) * R * 1.12), z), nrm = a.clone().sub(p); nrm.z = 0; nrm.normalize(); const up = V3(0, 1, 0).addScaledVector(nrm, -nrm.y).normalize(); up.applyAxisAngle(V3(0, 0, 1), Math.sin(t * .17 + row * 1.9) * .16 * side); return { p, up, nrm }; };
  for (let i = 0; i <= n; i++) { const { p, up } = at(i / SEG * FL); for (const v of [0, 1]) { const q = p.clone().addScaledVector(up, (v - .5) * HS); pos.push(q.x, q.y, q.z); uv.push(0, v); aS.push(side < 0 ? i / SEG : cnt - i / SEG); aB.push(base); } if (i < n) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('aS', new THREE.Float32BufferAttribute(aS, 1)); g.setAttribute('aBase', new THREE.Float32BufferAttribute(aB, 1)); g.setIndex(ix); g.computeVertexNormals();
  const m = new THREE.Mesh(g, filmM); m.userData = { base, cnt, side }; G.film.add(m); strips.push(m);
  for (let f = 0; f < cnt; f++) { const u = side < 0 ? f + .5 : cnt - f - .5, { p, nrm } = at(u * FL); REC.set(ordered[base + f].id, { type: 'film', i: base + f, p, n: nrm, o: ordered[base + f] }); }
}

/* ---------- 紀錄片：白日沙漠裡的一圈石碑 ---------- */
const WA = Math.PI * 2 / 20, cvD = A.canvas(4 * 512, 5 * 288), gD = cvD.getContext('2d'), texD = tex(cvD), uHovD = uniform(-1), uSelD = uniform(-1); let screenMesh;
{
  docs.forEach((d, i) => A.drawFrame(gD, i % 4 * 512, Math.floor(i / 4) * 288, 512, 288, d, true));
  const ms = docs.map((_, i) => T(0, 0, Z.rot).multiply(RY(-Math.PI / 2 + (i + 1) * WA)).multiply(T(13.2 + .5 * Math.sin(i * 2.3), 2.85 + .42 * Math.sin(i * 1.7), 0)).multiply(RO(0, -Math.PI / 2, .02 * Math.sin(i * 2.9)))), ph = docs.map((_, i) => i * 1.9); place('stele', G.rot, ms, { ph, gA: .025, gain: .8 });
  const g = new THREE.PlaneGeometry(3.4, 1.91); g.setAttribute('iPh', new THREE.InstancedBufferAttribute(new Float32Array(ph), 1)); g.setAttribute('iId', new THREE.InstancedBufferAttribute(new Float32Array(ph.map((_, i) => i)), 1)); screenMesh = new THREE.InstancedMesh(g, X.screenMat(texD, [4, 5], uHovD, uSelD), docs.length); ms.forEach((m, i) => screenMesh.setMatrixAt(i, m.clone().multiply(T(0, 0, .065)))); screenMesh.frustumCulled = false; screenMesh.computeBoundingSphere(); G.rot.add(screenMesh);
  docs.forEach((d, i) => REC.set(d.id, { type: 'doc', i, p: V3(0, 0, 0).applyMatrix4(ms[i]), n: V3(0, 0, 1).transformDirection(ms[i]), o: d }));
  place('camp', G.rot, [T(0, 0, Z.rot).multiply(RY(.55))], { warm: 1, gA: 1, gain: 4 });
}
/* ---------- 沙塵粒子（compute shader） ---------- */
if (!RM) { G.dust = X.dust(GPU ? (COARSE ? 16000 : 60000) : 9000); scene.add(G.dust.s); }

/* ---------- 飛出來的書與 DVD ---------- */
const HKEY = uniform(V3(0, 0, 0)), blank = tex(A.canvas(4, 4)), hm = (mode, base) => X.heroMat(mode, base, HKEY, blank);
const part = (root, name) => { let r; root.traverse(m => { if (m.isMesh && m.name.replace(/[.\s]/g, '') === name) r = m; }); if (!r) throw new Error('缺少零件 ' + name); const g = r.geometry.clone().applyMatrix4(r.matrixWorld); return g; };
const planeUV = (w, h) => { const g = new THREE.PlaneGeometry(w, h, 20, 1), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setY(i, 1 - u.getY(i)); return g; };
const hero = { book: new THREE.Group(), dvd: new THREE.Group(), t: 0, on: null }; scene.add(hero.book, hero.dvd);
const HB = (() => {
  const W2 = .82, H2 = 1.15, T2 = .24, b = .02, hx = -W2 / 2 + .085, bw = W2 / 2 - hx, g = hero.book, cl = hm(0, '#a00'), clothMats = [cl];
  const board = part(M.book, 'open_board'), pages = part(M.book, 'book_pages');
  const back = new THREE.Mesh(board, cl); back.position.set(hx, 0, -T2 / 2 + b); g.add(back);
  g.add(new THREE.Mesh(pages, hm(2, '#fff')));
  const sg = new THREE.BufferGeometry(), v = [], uv = [], ix = [], n = 24; const xs = -W2 / 2 + .035; for (let i = -1; i <= n + 1; i++) { const t = Math.PI / 2 - Math.PI * clamp(i, 0, n) / n; const x = i < 0 || i > n ? hx : xs - .035 * Math.abs(Math.cos(t)) ** .8, z = Math.sin(t) * T2 / 2; for (const y of [-.5, .5]) { v.push(x, y * H2, z); uv.push(.5 + z / T2, .5 - y); } } for (let i = 0; i < n + 2; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
  sg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); sg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); sg.setIndex(ix); sg.computeVertexNormals(); const sm = hm(1, '#fff'); g.add(new THREE.Mesh(sg, sm));
  const lid = new THREE.Group(); lid.position.set(hx, 0, T2 / 2); g.add(lid); const lb = new THREE.Mesh(board, cl); lid.add(lb);
  const cov = hm(1, '#fff'), cg = planeUV(W2, H2); const cp = new THREE.Mesh(cg, cov); cp.position.set(W2 / 2 - .085, 0, .0012); // 封面圖
  const cu = cg.attributes.uv, cx = cg.attributes.position; for (let i = 0; i < cu.count; i++) { const X = Math.max(cx.getX(i), -W2 / 2 + .085); cx.setX(i, X); cu.setX(i, X / W2 + .5); } lid.add(cp);
  const L = hm(1, '#fff'), R = hm(1, '#fff'), pg = planeUV(bw - .03, H2 - .045); const lp = new THREE.Mesh(pg, L); lp.rotation.y = Math.PI; lp.position.set(bw / 2 - .004, 0, -b - .0015); lid.add(lp);
  const rp = new THREE.Mesh(pg, R); rp.position.set(hx + bw / 2 - .006, 0, T2 / 2 - b + .0025); g.add(rp);
  const leaves = []; for (let i = 0; i < 6; i++) { const lg = new THREE.PlaneGeometry(bw - .03, H2 - .045, 24, 1); lg.translate((bw - .03) / 2, 0, 0); const lm = hm(0, '#efe8d8'), m = new THREE.Mesh(lg, lm); m.position.set(hx + .004, 0, T2 / 2 - b + .003 + i * .0008); g.add(m); leaves.push(m); }
  return { cl, sm, cov, L, R, rp, lid, leaves, hx, T2 };
})();
const HD = (() => {
  const g = hero.dvd, dark = hm(0, '#15161a'), hx = -.853 / 2 + .034; const add = (n, m, p = g) => { const o = new THREE.Mesh(part(M.dvd, 'dvd_' + n), m); p.add(o); return o; };
  add('tray_panel', dark); add('tray_rim', dark); add('traybed', dark); add('spine', dark); const lid = new THREE.Group(); lid.position.set(hx, 0, .046); g.add(lid); for (const n of ['lid_panel', 'lid_rim']) { const o = add(n, dark, lid); o.position.set(-hx, 0, -.046); }
  const cov = hm(1, '#fff'), sp = hm(1, '#fff'), ins = hm(1, '#fff'), cw = .853 / 2 - hx - .012; const cp = new THREE.Mesh(planeUV(cw, 1.17), cov); cp.position.set(cw / 2 + .004, 0, .0012); lid.add(cp);
  const s = new THREE.Mesh(planeUV(.064, 1.17), sp); s.rotation.y = -Math.PI / 2; s.position.set(-.4278, 0, 0); g.add(s); const ip = new THREE.Mesh(planeUV(cw - .03, 1.12), ins); ip.rotation.y = Math.PI; ip.position.set(cw / 2 + .004, 0, -.0115); lid.add(ip);
  const spin = new THREE.Group(); spin.position.set(.02, 0, .0205); g.add(spin); const dm = hm(1, '#fff'); const ring = new THREE.RingGeometry(.075, .372, 96, 1), u = ring.attributes.uv; for (let i = 0; i < u.count; i++) u.setY(i, 1 - u.getY(i)); const dp = new THREE.Mesh(ring, dm); dp.position.z = .0046; spin.add(dp); const d = add('disc', hm(0, '#c9ccd4'), spin); d.position.set(-.02, 0, -.0205); const hb = add('hub', dark); return { lid, cov, sp, ins, dm, spin };
})();
hero.book.visible = hero.dvd.visible = false;
const T1 = (c, old) => { if (old && old !== blank) setTimeout(() => old.dispose(), 400); return tex(c); };
async function coverCanvas(o, w, h) { const c = A.canvas(w, h), g = c.getContext('2d'); if (o.k === 'b') A.drawCover(g, 0, 0, w, h, o); else A.drawPoster(g, 0, 0, w, h, o); return c; }
// 右頁的書目可以直接點
let page = null; function drawR(o, rel, hi) { const c = A.drawPages(o, rel, 'R', null, hi); HB.R.userData.map = T1(c, HB.R.userData.map); page = { o, rel, hi, rows: c.rows }; }
async function dressHero(o, rel) {
  if (o.k === 'b') { const bg = A.coverStyle(o).bg; HB.cl.userData.base.set(bg); const cs = A.canvas(120, 560); A.drawSpine(cs.getContext('2d'), 0, 0, 120, 560, o); HB.sm.userData.map = T1(cs, HB.sm.userData.map); const cc = await coverCanvas(o, 730, 1024); HB.cov.userData.map = T1(cc, HB.cov.userData.map); HB.L.userData.map = T1(A.drawPages(o, rel, 'L', cc), HB.L.userData.map); drawR(o, rel, null); }
  else { const c = await coverCanvas(o, 720, 1070); HD.cov.userData.map = T1(c, HD.cov.userData.map); const s = A.canvas(60, 1100), g = s.getContext('2d'); A.drawDvdSpine(g, 60, 1100, o); HD.sp.userData.map = T1(s, HD.sp.userData.map); HD.dm.userData.map = T1(A.drawDisc(c, o), HD.dm.userData.map); HD.ins.userData.map = T1(A.drawInsert(c), HD.ins.userData.map); }
}

/* ---------- 鏡頭路徑：u → 位置、注視點、視角、側傾 ---------- */
const nz = k => Z.nave0 - Z.dz * k;
const KEY = [
  [0, 0, 2.1, 64, 0, 9.6, 0, 44, 0], [.035, -3.4, 1.3, 46, 0, 9.0, 0, 46, .02], [.072, 1.0, 1.7, 24, 0, 6.6, -3, 54, 0], [.102, 0, 2.7, 6, 0, 3.6, -14, 64, 0], [.128, 0, 3.1, -9.6, 0, 8.6, -40, 68, 0],
  [.160, 0, 3.0, -13.6, 0, 14.5, -62, 66, 0], [.200, -.9, 3.2, nz(0) - 1.6, 3.4, 4.6, nz(1) - .6, 56, -.03], [.245, .9, 4.6, nz(1) - 2.4, -3.6, 4.4, nz(2) - 3.6, 56, .04], [.290, -.9, 3.0, nz(2) - 2.4, 3.6, 4.6, nz(3) - .8, 56, -.04], [.335, .8, 5.0, nz(3) - 2.4, -3.4, 4.6, nz(4) - 4, 56, .04], [.375, -.5, 3.6, nz(4) - 2.4, 2.6, 5.4, nz(5) - 1.6, 58, -.03],
  [.415, 0, 4.0, nz(5) + 3, 0, 21, -67, 74, 0], [.450, 0, 14.0, -57, 0, 25.5, -67, 68, 0], [.476, 0, 23.6, -64.9, 0, 29.0, -71, 74, 0], [.500, 0, 21, -76, 0, 8, -100, 74, 0]
];
for (let i = 0; i <= 6; i++) { const z = Z.film0 - 3 - i * 10.9, p = axis(z), q = axis(z - 7), s = i % 2 ? 1 : -1; KEY.push([.535 + i * .040, p.x, p.y - .2 + (i ? 0 : 1.6), z, q.x + s * 1.5, q.y, z - 7, 60, s * .07]); }
KEY.push([.805, 0, 4.0, Z.spark + 9, 0, 3.4, Z.spark, 56, 0], [.845, 0, 3.0, Z.rot + 16.5, 0, 3.4, Z.rot, 60, 0], [.88, 4.6, 2.4, Z.rot + 7.4, -3, 3.4, Z.rot - 3, 60, -.03], [.92, 7.4, 2.9, Z.rot - 1.5, -5, 3.4, Z.rot - 2, 60, 0], [.955, 2, 4.6, Z.rot - 7.8, -1, 4.0, Z.rot + 4, 62, .03], [1, -6.0, 8.6, Z.rot - 15, 1.5, 3.4, Z.rot + 2, 62, 0]);
function pose(u, o) {
  let i = 0; while (i < KEY.length - 2 && u > KEY[i + 1][0]) i++; const a = KEY[i], b = KEY[i + 1], p = KEY[Math.max(0, i - 1)], n = KEY[Math.min(KEY.length - 1, i + 2)], h = b[0] - a[0], t = clamp((u - a[0]) / h, 0, 1), t2 = t * t, t3 = t2 * t, r = [];
  for (let k = 1; k < 9; k++) { const ma = p === a ? (b[k] - a[k]) : (b[k] - p[k]) / (b[0] - p[0]) * h, mb = n === b ? (b[k] - a[k]) : (n[k] - a[k]) / (n[0] - a[0]) * h; r[k] = (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * ma + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * mb; }
  o.p.set(r[1], Math.max(.6, r[2]), r[3]); o.q.set(r[4], r[5], r[6]); o.fov = r[7]; o.roll = r[8]; return o;
}
const uNear = p => { let b = 0, d = 1e9; const o = { p: V3(), q: V3() }; for (let i = 0; i <= 400; i++) { pose(i / 400, o); const e = o.p.distanceToSquared(p); if (e < d) { d = e; b = i / 400; } } return b; };
const CH = { intro: 0, books: .165, films: .545, docs: .87 };

/* ---------- 後製 ---------- */
const PU = X.PU, HF = { type: THREE.HalfFloatType, depthBuffer: false, generateMipmaps: false }, rtS = new THREE.RenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 0, depthTexture: new THREE.DepthTexture(4, 4, THREE.FloatType) }), rtA = new THREE.RenderTarget(4, 4, HF), rtL = new THREE.RenderTarget(4, 4, HF), rtH = [0, 1].map(() => new THREE.RenderTarget(4, 4, HF)), dep = texN(rtS.depthTexture), hisN = texN(rtH[1].texture), outN = texN(rtH[0].texture);
const qA = Q > 0 ? X.aoQuad(dep) : null, qL = X.lightQuad(texN(rtS.texture), dep, qA && texN(rtA.texture), Q > 1 ? 20 : Q ? 14 : 8), qT = X.taaQuad(texN(rtL.texture), dep, hisN), bloom = bloomN(X.clean(outN), COARSE ? .16 : .20, .62, 1.05), post = new THREE.PostProcessing(renderer); post.outputColorTransform = false; post.outputNode = X.composite(outN, bloom);
const HAL = Array.from({ length: 16 }, (_, i) => { const h = (n, b) => { let f = 1, r = 0; while (n) { f /= b; r += f * (n % b); n = Math.floor(n / b); } return r; }; return [h(i + 1, 2) - .5, h(i + 1, 3) - .5]; }), VP = new THREE.Matrix4(); let pw = 0, ph_ = 0, flip = 0, hist = 0;
function render() { // 自己掌控的畫面管線：場景 → 遮蔽 → 體積光 → TAA → 泛光與調色
  const w = Math.max(2, Math.floor(W * DPR)), h = Math.max(2, Math.floor(H * DPR)); if (w !== pw || h !== ph_) { pw = w; ph_ = h; [rtS, rtL, ...rtH].forEach(r => r.setSize(w, h)); rtA.setSize(w >> 1, h >> 1); hist = 0; }
  const P = camera.projectionMatrix, J = HAL[fr % 16], v = PU.cam.value; camera.updateMatrixWorld(); VP.multiplyMatrices(P, camera.matrixWorldInverse); if (!hist) PU.prev.value.copy(VP);
  P.elements[8] += J[0] * 2 / w; P.elements[9] += J[1] * 2 / h; camera.projectionMatrixInverse.copy(P).invert(); PU.proj.value.copy(P); PU.pInv.value.copy(camera.projectionMatrixInverse); v.copy(camera.matrixWorld); PU.px.value.set(1 / w, 1 / h); PU.fr.value = fr % 64; PU.hist.value = hist;
  const go = (rt, q) => { renderer.setRenderTarget(rt); q.render(renderer); }; renderer.setRenderTarget(rtS); renderer.render(scene, camera); if (qA && ql > 0) go(rtA, qA); go(rtL, qL); hisN.value = rtH[flip].texture; flip ^= 1; go(rtH[flip], qT); outN.value = rtH[flip].texture; renderer.setRenderTarget(null); post.render(); PU.prev.value.copy(VP); hist = 1;
}


/* ---------- 狀態 ---------- */
const st = { u: 0, uT: 0, sel: null, mx: 0, my: 0, sx: 0, sy: 0, kick: 0, off: 0, offT: 0, flash: 0, tw: null, open: RM || location.hash.length > 1 ? 1 : 0 }, cur = { p: V3(), q: V3(), fov: 45, roll: 0 }, tmp = { p: V3(), q: V3() }; pose(0, cur);
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2, now = () => performance.now() / 1000;
const maxS = () => document.documentElement.scrollHeight - innerHeight;
addEventListener('scroll', () => { if (!st.sel && !ui.locked()) st.uT = clamp(scrollY / maxS(), 0, 1); }, { passive: true });
function heroPose(r) { // 主角物件的位置、鏡頭與朝向
  if (r.type === 'book') { const y = clamp(r.p.y, 2.0, 6.4), n = V3(-r.side * .97, 0, .24).normalize(); const p = r.p.clone().addScaledVector(n, 2.0), cam = r.p.clone().addScaledVector(n, 4.55); p.y = y; cam.y = y + .12; return { p, cam, look: p.clone(), fov: 46, scale: 1 }; }
  if (r.type === 'film') { const n = r.n.clone(); n.y *= .5; n.normalize(); const cam = r.p.clone().addScaledVector(n, 3.6), p = r.p.clone().addScaledVector(n, 1.55); p.y += .02; return { p, cam, look: r.p.clone().addScaledVector(n, 1.2), fov: 46, scale: .82 }; }
  const cam = r.p.clone().addScaledVector(r.n, 4.6); cam.y = Math.max(2, r.p.y - .2); return { p: null, cam, look: r.p.clone(), fov: 46 };
}
const zoneOf = z => z > -10 ? 0 : z > Z.logo - 6 ? 1 : z > Z.spark + 4 ? 2 : 3;
function hideHero(prev) { if (prev?.type === 'book') setBook(prev.i, bookMats[prev.i]); hero.book.visible = hero.dvd.visible = false; hero.on = null; }
async function select(id) {
  const r = REC.get(id); if (!r) return; const from = st.sel ? REC.get(st.sel) : null; st.sel = id; const rel = ui.show(r.o); ui.lock(true); st.offT = 1; const token = st.tok = {}; history.replaceState(null, '', '#i-' + id);
  uSelF.value = r.type === 'film' ? r.i : -1; uSelD.value = r.type === 'doc' ? r.i : -1; ui.tip(null);
  const hp = heroPose(r), far = zoneOf(cur.p.z) !== zoneOf(hp.cam.z) || cur.p.distanceTo(hp.cam) > 24;
  const dress = r.type === 'doc' ? null : dressHero(r.o, rel).catch(e => console.warn(e));
  const start = () => { hideHero(from); if (hp.p) { const g = r.type === 'book' ? hero.book : hero.dvd; hero.on = { g, r, hp, t0: now() + (far ? .15 : .55), type: r.type }; Promise.resolve(dress).then(() => { if (st.tok === token) { g.visible = true; hero.on.t0 = Math.max(hero.on.t0, now()); if (r.type === 'book') setBook(r.i, new THREE.Matrix4().makeScale(0, 0, 0)); } }); } };
  if (far) { // 穿過書頁的強光，鏡頭從另一頭出來
    const dir = cur.q.clone().sub(cur.p).normalize(), focusP = from && hero.on ? hero.on.hp.look.clone() : cur.p.clone().addScaledVector(dir, 2.2);
    st.tw = { t0: now(), d: RM ? .01 : .62, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(focusP, .86), q: focusP, fov: 60 }, flash: 1, then: () => { start(); const back = hp.cam.clone().sub(hp.look).normalize(); cur.p.copy(hp.cam).addScaledVector(back, r.type === 'doc' ? 3 : 1.2); cur.p.y = Math.max(.8, cur.p.y); st.tw = { t0: now(), d: RM ? .01 : 1.5, a: { p: cur.p.clone(), q: hp.look.clone(), fov: 74 }, b: { p: hp.cam, q: hp.look, fov: hp.fov }, flash: -1 }; } };
  } else { start(); st.tw = { t0: now(), d: RM ? .01 : 1.25 + cur.p.distanceTo(hp.cam) / 16, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, b: { p: hp.cam, q: hp.look, fov: hp.fov } }; }
  st.hp = hp;
}
function release() { if (!st.sel) return; const r = REC.get(st.sel); st.sel = null; st.tok = null; hideHero(r); uSelF.value = -1; uSelD.value = -1; ui.hide(); ui.lock(false); st.offT = 0; st.u = st.uT = uNear(cur.p); scrollTo(0, st.u * maxS()); pose(st.u, tmp); st.tw = { t0: now(), d: RM ? .01 : 1.3, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: tmp.p.clone(), q: tmp.q.clone(), fov: tmp.fov, roll: tmp.roll } }; history.replaceState(null, '', location.pathname + location.search); }
function go(c) { release(); const y = CH[c] * maxS(); if (RM || Math.abs(CH[c] - st.u) > .3) { st.tw = { t0: now(), d: RM ? .01 : .6, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(cur.q, .35), q: cur.q.clone(), fov: 72 }, flash: 1, then: () => { scrollTo(0, y); st.u = st.uT = CH[c]; pose(st.u, cur); st.tw = { t0: now(), d: .8, a: { p: cur.p.clone(), q: cur.q.clone(), fov: 70 }, b: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, flash: -1 }; } }; } else scrollTo({ top: y, behavior: 'smooth' }); history.replaceState(null, '', c === 'intro' ? location.pathname + location.search : '#' + c); }
ui.on({ select, release, go });

/* ---------- 指向與點選 ---------- */
const ray = new THREE.Raycaster(), nd = new THREE.Vector2();
function pick(x, y) {
  nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); let best = null; const take = (h, id) => { if (h && (!best || h.distance < best.d)) best = { d: h.distance, id }; };
  if (G.nave.visible) { ray.far = 19; const h = ray.intersectObject(coverMesh, false)[0]; if (h) LAY[h.instanceId].b && take(h, LAY[h.instanceId].b.id); }
  if (G.film.visible) { ray.far = 26; const h = ray.intersectObjects(strips, false)[0]; if (h) { const g = h.object.geometry.attributes.aS, { a, b, c } = h.face; const v = i => V3().fromBufferAttribute(h.object.geometry.attributes.position, i), bc = new THREE.Triangle(v(a), v(b), v(c)).getBarycoord(h.point, V3()); const s = bc.x * g.getX(a) + bc.y * g.getX(b) + bc.z * g.getX(c), i = h.object.userData.base + clamp(Math.floor(s), 0, h.object.userData.cnt - 1); take(h, ordered[i].id); } }
  if (G.rot.visible) { ray.far = 24; const h = ray.intersectObject(screenMesh, false)[0]; if (h) take(h, docs[h.instanceId].id); } return best?.id;
}
function pickRow(x, y) { if (hero.on?.type !== 'book' || !hero.book.visible || !page || now() - hero.on.t0 < 3) return null; nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); ray.far = 20; const h = ray.intersectObject(HB.rp, false)[0]; return h ? page.rows.find(r => h.uv.y >= r.y0 && h.uv.y <= r.y1)?.id || null : null; }
function hovRow(id) { if (!page || page.hi === id) return; drawR(page.o, page.rel, id); cv.style.cursor = id ? 'pointer' : ''; }
let dn = null; const cv = ui.canvas; addEventListener('pointermove', e => { st.mx = e.clientX / W - .5; st.my = e.clientY / H - .5; st.px = e.clientX; st.py = e.clientY; st.mv = e.target === cv; if (!st.mv) hov(null); });
cv.addEventListener('pointerdown', e => dn = [e.clientX, e.clientY, scrollY]);
cv.addEventListener('click', e => { if (dn && Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) > 8) return; const row = pickRow(e.clientX, e.clientY); if (row) return select(row); const id = st.tw ? null : pick(e.clientX, e.clientY); if (st.sel) { if (id && id !== st.sel && REC.get(id).type !== 'book') select(id); else release(); } else if (id) select(id); });
let hv = null; function hov(id) { if (id === hv) return; const old = hv && REC.get(hv); if (old?.type === 'book' && hv !== st.sel) slide(old, 0); hv = id; const r = id && REC.get(id); uHovB.value = r?.type === 'book' ? r.i : -1; uHovF.value = r?.type === 'film' ? r.i : -1; uHovD.value = r?.type === 'doc' ? r.i : -1; if (r?.type === 'book') slide(r, 1); cv.style.cursor = id ? 'pointer' : ''; ui.tip(r?.o || null, st.px, st.py); }
const SL = new Map(); function slide(r, to) { const s = SL.get(r.i) || { v: 0, r }; s.to = to; SL.set(r.i, s); }

/* ---------- 主迴圈 ---------- */
const clock = new THREE.Clock(), up = V3(0, 1, 0); let slow = 0, fr = 0, hidden = false; const lerp = (a, b, k) => a + (b - a) * k;
function setZone(z, t) {
  const o = st.open, rise = smooth(.12, .80, o), docK = smooth(Z.spark + 14, Z.spark - 6, z);
  G.gate.visible = z > -16; G.gate.position.y = (rise - 1) * 32; G.nave.visible = o > .55 && z < 60 && z > Z.logo - 26; G.film.visible = z < Z.logo + 22 && z > Z.spark - 4; G.rot.visible = z < Z.spark + 20;
  U.day.value = Math.max(1 - smooth(.10, .85, o), docK); U.hell.value = smooth(.3, .95, o) * smooth(-22, -4, z); U.lines.value = smooth(.45, 1, o); U.logo.value = smooth(.7, 1, o) * (.94 + .06 * Math.sin(t * .6)); U.pull.value = smooth(.2, .7, o) * smooth(34, 12, z) * smooth(-12, -2, z); X.fogK.value = lerp(.0042, .0060, Math.max(1 - o, docK));
  // 星芒：先在地平線，門升起後留在門洞裡；接著是膠卷盡頭；最後在石碑圈中央
  const s = z > -9 ? [0, lerp(1.5, 3.4, rise), lerp(4, -26, rise), lerp(46, 24, rise), lerp(1, .8, rise), 1] : z > Z.logo - 4 ? [0, -40, -40, 1, 0, 0] : z > Z.spark + 1 ? [0, 4.2, Z.spark, 32, .9, 1] : [0, 1.6, Z.rot - 60, 44, .8, 1]; spark.position.set(s[0], s[1], s[2]); spark.scale.setScalar(s[3]); U.spark.value = s[4] * smooth(Z.spark + 1, Z.spark + 7, z > Z.spark + 1 && z < Z.logo ? z : 1e3) * (1 + .8 * Math.exp(-((o - .14) ** 2) * 160)); U.streak.value = s[5]; spark.quaternion.copy(camera.quaternion);
  G.camp.visible = z > -4; PU.vol.value = G.nave.visible ? .013 * U.logo.value * (1 - U.day.value) * smooth(20, -8, z) * (1 - .7 * smooth(-50, -62, z)) : 0; U.sp.value.set(spark.position.x, spark.position.y, spark.position.z, z > -9 ? 7 * smooth(.4, 1, o) : 0); PU.exp.value = lerp(2.7 * (1 + .22 * smooth(-6, -18, z)), 1.45, U.day.value); PU.vig.value = 1 - .5 * U.day.value; dome.position.copy(camera.position);
}
function heroTick(t) {
  const h = hero.on; if (!h || !h.g.visible) return; const e = t - h.t0, a = RM ? 1 : ease(clamp(e / 1.25, 0, 1)), op = RM ? 1 : ease(clamp((e - 2.3) / 1.5, 0, 1)), g = h.g, { hp, r } = h; HKEY.value.copy(hp.cam).add(V3(.3, 1.5, .4));
  const av = (innerWidth > 760 ? W - Math.min(404, W * .5) : W) / H, vis = 2 * Math.tan(camera.fov * Math.PI / 360) * hp.cam.distanceTo(hp.p) * av, fit = Math.min(1, vis * .93 / (h.type === 'book' ? 1.72 : 1.46));
  const bob = RM ? 0 : Math.sin(t * 1.1) * .012 * op, face = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(hp.cam, hp.p, up));
  if (h.type === 'book') {
    const m = bookMats[r.i], p0 = V3(), q0 = new THREE.Quaternion(), s0 = V3(); m.decompose(p0, q0, s0); p0.add(X.bobAt(r.ph, U.t.value, U.calm.value, V3())); const out = p0.clone().addScaledVector(r.n, .9), k1 = clamp(a / .42, 0, 1), k2 = clamp((a - .30) / .70, 0, 1), k2e = ease(k2); g.position.lerpVectors(p0, out, ease(k1)).lerp(hp.p, k2e); const tilt = new THREE.Quaternion().setFromEuler(new THREE.Euler(-.16 * op, -.22 * (1 - op) + .06, 0)); g.quaternion.slerpQuaternions(q0, face.clone().multiply(tilt), k2e); g.scale.lerpVectors(s0, V3(fit, fit, fit), k2e); g.position.y += bob; g.translateX(.30 * op * fit);
    HB.lid.rotation.y = -op * 2.86; HB.leaves.forEach((l, i) => { const k = RM ? 1 : ease(clamp((e - 2.6 - i * .13) / 1.05, 0, 1)); l.rotation.y = -k * (2.74 - i * .02); l.material.userData.bend.value = Math.sin(k * Math.PI) * 2.0 + .001; l.position.z = .103 + (1 - k) * i * .0008 + k * (.018 - i * .001); l.visible = op > 0 && k < .985; });
  } else {
    const p0 = r.p; g.position.lerpVectors(p0, hp.p, a); const q0 = face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI * 1.5, 0))); g.quaternion.slerpQuaternions(q0, face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-.05, .30 - .22 * op, 0))), a); g.scale.setScalar(fit * hp.scale * (.12 + .88 * a)); g.position.y += bob; g.translateX(.38 * op * fit); HD.lid.rotation.y = -op * 2.35; HD.spin.rotation.z = -t * .9 * op;
  }
}
function frame(dt) {
  const t = U.t.value; let d = null;
  if (st.tw) { const w = st.tw, k = clamp((now() - w.t0) / w.d, 0, 1), e = w.flash === 1 ? k * k : w.flash === -1 ? 1 - (1 - k) ** 3 : ease(k); cur.p.lerpVectors(w.a.p, w.b.p, e); cur.q.lerpVectors(w.a.q, w.b.q, e); cur.fov = w.a.fov + (w.b.fov - w.a.fov) * e; cur.roll = (w.a.roll || 0) + ((w.b.roll || 0) - (w.a.roll || 0)) * e; st.flash = w.flash === 1 ? smooth(.35, 1, k) : w.flash === -1 ? 1 - smooth(0, .5, k) : 0; if (k >= 1) { st.tw = null; if (w.then) { w.then(); } } }
  else if (!st.sel) { const o = st.u; st.u += (st.uT - st.u) * (RM ? 1 : 1 - Math.exp(-dt * 3.4)); d = (st.u - o) / Math.max(dt, .001); pose(st.u, cur); st.flash = Math.max(smooth(.462, .476, st.u) * smooth(.496, .480, st.u) * .9, smooth(.818, .832, st.u) * smooth(.850, .836, st.u) * .75); }
  st.kick += ((d ? clamp(Math.abs(d) * 5 - .25, 0, .55) : 0) + (st.flash ? .8 : 0) + (!st.sel && !st.tw && (st.u > .088 && st.u < .145) ? Math.sin((st.u - .088) / .057 * Math.PI) * .55 : (st.u > .452 && st.u < .505) ? Math.sin((st.u - .452) / .053 * Math.PI) * .6 : 0) - st.kick) * (1 - Math.exp(-dt * 7)); st.sx += (st.mx - st.sx) * (1 - Math.exp(-dt * 3)); st.sy += (st.my - st.sy) * (1 - Math.exp(-dt * 3));
  camera.position.copy(cur.p); camera.up.set(Math.sin(cur.roll), Math.cos(cur.roll), 0); const right = V3().subVectors(cur.q, cur.p).cross(up).normalize(), amp = RM ? 0 : st.sel ? .10 : .32; camera.position.addScaledVector(right, st.sx * amp * 2 + (RM ? 0 : Math.sin(t * .37) * .03)); camera.position.y = Math.max(.35, camera.position.y - st.sy * amp + (RM ? 0 : Math.sin(t * .5) * .025)); camera.lookAt(cur.q);
  const asp = W / H; camera.fov = cur.fov * (asp < 1 ? 1.28 : asp < 1.4 ? 1.1 : 1); st.off += (st.offT - st.off) * (1 - Math.exp(-dt * 4)); const po = ui.panelOffset(); if (st.off > .002) camera.setViewOffset(W, H, po[0] * st.off, po[1] * st.off, W, H); else camera.clearViewOffset(); camera.updateProjectionMatrix();
  if (st.open < 1 && st.live) st.open = Math.min(1, st.open + dt / (st.uT > .01 ? 2.6 : 6.5)); camera.updateMatrixWorld(); U.cam.value.copy(camera.position); U.calm.value = RM ? 0 : 1; setZone(camera.position.z, t); if (st.mv) { nd.set(st.px / W * 2 - 1, 1 - st.py / H * 2); ray.setFromCamera(nd, camera); U.ptr.value.copy(ray.ray.origin).addScaledVector(ray.ray.direction, 5); } heroTick(now());
  if (SL.size) { for (const [i, s] of SL) { s.v += (s.to - s.v) * (1 - Math.exp(-dt * 10)); if (REC.get(st.sel)?.i !== i || REC.get(st.sel)?.type !== 'book') setBook(i, T(s.r.n.x * .17 * s.v, 0, s.r.n.z * .17 * s.v).multiply(bookMats[i])); if (s.to === 0 && s.v < .003) { if (!(REC.get(st.sel)?.i === i)) setBook(i, bookMats[i]); SL.delete(i); } } }
  if (st.mv && !st.tw && !COARSE && fr % 3 === 0) { hov(st.sel ? null : pick(st.px, st.py) || null); if (st.sel) hovRow(pickRow(st.px, st.py)); if (hv) ui.tip(REC.get(hv).o, st.px, st.py); }
  const z = camera.position.z; let sec = null; if (!st.sel) { if (z < -12 && z > nz(6) - 3 && st.u < .44) { const k = clamp(Math.round((Z.nave0 - z + 3) / Z.dz), 0, 6); sec = ALC[2 * k + 1] === ALC[2 * k] ? [ALC[2 * k]] : [ALC[2 * k + 1], ALC[2 * k]]; } else if (z < Z.film0 + 4 && z > Z.spark + 6) sec = ['電影', NF + ' 部']; else if (z < Z.spark - 4) sec = ['設計與藝術紀錄片', docs.length + ' 部']; } ui.hud(st.sel ? { book: .2, film: .6, doc: .9 }[REC.get(st.sel).type] : st.u, sec, st.sel, CH);
  U.dt.value = Math.min(dt, .04); PU.flash.value = st.flash; PU.kick.value = RM ? 0 : st.kick; PU.asp.value = asp; if (fr % (COARSE ? 3 : 2) === 0) { renderer.setRenderTarget(X.auroraRT); aq.render(renderer); renderer.setRenderTarget(null); } if (G.dust) renderer.compute(G.dust.step); render(); fr++;
}
let ql = Q; function downgrade() { // 跑不動時先降解析度，再關倒影與環境遮蔽
  if (DPR > .95) { DPR = Math.max(.9, DPR * .8); resize(); } else if (ql > 1) { ql = 1; ground.material.dispose(); if (RF) ground.remove(RF.target); ground.material = X.groundMat(false); } else if (ql === 1) { ql = 0; PU.ao.value = 0; } else if (DPR > .7) { DPR = .68; resize(); }
}
const pf = QS.has('perf') && document.body.appendChild(Object.assign(document.createElement('pre'), { style: 'position:fixed;left:8px;bottom:8px;z-index:99;margin:0;padding:6px 8px;background:#000b;color:#fff;font:12px/1.5 monospace' })); let pt = performance.now(), pn = 0;
function perf() { pn++; const n = performance.now(); if (n - pt < 500) return; const i = renderer.info.render; pf.textContent = `${GPU ? 'WebGPU' : 'WebGL2'} 畫質 ${ql}  ${rtS.width}×${rtS.height}\n${(pn * 1000 / (n - pt)).toFixed(0)} FPS  ${((n - pt) / pn).toFixed(1)} ms\n${i.drawCalls} 次繪製  ${(i.triangles / 1e3).toFixed(0)}k 三角形`; pt = n; pn = 0; }
function loop() { if (hidden) return; const dt = Math.min(clock.getDelta(), .06); if (!RM || true) U.t.value += RM ? 0 : dt; frame(dt); if (fr > 40 && fr < 900) { slow += dt > .030 ? 1 : 0; if (fr % 60 === 0) { if (slow > 34) downgrade(); slow = 0; } } if (pf) perf(); requestAnimationFrame(loop); }
function resize() { W = innerWidth; H = innerHeight; renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); camera.aspect = W / H; }
addEventListener('resize', resize); document.addEventListener('visibilitychange', () => { const h = document.hidden; if (hidden && !h) { hidden = h; clock.getDelta(); requestAnimationFrame(loop); } hidden = h; }); resize();

ui.progress(.9, '編譯著色器'); U.cam.value.set(0, 2, 60); if (G.dust) await renderer.computeAsync(G.dust.init);
ui.progress(1, '完成');
function route() { if (location.hash.length > 1) st.open = 1; const h = location.hash.slice(1); if (h.startsWith('i-') && BY.has(h.slice(2))) { const r = REC.get(h.slice(2)); st.u = st.uT = uNear(heroPose(r).cam); pose(st.u, cur); select(h.slice(2)); } else if (CH[h] != null) { st.u = st.uT = CH[h]; scrollTo(0, CH[h] * maxS()); pose(st.u, cur); } }
route(); addEventListener('hashchange', route); if (!QS.has('still')) frame(.016); ui.ready(); setTimeout(() => st.live = true, 900); window.__p = { cam: camera, st, frame, pose, cur, select, release, REC, U, G, renderer, ordered, LAY, scene, post, bloom, render, rtS, rtA, rtL, rtH, qL, qT, qA, aq, ground, dome, reset: () => hist = 0, Q, bookMats, hero, X, GPU, hold: v => { hidden = v; if (!v) loop(); } }; if (!QS.has('still')) requestAnimationFrame(loop);
