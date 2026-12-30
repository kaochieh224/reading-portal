// 印刷的規則：所有東西只有紙和墨兩種顏色，灰色由網點產生，立體感靠面向與斜右下的硬影子，線條是另外畫上去的
import * as THREE from 'three/webgpu';
import { Fn, uniform, uniformArray, attribute, vec2, vec3, vec4, float, int, mix, smoothstep, clamp, max, min, abs, sin, cos, floor, fract, dot, cross, normalize, length, select, step, sign, screenUV, screenCoordinate, screenSize, cameraPosition, positionWorld, Discard, uv, hash, pow, exp, atan } from 'three/tsl';

const lin = h => new THREE.Color(h), C3 = h => { const c = lin(h); return vec3(c.r, c.g, c.b); };
export const PAPER = C3('#F4F1EA'), INK = C3('#171717'), RED = C3('#D4101A');

/* 模型解碼：面與線分開。線的每一端帶著兩側的法線，圓弧的輪廓才能依視角決定要不要畫 */
export async function decode(g) {
  const out = {}, un = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); let k = 0;
  for (const [name, q] of Object.entries(g)) {
    const B = await un(Uint8Array.from(atob(q.d), c => c.charCodeAt(0))), dv = new DataView(B.buffer, B.byteOffset), n = q.n; let o = 0;
    const pos = m => { const a = new Float32Array(m * 3); for (let c = 0; c < 3; c++) for (let i = 0; i < m; i++, o += 2) a[i * 3 + c] = dv.getUint16(o, true) / 65535 * q.s[c] + q.lo[c]; return a; }, nor = (m, w) => { const a = new Float32Array(m * 4); for (let c = 0; c < 3; c++) for (let i = 0; i < m; i++, o++) a[i * 4 + c] = dv.getInt8(o) / 127; return a; };
    const P = pos(n), N = nor(n); for (let i = 0; i < n; i++) N[i * 4 + 3] = B[o++]; const I = q.big ? new Uint32Array(q.f * 3) : new Uint16Array(q.f * 3); for (let i = 0; i < q.f * 3; i++, o += q.big ? 4 : 2) I[i] = q.big ? dv.getUint32(o, true) : dv.getUint16(o, true);
    const r = out[name] = { P, N, I, c: q.c, r: q.r, e: q.e };
    if (q.e) { const m = q.e, a = pos(m), b = pos(m), n1 = nor(m), n2 = nor(m), LP = new Float32Array(m * 12), LB = new Float32Array(m * 12), L1 = new Float32Array(m * 16), L2 = new Float32Array(m * 16), LI = new Uint32Array(m * 6); for (let i = 0; i < m; i++) { const fl = B[o++]; for (let v = 0; v < 4; v++) { const e = v >> 1, s = (v & 1 ? 1 : -1) * (e ? -1 : 1), j = i * 4 + v; for (let c = 0; c < 3; c++) { LP[j * 3 + c] = (e ? b : a)[i * 3 + c]; LB[j * 3 + c] = (e ? a : b)[i * 3 + c]; L1[j * 4 + c] = n1[i * 4 + c]; L2[j * 4 + c] = n2[i * 4 + c]; } L1[j * 4 + 3] = fl; L2[j * 4 + 3] = s; } LI.set([i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 1, i * 4 + 3, i * 4 + 2], i * 6); } r.L = { P: LP, B: LB, N1: L1, N2: L2, I: LI }; }
    if (++k % 12 === 0) await new Promise(r => setTimeout(r));
  }
  return out;
}

