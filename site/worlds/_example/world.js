// 範例世界：只示範怎麼接上網站，不是美術標準。測試網址 ?dev=1:_example#w1
import * as THREE from 'three/webgpu';
import { Fn, uniform, vec2, vec3, vec4, float, mix, smoothstep, max, exp, dot, normalize, length, clamp, pow, positionWorld, positionLocal, normalWorld, cameraPosition, screenUV, attribute, sin } from 'three/tsl';

export async function build(ctx) {
  const { KIT, items, U, X, RM } = ctx, { V3 } = KIT, scene = new THREE.Scene(), uHov = uniform(-1), event = KIT.eventClock({ every: 60 });

  /* 1. 光：象徵物件與這個世界的材質都吃同一組。W 的五個欄位缺一不可 */
  const sky = d => mix(vec3(.95, .42, .32), vec3(.22, .62, .50), smoothstep(-.1, .7, d.y)).mul(.55), SUN = normalize(vec3(.4, .8, .3));
  const W = { lamp: vec3(1, .8, .6), up: () => vec3(0, 1, 0), env: (d, rough) => sky(normalize(d)), sun: (N, P) => vec3(1, .86, .7).mul(max(dot(N, SUN), 0)).mul(1.1), fog: c => mix(sky(normalize(positionWorld.sub(cameraPosition))), c, exp(length(positionWorld.sub(cameraPosition)).mul(-.012))) };
  const mat = (col, o = {}) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }); const N = normalize(normalWorld); m.colorNode = Fn(() => W.fog(X.shade({ alb: vec3(...col), rough: float(.8), metal: float(0), N, V: normalize(cameraPosition.sub(positionWorld)), E: vec3(.5, .45, .42), A: float(0), lamp: W.lamp, occ: float(.9), W }).add(vec3(...col).mul(W.sun(N, positionWorld)))))(); Object.assign(m, o); return m; };
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1000, 32, 16), new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false })); dome.material.colorNode = sky(normalize(positionLocal)); dome.renderOrder = -10; dome.frustumCulled = false; scene.add(dome);
  const ground = new THREE.Mesh(new THREE.CircleGeometry(400, 64).rotateX(-Math.PI / 2), mat([.62, .34, .27])); scene.add(ground);

  /* 2. 作品位置：沿螺旋由淺入深。items 已依入門、進階、深入排好 */
  const slots = items.map((o, i) => { const a = i * .34, r = 12 + i * .22, p = V3(Math.cos(a) * r, 1.6 + i * .12, Math.sin(a) * r), n = V3(Math.cos(a), 0, Math.sin(a)), seat = new THREE.Matrix4().makeRotationY(Math.atan2(n.x, n.z)).setPosition(p.x, p.y - 1.2, p.z); return { o, p, base: p.clone(), n, up: V3(0, 1, 0), sz: 1.7, seat }; });
  const post = new THREE.InstancedMesh(new THREE.CylinderGeometry(.5, .62, 1, 20).translate(0, -.5, 0), mat([.75, .72, .62]), slots.length); slots.forEach((q, i) => post.setMatrixAt(i, new THREE.Matrix4().makeScale(1, Math.max(q.p.y - .9, .1), 1).setPosition(q.p.x, q.p.y - .9, q.p.z))); post.frustumCulled = false; scene.add(post);

  /* 3. 象徵物件；還沒完成的作品自動用書或影碟盒代替 */
  const obj = await ctx.objects({ W, uHov }); slots.forEach((q, i) => { q.g = obj.pack[q.o.id] ? obj.make(q.o.id, i, q.sz) : obj.media(q.o, i, q.sz * .82); q.g.quaternion.setFromRotationMatrix(q.seat); scene.add(q.g); });

  /* 4. 鏡頭：先看全景，再沿作品走。[u, 位置, 看向, 視角, 側傾] */
  const keys = [[0, 0, 26, 60, 0, 6, 0, 56, 0], [.10, 24, 9, 22, 8, 2, 4, 58, .08]]; slots.forEach((q, i) => { if (i % 3) return; const c = q.p.clone().addScaledVector(q.n, 6); keys.push([.16 + .80 * i / slots.length, c.x, c.y + .9, c.z, q.p.x, q.p.y, q.p.z, 50, 0]); }); keys.push([1, 0, 40, 62, 0, 8, 0, 58, 0]);

  /* 5. 每格更新。三層動態：一直在動、大事件、靠近與選取的回應 */
  const v = V3();
  function tick(t, cam, sel, dt) {
    dome.position.copy(cam.position); U.day.value = 0; U.sp.value.w = 0; // 共用燈光要關掉，避免入口的光漏進來
    const m = RM ? 0 : 1, E = event(dt, !!sel || RM), ev = Math.sin(Math.PI * E.k) * E.on;
    slots.forEach((q, i) => { if (q.o.id !== sel) q.p.y = q.base.y + (Math.sin(t * .7 + i) * .06 * m) + ev * Math.sin(i * .5) * 1.2 + ev * 1.2; q.g.position.copy(q.p); const d = q.p.distanceTo(cam.position); q.g.visible = d < 60 && (q.o.id !== sel || !!obj.pack[q.o.id]); if (d < 9) q.g.userData.near?.(); });
  }

  /* 6. 後製：不寫 grade 就用全站的底片色調；這裡示範自訂（回傳 0–1 的 sRGB） */
  const grade = (tex, bloom) => Fn(() => { const c = max(tex.sample(screenUV).rgb, 0).add(bloom.rgb.mul(.6)).mul(1.1).toVar(); return vec4(pow(clamp(c.div(c.add(.55)).mul(1.35), 0, 1), vec3(1 / 2.2)), 1); })();

  return KIT.makeWorld({ id: ctx.n, scene, pose: KIT.track(keys), slots, tick, exp: 1.6, uHov, objPack: obj.pack, grade, makeTransit: o => transit(o), cams: [['全景', 0], ['第一件', .16], ['中段', .5], ['結尾', 1]] });
}

