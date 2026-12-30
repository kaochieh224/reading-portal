import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { Reflector } from 'three/addons/objects/Reflector.js';
import * as S from './shaders.js';
import * as A from './art.js';
import { initUI } from './ui.js';

const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, COARSE = matchMedia('(pointer: coarse)').matches;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (x, a, b) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); };
const ui = initUI({ RM });
ui.progress(.02, '讀取清單');

/* ---------- 資料 ---------- */
const j = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r.json(); });
const [rows, meta, IM] = await Promise.all([j('data.json'), j('assets/meta.json'), j('assets/images.json').catch(() => ({}))]);
const THEMES = rows[0].themes, ITEMS = rows.slice(1), BY = new Map(ITEMS.map(o => [o.id, o]));
const books = ITEMS.filter(o => o.k === 'b'), films = ITEMS.filter(o => o.k === 'f'), docs = ITEMS.filter(o => o.k === 'd');
ui.setData({ ITEMS, THEMES, books, films, docs, IM });

/* ---------- 渲染器 ---------- */
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas: ui.canvas, antialias: false, powerPreference: 'high-performance' }); }
catch (e) { throw new Error('WebGL 無法使用', { cause: e }); }
let W = innerWidth, H = innerHeight, DPR = Math.min(devicePixelRatio || 1, COARSE ? 1.25 : 1.6);
renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); renderer.toneMapping = THREE.NoToneMapping; renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(45, W / H, .08, 260);
const Z = { nave: -1.7, bay: 6, n: 7, portal: -44.0, film0: -49, film1: -127, door: -139, rot: -152 };
const G = { ext: new THREE.Group(), nave: new THREE.Group(), film: new THREE.Group(), rot: new THREE.Group() }; Object.values(G).forEach(g => scene.add(g));
const U = { t: { value: 0 }, cam: { value: V3(0, 0, 0) } };
const fogU = () => ({ uFog: { value: new THREE.Color(0x05070a) }, uFogD: { value: .02 } });
const FOG = fogU(); // 全場共用
const SM = (vs, fs, u = {}, o = {}) => new THREE.ShaderMaterial({ vertexShader: vs.replaceAll('ZROT', (-Z.rot).toFixed(1)), fragmentShader: fs.replaceAll('ZROT', (-Z.rot).toFixed(1)), uniforms: { ...FOG, uTime: U.t, ...u }, ...o });
const ADD = { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide };
const tex = (img, o = {}) => { const t = new THREE.CanvasTexture(img); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; t.minFilter = THREE.LinearMipmapLinearFilter; Object.assign(t, o); return t; };

/* ---------- 載入模型與光照貼圖 ---------- */
const NAMES = ['bay', 'pier', 'portal', 'facade', 'wedge', 'panel', 'door', 'zoe', 'pendant', 'post'];
let done = 0; const tick = p => { done++; ui.progress(.05 + .45 * done / (NAMES.length * 3 + 2), '載入 3D 模型'); return p; };
const gl = new GLTFLoader(), IL = new THREE.TextureLoader();
const M = {}, model = n => j(`assets/${n}.json`).then(o => gl.parseAsync(Uint8Array.from(atob(o.glb), c => c.charCodeAt(0)).buffer, ''));
await Promise.all([...NAMES.map(async n => { const [g, a, b] = await Promise.all([model(n).then(tick), IL.loadAsync(`assets/${n}_A.jpg`).then(tick), IL.loadAsync(`assets/${n}_B.jpg`).then(tick)]); for (const t of [a, b]) { t.flipY = false; t.anisotropy = 4; t.colorSpace = THREE.NoColorSpace; } M[n] = { g: g.scene, a, b }; }), model('book').then(g => { M.book = tick(g).scene; }), model('dvd').then(g => { M.dvd = tick(g).scene; })]);
ui.progress(.55, '排版封面與畫格');
const ALLT = [...new Set(ITEMS.map(o => o.t + (o.a || '')).join('') + '接著看讀書電影紀錄片')].join('');
await Promise.race([Promise.all(['700 40px "Noto Sans TC"', '400 20px "Noto Sans TC"', '700 40px "Noto Serif TC"'].map(f => document.fonts.load(f, ALLT))).catch(() => { }), new Promise(r => setTimeout(r, 7000))]);

/* ---------- 共用貼圖 ---------- */
const surf = tex(A.surfaces(512), { colorSpace: THREE.NoColorSpace }); surf.wrapS = surf.wrapT = THREE.RepeatWrapping;
const glass = tex(A.glassTile(1024)); glass.wrapS = glass.wrapT = THREE.RepeatWrapping;
const env = { nave: new THREE.WebGLCubeRenderTarget(128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), rot: new THREE.WebGLCubeRenderTarget(128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }) };
const envI = { value: 0 };
const KIND = { marble: 0, wood: 1, brass: 2, dark: 3, cloth: 3, paper: 3 };
const LAMPC = { value: new THREE.Color(1, .70, .40) }, SKYN = { value: new THREE.Color(.42, .56, 1) };
const TUNE = { bay: [.80, .42], pier: [.80, .42], portal: [.80, .42], facade: [.75, .30], wedge: [1.0, .26], panel: [1.0, .26], door: [1.0, .26], zoe: [1.0, .26], pendant: [.8, .4], post: [.5, .3] };
// 把一件模型依材質拆開並實例化。mats: Matrix4[]，cols: 類別玻璃色
function place(name, group, mats, cols, o = {}) {
  const out = []; M[name].g.updateMatrixWorld(true);
  M[name].g.traverse(m => {
    if (!m.isMesh) return; const geo = m.geometry.clone().applyMatrix4(m.matrixWorld), mn = m.material.name.replace(/\.\d+$/, ''); let mat;
    if (mn === 'glass') { if (o.noGlass) return; mat = SM(S.ARCH_V, S.GLASS_F, { uGlass: { value: glass }, uPlane: { value: o.plane ?? 0 }, uGain: { value: o.gain ?? 1 }, uTint: { value: V3(o.tint ?? .45, 0, 0) } }, { side: THREE.DoubleSide }); if (o.planes) { geo.computeBoundingBox(); } }
    else if (mn === 'lamp') mat = SM(S.ARCH_V, S.GLOW_F, { uCol: { value: new THREE.Color(1, .74, .42).multiplyScalar(o.lamp ?? 4) } });
    else mat = SM(S.ARCH_V, S.ARCH_F, { uA: { value: M[name].a }, uB: { value: M[name].b }, uSurf: { value: surf }, uGlass: { value: glass }, uEnv: { value: env[o.env || 'nave'].texture }, uKA: { value: TUNE[name][0] * (meta[name]?.A ?? 1) }, uKB: { value: TUNE[name][1] * (meta[name]?.B ?? 1) }, uKind: { value: KIND[mn] ?? 0 }, uGobo: { value: o.gobo || 0 }, uEnvI: envI, uGlow: { value: name === 'facade' ? .55 : 0 }, uLamp: o.lampC || LAMPC, uSky: o.sky || SKYN }, { side: THREE.DoubleSide });
    const n = mats.length, im = new THREE.InstancedMesh(geo, mat, n), c = new Float32Array(n * 3); mats.forEach((q, i) => { im.setMatrixAt(i, q); c.set(cols ? cols[i] : [.6, .6, .6], i * 3); });
    geo.setAttribute('iCol', new THREE.InstancedBufferAttribute(c, 3)); im.frustumCulled = false; im.userData.kind = mn; group.add(im); out.push(im);
  }); return out;
}
const T = (x, y, z) => new THREE.Matrix4().makeTranslation(x, y, z), RY = a => new THREE.Matrix4().makeRotationY(a);

