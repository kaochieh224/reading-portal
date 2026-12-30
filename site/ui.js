import * as A from './art.js';
const $ = id => document.getElementById(id), esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const LIB = 'https://webopac.usc.edu.tw/webopac/Zhcx.aspx', KN = { b: '書', f: '電影', d: '紀錄片' };
const SITES = [['books.com.tw', '博客來'], ['ibook', 'ibook'], ['threads', 'Threads'], ['instagram', 'Instagram'], ['letterboxd', 'Letterboxd'], ['netflix', 'Netflix'], ['bilibili', 'bilibili'], ['giloo', 'Giloo 紀實影音'], ['youtu', 'YouTube']];
const site = u => { try { const h = new URL(u).hostname; return SITES.find(s => h.includes(s[0]))?.[1] || h.replace(/^www\./, ''); } catch { return '連結'; } };
export const genreName = c => c.replace(/^Animation$/, '動畫').replace(/^Asian film$/, '亞洲電影').replace(/^Design fiction$/, '設計虛構').replace(/^Visual Design$/, '視覺設計').replace(/ [A-Za-z][A-Za-z -]*$/, '');

export function initUI({ RM }) {
  let D, H = {}, hits = [], hi = 0, lockN = false, sel = null, filt = 'b', toastT, lastFocus;
  async function paint(c) { 
    const o = D.by.get(c.dataset.p), g = c.getContext('2d'), w = c.width, h = c.height;
    o.k === 'b' ? A.drawCover(g, 0, 0, w, h, o) : A.drawPoster(g, 0, 0, w, h, o);
  }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); paint(e.target); } }), { rootMargin: '300px' });
  const card = (o, why) => `<button class="card" data-go="${o.id}"><canvas width="230" height="${o.k === 'b' ? 322 : 340}" data-p="${o.id}"></canvas><span>${esc(o.k === 'f' ? A.splitFilm(o.t)[0] || o.t : A.mainTitle(o.t))}</span>${why ? `<small>${esc(why)}</small>` : ''}</button>`;
  const watch = root => root.querySelectorAll('canvas[data-p]').forEach(c => io.observe(c));

  function related(o) { // 共同主題最多者優先，再補同類
    const score = x => (x.th || []).filter(t => (o.th || []).includes(t)), r = x => A.hash(o.id + x.id) / 4294967296;
    const get = (arr, n, fb) => { const s = arr.filter(x => x.id !== o.id).map(x => { const c = score(x), same = o.a && x.a === o.a; return { x, why: same ? '同作者' : c.length ? D.THEMES[c[0]] : fb(x) ? '同類：' + (x.k === 'f' ? genreName(x.c) : x.c) : '', v: (same ? 5 : 0) + c.length * 2 + (x.c === o.c ? .6 : 0) + r(x) * .8 }; }).filter(q => q.why); s.sort((a, b) => b.v - a.v); return s.slice(0, n); };
    const same = x => x.c === o.c && x.c !== '未分類';
    return { read: get(D.books, 6, same), watch: get(D.films, 4, same).concat(get(D.docs, 2, same)).sort((a, b) => b.v - a.v).slice(0, 6) };
  }
  let MG = null; const acts = o => { const r = [], add = (ch, l, v, href, copy) => r.push({ ch, l, v, href, copy }); if (o.k === 'b') { add('借', '借閱', '實踐大學圖書館', LIB, A.mainTitle(o.t)); if (o.buy) add('購', '購買', site(o.buy), o.buy); if (o.src) add('源', '出處', site(o.src), o.src); } else if (o.url) add('觀', '觀看', site(o.url), o.url); return r; };
  const act = (l, v, sub, href, copy) => `<a class="act" href="${esc(href)}" target="_blank" rel="noopener"${copy ? ` data-copy="${esc(copy)}"` : ''}><b>${l}</b><span>${esc(v)}${sub ? `<small>${esc(sub)}</small>` : ''}</span><i aria-hidden="true">↗</i></a>`;
  function show(o, sym) {
    sel = o; const rel = related(o), [zh, en] = o.k === 'f' ? A.splitFilm(o.t) : [o.t, ''], c = o.k === 'f' ? genreName(o.c) : o.c;
    if (MG) { const mix = []; for (let i = 0; i < 6; i++) { if (rel.watch[i]) mix.push(rel.watch[i]); if (rel.read[i]) mix.push(rel.read[i]); } MG.detail(o, { meta: KN[o.k] + (o.k === 'd' || c === '未分類' ? '' : '　' + c), title: zh || en, en: zh && en ? en : '', sym, acts: acts(o), rel: mix.slice(0, 7) }); document.body.classList.add('sel'); document.title = (zh || en) + '｜高捷的視閱清單'; return rel.read.slice(0, 4).concat(rel.watch.slice(0, 3)).map(q => q.x); }
    let h = `<div class="meta">${KN[o.k]}${o.k === 'd' || c === '未分類' ? '' : '　' + esc(c)}</div><h2>${esc(zh || en)}${zh && en ? `<span lang="en">${esc(en)}</span>` : ''}${o.a ? `<span>${esc(o.a)}</span>` : ''}</h2>${sym ? `<p class="sym"><b>${esc(sym.o)}</b>${esc(sym.y)}</p>` : ''}<div class="acts">`;
    if (o.k === 'b') { h += act('借閱', '實踐大學圖書館', '書名已複製，開啟後貼上查詢', LIB, A.mainTitle(o.t)); if (o.buy) h += act('購買', site(o.buy), /search/.test(o.buy) ? '以書名搜尋' : '商品頁', o.buy); if (o.src) h += act('出處', site(o.src) + ' 貼文', '推薦這本書的原文', o.src); }
    else if (o.url) h += act('觀看', site(o.url), o.k === 'f' ? '片頁，可查上架平台' : '播放頁', o.url);
    h += '</div>'; if (rel.read.length) h += `<h3>相關閱讀</h3><div class="rel">${rel.read.map(q => card(q.x, q.why)).join('')}</div>`; if (rel.watch.length) h += `<h3>相關觀看</h3><div class="rel">${rel.watch.map(q => card(q.x, q.why)).join('')}</div>`;
    $('pbody').innerHTML = h; $('panel').scrollTop = 0; watch($('pbody')); if (!document.body.classList.contains('sel')) lastFocus = document.activeElement; document.body.classList.add('sel'); document.title = (zh || en) + '｜高捷的視閱清單'; return rel.read.slice(0, 4).concat(rel.watch.slice(0, 3)).map(q => q.x);
  }
  function hide() { sel = null; MG?.end(); document.body.classList.remove('sel'); document.title = '高捷的視閱清單'; lastFocus?.focus?.({ preventScroll: true }); }
  const lock = v => { lockN = v; document.body.classList.toggle('locked', v || !$('list').hidden); };
  const toast = m => { $('toast').textContent = m; $('toast').classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => $('toast').classList.remove('on'), 3200); };

  /* 搜尋 */
  const norm = s => s.toLowerCase().replace(/[\s：:，,。．.・‧'’!！?？\-—]/g, '');
  const draw = () => { const v = $('q').value.trim(); $('res').innerHTML = hits.length ? hits.map((o, i) => `<button role="option" class="${i === hi ? 'hi' : ''}" data-go="${o.id}"><span>${esc(o.t)}</span><small>${KN[o.k]}</small></button>`).join('') : '<p>清單裡沒有這一項</p>'; $('res').classList.toggle('on', !!v); $('res').querySelector('.hi')?.scrollIntoView({ block: 'nearest' }); };
  $('q').addEventListener('input', () => { const v = norm($('q').value); hits = v ? D.ITEMS.map(o => [norm(o.t).indexOf(v), norm(o.a || '').indexOf(v), o]).filter(q => q[0] >= 0 || q[1] >= 0).sort((a, b) => (a[0] < 0 ? 99 : a[0]) - (b[0] < 0 ? 99 : b[0])).slice(0, 14).map(q => q[2]) : []; hi = 0; draw(); });
  $('q').addEventListener('keydown', e => { if (e.isComposing) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); hi = Math.max(0, Math.min(hits.length - 1, hi + (e.key === 'ArrowDown' ? 1 : -1))); draw(); } else if (e.key === 'Enter' && hits[hi]) pick(hits[hi].id); else if (e.key === 'Escape') { e.stopPropagation(); $('res').classList.remove('on'); $('q').blur(); } });
  $('q').addEventListener('focus', () => { if ($('q').value.trim()) draw(); });
  function pick(id) { $('res').classList.remove('on'); $('q').blur(); if (H.select) { closeList(); H.select(id); } else show(D.by.get(id)); }
  document.addEventListener('click', e => {
    const c = e.target.closest('[data-copy]'); if (c) (navigator.clipboard?.writeText(c.dataset.copy) || Promise.reject()).then(() => toast('已複製「' + c.dataset.copy + '」，貼到館藏查詢即可'), () => toast('請在館藏查詢輸入「' + c.dataset.copy + '」'));
    const g = e.target.closest('[data-go]'); if (g) pick(g.dataset.go); if (!e.target.closest('#sbox')) $('res').classList.remove('on');
  });

  /* 清單 */
  function buildList() {
    const src = { b: D.books, f: D.films, d: D.docs }[filt], cs = [...new Set(src.map(o => o.c))].sort((a, b) => (a === '未分類') - (b === '未分類') || src.filter(o => o.c === b).length - src.filter(o => o.c === a).length);
    $('lf').innerHTML = [['b', D.books], ['f', D.films], ['d', D.docs]].map(([k, a]) => `<button data-f="${k}" class="${k === filt ? 'on' : ''}" aria-pressed="${k === filt}">${KN[k]} ${a.length}</button>`).join('');
    $('lbody').innerHTML = cs.map(c => { const a = src.filter(o => o.c === c); return `<div class="grp"><h3>${esc(filt === 'f' ? genreName(c) : c)}<small>${a.length}</small></h3><div class="grid">${a.map(o => card(o)).join('')}</div></div>`; }).join(''); $('list').scrollTop = 0; watch($('lbody'));
  }
  const openList = () => { if (sel) H.release?.(); buildList(); $('list').hidden = false; document.body.classList.add('locked'); $('lx').focus(); };
  const closeList = () => { if ($('list').hidden) return; $('list').hidden = true; $('lbody').innerHTML = ''; document.body.classList.toggle('locked', lockN); };
  $('lbtn').onclick = openList; $('lx').onclick = closeList; $('lf').onclick = e => { const b = e.target.closest('button'); if (b) { filt = b.dataset.f; buildList(); } };
  $('px').onclick = () => H.release ? H.release() : hide(); $('ch').onclick = e => { const b = e.target.closest('button'); if (b) H.go?.(b.dataset.c); };
  addEventListener('keydown', e => { if (e.key !== 'Escape') return; if (!$('list').hidden) closeList(); else if (sel && !MG) H.release ? H.release() : hide(); });

  /* 世界選單 */
  let W0 = [], here = 0; const READY = new Set([0]);
  const drawW = () => { $('wl').innerHTML = [['入口', '沙漠中的金字塔，全部作品都在塔內'], ...W0].map(([n, d], i) => `<button data-w="${i}" ${READY.has(i) ? '' : 'disabled'} class="${i === here ? 'on' : ''}"><i>${i || ''}</i><b>${esc(n)}</b><span>${esc(d)}</span><small>${i === here ? '目前在這裡' : READY.has(i) ? `${i ? D.ITEMS.filter(o => o.w === i).length + ' 件' : ''}` : '建造中'}</small></button>`).join(''); };
  const openW = v => { if (v) { drawW(); $('worlds').hidden = false; $('wl').querySelector('button:not([disabled]):not(.on)')?.focus(); } else $('worlds').hidden = true; };
  $('wbtn').onclick = () => openW($('worlds').hidden); $('wx').onclick = () => openW(false); $('wl').onclick = e => { const b = e.target.closest('button'); if (!b || b.disabled) return; openW(false); if (+b.dataset.w !== here) H.travel?.(+b.dataset.w); }; $('skip').onclick = () => H.skip?.();
  addEventListener('keydown', e => { if (e.key !== 'Escape') return; if (!$('worlds').hidden) openW(false); else if (document.body.classList.contains('warp')) H.skip?.(); });

  let hudK = '', tipO = null, wK = '';
  return window.__ui = {
    canvas: $('gl'), show, hide, lock, locked: () => lockN || !$('list').hidden, on: h => H = h,
    progress(p, t) { $('lb').firstChild.style.width = p * 100 + '%'; if (t) $('lt').textContent = t; }, ready() { document.body.classList.remove('loading'); },
    worlds(a) { a.forEach(n => READY.add(+n)); },
    world(i) { here = i; MG?.world(i); hudK = wK = ''; document.body.classList.toggle('w8', !!i); document.body.classList.toggle('intro', !i); $('sec').classList.remove('on'); $('sec').innerHTML = ''; $('wn').innerHTML = i ? `<b>${esc(W0[i - 1][0])}</b><span>${esc(W0[i - 1][1])}</span>` : ''; $('ch').querySelectorAll('button').forEach(b => b.classList.toggle('on', !i && b.dataset.c === 'intro')); },
    hudW(lv, s) { const k = (lv || '') + !!s; if (k === wK) return; wK = k; document.body.classList.toggle('arr', !lv && !s); if (lv) $('sec').innerHTML = `<span>${esc(W0[here - 1][0])}</span><span>${lv}</span>`; $('sec').classList.toggle('on', !!lv); },
    warp(v) { document.body.classList.toggle('warp', v); }, busy(t) { $('busy').textContent = t || ''; $('busy').classList.toggle('on', !!t); }, fade(v) { document.body.classList.toggle('fade', v); }, toast, data: () => ({ ...D, WORLDS: W0 }), split: t => A.splitFilm(t), genre: genreName, selected: () => !!sel, atIntro: () => document.body.classList.contains('intro'), select: id => H.select?.(id), release: () => H.release?.(), go: c => H.go?.(c), travel: n => H.travel?.(n), canSelect: id => H.can?.(id), attach(m) { MG = m; m.world(here); },
    setData(d) { D = d; W0 = d.WORLDS || []; D.by = new Map(d.ITEMS.map(o => [o.id, o])); $('count').textContent = `${d.books.length} 本書　${d.films.length} 部電影　${d.docs.length} 部紀錄片`; },
    noWebGL() { document.body.classList.remove('loading'); document.body.classList.add('flat'); openList(); $('lx').hidden = true; toast('這個瀏覽器無法顯示 3D，已改用清單'); },
    tip(o, x, y) { const t = $('tip'); if (o !== tipO) { tipO = o; if (o) t.innerHTML = esc(o.t) + `<small>${KN[o.k] || '世界'}${o.a ? '　' + esc(o.a) : ''}</small>`; t.classList.toggle('on', !!o); } if (o) { const w = t.offsetWidth, h = t.offsetHeight; t.style.transform = `translate(${Math.min(innerWidth - w - 8, x + 16)}px,${Math.min(innerHeight - h - 8, y + 18)}px)`; } },
    hud(u, sec, s, CH) { const c = u < .11 ? 'intro' : u < CH.films - .008 ? 'books' : u < CH.docs - .01 ? 'films' : 'docs', k = c + (sec || '') + !!s; if (k === hudK) return; hudK = k; document.body.classList.toggle('intro', c === 'intro'); $('ch').querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.c === c)); if (sec) $('sec').innerHTML = sec.map(x => `<span>${esc(x)}</span>`).join(''); $('sec').classList.toggle('on', !!sec); },
    panelOffset: () => MG ? (innerWidth > innerHeight * .9 ? [innerWidth * .145, innerHeight * .07] : [0, innerHeight * .17]) : innerWidth > 760 ? [Math.min(404, innerWidth * .5) / 2, 0] : [0, innerHeight * .26]
  };
}
