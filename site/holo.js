/* 浮空投影：點了作品之後，從物件射出一束光，在旁邊投出一片介面，寫著片名、導演、年份、簡介與象徵物件的意思。
   物件本身不變形、不打開。所有場景共用這一片；要改版面只改 layout()。
   座標單位與 summon.js 相同：畫面高固定是 10。 */
import * as THREE from 'three/webgpu';
import { uniform, texture, uv, vec2, vec3, vec4, float, mix, smoothstep, positionLocal, attribute, fract, abs, max, min, sin, exp, pow, floor, dot, Fn } from 'three/tsl';
import { fit, wrap } from './page.js';

const SERIF = '"Noto Serif TC","Songti TC","PMingLiU",serif', SANS = '"Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif', INK = '#ffffff', DIM = '#cfc6e6', WARM = '#ffcf98', LINE = 'rgba(214,200,255,.42)';

/* 版面。g 為 null 時只量高度。w 是邏輯寬度，k 是字級倍率，tall 是直式手機。回傳高度 */
function layout(g, I, w, k, tall, paint, cut = 9) {
  const P = tall ? 18 : 26, X = P, R = w - P, iw = R - X, serif = f => `700 ${f}px ${SERIF}`, sans = (f, b = 400) => `${b} ${f}px ${SANS}`; let y = P + (tall ? 0 : 2); g.textBaseline = 'alphabetic'; g.textAlign = 'left';
  const put = (s, x, yy, font, c) => { if (!paint) return; g.font = font; g.fillStyle = c; g.fillText(s, x, yy); }, para = (s, f, lh, font, c, max = 9) => { g.font = font; let ls = wrap(g, s, iw); if (ls.length > max) { ls = ls.slice(0, max); ls[max - 1] = ls[max - 1].replace(/.$/u, '…'); } ls.forEach((l, i) => put(l, X, y + f * (.9 + i * lh), font, c)); y += f * lh * ls.length; return ls.length; };
  const f0 = (tall ? 13 : 15) * k; put(I.meta, X, y + f0, sans(f0, 700), WARM); y += f0 * (tall ? 1.5 : 1.75);
  { const F = (tall ? 27 : 40) * k, [f, ls] = fit(g, I.title, iw, F * 3.6, F, F * .6, tall ? 2 : 3, 1.24, serif); ls.forEach((l, i) => put(l, X, y + f * (.98 + i * 1.24), serif(f), INK)); y += f * 1.24 * ls.length; }
  if (I.sub) { y += 3 * k; const f = (tall ? 14 : 16.5) * k; para(I.sub, f, 1.45, sans(f), DIM, tall ? 1 : 2); }
  y += (tall ? 9 : 15) * k; if (paint) { g.fillStyle = LINE; g.fillRect(X, y, iw, 1); } y += (tall ? 9 : 15) * k;
  { const f = (tall ? 14.5 : 17) * k, a = f * .82, n = I.rows.length; if (tall) { let x = X; I.rows.slice(0, 2).forEach(([l, v]) => { g.font = sans(a); const lw = g.measureText(l).width + 7; g.font = sans(f, 700); let t = v; while (t.length > 2 && x + lw + g.measureText(t).width > R) t = t.slice(0, -2) + '…'; if (x + lw + f * 2 > R) return; const vw = g.measureText(t).width; put(l, x, y + f * .95, sans(a), DIM); put(t, x + lw, y + f * .95, sans(f, 700), INK); x += lw + vw + 18; }); if (n) y += f * 1.35; }
    else for (const [l, v] of I.rows) { put(l, X, y + f * .98, sans(a), DIM); g.font = sans(f, 700); const lx = X + f * 3.4, ls = wrap(g, v, R - lx).slice(0, 2); ls.forEach((s, i) => put(s, lx, y + f * (.98 + i * 1.45), sans(f, 700), INK)); y += f * 1.62 * Math.max(1, ls.length * .92); } if (n) y += (tall ? 6 : 11) * k; }
  if (I.text) { const f = (tall ? 15 : 18.5) * k; para(I.text, f, tall ? 1.55 : 1.72, sans(f), INK, tall ? 4 : 7); y += (tall ? 5 : 13) * k; }
  if (I.sym && cut > 0) { const f = (tall ? 13.5 : 15.5) * k; if (tall) para(`${I.sym.o}　${I.sym.y}`, f, 1.5, sans(f), DIM, 1); else { put(I.sym.o, X, y + f, sans(f, 700), WARM); y += f * 1.6; para(I.sym.y, f, 1.62, sans(f), DIM, 4); } }
  return y + P * .8;
}

