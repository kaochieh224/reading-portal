// 抵達第 3 世界的 2–10 秒：舊世界被壓成網點 → 字形炸開 → 符號暴雨 → 停成等角網格 → 整片壓下，疊成活字山 → 最後落下紅線
// 2–7 秒的字放在鏡頭座標裡（跟焦距無關），7 秒之後移到目的地的真實位置，所以鏡頭可以從廣角無縫換成長焦。
import * as THREE from 'three/webgpu';
import { Fn, uniform, attribute, vec2, vec3, float, mix, smoothstep, clamp, max, abs, sin, cos, atan, acos, dot, normalize, length, floor, fract, step, cross, screenCoordinate, positionLocal, uv } from 'three/tsl';
import { ink, PAPER, INK, RED } from './ink.js';

export function transit({ KIT, src, dst, G, X, L, batcher }) {
  const { V3, smooth: S, rnd } = KIT, scene = new THREE.Scene(), T = KIT.makeTransit({ scene, src, dst, begin, frame, near: .1, far: 2600 }), K = ink({ X }), { u } = K, B = batcher(K, G), r = rnd(31), KE = T.u.eD, M4 = THREE.Matrix4, m4 = new M4(), m5 = new M4(), eu = new THREE.Euler(), v0 = V3(), v1 = V3(), v2 = V3(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(); K.lodAt = 9; T.backdrop.visible = false; [1].forEach(() => { K.PF.array[1].z = 1; });
  const g = { a: uniform(0), bu: uniform(0), dr: uniform(new THREE.Vector3()), pa: uniform(0), F: uniform(V3(0, 0, -1)), R: uniform(V3(1, 0, 0)), Up: uniform(V3(0, 1, 0)), t: uniform(0) };
  /* 背景：把出發的世界印成三色網點，從中央撕開；再一版一版把顏色抽走 */
  const lum = c => dot(c, vec3(.3, .55, .15)), tm = c => { const x = clamp(c, 0, 30), y = x.div(x.add(.55)); return y.sqrt(); }, sc = (t, an, per) => { const s = screenCoordinate.xy.div(u.px), c = Math.cos(an), n = Math.sin(an), a = vec2(s.x.mul(c).add(s.y.mul(n)), s.y.mul(c).sub(s.x.mul(n))).mul(6.2832 / per), v = cos(a.x).add(cos(a.y)).mul(.25).add(.5); return smoothstep(t.oneMinus().sub(.10), t.oneMinus().add(.10), v).mul(smoothstep(.02, .09, t)); };
  const shell = new THREE.Mesh(new THREE.SphereGeometry(90, 64, 40), K.basic(Fn(() => {
    const d = normalize(positionLocal).toVar(), f = dot(d, g.F).clamp(-1, 1), an = acos(f).toVar(), th = atan(dot(d, g.Up), dot(d, g.R)).toVar(), jag = sin(th.mul(9)).mul(.10).add(sin(th.mul(23).add(2)).mul(.05)), fr = g.a.mul(3.6).sub(jag), k = smoothstep(fr, fr.sub(.10), an).toVar(), raw = T.from(d), side = normalize(cross(d, g.F).add(vec3(1e-4))), of = g.a.mul(.05).add(g.bu.mul(.05));
    const pull = d.add(normalize(d.sub(g.F.mul(f)).add(vec3(1e-4))).mul(g.bu.mul(-.25))), c0 = tm(T.from(normalize(pull.add(g.R.mul(of))))).toVar(), c1 = tm(T.from(normalize(pull.sub(g.R.mul(of).mul(.6)).add(g.Up.mul(of))))).toVar(), c2 = tm(T.from(normalize(pull.sub(g.Up.mul(of))))).toVar();
    const hue = vec3(sin(th.mul(3).add(g.t.mul(1.7))), sin(th.mul(3).add(2.1).add(an.mul(3))), sin(th.mul(3).add(4.2).sub(an.mul(2)))).mul(.5).add(.5).mul(smoothstep(1.7, .0, an).mul(.55).add(.25)).mul(g.a).toVar(); c0.assign(max(c0, hue)); c1.assign(max(c1, hue)); c2.assign(max(c2, hue));
    const ray = smoothstep(-.1, .5, sin(th.mul(16).add(sin(an.mul(9).sub(g.t.mul(5))).mul(.35)))).mul(smoothstep(.02, .5, an)).mul(g.bu), rg = smoothstep(.5, 1, sin(an.mul(26).sub(g.t.mul(16)))).mul(g.bu).mul(smoothstep(1.4, .1, an)).mul(.5);
    const C = sc(clamp(c0.r.oneMinus().mul(.95), 0, 1), .26, 15).mul(g.dr.x), M = sc(clamp(c1.g.oneMinus().mul(.95), 0, 1), 1.31, 15).mul(g.dr.y), Y = sc(clamp(c2.b.oneMinus().mul(.95), 0, 1), 0, 15).mul(g.dr.z), bk = sc(clamp(lum(c0).oneMinus().mul(.8).add(ray.mul(.55)).add(rg), 0, 1), .785, 19).mul(g.pa.oneMinus());
    const pr = PAPER.mul(mix(vec3(1), vec3(.02, .55, .82), C)).mul(mix(vec3(1), vec3(.80, .03, .28), M)).mul(mix(vec3(1), vec3(.98, .72, .02), Y)).mul(mix(vec3(1), INK, bk)), ed = smoothstep(.05, .0, abs(an.sub(fr))).mul(step(.001, g.a)).mul(step(g.a, .98));
    return mix(raw, mix(pr, INK, ed).mul(KE), k);
  })(), { side: THREE.BackSide, depthWrite: false, depthTest: false })); shell.renderOrder = -9; shell.frustumCulled = false; scene.add(shell);

  /* 字 */
  const KN = 18, PER = 26, N = KN * PER, GL = Array.from({ length: KN }, (_, i) => B.many('gl' + i, PER, scene, { shadow: 0 })), GD = Array.from({ length: N }, (_, i) => ({ a: r() * 6.283, b: r(), c: r(), d: r(), e: r() - .5, f: r() - .5, z: r() }));
  const TR = L.terra, near = TR.map((q, i) => [Math.hypot(q[1] - 60, q[3] + 90), i]).sort((a, b) => a[0] - b[0]).map(q => q[1]), kinds = {}; TR.forEach(q => (kinds[q[0] < 0 ? 'quad' : 'so' + q[0]] ||= []).push(q)); const terra = Object.entries(kinds).map(([k, l]) => ({ l, b: B.many(k + '_lo', l.length, scene, { shadow: 0 }) }));
  const bed = B.many('bed', 8, scene, { shadow: 0 }), cha = B.many('chase', 8, scene, { shadow: 0 }), top = B.many('top', 8, scene, { shadow: 0, line: 0 }), RQ = [0, Math.PI / 2, Math.PI, -Math.PI / 2];
  /* 紅線：最後從天而降，一路畫到底 */
  const red = (() => { const P = L.red.map(p => V3(...p)), pos = [], I = [], len = []; let l = 0; P.forEach((p, i) => { const q = P[Math.max(0, i - 1)], n = P[Math.min(P.length - 1, i + 1)], d = n.clone().sub(q); d.y = 0; d.normalize(); if (i) l += p.distanceTo(q); pos.push(p.x - d.z * .5, p.y, p.z + d.x * .5, p.x + d.z * .5, p.y, p.z - d.x * .5); len.push(l, l); if (i) { const j = i * 2; I.push(j - 2, j - 1, j, j - 1, j + 1, j); } }); const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); ge.setAttribute('ln', new THREE.Float32BufferAttribute(len.map(x => x / l), 1)); ge.setIndex(I); const k = uniform(0), m = K.basic(RED.mul(KE), { side: THREE.DoubleSide, transparent: true }); m.opacityNode = step(attribute('ln', 'float'), k); m.positionNode = Fn(() => K.toward(positionLocal, float(.0014)))(); const o = new THREE.Mesh(ge, m); o.frustumCulled = false; o.renderOrder = 6; scene.add(o); return { o, k }; })();

  const A = { p: V3(), q: new THREE.Quaternion() }, Fw = V3(), Ri = V3(), Up = V3(), O = V3();
  function begin(st) { A.p.copy(st.arrive.p); A.q.copy(st.q1); O.copy(A.p).add(V3(0, 5000, 0)); }
  const wr = (x, n) => ((x + n) % (2 * n) + 2 * n) % (2 * n) - n;
  function frame(t, dt, st, cam) {
    g.t.value = t; u.ts.value = t; u.ke.value = KE.value; T.u.k.value = t < 5 ? 0 : 1; const asp = cam.aspect || 1.8, hit = t - 8.12;
    /* 鏡頭：前半往撕開的中心衝，後半換成長焦的等角視角 */
    const q1 = S(4.6, 6.6, t); cam.quaternion.copy(st.q0).slerp(A.q, q1); cam.quaternion.multiply(qb.setFromAxisAngle(v0.set(0, 0, 1), .5 * Math.sin(S(2, 5.4, t) * Math.PI) * (1 - q1))); cam.fov = st.fov0 + (88 - st.fov0) * S(2, 2.7, t); cam.fov += (st.fov1 - cam.fov) * S(5.4, 6.9, t); cam.position.copy(t < 6.95 ? O : A.p);
    const shk = .02 * Math.exp(-Math.abs(t - 2.75) * 3) * (t > 2.5 ? 1 : 0) + (hit > 0 ? .0035 * Math.exp(-hit * 4) : 0); cam.quaternion.multiply(qb.setFromEuler(eu.set(Math.sin(t * 73) * shk, Math.sin(t * 61 + 1) * shk, 0)));
    Fw.set(0, 0, -1).applyQuaternion(cam.quaternion); Ri.set(1, 0, 0).applyQuaternion(cam.quaternion); Up.set(0, 1, 0).applyQuaternion(cam.quaternion); g.F.value.copy(Fw); g.R.value.copy(Ri); g.Up.value.copy(Up); shell.position.copy(cam.position); u.R.value.set(Ri.x, 0, Ri.z).normalize(); const tn = Math.tan(cam.fov * Math.PI / 360); u.lw.value = .0012 * 2 * tn; u.px.value = innerHeight * Math.min(devicePixelRatio, 2) / 1000;
    g.a.value = S(2.05, 3.0, t); g.bu.value = S(2.4, 3.1, t) * (1 - S(4.9, 6.0, t)); g.dr.value.set(1 - S(5.6, 6.0, t), 1 - S(5.2, 5.6, t), 1 - S(4.8, 5.2, t)); g.pa.value = S(5.6, 6.6, t); shell.visible = true;
    /* 每個字：炸開 → 斜斜落下 → 等角網格 → 壓下 */
    const on = t > 2.35, rain = S(4.6, 5.5, t), lat = S(6.55, 7.25, t), D = 70, vR = 1.5 * (1 - S(6.7, 7.1, t) * .0), fall = hit > -.32 ? Math.min(1, ((hit + .32) / .32) ** 3) : 0;
    GL.forEach((b, k) => { for (let j = 0; j < PER; j++) { const i = k * PER + j, q = GD[i]; if (!on || t > 9.4) { b.src[j * 20 + 15] = 0; continue; }
        const bt = Math.max(0, t - 2.4 - q.z * 1.2), cyc = (bt * (.55 + q.b * .5) + q.c * .15) % 1.6, rh = .02 + cyc ** 2.2 * 1.5, ex = Math.cos(q.a) * rh * asp, ey = Math.sin(q.a) * rh, es = (.03 + q.d * .10) * (.15 + cyc * 1.5) * (bt > 0 ? 1 : 0);
        const tr = Math.min(t, 6.9 + (1 - Math.exp(-(Math.max(t, 6.9) - 6.9) * 8)) * .06), sp = .8 + q.b * 1.5, rx = wr(q.c * 5 - (tr - 4.6) * sp * .62, 1.35) * asp, ry = wr(q.d * 5 - (tr - 4.6) * sp, 1.3), rs = .035 + q.z * q.z * .16;
        const x = ex + (rx - ex) * rain, y = ey + (ry - ey) * rain, s = es + (rs - es) * rain, dd = D * (1 + q.f * .5); v0.copy(cam.position).addScaledVector(Fw, dd).addScaledVector(Ri, x * tn * dd).addScaledVector(Up, y * tn * dd); let sz = s * tn * dd * 2; const spin = (1 - rain) * bt * 2.4;
        qa.copy(cam.quaternion).multiply(qb.setFromEuler(eu.set(q.e * spin * 2, q.f * spin * 3, (q.a + spin * q.e * 2) * (1 - rain) + rain * -.42))); m4.compose(v0, qa, v1.setScalar(sz));
        if (lat > 0) { const w = TR[near[i]], up = 150 * (1 - fall), P = v2.set(w[1], w[2] + up, w[3] + 7); const kk = lat * lat * (3 - 2 * lat); v0.lerp(P, kk); qa.slerp(qb.setFromEuler(eu.set(-Math.PI / 2, 0, 0)), kk); sz += (15 - sz) * kk; const sq = hit > 0 ? 1 - S(.15, 1.0, hit) : 1; m4.compose(v0, qa, v1.set(sz * sq, sz * sq, sz)); }
        b.set(j, m4, (i % 3 === 0 && t < 6.2) ? 1 : 0, 0, 0, t < 6.95 && lat > 0 ? 1 : 1); } });
    /* 活字山：由中心往外一圈圈頂上來 */
    const world = hit > -.05; terra.forEach(({ l, b }) => { b.on = world; if (world) l.forEach((q, i) => { const d = Math.hypot(q[1] - 60, q[3] + 90), k = Math.max(0, hit - d * .0016), e = 1 - Math.exp(-k * 7) * Math.cos(k * 15); m4.makeRotationY(RQ[q[4]]).scale(v0.set(19.6, 20, 19.6)).setPosition(q[1], q[2] - 40 - 150 * (1 - e), q[3]); b.set(i, m4, 0); }); });
    [bed, cha, top].forEach(b => { b.on = world; if (world) L.plates.forEach((c, i) => { const k = Math.max(0, hit - .25 - i * .09), e = 1 - Math.exp(-k * 8) * Math.cos(k * 14); m4.makeTranslation(c[0], c[1] - 170 * (1 - e), c[2]); b.set(i, m4, 0); }); });
    red.k.value = S(9.05, 9.75, t); red.o.visible = t > 9.05; red.o.position.y = 0; B.cull(cam, cam.fov > 60);
    st.kick = Math.min(1, .95 * Math.exp(-Math.abs(t - 2.8) * 1.6) * (t > 2.2 ? 1 : 0) + (hit > 0 ? .9 * Math.exp(-hit * 5) : 0)); st.flash = 0;
  }
  return T;
}
