// 全部材質以 TSL 撰寫：瀏覽器支援 WebGPU 時編成 WGSL，不支援時自動編成 GLSL
import * as THREE from 'three/webgpu';
import * as PY from './pyramid.js';
import { Fn, If, Loop, Discard, output, uniform, texture, attribute, varying, uv, vec2, vec3, vec4, mat3, float, int, uint, mix, smoothstep, clamp, max, min, abs, sin, cos, acos, pow, exp, sqrt, fract, floor, mod, dot, cross, normalize, length, reflect, select, step, sign, atan, hash, positionGeometry, normalGeometry, positionLocal, positionWorld, normalWorld, cameraPosition, instancedArray, instanceIndex, mx_noise_float, mx_noise_vec3, mx_fractal_noise_float, floatBitsToUint, screenUV, screenCoordinate, reflector, getViewPosition, agxToneMapping, fwidth } from 'three/tsl';

export const U = { t: uniform(0), day: uniform(1), hell: uniform(0), lines: uniform(1), logo: uniform(1), streak: uniform(1), cam: uniform(new THREE.Vector3()), dt: uniform(.016), pull: uniform(0), ptr: uniform(new THREE.Vector3(0, -50, 0)), calm: uniform(1), sp: uniform(new THREE.Vector4(0, 3, -26, 0)), spc: uniform(new THREE.Color(1, .55, .26)), wet: uniform(1) };
export const LOGO = { c: [0, 70, -74], R: 22 }, BEAM = [.2122, -.9646, .1543];
const T = {}, K = {}; export const TEX = T, setTex = o => Object.assign(T, o), setScale = o => Object.assign(K, o);
const sat = x => clamp(x, 0, 1), LUM = vec3(.2126, .7152, .0722), basic = (color, o = {}) => { const m = new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, ...o }); m.colorNode = color; return m; };
export const ADD = { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide };

/* ---------- 天空：Cycles 算好的大氣與侵蝕地形全景（暮色、日景），高 mip 當作環境反射 ---------- */
const PI = Math.PI, VS = 1629 / 3072, dirUV = d => vec2(atan(d.x, d.z.negate()).div(2 * PI).add(.5), acos(clamp(d.y, -1, 1)).div(PI * VS).min(.9995));
export const skyL = Fn(([d_, lv]) => { const u = dirUV(normalize(d_)).toVar(); const a = texture(T.dk, u).level(lv).rgb, b = texture(T.dy, u).level(lv).rgb; const k = a.mul(a).mul(K.dk).toVar(); k.mulAssign(clamp(pow(dot(k, LUM).add(.004).div(.26), .42), .16, 1.15)); return mix(k, b.mul(b).mul(K.dy), U.day); });
const gndE = () => mix(vec3(.030, .017, .034), vec3(.46, .35, .27), U.day);
export const env = Fn(([d_, r_]) => { const d = normalize(d_).toVar(), lv = sat(r_).mul(7.4).toVar(); return mix(gndE(), skyL(vec3(d.x, max(d.y, .012), d.z), lv), smoothstep(r_.mul(-.45).sub(.02), r_.mul(.35).add(.01), d.y)); }); // 反射：上半球取天空，下半球取地面
export const sky = Fn(([d]) => env(d, float(.30)));
export const fogK = uniform(.0045);
export const fog = (c, k = 1, W) => W ? W.fog(c) : Fn(() => { const v = positionWorld.sub(cameraPosition).toVar(), d = length(v).toVar(), h = normalize(vec3(v.x, .0, v.z)), hz = skyL(vec3(h.x, .030, h.z), float(5)).mul(mix(vec3(.50, .46, .62), vec3(.98), U.day)); return mix(hz, clamp(c, 0, 60), exp(pow(d.mul(fogK).mul(k), 1.35).negate())); })();

// 低頻雜訊取自可無縫拼接的貼圖，比逐像素計算便宜，也避免著色器過大
export const nz3 = (p, lv) => { const t = texture(T.nz, p.div(4)); return (lv == null ? t : t.level(lv)).rgb.sub(.5).mul(2.6); };
/* 極光：在高空一層一層往上走，垂簾是積分出來的，不是平面花紋 */
export const auroraRT = new THREE.RenderTarget(640, 640, { type: THREE.HalfFloatType, depthBuffer: false });
export function auroraQuad() {
  const m = new THREE.NodeMaterial(); m.fragmentNode = Fn(() => {
    const q = uv().sub(.5).mul(3.2).toVar(), q2 = dot(q, q), d = normalize(vec3(q.x.mul(2), q.y.mul(2), q2.sub(1))).toVar(), acc = vec3(0).toVar(), t = U.t;
    If(d.y.greaterThan(.03), () => {
      const j = hash(uv().mul(640).floor().dot(vec2(1, 640)).toUint()).toVar();
      Loop({ start: int(0), end: int(26), type: 'int' }, ({ i }) => {
        const f = float(i).add(j).div(26).toVar(), hgt = pow(f, 1.3).mul(.62).add(1), p = d.xz.mul(hgt.div(d.y.add(.10))).toVar(); const w = nz3(p.mul(.55).add(t.mul(.018)), 0).toVar(); p.addAssign(w.xy.mul(.95));
        const n = nz3(vec2(p.x.mul(1.15).add(t.mul(.010)), p.y.mul(.62).add(1.7)), 2).y.toVar(), r = pow(sat(float(1).sub(abs(n).mul(5.2))), 3), fine = nz3(vec2(p.x.mul(7).add(t.mul(.06)), p.y.mul(3.2)), 1).z.mul(.5).add(.62), pr = exp(f.mul(-2.6)).mul(smoothstep(0, .05, f));
        const col = mix(mix(vec3(.10, .42, .95), vec3(.42, .20, 1.10), smoothstep(0, .30, f)), vec3(.80, .10, .42), smoothstep(.28, .9, f)); acc.addAssign(col.mul(r).mul(fine).mul(pr).mul(smoothstep(-.35, .35, w.z.add(n.mul(.2)))));
      }); acc.mulAssign(smoothstep(.05, .30, d.y).div(26 * .42));
    }); return vec4(max(acc, 0), 1);
  })(); return new THREE.QuadMesh(m);
}
const aur = Fn(([d]) => { const u = d.xy.div(max(float(1).sub(d.z), .16)).div(3.2).add(.5).toVar(); return texture(auroraRT.texture, u).rgb.mul(smoothstep(.5, .34, max(abs(u.x.sub(.5)), abs(u.y.sub(.5))))).mul(float(1).sub(U.day)); });
export function skyMat() {
  return basic(Fn(() => {
    const d = normalize(positionGeometry).toVar(), c = skyL(d, float(0)).toVar(), dusk = float(1).sub(U.day), open = smoothstep(.14, .035, dot(c, LUM)).mul(smoothstep(.05, .30, d.y)).mul(dusk).toVar();
    c.addAssign(aur(d).mul(1.9).mul(smoothstep(.45, .05, dot(c, LUM))));
    const g = d.mul(150).toVar(), id = floor(g), f = fract(g).sub(.5), k = dot(id, vec3(1, 157, 113)).abs().toUint(), h = hash(k), h2 = hash(k.add(uint(77))); // 星星：亮度分布很陡，多數很暗
    c.addAssign(mix(vec3(1, .72, .55), vec3(.70, .80, 1), h2).mul(smoothstep(.30, .0, length(f))).mul(step(.972, h)).mul(pow(h2, 9).mul(1.5).add(.05)).mul(open)); return c;
  })(), { side: THREE.BackSide, depthWrite: false, depthTest: false });
}

