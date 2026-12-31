import { Parts, Y, X, T, group } from './fabrication.js';
import { jade, rim, ink, white } from './city.js';
import { windowBay, rail, tank, bowl, table, supper, shelves, tubeLight, drapes, flake, tableLamp, wiring, mirror, scrolls, thermos, umbrella, postBoxes, basket, watcher, plant, phone, receiver, sofa, television, stair, shoes, utility, tornHouse, belongings } from './fittings.js';
import { backLane, casement, soffit, partyWall, service, curb } from './tenements.js';

const { sin, cos, PI } = Math;
const bottle = 0x2e483b, shadow = 0x101512, corn = 0x768975;
const pair = [-1, 1];
const onArc = s => (s > 72 && s < 84) || (s > 126 && s < 138);

export function shell(b, w, h, f, warm, open, n) {
  const sign = warm ? -1 : 1;
  const z = f - 2.1, c = n % 3 === 0 ? bottle : jade;
  // 成直角的兩條街共用外側開間。轉角柱往內縮，雨棚的荷重經斜撐回到柱頭。
  const bevel=onArc(n*6+3) && w<4.5;
  b.panel(0, -.163, z, w, .316, 4.2, 0x75583a, 16, .017, .84, sign);
  b.panel(0, -.29, f - .024, w, .19, .16, ink, 0, .022);
  b.panel(0, -.053, f, w, .095, .12, rim, 0, .018);
  b.panel(0, h / 2, f - 4.15, w, h, .23, c, 28, .028, 1, sign * 2);
  b.lift(0,.263,f-4.035,w-.421,h-.37);
  for (const d of pair) {
    const px=(w/2-.115)*d, cut=bevel?Math.max(.721,f+.036):0;
    b.panel(px,h/2,z-cut/2,.214,h,4.03-cut,c,28,.018,1,sign*(d<0?3:4));
    b.with(T(px-d*.107,.263,z-cut/2).multiply(Y(-d*PI/2)),()=>b.lift(0,0,0,3.71-cut,h-.414));
    b.panel(px,h/2,f-.098-cut,.306,h,.313,n%2?rim:corn,28,.048);
    b.panel(px,.14,f-.09-cut,.35,.29,.35,ink,0,.031);
    b.panel(px-d*.11,.102,z-cut/2,.058,.20,3.8-cut,ink,0,.013);
    if(bevel) {
      b.panel(px,h-.222,f-cut/2,.181,.21,cut+.21,ink,1,.016);
      b.rod([px,h-.848,f-cut],[px,h-.278,f-.045],.045,rim,8,11);
      b.panel(px,h-.824,f-cut,.218,.153,.191,corn,1,.013);
    }
  }
  if (!open) {
    b.panel(0, h + .094, z, w, .21, 4.3, 0xafa38a, 1, .024, .83, sign * 5);
    b.panel(0, h - .08, f - .048, w, .23, .36, ink, 0, .023);
    b.panel(0, h + .08, f + .15, w, .112, .24, rim, 0, .037);
    tubeLight(b,-.4,h-.154,f-(n%3===0?.93:1.8),1.62);
    if (!onArc(n*6+3)) {
      b.with(T(w*.5-.222,0,z).multiply(Y(-PI/2)),()=>{
        wiring(b,0,h-.36,0,3.81,n,n%3!==2);
        if(b.fine) {
          flake(b,-.453,.743,0,.474,.55,n+1);
          flake(b,.51,h-.837,0,.522,.642,n+11);
        }
      });
      const d=n%2 ? 1:-1;
      b.panel(0,.112,f-3.998,w-.42,.204,.089,0x472b1c,9,.019);
      b.panel(0,1.156,f-4.028,w-.426,.046,.029,0x262215,9,.005);
      if(b.fine) flake(b,d*(w/2-.541),1.35,f-4.035,.405,.864,n);
    }
  }
}

