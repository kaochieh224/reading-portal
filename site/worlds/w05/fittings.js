// 以房屋內部為座標，+Z 朝街。鑄鐵管、孔洞、壓條和接腳跟著整戶移動。
import { X, Y, Z, T } from './fabrication.js';

const { PI, cos, sin } = Math;
const deep = 0x191d19, black = 0x0a0e0c, jade = 0x3c5f4e, snow = 0xd9cba6, milk = 0x9da58a;
const chalk = 0x788975;
const seq = [jade, snow, 0x77603c, 0x945941, deep];

export function windowBay(b, x, y, z, w, h, lit, bars = false, cold = false) {
  b.panel(x, y, z, w + .24, h + .25, .095, deep, 0, .026);
  b.panel(x, y, z + .055, w, h, .047, lit ? snow : 0x293e35, cold ? 32 : lit ? 4 : 3, 0, lit ? .7 : .36);
  for (const side of [-1, 1]) {
    b.panel(x + side * (w / 2 + .029), y, z + .10, .105, h + .19, .13, milk, 0, .018);
    b.panel(x, y + side * (h / 2 + .03), z + .10, w + .025, .094, .16, milk, 0, .012);
    b.panel(x + side * w * .239, y, z + .094, .024, h, .049, deep);
  }
  b.panel(x, y, z + .115, .075, h, .08, jade, 0, .008);
  b.panel(x, y + .23 * h, z + .122, w, .062, .085, deep);
  b.panel(x, y - h / 2 - .113, z + .15, w + .38, .10, .46, snow, 0, .02);
  b.panel(x, y + h / 2 + .132, z + .15, w + .35, .09, .45, chalk, 0, .02);
  if (!bars) return;
  // 鐵花固定在窗台與上楣。
  for (const a of [-.46, 0, .46]) {
    b.panel(x, y + a * h, z + .32, w + .06, .038, .048, milk, 0, .008);
    for (const d of [-1, 1]) b.panel(x + d * w / 2, y + a * h, z + .21, .04, .038, .24, jade);
  }
  const count = Math.round(w / .21);
  for (let i = 0; i <= count; i++) {
    const px = x + (i / count - .5) * w;
    b.panel(px, y, z + .332, .033, h, .038, milk, 0, .004);
    if (b.fine && i % 2 === 1) for (const d of [-1, 1])
      b.with(T(px, y, z + .342).multiply(Z(d * .4)), () => b.panel(0, 0, 0, .034, .5, .025, snow));
  }
}

export function rail(b, x, y, z, w, h = 1, color = milk) {
  b.panel(x, y + h, z, w + .07, .075, .09, color, 0, .026);
  b.panel(x, y + h * .21, z, w, .043, .046, color);
  for (let j = 0; j <= Math.ceil(w / .21); j++) {
    b.panel(x - w / 2 + w * j / Math.ceil(w / .21), y + h / 2, z, .035, h, .04, color);
  }
  for (const d of [-1, 1]) {
    b.panel(x + d * w / 2, y + h / 2, z, .071, h, .074, jade, 0, .011);
    b.panel(x + d * w / 2, y + .035, z, .17, .07, .16, deep, 0, .01);
  }
}

// 浴室的橫窗下方裝窗機，兩片托架、圓形風口、橫柵和排水管分開做。
export function utility(b, warm, high) {
  windowBay(b, -.42, .24, .034, 1.47, high ? 1.25 : .91, warm, true);
  const x = .96, y = -.259;
  b.panel(x,y,.305,.869,.646,.618, milk,0,.048);
  b.panel(x,y,.602,.795,.539,.062, deep,0,.02);
  b.with(T(x-.122,y,.645).multiply(X(PI/2)), () => {
    b.turn(0,0,0,[[0,0],[.25,0],[.25,.035],[.231,.038],[.229,.017],[.057,.017],[.057,.061],[0,.061]], jade,18);
    for (const r of [.093,.141,.19]) b.turn(0,0,0,[[r,.03],[r,.049],[r-.012,.052],[r-.012,.031]],milk,18);
  });
  for (let i=0;i<8;i++) b.panel(x+.246,y-.202+.057*i,.66,.171,.023,.057,chalk);
  for (const side of [-1,1]) {
    const px=x+side*.318;
    b.panel(px,y-.364,.327,.082,.078,.691,deep);
    b.rod([px,y-.79,.014],[px,y-.374,.51], .037,milk);
  }
  b.rod([x+.39,y-.225,.214],[x+.587,y-.225,.214],.034,chalk);
  b.rod([x+.587,y-.225,.214],[x+.587,-1.54,.214],.035,chalk);
}

export function tank(b, x, y, z, r = .68) {
  b.foot(x, y, z, r*1.5, r*1.5, .67);
  b.with(T(x, y, z).scale({ x: r, y: r, z: r }), () => {
    for (const i of [-1, 1]) for (const j of [-1, 1]) {
      b.panel(.56 * i, .38, .56 * j, .135, .76, .135, deep, 0, .02);
      b.panel(.56 * i, .08, .56 * j, .27, .16, .27, milk, 0, .02);
    }
    b.turn(0, 0, 0, [[0, .58], [.82, .58], [.98, .78], [1, .87], [1, 2.98], [.97, 3.15], [.78, 3.28], [.32, 3.35], [0, 3.35]], milk, 24);
    for (const h of [.84, 1.31, 2.58, 3.04]) b.turn(0, h, 0, [[.99, 0], [1.04, .02], [1.04, .095], [.99, .12]], jade, 24);
    b.turn(0, 3.33, 0, [[.29, 0], [.31, .12], [.36, .13], [.36, .2], [0, .2]], deep, 18);
    b.rod([1.16, .05, 0], [1.16, 2.74, 0], .068, milk);
    b.rod([1.16, 2.74, 0], [.94, 2.74, 0], .07, milk);
    b.rod([1.16, .08, 0], [.2, .08, 0], .066, jade);
    b.rod([.2, 0, 0], [.2, .08, 0], .066, jade);
  });
}

// 開口可見內壁、口沿與圈足。
export function bowl(b, x, y, z, r = .113, filled = false, col = snow) {
  b.foot(x, y, z, r*1.4, r*1.35, .73);
  b.with(T(x, y, z).scale({ x: r, y: r, z: r }), () => {
    b.turn(0, 0, 0, [[0, 0], [.4, 0], [.405, .14], [.67, .26], [.9, .54], [1, .91], [.96, .97],
      [.9, .9], [.83, .58], [.56, .30], [0, .21]], col, 22);
    b.turn(0, 0, 0, [[.966, .765], [1.004, .89]], jade, 22);
    if (filled) b.turn(0, 0, 0, [[.875, .78], [0, .78]], chalk, 19, 3);
  });
}

export function table(b, x, y, z, w, h, d, color = milk, chart = 0) {
  // 木枱面嵌在圍框上。細長腿自榫肩往下收，小茶几和電話几只在下端包一圈銅。
  const th=w>1.51?.051:.039, cx=w/2-.085, cz=d/2-.087;
  const narrow=d<.701 || h<.481;
  b.foot(x,y,z,w*.79,d*.92,.68);
  b.panel(x,y+h-th*.5,z,w,th,d,color,9,.011,1,b.room?chart:0);
  if(b.fine)b.panel(x,y+h-th-.007,z,w-.032,.015,d-.032,0x56321c,9,.005);
  const tread=h-th-.083;
  for(const a of [-1,1]) {
    b.panel(x,y+tread+.04,z+a*cz,cx*2,.087,.036,0x6e4026,9,.007);
    b.panel(x+a*cx,y+tread+.04,z,.035,.087,cz*2,0x55351e,9,.006);
    if(h>.58)b.panel(x+a*cx,y+.221,z,.034,.035,cz*2,0x55351e,9,.005);
    for(const c of [-1,1]) {
      const x0=x+a*cx,z0=z+c*cz;
      b.foot(x0,y,z0,.096,.104,.74);
      const r=narrow?.038:.044;
      b.with(T(x0,y,z0).multiply(Y(PI*.25)),()=>{
        b.turn(0,0,0,[[0,0],[r*.61,0],[r*.785,tread*.53],[r,tread-.012],[r+.002,h-th-.001]],0x59371f,4,9);
        if(!b.fine)return;
        b.turn(0,0,0,[[r*.66,0],[r*.703,.038],[r*.617,.042]],narrow?brass:deep,4,narrow?10:11);
        b.panel(0,tread+.031,0,r*1.077,.097,r*1.077,0x56341b,9,.004);
      });
      if(b.fine)b.rod([x0-a*.056,y+tread+.049,z0],[x0-a*.056,y+tread+.049,z0+c*.021],.0065,brass,7,10);
    }
  }
  if(b.fine && h>.57)b.panel(x,y+.22,z,cx*2,.033,.029,0x4a321b,9,.005);
}

export function supper(b, count, set) {
  for (const d of [-1, 1]) {
    bowl(b, d * .48, 0, 0, .125, set === 1);
    for (const j of [-1, 1]) b.rod([d * .64 + j * .012, .013, -.12], [d * .64 + j * .012, .013, .14], .007, deep, 6);
    b.turn(.27 * d, 0, -.14, [[0, 0], [.052, 0], [.055, .085], [.049, .09], [.043, .084], [.041, .01], [0, .01]], milk, 14);
  }
  if (set === 0) {
    bowl(b, 0, 0, .094, .19, true, chalk);
    b.turn(0, .145, .094, [[.17, 0], [.17, .03], [.045, .059], [.045, .087], [0, .089]], snow);
  } else if (set === 2) {
    // 一家人吃完，盤子疊在一邊，杯子已經倒扣。
    for (let i = 0; i < 4; i++) b.turn(.09, .029*i, .063,
      [[0, 0], [.12, 0], [.19, .038], [.18, .054], [.108, .023], [0, .022]], i%2 ? snow : milk, 20);
    for (const x of [-.24, -.09]) b.turn(x, 0, .172,
      [[.064, 0], [.048, .114], [0, .119]], jade, 14);
  } else {
    for (let i = 0; i < count; i++) {
      const u = i * 2.4;
      b.turn(.14 * cos(u), .003, .14 * sin(u), [[.07, 0], [.126, .026], [.116, .039], [0, .025]], snow, 14);
      b.turn(.14 * cos(u), .03, .14 * sin(u), [[.057, 0], [.065, .032], [.035, .067], [0, .078]], chalk, 10);
    }
  }
}

export function shelves(b, x, y, z, w, height, seed) {
  b.foot(x, y, z, .76*w, .454, .86);
  b.panel(x, y + height / 2, z - .133, w, height, .052, deep);
  for (const d of [-1, 1]) b.panel(x + d * (w / 2 - .03), y + height / 2, z, .06, height, .34, jade, 0, .012);
  const shelves = Math.max(1, Math.floor(height / .356));
  for (let j = 0; j <= shelves; j++) {
    const base = y + j * (height - .04) / shelves;
    b.panel(x, base + .02, z, w, .04, .36, milk, 0, .008);
    if (j === shelves) break;
    let u = x - w / 2 + .069;
    for (let i = 0; u < x + w * .35; i++) {
      const id = seed + i + j * 5, wd = .065 + .026 * cos(id * .93), h = .253 + sin(id * 1.6) * .043;
      if (u + wd > x + w / 2 - .06) break;
      b.panel(u + wd / 2, base + .04 + h / 2, z + .057, wd - .005, h, .208, seq[id % seq.length], 0, .004);
      if (b.fine) b.panel(u + wd / 2, base + .094, z + .163, wd - .012, .027, .006, id % 3 ? milk : deep);
      u += wd;
    }
  }
}

// 面向 +Z 的沙發，背框、座墊、靠枕、腳座分開成形。
export function sofa(b, x, y, z, angle, col) {
  b.with(T(x, y, z).multiply(Y(angle)), () => {
    b.foot(0, .013, 0, 1.45, .79, .91);
    for (const i of [-1, 1]) for (const j of [-1, 1]) b.panel(.84 * i, .095, .308 * j, .066, .19, .077, 0x452815, 9, .011);
    b.panel(0,.171,0,1.969,.047,.844,0x583322,9,.012);
    b.panel(0, .262, 0, 2.04, .186, .88, col, 6, .038);
    b.panel(0, .59, -.33, 2.02, .57, .25, col, 6, .052);
    for (const d of [-1, 1]) {
      b.panel(.928 * d, .477, 0, .196, .46, .893, col, 6, .054);
      b.panel(.406 * d, .411, .081, .808, .157, .723, milk, 6, .042);
      if(b.fine) {
        const x=.406*d;
        for(const y of [.371,.459])
          b.tube([[x-.405,y,.238],[x-.404,y,.404],[x-.368,y,.443],[x-.228,y,.445],[x+.367,y,.445],[x+.405,y,.402],[x+.405,y,.251]],.0055,0x635137,6);
        b.panel(.924*d,.707,-.034,.162,.024,.756,0x6d4027,9,.024);
        b.panel(.927*d,.572,.448,.094,.117,.017,0x502910,9,.008);
        for(const x of [.81,.871])b.rod([d*x,.166,.309],[d*x,.179,.309],.015,brass,7,10);
      }
      b.with(T(.408 * d, .716, -.18).multiply(X(-.19)), () => {
        b.panel(0,0,0,.806,.498,.192,col,6,.043);
        if(b.fine) {
          for(const a of [-1,1])
            b.rod([a*.178,.028,.095],[a*.178,.028,.103],.013,0x613823,8,6);
          b.tube([[-.377,-.214,.085],[-.377,.193,.085],[-.347,.218,.094],
            [.34,.218,.094],[.378,.193,.084],[.378,-.223,.084]],.006,0xc19964,6);
        }
      });
    }
    b.with(T(-.604, .707, .09).multiply(Y(.47)).multiply(Z(.23)), () => b.panel(0, 0, 0, .39, .4, .143, snow, 6, .043));
  });
}

export function television(b,x,y,z,angle) {
  b.with(T(x,y,z).multiply(Y(angle)),()=>{
    table(b,0,0,0,1.284,.434,.686,oak);
    b.panel(0,.185,0,1.098,.042,.529,0x673d23,9,.017);
    b.panel(0,.821,0,1.119,.708,.551,0x75422b,9,.025);
    b.panel(0,.827,-.273,.843,.523,.184,deep,11,.061);
    b.panel(0,.832,.277,1.036,.636,.046,0xb69055,10,.016);
    b.panel(-.111,.831,.309,.792,.587,.068,deep,0,.033);
    b.sheet(b.fine?14:5,b.fine?8:4,(u,v)=>{
      const a=u*2-1,q=v*2-1;
      return [-.108+.369*a*(1-.092*q**4),.828+.265*q*(1-.105*a**4),.35+.051*(1-a*a)*(1-q*q)];
    },.019,0x7c9585,7,.741,.53);
    for(const d of sides)b.panel(d*.431,.457,0,.091,.062,.406,deep,9,.018);
    for(const a of [.874,1.013]) b.with(T(.385,a,.307).multiply(X(PI/2)),()=>{
      b.turn(0,0,0,[[.071,0],[.068,.052],[.045,.061],[0,.061]],deep,12,11);
      b.panel(0,.061,0,.073,.024,.024,milk,0,.005);
    });
    for(let j=0;j<7;j++)b.panel(.384,.596+j*.026,.301,.146,.012,.018,black);
    if(b.fine) {
      for(const d of sides){
        b.panel(d*.56,.893,-.029,.012,.261,.371,0x482615,9,.005);
        for(let j=0;j<9;j++)b.panel(d*.569,.797+.024*j,-.029,.014,.012,.308,black,0,.004);
        for(const h of [.556,1.066])for(const z of [-.201,.181])
          b.rod([d*.557,h,z],[d*.567,h,z],.009,brass,7,10);
      }
      for(let j=0;j<13;j++)b.panel(-.307+.051*j,.878,-.369,.019,.211,.015,black);
      b.panel(.16,1.193,-.071,.211,.054,.166,deep,0,.02);
      for(const a of sides)b.rod([.164,1.22,-.072],[.164+.337*a,1.688+.112*a,-.129],.007,milk,5,11);
      b.tube([[-.017,.63,-.36],[-.024,.41,-.373],[.167,.17,-.418],[.21,.012,-.588],[.14,.009,-.722]],.011,black);
    }
  });
}

export function stair(b, x, y, z, n, width, rise = .18, tread = .27, color = milk) {
  const angle = Math.atan2(rise, tread), run = n * tread, height = n * rise;
  for (let j = 0; j < n; j++) {
    const px = x + (j + .5) * tread, top = y + (j + 1) * rise;
    b.panel(px, top - rise / 2, z, tread, rise, width, jade, 1, .01);
    b.panel(px - .014, top - .016, z, tread + .024, .032, width + .04, color, 0, .013);
  }
  for (const side of [-1, 1]) {
    const depth = z + side * (width / 2 - .055);
    b.with(T(x + run / 2, y + height / 2 - .139, depth).multiply(Z(angle)), () =>
      b.panel(0, 0, 0, Math.hypot(run, height), .23, .107, deep, 0, .012));
    for (let j = 0; j < n; j += 3) {
      const px = x + (j + .5) * tread, base = y + (j + 1) * rise;
      b.panel(px, base + .43, depth, .043, .9, .043, jade);
    }
    b.rod([x, y + .97, depth], [x + run, y + height + .97, depth], .042, milk);
  }
}

