// 平面圖稿：封面、書背、電影畫格、彩繪玻璃、石材木紋。全部以 canvas 程式繪製。
export const hash = s => { let h = 2166136261; for (const c of String(s)) h = Math.imul(h ^ c.codePointAt(0), 16777619); return h >>> 0; };
export const rng = s => { s = s >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
export const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const SANS = '"Noto Sans TC",sans-serif', SERIF = '"Noto Serif TC",serif';

// 每類的布面、墨色、重點色
export const CAT = {
  '設計': { sw: '#d4101a', cloth: ['#d4101a', '#f1efe9', '#171717', '#e8e4da'], glass: [1, .16, .12] },
  '藝術與美學': { sw: '#e8a81e', cloth: ['#e8a81e', '#f3ead2', '#1d3b8f', '#efe2bd'], glass: [1, .66, .12] },
  '人文社科': { sw: '#2f62d9', cloth: ['#1f3f9c', '#e9edf5', '#d8dfec', '#16265a'], glass: [.16, .38, 1] },
  '文學小說': { sw: '#e2607c', cloth: ['#8f1f3a', '#f3dfe0', '#e2607c', '#2b2230'], glass: [1, .25, .42] },
  '自我成長與人生': { sw: '#1f9d74', cloth: ['#17694f', '#e4efe6', '#8fc7a5', '#f1ecd9'], glass: [.1, .85, .5] },
  '創作與職涯': { sw: '#8a56d6', cloth: ['#4e2f8c', '#ece6f5', '#b79be8', '#f0c84b'], glass: [.52, .28, 1] },
  '設計與藝術紀錄片': { sw: '#1a9bb0', cloth: ['#0f5a68'], glass: [.2, .75, .85] }
};
const lum = h => { const n = parseInt(h.slice(1), 16); return (.299 * (n >> 16) + .587 * (n >> 8 & 255) + .114 * (n & 255)) / 255; };
export const mainTitle = t => (t.split(/[：:（(｜]|——|—/)[0].trim() || t);
const NOEND = /[，。、．！？）」』：；…]/;
export function wrap(g, txt, w, max) {
  const out = []; let line = '';
  for (const tk of txt.match(/[A-Za-z0-9.'’&\-]+|\s+|./gu) || []) {
    if (line && g.measureText(line + tk).width > w && !NOEND.test(tk)) { out.push(line.trim()); line = tk.trim() ? tk : ''; } else line += tk;
  }
  if (line.trim()) out.push(line.trim());
  if (out.length > max) { out.length = max; let l = out[max - 1]; while (l && g.measureText(l + '…').width > w) l = l.slice(0, -1); out[max - 1] = l + '…'; }
  return out;
}
const HX = (r, g, b) => '#' + [r, g, b].map(v => Math.round(Math.max(0, Math.min(1, v)) * 255).toString(16).padStart(2, '0')).join('');
function aged(hex, k) { // 舊布：降彩度、壓暗、往土色靠
  let c = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255); const l = c[0] * .3 + c[1] * .59 + c[2] * .11, L = .17 + .20 * k; c = c.map((v, i) => { v = (l + (v - l) * .74) * L / Math.max(l, .06); return v * .92 + [.24, .16, .10][i] * .08; }); return HX(...c);
}
export function plainCloth(i) { const P = ['#3a1f1a', '#2a2b22', '#1f2630', '#43301e', '#2c2320', '#4a3a28', '#231d22', '#38301f']; return aged(P[i % 8], .15 + .5 * ((i * 37 % 24) / 24)); }
export function drawPlain(g, x, y, w, h, bg, spine, i) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); g.fillStyle = bg; g.fillRect(0, 0, w, h); if (spine) { g.fillStyle = '#8a6a3a'; const k = i % 5; if (k < 4) for (const v of [.10, .13, .84, .87].slice(0, k + 1)) g.fillRect(0, h * v, w, h * .004); if (k === 2) g.fillRect(w * .25, h * .24, w * .5, h * .10); } else { g.strokeStyle = '#00000040'; g.lineWidth = w * .008; g.strokeRect(w * .06, w * .06, w * .88, h - w * .12); } g.restore(); }
export function coverStyle(b) {
  const r = rng(hash(b.t)), p = CAT[b.c].cloth, raw = p[Math.floor(r() * p.length)], iv = rng(hash(b.t + 'iv'))(); if (iv > .90) return { bg: '#a8967a', ink: '#33231a', ac: '#7a2a22', k: Math.floor(r() * 10), r }; const bg = aged(raw, rng(hash(b.t + 'k'))()), gold = iv < .72 ? '#d8b069' : '#d9cfb8'; return { bg, ink: gold, ac: gold, k: Math.floor(r() * 10), r };
}
export function drawCover(g, x, y, w, h, b) {
  // 素布書衣：只有燙印書名，不放書封圖像
  const { bg, ink } = coverStyle(b), u = w / 100, m = 11 * u, r = rng(hash(b.t + 'cl')); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = ink; g.textBaseline = 'alphabetic'; g.textAlign = 'left'; const t = mainTitle(b.t), n = [...t].length; let fs = (n < 5 ? 19 : n < 9 ? 15 : n < 18 ? 11.5 : 9) * u; g.font = `700 ${fs}px ${SANS}`; const L = wrap(g, t, w - 2 * m, 5), low = r() < .4; let Y = low ? h - m * 1.6 - (L.length - 1) * fs * 1.3 : m + fs * 1.05;
  L.forEach(l => { g.fillText(l, m, Y); Y += fs * 1.3; }); g.fillRect(m, low ? h - m : h - m, w - 2 * m, Math.max(.7, .7 * u)); if (b.a && !low) { g.font = `400 ${5.2 * u}px ${SANS}`; g.fillText([...b.a].slice(0, 14).join(''), m, h - m - 4 * u); } g.restore();
}
export function drawSpine(g, x, y, w, h, b, over) {
  let { bg, ink, ac } = coverStyle(b); const t = mainTitle(b.t); if (over) { bg = over; ink = lum(bg) < .55 ? '#f6f2e8' : '#171717'; ac = ink; }
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = ac; for (const v of [.045, .058, .915, .928]) g.fillRect(0, h * v, w, h * .005); g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle';
  const latin = (t.match(/[ -~]/g) || []).length > t.length * .6, avail = h * .76;
  if (latin) { g.translate(w / 2, h * .48); g.rotate(Math.PI / 2); let s = w * .5; do { g.font = `700 ${s}px ${SANS}`; s -= 1; } while (g.measureText(t).width > avail && s > 8); g.fillText(t, 0, 0); }
  else { let ch = [...t.replace(/\s+/g, '')]; const s = Math.min(w * .62, avail / Math.min(ch.length, 15)); const n = Math.floor(avail / s); if (ch.length > n) ch = ch.slice(0, n - 1).concat('︙'); g.font = `700 ${s * .9}px ${SANS}`; const y0 = h * .105 + s / 2; ch.forEach((c, i) => { if (/[，。、．！？]/.test(c)) g.fillText(c, w / 2 + s * .35, y0 + (i - .35) * s); else g.fillText(c, w / 2, y0 + i * s); }); }
  g.restore();
}
export const splitFilm = t => { const i = t.search(/[\u3400-\u9fff]/); if (i < 0) return ['', t]; if (i === 0) return [t, '']; let j = i; while (j > 0 && /[^\s]/.test(t[j - 1])) j--; return [t.slice(j).trim(), t.slice(0, j).trim()]; };
const FP = [['#0d1b2e', '#29527a', '#f0a25a'], ['#1b0f16', '#7a2234', '#f3c07a'], ['#0c1a17', '#1f6a58', '#e9e0b4'], ['#17131f', '#5a4490', '#f2a7b5'], ['#1c1610', '#8a5a24', '#f7dc9a'], ['#0a1418', '#2b7f96', '#e4f1ec'], ['#141414', '#5c5c5c', '#e8e8e8'], ['#190c0a', '#a83a1c', '#ffd08a']];
export function drawFrame(g, x, y, w, h, o, big) {
  // 片名字卡：底片的曝光漸層加片名，不放海報
  const r = rng(hash(o.t)), p = FP[Math.floor(r() * FP.length)]; g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); const a = r() * 6.28, q = g.createLinearGradient(w * (.5 + .6 * Math.cos(a)), h * (.5 + .6 * Math.sin(a)), w * (.5 - .6 * Math.cos(a)), h * (.5 - .6 * Math.sin(a))); q.addColorStop(0, p[0]); q.addColorStop(.62, p[1]); q.addColorStop(1, p[0]); g.fillStyle = q; g.fillRect(0, 0, w, h);
  const [zh, en] = splitFilm(o.t), t = zh || en; g.fillStyle = '#f7f2e6'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; const n = [...t].length; let fs = h * (n < 5 ? .23 : n < 9 ? .17 : n < 20 ? .125 : .10); if (n < 9) fs = Math.min(fs, w * .84 / n * (zh ? 1 : 1.5)); g.font = `700 ${fs}px ${SANS}`; const L = wrap(g, t, w * .86, 3), S = zh && en ? fs * .9 : 0; let Y = h / 2 - ((L.length - 1) * fs * 1.25 + S) / 2 + fs * .35; L.forEach(l => { g.fillText(l, w / 2, Y); Y += fs * 1.25; });
  if (S) { let es = Math.max(h * .062, 7); g.font = `400 ${es}px ${SANS}`; g.fillStyle = '#f7f2e6cc'; const e = wrap(g, en, w * .86, 1)[0]; g.fillText(e, w / 2, Y - fs * .15); } g.restore();
}
export function glassTile(S = 1024) {
  // 幾何彩繪玻璃：8×8 模組，四分圓、三角與長方，鉛條分隔
  const c = canvas(S, S), g = c.getContext('2d'), r = rng(52), n = 8, q = S / n, P = ['#1f49d6', '#d4101a', '#f0b323', '#e9efe9', '#12806a', '#f06a3c', '#2b1f78', '#9fc6ee', '#f7e6b0'];
  const pick = () => P[Math.floor(r() ** 1.25 * P.length)]; g.lineCap = 'round';
  const cell = (path, col) => { g.beginPath(); path(); g.closePath(); g.fillStyle = col; g.fill(); g.globalAlpha = .18; g.fillStyle = r() < .5 ? '#fff' : '#000'; g.fill(); g.globalAlpha = 1; g.strokeStyle = '#030303'; g.lineWidth = S / 128; g.stroke(); };
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const x = i * q, y = j * q, t = Math.floor(r() * 6), a = Math.floor(r() * 4), C = [[x, y, 0], [x + q, y, Math.PI / 2], [x + q, y + q, Math.PI], [x, y + q, -Math.PI / 2]][a];
    cell(() => g.rect(x, y, q, q), pick());
    if (t < 3) for (const k of [1, .68, .36].slice(0, 1 + Math.floor(r() * 3))) cell(() => { g.moveTo(C[0], C[1]); g.arc(C[0], C[1], q * k, C[2], C[2] + Math.PI / 2); }, pick());
    else if (t === 3) cell(() => { g.moveTo(x, y); g.lineTo(x + q, y + q); g.lineTo(a % 2 ? x : x + q, a % 2 ? y + q : y); }, pick());
    else if (t === 4) for (let k = 0; k < 4; k++) cell(() => a % 2 ? g.rect(x + k * q / 4, y, q / 4, q) : g.rect(x, y + k * q / 4, q, q / 4), pick());
  }
  const im = g.getImageData(0, 0, S, S), d = im.data; for (let i = 0; i < d.length; i += 4) { const k = .9 + .2 * Math.random(); d[i] *= k; d[i + 1] *= k; d[i + 2] *= k; } g.putImageData(im, 0, 0); return c;
}
function noise(S, seed) {
  // 可連續拼貼的多八度雜訊
  const r = rng(seed), out = new Float32Array(S * S); let amp = 1, tot = 0;
  for (let f = 4; f <= 128; f *= 2, amp *= .55) { const L = new Float32Array(f * f).map(() => r()); tot += amp; for (let y = 0; y < S; y++) { const v = y / S * f, j = v | 0, fy = v - j, sy = fy * fy * (3 - 2 * fy); for (let x = 0; x < S; x++) { const u = x / S * f, i = u | 0, fx = u - i, s = fx * fx * (3 - 2 * fx), a = L[j * f + i], b = L[j * f + (i + 1) % f], c = L[(j + 1) % f * f + i], d = L[(j + 1) % f * f + (i + 1) % f]; out[y * S + x] += amp * ((a + (b - a) * s) * (1 - sy) + (c + (d - c) * s) * sy); } } }
  return out.map(v => v / tot);
}
export function surfaces(S = 512) {
  // R：大理石明度，G：木紋，B：細節粗糙，A：不用
  const a = noise(S, 5), b = noise(S, 9), c = canvas(S, S), g = c.getContext('2d'), im = g.createImageData(S, S), d = im.data;
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const i = y * S + x, n = a[i], m = b[i];
    const v1 = Math.abs(Math.sin((x / S * 2 + y / S * 1) * Math.PI * 2 + (n - .5) * 13)), v2 = Math.abs(Math.sin((x / S - y / S * 2) * Math.PI * 2 + (m - .5) * 17));
    const vein = Math.exp(-v1 * 26) * (.35 + n * .6) + Math.exp(-v2 * 40) * .28 * m, mar = 235 - vein * 120 - (m - .5) * 60;
    const wood = 150 + 70 * Math.sin((x / S * 16 + (a[(y >> 3) * S + x] - .5) * 7) * Math.PI * 2) * .55 + (b[(y >> 4) * S + x] - .5) * 160;
    d[i * 4] = mar; d[i * 4 + 1] = wood; d[i * 4 + 2] = (n * .5 + m * .5) * 255; d[i * 4 + 3] = 255; }
  g.putImageData(im, 0, 0); return c;
}
export function drawPages(b, rel, side, cover, hi) {
  // 翻開後的左右頁：左頁貼書封與書名，右頁是接著讀、接著看
  const W = 720, H = 1040, c = canvas(W, H), g = c.getContext('2d'); g.fillStyle = '#f3eee1'; g.fillRect(0, 0, W, H);
  g.fillStyle = '#171717'; g.textBaseline = 'alphabetic';
  if (side === 'L') { // 左頁：書名、作者、類別，不放書封
    const t = b.k === 'b' ? mainTitle(b.t) : b.t, n = [...t].length, s = n < 7 ? 92 : n < 16 ? 66 : 48; g.font = `700 ${s}px ${SANS}`; let y = 90 + s; wrap(g, t, W - 140, 6).forEach(l => { g.fillText(l, 70, y); y += s * 1.32; });
    if (b.a) { g.font = `400 32px ${SANS}`; g.fillText(b.a, 70, y + 26); } g.fillRect(70, H - 128, W - 140, 2); g.font = `500 28px ${SANS}`; g.fillText(b.c, 70, H - 78); }
  else { // 每一列都是連結：rows 記錄點擊範圍，hi 是指到的那一列
    g.font = `700 34px ${SANS}`; g.fillText('接著讀、接著看', 70, 120); g.fillRect(70, 146, W - 140, 2); let y = 206; c.rows = [];
    for (const x of rel.slice(0, 7)) { const on = x.id === hi; g.font = `500 31px ${SANS}`; const L = wrap(g, x.t, W - 310, 2), y0 = y - 47, y1 = y + (L.length - 1) * 42 + 33;
      if (on) { g.fillStyle = '#d4101a'; g.fillRect(48, y0, W - 96, y1 - y0); } g.fillStyle = on ? '#fff' : '#171717'; L.forEach((l, i) => g.fillText(l, 180, y + i * 42)); g.fillText('→', W - 106, y);
      g.font = `400 23px ${SANS}`; g.fillStyle = on ? '#fff' : '#6b665c'; g.fillText({ b: '書', f: '電影', d: '紀錄片' }[x.k], 70, y); if (!on) { g.fillStyle = '#d9d2c0'; g.fillRect(70, y1, W - 140, 1); } c.rows.push({ id: x.id, y0: y0 / H, y1: y1 / H }); y += L.length * 42 + 38; }
  }
  const q = g.createLinearGradient(side === 'L' ? W : 0, 0, side === 'L' ? W - 150 : 150, 0); q.addColorStop(0, '#5a4a3055'); q.addColorStop(1, '#5a4a3000'); g.fillStyle = q; g.fillRect(0, 0, W, H); return c;
}
/* ---------- 海報、膠卷格、DVD ---------- */
export function drawPoster(g, x, y, w, h, o) { // DVD 盒面：片名字卡
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); const r = rng(hash(o.t)), p = FP[Math.floor(r() * FP.length)], q = g.createLinearGradient(0, 0, w * .4, h); q.addColorStop(0, p[1]); q.addColorStop(1, p[0]); g.fillStyle = q; g.fillRect(0, 0, w, h);
  const [zh, en] = o.k === 'f' ? splitFilm(o.t) : [o.t, ''], t = zh || en, n = [...t].length, m = w * .09; let fs = w * (n < 5 ? .19 : n < 10 ? .14 : .10); g.fillStyle = '#f7f2e6'; g.textBaseline = 'alphabetic'; g.font = `700 ${fs}px ${SANS}`; let Y = m + fs; wrap(g, t, w - 2 * m, 5).forEach(l => { g.fillText(l, m, Y); Y += fs * 1.28; }); if (zh && en) { g.font = `400 ${w * .052}px ${SANS}`; g.fillStyle = '#f7f2e6c0'; wrap(g, en, w - 2 * m, 3).forEach(l => { g.fillText(l, m, Y); Y += w * .07; }); } g.fillRect(m, h - m, w - 2 * m, Math.max(1, w * .004)); g.restore();
}
export function drawDvdSpine(g, W, H, o, bg = '#111214') {
  g.fillStyle = bg; g.fillRect(0, 0, W, H); g.fillStyle = '#fff'; g.save(); g.translate(W / 2, H * .5); g.rotate(Math.PI / 2); g.textAlign = 'center'; g.textBaseline = 'middle'; let s = W * .52; const t = o.k === 'f' ? splitFilm(o.t).filter(Boolean).join('　') : o.t; do { g.font = `700 ${s}px ${SANS}`; s -= 1; } while (g.measureText(t).width > H * .86 && s > 9); g.fillText(t, 0, 0); g.restore();
}
export function drawDisc(poster, o) {
  const S = 768, c = canvas(S, S), g = c.getContext('2d'); g.fillStyle = '#111'; g.fillRect(0, 0, S, S); const h = poster.width; g.drawImage(poster, 0, (poster.height - h) * .22, poster.width, h, 0, 0, S, S);
  g.strokeStyle = '#d9dbe0'; g.lineWidth = 12; g.beginPath(); g.arc(S / 2, S / 2, S / 2 - 6, 0, 7); g.stroke(); g.lineWidth = 10; g.beginPath(); g.arc(S / 2, S / 2, S * .108, 0, 7); g.stroke(); return c;
}
export function drawInsert(poster) {
  // DVD 內頁：海報滿版
  const W = 700, H = 1000, c = canvas(W, H), g = c.getContext('2d'), k = Math.max(W / poster.width, H / poster.height); g.drawImage(poster, (W - poster.width * k) / 2, (H - poster.height * k) / 2, poster.width * k, poster.height * k); return c;
}
/* 塔頂的彩繪玻璃：中央是官方 Logomark 原檔（只等比縮小），外圈一道鉛框隔開，其餘用七彩玻璃拼滿 */
export const LOGO_K = .40;
export function windowGlass(logo, line, S) {
  const c = canvas(S, S), l = canvas(S, S), g = c.getContext('2d'), h = l.getContext('2d'), R = S / 2, r = rng(77), TAU = Math.PI * 2; g.fillStyle = '#0a090c'; g.beginPath(); g.arc(R, R, R * .998, 0, TAU); g.fill();
  const RG = [[.485, .575, 28], [.575, .70, 28], [.70, .83, 56], [.83, .985, 56]]; h.strokeStyle = '#fff'; h.lineJoin = 'round'; const P = (a, q) => [R + Math.cos(a) * q * R, R + Math.sin(a) * q * R];
  const poly = (pts, hue, lt, wd) => { const m = pts.reduce((s, p) => [s[0] + p[0] / pts.length, s[1] + p[1] / pts.length], [0, 0]), q = g.createRadialGradient(m[0], m[1], 0, m[0], m[1], R * .10); q.addColorStop(0, `hsl(${hue} 88% ${lt + 9}%)`); q.addColorStop(1, `hsl(${hue + 7} 92% ${lt - 7}%)`); [g, h].forEach(x => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.closePath(); }); g.fillStyle = q; g.fill(); h.lineWidth = wd * R; h.stroke(); };
  RG.forEach(([a, b, n], k) => { for (let i = 0; i < n; i++) { const t0 = i / n * TAU, t1 = (i + 1) / n * TAU, tm = (t0 + t1) / 2, w = (t1 - t0) / 2, hue = (tm / TAU * 360 + 360) % 360, H = () => hue + (r() - .5) * 26, L = () => 45 + (r() - .5) * 20, d = b - a, am = a + d * (k % 2 ? .42 : .55);
    if (k === 1 || k === 3) { poly([P(t0, a), P(tm, a), P(t1, a), P(t1, am), P(tm, b), P(t0, am)], H(), L(), .006); poly([P(t0, am), P(tm, b), P(t0, b)], H() + 40, L() + 6, .005); poly([P(t1, am), P(tm, b), P(t1, b)], H() - 40, L() - 4, .005); } // 尖拱花窗
    else { const s = tm + (r() - .5) * w * .8; poly([P(t0, a), P(s, a), P(s + w * .3, b), P(t0, b)], H(), L(), .005); poly([P(s, a), P(t1, a), P(t1, b), P(s + w * .3, b)], H() + 18, L() + 5, .005); } } });
  h.lineWidth = R * .012; RG.forEach(([a]) => { h.beginPath(); h.arc(R, R, a * R, 0, TAU); h.stroke(); }); h.lineWidth = R * .010; for (let i = 0; i < 28; i++) { h.beginPath(); h.moveTo(...P(i / 28 * TAU, .485)); h.lineTo(...P(i / 28 * TAU, .985)); h.stroke(); }
  [g, h].forEach(x => { x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(R, R, R * .455, 0, TAU); x.fill(); x.globalCompositeOperation = 'source-over'; }); g.fillStyle = '#0a090c'; g.beginPath(); g.arc(R, R, R * .47, 0, TAU); g.fill(); h.lineWidth = R * .034; h.beginPath(); h.arc(R, R, R * .468, 0, TAU); h.stroke(); // 鉛框
  const w = S * LOGO_K; g.drawImage(logo, R - w / 2, R - w / 2, w, w); h.drawImage(line, R - w / 2, R - w / 2, w, w); return [c, l];
}