export function walkup(b, w, h, f, floors, seed) {
  // 屋頂邊牆、外推陽台、雨遮、共用落水管。
  const depth = 4.05, mid = f - depth / 2 - .47, top = h + floors * 3.12;
  for (let j = 0; j < floors; j++) {
    const y = h + j * 3.12, lit = (seed + 3*j) % 7 === 0 || (seed%4===1 && !j) || seed===0;
    const t = j % 3 ? bottle : 0x586b56, inside = f - .44;
    const side=seed===30 || seed===0 ? 1:seed===17 || seed===62 ? -1:0;
    b.with(T(0,y,0),()=>partyWall(b,w,3.12,mid,depth,seed+j,side));
    b.panel(0, y + 1.57, mid, w, 3.11, depth, t, 1, .046, .68);
    b.panel(0, y + .087, f - .12, w, .20, 1.52, rim, 0, .026);
    const win = Math.min(2.93, w * .62), x = w * (seed % 2 ? -.062 : .062);
    windowBay(b, x, y + 1.67, inside, win, 1.82, lit, j === 0 && seed % 3 === 0);
    if(lit && b.fine) drapes(b,x,y+1.67,inside,win,1.82,seed,false);
    if (seed===30 || seed===0 || seed===17 || seed===62) {
      const side = seed===30 || seed===0 ? 1 : -1;
      b.with(T(side*w/2,y+1.56,mid).multiply(Y(side*PI/2)), () => {
        if ((j===0 && seed!==62) || (seed===17 && j===1)) utility(b,seed!==17,j===0);
        else {
          const wide=(seed+j)%2===1;
          b.with(T(wide ? .13:-.35,.201,.014),()=>
            casement(b,wide?2.45:1.73,wide?1.06:1.53,seed+j+3,seed===62 && j===1,true));
          if (!wide) {
            b.panel(1.036,-.013,.059,.663,1.118,.13,shadow,0,.034);
            for(let l=-3;l<=3;l++) b.with(T(1.036,l*.149,.16).multiply(X(.51)),()=>
              b.panel(0,0,0,.692,.132,.09,corn,0,.014));
          }
        }
        b.panel(0,1.47,.072,depth,.18,.214,rim,1,.027);
      });
    }
    if ((j + seed) % 3 !== 1) {
      b.panel(0, y + .427, f + .46, w - .38, .49, .162, t, 1, .019);
      rail(b, 0, y + .67, f + .47, w - .43, .54, milkColor(seed));
      for (const d of pair) b.panel(d * (w / 2 - .24), y + .647, f, .14, 1.07, .94, corn, 1, .014);
    }
    if (j === 0 && seed<62) for (const d of pair)
      b.with(T(d * (w / 2 - .32), y - .25, f + .16).multiply(X(.84)), () => b.panel(0, 0, 0, .12, .84, .094, ink));
  }
  b.panel(0, top, mid + .38, w + .13, .225, depth + 1.16, rim, 0, .026);
  b.panel(0, top + .34, f + .35, w - .14, .52, .16, bottle, 1, .018);
  if(seed!==3 && seed!==31)curb(b,w,top+.112,mid+.38,depth+1.16,seed,true);
  if (seed % 3 !== 2 && seed !== 3 && seed !== 31) tank(b, w * .18, top + .12, mid, .6 + .07*(seed%3));
  if (seed===30 || seed===0 || seed===17 || seed===62) {
    const side = seed===30 || seed===0 ? 1 : -1;
    const x=side*(w/2+.198), z=mid+side*1.679;
    b.rod([x,h,z],[x,top+.15,z],.079,rim,10);
    b.rod([x,top+.15,z],[x-side*.68,top+.15,z],.078,rim,10);
    for(let j=0;j<floors;j++) b.panel(x-side*.117,h+.45+j*3.12,z,.29,.103,.217,ink,0,.027);
  }
  // 天台有女兒牆和通到後巷的排水坡，外牆保留可辨認的樓板分隔。
  for (let j=0;j<floors;j++) {
    const z=mid-depth/2, y=h+j*3.12;
    b.panel(0,y+.147,z-.052,w+.03,.285,.134,ink,1,.021);
    b.with(T(0,y+1.576,z-.019).multiply(Y(PI)), () => windowBay(b,.32,.115,0,1.82,1.23,false));
  }
  const drip=mid-depth/2-.238, dx=(w/2-.333)*(seed%2?1:-1);
  b.tube([[dx,h-.037,drip],[dx,top-.331,drip],[dx,top-.14,drip+.11],[dx,top-.129,drip+.38]],.073,rim);
  for (let j=0;j<floors;j++) {
    b.panel(dx,h+.49+3.12*j,drip+.086,.24,.092,.319,ink);
    if((j+seed)%3===0) {
      const x=-dx*.823;
      b.panel(x,h+1.66+3.12*j,drip+.18,.861,.864,.117,shadow);
      for(let n=-2;n<=2;n++)
        b.with(T(x,h+1.66+n*.153+3.12*j,drip+.086).multiply(X(-.482)),()=>b.panel(0,0,0,.88,.138,.113,rim));
    }
  }
  // 空屋的落水管走固定柱，拉出上層樓板時才不會掃過立管。
  const shaft=seed>=62;
  const x = (shaft?2.865:w/2-.34) * (seed % 2 ? -1 : 1);
  if(shaft) for(const y of [4.17,7.338,10.476]){
    b.panel(x,y,.843,.091,.054,.389,ink,11,.01);
    b.turn(x,y-.017,f+.16,[[.064,-.008],[.084,.005],[.084,.045],[.062,.06]],corn,10,11);
  }
  b.rod([x, .03, f + .16], [x, h + .175, f + .16], .064, milkColor(seed), 10);
  for (const base of [.24, h - .29]) {
    b.panel(x, base, f + .09, .165, .067, .13, ink, 0, .017);
    b.turn(x, base, f + .16, [[.066, 0], [.082, .015], [.082, .057], [.067, .071]], ink, 10);
  }
}

function milkColor(seed) { return seed % 3 ? rim : white; }

function seat(b, q) {
  const { book, base, big, i, block } = q;
  const w = book ? .91 : big ? 2.57 : 1.69;
  if (book) {
    shelves(b, 0, 0, -.075, w, base, i);
    b.panel(0, base - .026, -.051, w + .048, .05, .47, white, 0, .014);
    for (const d of pair) {
      b.panel(.324 * d, base + .055, -.056, .045, .115, .175, ink, 0, .018);
      b.panel(.324 * d, base + .012, -.01, .125, .023, .22, jade, 0, .006);
    }
    return;
  }
  if (base > 2) {
    // 二樓的窗台從牆面挑出，底層門廊的燈仍亮著。
    b.panel(0, (base-.21)/2, -1.74, 5.48, base-.21, 3.06, bottle, 1, .062);
    windowBay(b, -.49, 1.32, -.19, 2.72, 1.85, true, true);
    b.panel(1.74, 1.26, -.19, 1.23, 2.52, .17, ink, 1, .023);
    for (let i=0;i<18;i++) b.panel(1.74, .13+i*.124, -.083, 1.18,.09,.064, corn);
    b.panel(0, base-.207,-1.35,5.51,.219,4.13,rim,1,.028);
    b.panel(0, base-.131,.59,5.55,.069,.26,jade,0,.014);
    b.panel(0,base-.066,-1.818,5.51,.132,2.864,ink,1,.013);
    b.panel(0,base-.074,-.303,1.744,.091,.366,white,0,.011);
    for (const d of pair) {
      b.panel(2.45*d, base/2, .36, .264, base, .348, rim, 1, .03);
      b.panel(d*2.099,base-.063,.143,1.281,.123,1.103,rim,1,.012);
      rail(b,d*2.11,base-.006,.47,1.217,.81);
    }
    b.with(Y(q.side*.298),()=>{
      b.panel(0,base-.052,-.093,1.723,.101,.362,white,0,.011);
      b.panel(0,base-.108,-.011,1.417,.044,.205,ink,0,.006);
      b.foot(0,base,0,.61,.097,.74);
    });
    return;
  } else if (base < .39) {
    b.panel(0, (base - .074) / 2, -.28, w + .07, base - .074, 1.19, bottle, 1, .026);
    b.panel(0, base - .041, -.21, w + .25, .082, 1.21, rim, 0, .021);
  } else {
    table(b, 0, 0, -.106, w, base, .782, block === 1 ? corn : milkColor(i));
  }
  b.panel(0,base-.007,-.015,w*.91,.019,.382,ink,0,.007);
  b.foot(0,base+.002,0,w*.57,.26,.8);
}