// 每個截面存縱深、中心高度和兩個半徑，供鞋面、車殼及坐墊共用。
function loft(b, profile, col, n = 16, kind = 0) {
  const N = b.fine ? n : 8;
  b.tint(col, kind);
  profile.forEach(([z, y, w, r], i) => {
    const a = profile[Math.max(0, i-1)], c = profile[Math.min(profile.length-1, i+1)];
    const h = c[0] - a[0];
    for (let j = 0; j <= N; j++) {
      const t = 2*PI*j/N, u = cos(t), v = sin(t), id = b.p.length/3;
      const dx = u*(c[2]-a[2]), dy = c[1]-a[1]+v*(c[3]-a[3]);
      const nx = u*Math.max(.001, r), ny = v*Math.max(.001, w);
      b.add([w*u, y+v*r, z], [h*nx, h*ny, -dx*nx-dy*ny], t*w, z);
      // 兩端收成單一頂點時只留有面積的那一片。
      if (i && j) {
        if (a[2] || a[3]) b.ix.push(id-N-2,id-N-1,id);
        if (w || r) b.ix.push(id-N-2,id,id-1);
      }
    }
  });
}

export function shoes(b, x, y, z, seed) {
  const sizes = [1, .856, .58];
  sizes.forEach((scale, i) => {
    for (const d of [-1, 1]) {
      const mat = T(x + (i-1)*.35 + d*.077*scale, y, z + .022*sin(seed+i*3+d))
        .multiply(Y(.053*d + .046*sin(seed+d*5))).scale({x:scale, y:scale, z:scale});
      b.with(mat, () => {
        b.foot(0,0,0,.104,.21,.93);
        loft(b, [[-.15,.012,0,0],[-.132,.012,.042,.012],[-.04,.012,.046,.012],[.06,.012,.059,.012],[.119,.014,.046,.01],[.148,.021,0,0]], i===2 ? 0xd3c399 : chalk, 12);
        loft(b, [[-.146,.068,0,0],[-.13,.068,.045,.049],[-.055,.060,.047,.043],[.008,.065,.053,.052],[.07,.045,.058,.031],[.113,.045,.047,.026],[.145,.04,0,0]], [0x46392d, 0x79604a, milk][i], 16, 6);
        loft(b, [[-.122,.103,0,0],[-.103,.105,.031,.014],[-.065,.101,.035,.014],[-.03,.1,0,0]], black, 10, 6);
        if (i !== 1) for(let j=0;j<3;j++) b.with(T(0,.116-j*.008,.004+.015*j).multiply(X(.4)), () =>
          b.panel(0, 0, 0, .061, .005, .006, milk, 6));
      });
    }
  });
}

export function scooter(b) {
  b.foot(0,0,0,1.16,.432,.86);
  // 車輪與鼓煞、前叉、腳踏板、雙人坐墊和駐車架。
  for (const d of [-1, 1]) {
    b.with(T(d*.565, .278, 0).multiply(X(PI/2)), () => {
      b.turn(0, 0, 0, [[.166,-.052],[.227,-.069],[.262,-.05],[.277,-.019],[.277,.019],[.262,.05],[.227,.069],[.166,.052],[.166,-.052]], deep, 26);
      b.turn(0, 0, 0, [[0,-.087],[.084,-.087],[.113,-.044],[.17,-.057],[.17,.057],[.113,.044],[.084,.087],[0,.087]], milk, 20);
      for (let j = 0; j < 8; j++) b.with(Y(j*PI/4), () => b.panel(.12, .053, 0, .068, .016, .026, jade, 0, .008));
    });
    b.rod([.565,.28,d*.09], [.486,.86,d*.09], .036, milk);
    b.rod([-.575,.28,d*.061], [-.24,.407,d*.071], .041, jade);
    b.rod([-.17,.303,d*.034], [-.236,.018,d*.178], .018, deep);
    b.rod([-.255,.018,d*.178], [-.15,.018,d*.178], .015, deep);
    b.rod([.44,.994,0], [.39,1.04,d*.39], .026, jade);
    b.rod([.402,1.03,d*.273], [.38,1.037,d*.403], .032, deep);
    b.rod([.41,1.037,d*.212], [.434,1.24,d*.35], .009, milk);
    b.with(T(.434,1.24,d*.35).multiply(Y(1.3)).multiply(X(.23)), () => {
      loft(b, [[-.017,0,0,0],[-.014,0,.083,.042],[0,0,.09,.055],[.029,0,.063,.04],[.033,0,0,0]], jade);
      loft(b, [[-.02,0,0,0],[-.018,0,.071,.043],[-.015,0,0,0]], milk, 12, 3);
    });
  }
  b.panel(0,.31,0, .88,.109,.43, jade, 0, .044);
  b.panel(.076,.366,0, .49,.036,.386, deep, 0, .016);
  b.with(Y(PI/2), () => {
    loft(b, [[-.915,.704,0,0],[-.847,.67,.16,.069],[-.731,.59,.226,.147],[-.49,.564,.242,.164],[-.232,.548,.216,.203],[-.077,.45,.131,.092],[-.052,.399,0,0]], chalk, 22);
    loft(b, [[-.84,.757,0,0],[-.743,.775,.193,.063],[-.512,.771,.224,.079],[-.316,.742,.212,.087],[-.13,.716,.16,.06],[-.104,.71,0,0]], deep, 20);
    loft(b, [[.207,.52,0,0],[.275,.56,.175,.20],[.35,.628,.224,.262],[.436,.726,.174,.226],[.55,.721,.127,.14],[.604,.716,0,0]], milk, 18);
    loft(b, [[.30,.487,0,0],[.45,.555,.115,.042],[.606,.567,.116,.025],[.78,.49,0,0]], jade, 18);
    loft(b, [[.32,1,0,0],[.4,1,.16,.095],[.5,.998,.16,.123],[.57,.981,.106,.081],[.583,.98,0,0]], jade);
    loft(b, [[.535,.984,0,0],[.574,.988,.11,.072],[.592,.984,.084,.061],[.601,.98,0,0]], snow, 18, 3);
  });
  b.rod([.4,.76,0],[.44,1,0],.074,jade);
  b.rod([-.39,.244,.17],[-.854,.291,.18],.055,deep,12);
  b.rod([-.42,.256,.182],[-.785,.29,.19],.051,milk,12);
  b.rod([-.71,.69,.21],[-.948,.79,.13],.021,milk);
  b.rod([-.71,.69,-.21],[-.948,.79,-.13],.021,milk);
  b.rod([-.948,.79,.13],[-.948,.79,-.13],.021,milk);
  // 擋泥板壓邊、老化的橙色尾燈殼、載物架和座墊滾邊。
  b.with(T(-.843,.666,0).multiply(Z(-.17)),()=>{
    b.panel(0,0,0,.186,.103,.189,0xb3a68d,11,.034);
    b.panel(-.087,.006,0,.043,.081,.164,0x301f12,0,.014);
    b.panel(-.101,.011,0,.038,.062,.137,0xb74212,3,.013);
    b.panel(.029,-.133,0,.048,.217,.18,0x293229,11,.012);
    b.panel(.007,-.147,0,.026,.121,.164,0xb4a489,11,.008);
    if (b.fine) for(let i=-4;i<=4;i++)b.rod([-.119,-.012,.013*i],[-.119,.035,.013*i],.0034,0xcb7429,6,3);
  });
  if(!b.fine)return;
  for(const d of [-1,1]){
    b.tube([[-.92,.792,d*.131],[-.819,.798,d*.177],[-.767,.66,d*.205],[-.743,.568,d*.214]],.013,milk,11,7);
    b.tube([[-.835,.757,0],[-.793,.747,.112*d],[-.736,.742,.174*d],[-.596,.726,d*.196],
      [-.493,.713,.194*d],[-.316,.692,d*.179],[-.143,.681,d*.135],[-.109,.692,0]],.0075,snow,6,6);
    b.tube([[-.852,.638,0],[-.743,.593,d*.226],[-.49,.594,d*.244],[-.334,.597,.235*d],[-.234,.602,.21*d]],.011,0xc3c7b0,11,6);
    for(let j=0;j<5;j++)b.with(T(-.631+.034*j,.541,.239*d).multiply(Z(-.311)),()=>b.panel(0,0,0,.014,.055,.009,deep));
    b.tube([[.418,1.045,d*.267],[.362,.971,.161*d],[.371,.836,d*.06],[.427,.757,.064*d]],.006,black,11,5);
    b.tube([[.401,1.058,.241*d],[.346,1.067,.266*d],[.338,1.071,.358*d]],.007,milk,11,5);
    for(let j=-5;j<=5;j++)b.with(T(d*.565,.278,0).multiply(Z(j*.292)),()=>{
      b.rod([-.012,-.274,-.037],[.008,-.277,.037],.006,0x282b25,5,0);
    });
  }
  for(let j=0;j<3;j++)b.rod([-.926+.047*j,.794,-.132],[-.926+.047*j,.794,.132],.008,milk,6,11);
}

// 以下的牆面構件都以 +Z 為朝外的一面。線板、紙邊與鉤環跟著牆一起下沉。
const brass=0xbc8b49, oak=0x613522, wine=0x721d22;
const sides=[-1,1];
const samples=(n,fn)=>Array.from({length:n+1},(_,i)=>fn(i/n));

// z 是完好的牆皮表面。紙沿對花線開口，漆從受潮處碎裂，兩者都由同一條破口
// 生成舊底與翻起的邊。拉起來的只有破口的一小段，其餘保留與牆面相接的根。
export function flake(b,x,y,z,w,h,seed,print=0,tint=milk) {
  const a=seed*13.34, paper=!!print;
  const side=paper ? (x>0?-1:1) : seed%2 ? 1 : -1;
  const seam=(Math.round(x/.645-.5)+.5)*.645;
  const start=paper ? seam : x-side*w*.339;
  const span=w*(paper?.683:.831), height=h*(paper?.736:.818);
  const root=v=>start+side*span*(paper?.004*sin(v*31+a):
    .193*sin(12*v+a)+.047*cos(66*v+a)+.114*sin(v*24+a));
  const lip=v=>span*(.366+.351*sin(PI*v)+.164*cos(a+5*v)+.073*sin(32*v)+.047*cos(59*v+a));
  const lower=u=>.076*cos(21*u+a)+.054*sin(29*u+a)+.13*u;
  const at=(u,v)=>[root(v)+side*u*lip(v),
    y+height*(v-.5+lower(u)*(1-v)-(.041*cos(25*u+a)+.16*u)*v)];
  const m=b.fine?13:5;
  const patch=(d,color,kind,spread,dy)=>{
    b.sheet(4,m,(u,v)=>{
      const [px,py]=at(side>0?u:1-u,v);
      return [px+(px-start)*spread,py+(py-y)*spread+dy,z+d];
    },.001,color,kind,span,height);
  };
  if(b.fine) patch(.0011,0x402f19,0,.046,-.0027);
  patch(.0026,paper?0xbda676:seed%2?0x917e5c:0x687261,paper?12+(print-11)%4:1,0,0);
  if(!b.fine)return;

  // 舊漆四周有一圈脫色的小碎片。紙的切口順著紙纖維一路往上，背面朝向燈。
  if(!paper) for(let i=0;i<4;i++) {
    const v=(i+.461)/4,[cx,cy]=at(1,v),r=.013+.019*(.5+.5*sin(a+i*4));
    b.sheet(2,3,(u,q)=>[cx+side*r*1.81+(u-.5)*r*(.61+sin(q*PI)),
      cy+(q-.5)*r*1.976+.009*sin(a+u*9),z+.0013],.0018,0x8a7456,1,r,2*r);
  }
  const base=paper?.129:.32, extent=paper?.677:.37;
  const offset=b.uv.length;
  const nx=paper?8:5, ny=paper?12:7;
  b.sheet(nx,ny,(s,v)=>{
    const u=side>0?s:1-s, q=base+v*extent;
    const width=span*(paper?.57:.255)*(.411+.57*sin(v*PI)+.046*sin(28*v+a));
    const fold=paper?.607:.398;
    const r=width/(paper?3.98:3.18), t=Math.max(0,u-fold)*(paper?6.74:4.62);
    const px=root(q)+side*(width*Math.min(u,fold)+r*sin(t));
    const py=at(0,q)[1]+width*u*(.154*sin(v*5+a)-.22*v+.064*cos(36*v+a));
    const warp=width*.09*u*u*sin(13*v+a);
    return [px,py,z-.0006+.005*Math.min(1,u*5)+r*(1-cos(t))*(paper?1:.52)+warp];
  },paper?.0018:.0015,paper?snow:tint,print||1,span,height,0x988369,0);
  if(paper) {
    for(let j=0;j<=ny;j++) for(let i=0;i<=nx;i++) {
      const u=side>0?i/nx:1-i/nx,v=base+extent*j/ny;
      const p=offset+(j*(nx+1)+i)*2;
      b.uv[p]=root(v)+side*span*u*.52;b.uv[p+1]=at(0,v)[1]-1.48;
    }
  }
}

// 鐵窗的扁條夾住一對反向的 C 形花，末端捲回去後另以銅套箍住。
export function scrolls(b,x,y,z,w,h,n=5,iron=deep) {
  const pitch=w/n;
  for(const d of sides)b.panel(x,y+d*h*.5,z,w+.067,.037,.044,iron,11,.006);
  for(let i=0;i<=n;i++) {
    const center=x+(i-n/2)*pitch;
    b.rod([center,y-h*.5,z],[center,y+h*.5,z],.016,iron,6,11);
    if(!i || !b.fine)continue;
    const cx=center-pitch/2;
    for(const d of sides){
      const t=PI*.5, r=Math.min(.25,pitch*.485);
      const curve=samples(13,u=>{
        const a=t+u*PI*1.87, f=1-.78*u;
        return [cx+d*r*f*cos(a), y+d*(h*.104+.215*f*sin(a)),z+.007];
      });
      curve.unshift([cx,y+d*h*.5,z]);
      b.tube(curve,.013,iron,11,5);
    }
    b.with(T(cx,y,z+.009).multiply(Z(PI/4)),()=>b.panel(0,0,0,.092,.092,.044,brass,10,.009));
  }
}

// 裙襬、縫邊和垂墜的背面同一組權重。釘環、窗框和束帶保持固定。
// 沒有烘焙的布頂點把最大位移記在第二組 UV 之外，重量沿垂直方向變化。
function billow(b,top,drop,rise,tied,make) {
  const start=b.p.length/3;
  make();
  for(let v=start;v<b.p.length/3;v++) {
    const h=(top+b.m.elements[13]-b.p[3*v+1])/drop;
    const tiedOff=tied ? 1-Math.exp(-((h-.632)**2)*255) : 1;
    const amp=Math.max(0,Math.min(1,(h-.044)*2.15))*(1-.42*h**3)*tiedOff;
    b.lm[2*v+1]=2+rise*Math.max(0,amp)*b.m.elements[10];
  }
}

// 摺線兩旁掛到踢腳板的長絨簾。頂端小銅鉤扣在扁軌，窗邊一側還留一道補縫。
export function portiere(b,i) {
  const top=3.341, drop=3.193, depth=.773;
  for (const d of sides) {
    const wide=(i+d)%3===0?.718:.511;
    const x=2.47*d;
    b.rod([x+d*.084,top,depth],[x-d*(wide+.11),top,depth],.022,brass,8,10);
    for(const n of [0,1]) {
      const u=x-d*n*wide;
      b.rod([u,top,depth],[u,top,.291],.017,iron,6,11);
      b.panel(u,top,.357,.071,.128,.053,brass,10,.013);
    }
    const fabric=(u,v)=>{
      const t=d>0?1-u:u;
      const angle=t*21.34+.32*sin(5*v+i+t*9)+.413*cos(8*t+.4*i);
      const gather=i%3===1 && d===1 ? Math.exp(-((v-.363)**2)*32) : 0;
      const fold=sin(angle)+.186*cos(2*angle+.267);
      const hem=(1-v)**2;
      return [x-d*(t*wide*(1+.137*hem-.46*gather)+.057*sin(v*PI)+.062*gather),
        top-.05-drop*(1-v)+.034*fold*hem-.044*Math.abs(sin(t*PI*4))*v,
        depth+(.087-.034*gather)*fold+.057*sin(PI*v)+.048*cos(4*v+2*t)*(1-v)];
    };
    const tied=i%3===1 && d===1;
    billow(b,top-.05,drop,.146,tied,()=>{
      b.sheet(b.fine?30:12,b.fine?16:6,fabric,.022,(i-d)%4===0?0x54181b:0x68161b,27,wide*1.57,drop,0x52181b);
      if(!b.fine)return;
      for(const h of [.026,.039])b.tube(samples(31,u=>fabric(u,h)),.005,0xb38453,6,5);
      b.tube(samples(18,v=>fabric(d>0?.007:.993,v)),.012,0x3e1311,27,5);
    });
    if(tied) {
      const [cx,cy]=fabric(.5,.384);
      b.tube(samples(19,t=>[cx+.222*cos(2*PI*t),cy-.084*sin(2*PI*t),depth+.191*sin(2*PI*t)]),.025,brass,10);
      b.turn(cx,cy-.414,depth+.19,[[.054,0],[.026,.141],[.046,.169],[.016,.183],[.014,.35]],0xce9450,12,6);
    }
    if(b.fine)for(let j=0;j<7;j++) {
      const [px,py,pz]=fabric(j/6,1);
      b.tube([[px,py-.052,pz],[px,py,pz],[px,top,depth-.031],[px,top+.035,depth],[px,top,depth+.032],[px,py-.038,pz]],.008,brass,10,5);
    }
  }
}

