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
export function coverStyle(b) {
  const r = rng(hash(b.t)), p = CAT[b.c].cloth, bg = p[Math.floor(r() * p.length)];
  const dark = lum(bg) < .5; const ink = dark ? '#f6f2e8' : '#171717';
  let ac = p[Math.floor(r() * p.length)]; if (Math.abs(lum(ac) - lum(bg)) < .18) ac = dark ? (CAT[b.c].sw === bg ? '#f6f2e8' : CAT[b.c].sw) : (CAT[b.c].sw === bg ? '#171717' : CAT[b.c].sw);
  if (Math.abs(lum(ac) - lum(bg)) < .12) ac = ink;
  return { bg, ink, ac, k: Math.floor(r() * 10), r };
}
export function drawCover(g, x, y, w, h, b) {
  const { bg, ink, ac, k, r } = coverStyle(b), u = w / 100, m = 9 * u;
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y);
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = ac; g.strokeStyle = ac;
  const t = mainTitle(b.t), chars = [...t]; let top = true; const cx = w * (.35 + r() * .4), H = h;
  if (k === 0) { g.beginPath(); g.arc(cx, H * .70, 34 * u + r() * 12 * u, 0, 7); g.fill(); }
  else if (k === 1) { g.lineWidth = 3.2 * u; for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(w, H, (14 + i * 9) * u, Math.PI, Math.PI * 1.5); g.stroke(); } }
  else if (k === 2) { const n = 7; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.beginPath(); g.arc(m + (i + .5) * (w - 2 * m) / n, H * .46 + (j + .5) * (w - 2 * m) / n * .92, (1 + 4.4 * Math.abs(Math.sin(i * .5 + j * .7 + r() * .3))) * u, 0, 7); g.fill(); } }
  else if (k === 3) { for (let i = 0; i < 11; i++) g.fillRect(m, H * .48 + i * 6.1 * u, (w - 2 * m) * (.2 + .8 * r()), 3 * u); }
  else if (k === 4) { g.save(); g.globalAlpha = .95; g.font = `700 ${92 * u}px ${SANS}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(chars.find(c => /[\u3400-\u9fff]/.test(c)) || chars[0], w * .54, H * .70); g.restore(); }
  else if (k === 5) { g.fillRect(0, H * .5, w, H * .5); }
  else if (k === 6) { g.save(); g.translate(w * .5, H * .7); g.rotate(-.35 + r() * .7); g.fillRect(-26 * u, -26 * u, 52 * u, 52 * u); g.restore(); }
  else if (k === 7) { g.lineWidth = 1.5 * u; for (let i = 0; i < 16; i++) { g.beginPath(); for (let j = 0; j <= 40; j++) { const X = j / 40 * w, Y = H * .52 + i * 3.7 * u + Math.sin(j * .19 + i * .32) * 6 * u * Math.sin(j / 40 * Math.PI); j ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); } }
  else if (k === 8) { g.fillRect(w - 30 * u, 0, 30 * u, H); top = 'v'; }
  else { g.beginPath(); g.moveTo(0, H); g.lineTo(w, H * .42); g.lineTo(w, H); g.fill(); }
  g.fillStyle = ink; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
  if (top === 'v' && chars.length <= 12 && !/[A-Za-z]{3}/.test(t)) { const s = Math.min(17 * u, (H - 2 * m) / chars.length); g.font = `700 ${s * .94}px ${SERIF}`; g.textAlign = 'center'; chars.forEach((c, i) => g.fillText(c, m + s * .5, m + s * (i + .86))); }
  else { let s = chars.length <= 4 ? 21 : chars.length <= 8 ? 17 : chars.length <= 14 ? 13 : 11; g.font = `700 ${s * u}px ${SANS}`; const mw = (top === 'v' ? w - 30 * u - 1.5 * m : w - 2 * m); wrap(g, t, mw, 5).forEach((l, i) => g.fillText(l, m, m + s * u * (.88 + i * 1.2))); }
  const lower = k === 5 ? (lum(ac) < .5 ? '#f6f2e8' : '#171717') : ink; g.fillStyle = lower; g.font = `400 ${4.6 * u}px ${SANS}`; g.textAlign = 'left';
  if (k !== 9 || lum(ac) > .5 === lum(bg) > .5) { if (b.a) g.fillText(b.a, m, H - m * .8); }
  // 布紋
  g.globalAlpha = .05; g.fillStyle = '#000'; for (let i = 0; i < w; i += 2) g.fillRect(i, 0, .8, H); g.globalAlpha = 1; g.restore();
}
export function drawSpine(g, x, y, w, h, b, over) {
  let { bg, ink, ac } = coverStyle(b); const t = mainTitle(b.t); if (over) { bg = over; ink = lum(bg) < .55 ? '#f6f2e8' : '#171717'; ac = ink; }
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.fillStyle = ac; g.fillRect(0, h * .055, w, h * .012); g.fillRect(0, h * .9, w, h * .055); g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle';
  const latin = (t.match(/[ -~]/g) || []).length > t.length * .6, avail = h * .76;
  if (latin) { g.translate(w / 2, h * .48); g.rotate(Math.PI / 2); let s = w * .5; do { g.font = `700 ${s}px ${SANS}`; s -= 1; } while (g.measureText(t).width > avail && s > 8); g.fillText(t, 0, 0); }
  else { let ch = [...t.replace(/\s+/g, '')]; const s = Math.min(w * .62, avail / Math.min(ch.length, 15)); const n = Math.floor(avail / s); if (ch.length > n) ch = ch.slice(0, n - 1).concat('︙'); g.font = `700 ${s * .9}px ${SANS}`; const y0 = h * .105 + s / 2; ch.forEach((c, i) => { if (/[，。、．！？]/.test(c)) g.fillText(c, w / 2 + s * .35, y0 + (i - .35) * s); else g.fillText(c, w / 2, y0 + i * s); }); }
  g.restore();
}
export const splitFilm = t => { const i = t.search(/[\u3400-\u9fff]/); if (i < 0) return ['', t]; if (i === 0) return [t, '']; let j = i; while (j > 0 && /[^\s]/.test(t[j - 1])) j--; return [t.slice(j).trim(), t.slice(0, j).trim()]; };
const FP = [['#0d1b2e', '#29527a', '#f0a25a'], ['#1b0f16', '#7a2234', '#f3c07a'], ['#0c1a17', '#1f6a58', '#e9e0b4'], ['#17131f', '#5a4490', '#f2a7b5'], ['#1c1610', '#8a5a24', '#f7dc9a'], ['#0a1418', '#2b7f96', '#e4f1ec'], ['#141414', '#5c5c5c', '#e8e8e8'], ['#190c0a', '#a83a1c', '#ffd08a']];
export function drawFrame(g, x, y, w, h, o, big) {
  const r = rng(hash(o.t)), p = FP[(hash(o.c) + (r() < .35 ? 1 : 0)) % FP.length], k = Math.floor(r() * 10), [zh, en] = o.k === 'f' ? splitFilm(o.t) : [o.t, ''];
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.translate(x, y);
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, p[0]); gr.addColorStop(.62, p[1]); gr.addColorStop(1, p[0]); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const glow = (X, Y, R, c, a = 1) => { const q = g.createRadialGradient(X, Y, 0, X, Y, R); q.addColorStop(0, c); q.addColorStop(1, c + '00'); g.globalAlpha = a; g.fillStyle = q; g.fillRect(0, 0, w, h); g.globalAlpha = 1; };
  const person = (X, Y, s) => { g.beginPath(); g.arc(X, Y - s * .86, s * .13, 0, 7); g.fill(); g.beginPath(); g.moveTo(X - s * .16, Y - s * .66); g.quadraticCurveTo(X, Y - s * .76, X + s * .16, Y - s * .66); g.lineTo(X + s * .13, Y - s * .3); g.lineTo(X + s * .1, Y); g.lineTo(X - s * .1, Y); g.lineTo(X - s * .13, Y - s * .3); g.fill(); };
  const D = '#07080b', hz = h * (.55 + r() * .12), sx = w * (.25 + r() * .5);
  if (k === 0) { glow(sx, hz - h * .12, h * .75, p[2], .8); g.fillStyle = p[2]; g.beginPath(); g.arc(sx, hz - h * .12, h * .13, 0, 7); g.fill(); g.fillStyle = D; g.fillRect(0, hz, w, h); person(w * (.7 - r() * .4), hz + h * .06, h * .3); }
  else if (k === 1) { glow(w * .5, hz, w * .5, p[2], .5); for (let i = 0; i < 16; i++) { const X = i / 16 * w, H = h * (.18 + r() * .42); g.fillStyle = D; g.fillRect(X, hz + h * .1 - H, w / 15, h); g.fillStyle = p[2]; for (let q = 0; q < 5; q++) if (r() < .5) g.fillRect(X + (1 + Math.floor(r() * 3)) * w / 64, hz + h * .1 - H + h * .04 + q * h * .06, w * .006, h * .022); } }
  else if (k === 2) { g.fillStyle = D; g.fillRect(0, 0, w, h); g.fillStyle = p[1]; g.beginPath(); g.moveTo(w * .42, h * .12); g.lineTo(w * .58, h * .12); g.lineTo(w * .58, h * .66); g.lineTo(w * .78, h); g.lineTo(w * .22, h); g.lineTo(w * .42, h * .66); g.fill(); g.fillStyle = p[2]; g.fillRect(w * .42, h * .12, w * .16, h * .54); g.fillStyle = D; person(w * .5, h * .7, h * .42); }
  else if (k === 3) { glow(w * .5, hz, h * .6, p[2], .7); g.fillStyle = D; g.beginPath(); g.moveTo(0, hz); g.lineTo(w, hz); g.lineTo(w, h); g.lineTo(0, h); g.fill(); g.fillStyle = p[1]; g.beginPath(); g.moveTo(w * .49, hz); g.lineTo(w * .51, hz); g.lineTo(w * .85, h); g.lineTo(w * .15, h); g.fill(); g.fillStyle = p[2]; for (let i = 0; i < 5; i++) { const a = (i / 5) ** 1.8; g.fillRect(w * .5 - w * .004 * (1 + a * 5), hz + a * (h - hz), w * .008 * (1 + a * 5), h * .02 * (1 + a * 5)); } }
  else if (k === 4) { glow(sx, h * .3, h * .6, p[2], .55); g.fillStyle = p[2]; g.beginPath(); g.arc(sx, h * .28, h * .15, 0, 7); g.fill(); g.fillStyle = p[0]; for (let i = 0; i < 7; i++) { g.globalAlpha = .5 + i * .08; g.beginPath(); g.moveTo(0, h); for (let j = 0; j <= 24; j++) g.lineTo(j / 24 * w, hz + i * h * .055 + Math.sin(j * .8 + i * 2 + sx) * h * .012 * (1 + i * .5)); g.lineTo(w, h); g.fill(); } g.globalAlpha = 1; }
  else if (k === 5) { g.fillStyle = p[2]; g.globalAlpha = .75; for (let i = 0; i < 9; i++) { g.beginPath(); const Y = h * (.08 + i * .085); g.moveTo(w * .3, Y); g.lineTo(w * .92, Y - h * .05); g.lineTo(w * .92, Y - h * .005); g.lineTo(w * .3, Y + h * .04); g.fill(); } g.globalAlpha = 1; g.fillStyle = D; person(w * .24, h * .95, h * .8); }
  else if (k === 6) { glow(w * .8, h * .1, w * .6, p[2], .6); g.fillStyle = D; for (let i = 0; i < 8; i++) { g.fillRect(i * w * .11, h - (i + 1) * h * .09, w, h); } person(w * (.11 * 4.5), h - h * .45, h * .28); }
  else if (k === 7) { glow(w * .5, h * .35, h * .8, p[2], .45); g.fillStyle = D; person(w * .38, h * .92, h * .72); person(w * .6, h * .92, h * .66); }
  else if (k === 8) { g.fillStyle = D; g.fillRect(0, 0, w, h); g.fillStyle = p[1]; g.globalAlpha = .8; g.beginPath(); g.moveTo(w * .47, 0); g.lineTo(w * .53, 0); g.lineTo(w * .74, h * .86); g.lineTo(w * .26, h * .86); g.fill(); g.globalAlpha = 1; g.fillStyle = p[2]; g.beginPath(); g.ellipse(w * .5, h * .84, w * .24, h * .07, 0, 0, 7); g.fill(); g.fillStyle = D; person(w * .5, h * .85, h * .42); }
  else { glow(w * .5, hz, w * .45, p[2], .75); g.fillStyle = D; for (let i = 0; i < 17; i++) { const X = r() * w, W = w * (.008 + r() * .03); g.fillRect(X, 0, W, h); } g.fillRect(0, h * .82, w, h); person(sx, h * .84, h * .24); }
  const v = g.createLinearGradient(0, h * .5, 0, h); v.addColorStop(0, '#0000'); v.addColorStop(1, '#000c'); g.fillStyle = v; g.fillRect(0, h * .5, w, h * .5);
  g.globalAlpha = .07; for (let i = 0; i < (big ? 900 : 260); i++) { g.fillStyle = r() < .5 ? '#fff' : '#000'; g.fillRect(r() * w, r() * h, 1.4, 1.4); } g.globalAlpha = 1;
  g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillStyle = '#fffbe9'; g.shadowColor = '#000'; g.shadowBlur = h * .03;
  let Y = h * .925; const a = zh || en, b2 = zh ? en : ''; 
  if (b2) { let s = h * .078; do { g.font = `400 ${s}px ${SANS}`; s *= .95; } while (g.measureText(b2).width > w * .92 && s > h * .05); const l = wrap(g, b2, w * .94, 1); g.fillText(l[0], w / 2, Y); Y -= h * .105; }
  let s = h * .125; g.font = `700 ${s}px ${SANS}`; let L = wrap(g, a, w * .92, 3); if (L.length > 1) { s = h * .105; g.font = `700 ${s}px ${SANS}`; L = wrap(g, a, w * .92, 2); } L.reverse().forEach(l => { g.fillText(l, w / 2, Y); Y -= s * 1.2; });
  g.restore();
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
  if (side === 'L') { const h = 590, w = h * cover.width / cover.height; g.fillStyle = '#0003'; g.fillRect(78, 88, w, h); g.drawImage(cover, 70, 80, w, h); g.fillStyle = '#171717'; const n = [...b.t].length, s = n < 7 ? 70 : n < 16 ? 52 : 40; g.font = `700 ${s}px ${SANS}`; wrap(g, b.t, W - 140, 4).forEach((l, i) => g.fillText(l, 70, 680 + s * 1.15 + i * s * 1.25)); g.font = `400 26px ${SANS}`; g.fillText([b.c, b.a].filter(Boolean).join('　'), 70, H - 62); }
  else { // 每一列都是連結：rows 記錄點擊範圍，hi 是指到的那一列
    g.font = `700 34px ${SANS}`; g.fillText('接著讀、接著看', 70, 120); g.fillRect(70, 146, W - 140, 2); let y = 206; c.rows = [];
    for (const x of rel.slice(0, 7)) { const on = x.id === hi; g.font = `500 31px ${SANS}`; const L = wrap(g, x.t, W - 310, 2), y0 = y - 47, y1 = y + (L.length - 1) * 42 + 33;
      if (on) { g.fillStyle = '#d4101a'; g.fillRect(48, y0, W - 96, y1 - y0); } g.fillStyle = on ? '#fff' : '#171717'; L.forEach((l, i) => g.fillText(l, 180, y + i * 42)); g.fillText('→', W - 106, y);
      g.font = `400 23px ${SANS}`; g.fillStyle = on ? '#fff' : '#6b665c'; g.fillText({ b: '書', f: '電影', d: '紀錄片' }[x.k], 70, y); if (!on) { g.fillStyle = '#d9d2c0'; g.fillRect(70, y1, W - 140, 1); } c.rows.push({ id: x.id, y0: y0 / H, y1: y1 / H }); y += L.length * 42 + 38; }
  }
  const q = g.createLinearGradient(side === 'L' ? W : 0, 0, side === 'L' ? W - 150 : 150, 0); q.addColorStop(0, '#5a4a3055'); q.addColorStop(1, '#5a4a3000'); g.fillStyle = q; g.fillRect(0, 0, W, H); return c;
}
/* ---------- 海報、膠卷格、DVD ---------- */
export function drawPoster(g, x, y, w, h, o) {
  // 查無海報時的替代：放大的畫格加片名
  g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = '#0b0b0d'; g.fillRect(x, y, w, h);
  const c = canvas(640, 360); drawFrame(c.getContext('2d'), 0, 0, 640, 360, { ...o, t: o.t }, true); const s = h * .72 / 250; g.drawImage(c, 320 - w / s / 2, 0, w / s, 250, x, y, w, h * .72);
  const q = g.createLinearGradient(0, y + h * .5, 0, y + h * .74); q.addColorStop(0, '#0b0b0d00'); q.addColorStop(1, '#0b0b0d'); g.fillStyle = q; g.fillRect(x, y + h * .5, w, h * .5);
  const [zh, en] = o.k === 'f' ? splitFilm(o.t) : [o.t, '']; g.fillStyle = '#fff'; g.textBaseline = 'alphabetic'; const m = w * .08; let fs = w * .105, Y = y + h * .76; g.font = `700 ${fs}px ${SANS}`; wrap(g, zh || en, w - 2 * m, 2).forEach(l => { g.fillText(l, x + m, Y); Y += fs * 1.22; });
  if (zh && en) { g.font = `400 ${w * .05}px ${SANS}`; g.fillStyle = '#ffffffb0'; wrap(g, en, w - 2 * m, 2).forEach(l => { g.fillText(l, x + m, Y); Y += w * .068; }); } g.restore();
}
export function drawPosterFrame(g, x, y, w, h, o, im, s) {
  // 膠卷格：海報完整置中，兩側以同一張海報放大壓暗
  const [sx, sy, sw, sh] = s; g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); const bh = sw * h / w; g.filter = `blur(${Math.max(2, w * .02)}px) brightness(.62)`; g.drawImage(im, sx, sy + (sh - bh) * .32, sw, bh, x - w * .04, y - h * .04, w * 1.08, h * 1.08); g.filter = 'none';
  const pw = h * sw / sh; g.shadowColor = '#000'; g.shadowBlur = w * .04; g.fillStyle = '#000'; g.fillRect(x + (w - pw) / 2, y, pw, h); g.shadowBlur = 0; g.drawImage(im, sx, sy, sw, sh, x + (w - pw) / 2, y, pw, h); g.restore();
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