/* ---------- 書閣長廊：14 個書龕 ---------- */
const ALC = ['設計', '設計', '設計', '藝術與美學', '藝術與美學', '藝術與美學', '人文社科', '人文社科', '人文社科', '文學小說', '文學小說', '文學小說', '創作與職涯', '自我成長與人生'];
const bayM = [], bayC = [], pierM = [], pierC = [];
for (let k = 0; k < Z.n; k++) { bayM.push(T(0, 0, Z.nave - 6 * k), T(0, 0, Z.nave - 6 * k - 6).multiply(RY(Math.PI))); bayC.push(A.CAT[ALC[2 * k]].glass, A.CAT[ALC[2 * k + 1]].glass); }
for (let k = 0; k <= Z.n; k++) { pierM.push(T(0, 0, Z.nave - 6 * k), T(0, 0, Z.nave - 6 * k).multiply(RY(Math.PI))); const c = A.CAT[ALC[Math.min(13, 2 * k)]].glass; pierC.push(c, A.CAT[ALC[Math.min(13, 2 * k + 1)]].glass); }
const bayMeshes = place('bay', G.nave, bayM, bayC, { gobo: 1, plane: 0, gain: 1.25, tint: .5 });
place('pier', G.nave, pierM, pierC, { gobo: 1 });
place('portal', G.nave, [T(0, 0, Z.portal)], [[.4, .5, 1]], { gobo: 0, plane: 3, gain: 1.6, tint: .0 });
{ // 圓窗後方的封牆：把長廊與影廳隔開，只留圓洞
  const sh = new THREE.Shape(); sh.moveTo(-9, -1); sh.lineTo(9, -1); sh.lineTo(9, 14); sh.lineTo(-9, 14); sh.closePath(); const h = new THREE.Path(); h.absarc(0, 5, 3.0, 0, Math.PI * 2, true); sh.holes.push(h);
  const w = new THREE.Mesh(new THREE.ShapeGeometry(sh, 64), SM(S.ARCH_V, S.GLOW_F, { uCol: { value: new THREE.Color(.34, .32, .35) } }, { side: THREE.DoubleSide })); w.position.z = Z.portal - .12; G.nave.add(w);
}
place('pendant', G.nave, Array.from({ length: 6 }, (_, k) => T(0, 7.68, Z.nave - 6 * (k + 1))), null, { lamp: 3.2 });
// 天窗用平面映射：依高度切換
bayMeshes.filter(m => m.userData.kind === 'glass').forEach(m => { m.material.fragmentShader = m.material.fragmentShader.replace('if(uPlane<.5)p=vec2(vL.z/4.4,(vL.y-5.98)/4.4);', 'if(vL.y>11.)p=vec2(vL.x/6.,vL.z/6.); else if(uPlane<.5)p=vec2(vL.z/4.4,(vL.y-5.98)/4.4);'); });

/* 書的擺放：平放展示與立放穿插，像書店陳列 */
const REC = new Map(), LAY = [], alcItems = ALC.map(() => []);
{
  const byC = {}; books.forEach(b => (byC[b.c] ||= []).push(b)); const slots = {}; ALC.forEach((c, i) => (slots[c] ||= []).push(i));
  for (const c in byC) byC[c].forEach((b, i) => alcItems[slots[c][i % slots[c].length]].push(b));
  const SHELF = [.50, 1.95, 3.40], ORDER = [2, 3, 4, 5, 0, 1];
  alcItems.forEach((list, ai) => {
    const cells = [[], [], [], [], [], []]; list.forEach((b, i) => cells[ORDER[i % 6]].push(b));
    cells.forEach((cell, ci) => {
      if (!cell.length) return; const r = A.rng(ai * 31 + ci), z0 = ci % 2 ? 3.04 : .71, wide = 2.25, y0 = SHELF[ci >> 1];
      const d = cell.map(b => { const q = A.rng(A.hash(b.t + 'dim')); return { b, h: .90 + q() * .14, w: .93 + q() * .08, t: .62 + q() * .5 }; });
      let f = Math.min(d.length, Math.max(0, Math.floor((wide - .06 - d.length * .235) / .60))); if (f === d.length && f > 1 && r() < .5) f--;
      const flip = r() < .5; const face = d.slice(0, f), spine = d.slice(f); let x = z0 + .05;
      const sw = spine.reduce((s, q) => s + q.t * .24 + .006, 0), fw = face.reduce((s, q) => s + q.w * .82, 0), gap = Math.min(.16, (wide - .1 - sw - fw) / (f + 1));
      const putS = () => { spine.forEach((q, i) => { const th = q.t * .24; const lean = i === spine.length - 1 && spine.length > 1 && !flip ? .07 : 0; LAY.push({ ...q, ai, y: y0 + 1.15 * q.h / 2, lx: 5.03 + .41 * q.w, lz: x + th / 2 + (lean ? .045 : 0), ry: 0, lean, face: 0 }); x += th + .006 + (lean ? .09 : 0); }); x += gap; };
      const putF = () => face.forEach(q => { const hw = q.w * .41, a = .11; LAY.push({ ...q, ai, y: y0 + 1.15 * q.h / 2 * Math.cos(a) + .12 * q.t * Math.sin(a), lx: 5.27, lz: x + hw, ry: -Math.PI / 2, tilt: -a, face: 1 }); x += hw * 2 + gap; });
      if (flip) { putF(); putS(); } else { putS(); putF(); }
    });
  });
}
const NB = LAY.length, bookMats = [], quat = (e) => new THREE.Quaternion().setFromEuler(e);
/* 圖集：封面與書背。有真實封面就用真實封面 */
const TS = COARSE ? .5 : 1, FC = 22, FW = 186 * TS, FH = 260 * TS, SC = 42, SW = 97 * TS, SH = 456 * TS;
const cvF = A.canvas(FC * FW, Math.ceil(NB / FC) * FH), gF = cvF.getContext('2d'), cvS = A.canvas(SC * SW, Math.ceil(NB / SC) * SH), gS = cvS.getContext('2d');
const iF = new Float32Array(NB * 4), iS = new Float32Array(NB * 4), iBg = new Float32Array(NB * 3), iLamp = new Float32Array(NB * 3), iId = new Float32Array(NB);
LAY.forEach((q, i) => {
  A.drawCover(gF, i % FC * FW, Math.floor(i / FC) * FH, FW, FH, q.b); A.drawSpine(gS, i % SC * SW, Math.floor(i / SC) * SH, SW, SH, q.b);
  iF.set([i % FC * FW / cvF.width, Math.floor(i / FC) * FH / cvF.height, FW / cvF.width, FH / cvF.height], i * 4); iS.set([i % SC * SW / cvS.width, Math.floor(i / SC) * SH / cvS.height, SW / cvS.width, SH / cvS.height], i * 4);
  const c = new THREE.Color(A.coverStyle(q.b).bg); iBg.set([c.r, c.g, c.b], i * 3); iId[i] = i;
  const right = q.ai % 2 === 0, k = q.ai >> 1, zc = Z.nave - 6 * k - 3; iLamp.set([right ? 4.62 : -4.62, 5.24, zc], i * 3);
  const L = new THREE.Matrix4().compose(V3(q.lx, q.y, -q.lz), quat(new THREE.Euler(q.tilt || 0, q.ry, 0, 'YXZ')).premultiply(quat(new THREE.Euler(q.lean || 0, 0, 0))), V3(q.w, q.h, q.t));
  const Mx = (right ? T(0, 0, Z.nave - 6 * k) : T(0, 0, Z.nave - 6 * k - 6).multiply(RY(Math.PI))).multiply(L); bookMats.push(Mx);
  const p = V3(0, 0, 0).applyMatrix4(Mx); REC.set(q.b.id, { type: 'book', i, p, side: right ? 1 : -1, o: q.b, lay: q });
});
const texF = tex(cvF), texS = tex(cvS), bookU = { uFront: { value: texF }, uSpine: { value: texS }, uHov: { value: -1 } }; let coverMesh; const bookMeshes = [];
M.book.updateMatrixWorld(true);
M.book.traverse(m => {
  if (!m.isMesh || m.name.startsWith('open')) return; const part = m.name.includes('cover') ? 0 : m.name.includes('pages') ? 1 : 2, geo = m.geometry.clone().applyMatrix4(m.matrixWorld);
  for (const [n, a, s] of [['iF', iF, 4], ['iS', iS, 4], ['iBg', iBg, 3], ['iLamp', iLamp, 3], ['iId', iId, 1]]) geo.setAttribute(n, new THREE.InstancedBufferAttribute(a, s));
  const im = new THREE.InstancedMesh(geo, SM(S.BOOK_V, S.BOOK_F, { ...bookU, uPart: { value: part } }), NB); bookMats.forEach((q, i) => im.setMatrixAt(i, q)); im.frustumCulled = false; im.computeBoundingSphere(); G.nave.add(im); bookMeshes.push(im); if (part === 0) coverMesh = im;
});
const setBook = (i, m) => bookMeshes.forEach(b => { b.setMatrixAt(i, m); b.instanceMatrix.needsUpdate = true; });
/* 書龕銅牌 */
{
  const c = A.canvas(1024, 14 * 96), g = c.getContext('2d'); g.fillStyle = '#c9a25a'; g.fillRect(0, 0, 1024, 14 * 96); g.fillStyle = '#1c1206'; g.textBaseline = 'middle'; g.font = '700 58px "Noto Sans TC",sans-serif';
  ALC.forEach((n, i) => { g.textAlign = 'left'; g.fillText(n, 40, i * 96 + 50); g.textAlign = 'right'; g.font = '400 44px "Noto Sans TC",sans-serif'; g.fillText(alcItems[i].length + ' 本', 984, i * 96 + 50); g.font = '700 58px "Noto Sans TC",sans-serif'; });
  const t = tex(c); ALC.forEach((n, i) => { const p = new THREE.PlaneGeometry(1.04, .115), uv = p.attributes.uv; for (let q = 0; q < 4; q++) uv.setY(q, (i + .1 + .8 * (1 - uv.getY(q))) / 14); const m = new THREE.Mesh(p, new THREE.MeshBasicMaterial({ map: t, color: new THREE.Color(.62, .52, .38) })); const R = i % 2 === 0; m.position.set((R ? 1 : -1) * 4.896, 4.945, Z.nave - 6 * (i >> 1) - 3); m.rotation.y = R ? -Math.PI / 2 : Math.PI / 2; G.nave.add(m); });
}
/* 弧窗光束 */
{
  const g = new THREE.BufferGeometry(), v = [], uv = [], N = 8; for (let a = 0; a <= N; a++) for (const b of [0, 1]) { const s = a / N; v.push(5.95 - 5.6 * s, (b ? 7.9 : 6.0) - 6.9 * s * (b ? 1 : .92), 0); uv.push(s, b); }
  const ix = []; for (let a = 0; a < N; a++) ix.push(a * 2, a * 2 + 1, a * 2 + 2, a * 2 + 1, a * 2 + 3, a * 2 + 2); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix);
  const ms = [], cs = []; bayM.forEach((b, i) => { for (let q = -3; q <= 3; q++) { ms.push(b.clone().multiply(T(0, 0, -3 + q * .5))); const c = A.CAT[ALC[i]].glass, w = 1 - Math.abs(q) / 4.5; cs.push([(c[0] * .6 + .22) * w, (c[1] * .6 + .24) * w, (c[2] * .6 + .30) * w]); } });
  g.setAttribute('iCol', new THREE.InstancedBufferAttribute(new Float32Array(cs.flat()), 3)); const im = new THREE.InstancedMesh(g, SM(S.SHAFT_V, S.SHAFT_F, { uGain: { value: .085 } }, ADD), ms.length); ms.forEach((q, i) => im.setMatrixAt(i, q)); im.frustumCulled = false; im.renderOrder = 5; G.nave.add(im);
}
ui.progress(.72, '佈置入口與膠卷');