// 門窗裡的布簾。從銅環垂下的皺褶在繫帶處收窄，落地處又散開。紗簾在玻璃與布之間。
export function drapes(b,x,y,z,w,h,seed=0,long=true) {
  const dense=b.fine, span=w+.56, top=y+h/2+.186;
  const drop=long ? top-.121 : h+.346, depth=z+(long?.503:.278);
  b.rod([x-span/2-.136,top,depth],[x+span/2+.136,top,depth],.025,brass,9,10);
  for(const d of sides) {
    const edge=x+d*span*.5, half=d*(seed%2===0?1:-1);
    b.rod([edge,top,z+.029],[edge,top,depth+.032],.024,oak,6,9);
    b.rod([edge+d*.126,top-.031,depth],[edge+d*.126,top+.031,depth],.047,brass,9,10);
    const wide=w*(half>0?.293:.225)+.102;
    const position=(u,v)=>{
      const p=d>0?1-u:u;
      const gathered=Math.exp(-((v-.368)**2)*37)*.482*(long?1:.2);
      const phase=p*PI*8.4+.24*sin(p*12+seed)+.317*sin(v*5+p*9+seed);
      const fold=sin(phase)+.23*sin(phase*1.91+.79);
      const width=wide*(1-gathered+.127*cos(PI*2*v));
      return [edge-d*(width*p+.043*sin(PI*v)+.025*sin(v*7+seed)+.071*gathered),
        top-.039-drop*(1-v)+.034*fold*(1-v)**3-.025*Math.abs(sin(p*4*PI))*v,
        depth+(.078-.043*gathered)*fold+.032*sin(PI*v)+.021*cos(v*8+p*4)];
    };
    billow(b,top-.039,drop,long?.081:.044,long,()=>{
      b.sheet(dense?30:10,dense?10:3,position,.019,seed%5===1?0x4d281e:half>0?wine:0x812327,27,wide*1.52,drop);
      if(dense)b.tube(samples(25,u=>position(u,.018)),.006,0xac7842,10,5);
    });
    if(!dense)continue;
    for(let i=0;i<6;i++) {
      const [rx,ry,rz]=position(i/5,1);
      b.tube(samples(10,u=>[rx,top-.018+.054*cos(2*PI*u),depth+.049*sin(2*PI*u)]),.008,brass,10,5);
      b.rod([rx,top-.048,depth],[rx,ry-.035,rz],.011,brass,5,10);
    }
    if(long) {
      const c=position(.5,.368);
      b.tube(samples(13,a=>[c[0]+wide*.302*cos(a*PI*2),c[1]-.028*sin(a*PI*2),depth+.144*sin(a*PI*2)]),.021,brass,10);
      b.tube([[c[0],c[1]-.014,depth+.14],[c[0]-.028,c[1]-.16,depth+.174],[c[0]-.023,c[1]-.238,depth+.165]],.009,brass,10);
      b.turn(c[0]-.023,c[1]-.366,depth+.165,[[.046,0],[.023,.118],[.032,.124],[0,.15]],brass,10,6);
    }
    const width=w*(half>0 ? .413:.296);
    b.sheet(18,5,(u,v)=>{
      const p=d>0?1-u:u, drape=sin(p*22+v*.46+seed);
      return [x+d*(w*.5-p*width*(1-.19*sin(v*PI))),y+h*(v-.5)+.014*drape+.027*cos(p*29)*(1-v),z+.211+.023*drape];
    },.006,0xd5bf98,22,width,h);
  }
}

export function tubeLight(b,x,y,z,w=1.54) {
  b.panel(x,y+.101,z,w+.194,.097,.316,deep,11,.021);
  b.panel(x,y+.049,z,w+.162,.047,.277,milk,1,.017);
  for (const d of sides) {
    const px=x+d*w/2;
    b.panel(px,y-.011,z,.062,.103,.224,0x817764,1,.014);
    b.rod([x-w*.5,y-.019,z+d*.059],[x+w*.5,y-.019,z+d*.059],.029,snow,10,17);
    if(b.fine)for(const t of sides)
      b.rod([px,y-.019,z+t*.059],[px-d*.079,y-.019,z+t*.059],.036,0x645438,8,10);
  }
  if(b.fine) {
    b.turn(x-w*.32,y+.02,z,[[0,0],[.024,0],[.024,.033]],snow,10);
    b.tube([[x-w*.49,y+.084,z],[x-w*.63,y+.077,z],[x-w*.74,y+.156,z]],.014,deep);
  }
}

export function tableLamp(b,x,y,z,keep=false) {
  b.foot(x,y,z,.205,.193,.78);
  const n=b.fine ? 28 : 12, kind=keep?21:20;
  b.turn(x,y,z,[[0,0],[.153,0],[.165,.016],[.16,.031],[.134,.049],[.102,.052],[.082,.069],[.057,.072]],oak,n,9);
  b.turn(x,y,z,[[.16,.032],[.16,.041],[.142,.046],[.141,.043]],brass,n,10);
  b.turn(x,y,z,[[.067,.065],[.072,.087],[.044,.106],[.03,.266],[.063,.291],[.064,.31],[.031,.326],[.032,.42],[0,.42]],brass,n,10);
  b.turn(x,y,z,[[.052,.112],[.073,.143],[.074,.193],[.054,.212],[.032,.246]],jade,n,1);
  b.turn(x,y,z,[[.026,.39],[.076,.459],[.068,.512],[0,.553]],snow,n,kind);
  const radius=v=>.267-.125*v-.014*sin(v*PI);
  b.sheet(b.fine?72:18,3,(u,v)=>{
    const angle=u*PI*2,r=radius(v)+.009*cos(angle*36);
    return [x+r*cos(angle), y+.382+v*.309+.006*cos(angle*12)*(1-v), z-r*sin(angle)];
  },.006,0xffdfa3,kind,1.5,.31,0xeec88a,kind);
  for(const j of [0,1]) {
    const r=radius(j);
    b.turn(x,y+.374+.309*j,z,[[r-.012,0],[r+.01,0],[r+.01,.021],[r-.012,.021]],0x865128,n,10);
  }
  if (b.fine) {
    b.tube([[x+.043,y+.408,z],[x+.127,y+.391,z],[x+.14,y+.277,z]],.005,brass,10);
    b.turn(x+.14,y+.226,z,[[0,0],[.016,.016],[.013,.044],[0,.058]],brass,10,10);
    b.tube([[x,y+.023,z-.116],[x-.104,y+.009,z-.178],[x-.248,y+.009,z-.092],[x-.317,y+.009,z-.149]],.006,black);
  }
}

// 保溫壺的雙層外膽、軟木塞、杯蓋、提把和底圈。
export function thermos(b,x,y,z,col=jade) {
  b.foot(x,y,z,.121,.113,.81);
  b.turn(x,y,z,[[0,0],[.085,0],[.092,.024],[.091,.278],[.081,.318],[.047,.339],[.043,.386],[0,.39]],col,18,1);
  b.turn(x,y,z,[[.093,.055],[.093,.239]],cream,20,31);
  for(const yy of [.007,.263,.287]) b.turn(x,y+yy,z,[[.091,0],[.096,.004],[.095,.016],[.089,.021]],brass,16,10);
  b.turn(x,y,z,[[.065,.331],[.067,.405],[.061,.421],[0,.421]],snow,16);
  b.tube([[x+.082,y+.286,z],[x+.157,y+.299,z],[x+.179,y+.259,z],[x+.151,y+.134,z],[x+.092,y+.117,z]],.016,deep,9);
}


// 兩道電線沿簷下走，一道跨到隔戶。方形保險絲盒留了檢修蓋，老線從邊角垂下來。
export function wiring(b,x,y,z,w,seed=0,box=true) {
  const n=b.fine?7:3, exchange=x+(seed%2?1:-1)*(w*.5-.424);
  for(let j=0;j<n;j++){
    const bend=.028+.21*(.5+.5*sin(seed*2+j*1.44));
    b.tube(samples(b.fine?12:5,v=>[x+(v-.5)*w,y-.033*j-bend*sin(PI*v)**2+.023*sin(7*v+seed),
      z+.092+.039*sin(v*9+j)+.019*j]),j<2?.019:.012,j%4===2?0x504129:black,0,5);
  }
  for(const d of sides) {
    const px=x+d*(w*.5-.087);
    b.panel(px,y-.096,z+.116,.046,.302,.27,0x645a43,11,.01);
    b.rod([px,y+.036,z],[px,y+.041,z+.216],.019,milk,6);
  }
  if(!box)return;
  const m=seed%2 ? 1:-1;
  b.panel(exchange,y-.74,z+.074,.416,.589,.151,0x433728,11,.025);
  b.panel(exchange,y-.732,z+.153,.383,.526,.06,0x777560,1,.021);
  b.panel(exchange,y-.676,z+.187,.238,.142,.025,black,11,.007);
  b.panel(exchange,y-.681,z+.2,.194,.098,.014,0x7a7b4d,3);
  for(const t of sides) {
    b.rod([exchange+.178*t,y-.864,z+.164],[exchange+.178*t,y-.758,z+.164],.021,brass,6,10);
    b.tube([[exchange+t*.081,y-.466,z+.066],[exchange+t*.081,y-.312,z+.066],
      [exchange+.092*t,y-.209,z+.113],[exchange+.14*t,y-.173,z+.115],[exchange+.347*t,y-.156,z+.116]],.028,deep);
  }
  for(let j=0;j<5;j++) b.panel(exchange,y-.854+j*.021,z+.188,.173,.01,.022,deep);
  if(!b.fine)return;
  b.tube([[exchange,y-1,z+.051],[exchange,y-1.213,z+.13],[exchange-m*.071,y-1.282,z+.18],
    [exchange-m*.153,y-1.264,z+.219],[exchange-m*.203,y-1.144,z+.203],[exchange-m*.243,y-.354,z+.167],
    [exchange-m*.303,y-.217,z+.138],[exchange-m*.413,y-.144,z+.106]],.013,black);
  b.rod([exchange-m*.23,y-.672,z+.183],[exchange-m*.224,y-.74,z+.189],.019,0x958867,6);
}

export function mirror(b,x,y,z,w,h) {
  const band=(a,d,col,kind,r)=>{
    b.tube(samples(36,t=>[x+(w*.5+a)*cos(t*2*PI),y+(h*.5+a)*sin(t*2*PI),z+d]),r,col,kind,7);
  };
  band(.015,.052,oak,9,.048);
  band(-.021,.098,brass,10,.009);
  b.mirrorFace().sheet(5,24,(u,v)=>[x+(u-.5)*w*Math.sqrt(Math.max(.003,1-(v*2-1)**2)),y+h*(v-.5),z+.059+.001*sin(u*PI)*sin(v*PI)],
    .018,0x797355,19,w,h,deep,9);
  for(const d of sides)b.panel(x+d*w*.51,y,z+.014,.062,.116,.121,brass,10,.019);
}

// 配線、燈座和磨舊的壓條留在拆掉的房間裡，框和矮櫃原先擋著牆紙的地方顏色較深。
export function remnant(b,w,h,seed) {
  const kind=[14,15,12,13,15,12,13,12][seed%8], side=seed%2?-1:1;
  const tint=seed%3===0 ? 0xffffed : 0xf4ddab;
  b.panel(0,h*.5,.039,w-.034,h-.08,.072,tint,kind,.015,1.37);
  b.lift(0,.365,.075,w-.28,h-.76,kind);
  b.panel(0,.148,.104,w-.016,.294,.13,oak,9,.024);
  b.panel(0,.33,.127,w,.069,.14,0xb08d5c,9,.016);
  b.panel(0,h-.164,.109,w,.163,.171,0xa79469,1,.02);
  b.panel(0,h-.295,.116,w,.054,.115,deep,9,.009);
  const cx=side*(w*.5-.722),cy=h*.623;
  b.panel(cx,cy,.079,.739,.973,.006,tint,kind,0,.279);
  for(const d of sides) b.panel(cx+d*.263,cy+.503,.096,.029,.032,.046,deep,11,.008);
  b.panel(cx-.137*side,.559,.079,1.17,.44,.007,tint,kind,0,.51);
  for(const d of sides) {
    const px=d*(w/2-.071);
    b.panel(px,h*.5,.116,.132,h-.05,.302,deep,9,.013);
    for(let j=0;j<4;j++) b.panel(px,.429+j*.47,.265,.104,.177,.154+.109*sin(j+seed),milk,1);
  }
  flake(b,-side*(w*.5-.337),h-.52,.075,.448,.894,seed,kind);
  flake(b,side*(w*.5-.623),.774,.075,.617,.782,seed+6,kind);
  b.tube([[-w/2+.06,h-.31,.222],[-.71,h-.327,.191],[-.433,h-.372,.176],
    [-.383,h-.517,.157],[-.367,h-.708,.158]],.019,deep);
  b.turn(-.367,h-.823,.158,[[.054,0],[.08,.067],[.023,.136]],brass,9,10);
  b.turn(-.367,h-.976,.158,[[0,0],[.093,.033],[.12,.097],[.057,.163]],snow,11,seed%3===1 ? 4:18);
  if(seed%2) {
    b.panel(.266,.057,.399,w-.711,.11,.762,0x674932,16,.015);
    for (const d of sides) b.panel(.266+d*(w*.5-.796),-.063,.38,.095,.18,.738,deep,9);
  }
}


// 住戶的家具。座面在 43 公分左右，摺枱高 75 公分。開合的腳有轉軸、連桿和橡膠腳套。
const teak=0x89512d, brown=0x402718, baker=0x402015, iron=0x282d26, cream=0xf3deb3;
function foldingTable(b,x,y,z,w=1.46,d=.958) {
  b.foot(x,y,z,w*.786,d*.84,.69);
  b.with(T(x,y,z),()=>{
    b.panel(0,.723,0,w,.049,d,teak,9,.012);
    b.panel(0,.732,0,w+.012,.031,d+.011,0x724927,9,.009);
    b.panel(0,.748,0,w-.031,.009,d-.031,0x985830,9,.003,1,b.room?6:0);
    for(const side of sides) {
      const k=(d*.5-.118)*side;
      b.panel(0,.668,k,w-.14,.066,.048,brown,9,.014);
      for(const j of sides) {
        const px=(w*.5-.176)*j, rz=k+.033*j;
        b.rod([px,.032,rz],[-px,.668,rz],.019,0x7d7e6b,9,11);
        b.turn(px,.002,rz,[[.027,0],[.027,.062],[.02,.084]],deep,9);
        b.rod([-px,.664,rz-.057],[-px,.664,rz+.057],.033,brass,8,10);
        if(side>0) b.rod([px*.88,.079,-k],[px*.88,.079,k],.017,iron,6,11);
      }
      b.rod([0,.35,k-.102],[0,.35,k+.102],.028,0x98713c,10,10);
    }
  });
}

function roundSeat(b,tone=0x683922) {
  b.turn(0,0,0,[[0,.376],[.174,.376],[.189,.396],[.19,.422],[.182,.438],[0,.438]],tone,24,9);
  b.turn(0,0,0,[[.175,.372],[.179,.383],[.17,.392]],brass,24,10);
  for(const d of sides)for(const i of sides) {
    b.rod([d*.149,.016,i*.149],[d*.095,.384,i*.095],.024,deep,8,11);
    b.rod([d*.149,0,i*.149],[d*.142,.061,i*.142],.032,0x322520,8);
  }
  b.turn(0,.136,0,[[.166,0],[.182,0],[.181,.021],[.167,.021]],iron,18,11);
}

