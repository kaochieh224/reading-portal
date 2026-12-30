// 全部材質以 TSL 撰寫：瀏覽器支援 WebGPU 時編成 WGSL，不支援時自動編成 GLSL
import * as THREE from 'three/webgpu';
import { Fn, If, Loop, Discard, uniform, texture, attribute, uv, vec2, vec3, vec4, float, int, uint, mix, smoothstep, clamp, max, min, abs, sin, cos, pow, exp, sqrt, fract, floor, mod, dot, normalize, length, reflect, select, step, sign, atan, hash, time, positionGeometry, normalGeometry, positionLocal, normalLocal, positionWorld, normalWorld, cameraPosition, modelWorldMatrix, frontFacing, instancedArray, instanceIndex, mx_noise_float, mx_noise_vec3, mx_fractal_noise_float, dFdx, dFdy, floatBitsToUint, screenUV } from 'three/tsl';

export const U = { t: uniform(0), day: uniform(1), hell: uniform(0), lines: uniform(1), logo: uniform(1), streak: uniform(1), cam: uniform(new THREE.Vector3()), dt: uniform(.016), pull: uniform(0), ptr: uniform(new THREE.Vector3(0, -50, 0)), calm: uniform(1) };
export const LOGO = { c: [0, 25, -66], R: 18 };
const T = {}; export const setTex = o => Object.assign(T, o);
const sat = x => clamp(x, 0, 1);

/* ---------- 極光：先算進一張貼圖，天空、霧、石材反射都取用同一張 ---------- */
export const auroraRT = new THREE.RenderTarget(1024, 1024, { type: THREE.HalfFloatType, depthBuffer: false }); auroraRT.texture.wrapS = auroraRT.texture.wrapT = THREE.ClampToEdgeWrapping;
export function auroraQuad() {
  const m = new THREE.NodeMaterial(); m.fragmentNode = Fn(() => {
    const q = uv().sub(.5).mul(3.2).toVar(), c = vec2(0, .10), v = q.sub(c).toVar(), r = length(v).add(1e-4).toVar(), a = v.div(r).toVar(), t = U.t;
    const w = mx_noise_vec3(vec3(q.mul(1.7), t.mul(.045))).toVar();
    const dir = normalize(vec3(a.add(w.xy.mul(r.mul(1.05).add(.10))), .35)).toVar();
    const p1 = vec3(dir.xy.mul(2.5), r.mul(.95).sub(t.mul(.040))), p2 = vec3(dir.xy.mul(4.6), r.mul(1.5).sub(t.mul(.065)).add(7));
    const n1 = mx_fractal_noise_float(p1, 4, 2.1, .52), n2 = mx_fractal_noise_float(p2, 3, 2.2, .5), n3 = mx_noise_float(vec3(q.mul(1.15), t.mul(.03).add(3)));
    const ribbon = pow(sat(float(1).sub(abs(n1).mul(1.9))), 4).toVar(), fine = pow(sat(float(1).sub(abs(n2.add(n1.mul(.35))).mul(2.0))), 5).toVar();
    const veil = smoothstep(-.12, .62, n1.add(n3.mul(.7))).toVar(), up = smoothstep(-.10, .35, q.y).toVar(), fall = exp(r.mul(-1.15)).toVar();
    const hue = sat(n3.mul(.9).add(.40).add(w.z.mul(.55))).toVar();
    const deep = mix(vec3(.022, .030, .62), vec3(.24, .016, .50), hue), lite = mix(vec3(.13, .26, 1.45), vec3(1.05, .085, .82), smoothstep(.40, .80, hue));
    const c1 = deep.mul(veil).mul(fall.mul(1.25).add(.10)).add(lite.mul(ribbon).mul(fall.mul(1.5).add(.04))).add(mix(lite, vec3(.75, .85, 1.6), .45).mul(fine).mul(fall).mul(1.0));
    return vec4(max(c1.mul(up.mul(.88).add(.12)), 0), 1);
  })(); return new THREE.QuadMesh(m);
}
const aur = texture(auroraRT.texture);
export const sky = Fn(([d_]) => { // 方向 → 天色（不含星星與山）
  const d = normalize(d_).toVar(), y = max(d.y, 0).toVar(), z = max(float(1).sub(d.z), .16);
  const u = vec2(d.x, max(d.y, 0)).div(z).div(3.2).add(.5).toVar(), ed = smoothstep(.5, .36, max(abs(u.x.sub(.5)), abs(u.y.sub(.5))));
  const front = smoothstep(-.75, .95, d.z.negate()).toVar();
  const dusk = mix(vec3(.030, .010, .085), vec3(.010, .006, .040), smoothstep(0, .7, y)).add(vec3(1.10, .20, .055).mul(exp(y.mul(-9))).mul(front.mul(.62).add(.05))).add(vec3(.34, .022, .10).mul(exp(y.mul(-3.6))).mul(front.mul(.60).add(.08))).add(aur.sample(vec2(u.x, u.y)).rgb.mul(ed).mul(smoothstep(-.01, .16, y)));
  const day = mix(mix(vec3(.60, .47, .40), vec3(.43, .47, .62), smoothstep(.0, .10, y)), vec3(.135, .235, .50), pow(sat(y.mul(1.25)), .75));
  return mix(dusk, day, U.day);
});
const haze = Fn(([v]) => { const h = normalize(vec3(v.x, .0, v.z)); return mix(sky(vec3(h.x, .05, h.z)).mul(vec3(.20, .24, .42)).add(vec3(.012, .008, .034)), sky(vec3(h.x, .022, h.z)).mul(.92), U.day); });
export const fogK = uniform(.0098);
const fog = (c, k = 1) => Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v); return mix(haze(v), clamp(c, 0, 60), exp(pow(d.mul(fogK).mul(k), 1.5).negate())); })();
const basic = (color, o = {}) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, ...o }); m.colorNode = color; return m; };
export const ADD = { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide };

export function skyMat() {
  return basic(Fn(() => {
    const d = normalize(positionGeometry).toVar(), c = sky(d).toVar(), dusk = float(1).sub(U.day);
    const g = d.mul(210).toVar(), id = floor(g), f = fract(g).sub(.5), h = hash(dot(id, vec3(1, 157, 113)).abs().toUint()), h2 = hash(dot(id, vec3(1, 157, 113)).abs().toUint().add(uint(77)));
    const star = smoothstep(.34, .0, length(f)).mul(step(.986, h)).mul(h2.mul(2.2).add(.3)).mul(sin(U.t.mul(h2.mul(3).add(1)).add(h.mul(900))).mul(.35).add(.75)); c.addAssign(mix(vec3(1, .62, .5), vec3(.75, .8, 1), h2).mul(star).mul(dusk).mul(smoothstep(.01, .2, d.y)));
    const az = atan(d.x, d.z.negate()), away = smoothstep(.10, .75, abs(az)); // 遠山
    const ridge = (s, k, a, o) => mx_fractal_noise_float(vec2(az.mul(s).add(o), o), 4, 2.1, .5).mul(.5).add(.5).mul(a).mul(away.mul(k).add(1 - k));
    const r2 = ridge(1.7, .75, .150, 3.7), r1 = ridge(2.9, .9, .098, 11.3), hz = haze(d);
    c.assign(mix(c, mix(hz, mix(vec3(.10, .025, .10), vec3(.40, .33, .33), U.day), mix(.42, .38, U.day)), smoothstep(-.0016, .0016, r2.sub(d.y)))); c.assign(mix(c, mix(hz, mix(vec3(.045, .012, .06), vec3(.33, .25, .22), U.day), mix(.60, .46, U.day)), smoothstep(-.0012, .0012, r1.sub(d.y))));
    return c;
  })(), { side: THREE.BackSide, depthWrite: false, depthTest: false });
}