/* ---------- PBR：GGX 環境項（分離求和的解析近似）＋烘焙的多次反彈輻照度 ---------- */
const envBRDF = Fn(([r, nv]) => { const c0 = vec4(-1, -.0275, -.572, .022), c1 = vec4(1, .0425, 1.04, -.04), q = r.mul(c0).add(c1).toVar(), a = min(q.x.mul(q.x), exp(nv.mul(-9.28).mul(.6931))).mul(q.x).add(q.y); return vec2(-1.04, 1.04).mul(a).add(q.zw); });
const ggx = (N, V, L, r) => { const H = normalize(L.add(V)), a = r.mul(r).max(.003), a2 = a.mul(a), nh = max(dot(N, H), 0), nl = max(dot(N, L), 0), nv = max(dot(N, V), .05), d = nh.mul(nh).mul(a2.sub(1)).add(1), D = a2.div(d.mul(d).mul(PI)), k = a.mul(.5), G = float(.25).div(nl.mul(k.oneMinus()).add(k).mul(nv.mul(k.oneMinus()).add(k))); return min(D.mul(G).mul(nl), 24); };
export function shade({ alb, rough, metal, N, V, E, A, lamp, occ, spec, W }) { // E：天光輻照度；A：燈光輻照度
  const F0 = mix(vec3(.04), alb, metal).toVar(), nv = max(dot(N, V), .02).toVar(), ab = envBRDF(rough, nv).toVar(), R = reflect(V.negate(), N), c = alb.mul(metal.oneMinus()).mul(E.add(A.mul(lamp))).toVar();
  if (W?.pyramid) {
    c.addAssign(alb.mul(PY.indirect(positionWorld, N)).mul(1.65));
    spec = PY.localSpec(positionWorld, R, rough, W.env(R, rough), U.day.oneMinus());
  }
  c.addAssign((spec || (W ? W.env(R, rough) : env(R, rough))).mul(F0.mul(ab.x).add(ab.y)).mul(occ)); c.addAssign(lamp.mul(A).mul(F0.mul(ab.x).add(ab.y)).mul(metal.mul(1.3).add(.35))); // 燈帶的鏡面以局部輻照度近似
  const sv = U.sp.xyz.sub(positionWorld).toVar(), sd = length(sv), sl = sv.div(sd), si = vec3(U.spc).mul(U.sp.w.div(sd.mul(sd).mul(.05).add(6))); c.addAssign(si.mul(alb.mul(metal.oneMinus()).mul(max(dot(N, sl), 0)).add(F0.mul(ggx(N, V, sl, rough.max(.18)))))); return c;
}

// 塔內活動剛體。參數可用 TSL 節點，顏色為線性 RGB，法線為世界座標。
export function pyramidMat({ albedo = vec3(.24), roughness = .5, metalness = 0, normal = normalWorld, emission = vec3(0) } = {}) {
  const m = basic(fog(Fn(() => {
    const N = normalize(normal).toVar(), V = normalize(cameraPosition.sub(positionWorld)).toVar();
    const E = vec3(.05, .042, .095).add(roseWash(positionWorld, N));
    const c = shade({ alb: vec3(albedo), rough: float(roughness), metal: float(metalness), N, V,
      E, A: float(0), lamp: WARM, occ: float(1), W: { pyramid: true, env } });
    return c.add(emission);
  })()));
  m.maskNode = portalMask();
  return m;
}

