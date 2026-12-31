// s 是沿路面的弧長。兩個彎各長 12 m，四段的里程為 78、54、48、36。
import * as THREE from 'three/webgpu';
import { uniform, vec4, mix } from 'three/tsl';

const { PI, sin, cos } = Math;
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const R = 24 / PI, H = 42 + R * 2;
export function street(s) {
  let a, y, z;
  if (s < 72) { a = 0; y = 0; z = -s; }
  else if (s < 84) {
    a = (s - 72) / R; y = R * (1 - cos(a)); z = -72 - R * sin(a);
  } else if (s < 126) { a = PI / 2; y = R + s - 84; z = -72 - R; }
  else if (s < 138) {
    a = PI / 2 + (s - 126) / R; y = H - R * (1 + cos(a)); z = -72 - R * sin(a);
  } else { a = PI; y = H; z = s - 210; }
  const up = V(0, cos(a), sin(a)), f = V(0, sin(a), -cos(a));
  const at = (x = 0, h = 0, dz = 0) => V(x, y, z).addScaledVector(up, h).addScaledVector(f, dz);
  const basis = new THREE.Matrix4().makeRotationX(a).setPosition(0, y, z);
  return { a, up, f, at, basis };
}

export function addresses(ctx) {
  return ctx.items.map((o, i) => {
    const s = 6 * i + 3, block = ctx.scenes.indexOf(o.scene);
    const side = i % 2 ? -1 : 1, book = o.k === 'b';
    const big = !book && (i % 4 === 1 || (i % 4 === 2 && ctx.items[i-1].k === 'b'));
    const sz = big ? 3.3 : 1.7, height = book ? .36 : sz;
    const base = block === 0 ? [.52, .13, 1.13, 1, 3.21, .25, .26, .68, .27, .26, .44, 3.06, .32][i]
      : book ? 1.06 : big ? .22 : .52;
    const sunk = i === 8 ? 1.05 : 0;
    const x = side * (block === 3 ? 2.65 : book ? 2.85 : 3.35 + .2 * sin(7 * i));
    const yaw = -side * 1.31, { at, up, basis } = street(s);
    const room = basis.clone().multiply(new THREE.Matrix4().makeRotationY(-side * PI / 2)).setPosition(at(x,-sunk));
    const seat = basis.clone().multiply(new THREE.Matrix4().makeRotationY(yaw)).setPosition(at(x,base-sunk));
    const n = V(0, 0, 1).transformDirection(seat), p = at(x, base - sunk + height / 2);
    const u = .134 + i * .023;
    const hero = (r,aspect) => {
      if(r?.sym && !book) {
        // 真正的模型留在房間，交給共用投影介紹。不提供書與影碟盒飛出的落點。
        const range=Math.min(4.28,height*1.94+.461), aim=p.clone();
        const span=height*(aspect<.8?1.24:1.08);
        const fov=Math.max(42,Math.min(84,Math.atan(span/range)*360/PI));
        return {cam:aim.clone().addScaledVector(n,range).addScaledVector(up,.157+sunk),look:aim,up,fov};
      }
      const pt = p.clone().addScaledVector(n, 1.65).addScaledVector(up,sunk);
      return { p: pt, cam: pt.clone().addScaledVector(n, 2.65).addScaledVector(up, .1),
        look: pt.clone(), up, fov: 46, scale: .93 };
    };
    return { o, i, s, u, block, x, side, book, big, height, sz: book ? .90 : sz*1.167, base, room, p, n, up, seat, hero };
  });
}

