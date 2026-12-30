import * as THREE from 'three/webgpu';
import { texture as texN, uniform } from 'three/tsl';
import { bloom as bloomN } from 'three/addons/tsl/display/BloomNode.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as X from './mats.js';
import * as PY from './pyramid.js';
import * as A from './art.js';
import * as TW from './tower.js';
import { makePassage, T as PT } from './passage.js';
import { initUI } from './ui.js';
import { initSummon } from './summon.js';
import { makeSignals } from './signals.js';
import { WORLDS, devWorld } from './worlds/index.js';
import * as KIT from './worlds/kit.js';
import { objects } from './objects.js';

const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, COARSE = matchMedia('(pointer: coarse)').matches, QS = new URLSearchParams(location.search);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (x, a, b) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const ui = initUI({ RM }), U = X.U; ui.progress(.02, '讀取清單');

/* ---------- 資料 ---------- */
const j = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); });
const [rows, meta, SCN] = await Promise.all([j('data.json'), j('assets/meta.json'), j('worlds/scenes.json').then(o => o.scenes)]);
const THEMES = rows[0].themes, ITEMS = rows.slice(1), BY = new Map(ITEMS.map(o => [o.id, o]));
const books = ITEMS.filter(o => o.k === 'b'), films = ITEMS.filter(o => o.k === 'f'), docs = ITEMS.filter(o => o.k === 'd'); ui.setData({ ITEMS, THEMES, WORLDS: rows[0].worlds, books, films, docs, IM: {} });

/* ---------- 渲染器：WebGPU，不支援時退回 WebGL2 ---------- */
let W = innerWidth, H = innerHeight, DPR = Math.min(devicePixelRatio || 1, COARSE ? 1.25 : 1.5);
const renderer = new THREE.WebGPURenderer({ canvas: ui.canvas, antialias: false, powerPreference: 'high-performance', forceWebGL: QS.has('webgl'), trackTimestamp: QS.has('perf') }); await renderer.init();
const GPU = !!renderer.backend.isWebGPUBackend; document.documentElement.dataset.gpu = GPU ? 'webgpu' : 'webgl2';
const Q = QS.has('q') ? +QS.get('q') : !GPU || COARSE ? 0 : 2; // 畫質：0 省電、1 標準、2 高
renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); renderer.toneMapping = THREE.NoToneMapping;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(45, W / H, .1, 2400), camera0 = camera;
const G = { gate: new THREE.Group(), nave: new THREE.Group(), film: new THREE.Group(), hall: new THREE.Group() }; Object.values(G).forEach(g => scene.add(g));
const tex = (img, o = {}) => { const t = new THREE.CanvasTexture(img); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; Object.assign(t, o); return t; };

/* ---------- 載入模型、光照與貼圖 ---------- */
const AP = u => u.startsWith('worlds/') ? u : 'assets/' + u; // 世界自己的檔案放在 worlds/ 底下
const LM = { gate: 'ADY', rose: 'AD', hall: 'AD' }, IL = new THREE.TextureLoader(), gl = new GLTFLoader(), M = {}; let done = 0; const tick = p => { done++; ui.progress(.05 + .5 * done / 28, '載入場景'); return p; };
const maxT = renderer.backend.isWebGPUBackend ? 8192 : renderer.getContext().getParameter(3379);
const img = async (u, o = {}) => { let t = await IL.loadAsync(AP(u)); if (t.image.width > maxT) { const c = A.canvas(maxT, Math.round(t.image.height * maxT / t.image.width)); c.getContext('2d').drawImage(t.image, 0, 0, c.width, c.height); t = new THREE.CanvasTexture(c); } t.flipY = false; t.anisotropy = 8; t.colorSpace = THREE.NoColorSpace; Object.assign(t, o); return tick(t); }, RP = { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping };
const model = n => j(AP(n) + '.json').then(o => gl.parseAsync(Uint8Array.from(atob(o.glb), c => c.charCodeAt(0)).buffer, '')).then(g => { const s = tick(g).scene; s.updateMatrixWorld(true); return s; });
const SK = { wrapS: THREE.RepeatWrapping }, [tg, tgn, tl, tll, tst, tstn, dk, dy, flA, flD, flY, nzT] = await Promise.all([img('ground.jpg', { ...RP, colorSpace: THREE.SRGBColorSpace }), img('ground_n.jpg', RP), img('logo.png', { colorSpace: THREE.SRGBColorSpace }), img('logo_line.png'), img('stone.jpg', RP), img('stone_n.jpg', RP), img('sky_dk.jpg', SK), img('sky_dy.jpg', SK), img('floor_A.jpg'), img('floor_D.jpg'), img('floor_Y.jpg'), img('noise.jpg', RP), ...Object.keys(LM).map(async n => { const [g, ...t] = await Promise.all([model(n), ...[...LM[n]].map(k => img(`${n}_${k}.jpg`))]); M[n] = { g }; [...LM[n]].forEach((k, i) => M[n][k] = t[i]); }), PY.probes(img, Q), model('book').then(g => M.book = g), model('dvd').then(g => M.dvd = g)]);
ui.progress(.58, '排版封面與畫格');
const ALLT = [...new Set(ITEMS.map(o => o.t + (o.a || '')).join('') + '接著看讀書電影紀錄片→')].join('');
await Promise.race([Promise.all(['700 40px "Noto Sans TC"', '400 20px "Noto Sans TC"', '700 40px "Noto Serif TC"'].map(f => document.fonts.load(f, ALLT))).catch(() => { }), new Promise(r => setTimeout(r, 7000))]);
const [wgC, wgL] = A.windowGlass(tl.image, tll.image, COARSE ? 1024 : 2048), wt = (c, cs) => { const t = new THREE.CanvasTexture(c); t.flipY = false; t.colorSpace = cs; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }; const twg = wt(wgC, THREE.SRGBColorSpace), twl = wt(wgL, THREE.NoColorSpace);
X.setTex({ surf: tst, st: tst, stn: tstn, g: tg, gn: tgn, logo: twg, logoLine: twl, dk, dy, flA, flD, flY, nz: nzT }); X.setScale({ dk: meta.sky.dk, dy: meta.sky.dy, flA: meta.floor.A, flD: meta.floor.D, flY: meta.floor.Y });

const T = (x, y, z) => new THREE.Matrix4().makeTranslation(x, y, z), RY = a => new THREE.Matrix4().makeRotationY(a), quat = e => new THREE.Quaternion().setFromEuler(e), RO = (x, y, z) => new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(x, y, z, 'YXZ'));
function place(name, group, mats, o = {}) { // 依材質拆開並實例化；iPh 是漂浮相位、iR 是 Y 軸朝向
  const mm = M[name], iR = new Float32Array(mats.length * 2); mats.forEach((q, i) => { const e = q.elements, a = Math.atan2(-e[2], e[0]); iR[i * 2] = Math.cos(a); iR[i * 2 + 1] = Math.sin(a); });
  mm.g.traverse(m => {
    if (!m.isMesh) return; const geo = m.geometry.clone().applyMatrix4(m.matrixWorld), mn = m.material.name.replace(/\.\d+$/, ''); const mat = mn === 'lamp' ? X.lineMat({ bob: !!o.ph, warm: o.warm, gain: o.gain, portal: o.portal }) : X.stoneMat({ mn, A: mm.A, D: mm.D, Y: mm.Y, k: meta[name], bob: !!o.ph, ...o });
    geo.setAttribute('iR', new THREE.InstancedBufferAttribute(iR, 2)); if (o.ph) geo.setAttribute('iPh', new THREE.InstancedBufferAttribute(new Float32Array(o.ph), 1)); const im = new THREE.InstancedMesh(geo, mat, mats.length); mats.forEach((q, i) => im.setMatrixAt(i, q)); im.frustumCulled = false; im.name = name + ':' + mn; group.add(im);
  });
}
const chevron = (w, h, t) => { const k = Math.hypot(w, h) / w, H2 = h + t * k, w2 = w * H2 / h, s = new THREE.Shape([[-w2, 0], [0, H2], [w2, 0], [w, 0], [0, h], [-w, 0]].map(p => new THREE.Vector2(...p))); return new THREE.ExtrudeGeometry(s, { depth: .08, bevelEnabled: false }); };

