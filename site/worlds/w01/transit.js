// 抵達第 1 世界的 2–10 秒：海水淹沒地平線、電車破浪、俯衝入海、海天倒轉，最後整片海抽到頭頂，水花變成黏土
import * as THREE from 'three/webgpu';
import { Fn, uniform, texture, attribute, vec2, vec3, vec4, float, mix, smoothstep, clamp, max, abs, sin, cos, pow, exp, floor, fract, dot, normalize, length, select, step, atan, positionLocal, positionGeometry, normalGeometry, positionWorld, normalWorld, cameraPosition, modelWorldMatrix, Discard } from 'three/tsl';
import { geo } from './clay.js';

export function transit({ KIT, src, dst, geo: G, clay }) {
  const { V3, smooth: S, rnd } = KIT, scene = new THREE.Scene(), rig = new THREE.Group(), T = KIT.makeTransit({ scene, src, dst, begin, frame, far: 5000 }), r = rnd(17); scene.add(rig);
  const g = { t: uniform(0), D: uniform(3000), H: uniform(0), y: uniform(-6), amp: uniform(1), wat: uniform(0), glow: uniform(0), cx: uniform(new THREE.Vector2()), y2: uniform(-900) }, KE = T.u.eD; // KE：抵消曝光銜接，讓黏土亮度前後一致
  const SUN = normalize(vec3(-.62, .46, .64)), env = d => mix(T.from(d), T.to(d), T.u.k), tex = (p, s) => texture(clay, p.mul(s)).rgb;
  const lit = (alb, N, V, occ = float(1)) => { const nl = dot(N, SUN), wrap = max(nl, 0).add(vec3(.30, .12, .08).mul(smoothstep(-.35, .25, nl)).mul(smoothstep(.75, .1, nl))), f = pow(float(1).sub(max(dot(N, V), 0)), 4); return alb.mul(mix(vec3(.62, .36, .30), vec3(.50, .92, .76), N.y.mul(.5).add(.5)).add(vec3(1, .74, .58).mul(wrap).mul(1.2))).mul(occ).mul(KE).add(env(normalize(V.negate().add(N.mul(dot(V, N).mul(2))))).mul(f.mul(.35).add(.02))); };
  const basic = (n, o = {}) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, ...o }); m.colorNode = n; return m; };

  /* 海：以鏡頭為中心的同心圓網格，近處密、遠處疏 */
  const wave = Fn(([p]) => { // p 是舞台座標
    const t = g.t, q = p.sub(g.cx), d = length(q).toVar(), a = atan(q.x, q.y), R = g.D.add(sin(a.mul(5)).mul(.05).add(sin(a.mul(13).add(1)).mul(.02)).mul(g.D.max(0))), e = d.sub(R).toVar(), wall = select(e.greaterThan(0), exp(e.mul(-.0032)), exp(e.mul(e).mul(-.0006))), curl = pow(wall, 2).mul(sin(a.mul(17).add(d.mul(.01))).mul(.10).add(sin(a.mul(41).add(2)).mul(.05)).add(1));
    return sin(p.x.mul(.035).add(t.mul(1.3)).add(sin(p.y.mul(.021).add(t)).mul(1.6))).mul(2.1).add(sin(p.y.mul(.06).sub(t.mul(1.9)).add(sin(p.x.mul(.03)).mul(2))).mul(1.3)).add(sin(p.x.mul(.17).add(p.y.mul(.13)).add(t.mul(3))).mul(.34)).mul(g.amp).add(curl.mul(g.H));
  });
  const ring = new THREE.RingGeometry(0, 1, 160, 110); { const p = ring.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), k = Math.hypot(x, y), R = 6 * k + 2500 * k ** 2.6; p.setXYZ(i, k ? x / k * R : 0, 0, k ? -y / k * R : 0); } }
  const seaMat = flip => {
    const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), p = positionLocal.xz.add(g.cx), sg = flip ? -1 : 1; m.positionNode = vec3(p.x, wave(p).mul(sg).add(flip ? g.y2 : g.y), p.y); const P = p.toVarying('vP' + (flip ? 1 : 0));
    m.colorNode = Fn(() => {
      const d = length(P.sub(g.cx)).toVar(); if (!flip) Discard(d.lessThan(g.D.sub(330).add(tex(P, .006).b.sub(.5).mul(90))));
      const e = d.mul(.004).add(.5).toVar(), dx = wave(P.add(vec2(e, 0))).sub(wave(P.sub(vec2(e, 0)))).div(e.mul(2)), dz = wave(P.add(vec2(0, e))).sub(wave(P.sub(vec2(0, e)))).div(e.mul(2)), c = tex(P, .019).toVar(), c2 = tex(P.yx, .11).toVar(), nr = smoothstep(600, 20, d), hh = wave(P).toVar();
      const nL = vec3(dx.negate().add(c.r.sub(.5).mul(.9)).add(c2.r.sub(.5).mul(.6).mul(nr).mul(g.wat.mul(-.75).add(1))), 1, dz.negate().add(c.g.sub(.5).mul(.9)).add(c2.g.sub(.5).mul(.6).mul(nr))), N = normalize(modelWorldMatrix.mul(vec4(nL, 0)).xyz).toVar(), V = normalize(cameraPosition.sub(positionWorld)).toVar(); N.y.mulAssign(sg); N.assign(select(dot(N, V).lessThan(0), N.negate(), N));
      const cr = smoothstep(1.7, 3.4, hh.div(g.amp.max(.3)).add(c.b.sub(.55).mul(4))).mul(step(30, g.H).mul(smoothstep(-1, 4, hh)).oneMinus()).max(smoothstep(.80, 1.02, hh.div(g.H.max(20)).add(tex(vec2(atan(P.x.sub(g.cx.x), P.y.sub(g.cx.y)).mul(300), hh), .012).b.sub(.55).mul(.9))).mul(step(20, g.H))), alb_ = mix(mix(vec3(.05, .36, .30), vec3(.20, .62, .50), smoothstep(-3, 3, hh)), vec3(.93, .95, .87), cr), gl = pow(clamp(float(1).sub(abs(c.r.sub(c2.g)).mul(6)), 0, 1), 3); // 浪尖是奶白的黏土
      const alb = alb_.toVar();
      const wl = step(20, g.H).mul(smoothstep(10, 50, hh)), wt = tex(vec2(atan(P.x.sub(g.cx.x), P.y.sub(g.cx.y)).mul(260), hh.mul(.35)), .021); alb.mulAssign(mix(float(1), wt.b.mul(1.5).add(.1), wl)); const col = lit(alb, N, V).mul(g.wat.mul(-.62).add(1)).add(vec3(.10, .95, .80).mul(gl).mul(g.glow).mul(KE)), hz = normalize(positionWorld.sub(cameraPosition)); return mix(mix(vec3(.0042, .0315, .0357).mul(KE), env(hz), g.wat.oneMinus()), col, exp(d.mul(-.00055).mul(g.wat.mul(11).add(1))));
    })(); return m;
  };
  const sea = [0, 1].map(k => { const o = new THREE.Mesh(ring, seaMat(k)); o.frustumCulled = false; rig.add(o); return o; });

  /* 水裡：遮住背景的深色水體，散射光隨方向變化 */
  const wm = basic(Fn(() => { const d = normalize(positionLocal).toVar(), y = abs(d.y), ray = tex(d.xz.div(y.add(.25)), .32).b, c = mix(vec3(.010, .075, .085), vec3(.10, .52, .44), pow(y, 1.6)).add(vec3(.10, .40, .34).mul(pow(clamp(ray.mul(1.7).sub(.55), 0, 1), 2)).mul(y)); return c.mul(KE).mul(.42); })(), { side: THREE.BackSide, transparent: true, depthWrite: false }); wm.opacityNode = g.wat;
  const body = new THREE.Mesh(new THREE.SphereGeometry(2450, 40, 24), wm); body.renderOrder = -9; body.frustumCulled = false; scene.add(body);

  /* 生物光：一粒粒會亮的浮游黏土 */
  const NL = 1500, lg = new THREE.IcosahedronGeometry(1, 1), lm = new THREE.InstancedMesh(lg, null, NL), LP = new Float32Array(NL * 4); for (let i = 0; i < NL; i++) { const a = r() * 6.283, q = 6 + 120 * Math.sqrt(r()); LP.set([Math.sin(a) * q, (r() - .5) * 150, Math.cos(a) * q, r()], i * 4); lm.setMatrixAt(i, new THREE.Matrix4()); } lg.setAttribute('iP', new THREE.InstancedBufferAttribute(LP, 4));
  { const p = attribute('iP', 'vec4'), s = p.w.mul(p.w).mul(.42).add(.07).mul(smoothstep(p.w.mul(.7), p.w.mul(.7).add(.3), g.glow)), c = mix(vec3(.12, 1.0, .85), mix(vec3(1.0, .55, .42), vec3(1, .85, .5), step(.85, p.w)), step(.62, p.w)); lm.material = basic(c.mul(sin(g.t.mul(3).add(p.w.mul(60))).mul(.35).add(1)).mul(2.6).mul(g.glow).mul(KE)); lm.material.positionNode = positionGeometry.mul(s).add(p.xyz).add(vec3(sin(g.t.mul(.8).add(p.w.mul(40))), sin(g.t.mul(.6).add(p.w.mul(90))), cos(g.t.mul(.7).add(p.w.mul(70)))).mul(1.4)); lm.frustumCulled = false; rig.add(lm); }

  /* 有烘焙底色與遮蔽的黏土件：電車與發光的大魚 */
  const clayMat = (q, tint, glow = 0) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, side: THREE.DoubleSide }), c = attribute('color', 'vec4').rgb, l = attribute('light', 'vec4').rgb, w = attribute('position', 'vec4').w; m.colorNode = Fn(() => { const N0 = normalize(normalWorld), V = normalize(cameraPosition.sub(positionWorld)).toVar(), Gp = positionGeometry.mul(q.s).toVar(), t = tex(Gp.xy.add(Gp.z), .31), N = normalize(select(dot(N0, V).lessThan(0), N0.negate(), N0).add(vec3(t.r.sub(.5), t.g.sub(.5), t.r.sub(t.g)).mul(.5))).toVar(), alb = c.mul(c).mul(mix(vec3(1), vec3(...tint), step(.5, w))).toVar(), o = l.mul(l).mul(q.e), spots = pow(clamp(tex(Gp.xy, 2.1).b.mul(2.4).sub(1.25), 0, 1), 2); return lit(alb, N, V, float(.45).mul(g.wat.mul(N.y.mul(.45).sub(.5)).add(1))).add(alb.mul(o).mul(KE).mul(.75)).add(vec3(.12, 1, .85).mul(spots).mul(glow).mul(g.glow).mul(KE)); })(); return m; };
  const TC = [[.92, .42, .34], [.45, .78, .66], [.95, .68, .32], [.95, .62, .54], [.92, .86, .74], [.45, .78, .66]], train = new THREE.Group(), cars = TC.map((c, i) => { const o = new THREE.Mesh(geo(G.carriage), clayMat(G.carriage, c)); o.applyMatrix4(G.carriage.m); const h = new THREE.Group(); h.add(o); o.frustumCulled = false; train.add(h); return h; }); rig.add(train);
  const NF = 150, fm = clayMat(G.fish, [.9, .5, .4], 1.3), fg = geo(G.fish), FS = new Float32Array(NF), shoal = new THREE.InstancedMesh(fg, fm, NF), FP = Array.from({ length: NF }, (_, i) => ({ a: i / NF * 6.283 * 5 + r() * .5, q: 24 + 34 * r(), y: (i / NF - .5) * 62 + (r() - .5) * 8, s: i % 37 === 5 ? 15 : 2.6 + r() * 3.4, p: r() * 6 })); FP.forEach((_, i) => FS[i] = r()); fg.setAttribute('iF', new THREE.InstancedBufferAttribute(FS, 1)); shoal.frustumCulled = false; rig.add(shoal);
  { const f = attribute('iF', 'float'), base = fm.colorNode, bend = positionGeometry.x.sub(.5); fm.positionNode = positionGeometry.add(vec3(0, 0, sin(g.t.mul(9).add(f.mul(40)).add(bend.mul(5))).mul(bend.mul(bend)).mul(.45))); fm.colorNode = base.mul(mix(vec3(1, 1, 1), vec3(.45, 1.25, 1.05), step(.45, f)).mul(f.mul(.5).add(.7))); }

  /* 水花：先是浪沫，後來變成一顆顆黏土，落地捏成沙丘 */
  const ND = 620, dg = new THREE.IcosahedronGeometry(1, 3), DS = new Float32Array(ND * 2); { const p = dg.attributes.position, v = V3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); v.multiplyScalar(1 + .07 * Math.sin(v.x * 4 + 1) * Math.sin(v.y * 5) + .05 * Math.sin(v.z * 6 + v.x * 3)); p.setXYZ(i, v.x, v.y, v.z); } const n = dg.attributes.normal; for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); n.setXYZ(i, v.x, v.y, v.z); } }
  const drops = Array.from({ length: ND }, (_, i) => { const a = (r() - .5) * 2.6 + (i % 7 ? 0 : Math.PI), q = 6 + 150 * r() ** 1.6; DS.set([r(), r()], i * 2); return { x: Math.sin(a) * q, z: -Math.cos(a) * q, y: -9 + 52 * r(), s: (.14 + r() ** 3 * 1.6) * (.6 + q * .022), a: r() * 6.28, b: r(), c: r() }; }); dg.setAttribute('iS', new THREE.InstancedBufferAttribute(DS, 2));
  const dm = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }); { const s = attribute('iS', 'vec2'), dry = uniform(0); g.dry = dry; dm.colorNode = Fn(() => { const N0 = normalize(normalWorld).toVar(), V = normalize(cameraPosition.sub(positionWorld)), t = tex(positionGeometry.xy.add(s), .42).toVar(), N = normalize(N0.add(vec3(t.r.sub(.5), t.g.sub(.5), t.r.sub(t.g)).mul(.7))), wet = mix(vec3(.24, .66, .54), vec3(.93, .95, .87), step(.45, s.x)), cl = select(s.x.lessThan(.3), vec3(.88, .24, .17), select(s.x.lessThan(.5), vec3(.30, .68, .52), select(s.x.lessThan(.62), vec3(.90, .56, .17), vec3(.90, .55, .44)))); return lit(mix(mix(wet, cl, smoothstep(s.y.mul(.5), s.y.mul(.5).add(.5), dry)), vec3(.88, .52, .41), smoothstep(1.2, 1.9, dry)).mul(t.b.sub(.55).mul(.6).add(1)), N, V); })(); }
  const dim = new THREE.InstancedMesh(dg, dm, ND); dim.frustumCulled = false; rig.add(dim);

  const FD = 0, e1 = new THREE.Euler(), M = new THREE.Matrix4(), q1 = new THREE.Quaternion(), Y = V3(0, 1, 0), A = V3(), B = V3(), P = V3(), Q = V3(), UP = V3(), qs = new THREE.Quaternion(), yaw = new THREE.Quaternion(), one = V3();
  function begin(st) { A.set(0, 0, -1).applyQuaternion(st.q1); yaw.setFromAxisAngle(Y, Math.atan2(-A.x, -A.z)); rig.quaternion.copy(yaw); }
  const camZ = t => -26 * Math.max(t - 2.6, 0) * S(2.6, 3.4, t) - 30 * Math.max(t - 3.3, 0), trainZ = t => camZ(t) + 34 - 82 * Math.min(Math.max(t - 2.85, 0), 1.0) - 26 * (1 - Math.exp(-Math.max(t - 3.85, 0) * 3.1)), seaH = (x, z, t, a) => (Math.sin(x * .035 + t * 1.3 + Math.sin(z * .021 + t) * 1.6) * 2.1 + Math.sin(z * .06 - t * 1.9 + Math.sin(x * .03) * 2) * 1.3) * a;
  const LV = -5; // 淹上來之後的海面
  function frame(t, dt, st, cam, u) {
    const L = (a, b, x) => S(a, b, x), under = L(4.98, 5.06, t), out = L(6.78, 7.12, t); g.t.value = t * 1.2;
    /* 鏡頭（舞台座標，前方是 -Z） */
    const zc = camZ(t), up = L(3.85, 4.5, t), dive = Math.min(1, Math.max(0, (t - 4.5) / .5)) ** 2.2; let y = 2 - 2.5 * L(2.6, 3.3, t) + 190 * up; y = y * (1 - dive) + (LV - 2) * dive; P.set(0, y, zc); Q.set(-3.5, 1 + 2 * up, zc - 30); UP.set(0, 1, 0);
    if (t > 2.9) { const k = L(3.0, 3.6, t) * (1 - L(3.9, 4.4, t)); Q.lerp(A.set(-10, .5, Math.min(trainZ(t) + 14, zc - 9)), k * .8); } if (up > 0) { Q.set(Q.x * (1 - up), y - 40 * up, zc - 30 + 22 * up); UP.set(0, 1 - up * .75, -up); }
    if (t >= 5) { // 沉下去、翻轉：上下是一樣的海面
      const k = L(5.0, 5.7, t), sink = 74 * (1 - (1 - Math.min(1, (t - 5) / 1.5)) ** 3), turn = L(5.35, 6.75, t); P.set(0, LV - 2 - sink, zc); const pt = -1.35 * (1 - k); Q.set(Math.sin(turn * 2.2) * 18 * (1 - turn), P.y + Math.tan(pt) * 30 * (1 - k) + turn * 9, zc - 30); UP.set(Math.sin(turn * Math.PI * 2), Math.cos(turn * Math.PI * 2), 0); if (k < 1) UP.lerp(A.set(0, .25, -1), 1 - k); }
    M.lookAt(P, Q, UP); qs.setFromRotationMatrix(M).premultiply(yaw); const free = L(2.0, 2.9, t), back = L(6.7, 7.5, t);
    cam.quaternion.copy(st.q0).slerp(qs, free); if (t > 6.7) { q1.setFromAxisAngle(A.set(1, 0, 0), .34 * (1 - L(8.0, 9.7, t)) - .13 * Math.sin(Math.PI * L(8.1, 9.6, t))); q1.premultiply(st.q1); cam.quaternion.slerp(q1, back); }
    const sh = (L(2.3, 2.9, t) * (1 - L(3.1, 3.6, t)) * .010 + L(4.9, 5, t) * (1 - L(5.0, 5.5, t)) * .02); cam.quaternion.multiply(q1.setFromEuler(e1.set(Math.sin(t * 61) * sh, Math.sin(t * 47 + 1) * sh, 0))); cam.position.copy(P).applyQuaternion(yaw); rig.position.set(0, 0, 0);
    cam.fov = st.fov0 + (st.fov1 - st.fov0) * L(8.4, 9.9, t) + (74 - st.fov0) * L(2.2, 3.2, t) * (1 - L(8.4, 9.9, t)) + 26 * L(4.4, 4.95, t) * (1 - L(5.0, 5.6, t)) + 14 * L(6.6, 7.0, t) * (1 - L(7.2, 8.2, t));
    /* 海 */
    g.cx.value.set(P.x, P.z); g.D.value = t < 3.5 ? 1150 * (1 - Math.min(1, Math.max(0, (t - 2.0) / 1.0))) ** 1.25 - 160 * L(2.75, 3.05, t) : -400; g.H.value = (170 * L(2.0, 2.3, t) - 80 * L(2.5, 2.85, t)) * (1 - L(2.84, 3.12, t)); g.amp.value = 1 + .8 * L(2.9, 3.3, t) * (1 - L(4.0, 4.6, t)); const rise = L(6.72, 7.16, t);
    g.y.value = t < 5 ? LV : LV + (rise ? 520 * rise ** 1.6 : 0) + (t > 6.6 ? -74 * L(6.55, 6.74, t) * (1 - rise) : 0); g.y2.value = t < 5 ? -900 : P.y * 2 - LV - 560 * L(6.4, 6.9, t); sea[0].visible = t > 2.02 && t < 8.2; sea[1].visible = t >= 5 && t < 6.9; g.wat.value = Math.max(under * (1 - L(6.76, 7.1, t)), .92 * L(2.84, 2.92, t) * (1 - L(3.03, 3.16, t))); body.visible = g.wat.value > .001; body.position.copy(cam.position); g.glow.value = L(5.05, 5.8, t) * (1 - L(6.7, 7.05, t));
    lm.visible = g.glow.value > .002; lm.position.set(0, P.y, P.z); lm.rotation.set(0, t * .3, L(5.3, 6.8, t) * 1.2);
    u.k.value = L(5.35, 6.2, t);
    /* 電車貼著水面衝出來 */
    train.visible = t > 2.7 && t < 4.98; if (train.visible) cars.forEach((c, i) => { const z = trainZ(t) + i * 12.1, a = 1; c.position.set(-9 + Math.sin(z * .02) * 2, LV + seaH(-9, z, t * 1.2, g.amp.value) * .55 - .5 + 4.5 * Math.exp(-(((z + 6 - zc) / 14) ** 2)) * (1 - L(3.4, 3.8, t)), z); c.rotation.set(0, Math.PI / 2, Math.sin(t * 5 + i * .9) * .05); c.scale.setScalar(a); });
    /* 大魚 */
    shoal.visible = t > 5.02 && t < 7.0; if (shoal.visible) { FP.forEach((f, i) => { const a = f.a + (t - 5) * (f.s > 9 ? .75 : 1.7), q = f.q * (1.5 - .75 * L(5.0, 6.4, t)) + (f.s > 9 ? 26 : 0), yy = P.y + f.y * (1 + .3 * L(5, 6.4, t)) + Math.sin(t * 2 + f.p) * 1.2; shoal.setMatrixAt(i, M.makeRotationFromEuler(e1.set(0, a + Math.PI / 2 + FD, Math.sin(t + f.p) * .2)).scale(one.setScalar(f.s)).setPosition(Math.sin(a) * q, yy, P.z - 14 + Math.cos(a) * q).multiply(G.fish.m)); }); shoal.instanceMatrix.needsUpdate = true; }
    /* 水花 */
    const dry = L(7.0, 7.7, t) + L(8.3, 9.2, t), hold = L(6.9, 7.12, t), GY = -31; g.dry.value = dry; let vis = 0;
    for (let i = 0; i < ND; i++) {
      const d = drops[i]; let s = 0, x = 0, yy = 0, z = 0, sq = 1;
      if (t < 4.98) { if (t > 2.75) { const f = (t * 1.35 + d.b * 5) % 1, c = i % 6, w = i % 2 ? 1 : -1; z = trainZ(t - f * .55) + c * 12 + 6 * d.c; x = -9 + w * (3.2 + f * (6 + 12 * d.c)); yy = LV + f * (9 + 13 * d.b) - 21 * f * f; s = (.12 + d.s * .28) * (1 - f * .6) * L(2.75, 2.95, t); } } // 電車兩側的浪花
      else if (t < 6.7) { const f = (t - 5) / 1.7; x = d.x * .28 * (1 + f * 2.4); z = P.z + d.z * .28 * (1 + f * 2.4); yy = P.y + d.y * .5 * (1 - f) + 34 * f * (d.b - .35); s = d.s * .34 * (1 - f * .85) * L(4.98, 5.04, t); } // 入水的氣泡
      else { const k = 1 - (1 - hold) ** 3, y0 = P.y + d.y * .35 - 26, dly = 8.0 + d.b * .5, f = Math.max(0, t - dly), land = P.y + GY; x = d.x; z = P.z + d.z; yy = (y0 + (P.y + d.y - y0) * k) + Math.sin(t * 1.3 + d.a) * .14 - 46 * f * f; s = d.s * L(6.7, 7.05, t); if (yy < land) { const v = Math.sqrt(Math.max((P.y + d.y - land) / 46, .01)), a = Math.min(1, (f - v) / .5); yy = land - a * .6; sq = 1 - .82 * (1 - (1 - a) ** 3); s *= 1 + 1.5 * a; s *= 1 - L(9.0, 9.7, t); } s *= 1 - L(9.35, 9.85, t); } // 懸在半空的黏土，落地壓成小沙丘
      if (s > .001) vis++; const w = s / Math.sqrt(Math.max(sq, .1)); one.set(w, s * sq, w); dim.setMatrixAt(i, M.makeRotationFromEuler(e1.set(sq < 1 ? 0 : d.a, d.a * 2 + t * .1, sq < 1 ? 0 : d.a * .5)).scale(one).setPosition(x, yy, z));
    } dim.instanceMatrix.needsUpdate = true; dim.visible = vis > 0;
    st.kick = Math.min(1, .55 * L(2.35, 2.8, t) * (1 - L(2.95, 3.4, t)) + .95 * L(4.55, 4.95, t) * (1 - L(5.0, 5.5, t)) + .75 * L(6.72, 6.9, t) * (1 - L(7.0, 7.25, t))); st.flash = .06 * L(4.95, 5.0, t) * (1 - L(5.02, 5.18, t)) + .05 * L(6.86, 6.98, t) * (1 - L(7.0, 7.3, t));
  }
  return T;
}