/* ---------- 龜裂沙漠：鹽殼、裂縫、積水 ---------- */
const logoUV = Fn(([p]) => vec2(p.x.sub(15.4).div(58).add(.5), p.y.add(74 - 11.2).div(-58).add(.5))); // 斜光把塔頂的玻璃投到沙地上
export const roseWash = Fn(([P, N]) => { const D = vec3(...LOGO.c).sub(P).toVar(), l = length(D), q = P.xz.sub(vec2(LOGO.c[0], LOGO.c[2])).mul(vec2(1, -1)).div(124).add(.5), a = texture(T.logo, q).level(float(5.2)).toVar(), w = min(a.r, min(a.g, a.b)); const v = a.rgb.sub(w.mul(.6)); return mix(vec3(dot(v, vec3(.333))).mul(vec3(1.06, .98, .94)), v, .24).mul(.95).add(vec3(.07, .065, .07)).mul(max(dot(N, D.div(l)), 0).mul(.85).add(.15)).mul(float(1).div(l.mul(l).mul(.0011).add(1))).mul(U.logo); });
const logoWash = Fn(([p, lod]) => { const q = logoUV(p).toVar(), a = texture(T.logo, q).level(lod).toVar(), e = smoothstep(.5, .40, max(abs(q.x.sub(.5)), abs(q.y.sub(.5)))); const w = min(a.r, min(a.g, a.b)); return a.rgb.sub(w.mul(.72)).mul(a.a).mul(e); });
const floorE = tag => { const s = texture(T['fl' + tag], clamp(vec2(positionWorld.x.add(64).div(128), positionWorld.z.add(140).div(184)), .004, .996)).rgb; return s.mul(s).mul(K['fl' + tag]); };
export function groundMat(hi, low) {
  const rf = hi ? reflector({ resolutionScale: .5, generateMipmaps: true, bounces: false }) : null; if (rf) rf.target.rotateX(-PI / 2);
  const m = basic(fog(Fn(() => {
    const P = positionWorld, p = P.xz.toVar(), V = normalize(cameraPosition.sub(P)).toVar(), dist = length(cameraPosition.sub(P)).toVar(), dusk = float(1).sub(U.day).toVar(), near = smoothstep(60, 8, dist).toVar();
    const q2 = vec2(p.x.mul(.819).sub(p.y.mul(.574)), p.x.mul(.574).add(p.y.mul(.819))).toVar(), mac = nz3(p.div(23)).x.mul(.8).toVar(), m1 = smoothstep(-.10, .10, mac).toVar();
    const alb = mix(texture(T.g, p.div(5.6)).rgb, texture(T.g, q2.div(8.7).add(.37)).rgb, m1).toVar(), nn = mix(texture(T.gn, p.div(5.6)), texture(T.gn, q2.div(8.7).add(.37)), m1).toVar(), st = texture(T.st, p.div(1.9)).toVar();
    alb.mulAssign(vec3(1.14, .93, .84)); alb.mulAssign(nz3(p.div(7.3)).y.mul(.22).add(.92).add(mac.mul(.35))); alb.assign(mix(alb, vec3(.62, .55, .48), smoothstep(.18, .42, mac).mul(.38))); alb.mulAssign(st.r.mul(.5).add(.75)); // 鹽霜與細砂
    const crack = nn.b.toVar(), pud = nz3(p.div(vec2(8.5, 13)).add(3.1)).z.mul(.62).sub(.05).sub(smoothstep(26, 50, abs(p.x)).mul(.5)).sub(smoothstep(30, 50, p.y).mul(.6)).sub(smoothstep(-112, -128, p.y).mul(.5)).toVar();
    const wet = smoothstep(.025, .115, pud.add(crack.mul(.10)).sub(st.b.mul(.05))).mul(U.wet).toVar(), damp = smoothstep(-.14, .055, pud).mul(U.wet).toVar(); alb.mulAssign(mix(1, .42, damp)); alb.mulAssign(mix(1, .45, wet)); // 濕土先變深，再積成水面
    const ripT = nz3(p.mul(1.1).add(U.t.mul(.10))).xy.add(nz3(p.yx.mul(1.7).sub(U.t.mul(.13))).yz).mul(.0055).mul(near), nx = nn.rg.sub(.5).mul(-1.7).mul(near.mul(.85).add(.15)), dn = low ? vec2(0) : texture(T.stn, p.div(1.9)).rg.sub(.5).mul(.7).mul(near);
    const N = normalize(vec3(mix(nx.x.add(dn.x), ripT.x, wet), 1, mix(nx.y.add(dn.y), ripT.y, wet))).toVar(), rough = mix(mix(float(.92), st.g.mul(.18).add(.30), damp), st.g.mul(.048).add(.032), wet).toVar();
    const E = floorE('D').mul(1.55).mul(dusk).add(floorE('Y').mul(U.day)).toVar(), A = floorE('A').mul(U.lines).mul(dusk).mul(2.2).mul(mix(1, .30, wet)).toVar(), bent = max(N.y, 0); E.mulAssign(mix(float(1), bent.mul(bent), near)); E.mulAssign(crack.mul(-.72).mul(wet.oneMinus()).add(1));
    const nave = smoothstep(-12, -22, p.y).mul(smoothstep(-134, -124, p.y)); E.addAssign(logoWash(p, float(3.0)).mul(.50).mul(U.logo).mul(nave).mul(dusk));
    const R = reflect(V.negate(), N).toVar(); let spec = (low ? PY.puddle : PY.localSpec)(P, R, rough, env(R, rough), dusk);
    if (rf) {
      rf.uvNode = rf.uvNode.add(N.xz.mul(.33).mul(wet.mul(.7).add(.3)));
      rf.levelNode = rough.mul(6.8);
      spec = mix(spec, clamp(rf.rgb, 0, 30), mix(damp.mul(.46), 1, wet).mul(smoothstep(70, 46, abs(p.x))));
    }
    const c = shade({ alb, rough, metal: float(0), N, V, E, A, lamp: vec3(1), occ: float(1).sub(crack.mul(.8).mul(wet.oneMinus())).mul(mix(.45, 1, wet)), spec }).toVar();
    const gd = length(vec2(p.x.mul(.62), p.y.sub(2))), pul = nz3(p.mul(.21).add(U.t.mul(.06))).x.mul(.5).add(.5); c.addAssign(vec3(1.5, .30, .07).mul(pow(crack, 2.2)).mul(exp(gd.mul(-.15))).mul(sat(pul)).mul(U.hell).mul(.55).mul(wet.oneMinus())); return c; // 門前裂縫的餘燼
  })())); m.userData.rf = rf; return m;
}

