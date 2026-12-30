// 依驗收目錄的 views.json 重拍 20 個機位。只在測試頁隱藏介面，不改動網站。
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [site, out, mode = 'gl'] = process.argv.slice(2);
if (!out || !['gl', 'gpu'].includes(mode)) throw Error('node views6.mjs <site> <out> [gl|gpu]');
const file = new URL('../../qa/r15/round-1/views.json', import.meta.url);
const { size, time, quality, open, u, frames, dt, views } = JSON.parse(fs.readFileSync(file, 'utf8'));
const steps = views.map(({ image, p, q, fov }) => {
  const n = image.match(/^near-\d+-([a-zA-Z0-9]+)\.jpg$/)[1];
  const js = `
    const a = __p, v = a.cam.position;
    if (!document.getElementById('isolate-camera')) {
      const style = document.createElement('style');
      style.id = 'isolate-camera';
      style.textContent = 'body>*:not(canvas){visibility:hidden!important}';
      document.head.appendChild(style);
    }
    const b = {p:v.clone().set(${p}), q:v.clone().set(${q}), fov:${fov}};
    a.st.tw = {t0:0, d:1e8, a:b, b};
    a.st.u = a.st.uT = ${u}; a.st.open = ${open}; a.U.t.value = ${time};
    a.reset();
    for (let i = 0; i < ${frames}; i++) a.frame(${dt});
  `;
  return { n, js };
});
const shot = path.resolve(process.env.RP_TOOL || 'tool', 'shot.mjs');
const r = spawnSync(process.execPath, [shot, out], {
  encoding: 'utf8', timeout: 240000,
  env: { ...process.env, SITE: path.resolve(site), GL: mode === 'gl' ? '1' : '',
    W: size[0], H: size[1], QS: '&still&q=' + quality, STEPS: JSON.stringify(steps) }
});
if (r.error) throw r.error;
const log = r.stdout + r.stderr;
console.log(log);
const backend = mode === 'gl' ? 'webgl2' : 'webgpu';
if (r.status !== 0 || !log.includes(backend) || /PAGEERR|GPUERR|Shader Error|TIMEOUT|^EV /m.test(log) ||
    (log.match(/^shot /gm) || []).length !== steps.length ||
    steps.some(s => !fs.existsSync(path.join(out, s.n + '.png')))) {
  throw Error('重拍未完成，請核對上方訊息');
}
