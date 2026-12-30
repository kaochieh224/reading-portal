// node far6.mjs <site> <sweep.json> [gpu|gl]。固定光學中心，使用網頁上的實例矩陣和投影。
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';

const [site, file, mode = 'gpu'] = process.argv.slice(2);
assert(['gl', 'gpu'].includes(mode));
const { rods } = JSON.parse(fs.readFileSync(file, 'utf8'));
const { stroke, period } = await import(pathToFileURL(path.resolve(site, 'buttress.js')));
const out = path.join(path.dirname(file), 'far-' + mode);
const times = [5, 11], steps = [];
for (const u of [.02, .055]) for (const time of times) {
  const name = 'u' + String(u).slice(1) + '-' + time;
  const js = `
    const a = __p, s = a.st, T = ${time};
    s.open = 1; s.live = false; s.tw = null; s.u = s.uT = ${u}; a.U.t.value = T;
    // 抵消鏡頭呼吸，場景中的其他動畫仍隨時間前進。
    s.mx = s.sx = -Math.sin(T * .37) * .03 / .64;
    s.my = s.sy = Math.sin(T * .5) * .025 / .32;
    a.reset();
    for (let i = 0; i < 48; i++) a.frame(0);
    const cam = a.cam.clone();
    cam.clearViewOffset(); cam.updateMatrixWorld();
    const gate = a.G.gate, part = n => gate.children.find(o => o.name === 'gate:' + n + '-kit');
    const blade = part('blade'), runner = part('runner'), m = cam.matrixWorld.clone();
    const vp = cam.projectionMatrix.clone().multiply(cam.matrixWorldInverse);
    const trace = new window._ThreeFar.Raycaster();
    const candidates = gate.children.filter(o => o.visible && o.isMesh && o.name !== 'gate:grains');
    const point = cam.position.clone(), dir = point.clone();
    const bands = [[3.04, -.385], [6.56, -1.493], [1.2, -.113], [8.94, -2.27]];
    const batch = [], label = '${name}';
    console.log('FARPOSE', label, JSON.stringify([cam.position.toArray(), cam.quaternion.toArray(), cam.fov, vp.elements]));
    for (let i = 0; i < blade.count; i++) {
      blade.getMatrixAt(i, m); m.premultiply(blade.matrixWorld);
      const samples = bands.map(([y, z]) => {
        point.set(0, y, z).applyMatrix4(m);
        trace.set(cam.position, dir.subVectors(point, cam.position).normalize());
        const first = trace.intersectObjects(candidates, false)[0];
        const clear = first?.object === runner && first.instanceId === i && first.point.distanceTo(point) < .01;
        return [...point.toArray(), clear];
      });
      batch.push([i, m.elements.slice(12, 15), samples]);
    }
    // shot.mjs 限制訊息長度和筆數，按畫面分組輸出。
    for (let i = 0; i < batch.length; i += 3) {
      console.log('FARROD', label, JSON.stringify(batch.slice(i, i + 3), (_, x) =>
        typeof x === 'number' ? +x.toFixed(7) : x));
    }
  `;
  // shot.mjs 會立即複製 WebGL 畫布，先載入模組再畫，避免跨幀讀到空畫面。
  steps.push({ n: name, js: "window._ThreeFar ||= await import('three/webgpu');" + js });
}
const shot = path.resolve(process.env.RP_TOOL || 'tool', 'shot.mjs');
const r = spawnSync(process.execPath, [shot, out], { timeout: 240000, encoding: 'utf8',
  env: { ...process.env, SITE: path.resolve(site), GL: mode === 'gl' ? '1' : '', W: '1920', H: '1080',
    DPR: '1', LOG: '1', RM: '', QS: '&still&q=2', STEPS: JSON.stringify(steps) } });
if (r.error) throw r.error;
const log = r.stdout + r.stderr;
if (r.status || /PAGEERR|GPUERR|Shader Error|TIMEOUT|^EV /m.test(log) ||
    !log.includes(mode === 'gl' ? 'webgl2' : 'webgpu') ||
    steps.some(s => !fs.existsSync(path.join(out, s.n + '.png')))) throw Error(log.slice(-1400));
