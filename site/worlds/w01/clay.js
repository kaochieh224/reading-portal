// 黏土的光與材質：烘焙好的多次反彈光照、指紋法線、水波光紋，以及會整片落下來的海
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, floor, fract, dot, normalize, length, select, step, positionGeometry, normalGeometry, positionLocal, positionWorld, normalWorld, cameraPosition, screenUV, hash, Loop, int } from 'three/tsl';

export const hex = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; }; // 線性色
export async function geometry(o) { // geo-*.json：gzip 後逐欄差分的量化網格
  const z = Uint8Array.from(atob(o.z), c => c.charCodeAt(0)), b = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), G = {};
  for (const [k, q] of Object.entries(o.h)) {
    await new Promise(r => setTimeout(r)); // 讓讀取介面有空檔重畫
    let p = q.o; const n = q.n, P = new Uint16Array(n * 4), N = new Int8Array(n * 4), C = new Uint8Array(n * 4).fill(255), L = new Uint8Array(n * 4).fill(255);
    for (let c = 0; c < 4; c++, p += n * 2) for (let i = 0, a = 0; i < n; i++) { const d = b[p + i] | b[p + n + i] << 8; a = a + (d & 1 ? -(d + 1 >> 1) : d >> 1) & 65535; P[i * 4 + c] = a; }
    for (const [T, m] of [[N, 4], [C, 3], [L, 3]]) for (let c = 0; c < m; c++, p += n) for (let i = 0, a = 0; i < n; i++) { a = a + b[p + i] & 255; T[i * 4 + c] = a; }
    const I = n < 65536 ? new Uint16Array(q.i) : new Uint32Array(q.i); for (let i = 0, a = 0, m = q.i; i < m; i++) { const d = b[p + i] | b[p + m + i] << 8 | b[p + 2 * m + i] << 16; a += d & 1 ? -(d + 1 >> 1) : d >> 1; I[i] = a; }
    const at = A => new THREE.BufferAttribute(A, 4, true); G[k] = { A: { position: at(P), normal: at(N), color: at(C), light: at(L) }, idx: I, lo: q.lo, s: q.s, e: q.e, m: new THREE.Matrix4().makeScale(q.s, q.s, q.s).setPosition(...q.lo) };
  } return G;
}
export const geo = (q, from = 0, count = q.idx.length) => { const g = new THREE.BufferGeometry(); for (const k in q.A) g.setAttribute(k, q.A[k]); g.setIndex(new THREE.BufferAttribute(q.idx.subarray(from, from + count), 1)); return g; };

