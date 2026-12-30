// 底片世界的光與材質：一道會移動的硬光束（自己的影子圖）、光束外的深紅單色、粗顆粒底片的後製
import * as THREE from 'three/webgpu';
import { Fn, uniform, uniformArray, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, floor, fract, dot, cross, normalize, length, select, step, atan, reflect, refract, positionLocal, positionWorld, normalWorld, cameraPosition, screenUV, screenCoordinate, dFdx, dFdy, frontFacing, hash, Loop, int } from 'three/tsl';

export async function geometry(o) { // geo.json：gzip 後逐欄差分的量化網格
  const z = Uint8Array.from(atob(o.z), c => c.charCodeAt(0)), b = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), G = {};
  for (const [k, q] of Object.entries(o.h)) {
    await new Promise(r => setTimeout(r)); // 讓讀取介面有空檔重畫
    let p = q.o; const n = q.n, P = new Uint16Array(n * 4), N = new Int8Array(n * 4), C = new Uint8Array(n * 4), L = new Uint8Array(n * 4);
    for (let c = 0; c < 4; c++, p += n * 2) for (let i = 0, a = 0; i < n; i++) { const d = b[p + i] | b[p + n + i] << 8; a = a + (d & 1 ? -(d + 1 >> 1) : d >> 1) & 65535; P[i * 4 + c] = a; }
    for (const T of [N, C, L]) for (let c = 0; c < 4; c++, p += n) for (let i = 0, a = 0; i < n; i++) { a = a + b[p + i] & 255; T[i * 4 + c] = a; }
    const I = n < 65536 ? new Uint16Array(q.i) : new Uint32Array(q.i); for (let i = 0, a = 0, m = q.i; i < m; i++) { const d = b[p + i] | b[p + m + i] << 8 | b[p + 2 * m + i] << 16; a += d & 1 ? -(d + 1 >> 1) : d >> 1; I[i] = a; }
    const mx = [0, 0, 0]; for (let i = 0; i < n * 4; i++) if ((i & 3) < 3 && P[i] > mx[i & 3]) mx[i & 3] = P[i]; const cen = mx.map(x => x / 131070);
    const at = A => new THREE.BufferAttribute(A, 4, true); G[k] = { A: { position: at(P), normal: at(N), color: at(C), light: at(L) }, idx: new THREE.BufferAttribute(I, 1), lo: q.lo, s: q.s, e: q.e, c: cen, r: Math.hypot(...cen), m: new THREE.Matrix4().makeScale(q.s, q.s, q.s).setPosition(...q.lo) };
  } return G;
}
export const geo = q => { const g = new THREE.BufferGeometry(); for (const k in q.A) g.setAttribute(k, q.A[k]); g.setIndex(q.idx); return g; };

