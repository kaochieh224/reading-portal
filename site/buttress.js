// 扶壁行程以秒為單位。各滑座共用一個長循環，錯開起動和返程，停留時間各自獨立。
export const period = 24;
export const strokeMin = -.002, strokeMax = 1.017;
// 各層軌尾、上層懸挑和斜撐的淨空不同。依安裝順序記錄限位 [升程, 向塔內的深度]。
// 改動門面時以 motion6.mjs 和 check_slides6.py 核對整段包絡與八片滑塊。
const limits = [
  [2.92, .349], [2.74, .397], [2.87, .267], [2.69, .359], [2.79, .294], [1.21, .218],
  [2.59, .350], [1.58, -.042], [2.32, .133], [2.51, .273], [2.85, .347], [2.66, .251], [2.73, .327],
  [1.42, .393], [2.98, .320], [2.46, .329], [2.61, .264], [2.82, .323], [1.73, -.015],
  [3.04, .305], [2.01, .107], [2.32, .331], [2.90, .337], [2.93, .258], [2.75, .309],
  [2.49, .269], [1.37, -.074], [2.56, .259], [2.60, .311], [.87, -.056], [2.07, .291],
];
export const travelLimit = Math.max(...limits.map(([y, d]) => Math.hypot(y, d))) * strokeMax + .01;
const wrap = t => t - period * Math.floor(t / period);
const ease = t => t * t * t * (10 + t * (6 * t - 15));
function travel(t, peak) {
  if (t <= 0) return 0;
  if (t < .82) return peak * ease(t / .82);
  // 下止點靠近混凝土台座，回彈量比上止點小。
  const recoil = (peak - 1) * .24;
  if (t < .94) return peak - (peak - 1 + recoil) * ease((t - .82) / .12);
  return t < 1 ? 1 - recoil * (1 - ease((t - .94) / .06)) : 1;
}
export function stroke(a, time) {
  const t = wrap(time - a.start);
  return t < a.back ? travel(t / a.out, strokeMax) : 1 - travel((t - a.back) / a.ret, 1 - strokeMin);
}
export function fallout(a, time) {
  return Math.min(wrap(time - a.start - a.out * .82), wrap(time - a.start - a.back - a.ret * .82));
}
export function intervals(a) {
  return [[a.start, a.out], [wrap(a.start + a.back), a.ret]];
}
export function active(a, time) {
  const t = wrap(time - a.start);
  return t < a.out || (t >= a.back && t < a.back + a.ret);
}
function overlaps(a, b) {
  return intervals(a).some(([x, s]) => intervals(b).some(([y, t]) =>
    wrap(y - x) < s + .12 || wrap(x - y) < t + .12));
}
export function schedule(positions) {
  // 同層左右相鄰、上下投影相近的柱子共用維修淨空，行程不可重疊。
  let seed = 0x1140bf;
  const rnd = () => ((seed = Math.imul(1664525, seed) + 1013904223 >>> 0) / 4294967296);
  if (positions.length !== limits.length) throw new Error('扶壁安裝數與限位表不符');
  const rows = new Map();
  const spec = positions.map(([x, y, z], i) => {
    const row = y > 22.9 && y < 23.3 ? 18 : Math.round(y);
    if (!rows.has(row)) rows.set(row, []);
    rows.get(row).push(i);
    const [dy, depth] = limits[i], ratio = .97 + rnd() * .03;
    return { i, row, x, y, z, dy: dy * ratio, dz: -depth * ratio, near: [] };
  });
  const connect = (a, b) => { a.near.push(b.i); b.near.push(a.i); };
  for (const ids of rows.values()) {
    ids.sort((i, j) => spec[i].x - spec[j].x);
    ids.slice(1).forEach((id, j) => connect(spec[ids[j]], spec[id]));
  }
  for (const a of spec) for (const b of spec) {
    if (a.row < b.row && b.row - a.row < 11 && Math.abs(a.x - b.x) < 2.6) connect(a, b);
  }
  // 先處理相鄰限制最多的滑座，沿已排定的鄰接關係往外排。
  const order = [], done = new Set(), pending = [...spec];
  const priority = a => a.near.filter(i => done.has(i)).length * spec.length + a.near.length;
  while (pending.length) {
    pending.sort((a, b) => priority(b) - priority(a));
    const a = pending.shift();
    order.push(a); done.add(a.i);
  }
  for (let attempt = 0; attempt < 128; attempt++) {
    const out = [];
    for (const f of order) {
      const neighbours = f.near.map(j => out[j]).filter(Boolean);
      for (let j = 0; j < 200; j++) {
        const base = 2.90 + .42 * f.dy;
        const a = { ...f, start: rnd() * period, back: 10.65 + rnd() * 2.7, out: base + rnd() * .91, ret: base + rnd() * .98 };
        if (neighbours.some(b => overlaps(a, b))) continue;
        out[f.i] = a; break;
      }
      if (!out[f.i]) break;
    }
    if (!spec.every(f => out[f.i])) continue;
    // 只有行程的起點與終點會改變運動件數，直接檢查全部分界，包含跨循環的區間。
    const events = out.flatMap(a => intervals(a).flatMap(([x, s]) => [x, wrap(x + s)]));
    if (events.every(t => {
      const count = out.filter(a => active(a, t + .000001)).length;
      return count >= 4 && count <= out.length - 4;
    })) return out;
  }
  throw new Error('扶壁安裝位置有變，請重新檢查相鄰行程。');
}