function terrace(b, f, i) {
  // 外掛梯跨過屋頂，落在水塔下的加蓋門口。
  b.panel(0,-.164,f-2.1,5.88,.32,4.19,0x797968,1,.025);
  b.panel(0,-.08,f-.026,5.89,.161,.172,rim,0,.021);
  b.panel(0,.345,f-4.11,5.87,.69,.19,jade,1,.024);
  rail(b, -.63, .686, f-4.106,4.23,.59);
  const side = i===16 || i===20 ? -1 : 1;
  const m = side === 1 ? T(0,0,0) : T(0,0,-3.59).multiply(Y(PI));
  b.with(m, () => {
    stair(b,-2.51,0,-1.69,14,1.1,.2,.263);
    b.panel(1.935,2.676,-1.671,1.54,.248,1.52,rim,1,.024);
    rail(b,1.95,2.8,-.946,1.46,.83);
    for(const x of [1.32,2.48]) b.panel(x,1.32,-1.19,.129,2.64,.16,ink,0,.023);
  });
  const x = side*1.956;
  b.panel(x,2.59,-2.719,1.587,5.18,.89,jade,1,.033);
  b.panel(x,3.86,-2.205,1.069,2.13,.157,ink,1,.02);
  b.panel(x,4.43,-2.091,.821,.66,.091,rim,i%4===2 ? 4 : 3,.014);
  b.panel(x-.319,3.79,-2.089,.085,.192,.136,white,0,.023);
  b.panel(x,5.279,-2.358,2.014,.207,1.898,rim,1,.029);
  tank(b,x,5.382,-2.388,.67);
  b.with(T(x,0,-3.164).multiply(Y(PI)),()=>{
    b.panel(0,2.81,.108,1.528,.178,.275,ink);
    for(const y of [1.786,4.063]) {
      b.panel(0,y,.042,.821,.556,.104,shadow);
      for(let j=-2;j<=2;j++)b.with(T(0,y+j*.106,.121).multiply(X(.377)),()=>b.panel(0,0,0,.867,.084,.091,rim));
    }
    b.tube([[.645,.063,.153],[.645,4.963,.153],[.645,5.091,.078],[.645,5.092,-.14]],.062,rim);
  });
  for (const d of pair) {
    b.panel(d*2.795,.175,f-.9,.18,.36,1.78,ink,1,.022);
    b.with(T(d*2.74,.34,f-.884).multiply(Y(PI/2)), () => rail(b,0,0,0,1.738,.66));
  }
}

// 面對街道與作品的視線前緣始終留空。
export function living(b, q, f, color) {
  const side = -q.side, narrow = q.s && onArc(q.s);
  sofa(b, side * (narrow ? 1.22 : 1.77), .003, f - 2.33, -side * PI / 2, color);
  television(b, -side * (narrow ? 1.35 : 1.86), .003, f - 2.36, side * PI / 2);
  table(b, 0, .01, f - 2.4, .76, .37, 1.11);
  bowl(b, .105, .38, f - 2.59);
  if(!narrow) {
    const x=-side*1.811;
    if(q.i===26||q.i===23) {
      table(b,x,0,f-1.102,.784,.669,.653,0x5a3423);
      receiver(b,x,.669,f-1.102,side*.368);
    }
    if(q.i===27||q.i===24) {
      table(b,x,0,f-1.214,.577,.559,.521,0x492a19);
      phone(b,x,.559,f-1.214,side*.488);
    }
    if(q.i===28||q.i===25)plant(b,x,0,f-1.121,q.i,true);
    if(q.i===29)basket(b,side*1.84,0,f-1.182);
  }
  if(!narrow && (q.i===27 || q.i===25 || q.i===28)) {
    const x=side*1.797;
    table(b,x,0,f-1.013,.773,.71,.587,0x62351f,7);
    tableLamp(b,x,.71,f-1.014);
    thermos(b,-.16,.38,f-2.135,q.i===27?0x9e6338:jade);
  }
  b.panel(0, .008, f - 2.32, 2.31, .014, 2.55, 0x58382b, 6, .005,1,b.room?6:0);
  for (const d of pair) {
    b.panel(d * 1.06, .017, f - 2.32, .04, .006, 2.42, rim);
    b.panel(0, .017, f - 2.32 + d * 1.19, 2.12, .006, .042, rim);
  }
}

export function outline(b, w, f) {
  const z = f - 2.1;
  b.panel(0, -.174, z, w, .338, 4.2, 0x765334, 16, .02,1,b.room?1:0);
  for (const d of pair) {
    b.panel(d * (w / 2 - .15), .006, z, .113, .023, 4.18, white, 5);
    b.panel(0, .005, z + d * 2, w - .32, .021, .12, white, 5);
    for (let j = 0; j < 12; j++)
      b.panel(d * (w / 2 - .235), .006, f - .23 - .34 * j, .088, .023, .036, rim);
  }
  // 門扇轉過的四分之一圓以銅條嵌在地上。
  for (let i = 0; i < 17; i++) {
    const a = i * PI / 32;
    b.with(T(-w / 2 + .21 + cos(a), .013, f - .15 - sin(a)).multiply(Y(a)), () =>
      b.panel(0, 0, 0, .032, .018, .07, white, 5));
  }
}