/* ---------- 建築與道具：依材質名稱取參數，三平面細部 ---------- */
export const lineCol = Fn(([x]) => mix(vec3(1.0, .15, .22), vec3(.16, .16, 1.0), smoothstep(-13, 13, x)));
const WARM = vec3(1.0, .70, .43), MATS = { // 反照率、粗糙、金屬、細部尺度
  precast: [[.32, .304, .284], .78, 0, 1.08], lens: [[.28, .22, .16], .16, 0, 2], glazing: [[.048, .068, .093], .12, 0, 1.5], steel: [[.49, .46, .40], .31, .91, 1.9],
  basalt: [[.082, .074, .086], .62, 0, .42], rock: [[.20, .145, .115], .88, 0, .55], sand: [[.50, .36, .25], .93, 0, .5], gilt: [[.86, .60, .27], .34, 1, .9], brass: [[.80, .58, .28], .30, 1, 1.2], iron: [[.17, .16, .165], .52, .85, 1.1], metal: [[.50, .50, .52], .42, .9, 1.1], canvas: [[.60, .53, .41], .90, 0, 1.6], wood: [[.26, .155, .085], .72, 0, 1.3], red: [[.50, .030, .035], .45, 0, 1.4], cloth: [[.075, .10, .17], .85, 0, 1.8], paper: [[.74, .68, .56], .9, 0, 1.5], paint: [[.56, .545, .50], .46, 0, 1.0], rubber: [[.030, .030, .034], .58, 0, 1.4], plant: [[.075, .19, .05], .62, 0, 1.6], soil: [[.060, .040, .028], .95, 0, 2], conc: [[.345, .330, .305], .84, 0, .80]
};
function portalMask() {
  const C = cameraPosition, d = positionWorld.sub(C), t = float(-13).sub(C.z).div(d.z), h = C.add(d.mul(t));
  return C.z.lessThan(-12.5).or(abs(h.x).lessThan(8.6).and(h.y.lessThan(10.5)));
}
export function stoneMat(o) {
  const glass = o.mn === 'glazing' || o.mn === 'lens', sand = o.gate && o.mn === 'sand';
  const [c0, r0, m0, sc0] = MATS[o.mn] || MATS.basalt, sc = sc0 * (o.sc || 1), k = o.k, bob = o.bob ? bobPos() : null;
  const m = basic(fog(Fn(() => {
    const P = positionWorld, G = positionGeometry, ng = normalGeometry, N0 = normalize(normalWorld).toVar(), V = normalize(cameraPosition.sub(P)).toVar(), dusk = float(1).sub(U.day), dist = length(cameraPosition.sub(P)), near = smoothstep(46, 7, dist).toVar(); const flip = select(dot(N0, V).lessThan(0), float(-1), float(1)).toVar();
    const lp = (o.mobile && o.gate ? G.mul(vec3(1, 1.14, 1)) : G).mul(sc).toVar(), w = pow(abs(ng), vec3(6)).toVar(); w.divAssign(w.x.add(w.y).add(w.z)); const tri = (t, s) => texture(t, lp.zy.mul(s)).rgb.mul(w.x).add(texture(t, lp.xz.mul(s)).rgb.mul(w.y)).add(texture(t, lp.xy.mul(s)).rgb.mul(w.z)); const s = tri(T.st, 1).toVar(), big = tri(T.st, .13).toVar();
    const tn = (q) => texture(T.stn, q).xy.sub(.5).mul(2), a = tn(lp.zy).mul(w.x), b = tn(lp.xz).mul(w.y), c1 = tn(lp.xy).mul(w.z), amt = o.gate ? near.mul(glass ? .011 : sand ? .08 : m0 ? .062 : .23).add(glass ? .003 : .025) : near.mul(m0 ? .22 : o.mn === 'conc' ? .26 : .62).add(o.mn === 'conc' ? .04 : .10), dg = vec3(b.x.add(c1.x), a.y.add(c1.y), a.x.add(b.y)).mul(amt).toVar(), iR = attribute('iR', 'vec2'); // 局部法線 → 依實例的 Y 旋轉
    const N = normalize(N0.add(vec3(dg.x.mul(iR.x).add(dg.z.mul(iR.y)), dg.y, dg.z.mul(iR.x).sub(dg.x.mul(iR.y))))).mul(flip).toVar();
    const alb = vec3(...c0).mul(s.r.mul(.95).add(.52)).mul(big.r.mul(1.1).add(.45)).toVar(), rough = clamp(float(r0).add(s.g.sub(.62).mul(.42)).add(big.g.sub(.62).mul(.35)), .08, 1).toVar(), metal = float(m0).toVar();
    if (glass) {
      alb.assign(vec3(...c0).mul(big.r.mul(.19).add(.9)));
      rough.assign(float(r0).add(big.g.sub(.5).mul(.072)).add(s.g.sub(.5).mul(.04)));
    } else if (sand) {
      const wave = G.x.mul(.8).add(G.z).mul(38).add(nz3(G.xz.mul(.8)).x.mul(2.4)).toVar();
      const ripple = sin(wave).mul(near).mul(smoothstep(.38, .0, fwidth(wave).mul(.1)));
      N.assign(normalize(N.add(vec3(.035, 0, .046).mul(ripple))));
      alb.assign(vec3(.46, .334, .227).mul(s.r.mul(.33).add(.83)).mul(big.g.mul(.25).add(.86)).mul(ripple.mul(.043).add(1)));
      rough.assign(s.g.mul(.13).add(.83));
    } else if (o.mn === 'precast') {
      alb.assign(vec3(...c0).mul(s.r.mul(.3).add(.84)).mul(big.r.mul(.22).add(.89)));
      rough.assign(s.g.mul(.22).add(.62));
    } else if (o.gate && m0) {
      // 面向天空的折邊積水，立面保留拉絲痕。鏽色只出現在積水和氧化重合處。
      const polish = nz3(vec2(G.x.add(G.z).mul(1.35), G.y.mul(52))).x.mul(near);
      const patina = smoothstep(.694, .97, big.b.add(s.b.sub(.5).mul(.22))).mul(max(N.y, 0).mul(.29).add(.075)).toVar();
      alb.assign(mix(vec3(...c0).mul(s.r.mul(.18).add(.91)).mul(big.r.mul(.27).add(.87)), vec3(.20, .105, .053), patina));
      rough.assign(clamp(float(r0).add(polish.mul(.15)).add(big.g.sub(.58).mul(.18)).add(patina.mul(.31)), .18, .76));
      metal.mulAssign(patina.mul(.78).oneMinus());
    } else if (m0) { const tar = smoothstep(.50, .78, big.b.add(s.b.sub(.5).mul(.6))).toVar(); alb.assign(mix(alb, vec3(.10, .066, .045), tar.mul(.75))); rough.assign(mix(rough, .82, tar)); metal.assign(mix(metal, metal.mul(.35), tar)); } // 氧化
    if (!o.W && (o.mn === 'basalt' || o.mn === 'rock')) { const streak = nz3(vec2(G.x.add(G.z).mul(1.9), G.y.mul(.16))).y.mul(.5).add(.5); alb.mulAssign(mix(1, .62, smoothstep(.55, .9, streak).mul(w.y.oneMinus()))); const du = smoothstep(.55, .92, ng.y).mul(smoothstep(.30, .62, big.b.add(.12))).toVar(); alb.assign(mix(alb, vec3(.34, .25, .185).mul(s.r.mul(.6).add(.7)), du.mul(.62))); rough.assign(mix(rough, .93, du)); } // 雨痕與落沙
    if (o.W && (o.mn === 'paint' || o.mn === 'red')) { const ch = smoothstep(.72, .84, s.b.mul(.55).add(big.b.mul(.62))).toVar(), gr = smoothstep(.35, .8, big.g); alb.mulAssign(gr.mul(.35).add(.72)); alb.assign(mix(alb, vec3(.16, .145, .135), ch.mul(.85))); rough.assign(mix(rough, .42, ch)); metal.assign(ch.mul(.75)); } // 烤漆磨到見底材
    if (o.mn === 'conc') { // 清水混凝土：模板分割、木紋、繫桿孔、施工縫、雨痕
      alb.assign(vec3(...c0).mul(s.r.mul(.30).add(.82)).mul(nz3(vec2(G.x.add(G.z).div(17), G.y.div(13))).z.mul(.22).add(1))); rough.assign(float(r0).add(s.g.sub(.62).mul(.18)));
      const side = w.y.oneMinus().toVar(), hx = select(abs(ng.x).greaterThan(abs(ng.z)), G.z, G.x).toVar(), pv = vec2(hx.div(1.9), G.y.div(.95)).toVar(), c = floor(pv).toVar(), f = fract(pv).toVar(), fw = fwidth(pv).toVar(), h = hash(c.x.add(c.y.mul(57)).add(4096).abs().toUint()).toVar(), fd = smoothstep(.45, .06, max(fw.x, fw.y)).mul(side).toVar();
      const ed = min(min(f.x, f.x.oneMinus()).mul(1.9), min(f.y, f.y.oneMinus()).mul(.95)), ln = smoothstep(.022, .004, ed).toVar(), tq = abs(f.sub(.5)).sub(vec2(.32, .26)).mul(vec2(1.9, .95)), hole = (o.gate ? smoothstep(.019, .009, length(tq)).mul(smoothstep(.047, .009, max(fw.x.mul(1.9), fw.y.mul(.95)))) : smoothstep(.042, .026, length(tq))).toVar(), bd = fract(G.y.mul(7.4)), bh = hash(floor(G.y.mul(7.4)).add(c.x.mul(31)).add(9000).abs().toUint());
      alb.mulAssign(mix(1, h.mul(.34).add(.80), fd)); alb.mulAssign(mix(float(1), bh.mul(.20).add(.90).sub(smoothstep(.10, .0, bd).mul(.16)), near.mul(fd))); alb.mulAssign(mix(1, .42, ln.mul(fd))); alb.mulAssign(mix(1, .22, hole.mul(fd)));
      if (o.gate) {
        // 大板內的模板拼縫寬約 1.5 cm，投影小於一像素就淡出。外牆孔緣保留一圈填補痕。
        const small = fract(pv.mul(5)), delta = abs(small.sub(.5)).negate().add(.5);
        const slot = smoothstep(.0036, .0007, min(delta.x.mul(.38), delta.y.mul(.19)));
        const close = near.mul(side).mul(smoothstep(.012, .0016, max(fw.x, fw.y)));
        const ring = smoothstep(.005, .001, abs(length(tq).sub(.019)));
        alb.mulAssign(float(1).add(ring.mul(.19).sub(slot.mul(.23)).mul(close)));
      }
      const st1 = nz3(vec2(G.x.add(G.z).mul(.95), G.y.mul(.055))).y.mul(.5).add(.5), st2 = nz3(vec2(G.x.sub(G.z).mul(2.7), G.y.mul(.11)).add(.4)).x.mul(.5).add(.5); alb.mulAssign(mix(float(1), vec3(.40, .37, .35), smoothstep(.52, .92, st1).mul(side).mul(.85))); alb.assign(mix(alb, vec3(.46, .44, .41), smoothstep(.70, .95, st2).mul(side).mul(.30))); alb.assign(mix(alb, vec3(.21, .115, .06), smoothstep(.80, 1.0, st2.mul(st1).mul(1.5)).mul(side).mul(.5)));
      const du = smoothstep(.55, .92, ng.y).mul(smoothstep(.0, .5, s.b.add(.2))); alb.assign(mix(alb, vec3(.34, .25, .185).mul(s.r.mul(.6).add(.7)), du.mul(.55))); rough.assign(clamp(rough.sub(smoothstep(.52, .92, st1).mul(side).mul(.22)), .35, 1));
    }
    if (o.mn === 'wood') alb.mulAssign(nz3(vec2(G.x.add(G.z).mul(1.5), G.y.mul(18))).x.mul(.25).add(.92)); if (o.mn === 'canvas') alb.mulAssign(sin(G.x.mul(420)).mul(sin(G.y.mul(420))).mul(.05).add(.95));
    const lm = uv(), dec = (t, kk) => { const x = texture(t, lm).rgb; return x.mul(x).mul(kk); }, E = (o.D ? dec(o.D, k.D).mul(o.eg ?? 1) : vec3(.05, .042, .095)).mul(dusk).toVar(); if (o.Y) E.addAssign(dec(o.Y, k.Y).mul(U.day)); else E.addAssign(vec3(.42, .43, .47).mul(U.day)); const A = o.A ? pow(texture(o.A, lm).r, 2).mul(k.A).mul(o.gA ?? 1).mul(U.lines).mul(mix(1, .25, U.day)) : float(0);
    E.mulAssign(s.b.mul(.5).add(.72)); const occ = sat(dot(E, LUM).mul(mix(float(26), 2.6, U.day))).mul(.9).add(.05), lamp = o.W ? o.W.lamp : o.warm ? WARM : lineCol(P.x);
    if (o.gate && !o.D || o.mobile || o.W?.passage) {
      const probeP = o.W?.passage ? P.add(vec3(0, 0, -22)) : P;
      const gi = PY.indirect(probeP, N).mul(dusk);
      E.addAssign(gi.mul(o.gate ? 1.65 : 1.32));
      if (o.gate) {
        const nL = max(dot(N, vec3(-.55, .63, .56)), 0);
        if (o.service) E.addAssign(vec3(.31, .272, .21).mul(smoothstep(.01, .37, G.y)).mul(dusk));
        E.mulAssign(nL.mul(.88).add(.58));
        E.addAssign(vec3(.032, .022, .012).mul(nL).mul(dusk));
      }
    }
    if (o.rose) E.addAssign(roseWash(P, N).mul(o.rose).mul(dusk));
    if (o.wash) E.addAssign(logoWash(P.xz, float(4.6)).mul(max(N.y, 0).mul(.8).add(.10)).mul(.42).mul(U.logo).mul(dusk));
    const back = max(dot(N, vec3(0, .12, -.99)), 0); E.addAssign(vec3(.34, .10, .045).mul(back).mul(dusk).mul(o.gate ? .54 : (o.rim ?? 0)).mul(occ)); // 朝地平線那面吃到餘暉
    if (o.W) E.addAssign(o.W.sun(N, P).mul(occ.mul(.6).add(.4)));
    const spec = o.gate && (m0 || glass) ? PY.localSpec(P, reflect(V.negate(), N), rough, env(reflect(V.negate(), N), rough), dusk) : null;
    const r = shade({ alb, rough, metal, N, V, E, A, lamp, occ, spec, W: o.W });
    if (o.gate && (m0 || glass)) {
      const key = vec3(-.55, .63, .56);
      r.addAssign(vec3(.19, .156, .118).mul(ggx(N, V, key, max(rough, .22))).mul(glass ? .044 : .36).mul(occ));
      if (glass) r.addAssign(spec.mul(.13).mul(occ));
    }
    if (o.mn === 'lens') {
      const flux = o.utility ? float(.66) : o.service ? mix(.54, 1.55, smoothstep(2, 20, dist)) : mix(1.51, 5.48, smoothstep(4, 49, dist));
      r.addAssign(vec3(1, .654, .367).mul(flux).mul(U.lines).mul(s.r.mul(.24).add(.875)));
    }
    if (o.service && m0) {
      const strip = smoothstep(.26, .0, abs(G.y.sub(.27))).mul(max(N.z, 0));
      r.addAssign(vec3(.078, .054, .03).mul(strip).mul(U.lines).mul(metal));
    }
    if (o.mn === 'canvas') r.addAssign(vec3(1, .52, .20).mul(alb).mul(exp(length(G.sub(vec3(.35, .75, -.5))).pow(2).mul(-.75))).mul(1.1).mul(U.lines).mul(dusk)); return r; // 帳篷透光
  })(), 1, o.W), { side: THREE.DoubleSide }); if (o.portal) m.maskNode = portalMask(); if (bob) m.positionNode = bob; return m;
}
export const bobPos = () => { const ph = attribute('iPh', 'float'); return positionLocal.add(vec3(sin(U.t.mul(.31).add(ph.mul(2.3))).mul(.035), sin(U.t.mul(.52).add(ph)).mul(.085), 0).mul(U.calm)); };
export const bobAt = (ph, t, calm, v) => v.set(Math.sin(t * .31 + ph * 2.3) * .035 * calm, Math.sin(t * .52 + ph) * .085 * calm, 0);
export function lineMat(o = {}) {
  const m = basic(fog(Fn(() => { const P = positionWorld, k = sin(P.y.mul(.35).sub(U.t.mul(.9)).add(P.z.mul(.42))).mul(.5).add(.5), c = o.W ? o.W.lamp : o.warm ? vec3(1, .66, .36) : lineCol(P.x); return mix(c, vec3(1), o.warm ? .10 : .04).mul(o.warm ? float(1) : pow(k, 4).mul(.55).add(.78)).mul(o.gain ?? 2.2).mul(U.lines); })(), .6, o.W), { side: THREE.DoubleSide }); if (o.portal) m.maskNode = portalMask(); if (o.bob) m.positionNode = bobPos(); return m;
}