/* ---------- 天空、沙漠 ---------- */
// 不透明物件先寫深度，沙地和天空只著色未被遮住的像素。天球包住沙地，仍在遠裁切面之內。
const aq = X.auroraQuad(), dome = new THREE.Mesh(new THREE.SphereGeometry(2000, 48, 32), X.skyMat()); dome.material.depthTest = true; dome.renderOrder = 9; dome.frustumCulled = false; scene.add(dome);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(1900, 1900), X.groundMat(Q > 1, !Q)); ground.renderOrder = 8; ground.rotation.x = -Math.PI / 2; ground.position.z = -90; scene.add(ground); const RF = ground.material.userData.rf; if (RF) ground.add(RF.target), RF.target.rotation.set(0, 0, 0);
/* ---------- 金字塔：外觀與中空的塔內 ---------- */
PY.placeGate(X, M.gate, meta.gate, G.gate);
place('hall', G.hall, [T(0, 0, 0)], { gA: 1.25, gain: 4, warm: 1, rose: 1.6, portal: 1, eg: 1.5 });
const spark = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), X.sparkMat(U.spark = uniform(1))); spark.renderOrder = 7; spark.frustumCulled = false; scene.add(spark);

/* ---------- 書閣：14 座漂浮書架 ---------- */
const ALC = ['設計', '設計', '設計', '藝術與美學', '藝術與美學', '藝術與美學', '人文社科', '人文社科', '人文社科', '文學小說', '文學小說', '文學小說', '創作與職涯', '自我成長與人生'];
const LAYOUT = TW.layout(ALC.length, films.length, docs.length), SH_ = LAYOUT.st.filter(q => q.k === 'shelf').map((q, i) => { const m = T(q.pos.x, q.pos.y, q.pos.z).multiply(RY(q.yaw)).multiply(RO(.02 * Math.sin(i * 3.1), 0, .035 * Math.sin(i * 1.9))); return { n: ALC[i], side: q.sd, y: q.pos.y, u: q.u, m, nrm: V3(0, 0, 1).transformDirection(m), ph: i * 1.37 }; });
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
  const m = s.m.clone().multiply(q.M).multiply(new THREE.Matrix4().makeScale(q.w, q.h, q.t)); bookMats.push(m); if (q.b) REC.set(q.b.id, { type: 'book', i, p: V3(0, 0, 0).applyMatrix4(m), n: s.nrm, side: s.side, ph: q.ph, o: q.b, lay: q, sy: s.y, u: s.u });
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
  const g = new THREE.Group(); g.position.set(...X.LOGO.c); g.rotation.x = Math.PI / 2; g.scale.setScalar(X.LOGO.R / 18); const S = 18 * 2 * 1.04, pg = new THREE.PlaneGeometry(S, S), u = pg.attributes.uv; for (let i = 0; i < 4; i++) u.setY(i, 1 - u.getY(i)); // 正面朝向走道與地面
  const face = new THREE.Mesh(pg, X.logoMat(0)), layers = new THREE.InstancedMesh(pg, X.logoMat(1), 5);
  for (let i = 0; i < 5; i++) layers.setMatrixAt(i, T(0, 0, -(i + 1) * .10));
  face.renderOrder = 1; layers.renderOrder = 2; g.add(face, layers);
  place('rose', g, [new THREE.Matrix4()], { gA: .10, gain: 1.6, rim: .8, portal: 1 }); G.hall.add(g); G.logo = g;
}
ui.progress(.74, '佈置塔內');

/* ---------- 電影與紀錄片：每部一個獨立元件，錯落在塔內的展台上 ---------- */
const genre = {}; films.forEach(f => genre[f.c] = (genre[f.c] || 0) + 1);
const ordered = films.slice().sort((a, b) => genre[b.c] - genre[a.c] || (a.c < b.c ? -1 : a.c > b.c ? 1 : 0)), NF = ordered.length;
const SIG = await makeSignals({ renderer, X, A, U, group: G.film, hall: M.hall.g, ITEMS, SCN, WORLDS, names: rows[0].worlds, views: Object.fromEntries(Object.entries({ 1: 10, 2: 5, 3: 8, 4: 7, 6: 5, 7: 10, 8: 4, 9: 7 }).map(([n, c]) => [n, Array.from({ length: c }, (_, i) => `assets/view/tv/${n}-${i + 1}.jpg`)])), COARSE, RM, split: A.splitFilm }), MED = SIG; // 塔內：電視、電線與浮空的門（signals.js）
REC.clear(); SIG.REC.forEach((r, id) => REC.set(id, r));

/* ---------- 沙塵粒子（compute shader） ---------- */
if (!RM) { G.dust = X.dust(!GPU || !Q ? 9000 : COARSE ? 16000 : Q === 1 ? 24000 : 60000); scene.add(G.dust.s); }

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
const KEY = SIG.keys();
function pose(u, o) {
  let i = 0; while (i < KEY.length - 2 && u > KEY[i + 1][0]) i++; const a = KEY[i], b = KEY[i + 1], p = KEY[Math.max(0, i - 1)], n = KEY[Math.min(KEY.length - 1, i + 2)], h = b[0] - a[0], t = clamp((u - a[0]) / h, 0, 1), t2 = t * t, t3 = t2 * t, r = [];
  for (let k = 1; k < 9; k++) { const ma = p === a ? (b[k] - a[k]) : (b[k] - p[k]) / (b[0] - p[0]) * h, mb = n === b ? (b[k] - a[k]) : (n[k] - a[k]) / (n[0] - a[0]) * h; r[k] = (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * ma + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * mb; }
  o.p.set(r[1], Math.max(.6, r[2]), r[3]); o.q.set(r[4], r[5], r[6]); o.fov = r[7]; o.roll = r[8]; return o;
}
const uNear = p => { let b = 0, d = 1e9; const o = { p: V3(), q: V3() }; for (let i = 0; i <= 900; i++) { pose(i / 900, o); const e = o.p.distanceToSquared(p); if (e < d) { d = e; b = i / 900; } } return b; };
const CH = { intro: 0, books: SH_[0].u, films: LAYOUT.st.find(q => q.k === 'film').u, docs: LAYOUT.st.find(q => q.k === 'doc').u };

/* ---------- 後製 ---------- */
const PU = X.PU, HF = { type: THREE.HalfFloatType, depthBuffer: false, generateMipmaps: false }, rtS = new THREE.RenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 0, depthTexture: new THREE.DepthTexture(4, 4, THREE.FloatType) }), rtA = new THREE.RenderTarget(4, 4, HF), rtL = new THREE.RenderTarget(4, 4, HF), rtH = [0, 1].map(() => new THREE.RenderTarget(4, 4, HF)), dep = texN(rtS.depthTexture), hisN = texN(rtH[1].texture), outN = texN(rtH[0].texture);
const qA = Q > 0 ? X.aoQuad(dep) : null, lighting = q => X.lightQuad(texN(rtS.texture), dep, q && qA && texN(rtA.texture), q > 1 ? 20 : q ? 14 : 6), qL = lighting(Q), qT = X.taaQuad(texN(rtL.texture), dep, hisN, !Q), bloom = bloomN(X.clean(outN), COARSE ? .16 : .20, .62, 1.05), post = new THREE.PostProcessing(renderer); post.outputColorTransform = false; post.outputNode = X.composite(outN, bloom);
const HAL = Array.from({ length: 16 }, (_, i) => { const h = (n, b) => { let f = 1, r = 0; while (n) { f /= b; r += f * (n % b); n = Math.floor(n / b); } return r; }; return [h(i + 1, 2) - .5, h(i + 1, 3) - .5]; }), VP = new THREE.Matrix4(); let pw = 0, ph_ = 0, flip = 0, hist = 0;
function render(sc = cx ? cx.scene : scene, camera = camera0, pq = null) { // 自己掌控的畫面管線：場景 → 遮蔽 → 體積光 → TAA → 泛光與調色
  const w = Math.max(2, Math.floor(W * DPR)), h = Math.max(2, Math.floor(H * DPR)); if (w !== pw || h !== ph_) { pw = w; ph_ = h; [rtS, rtL, ...rtH].forEach(r => r.setSize(w, h)); rtA.setSize(w >> 1, h >> 1); hist = 0; }
  const P = camera.projectionMatrix, J = HAL[fr % 16], v = PU.cam.value; camera.updateMatrixWorld(); VP.multiplyMatrices(P, camera.matrixWorldInverse); if (!hist) PU.prev.value.copy(VP);
  P.elements[8] += J[0] * 2 / w; P.elements[9] += J[1] * 2 / h; camera.projectionMatrixInverse.copy(P).invert(); PU.proj.value.copy(P); PU.pInv.value.copy(camera.projectionMatrixInverse); v.copy(camera.matrixWorld); PU.px.value.set(1 / w, 1 / h); PU.jitter.value.set(-J[0] / w, J[1] / h); PU.fr.value = fr % 64; PU.hist.value = hist;
  PY.level.value = ql; PY.zone.value = sc === scene ? 1 : sc === PAS.S ? 2 : 0; pyramid.project(PY.zone.value, ql, camera);
  const go = (rt, q) => { renderer.setRenderTarget(rt); q.render(renderer); }; renderer.setRenderTarget(rtS); renderer.render(sc, camera); if (ql < 2) pyramid.restore(); if (qA && ql > 0) go(rtA, qA); go(rtL, qL); hisN.value = rtH[flip].texture; flip ^= 1; go(rtH[flip], qT); outN.value = rtH[flip].texture; renderer.setRenderTarget(null); (pq || cx && sc === cx.scene && cx.post || post).render(); PU.prev.value.copy(VP); hist = 1;
}


