// 液態鉻的光與材質：解析式反射環境（喇叭山壁、唱盤、雷射）、低音漣漪、失重成球
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, floor, fract, dot, normalize, length, select, step, sign, atan, reflect, positionGeometry, normalLocal, positionLocal, positionWorld, normalWorld, cameraPosition, screenUV, screenCoordinate, hash, Loop, int } from 'three/tsl';

export const hex = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; }; // 線性色
export async function geometry(o) { // geo-*.json：gzip 後逐欄差分的量化網格
  const z = Uint8Array.from(atob(o.z), c => c.charCodeAt(0)), b = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), G = {};
  for (const [k, q] of Object.entries(o.h)) {
    await new Promise(r => setTimeout(r)); // 讓讀取介面有空檔重畫
    let p = q.o; const n = q.n, P = new Uint16Array(n * 4), N = new Int8Array(n * 4), C = new Uint8Array(n * 4).fill(255), L = new Uint8Array(n * 4).fill(255);
    for (let c = 0; c < 4; c++, p += n * 2) for (let i = 0, a = 0; i < n; i++) { const d = b[p + i] | b[p + n + i] << 8; a = a + (d & 1 ? -(d + 1 >> 1) : d >> 1) & 65535; P[i * 4 + c] = a; }
    for (const T of [N, C, L]) for (let c = 0; c < 4; c++, p += n) for (let i = 0, a = 0; i < n; i++) { a = a + b[p + i] & 255; T[i * 4 + c] = a; }
    for (let i = 3; i < n * 4; i += 4) L[i] = L[i] > 3 ? 128 + (L[i] >> 1) : P[i] / 65535 * 126; // 前半段是振膜震動量，後半段是發光
    const I = n < 65536 ? new Uint16Array(q.i) : new Uint32Array(q.i); for (let i = 0, a = 0, m = q.i; i < m; i++) { const d = b[p + i] | b[p + m + i] << 8 | b[p + 2 * m + i] << 16; a += d & 1 ? -(d + 1 >> 1) : d >> 1; I[i] = a; }
    const mx = [0, 0, 0]; for (let i = 0; i < n * 4; i++) if ((i & 3) < 3 && P[i] > mx[i & 3]) mx[i & 3] = P[i]; const cen = mx.map(x => x / 131070), rad = Math.hypot(...cen);
    const at = A => new THREE.BufferAttribute(A, 4, true); G[k] = { A: { position: at(P), normal: at(N), color: at(C), light: at(L) }, idx: I, lo: q.lo, s: q.s, e: q.e, c: cen, r: rad, m: new THREE.Matrix4().makeScale(q.s, q.s, q.s).setPosition(...q.lo) };
  } return G;
}
export const geo = (q, from = 0, count = q.idx.length) => { const g = new THREE.BufferGeometry(); for (const k in q.A) g.setAttribute(k, q.A[k]); g.setIndex(new THREE.BufferAttribute(q.idx.subarray(from, from + count), 1)); return g; };