/* ---------- 入口：雨夜 ---------- */
place('facade', G.ext, [T(0, 0, 0)], [[.6, .6, .6]], { plane: 2, gain: 1.15, tint: 0 });
place('post', G.ext, [[-3.6, 6.2], [3.6, 6.2], [-9.2, 6.2], [9.2, 6.2], [-3.6, 15], [3.6, 15]].map(([x, z]) => T(x, 0, z)), null, { lamp: 5 });
{
  const r = A.rng(4), n = 46, im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), SM(S.CITY_V, S.CITY_F), n); for (let i = 0; i < n; i++) { const s = i % 2 ? 1 : -1, h = 7 + r() * 26, w = 6 + r() * 8, x = s * (17 + r() * 46), z = i < 26 ? -14 - r() * 40 : 4 + r() * 30; im.setMatrixAt(i, new THREE.Matrix4().compose(V3(i < 26 ? x : s * (24 + r() * 30), h / 2 - .5, z), new THREE.Quaternion(), V3(w, h, w))); } im.frustumCulled = false; G.ext.add(im);
  const sky = new THREE.Mesh(new THREE.SphereGeometry(180, 32, 20), SM(S.ARCH_V, S.SKY_F, {}, { side: THREE.BackSide, depthWrite: false })); G.ext.add(sky);
  if (!RM) { const N = COARSE ? 1400 : 3600, g = new THREE.InstancedBufferGeometry().copy(new THREE.PlaneGeometry(1, 1)); g.instanceCount = N; const p = new Float32Array(N * 3).map(() => r()); g.setAttribute('iP', new THREE.InstancedBufferAttribute(p, 3)); const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ vertexShader: S.RAIN_V, fragmentShader: S.RAIN_F, uniforms: { uTime: U.t, uCam: U.cam }, ...ADD })); m.frustumCulled = false; m.renderOrder = 9; m.userData.noRefl = 1; G.ext.add(m); }
}