// 天花板退掉之後，原來嵌入牆內的木擱柵、夾條與半截電線還留在牆頭。
// 中間是木芯，兩面批灰各有不同的缺口，最外層紙皮留一點卷在上面。
function cutaway(b,len,depth,i,side) {
  const n=Math.floor(len/.528), pitch=len/n, seed=i*53+side*11;
  const tone=i%2?0x795032:0x674439;
  b.panel(0,.037,0,len,.121,depth*.681,0x4b3123,9,.008);
  for(const d of pair) {
    const edge=d*depth*.408, split=(side+3)*43+seed;
    b.sheet(b.fine?n*11:n*3,1,(u,v)=>{
      const step=Math.floor(u*n*5+.217);
      const drop=Math.max(0,cos(step*2.417+split))*.037;
      const lip=.117+.025*sin(u*len*37+d*seed)+.018*sin(u*len*4+seed)-drop;
      return [(u-.5)*len,v?lip:-.042,edge+.003*v*sin(u*len*31)];
    },depth*.216,0xaf9c75,1,len,.137,0x84654a,0);
  }
  b.panel(0,-.042,depth*.526,len,.048,.042,tone,9,.006);
  for(let j=0;j<n;j++) {
    const x=pitch*(j+.51)-len*.5, z=depth*.488, a=j*37+seed;
    const broken=sin(4.9*a);
    b.panel(x,.031,z,.135,.149,.023,0x20170f);
    b.panel(x,.127,-.012,.068,.059,.094,0x75533b,9,.006);
    if(broken>.048 || j===1) {
      const stub=.183+.243*Math.abs(broken);
      b.panel(x,.046,stub*.5,.084,.139,stub,tone,9,.009);
      b.panel(x,.051,stub,.082,.119,.009,0xa97c48,9);
      if (b.fine) for(const s of [-1,0,1])
        b.panel(x+s*.017,.038+s*.021,stub+.012+s*.009,.012,.061,.052+s*.017,0xc79c69,9);
    } else if(b.fine) {
      b.panel(x-.053,.065,z+.037,.017,.143,.081,0x614533,9);
      b.rod([x-.049,.108,z+.068],[x-.056,.171,z+.097],.006,0x7d6243,5,11);
    }
  }
  if (!b.fine)return;
  b.tube(Array.from({length:n*2+1},(_,j)=>[len*(j/(n*2)-.5),-.123+.039*sin(j*3+seed),depth*.65+.033*cos(j+seed)]),
    .011,0x231a0f,11,5);
  for (let j=0;j<n;j+=2)
    b.panel(pitch*j-len/2,-.128,depth*.64,.029,.096,.082,0x897e61,11,.006);
  if (!side) {
    const d=i%2===0?1:-1, x=d*len*.37;
    b.tube([[x,-.11,.076],[x,-.086,.133],[x+d*.017,-.267,.163],[x+d*.14,-.32,.141],
      [x+d*.218,-.342,.132],[x+d*.249,-.473,.139]],.012,shadow,11,6);
    for(const s of pair) b.rod([x+d*.249,-.473,.139],[x+d*.249+.021*s,-.527,.137],.005,0xb97a32,5,10);
  }
}

export function planWalls(b, w, f, i) {
  const print=i===42?13:12+(i+1)%4;
  const pale = i%3===0, warm = i===25 || i===27 || i===28 || i===43;
  service(b,w,2.96,f-4.192,i,0,1.76,2.1,1.37,warm);
  b.panel(0, 1.48, f - 4.12, w, 2.96, .143, white, print, .032,1,b.room?2:0);
  b.with(T(0,2.925,f-4.12),()=>cutaway(b,w,.143,i,0));
  for (const d of pair) {
    const x=d*(w/2-.157);
    b.with(T(x-d*.061,.398,f-2.539).multiply(Y(-d*PI/2)),()=>b.lift(0,0,0,2.911,2.27,print));
    b.panel(x, 1.48, f - 2.535, .122, 2.96, 3.05, white,print, .025,1,b.room?(d<0?3:4):0);
    b.with(T(x,2.925,f-2.535).multiply(Y(-d*PI/2)),()=>cutaway(b,3.05,.122,i,d));
    b.with(T(x+d*.061,0,f-2.535).multiply(Y(d*PI/2)),()=>{
      b.panel(0,1.466,.012,3,2.913,.035,pale ? 0x726b54:jade,28);
      b.panel(0,1.123,.033,2.993,.059,.017,ink);
      b.panel(0,2.717,.035,2.986,.107,.041,corn);
      for(const u of [-1.303,.304,1.266])b.panel(u,1.481,.037,.052,2.814,.048,ink);
      if (b.fine) {
        b.panel(-.657,2.343,.046,.963,.453,.064,shadow);
        for(let r=-1;r<=1;r++)b.panel(-.657,2.344+r*.113,.089,.883,.073,.061,rim);
      }
    });
    b.panel(x, .185, f-2.531, .171, .37, 3.04, ink, 1, .016);
    b.panel(x, .373, f-2.53, .185, .044, 3.055, rim, 0, .01);
    b.panel(x,2.678,f-2.53,.146,.087,3.045,pale ? ink:rim);
    b.panel(x,1.48,f-1.01,.146,2.96,.074,pale?milkColor(i):corn,0,.012);
  }
  b.panel(0,.157,f-4.006,w-.317,.313,.092,jade,1,.016);
  b.panel(0,.337,f-3.984,w-.317,.061,.116,rim,0,.013);
  const z=f-4.04;
  b.lift(0,.39,z-.0085,w-.38,2.285,print);
  windowBay(b,0,1.76,z,2.1,1.37,warm,false,i===42||i===40);
  drapes(b,0,1.76,z,2.1,1.37,i,true);
  if(b.fine) scrolls(b,0,1.76,z+.331,2.16,1.433,i%2===0?6:5);
  b.panel(0,2.721,z+.004,w-.318,.083,.091,0x492d1a,9,.015);
  for(const d of pair) {
    const x=d*(w/2-.22);
    b.panel(x,1.49,z+.083,.105,2.93,.146,0x683e27,9,.024);
    b.panel(x,1.49,f-1.01,.147,2.96,.08,0x664530,9,.021);
    b.panel(x,2.66,f-2.509,.152,.09,3.079,0x734320,9,.024);
  }
  if(w>4.27) {
    const d=i%2===0?1:-1, px=d*1.99;
    if(i===27 || i===25) mirror(b,-px,1.719,z,.697,1.047);
    else if(i!==42) b.panel(-px,1.752,z-.004,.804,1.008,.012,white,print,0,.39);
    if (b.fine) {
      flake(b,px+.31*d,2.346,z-.0085,.34,.791,i,print);
      flake(b,-px-.26*d,.568,z-.0085,.631,.369,i+13,print);
      const x=d*(w/2-.221);
      b.with(T(x,0,f-2.53).multiply(Y(-d*PI/2)),()=>{
        b.panel(-.326,1.683,.003,.946,.759,.012,white,print,0,.47);
        for(const a of pair)b.panel(-.326+.317*a,2.062,.023,.014,.035,.041,ink,11);
        flake(b,d*.922,2.114,-.003,.24,.69,i+41,print);
      });
    }
  }
}