export const GREEN = [.468, 1.0, .0103]; // #B6FF1A
export function light({ U, X, floorT }) {
  const u = { ts: uniform(0), tb: uniform(0), beat: uniform(0), ball: uniform(0), fall: uniform(0), rot: uniform(new THREE.Vector4()), rot5: uniform(0), pool: uniform(30), poolOn: uniform(0), bolt: uniform(0), hush: uniform(0), las: uniform(1), swap: uniform(0) }, G = vec3(...GREEN), nz = X.nz3;
  const SIL = vec3(.86, .97, .90); // 雷射打在霧上的銀白
  /* 四片繞著軸心掃動的雷射，反射與霧共用同一組角度 */
  const sheets = [0, 1, 2, 3].map(i => { const a = u.ts.mul([.21, -.16, .13, -.27][i]).add(i * 1.7), e = sin(u.ts.mul([.31, .23, .4, .19][i]).add(i * 2.1)).mul(.35).add([.35, .75, 1.05, .55][i]); return vec3(cos(a).mul(sin(e)), cos(e), sin(a).mul(sin(e))); });
  /* 反射環境：從 P 沿 R 看出去會碰到什麼。粗糙度越高越糊 */
  const envAt = Fn(([P, R_, r]) => {
    const R = normalize(R_).toVar(), y = R.y.toVar(), bl = r.mul(1.4).toVar(), c = vec3(.006, .009, .007).toVar();
    c.addAssign(SIL.mul(exp(abs(y.sub(.05)).mul(mix(float(9), 3.2, bl.min(1))).negate())).mul(.34)); // 地平線上被雷射照亮的霧
    c.addAssign(SIL.mul(smoothstep(.25, .95, y)).mul(sin(R.x.mul(9).add(R.z.mul(4)).add(u.ts.mul(.7))).mul(.5).add(.5).pow(3).mul(.55).add(.10))); // 上方掃過的光束架
    const wx = select(R.x.lessThan(0), float(-345), float(345)), t = wx.sub(P.x).div(select(abs(R.x).lessThan(.02), float(.02).mul(sign(wx)), R.x)).max(0).toVar(), h = P.add(R.mul(t)).toVar(), q = h.zy.div(230).toVar(), id = floor(q), f = fract(q).sub(.5).toVar(), d = length(f.sub(vec2(sin(id.y.mul(3.1)).mul(.08), 0))).toVar();
    const wall = smoothstep(.0, .06, h.y.div(1200)).mul(smoothstep(1.05, .8, h.y.div(1200))).mul(smoothstep(.06, .3, abs(R.x))).toVar(), ring = smoothstep(.5, .46, d).mul(sin(d.mul(74).sub(u.beat.mul(2.5))).mul(.5).add(.5).pow(2).mul(smoothstep(.75, .1, bl)).mul(.75).add(.12)), rim = smoothstep(.05, .0, abs(d.sub(.47))); c.addAssign(SIL.mul(ring.mul(.42)).add(G.mul(rim).mul(.34)).mul(wall)); // 兩側的喇叭
    for (const n of sheets) { const k = dot(R, n), w = bl.mul(.09).add(.010); c.addAssign(G.mul(w.mul(w).div(k.mul(k).add(w.mul(w)))).mul(float(.022).div(w.add(.012))).mul(.85).mul(u.las).mul(smoothstep(-.35, .15, y))); }
    const tf = P.y.max(.05).div(y.negate().max(.03)), g = P.xz.add(R.xz.mul(tf)).toVar(), gr = length(g).toVar(), fl = vec3(.030, .036, .033).add(SIL.mul(sin(gr.mul(1.1)).mul(.5).add(.5).pow(6)).mul(.10)).add(G.mul(smoothstep(.9, .1, abs(gr.sub(24.8)).min(abs(gr.sub(40.5))).min(abs(gr.sub(56.8))).min(abs(gr.sub(72.8))).min(abs(gr.sub(89.8)))).mul(.30))); // 唱盤與圈縫的綠光
    c.assign(mix(c, fl, smoothstep(.02, -.10, y).mul(.92))); c.addAssign(SIL.mul(u.bolt).mul(smoothstep(-.1, .9, y)).mul(.5)); return c.mul(u.hush.oneMinus());
  });
  const env = Fn(([d, r]) => envAt(positionWorld, d, r));
  const sky = Fn(([d]) => { const y = max(d.y, 0), n = nz(vec2(atan(d.x, d.z).mul(1.9), d.y.mul(3)).add(u.ts.mul(.004))).x, c = vec3(.0025, .0036, .0030).add(vec3(.016, .021, .018).mul(exp(y.mul(-5.5)))).mul(n.mul(.35).add(1)); return c.add(SIL.mul(u.bolt).mul(exp(y.mul(-1.6))).mul(.10)).mul(u.hush.oneMinus()); });
  const fog = c => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), hz = sky(normalize(vec3(v.x, abs(v.y).mul(.4), v.z))); return mix(hz, clamp(c, 0, 40), exp(pow(d.mul(.00092), 1.35).negate())); })();
  const KEY = normalize(vec3(-.42, .72, .55)), W = { lamp: vec3(1.3, 1.5, 1.32), up: () => vec3(0, 1, 0), env, fog, sun: (N, P) => vec3(.92, 1.0, .93).mul(max(dot(N, KEY), 0).mul(2.3)).add(G.mul(max(dot(N, vec3(.7, -.1, -.6)), 0)).mul(.55)).add(SIL.mul(u.bolt).mul(.4)) };

  /* 金屬道具。iC：[三軸長度, 收成球的程度]；iA：[亂數, 發光倍率, 畫風, 顯現] */
  function mat(q, { side = THREE.FrontSide, amp = .05, liquid = 1, giant = 0, bars = 0, maxR = 3.2, col = null } = {}) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side }), iC = attribute('iC', 'vec4'), iA = attribute('iA', 'vec4'), la = attribute('light', 'vec4').a, pw = la.mul(2.02).mul(step(la, .497));
    const k = giant ? float(0) : iC.w, vk = k.toVarying('vk'), va = iA.toVarying('va'), cg = vec3(...q.c);
    m.positionNode = Fn(() => { // 在模型自己的座標裡變形，之後才套實例矩陣；iC.xyz 是三軸的實際長度
      const p = positionLocal.toVar(), n = normalize(normalLocal).toVar(); p.addAssign(n.mul(pw.mul(amp * q.r).mul(u.beat.add(sin(u.tb.mul(3.1416).add(iA.x.mul(6))).mul(.12)).add(u.ball.mul(giant ? 1.6 : .2))))); // 振膜往前推
      if (!giant) { const d = normalize(p.sub(cg).mul(iC.xyz).add(vec3(.0001))).toVar(), r = min(max(iC.x, max(iC.y, iC.z)).mul(q.r * .46), maxR), w = sin(d.x.mul(4).add(u.ts.mul(2.3)).add(iA.x.mul(9))).mul(sin(d.y.mul(5).sub(u.ts.mul(1.9)))).mul(.07).add(1); p.assign(mix(p, cg.add(d.mul(r).mul(w).div(iC.xyz)), k)); normalLocal.assign(mix(n, d.mul(iC.xyz).div(iC.x), smoothstep(.55, .95, k))); }
      return p; })();
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), dist = length(cameraPosition.sub(P)).toVar(), N0 = normalize(normalWorld).toVar(); if (side === THREE.DoubleSide) N0.assign(select(dot(N0, V).lessThan(0), N0.negate(), N0));
      const c4 = attribute('color', 'vec4'), l4 = attribute('light', 'vec4'), base = c4.rgb.mul(c4.rgb).toVar(), rough0 = c4.a.toVar(), glow = max(l4.a.mul(2).sub(1), 0).toVar(), bk = l4.rgb.mul(l4.rgb).mul(q.e).toVar(), lum = dot(base, vec3(.33)).toVar();
      const isM = step(.012, lum).mul(step(lum, .72)).max(smoothstep(.4, .8, vk)).toVar(), alb = mix(base, select(lum.greaterThan(.3), vec3(.74, .78, .76), vec3(.145, .165, .160)), isM).toVar(); if (col) col(alb, P, isM);
      alb.assign(mix(alb, vec3(.78, .82, .80), smoothstep(.4, .9, vk)));
      // 液態：低頻的流動波紋，加上每一拍從軸心推出來的圈
      const S = giant ? .006 : .17, w1 = nz(P.xz.add(P.y.mul(.8)).mul(S).add(vec2(u.ts.mul(.05), u.ts.mul(-.03)))).toVar(), w2 = nz(P.zy.mul(S * 3.1).add(vec2(u.ts.mul(-.07), u.ts.mul(.04)))).toVar(), rr = length(P.xz), rp = sin(rr.mul(giant ? .09 : 1.35).sub(u.tb.mul(6.283))).mul(u.beat).toVar(), near = smoothstep(giant ? 2500 : 90, giant ? 200 : 4, dist);
      const N = normalize(N0.add(vec3(w1.x.add(w2.y.mul(.5)), w1.y.mul(.8).add(rp.mul(.6)), w2.x.add(w1.y.mul(.4))).mul(.115 * liquid).mul(isM.mul(.85).add(.15)).mul(near.mul(.8).add(.2)))).toVar();
      const wear = nz(P.xy.add(P.z).mul(1.7)).x.mul(nz(P.zy.mul(.43)).y).toVar(), rough = clamp(mix(rough0, float(.05), smoothstep(.3, .9, vk)).add(wear.max(0).mul(.16)).add(dist.mul(giant ? .00002 : .0006)), .03, .95).toVar(), occ = clamp(dot(bk, vec3(.33)).div(.62), .05, 1).toVar();
      const E = vec3(.10, .118, .106).mul(N.y.mul(.35).add(.75)).add(W.sun(N, P).mul(.20)).mul(occ).add(G.mul(max(bk.g.sub(bk.b), 0)).mul(.45)), c = X.shade({ alb, rough, metal: isM.mul(.97), N, V, E, A: float(0), lamp: W.lamp, occ: occ.pow(1.25).mul(.95).add(.05), W }).toVar();
      c.addAssign(alb.mul(G).mul(max(bk.g.sub(bk.b), 0)).mul(.30)); const gl = glow.mul(va.y).mul(vk.oneMinus()).toVar(); c.addAssign(mix(G, vec3(.9, 1, .92), step(.75, lum).mul(step(.5, glow))).mul(gl).mul(u.beat.mul(.7).add(.85)));
      if (bars) { const y = P.y, sg = fract(y.div(1.6)), on = step(.28, sg).mul(smoothstep(.12, .0, abs(nz(vec2(floor(y.div(1.6)).mul(.37), va.x.mul(17))).x)).mul(.7).add(.3)), lv = va.y, face = smoothstep(.12, .02, abs(attribute('position', 'vec4').x.sub(.5))).add(smoothstep(.12, .02, abs(attribute('position', 'vec4').z.sub(.5)))).min(1), lit = step(y, lv).mul(step(lv.sub(11), y)); c.addAssign(G.mul(on).mul(face).mul(lit).mul(step(abs(N0.y), .4)).mul(smoothstep(lv.sub(11), lv, y)).mul(u.beat.mul(1.4).add(1.1)).mul(vk.oneMinus())); } // 高樓側面的音量燈
      /* 錯格街區的畫風：1 網點、2 排線、3 錯版三階 */
      const sty = floor(va.z.add(.5)).toVar(), L = clamp(dot(c, vec3(.33)).mul(2.6), 0, 1).pow(.6).toVar(), sc = screenCoordinate.xy, a = sc.x.add(sc.y).mul(.7071), b = sc.x.sub(sc.y).mul(.7071), gv = c.g.sub(c.r).max(c.g.sub(c.b)).greaterThan(L.mul(.35).add(.02));
      const dt = length(fract(vec2(a, b).div(7)).sub(.5)), hz = step(dt, L.sqrt().mul(.62)), ht = abs(fract(a.div(5)).sub(.5)).mul(2), hx = step(ht, L.mul(1.25)), hh = step(abs(fract(b.div(8)).sub(.5)).mul(2), L.mul(1.8).sub(.7)), tr = step(.18, L).mul(.30).add(step(.46, L).mul(.55)), ink = smoothstep(.05, .30, abs(dot(N0, V)));
      const pal = select(gv, G.mul(1.15), vec3(.62, .68, .65)); c.assign(select(sty.lessThan(.5), c, select(sty.lessThan(1.5), pal.mul(hz).mul(ink).add(.004), select(sty.lessThan(2.5), pal.mul(hx.max(hh)).mul(ink).mul(.9).add(.004), pal.mul(tr).mul(ink).add(vec3(.01, .014, .011)))))); 
      return c.mul(va.w);
    })()); return m;
  }
  const spin = Fn(([r]) => select(r.lessThan(24.8), u.rot5, select(r.lessThan(40.5), u.rot.w, select(r.lessThan(56.8), u.rot.z, select(r.lessThan(72.8), u.rot.y, u.rot.x)))));
  /* 五圈唱盤：溝槽、票根、圈縫、駐波沙圖、縮小的圈 */
  function platter(mirror) {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false });
    m.colorNode = fog(Fn(() => {
      const P = positionWorld, p = P.xz.toVar(), r = length(p).toVar(), V = normalize(cameraPosition.sub(P)).toVar(), dist = length(cameraPosition.sub(P)).toVar(), er = p.div(r.max(.01)).toVar(), th = atan(p.x, p.y).toVar(), ro = spin(r).toVar(), a = th.sub(ro).toVar(), near = smoothstep(46, 6, dist).toVar();
      const gap = abs(r.sub(24.8)).min(abs(r.sub(40.5))).min(abs(r.sub(56.8))).min(abs(r.sub(72.8))).min(abs(r.sub(89.8))).toVar(), song = sin(r.mul(.83)).add(sin(r.mul(2.17).add(1.3)).mul(.6)), band = smoothstep(.9, 1.25, song).toVar(); // 曲間的寬溝
      const wv = nz(vec2(a.mul(r).mul(.55), r.mul(.9))).toVar(), gv = sin(r.mul(41).add(wv.x.mul(2.4))).mul(near).toVar(), g2 = sin(r.mul(5.1).add(wv.y)).mul(smoothstep(260, 30, dist)).toVar(), flow = nz(p.mul(.10).add(u.ts.mul(.03))).toVar(), rip = sin(r.mul(1.35).sub(u.tb.mul(6.283))).mul(u.beat).mul(smoothstep(140, 8, dist)).toVar();
      const tilt = gv.mul(.10).add(g2.mul(.055)).mul(band.oneMinus()).add(rip.mul(.05)).toVar(), N = normalize(vec3(er.x.mul(tilt), 1, er.y.mul(tilt)).add(vec3(flow.x, 0, flow.y).mul(.035))).toVar();
      const lm = texture(floorT, p.add(108).div(216)).rgb, ins = step(max(abs(p.x), abs(p.y)), 107), bk = mix(vec3(.62), lm.mul(lm).mul(1.6), ins).toVar(), occ = clamp(bk.r.div(.80), .04, 1).toVar(), gs = max(bk.g.sub(bk.b), 0).toVar();
      const alb = vec3(.30, .33, .32).mul(wv.y.mul(.12).add(1)).toVar(), rough = mix(float(.13), .05, band).add(dist.mul(.0007).min(.20)).toVar(), R = reflect(V.negate(), N).toVar(), sp = envAt(P, R, rough).toVar(); const t2 = vec3(er.x, 0, er.y).mul(.16); sp.assign(sp.mul(.5).add(envAt(P, reflect(V.negate(), normalize(N.add(t2))), rough.add(.1)).mul(.25)).add(envAt(P, reflect(V.negate(), normalize(N.sub(t2))), rough.add(.1)).mul(.25))); // 溝槽讓高光沿半徑拉長
      if (mirror) { const s = mirror(N); sp.assign(mix(sp, s.rgb, .72)); }
      const f = pow(float(1).sub(max(dot(N, V), 0)), 5).mul(.6), c = sp.mul(alb.add(f)).mul(occ).toVar();
      // 票根：被轉成一圈圈的紙片
      const cell = vec2(r.mul(2.6), a.mul(floor(r.mul(2.6)).add(.5).div(2.6)).mul(1.5)).toVar(), ci = floor(cell), h = hash(ci.x.mul(131.7).add(ci.y.mul(17.3)).add(9000)).toVar(), h2 = hash(ci.x.mul(37.1).add(ci.y.mul(91.7)).add(5000)), q = fract(cell).sub(.5).toVar(), an = h2.mul(6.28), qr = vec2(q.x.mul(cos(an)).sub(q.y.mul(sin(an))), q.x.mul(sin(an)).add(q.y.mul(cos(an)))), dens = smoothstep(.15, .9, sin(r.mul(.83).add(1.9))).mul(.50).add(.05), pap = step(h, dens).mul(step(abs(qr.x), .20)).mul(step(abs(qr.y), .36)).mul(step(.17, r.sub(24).div(4))).mul(smoothstep(60, 24, dist)).toVar(), tear = step(.03, abs(qr.y.sub(.12)));
      c.assign(mix(c, vec3(.44, .47, .44).mul(h2.mul(.5).add(.5)).mul(tear.mul(.6).add(.4)).mul(vec3(.30, .35, .31).add(G.mul(step(.93, h2)).mul(1.4))).mul(occ.mul(.8).add(.2)).add(gs.mul(G).mul(.4)), pap.mul(.92)));
      // 軸心的沙：低音排出的駐波圖案，中間空著一個站過人的圓
      const c5 = smoothstep(24, 22.5, r).mul(smoothstep(4.4, 5.0, r)).toVar(), ca = vec2(r.mul(sin(a)), r.mul(cos(a))).div(24).mul(3.14159).toVar(), md = floor(u.tb.div(16)).mod(3), ch = (n, k) => cos(ca.x.mul(n)).mul(cos(ca.y.mul(k))).sub(cos(ca.x.mul(k)).mul(cos(ca.y.mul(n)))), cl = select(md.lessThan(.5), ch(3, 5), select(md.lessThan(1.5), ch(2, 7), ch(4, 6))), grain = hash(floor(vec2(a.mul(r), r).mul(26)).dot(vec2(1, 997)).add(20000)), sand = smoothstep(.34, .06, abs(cl).add(grain.mul(.22))).mul(c5).mul(smoothstep(-.4, .2, nz(p.mul(.5)).x.add(.35))).toVar(); c.assign(mix(c, vec3(.46, .50, .46).mul(grain.mul(.6).add(.5)).mul(.36).mul(occ), sand.mul(.9)));
      c.addAssign(G.mul(smoothstep(.32, .10, gap)).mul(u.beat.mul(.8).add(.7)).mul(occ.mul(.5).add(.5))); c.addAssign(alb.mul(G).mul(gs).mul(2.2)); // 圈縫的光、燈條灑在地上的綠光
      const po = u.poolOn, out = smoothstep(0, .5, r.sub(u.pool)); c.mulAssign(mix(float(1), .05, out.mul(po).mul(smoothstep(60, 40, r)))); c.addAssign(G.mul(exp(abs(r.sub(u.pool)).mul(-7))).mul(po).mul(2.4)); return c;
    })()); return m;
  }
  /* 谷底的液態鉻 */
  const lake = () => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }); m.colorNode = fog(Fn(() => { const P = positionWorld, V = normalize(cameraPosition.sub(P)).toVar(), p = P.xz, r = length(p), d = length(cameraPosition.sub(P)), a = nz(p.mul(.011).add(u.ts.mul(.02))), b = nz(p.yx.mul(.043).sub(u.ts.mul(.03))), rp = sin(r.mul(.16).sub(u.tb.mul(3.1416))).mul(u.beat.mul(.10).add(.05)).mul(exp(d.mul(-.0016))), N = normalize(vec3(a.x.mul(.16).add(b.x.mul(.07)).add(p.x.div(r).mul(rp)), 1, a.y.mul(.16).add(b.y.mul(.07)).add(p.y.div(r).mul(rp)))), f = pow(float(1).sub(max(dot(N, V), 0)), 5); return envAt(P, reflect(V.negate(), N), d.mul(.00015).add(.05).min(.3)).mul(vec3(.50, .54, .52).add(f.mul(.4))); })()); return m; };
  return { W, u, G, SIL, env, envAt, sky, fog, mat, platter, lake, sheets, nz, KEY };
}