export function light({ U, X, clay, fishT, sunDir, ref }) {
  const u = { B: uniform(478), T: uniform(560), ts: uniform(0), melt: uniform(0), dune: uniform(0), calm: uniform(1), wash: uniform(0), dens: uniform(1) }, SUN = vec3(...sunDir), SC = vec3(1.0, .70, .54).mul(1.7);
  const nz = X.nz3, noise = X.TEX;
  const sky = Fn(([d, r]) => { const y = d.y.add(r.mul(.0)), k = smoothstep(r.mul(-.5).sub(.05), r.mul(.2).add(.75), y), s = max(dot(d, SUN), 0); return mix(vec3(1.0, .56, .44).mul(.80), vec3(.34, .82, .68).mul(.92), k).add(vec3(1, .52, .36).mul(pow(s, mix(float(26), 4, r))).mul(mix(1.1, .5, r))); });
  const seg = (P, a, b) => { const A = vec3(...a), D = vec3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), q = P.sub(A), t = clamp(dot(q, D).div(dot(D, D)), 0, 1); return length(q.sub(D.mul(t))); };
  const inside = Fn(([P]) => max(smoothstep(62, 55, seg(P, [-74, 196, 0], [76, 199, 0])), max(smoothstep(27, 21, seg(P, [98, 226, 0], [164, 342, 0])), smoothstep(15, 10, seg(P, [-88, 152, 34], [-127, 34, 62]))))); // 在木馬肚子、脖子或腿裡
  const caus = Fn(([p]) => { const t = u.ts.mul(.035), a = texture(noise.nz, p.div(46).add(vec2(t, t.mul(.6)))).r, b = texture(noise.nz, p.yx.div(33).sub(vec2(t.mul(.8), t))).g; return pow(clamp(float(1).sub(abs(a.sub(b)).mul(7)), 0, 1), 3); }); // 海面透下來的水波光紋
  const shoal = Fn(([p]) => texture(fishT, p.div(210).add(vec2(u.ts.mul(.012), sin(u.ts.mul(.05)).mul(.05)))).r.mul(texture(fishT, p.yx.div(-330).add(vec2(u.ts.mul(-.008), .3))).r)); // 游過地面的魚影
  const water = Fn(([c, P]) => { // 視線穿過海水的長度
    const O = cameraPosition, D = P.sub(O).toVar(), L = length(D).toVar(), dy = select(abs(D.y).lessThan(.01), float(.01), D.y).toVar(), t0 = u.B.sub(O.y).div(dy), t1 = u.T.sub(O.y).div(dy), a = clamp(min(t0, t1), 0, 1), b = clamp(max(t0, t1), 0, 1), l = L.mul(max(b.sub(a), 0)).mul(u.dens).toVar(), dp = smoothstep(0, 82, u.T.sub(min(O.y, u.T)));
    return c.mul(exp(l.mul(vec3(-.020, -.0050, -.0070)))).add(mix(vec3(.20, .62, .48), vec3(.035, .19, .16), dp.mul(.8)).mul(float(1).sub(exp(l.mul(-.0085)))));
  });
  const fog = c => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), k = exp(pow(d.mul(.00078), 1.5).negate()), hz = sky(normalize(vec3(v.x, max(v.y, 0).mul(.7), v.z)), float(.6)); return water(mix(hz, clamp(c, 0, 40), k), positionWorld); })();
  const under = P => smoothstep(2, -2, P.y.sub(u.T)).mul(smoothstep(-2, 2, P.y.sub(u.B)));
  const env = Fn(([d_, r]) => { const d = normalize(d_), i = inside(positionWorld), warm = mix(vec3(.30, .16, .11), vec3(.62, .40, .28), smoothstep(-.6, .7, d.y)); return mix(sky(d, r).mul(mix(.35, 1, smoothstep(-.35, .1, d.y))), warm, i); });
  const W = { lamp: vec3(1, .74, .50), up: () => vec3(0, 1, 0), env, fog, sun: (N, P) => { const i = inside(P).oneMinus().toVar(), c = caus(P.xz).mul(max(N.y, 0)); return SC.mul(max(dot(N, SUN), 0)).mul(i).mul(under(P).mul(.7).oneMinus()).add(vec3(.30, .72, .58).mul(c.mul(.7).add(.25)).mul(i)).add(vec3(1, .62, .38).mul(.35).mul(i.oneMinus())); } };

  /* kind：static 用烘焙光照；prop 用自身遮蔽乘上實例的探針；room 是自帶燈光的車廂與房間 */
  function mat(q, { kind = 'static', scale = 1, giant = 0, rough = .74, pos = null, col = null, emit = null, seaside = true, side = THREE.FrontSide } = {}) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }), inst = kind !== 'static', iT = inst ? attribute('iT', 'vec3') : null, iL = inst ? attribute('iL', 'vec4') : null;
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), N0 = normalize(normalWorld).toVar(), dist = length(cameraPosition.sub(P)).toVar(), pg = attribute('position', 'vec4'), ng = normalize(normalGeometry).toVar(), G = positionGeometry.mul(q.s).add(vec3(...q.lo)).mul(scale).toVar(); if (side === THREE.DoubleSide) N0.assign(select(dot(N0, V).lessThan(0), N0.negate(), N0));
      const lc = attribute('color', 'vec4').rgb, alb = lc.mul(lc).toVar(); if (inst) alb.mulAssign(mix(vec3(1), iT, step(.5, pg.w)));
      const lb = attribute('light', 'vec4').rgb, bk = lb.mul(lb).mul(q.e).toVar(), sv = attribute('normal', 'vec4').w.toVar();
      // 指紋與捏痕：三平面貼圖；換格時整張貼圖跳到新位置，就是定格動畫的「抖動」
      const w = pow(abs(ng), vec3(5)).toVar(); w.divAssign(w.x.add(w.y).add(w.z)); const jit = floor(u.ts.mul(4)).mul(.37).fract().mul(.012), tri = s => texture(clay, G.zy.mul(s).add(jit)).rgb.mul(w.x).add(texture(clay, G.xz.mul(s).add(jit)).rgb.mul(w.y)).add(texture(clay, G.xy.mul(s).sub(jit)).rgb.mul(w.z));
      const near = smoothstep(34, 5, dist).toVar(), a = tri(.62).toVar(), b = tri(.085).toVar(), dn = a.rg.sub(.5).mul(near).mul(1.25).add(b.rg.sub(.5).mul(.95)).toVar(), cv = a.b.sub(.55).mul(near).add(b.b.sub(.55).mul(.7)).toVar();
      if (giant) { const c = tri(.0095).toVar(), e = tri(.031); dn.addAssign(c.rg.sub(.5).mul(1.7).add(e.rg.sub(.5).mul(.6))); cv.addAssign(c.b.sub(.55).mul(1.3)); } // 巨大的指紋
      const T1 = normalize(select(abs(N0.y).lessThan(.9), vec3(N0.z, 0, N0.x.negate()), vec3(1, 0, 0))).toVar(), B1 = N0.cross(T1), N = normalize(N0.add(T1.mul(dn.x).add(B1.mul(dn.y)).mul(.62))).toVar();
      if (col) alb.assign(col(alb, P, N0, G)); alb.mulAssign(clamp(cv.mul(.62).add(1), .55, 1.3)); alb.mulAssign(nz(G.xz.add(G.y).mul(.05)).x.mul(.07).add(1));
      const occ = clamp(dot(bk, vec3(.33)).div(kind === 'static' ? .42 : .8), 0, 1).toVar(), out = inside(P).oneMinus().toVar(), E = vec3(0).toVar(), S = vec3(0).toVar(), nl = dot(N, SUN).toVar(), un = under(P).toVar();
      const wrap = max(nl, 0).add(vec3(.30, .10, .06).mul(smoothstep(-.35, .25, nl)).mul(smoothstep(.75, .1, nl))); // 光滲進黏土，明暗交界偏紅
      if (kind === 'static') { E.assign(bk.mul(mix(1, clamp(dot(N, N0).mul(1.6).sub(.6), .3, 1.1), .8))); S.assign(SC.mul(wrap).mul(clamp(sv, 0, 1))); }
      else if (kind === 'room') { E.assign(bk.mul(iL.w)); }
      else { E.assign(iL.rgb.mul(ref).mul(bk).mul(mix(vec3(.98, .66, .56), vec3(1.02, 1.36, 1.18), N.y.mul(.5).add(.5)))); S.assign(SC.mul(wrap).mul(iL.w).mul(occ)); }
      if (seaside) { const top = clamp(N.y.mul(.8).add(.2), 0, 1).mul(out).mul(occ).toVar(), c = caus(P.xz.add(P.y.mul(.35))).toVar(); E.addAssign(vec3(.34, .84, .66).mul(c).mul(top).mul(un.mul(.7).add(.42))); E.mulAssign(float(1).sub(shoal(P.xz).mul(top).mul(.62))); S.mulAssign(mix(float(1), c.mul(.7).add(.2), un)); }
      const r = clamp(float(rough).add(a.b.sub(.55).mul(-.5).mul(near)), .42, .95), E2 = E.add(S).toVar(), c = X.shade({ alb, rough: r, metal: float(0), N, V, E: E2, A: float(0), lamp: W.lamp, occ: occ.mul(.8).add(.1), W }).toVar();
      const nv = max(dot(N, V), 0); c.addAssign(alb.mul(E2).mul(pow(float(1).sub(nv), 3)).mul(.42)); // 表面的絨光
      if (emit) c.addAssign(emit(lc, G, P)); return c;
    })());
    if (pos) m.positionNode = pos; return m;
  }
  return { W, u, sky, mat, fog, caus, inside, under, SUN, SC, nz, water };
}

