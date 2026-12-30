// node motion6.mjs <site> <輸出資料夾>。讀實際 GLB 的矩陣和瀏覽器使用的行程。
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';

const [site, out] = process.argv.slice(2);
const { schedule, active, intervals, stroke, period, strokeMin, strokeMax, travelLimit } = await import(pathToFileURL(path.resolve(site, 'buttress.js')));
const raw = Buffer.from(JSON.parse(fs.readFileSync(path.join(site, 'assets/gate.json'), 'utf8')).glb, 'base64');
const n = raw.readUInt32LE(12), scene = JSON.parse(raw.subarray(20, 20 + n).toString());
const node = scene.nodes.find(o => o.name === 'buttress');
const attrs = node.extensions.EXT_mesh_gpu_instancing.attributes;
function vectors(index, width = 3) {
  const a = scene.accessors[index], b = scene.bufferViews[a.bufferView];
  assert.equal(a.componentType, 5126);
  const start = 28 + n + (b.byteOffset || 0) + (a.byteOffset || 0);
  return Array.from({ length: a.count }, (_, i) => Array.from({ length: width }, (_, j) =>
    raw.readFloatLE(start + i * (b.byteStride || 4 * width) + j * 4)));
}
const rods = schedule(vectors(attrs.TRANSLATION)), scales = vectors(attrs.SCALE);
assert.equal(rods.length, 31);
for (const r of vectors(attrs.ROTATION, 4)) assert(Math.abs(r[3]) > .999999);
const wrap = s => s - period * Math.floor(s / period);
const ends = [...new Set([0, period, ...rods.flatMap(a => intervals(a).flatMap(([x, d]) => [x, wrap(x + d)]))])].sort((a, b) => a - b);
const counts = [], groups = [...new Set(rods.map(r => r.row))];
let syncedRows = 0, neighbours = 0, conflict = 0;
for (const a of rods) neighbours += a.near.filter(i => i > a.i).length;
// 起訖點之間的開區間內，活動集合固定。另算端點，檢查跨週期的停頓。
for (const [i, t] of ends.entries()) {
  for (const x of [t, (t + (ends[i + 1] ?? period)) / 2]) {
    const moving = rods.filter(a => active(a, x));
    counts.push(moving.length);
    for (const a of moving) conflict += a.near.filter(j => j > a.i && active(rods[j], x)).length;
    for (const y of groups) {
      const row = rods.filter(o => o.row === y);
      if (row.length > 1 && row.every(o => active(o, x))) syncedRows++;
    }
  }
}
const amplitude = a => Math.hypot(a.dy, a.dz), axis = a => Math.atan2(a.dy, a.dz);
const fields = [amplitude, axis, a => a.start, a => a.out, a => a.ret, a => a.out / amplitude(a), a => a.back - a.out, a => period - a.back - a.ret];
for (const field of fields) assert.equal(new Set(rods.map(a => field(a).toFixed(6))).size, rods.length);
const signatures = rods.map(a => Array.from({ length: 24 * period }, (_, i) => stroke(a, i / 24).toFixed(6)).join(','));
const unique = new Set(signatures).size;
// 速率上界來自 smootherstep 的最大導數 15/8。含回彈的短段也要落在上界內。
const maxSpeed = Math.max(...rods.flatMap(a => [strokeMax / a.out, (1 - strokeMin) / a.ret].map(k => amplitude(a) * k * 1.875 / .82)));
const checks = { period, strokeMin, strokeMax, maxSpeed, count: rods.length, unique, pairs: rods.length * (rods.length - 1) / 2,
  neighbours, conflict, syncedRows, events: ends.length - 2, minActive: Math.min(...counts), maxActive: Math.max(...counts) };
assert.equal(unique, rods.length);
assert(!conflict && !syncedRows && checks.minActive >= 4 && checks.maxActive <= rods.length - 4);
const box = [0, 1, 2].map(i => {
  const coords = scene.meshes[node.mesh].primitives.flatMap(p => vectors(p.attributes.POSITION).map(v => v[i]));
  return [Math.min(...coords), Math.max(...coords)];
});
for (const a of rods) {
  // 五次多項式的每一小段都單調，使用包含兩端回彈的完整行程。
  assert(Math.abs(stroke(a, a.start + a.out * .82) - strokeMax) < 1e-7);
  assert(Math.abs(stroke(a, a.start + a.back + a.ret * .82) - strokeMin) < 1e-7);
  assert(amplitude(a) * strokeMax < travelLimit);
  a.bounds = [a.x, a.y, a.z].map((pos, i) => {
    const d = [0, a.dy, a.dz][i];
    return box[i].map((x, k) => pos + x * scales[a.i][i] + (k ? Math.max : Math.min)(strokeMin * d, strokeMax * d));
  });
}
fs.mkdirSync(out, { recursive: true });
const lines = ['id,row,x,y,z,dy,dz,axis_deg,stroke,start_s,out_s,hold_s,return_s,rest_s,speed_out,speed_return,neighbours'];
for (const a of rods) {
  const r = amplitude(a);
  const nums = [a.x, a.y, a.z, a.dy, a.dz, axis(a) * 180 / Math.PI, r, a.start, a.out, a.back - a.out, a.ret, period - a.back - a.ret, r / a.out, r / a.ret];
  lines.push([a.i + 1, a.row, ...nums.map(v => v.toFixed(6)), a.near.map(k => k + 1).join('|')].join(','));
}
fs.writeFileSync(path.join(out, 'motion.csv'), lines.join('\n') + '\n');
fs.writeFileSync(path.join(out, 'sweep.json'), JSON.stringify({ checks, rods }, null, 2));
console.log(checks);