/* ---------- 龜裂沙漠 ---------- */
const logoUV = Fn(([p]) => vec2(p.x.div(-38).add(.5), p.y.add(45).div(44).add(.5)));
const logoWash = Fn(([p, lod]) => { const q = logoUV(p).toVar(), a = texture(T.logo, q).level(lod).toVar(), e = smoothstep(.5, .44, max(abs(q.x.sub(.5)), abs(q.y.sub(.5)))); return a.rgb.mul(a.a).mul(e); });
export function groundMat() {
  return basic(fog(Fn(() => {
    const p = positionWorld.xz.toVar(), V = normalize(cameraPosition.sub(positionWorld)).toVar(), dist = length(cameraPosition.sub(positionWorld)).toVar(), dusk = float(1).sub(U.day).toVar();
    const q2 = vec2(p.x.mul(.819).sub(p.y.mul(.574)), p.x.mul(.574).add(p.y.mul(.819))).toVar(), m = smoothstep(.42, .58, texture(T.surf, p.div(47)).b).toVar();
    const alb = mix(texture(T.g, p.div(5.6)).rgb, texture(T.g, q2.div(8.7).add(.37)).rgb, m).toVar(), nn = mix(texture(T.gn, p.div(5.6)), texture(T.gn, q2.div(8.7).add(.37)), m).toVar();
    alb.mulAssign(texture(T.surf, p.div(19)).b.mul(.55).add(.74)); const far = smoothstep(10, 90, dist), crack = nn.b.mul(float(1).sub(far.mul(.6))).toVar();
    const N = normalize(vec3(nn.r.sub(.5).mul(-2.2).mul(float(1).sub(far)), 1, nn.g.sub(.5).mul(-2.2).mul(float(1).sub(far)))).toVar();
    const sunD = normalize(vec3(-.62, .50, .30)), day = alb.mul(max(dot(N, sunD), 0).mul(vec3(1.75, 1.52, 1.28)).add(vec3(.24, .28, .38)));
    const back = max(dot(N, normalize(vec3(0, .34, -1))), 0), R = reflect(V.negate(), normalize(mix(N, vec3(0, 1, 0), .35))), fr = pow(sat(float(1).sub(max(dot(N, V), 0))), 4);
    const dk = alb.mul(vec3(.085, .070, .30).mul(max(N.y, 0)).add(vec3(1.25, .30, .16).mul(back).mul(.34))).add(sky(R).mul(fr.mul(.17).add(.006)).mul(float(1).sub(crack))).toVar();
    // 頭頂彩繪玻璃投在地上的色光
    const wash = logoWash(p, float(3.2)), nave = smoothstep(-8, -16, p.y).mul(smoothstep(-90, -74, p.y)); dk.addAssign(alb.mul(wash).mul(1.15).mul(U.logo).mul(nave).mul(max(N.y, 0)));
    // 門前裂縫裡的光
    const gd = length(vec2(p.x.mul(.62), p.y.sub(2))), pul = mx_noise_float(vec3(p.mul(.21), U.t.mul(.22))).mul(.6).add(.62); dk.addAssign(mix(vec3(1.9, .20, .55), vec3(2.3, .55, .10), exp(gd.mul(-.075))).mul(pow(crack, 1.6)).mul(exp(gd.mul(-.050))).mul(sat(pul)).mul(U.hell).mul(1.5));
    return mix(dk, day, U.day);
  })()));
}