function chair(b,x,z,angle,cane=false) {
  b.with(T(x,0,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.472,.376,.76);
    for(const d of sides) {
      for(const i of sides) {
        b.turn(.214*d,0,.196*i,[[.024,0],[.024,.034],[.017,.063],[.029,.319],[.039,.34],[.034,.42]],brown,10,9);
        b.foot(.214*d,0,.196*i,.067,.067,.74);
      }
      b.panel(.212*d,.355,0,.057,.074,.433,brown,9,.013);
      b.panel(0,.36,.185*d,.46,.082,.047,brown,9,.016);
      b.tube([[d*.212,.384,-.195],[d*.221,.594,-.233],[d*.251,.876,-.298],[d*.226,.936,-.294]],.028,teak,9,8);
      b.rod([.212*d,.209,-.189],[.212*d,.209,.189],.016,teak,6,9);
      if(cane)b.tube([[d*.244,.418,.169],[d*.276,.643,.182],[d*.271,.689,.133],
        [d*.248,.692,-.191],[d*.239,.674,-.251]],.024,0xa67942,9,9);
    }
    b.panel(0,.421,0,.511,.056,.457,teak,9,.024);
    b.panel(0,.447,.008,.418,.023,.372,cane?0xc49455:0x754123,6,.009);
    b.tube(samples(10,v=>[(v-.5)*.536,.916+.056*sin(PI*v),-.284-.048*sin(PI*v)]),.041,teak,9,8);
    b.panel(0,.721,-.27,.466,.087,.042,brown,9,.011);
    for(let i=-3;i<4;i++)b.tube([[i*.048,.441,-.189],[i*.051,.722,-.267],[i*.061,.927,-.314]],.012,teak,9,5);
    if(cane&&b.fine) {
      b.sheet(8,5,(u,v)=>[(u-.5)*(.402+.045*v),.527+.354*v,-.199-.09*v-.014*sin(PI*u)],.017,0xb38a54,6,.441,.338);
      for(let i=0;i<11;i++)b.rod([-.209,.544+i*.031,-.201-i*.008],[.206,.544+i*.031,-.201-i*.008],.005,0x70411d,5,9);
    }
  });
}

// 不刻字的手撕日曆。釘住的舊頁比新頁深一點。
function calendar(b,x,y,z) {
  b.panel(x,y,z+.012,.346,.491,.023,0x693a23,9,.007);
  b.panel(x,y+.158,z+.028,.317,.148,.018,wine,6,.004);
  b.panel(x,y-.079,z+.043,.292,.282,.061,0xbaa579,0,.013);
  b.sheet(4,6,(u,v)=>[x+.286*(u-.5),y-.079+.266*(v-.5),z+.076+.036*(1-v)**3],.003,snow,0,.283,.261);
  b.panel(x-.061,y-.043,z+.093,.096,.115,.009,0x822b20,0,.003);
  b.panel(x+.057,y-.046,z+.093,.07,.116,.009,0x433624,0,.003);
  b.rod([x-.128,y+.057,z+.089],[x+.128,y+.057,z+.089],.009,brass,6,10);
}

export function kettle(b,x,y,z,copper=false) {
  const col=copper?0xc8863d:0xa5a291, kind=copper?10:11;
  if(copper) b.foot(x,y,z,.176,.162,.72);
  b.turn(x,y,z,[[0,0],[.108,.002],[.118,.008],[.123,.019],[.13,.048],[.135,.089],
    [.134,.117],[.13,.127],[.114,.149],[.1,.16],[.08,.166],[.09,.174]],col,32,kind);
  if(b.fine) for(const h of [.033,.123])
    b.turn(x,y+h,z,[[.126,-.004],[.135,0],[.133,.003],[.126,.006]],0xc4c6b1,31,11);
  b.turn(x,y,z,[[.094,.172],[.092,.19],[.058,.204],[0,.206]],col,24,kind);
  b.turn(x,y,z,[[.018,.201],[.024,.218],[.028,.225],[0,.237]],deep,14,9);
  b.tube([[x-.091,y+.064,z],[x-.131,y+.071,z],[x-.148,y+.081,z],[x-.162,y+.105,z],
    [x-.183,y+.149,z],[x-.197,y+.165,z],[x-.224,y+.19,z]],.025,col,kind,12);
  b.with(T(x-.224,y+.19,z).multiply(Z(.82)),()=>{
    b.turn(0,0,0,[[.025,-.006],[.026,.009],[.029,.012],[.029,.015],[.022,.015],[.021,.003]],col,16,kind);
    b.turn(0,.002,0,[[.022,0],[0,0]],black,14,11);
  });
  b.tube(samples(16,u=>[x+.124*cos(u*PI),y+.129+.225*sin(u*PI),z]),.009,col,kind,7);
  b.tube(samples(9,u=>[x+.124*cos((u*.37+.315)*PI),y+.129+.225*sin((u*.37+.315)*PI),z]),.017,brown,9,8);
  for(const i of sides){
    b.panel(x+.122*i,y+.126,z,.023,.064,.049,brass,10,.009);
    if(b.fine)b.rod([x+.122*i,y+.132,z-.028],[x+.122*i,y+.132,z+.028],.009,0xb9b387,10,11);
  }
}

function cup(b,x,y,z,handle=true) {
  const col=handle?cream:0x819582;
  b.foot(x,y,z,.078,.076,.86);
  b.turn(x,y,z,[[0,0],[.044,0],[.049,.008],[.053,.097],[.05,.101],[.044,.094],[.042,.012],[0,.012]],col,18,handle?0:3);
  b.turn(x,y,z,[[.052,.09],[.055,.101],[.047,.105],[.046,.097]],handle?jade:snow,18,handle?1:3);
  if(handle)b.tube(samples(12,u=>[x+.046+.039*sin(u*PI),y+.055+.032*cos(u*PI),z]),.008,col,1);
  else b.turn(x,y,z,[[.044,.049],[0,.049]],0x86451b,18,3);
}

function dinnerBowl(b,x,y,z,eaten=false) {
  b.with(T(x,y,z),()=>{
    b.foot(0,0,0,.14,.126,.82);
    b.turn(0,0,0,[[0,.001],[.049,.001],[.047,.017],[.081,.038],[.103,.083],[.104,.091],[.097,.091]],cream,26,30);
    b.turn(0,0,0,[[.099,.09],[.083,.054],[.044,.032],[0,.029]],cream,26);
    b.turn(0,0,0,[[.105,.086],[.107,.092],[.104,.095],[.097,.095],[.096,.088]],jade,26,1);
    if(eaten) {
      b.turn(0,0,0,[[.067,.048],[0,.048]],0x8c5222,19,3);
      for(let i=0;i<8;i++) {
        const a=i*2.6, r=.029+.024*sin(i*.676);
        b.panel(r*cos(a),.05,r*sin(a),.014,.006,.008,snow,0,.002);
      }
    }
  });
}

function tiffin(b,x,y,z) {
  b.foot(x,y,z,.147,.147,.62);
  for(let j=0;j<3;j++){
    const py=y+j*.071;
    b.turn(x,py,z,[[0,.001],[.09,.002],[.097,.015],[.101,.064],[.107,.072],[0,.073]],j===1?cream:jade,18,1);
    b.turn(x,py,z,[[.103,.067],[.107,.071],[.106,.079]],0xafa381,18,11);
  }
  b.turn(x,y+.217,z,[[.108,0],[.088,.021],[0,.029]],milk,18,11);
  for(const d of sides){
    b.panel(x+.106*d,y+.143,z,.015,.292,.032,0x827661,11,.004);
    b.rod([x+.09*d,y+.246,z],[x+.09*d,y+.319,z],.01,brass,6,10);
  }
  b.rod([x-.115,y+.285,z],[x+.115,y+.285,z],.008,brass,7,10);
  b.rod([x-.095,y+.319,z],[x+.095,y+.319,z],.013,brown,9,9);
}

function teapot(b,x,y,z) {
  b.foot(x,y,z,.155,.119,.75);
  b.turn(x,y,z,[[0,0],[.053,0],[.084,.035],[.093,.075],[.085,.114],[.054,.136],[0,.137]],0x77391d,21,1);
  b.turn(x,y,z,[[.064,.13],[.062,.145],[.018,.152],[.014,.176],[0,.177]],0x945229,21);
  b.tube(samples(12,t=>[x+.072+.06*sin(PI*t),y+.081+.047*cos(PI*t),z]),.011,0x713918,1,7);
  b.tube([[x-.05,y+.046,z],[x-.111,y+.061,z],[x-.141,y+.126,z],[x-.169,y+.137,z]],.017,0x914c2a,1,9);
}


// 碗櫃一扇玻璃門拉到旁邊。碗盤和筷筒留在打開的一半。
function cupboard(b,x,z,angle) {
  b.with(T(x,0,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,1.078,.525,.79);
    for(const d of sides){
      for(const t of sides)b.panel(d*.553,.116,t*.162,.077,.231,.076,brown,9,.008);
      b.panel(d*.607,1.054,0,.057,1.79,.446,teak,9,.009);
    }
    b.panel(0,1.017,-.212,1.181,1.779,.054,brown,9,.016);
    for(const h of [.195,.78,1.147,1.484,1.9,1.95])
      b.panel(0,h,0,h>1.94?1.367:1.261,.052,h>1.94?.542:.463,h>1.94?teak:0x69331e,9,.013);
    for(const d of sides){
      b.panel(d*.29,.489,.186,.564,.519,.068,brown,9,.008);
      b.panel(d*.29,.488,.228,.484,.439,.022,teak,9,.005);
      b.rod([d*.086,.621,.229],[d*.086,.621,.278],.013,brass,10,10);
      for(const h of [.331,.622]){
        b.panel(d*.56,h,.218,.054,.071,.012,brass,10,.004);
        b.rod([d*.577,h-.047,.227],[d*.577,h+.047,.227],.009,brass,8,10);
        for (const j of sides) b.rod([d*.547,h+j*.022,.221],[d*.547,h+j*.022,.231],.005,deep,6,11);
      }
    }
    for(const d of sides)b.panel(d*.553,1.333,.274,.059,1.043,.065,teak,9,.011);
    b.panel(-.291,1.333,.238,.494,1.021,.025,0x567261,3,.006);
    b.panel(-.031,1.333,.268,.051,1.051,.066,brown,9,.01);
    b.panel(-.071,1.128,.298,.031,.18,.044,brass,10,.009);
    b.panel(-.282,1.481,.277,.54,.039,.037,oak,9,.008);
    if(!b.fine)return;
    b.copies(a=>dinnerBowl(a,0,0,0),Array.from({length:4},(_,j)=>T(.193,.808+.048*j,.016)), '疊在一起的飯碗');
    for(let j=0;j<6;j++)b.turn(.342,1.174+j*.025,.008,[[0,0],[.085,0],[.145,.033],[.143,.04],[.091,.011],[0,.008]],j%3===0?milk:snow,16);
    for(const x of [.131,.311,.446])cup(b,x,1.512,.073,false);
    cup(b,.414,.808,.057);
    b.turn(.114,1.176,.081,[[0,0],[.059,0],[.066,.154],[.051,.151],[.051,.017]],teak,16,9);
    for(let i=0;i<11;i++)b.rod([.116,1.188,.079],[.116+.065*cos(i*2.57),1.446+.013*sin(i),.082+.053*sin(i*2.57)],.005,i%2?teak:snow,5,9);
    if(x>0) {
      tiffin(b,-.314,1.977,.009);
      kettle(b,.139,1.976,-.012);
    } else {
      // 用過的蒸籠疊回櫃頂，兩只醬菜罐用棉繩把紙蓋束緊。
      const h=1.976;
      for(const j of [0,1,2]) {
        const t=h+j*.081;
        b.turn(.218,t,0,[[0,0],[.187,0],[.194,.013],[.191,.072],[.194,.078],[.188,.084],[0,.084]],0xae7737,23,9);
        for(const y of [.013,.071])b.turn(.218,t+y,0,[[.192,0],[.196,.003],[.193,.007]],0xe5bd7b,22,9);
        for(let i=0;i<4;i++)b.rod([.218+.19*cos(i*1.57+.7),t+.008,.19*sin(i*1.57+.7)],
          [.218+.19*cos(i*1.57+.7),t+.076,.19*sin(i*1.57+.7)],.007,0x6e3e1d,5,9);
      }
      b.tube(samples(9,v=>[.218+.043*cos(v*PI),h+.241+.037*sin(v*PI),.007]),.011,0xdbb068,9,6);
      for(const [a,c,off] of [[-.349,0x563922,.061],[-.119,0x726339,0]]) {
        b.turn(a,h,0,[[0,0],[.079,0],[.099,.035],[.101,.139+off],[.086,.169+off],[.054,.179+off],[.054,.21+off],[0,.21+off]],c,21,3);
        b.sheet(18,4,(u,v)=>[a+(.083-.024*v)*cos(2*PI*u),h+.166+off+.045*v+.008*sin(37*u)*(1-v),(.083-.024*v)*sin(2*PI*u)],.002,snow,6,.41,.055);
        b.turn(a,h+.193+off,0,[[.068,0],[.075,.003],[.07,.01]],0x813b26,16,6);
      }
    }
  });
}

function sideboard(b,x,z,w) {
  b.with(T(x,0,z),()=>{
    table(b,0,0,0,w,.876,.68,teak,7);
    b.panel(0,.473,0,w-.133,.598,.571,brown,9,.021);
    for(const d of sides){
      b.panel(w*.224*d,.457,.302,w*.41,.569,.061,oak,9,.015);
      b.panel(w*.224*d,.457,.346,w*.37,.492,.027,teak,9,.008);
      b.rod([d*.078,.609,.344],[d*.078,.609,.398],.021,brass,8,10);
    }
  });
}

// 有壓力油罐、加油口、手泵與三角爐架的火水爐。水壺只接觸爐架，爐芯四周留空。
function burner(b,x,y,z) {
  b.foot(x,y,z,.251,.234,.849);
  b.with(T(x,y,z).multiply(Y(-.38)),()=>{
    const enamel=0x49745f, copper=0xbb7837, nickel=0xc5baa1;
    b.turn(0,0,0,[[0,.007],[.154,.007],[.177,.015],[.179,.039],[.172,.051],[.17,.097],
      [.148,.129],[.066,.151],[0,.151]],enamel,30,1);
    for(const h of [.024,.105])
      b.turn(0,h,0,[[.164,0],[.177,0],[.181,.009],[.169,.013]],nickel,24,11);
    b.turn(0,0,0,[[0,.135],[.061,.135],[.061,.159],[.034,.171],[.034,.19],
      [.077,.204],[.084,.216],[.063,.226],[0,.226]],copper,22,10);
    b.turn(0,.218,0,[[.059,0],[.093,.009],[.107,.061],[.084,.068],[.072,.047],[.047,.044]],black,21,11);
    b.turn(0,.273,0,[[.088,0],[.113,0],[.114,.014],[.083,.017]],0x9c6936,23,10);
    b.turn(0,.318,0,[[.147,0],[.173,0],[.173,.024],[.148,.024],[.147,0]],0x5a5a4f,28,11);
    for(let i=0;i<3;i++)b.with(Y(i*PI*2/3+.389),()=>{
      b.tube([[0,.009,.147],[0,.048,.185],[0,.309,.185],[0,.348,.162],[0,.348,.087]],.011,nickel,11,7);
      b.panel(0,.354,.119,.024,.023,.099,iron,11,.004);
      b.panel(0,.066,.178,.034,.051,.029,copper,10,.006);
      b.rod([0,.073,.192],[0,.073,.205],.007,deep,7,11);
    });
    b.turn(.096,.116,.066,[[.032,0],[.028,.035],[.037,.039],[.037,.053],[0,.053]],brass,14,10);
    b.panel(.096,.172,.066,.041,.021,.011,teak,9);
    b.rod([-.064,.079,.132],[-.088,.079,.218],.023,nickel,12,11);
    b.rod([-.088,.079,.216],[-.097,.079,.252],.009,copper,9,10);
    b.rod([-.096,.079,.247],[-.101,.079,.269],.027,brown,12,9);
    b.rod([0,.196,.044],[0,.191,.204],.008,brass,8,10);
    b.rod([0,.191,.182],[0,.19,.212],.036,0x6c2917,13,9);
    b.rod([0,.19,.213],[0,.19,.221],.009,brass,6,10);
    if(b.fine) for(let i=0;i<14;i++) {
      const a=PI*i/7;
      b.rod([.079*cos(a),.227,.079*sin(a)],[.094*cos(a),.272,.094*sin(a)],.006,brass,5,10);
    }
  });
  kettle(b,x,y+.365,z);
}