export function makeHolo({ S, RM, uT, nz }) {
  const cv = document.createElement('canvas'); cv.width = cv.height = 4; const g = cv.getContext('2d'); let tx = null, info = null, key = '', w = 460, h = 400, ver = 0;
  const mk = () => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }; tx = mk(); const T = texture(tx, uv());
  const rv = uniform(0), k = uniform(0), asp = uniform(new THREE.Vector2(460, 400)), dir = uniform(0); // dir：0 由左往右展開，1 由上往下
  const mat = f => { const m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, depthTest: false, toneMapped: false, side: THREE.DoubleSide }); m.colorNode = f.rgb; m.opacityNode = f.a; m.blending = THREE.CustomBlending; m.blendSrc = m.blendSrcAlpha = THREE.OneFactor; m.blendDst = m.blendDstAlpha = THREE.OneMinusSrcAlphaFactor; return m; };
  const hash = p => fract(sin(dot(p, vec2(12.9898, 78.233))).mul(43758.5453));
  const pm = mat(Fn(() => {
    const u = uv().toVar(), d = mix(u.x, u.y.oneMinus(), dir).toVar(), px = u.mul(asp).toVar(), cell = floor(px.div(vec2(11, 7))).toVar(), rn = hash(cell).toVar(), a = smoothstep(0, .13, rv.mul(1.36).sub(d).sub(rn.mul(.22))).toVar(), run = a.mul(a.oneMinus()).mul(4).toVar(); // 一格一格亮起來
    const sh = hash(vec2(floor(px.y.div(5)), floor(uT.mul(18)))).sub(.5).mul(run.mul(.05)).toVar(), q = vec2(u.x.add(sh), u.y).toVar(), ca = run.mul(.006).add(.0007), t = T.sample(q).toVar(), tr = T.sample(q.add(vec2(ca, 0))), tb = T.sample(q.sub(vec2(ca, 0)));
    const ink = vec3(tr.r.mul(tr.a), t.g.mul(t.a), tb.b.mul(tb.a)), scan = sin(px.y.mul(2.0944)).mul(.045).add(.955), e = min(min(px.x, asp.x.sub(px.x)), min(px.y, asp.y.sub(px.y))).toVar(), box = smoothstep(0, 1.2, e), feather = smoothstep(0, 16, e).mul(.35).add(.65);
    const sweep = exp(fract(u.y.add(uT.mul(.07))).sub(.5).mul(9).pow(2).negate()).mul(.022), near = exp(d.mul(-3.2)), grain = nz(px.mul(.011).add(vec2(uT.mul(.31), uT.mul(.17)))).sub(.5).mul(.012);
    const cx = min(px.x, asp.x.sub(px.x)), cy = min(px.y, asp.y.sub(px.y)), corner = smoothstep(26, 24, max(cx, cy)).mul(smoothstep(2.6, 1.4, min(cx, cy))), rim = smoothstep(1.9, .8, e).mul(.16); // 四角的定位記號與極淡的邊
    const body = vec3(.0032, .0026, .0066).add(vec3(.016, .011, .036).mul(near)).add(vec3(.10, .08, .19).mul(sweep)).add(grain.mul(.18)).max(0);
    const c = body.mul(feather).add(ink.mul(scan)).add(vec3(.80, .68, 1.25).mul(corner.mul(.95).add(rim))).add(vec3(.75, .55, 1.4).mul(run.mul(rn.mul(.55).add(.12)))), al = max(float(.78).mul(feather), t.a.mul(.96)); return vec4(c.mul(a).mul(box).mul(k), al.mul(a).mul(box).mul(k)); })());
  const geo = new THREE.PlaneGeometry(1, 1, 20, 1), panel = new THREE.Mesh(geo, pm); panel.renderOrder = 7; panel.visible = false; panel.frustumCulled = false; S.add(panel); { const a = geo.attributes.position; for (let i = 0; i < a.count; i++) a.setZ(i, a.getX(i) ** 2 * .55); } // 微微朝觀看者彎起

  /* 光束：從物件到投影的近側邊與遠側邊各一片 */
  const bg = new THREE.BufferGeometry(), bp = new THREE.Float32BufferAttribute(new Float32Array(18), 3); bp.setUsage(THREE.DynamicDrawUsage); bg.setAttribute('position', bp); bg.setAttribute('b', new THREE.Float32BufferAttribute([0, 0, 1, 1, -1, 1, 1, 1, 1, 0, 0, .4, 1, -1, .4, 1, 1, .4], 3));
  const bk = uniform(0), br = uniform(0), beam = new THREE.Mesh(bg, mat(Fn(() => { const b = attribute('b', 'vec3'), al = max(b.x, .001), ac = b.y.div(al), n = nz(vec2(ac.mul(.55).add(uT.mul(.013)), uT.mul(.02).add(.3))).mul(.7).add(nz(vec2(ac.mul(2.1).sub(uT.mul(.021)), .7)).mul(.5)), f = pow(n, 2.2).mul(1.5).mul(smoothstep(1, .86, abs(ac))).mul(al.oneMinus().mul(.85).add(.15)).mul(smoothstep(0, .05, al)).mul(smoothstep(0, .12, bk.mul(1.12).sub(al))), fl = nz(vec2(uT.mul(1.7), .2)).mul(.25).add(.85); return vec4(vec3(.44, .33, .82).mul(f).mul(fl).mul(b.z).mul(mix(mix(float(.40), float(.16), br.min(1)), float(.07), br.sub(1).max(0))), f.mul(b.z).mul(mix(mix(float(.08), float(.26), br.min(1)), float(.80), br.sub(1).max(0)))); })())); beam.renderOrder = 6.5; beam.frustumCulled = false; beam.visible = false; S.add(beam);

  function draw(un) { // 依實際大小重畫，讓字保持清楚
    const q = Math.min(3, Math.max(1, un * st.w / w * Math.min(2, devicePixelRatio || 1))), W = Math.ceil(w * q), H = Math.ceil(h * q); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; tx.dispose(); tx = mk(); T.value = tx; } g.setTransform(q, 0, 0, q, 0, 0); g.clearRect(0, 0, w, h); layout(g, info, w, st.k, st.tall, true, st.cut); tx.needsUpdate = true; asp.value.set(w, h);
  }
  const st = { t: 0, w: 5.5, h: 5, x: 0, y: 0, k: 1, tall: false, cut: 9, on: false }, v = new THREE.Vector3(), CN = [[-.5, .5], [-.5, -.5], [.5, .5], [.5, -.5]];
  return {
    st, panel, beam,
    bright(k) { br.value = k; }, // 明亮的世界把光束調淡、多遮一點背景，免得變成一片白；2 是白紙底，光束改成深色
    show(i) { info = i; key = ''; st.t = 0; const n = ++ver, s = Object.values(i).flat(3).map(q => typeof q === 'object' && q ? Object.values(q).join('') : q || '').join('') + '導演年份類型主題作者'; Promise.all([`400 20px ${SANS}`, `700 20px ${SANS}`, `700 40px ${SERIF}`].map(f => document.fonts.load(f, s))).then(() => { if (n === ver) key = ''; }, () => { }); },
    /* 排版並回傳高度（單位同場景）；maxH 放不下時先縮字，再拿掉物件說明 */
    measure(uw, maxH, un, tall) {
      if (!info) return 0; const lw = tall ? Math.min(420, Math.max(320, uw * un)) : Math.min(460, Math.max(330, uw * un)), kk = [lw.toFixed(0), maxH.toFixed(2), un.toFixed(1), tall].join(); if (kk === key) return st.h; key = kk; w = lw; st.w = uw; st.tall = tall; const lim = maxH / uw * w; st.cut = 9; for (st.k = 1; (h = layout(g, info, w, st.k, tall, false, st.cut)) > lim && st.k > .76; st.k -= .04); if (h > lim) { st.cut = 0; for (st.k = 1; (h = layout(g, info, w, st.k, tall, false, 0)) > lim && st.k > .66; st.k -= .04); } st.h = h / w * uw; draw(un); return st.h;
    },
    /* on 0–1；src 是光束起點；x、y 是面板中心 */
    tick(dt, on, x, y, src, mx, my) {
      st.t = on ? st.t + dt : st.t; k.value += ((on ? 1 : 0) - k.value) * (RM ? 1 : 1 - Math.exp(-dt * (on ? 14 : 9))); const vis = k.value > .01 && !!info; panel.visible = vis; beam.visible = vis && !!src && !RM; if (!vis) { if (!on) { rv.value = bk.value = 0; } return; } const e = q => 1 - (1 - Math.min(1, Math.max(0, q))) ** 2; if (on) { bk.value = RM ? 1 : e((st.t - .25) / .5) ; rv.value = RM ? 1 : e((st.t - .6) / 1.0); } dir.value = st.tall ? 1 : 0;
      panel.scale.set(st.w, st.h, 1); panel.position.set(x, y + (RM ? 0 : Math.sin(uT.value * .7) * .03), .35); panel.rotation.set(-my * .08 + (st.tall ? -.05 : 0), (st.tall ? 0 : -.13) + mx * .16, 0); panel.updateMatrixWorld();
      if (beam.visible) { const a = bp.array, P = CN.map(([i, j]) => { v.set(i, j, i * i * .55).applyMatrix4(panel.matrixWorld); return [v.x, v.y, v.z]; }), near = st.tall ? [P[0], P[2]] : [P[0], P[1]], far = st.tall ? [P[1], P[3]] : [P[2], P[3]]; a.set([src[0], src[1], .1, ...near[0], ...near[1], src[0], src[1], .1, ...far[0], ...far[1]]); bp.needsUpdate = true; }
    },
    snap() { st.t = 9; }
  };
}