/* ---------- 玄武岩：烘焙光照＋極光反射 ---------- */
export const lineCol = Fn(([x]) => mix(vec3(1.0, .36, .62), vec3(.34, .27, 1.0), smoothstep(-13, 13, x)));
export function stoneMat(o) { // A 燈線光、B 天光
  const bob = o.bob ? bobPos() : null, m = basic(fog(Fn(() => {
    const P = positionWorld, N0 = normalize(normalWorld).toVar(), V = normalize(cameraPosition.sub(P)).toVar(), N = select(dot(N0, V).lessThan(0), N0.negate(), N0).toVar(), dusk = float(1).sub(U.day);
    const lp = positionGeometry.mul(o.sc || .5), w = pow(abs(normalGeometry), vec3(5)).toVar(); w.divAssign(w.x.add(w.y).add(w.z)); const s = texture(T.surf, lp.zy).rgb.mul(w.x).add(texture(T.surf, lp.xz).rgb.mul(w.y)).add(texture(T.surf, lp.xy).rgb.mul(w.z)).toVar();
    const vein = pow(sat(float(.94).sub(s.r).mul(2.6)), 2.2).toVar(), alb = vec3(o.rock ? .20 : .085, o.rock ? .150 : .072, o.rock ? .130 : .094).mul(s.b.mul(.9).add(.55)).toVar();
    const a = o.a ? pow(texture(o.a, uv()).r, 2).mul(o.kA) : float(.16), b = o.b ? pow(texture(o.b, uv()).r, 2).mul(o.kB) : float(.8);
    const lc = o.warm ? mix(vec3(1.0, .74, .50), lineCol(P.x), .25) : lineCol(P.x), hemi = mix(mix(vec3(.34, .085, .10), vec3(.13, .10, .46), N.y.mul(.5).add(.5)), mix(vec3(.55, .43, .36), vec3(.62, .72, 1.0), N.y.mul(.5).add(.5)), U.day).toVar(); const sun = max(dot(N, normalize(vec3(-.62, .50, .30))), 0).mul(U.day).mul(1.5);
    const R = reflect(V.negate(), N), fr = pow(sat(float(1).sub(max(dot(N, V), 0))), 5).mul(.42).add(.022), rough = s.b.mul(.6).add(.5);
    const c = alb.mul(lc.mul(a).mul(U.lines).mul(o.gA || 1).add(hemi.mul(b).mul(1.25)).add(vec3(1, .9, .78).mul(sun).mul(sat(b)))).toVar(); c.addAssign(sky(R).mul(fr).mul(rough).mul(sat(b.mul(1.3)))); c.addAssign(lc.mul(vein).mul(a.mul(.030).add(.018)).mul(U.lines).mul(dusk));
    if (o.wash) c.addAssign(logoWash(P.xz, float(5)).mul(alb).mul(max(N.y, 0).add(.12)).mul(2.2).mul(U.logo).mul(dusk));
    return c;
  })()), { side: THREE.DoubleSide }); if (bob) m.positionNode = bob; return m;
}
export const bobPos = () => { const ph = attribute('iPh', 'float'); return positionLocal.add(vec3(sin(U.t.mul(.31).add(ph.mul(2.3))).mul(.035), sin(U.t.mul(.52).add(ph)).mul(.085), 0).mul(U.calm)); };
export const bobAt = (ph, t, calm, v) => v.set(Math.sin(t * .31 + ph * 2.3) * .035 * calm, Math.sin(t * .52 + ph) * .085 * calm, 0);
export function lineMat(o = {}) {
  const m = basic(fog(Fn(() => { const P = positionWorld, k = sin(P.y.mul(.55).sub(U.t.mul(1.7)).add(P.z.mul(.42))).mul(.5).add(.5); const c = o.warm ? mix(vec3(1, .74, .48), lineCol(P.x), .20) : lineCol(P.x); return mix(c, vec3(1), .16).mul(pow(k, 6).mul(1.6).add(1)).mul(o.gain ?? 2.2).mul(U.lines); })(), .6), { side: THREE.DoubleSide }); if (o.bob) m.positionNode = bobPos(); return m;
}