const poses = [...log.matchAll(/^FARPOSE \S+ (.+)$/gm)].map(m => JSON.parse(m[1]));
const frames = [...log.matchAll(/^FARROD \S+ (.+)$/gm)].flatMap(m => JSON.parse(m[1]));
assert.equal(poses.length, 4);
assert.equal(frames.length, 4 * rods.length);
const csv = ['u,id,band_from_base,visible_both,full_px,pair_px,x5,y5,x11,y11'];
const results = [];
for (const [i, u] of [.02, .055].entries()) {
  const [pos, quat, fov, m] = poses[2 * i];
  assert(m.every((v, j) => Math.abs(v - poses[2 * i + 1][3][j]) < 1e-8));
  function project([x, y, z]) {
    const d = j => m[j] * x + m[j + 4] * y + m[j + 8] * z + m[j + 12];
    return [960 * (1 + d(0) / d(3)), 540 * (1 - d(1) / d(3))];
  }
  const length = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  // 另從每一格出發看十秒，計算鋼箍在畫面上的最大行程。這裡只重算投影。
  const fps = 60, windowSize = 10 * fps, counts = new Uint8Array(period * fps);
  const pixels = rods.map(a => {
    const samples = times.map((t, j) => {
      const [id, p, bands] = frames[(2 * i + j) * rods.length + a.i];
      assert.equal(id, a.i);
      const k = stroke(a, t);
      assert(Math.hypot(p[0] - a.x, p[1] - a.y - k * a.dy, p[2] - a.z - k * a.dz) < .0001);
      return bands;
    });
    const visible = p => p[0] >= 0 && p[0] < 1920 && p[1] >= 0 && p[1] < 1080;
    const band = samples[0].findIndex((_, b) => samples.every(s => s[b][3] && visible(project(s[b]))));
    const b = Math.max(0, band);
    const [first, last] = samples.map(s => project(s[b]));
    const [x, y, z] = samples[0][b], k = stroke(a, times[0]);
    const at = t => project([x, y + (t - k) * a.dy, z + (t - k) * a.dz]);
    const full = length(at(0), at(1)), pair = length(first, last);
    if (band >= 0) {
      // 空間中的直線仍投影成直線，因此只需比較有號距離的極大、極小值。
      const rest = at(0), d = Float64Array.from({ length: counts.length + windowSize }, (_, i) => {
        const f = stroke(a, i / fps);
        return Math.sign(f) * length(rest, at(f));
      });
      for (let i = 0; i < counts.length; i++) {
        let lo = d[i], hi = d[i];
        for (let j = i + 1; j <= i + windowSize; j++) {
          lo = Math.min(lo, d[j]); hi = Math.max(hi, d[j]);
        }
        if (hi - lo >= 12) counts[i]++;
      }
    }
    csv.push([u, a.i + 1, [2, 3, 1, 4][b], +(band >= 0), ...[full, pair, ...first, ...last].map(x => x.toFixed(3))].join(','));
    return { full, pair, visible: band >= 0 };
  });
  const measure = key => ({
    atLeast12: pixels.filter(p => p[key] >= 12).length, atLeast30: pixels.filter(p => p[key] >= 30).length,
    visible12: pixels.filter(p => p.visible && p[key] >= 12).length,
    visible30: pixels.filter(p => p.visible && p[key] >= 30).length,
    maxPx: +Math.max(...pixels.map(p => p[key])).toFixed(3)
  });
  counts.sort();
  const tenSeconds = { fps, windows: counts.length, min12: counts[0], median12: counts[counts.length / 2], max12: counts.at(-1) };
  results.push({ u, pos, quat, fov, times, tenSeconds, visible: pixels.filter(p => p.visible).length, full: measure('full'), pair: measure('pair') });
}
fs.writeFileSync(path.join(out, 'far.csv'), csv.join('\n') + '\n');
fs.writeFileSync(path.join(out, 'far.json'), JSON.stringify(results, null, 2) + '\n');
console.log(results);
assert(results[0].full.visible12 > rods.length / 2 && results[0].full.visible30 > 0);
assert(results[0].pair.visible12 > rods.length / 2 && results[0].pair.visible30 > 0);
