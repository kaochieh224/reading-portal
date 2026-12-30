// 象徵物件：把量化過的模型（Codex 製作）還原成網格，套上跟場景相同的光照
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, uv, vec2, vec3, float, int, mix, smoothstep, clamp, max, abs, floor, sin, pow, dot, cross, normalize, length, select, step, positionGeometry, normalGeometry, positionWorld, normalWorld, cameraPosition, dFdx, dFdy } from 'three/tsl';
import * as A from './art.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const strip = (im, n, S, k) => { const c = A.canvas(S, S * n), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, S, S * n); return g.getImageData(0, 0, S, S * n).data; };
let AR = null;
async function arrays(img) { // 11 種表面做成貼圖陣列：一件物件一次繪製就能用到多種材質
  if (AR) return AR; const [c, n, m] = await Promise.all(['obj_c.jpg', 'obj_n.jpg', 'obj_m.jpg'].map(f => img(f))), L = 11, S = 512, C = strip(c.image, L, S), N = strip(n.image, L, S), T = strip(m.image, L, S), mk = (d, cs) => { const t = new THREE.DataArrayTexture(d, S, S, L); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.colorSpace = THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; };
  const a = new Uint8Array(C.length); a.set(C); for (let i = 0; i < T.length; i += 4) a[i + 3] = T[i]; const b = new Uint8Array(N.length); b.set(N); [c, n, m].forEach(t => t.dispose()); return AR = { c: mk(a), n: mk(b) };
}
async function sheet(img, n, L, S) { // 其他世界各有一組貼圖：obj<世界>_c/n/m.jpg，每列 8 格，由 blender/tools/objtex2.py 產生
  const im = await Promise.all(['c', 'n', 'm'].map(k => img(`obj${n}_${k}.jpg`))), out = [], rest = () => new Promise(r => setTimeout(r)), R = Math.ceil(L / 8);
  const cut = async t => { const c = A.canvas(S, S), g = c.getContext('2d', { willReadFrequently: true }), a = new Uint8Array(L * S * S * 4), w = t.image.width / 8, h = t.image.height / R; g.imageSmoothingQuality = 'high'; for (let i = 0; i < L; i++) { g.drawImage(t.image, i % 8 * w, (i >> 3) * h, w, h, 0, 0, S, S); a.set(g.getImageData(0, 0, S, S).data, i * S * S * 4); if (i % 8 === 7) await rest(); } return a; };
  const C = await cut(im[0]), N = await cut(im[1]), T = await cut(im[2]); for (let i = 0; i < T.length; i += 4) C[i + 3] = T[i]; im.forEach(t => t.dispose());
  for (const d of [C, N]) { const t = new THREE.DataArrayTexture(d, S, S, L); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.colorSpace = THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; out.push(t); } return { c: out[0], n: out[1] };
}
function geom(q) { // 二進位：位置 u16×4、法線 i8×4、uv f16×2、底色 u8×4、[貼圖層,粗糙,金屬,法線強度] u8×4、索引
  const b = Uint8Array.from(atob(q.d), c => c.charCodeAt(0)).buffer, n = q.n, g = new THREE.BufferGeometry(); let o = 0; const at = (T, k, norm) => { const a = new T(b, o, n * k); o += a.byteLength; return norm === 'h' ? new THREE.Float16BufferAttribute(a, k) : new THREE.BufferAttribute(a, k, norm); };
  g.setAttribute('position', at(Uint16Array, 4, true)); g.setAttribute('normal', at(Int8Array, 4, true)); g.setAttribute('uv', at(Uint16Array, 2, 'h')); g.setAttribute('oC', at(Uint8Array, 4, true)); g.setAttribute('oM', at(Uint8Array, 4, true)); g.setIndex(new THREE.BufferAttribute(n < 65536 ? new Uint16Array(b, o, q.i) : new Uint32Array(b, o, q.i), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(.5, .5, .5), 1); return g;
}
const lit = (X, W, uHov, f, inst) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), id = inst ? floor(attribute('iId', 'float').add(.5)) : uniform(-1).onObjectUpdate(({ object }) => object.userData.sid ?? -1); m.colorNode = W.fog(Fn(() => {
  const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N0 = normalize(normalWorld).toVar(); N0.assign(select(dot(N0, V).lessThan(0), N0.negate(), N0)); const { alb, rough, metal, N } = f(N0, P, V), up = W.up(P), hov = select(abs(id.sub(uHov)).lessThan(.5), float(1), float(0));
  const nu = dot(N, up), E = vec3(1.0, .76, .52).mul(pow(nu.mul(.5).add(.5), 1.6)).mul(.52).add(vec3(.055, .060, .085)).add(vec3(1, .90, .78).mul(pow(max(dot(N, V), 0), 1.5)).mul(.10)).add(W.sun(N, P)).toVar(), A = pow(clamp(nu.mul(-.6).add(.45), 0, 1), 1.4).mul(.55).add(hov.mul(.55)).toVar(); // 上方燈脊、下方對接座
  const c = X.shade({ alb, rough, metal, N, V, E, A, lamp: W.lamp, occ: float(.9), W }).toVar(); c.addAssign(W.lamp.mul(pow(float(1).sub(max(dot(N, V), 0)), 3)).mul(hov.mul(.35).add(.03))); return c;
})()); return m; };