/* ---------- 狀態 ---------- */
let cx = null, warp = null, tv = null, warpP = null; const WC = new Map(), LRU = []; { const d = devWorld(QS.get('dev')); if (d) WORLDS[d[0]] = d[1]; ui.worlds(Object.keys(WORLDS)); } const UPY = V3(0, 1, 0), rec = id => cx?.REC.get(id) || REC.get(id); // cx：目前所在的世界，null 代表入口
const st = { u: 0, uT: 0, sel: null, mx: 0, my: 0, sx: 0, sy: 0, kick: 0, off: 0, offT: 0, flash: 0, tw: null, open: RM || location.hash.length > 1 ? 1 : 0 }, cur = { p: V3(), q: V3(), fov: 45, roll: 0, up: V3(0, 1, 0) }, tmp = { p: V3(), q: V3(), up: V3(0, 1, 0) }; pose(0, cur); const path = (u, o) => { if (cx) return cx.pose(u, o); pose(u, o); o.up.copy(UPY); return o; };
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2, now = () => performance.now() / 1000;
const maxS = () => document.documentElement.scrollHeight - innerHeight;
addEventListener('scroll', () => { if (!st.sel && !ui.locked()) st.uT = clamp(scrollY / maxS(), 0, 1); }, { passive: true });
const MID = { 3: 1 }; // 作品位置就是物件中心的世界（其他世界是底座），鏡頭要跟著降下來
function heroPose(r) { // 主角物件的位置、鏡頭與朝向
  if (r.w && r.q.hero) return r.q.hero(r, (innerWidth > innerHeight * .9 ? .62 : 1) * W / H);
  if (r.w && r.q.sz) { const z = r.q.sz; let k0 = 0, h0 = 0; if (MID[r.w]) { h0 = z * -.5; k0 = 1.33; } const at = (k, h) => r.p.clone().addScaledVector(r.n, k + k0).addScaledVector(r.up, h + h0); return { cam: at(z * 2.1 + .5, z * .72 + .1), look: at(-z * .2, z * .56), up: r.up, fov: 46 }; } // 主角就是象徵物件本身
  if (r.w) { const sz = r.q.big ? 1.5 : 1, at = (k, h) => r.p.clone().addScaledVector(r.n, k).addScaledVector(r.up, h); return { p: at((r.type === 'book' ? 1.7 : 1.5) * sz, 0), cam: at(4.35 * sz, .1), look: at(1.2, 0), up: r.up, fov: 46, scale: .92 }; }
  { const y = clamp(r.p.y, r.sy - 2.2, r.sy + 1.0), n = V3(r.n.x, 0, r.n.z).normalize(); const p = r.p.clone().addScaledVector(n, 2.0), cam = r.p.clone().addScaledVector(n, 4.55); p.y = y; cam.y = y + .12; return { p, cam, look: p.clone(), fov: 46, scale: 1 }; }
}
const AV = V3(); function heroXY() { const r = st.sel && rec(st.sel); if (!r || !cx || r.o.k === 'b' || !(r.q.g || r.q.sz)) return null; if (r.q.g) r.q.g.getWorldPosition(AV); else AV.copy(r.p).addScaledVector(r.up, r.q.sz * .5); AV.project(camera); return AV.z > 1 ? null : [(AV.x + 1) * W / 2, (1 - AV.y) * H / 2]; } // 主角物件在畫面上的位置，投影光束從這裡射出
const SUM = initSummon({ renderer, ui, RM, COARSE, open: n => !n || !!WORLDS[n], views: { 0: 'assets/view/0.jpg', 1: 'assets/view/1.jpg', 2: 'assets/view/2.jpg', 3: 'assets/view/3.jpg', 4: 'assets/view/4.jpg', 6: 'assets/view/6.jpg', 7: 'assets/view/7.jpg', 8: 'assets/view/8.jpg', 9: 'assets/view/9.jpg' }, anchor: heroXY, prefetch: n => peek(n) }); ui.attach(SUM);
const zoneOf = z => z > -10 ? 0 : 1;
function hideHero(prev) { if (prev?.type === 'book' && !prev.w) setBook(prev.i, bookMats[prev.i]); hero.book.visible = hero.dvd.visible = false; hero.on = null; }
async function select(id) {
  if (tv || pas || st.dep) return; const inW = cx?.REC.has(id), r = rec(id); if (!r) return; const from = st.sel ? rec(st.sel) : null, leave = cx && !inW; st.sel = id; const rel = ui.show(r.o, r.sym); ui.lock(true); st.offT = 1; const token = st.tok = {}; history.replaceState(null, '', '#i-' + id);
  ui.tip(null);
  const hp = heroPose(r), far = leave || (cx ? cur.p.distanceTo(hp.cam) > 30 : false) || !cx && zoneOf(cur.p.z) !== zoneOf(hp.cam.z) || cur.p.distanceTo(hp.cam) > 24;
  const dress = !hp.p ? null : dressHero(r.o, rel).catch(e => console.warn(e));
  const start = () => { hideHero(from); if (!inW) SIG.tune(id); (inW ? cx.scene : scene).add(hero.book, hero.dvd); if (hp.p) { const g = r.type === 'book' ? hero.book : hero.dvd; hero.on = { g, r, hp, t0: now() + (far ? .15 : .55), type: r.type }; Promise.resolve(dress).then(() => { if (st.tok === token) { g.visible = true; hero.on.t0 = Math.max(hero.on.t0, now()); if (r.type === 'book' && !r.w) setBook(r.i, new THREE.Matrix4().makeScale(0, 0, 0)); } }); } };
  if (far) { // 穿過書頁的強光，鏡頭從另一頭出來
    const dir = cur.q.clone().sub(cur.p).normalize(), focusP = from && hero.on ? hero.on.hp.look.clone() : cur.p.clone().addScaledVector(dir, 2.2);
    st.tw = { t0: now(), d: RM ? .01 : .62, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(focusP, .86), q: focusP, fov: 60 }, flash: 1, then: () => { if (leave) { cx = null; hist = 0; document.body.classList.remove('w8'); } start(); const back = hp.cam.clone().sub(hp.look).normalize(); cur.p.copy(hp.cam).addScaledVector(back, r.type === 'doc' ? 3 : 1.2); if (!inW) cur.p.y = Math.max(.8, cur.p.y); cur.up.copy(r.up || UPY); st.tw = { t0: now(), d: RM ? .01 : 1.5, a: { p: cur.p.clone(), q: hp.look.clone(), fov: 74 }, b: { p: hp.cam, q: hp.look, fov: hp.fov }, flash: -1 }; } };
  } else { start(); st.tw = { t0: now(), d: RM ? .01 : Math.min(2.4, 1.25 + cur.p.distanceTo(hp.cam) / 16), a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, b: { p: hp.cam, q: hp.look, fov: hp.fov } }; }
  st.hp = hp;
}
function release() { if (!st.sel) return; const r = rec(st.sel); st.sel = null; st.tok = null; hideHero(r); ui.hide(); ui.lock(false); st.offT = 0; st.u = st.uT = cx && r.w ? cx.uOf(r.o.id) : r.u ?? uNear(cur.p); scrollTo(0, st.u * maxS()); path(st.u, tmp); st.tw = { t0: now(), d: RM ? .01 : 1.3, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: tmp.p.clone(), q: tmp.q.clone(), fov: tmp.fov, roll: tmp.roll, up: tmp.up.clone() } }; history.replaceState(null, '', location.pathname + location.search); }
function go(c) { if (pas) return; if (cx) return travel(0, CH[c]); release(); if (c !== 'intro' && !RM && st.u < U_IN) return enter(CH[c]); const y = CH[c] * maxS(); if (RM || Math.abs(CH[c] - st.u) > .3) { st.tw = { t0: now(), d: RM ? .01 : .6, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(cur.q, .35), q: cur.q.clone(), fov: 72 }, flash: 1, then: () => { scrollTo(0, y); st.u = st.uT = CH[c]; pose(st.u, cur); st.tw = { t0: now(), d: .8, a: { p: cur.p.clone(), q: cur.q.clone(), fov: 70 }, b: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, flash: -1 }; } }; } else scrollTo({ top: y, behavior: 'smooth' }); history.replaceState(null, '', c === 'intro' ? location.pathname + location.search : '#' + c); }
ui.on({ select: id => { st.open = 1; return select(id); }, release, go, can: id => !!cx?.REC.has(id) && !tv && !st.dep && !st.busy && !st.tw, travel: n => travel(n), skip: () => { if (pas) pas.t = Math.max(pas.t, PT.end - .7); if (st.dep) st.dep.t = st.dep.skip = 2; if (tv) tv.st.t = Math.max(tv.st.t, tv.LEN - .25); } });