/* 演唱會的色調：黑要全黑，螢光綠保持飽和，高光慢慢收 */
export const grade = X => (tex, bloom) => Fn(() => {
  const U = X.PU, u = screenUV.toVar(), c0 = u.sub(.5).toVar(), r2 = dot(c0.mul(vec2(U.asp, 1)), c0.mul(vec2(U.asp, 1))).toVar(), k = U.kick, acc = vec3(0).toVar();
  Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(k).mul(.16).mul(r2.add(.10)); acc.addAssign(clamp(tex.sample(u.sub(c0.mul(s))).rgb, 0, 40)); });
  const c = acc.div(8).toVar(), e = U.px, av = tex.sample(u.add(vec2(e.x, 0))).rgb.add(tex.sample(u.sub(vec2(e.x, 0))).rgb).add(tex.sample(u.add(vec2(0, e.y))).rgb).add(tex.sample(u.sub(vec2(0, e.y))).rgb).mul(.25); c.assign(max(c.add(clamp(c.sub(av), c.mul(-.3), c.mul(.3)).mul(.35).mul(k.mul(3).oneMinus().max(0))), 0));
  c.addAssign(bloom.rgb.mul(.85)); c.mulAssign(float(1).sub(r2.mul(.12).mul(U.vig))); c.assign(mix(c, vec3(U.flashCol).mul(1.6), U.flash)); c.mulAssign(U.exp);
  const m = max(c.x, max(c.y, c.z)).toVar(), t = m.mul(m.mul(.30).add(1)).div(m.mul(m.mul(.30).add(.62)).add(.42)).toVar(), h = c.mul(t.div(max(m, 1e-4))).toVar(); // 只壓最亮的通道，色相不跑掉
  h.assign(mix(h, vec3(t), smoothstep(.75, 1.25, t).mul(.55))); const l = dot(h, vec3(.2126, .7152, .0722)); h.assign(clamp(mix(vec3(l), h, .96), 0, 1)); h.assign(mix(h, h.mul(h).mul(h.mul(-2).add(3)), .75));
  return vec4(pow(h, vec3(1 / 2.2)).add(hash(floor(u.mul(vec2(1920, 1080))).dot(vec2(1, 1920)).toUint()).sub(.5).mul(.010)), 1);
})();