export function ink({ X, plates = [] }) {
  const V3 = (...a) => new THREE.Vector3(...a), u = { ts: uniform(0), R: uniform(V3(1, 0, 0)), sd: uniform(new THREE.Vector2(.2, .6)), lw: uniform(.0005), ke: uniform(1), sq: uniform(0), ed: uniform(1e5), cq: uniform(V3()), px: uniform(1), clip: uniform(new THREE.Vector4(0, 0, 0, 1e6)), rad: uniform(34) };
  const PC = uniformArray([...plates, ...Array(9 - plates.length).fill([0, 0, 0])].map(p => new THREE.Vector4(...p, 0)), 'vec4'), PF = uniformArray(Array.from({ length: 9 }, () => new THREE.Vector4()), 'vec4'); // 每塊版：翻轉角、抬升、反白
  const rowsA = () => ['r0', 'r1', 'r2', 'ri'].map(k => attribute(k, 'vec4'));
  const plateAt = (p, k) => { const c = PC.element(k), f = PF.element(k), q = p.sub(c.xyz), s = sin(f.x), o = cos(f.x); return vec3(q.x, q.y.mul(o).sub(q.z.mul(s)).add(f.y), q.y.mul(s).add(q.z.mul(o))).add(c.xyz); };
  /* 離開時整個世界變成一張紙：先壓扁，再從右邊捲起翻面 */
  const sheet = p => { const a = vec3(p.x, mix(p.y, u.cq.y, u.sq), p.z).toVar(), d = dot(a.sub(u.cq), u.R).toVar(), rad = u.rad, th = d.sub(u.ed).max(0).div(rad), nd = select(d.greaterThan(u.ed), u.ed.add(sin(min(th, 3.1416)).mul(rad)).sub(max(th.sub(3.1416), 0).mul(rad)), d), h = select(d.greaterThan(u.ed), cos(min(th, 3.1416)).oneMinus().mul(rad), float(0)); return a.add(u.R.mul(nd.sub(d))).add(vec3(0, h, 0)); };
  /* 面向決定明暗：上面是紙，左面是網點，右面是墨 */
  const T0 = [[0, .22, 1], [1, .80, 1], [.16, .46, 1], [0, 0, 0], [.05, .30, 1], [1, 1, 1]], pick = (k, j) => { let e = float(T0[0][j]); for (let i = 1; i < 6; i++) e = select(k.greaterThan(i - .5), float(T0[i][j]), e); return e; };
  const tone = (N, k) => { const s = dot(N, u.R), side = mix(pick(k, 1), pick(k, 2), smoothstep(-.12, .62, s)), hi = pick(k, 1).mul(smoothstep(-1, -.3, s).mul(.75).add(.25)); return mix(select(s.lessThan(-.12), mix(pick(k, 1), hi, .6), side), pick(k, 0), smoothstep(.45, .80, N.y)); };
  /* 網點與排線固定在畫面上，走近也不會變大 */
  const dots = t => { const s = screenCoordinate.xy.div(u.px), a = vec2(s.x.add(s.y), s.x.sub(s.y)).mul(.7071 * 6.2832 / 7.6), v = cos(a.x).add(cos(a.y)).mul(.25).add(.5), th = t.oneMinus(); return smoothstep(th.sub(.13), th.add(.13), v).mul(smoothstep(.015, .06, t)).max(smoothstep(.94, .985, t)); }, hatch = t => { const s = screenCoordinate.xy.div(u.px), v = abs(fract(s.x.add(s.y).div(8)).sub(.5)).mul(2); return smoothstep(t.sub(.16), t.add(.16), v).oneMinus().mul(smoothstep(.015, .06, t)).max(smoothstep(.94, .985, t)); };
  const paint = m => mix(PAPER, INK, m).mul(u.ke), basic = (n, o = {}) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, ...o }); if (n) m.colorNode = n; return m; };
  const gate = va => { const t = va.w, s = screenCoordinate.xy.div(u.px), v = fract(s.x.mul(.31).add(s.y.mul(.57)).add(floor(s.x.div(3)).mul(.37))); Discard(v.greaterThan(t.mul(1.02))); }, clipTo = P => Discard(length(P.xz.sub(u.clip.xz)).greaterThan(u.clip.w));

  const toward = (p, k) => p.add(cameraPosition.sub(p).mul(k));
  const maker = ([r0, r1, r2, ri]) => { /* 同一套規則，實例資料可以來自屬性，也可以來自一整池的陣列 */
  const local = (p, o) => { let q = p; if (o.bend) { const c = ri.z, x = p.x; q = vec3(sin(x.mul(c).add(.0001)).div(c.add(.0001)), p.y.add(cos(x.mul(c)).oneMinus().div(c.add(.0001))), p.z); } if (o.wave) q = vec3(p.x, p.y.add(sin(p.x.mul(9).add(ri.z).add(u.ts.mul(1.3))).mul(.5)).add(sin(p.x.mul(4).sub(u.ts.mul(.8)).add(ri.z.mul(2))).mul(.5)), p.z); return vec3(dot(r0, vec4(q, 1)), dot(r1, vec4(q, 1)), dot(r2, vec4(q, 1))); };
  const nrm = n => { const c = vec3(dot(vec3(r0.x, r1.x, r2.x), vec3(r0.x, r1.x, r2.x)), dot(vec3(r0.y, r1.y, r2.y), vec3(r0.y, r1.y, r2.y)), dot(vec3(r0.z, r1.z, r2.z), vec3(r0.z, r1.z, r2.z))), m = n.div(max(c, 1e-8)); return normalize(vec3(dot(r0.xyz, m), dot(r1.xyz, m), dot(r2.xyz, m))); };
  const world = (p, o) => sheet(plateAt(local(p, o), int(ri.x)));
  function fill(o = {}) {
    const nk = attribute('nk', 'vec4'), m = basic(null, { side: o.bend || o.wave ? THREE.DoubleSide : THREE.FrontSide }), va = ri.toVarying('va'), vn = nrm(nk.xyz).toVarying('vn'), vk = nk.w.toVarying('vk'), inv = PF.element(int(ri.x)).z.toVarying('vi'), wp = local(attribute('position', 'vec3'), {}).toVarying('vw'), rel = local(attribute('position', 'vec3'), {}).y.sub(ri.y).toVarying('vr');
    m.positionNode = Fn(() => world(attribute('position', 'vec3'), o))();
    m.colorNode = Fn(() => { gate(va); if (o.clip) clipTo(wp); const N = normalize(vn).toVar(), k = floor(vk.add(.5)), t = tone(N, k).toVar(); t.assign(select(t.lessThan(.94), t.add(smoothstep(2.4, 0, rel).mul(smoothstep(.5, .1, abs(N.y))).mul(.22)).min(.93), t)); if (o.tone) t.assign(o.tone(t, va, wp, N, k)); t.assign(mix(t, t.oneMinus(), inv)); return paint(select(abs(k.sub(4)).lessThan(.5), hatch(t), dots(t))); })(); return m;
  }
  function line(o = {}) {
    const m = basic(null, { side: THREE.DoubleSide, transparent: true }), b = attribute('eb', 'vec3'), e1 = attribute('e1', 'vec4'), e2 = attribute('e2', 'vec4'), va = ri.toVarying('va'), wp = local(attribute('position', 'vec3'), {}).toVarying('vw'), vs = e2.w.toVarying('vs');
    const fl = e1.w, hard = fl.mod(2), kk = floor(fl.div(2)), n1 = nrm(e1.xyz), n2 = nrm(e2.xyz), pw = plateAt(local(attribute('position', 'vec3'), {}), int(ri.x)), V = normalize(cameraPosition.sub(pw)), f1 = dot(n1, V), f2 = dot(n2, V), sil = step(f1.mul(f2), 0), t1 = select(f1.greaterThan(0), tone(n1, kk), float(1)), t2 = select(f2.greaterThan(0), tone(n2, kk), float(1)), dark = step(.79, min(t1, t2)).toVarying('vd'), any = step(0, max(f1, f2)), inv = PF.element(int(ri.x)).z.toVarying('vi');
    m.positionNode = Fn(() => { const p = world(attribute('position', 'vec3'), o).toVar(), q = world(b, o).toVar(), d = length(cameraPosition.sub(p)).toVar(), v = cameraPosition.sub(p).div(d), dir = normalize(p.sub(q).add(vec3(1e-6))), sd = normalize(cross(dir, v)), w = u.lw.mul(d).mul(mix(float(.62), 1.15, sil)).mul(max(hard, sil)).mul(any).mul(clamp(length(vec3(r0.y, r1.y, r2.y)).mul(o.thin || 6).div(u.lw.mul(d).mul(6)), .35, 1)); return toward(p.add(sd.mul(w).mul(e2.w)).add(dir.mul(w).mul(.6)), float(.0007).add(float(.03).div(d))); })();
    m.colorNode = Fn(() => { gate(va); if (o.clip) clipTo(wp); return paint(mix(dark.oneMinus(), dark, inv)); })(); m.opacityNode = smoothstep(1.0, .55, abs(vs)); return m;
  }
  function shade(o = {}) { // 影子：把整個東西沿斜右下壓平在它站的那塊版上
    const m = basic(null, { side: THREE.DoubleSide }), va = ri.toVarying('va'), p0 = local(attribute('position', 'vec3'), o), h = max(p0.y.sub(ri.y), 0), q = vec3(p0.x.add(u.sd.x.mul(h)), ri.y.add(.02), p0.z.add(u.sd.y.mul(h))), c = PC.element(int(ri.x)), l = q.xz.sub(c.xz).toVarying('vl'), inv = PF.element(int(ri.x)).z.toVarying('vi'), un = p0.y.sub(ri.y).toVarying('vu'), vq = q.toVarying('vq');
    m.positionNode = Fn(() => toward(sheet(plateAt(q, int(ri.x))), float(.0004)))(); m.colorNode = Fn(() => { gate(va); Discard(max(abs(l.x), abs(l.y)).greaterThan(28.6).or(un.lessThan(o.clip ? .16 : -.05))); if (o.clip) clipTo(vq); return paint(mix(dots(float(o.st || 1)), float(.0), inv)); })(); return m;
  }
  return { fill, line, shade }; };
  const pool = n => { const data = Array.from({ length: n * 4 }, () => new THREE.Vector4()), ua = uniformArray(data, 'vec4'), pid = attribute('pid', 'float').add(.5).toInt().mul(4).toVar(), m = maker([0, 1, 2, 3].map(k => ua.element(pid.add(k)))); return { data, ...m }; };
  return { u, PC, PF, plateAt, sheet, toward, tone, dots, hatch, paint, basic, gate, pool, ...maker(rowsA()) };
}