export function light({ U, X, Q, renderer, L }) {
  const nz = X.nz3, u = { ts: uniform(0), Lp: uniform(new THREE.Vector3(0, 40, 0)), Ld: uniform(new THREE.Vector3(0, -1, 0)), Lt: uniform(.16), Li: uniform(1), Ln: uniform(60), bM: uniform(new THREE.Matrix4()), kM: uniform(new THREE.Matrix4()), kO: uniform(1), open: uniform(1), dim: uniform(1), spot: uniform(new THREE.Vector4(0, 0, 0, 0)), pa: uniform(4), pb: uniform(4), pk: uniform(0), run: uniform(0), bel: uniform(1), leave: uniform(0), jit: uniform(0) };
  const WK = Array.from({ length: 6 }, () => new THREE.Vector4(0, -999, 0, 0)), wk = uniformArray(WK), KD = new THREE.Vector3(.34, .78, -.62).normalize(), kd = vec3(KD.x, KD.y, KD.z), IR = vec3(L.ir[0], L.ir[1], L.ir[2]);

  /* 影子圖：光束一張（透視），從光圈方向來的紅光一張（正交，跟著鏡頭） */
  const RT = (n, m) => { const t = new THREE.RenderTarget(n, n, { depthTexture: new THREE.DepthTexture(n, n, THREE.FloatType), format: THREE.RedFormat }); t.texture.name = m; return t; };
  const bs = [512, 1024, 1536][Q] || 1024, ks = [512, 1024, 1536][Q] || 1024, bR = RT(bs, 'beam'), kR = RT(ks, 'key'), bT = texture(bR.depthTexture), kT = texture(kR.depthTexture), SH = new THREE.Scene(), dm = new THREE.MeshBasicNodeMaterial({ colorWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false });
  const gpu = renderer.coordinateSystem === THREE.WebGPUCoordinateSystem, toUV = new THREE.Matrix4().set(.5, 0, 0, .5, 0, -.5, 0, .5, 0, 0, gpu ? 1 : .5, gpu ? 0 : .5, 0, 0, 0, 1), bC = new THREE.PerspectiveCamera(20, 1, 1, 100), kC = new THREE.OrthographicCamera(-60, 60, 60, -60, 1, 260); bC.coordinateSystem = kC.coordinateSystem = renderer.coordinateSystem;
  const rnd2 = hash(screenCoordinate.x.floor().add(screenCoordinate.y.floor().mul(2017)).add(u.jit.mul(7919)).toUint()), disc = Array.from({ length: 4 }, (_, i) => { const a = i * 2.39996, r = Math.sqrt((i + .5) / 4); return [Math.cos(a) * r, Math.sin(a) * r]; });
  const tap = (map, uvw, rad, bias) => { const a = rnd2.mul(6.283), c = cos(a).mul(rad).toVar(), s = sin(a).mul(rad).toVar(); let o = float(0); for (const [x, y] of disc) o = o.add(step(uvw.z.sub(bias), map.sample(uvw.xy.add(vec2(c.mul(x).sub(s.mul(y)), s.mul(x).add(c.mul(y))))).r)); return o.mul(.25); };
  const beamSh = Fn(([P, N]) => { const h = u.bM.mul(vec4(P.add(N.mul(.06)), 1)).toVar(), q = h.xyz.div(h.w).toVar(), out = step(.5, max(abs(q.x.sub(.5)), abs(q.y.sub(.5)))); return max(tap(bT, q, float(1.6 / bs), float(.00035)), out); });
  const keySh = Fn(([P, N]) => { const q = u.kM.mul(vec4(P.add(N.mul(.12)), 1)).xyz.toVar(), e = max(abs(q.x.sub(.5)), abs(q.y.sub(.5))); return mix(tap(kT, q, float(2.2 / ks), float(.0011)), float(1), smoothstep(.42, .5, e)).mul(u.kO).add(u.kO.oneMinus()); });

  /* 光束：半徑內是白光，邊緣像玻璃一樣把顏色分開 */
  const beam = Fn(([P]) => { const d = P.sub(u.Lp).toVar(), h = dot(d, u.Ld).toVar(), r = length(d.sub(u.Ld.mul(h))).div(max(h, .01).mul(u.Lt)).toVar(), s = .035, e = k => smoothstep(k + s, k - s, r), hot = r.mul(r).mul(-.22).add(1.12); return vec4(vec3(e(1.05), e(1.0), e(.95)).mul(hot).mul(vec3(1, .93, .80)).mul(step(.5, h)).mul(u.Li), r); });
  const rim = r => { const x = r.sub(1.0).div(.20), w = smoothstep(0, .15, x).mul(smoothstep(1, .55, x)); return clamp(vec3(abs(x.mul(3).sub(.2)).oneMinus().max(abs(x.mul(3).sub(3.2)).oneMinus().mul(.5)), abs(x.mul(3).sub(1.1)).oneMinus(), abs(x.mul(3).sub(2.1)).oneMinus()), 0, 1).mul(w); };
  /* 深紅的單色：亮度換成紅，越亮越接近亮紅 */
  const red = l => vec3(1, l.mul(.055).add(.014), l.mul(.05).add(.020)).mul(l).add(vec3(.0030, .0003, .0005));
  const lum = c => dot(c, vec3(.32, .48, .20));
  const glow = Fn(([d]) => { const k = max(dot(d, vec3(0, -.03, -1)), 0).toVar(); return pow(k, 28).mul(.55).add(pow(k, 4).mul(.13)).mul(u.open).add(.012).add(max(d.y, 0).mul(.012)); });
  const mask = Fn(([P]) => { const b = beam(P).toVar(), m = max(b.y, 0).toVar(); let w = float(0); for (let i = 0; i < 6; i++) { const q = wk.element(int(i)); w = max(w, smoothstep(3.0, .7, length(P.sub(q.xyz))).mul(q.w)); } return max(m, w.mul(.62)).min(1); });
  const fogA = d => exp(pow(d.div(560), 1.3).negate());
  const fog = c => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), c0 = clamp(c, 0, 30).toVar(), m = mask(positionWorld).toVar(), l = lum(c0).mul(1.25), o = mix(red(l), c0, m).toVar(); return mix(red(glow(v.div(d)).mul(1.1)), o, fogA(d)).mul(u.dim); })();
  /* 反射環境：前方是光圈的亮盤，兩側是一摺一摺的蛇腹 */
  const env = Fn(([R, r]) => { const d = normalize(R).toVar(), to = normalize(IR.sub(positionWorld)), k = dot(d, to).toVar(), w = r.mul(r).mul(.5).add(.004), sp = w.div(k.oneMinus().add(w)).mul(float(.02).div(w.add(.016))).mul(5).mul(u.open), pl = sin(d.z.div(max(length(d.xy), .12)).mul(9)).mul(.5).add(.5).mul(smoothstep(.8, .1, r)).mul(.10).add(.035), up = smoothstep(-.1, 1, d.y).mul(.07); return vec3(1, .90, .78).mul(sp.add(pl).add(up).add(pow(max(dot(d, u.Ld.negate()), 0), float(3).div(r.add(.03))).mul(.5).mul(u.Li))); });
  const sunE = Fn(([N, P]) => { const b = beam(P).toVar(), nl = max(dot(N, normalize(u.Lp.sub(P))), 0), s = beamSh(P, N).toVar(), v = u.spot.xyz.sub(P).toVar(), dd = dot(v, v), bo = max(dot(N, normalize(v)).mul(.5).add(.5), 0).div(dd.mul(.09).add(1)).mul(u.spot.w); return b.rgb.mul(nl.mul(.86).add(.14).mul(s).mul(5.6)).add(rim(b.w).mul(u.Li).mul(nl.mul(s)).mul(2.0)).add(vec3(1, .86, .68).mul(bo).mul(.62)).add(vec3(1, .9, .8).mul(b.y).mul(.10)); });
  const W = { lamp: vec3(1, .85, .66), up: () => vec3(0, 1, 0), env, fog, sun: (N, P) => sunE(N, P).add(vec3(.20).mul(N.y.mul(.4).add(.8))).add(max(dot(N, kd), 0).mul(keySh(P, N)).mul(.55).mul(u.open)) };
  const spec = (N, V, Ld, r) => { const H = normalize(Ld.add(V)), a = r.mul(r).max(.004), a2 = a.mul(a), nh = max(dot(N, H), 0), d = nh.mul(nh).mul(a2.sub(1)).add(1), nl = max(dot(N, Ld), 0); return a2.div(d.mul(d).mul(3.1416)).mul(nl).mul(.25).div(max(dot(H, V), .25)); };
  /* 共用的打光：烘焙的反彈光、紅色主光、光束、霧 */
  function surf({ alb, rough, metal, N, V, P, E, occ, emi = vec3(0) }) {
    const b = beam(P).toVar(), Lb = normalize(u.Lp.sub(P)).toVar(), nl = max(dot(N, Lb), 0).toVar(), s = beamSh(P, N).toVar(), ks_ = keySh(P, N).toVar(), kn = max(dot(N, kd), 0).mul(ks_).mul(u.open).toVar(), v = u.spot.xyz.sub(P).toVar(), bo = max(dot(N, normalize(v)).mul(.5).add(.5), 0).div(dot(v, v).mul(.09).add(1)).mul(u.spot.w).toVar(), bl = b.rgb.add(rim(b.w).mul(u.Li).mul(.7)).mul(s).toVar();
    const wl = float(0).toVar(); for (let i = 0; i < 6; i++) { const q = wk.element(int(i)); wl.addAssign(smoothstep(4.2, .5, length(P.sub(q.xyz))).mul(q.w)); }
    const Ed = E.mul(N.y.mul(.10).add(.32).add(wl.min(1).mul(.25))).add(max(dot(N, vec3(-.25, .35, .90)), 0).mul(.46).mul(occ)).add(kn.mul(1.6).mul(occ.mul(.5).add(.5))).add(bl.mul(nl.mul(.86).add(.14)).mul(6.4)).add(vec3(1, .86, .68).mul(bo).mul(.62).mul(occ)).add(b.rgb.mul(.10).mul(occ)).toVar();
    const c = X.shade({ alb, rough, metal, N, V, E: Ed, A: float(0), lamp: W.lamp, occ: occ.mul(.85).add(.15).mul(ks_.mul(.35).add(.65)), W }).toVar(), F = mix(vec3(.04), alb, metal); c.addAssign(F.mul(spec(N, V, Lb, rough.max(.08))).mul(bl).mul(6)); c.addAssign(F.mul(spec(N, V, kd, rough.max(.12))).mul(kn).mul(.8)); return c.add(emi);
  }
  /* 道具材質。iA：[亂數, 發光倍率, 顯現 0–1, 狀態] */
  function mat(q, { side = THREE.FrontSide, fx = null, pos = null } = {}) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }), iA = attribute('iA', 'vec4'), va = iA.toVarying('va'), met = attribute('position', 'vec4').w.toVarying('vm'); if (pos) m.positionNode = pos(iA);
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(normalWorld).toVar(); if (side === THREE.DoubleSide) N.assign(select(dot(N, V).lessThan(0), N.negate(), N));
      const c4 = attribute('color', 'vec4'), l4 = attribute('light', 'vec4'), alb = c4.rgb.mul(c4.rgb).toVar(), E = l4.rgb.mul(l4.rgb).mul(q.e).toVar(), occ = clamp(lum(E).div(.72), .04, 1).toVar(), dist = length(cameraPosition.sub(P)).toVar();
      const w = abs(N).toVar(), pu = select(w.y.greaterThan(w.x.max(w.z)), P.xz, select(w.x.greaterThan(w.z), P.zy, P.xy)).add(va.x.mul(13)).toVar(), a = nz(pu.mul(.33)).toVar(), b = nz(pu.mul(2.3)).toVar(), near = smoothstep(26, 3, dist).toVar(), dirt = clamp(a.x.mul(.45).add(b.y.mul(.30)).add(occ.oneMinus().mul(.7)), 0, 1).toVar();
      const rough = clamp(c4.a.add(b.x.mul(.10).mul(near)).add(dirt.mul(.16)), .05, 1).toVar(), g = l4.a.mul(va.y).toVar(); alb.mulAssign(float(1).sub(dirt.mul(.42)).add(b.z.mul(.06).mul(near))); N.assign(normalize(N.add(vec3(b.x, b.y, b.z).mul(near).mul(met.oneMinus().mul(.05).add(.018)))));
      const o = { alb, rough, metal: met, N, V, P, E: E.toVar(), occ, emi: c4.rgb.mul(c4.rgb).mul(g).mul(1.9).toVar(), va }; if (fx) fx(o); return surf(o);
    })()); return m;
  }
  /* 蛇腹岩壁：斷面是多邊形，摺線往光圈推進；三種剪接換三種斷面 */
  const wall = (z, a) => { const t = clamp(float(150).sub(z).div(760), 0, 1), R = mix(float(128), 66, t), poly = k => { const w = float(6.28318).div(k), x = a.add(w.mul(.5)).div(w); return cos(w.mul(.5)).div(cos(x.fract().sub(.5).mul(w))); }, r = mix(poly(u.pa), poly(u.pb), u.pk).mul(1.12), f = z.div(mix(float(21), 12, t)).add(u.run), tri = abs(fract(f).sub(.5)).mul(2), am = R.mul(.15).mul(u.bel); return vec4(cos(a).mul(R).mul(r).add(cos(a).mul(tri).mul(am)), sin(a).mul(R.mul(r).mul(.80).add(tri.mul(am))).add(z.sub(40).mul(.085).min(4)), tri, t); };
  function bellows() {
    const nz_ = 260, na = 112, P = new Float32Array((nz_ + 1) * (na + 1) * 3), I = []; for (let i = 0, k = 0; i <= nz_; i++) for (let j = 0; j <= na; j++) P.set([0, j / na * Math.PI * 2, 200 - i / nz_ * 830], k++ * 3); for (let i = 0; i < nz_; i++) for (let j = 0; j < na; j++) { const a = i * (na + 1) + j; I.push(a, a + na + 1, a + 1, a + 1, a + na + 1, a + na + 2); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex(I); const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), q = attribute('position', 'vec3'), w = wall(q.z, q.y), vt = w.z.toVarying('vt'), va = q.toVarying('vq'); m.positionNode = vec3(w.x, w.y, q.z);
    m.colorNode = fog(Fn(() => { const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), n = normalize(cross(dFdx(P), dFdy(P))).toVar(), N = select(dot(n, V).lessThan(0), n.negate(), n).toVar(), p = vec2(va.y.mul(18), va.z.mul(.16)).toVar(), a = nz(p).toVar(), b = nz(p.mul(7.3)).toVar(), near = smoothstep(220, 20, length(cameraPosition.sub(P))), t = vt, ed = smoothstep(.86, .99, t).add(smoothstep(.10, .0, t)), hem = smoothstep(.02, .0, abs(t.sub(.80))).mul(.5), st = step(.5, fract(va.y.mul(210))).mul(smoothstep(.012, .004, abs(t.sub(.76)))).mul(near), crack = smoothstep(.10, .0, abs(b.x.add(a.y.mul(.6)))).mul(near), wear = clamp(ed.mul(.6).add(a.x.mul(.5)).add(b.y.mul(.35)), 0, 1);
      const alb = mix(vec3(.050, .040, .038), vec3(.30, .22, .17), wear.mul(.55)).mul(crack.mul(-.35).add(1)).add(st.mul(.25)).add(hem.mul(-.02)), occ = pow(t, 1.3).mul(.92).add(.08); N.assign(normalize(N.add(vec3(b.x, b.y, b.z).mul(.10).mul(near)))); return surf({ alb, rough: float(.80).sub(wear.mul(.22)), metal: float(0), N, V, P, E: vec3(occ.mul(1.1)), occ }); })()); const o = new THREE.Mesh(g, m); o.frustumCulled = false; return o;
  }
  /* 每片鏡片裡各有一段不同的畫面，上下顛倒 */
  const pat = (k, p, t) => { const x = p.x, y = p.y.negate(), S = (a, b, v) => smoothstep(a, b, v), ln = (v, w) => S(w, 0, abs(v)); return [
    () => { const f = floor(y.mul(4)), xx = x.add(sin(t.mul(.6).add(f.mul(2))).mul(.22)), c = fract(xx.mul(5)), e = fract(y.mul(4)); return step(.22, c).mul(step(c, .78)).mul(step(.25, e)).mul(step(e, .8)).mul(.9).add(.08); },
    () => { const m = S(.34, .32, length(p.sub(vec2(sin(t.mul(.2)).mul(.4), .2)))), w = step(y.add(.25), sin(x.mul(9).add(t)).mul(.07)), w2 = step(y.add(.5), sin(x.mul(7).sub(t.mul(1.4))).mul(.09)); return m.mul(.9).max(w.mul(.35)).max(w2.mul(.65)).add(.06); },
    () => { const f = x.mul(2.2).add(t.mul(.35)), c = fract(f).sub(.5), h = fract(sin(floor(f).mul(12.99)).mul(4378.5)).mul(.4).add(.35), b = step(abs(c), h.mul(.55)).mul(step(y, h.sub(.15).add(abs(sin(t.mul(3).add(floor(f)))).mul(.06)))).mul(step(-.5, y)); return b.mul(.8).add(.07); },
    () => { const z = float(.35).div(y.sub(.1).negate().max(.03)), g = fract(vec2(x.mul(z).mul(2), z.mul(1.4).sub(t.mul(.6)))).sub(.5), d = abs(length(g).sub(.32)), dr = step(abs(x), .10).mul(step(abs(y.sub(.05)), .16)); return S(.12, .06, d).mul(step(y, .05)).mul(.7).max(dr).add(.06); },
    () => { const r = fract(sin(floor(y.mul(26)).mul(91.7)).mul(4758.5)), q = fract(x.mul(.6).add(t.mul(r.mul(.5).add(.15))).add(r)); return S(0, .8, q).mul(S(1, .97, q)).mul(step(.45, r)).add(.05); },
    () => { const l = max(abs(x), abs(y)).mul(1.6), s = fract(pow(l, .5).mul(3).sub(t.mul(.12))); return S(.16, .05, abs(s.sub(.5))).mul(.7).add(step(.6, fract(x.mul(9))).mul(step(.5, fract(y.mul(7)))).mul(.25)).add(.05); },
    () => { const r = length(p), a = atan(p.y, p.x).add(r.mul(-5)).add(t.mul(.4)); return exp(r.mul(-3)).add(pow(sin(a.mul(2)).mul(.5).add(.5), 3).mul(S(1, .1, r)).mul(.7)).add(.04); }][k](); };
  function lens(k) { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }), qk = uniform(0); // qk：現在光束是不是從這片鏡片出來
    m.colorNode = Fn(() => { const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N = normalize(normalWorld).toVar(), lp = positionLocal, r = length(lp.xy).toVar(), f = pow(float(1).sub(max(dot(N, V), 0)), 4).mul(.9).add(.05).toVar(), of = lp.xy.mul(r.mul(r).mul(.35).add(.72)).toVar(), ca = r.mul(r).mul(.05), pt = o => pat(k, of.mul(o), u.ts), c = vec3(pt(float(1).add(ca)), pt(float(1)), pt(float(1).sub(ca))).toVar();
      const R = reflect(V.negate(), N), e = env(R, float(.05)), coat = mix(vec3(.55, .25, .75), vec3(.95, .62, .25), abs(dot(N, V))), core = smoothstep(.62, .05, r).mul(qk), ed = smoothstep(.80, .985, r); const sp = clamp(vec3(abs(r.sub(.90).mul(18)).oneMinus(), abs(r.sub(.93).mul(18)).oneMinus(), abs(r.sub(.96).mul(18)).oneMinus()), 0, 1).mul(qk.mul(.9).add(.05));
      const base = red(lum(c).mul(ed.mul(-.6).add(1)).mul(.55).add(lum(e).mul(f).mul(3))).add(e.mul(coat).mul(f).mul(.35)).add(vec3(1, .95, .84).mul(core).mul(2.6)).add(sp); const v = P.sub(cameraPosition), d = length(v); return mix(red(glow(v.div(d)).mul(1.1)), base, fogA(d)).mul(u.dim); })(); m.qk = qk; return m; }
  /* 光圈外面的亮盤 */
  const sun = () => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }); m.colorNode = Fn(() => { const r = length(positionLocal.xy), h = nz(positionLocal.xy.mul(.9).add(u.ts.mul(.01))).x; return vec3(1, .90, .74).mul(h.mul(.12).add(1)).mul(mix(float(3.2), 1.3, smoothstep(0, 1, r))).mul(u.dim); })(); return m; };
  const sky = Fn(([d]) => red(glow(d).mul(1.1)).mul(u.dim));

  /* 畫影子圖。鏡頭以外的東西也要投影，所以用自己的一份實例 */
  let n = 0; const old = new THREE.Vector3(1e9), F = new THREE.Vector3(), X_ = new THREE.Vector3(), Y_ = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  function shadows(target, half, force) {
    const o = renderer.getRenderTarget(), fl = u.Lp.value.distanceTo(u.spot.value); bC.position.copy(u.Lp.value); bC.up.set(0, 1, .01); F.copy(u.Lp.value).add(u.Ld.value); bC.lookAt(F); bC.fov = 2 * Math.atan(u.Lt.value * 1.08) * 180 / Math.PI; bC.near = Math.max(.3, fl * .04); bC.far = fl * 1.9 + 14; bC.updateProjectionMatrix(); bC.updateMatrixWorld(); u.bM.value.copy(toUV).multiply(bC.projectionMatrix).multiply(bC.matrixWorldInverse); renderer.setRenderTarget(bR); renderer.render(SH, bC);
    if (force || n++ % (Q ? 2 : 4) === 0) { F.copy(target); X_.crossVectors(up, KD).normalize(); Y_.crossVectors(KD, X_); const g = half * 2 / ks, a = Math.round(F.dot(X_) / g) * g, b = Math.round(F.dot(Y_) / g) * g, c = F.dot(KD); F.set(0, 0, 0).addScaledVector(X_, a).addScaledVector(Y_, b).addScaledVector(KD, c); kC.position.copy(F).addScaledVector(KD, 130); kC.up.copy(up); kC.lookAt(F); kC.left = kC.bottom = -half; kC.right = kC.top = half; kC.updateProjectionMatrix(); kC.updateMatrixWorld(); u.kM.value.copy(toUV).multiply(kC.projectionMatrix).multiply(kC.matrixWorldInverse); renderer.setRenderTarget(kR); renderer.render(SH, kC); }
    renderer.setRenderTarget(o); u.jit.value = (u.jit.value + 1) % 64;
  }
  return { W, u, WK, SH, dm, mat, surf, bellows, lens, sun, sky, env, fog, red, glow, lum, beam, beamSh, rim, nz, mask, pat, shadows, fogA, rnd2, dispose() { bR.dispose(); kR.dispose(); } };
}