function doorLeaf(b,h,w,side,seed) {
  const cx=side*w/2, warm=seed%3!==1, dark=0x26150d, brass=0xbe8846;
  const walnut=[0x5d3421,0x673529,0x412719,0x632524][seed%4];
  b.panel(cx,h*.5,0,w-.024,h,.143,walnut,9,.018);
  const rim=(x,y,dx,dy,d,col)=>{
    for(const m of pair) {
      b.panel(x+dx*m*.5,y,d,.067,dy+.065,.078,col,9,.014);
      b.panel(x,y+dy*m*.5,d,dx-.035,.067,.078,col,9,.012);
    }
  };
  // 上半部磨砂玻璃嵌入木框，壓條與鐵花保留手指寬的間隔。
  const high=h*.668, span=w-.452, fy=h*.425;
  b.panel(cx,high,.074,span+.151,fy+.139,.064,dark,9,.017);
  b.panel(cx,high,.112,span,fy,.028,warm?0xe29f54:0x749483,18,.01);
  b.panel(cx,high,-.078,span,fy,.029,warm?0xe29f54:0x57725a,18,.008);
  rim(cx,high,span+.016,fy+.01,.141,0x80482b);
  for(const d of pair)b.panel(cx+d*span*.303,high,.154,.042,fy,.054,0x54301a,9,.008);
  if(b.fine) {
    scrolls(b,cx,high,.199,span,fy,5,0x241c15);
    for(const s of pair)b.panel(cx+s*(w*.5-.101),h*.5,.087,.039,h-.064,.045,dark,9,.008);
  }
  b.panel(cx,1.34,.113,span+.2,.132,.099,0x57301b,9,.013);
  const slot=side*(w-.38);
  b.panel(slot,1.195,.162,.421,.153,.061,brass,10,.024);
  b.panel(slot,1.18,.198,.345,.088,.025,shadow,0,.011);
  b.with(T(slot,1.214,.211).multiply(X(-.176)),()=>b.panel(0,0,0,.365,.079,.034,0xb48e58,10,.009));
  for(const d of pair){
    const px=cx+(w-.371)*.24*d;
    b.panel(px,.654,.087,(w-.426)*.45,.972,.055,dark,9,.018);
    b.panel(px,.647,.124,(w-.461)*.415,.865,.05,walnut,9,.021);
    if(b.fine)rim(px,.654,(w-.426)*.467,.962,.147,0x704328);
  }
  b.panel(cx,.107,.105,w-.073,.146,.048,0x755332,10,.014);
  if(warm)b.panel(side*(w-.012),h*.5,-.043,.009,h-.154,.019,0xedb264,20);
  const k=side*(w-.124);
  for(const d of pair) {
    b.panel(k,.951,d*.145,.116,.318,.051,brass,10,.023);
    if(b.fine)for(const y of [.823,1.078]) b.rod([k,y,d*.165],[k,y,d*.18],.011,dark,8,11);
    b.with(T(k,1.013,d*.166).multiply(X(d*PI/2)),()=>{
      b.turn(0,0,0,[[.079,0],[.069,.03],[.037,.036],[.028,.086],[.069,.119],[.073,.16],[.054,.207],[0,.218]],brass,16,10);
      b.turn(0,-.052,-.145*d,[[.018,.079],[.017,.083],[0,.084]],ink,9);
    });
    for(const y of [.297,h*.475,h-.29]){
      b.panel(side*.115,y,.086,.188,.104,.038,brass,10,.011);
      b.rod([side*.027,y-.089,d*.112],[side*.027,y+.089,d*.112],.026,brass,9,10);
      if(b.fine){
        for(let j=-1;j<=1;j++) b.turn(side*.027,y+.053*j,d*.112,
          [[.027,-.023],[.031,-.021],[.031,.021],[.027,.023]],j?0x8d6234:brass,10,10);
        if(d>0)for(const q of [.086,.169])b.rod([side*q,y,.106],[side*q,y,.114],.009,dark,9,11);
      }
    }
  }
}

function threshold(b, w, h, f, q) {
  const gap = w * .77, z = f - .047;
  for (const s of pair) {
    b.panel(s * (gap/2+.132), h/2, z, .26, h, .34, 0x482916, 9, .03);
    b.panel(s * (gap/2+.018), h/2, z+.126, .081, h, .113, 0x9b6637, 9, .012);
    b.panel(s*(gap/2+.193),h/2,z+.191,.058,h,.045,0x694627,9,.012);
    b.panel(s*(gap/2+.123),.262,z+.171,.286,.521,.137,0x472b19,9,.028);
    b.rod([s*(gap/2+.312),.185,z+.064],[s*(gap/2+.312),h-.087,z+.064],.023,0x362c18,7,11);
  }
  b.panel(0, h-.167, z, gap, .33, .29, ink, 0, .032);
  b.panel(0, h-.143, z+.149, gap-.2, .16, .049, rim, q.i%2 ? 4 : 3);
  for (let i = -5; i <= 5; i++) b.panel(i*.077*gap, h-.153, z+.19, .045, .232, .059, q.i % 2 ? ink : bottle);
  b.panel(0, .056, z, gap, .093, .308, rim, 0, .02);
  b.panel(0, .082, z+.06, gap, .055, .034, ink);
  if(b.fine){
    b.panel(0,.099,z+.113,gap,.012,.037,0x946635,10,.004);
    for(let j=-9;j<=9;j++) b.rod([j*.237,.099,z+.113],[j*.237,.107,z+.113],.007,ink,6,11);
  }
}