/* ---------- 世界與穿越 ---------- */
const RT0 = async (rt, sc, cam) => { const o = renderer.getRenderTarget(); renderer.setRenderTarget(rt); const p = renderer.compileAsync(sc, cam); renderer.setRenderTarget(o); await p; };
const loadWarp = () => warpP ||= (async () => { // 蟲洞是共用的穿越引擎，也負責拍下兩端的環境
  const b = await import('./warp.js'); if (!M.coil) { const [g, A_, D_] = await Promise.all([model('coil'), img('coil_A.jpg'), img('coil_D.jpg')]); M.coil = { g, A: A_, D: D_ }; }
  const w = b.makeWarp({ renderer, X, M, place, quality: Q, books: () => bookMeshes.filter((_, i) => i < 2), RM, camera }); w.arm(); if (!QS.has('still')) { await RT0(rtS, w.S, w.cam); await RT0(w.src, scene, camera); } return warp = w;
})().catch(e => { warpP = null; throw e; });
function context(n, dir) { // 交給世界模組的工具；經由這裡載入的貼圖與模型，卸載世界時會一起釋放
  const own = [], tr = follow(n), P = dir === 'assets/' ? '' : dir, key = k => P + k, ctx = {
    n, dir, own, X, A, U, KIT, renderer, GPU, COARSE, RM, Q, books, films, docs, M, meta, model: k => tr(model(key(k))), json: f => tr(j(P ? dir + f : 'assets/' + f)), img: async (f, o) => { const t = await tr(img(key(f), o)); own.push(t); return t; }, shared: (f, o) => tr(img(f, o)),
    scenes: SCN.filter(q => q.world === n), items: SCN.filter(q => q.world === n).flatMap(q => q.works.map(id => Object.assign(BY.get(id), { scene: q }))),
    async load(names) { const mt = await ctx.json('meta.json'); await Promise.all(Object.entries(names).map(async ([k, maps]) => { const [g, ...t] = await Promise.all([ctx.model(k), ...[...maps].map(q => ctx.img(`${k}_${q}.jpg`))]); M[key(k)] = { g }; [...maps].forEach((q, i) => M[key(k)][q] = t[i]); meta[key(k)] = mt[k]; })); },
    place: (k, group, mats, o) => place(key(k), group, mats, o), objects: o => tr(objects({ X, M, img, COARSE, pack: n, ...o }).then(r => { own.push(...r.own); return r; })) }; return ctx;
}
/* 讀取進度：檔案佔七成，其餘是組裝、編譯與把貼圖送上顯示卡。每一步之間讓出一格，畫面才不會停住 */
const LP = new Map(), follow = n => { const s = LP.get(n) || { n: 0, d: 0, p: 0 }; LP.set(n, s); return pr => { s.n++; Promise.resolve(pr).then(() => { s.d++; s.p = Math.max(s.p, .70 * s.d / Math.max(s.n, 8)); }, () => { }); return pr; }; }, stage = (n, p) => { const s = LP.get(n); if (s) s.p = Math.max(s.p, p); }, rest = () => new Promise(r => { const t = setTimeout(r, 120); requestAnimationFrame(() => setTimeout(() => { clearTimeout(t); r(); })); });
let pkT = 0; function peek(n) { clearTimeout(pkT); if (!n || !WORLDS[n] || WC.has(n) || QS.has('still')) return; pkT = setTimeout(() => { if (!st.busy && !tv && !pas) loadW(n).then(trim, () => { }); }, 450); } // 停在某個世界的門或符印上，就先在背景讀
const loadW = n => { if (WC.has(n)) return WC.get(n); const p = (async () => {
  const [mod] = await Promise.all([WORLDS[n].load(), loadWarp()]), ctx = context(n, WORLDS[n].dir), w = await mod.build(ctx); stage(n, .74); await rest(); w.id = n; w.own = ctx.own;
  if (w.grade) { w.post = new THREE.PostProcessing(renderer); w.post.outputColorTransform = false; w.post.outputNode = w.grade(outN, bloom); }
  if (w.makeTransit) w.transit = w.makeTransit({ ...ctx, src: warp.src, dst: warp.dst, world: w });
  const c = new THREE.PerspectiveCamera(60, 1, .1, 2400), o = { p: V3(), q: V3(), up: V3() }; w.pose(0, o); c.position.copy(o.p); c.up.copy(o.up); c.lookAt(o.q); c.updateMatrixWorld();
  if (!QS.has('still')) {
    await RT0(rtS, w.scene, c); stage(n, .84); await rest(); if (w.transit) await RT0(rtS, w.transit.S, w.transit.cam); stage(n, .88); await RT0(warp.dst, w.scene, c); stage(n, .92);
    for (let i = 0; i < ctx.own.length; i++) { await rest(); try { renderer.initTexture(ctx.own[i]); } catch { } stage(n, .92 + .05 * (i + 1) / ctx.own.length); } // 一格只送一張貼圖
    await rest(); keep(() => { const t = renderer.getRenderTarget(); w.tick(U.t.value, c, null, 0); renderer.setRenderTarget(rtS); renderer.render(w.scene, c); renderer.setRenderTarget(t); }); await rest(); // 先畫一次，幾何也送上去
  } stage(n, 1); return w;
})(); WC.set(n, p); p.catch(() => WC.delete(n)); return p; }, load8 = () => loadW(8);
function trim(w) { // 只保留最近去過的 2 個世界（第 8 世界常駐），其餘釋放記憶體
  if (!w || w.id === 8) return; const i = LRU.indexOf(w); if (i >= 0) LRU.splice(i, 1); LRU.push(w); while (LRU.length > 2) { const k = LRU.findIndex(q => q !== cx && q !== w); if (k < 0) break; const o = LRU.splice(k, 1)[0]; LP.delete(o.id); WC.delete(o.id); o.dispose?.(); o.transit?.dispose?.(); [o.scene, o.transit?.S].forEach(sc => sc?.traverse(m => { if (!m.isMesh && !m.isSprite && !m.isPoints && !m.isLine) return; m.geometry?.dispose?.(); [].concat(m.material).forEach(q => q?.dispose?.()); m.dispose?.(); })); o.own.forEach(t => t.dispose()); const P = WORLDS[o.id].dir; Object.keys(M).forEach(k => k.startsWith(P) && delete M[k]); }
}
const keep = f => { const s = [U.day, U.lines, U.logo, U.hell, U.pull, U.streak, U.spark].map(q => [q, q.value]), sp = U.sp.value.clone(), v = [G.gate, G.nave, G.film, G.hall].map(q => [q, q.visible]), cp = U.cam.value.clone(), e = PU.exp.value; f(); s.forEach(([q, x]) => q.value = x); U.sp.value.copy(sp); v.forEach(([q, x]) => q.visible = x); U.cam.value.copy(cp); PU.exp.value = e; };
function snap(rt, w, p, up) { // 在指定位置拍下 360 度環境
  const c = { position: p, quaternion: camera.quaternion }; if (w) w.tick(U.t.value, c, null, 0); else { U.cam.value.copy(p); setZone(p.z, U.t.value); dome.position.copy(p); } spark.visible = false; warp.capture(rt, w ? w.scene : scene, p, up); spark.visible = true; return w ? w.exp : PU.exp.value;
}
async function travel(to, u0 = 0, dir = 'fwd') { // dir：fwd 向前、down 墜落、up 向上、side 側面、back 倒退
  if (st.busy || pas || tv || st.dep) return; if (to && !WORLDS[to]) return ui.toast('這個世界還在建造'); if (to === (cx ? cx.id : 0)) { if (cx) scrollTo({ top: 0, behavior: 'smooth' }); return; } st.busy = 1; try {
    if (st.sel) release(); clearTimeout(pkT); const L = SUM.loading, p = to ? loadW(to) : loadWarp(); let ok = 0, stay = 0; p.then(() => ok = 1, () => ok = 1); await Promise.race([p, new Promise(r => setTimeout(r, 160))]);
    if (!ok) { ui.tip(null); hov(null); ui.lock(true); L.show(to, () => { stay = 1; L.hide(); ui.lock(false); ui.toast('留在這裡，那一頭會繼續準備'); }); const t0 = now(); try { while (!ok || now() - t0 < 1.1) { L.set(to ? LP.get(to)?.p || 0 : Math.min(.9, (now() - t0) / 4)); await rest(); if (stay) return; } if (stay) return; await p; } catch (e) { L.hide(); ui.lock(false); throw e; } } await p; const dest = to ? await WC.get(to) : null, srcW = cx; st.tw = null; ui.tip(null); hov(null);
    let eD = 1; const a = { p: V3(), q: V3(), up: V3(0, 1, 0) }; if (dest) dest.pose(u0, a); else { pose(u0, a); a.up.copy(UPY); } if (!RM) { if (L.on) await rest(); const op = st.open; st.open = 1; keep(() => { eD = snap(warp.dst, dest, a.p.clone(), a.up); }); st.open = op; } if (stay) return; if (L.on) { await L.done(); ui.lock(false); } // 目的地的環境先拍好，過場中途就不必停下來拍
    const land = () => { cur.up.set(0, 1, 0); cx = dest; trim(dest); st.open = 1; st.u = st.uT = u0; scrollTo(0, u0 * maxS()); path(u0, cur); st.sx = st.sy = 0; if (RM || dest?.transit) hist = 0; st.off = 0; ui.world(to); history.replaceState(null, '', to ? '#w' + to : location.pathname + location.search); };
    if (RM) { ui.fade(true); await new Promise(r => setTimeout(r, 420)); land(); ui.fade(false); return; }
    const begin = () => {
      let eS; const asp = W / H; keep(() => { eS = snap(warp.src, srcW, camera.position.clone(), cur.up); });
      a.fov = a.fov * (asp < 1 ? 1.28 : asp < 1.4 ? 1.1 : 1); tv = dest?.transit || warp; tv.start({ camera, arrive: a, expS: eS, expD: eD }); st.warp = { land, eS, eD, a: srcW?.post, b: dest?.post }; ui.warp(true); ui.lock(true);
    };
    if (dest?.transit || srcW?.leave) { st.dep = { to: { id: to, world: dest, skin: dest?.skin || null }, t: 0, dir, p: camera.position.clone(), q: camera.quaternion.clone(), fov: camera.fov, up: cur.up.clone(), src: srcW, begin }; ui.warp(true); ui.lock(true); } else begin();
  } catch (e) { console.error(e); tv = null; SUM.loading.hide(); ui.busy(null); ui.toast('這個世界暫時打不開'); } finally { st.busy = 0; }
}
const DEP = 2, DV = V3(), DQ = new THREE.Quaternion(); function depart(dt) { // 0–2 秒的離開：鏡頭依方向移動，出發的世界可用 leave(k, dir) 讓自己瓦解
  const d = st.dep; d.t = Math.min(DEP, d.t + dt); const k = d.t / DEP, e = k * k * (3 - 2 * k) * k, ax = { fwd: [0, 0, -2.6], back: [0, 0, 3], down: [0, -1.6, -1], up: [0, 3, -1], side: [2.4, 0, -1] }[d.dir] || [0, 0, -2.6], rot = { down: [-.9, 0, 0], up: [.7, 0, 0], side: [0, -.35, -.6] }[d.dir] || [0, 0, 0];
  camera.position.copy(d.p).add(DV.set(...ax).multiplyScalar(e).applyQuaternion(d.q)); camera.quaternion.copy(d.q).multiply(DQ.setFromEuler(new THREE.Euler(...rot.map(x => x * e)))); camera.fov = d.fov + 16 * e; camera.updateProjectionMatrix(); camera.updateMatrixWorld(); st.kick = .55 * e; d.src?.leave?.(k, d.dir, d.to); if (k < 1) return; const go = d.begin; cur.up.set(0, 1, 0).applyQuaternion(camera.quaternion); st.dep = null; const s = d.src; try { go(); } catch (e) { console.error(e); tv = null; ui.warp(false); ui.lock(false); ui.toast('這個世界暫時打不開'); } s?.leave?.(0, d.dir, d.to); if (d.skip && tv) tv.st.t = tv.LEN - .25;
}
function warpFrame(dt) { // 穿越期間的畫面：同一條後製管線，換成過場自己的場景
  const w = tv, end = w.tick(dt * (w.custom ? 1 : w.LEN / 10)), k = w.custom ? w.u.k.value : smooth(.52, .72, w.st.k), e = Math.exp(Math.log(st.warp.eS) * (1 - k) + Math.log(st.warp.eD) * k); w.u.eS.value = st.warp.eS / e * w.st.dim; w.u.eD.value = st.warp.eD / e; PU.exp.value = e; PU.vol.value = 0; PU.vig.value = 1; PU.flash.value = w.st.flash || 0; PU.kick.value = w.st.kick; PU.asp.value = W / H; if (w.custom) U.cam.value.copy(w.cam.position); else U.cam.value.set(0, 0, 0); U.calm.value = 1;
  const ao = PU.ao.value; render(w.S, w.draw(W / H), (k < .5 ? st.warp.a : st.warp.b) || post); PU.ao.value = ao; fr++; if (end) { w.stop(); tv = null; ui.warp(false); ui.lock(false); st.warp.land(); }
}