export async function objects({ X, W, img, uHov, pack, M, COARSE }) {
  const P = await fetch(`assets/obj${pack}.json`).then(r => r.ok ? r.json() : {}).catch(() => ({})), own = P._ ? await sheet(img, pack, P._.tx, COARSE ? 192 : 384) : null, T = own || await arrays(img);
  const mat = lit(X, W, uHov, (N0, P) => {
    const c = attribute('oC', 'vec4'), m = attribute('oM', 'vec4').mul(255).toVar(), L = max(floor(m.x.sub(.5)), 0).toInt().toVar(), has = step(.5, m.x), t = texture(T.c, uv()).depth(L).toVar(), n = texture(T.n, uv()).depth(L).toVar();
    const base = c.xyz.mul(c.xyz).toVar(), tc = t.rgb.mul(t.rgb), alb = mix(base, base.mul(tc), has), rough = clamp(mix(m.y.div(255), m.y.div(255).mul(n.b), has), .06, 1), metal = mix(m.z.div(255), m.z.div(255).mul(t.a), has);
    const dp1 = dFdx(P), dp2 = dFdy(P), du1 = dFdx(uv()), du2 = dFdy(uv()), p2 = cross(dp2, N0), p1 = cross(N0, dp1), TT = p2.mul(du1.x).add(p1.mul(du2.x)).toVar(), B = p2.mul(du1.y).add(p1.mul(du2.y)).toVar(), iv = float(1).div(max(max(dot(TT, TT), dot(B, B)), 1e-12).sqrt()), k = m.w.div(127).mul(has); // 由螢幕微分求切線空間
    const N = normalize(N0.add(TT.mul(iv).mul(n.r.sub(.5).mul(2)).mul(k)).add(B.mul(iv).mul(n.g.sub(.5).mul(2)).mul(k))); return { alb, rough, metal, N };
  });
  const near = new Map(), PK4 = new Map(), fine = id => { const i = P._?.near?.indexOf(id) ?? -1; if (i < 0) return fetch(`assets/obj/${id}.json`).then(r => r.json()); const k = i >> 2; if (!PK4.has(k)) { const p = fetch(`assets/obj/${pack}_${k}.json`).then(r => r.json()); PK4.set(k, p); p.catch(() => PK4.delete(k)); } return PK4.get(k).then(q => q[id]); }; // 近看的高精度版每四件一包，同一區的一起讀
  function make(id, sid, size) {
    const q = P[id], out = new THREE.Group(), g = new THREE.Group(), flat = q.z[1] < .38 * Math.max(...q.z); out.add(g); if (flat) g.rotation.set(1.15, 0, 0); const k = size / Math.max(...q.z), fit = (m, a) => { m.scale.setScalar(a.s * k); m.position.set(a.lo[0], a.lo[1] - q.z[1] / 2, a.lo[2]).multiplyScalar(k); m.userData.sid = sid; m.frustumCulled = false; g.add(m); return m; }; const lo = fit(new THREE.Mesh(q.g ||= geom(q), mat), q); let st = 0;
    out.userData.near = () => { if (st) return; st = 1; if (!near.has(id)) near.set(id, fine(id).then(a => ({ a, g: geom(a) }))); near.get(id).then(({ a, g: ge }) => { fit(new THREE.Mesh(ge, mat), a); lo.visible = false; }).catch(() => st = 0); }; if (sid >= 900) out.userData.near(); return out;
  }
  /* 還沒有象徵物件的作品：先放書或影碟盒 */
  const flat = (g, c, r, m = 0) => { const n = g.attributes.position.count, a = new Uint8Array(n * 4), b = new Uint8Array(n * 4), k = new THREE.Color(c); for (let i = 0; i < n; i++) { a.set([Math.sqrt(k.r) * 255, Math.sqrt(k.g) * 255, Math.sqrt(k.b) * 255, 255], i * 4); b.set([0, r * 255, m * 255, 0], i * 4); } if (!g.attributes.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n * 2), 2)); if (!g.index) g.setIndex([...Array(n).keys()]); for (const q of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(q)) g.deleteAttribute(q); g.setAttribute('oC', new THREE.BufferAttribute(a, 4, true)); g.setAttribute('oM', new THREE.BufferAttribute(b, 4, true)); return g; };
  const parts = (root, f) => { const r = []; root.traverse(m => m.isMesh && f(m.name) && r.push(m.geometry.clone().applyMatrix4(m.matrixWorld))); return r; };
  const face = (c, w, h) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; const s = texture(t, uv()), wr = texture(X.TEX.st, uv().mul(1.3)); return new THREE.Mesh(new THREE.PlaneGeometry(w, h), lit(X, W, uHov, N0 => ({ alb: s.rgb.mul(wr.r.mul(.5).add(.68)), rough: wr.g.mul(.4).add(.4), metal: float(0), N: N0 }))); };
  function media(o, sid, size) {
    const g = new THREE.Group(), add = (m, z, x = 0) => { m.position.set(x, 0, z); g.add(m); m.userData.sid = sid; m.frustumCulled = false; }; const c = A.canvas(368, 512), x = c.getContext('2d');
    if (o.k === 'b') { A.drawCover(x, 0, 0, 368, 512, o); const bg = A.coverStyle(o).bg, ge = mergeGeometries([...parts(M.book, n => n.includes('cover') && !n.startsWith('open')).map(q => flat(q, bg, .8)), ...parts(M.book, n => n.includes('pages')).map(q => flat(q, '#8f7a58', .95))]); add(new THREE.Mesh(ge, mat), 0); add(face(c, .80, 1.13), .1215); }
    else { A.drawPoster(x, 0, 0, 368, 512, o); add(new THREE.Mesh(mergeGeometries(parts(M.dvd, n => !/disc/.test(n)).map(q => flat(q, '#1b1c20', .42))), mat), 0); add(face(c, .81, 1.15), .049, .012); }
    g.scale.setScalar(size / 1.15); return g;
  }
  function cases(list, ts = 1) { // 影碟盒：一部電影一個盒子，全部一次繪製，盒面各自不同
    const TW = Math.round(212 * ts), TH = Math.round(302 * ts), NC = 19, NR = Math.ceil(list.length / NC), c = A.canvas(NC * TW, NR * TH), x = c.getContext('2d'), F = new Float32Array(list.length * 4), I = new Float32Array(list.length); list.forEach((q, i) => { const a = i % NC, b = Math.floor(i / NC); A.drawPoster(x, a * TW, b * TH, TW, TH, q.o); F.set([a / NC, b / NR, 1 / NC, 1 / NR], i * 4); I[i] = q.sid; });
    const t = new THREE.CanvasTexture(c); t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
    const body = mergeGeometries(parts(M.dvd, n => !/disc/.test(n)).map(q => flat(q, '#1b1c20', .42))), fc = new THREE.PlaneGeometry(.81, 1.15); fc.translate(.012, 0, .049); [body, fc].forEach(g => { g.setAttribute('iId', new THREE.InstancedBufferAttribute(I, 1)); g.setAttribute('iF', new THREE.InstancedBufferAttribute(F, 4)); });
    const mb = lit(X, W, uHov, N0 => { const w = texture(X.TEX.st, positionGeometry.xy.mul(1.7)); return { alb: vec3(.020, .021, .025).mul(w.r.add(.6)), rough: w.g.mul(.35).add(.22), metal: float(0), N: N0 }; }, 1), iF = attribute('iF', 'vec4'), q = uv(), s = texture(t, iF.xy.add(vec2(q.x, q.y.oneMinus()).mul(iF.zw))), wr = texture(X.TEX.st, q.mul(1.3)), mf = lit(X, W, uHov, N0 => ({ alb: mix(vec3(dot(s.rgb, vec3(.3, .55, .15))), s.rgb, .62).mul(wr.r.mul(.7).add(.28)), rough: wr.g.mul(.4).add(.28), metal: float(0), N: N0 }), 1);
    const meshes = [[body, mb], [fc, mf]].map(([g, m]) => { const im = new THREE.InstancedMesh(g, m, list.length); list.forEach((q, i) => im.setMatrixAt(i, q.m)); im.frustumCulled = false; return im; });
    return { meshes, set: (i, m) => meshes.forEach(b => { b.setMatrixAt(i, m || list[i].m); b.instanceMatrix.needsUpdate = true; }) };
  }
  return { pack: P, make, media, cases, T, own: own ? [own.c, own.n] : [] };
}