/* 印刷完成的那一道：紙纖維、墨色不勻、套色誤差 */
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, w = screenUV.toVar(), c0 = w.sub(.5).toVar(), k = U.kick, e = U.px, a = vec3(0).toVar();
  for (let i = 0; i < 5; i++) a.addAssign(clamp(tex.sample(w.sub(c0.mul(k.mul(.035 * i)))).rgb, 0, 4)); a.divAssign(5);
  const g = tex.sample(w.add(vec2(e.x.mul(2.2), e.y.mul(1.4)))).rgb, sat = max(a.r, max(a.g, a.b)).sub(min(a.r, min(a.g, a.b))), c = a.mul(mix(float(1), dot(g, vec3(.333)).div(.88).clamp(0, 1), float(.16).mul(smoothstep(.16, .05, sat)))).toVar(); // 第二版稍微偏移，墨邊多一道淡影
  c.assign(mix(c, vec3(U.flashCol), U.flash)); c.mulAssign(U.exp); const l = dot(c, vec3(.333)).toVar(), s = w.mul(vec2(U.asp, 1)), f = X.nz3(s.mul(38)).x.mul(.5).add(X.nz3(vec2(s.y.mul(9), s.x.mul(190))).y.mul(.5)), gr = hash(floor(w.mul(vec2(1920, 1080))).dot(vec2(1, 1920)).toUint()).sub(.5);
  c.mulAssign(f.mul(.022).add(gr.mul(.03)).mul(smoothstep(.1, .6, l)).add(1)); c.addAssign(vec3(.013).mul(smoothstep(.12, .0, l)).mul(smoothstep(.25, .7, X.nz3(s.mul(7)).z.add(gr.mul(.8))))); // 實地墨面有細小的露白
  const v = c.div(max(max(c.r, max(c.g, c.b)).sub(.98), 0).mul(.8).add(1)); return vec4(pow(clamp(v, 0, 1), vec3(1 / 2.2)), 1);
})();