/* ---------- 頭頂的彩繪玻璃：官方 Logomark 原檔 ---------- */
export function logoMat(layer) { // layer 0 為正面，其餘為玻璃厚度
  const m = basic(Fn(() => {
    const q = uv().toVar(), a = texture(T.logo, q).toVar(), ln = texture(T.logoLine, q).a.toVar(), s = texture(T.surf, q.mul(5)).toVar(), s2 = texture(T.surf, q.mul(17)).toVar();
    const lum = dot(a.rgb, vec3(.333)), white = smoothstep(.86, 1.0, min(a.r, min(a.g, a.b))).toVar(), glassy = s.b.mul(.62).add(s2.b.mul(.34)).add(.50).toVar(), r = length(q.sub(.5)).mul(2);
    const flow = mx_noise_float(vec3(q.mul(5.5), U.t.mul(.10))).mul(.16).add(1);
    const c = a.rgb.mul(glassy).mul(flow).mul(mix(float(1.22), float(.62), white)).toVar(); c.mulAssign(float(1).sub(ln.mul(.88))); if (layer) c.mulAssign(.34);
    // 中央白色是透光的白玻璃：看得見後方極光，表面有吹製玻璃的波紋
    const V = normalize(positionWorld.sub(cameraPosition)), rip = mx_noise_vec3(vec3(q.mul(9), U.t.mul(.05))).toVar(), through = sky(vec3(V.x.add(rip.x.mul(.05)), V.y.add(rip.y.mul(.05)), V.z)).mul(.9), ring = pow(sat(sin(r.mul(38).add(rip.x.mul(2.2))).mul(.5).add(.5)), 6).mul(.10);
    c.assign(mix(c, through.add(vec3(.20, .20, .235).mul(glassy.mul(.75).add(ring.mul(2)))).add(pow(sat(rip.z.mul(1.5)), 4).mul(1.2)), white.mul(smoothstep(.93, .60, r).mul(.92))));
    return c.mul(U.logo);
  })(), { side: THREE.DoubleSide, alphaTest: .5 }); const al = texture(T.logo, uv()); m.opacityNode = layer ? al.a.mul(smoothstep(1.0, .90, min(al.r, min(al.g, al.b)))) : al.a; return m;
}
export function logoShaft() { const m = basic(Fn(() => { const k = attribute('iK', 'float'), a = texture(T.logo, uv()).level(k.mul(2.6).add(2.2)).toVar(), n = mx_noise_float(vec3(uv().mul(6), U.t.mul(.08).add(k.mul(3)))).mul(.35).add(.75); const near = smoothstep(2.5, 12, length(cameraPosition.sub(positionWorld))); const mn = min(a.r, min(a.g, a.b)); return a.rgb.sub(mn.mul(.78)).mul(a.a).mul(n).mul(float(1).sub(k).mul(.060).add(.010)).mul(near).mul(U.logo); })(), ADD); return m; }

/* ---------- 書 ---------- */
export function bookMat(part, tF, tS, uHov) {
  const m = basic(fog(Fn(() => {
    const iF = attribute('iF', 'vec4'), iS = attribute('iS', 'vec4'), iB = attribute('iB', 'vec4'), iN = attribute('iN', 'vec3'), L0 = positionGeometry, n0 = normalGeometry; const alb = vec3(iB.xyz).toVar();
    if (part === 0) {
      const v = clamp(float(.5).sub(L0.y.div(1.15)), .002, .998), sp = texture(tS, iS.xy.add(vec2(clamp(L0.z.div(.24).add(.5), .02, .98), v).mul(iS.zw))).rgb, fr = texture(tF, iF.xy.add(vec2(clamp(L0.x.div(.82).add(.5), .004, .996), v).mul(iF.zw))).rgb;
      alb.assign(select(n0.x.lessThan(-.25).and(L0.x.lessThan(-.30)), sp, select(n0.z.greaterThan(.4), fr, alb))); alb.mulAssign(float(1).sub(smoothstep(.022, 0, abs(L0.x.add(.325))).mul(.35))); alb.mulAssign(sin(L0.x.add(L0.z).mul(260)).mul(sin(L0.y.mul(260))).mul(.05).add(.95));
    } else if (part === 1) alb.assign(vec3(.80, .73, .60).mul(select(abs(n0.z).greaterThan(.5), float(1), sin(L0.z.mul(900).add(sin(L0.y.mul(7)).mul(1.5))).mul(.14).add(.86))));
    const N = normalize(normalWorld).toVar(), V = normalize(cameraPosition.sub(positionWorld)).toVar(), dusk = float(1).sub(U.day), key = normalize(iN.mul(.95).add(vec3(0, .72, 0))), nl = max(dot(N, key), 0), H = normalize(key.add(V));
    const c = alb.mul(nl.mul(vec3(1.02, .88, .74)).mul(.92).add(vec3(.15, .115, .27))).toVar(); c.addAssign(pow(max(dot(N, H), 0), 34).mul(.16).mul(vec3(1, .86, .72))); const fr2 = pow(sat(float(1).sub(max(dot(N, V), 0))), 4); c.addAssign(sky(reflect(V.negate(), N)).mul(fr2).mul(.30));
    c.addAssign(alb.mul(logoWash(positionWorld.xz, float(5.5))).mul(max(N.y, 0).add(.10)).mul(.9).mul(U.logo)); c.mulAssign(mix(.62, 1, smoothstep(-.60, -.36, L0.y))); c.addAssign(alb.mul(select(abs(iB.w.sub(uHov)).lessThan(.5), float(.55), float(0)))); return c;
  })(), .8)); m.positionNode = bobPos(); return m;
}

