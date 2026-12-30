// 抵達第 7 世界的 2–10 秒：舊世界一針一針脫落 → 書架蓋成的城市沿著縫線裂開、整條街往下沉，鏡頭在倒塌的書架之間俯衝，書頁海嘯追在後面 → 聲音變小，一間間房間褪白、拆成毛線
// → 只剩一條繃緊的線橫過空白 → 線往兩端織出長桌與兩把椅子。7 秒起就是真正的世界，所以落地時沒有接縫。
import * as THREE from 'three/webgpu';
import { Fn, uniform, vec2, float, normalize, step, atan, asin, Discard, positionWorld, cameraPosition, clamp } from 'three/tsl';

export function transit({ KIT, src, dst, U, Q, K, S: WS, dome, lint, many, fly, world }) {
  const { V3, smooth: S } = KIT, scene = new THREE.Scene(), T = KIT.makeTransit({ scene, src, dst, begin, frame, near: .1, far: 2400 }), { u } = K, m4 = new THREE.Matrix4(), v0 = V3(), v1 = V3(), v2 = V3(), eu = new THREE.Euler(), qa = new THREE.Quaternion(), cl = (x, a, b) => Math.min(b, Math.max(a, x)), h = n => { const x = Math.sin(n * 91.7 + 3.1) * 43758.5; return x - Math.floor(x); }; T.backdrop.visible = false;
  const add = (g, m, o = {}) => { const q = new THREE.Mesh(g, m); q.frustumCulled = false; Object.assign(q, o); scene.add(q); return q; }, uO = uniform(0);
  /* 出發的世界：變成一塊織物，針目一格格脫落 */
  const om = new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, toneMapped: false }); om.colorNode = Fn(() => { const d = normalize(positionWorld.sub(cameraPosition)).toVar(), s = K.stitch(vec2(atan(d.x, d.z).mul(8), asin(clamp(d.y, -1, 1)).mul(8)), float(8), float(0)); Discard(s.row.mul(.6).add(s.id.mul(.34)).add(.03).lessThan(uO)); return T.from(d).mul(s.h.mul(.5).add(.62).mul(step(.001, uO)).add(step(uO, .001))).mul(u.dim); })(); const shell = add(new THREE.SphereGeometry(60, 40, 24), om, { renderOrder: 20 });
  const sky = add(dome.geometry, dome.material, { renderOrder: -10 }); lint.forEach(o => add(o.geometry, o.material));
  /* 城市：兩側各兩排書架，路面是一塊塊桌布 */
  const NT = 14, NR = 14, DZ = 11, o = { scene, noShadow: 1, still: 1, mat: { o: { still: 1 } } }, st_ = many('stack', NT * 4, o), rd = ['tabA', 'tabB'].map(k => many(k, NR * 3, { ...o, mat: { o: { still: 1 } } })), NB = [260, 520, 760][Q] || 520, bk = many('book', NB, o);
  const FA = [['aptA', 3], ['aptB', 3], ['hutA', 3], ['hutB', 3], ['bed', 4], ['sofa', 4], ['tub', 3], ['fridge', 3], ['lampF', 4], ['chairS', 6], ['cabinet', 3], ['photo', 6], ['umbr', 3]].map(([k, n]) => many(k, n, o)), all = [st_, ...rd, bk, ...FA];
  const A = { p: V3(), q: new THREE.Quaternion() }; let was = 0, wt = 0; function begin(st) { A.p.copy(st.arrive.p); A.q.copy(st.q1); was = 0; T.S = scene; }
  const set = (b, i, x, y, z, rx, ry, rz, s, lo) => { m4.makeRotationFromEuler(eu.set(rx, ry, rz, 'YXZ')).scale(v0.setScalar(s)).setPosition(x, y, z); b.set(i, m4); b.info(i, h(i + 5), lo, lo < .99 ? 1 : 0); };
  const camZ = t => { const x = cl((t - 2) / 3, 0, 1); return -(6 * S(2, 2.7, t) + 118 * Math.pow(x, 1.75)); }, P5 = V3(0, 0, 0), DV = V3(.10, -.86, -.50).normalize();
  const CP = [[14, 3.2, 0], [11.5, 3.8, 24], [-1.2, 3.4, 52], [5, 9, 104], [18, 17, 150]].map(p => V3(...p)), CQ = [[0, .6, 0], [0, 1, 4], [0, 1.4, -10], [0, 3, -20], [-1, 3, -30]].map(p => V3(...p));
  const curve = (P, f, out) => { const x = cl(f, 0, 1) * (P.length - 1), i = Math.min(P.length - 2, Math.floor(x)), t = x - i, a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(P.length - 1, i + 2)]; for (const k of ['x', 'y', 'z']) out[k] = .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t * t * t); return out; };
  T.dispose = () => { T.S = scene; fly(null); u.wr.value = 1e5; u.wv.value = 0; };
  function frame(t, dt, st, cam) {
    const inW = t >= 7; T.u.k.value = S(2.0, 2.35, t); T.S = inW ? WS : scene; st.flash = 0; let kick = 0;
    if (!inW) {
      u.wr.value = 1e5; u.ts.value = 30 + t; u.wv.value = 0; u.lv.value = 0; u.sk.value = 0; u.tg.value = .2; u.kO.value = 0; u.dim.value = 1; u.pull.value = 0; K.WK.forEach(q => q.set(0, -9999, 0, 0)); u.clr.value = S(5.0, 6.7, t);
      uO.value = S(2.04, 2.62, t) * 1.02; shell.visible = t < 2.64;
      const z = camZ(Math.min(t, 5)), d5 = cl((t - 5) / 2, 0, 1), fall = 118 * (d5 - .42 * d5 * d5) * 1.25, back = S(3.45, 3.75, t) * (1 - S(4.2, 4.55, t)), dive = S(4.55, 5.15, t);
      cam.position.set(Math.sin(t * 2.6) * 1.8 * S(2.5, 3, t) * (1 - dive), 5 + 5 * S(2.5, 3.2, t) - 5 * S(4.2, 5, t), z); if (t > 5) cam.position.copy(P5.set(0, 5, camZ(5))).addScaledVector(DV, fall);
      const sh = .012 * S(2.7, 3.2, t) * (1 - S(5, 5.4, t)); cam.quaternion.setFromEuler(eu.set(.10 * (1 - back) - .16 * S(2.8, 3.4, t) * (1 - back) - .93 * dive * (1 - .25 * d5) + Math.sin(t * 53) * sh, Math.PI * back + Math.sin(t * 1.9) * .10, Math.sin(t * 2.6) * .30 * S(2.6, 3.2, t) * (1 - dive) + d5 * .7 + Math.sin(t * 61) * sh, 'YXZ')); cam.fov = st.fov0 + (72 - st.fov0) * S(2, 2.6, t) + 28 * S(3, 4.6, t) * (1 - S(5.3, 6.8, t)) - 14 * S(5.6, 7, t); kick = Math.max(.9 * S(3.0, 4.4, t) * (1 - S(5, 5.6, t)), .5 * S(2.6, 2.9, t) * (1 - S(3, 3.4, t)));
      shell.position.copy(cam.position); sky.position.copy(cam.position);
      const city = t < 6.2; [st_, ...rd, bk].forEach(b => { b.on = city; }); FA.forEach(b => { b.on = t > 4.3; });
      if (city) {
        const lo = S(5.1, 6.1, t); // 書架：鏡頭一到就往路中央倒，像骨牌
        for (let i = 0; i < NT * 4; i++) { const sd = i % 2 ? 1 : -1, r = i % 4 > 1 ? 1 : 0, k = i >> 2, zz = 8 - k * DZ, s = 1.9 + h(i) * .7 + r * 1.0, front = (z - 6) - zz + h(i + 90) * 12 - r * 14, f = S(0, 52, -front) * S(2.6, 3.2, t), sink = 50 * Math.pow(S(-34, 60, -front), 2) * S(2.7, 3.6, t); set(st_, i, sd * (13 + r * 15 - f * 2.0), -sink * (.6 + h(i + 7) * .6), zz, 0, -sd * Math.PI / 2 + (h(i + 4) - .5) * .12 + sd * f * (h(i + 3) - .5) * .7, sd * 0, s, lo); m4.makeRotationFromEuler(eu.set((h(i + 8) - .5) * .5 * f, 0, sd * f * (.50 + h(i + 2) * .34), 'YXZ')).multiply(new THREE.Matrix4().makeRotationY(-sd * Math.PI / 2)).scale(v0.setScalar(s)).setPosition(sd * (13 + r * 15 - f * 2), -sink * (.6 + h(i + 7) * .6), zz); st_.set(i, m4); }
        for (let i = 0; i < NR * 3; i++) for (const j of [0, 1]) { const on = (i + (i / 3 | 0)) % 2 === j, x = (i % 3 - 1) * 14.6, zz = 6 - (i / 3 | 0) * 20, front = z - 40 - zz + h(i + 30) * 18, f = S(0, 62, -front) * S(2.6, 3.1, t); set(rd[j], i, x * (1 + f * .5), -.1 - f * f * (30 + h(i) * 34), zz, (h(i + 1) - .5) * 1.5 * f, 0, (i % 3 - 1) * .8 * f + (h(i + 2) - .5) * .9 * f, 1, on ? lo : 1); }
        /* 書頁海嘯：從背後捲上來，最後蓋過頭頂 */
        for (let i = 0; i < NB; i++) { const a = h(i), b = h(i + 1000), c = h(i + 2000), ph = (a * 1 + t * .55 * (1 + c * .3)) % 1, an = -.9 + ph * 3.1, R = 20 + c * 13, near = 52 - 47 * S(2.8, 4.7, t); set(bk, i, cam.position.x * .6 + (b - .5) * 58, -12 + R * (1 - Math.cos(an)) * .95 + Math.sin(i + t * 3) * 1.2, z + near + 14 - Math.sin(an) * R * .9 + c * 14, t * (2 + a * 5) + i, t * (1 + b * 4) + i * 2, i, 3.6 + b * 5.4, t < 2.6 ? 1 : lo); }
      }
      if (t > 4.3) { let j = 0; const base = P5.set(0, 5, camZ(5)); FA.forEach(b => { for (let i = 0; i < b.n; i++, j++) { const s0 = 14 + (j * 37 % 48) / 48 * 128, an = j * 2.4, big = /hut|apt/.test(b.name) ? 1 : 0, R = (big ? 10 : 4.4) + h(j) * (big ? 12 : 9), gone = S(0, 1.05, t - (5.0 + s0 / 128 * .75 + h(j + 9) * .5)); v1.copy(base).addScaledVector(DV, s0 + (t - 5) * 9); set(b, i, v1.x + Math.cos(an) * R, v1.y + Math.sin(an) * R * .5, v1.z + Math.sin(an) * R * .86, t * (.5 + h(j) * .6) + j, t * .5 + j * 2, t * .3 + j, big ? 1.5 : 2.2, gone); } }); }
      cam.updateMatrixWorld(); all.forEach(b => b.cull(cam.position, 0, 1, v2.set(0, 0, 1), true)); wt = U.t.value;
    } else {
      /* 一條線 → 往兩端織出長桌 */
      const f = S(7.95, 10, t), g = f * f * .35 + f * .65; curve(CP, g * 4 / 5 * 1.25, cam.position); if (g > .8) cam.position.lerp(A.p, S(.8, 1, g)); if (t < 8) { cam.position.copy(CP[0]); cam.position.y += 3 * (1 - S(7, 8, t)); cam.position.x += 9 * (1 - S(7, 8, t)); }
      curve(CQ, g, v2); m4.lookAt(cam.position, v2, v1.set(0, 1, 0)); cam.quaternion.setFromRotationMatrix(m4).multiply(qa.setFromEuler(eu.set(0, 0, Math.sin(f * Math.PI) * -.30))); cam.quaternion.slerp(A.q, S(.72, 1, g)); cam.fov = 58 + 30 * S(8.1, 8.7, t) * (1 - S(8.9, 9.8, t)) + (st.fov1 - 58) * S(8.9, 9.9, t); kick = .85 * S(8.1, 8.6, t) * (1 - S(9.1, 9.8, t));
      cam.updateMatrixWorld(); const wr = 340 * Math.pow(S(7.85, 9.75, t), 1.5); fly(t > 9.97 ? null : { wv: 0, wr: t < 7.9 ? .01 : wr + 2, clr: 1 - S(8.2, 9.6, t), line: 170 * S(7, 7.5, t) + 6, pl: .10 + .5 * S(7.5, 7.95, t) * (1 - S(8, 8.6, t)), hide: t < 9.2 });
      wt += dt; world().tick(wt = t >= 9.6 ? U.t.value : wt, cam, null, was ? Math.max(dt, .001) : 0); was = 1;
    }
    u.dim.value = 1; st.kick = Math.min(1, kick);
  }
  return T;
}