export function plant(b,x,y,z,seed=0,large=false) {
  const size=large?1.61:1;
  b.foot(x,y,z,size*.203,size*.188,.683);
  b.with(T(x,y,z).scale({x:size,y:size,z:size}),()=>{
    b.turn(0,0,0,[[0,0],[.091,0],[.143,.174],[.156,.178],[.159,.209],[.136,.216],[.128,.158],[0,.156]],0x984f2e,18,1);
    b.turn(0,0,0,[[.126,.197],[0,.196]],brown,16);
    for(let j=0;j<(b.fine?13:7);j++)b.with(Y(j*2.396+seed),()=>{
      const h=.198+.267*(.5+sin(j*.83+seed)*.5),drop=.13+.097*cos(j*.79),s=.14+.13*sin(j*3.92);
      b.tube([[0,.156,0],[0,.215,.043],[.033,.218+h*.269,.064]],.005,0x60592b,9,5);
      const leaf=(u,v)=>[
        .033+(u-.5)*(.146*sin(PI*v)**.8+.006)+.039*cos(j*15)*v**2,
        .218+h*(.267+.762*v)-drop*v**4+.05*Math.abs(u-.5)*sin(v*PI),
        .064+v*s+.116*v*v-.017*sin(u*PI)+.035*(u-.5)*sin(j*61)*v
      ];
      b.sheet(2,b.fine?7:3,leaf,.0026,[0x506226,0x36542b,0x69833c,0x738a37][j%4],0,.178,.326);
      if (b.fine && large && !(j%2)) b.tube(samples(6,t=>{
        const [x,y,z]=leaf(.5,t*.936);
        return [x,y+.002,z+.003];
      }),.0026,0x96a458,0,4);
    });
  });
}

export function pendant(b,x,y,z,length=1.04) {
  b.turn(x,y,z,[[.082,-.062],[.138,-.019],[.132,0],[0,0]],brown,16,9);
  b.rod([x,y-.029,z],[x,y-length,z],.009,black,6);
  const base=y-length;
  b.turn(x,base,z,[[.063,-.077],[.049,.003],[.025,.047],[0,.047]],brass,16,10);
  b.turn(x,base,z,[[.231,-.167],[.239,-.153],[.11,-.056],[.087,-.023],[.054,-.021],[.052,-.075],[.226,-.168]],0x385c44,27,1);
  b.turn(x,base,z,[[.224,-.166],[.226,-.169],[.231,-.17],[.239,-.164],[.24,-.158],[.238,-.155]],0x87663f,36,10);
  // 乳白燈膽經細頸接到瓷座。燈罩內側有奶白反光面，外沿包銅。
  if(b.fine) {
    b.turn(x,base,z,[[.047,-.078],[.089,-.066],[.223,-.168],[.226,-.17]],0xcdbea1,32,1);
    b.turn(x,base,z,[[.029,-.122],[.043,-.112],[.041,-.096],[.046,-.09],[.042,-.062]],0xccbf93,21,10);
  }
  b.turn(x,base,z,[[0,-.238],[.023,-.234],[.045,-.22],[.057,-.205],[.064,-.182],[.062,-.161],
    [.052,-.141],[.034,-.122],[.031,-.108],[.031,-.076]],cream,26,20);
}

function setMeal(b) {
  // 窗邊那一位沒動過筷子。靠門的杯子剩半杯茶，碗裡留一點湯汁。
  const x=-.189,z=-1.402, y=.753;
  foldingTable(b,x,0,z,1.516,.973);
  const positions=[T(x+.421,0,z+.667),T(x-.177,0,z-.657)];
  for (const m of positions)b.with(m,()=>b.foot(0,0,0,.317,.32,.73));
  b.copies(a=>roundSeat(a),positions,'摺枱邊的木面圓凳');
  chair(b,x-.969,z-.157,1.68,true);
  b.with(T(x,y,z),()=>{
    // 摺過的布從桌子前後兩邊垂下。
    b.sheet(16,36,(u,v)=>{
      const k=(v-.5)*1.28,f=Math.min(.497,Math.abs(k)),fold=Math.max(0,Math.abs(k)-.508);
      return [(u-.5)*.428-.046,.014-fold*(.904+.105*sin(6.3*u))+.002*sin(u*41),
        Math.sign(k)*(f+Math.min(.021,fold)+.018*sin(u*16)*fold*4)];
    },.005,0xe4d4a5,6,.446,1.298);
    // 桌巾的兩道車縫線跟著折角轉向垂下。前緣留下不齊的抽紗。
    if (b.fine) {
      for(const d of sides)b.tube(samples(35,t=>{
        const k=(t-.5)*1.28,f=Math.min(.497,Math.abs(k)),fold=Math.max(0,Math.abs(k)-.508);
        return [-.046+d*.192,.02-fold*(.904+.105*sin(d>0?6:.309)),Math.sign(k)*(f+Math.min(.021,fold)+.004)];
      }),.0027,0xae7150,6,5);
      for(let j=0;j<24;j++){
        const u=(j+.5)/24,x=(u-.5)*.428-.046,y=.014-.132*(.904+.105*sin(6.3*u)),z=.518+.0093*sin(16*u);
        b.rod([x,y+.004,z],[x+.002*sin(j*7),y-.012-.004*cos(j*2.34),z+.002],.0026,0xd4bd8b,5,6);
      }
    }
    for(const d of sides) {
      const x=d*.414, z=d*.247;
      dinnerBowl(b,x,0,z,d>0);
      b.turn(x+.125*d,0,z-.101*d,[[0,0],[.042,0],[.075,.019],[.07,.024],[.046,.006],[0,.005]],milk,16);
      for(const j of sides) {
        const a=d<0 ? [x+.134+j*.011,.018,z-.127] : [x-.157,.097,z+.041*j];
        const c=d<0 ? [x+.117+j*.011,.015,z+.146] : [x+.123,.103,z+.066+.022*j];
        b.rod(a,c,.005,baker,7,9);
        b.rod(c,[c[0]+(c[0]-a[0])*.116,c[1],c[2]+(c[2]-a[2])*.116],.006,brass,6,10);
      }
    }
    cup(b,.276,.001,.086,false); cup(b,-.622,0,-.16);
    teapot(b,.002,.017,-.216);
    b.turn(-.047,.015,.103,[[0,0],[.094,0],[.182,.036],[.19,.053],[.18,.056],[.094,.017],[0,.014]],cream,32);
    b.turn(-.047,.015,.103,[[.162,.044],[.159,.043]],jade,34);
    // 幾片剩菜沉在盤底的醬汁裡。細莖沿葉片彎曲，切口露出淡色。
    b.turn(-.047,.031,.103,[[.094,.002],[0,.002]],0x784220,22);
    for(let j=0;j<7;j++) {
      const a=j*2.764,r=.087*sin(j*1.78);
      b.with(T(-.047+r*cos(a),.038+.003*j,.103+r*sin(a)).multiply(Y(a)),()=>{
        if(j%3===0)b.turn(0,0,0,[[0,0],[.033,0],[.033,.019],[.03,.023],[0,.023]],0xb76129,11);
        else{
          b.sheet(5,8,(u,v)=>[(u-.5)*.083*(.283+.756*sin(v*PI)),
            .009+.013*sin(v*5+j)+.006*cos(u*6),.128*(v-.5)],.007,0x566120,0,.08,.121);
          b.tube(samples(6,v=>[0,.018+.013*sin(v*5+j),.141*(v-.5)]),.004,0x899046,0,5);
        }
      });
    }
    thermos(b,.522,.002,-.275,0xb97742);
    tiffin(b,-.522,.002,.187);
  });
  cupboard(b,-2.37,-1.843,1.196);
  sideboard(b,1.826,-2.249,1.443);
  burner(b,1.419,.877,-2.202);
  b.panel(2.044,.907,-2.188,.419,.058,.33,0xad7448,9,.015);
  b.panel(2.081,.942,-2.174,.16,.008,.089,milk,11,.002);
  b.rod([2.153,.945,-2.184],[2.247,.954,-2.188],.017,brown,8,9);
  plant(b,-1.617,0,-2.437,4,true);
}

function diningWall(b) {
  pendant(b,-.34,2.825,-1.381,.831);
  b.rod([-.34,2.824,-2.989],[-.34,2.824,-1.317],.024,iron,8,11);
  b.rod([-.34,2.596,-2.9],[-.34,2.823,-2.377],.019,iron,6,11);
  b.panel(-.34,2.738,-3.014,.152,.248,.093,teak,9,.018);
  calendar(b,-1.871,1.606,-3.084);
  // 窗邊的炊事角。鍋蓋、長柄鐵勺和調味罐連同木架固定在會下沉的牆上。
  b.with(T(1.954,1.949,-3.064),()=>{
    b.panel(0,.121,.056,1.154,.123,.076,teak,9,.012);
    b.panel(0,.164,.127,1.196,.042,.288,oak,9,.012);
    for(const d of sides) {
      b.panel(d*.484,.051,.124,.044,.237,.217,teak,9,.009);
      b.rod([d*.49,.131,.249],[d*.49,.118,.304],.015,brass,7,10);
    }
    for(const [x,r,h,col] of [[-.33,.073,.114,0x6c7f5a],[-.136,.053,.197,0x382215],[.213,.092,.143,0x91643b]]){
      b.turn(x,.186,.123,[[0,0],[r*.91,0],[r,.02],[r,h-.026],[r*.761,h],[r*.581,h+.004],[r*.585,h+.028],[0,h+.028]],col,17,3);
      b.turn(x,.187+h,.123,[[r*.621,.017],[r*.62,.043],[0,.043]],brown,14,9);
    }
    if(!b.fine)return;
    for(const x of [-.247,.079,.241,.362]){
      b.tube([[x,.109,.081],[x,.068,.123],[x,.014,.136],[x,-.014,.156],[x,-.012,.198],[x,.012,.208]],.009,brass,10,6);
      if(x<0) {
        b.tube(samples(11,u=>[x+.059*cos(PI*u),-.057+.063*sin(PI*u),.171]),.008,iron,11,6);
        b.with(T(x,-.225,.15).multiply(X(PI/2)),()=>{
          b.turn(0,0,0,[[0,0],[.198,0],[.205,.013],[.196,.029],[.168,.034],[.13,.055],[.056,.068],[0,.069]],0xafada0,29,11);
          b.turn(0,0,0,[[.022,.066],[.024,.099],[.039,.104],[.031,.131],[0,.132]],brown,16,9);
        });
      } else {
        b.tube(samples(10,u=>[x+.017*cos(PI*u),-.024+.024*sin(PI*u),.169]),.005,iron,11,5);
        b.rod([x,-.029,.164],[x,-.298,.196],.011,0xadad89,8,11);
        b.rod([x,-.022,.164],[x,-.131,.177],.018,teak,7,9);
        b.with(T(x,-.346,.199).multiply(X(PI/2-.293)),()=>{
          if(x<.32)b.turn(0,0,0,[[0,-.044],[.036,-.027],[.056,0],[.052,0],[.031,-.022],[0,-.036]],0xb9b8a4,16,11);
          else b.panel(0,0,0,.076,.012,.116,0xaba58c,11,.005);
        });
      }
    }
  });
}


// 鐵床。被單先鋪過床墊，兩側垂落的皺褶在床尾收攏。
function bed(b,x,z,angle) {
  b.with(T(x,0,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.839,1.329,.759);
    b.panel(0,.412,0,1.094,.112,1.971,iron,11,.017);
    b.panel(0,.501,0,1.05,.154,1.89,snow,6,.064);
    for(const d of sides){
      const h=d<0?1.189:.88;
      for(const j of sides) {
        b.turn(j*.531,0,d*.982,[[.039,0],[.039,.056],[.021,.081],[.021,h-.15],[.032,h-.12],[.025,h-.076]],0x3b3527,11,11);
        b.turn(j*.531,h-.079,d*.982,[[.033,0],[.052,.027],[.051,.066],[0,.113]],brass,11,10);
      }
      b.tube(samples(16,u=>[(u-.5)*1.064,h-.12+.118*sin(u*PI),d*.982]),.026,0xa27b45,10,8);
      for(let i=1;i<8;i++) b.rod([(i-4)*.133,.464,d*.982],[(i-4)*.133,h-.12+.118*sin(i*PI/8),d*.982],.012,iron,7,11);
      b.tube(samples(10,u=>[(u-.5)*1.064,.625+.062*sin(u*PI),d*.982]),.017,0x766744,11);
    }
    b.sheet(b.fine?28:10,b.fine?20:7,(u,v)=>{
      const k=(u-.5)*1.58,e=(1-v)*1.563-.476;
      const dx=Math.max(0,Math.abs(k)-.473), dz=Math.max(0,e-.881);
      const t=Math.max(dx,dz), wrinkle=.015*sin(k*23+e*4)+.022*sin(14*e-k*6)+.007*cos(e*31+k*20);
      return [Math.sign(k)*(Math.min(.502,Math.abs(k))+.073*(1-Math.exp(-11*dx))+wrinkle*dx*2),
        .614+.039*sin(u*PI)-Math.max(0,t-.047)+wrinkle+.044*Math.exp(-72*(v-.932)**2),
        Math.min(.952,e)+.039*sin(13*k+v*.6)+.04*dz];
    },.032,0xf6d9ae,29,1.62,1.56,0xd4bf98,6);
    b.with(T(-.021,.689,-.698).multiply(Y(-.117)).multiply(X(.108)),()=>{
      b.panel(0,0,0,.764,.226,.374,0xeadbbd,6,.102);
      if(b.fine)for(const d of sides)b.tube(samples(9,u=>[(u-.5)*.682,.092+.018*sin(u*PI),d*.122]),.006,0x755335,6,5);
    });
  });
}

// 腳踏縫紉機。兩邊是鏤空鑄鐵架，皮帶接到底下的輪盤。
function sewingMachine(b,x,z) {
  b.with(T(x,0,z),()=>{
    b.foot(0,0,0,.998,.589,.789);
    b.panel(0,.733,0,1.499,.077,.734,teak,9,.027,1,b.room?6:0);
    b.panel(0,.698,0,1.434,.027,.686,brown,9,.009);
    for(const d of sides) {
      const q=d*.517;
      b.panel(q,.054,0,.108,.071,.65,iron,11,.022);
      b.panel(q,.659,0,.094,.089,.629,iron,11,.015);
      for(const j of sides) {
        b.tube([[q,.054,.287*j],[q,.134,.239*j],[q,.424,.151*j],[q,.589,.208*j],
          [q,.654,.276*j]],.024,iron,11,7);
        b.rod([q,.16,.214*j],[q,.578,-.18*j],.014,iron,6,11);
      }
      b.tube(samples(18,u=>[q,.367+.132*cos(u*2*PI),.126*sin(u*2*PI)]),.018,iron,11,7);
    }
    b.rod([-.552,.188,.04],[.55,.188,.04],.016,deep,10,11);
    for(let j=0;j<12;j++) b.panel((j-5.5)*.028,.153,.157,.018,.017,.238,deep,11);
    for(const h of [.05,.267]) b.panel(0,.15,h,.365,.034,.034,iron,11,.008);
    b.panel(-.532,.591,.021,.375,.17,.584,baker,9,.014);
    b.panel(-.532,.588,.32,.341,.136,.039,oak,9,.008);
    b.rod([-.532,.591,.339],[-.532,.591,.401],.025,brass,10,10);
    const wheel=(x,y,r)=>{
      b.tube(samples(29,u=>[x,y+r*cos(2*PI*u),r*sin(2*PI*u)]),.014,iron,11,8);
      b.tube(samples(27,u=>[x-.012,y+r*cos(2*PI*u),r*sin(2*PI*u)]),.008,brass,10,7);
      for(let j=0;j<8;j++) b.rod([x,y,0],[x,y+r*cos(j*PI/4),r*sin(j*PI/4)],.007,iron,6,11);
      b.rod([x-.057,y,0],[x+.037,y,0],.027,brass,10,10);
    };
    wheel(.389,.347,.228);wheel(.389,1.06,.117);
    for(const j of sides)b.rod([.389,.347,.231*j],[.389,1.06,.122*j],.005,0x52331c,5,9);
    b.panel(.039,.792,0,.678,.043,.275,black,0,.013);
    b.panel(.039,.817,0,.641,.016,.244,0x6e5936,10,.006);
    b.panel(.047,.825,0,.616,.007,.228,black);
    b.turn(.218,.826,0,[[.091,0],[.086,.034],[.063,.069],[.061,.202],[.077,.23],[.064,.262],[0,.275]],0x0f1310,18,11);
    b.tube([[.218,.932,0],[.215,1.044,0],[.182,1.095,0],[.086,1.105,0],[-.108,1.093,0],
      [-.158,1.074,0],[-.182,1.015,0]],.054,0x121612,11,13);
    b.turn(-.176,.956,0,[[.039,0],[.057,.032],[.061,.14],[.047,.188],[.021,.191],[0,.197]],0x111713,16,11);
    for(const a of [.997,1.114])b.turn(-.176,a,0,[[.059,0],[.063,.004],[.063,.012],[.059,.014]],brass,18,10);
    b.rod([-.194,.849,.024],[-.194,1.176,.024],.007,milk,7,11);
    b.panel(-.202,.847,.029,.062,.009,.037,0xa59b81,11,.004);
    b.rod([.141,1.14,0],[.141,1.278,0],.007,brass,6,10);
    b.turn(.141,1.149,0,[[.038,0],[.038,.009],[.031,.012],[.031,.092],[.038,.096],[.038,.103],[0,.103]],wine,13,6);
    b.tube([[.141,1.203,.028],[-.116,1.189,.029],[-.183,1.13,.06],[-.186,1.014,.06],[-.196,.851,.03]],.0018,0xc87d67,6,4);
    b.tube(samples(17,u=>[.18-.321*u,1.091+.033*sin(PI*u),.051]),.003,brass,10,5);
    // 裁下來的布還壓在針腳下，布邊繞過桌面。
    const cloth=(u,v)=>{
      const t=(1-v)*.861-.091,k=Math.min(.37,t),over=Math.max(0,t-.37);
      return [-.234+(u-.5)*(.264+.34*(1-v))-.13*(1-v),.845-over-.059*Math.min(1,Math.max(0,t)*3)+.009*sin(12*u+v*8),
        k+.039*(1-Math.exp(-12*over))+.034*sin(u*16+v*3)*over*2];
    };
    b.sheet(16,18,cloth,.008,0xc48a6b,6,.529,.861,0x8f4f39,6);
    if(b.fine)for(const a of [.046,.086,.92])b.tube(samples(22,v=>cloth(a,v)),.006,snow,6,5);
    b.tube([[.339,1.051,0],[.285,1.054,0],[.215,1.054,0]],.024,brass,10);
  });
}