/* ---------- 膠卷 ---------- */
export function filmMat(tex, grid, count, uHov, uSel) {
  return basic(fog(Fn(() => {
    const S = attribute('aS', 'float'), B = attribute('aBase', 'float'), fid = floor(S).toVar(), fx = S.sub(fid), y = uv().y, id = floor(B.add(.5)).add(fid).toVar();
    const q = abs(vec2(fract(S.mul(7)).sub(.5), min(y, y.oneMinus()).sub(.052).mul(9.5))).sub(vec2(.24, .16)).toVar(), hole = length(max(q, 0)).add(min(max(q.x, q.y), 0)).sub(.07).toVar(); Discard(hole.lessThan(0));
    const f = vec2(fx.sub(.045).div(.91), y.sub(.12).div(.76)).toVar(), cell = vec2(mod(id, grid[0]), floor(id.div(grid[0]))), e = min(f, f.oneMinus()).mul(vec2(1.6, .95)), rnd = smoothstep(0, .012, min(e.x, e.y)), inn = step(0, min(e.x, e.y)).mul(step(id, float(count - .5)));
    const t = texture(tex, cell.add(vec2(clamp(f.x, .004, .996), clamp(f.y.oneMinus(), .006, .994))).div(vec2(grid[0], grid[1]))).rgb, V = normalize(cameraPosition.sub(positionWorld)).toVar(), N0 = normalize(normalWorld), N = select(dot(N0, V).lessThan(0), N0.negate(), N0), d = length(cameraPosition.sub(positionWorld)), near = smoothstep(30, 5, d);
    const hi = max(select(abs(id.sub(uHov)).lessThan(.5), float(1), float(0)), select(abs(id.sub(uSel)).lessThan(.5), float(1.2), float(0)));
    const c = vec3(.012, .009, .012).add(t.mul(rnd).mul(near.mul(.70).add(.72).add(hi.mul(.8))).mul(inn)).add(vec3(.9, .30, .30).mul(.07).mul(smoothstep(.10, 0, hole)).mul(inn.oneMinus())).toVar();
    const fr = pow(sat(float(1).sub(max(dot(N, V), 0))), 5).mul(.9).add(.045); c.addAssign(sky(reflect(V.negate(), N)).mul(fr).mul(.55)); return c;
  })(), .8), { side: THREE.DoubleSide });
}
/* ---------- 紀錄片畫面 ---------- */
export function screenMat(tex, grid, uHov, uSel) {
  const m = basic(fog(Fn(() => { const id = attribute('iId', 'float'), q = uv(), cell = vec2(mod(id, grid[0]), floor(id.div(grid[0]))); const t = texture(tex, cell.add(vec2(clamp(q.x, .003, .997), clamp(q.y.oneMinus(), .003, .997))).div(vec2(grid[0], grid[1]))).rgb; const hi = max(select(abs(id.sub(uHov)).lessThan(.5), float(1), float(0)), select(abs(id.sub(uSel)).lessThan(.5), float(1), float(0))); return t.mul(hi.mul(.45).add(1.12)); })(), .5)); m.positionNode = bobPos(); return m;
}
/* ---------- 飛出來的書與 DVD ---------- */
export function heroMat(mode, base, key, map0) {
  const uBase = uniform(new THREE.Color(base)), uBend = uniform(0), tn = mode === 1 ? texture(map0, uv()) : null;
  const m = basic(Fn(() => {
    const V = normalize(cameraPosition.sub(positionWorld)).toVar(), N0 = normalize(normalWorld).toVar(), N = select(dot(N0, V).lessThan(0), N0.negate(), N0).toVar(); const alb = (mode === 1 ? tn.rgb : mode === 2 ? vec3(.84, .78, .66).mul(sin(positionGeometry.z.mul(900)).mul(.15).add(.85)) : vec3(uBase)).toVar();
    const L = normalize(key.sub(positionWorld)), nl = max(dot(N, L).add(.35).div(1.35), 0), H = normalize(L.add(V)); const c = alb.mul(nl.mul(vec3(.66, .60, .53)).add(vec3(.12, .115, .17))).add(pow(max(dot(N, H), 0), 40).mul(mode ? .03 : .10).mul(nl)).toVar(); if (mode === 0) c.addAssign(sky(reflect(V.negate(), N)).mul(pow(sat(float(1).sub(max(dot(N, V), 0))), 4)).mul(.4)); return c;
  })(), { side: THREE.DoubleSide });
  if (mode === 0) { const a = uBend.mul(positionLocal.x), s = max(abs(uBend), 1e-4); m.positionNode = select(uBend.greaterThan(.0005), vec3(sin(a).div(s), positionLocal.y, positionLocal.z.add(cos(a).oneMinus().div(s))), positionLocal); }
  m.userData = { set map(t) { if (tn) tn.value = t; }, get map() { return tn?.value; }, base: uBase.value, bend: uBend }; return m;
}
/* ---------- 地平線星芒 ---------- */
export function sparkMat(gain) {
  return basic(Fn(() => {
    const p = uv().sub(.5).mul(2).toVar(), r = length(p).toVar(), k = U.t, c = vec3(0).toVar(), tw = sin(k.mul(2.3)).mul(.08).add(1); c.addAssign(vec3(1, .80, .42).mul(float(.0016).div(r.mul(r).add(.0011))).mul(smoothstep(1, .15, r)).mul(.55)); c.addAssign(vec3(1, .55, .30).mul(exp(r.mul(-9))).mul(.34));
    for (let i = 0; i < 4; i++) { const a = i * Math.PI / 4 + .2, x = p.x.mul(Math.cos(a)).add(p.y.mul(Math.sin(a))), y = p.y.mul(Math.cos(a)).sub(p.x.mul(Math.sin(a))); c.addAssign(vec3(1, .86, .55).mul(exp(abs(y).mul(-150))).mul(exp(abs(x).mul(i % 2 ? -15 : -10).mul(tw))).mul(1.5)); }
    const x = abs(p.x), y = p.y.add(p.x.mul(.052)), h = sat(x.sub(.10).div(.82)), sp = mix(mix(mix(vec3(.75, .9, 1.4), vec3(.25, 1.15, .75), smoothstep(.05, .32, h)), vec3(1.4, 1.1, .15), smoothstep(.30, .58, h)), vec3(1.6, .18, .20), smoothstep(.58, .92, h)); // 虹彩
    c.addAssign(sp.mul(exp(abs(y).mul(-330))).mul(smoothstep(1, .55, x)).mul(1.25).mul(U.streak)); c.addAssign(sp.mul(exp(abs(y).mul(-60))).mul(smoothstep(1, .2, x)).mul(.055).mul(U.streak)); return max(c, 0).mul(gain);
  })(), { ...ADD, depthTest: true });
}
/* ---------- 沙塵：GPU 運算，每顆粒子有自己的位置與速度 ---------- */
export function dust(N) {
  const pos = instancedArray(N, 'vec3'), vel = instancedArray(N, 'vec3'), box = vec3(34, 15, 40), h = i => hash(instanceIndex.add(uint(i * 7919 + 13)));
  const init = Fn(() => { pos.element(instanceIndex).assign(vec3(h(1), h(2), h(3)).sub(.5).mul(box).add(U.cam)); vel.element(instanceIndex).assign(vec3(0)); })().compute(N);
  const step_ = Fn(() => {
    const p = pos.element(instanceIndex), v = vel.element(instanceIndex), q = vec3(p).toVar(), flow = mx_noise_vec3(q.mul(.13).add(vec3(0, U.t.mul(.05), U.t.mul(.03)))).mul(1.5).add(vec3(.45, .05, .22)).toVar();
    const g = vec3(0, 3.4, -4).sub(q).toVar(), gd = length(g).add(.6); flow.addAssign(g.div(gd).mul(U.pull).mul(float(26).div(gd.mul(gd).mul(.12).add(4)))); flow.addAssign(vec3(g.y.negate(), g.x, 0).div(gd).mul(U.pull).mul(float(16).div(gd.add(3)))); // 門口的漩渦
    const e = q.sub(U.ptr).toVar(), ed = length(e).add(.05); flow.addAssign(e.div(ed).mul(exp(ed.mul(ed).mul(-.9))).mul(7)); v.assign(mix(v, flow, sat(U.dt.mul(2.2)))); q.addAssign(v.mul(U.dt));
    const o = U.cam.add(vec3(0, 3, 0)); q.assign(mod(q.sub(o).add(box.mul(.5)), box).sub(box.mul(.5)).add(o)); q.y.assign(max(q.y, .04)); p.assign(q);
  })().compute(N);
  const m = new THREE.SpriteNodeMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }); const P = pos.toAttribute(), r = h(9), sp = length(vel.toAttribute());
  m.positionNode = P; m.scaleNode = r.mul(r).mul(r).mul(.030).add(.0065); const d = length(P.sub(cameraPosition)); m.colorNode = Fn(() => { const a = smoothstep(.5, .05, length(uv().sub(.5))), near = smoothstep(.4, 2.2, d).mul(smoothstep(21, 9, d)); const col = mix(mix(vec3(1.25, .38, .30), vec3(.50, .40, 1.7), h(11)), vec3(.95, .80, .62), U.day); return vec4(col.mul(a).mul(near).mul(sp.mul(.28).add(.35)).mul(mix(1, .28, U.day)), 1); })();
  const s = new THREE.Sprite(m); s.count = N; s.frustumCulled = false; s.renderOrder = 8; return { init, step: step_, s };
}
/* ---------- 後製 ---------- */
export const PU = { exp: uniform(1), flash: uniform(0), kick: uniform(0), asp: uniform(1.6), vig: uniform(1), flashCol: uniform(new THREE.Color(1, .93, .86)) };
const ok3 = Fn(([c]) => { const m = uint(0x7f800000), b = v => floatBitsToUint(v).bitAnd(m).equal(m); return select(b(c.x).or(b(c.y)).or(b(c.z)), vec3(0), clamp(c, 0, 40)); });
export const clean = n => vec4(ok3(n.rgb), 1);
export function composite(tex, bloomTex) {
  return Fn(() => {
    const u = screenUV.toVar(), c0 = u.sub(.5).toVar(), r2 = dot(c0.mul(vec2(PU.asp, 1)), c0.mul(vec2(PU.asp, 1))).toVar(), k = PU.kick, ca = r2.mul(.0034).add(k.mul(r2).mul(.020)), acc = vec3(0).toVar();
    Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(k).mul(.16).mul(r2.add(.10)), q = u.sub(c0.mul(s)); acc.addAssign(vec3(ok3(tex.sample(q.sub(c0.mul(ca))).rgb).r, ok3(tex.sample(q).rgb).g, ok3(tex.sample(q.add(c0.mul(ca))).rgb).b)); });
    const c = acc.div(8).add(bloomTex.rgb).toVar(); c.mulAssign(PU.exp.mul(float(1).sub(r2.mul(.42).mul(PU.vig)))); c.assign(mix(c, vec3(PU.flashCol).mul(2.4), PU.flash));
    const x = c.mul(.86), a = x.mul(x.mul(2.51).add(.03)).div(x.mul(x.mul(2.43).add(.59)).add(.14)); const g = pow(sat(a), vec3(1 / 2.2)).toVar(); const gr = hash(floor(u.mul(vec2(1920, 1080))).dot(vec2(1, 1920)).toUint().add(floor(U.t.mul(24)).mul(7919).toUint())).sub(.5); g.addAssign(gr.mul(.022)); return vec4(g, 1);
  })();
}