/* ---------- 影廳：膠卷長廊 ---------- */
const genre = {}; films.forEach(f => genre[f.c] = (genre[f.c] || 0) + 1);
const ordered = films.slice().sort((a, b) => genre[b.c] - genre[a.c] || (a.c < b.c ? -1 : a.c > b.c ? 1 : 0)), NF = ordered.length;
const GC = 20, GW = 204, GH = 116, gs = COARSE ? .6 : 1, cvP = A.canvas(GC * GW * gs, Math.ceil(NF / GC) * GH * gs), gP = cvP.getContext('2d'); ordered.forEach((o, i) => A.drawFrame(gP, i % GC * GW * gs, Math.floor(i / GC) * GH * gs, GW * gs, GH * gs, o));
const texP = tex(cvP), filmU = { uFrames: { value: texP }, uGrid: { value: new THREE.Vector2(GC, Math.ceil(NF / GC)) }, uHov: { value: -1 }, uSel: { value: -1 }, uCount: { value: NF } };
const axis = z => { const t = Z.film0 - z; const e = smooth(0, 14, t) * smooth(78, 62, t); return V3(Math.sin(t * .105) * 3.1 * e, 4.7 + Math.sin(t * .071 + .6) * .9 * e - .4 * (1 - e), z); };
const strips = []; const NS = 10, PER = Math.ceil(NF / NS), FL = 1.92, HS = 1.34;
{
  const SEG = 6;
  for (let s = 0; s < NS; s++) {
    const side = s < 5 ? -1 : 1, row = s % 5, base = s * PER, cnt = Math.min(PER, NF - base), n = cnt * SEG, pos = [], uv = [], aS = [], aB = [], ix = [];
    const at = t => { const z = Z.film0 - 1.5 - t, a = axis(z), ang = (row - 1.7) * .36 + Math.sin(t * .10 + row * 1.3 + side) * .10, R = 3.75 + .55 * Math.sin(t * .13 + row * 2.1 + side * 1.7); const p = V3(a.x + side * Math.cos(ang) * R, Math.max(.95, a.y + Math.sin(ang) * R * 1.12), z); const nrm = a.clone().sub(p); nrm.z = 0; nrm.normalize(); const up = V3(-nrm.y * 0, 1, 0).addScaledVector(nrm, -nrm.y).normalize(); const tw = Math.sin(t * .17 + row * 1.9) * .16; up.applyAxisAngle(V3(0, 0, 1), tw * side); return { p, up, nrm }; };
    for (let i = 0; i <= n; i++) { const { p, up } = at(i / SEG * FL); for (const v of [0, 1]) { const q = p.clone().addScaledVector(up, (v - .5) * HS); pos.push(q.x, q.y, q.z); uv.push(0, v); aS.push(side < 0 ? i / SEG : cnt - i / SEG); aB.push(base); } if (i < n) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('aS', new THREE.Float32BufferAttribute(aS, 1)); g.setAttribute('aBase', new THREE.Float32BufferAttribute(aB, 1)); g.setIndex(ix); g.computeVertexNormals();
    const m = new THREE.Mesh(g, SM(S.FILM_V, S.FILM_F, filmU, { side: THREE.DoubleSide })); m.userData = { base, cnt, side }; G.film.add(m); strips.push(m);
    for (let f = 0; f < cnt; f++) { const u = side < 0 ? f + .5 : cnt - f - .5, { p, nrm } = at(u * FL); REC.set(ordered[base + f].id, { type: 'film', i: base + f, p, n: nrm, o: ordered[base + f] }); }
  }

}

/* 盡頭的放映機光：讓圓窗洞口與膠卷長廊中央亮起來 */
{
  const lamp = (w, x, y, z, g, u) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w), SM(S.SHAFT_V, S.PROJ_F, { uGain: { value: g }, uNear: { value: u[0] }, uFar: { value: u[1] }, uCore: { value: u[2] }, uTint: { value: new THREE.Color(1, .74, .44) } }, ADD)); m.geometry.setAttribute('iCol', new THREE.Float32BufferAttribute(new Float32Array(12).fill(1), 3)); m.position.set(x, y, z); m.renderOrder = 7; m.frustumCulled = false; G.film.add(m); return m; };
  lamp(46, 0, 5.0, Z.door + 5, .58, [6, 40, 70]); lamp(11, 0, 4.9, Z.portal - 5, .34, [5, 17, 9]);
}

/* ---------- 圓形放映廳 ---------- */
const rotM = a => T(0, 0, Z.rot).multiply(RY(a)), WA = Math.PI * 2 / 20, cvD = A.canvas(4 * 512, 5 * 288), gD = cvD.getContext('2d'), texD = tex(cvD); let screenMesh;
{
  const all = Array.from({ length: 20 }, (_, k) => rotM(-Math.PI / 2 + k * WA)); const o = { env: 'rot', gobo: 0, sky: { value: new THREE.Color(.50, .72, 1) } };
  place('wedge', G.rot, all, null, o); place('door', G.rot, [all[0]], null, o); place('zoe', G.rot, [T(0, 0, Z.rot)], null, { ...o, lamp: 7 });
  const cv = cvD, g = gD; docs.forEach((d, i) => A.drawFrame(g, i % 4 * 512, Math.floor(i / 4) * 288, 512, 288, d, true));
  const ms = place('panel', G.rot, all.slice(1), docs.map((_, i) => [i, 0, 0]), o); screenMesh = ms.find(m => m.userData.kind === 'glass');
  screenMesh.material = SM(S.ARCH_V, S.SCREEN_F, { uFrames: { value: texD }, uGrid: { value: new THREE.Vector2(4, 5) }, uHov: { value: -1 }, uSel: { value: -1 } }, { side: THREE.DoubleSide }); screenMesh.computeBoundingSphere();
  docs.forEach((d, i) => { const m = all[i + 1], p = V3(13.07, 2.72, 0).applyMatrix4(m), n = V3(-1, 0, 0).transformDirection(m); REC.set(d.id, { type: 'doc', i, p, n, o: d }); });
  // 放映光錐
  const bg = new THREE.BufferGeometry(), v = [], uv = []; const q = (a, b, c, d) => { for (const [p, u] of [[a, [0, 0]], [b, [0, 1]], [c, [1, 0]], [b, [0, 1]], [d, [1, 1]], [c, [1, 0]]]) { v.push(...p); uv.push(...u); } };
  const a = .10, b = 1.62, y0 = 2.35, y1 = 1.82, y2 = 3.62; q([1.1, y0, -a], [1.1, y0, a], [12.9, y2, -b], [12.9, y2, b]); q([1.1, y0 - .12, -a], [1.1, y0 - .12, a], [12.9, y1, -b], [12.9, y1, b]); q([1.1, y0 - .1, 0], [1.1, y0 + .1, 0], [12.9, y1, 0], [12.9, y2, 0]);
  bg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); bg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); bg.setAttribute('iCol', new THREE.InstancedBufferAttribute(new Float32Array(19 * 3).map((_, i) => [1, .86, .66][i % 3]), 3));
  const bm = new THREE.InstancedMesh(bg, SM(S.SHAFT_V, S.BEAM_F, { uGain: { value: .10 } }, ADD), 19); all.slice(1).forEach((m, i) => bm.setMatrixAt(i, m)); bm.frustumCulled = false; bm.renderOrder = 6; G.rot.add(bm);
}

/* ---------- 水面、塵光 ---------- */
const RS = COARSE ? .4 : .55, water = new Reflector(new THREE.PlaneGeometry(420, 420), { textureWidth: W * DPR * RS, textureHeight: H * DPR * RS, clipBias: .002, multisample: 0, shader: { name: 'w', uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null }, uGlass: { value: null }, uTime: { value: 0 }, uRain: { value: 0 }, uNave: { value: 0 }, uWave: { value: 1 }, uFog: { value: null }, uFogD: { value: 0 } }, vertexShader: S.WATER_V, fragmentShader: S.WATER_F } });
Object.assign(water.material.uniforms, { uTime: U.t, uFog: FOG.uFog, uFogD: FOG.uFogD, uGlass: { value: glass } }); water.rotation.x = -Math.PI / 2; water.position.set(0, 0, -70); scene.add(water);
{ const ob = water.onBeforeRender; water.onBeforeRender = function (...a) { const hid = []; scene.traverseVisible(o => { if (o.userData.noRefl) hid.push(o); }); hid.forEach(o => o.visible = false); ob.apply(this, a); hid.forEach(o => o.visible = true); }; }
const dustC = { value: new THREE.Color(1, .8, .55) };
if (!RM) { const N = 420, r = A.rng(8), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3).map(() => r()), 3)); g.setAttribute('aR', new THREE.BufferAttribute(new Float32Array(N).map(() => r()), 1)); const m = new THREE.Points(g, new THREE.ShaderMaterial({ vertexShader: S.DUST_V, fragmentShader: S.DUST_F, uniforms: { uTime: U.t, uCam: U.cam, uPx: { value: H * DPR }, uCol: dustC }, ...ADD })); m.frustumCulled = false; m.userData.noRefl = 1; m.userData.dust = 1; scene.add(m); G.dust = m; }