function sewingTin(b,x,y,z) {
  b.foot(x,y,z,.181,.164,.87);
  b.turn(x,y,z,[[0,0],[.139,0],[.141,.067],[.134,.072],[.13,.066],[.126,.007],[0,.007]],0x99603f,22,10);
  b.turn(x,y,z,[[.141,.015],[.142,.06]],wine,22,29);
  for(let j=0;j<5;j++){
    const a=j*2.56;
    b.turn(x+.083*sin(a),y+.01,z+.082*cos(a),[[.024,0],[.024,.008],[.019,.009],[.019,.071],[.025,.074],[.025,.081],[0,.081]],
      [snow,wine,teak,0x557863,0xceb15b][j],10,6);
  }
  b.with(T(x,y+.091,z-.159).multiply(X(-1.076)),()=>{
    b.turn(0,0,0,[[.145,-.021],[.145,0],[.141,.009],[0,.009]],brass,24,10);
    b.turn(0,0,0,[[.125,.009],[0,.01]],0x8f402e,24,6);
    for(let j=0;j<6;j++)b.turn(.052*cos(j*PI/3),.012,.052*sin(j*PI/3),[[.033,0],[0,.002]],0xd48946,9);
  });
}

function greenLamp(b,x,y,z) {
  b.foot(x,y,z,.18,.168,.854);
  b.turn(x,y,z,[[0,0],[.117,0],[.146,.019],[.131,.05],[.055,.069],[.046,.137],[.021,.148]],brass,19,10);
  for(const s of sides) {
    b.tube([[x,y+.068,z],[x+s*.116,y+.137,z],[x+s*.139,y+.281,z],[x+s*.138,y+.398,z]],.011,brass,10,8);
    b.rod([x+s*.133,y+.401,z],[x+s*.218,y+.401,z],.018,brass,10,10);
  }
  b.with(T(x,y+.387,z).multiply(X(-.186)),()=>{
    b.sheet(10,20,(u,v)=>{
      const phi=v*PI;
      return [(u-.5)*.409,.133*sin(phi)*(1-.441*(2*u-1)**6),.139*cos(phi)*(1-.326*(2*u-1)**8)];
    },.009,0x215532,1,.422,.408,0xe8d4a9,20);
    b.rod([-.133,.009,0],[.133,.009,0],.032,cream,13,20);
  });
  b.tube([[x+.124,y+.392,z+.101],[x+.15,y+.197,z+.102],[x+.143,y+.173,z+.105]],.004,brass,10);
  b.turn(x+.143,y+.137,z+.105,[[0,0],[.018,.016],[.008,.042]],brass,10,10);
}


// 座扇有前後兩層護網、葉片、電機與桌面旋鈕。
function fan(b,x,y,z,angle) {
  b.with(T(x,y,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.221,.211,.77);
    b.turn(0,0,0,[[0,0],[.151,0],[.149,.039],[.113,.057],[.059,.078],[.051,.161],[.032,.312],[0,.337]],0x3f6349,17,1);
    b.turn(0,.046,.109,[[.023,0],[.022,.033],[0,.038]],brass,10,10);
    b.with(T(0,.411,.061).multiply(X(-.126)),()=>{
      b.with(X(PI/2),()=>{
        b.turn(0,0,0,[[0,-.199],[.06,-.184],[.077,-.153],[.078,-.078],[.052,-.034],[.029,-.016],[.022,.062]],jade,17,1);
        b.turn(0,0,0,[[.058,.061],[.06,.083],[.04,.097],[0,.102]],brass,18,10);
      });
      for(let j=0;j<3;j++)b.with(Z(j*2*PI/3),()=>{
        b.sheet(5,7,(u,v)=>[(u-.5)*(.045+.105*sin(v*PI))+.042*v,.031+v*.146,.043*(u-.5)+.012*sin(4*v)],.006,0x5e7148,11,.152,.15);
      });
      for(const d of sides) {
        b.tube(samples(27,u=>[.201*sin(2*PI*u),.201*cos(2*PI*u),d*.027]),.005,brass,10,6);
        if(b.fine)b.tube(samples(27,u=>[.131*sin(2*PI*u),.131*cos(2*PI*u),d*.069]),.003,milk,11,5);
      }
      const count=b.fine?24:10;
      for(let j=0;j<count;j++)b.with(Z(j*2*PI/count),()=>{
        b.tube([[.048,0,-.081],[.135,0,-.068],[.201,0,-.027],[.201,0,.027],[.135,0,.068],[.051,0,.079]],.003,0x947d52,11,4);
      });
    });
    b.tube([[0,.044,-.122],[.061,.007,-.158],[.127,.008,-.144],[.187,.009,-.238]],.006,black);
  });
}

function trunk(b,x,z) {
  b.foot(x,0,z,.717,.363,.824);
  b.panel(x,.189,z,.886,.369,.441,oak,9,.037);
  b.panel(x,.388,z,.909,.054,.457,teak,9,.017);
  b.panel(x,.427,z,.88,.036,.437,brown,9,.017);
  for(const d of sides){
    b.panel(x+d*.279,.221,z+.221,.061,.405,.018,brass,10,.005);
    b.panel(x+d*.279,.442,z,.061,.019,.452,brass,10,.005);
    b.panel(x,.046+.337*(d+1)/2,z+.228,.902,.036,.019,0x302316,11,.005);
  }
  b.panel(x,.343,z+.241,.101,.139,.024,brass,10,.009);
  b.tube([[x-.097,.198,z+.219],[x-.089,.143,z+.254],[x+.09,.143,z+.254],[x+.097,.198,z+.219]],.011,brass,10);
}

function stitch(b) {
  sewingMachine(b,-.297,-1.529);
  sewingTin(b,.259,.772,-1.419);
  greenLamp(b,-.854,.772,-1.676);
  ashtray(b,-.009,.772,-1.263);
  chair(b,-.844,-.773,-2.564);
  bed(b,1.695,-1.689,.032);
  trunk(b,.923,-.393);
  fan(b,.767,.445,-.397,-.874);
  sideboard(b,-1.967,-2.273,1.197);
  tableLamp(b,-2.215,.878,-2.291);
  thermos(b,-1.538,.878,-2.248,0x607e61);
  plant(b,2.483,0,-2.597,12);
  b.with(T(1.183,.451,-.354).multiply(Y(-.716)),()=>alarm(b,0,0,0));
}

// 對街沒有作品。把傢俱和掛件分開組裝，牆落下時，鐘和鏡子會跟著下沉。
// 五斗櫃的第二抽屜沒推到底。木榫、拉環與轉軸分開，頂板剛好到腰上。
function tallboy(b,x,z,pull) {
  b.foot(x,0,z,.572,.299,.762);
  b.with(T(x,0,z),()=>{
    for(const d of sides) {
      for(const s of sides)b.turn(d*.419,0,s*.203,[[.029,0],[.043,.066],[.039,.141],[.048,.164]],brown,9,9);
      b.panel(d*.451,.568,0,.051,.881,.476,oak,9,.009);
      b.panel(d*.466,.595,.029,.033,.691,.307,teak,9,.006);
      b.panel(d*.449,.575,.244,.062,.894,.062,brown,9,.007);
    }
    b.panel(0,.569,-.227,.913,.868,.044,teak,9,.01);
    b.panel(0,1.009,0,1.003,.077,.519,teak,9,.01);
    b.panel(0,.127,0,.994,.061,.508,brown,9,.01);
    for(let j=0;j<5;j++){
      const h=.236+j*.161,t=j===3?pull:0;
      b.panel(0,h-.052,t,.842,.028,.447,brown,9,.006);
      b.panel(0,h,.219+t,.838,.145,.044,teak,9,.011);
      b.panel(0,h,.238+t,.783,.113,.022,j%2?oak:brown,9,.006);
      for(const d of sides) {
        const a=d*.242;
        b.panel(.393*d,h,t,.026,.131,.421,oak,9,.007);
        b.rod([a,h+.017,t+.245],[a,h+.017,t+.274],.019,brass,8,10);
        if(b.fine)b.tube(samples(10,p=>[a+.037*sin(p*2*PI),h-.017+.037*cos(p*2*PI),.276+t]),.004,brass,10,4);
      }
    }
  });
}

// 玄關之外的生活痕跡。盡可能貼著後牆擺，門扇往裡退時保留兩側旋轉的空間。
export function belongings(b,q,f,w) {
  const i=q.i,back=f-4.033,front=f-.48;
  const seat=(x,z)=>b.with(T(x,0,z),()=>{b.foot(0,0,0,.231,.216);roundSeat(b);});
  const stand=(x,z)=>table(b,x,0,z,.894,.796,.519,oak);
  const wall=(d,make)=>b.with(T(d*(w/2-.227),0,f-2.096).multiply(Y(-d*PI/2)),make);
  switch(i) {
    case 0:
      tallboy(b,1.798,back+.366,.076);alarm(b,1.682,1.048,back+.422);cup(b,2.126,1.048,back+.351);
      basket(b,1.633,0,front-.617);
      break;
    case 1:
      stand(1.849,-1.871);receiver(b,1.783,.796,-1.864,-.431,true);
      chair(b,1.538,-1.076,2.57);ashtray(b,2.13,.796,-1.707);
      wall(-1,()=>calendar(b,.28,1.92,0));
      break;
    case 2:
      chair(b,-.566,-1.787,1.062,true); seat(1.627,-1.931);
      sideboard(b,1.866,back+.411,1.272);
      thermos(b,2.247,.877,back+.419);sewingTin(b,1.901,.877,back+.479);
      drapes(b,0,1.78,back+.015,w*.51,1.48,6,false);
      wall(-1,()=>{
        calendar(b,.539,1.998,0);
        // 晚飯已經盛好，鑰匙和縫過兩次的書包還一起掛在門邊。
        b.panel(-.466,2.083,.048,1.245,.134,.088,oak,9,.011);
        for(let j=-1;j<=1;j++){
          const x=-.466+j*.431;
          b.rod([x,2.075,.077],[x,2.135,.229],.022,brass,8,10);
          b.rod([x,2.119,.224],[x,2.161,.242],.029,brass,10,10);
        }
        b.tube([[-.764,1.569,.133],[-.674,1.828,.139],[-.55,2.053,.175],[-.472,2.127,.172],
          [-.411,2.094,.149],[-.317,1.925,.139],[-.214,1.539,.141]],.018,brown,9,7);
        b.panel(-.49,1.435,.131,.526,.342,.172,0x4c2716,9,.022);
        b.panel(-.49,1.479,.222,.536,.21,.026,0x885535,9,.011);
        for(const d of sides){
          const x=-.49+d*.154;
          b.panel(x,1.425,.245,.046,.242,.024,0x452618,9,.005);
          b.panel(x,1.386,.26,.054,.054,.017,brass,10,.004);
          if(b.fine)for(let j=-4;j<5;j++)
            b.panel(x+j*.012,1.409,.241,.006,.006,.007,0xc8a77a);
        }
        b.tube(samples(10,v=>[-.035+.042*cos(2*PI*v),2.048+.049*sin(2*PI*v),.171]),.006,brass,10);
        for(const d of sides){
          const x=-.034+d*.037;
          b.rod([-.035,2.002,.171],[x,1.89,.177],.011,brass,7,10);
          b.panel(x+.014*d,1.913,.176,.038,.033,.013,brass,10);
        }
      });
      break;
    case 3:
      seat(.939,-1.03);chair(b,.393,-2.566,.137);
      tallboy(b,-1.767,-2.408,.027);receiver(b,-1.742,1.048,-2.387,.344,true);
      plant(b,-1.697,0,-1.694,i,true);wall(-1,()=>shrine(b,-.519,1.352,0));
      break;
    case 4:
    case 11:
      b.with(T(0,q.base-.002,0),()=>{
        if(i===4) {
          clogs(b,-1.589,0,-.611);
          basket(b,1.945,0,-.868);
          plant(b,2.159,0,.064,i);
        } else {
          stand(1.797,-1.001);thermos(b,1.694,.796,-1.008);
          cup(b,2.026,.796,-.824);plant(b,-1.979,0,-.732,i,true);
        }
      });
      break;
    case 5:
      trunk(b,1.854,-2.199);tiffin(b,1.633,.451,-2.193);
      umbrella(b,2.521,0,.147,i); wall(1,()=>postBoxes(b,-.619,1.611,0,1));
      break;
    case 6:
      b.with(T(1.61,.012,-2.486),()=>{stand(0,0);fan(b,0,.796,0,-.556);});
      basket(b,1.238,0,-1.18);chair(b,-1.897,-1.346,1.068);
      wall(1,()=>birdcage(b,.261,1.717,.37));
      break;
    case 7:
      foldingTable(b,1.509,0,-2.129,1.162,.78);
      greenLamp(b,1.847,.753,-2.193);abacus(b,1.383,.754,-2.03);
      cup(b,1.122,.753,-2.262);seat(1.661,-1.377);wall(1,()=>calendar(b,-.234,1.773,0));
      break;
    case 8:
      wall(-1,()=>shrine(b,-.296,1.728,0));
      if(b.fine)clogs(b,-1.51,0,-1.803);
      break;
    case 9:
      tallboy(b,1.794,back+.344,.136);receiver(b,1.739,1.048,back+.421,-.211);
      wall(-1,()=>mirror(b,-.741,1.602,.01,.731,1.133));
      chair(b,-1.694,-1.348,.842,true);basket(b,-1.945,0,.159);
      break;
    case 10:
      stand(1.684,-1.761);phone(b,1.714,.796,-1.771,-.29);
      seat(1.549,-1.038);shrine(b,2.129,1.593,back);
      break;
    case 12: case 13: case 21:
      stand((i===13?-1:1)*1.025,-1.423);
      if(i===13)tiffin(b,-1.113,.797,-1.446);
      if(i===12)thermos(b,1.118,.797,-1.463);
      if(i===21)receiver(b,1.136,.797,-1.416,-.202);
      break;
    case 14: case 16: case 18: case 20:
      if(i%4===2) {
        basket(b,-1.997,0,.233);
        plant(b,2.213,0,-.462,i);
      } else {
        trunk(b,-1.834,-3.012);umbrella(b,-2.591,0,-.619,i);
        clogs(b,1.633,0,-.231);
      }
      break;
    case 15: case 17: case 19:
      chair(b,1.041,-2.213,-.152,i===19);
      if(i!==15)seat(2.342,-1.546);
      if(i===17)wall(1,()=>shrine(b,.429,1.461,0));
      if(i===19)wall(1,()=>birdcage(b,.111,1.729,.37));
      break;
    case 22: case 23: case 24: case 25: case 26: case 27: case 28: case 29:
      if(i===22 || i===29)cup(b,-.179,.382,f-2.198);
      if(i===23)ashtray(b,-.146,.382,f-2.167);
      if(i===24)teapot(b,-.066,.382,f-2.182);
      if(i===26 || i===28)sewingTin(b,.179,.381,f-2.137);
      if(i===29)receiver(b,1.773,0,f-1.069,-.18);
      break;
    case 30:
      sideboard(b,-1.611,back+.451,1.496);
      phone(b,-1.383,.876,back+.481,.433);bowl(b,-2.092,.876,back+.491);
      plant(b,1.736,0,back+.638,i,true);
      break;
    case 31:
      tallboy(b,-1.649,back+.348,.137);
      mirror(b,-1.638,1.664,back,.716,1.072);
      alarm(b,-1.821,1.049,back+.382);
      sewingTin(b,-1.392,1.049,back+.399);
      chair(b,-1.266,back+1.269,2.759,true);
      trunk(b,1.875,back+.454);thermos(b,1.753,.452,back+.463);
      break;
    case 32:
      sideboard(b,1.738,back+.451,1.343);
      receiver(b,1.622,.877,back+.519,-.354,true);
      tiffin(b,2.178,.877,back+.406);
      table(b,-1.461,0,back+1.101,1.381,.744,.686,teak,6);
      abacus(b,-1.383,.745,back+1.229);cup(b,-.997,.746,back+1.184);greenLamp(b,-1.936,.744,back+.976);
      seat(-1.521,back+1.811);
      break;
    case 33:
      b.with(T(-1.617,0,back+.169),()=>shrine(b,0,1.116,-.167));
      trunk(b,-1.601,back+.41);basket(b,-1.468,.452,back+.423);
      chair(b,1.827,back+.941,-.931,true);plant(b,1.493,0,back+1.734,i,true);
      birdcage(b,1.883,1.689,back+.367);
      break;
    case 34:
      foldingTable(b,-1.404,0,back+1.082,1.437,.844);
      ironPress(b,-1.745,.754,back+1.179);sewingTin(b,-1.021,.753,back+1.143);
      for(let j=0;j<3;j++)b.panel(-1.263,.768+.041*j,back+.887,.459,.042,.284,j===1?chalk:snow,6,.012);
      seat(-1.587,back+1.776); basket(b,2.083,0,back+1.322);
      break;
    case 35:
      tallboy(b,1.852,back+.413,0);fan(b,1.768,1.047,back+.357,-.477);
      calendar(b,-1.707,1.849,back);trunk(b,-1.599,back+.456);tiffin(b,-1.753,.451,back+.514);
      break;
  }
}