/* 底片：光暈往紅色溢出、粗顆粒固定大小、暗角、刮痕、漏光、片門抖動；光圈葉片從畫面四周闔上 */
export const FX = { ap: uniform(1), rot: uniform(0), fr: uniform(0), leak: uniform(0), still: uniform(0), burst: uniform(0) };
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, f = FX.fr, h1 = k => fract(sin(f.mul(12.9898).add(k)).mul(43758.5453)), weave = vec2(h1(1.3).sub(.5), h1(7.1).sub(.5)).mul(.0011).mul(FX.still.oneMinus()), u = screenUV.add(weave).toVar(), c0 = u.sub(.5).toVar(), q = c0.mul(vec2(U.asp, 1)).toVar(), r2 = dot(q, q).toVar(), k = U.kick, acc = vec3(0).toVar();
  Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(k).mul(.18).mul(r2.add(.10)); acc.addAssign(clamp(tex.sample(u.sub(c0.mul(s))).rgb, 0, 40)); });
  const c = acc.div(8).toVar(), ca = c0.mul(r2.mul(.006)); c.assign(vec3(mix(c.r, tex.sample(u.sub(ca)).r, k.oneMinus().max(0)), c.g, mix(c.b, tex.sample(u.add(ca)).b, k.oneMinus().max(0))));
  c.addAssign(bloom.rgb.mul(vec3(1.05, .42, .28))); c.addAssign(vec3(1, .20, .05).mul(FX.leak).mul(exp(abs(u.x.sub(h1(3).mul(.02)).sub(FX.leak.mul(.10))).mul(-6))).mul(smoothstep(-.2, .7, u.y.add(sin(u.y.mul(4)).mul(.2)))).mul(.55)); c.addAssign(vec3(1, .80, .58).mul(FX.burst).mul(exp(r2.sqrt().mul(-2.6)).mul(sin(atan(q.y, q.x).mul(9).add(FX.rot.mul(3))).mul(.18).add(1)))); c.mulAssign(U.exp);
  c.assign(mix(c, vec3(U.flashCol).mul(1.6), U.flash)); const m = max(c.x, max(c.y, c.z)).toVar(), t = m.mul(m.mul(2.51).add(.03)).div(m.mul(m.mul(2.43).add(.59)).add(.14)).toVar(), h = c.mul(t.div(max(m, 1e-4))).toVar(); h.assign(mix(h, vec3(t), smoothstep(.86, 1.3, m.mul(.36)).mul(.75))); h.assign(clamp(h, 0, 1));
  h.mulAssign(float(1).sub(smoothstep(.10, .95, r2.mul(U.vig)).mul(.85))); // 暗角
  const e = pow(h, vec3(1 / 2.2)).toVar(), cell = u.mul(vec2(U.asp, 1)).mul(560), g = Fn(([p]) => { const i = floor(p), w = fract(p).toVar(), hh = o => hash(i.x.add(o[0]).add(i.y.add(o[1]).mul(1871)).add(f.mul(311)).add(90000).toUint()); w.assign(w.mul(w).mul(w.mul(-2).add(3))); return mix(mix(hh([0, 0]), hh([1, 0]), w.x), mix(hh([0, 1]), hh([1, 1]), w.x), w.y).sub(.5); }), L = dot(e, vec3(.3, .55, .15)).toVar(), gr = g(cell).mul(.75).add(g(cell.mul(.47)).mul(.55)).toVar(); // 兩種大小的銀鹽顆粒
  e.assign(e.mul(gr.mul(mix(float(.40), .15, smoothstep(.15, .95, L))).add(1)).add(vec3(gr.mul(.020), gr.mul(.003), gr.mul(.004)).mul(smoothstep(.5, 0, L))));
  const sx = h1(21).mul(1.6).sub(.3), sc = smoothstep(.0011, .0002, abs(u.x.sub(sx).add(sin(u.y.mul(7).add(f)).mul(.0012)))).mul(step(.62, h1(33))).mul(smoothstep(.1, .6, sin(u.y.mul(3).add(h1(5).mul(9))).add(.5))), sp = step(.99985, hash(floor(cell.mul(.36)).dot(vec2(1, 431)).add(f.mul(97)).add(7000).toUint())); e.addAssign(vec3(.34, .22, .16).mul(sc.add(sp.mul(.7))).mul(FX.still.oneMinus()));
  /* 九片葉片 */
  const d = float(-9).toVar(), d2 = float(-9).toVar(); for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28318, v = dot(q, vec2(cos(FX.rot.add(a)), sin(FX.rot.add(a)))); d2.assign(max(d2, min(d, v))); d.assign(max(d, v)); } const R = FX.ap.mul(1.18), out = smoothstep(-.0015, .0015, d.sub(R)), sm_ = smoothstep(.006, .0, d.sub(d2)).mul(.5).add(smoothstep(.02, .0, d.sub(R)).mul(.5)), bl = vec3(.030, .012, .012).add(vec3(.10, .035, .03).mul(sm_)).mul(gr.mul(.8).add(1)); e.assign(mix(e, bl, out));
  return vec4(e, 1);
})();