export function promenade({ KIT, COARSE }, slots) {
  const keys = [
    [0, -28, 23.5, -8, COARSE ? -2 : 14, 27, -56, 65, 0],
    [.038, -15, 21.5, 16, 3, 24, -52, 67, -.087],
    [.065, -2, 14, 17, -.1, 25, -52, 72, .044],
    [.091, .45, 3, 8, -.8, 8, -31, 62, .025],
    [.104, -.52, 2.42, 5.2, .24, 4.62, -5.73, 64, .02],
    [.117, .42, 1.27, 2.06, -2.05, 1.14, -3.3, 64, 0],
  ];
  function eye(u, s, x, y, aim, fov, roll) {
    const { at, up } = street(s);
    keys.push([u, ...at(x, y), ...aim, fov, roll, ...up]);
  }
  for (const q of slots) {
    const { u, s, side, book, big, block, p } = q;
    const d = book ? 2.2 : big && block !== 3 ? 4.95 : 4.15;
    const x = side * (book ? .76 : -.48);
    const aim = p.clone(); aim.x *= COARSE ? .94 : book ? .91 : .63;
    aim.y += .08 * Math.sin(q.i);
    if (block === 1 && q.i < 16) aim.addScaledVector(q.up, q.i === 14 ? 1.48 : .76);
    const lift = [0, .3, 2.6, 5.2, 3.5, .65, 0, 0][q.i - 22] || (q.base > 2 ? 1.02 : q.i===8 ? .62 : 0);
    const threshold = book && block === 3;
    if (threshold) aim.addScaledVector(q.up, -.19);
    eye(u, s - d, x, (threshold ? 1.09 : 1.75) + lift, aim, lift ? 67 : book ? (threshold ? 56 : 48) : big ? 64 : 59, side * .018);
    if (q.i===28) eye(.7895, 170.5, .05, 3.22, street(187).at(.26,7.18), 68, .008);
  }
  eye(.964, 212, -.36, 1.75, street(215).at(-1.8, 1.6), 58, 0);
  eye(.986, 214, .22, 1.75, street(221).at(.5, 4.5), 67, -.025);
  eye(1, 216, 0, 1.75, street(221).at(0, 10.5), 68, 0);
  const path = KIT.track(keys);
  return (u, o) => {
    path(u, o);
    // 第一個彎仰看大鐘時，向外多取一點畫面，保留兩戶封面的下角。
    o.fov+=7.8*(KIT.smooth(.411,.432,u)-KIT.smooth(.457,.477,u));
    // 把地平線限制在兩段彎道裡，避免樣條在入彎前先往反方向傾斜。
    const angle = PI/2 * (KIT.smooth(slots[12].u, slots[15].u, u) + KIT.smooth(slots[21].u, slots[24].u, u));
    o.up.set(0, cos(angle), sin(angle));
    return o;
  };
}

// 一般捲動時，轉過一個直角至少花三秒。停住、倒退、選取都可以中斷。
// 查詢作品位置與分區仍使用不帶時間的原路徑。
export function gravity(ctx, world) {
  const { U, RM, KIT } = ctx, { pose, slots, lvAt, grade } = world;
  const bends = [12,21].map(i => [slots[i].u, slots[i+3].u]);
  const fade = uniform(0);
  let current, last = 0, dt = 0, elapsed = 0, switching = false;
  function step(u, seconds) {
    const dir = Math.sign(u-current);
    let distance = Math.min(Math.abs(u-current), .37*seconds);
    for (const [a,b] of bends) {
      if (Math.min(current,u) >= b || Math.max(current,u) <= a) continue;
      const start = dir===1 ? a : b;
      const toBend = Math.max(0,(start-current)*dir);
      distance = Math.min(distance,toBend+(b-a)*seconds/3);
    }
    return current + dir*distance;
  }
  // 減少動態時停在各戶的正視點，以墨綠淡接，不讓地平線連續翻轉。
  const stop = u => bends.reduce((s,[a,b]) => s+Math.round(3*KIT.clamp((u-a)/(b-a),0,1)),0);
  function reduced(u) {
    let target = u;
    for (const [a,b] of bends) if (u>=a && u<=b)
      target = a + (b-a)*Math.round(3*(u-a)/(b-a))/3;
    if (!switching && stop(current) !== stop(target)) { elapsed = 0; switching = true; }
    if (switching) {
      elapsed += dt;
      fade.value = 1-KIT.smooth(0,.18,Math.abs(elapsed-.18));
      switching = elapsed < .36;
      if (elapsed < .18) return current;
    }
    return target;
  }
  if (RM) world.grade = (tex, bloom) => mix(grade(tex, bloom), vec4(.074,.115,.083,1), fade);
  world.pose = (u,o) => {
    const now = U.t?.value ?? 0, delta = now - last;
    if (current == null || u === 0) current = u;
    else if (RM) current = reduced(u);
    else current = delta > 0 && delta < .25 ? step(u, delta) : u;
    last = now;
    return pose(current,o);
  };
  world.lvAt = u => lvAt(current ?? u);
  return (seconds, selected) => {
    dt = seconds;
    if (selected || !dt) {
      current = undefined; switching = false; fade.value = 0;
    }
  };
}