/* ---------- 走進金字塔：10 秒過場 ---------- */
const PAS = makePassage({ X, GPU, COARSE }), U_OUT = .150, uAt = z => { const o = { p: V3(), q: V3() }; let a = .06, b = .122; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; pose(m, o); o.p.z > z ? a = m : b = m; } return b; }, DOOR = PAS.water.position.z, U_IN = uAt(DOOR + 2.1), U_TH = uAt(DOOR + .12), U_BK = uAt(DOOR - 1.4); G.gate.add(PAS.water); let pas = null;
const pyramid = PY.setup(renderer, {
  gate: G.gate, passage: PAS, still: QS.has('still'), reduced: RM
});
SIG.casters.forEach(m => pyramid.addCaster(m));
function enter(to = U_OUT) { if (pas || RM) return; if (st.sel) release(); st.tw = null; hov(null); { const u0 = Math.min(st.u, U_IN), o = { p: V3(), q: V3() }; pose(u0, o); pas = { t: -clamp((o.p.z - DOOR - 2.1) / 21, 0, 4.6), to: Math.max(to, U_OUT), u0 }; pas.w = -pas.t; } ui.tip(null); ui.lock(true); ui.warp(true); }
function passFrame(dt) { // 回傳 true 代表這一格由過場場景自己畫
  pas.t += dt; const t = pas.t; PAS.touch.value = Math.max(0, t);
  if (t < 0) { const k = 1 + t / pas.w; st.u = st.uT = pas.u0 + (U_IN - pas.u0) * (k * k * (3 - 2 * k)); st.fl = 0; return false; }
  if (t >= PT.end) { st.u = st.uT = Math.min(pas.to, U_OUT); if (pas.to > U_OUT + .01) st.uT = pas.to; scrollTo(0, st.uT * maxS()); pas = null; st.fl = 0; ui.lock(false); ui.warp(false); return false; }
  if (t < PT.in) { const k = t / PT.in; st.u = st.uT = U_IN + (U_TH - U_IN) * k ** 1.9; st.fl = smooth(PT.in - .22, PT.in, t) * .8; return false; }
  if (t >= PT.out) { const k = clamp((t - PT.out) / (PT.end - PT.out), 0, 1); st.u = st.uT = U_BK + (U_OUT - U_BK) * (1 - (1 - k) ** 2.4); PAS.touch.value = -1; st.fl = .6 * (1 - smooth(0, .55, t - PT.out)); if (!pas.o) { pas.o = 1; hist = 0; } return false; }
  if (!pas.m) { pas.m = 1; hist = 0; } const s = PAS.tick(t); PAS.cam.aspect = W / H; PAS.cam.fov *= W / H < 1 ? 1.25 : 1; PAS.cam.updateProjectionMatrix(); PU.exp.value = 2.0; PU.vol.value = 0; PU.vig.value = 1; PU.flash.value = Math.max(.8 * (1 - smooth(0, .45, t - PT.in)), .6 * smooth(PT.out - .35, PT.out, t)); PU.kick.value = s.kick; PU.asp.value = W / H; U.cam.value.copy(PAS.cam.position); U.day.value = 0; U.lines.value = 1; U.sp.value.w = 0; render(PAS.S, PAS.cam); fr++; return true;
}