/* 過場的 2–10 秒（0–2 秒的離開由網站負責）。頭尾接回真正的畫面，看起來是同一顆鏡頭 */
function transit({ KIT, src, dst, RM, U }) {
  const { V3, smooth: S } = KIT, scene = new THREE.Scene(), N = 700, r = KIT.rnd(7), T = KIT.makeTransit({ scene, src, dst, begin, frame });
  const P = Array.from({ length: N }, () => { const a = r() * 6.283, q = 2 + r() * 14; return { p: V3(Math.cos(a) * q, Math.sin(a) * q, -r() * 90), s: .15 + r() ** 3 * 1.4, ph: r() * 6 }; });
  const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false }), nn = normalize(normalWorld); m.colorNode = mix(T.from(nn), T.to(nn), T.u.k).mul(vec3(1, .9, .85)); // 碎片反射兩端的環境
  const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 2), m, N); im.frustumCulled = false; const rig = new THREE.Group(); rig.add(im); scene.add(rig); const M4 = new THREE.Matrix4(), q0 = new THREE.Quaternion();
  let z = 0; function begin(st) { z = 0; rig.quaternion.copy(st.q0); }
  function frame(t, dt, st, cam, u) {
    const hold = S(4.6, 4.9, t) * (1 - S(6.0, 6.2, t)), grow = S(2, 3.4, t) * (1 - S(8.2, 9.6, t)); z += dt * (4 + 34 * S(2, 4.6, t) + 60 * S(6.1, 7, t) * (1 - S(8, 9.5, t))) * (1 - hold * .985);
    P.forEach((e, i) => { const zz = ((e.p.z + z) % 90 + 90) % 90 - 88, w = 1 + S(2.5, 4.6, t) * .5; im.setMatrixAt(i, M4.makeScale(e.s * grow, e.s * grow, e.s * grow).setPosition(e.p.x * w, e.p.y * w, zz)); }); im.instanceMatrix.needsUpdate = true;
    u.k.value = S(6.0, 7.4, t); const turn = S(5.8, 8.6, t); cam.quaternion.slerpQuaternions(st.q0, st.q1, turn); rig.quaternion.copy(cam.quaternion); cam.fov = st.fov0 + (st.fov1 - st.fov0) * S(8, 9.8, t) + 34 * S(6.0, 6.8, t) * (1 - S(7.4, 9.6, t));
    st.kick = RM ? 0 : .9 * S(6.0, 6.8, t) * (1 - S(8, 9.4, t)); st.flash = .35 * S(6.4, 6.8, t) * (1 - S(6.8, 7.5, t));
  }
  return T;
}
