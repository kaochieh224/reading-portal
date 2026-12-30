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
const TILE = new Map(); // 每種表面只下載一次，各世界共用：assets/tex/<名稱>.webp，由 blender/tools/objtex3.py 產生
async function sheet(L, S) { // L 是「底色|法線|粗糙」的清單；疊成貼圖陣列
  const rest = () => new Promise(r => setTimeout(r)), n = L.length, cv = A.canvas(S, S * 5), g = cv.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high';
  const tile = t => { const k = t + S; if (!TILE.has(k)) { const p = (async () => { const im = new Image(); im.src = `assets/tex/${t}.webp`; await im.decode(); await rest(); g.drawImage(im, 0, 0, S, S * 5); return g.getImageData(0, 0, S, S * 5).data; })(); TILE.set(k, p); p.catch(() => TILE.delete(k)); } return TILE.get(k); }, nm = [...new Set(L.flatMap(k => k.split('|')).filter(Boolean))], im = {}; await Promise.all(nm.map(async t => { im[t] = await tile(t).catch(() => null); })); // 少一張貼圖時用素面，不擋住整個世界
  const C = new Uint8Array(n * S * S * 4).fill(255), N = new Uint8Array(n * S * S * 4), q = S * S * 4; N.fill(255);
  for (let i = 0; i < n; i++) { const [c, m, r] = L[i].split('|').map(t => im[t]), o = i * q; if (c) C.set(c.subarray(0, q), o); for (let p = 0; p < q; p += 4) { C[o + p + 3] = r ? r[4 * q + p] : 255; N[o + p] = m ? m[q + p] : 128; N[o + p + 1] = m ? m[2 * q + p] : 128; N[o + p + 2] = r ? r[3 * q + p] : 255; } if (i % 6 === 5) await rest(); }
  const mk = d => { const t = new THREE.DataArrayTexture(d, S, S, n); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.colorSpace = THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; }; TILE.clear(); return { c: mk(C), n: mk(N) }; // 解開的像素用完就放掉，再次需要時瀏覽器有快取
}
/* 解開 objzip.py 壓過的模型：inflate → 位元組平面 → 差值還原，得到跟原本相同的排列 */
const inflate = async b64 => new Uint8Array(await new Response(new Blob([Uint8Array.from(atob(b64), c => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
async function unzip(q) {
  if (!q.c) return q; const b = await inflate(q.c), n = q.n, wide = n < 65536 ? 2 : 4, out = new Uint8Array(24 * n + q.i * wide), V = new DataView(out.buffer); let o = 0;
  const col = (at, k, w) => { for (let c = 0; c < k; c++) { let v = 0; for (let i = 0; i < n; i++) { const z = w === 2 ? b[o + i] | b[o + n + i] << 8 : b[o + i]; v = v + (z & 1 ? -(z + 1 >> 1) : z >> 1); if (w === 2) V.setUint16(at + i * k2(at) + c * 2, v & 65535, true); else out[at + i * k2(at) + c] = v & 255; } o += n * w; } }, k2 = at => at === 0 ? 8 : 4;
  col(0, 3, 2); col(8 * n, 3, 1); col(12 * n, 2, 2); col(16 * n, 4, 1); col(20 * n, 4, 1);
  let hw = 0; for (let i = 0, at = 24 * n; i < q.i; i++, at += wide) { let d = 0; for (let k = 0; k < q.w; k++) d |= b[o + k * q.i + i] << 8 * k; const v = hw - d; if (v === hw) hw++; wide === 2 ? V.setUint16(at, v, true) : V.setUint32(at, v, true); }
  q.b = out.buffer; delete q.c; return q;
}
function geom(q) { // 二進位：位置 u16×4、法線 i8×4、uv f16×2、底色 u8×4、[貼圖層,粗糙,金屬,法線強度] u8×4、索引
  const b = q.b || Uint8Array.from(atob(q.d), c => c.charCodeAt(0)).buffer, n = q.n, g = new THREE.BufferGeometry(); let o = 0; const at = (T, k, norm) => { const a = new T(b, o, n * k); o += a.byteLength; return norm === 'h' ? new THREE.Float16BufferAttribute(a, k) : new THREE.BufferAttribute(a, k, norm); };
  g.setAttribute('position', at(Uint16Array, 4, true)); g.setAttribute('normal', at(Int8Array, 4, true)); g.setAttribute('uv', at(Uint16Array, 2, 'h')); g.setAttribute('oC', at(Uint8Array, 4, true)); g.setAttribute('oM', at(Uint8Array, 4, true)); g.setIndex(new THREE.BufferAttribute(n < 65536 ? new Uint16Array(b, o, q.i) : new Uint32Array(b, o, q.i), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(.5, .5, .5), 1);
  if (q.gi) { const e = new THREE.BufferGeometry(); for (const k in g.attributes) e.setAttribute(k, g.attributes[k]); const ix = g.index.array, c = q.i - q.gi; e.setIndex(new THREE.BufferAttribute(ix.slice(c), 1)); g.setIndex(new THREE.BufferAttribute(ix.slice(0, c), 1)); e.boundingSphere = g.boundingSphere; g.userData.glass = e; } // 玻璃的三角形排在最後，另外畫
  return g;
}
const lit = (X, W, uHov, f, inst, glass) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), id = inst ? floor(attribute('iId', 'float').add(.5)) : uniform(-1).onObjectUpdate(({ object }) => object.userData.sid ?? -1); m.colorNode = W.fog(Fn(() => {
  const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N0 = normalize(normalWorld).toVar(); N0.assign(select(dot(N0, V).lessThan(0), N0.negate(), N0)); const { alb, rough, metal, N, em } = f(N0, P, V), up = W.up(P), hov = select(abs(id.sub(uHov)).lessThan(.5), float(1), float(0));
  const nu = dot(N, up), E = vec3(1.0, .76, .52).mul(pow(nu.mul(.5).add(.5), 1.6)).mul(.52).add(vec3(.055, .060, .085)).add(vec3(1, .90, .78).mul(pow(max(dot(N, V), 0), 1.5)).mul(.10)).add(W.sun(N, P)).toVar(), A = pow(clamp(nu.mul(-.6).add(.45), 0, 1), 1.4).mul(.55).add(hov.mul(.55)).toVar(); // 上方燈脊、下方對接座
  const c = X.shade({ alb, rough, metal, N, V, E, A, lamp: W.lamp, occ: float(.9), W }).toVar(); c.addAssign(W.lamp.mul(pow(float(1).sub(max(dot(N, V), 0)), 3)).mul(hov.mul(.35).add(.03))); if (em) c.addAssign(alb.mul(em)); if (glass) c.mulAssign(pow(float(1).sub(abs(dot(normalWorld, V))), 2).mul(.8).add(.2)); return c;
})()); if (glass) { m.transparent = true; m.depthWrite = false; m.opacityNode = clamp(attribute('oC', 'vec4').a.mul(.9).add(pow(float(1).sub(abs(dot(normalize(cameraPosition.sub(positionWorld)), normalize(normalWorld)))), 3).mul(.45)), 0, 1); m.blending = THREE.CustomBlending; m.blendSrc = m.blendSrcAlpha = THREE.OneFactor; m.blendDst = m.blendDstAlpha = THREE.OneMinusSrcAlphaFactor; } return m; };

export async function objects({ X, W, img, uHov, pack, M, COARSE }) {
  const P = await fetch(`assets/obj${pack}.json`).then(r => r.ok ? r.json() : {}).catch(() => ({})), own = P._ ? await sheet(P._.tx, COARSE ? 192 : 384) : null; { let i = 0; for (const k in P) if (k !== '_') { await unzip(P[k]); if (++i % 8 === 0) await new Promise(r => setTimeout(r)); } } const T = own || await arrays(img);
  const surf = glass => (N0, P) => {
    const c = attribute('oC', 'vec4'), m = attribute('oM', 'vec4').mul(255).toVar(), L = max(floor(m.x.sub(.5)), 0).toInt().toVar(), has = step(.5, m.x), t = texture(T.c, uv()).depth(L).toVar(), n = texture(T.n, uv()).depth(L).toVar();
    const base = c.xyz.mul(c.xyz).toVar(), tc = t.rgb.mul(t.rgb), alb = mix(base, base.mul(tc), has), rough = clamp(mix(m.y.div(255), m.y.div(255).mul(n.b), has), .06, 1), metal = mix(m.z.div(255), m.z.div(255).mul(t.a), has);
    const dp1 = dFdx(P), dp2 = dFdy(P), du1 = dFdx(uv()), du2 = dFdy(uv()), p2 = cross(dp2, N0), p1 = cross(N0, dp1), TT = p2.mul(du1.x).add(p1.mul(du2.x)).toVar(), B = p2.mul(du1.y).add(p1.mul(du2.y)).toVar(), iv = float(1).div(max(max(dot(TT, TT), dot(B, B)), 1e-12).sqrt()), k = m.w.div(127).mul(has); // 由螢幕微分求切線空間
    const N = normalize(N0.add(TT.mul(iv).mul(n.r.sub(.5).mul(2)).mul(k)).add(B.mul(iv).mul(n.g.sub(.5).mul(2)).mul(k))); return glass ? { alb: alb.mul(c.a), rough: rough.min(.12), metal: float(0), N } : { alb, rough, metal, N, em: float(1).sub(c.a).mul(5) }; // c.a：玻璃是不透明度，其他是 1−自發光
  }, mat = lit(X, W, uHov, surf(false)); let glassMat = null;
  const near = new Map(), PK4 = new Map(), fine = id => { const i = P._?.near?.indexOf(id) ?? -1; if (i < 0) return fetch(`assets/obj/${id}.json`).then(r => r.json()); const k = i >> 2; if (!PK4.has(k)) { const p = fetch(`assets/obj/${pack}_${k}.json`).then(r => r.json()); PK4.set(k, p); p.catch(() => PK4.delete(k)); } return PK4.get(k).then(q => q[id]); }; // 近看的高精度版每四件一包，同一區的一起讀
  function make(id, sid, size) {
    const q = P[id], out = new THREE.Group(), g = new THREE.Group(), flat = q.z[1] < .38 * Math.max(...q.z); out.add(g); if (flat) g.rotation.set(1.15, 0, 0); const k = size / Math.max(...q.z), fit = (m, a) => { m.scale.setScalar(a.s * k); m.position.set(a.lo[0], a.lo[1] - q.z[1] / 2, a.lo[2]).multiplyScalar(k); m.userData.sid = sid; m.frustumCulled = false; g.add(m); const gl = m.geometry.userData.glass; if (gl && m.material === mat) { const e = fit(new THREE.Mesh(gl, glassMat ||= lit(X, W, uHov, surf(true), null, true)), a); e.renderOrder = 1; m.userData.glass = e; } return m; }; const lo = fit(new THREE.Mesh(q.g ||= geom(q), mat), q); let st = 0;
    out.userData.near = () => { if (st) return; st = 1; if (!near.has(id)) near.set(id, fine(id).then(unzip).then(a => ({ a, g: geom(a) }))); near.get(id).then(({ a, g: ge }) => { fit(new THREE.Mesh(ge, mat), a); lo.visible = false; if (lo.userData.glass) lo.userData.glass.visible = false; }).catch(() => st = 0); }; if (sid >= 900) out.userData.near(); return out;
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