/* ---------- 指向與點選 ---------- */
const ray = new THREE.Raycaster(), nd = new THREE.Vector2();
function pick(x, y) {
  nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); if (cx) return cx.pick(ray.ray); let best = null; const take = (h, id) => { if (h && (!best || h.distance < best.d)) best = { d: h.distance, id }; };
if (G.nave.visible) { ray.far = 19; const h = ray.intersectObject(coverMesh, false)[0]; if (h) LAY[h.instanceId].b && take(h, LAY[h.instanceId].b.id); }
  return best?.id;
}
function pickRow(x, y) { if (hero.on?.type !== 'book' || !hero.book.visible || !page || now() - hero.on.t0 < 3) return null; nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); ray.far = 20; const h = ray.intersectObject(HB.rp, false)[0]; return h ? page.rows.find(r => h.uv.y >= r.y0 && h.uv.y <= r.y1)?.id || null : null; }
function hovRow(id) { if (!page || page.hi === id) return; drawR(page.o, page.rel, id); cv.style.cursor = id ? 'pointer' : ''; }
let dn = null; const cv = ui.canvas; addEventListener('pointermove', e => { st.mx = e.clientX / W - .5; st.my = e.clientY / H - .5; st.px = e.clientX; st.py = e.clientY; st.mv = e.target === cv; if (!st.mv) hov(null); });
cv.addEventListener('pointerdown', e => dn = [e.clientX, e.clientY, scrollY]);
cv.addEventListener('click', e => { if (dn && Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) > 8) return; const row = pickRow(e.clientX, e.clientY); if (row) return select(row); const id = st.tw ? null : pick(e.clientX, e.clientY); if (!cx && !st.sel && !st.tw && G.film.visible) { const h = SIG.pick(ray.ray); if (h) { SIG.hover(null); return WORLDS[h.w] ? travel(h.w, h.s && WC.has(h.w) ? 0 : 0, SIG.dir(h.w)) : SUM.works(h.w); } return; } if (st.sel) { if (id && id !== st.sel && (cx || REC.get(id).type !== 'book')) select(id); else release(); } else if (id) select(id); });
let hv = null; function hov(id) { if (id === hv) return; if (cx) { const r = id && cx.REC.get(id); cx.uHov.value = r ? r.i : -1; hv = id; cv.style.cursor = id ? 'pointer' : ''; ui.tip(r?.o || null, st.px, st.py); return; } const old = hv && REC.get(hv); if (old?.type === 'book' && hv !== st.sel) slide(old, 0); hv = id; const r = id && REC.get(id); uHovB.value = r?.type === 'book' ? r.i : -1; MED.uHov.value = r?.type === 'film' ? r.i : -1; if (r?.type === 'book') slide(r, 1); cv.style.cursor = id ? 'pointer' : ''; ui.tip(r?.o || null, st.px, st.py); }
const SL = new Map(); function slide(r, to) { const s = SL.get(r.i) || { v: 0, r }; s.to = to; SL.set(r.i, s); }