/* ---------- 飛出來的書與 DVD ---------- */
const HU = { key: { value: V3(0, 0, 0) }, lit: { value: .03 } };
const hm = (mode, base, map) => new THREE.ShaderMaterial({ vertexShader: S.HERO_V, fragmentShader: S.HERO_F, side: THREE.DoubleSide, uniforms: { ...FOG, uMode: { value: mode }, uBase: { value: new THREE.Color(base) }, uMap: { value: map || null }, uKey: HU.key, uLit: HU.lit, uBend: { value: 0 } } });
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
  const g = hero.dvd, dark = hm(0, '#15161a'), hx = -.853 / 2 + .034; M.dvd.updateMatrixWorld(true); const add = (n, m, p = g) => { const o = new THREE.Mesh(part(M.dvd, 'dvd_' + n), m); p.add(o); return o; };
  add('tray_panel', dark); add('tray_rim', dark); add('traybed', dark); add('spine', dark); const lid = new THREE.Group(); lid.position.set(hx, 0, .046); g.add(lid); for (const n of ['lid_panel', 'lid_rim']) { const o = add(n, dark, lid); o.position.set(-hx, 0, -.046); }
  const cov = hm(1, '#fff'), sp = hm(1, '#fff'), ins = hm(1, '#fff'), cw = .853 / 2 - hx - .012; const cp = new THREE.Mesh(planeUV(cw, 1.17), cov); cp.position.set(cw / 2 + .004, 0, .0012); lid.add(cp);
  const s = new THREE.Mesh(planeUV(.064, 1.17), sp); s.rotation.y = -Math.PI / 2; s.position.set(-.4278, 0, 0); g.add(s); const ip = new THREE.Mesh(planeUV(cw - .03, 1.12), ins); ip.rotation.y = Math.PI; ip.position.set(cw / 2 + .004, 0, -.0115); lid.add(ip);
  const spin = new THREE.Group(); spin.position.set(.02, 0, .0205); g.add(spin); const dm = hm(1, '#fff'); const ring = new THREE.RingGeometry(.075, .372, 96, 1), u = ring.attributes.uv; for (let i = 0; i < u.count; i++) u.setY(i, 1 - u.getY(i)); const dp = new THREE.Mesh(ring, dm); dp.position.z = .0046; spin.add(dp); const d = add('disc', hm(0, '#c9ccd4'), spin); d.position.set(-.02, 0, -.0205); const hb = add('hub', dark); return { lid, cov, sp, ins, dm, spin };
})();
hero.book.visible = hero.dvd.visible = false;
const sheets = {}; const sheetImg = n => sheets[n] ||= new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = 'assets/' + n; });
const T1 = (c, old) => { old?.dispose?.(); return tex(c); };
async function coverCanvas(o, w, h) { const c = A.canvas(w, h), g = c.getContext('2d'), im = IM[o.id]; if (im) { const s = await sheetImg(im[0]).catch(() => null); if (s) { g.drawImage(s, im[1], im[2], im[3], im[4], 0, 0, w, h); return c; } } if (o.k === 'b') A.drawCover(g, 0, 0, w, h, o); else A.drawPoster(g, 0, 0, w, h, o); return c; }
// 右頁的書目可以直接點
let page = null; function drawR(o, rel, hi) { const c = A.drawPages(o, rel, 'R', null, hi); HB.R.uniforms.uMap.value = T1(c, HB.R.uniforms.uMap.value); page = { o, rel, hi, rows: c.rows }; }
async function dressHero(o, rel) {
  if (o.k === 'b') { const st = A.coverStyle(o), im = IM[o.id], bg = im?.[5] || st.bg; HB.cl.uniforms.uBase.value.set(bg); const cs = A.canvas(120, 560); A.drawSpine(cs.getContext('2d'), 0, 0, 120, 560, o, im?.[5]); HB.sm.uniforms.uMap.value = T1(cs, HB.sm.uniforms.uMap.value); const cc = await coverCanvas(o, 730, 1024); HB.cov.uniforms.uMap.value = T1(cc, HB.cov.uniforms.uMap.value); HB.L.uniforms.uMap.value = T1(A.drawPages(o, rel, 'L', cc), HB.L.uniforms.uMap.value); drawR(o, rel, null); }
  else { const c = await coverCanvas(o, 720, 1070); HD.cov.uniforms.uMap.value = T1(c, HD.cov.uniforms.uMap.value); const s = A.canvas(60, 1100), g = s.getContext('2d'); A.drawDvdSpine(g, 60, 1100, o); HD.sp.uniforms.uMap.value = T1(s, HD.sp.uniforms.uMap.value); HD.dm.uniforms.uMap.value = T1(A.drawDisc(c, o), HD.dm.uniforms.uMap.value); HD.ins.uniforms.uMap.value = T1(A.drawInsert(c), HD.ins.uniforms.uMap.value); }
}

/* ---------- 逐張換上真實封面與海報 ---------- */
async function applyImages() {
  const by = {}; for (const id in IM) (by[IM[id][0]] ||= []).push(id);
  for (const s in by) { let im; try { im = await sheetImg(s); } catch { continue; } let f = 0, b = 0;
    for (const id of by[s]) { const r = REC.get(id); if (!r) continue; const [, x, y, w, h, bg] = IM[id];
      if (r.type === 'book') { const i = r.i; gF.drawImage(im, x, y, w, h, i % FC * FW, Math.floor(i / FC) * FH, FW, FH); A.drawSpine(gS, i % SC * SW, Math.floor(i / SC) * SH, SW, SH, r.o, bg); const c = new THREE.Color(bg); iBg.set([c.r, c.g, c.b], i * 3); b = 1; }
      else if (r.type === 'film') { const i = r.i; A.drawPosterFrame(gP, i % GC * GW * gs, Math.floor(i / GC) * GH * gs, GW * gs, GH * gs, r.o, im, [x, y, w, h]); f = 1; }
      else { const i = r.i; A.drawPosterFrame(gD, i % 4 * 512, Math.floor(i / 4) * 288, 512, 288, r.o, im, [x, y, w, h]); texD.needsUpdate = true; } }
    if (b) { texF.needsUpdate = texS.needsUpdate = true; bookMeshes.forEach(m => m.geometry.attributes.iBg.needsUpdate = true); } if (f) texP.needsUpdate = true; await new Promise(r => setTimeout(r, 60)); }
}