export function homes(ctx, scene, k, slots, queue) {
  const collection = [], fine = ctx.Q > 0;
  for (const q of slots) {
    const { block, s, i, side } = q;
    const root = group(scene, q.room, '住戶 ' + q.o.id), g = group(root), slide = group(g, null, '抽出的屋子');
    const small = onArc(s);
    const w = small ? 3.92 : 5.86, warm = i % 3 === 1 || q.book;
    const h = block === 3 ? 3.91 : q.base > 1.52 ? q.base + q.height + .61 : 4.08;
    const front = Math.abs(q.x) - (block === 3 ? 2 : 2.44);
    const cell = { q, g, slide, far: distant(root, k, q, front, w, h, false) };
    function detail() {
      if (!cell.detail) return;
      cell.detail = null;
      const b = new Parts(fine), fixed = new Parts(fine);
      b.room=i===27?3:i===15?5:i>=31 && i<=33?i-24:0;
      seat(b, q);
      const outside = block===1 && !small && i%2===0;
      if (block !== 2 && !outside) {
        shell(b, w, h, front, warm, block === 1, i);
        const cut=small?Math.max(.721,front+.036):0;
        partyWall(b,w,h,front-2.1-cut/2,4.026-cut,i);
        const wx=block===3?.24:0, wy=block===3?1.41:block===1?1.66:q.base>2?q.base+1.13:1.78;
        service(b,w,h,front-4.265,i,wx,wy,block===3?1.82:w*(block===1?.59:.51),
          block===3?1.54:1.48,block===3?i%3===0:warm,false);
      }
      if (block === 0) {
        const upper = q.base>2;
        windowBay(b, 0, upper ? q.base+1.13 : 1.78, front - 4.02, w * .51, 1.48, warm, i%2===0);
        if(i===0){
          b.with(T(-w/2+.23,0,front-1.451).multiply(Y(PI/2)),()=>{
            postBoxes(b,-.268,1.495,0,2);
            wiring(b,0,3.087,0,2.583,4);
            flake(b,.196,.72,-.008,.402,.55,0);
            watcher(b,-.627,2.521,0,-1.117);
          });
          plant(b,-2.463,0,front-.669,i,true);
        }
        if (i===8) {
          // 半地下室朝車道開一扇低窗。兩端保留原窗台，中段下凹，讓路面上看得見盒腳。
          for(const d of pair) {
            b.panel(d*2.301,.478,front-.035,1.046,.954,.16,ink,1,.035);
            b.panel(d*2.301,.986,front-.085,1.112,.107,.41,rim,1,.024);
          }
          b.panel(0,-.114,front+.216,5.78,.226,.527,slateColor(1),1,.013);
          b.panel(0,.379,front+.462,5.779,.766,.102,jade,1,.018);
          for (const d of pair) b.panel(d*2.811,.449,front+.224,.168,.912,.486,jade,1,.01);
          b.panel(0,.066,front-.036,3.574,.132,.164,ink,1,.016);
          b.panel(0,.154,front-.036,3.586,.051,.237,rim,0,.011);
          bowl(b,-1.974,1.04,front-.111,.165,true);
          b.with(T(2.207,0,front-1.56).multiply(Y(-PI/2)),()=>stair(b,0,0,0,6,.851,.175,.26));
        }
        if (!small) {
          walkup(fixed, w, h, front, i%3 + 1, i);
          if (i%3 !== 0 && !upper) {
            shelves(b, -1.63, 0, -1.011, .93, 1.48, i);
            bowl(b, -1.58, 1.48, -1.03, .159, true);
          }
          if (q.book) {
            table(b, .52, 0, -1.84, 1.7, .78, .82);
            b.with(T(.52, .78, -1.84), () => supper(b, 3, i % 2));
          }
        }
        if (i%4 === 1 || i === 6) bowl(b, q.big ? 1.08 : .72, q.base, -.14, q.big ? .16 : .12, true);
      } else if (outside) {
        terrace(b,front,i);
        // 外掛梯旁的蓄電燈接在雨棚柱上，城市停電時照著第一級。
        b.with(T(-2.667,3.158,front+.033),()=>{
          b.panel(-.062,0,-.097,.432,.404,.214,ink,1,.024);
          b.panel(0,0,.057,.457,.261,.213,0x5b6c58,1,.024);
          b.panel(0,0,.18,.394,.19,.063,white,35,.021);
          for(const d of pair)b.panel(.194*d,0,.189,.025,.247,.097,slateColor(1));
          for(let j=-1;j<=1;j++)b.panel(.103*j,0,.219,.016,.213,.018,0x555437,11);
          b.tube([[-.143,.163,-.047],[-.143,.316,-.033],[-.071,.443,-.028],[-.09,.696,.052]],.016,ink,11);
        });
      } else if (block === 1) {
        windowBay(b, 0, 1.66, front - 4.01, w * .59, 1.48, warm, i % 2 === 1);
        if (!small) {
          b.panel(0, h, front-2, w+.09, .17, 4.5, rim, 1, .036);
          tank(fixed, i%2 ? -1.55 : 1.5, h+.091, front-2.9, .79);
          rail(fixed, 0, h+.09, front-.12, w-.22, .93);
          curb(fixed,w,h+.084,front-2,4.393,i,false);
          table(b, 1.24, 0, -1.44, 1.69, .74, .78,0x764228);
          if(i===15){
            table(b,1.516,0,-.021,.842,.889,.725,0x734223,7);
            tableLamp(b,1.46,.889,-.078,true);
            basket(b,-1.36,0,-.18);
            umbrella(b,-2.601,0,.071,1);
            b.with(T(w/2-.227,0,front-2.144).multiply(Y(-PI/2)),()=>{
              postBoxes(b,1.118,2.311,.013,2);
            });
            thermos(b,1.796,.889,.174,0x51705a);
            flake(b,2.016,1.57,front-4.035,.43,.807,i);
            b.with(T(w/2-.225,0,front-2.1).multiply(Y(-PI/2)),()=>{
              wiring(b,0,3.56,0,3.843,18);
              flake(b,.27,1.82,-.003,.739,.559,23);
              flake(b,-.371,.384,-.003,.577,.311,2);
            });
          }
          cell.meals = [0, 1, 2].map(a => {
            const set = new Parts(fine); supper(set, 3, a);
            const plate = set.put(slide, k.finish, '晚餐');
            plate.position.set(1.24, .74, -1.44); return plate;
          });
          // 樓梯在雨遮內折回。上層踏腳板接到窗旁的窄門。
          b.with(T(-2.11, 0, -.91).multiply(Y(PI/2)), () => stair(b, -1.2, 0, 0, 10, .91, .192, .25));
          b.panel(-2.11, 1.85, -2.58, 1.05, .14, .76, rim, 1, .021);
          b.panel(-2.11, 2.88, front-4, .95, 1.93, .082, ink, 1, .02);
          b.panel(-2.11, 2.88, front-3.94, .81, 1.86, .064, corn, 1, .022);
          b.panel(-2.38, 2.94, front-3.87, .07, .18, .104, white, 0, .019);
          b.rod([-2.53, 0, -2.23], [-2.53, 1.8, -2.23], .075, ink);
        } else b.panel(0, h, front-2, w, .17, 4.23, rim);
      } else if (block === 2) {
        outline(b, w, front);
        living(b, q, front, i%2 ? white : bottle);
        const wall = new Parts(fine); wall.room=b.room; planWalls(wall, w, front, i);
        cell.walls = k.puddle.add(wall.put(slide, k.finish, '退到分戶線的牆'));
        cell.knob = group(slide, T(-w / 2 + .21, 0, front - .15));
        const bar = new Parts(fine);
        bar.panel(.881,.976,.038,.129,.298,.039,0x976030,10,.015);
        bar.rod([.88,1.042,-.073],[.88,1.042,.151],.023,ink,12,11);
        bar.rod([.88,.891,.057],[.88,.891,.062],.014,ink,10);
        for(const d of pair)bar.with(T(.88,1.042,.038).multiply(X(d*PI/2)),()=>{
          bar.turn(0,0,0,[[.053,.017],[.041,.032],[.025,.059],[.026,.078],[.047,.084],[.064,.117],[.045,.151],[0,.158]],0xb97f43,14,10);
        });
        bar.put(cell.knob, k.finish, '看不見的門把');
      } else {
        threshold(b, w, h, front, q);
        if(i===32 || i===35) {
          b.with(T(-w*.5+.35,0,front+.075),()=>{
            b.panel(0,1.51,.101,.182,.387,.079,0x684730,9,.014);
            b.panel(0,1.521,.137,.148,.336,.041,0xb3975d,10,.008);
            b.rod([0,1.466,.143],[0,1.466,.198],.043,0x352418,12,11);
            for(let j=0;j<5;j++)b.panel(0,1.559+.015*j,.164,.085,.007,.009,0x241815);
            b.tube([[0,1.698,.084],[0,2.298,.099],[-.068,2.431,.077],[-.077,3.492,.138]],.014,ink);
          });
          umbrella(b,-2.53,.014,front-.02,4);
        }
        cell.doors = pair.map(d => {
          const pivot = group(slide, T(-d*w*.385, .107, front-.06));
          const leaf = new Parts(fine); doorLeaf(leaf, h-.45, .385*w, d, i);
          k.puddle.add(leaf.put(pivot, k.finish, '玄關門')); return pivot;
        });
        walkup(fixed, w, h, front, 3 + (i % 2), i);
        const mat = q.book ? .22 : -.79;
        b.panel(side*1.45, .026, mat, 1.33, .053, .46, rim, 1, .015);
        b.panel(side*1.45, .05, mat, 1.25, .024, .382, 0x4a3832, 6);
        shoes(b, side*1.45, .062, mat, i);
        windowBay(b, .24, 1.41, front - 4.02, 1.82, 1.54, i % 3 === 0, true);
      }
      belongings(b,q,front,w);
      if (block < 2) {
        const awning = new Parts(fine);
        const span = w - .63;
        b.rod([-w*.48,h-.25,front+.12],[w*.48,h-.25,front+.12],.063,ink,10);
        for (const d of pair) {
          const px = d * (w/2 - .154);
          if (outside) {
            b.panel(px,1.91,front-.125,.109,3.82,.109,rim,0,.019);
            b.panel(px,.102,front-.125,.21,.205,.218,ink,0,.019);
          }
          b.panel(px,h-.25,front-.018,.166,.174,.351,jade,0,.029);
          b.rod([px,h-.59,front-.125],[px,h-.293,front+.134],.041,rim);
        }
        for (let j=0; j<12; j++) {
          const x = span * ((j+.5)/12-.5);
          awning.panel(x, 0, .366, span/12-.008, .066, .75, j%3 ? bottle : rim, 0, .019);
          awning.panel(x, -.042, .722, span/12-.008, .13, .08, j%3 ? jade : white, 0, .018);
        }
        cell.awning = awning.put(slide, k.finish, '會掀起的雨遮');
        cell.awning.position.set(0, h-.25, front+.12);
      }
      // 樓板與立管承接到下層，活動外殼與固定層留出一道縫。
      soffit(fixed,w,front,i,fine,-.965);
      fixed.panel(0, -.63, front - 2.12, w, .67, 4.17, ink, 1, .05);
      if (block !== 2) for (const d of pair) {
        fixed.panel(d * (w/2-.223), -1.55, front-1, .39, 2.7, 1.2, jade, 1, .026);
      }
      k.puddle.add(b.put(slide, k.finish, '戶內'));
      fixed.put(g, k.finish, '樓板與屋頂');
    }
    cell.detail = detail;
    queue.push(detail);
    collection.push(cell);
  }
  const S = ctx.KIT.smooth;
  return (t, cam, sel, dt, e, dinner) => {
    for (const cell of collection) {
      const { q, g, slide } = cell;
      const d = q.p.distanceTo(cam.position), on = q.o.id === sel, near = 1 - S(5.45, 6, d);
      g.visible = d < 30 || on;
      cell.far.visible = !g.visible && d < 124;
      if (!g.visible) { q.draw = 0; continue; }
      cell.detail?.();
      const { doors, walls, knob, meals } = cell;
      q.draw = ctx.RM ? +on : Math.max(0, Math.min(1, (q.draw || 0) + (on ? 1 : -1)*dt/.82));
      const open = S(0, 1, q.draw);
      slide.position.z = open * .82;
      slide.position.y = .18 * sin(PI*open);
      slide.rotation.x = -.12 * sin(PI*open);
      slide.rotation.y = q.side*(PI/2-1.31)*open;
      if (cell.awning) cell.awning.rotation.x = .68 - .62 * Math.max(open,near);
      if (meals) meals.forEach((m, a) => m.visible = (q.i + (e.k < .5 ? e.from : e.to) + dinner) % 3 === a);
      if (walls) {
        const phase = t % 24;
        walls.scale.y = 1 - .996 * S(1, 4, phase) * (1-S(14, 17, phase));
        knob.rotation.y = (1+sin(1.51*t + q.i))*.68 + .23*near;
      }
      if (doors) {
        const a = Math.max(on ? 1 : near, open);
        doors[0].rotation.y = -a*1.61; doors[1].rotation.y = a*1.61;
      }
    }
  };
}