/* ---------- 主迴圈 ---------- */
const clock = new THREE.Clock(), up = V3(0, 1, 0); let slow = 0, fr = 0, hidden = false; const lerp = (a, b, k) => a + (b - a) * k;
function setZone(z, t) {
  const o = st.open, rise = smooth(.10, .84, o), ins = smooth(-8, -22, z);
  G.gate.visible = z > -40; PAS.water.visible = !RM && o > .98; PAS.mk.value = z < DOOR ? 1 : smooth(40, 8, z); G.gate.position.y = (rise - 1) * 84; G.hall.visible = rise > .999 && z < 60; G.nave.visible = false; G.film.visible = G.hall.visible && z < 30;
  U.day.value = 1 - smooth(.10, .85, o); U.wet.value = lerp(1, .30, U.day.value); U.hell.value = smooth(.3, .95, o) * smooth(-22, -4, z); U.lines.value = smooth(.45, 1, o); U.logo.value = smooth(.7, 1, o) * (.94 + .06 * Math.sin(t * .6)); U.pull.value = smooth(.2, .7, o) * smooth(34, 12, z) * smooth(-12, -2, z); X.fogK.value = lerp(lerp(.0062, .0040, o), .0030, ins);
  // 星芒：一開始在地平線，金字塔升起後收進門洞深處
  const s = [0, lerp(1.5, 4.2, rise), lerp(4, -52, rise), lerp(60, 26, rise), lerp(1, .5, rise) * (1 - ins), 1]; spark.position.set(s[0], s[1], s[2]); spark.scale.setScalar(s[3]); U.spark.value = s[4] * (1 + .8 * Math.exp(-((o - .14) ** 2) * 160)); U.streak.value = s[5]; spark.quaternion.copy(camera.quaternion);
  PU.vol.value = G.hall.visible ? .0052 * U.logo.value * smooth(10, -14, z) * (1 - .55 * smooth(38, 60, camera.position.y)) : 0; U.sp.value.set(s[0], s[1], s[2], z > -9 ? 7 * smooth(.4, 1, o) : 0); { const k = PAS.water.visible && z > DOOR ? PAS.mk.value : 0; U.spc.value.setRGB(1 - .62 * k, .55 + .07 * k, .26 + .74 * k); if (k) { U.sp.value.set(s[0], lerp(s[1], 2.6, k), lerp(s[2], DOOR + 1.1, k), lerp(7, 8, k) * (1 + .12 * Math.sin(t * 2.1) + .05 * Math.sin(t * 5.3))); } }  PU.exp.value = lerp(2.7 * (1 + .30 * ins), 1.45, U.day.value); PU.vig.value = 1 - .5 * U.day.value; dome.position.copy(camera.position);
}
function heroTick(t) {
  const h = hero.on; if (!h || !h.g.visible) return; const e = t - h.t0, a = RM ? 1 : ease(clamp(e / 1.25, 0, 1)), op = RM ? 1 : ease(clamp((e - 2.3) / 1.5, 0, 1)), g = h.g, { hp, r } = h; HKEY.value.copy(hp.cam).addScaledVector(hp.up || UPY, 1.5).add(V3(.3, 0, .4));
  const av = (innerWidth > 760 ? W - Math.min(404, W * .5) : W) / H, vis = 2 * Math.tan(camera.fov * Math.PI / 360) * hp.cam.distanceTo(hp.p) * av, fit = Math.min(1, vis * .93 / (h.type === 'book' ? 1.72 : 1.46));
  const bob = RM ? 0 : Math.sin(t * 1.1) * .012 * op, face = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(hp.cam, hp.p, hp.up || up));
  if (h.type === 'book') {
    const m = r.w ? (r.m ||= new THREE.Matrix4().compose(r.p, new THREE.Quaternion().setFromRotationMatrix(r.q.seat), V3(1, 1, 1))) : bookMats[r.i], p0 = V3(), q0 = new THREE.Quaternion(), s0 = V3(); m.decompose(p0, q0, s0); if (!r.w) p0.add(X.bobAt(r.ph, U.t.value, U.calm.value, V3())); const out = p0.clone().addScaledVector(r.n, .9), k1 = clamp(a / .42, 0, 1), k2 = clamp((a - .30) / .70, 0, 1), k2e = ease(k2); g.position.lerpVectors(p0, out, ease(k1)).lerp(hp.p, k2e); const tilt = new THREE.Quaternion().setFromEuler(new THREE.Euler(-.16 * op, -.22 * (1 - op) + .06, 0)); g.quaternion.slerpQuaternions(q0, face.clone().multiply(tilt), k2e); g.scale.lerpVectors(s0, V3(fit, fit, fit), k2e); g.position.y += bob; g.translateX(.30 * op * fit);
    HB.lid.rotation.y = -op * 2.86; HB.leaves.forEach((l, i) => { const k = RM ? 1 : ease(clamp((e - 2.6 - i * .13) / 1.05, 0, 1)); l.rotation.y = -k * (2.74 - i * .02); l.material.userData.bend.value = Math.sin(k * Math.PI) * 2.0 + .001; l.position.z = .103 + (1 - k) * i * .0008 + k * (.018 - i * .001); l.visible = op > 0 && k < .985; });
  } else {
    const p0 = r.p; g.position.lerpVectors(p0, hp.p, a); const q0 = face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI * 1.5, 0))); g.quaternion.slerpQuaternions(q0, face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-.05, .30 - .22 * op, 0))), a); g.scale.setScalar(fit * hp.scale * (.12 + .88 * a)); g.position.y += bob; g.translateX(.38 * op * fit); HD.lid.rotation.y = -op * 2.35; HD.spin.rotation.z = -t * .9 * op;
  }
}
function frame(dt) {
  if (tv || pas) SUM.draw(dt, true); const t = U.t.value; let d = null; if (tv) return warpFrame(dt); if (pas && passFrame(dt)) return;
  if (st.tw) { const w = st.tw, k = clamp((now() - w.t0) / w.d, 0, 1), e = w.flash === 1 ? k * k : w.flash === -1 ? 1 - (1 - k) ** 3 : ease(k); cur.p.lerpVectors(w.a.p, w.b.p, e); cur.q.lerpVectors(w.a.q, w.b.q, e); cur.fov = w.a.fov + (w.b.fov - w.a.fov) * e; cur.roll = (w.a.roll || 0) + ((w.b.roll || 0) - (w.a.roll || 0)) * e; w.a.up ||= cur.up.clone(); w.b.up ||= w.flash === 1 ? w.a.up : st.sel && rec(st.sel).up || (cx ? w.a.up : UPY); cur.up.lerpVectors(w.a.up, w.b.up, e).normalize(); st.flash = w.flash === 1 ? smooth(.35, 1, k) : w.flash === -1 ? 1 - smooth(0, .5, k) : 0; if (k >= 1) { st.tw = null; if (w.then) { w.then(); } } }
  else if (!st.sel) { const o = st.u; st.u += (st.uT - st.u) * (RM ? 1 : 1 - Math.exp(-dt * 3.4)); d = (st.u - o) / Math.max(dt, .001); path(st.u, cur); st.flash = pas ? st.fl : 0; if (!pas && !cx && !RM && o < U_IN && st.u >= U_IN && st.live !== 0) enter(st.uT > .2 ? st.uT : U_OUT); }
  st.kick += ((d ? clamp(Math.abs(d) * 5 - .25, 0, .55) : 0) + (st.flash ? .8 : 0) + (!cx && !st.sel && !st.tw && (st.u > .088 && st.u < .145) ? Math.sin((st.u - .088) / .057 * Math.PI) * .55 : 0) - st.kick) * (1 - Math.exp(-dt * 7)); st.sx += (st.mx - st.sx) * (1 - Math.exp(-dt * 3)); st.sy += (st.my - st.sy) * (1 - Math.exp(-dt * 3));
  camera.position.copy(cur.p); const right = V3().subVectors(cur.q, cur.p).cross(cur.up).normalize(); camera.up.copy(cur.up).multiplyScalar(Math.cos(cur.roll)).addScaledVector(right, Math.sin(cur.roll)); const amp = RM ? 0 : st.sel ? .10 : .32; camera.position.addScaledVector(right, st.sx * amp * 2 + (RM ? 0 : Math.sin(t * .37) * .03)); camera.position.addScaledVector(cur.up, -st.sy * amp + (RM ? 0 : Math.sin(t * .5) * .025)); if (!cx) camera.position.y = Math.max(.35, camera.position.y); camera.lookAt(cur.q);
  const asp = W / H; camera.fov = cur.fov * (asp < 1 ? 1.28 : asp < 1.4 ? 1.1 : 1); st.off += (st.offT - st.off) * (1 - Math.exp(-dt * 4)); const po = ui.panelOffset(); if (st.off > .002) camera.setViewOffset(W, H, po[0] * st.off, po[1] * st.off, W, H); else camera.clearViewOffset(); camera.updateProjectionMatrix();
  if (st.dep) { depart(dt); if (tv) return warpFrame(0); }
  if (st.open < 1 && st.live) st.open = Math.min(1, st.open + dt / (st.uT > .01 ? 2.6 : 6.5)); camera.updateMatrixWorld(); U.cam.value.copy(camera.position); U.calm.value = RM ? 0 : 1; if (cx) { cx.tick(t, camera, st.sel, dt); PU.vol.value = 0; PU.exp.value = cx.exp; PU.vig.value = 1; } else { setZone(camera.position.z, t); MED.tick(t, camera, st.sel, dt, RM); pyramid.slide(t, dt, st.sel, ql); } if (st.mv) { nd.set(st.px / W * 2 - 1, 1 - st.py / H * 2); ray.setFromCamera(nd, camera); U.ptr.value.copy(ray.ray.origin).addScaledVector(ray.ray.direction, 5); } heroTick(now());
  if (SL.size) { for (const [i, s] of SL) { s.v += (s.to - s.v) * (1 - Math.exp(-dt * 10)); if (cx || REC.get(st.sel)?.i !== i || REC.get(st.sel)?.type !== 'book') setBook(i, T(s.r.n.x * .17 * s.v, 0, s.r.n.z * .17 * s.v).multiply(bookMats[i])); if (s.to === 0 && s.v < .003) { if (!(REC.get(st.sel)?.i === i)) setBook(i, bookMats[i]); SL.delete(i); } } }
  if (st.mv && !st.tw && !COARSE && fr % 3 === 0) { hov(st.sel ? null : pick(st.px, st.py) || null); if (st.sel) hovRow(pickRow(st.px, st.py)); if (hv) ui.tip(rec(hv).o, st.px, st.py); if (!cx) { const h = !st.sel && G.film.visible && !SUM.mode ? SIG.pick(ray.ray) : null; SIG.hover(h); if (h?.w !== st.pk) { st.pk = h?.w; peek(h?.w); } cv.style.cursor = h ? 'pointer' : ''; ui.tip(h ? h.tip : null, st.px, st.py); } }
  const z = camera.position.z; let sec = null; if (cx) ui.hudW(st.sel ? null : cx.lvAt(st.u), st.sel); else if (!st.sel && st.u > .15) { const w = SIG.near(st.u); sec = w ? [rows[0].worlds[w - 1][0], WORLDS[w] ? '門開著' : '還沒打通'] : null; } if (!cx) ui.hud(st.sel ? CH[{ b: 'books', f: 'films', d: 'docs' }[REC.get(st.sel).o.k]] + .001 : st.u, sec, st.sel, CH);
  U.dt.value = Math.min(dt, .04); PU.flash.value = st.flash; PU.kick.value = RM ? 0 : st.kick; PU.asp.value = asp; if (!cx && fr % (!ql ? 4 : COARSE ? 3 : 2) === 0) { if (!ql) X.auroraRT.setSize(320, 320); renderer.setRenderTarget(X.auroraRT); aq.render(renderer); renderer.setRenderTarget(null); } if (G.dust && !cx) renderer.compute(G.dust.step); render(); fr++; SUM.draw(dt, !!(pas || tv || st.dep));
}
let ql = Q; function downgrade() { // 跑不動時先降解析度，再關倒影與環境遮蔽
  if (DPR > .95) { DPR = Math.max(.9, DPR * .8); resize(); }
  else if (ql > 0) {
    ql--; hist = 0;
    ground.material.dispose(); if (RF) ground.remove(RF.target); ground.material = X.groundMat(false, !ql);
    qL.material.dispose(); qL.material = lighting(ql).material;
    if (!ql) { PU.ao.value = 0; qT.material.dispose(); qT.material = X.taaQuad(texN(rtL.texture), dep, hisN, true).material; }
  } else if (DPR > .7) { DPR = .68; resize(); }
}
const pf = QS.has('perf') && document.body.appendChild(Object.assign(document.createElement('pre'), { style: 'position:fixed;left:8px;bottom:8px;z-index:99;margin:0;padding:6px 8px;background:#000b;color:#fff;font:12px/1.5 monospace' })); let pt = performance.now(), pn = 0;
let cpuMs = 0, gpuMs = 0, gq = 0; function perf(c) { pn++; cpuMs += (c - cpuMs) * .08; if (!gq) { gq = 1; const f0 = fr; renderer.resolveTimestampsAsync('render').then(v => { if (v > 0) gpuMs += (v / Math.max(1, fr - (perf.f || f0)) - gpuMs) * .2; perf.f = fr; gq = 0; }, () => {}); } const n = performance.now(); if (n - pt < 500) return; const i = renderer.info.render; pf.textContent = `${GPU ? 'WebGPU' : 'WebGL2'} 畫質 ${ql}  ${rtS.width}×${rtS.height}\n${(pn * 1000 / (n - pt)).toFixed(0)} FPS  CPU ${cpuMs.toFixed(1)} ms  GPU ${gpuMs ? gpuMs.toFixed(1) + ' ms' : '無法量測'}\n${i.drawCalls} 次繪製  ${(i.triangles / 1e3).toFixed(0)}k 三角形`; pt = n; pn = 0; }
function loop() { if (hidden) return; const dt = Math.min(clock.getDelta(), .06); if (!RM || true) U.t.value += RM ? 0 : dt; const c0 = performance.now(); frame(dt); const c1 = performance.now() - c0; if (fr > 40 && fr < 900) { slow += dt > .030 ? 1 : 0; if (fr % 60 === 0) { if (slow > 34) downgrade(); slow = 0; } } if (pf) perf(c1); requestAnimationFrame(loop); }
function resize() { W = innerWidth; H = innerHeight; renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); camera.aspect = W / H; }
addEventListener('resize', resize); document.addEventListener('visibilitychange', () => { const h = document.hidden; if (hidden && !h) { hidden = h; clock.getDelta(); requestAnimationFrame(loop); } hidden = h; }); resize();