/* ---------- 鏡頭路徑：u → 位置、注視點、視角、側傾 ---------- */
const nz = k => Z.nave - 6 * k - 3;
const KEY = [
  [0, 0, 1.9, 29, 0, 5.4, 0, 40, 0], [.04, -2.4, 1.0, 20, .4, 4.8, 0, 42, .02], [.085, .5, 1.5, 9.5, 0, 3.6, -6, 46, 0], [.115, 0, 2.5, 1, 0, 3.4, -14, 50, 0],
  [.145, -.6, 2.4, nz(0) + 1.8, 2.6, 2.7, nz(1) + 1, 50, -.03], [.20, .9, 1.35, nz(1) + 1.2, -3.0, 2.5, nz(2) + 1.2, 50, .04], [.255, -1.0, 2.6, nz(2) + 1.4, 3.2, 2.6, nz(3) + 1.0, 50, -.04], [.31, .9, 3.6, nz(3) + 1.2, -2.8, 2.7, nz(4) + .6, 50, .04], [.365, -.6, 1.2, nz(4) + 1, 2.8, 3.1, nz(5) + .4, 50, -.03], [.415, .3, 2.8, nz(5) + 1.4, 0, 4.2, Z.portal, 52, .0],
  [.455, 0, 4.7, Z.portal + 5, 0, 4.95, Z.portal - 8, 56, 0], [.485, 0, 4.95, Z.portal - 2, 0, 4.7, Z.film0 - 9, 78, 0]
];
for (let i = 0; i <= 6; i++) { const z = Z.film0 - 5 - i * 10.6, p = axis(z), q = axis(z - 7), s = i % 2 ? 1 : -1; KEY.push([.52 + i * .042, p.x, p.y - .2, z, q.x + s * 1.5, q.y, z - 7, 60, s * .07]); }
KEY.push([.81, 0, 3.6, Z.door + 7, 0, 3.3, Z.rot, 52, 0], [.845, 0, 2.6, Z.door + .5, 0, 3.0, Z.rot, 56, 0], [.88, 4.4, 2.0, Z.rot + 7.2, -3, 3.2, Z.rot - 3, 58, -.03], [.92, 7.2, 2.7, Z.rot - 1.5, -5, 3.0, Z.rot - 2, 58, 0], [.955, 2, 4.3, Z.rot - 7.6, -1, 3.8, Z.rot + 4, 60, .03], [1, -5.4, 6.4, Z.rot - 5.4, 2.4, 3.9, Z.rot + 3.2, 62, 0]);
function pose(u, o) {
  let i = 0; while (i < KEY.length - 2 && u > KEY[i + 1][0]) i++; const a = KEY[i], b = KEY[i + 1], p = KEY[Math.max(0, i - 1)], n = KEY[Math.min(KEY.length - 1, i + 2)], h = b[0] - a[0], t = clamp((u - a[0]) / h, 0, 1), t2 = t * t, t3 = t2 * t, r = [];
  for (let k = 1; k < 9; k++) { const ma = p === a ? (b[k] - a[k]) : (b[k] - p[k]) / (b[0] - p[0]) * h, mb = n === b ? (b[k] - a[k]) : (n[k] - a[k]) / (n[0] - a[0]) * h; r[k] = (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * ma + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * mb; }
  o.p.set(r[1], Math.max(.7, r[2]), r[3]); o.q.set(r[4], r[5], r[6]); o.fov = r[7]; o.roll = r[8]; return o;
}
const uNear = p => { let b = 0, d = 1e9; const o = { p: V3(), q: V3() }; for (let i = 0; i <= 400; i++) { pose(i / 400, o); const e = o.p.distanceToSquared(p); if (e < d) { d = e; b = i / 400; } } return b; };
const CH = { intro: 0, books: .15, films: .515, docs: .87 };

/* ---------- 後製 ---------- */
const composer = new EffectComposer(renderer, new THREE.WebGLRenderTarget(W * DPR, H * DPR, { type: THREE.HalfFloatType, samples: COARSE ? 2 : 4 })); composer.addPass(new RenderPass(scene, camera)); composer.addPass(new ShaderPass(S.CLEAN));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), .42, .72, .92); composer.addPass(bloom); const post = new ShaderPass(S.POST); post.uniforms.uFlashCol.value = new THREE.Color(1, .93, .8); composer.addPass(post); post.renderToScreen = true;
const PU = post.uniforms;

/* ---------- 狀態 ---------- */
const st = { u: 0, uT: 0, sel: null, mx: 0, my: 0, sx: 0, sy: 0, kick: 0, off: 0, offT: 0, flash: 0, tw: null }, cur = { p: V3(), q: V3(), fov: 45, roll: 0 }, tmp = { p: V3(), q: V3() }; pose(0, cur);
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2, now = () => performance.now() / 1000;
const maxS = () => document.documentElement.scrollHeight - innerHeight;
addEventListener('scroll', () => { if (!st.sel && !ui.locked()) st.uT = clamp(scrollY / maxS(), 0, 1); }, { passive: true });
function heroPose(r) { // 主角物件的位置、鏡頭與朝向
  if (r.type === 'book') { const y = clamp(r.p.y, 1.55, 3.2), p = V3(r.side * 2.9, y, r.p.z), cam = V3(r.side * .35, y + .12, r.p.z + .25); return { p, cam, look: p.clone(), fov: 46, scale: 1 }; }
  if (r.type === 'film') { const n = r.n.clone(); n.y *= .5; n.normalize(); const cam = r.p.clone().addScaledVector(n, 3.6), p = r.p.clone().addScaledVector(n, 1.55); p.y += .02; return { p, cam, look: r.p.clone().addScaledVector(n, 1.2), fov: 46, scale: .82 }; }
  const cam = r.p.clone().addScaledVector(r.n, 4.6); cam.y = 2.5; return { p: null, cam, look: r.p.clone(), fov: 46 };
}
const zoneOf = z => z > Z.portal ? (z > -1 ? 0 : 1) : z > Z.door ? 2 : 3;
function hideHero(prev) { if (prev?.type === 'book') setBook(prev.i, bookMats[prev.i]); hero.book.visible = hero.dvd.visible = false; hero.on = null; }
async function select(id) {
  const r = REC.get(id); if (!r) return; const from = st.sel ? REC.get(st.sel) : null; st.sel = id; const rel = ui.show(r.o); ui.lock(true); st.offT = 1; const token = st.tok = {}; history.replaceState(null, '', '#i-' + id);
  filmU.uSel.value = r.type === 'film' ? r.i : -1; screenMesh.material.uniforms.uSel.value = r.type === 'doc' ? r.i : -1; ui.tip(null);
  const hp = heroPose(r), far = zoneOf(cur.p.z) !== zoneOf(hp.cam.z) || cur.p.distanceTo(hp.cam) > 24;
  const dress = r.type === 'doc' ? null : dressHero(r.o, rel).catch(e => console.warn(e));
  const start = () => { hideHero(from); if (hp.p) { const g = r.type === 'book' ? hero.book : hero.dvd; hero.on = { g, r, hp, t0: now() + (far ? .15 : .55), type: r.type }; Promise.resolve(dress).then(() => { if (st.tok === token) { g.visible = true; hero.on.t0 = Math.max(hero.on.t0, now()); if (r.type === 'book') setBook(r.i, new THREE.Matrix4().makeScale(0, 0, 0)); } }); } };
  if (far) { // 穿過書頁的強光，鏡頭從另一頭出來
    const dir = cur.q.clone().sub(cur.p).normalize(), focusP = from && hero.on ? hero.on.hp.look.clone() : cur.p.clone().addScaledVector(dir, 2.2);
    st.tw = { t0: now(), d: RM ? .01 : .62, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(focusP, .86), q: focusP, fov: 60 }, flash: 1, then: () => { start(); const back = hp.cam.clone().sub(hp.look).normalize(); cur.p.copy(hp.cam).addScaledVector(back, r.type === 'doc' ? 3 : 1.2); cur.p.y = Math.max(.8, cur.p.y); st.tw = { t0: now(), d: RM ? .01 : 1.5, a: { p: cur.p.clone(), q: hp.look.clone(), fov: 74 }, b: { p: hp.cam, q: hp.look, fov: hp.fov }, flash: -1 }; } };
  } else { start(); st.tw = { t0: now(), d: RM ? .01 : 1.25 + cur.p.distanceTo(hp.cam) / 16, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, b: { p: hp.cam, q: hp.look, fov: hp.fov } }; }
  st.hp = hp;
}
function release() { if (!st.sel) return; const r = REC.get(st.sel); st.sel = null; st.tok = null; hideHero(r); filmU.uSel.value = -1; screenMesh.material.uniforms.uSel.value = -1; ui.hide(); ui.lock(false); st.offT = 0; st.u = st.uT = uNear(cur.p); scrollTo(0, st.u * maxS()); pose(st.u, tmp); st.tw = { t0: now(), d: RM ? .01 : 1.3, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: tmp.p.clone(), q: tmp.q.clone(), fov: tmp.fov, roll: tmp.roll } }; history.replaceState(null, '', location.pathname + location.search); }
function go(c) { release(); const y = CH[c] * maxS(); if (RM || Math.abs(CH[c] - st.u) > .3) { st.tw = { t0: now(), d: RM ? .01 : .6, a: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov }, b: { p: cur.p.clone().lerp(cur.q, .35), q: cur.q.clone(), fov: 72 }, flash: 1, then: () => { scrollTo(0, y); st.u = st.uT = CH[c]; pose(st.u, cur); st.tw = { t0: now(), d: .8, a: { p: cur.p.clone(), q: cur.q.clone(), fov: 70 }, b: { p: cur.p.clone(), q: cur.q.clone(), fov: cur.fov, roll: cur.roll }, flash: -1 }; } }; } else scrollTo({ top: y, behavior: 'smooth' }); history.replaceState(null, '', c === 'intro' ? location.pathname + location.search : '#' + c); }
ui.on({ select, release, go });

