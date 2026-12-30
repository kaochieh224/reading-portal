// 由頁面測試工具帶入 KEY、PAS、heroPose 與 __p，測試過程不改任何網站檔案。
export function sightLines(rods) {
  const { KEY, pose, cam, PAS, heroPose, uNear, REC } = window.__p;
  const V = cam.position.clone(), frame = { p: V.clone(), q: V.clone() };
  const boxes = rods.map(a => a.bounds);
  const margin = 1; // 含游標側移 0.32、上下 0.16、呼吸起伏及近裁面
  const hits = [], ranges = { route: Infinity, passage: Infinity, items: Infinity };
  const check = (kind, id, points) => {
    if (!points.flat().every(Number.isFinite)) throw Error('非數值 ' + id + ' ' + JSON.stringify(points));
    const ext = [0, 1, 2].map(i => [Math.min(...points.map(p => p[i])), Math.max(...points.map(p => p[i]))]);
    for (const [i, box] of boxes.entries()) {
      const gap = Math.hypot(...box.map(([lo, hi], k) => Math.max(0, ext[k][0] - hi, lo - ext[k][1])));
      ranges[kind] = Math.min(ranges[kind], gap);
      if (gap <= margin) hits.push({ kind, id, rod: i + 1, gap });
    }
  };
  // 路徑每段為三次 Hermite。轉成 Bézier 後，整段曲線都在四個控制點的凸包內。
  let spans = 0;
  for (let i = 0; i < KEY.length - 1; i++) {
    const a = KEY[i], b = KEY[i + 1], p = KEY[Math.max(0, i - 1)], n = KEY[Math.min(KEY.length - 1, i + 2)];
    const h = b[0] - a[0];
    const A = a.slice(1, 4), B = b.slice(1, 4), C = [], D = [];
    for (let k = 1; k <= 3; k++) {
      C.push(a[k] + (a === p ? b[k] - a[k] : (b[k] - p[k]) / (b[0] - p[0]) * h) / 3);
      D.push(b[k] - (b === n ? b[k] - a[k] : (n[k] - a[k]) / (n[0] - a[0]) * h) / 3);
    }
    const evalAt = t => A.map((x, j) => x * (1 - t) ** 3 + 3 * C[j] * (1 - t) ** 2 * t + 3 * D[j] * (1 - t) * t * t + B[j] * t ** 3);
    const tangent = t => A.map((x, j) => ((C[j] - x) * (1 - t) ** 2 + 2 * (D[j] - C[j]) * (1 - t) * t + (B[j] - D[j]) * t * t) / 32);
    for (let j = 0; j < 32; j++) {
      const t = j / 32, u = (j + 1) / 32, a0 = evalAt(t), b0 = evalAt(u);
      const v = tangent(t), w = tangent(u);
      const ps = [a0, a0.map((x, k) => x + v[k]), b0.map((x, k) => x - w[k]), b0];
      for (const q of ps) q[1] = Math.max(.6, q[1]);
      pose(a[0] + h * t, frame);
      if (frame.p.distanceTo(V.fromArray(a0)) > .00001) throw Error('動線公式已變更');
      check('route', spans++, ps);
    }
  }
  // 巨廊是獨立場景。額外用三軸最大範圍交叉驗算，並實際走過 10 秒。
  check('passage', 'bounds', [[-.35, 2.85, 0], [.35, 3.15, 0]]);
  for (let i = 0; i <= 600; i++) {
    PAS.tick(i / 60);
    check('passage', i, [PAS.cam.position.toArray()]);
  }
  const count = { b: 0, f: 0, d: 0 };
  for (const [id, r] of REC) {
    const hp = heroPose(r);
    const p = hp.cam.toArray(), target = r.p.toArray();
    pose(r.u ?? uNear(hp.cam), frame);
    const path = frame.p.toArray();
    const back = hp.cam.clone().sub(hp.look).normalize().multiplyScalar(3).add(hp.cam).toArray();
    // 包含原始作品位置、閱讀時主體位置、視線、飛抵及返回動線，使用較保守的整體包圍盒。
    check('items', id, [path, target, hp.p.toArray(), hp.look.toArray(), p, back]);
    count[r.o.k]++;
  }
  return { count, items: REC.size, columns: rods.length, spans, routePairs: spans * rods.length,
    passageSamples: 601, sightPairs: REC.size * rods.length, margin, ranges, hits };
}

// 用離線頁面取得同一份路徑與選取邏輯。只在攔截的回應中匯出幾個區域變數。
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

async function verify(site, file) {
  const root = path.resolve(site);
  const require = createRequire(path.resolve(process.env.RP_TOOL || 'tool', 'shot.mjs'));
  const puppeteer = require('puppeteer-core');
  const three = path.resolve(process.env.NM || path.dirname(require.resolve('three')), process.env.NM ? '.' : '..');
  const browser = await puppeteer.launch({ headless: true,
    executablePath: process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    args: ['--no-sandbox', '--ignore-gpu-blocklist'] });
  try {
    const p = await browser.newPage();
    const mime = { '.js':'text/javascript', '.html':'text/html', '.css':'text/css', '.json':'application/json', '.jpg':'image/jpeg', '.webp':'image/webp' };
    p.on('pageerror', console.error);
    await p.setRequestInterception(true);
    p.on('request', r => {
      const u = new URL(r.url());
      if (u.protocol === 'data:' || u.protocol === 'blob:') return r.continue();
      const lib = u.pathname.match(/\/three@0\.180\.0\/(.*)$/);
      if (!lib && u.origin !== 'https://site.test') return r.abort();
      const dir = lib ? three : root, f = path.resolve(dir, lib ? lib[1] : u.pathname.slice(1));
      if (!f.startsWith(dir + path.sep) || !fs.existsSync(f)) return r.abort();
      const body = f === path.join(root, 'main.js')
        ? fs.readFileSync(f, 'utf8').replace('window.__p = {', 'window.__p = { KEY, PAS, heroPose, uNear,')
        : fs.readFileSync(f);
      return r.respond({ status: 200, headers: { 'Access-Control-Allow-Origin': '*' }, contentType: mime[path.extname(f)], body });
    });
    await p.goto('https://site.test/index.html?webgl&still&q=1', { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => window.__p, { timeout: 60000 });
    const { rods } = JSON.parse(fs.readFileSync(file, 'utf8'));
    const result = await p.evaluate(sightLines, rods);
    fs.writeFileSync(path.join(path.dirname(file), 'clearance.json'), JSON.stringify(result, null, 2) + '\n');
    console.log({ ...result, hits: result.hits.slice(0, 6) });
    if (result.items !== 680 || result.hits.length) throw Error('作品數量或淨空檢查未通過');
  } finally {
    await browser.close();
  }
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) await verify(...process.argv.slice(2));