// 三十公尺外保留屋高、開口、窗光和主要外挑樓板，整戶合為一次繪製。
export function distant(parent, k, q, f, w, h, across) {
  const g=group(parent);
  k.defer(()=>buildDistant(g,k,q,f,w,h,across));
  return g;
}

function buildDistant(parent, k, q, f, w, h, across) {
  const b = new Parts(false), { block, i } = q;
  const seed = i*11 + (across ? 32 : 15), detail = k.detail;
  const warm = across ? i%4 === 0 : i%3 === 1 || q.book;
  if (block === 0 && across) h = i%4 === 1 ? 2.12 : 3.67;
  const floors = block === 3 ? (across ? 4 : 3 + i%2)
    : block === 0 && !onArc(q.s) ? (across ? (i===2 || i===8 ? 0 : i%4===1 ? 2 : (i*5)%3+1) : i%3+1) : 0;
  b.panel(0, -.48, f-2.12, w, .946, 4.2, slateColor(block), 1);
  if (detail || block===2) soffit(b,w,f,seed,detail);
  if (block === 2) {
    for (const d of pair) {
      b.panel(d*w*.47, .02, f-2.1, .085, .07, 4.12, white);
      b.panel(0, .023, f-2.1+d*2, w-.36, .05, .12, white);
    }
    b.panel(q.side*(across ? -1.73 : 1.73), .4, f-2.28, .75, .80, 2, rim);
    b.panel(q.side*(across ? 1.71 : -1.71), .63, f-2.35, .42, 1.25, 1.3, ink);
  } else {
    b.panel(0, h/2, f-4.05, w, h, .23, jade, 1);
    for (const d of pair) {
      b.panel(d*(w/2-.12), h/2, f-2.1, .22, h, 4.1, bottle, 1);
      b.panel(d*(w/2-.18), h/2, f-.1, .32, h, .33, i%2 ? rim : corn, 1);
    }
    b.panel(0,h,f-2.0,w,.26,4.31,rim);
    b.panel(0, h*.49, f-3.88, w*.46, h*.39, .16, warm ? rim : ink, warm ? 4 : 3);
    if (block === 3) b.panel(0,h*.49,f-.25,w-.48,h*.95,.23,bottle,1);
    for (let j=0; j<floors; j++) {
      const y=h+j*3.12, lit = ((across ? i+17 : i)+j*3)%7===0;
      b.panel(0,y+1.56,f-2.43,w,3.12,4,[bottle,0x556754,jade,0x7d705a][seed%4],1);
      b.panel(0,y+1.71,f-.34,w*.57,1.7,.18,lit ? rim : ink,lit ? 4 : 3);
      b.panel(0,y+.14,f-.08,w,.26,1.48,rim);
      b.panel(0,y+.61,f+.3,w-.39,.68,.18,jade,1);
      b.panel(0,y+.999,f+.3,w-.31,.098,.218,milkColor(seed+j));
      if (detail) {
        for (const d of pair) b.panel(d*w*.46,y+.59,f-.04,.13,.9,.876,ink,1);
        for (let n=-3;n<=3;n++) b.panel(w*.072*n,y+1.74,f-.153,.053,1.71,.081,seed%2 ? rim : corn);
        b.panel(0,y+2.71,f-.051,w*.72,.107,.71,milkColor(seed));
      }
    }
    if (across && i===2) tornHouse(b,f,false);
    if (floors) b.panel(0,h+3.12*floors,f-1.96,w,.19,5.09,rim);
    if (detail || block<2) backLane(b,{w,h,f,floors,seed,block,detail,shared:!across && (i===3 || i===31)});
  }
  return b.put(parent,k.finish,'街廓遠景');
}

function slateColor(block) { return block === 2 ? 0x83704d : ink; }