/* ---------- 指向與點選 ---------- */
const ray = new THREE.Raycaster(), nd = new THREE.Vector2();
function pick(x, y) {
  nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); let best = null; const take = (h, id) => { if (h && (!best || h.distance < best.d)) best = { d: h.distance, id }; };
  if (G.nave.visible) { ray.far = 15; const h = ray.intersectObject(coverMesh, false)[0]; if (h) take(h, LAY[h.instanceId].b.id); }
  if (G.film.visible) { ray.far = 26; const h = ray.intersectObjects(strips, false)[0]; if (h) { const g = h.object.geometry.attributes.aS, { a, b, c } = h.face; const v = i => V3().fromBufferAttribute(h.object.geometry.attributes.position, i), bc = new THREE.Triangle(v(a), v(b), v(c)).getBarycoord(h.point, V3()); const s = bc.x * g.getX(a) + bc.y * g.getX(b) + bc.z * g.getX(c), i = h.object.userData.base + clamp(Math.floor(s), 0, h.object.userData.cnt - 1); take(h, ordered[i].id); } }
  if (G.rot.visible) { ray.far = 24; const h = ray.intersectObject(screenMesh, false)[0]; if (h) take(h, docs[h.instanceId].id); } return best?.id;
}
function pickRow(x, y) { if (hero.on?.type !== 'book' || !hero.book.visible || !page || now() - hero.on.t0 < 3) return null; nd.set(x / W * 2 - 1, 1 - y / H * 2); ray.setFromCamera(nd, camera); ray.far = 20; const h = ray.intersectObject(HB.rp, false)[0]; return h ? page.rows.find(r => h.uv.y >= r.y0 && h.uv.y <= r.y1)?.id || null : null; }
function hovRow(id) { if (!page || page.hi === id) return; drawR(page.o, page.rel, id); cv.style.cursor = id ? 'pointer' : ''; }
let dn = null; const cv = ui.canvas; addEventListener('pointermove', e => { st.mx = e.clientX / W - .5; st.my = e.clientY / H - .5; st.px = e.clientX; st.py = e.clientY; st.mv = e.target === cv; if (!st.mv) hov(null); });
cv.addEventListener('pointerdown', e => dn = [e.clientX, e.clientY, scrollY]);
cv.addEventListener('click', e => { if (dn && Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) > 8) return; const row = pickRow(e.clientX, e.clientY); if (row) return select(row); const id = st.tw ? null : pick(e.clientX, e.clientY); if (st.sel) { if (id && id !== st.sel && REC.get(id).type !== 'book') select(id); else release(); } else if (id) select(id); });
let hv = null; function hov(id) { if (id === hv) return; const old = hv && REC.get(hv); if (old?.type === 'book' && hv !== st.sel) slide(old, 0); hv = id; const r = id && REC.get(id); bookU.uHov.value = r?.type === 'book' ? r.i : -1; filmU.uHov.value = r?.type === 'film' ? r.i : -1; screenMesh.material.uniforms.uHov.value = r?.type === 'doc' ? r.i : -1; if (r?.type === 'book') slide(r, 1); cv.style.cursor = id ? 'pointer' : ''; ui.tip(r?.o || null, st.px, st.py); }
const SL = new Map(); function slide(r, to) { const s = SL.get(r.i) || { v: 0, r }; s.to = to; SL.set(r.i, s); }