// 竹籠懸在鐵托上，底盤可抽洗。小門滑到一半，籠裡只有空棲木與兩隻釉白水盅。
function birdcage(b,x,y,z) {
  b.with(T(x,y,z),()=>{
    b.panel(0,.781,-.372,.107,.289,.039,brown,9,.012);
    b.rod([0,.742,-.377],[0,.873,.069],.016,brass,8,10);
    b.rod([0,.67,-.377],[0,.833,-.074],.013,iron,7,11);
    b.tube([[0,.635,0],[0,.704,0],[0,.759,.026],[0,.823,.036],[0,.886,.012],
      [0,.899,-.032],[0,.879,-.063],[0,.837,-.056]],.009,brass,10,7);
    b.turn(0,0,0,[[0,.004],[.193,.004],[.213,.019],[.217,.051],[.206,.066],[.198,.034],[0,.034]],teak,28,9);
    b.turn(0,0,0,[[.216,.027],[.219,.031],[.219,.044],[.215,.047]],brass,28,10);
    b.panel(0,.037,.221,.052,.019,.033,brass,10,.006);
    for(const h of [.064,.128,.346,.422])b.turn(0,h,0,[[.193,0],[.21,0],[.21,.016],[.193,.016],[.193,0]],0xa06736,28,9);
    const n=b.fine?38:21;
    for(let j=0;j<n;j++){
      const a=j*PI*2/n, px=cos(a), pz=sin(a);
      const post=(r,h)=>[r*px,h,r*pz], low=pz>.946?.247:.062;
      b.tube([post(.202,low),post(.202,.429),post(.185,.508),post(.136,.571),post(.031,.625)],.0045,0xaf7538,9,4);
    }
    b.turn(0,.608,0,[[0,0],[.052,0],[.047,.025],[.019,.034],[.03,.062],[0,.071]],brass,14,10);
    b.rod([-.203,.199,.022],[.203,.199,.022],.011,brown,7,9);
    for(const d of sides) {
      b.rod([.071*d,.089,.191],[.071*d,.387,.191],.008,brown,6,9);
      b.turn(d*.137,.147,-.075,[[0,0],[.031,0],[.044,.048],[.039,.056],[.033,.017],[0,.017]],cream,14,30);
      b.rod([d*.186,.156,-.074],[d*.129,.156,-.074],.007,brass,6,10);
    }
    for(const h of [.244,.391])b.panel(0,h,.211,.158,.013,.014,teak,9);
    b.rod([.056,.243,.207],[.056,.242,.238],.009,brass,7,10);
  });
}

// 三條弧邊夾板，下方是兩組可交疊的鋼腳和可轉的扣鎖。
function supperTable(b,x,z) {
  b.foot(x,0,z,.762,.671,.71);
  b.with(T(x,0,z),()=>{
    b.turn(0,0,0,[[0,.694],[.674,.694],[.692,.705],[.694,.739],[.687,.753],[0,.753]],teak,44,9,6);
    b.turn(0,.712,0,[[.694,0],[.696,.002],[.696,.011],[.694,.012]],0xbaa26e,44,10);
    for(const d of sides) {
      b.panel(.317*d,.664,0,.062,.064,1.013,brown,9,.009);
      b.rod([-.417,.082,.279*d],[.417,.082,.279*d],.013,iron,7,11);
      for (const c of sides) {
        const k=.274*d+.031*c;
        b.rod([.432*c,.025,k],[-.336*c,.664,k],.017,0x746f55,8,11);
        b.turn(.432*c,0,k,[[.022,0],[.024,.038],[.017,.045]],iron,9,11);
        b.rod([.317*c,.663,k-.076],[.317*c,.663,k+.076],.024,brass,9,10);
      }
      b.rod([0,.382,.274*d-.072],[0,.382,.274*d+.072],.029,brass,9,10);
    }
  });
}

// 相鄰的二、三樓被逐間拆走，門邊鉸鍊、燈座、踢腳板還留在一道共用牆上。
// 批灰的斷口和半截地板從高處也看得到。後巷是舊漆、風口與排水立管。
export function tornHouse(b,f,detail) {
  const z=f-4.018,bottom=3.821;
  const paint=[0x916341,0x6e6644,0x677155,0x755047];
  for(let j=0;j<3;j++) for(const d of sides) {
    const id=j*2+(d>0?1:0),x=d*1.446,y=bottom+3.067*j;
    if(id===5)continue;
    b.with(T(x,y,z),()=>{
      b.panel(0,1.535,-.168,2.899,3.071,.341,jade,28);
      if(detail)remnant(b,2.874,3.072,id+2);
      else {
        b.panel(0,1.535,.029,2.854,3.033,.067,snow,12+(id+2)%4);
        b.panel(0,.203,.067,2.79,.375,.123,0x3f2b19,9);
        b.panel(.516*d,1.69,.082,.684,1.042,.039,paint[id%4],12+(id+2)%4);
      }
      b.panel(0,3.057,-.025,2.901,.126,.601,0x837a61,1);
      b.panel(0,-.037,.177,2.893,.163,.743,deep,1);
      b.panel(0,1.624,-.354,1.27,.776,.081,deep);
      for(let k=-2;k<=2;k++)b.panel(0,1.647+k*.133,-.426,1.33,.056,.103,chalk);
      for(let k=0;k<6;k++) {
        const l=.384+.461*Math.abs(sin(k*5.916+id*.146));
        b.panel(-1.243+k*.471,-.036,l*.5,.136,.12,l,paint[(id+k)%4],9);
        if(detail)b.panel(-1.222+k*.471,3.132,.097,.417,.13+.118*sin(k*1.527),.309,paint[(id+k)%4],1);
      }
    });
  }
  b.tube([[-2.681,bottom-.23,z-.491],[-2.681,12.631,z-.491],[-2.681,12.951,z-.417],[-2.681,12.957,z]],.077,milk);
  for(let j=0;j<4;j++)b.panel(-2.678,bottom+j*2.893,z-.417,.207,.169,.273,deep);
  b.rod([-2.878,11.955,z],[1.441,7.961,z],.056,chalk);
}

export function radioMeal(b) {
  const x=-.513,z=-.606,h=.753;
  supperTable(b,x,z);
  b.with(T(x,h,z),()=>{
    receiver(b,.016,0,-.369,-.196,true);
    dinnerBowl(b,-.377,0,.034);dinnerBowl(b,.399,0,.068,true);
    teapot(b,-.124,0,.059);cup(b,.242,0,.283,false);
    cup(b,-.276,0,-.179);
    for(const d of sides) {
      b.rod([-.526+d*.012,.011,-.069],[-.526+d*.012,.011,.187],.005,brown,6,9);
      b.rod([.286,.099,.094+d*.011],[.533,.099,.028+d*.011],.005,brown,6,9);
    }
    b.turn(-.159,0,.327,[[0,.003],[.09,.003],[.132,.037],[.118,.041],[.081,.017],[0,.017]],snow,21);
    for(let j=-1;j<=1;j++)b.turn(-.166+j*.043,.016,.327+j*.024,[[0,0],[.033,.012],[.023,.041],[0,.053]],0xcf8a44,10);
  });
  const stools=[T(x+.92,0,z-.121),T(x-.891,0,z+.224)];
  for(const m of stools)b.with(m,()=>b.foot(0,0,0,.246,.262,.724));
  b.copies(a=>roundSeat(a),stools,'收音機前的兩張凳子');
  pendant(b,x,3.67,z,1.361);
  sideboard(b,1.68,-2.433,1.389);
  basket(b,1.684,.879,-2.514);
  thermos(b,2.116,.876,-2.394);
  tiffin(b,1.188,.876,-2.364);
  birdcage(b,1.91,1.738,-2.704);
  chair(b,-1.888,-2.051,.643,true);
  calendar(b,-2.252,1.793,-3.068);
  clogs(b,2.201,0,.198);
}

export function flatInterior(b,i) {
  switch(i) {
    case 23:
      bed(b,-1.636,-1.493,.074); screen(b,.007,-1.92,1.207);
      sideboard(b,1.79,-2.32,1.332); alarm(b,1.323,.877,-2.303);
      receiver(b,2.009,.877,-2.389,-.181);
      trunk(b,1.453,-.683);umbrella(b,2.32,0,-.224,1);
      break;
    case 24:
      chair(b,1.672,-1.802,-1.235,true); chair(b,-1.172,-1.116,1.21);
      table(b,.291,0,-1.341,1.325,.571,.762,teak);
      teapot(b,.081,.572,-1.383); cup(b,-.197,.572,-1.266,false);
      cup(b,.673,.572,-1.509); tiffin(b,.728,.572,-1.16);
      plant(b,1.924,0,-2.442,3,true); basket(b,-1.571,0,-2.254);
      clogs(b,-1.492,0,-.411);
      break;
    case 25:
      table(b,.172,0,-1.426,1.791,.784,.687,teak);
      ironPress(b,.767,.784,-1.394);
      for(let i=0;i<5;i++) b.panel(-.329,.811+i*.044,-1.402,.566,.049,.428,[snow,milk,wine,cream,0xb48362][i],6,.02);
      trunk(b,-1.712,-1.716);basket(b,-1.483,.451,-1.718);
      phone(b,-1.953,.451,-1.744,.136);
      chair(b,.263,-2.092,.267);screen(b,1.913,-1.467,-1.18);
      break;
    case 26: stitch(b); break;
    case 27: setMeal(b); break;
    case 28: mahjong(b); break;
    case 29:
      table(b,-.252,0,-1.527,1.84,.79,.693,teak);
      phone(b,.376,.79,-1.574,-.263);abacus(b,-.171,.791,-1.384);
      greenLamp(b,-.944,.79,-1.71);cup(b,-.704,.791,-1.352);
      chair(b,-.339,-.799,PI-.26);cupboard(b,2.176,-1.833,-.774);
      trunk(b,-1.826,-2.248); basket(b,-1.789,0,-1.359);
      break;
    default:return false;
  }
  return true;
}
export function flatSurface(b,i) {
  if(i===27)diningWall(b);
  if(i===24)shrine(b,-1.898,1.271,-3.082);
  if(i===29)calendar(b,-1.802,1.684,-3.079);
  if(i===26){
    mirror(b,-1.978,1.604,-3.081,.823,1.171);
    b.panel(-1.94,.957,-2.936,1.184,.051,.288,teak,9,.012);
    for (const d of sides)b.panel(-1.94+d*.404,.912,-3.002,.036,.102,.147,brass,10,.006);
  }
}

// 皺了的傘面從傘骨收進去，木柄彎回來。木屐留在走廊內緣。
export function umbrella(b,x,y,z,seed) {
  b.with(T(x,y,z).multiply(Z(.087*sin(seed))),()=>{
    b.foot(0,0,0,.089,.086,.68);
    b.rod([0,0,0],[0,.876,0],.009,brass,7,10);
    b.sheet(b.fine?24:12,6,(u,v)=>{
      const a=2*PI*u, r=.012+.066*v+.016*v*cos(8*a)-.024*Math.exp(-((v-.641)**2)*43);
      return [r*cos(a+v*.743),.072+.661*v+.018*cos(a*8)*v,-r*sin(a+v*.743)];
    },.005,seed%3 ? deep:jade,6,.334,.712);
    b.turn(0,.472,0,[[.047,0],[.051,.035]],0x865f3a,12,9);
    b.tube(samples(13,t=>[.052*(1-cos(t*PI)),.854+.058*sin(t*PI),0]),.013,teak,9,8);
    b.rod([.104,.851,0],[.104,.81,0],.013,teak,8,9);
  });
}
export function clogs(b,x,y,z) {
  for(const d of sides)b.with(T(x+.079*d,y,z+.029*d).multiply(Y(.236*d)),()=>{
    b.foot(0,0,0,.101,.168,.82);
    for(const k of sides)b.panel(0,.019,.083*k,.091,.038,.036,oak,9,.008);
    b.panel(0,.051,0,.102,.035,.257,teak,9,.014);
    b.tube(samples(9,t=>[.051*cos(t*PI),.06+.076*sin(t*PI),.043]),.014,brown,6,7);
    b.rod([0,.069,.106],[0,.133,.046],.012,brown,8,6);
  });
}

export function postBoxes(b,x,y,z,n=2) {
  b.panel(x,y,z+.032,n*.356+.044,.763,.068,brown,9,.014);
  for(let i=0;i<n;i++)for(let j=0;j<3;j++) {
    const u=x+(i-(n-1)*.5)*.356, v=y+(j-1)*.244;
    const col=[0x48513d,0x848167,0x3b5243,0x824628,0x344337,0xa17a43][(i*3+j)%6];
    b.panel(u,v,z+.139,.351,.239,.176,iron,11,.018);
    b.with(T(u-.162,v,z+.234).multiply(Y(i===1 && j===0?-.154:0)),()=>{
      b.panel(.163,0,0,.327,.219,.035,col,1,.009);
      b.panel(.161,.049,.018,.203,.037,.014,black);
      b.with(T(.161,.076,.037).multiply(X(-.24)),()=>b.panel(0,0,0,.229,.019,.067,0x9a815a,11,.004));
      b.panel(.128,-.049,.022,.124,.047,.016,brass,10,.004);
      b.panel(.128,-.049,.031,.106,.033,.007,j%2?deep:milk);
      b.rod([.274,-.047,.023],[.274,-.047,.046],.018,brass,9,10);
      if(b.fine) for(const k of sides)b.rod([.011,.069*k-.021,.019],[.011,.069*k+.021,.019],.008,brass,6,10);
    });
  }
  b.with(T(x,y+.413,z+.167).multiply(X(.133)),()=>b.panel(0,0,0,n*.356+.12,.033,.383,0x4d4735,11,.011));
}

export function watcher(b,x,y,z,angle) {
  b.panel(x,y,z+.035,.169,.246,.071,0x735a37,11,.016);
  b.tube([[x,y,z+.032],[x,y,z+.271],[x,y+.026,z+.337],[x,y+.132,z+.337]],.039,iron,11);
  b.with(T(x,y+.211,z+.344).multiply(Y(angle)).multiply(X(.28)),()=>{
    b.panel(0,0,0,.221,.204,.462,0x958e71,1,.022);
    b.panel(0,.107,.055,.259,.051,.662,milk,11,.012);
    b.panel(0,0,.238,.192,.177,.027,black,11,.011);
    b.with(T(0,0,.254).multiply(X(PI/2)),()=>{
      b.turn(0,0,0,[[.068,0],[.08,.014],[.081,.092],[.073,.1],[.052,.098],[.052,.069]],0x25241c,13,11);
      b.turn(0,0,0,[[.048,.076],[.041,.099],[0,.103]],0x244433,13,3);
    });
    for(const d of sides)b.panel(d*.082,-.033,.041,.018,.117,.418,deep,11,.009);
  });
  b.tube([[x,y,z+.04],[x-.083,y-.103,z+.152],[x-.119,y-.064,z+.218],[x-.119,y+.186,z+.277]],.013,black);
}

