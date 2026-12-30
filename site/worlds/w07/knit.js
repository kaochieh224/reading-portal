// 編織與刺繡的材質：一張針目圖（平針、羅紋、十字繡、緞面繡），針目跟著距離換級；越遠越鬆，最後只剩線
import * as THREE from 'three/webgpu';
import { Fn, uniform, uniformArray, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, floor, fract, dot, cross, normalize, length, select, step, atan, log2, exp2, dFdx, dFdy, positionLocal, positionWorld, normalWorld, cameraPosition, screenUV, uv, hash, Loop, int, Discard } from 'three/tsl';

export async function geometry(o) { // geo.json：gzip 後逐欄差分的量化網格
  const z = Uint8Array.from(atob(o.z), c => c.charCodeAt(0)), b = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), G = {};
  for (const [k, q] of Object.entries(o.h)) {
    await new Promise(r => setTimeout(r));
    let p = q.o; const n = q.n, P = new Uint16Array(n * 4), N = new Int8Array(n * 4), C = new Uint8Array(n * 4), L = new Uint8Array(n * 4);
    for (let c = 0; c < 4; c++, p += n * 2) for (let i = 0, a = 0; i < n; i++) { const d = b[p + i] | b[p + n + i] << 8; a = a + (d & 1 ? -(d + 1 >> 1) : d >> 1) & 65535; P[i * 4 + c] = a; }
    for (const T of [N, C, L]) for (let c = 0; c < 4; c++, p += n) for (let i = 0, a = 0; i < n; i++) { a = a + b[p + i] & 255; T[i * 4 + c] = a; }
    const I = n < 65536 ? new Uint16Array(q.i) : new Uint32Array(q.i); for (let i = 0, a = 0, m = q.i; i < m; i++) { const d = b[p + i] | b[p + m + i] << 8 | b[p + 2 * m + i] << 16; a += d & 1 ? -(d + 1 >> 1) : d >> 1; I[i] = a; }
    const mx = [0, 0, 0]; for (let i = 0; i < n * 4; i++) if ((i & 3) < 3 && P[i] > mx[i & 3]) mx[i & 3] = P[i]; const cen = mx.map(x => x / 131070);
    const at = A => new THREE.BufferAttribute(A, 4, true); G[k] = { A: { position: at(P), normal: at(N), color: at(C), light: at(L) }, idx: new THREE.BufferAttribute(I, 1), lo: q.lo, s: q.s, e: q.e, c: cen, r: Math.hypot(...cen), m: new THREE.Matrix4().makeScale(q.s, q.s, q.s).setPosition(...q.lo) };
  } return G;
}
export const geo = q => { const g = new THREE.BufferGeometry(); for (const k in q.A) g.setAttribute(k, q.A[k]); g.setIndex(q.idx); return g; };
const hx = h => { const c = new THREE.Color(h); return vec3(c.r, c.g, c.b); };
export const PAL = { li: hx('#c9b8da'), lg: hx('#8e7fa3'), cr: hx('#f6efe2'), mt: hx('#d9c8b0'), wh: hx('#ffffff'), dp: hx('#5e5274'), ro: hx('#dcb4c4'), ho: hx('#e6cfa0'), sg: hx('#b4c0a4') };