/* ---------- 頭頂的彩繪玻璃：官方 Logomark 原檔 ---------- */
export function logoMat(layer) { // layer 0 為正面，其餘為玻璃厚度
  const m = basic(Fn(() => {
    const q = uv().toVar(), a = texture(T.logo, q).toVar(), ln = texture(T.logoLine, q).a.toVar(), s = texture(T.surf, q.mul(5)).toVar(), s2 = texture(T.surf, q.mul(17)).toVar();
    const lum = dot(a.rgb, vec3(.333)), white = smoothstep(.86, 1.0, min(a.r, min(a.g, a.b))).toVar(), glassy = s.b.mul(.62).add(s2.b.mul(.34)).add(.50).toVar(), r = length(q.sub(.5)).mul(2 / .40);
    const flow = nz3(q.mul(5.5).add(U.t.mul(.05))).x.mul(.16).add(1);
    const inL = smoothstep(1.16, 1.12, r).toVar(); const c = a.rgb.mul(mix(vec3(.80), vec3(1), inL)).mul(glassy).mul(flow).mul(mix(float(1.22), float(.62), white)).toVar(); c.mulAssign(float(1).sub(ln.mul(.88))); if (layer) c.mulAssign(.34);
    // 中央白色是透光的白玻璃：看得見後方極光，表面有吹製玻璃的波紋
    const V = normalize(positionWorld.sub(cameraPosition)), rip = nz3(q.mul(9).add(U.t.mul(.03))).toVar(), through = env(vec3(V.x.add(rip.x.mul(.02)), V.y.add(rip.y.mul(.02)), V.z), float(.18)).mul(.75).add(aur(V).mul(1.6)), ring = pow(sat(sin(r.mul(38).add(rip.x.mul(.5))).mul(.5).add(.5)), 6).mul(.10);
    const moon = exp(r.mul(r).mul(-7)).mul(.035).add(exp(r.mul(r).mul(-70)).mul(.75)).toVar(), lens = through.add(vec3(.62, .74, 1).mul(moon)).add(vec3(.05, .055, .08).mul(ring)); // 中央是透明的吹製玻璃，月光從後面透過來
    c.assign(mix(c, lens, white.mul(smoothstep(1.02, .72, r))));
    return c.mul(U.logo).mul(.40);
  })(), { side: THREE.DoubleSide, alphaTest: .5 }); m.maskNode = portalMask();
  // 彩繪玻璃保留原始分色。以 HDR 目標的 alpha 標示已通過透明測試的玻璃，RGB 不動。
  m.outputNode = vec4(output.rgb, 0);
  const al = texture(T.logo, uv()); m.opacityNode = layer ? al.a.mul(smoothstep(1.0, .90, min(al.r, min(al.g, al.b)))) : al.a; return m;
}
/* ---------- 書 ---------- */
export function bookMat(part, tF, tS, uHov) {
  const m = basic(fog(Fn(() => {
    const iF = attribute('iF', 'vec4'), iS = attribute('iS', 'vec4'), iB = attribute('iB', 'vec4'), iN = attribute('iN', 'vec3'), iC = attribute('iC', 'vec4'), L0 = positionGeometry, n0 = normalGeometry, alb = vec3(iB.xyz).toVar(), foil = float(0).toVar(), wear = texture(T.st, L0.xy.mul(.55).add(iC.zw)).toVar();
    if (part === 0) {
      const v = clamp(float(.5).sub(L0.y.div(1.15)), .002, .998), sp = texture(tS, iS.xy.add(vec2(clamp(L0.z.div(.24).add(.5), .02, .98), v).mul(iS.zw))), fr = texture(tF, iF.xy.add(vec2(clamp(L0.x.div(.82).add(.5), .004, .996), v).mul(iF.zw))); const tx = vec4(alb, 0).toVar();
      tx.assign(select(n0.x.lessThan(-.25).and(L0.x.lessThan(-.30)), sp, select(n0.z.greaterThan(.4), fr, tx))); foil.assign(smoothstep(.02, .09, length(tx.rgb.sub(iB.xyz)))); alb.assign(tx.rgb);
      const edge = smoothstep(.515, .575, abs(L0.y)).max(smoothstep(.085, .118, abs(L0.z)).mul(step(L0.x, -.30))).toVar(); alb.mulAssign(float(1).sub(smoothstep(.022, 0, abs(L0.x.add(.325))).mul(.4))); alb.assign(mix(alb, alb.mul(.7).add(vec3(.10, .075, .05)), edge.mul(smoothstep(.35, .65, wear.b)).mul(.75))); alb.mulAssign(wear.r.mul(.75).add(.62)); // 書角與書脊磨白
    } else if (part === 1) alb.assign(vec3(.56, .46, .32).mul(select(abs(n0.z).greaterThan(.5), float(1), sin(L0.z.mul(900).add(sin(L0.y.mul(7)).mul(1.5))).mul(.16).add(.84))).mul(wear.r.mul(.5).add(.75)));
    const N = normalize(normalWorld).toVar(), V = normalize(cameraPosition.sub(positionWorld)).toVar(), wv = sin(L0.x.add(L0.z).mul(330)).mul(sin(L0.y.mul(330))).mul(.05).mul(smoothstep(6, 2, length(cameraPosition.sub(positionWorld)))); alb.mulAssign(wv.add(1));
    const inS = iC.x, up = sat(L0.y.div(1.15).add(.5)), L = normalize(iN.mul(.62).add(vec3(0, .85, 0))), nl = sat(dot(N, L).mul(.8).add(.2)), hov = select(abs(iB.w.sub(uHov)).lessThan(.5), float(1), float(0));
    const E = vec3(.050, .040, .090).mul(mix(1, .42, inS)).mul(N.y.mul(.3).add(.8)).toVar(), A = nl.mul(mix(float(.26), pow(up, 1.6).mul(.95).add(.26), inS)).mul(U.lines).mul(.92).toVar(); A.addAssign(hov.mul(.55)); E.addAssign(logoWash(positionWorld.xz, float(5.5)).mul(max(N.y, 0).add(.10)).mul(.25).mul(U.logo).mul(inS.oneMinus().mul(.7).add(.3)));
    E.addAssign(PY.indirect(positionWorld, N).mul(mix(1.16, .49, inS)));
    const rough = mix(clamp(wear.g.mul(.5).add(.42), .4, .95), .34, foil), metal = foil.mul(part === 0 ? .55 : 0); return shade({ alb, rough, metal, N, V, E, A, lamp: WARM, occ: mix(.9, .35, inS) });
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
    const c = vec3(.012, .009, .012).add(t.mul(rnd).mul(near.mul(.42).add(.42).add(hi.mul(.8))).mul(inn)).add(vec3(.9, .30, .30).mul(.07).mul(smoothstep(.10, 0, hole)).mul(inn.oneMinus())).toVar();
    const fr = pow(sat(float(1).sub(max(dot(N, V), 0))), 5).mul(.9).add(.045); c.addAssign(sky(reflect(V.negate(), N)).mul(fr).mul(.55)); return c;
  })(), .8), { side: THREE.DoubleSide });
}
/* ---------- 紀錄片畫面 ---------- */
export function screenMat(tex, grid, uHov, uSel) {
  const m = basic(fog(Fn(() => { const id = floor(attribute('iId', 'float').add(.5)), q = uv(), cell = vec2(mod(id, grid[0]), floor(id.div(grid[0]))); const t = texture(tex, cell.add(vec2(clamp(q.x, .003, .997), clamp(q.y.oneMinus(), .003, .997))).div(vec2(grid[0], grid[1]))).rgb; const hi = max(select(abs(id.sub(uHov)).lessThan(.5), float(1), float(0)), select(abs(id.sub(uSel)).lessThan(.5), float(1), float(0))); return t.mul(hi.mul(.45).add(1.12)); })(), .5)); m.positionNode = bobPos(); return m;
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
  m.positionNode = P; m.scaleNode = r.mul(r).mul(r).mul(.022).add(.0045); const d = length(P.sub(cameraPosition)); m.colorNode = Fn(() => { const a = smoothstep(.5, .05, length(uv().sub(.5))), near = smoothstep(.4, 2.2, d).mul(smoothstep(21, 9, d)); const col = mix(mix(vec3(1.25, .38, .30), vec3(.50, .40, 1.7), h(11)), vec3(.95, .80, .62), U.day); return vec4(col.mul(a).mul(near).mul(sp.mul(.20).add(.16)).mul(mix(1, .28, U.day)), 1); })();
  const s = new THREE.Sprite(m); s.count = N; s.frustumCulled = false; s.renderOrder = 8; return { init, step: step_, s };
}
/* ---------- 畫面管線：環境遮蔽 → 體積光 → 時間抗鋸齒 → 泛光 → 底片色調 ---------- */
export const PU = { jitter: uniform(new THREE.Vector2()), exp: uniform(1), flash: uniform(0), kick: uniform(0), asp: uniform(1.6), vig: uniform(1), flashCol: uniform(new THREE.Color(1, .93, .86)), pInv: uniform(new THREE.Matrix4()), proj: uniform(new THREE.Matrix4()), cam: uniform(new THREE.Matrix4()), prev: uniform(new THREE.Matrix4()), fr: uniform(0), hist: uniform(0), px: uniform(new THREE.Vector2(1, 1)), vol: uniform(0), ao: uniform(1), sharp: uniform(.22), sat: uniform(1.16) };
const ok3 = Fn(([c]) => { const m = uint(0x7f800000), b = v => floatBitsToUint(v).bitAnd(m).equal(m); return select(b(c.x).or(b(c.y)).or(b(c.z)), vec3(0), clamp(c, 0, 40)); });
export const clean = n => vec4(ok3(n.rgb), 1);
const quad = fn => { const m = new THREE.NodeMaterial(); m.fragmentNode = fn(); m.depthTest = m.depthWrite = false; return new THREE.QuadMesh(m); };
const ign = (p, f) => fract(fract(dot(p.add(f.mul(5.588238)), vec2(.06711056, .00583715))).mul(52.9829189));
export function aoQuad(dep) { // 半解析度地平線遮蔽，雜訊交給 TAA 收斂
  return quad(Fn(() => {
    // 半尺寸像素正好落在四個深度像素的交界。重建位置和讀取深度都要對準同一個像素中心。
    const e = PU.px, snap = q => floor(q.div(e)).add(.5).mul(e), u = snap(uv().add(e.mul(.25))).toVar(), z = dep.sample(u).r.toVar(), res = float(1).toVar();
    If(z.lessThan(.99999), () => {
      const P = getViewPosition(u, z, PU.pInv).toVar(), at = o => { const q = snap(u.add(o)).toVar(); return getViewPosition(q, dep.sample(q).r, PU.pInv); };
      const xr = at(vec2(e.x, 0)).sub(P).toVar(), xl = P.sub(at(vec2(e.x.negate(), 0))).toVar(), yr = at(vec2(0, e.y)).sub(P).toVar(), yl = P.sub(at(vec2(0, e.y.negate()))).toVar(); const dx = select(abs(xr.z).lessThan(abs(xl.z)), xr, xl), dy = select(abs(yr.z).lessThan(abs(yl.z)), yr, yl), N = normalize(cross(dy, dx)).toVar(); N.assign(select(dot(N, P).greaterThan(0), N.negate(), N));
      const j = ign(screenCoordinate.xy, PU.fr).toVar(), rad = float(.85).div(P.z.negate().max(.4)).mul(PU.proj.element(1).element(1)).mul(.5).min(.22).toVar(), occ = float(0).toVar();
      Loop({ start: int(0), end: int(5), type: 'int' }, ({ i }) => { const a = float(i).add(j).mul(2 * PI / 5), dir = vec2(cos(a).div(PU.asp), sin(a)), hz = float(0).toVar();
        for (let k = 1; k <= 4; k++) { const s = fract(j.mul(7.31).add(k * .37)).add(k - 1).add(.15).div(4), v = at(dir.mul(rad).mul(s.mul(s).add(.02))).sub(P).toVar(), l = length(v).add(1e-4).toVar(); hz.assign(max(hz, dot(N, v).div(l).sub(.10).mul(sat(float(1).sub(l.div(.95)))))); } occ.addAssign(hz); });
      res.assign(pow(sat(float(1).sub(occ.div(5).mul(1.55))), 1.35)); res.assign(mix(res, 1, smoothstep(30, 60, P.z.negate())));
    }); return vec4(res, z, 0, 1);
  }));
}
export function lightQuad(col, dep, ao, steps) { // 合成遮蔽並走一遍體積光：從彩繪玻璃投下、帶著玻璃顏色的光束
  return quad(Fn(() => {
    const u = uv().toVar(), src = col.sample(u).toVar(), grade = step(.5, src.a), c = ok3(src.rgb).toVar(), z = dep.sample(u).r.toVar(); if (ao) { const l = dot(c, LUM); c.mulAssign(mix(float(1), ao.sample(u).r, PU.ao.mul(smoothstep(1.4, .35, l)))); }
    If(PY.zone.greaterThan(0).and(z.lessThan(.99999)), () => {
      const p = getViewPosition(u, z, PU.pInv).toVar(), W = PU.cam.mul(vec4(p, 1)).xyz.toVar();
      const jitter = ign(screenCoordinate.xy, PU.fr).toVar();
      const darken = s => { c.mulAssign(s.mul(smoothstep(1.55, .17, dot(c, LUM))).oneMinus()); };
      if (ao) If(PY.level.greaterThan(0), () => { darken(PY.occlusion(W, jitter, PY.level)); })
        .Else(() => { darken(PY.contact(W, jitter)); });
      else darken(PY.contact(W, jitter));
      const tower = smoothstep(-10, -38, W.z).mul(smoothstep(-5, -20, PU.cam.element(3).z)).mul(grade);
      const depth = smoothstep(4, 48, p.z.negate());
      c.mulAssign(mix(vec3(1), mix(vec3(1.12, 1.045, .92), vec3(.46, .75, .945), depth), tower));
      c.addAssign(vec3(.009, .018, .026).mul(depth).mul(tower));
    });
    If(PU.vol.greaterThan(.002), () => {
      const Pv = getViewPosition(u, min(z, .99999), PU.pInv), W = PU.cam.mul(vec4(Pv, 1)).xyz.toVar(), O = PU.cam.element(3).xyz.toVar(), D = W.sub(O).toVar(), L = length(D).toVar(), rd = D.div(L).toVar(), s0 = float(-132).sub(O.z).div(rd.z), s1 = float(-15).sub(O.z).div(rd.z); const far = min(L, 118).toVar(), a = clamp(min(s0, s1), 0, far).toVar(), b = clamp(max(s0, s1), 0, far).toVar(), acc = vec3(0).toVar(), j = ign(screenCoordinate.xy, PU.fr), dt = b.sub(a).div(steps).toVar();
      Loop({ start: int(0), end: int(steps), type: 'int' }, ({ i }) => { const p = O.add(rd.mul(a.add(dt.mul(float(i).add(j))))).toVar(); // 沿光束方向 (0,-.737,.676) 投回玻璃平面
        const rel = p.sub(vec3(...LOGO.c)).toVar(), nn = vec3(0, -1, 0), Ld = normalize(vec3(float(BEAM[0]).add(sin(U.t.mul(.07)).mul(.07)), BEAM[1], float(BEAM[2]).add(cos(U.t.mul(.053)).mul(.06)))), tt = dot(rel, nn).div(dot(Ld, nn)).toVar(), h = rel.sub(Ld.mul(tt)).toVar(), q = vec2(h.x.div(LOGO.R * 2.08).add(.5), float(.5).sub(h.z.div(LOGO.R * 2.08))).toVar(); // 玻璃局部座標
        const inn = step(0, tt).mul(smoothstep(.5, .47, max(abs(q.x.sub(.5)), abs(q.y.sub(.5))))), s = texture(T.logo, q).level(sat(tt.div(72)).mul(2.8).add(1.6)).toVar(), mn = min(s.r, min(s.g, s.b)), du = nz3(vec2(p.x.mul(.22).add(p.y.mul(.13)).add(U.t.mul(.05)), p.z.mul(.22).sub(p.y.mul(.09))), 0).x.mul(.55).add(.75); acc.addAssign(mix(vec3(dot(s.rgb, vec3(.333))), s.rgb.sub(mn.mul(.72)), .55).mul(s.a).mul(inn).mul(du).mul(exp(tt.mul(-.012))).mul(1)); });
      c.addAssign(acc.mul(dt).mul(PU.vol));
    }); return vec4(c, grade);
  }));
}
const toY = c => vec3(dot(c, vec3(.25, .5, .25)), dot(c, vec3(.5, 0, -.5)), dot(c, vec3(-.25, .5, -.25))), toR = c => vec3(c.x.add(c.y).sub(c.z), c.x.add(c.z), c.x.sub(c.y).sub(c.z));
export function taaQuad(cur, dep, his, low) { // 以深度重投影，YCoCg 鄰域變異數裁切防殘影
  return quad(Fn(() => {
    const u = uv().toVar(), tm = c => { const x = ok3(c); return x.div(max(x.r, max(x.g, x.b)).add(1)); }, center = cur.sample(u).toVar(), c = toY(tm(center.rgb)).toVar(), m1 = vec3(0).toVar(), m2 = vec3(0).toVar(), zc = float(1).toVar();
    for (let y = -1; y <= 1; y++) for (let x = -1; x <= 1; x++) { if (low && x && y) continue; const o = u.add(PU.px.mul(vec2(x, y))), s = (x || y) ? toY(tm(cur.sample(o).rgb)).toVar() : c; m1.addAssign(s); m2.addAssign(s.mul(s)); zc.assign(min(zc, dep.sample(o).r)); }
    m1.divAssign(low ? 5 : 9); const sd = sqrt(max(m2.div(low ? 5 : 9).sub(m1.mul(m1)), 0)).mul(1.25).add(.0015), P = getViewPosition(u.add(PU.jitter), min(zc, .999999), PU.pInv), W = PU.cam.mul(vec4(P, 1)), q = PU.prev.mul(W).toVar(), n = q.xy.div(q.w).mul(.5).add(.5), pu = vec2(n.x, n.y.oneMinus()).toVar();
    const h = toY(tm(his.sample(pu).rgb)).toVar(); const v = h.sub(m1), a = abs(v.div(sd)), k = max(a.x, max(a.y, a.z)); h.assign(m1.add(v.div(max(k, 1)))); const inb = step(0, min(pu.x, pu.y)).mul(step(max(pu.x, pu.y), 1)).mul(PU.hist), o = max(toR(mix(c, h, inb.mul(.92))), 0).toVar(); return vec4(o.div(max(float(1).sub(max(o.r, max(o.g, o.b))), .02)), center.a);
  }));
}
export function composite(tex, bloomTex) {
  return Fn(() => {
    const u = screenUV.toVar(), c0 = u.sub(.5).toVar(), r2 = dot(c0.mul(vec2(PU.asp, 1)), c0.mul(vec2(PU.asp, 1))).toVar(), k = PU.kick, ca = r2.mul(.0016).add(k.mul(r2).mul(.018)), acc = vec3(0).toVar();
    const center = tex.sample(u).toVar();
    const fetch = (q, mid = tex.sample(q)) => vec3(ok3(tex.sample(q.sub(c0.mul(ca))).rgb).r, ok3(mid.rgb).g, ok3(tex.sample(q.add(c0.mul(ca))).rgb).b);
    If(k.greaterThan(.001), () => {
      Loop({ start: int(0), end: int(8), type: 'int' }, ({ i }) => { const s = float(i).div(8).mul(k).mul(.16).mul(r2.add(.10)); acc.addAssign(fetch(u.sub(c0.mul(s)))); });
    }).ElseIf(PY.zone.greaterThan(0).and(PY.level.lessThan(.5)), () => {
      acc.assign(ok3(center.rgb).mul(8));
    }).Else(() => { acc.assign(fetch(u, center).mul(8)); });
    const c = acc.div(8).toVar(), e = PU.px, av = ok3(tex.sample(u.add(vec2(e.x, 0))).rgb).add(ok3(tex.sample(u.sub(vec2(e.x, 0))).rgb)).add(ok3(tex.sample(u.add(vec2(0, e.y))).rgb)).add(ok3(tex.sample(u.sub(vec2(0, e.y))).rgb)).mul(.25); c.assign(max(c.add(clamp(c.sub(av), c.mul(-.35), c.mul(.35)).mul(PU.sharp).mul(k.mul(3).oneMinus().max(0))), 0));
    c.addAssign(bloomTex.rgb); c.mulAssign(float(1).sub(r2.mul(.38).mul(PU.vig))); c.assign(mix(c, vec3(PU.flashCol).mul(1.6), PU.flash));
    const g = sat(agxToneMapping(c, PU.exp)).toVar(); If(PY.zone.greaterThan(0).and(center.a.greaterThan(.5)), () => {
      const y = dot(g, LUM).toVar();
      g.assign(mix(g, vec3(y), smoothstep(.35, .035, y).mul(.17)));
      g.mulAssign(mix(vec3(.925, 1.022, 1.045), vec3(1.035, 1, .947), smoothstep(.085, .59, y)));
      g.assign(pow(max(g, .00001), vec3(1.305)));
    }).Else(() => { g.assign(pow(g, vec3(1.38))); }); const l = dot(g, LUM); g.assign(sat(mix(vec3(l), g, PU.sat))); g.assign(pow(g, vec3(1 / 2.2))); // 對比略收、飽和微調
    const gr = hash(floor(u.mul(vec2(1920, 1080))).dot(vec2(1, 1920)).toUint().add(floor(U.t.mul(24)).mul(7919).toUint())).sub(.5); g.addAssign(gr.mul(.016)); return vec4(g, 1);
  })();
}
