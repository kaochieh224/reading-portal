import * as THREE from 'three/webgpu';
import { uniform } from 'three/tsl';
import { addresses, promenade, gravity } from './path.js';
import { materials } from './materials.js';
import { city } from './city.js';
import { homes } from './homes.js';
import { districts } from './districts.js';
import { weather } from './weather.js';
import { transit, departure } from './transit.js';

// 編譯材質和離場的兩秒之間，按街頁裝配建築。拍環境圖或直接跳轉前補齊餘下的工作。
function prepare(k) {
  const pending = [];
  let job, done=false;
  k.defer = fn => { if(done) fn(); else pending.push(fn); };
  function drain(idle) {
    job = undefined;
    const start=performance.now();
    while (pending.length) {
      pending.shift()(idle);
      if (idle && (idle.timeRemaining()<2 || performance.now()-start>6)) break;
    }
    if (pending.length) job=requestIdleCallback(drain,{timeout:72});
    else done=true;
  }
  function start() {
    if (typeof requestIdleCallback==='function') job=requestIdleCallback(drain,{timeout:72});
    else drain();
  }
  function cancel() {
    if (job!==undefined) cancelIdleCallback(job);
    job=undefined;
  }
  return {start, finish(){ if (pending.length) {cancel(); drain();} }, cancel};
}

// r180 為每一個鏡頭另建燈光節點。街景與作品都自行計算光照，六面環境圖、
// 倒影和落地鏡頭可以共用一組空燈光，仍各自傳入相機、裁切面與物件的矩陣。
function streetLighting(r, scene, k) {
  const surfaces = new Set([k.finish, k.road, k.tower]);
  let empty, preview;
  function draw(obj, sc, cam, geo, mat, group, lights, clip, pass) {
    if (sc === scene || sc === preview || surfaces.has(mat)) lights = empty ??= lights;
    r.renderObject(obj, sc, cam, geo, mat, group, lights, clip, pass);
  }
  function restore() {
    preview=undefined;
    if (r?.getRenderObjectFunction() === draw) r.setRenderObjectFunction(null);
  }
  function apply(test) {
    if (!r || r.getRenderObjectFunction()) return;
    preview=test;
    r.setRenderObjectFunction(draw);
    queueMicrotask(restore);  // 只更新位置而未繪製，或中途略過時也會清除。
  }
  const after = scene.onAfterRender;
  scene.onAfterRender = (renderer, sc, cam, rt) => {
    if (!rt?.isCubeRenderTarget || renderer.getActiveCubeFace() === 5) restore();
    after(renderer, sc, cam, rt);
  };
  return { apply, restore };
}