ui.progress(.9, '編譯著色器'); U.cam.value.set(0, 2, 60); if (G.dust) await renderer.computeAsync(G.dust.init);
if (!RM && !QS.has('still')) { PAS.tick(3); await RT0(rtS, PAS.S, PAS.cam); }
ui.progress(1, '完成');
function route() { if (location.hash.length > 1) st.open = 1; const h = location.hash.slice(1); if (h.startsWith('i-') && BY.has(h.slice(2))) { if (cx) return; const r = REC.get(h.slice(2)); st.u = st.uT = r.u; pose(st.u, cur); select(h.slice(2)); } else if (/^w\d+$/.test(h) && WORLDS[h.slice(1)]) { if (cx?.id !== +h.slice(1)) travel(+h.slice(1)); } else if (CH[h] != null) { st.u = st.uT = CH[h]; scrollTo(0, CH[h] * maxS()); pose(st.u, cur); } }
route(); addEventListener('hashchange', route); if (!QS.has('still')) frame(.016); ui.ready(); setTimeout(() => st.live = true, 900); if (!QS.has('still')) setTimeout(() => loadWarp().catch(e => console.warn(e)), 1500); window.__p = { enter, get pas() { return pas; }, load8, travel, get cx() { return cx; }, loadW, get warp() { return tv || warp; }, get tv() { return tv; }, get w8() { return cx; }, cam: camera, st, frame, pose, cur, select, release, REC, U, G, renderer, ordered, LAY, scene, post, bloom, render, rtS, rtA, rtL, rtH, qL, qT, qA, aq, ground, dome, SUM, SIG, reset: () => hist = 0, Q, bookMats, hero, X, GPU, hold: v => { hidden = v; if (!v) loop(); } }; if (!QS.has('still')) requestAnimationFrame(loop);