/* ---------- 主迴圈 ---------- */
const FOGS = [[[.030, .044, .075], .017], [[.020, .017, .022], .020], [[.013, .014, .026], .017], [[.012, .020, .027], .015]], clock = new THREE.Clock(), up = V3(0, 1, 0); let slow = 0, fr = 0, hidden = false;
function setZone(z) {
  G.ext.visible = z > -4; G.nave.visible = z < 32 && z > Z.portal - 1.5; G.film.visible = z < 32 && z > Z.door - 6; G.rot.visible = z < Z.door + 42;
  const k = z > 2 ? 0 : z > -3 ? 1 - smooth(-3, 2, z) : z > Z.portal + 3 ? 1 : z > Z.portal - 3 ? 1 + smooth(Z.portal + 3, Z.portal - 3, z) : z > Z.door + 4 ? 2 : z > Z.door - 4 ? 2 + smooth(Z.door + 4, Z.door - 4, z) : 3, i = Math.min(2, Math.floor(k)), f = k - i, a = FOGS[i], b = FOGS[i + 1];
  FOG.uFog.value.setRGB(...a[0].map((v, q) => v + (b[0][q] - v) * f)); FOG.uFogD.value = a[1] + (b[1] - a[1]) * f; scene.background = FOG.uFog.value; const wu = water.material.uniforms; wu.uRain.value = RM ? 0 : smooth(-2, 1, z); wu.uNave.value = smooth(2, -3, z) * smooth(Z.portal - 1, Z.portal + 2, z); wu.uWave.value = z > 0 ? .8 : .55;
  PU.uExp.value = [1.25, 1.12, 1.15, 1.12][Math.round(k)]; if (G.dust) { G.dust.visible = z < 1; }
}
function heroTick(t) {
  const h = hero.on; if (!h || !h.g.visible) return; const e = t - h.t0, a = RM ? 1 : ease(clamp(e / 1.25, 0, 1)), op = RM ? 1 : ease(clamp((e - 2.3) / 1.5, 0, 1)), g = h.g, { hp, r } = h; HU.key.value.copy(hp.cam).add(V3(.3, 1.5, .4)); HU.lit.value = .05;
  const av = (innerWidth > 760 ? W - Math.min(404, W * .5) : W) / H, vis = 2 * Math.tan(camera.fov * Math.PI / 360) * hp.cam.distanceTo(hp.p) * av, fit = Math.min(1, vis * .93 / (h.type === 'book' ? 1.72 : 1.46));
  const bob = RM ? 0 : Math.sin(t * 1.1) * .012 * op, face = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(hp.cam, hp.p, up));
  if (h.type === 'book') {
    const m = bookMats[r.i], p0 = V3(), q0 = new THREE.Quaternion(), s0 = V3(); m.decompose(p0, q0, s0); const out = p0.clone().add(V3(-r.side * .9, .02, 0)), k1 = clamp(a / .42, 0, 1), k2 = clamp((a - .30) / .70, 0, 1), k2e = ease(k2); g.position.lerpVectors(p0, out, ease(k1)).lerp(hp.p, k2e); const tilt = new THREE.Quaternion().setFromEuler(new THREE.Euler(-.16 * op, -.22 * (1 - op) + .06, 0)); g.quaternion.slerpQuaternions(q0, face.clone().multiply(tilt), k2e); g.scale.lerpVectors(s0, V3(fit, fit, fit), k2e); g.position.y += bob; g.translateX(.30 * op * fit);
    HB.lid.rotation.y = -op * 2.86; HB.leaves.forEach((l, i) => { const k = RM ? 1 : ease(clamp((e - 2.6 - i * .13) / 1.05, 0, 1)); l.rotation.y = -k * (2.74 - i * .02); l.material.uniforms.uBend.value = Math.sin(k * Math.PI) * 2.0 + .001; l.position.z = .103 + (1 - k) * i * .0008 + k * (.018 - i * .001); l.visible = op > 0 && k < .985; });
  } else {
    const p0 = r.p; g.position.lerpVectors(p0, hp.p, a); const q0 = face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI * 1.5, 0))); g.quaternion.slerpQuaternions(q0, face.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-.05, .30 - .22 * op, 0))), a); g.scale.setScalar(fit * hp.scale * (.12 + .88 * a)); g.position.y += bob; g.translateX(.38 * op * fit); HD.lid.rotation.y = -op * 2.35; HD.spin.rotation.z = -t * .9 * op;
  }
}
function frame(dt) {
  const t = U.t.value; let d = null;
  if (st.tw) { const w = st.tw, k = clamp((now() - w.t0) / w.d, 0, 1), e = w.flash === 1 ? k * k : w.flash === -1 ? 1 - (1 - k) ** 3 : ease(k); cur.p.lerpVectors(w.a.p, w.b.p, e); cur.q.lerpVectors(w.a.q, w.b.q, e); cur.fov = w.a.fov + (w.b.fov - w.a.fov) * e; cur.roll = (w.a.roll || 0) + ((w.b.roll || 0) - (w.a.roll || 0)) * e; st.flash = w.flash === 1 ? smooth(.35, 1, k) : w.flash === -1 ? 1 - smooth(0, .5, k) : 0; if (k >= 1) { st.tw = null; if (w.then) { w.then(); } } }
  else if (!st.sel) { const o = st.u; st.u += (st.uT - st.u) * (RM ? 1 : 1 - Math.exp(-dt * 3.4)); d = (st.u - o) / Math.max(dt, .001); pose(st.u, cur); st.flash = 0; }
  st.kick += ((d ? clamp(Math.abs(d) * 5 - .25, 0, .55) : 0) + (st.flash ? .8 : 0) + (!st.sel && !st.tw && st.u > .455 && st.u < .5 ? Math.sin((st.u - .455) / .045 * Math.PI) * .5 : 0) - st.kick) * (1 - Math.exp(-dt * 7)); st.sx += (st.mx - st.sx) * (1 - Math.exp(-dt * 3)); st.sy += (st.my - st.sy) * (1 - Math.exp(-dt * 3));
  camera.position.copy(cur.p); camera.up.set(Math.sin(cur.roll), Math.cos(cur.roll), 0); const right = V3().subVectors(cur.q, cur.p).cross(up).normalize(), amp = RM ? 0 : st.sel ? .10 : .32; camera.position.addScaledVector(right, st.sx * amp * 2 + (RM ? 0 : Math.sin(t * .37) * .03)); camera.position.y = Math.max(.35, camera.position.y - st.sy * amp + (RM ? 0 : Math.sin(t * .5) * .025)); camera.lookAt(cur.q);
  const asp = W / H; camera.fov = cur.fov * (asp < 1 ? 1.28 : asp < 1.4 ? 1.1 : 1); st.off += (st.offT - st.off) * (1 - Math.exp(-dt * 4)); const po = ui.panelOffset(); if (st.off > .002) camera.setViewOffset(W, H, po[0] * st.off, po[1] * st.off, W, H); else camera.clearViewOffset(); camera.updateProjectionMatrix();
  U.cam.value.copy(camera.position); setZone(camera.position.z); heroTick(now());
  if (SL.size) { for (const [i, s] of SL) { s.v += (s.to - s.v) * (1 - Math.exp(-dt * 10)); if (REC.get(st.sel)?.i !== i || REC.get(st.sel)?.type !== 'book') setBook(i, T(-s.r.side * .17 * s.v, 0, 0).multiply(bookMats[i])); if (s.to === 0 && s.v < .003) { if (!(REC.get(st.sel)?.i === i)) setBook(i, bookMats[i]); SL.delete(i); } } }
  if (st.mv && !st.tw && !COARSE && fr % 3 === 0) { hov(st.sel ? null : pick(st.px, st.py) || null); if (st.sel) hovRow(pickRow(st.px, st.py)); if (hv) ui.tip(REC.get(hv).o, st.px, st.py); }
  const z = camera.position.z; let sec = null; if (!st.sel) { if (z < -1 && z > Z.portal + 2) { const k = clamp(Math.floor((Z.nave - z + 1.2) / 6), 0, 6); sec = [ALC[2 * k + 1], ALC[2 * k]]; } else if (z < Z.film0 && z > Z.door + 6) sec = ['電影', NF + ' 部']; else if (z < Z.door) sec = ['設計與藝術紀錄片', docs.length + ' 部']; } ui.hud(st.sel ? { book: .2, film: .6, doc: .9 }[REC.get(st.sel).type] : st.u, sec, st.sel, CH);
  PU.uTime.value = t; PU.uFlash.value = st.flash; PU.uKick.value = RM ? 0 : st.kick; PU.uAsp.value = asp; composer.render(dt); fr++;
}
function loop() { if (hidden) return; const dt = Math.min(clock.getDelta(), .06); if (!RM || true) U.t.value += RM ? 0 : dt; frame(dt); if (fr > 40 && fr < 400) { slow += dt > .030 ? 1 : 0; if (fr % 60 === 0) { if (slow > 34 && DPR > .8) { DPR = Math.max(.75, DPR * .78); resize(); } slow = 0; } } requestAnimationFrame(loop); }
function resize() { W = innerWidth; H = innerHeight; renderer.setPixelRatio(DPR); renderer.setSize(W, H, false); composer.setPixelRatio(DPR); composer.setSize(W, H); water.getRenderTarget().setSize(W * DPR * RS, H * DPR * RS); camera.aspect = W / H; }
addEventListener('resize', resize); document.addEventListener('visibilitychange', () => { const h = document.hidden; if (hidden && !h) { hidden = h; clock.getDelta(); requestAnimationFrame(loop); } hidden = h; }); resize();

/* ---------- 環境反射：先各拍一次場景 ---------- */
for (const [k, p] of [['nave', V3(0, 3, -21)], ['rot', V3(0, 3.2, Z.rot + 5)]]) { const c = new THREE.CubeCamera(.2, 120, env[k]); setZone(p.z); c.position.copy(p); scene.add(c); water.visible = false; if (G.dust) G.dust.visible = false; c.update(renderer, scene); water.visible = true; scene.remove(c); } envI.value = 1;
ui.progress(1, '完成');
function route() { const h = location.hash.slice(1); if (h.startsWith('i-') && BY.has(h.slice(2))) { const r = REC.get(h.slice(2)); st.u = st.uT = uNear(heroPose(r).cam); pose(st.u, cur); select(h.slice(2)); } else if (CH[h] != null) { st.u = st.uT = CH[h]; scrollTo(0, CH[h] * maxS()); pose(st.u, cur); } }
route(); addEventListener('hashchange', route); frame(.016); ui.ready(); window.__p = { cam: camera, st, frame, pose, cur, select, release, REC, U, G, renderer, ordered, LAY, scene, water, post, bloom, hero, composer, hold: v => { hidden = v; if (!v) loop(); } }; requestAnimationFrame(loop); if (Object.keys(IM).length) applyImages();