export function basket(b,x,y,z) {
  b.foot(x,y,z,.287,.27,.778);
  b.turn(x,y,z,[[0,0],[.146,0],[.213,.238],[.191,.237],[.127,.019],[0,.019]],0x915d32,21,6);
  for(let i=0;i<9;i++){
    const a=.152+i*.008;
    b.turn(x,y+i*.027,z,[[a,0],[a+.009,.006],[a+.008,.015],[a,.019]],0xc38d4e,18,9);
  }
  if(b.fine)for(let j=0;j<17;j++){
    const a=j*PI*2/17;
    b.rod([x+.144*cos(a),y,z+.144*sin(a)],[x+.221*cos(a),y+.239,z+.221*sin(a)],.007,0x664020,5,9);
  }
  b.tube(samples(19,t=>[x+.211*cos(PI*t),y+.193+.266*sin(PI*t),z]),.013,0x9c6836,9,8);
}

// 雨停前還沒收走的涼茶車。水龍頭落在接水盤正上方。
export function teaCart(b,x,z,angle) {
  b.with(T(x,0,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.96,.516,.873);
    b.panel(0,.429,0,1.26,.569,.618,brown,9,.028);
    for(let j=0;j<9;j++)b.panel((j-4)*.129,.456,.311,.121,.471,.039,j%3 ? oak:teak,9,.007);
    for(const d of sides){
      b.panel(d*.614,.416,.305,.052,.583,.069,brass,10,.013);
      b.rod([-.531,.23,d*.326],[-.531,.761,d*.326],.028,brown,7,9);
      b.with(T(.313,.238,d*.351).multiply(X(PI/2)),()=>{
        b.turn(0,0,0,[[.177,-.027],[.228,-.027],[.238,0],[.227,.027],[.177,.027],[.177,-.027]],black,25);
        b.turn(0,0,0,[[.173,-.021],[.194,-.021],[.194,.021],[.173,.021]],brass,25,10);
        for(let j=0;j<8;j++) b.rod([0,0,0],[.185*cos(j*PI*.25),0,.185*sin(j*PI*.25)],.008,milk,5,11);
        b.rod([0,-.05,0],[0,.055,0],.041,brass,8,10);
      });
      b.panel(-.529,.134,.249*d,.061,.268,.054,brown,9,.011);
      b.rod([-.423,.616,d*.244],[-.94,.748,d*.244],.032,teak,8,9);
    }
    b.rod([-.94,.746,-.245],[-.94,.746,.245],.031,teak,8,9);
    b.panel(0,.747,0,1.377,.066,.773,teak,9,.024);
    b.panel(0,.72,.383,1.38,.024,.035,brass,10,.008);
    b.with(T(.162,.781,-.058),()=>{
      b.foot(0,0,0,.381,.33,.871);
      b.turn(0,0,0,[[0,0],[.243,0],[.246,.043],[.169,.08],[.157,.134],[.236,.154],[.272,.294],[.251,.445],[.199,.534],[.192,.574]],0xac6725,32,10);
      for(const h of [.286,.369]) b.turn(0,h,0,[[.266,0],[.274,.014],[.262,.026]],0xecaf62,28,10);
      b.turn(0,.546,0,[[.199,0],[.223,.018],[.197,.067],[.066,.134],[.032,.156],[0,.16]],brass,25,10);
      b.turn(0,.694,0,[[.031,0],[.057,.041],[.044,.073],[0,.081]],deep,14,9);
      b.tube([[0,.213,.216],[0,.212,.319],[0,.191,.352],[0,.15,.352]],.022,brass,10);
      b.rod([0,.216,.309],[0,.29,.309],.012,teak,7,9);
      b.rod([-.058,.287,.309],[.058,.287,.309],.012,deep);
      b.turn(0,0,.335,[[.081,.002],[.118,.026],[.11,.035],[.079,.015],[0,.015]],milk,16,11);
      for(const d of sides)b.tube(samples(11,u=>[d*(.218+.143*sin(PI*u)),.404+.084*cos(PI*u),0]),.017,brass,10);
    });
    for(const x of [-.47,-.256]) {
      for(let j=0;j<3;j++)dinnerBowl(b,x,.782+j*.041,.109,false);
    }
  });
}


// 兩枚熄掉的菸頭，另一根擱在缸沿。抽出半個內盒的火柴擺在乾的那一側。
function ashtray(b,x,y,z) {
  b.with(T(x,y,z),()=>{
    b.foot(0,0,0,.099,.09,.83);
    b.turn(0,0,0,[[0,0],[.058,0],[.076,.019],[.075,.036],[.061,.036],[.054,.011],[0,.009]],0x477063,18,3);
    for(let j=0;j<3;j++) b.with(Y(j*2*PI/3),()=>b.rod([0,.036,.05],[0,.036,.077],.006,brass,6,10));
    if(!b.fine)return;
    for(const j of sides)b.rod([j*.011,.014,-.009],[j*.024,.018,.014],.005,0x8c4f2c);
    b.rod([0,.041,0],[.079,.04,.004],.0057,cream);
    b.rod([.07,.04,.004],[.093,.039,.006],.0058,0x9d4f23);
    b.rod([-.007,.041,0],[.002,.041,0],.0059,0xe4541a,7,20);
    b.with(T(-.117,0,-.005).multiply(Y(.28)),()=>{
      b.panel(0,.011,0,.044,.022,.062,wine,6,.002);
      b.panel(0,.023,0,.034,.002,.052,0xbf995b);
      b.panel(0,.004,.037,.041,.006,.041,cream);
      for(let i=0;i<6;i++){
        b.rod([i*.005-.013,.009,.025],[i*.005-.013,.009,.051],.0015,snow,4);
        b.rod([i*.005-.013,.009,.051],[i*.005-.013,.009,.055],.002,wine,4);
      }
    });
  });
}

// 黑色電木聽筒、彈簧叉、十個指孔與回捲的線。桌後的線沿桌腳垂下。
export function phone(b,x,y,z,angle=0) {
  b.with(T(x,y,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.183,.147,.82);
    b.panel(0,.017,0,.219,.034,.213,black,0,.014);
    b.panel(0,.053,-.018,.197,.065,.151,deep,0,.024);
    b.with(T(0,.069,.037).multiply(X(.552)),()=>{
      b.panel(0,0,0,.192,.052,.135,black,0,.02);
      b.turn(0,.025,0,[[.062,0],[.061,.01],[.058,.014],[0,.014]],brass,26,10);
      b.turn(0,.039,0,[[.054,0],[.053,.002],[0,.002]],milk,25);
      b.turn(0,.041,0,[[.029,0],[.028,.003],[0,.003]],deep,21);
      if(b.fine)for(let j=0;j<10;j++){
        const a=j*.546-.8;
        b.turn(.043*sin(a),.041,.043*cos(a),[[.008,0],[0,.001]],black,8);
      }
      b.panel(.044,.047,.041,.009,.011,.037,brass,10,.002);
    });
    for(const d of sides){
      b.panel(d*.06,.101,-.069,.025,.052,.067,deep,0,.01);
      for(const j of sides)b.panel(.06*d,.127,-.069+j*.024,.019,.034,.018,black,0,.007);
      b.turn(d*.114,.065,-.071,[[0,0],[.039,0],[.042,.012],[.033,.016],[.03,.05],[.017,.071],[0,.071]],black,15);
    }
    b.tube([[-.117,.111,-.071],[-.096,.127,-.071],[-.064,.139,-.071],[0,.141,-.071],[.069,.138,-.071],[.11,.122,-.071]],.016,deep,0,9);
    if(b.fine)b.tube(samples(76,u=>[-.144-.051*sin(PI*u)+.007*cos(u*98),.094*(1-u)**3+.008+.007*sin(u*98),u*.171-.075]),.003,black,0,4);
    b.tube([[-.145,.009,.096],[-.111,.009,.135],[-.073,.007,.113],[-.068,.009,.078]],.004,black);
  });
}

export function receiver(b,x,y,z,angle=0,on=false) {
  b.with(T(x,y,z).multiply(Y(angle)),()=>{
    b.foot(0,0,0,.353,.168,.762);
    for(const d of sides)b.panel(d*.16,.014,0,.058,.027,.151,brown,9,.007);
    b.panel(0,.151,0,.511,.27,.214,teak,9,.032);
    b.panel(0,.151,.107,.474,.22,.013,deep,0,.006);
    b.panel(-.091,.15,.115,.251,.183,.008,0xab8051,6);
    b.panel(.126,.186,.117,.17,.089,.014,0xc6a668,on?20:18,.006);
    if(on)b.rod([.032,.089,.11],[.032,.089,.131],.009,0xffb256,10,20);
    b.panel(.148,.192,.127,.005,.077,.005,0xc89953);
    for(const d of sides) b.rod([.13+d*.059,.089,.117],[.13+d*.059,.089,.147],.028,0xb6a17b,13,10);
    if(!b.fine)return;
    for(let i=0;i<18;i++)b.panel(-.211+.014*i,.151,.121,.007,.193,.012,brown,9,.002);
    for(let j=0;j<24;j++)b.panel(.052+.0064*j,.209,.126,.001,.011+.009*(j%3===0),.002,snow);
    b.tube([[-.123,.285,0],[-.101,.333,0],[.101,.333,0],[.123,.285,0]],.012,brown,9);
    b.rod([-.176,.271,-.061],[-.336,.624,-.069],.004,milk,5,11);
    b.tube([[.19,.053,-.099],[.247,.02,-.134],[.246,.009,-.221],[.29,.008,-.262]],.006,black);
  });
}

function alarm(b,x,y,z) {
  b.with(T(x,y,z),()=>{
    b.foot(0,0,0,.142,.097,.701);
    b.with(X(PI/2),()=>{
      b.turn(0,0,-.105,[[0,-.047],[.086,-.046],[.096,-.029],[.096,.035],[.089,.045],[0,.046]],brass,22,10);
      b.turn(0,0,-.105,[[.081,.046],[0,.047]],cream,24);
    });
    for(const d of sides){
      b.rod([.062*d,0,.032],[.044*d,.043,0],.008,brass,6,10);
      b.with(T(d*.056,.191,0).multiply(Z(-.58*d)),()=>{
        b.rod([0,-.021,0],[0,.039,0],.006,brown,6,11);
        b.turn(0,0,0,[[.043,0],[.042,.013],[.028,.027],[0,.034]],brass,14,10);
      });
    }
    b.tube(samples(12,u=>[.038*cos(PI*u),.19+.04*sin(PI*u),0]),.004,brass,10);
    for(const a of [1.17,3.4]) b.rod([0,.105,.049],[.06*sin(a),.105+.06*cos(a),.049],.003,deep,5);
    if(b.fine)for(let j=0;j<12;j++)b.panel(.069*sin(j*PI/6),.105+.069*cos(j*PI/6),.048,.005,.007,.002,deep);
  });
}

function ironPress(b,x,y,z) {
  b.with(T(x,y,z).multiply(Y(.337)),()=>{
    b.foot(0,0,0,.167,.09,.641);
    for(const d of sides)b.with(T(-.014,0,.022*d).multiply(Y(.227*d)),()=>{
      b.panel(0,.014,0,.238,.026,.077,0x827766,11,.009);
      b.panel(-.004,.034,0,.211,.032,.072,deep,11,.012);
    });
    b.tube([[-.076,.047,0],[-.066,.126,0],[-.051,.132,0],[.051,.132,0],[.076,.052,0]],.018,brown,9,9);
    b.turn(0,.049,0,[[.039,0],[.037,.021],[0,.021]],brass,18,10);
    b.tube([[-.091,.053,0],[-.143,.014,.024],[-.183,.011,.123],[-.133,.009,.157],[-.082,.008,.161]],.007,black);
  });
}


function screen(b,x,z,angle) {
  b.with(T(x,0,z).multiply(Y(angle)),()=>{
    for(let i=-1;i<=1;i++)b.with(T(i*.528,0,0).multiply(Y(i?-.328:.328)),()=>{
      for(const d of sides) {
        b.panel(d*.251,.847,0,.048,1.692,.064,brown,9,.013);
        b.foot(d*.251,0,0,.139,.139);
        b.panel(0,.836+d*.781,0,.491,.064,.057,teak,9,.009);
      }
      b.panel(0,.619,0,.453,1.079,.024,0xd4b677,29,.006);
      b.panel(0,1.182,0,.49,.049,.056,oak,9,.009);
      for(let j=-2;j<=2;j++)b.panel(j*.08,1.392,0,.014,.39,.018,oak,9,.004);
      if(i<1)for(const y of [.246,1.235])b.rod([.277,y,0],[.277,y+.126,0],.014,brass,8,10);
    });
  });
}

function shrine(b,x,y,z) {
  b.with(T(x,y,z),()=>{
    b.panel(0,.012,.128,.671,.052,.358,oak,9,.016);
    b.panel(0,.255,.034,.561,.497,.066,0x5b281c,9,.02);
    for(const d of sides) {
      b.panel(.264*d,.264,.104,.049,.483,.145,teak,9,.012);
      b.rod([.211*d,-.224,.013],[.211*d,-.003,.233],.019,brass,6,10);
      b.turn(.182*d,.038,.188,[[0,0],[.056,0],[.056,.023],[.029,.063],[.034,.075]],brass,12,10);
      b.turn(.182*d,.105,.188,[[0,0],[.045,.036],[.042,.084],[.026,.109],[0,.121]],0xe5230e,13,20);
    }
    b.panel(0,.51,.133,.664,.069,.321,brown,9,.02);
    b.panel(0,.541,.133,.696,.016,.342,brass,10,.005);
    b.turn(0,.036,.189,[[.044,0],[.079,.037],[.067,.086],[.074,.094],[.061,.094],[0,.081]],brass,17,10);
    for(const j of [-1,0,1])b.rod([j*.012,.103,.192],[j*.033,.316,.189],.0029,brown,5,9);
  });
}

function abacus(b,x,y,z) {
  b.with(T(x,y,z).multiply(Y(.19)),()=>{
    b.foot(0,0,0,.319,.174,.876);
    for(const d of sides){
      b.panel(.204*d,.016,0,.019,.032,.206,oak,9,.005);
      b.panel(0,.016,.094*d,.413,.032,.018,oak,9,.005);
    }
    b.panel(0,.017,-.033,.409,.033,.014,teak,9,.004);
    const beads=[];
    for(let i=0;i<15;i++){
      const px=(i-7)*.025;
      b.rod([px,.016,-.09],[px,.016,.09],.003,brass,5,10);
      const split=(i*7)%5;
      for(let j=0;j<7;j++) {
        const p=j<2?-.076+j*.018+(i%3===0?.008:0):-.017+(j-2)*.017+(j-2>=split?.025:0);
        beads.push(T(px,.016,p).multiply(X(PI/2)));
      }
    }
    b.copies(a=>a.turn(0,0,0,[[.004,-.007],[.011,0],[.004,.007]],0x2e1912,7,9),beads,'算盤珠');
  });
}

function mahjong(b) {
  const chairs=[],tiles=[];
  b.with(T(-.192,0,-1.252).multiply(Y(.094)),()=>{
    table(b,0,0,0,.902,.752,.902,brown);
    b.panel(0,.754,0,.841,.007,.841,jade,6,.003,1,b.room?6:0);
    for(let i=0;i<4;i++) {
      b.with(Y(i*.5*PI),()=>{
        b.panel(0,.767,.356,.54,.022,.084,oak,9,.004);
        b.panel(0,.798,.328,.54,.058,.019,teak,9,.006);
        const n=i===2?11:13;
        for(let j=0;j<n;j++){
          const u=(j-.5*(n-1))*.0329+(i===1&&j===12?.032:0);
          tiles.push(b.m.clone().multiply(T(u,.799,.355)).multiply(X(-.115)));
        }
        for(let j=0;j<5;j++) tiles.push(b.m.clone().multiply(T((j-2)*.0421,.772,.129+.028*(j%2))).multiply(Y(j*.268)).multiply(X(PI/2)));
        const chair=T(i===1?.139:0,0,i===1?.891:.652).multiply(Y(.372*Number(i===1)));
        chairs.push(b.m.clone().multiply(chair));
        b.with(chair,()=>b.foot(0,0,0,.342,.346,.73));
        if(i!==1)cup(b,-.355,.758,.335,i%2===0);
      });
    }
  });
  b.copies(a=>roundSeat(a,teak),chairs,'三張圓凳和剛拉開的一張');
  b.copies(a=>{
    a.panel(0,0,0,.031,.042,.023,cream,0,.003);
    a.panel(0,0,-.011,.031,.041,.006,0x375744,0,.002);
    if(a.fine)for(const d of sides)a.rod([d*.006,d*.009,.011],[d*.006,d*.009,.013],.004,wine,6);
  },tiles,'四副牌和河裡的棄牌');
  sideboard(b,-1.924,-2.29,1.15);
  teapot(b,-1.713,.877,-2.229);receiver(b,-2.135,.877,-2.391,.286);
  plant(b,1.976,0,-1.866,32,true);
}