/* 攝影棚的色調：高光慢慢收、顏色留住，不壓暗角 */
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, u = screenUV.toVar(), c0 = u.sub(.5).toVar(), r2 = dot(c0.mul(vec2(U.asp, 1)), c0.mul(vec2(U.asp, 1))).toVar(), k = U.kick, acc = vec3(0).toVar();
  Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(k).mul(.16).mul(r2.add(.10)); acc.addAssign(clamp(tex.sample(u.sub(c0.mul(s))).rgb, 0, 40)); });
  const c = acc.div(8).toVar(), e = U.px, av = tex.sample(u.add(vec2(e.x, 0))).rgb.add(tex.sample(u.sub(vec2(e.x, 0))).rgb).add(tex.sample(u.add(vec2(0, e.y))).rgb).add(tex.sample(u.sub(vec2(0, e.y))).rgb).mul(.25); c.assign(max(c.add(clamp(c.sub(av), c.mul(-.3), c.mul(.3)).mul(.35).mul(k.mul(3).oneMinus().max(0))), 0));
  c.addAssign(bloom.rgb.mul(.7)); c.mulAssign(float(1).sub(r2.mul(.12).mul(U.vig))); c.assign(mix(c, vec3(U.flashCol).mul(1.6), U.flash)); c.mulAssign(U.exp);
  const m = max(c.x, max(c.y, c.z)).toVar(), t = m.mul(m.mul(.30).add(1)).div(m.mul(m.mul(.30).add(.62)).add(.42)).toVar(), h = c.mul(t.div(max(m, 1e-4))).toVar(); // 只壓最亮的通道，色相不跑掉
  h.assign(mix(h, vec3(t), smoothstep(.75, 1.25, t).mul(.55))); const l = dot(h, vec3(.2126, .7152, .0722)); h.assign(clamp(mix(vec3(l), h, .96), 0, 1)); h.assign(mix(h, h.mul(h).mul(h.mul(-2).add(3)), .22));
  return vec4(pow(h, vec3(1 / 2.2)).add(hash(floor(u.mul(vec2(1920, 1080))).dot(vec2(1, 1920)).toUint()).sub(.5).mul(.010)), 1);
})();
