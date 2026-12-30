// 厚塗油畫的材質：一張筆觸圖（高低、編號、離筆觸中心多遠），每一筆只有一個明暗；掠射的陽光把顏料的稜線照出來
import * as THREE from 'three/webgpu';
import { Fn, uniform, uniformArray, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, floor, fract, dot, cross, normalize, length, select, step, atan, log2, exp2, reflect, dFdx, dFdy, positionLocal, positionWorld, normalWorld, cameraPosition, screenUV, uv, hash, Loop, int, Discard } from 'three/tsl';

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
export const PAL = { gold: vec3(.694, .371, .053), pale: vec3(.896, .665, .254), och: vec3(.333, .044, .016), brn: vec3(.069, .018, .007), wht: vec3(.888, .807, .687), cv: vec3(.80, .69, .50) };

export function paint({ X, Q, renderer, L }) {
  const nz = X.nz3, KD = new THREE.Vector3(-.60, .37, .71).normalize(), kd = vec3(KD.x, KD.y, KD.z), V4 = () => new THREE.Vector4(0, -9999, 0, 0);
  const u = { ts: uniform(0), kM: uniform(new THREE.Matrix4()), kO: uniform(1), dim: uniform(1), lv: uniform(0), near: uniform(V4()), nr: uniform(1.6), ea: uniform(0), eb: uniform(1), ek: uniform(0), bz: uniform(0), jit: uniform(0), glow: uniform(1), wob: uniform(1), sk: uniform(0), sw: uniform(0), ph: uniform(0) };
  const WK = Array.from({ length: 6 }, V4), wk = uniformArray(WK), DR = uniformArray(L.dirs.map(d => new THREE.Vector3(...d))), ER = uniformArray([new THREE.Vector3(1, 1, 1), new THREE.Vector3(1.45, 2.7, 1.9), new THREE.Vector3(.42, .72, .62)]);

  /* 筆觸圖：四層、每層一格一筆，後畫的蓋住先畫的。R 高低、G 編號、BA 這一點離筆觸中心多遠 */
  const SN = [1024, 1024, 1536][Q] || 1024, sR = new THREE.RenderTarget(SN, SN, { depthBuffer: false, type: THREE.HalfFloatType }); sR.texture.wrapS = sR.texture.wrapT = THREE.RepeatWrapping; sR.texture.generateMipmaps = false; sR.texture.minFilter = sR.texture.magFilter = THREE.LinearFilter;
  { const m = new THREE.NodeMaterial(); m.depthTest = m.depthWrite = false; m.blending = THREE.NoBlending; const NX = 5, NY = 15, hs = (a, b, c) => hash(a.add(b.mul(37)).add(c * 1009 + 17).toUint());
    m.fragmentNode = Fn(() => { const p = uv().toVar(), o = vec4(.12, .5, .5, .5).toVar();
      for (let l = 0; l < 4; l++) Loop({ start: int(-1), end: int(2), type: 'int', name: 'i' + l }, a => Loop({ start: int(-2), end: int(3), type: 'int', name: 'j' + l }, b => { const i = a['i' + l], j = b['j' + l], g = p.mul(vec2(NX, NY)).add(l * .37), c = floor(g).add(vec2(float(i), float(j))).toVar(), w = vec2(c.x.sub(floor(c.x.div(NX)).mul(NX)), c.y.sub(floor(c.y.div(NY)).mul(NY))).toVar(), r1 = hs(w.x, w.y, l * 5 + 1).toVar(), r2 = hs(w.x, w.y, l * 5 + 2), r3 = hs(w.x, w.y, l * 5 + 3).toVar(), r4 = hs(w.x, w.y, l * 5 + 4).toVar();
        const d = g.sub(c).sub(vec2(r1.mul(.7).add(.15), r2.mul(.7).add(.15))).div(vec2(NX, NY)).toVar(), an = r3.sub(.5).mul(.75), q = vec2(d.x.mul(cos(an)).add(d.y.mul(sin(an))), d.y.mul(cos(an)).sub(d.x.mul(sin(an)))).toVar(); q.y.addAssign(q.x.mul(q.x).mul(r4.sub(.5)).mul(2.2)); const W = r1.mul(.022).add(.034), Ln = r2.mul(.07).add(.135), y = q.y.div(W).toVar(), x = q.x.div(Ln).toVar();
        const br = sin(y.mul(8.3).add(r1.mul(40))).mul(.5).add(sin(y.mul(17.1).add(r3.mul(60)).add(x.mul(1.3))).mul(.32)).add(sin(y.mul(31).add(r4.mul(90))).mul(.18)).toVar(), end = float(1).sub(br.mul(.5).add(.5).mul(.34)), ins = step(abs(y), 1).mul(step(-1, x)).mul(step(x, end)).toVar();
        const ed = smoothstep(.62, .92, abs(y)).mul(smoothstep(1.0, .95, abs(y))), h = br.mul(.21).add(.46).add(ed.mul(.26)).add(smoothstep(-.45, -.92, x).mul(.20)).sub(smoothstep(.1, 1, x).mul(.20)).mul(smoothstep(1, .93, abs(y)).mul(.55).add(.45)); o.assign(mix(o, vec4(h, r4.mul(.996).add(.002), d.x.negate().mul(2.5).add(.5), d.y.negate().mul(2.5).add(.5)), ins)); }));
      return o; })(); const old = renderer.getRenderTarget(); renderer.setRenderTarget(sR); new THREE.QuadMesh(m).render(renderer); renderer.setRenderTarget(old); }
  const sT = texture(sR.texture);
  /* 一筆：uv 以公尺計。筆觸大小跟著距離換級，遠看也是一筆一筆的 */
  const strokeA = (p, dist, sz = float(1)) => { const lv = max(log2(dist.mul(sz).div(6.5)), 0).toVar(), l0 = floor(lv).toVar(), f = lv.sub(l0), s0 = exp2(l0).mul(.95).toVar(), fl = vec2(floor(u.ts.mul(6)).mul(.0035).mul(u.wob), 0), pa = p.div(s0).add(fl).toVar(), pb = p.div(s0.mul(2)).add(.37).add(fl).toVar(), b = sT.sample(pb).toVar(), k = step(b.y, f).toVar(), pq = mix(pa, pb, k).toVar(), sc = mix(s0, s0.mul(2), k).toVar(), a = sT.sample(pq).toVar(), e = 1.5 / SN, hx = sT.sample(pq.add(vec2(e, 0))).x.sub(sT.sample(pq.sub(vec2(e, 0))).x), hy = sT.sample(pq.add(vec2(0, e))).x.sub(sT.sample(pq.sub(vec2(0, e))).x); return { h: a.x, id: a.y, off: a.zw.sub(.5).div(2.5).mul(sc).toVar(), g: vec2(hx, hy).toVar(), sc }; };
  /* 影子：從低角度的太陽，跟著鏡頭 */
  const ks = [1024, 1536, 2048][Q] || 1024, kR = new THREE.RenderTarget(ks, ks, { depthTexture: new THREE.DepthTexture(ks, ks, THREE.FloatType), format: THREE.RedFormat }), kT = texture(kR.depthTexture), SH = new THREE.Scene(), dm = new THREE.MeshBasicNodeMaterial({ colorWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false }), kC = new THREE.OrthographicCamera(-60, 60, 60, -60, 1, 420), gpu = renderer.coordinateSystem === THREE.WebGPUCoordinateSystem, toUV = new THREE.Matrix4().set(.5, 0, 0, .5, 0, -.5, 0, .5, 0, 0, gpu ? 1 : .5, gpu ? 0 : .5, 0, 0, 0, 1); kC.coordinateSystem = renderer.coordinateSystem;
  const keySh = Fn(([P, N]) => { const q = u.kM.mul(vec4(P.add(N.mul(.18)), 1)).xyz.toVar(), e = max(abs(q.x.sub(.5)), abs(q.y.sub(.5))), r = 1.2 / ks; let s = float(0); for (const [x, y] of [[-.7, -.3], [.6, -.6], [.3, .8], [-.4, .6]]) s = s.add(step(q.z.sub(.0011), kT.sample(q.xy.add(vec2(x * r, y * r))).r)); return mix(s.mul(.25), float(1), smoothstep(.42, .5, e)).mul(u.kO).add(u.kO.oneMinus()); });
  const lum = c => dot(c, vec3(.32, .55, .13)), PI = Math.PI;

  /* 天空的底色與霧：金色，靠近地平線最亮 */
  const base = Fn(([d]) => { const y = d.y.toVar(), a = max(dot(normalize(vec3(d.x, 0, d.z)), normalize(vec3(-.45, 0, -1))), 0), g = smoothstep(-.10, .34, y); return mix(mix(PAL.pale.mul(vec3(1.15, .92, .70)), PAL.gold.mul(vec3(.62, .46, .34)), g), PAL.brn.mul(vec3(1.5, 1.35, 1.3)), smoothstep(.22, .80, y)).mul(a.mul(a).mul(.55).add(.55)).mul(smoothstep(-.55, -.02, y).mul(.72).add(.28)); });
  const night = d => mix(float(1), smoothstep(-.55, .75, sin(d.x.mul(1.7).add(d.y.mul(.6)).add(u.ph))).mul(.80).add(.20), u.sw); // 過場：日夜像一道漸層掃過天空
  const inA = y => smoothstep(-20, -44, y); // 越往下越暗、越紅：0 斷崖頂、1 洞穴
  const fog = (c, id = null) => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), inn = smoothstep(-14, -30, cameraPosition.y).mul(smoothstep(L.ze + 4, L.ze + 26, cameraPosition.z)), k = exp(pow(d.div(mix(float(1500), 260, inn)), 1.25).negate()), hz = mix(base(v.div(d)), vec3(.10, .030, .010), inn); return mix(hz, clamp(c, 0, 30), k).mul(u.dim).mul(night(v.div(d))); })();
  const lamps = Fn(([P, N]) => { const o = vec3(0).toVar(); Loop({ start: int(0), end: int(6), type: 'int' }, ({ i }) => { const q = wk.element(i), v = q.xyz.sub(P).toVar(), d2 = dot(v, v).toVar(), nl = max(dot(N, v.div(d2.sqrt().max(.01))).mul(.8).add(.2), 0); o.addAssign(vec3(1, .50, .16).mul(nl.mul(q.w).div(d2.mul(.34).add(.9)))); }); return o; });
  const env = Fn(([R, r]) => { const d = normalize(R).toVar(), i = inA(positionWorld.y), k = max(dot(d, kd), 0), w = r.mul(r).mul(.5).add(.004); return mix(base(d).mul(.55), vec3(.16, .055, .02), i).add(vec3(1, .74, .40).mul(w.div(k.oneMinus().add(w))).mul(float(.02).div(w.add(.016))).mul(i.oneMinus()).mul(3)); });
  const spec = (N, V, Ld, r) => { const H = normalize(Ld.add(V)), a = r.mul(r).max(.004), a2 = a.mul(a), nh = max(dot(N, H), 0), d = nh.mul(nh).mul(a2.sub(1)).add(1); return a2.div(d.mul(d).mul(3.1416)).mul(max(dot(N, Ld), 0)).mul(.25).div(max(dot(H, V), .25)); };
  const amb = y => mix(vec3(1.0, .68, .40).mul(.50), vec3(.20, .085, .036), inA(y));
  const W = { lamp: vec3(1, .74, .42), up: () => vec3(0, 1, 0), env, fog: c => fog(c), sun: (N, P) => vec3(1, .78, .46).mul(max(dot(N, kd), 0)).mul(keySh(P, N)).mul(2.1).mul(inA(P.y).oneMinus()).add(mix(vec3(1, .86, .66), vec3(1, .60, .32).mul(.9), inA(P.y)).mul(N.y.mul(.25).add(.60))).add(max(dot(N, normalize(cameraPosition.sub(P))), 0).mul(.55)).add(lamps(P, N).mul(.6)) };

  /* 塗色：alb 在筆觸中心取，明暗整筆一致；fx 可以改底色 */
  function surf({ alb, E, occ, N, V, P, T, B, s, rough = float(.5), metal = float(0), emi = vec3(0), dist, era = 0, keep = 0 }) {
    rough = float(rough); metal = float(metal); occ = float(occ); alb = vec3(alb); E = vec3(E); const id = s.id.toVar(), id2 = fract(id.mul(17.31)).toVar(), Pc = P.add(T.mul(s.off.x)).add(B.mul(s.off.y)).toVar(), n = normalize(N.sub(T.mul(s.g.x).add(B.mul(s.g.y)).mul(2.6))).toVar(), wet = smoothstep(.55, .85, fract(id.mul(5.7))), sh = keySh(Pc, N).toVar(), out_ = inA(P.y).oneMinus().toVar();
    /* 每一筆自己的色偏：亮一點、暗一點、偶爾一筆對比色 */
    const c = vec3(alb).mul(id.mul(.62).add(.68)).toVar(); c.assign(mix(c, c.mul(vec3(1.18, .92, .62)), id2.mul(.7))); c.assign(mix(c, mix(PAL.pale, PAL.och, step(.5, fract(id.mul(71)))).mul(lum(alb).mul(1.5).add(.05)), step(id2, .085).mul(.65)));
    if (era) { const w = id.mul(.55).add(smoothstep(0, 70, length(P.xz.sub(vec2(-9, u.bz)))).mul(.45)), e = select(w.lessThan(u.ek), u.eb, u.ea).toVar(), m = ER.element(e.add(.1).toInt()), red = smoothstep(.10, .30, alb.r.sub(alb.g.mul(1.6))).toVar(), st = step(.5, fract(dot(P, T).mul(1.4))), dm_ = smoothstep(.06, .0, abs(length(fract(vec2(dot(P, T), dot(P, B)).mul(1.1)).sub(.5)).sub(.27)).sub(.03)), pt = select(abs(e.sub(1)).lessThan(.5), st.mul(.45).add(.8), select(e.greaterThan(1.5), dm_.mul(1.6).add(.8), float(1))); c.assign(mix(c, c.mul(m).mul(pt), red)); }
    const nl = max(dot(N, kd), 0).toVar(), nr = max(dot(n, kd), 0), lit = smoothstep(.02, .5, nl.add(id.sub(.5).mul(.34)).mul(step(.02, nl))).mul(smoothstep(.2, .8, sh.add(id2.sub(.5).mul(.7)))).toVar(), shc = mix(vec3(1), vec3(.80, .62, .62), lit.oneMinus());
    const En = E.mul(amb(P.y)).mul(N.y.mul(.10).add(.62)).mul(shc).add(vec3(1, .74, .38).mul(lit.mul(nr.mul(.6).add(nl.mul(.4)).mul(1.25).add(.35))).mul(3.5).mul(out_)).add(lamps(Pc, normalize(N.add(n))).mul(1.25).mul(occ.mul(.6).add(.4))).toVar();
    const r = mix(rough.mul(.45).add(.45), float(.25), wet).toVar(), F = mix(vec3(.045), c, metal), o = c.mul(En).mul(metal.mul(-.55).add(1)).mul(s.h.mul(.55).add(.70)).toVar(); o.addAssign(F.mul(spec(n, V, kd, r)).mul(lit).mul(vec3(1, .82, .55)).mul(5).mul(out_)); const R = reflect(V.negate(), n); o.addAssign(F.mul(env(R, r)).mul(metal.mul(1.6).add(wet.mul(.7)).add(.2)).mul(occ)); o.addAssign(emi);
    /* 退回草稿：先剩炭筆線，再剩空白畫布 */
    const dn = length(P.sub(u.near.xyz)), am = u.near.w.mul(smoothstep(u.nr.mul(2.7), u.nr.mul(1.05), dn)).mul(smoothstep(.7, 1.1, dn)).mul(.80).mul(keep ? 0 : 1).max(u.lv.mul(1.6).sub(s.off.x.abs())).max(u.sk).toVar(), sk = step(id.mul(.94).add(.03), am), nv = abs(dot(N, V)), line = smoothstep(.30, .12, nv).max(smoothstep(.42, .20, occ)).mul(.9), hat = step(.60, fract(dot(P, T).add(dot(P, B)).mul(exp2(floor(log2(float(60).div(dist.max(2)))))))).mul(smoothstep(.62, .30, lit.mul(.35).add(occ.mul(.45)))).mul(.55), cv = PAL.cv.mul(nz(P.xy.add(P.z).mul(1.3)).x.mul(.10).add(1)).mul(mix(vec3(.50, .27, .13), vec3(1.25), out_)), dr = mix(cv, vec3(.035, .022, .016), line.max(hat).mul(smoothstep(.95, .55, u.lv)));
    return mix(o, dr, sk); }
  const frame = (N, A) => { const T = normalize(A.sub(N.mul(dot(A, N))).add(N.zxy.mul(1e-3))).toVar(); return [T, cross(N, T).toVar()]; };
  /* 道具材質。iA：[亂數, 發光倍率, 顯現, 縮放] */
  function mat(q, { side = THREE.FrontSide, fx = null, era = 0, keep = 0, sz = 1 } = {}) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }), iA = attribute('iA', 'vec4'), va = iA.toVarying('va'), vm = attribute('position', 'vec4').w.toVarying('vm'), ax = attribute('normal', 'vec4').w.mul(127).add(.5).toVarying('vx'), pl = attribute('position', 'vec4').xyz.mul(q.s).add(vec3(...q.lo)).toVarying('vp'), nl = attribute('normal', 'vec4').xyz.toVarying('vn');
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(normalWorld).toVar(); if (side === THREE.DoubleSide) N.assign(select(dot(N, V).lessThan(0), N.negate(), N));
      const c4 = attribute('color', 'vec4'), l4 = attribute('light', 'vec4'), alb = c4.rgb.mul(c4.rgb).toVar(), E = l4.rgb.mul(l4.rgb).mul(q.e).toVar(), occ = clamp(lum(E).div(.72), .04, 1).toVar(), dist = length(cameraPosition.sub(P)).toVar();
      /* 沿著零件長軸攤平：A 是長軸，另外兩個方向挑比較正面的一個 */
      const A = normalize(DR.element(floor(ax).toInt())).toVar(), h0 = select(abs(A.y).lessThan(.8), vec3(0, 1, 0), vec3(1, 0, 0)), Bx = normalize(cross(A, h0)).toVar(), Cx = cross(A, Bx).toVar(), ln = normalize(nl).toVar(), na = abs(dot(ln, A)), nb = abs(dot(ln, Bx)), nc = abs(dot(ln, Cx)), pp = pl.mul(va.w).toVar(), cap = na.greaterThan(nb.max(nc)), e2 = select(nb.greaterThan(nc), Cx, Bx).toVar(), e1 = select(cap, Bx, A).toVar(); e2.assign(select(cap, Cx, e2));
      const uvp = vec2(dot(pp, e1), dot(pp, e2)).toVar(), s = strokeA(uvp.add(va.x.mul(7.3)), dist, float(sz)), g1 = dFdx(P).toVar(), g2 = dFdy(P).toVar(), k1 = dFdx(uvp).toVar(), k2 = dFdy(uvp).toVar(), y1 = cross(g2, N).toVar(), y2 = cross(N, g1).toVar(), T = normalize(y1.mul(k1.x).add(y2.mul(k2.x)).add(N.zxy.mul(1e-9))).toVar(), B = normalize(y1.mul(k1.y).add(y2.mul(k2.y)).add(N.yzx.mul(1e-9))).toVar();
      const o = { alb, rough: c4.a, metal: vm, N, V, P, T, B, s, E, occ, dist, era, keep, emi: c4.rgb.mul(c4.rgb).mul(l4.a.mul(va.y)).mul(2.1).mul(s.h.mul(.5).add(.75)).toVar(), va }; if (fx) fx(o); return surf(o);
    })()); return m;
  }
  /* 程式產生的地面、牆面 */
  function flat(fn, { side = THREE.FrontSide, up = 0, sz = 1, keep = 0 } = {}) { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }); m.colorNode = fog(Fn(() => { const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(normalWorld).toVar(); if (side === THREE.DoubleSide) N.assign(select(dot(N, V).lessThan(0), N.negate(), N)); const dist = length(cameraPosition.sub(P)).toVar(), q = fn(P, N), T = normalize(q.T.sub(N.mul(dot(q.T, N)))).toVar(), B = cross(N, T).toVar(), s = strokeA(vec2(dot(P, T), dot(P, B)), dist, float(sz)), Pc = P.add(T.mul(s.off.x)).add(B.mul(s.off.y)).toVar(), c = q.c(Pc, s); return surf({ alb: c.alb, E: c.E || vec3(.9), occ: c.occ || float(.9), rough: c.rough || float(.6), N, V, P, T, B, s, dist, emi: c.emi || vec3(0), keep, era: c.era || 0 }); })()); return m; }

  let n = 0; const F = new THREE.Vector3(), X_ = new THREE.Vector3(), Y_ = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  function shadows(target, half, force) { if (!(force || n++ % (Q ? 2 : 4) === 0)) return; const o = renderer.getRenderTarget(); F.copy(target); X_.crossVectors(up, KD).normalize(); Y_.crossVectors(KD, X_); const g = half * 2 / ks, a = Math.round(F.dot(X_) / g) * g, b = Math.round(F.dot(Y_) / g) * g, c = F.dot(KD); F.set(0, 0, 0).addScaledVector(X_, a).addScaledVector(Y_, b).addScaledVector(KD, c); kC.position.copy(F).addScaledVector(KD, 200); kC.up.copy(up); kC.lookAt(F); kC.left = kC.bottom = -half; kC.right = kC.top = half; kC.updateProjectionMatrix(); kC.updateMatrixWorld(); u.kM.value.copy(toUV).multiply(kC.projectionMatrix).multiply(kC.matrixWorldInverse); renderer.setRenderTarget(kR); renderer.render(SH, kC); renderer.setRenderTarget(o); }
  return { u, W, WK, SH, dm, mat, flat, fog, base, env, lamps, keySh, nz, lum, kd, KD, shadows, sT, inA, amb, strokeA, surf, night, spec, dispose() { sR.dispose(); kR.dispose(); } };
}
/* 後製：畫布的織紋、上光油的暗角。沒有套用油畫濾鏡，筆觸全在模型表面 */
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, u = screenUV.toVar(), c0 = u.sub(.5).toVar(), q = c0.mul(vec2(U.asp, 1)).toVar(), r2 = dot(q, q), acc = vec3(0).toVar();
  Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(U.kick).mul(.16).mul(r2.add(.10)); acc.addAssign(clamp(tex.sample(u.sub(c0.mul(s))).rgb, 0, 40)); });
  const c = acc.div(8).toVar(); c.addAssign(bloom.rgb.mul(vec3(1, .78, .5)).mul(.8)); c.mulAssign(U.exp); c.assign(mix(c, vec3(U.flashCol).mul(1.6), U.flash));
  const m = max(c.x, max(c.y, c.z)).toVar(), t = m.mul(m.mul(2.51).add(.03)).div(m.mul(m.mul(2.43).add(.59)).add(.14)).toVar(), h = c.mul(t.div(max(m, 1e-4))).toVar(); h.assign(mix(h, vec3(t), smoothstep(.8, 1.4, m.mul(.36)).mul(.7))); h.assign(clamp(h, 0, 1)); h.mulAssign(float(1).sub(smoothstep(.15, 1.0, r2.mul(U.vig)).mul(.55)));
  const e = pow(h, vec3(1 / 2.2)).toVar(), w = u.mul(vec2(U.asp, 1)).mul(430 * Math.PI), wv = sin(w.x).mul(sin(w.y)).mul(.5).add(sin(w.x.mul(2).add(w.y.mul(.02))).mul(.12)); e.mulAssign(wv.mul(.022).add(1)); return vec4(e, 1);
})();