export async function build(ctx) {
  const { KIT, U, RM } = ctx, scene = new THREE.Scene(), uHov = uniform(-1);
  const k = await materials(ctx, scene), slots = addresses(ctx);
  const cold = prepare(k), media = ctx.objects({ W: k.W, uHov });
  const pose = promenade(ctx, slots), event = KIT.eventClock({ every: 90, len: 8, states: 3, start: 0 });
  // 遠距建築先到。穿越時每格裝一戶，略過或直接跳到作品時再同步補齊眼前的戶別。
  const queue = [];
  const lane = new THREE.Group(), lights = streetLighting(ctx.renderer, scene, k);
  lane.name = '街面與住戶';
  // 在顯示載入訊息時完成首次材質編譯。試繪只借用幾何，沒有事件、倒影或鏡頭副作用。
  async function warm() {
    const r=ctx.renderer;
    if (!r) return;
    const test=new THREE.Scene(), seen=new Set();
    for (const part of [lane,scene]) part.traverseVisible(mesh=>{
      if (!mesh.isMesh || seen.has(mesh.material)) return;
      const sample=new THREE.Mesh(mesh.geometry,mesh.material);
      sample.frustumCulled=false; test.add(sample);
      seen.add(mesh.material);
    });
    const c=new THREE.PerspectiveCamera(60,1,.1,2400);
    const prior=r.getRenderTarget(), face=r.getActiveCubeFace(), level=r.getActiveMipmapLevel();
    const rt=new THREE.RenderTarget(4,4,{type:THREE.HalfFloatType});
    let job;
    try {
      r.setRenderTarget(rt);
      job=r.compileAsync(test,c);
    } finally { r.setRenderTarget(prior,face,level); }
    try {
      await job;
      const prev=r.getRenderTarget(), f=r.getActiveCubeFace(), l=r.getActiveMipmapLevel();
      try {
        r.setRenderTarget(rt);
        lights.apply(test);
        r.render(test,c);
      } finally { lights.restore(); r.setRenderTarget(prev,f,l); }
    } finally { rt.dispose(); }
  }
  const fold = city(ctx, scene, k, lane);
  const live = homes(ctx, lane, k, slots, queue);
  const neighbours = districts(ctx, lane, k, slots, queue);
  const drops = weather(ctx, lane, k);
  const [obj] = await Promise.all([media,warm()]);
  if(Object.keys(obj.pack).length) k.W.proof.value=0;
  function mount(q) {
    if (q.g) return;
    const id = q.o.id;
    q.g = obj.pack[id] ? obj.make(id, q.i, q.height) : obj.media(q.o, q.i, q.height);
    q.g.visible = false;
    q.g.quaternion.setFromRotationMatrix(q.seat); q.g.position.copy(q.p); scene.add(q.g);
  }
  // 位置和點選資料已齊。等穿越開始再逐件畫封面，略過時只先做近處的。
  for (const q of slots) queue.push(() => mount(q));
  const exit = departure(ctx, scene, k);
  const angles = [2.78, Math.PI, 0];
  let inNight = false, midnight = 10, dinner = 0;
  let suspended = false, timeOff = 0;
  function tick(t, cam, sel, dt) {
    U.day.value = 0; U.sp.value.w = 0;
    k.dome.position.copy(cam.position);
    k.openCase.value=sel && !obj.pack[sel] && slots.some(q=>!q.book && q.o.id===sel) ? 1 : 0;
    // 召喚世界或清單時，主站仍會推進 t。沿用介面公布的模式，讓這兩個停頓也能接回原相位。
    const mode=globalThis.document?.body?.dataset.sg;
    const menu=mode==='w' || mode==='g';
    const pause=!!sel || menu;
    const e = event(dt, pause || RM), move = Math.sin(e.k * Math.PI);
    // 拍完目的地之後的八秒不計入街區時間，落地時雨和樓群才不會跳一格。
    // 讀取面板時固定屋子與事件的相位，關閉時從同一刻接續。
    if (pause || suspended) timeOff = t - k.clock.value;
    suspended = pause || (dt === 0 && !!cam.quaternion && !cam.isCamera);
    k.clock.value = RM ? 0 : t - timeOff;
    const here = cam.position.z < -73 && cam.position.y > 2.5 && cam.position.y < 54.8;
    if (dt && !pause && !RM) {
      if (here && !inNight) midnight = 0;
      inNight = here;
      if (midnight < 2 && midnight + dt >= 2) dinner = (dinner + 1) % 3;
      midnight += dt;
    }
    const night = KIT.smooth(.2, 1.35, midnight) * (1-KIT.smooth(2.61, 4.27, midnight));
    k.light.value = (1 - e.warn + e.settle) * (1 - night);
    k.change.value.set(e.from,e.to,e.k);
    const angle = THREE.MathUtils.lerp(angles[e.from], angles[e.to], e.k);
    fold(k.clock.value, THREE.MathUtils.lerp(angle, Math.PI, k.shut.value), move, night);
    live(k.clock.value, cam, sel, menu?0:dt, e, dinner);
    neighbours(k.clock.value, cam, sel, menu?0:dt, e, night, inNight ? midnight : null);
    drops(k.clock.value, cam, move, k.shut.value);
    exit.update(cam);
    let ref, min = Infinity;
    for (const q of slots) {
      const d = q.p.distanceTo(cam.position);
      const active = q.o.id === sel;
      if (d < min) { min = d; ref = q; }
      if (d < 30 || active) mount(q);
      if (!q.g) continue;
      q.g.visible = d < 30 && (!active || !!obj.pack[q.o.id]);
      if (d < 9) q.g.userData.near?.();
      // 底座、中心和點選範圍不移動。靠近時略朝向來客，翻開後固定角度。
      if (q.g.visible && !active && !RM) {
        const approach=1-KIT.smooth(3.81,6,d);
        const tilt=.024*Math.sin(k.clock.value*.726+q.i*2.39);
        q.g.quaternion.setFromRotationMatrix(q.seat);
        q.g.rotateY(tilt+q.side*approach*(uHov.value===q.i?.132:.071));
      }
    }
    k.up.value.copy(ref.up);
  }
  tick(0, { position: pose(0, { p: new THREE.Vector3(), q: new THREE.Vector3() }).p }, null, 0);
  const world = KIT.makeWorld({ id: ctx.n, scene, pose, slots, tick, exp: 1.58, grade: k.grade, skin: k.skin, range: 14,
    dispose(){cold.cancel();lights.restore();k.puddle.dispose();world.post?.dispose();},
    makeTransit: o => transit(o, k, queue), leave: exit.leave, uHov, objPack: obj.pack,
    cams: [['摺城', 0], ['曬衣繩', .104], ['騎樓', .117], ['大街', .18], ['掀起', .40], ['午夜', .48], ['外梯', .502],
      ['客廳', .66], ['牆線', .709], ['換位', .7895], ['玄關', .847], ['摺線', .939], ['仰望', 1]] });
  world.uOf = id => world.REC.get(id).q.u;
  const advance = gravity(ctx, world);
  cold.start();
  world.tick = (t, cam, sel, dt) => {
    cold.finish();
    if(!lane.parent) scene.add(lane);
    advance(dt, sel);
    tick(t, cam, sel, dt);
    lights.apply();
  };
  return world;
}