export function knit({ X, Q, renderer, L }) {
  const nz = X.nz3, KD = new THREE.Vector3(-.50, 1, .42).normalize(), V4 = () => new THREE.Vector4(0, -9999, 0, 0), LD = normalize(vec3(-.55, .62, .56));
  const u = { ts: uniform(0), kM: uniform(new THREE.Matrix4()), kO: uniform(1), dim: uniform(1), lv: uniform(0), wv: uniform(0), loz: uniform(0), clr: uniform(0), pull: uniform(0), tg: uniform(0), sk: uniform(0), wr: uniform(1e5), sd: uniform(5) };
  const WK = Array.from({ length: 4 }, V4), wk = uniformArray(WK), DR = uniformArray(L.dirs.map(d => new THREE.Vector3(...d)));

  /* 針目圖：8×8 針，四種針法各佔一個色版，存的是毛線的高低 */
  const SN = [512, 1024, 1024][Q] || 1024, sR = new THREE.RenderTarget(SN, SN, { depthBuffer: false, type: THREE.HalfFloatType }); sR.texture.wrapS = sR.texture.wrapT = THREE.RepeatWrapping; sR.texture.generateMipmaps = false; sR.texture.minFilter = sR.texture.magFilter = THREE.LinearFilter;
  { const m = new THREE.NodeMaterial(); m.depthTest = m.depthWrite = false; m.blending = THREE.NoBlending;
    m.fragmentNode = Fn(() => { const p = uv().mul(8).toVar(), c = floor(p).toVar(), f = fract(p).sub(.5).toVar(), md = (a, b) => a.sub(floor(a.div(b)).mul(b)), ply = (a, b, k = 5) => sin(a.mul(k * 6.2832).add(b.mul(9))).mul(.5).add(.5);
      const leg = (q, cx, cy, an, L_, W) => { const d = q.sub(vec2(cx, cy)), x = d.x.mul(Math.cos(an)).add(d.y.mul(Math.sin(an))).div(L_), y = d.y.mul(Math.cos(an)).sub(d.x.mul(Math.sin(an))).div(W), e = x.mul(x).add(y.mul(y)); return max(e.oneMinus(), 0).sqrt().mul(ply(x.mul(.62), y).mul(.20).add(.80)); };
      let st = float(0); for (const r of [-1, 0, 1]) for (const s of [-1, 1]) st = max(st, leg(f, s * .245, r, s * 1.02, .70, .235).sub(r * .04)); st = st.mul(.93).toVar();
      let pu = float(0); for (const r of [-1, 0, 1]) pu = max(pu, max(leg(f, 0, r * .5 + .06, .12, .46, .24), leg(f, r, r * .5 - .16, -.12, .46, .24)));
      const odd = step(.5, md(c.x, float(2))), rib = mix(st.mul(.72).add(.28), pu.mul(.52), odd), dg = (s, h) => { const a = f.x.mul(s).add(f.y).mul(.7071), b = f.x.sub(f.y.mul(s)).mul(.7071), y = a.div(.17), x = b.div(.64); return step(abs(x), 1).mul(max(y.mul(y).oneMinus(), 0).sqrt()).mul(ply(x.mul(.7), y, 4).mul(.22).add(.78)).mul(h).mul(smoothstep(1, .8, abs(x)).mul(.4).add(.6)); }, wv = sin(p.x.mul(25.13)).mul(sin(p.y.mul(25.13))).mul(.06).add(.14), xs = max(wv, max(dg(1, .72), dg(-1, .98)));
      const sy = p.y.mul(3), sj = hash(floor(sy).add(3).toUint()), sa = abs(sin(sy.mul(3.14159))).mul(.62).add(.22).mul(sin(p.x.mul(6.2832).div(4).add(sj.mul(6.28))).mul(.08).add(.92)).mul(sin(p.x.mul(37.7).add(sy.mul(9.42))).mul(.05).add(.95)); return vec4(st, rib, xs, sa); })();
    const old = renderer.getRenderTarget(); renderer.setRenderTarget(sR); new THREE.QuadMesh(m).render(renderer); renderer.setRenderTarget(old); }
  const sT = texture(sR.texture), sel4 = (t, k) => select(k.lessThan(.125), t.x, select(k.lessThan(.375), t.y, select(k.lessThan(.62), t.z, t.w)));
  /* 一針 8 公分；離得遠就換成更大的針，永遠看得見針腳。回傳高低、斜率、針的編號 */
  const stitch = (p, dist, k, sz = float(1)) => { const lv = max(log2(dist.mul(sz).div(5.2)), 0).toVar(), l0 = floor(lv).toVar(), f = smoothstep(.55, .95, lv.sub(l0)).toVar(), s = exp2(l0).mul(.64).toVar(), pa = p.div(s).toVar(), pb = p.div(s.mul(2)).toVar(), e = 1.6 / SN, H = q => sel4(sT.sample(q), k), D = q => vec2(H(q.add(vec2(e, 0))).sub(H(q.sub(vec2(e, 0)))), H(q.add(vec2(0, e))).sub(H(q.sub(vec2(0, e))))); const h = mix(H(pa), H(pb), f).toVar(), g = mix(D(pa), D(pb), f).toVar(), cs = mix(s, s.mul(2), step(.5, f)).div(8).toVar(), ce = floor(p.div(cs)).toVar(); return { h, g, cs, ce, id: hash(ce.x.add(ce.y.mul(113)).add(9e4).toUint()).toVar(), row: hash(floor(p.y.div(.30)).add(5e3).toUint()).toVar() }; };
  /* 由上往下的柔影：只有貼近時才看得出來 */
  const ks = [512, 1024, 1024][Q] || 1024, kR = new THREE.RenderTarget(ks, ks, { depthTexture: new THREE.DepthTexture(ks, ks, THREE.FloatType), format: THREE.RedFormat }), kT = texture(kR.depthTexture), SH = new THREE.Scene(), dm = new THREE.MeshBasicNodeMaterial({ colorWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false }), kC = new THREE.OrthographicCamera(-30, 30, 30, -30, 1, 200), gpu = renderer.coordinateSystem === THREE.WebGPUCoordinateSystem, toUV = new THREE.Matrix4().set(.5, 0, 0, .5, 0, -.5, 0, .5, 0, 0, gpu ? 1 : .5, gpu ? 0 : .5, 0, 0, 0, 1); kC.coordinateSystem = renderer.coordinateSystem;
  const keySh = Fn(([P, N]) => { const q = u.kM.mul(vec4(P.add(N.mul(.12)), 1)).xyz.toVar(), e = max(abs(q.x.sub(.5)), abs(q.y.sub(.5))), r = 1 / ks; let s = float(0); for (const [x, y] of [[-3, -1], [2, -4], [1, 3], [-2, 5], [5, 1], [-6, -4], [6, 6], [-5, 8]]) s = s.add(step(q.z.sub(.0008), kT.sample(q.xy.add(vec2(x * r, y * r))).r)); return mix(s.mul(.125), float(1), smoothstep(.40, .5, e)).mul(u.kO).add(u.kO.oneMinus()); });
  const lum = c => dot(c, vec3(.32, .55, .13));

  /* 天空是一整塊淡紫的織物；底下是看不見底的裂谷 */
  const base = Fn(([d]) => { const y = d.y.toVar(), t = smoothstep(-.02, .75, y), b = smoothstep(.02, -.65, y); return mix(mix(mix(vec3(.60, .47, .53), PAL.li.mul(vec3(.50, .43, .66)), t), PAL.lg.mul(vec3(.42, .38, .46)), b), vec3(.80, .74, .74), u.clr); });
  const fog = c => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), k = exp(pow(d.div(mix(float(430), float(900), u.tg)), 1.2).negate()).mul(u.sk.mul(.80).mul(smoothstep(u.sd.add(.9), u.sd.add(5), d)).oneMinus()); return mix(base(v.div(d)), clamp(c, 0, 20), k).mul(u.dim); })();
  const lamps = Fn(([P, N]) => { const o = vec3(0).toVar(); Loop({ start: int(0), end: int(4), type: 'int' }, ({ i }) => { const q = wk.element(i), v = q.xyz.sub(P).toVar(), d2 = dot(v, v).toVar(), nl = dot(N, v.div(d2.sqrt().max(.01))).mul(.5).add(.5); o.addAssign(vec3(1, .62, .34).mul(nl.mul(q.w).div(d2.mul(.30).add(1)))); }); return o; });
  const env = Fn(([R, r]) => base(normalize(R)).mul(.55));
  const W = { lamp: vec3(1, .95, .92), up: () => vec3(0, 1, 0), env, fog: c => fog(c), sun: (N, P) => vec3(1, .95, .90).mul(dot(N, LD).mul(.5).add(.5).mul(.95)).add(vec3(.92, .88, 1).mul(N.y.mul(.18).add(.62))).mul(keySh(P, N).mul(.25).add(.75)).add(lamps(P, N).mul(.6)) };

  /* 針織表面：每一針的明暗、毛線之間的凹陷、邊緣的絨毛 */
  function surf({ alb, E = vec3(1), k, N, V, P, T, B, s, lo = float(0), emi = vec3(0), rel = float(1) }) {
    alb = vec3(alb); E = vec3(E); const h = s.h, sag = smoothstep(.1, .8, lo).toVar();
    /* 越鬆，毛線之間的洞越大；最後整排整排消失 */
    const un = max(u.lv.mul(1.35).sub(s.row.mul(.35)), u.wv.mul(1.35).sub(s.row.mul(.35))).max(smoothstep(u.wr.mul(.72).sub(3), u.wr, length(P.xz).add(s.row.mul(4)))).toVar(), gone = max(sag, un).toVar();
    Discard(h.lessThan(gone.mul(.62)).or(s.row.mul(.97).add(.02).lessThan(smoothstep(.55, 1, lo).mul(.90).max(smoothstep(.55, .98, un)))));
    const n = normalize(N.sub(T.mul(s.g.x).add(B.mul(s.g.y)).mul(rel.mul(1.7)))).toVar(), nv = clamp(dot(N, V), 0, 1).toVar(), wool = s.id.sub(.5).mul(.13).add(1), c = alb.mul(wool).toVar(); c.assign(mix(c, c.mul(vec3(1.06, .96, 1.05)), fract(s.id.mul(13.7)))); c.mulAssign(mix(1, h.mul(.62).add(.52), rel));
    const wrap = dot(n, LD).mul(.5).add(.5).toVar(), sh = keySh(P, N).mul(.56).add(.44).toVar(), Li = vec3(1, .955, .90).mul(wrap.mul(wrap).mul(1.02)).mul(sh).add(vec3(.90, .86, 1).mul(n.y.mul(.16).add(.30))).mul(E.mul(.75).add(.28)).add(lamps(P, n)).toVar();
    const o = c.mul(Li).toVar(), fz = pow(nv.oneMinus(), 2.6).mul(nz(vec2(s.ce.x.mul(.37).add(P.y.mul(9)), P.x.add(P.z).mul(9))).x.mul(.6).add(.85)); o.addAssign(mix(c, vec3(1), .35).mul(fz).mul(.42).mul(E)); o.addAssign(emi); o.assign(mix(o, vec3(lum(o)).mul(vec3(1.02, .97, 1.06)), lo.mul(.45))); return o; }
  /* 道具材質。iA：[亂數, 鬆開多少, 顯現, 縮放] */
  function mat(q, { fx = null, sz = 1, wob = 1, still = 0 } = {}) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), iA = attribute('iA', 'vec4'), va = iA.toVarying('va'), p4 = attribute('position', 'vec4'), vk = p4.w.toVarying('vm'), ax = attribute('normal', 'vec4').w.mul(127).add(.5).toVarying('vx'), pl = p4.xyz.mul(q.s).add(vec3(...q.lo)).toVarying('vp'), vn = attribute('normal', 'vec4').xyz.toVarying('vn');
    { const w = p4.xyz.mul(q.s), l = iA.y, a = sin(w.x.mul(1.3).add(w.y.mul(2.1)).add(u.ts.mul(.8)).add(iA.x.mul(20))), b = sin(w.z.mul(1.7).sub(w.y.mul(1.1)).add(u.ts.mul(.6)).add(iA.x.mul(9))), c = sin(w.x.add(w.z).mul(.9).add(u.ts.mul(.5))); m.positionNode = p4.xyz.add(vec3(a, b.mul(.7).sub(.5), c).mul(l.mul(l)).mul(.55 * wob).div(iA.w.max(.05).mul(q.s))); }
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(normalWorld).toVar(); N.assign(select(dot(N, V).lessThan(0), N.negate(), N)); const c4 = attribute('color', 'vec4'), l4 = attribute('light', 'vec4'), alb = c4.rgb.mul(c4.rgb).toVar(), E = l4.rgb.mul(l4.rgb).mul(q.e).toVar(), dist = length(cameraPosition.sub(P)).toVar();
      const A = normalize(DR.element(floor(ax).toInt())).toVar(), h0 = select(abs(A.y).lessThan(.8), vec3(0, 1, 0), vec3(1, 0, 0)), Bx = normalize(cross(A, h0)).toVar(), Cx = cross(A, Bx).toVar(), ln = normalize(vn).toVar(), na = abs(dot(ln, A)), nb = abs(dot(ln, Bx)), nc = abs(dot(ln, Cx)), pp = pl.mul(va.w).toVar(), cap = na.greaterThan(nb.max(nc)), e2 = select(nb.greaterThan(nc), Cx, Bx).toVar(), e1 = select(cap, Bx, A).toVar(); e2.assign(select(cap, Cx, e2));
      const uvp = vec2(dot(pp, e1), dot(pp, e2)).toVar(), yarn = vk.greaterThan(.9), kk = select(yarn, float(.75), vk).toVar(), s = stitch(select(yarn, uvp.mul(.55), uvp).add(floor(va.x.mul(9)).mul(.64)), dist, kk, float(sz)), g1 = dFdx(P).toVar(), g2 = dFdy(P).toVar(), k1 = dFdx(uvp).toVar(), k2 = dFdy(uvp).toVar(), y1 = cross(g2, N).toVar(), y2 = cross(N, g1).toVar(), T = normalize(y1.mul(k1.x).add(y2.mul(k2.x)).add(N.zxy.mul(1e-9))).toVar(), B = normalize(y1.mul(k1.y).add(y2.mul(k2.y)).add(N.yzx.mul(1e-9))).toVar();
      const o = { alb, E, k: kk, N, V, P, T, B, s, lo: still ? va.y.mul(float(still)) : va.y.max(smoothstep(26, 74, dist).mul(.70).mul(u.tg.mul(.85).oneMinus())).toVar(), va, pl, dist, rel: select(yarn, float(.45), float(1)), emi: alb.mul(l4.a).mul(.9).mul(s.h.mul(.4).add(.8)).toVar() }; if (fx) fx(o); return surf(o);
    })()); return m; }
  /* 程式產生的布面：地毯、浪、山、冰 */
  function flat(fn, { side = THREE.DoubleSide, pos = null, sz = 1, far = 1 } = {}) { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }); if (pos) m.positionNode = pos; const lp = (pos || positionLocal).toVarying('vL');
    m.colorNode = fog(Fn(() => { const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(cross(dFdx(P), dFdy(P))).toVar(); N.assign(select(dot(N, V).lessThan(0), N.negate(), N)); const dist = length(cameraPosition.sub(P)).toVar(), s = stitch(vec2(lp.x, lp.z), dist, float(fn.k ?? 0), float(sz)), T = normalize(vec3(1, 0, 0).sub(N.mul(N.x))).toVar(), B = cross(N, T).toVar(), q0 = floor(vec2(lp.x, lp.z).div(s.cs)).add(.5).mul(s.cs), c = fn(q0, lp, s, P, dist); return surf({ alb: c.alb, E: c.E || vec3(1), k: float(fn.k ?? 0), N, V, P, T, B, s, lo: smoothstep(28, 78, dist).mul(.68 * far).mul(u.tg.mul(.85).oneMinus()).max(c.lo || 0).toVar(), emi: c.emi || vec3(0) }); })()); return m; }

  let n = 0; const F_ = new THREE.Vector3(), X_ = new THREE.Vector3(), Y_ = new THREE.Vector3(), up = new THREE.Vector3(0, 0, 1);
  function shadows(target, half, force) { if (!(force || n++ % (Q ? 2 : 4) === 0)) return; const o = renderer.getRenderTarget(); F_.copy(target); X_.crossVectors(up, KD).normalize(); Y_.crossVectors(KD, X_); const g = half * 2 / ks, a = Math.round(F_.dot(X_) / g) * g, b = Math.round(F_.dot(Y_) / g) * g, c = F_.dot(KD); F_.set(0, 0, 0).addScaledVector(X_, a).addScaledVector(Y_, b).addScaledVector(KD, c); kC.position.copy(F_).addScaledVector(KD, 44); kC.up.copy(up); kC.lookAt(F_); kC.left = kC.bottom = -half; kC.right = kC.top = half; kC.far = 100; kC.updateProjectionMatrix(); kC.updateMatrixWorld(); u.kM.value.copy(toUV).multiply(kC.projectionMatrix).multiply(kC.matrixWorldInverse); renderer.setRenderTarget(kR); renderer.render(SH, kC); renderer.setRenderTarget(o); }
  return { u, W, WK, SH, dm, mat, flat, fog, base, env, lamps, keySh, nz, lum, stitch, surf, shadows, sT, dispose() { sR.dispose(); kR.dispose(); } };
}
/* 後製：柔和、低反差，四周稍微收暗 */
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, u = screenUV.toVar(), c0 = u.sub(.5).toVar(), q = c0.mul(vec2(U.asp, 1)).toVar(), r2 = dot(q, q), acc = vec3(0).toVar();
  Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(U.kick).mul(.16).mul(r2.add(.10)); acc.addAssign(clamp(tex.sample(u.sub(c0.mul(s))).rgb, 0, 40)); });
  const c = acc.div(8).toVar(); c.addAssign(bloom.rgb.mul(.35)); c.mulAssign(U.exp); c.assign(mix(c, vec3(U.flashCol).mul(1.6), U.flash)); const m = max(c.x, max(c.y, c.z)).toVar(), t = m.mul(m.mul(.5).add(.98)).div(m.mul(m.mul(.5).add(.72)).add(.36)).toVar(), h = c.mul(t.div(max(m, 1e-4))).toVar(); h.assign(clamp(h, 0, 1)); h.mulAssign(float(1).sub(smoothstep(.2, 1.1, r2.mul(U.vig)).mul(vec3(.30, .34, .24)))); return vec4(pow(h, vec3(1 / 2.2)), 1);
})();
