import * as THREE from 'three/webgpu';
import { street } from './path.js';
import { Parts, T, Y, group, instances } from './fabrication.js';

const { PI, cos, sin } = Math;
export const jade = 0x3c5f4e, rim = 0x8fa595, ink = 0x12261e, white = 0xd9cba6;
const paints = [0x314937, 0x4d6454, 0x697767, 0x968e78, 0x797962, 0x5b6452];

// 將同一個有厚度的橫斷面沿整條街掃過，彎道的板縫才會對齊。
function pavement(ctx, parent, k) {
  const b = new Parts(false), edge = new Parts(false);
  // 半地下窗前的溝蓋沿窗井退半步，步道中心和里程不變。
  const edgeX=s=>s>=48 && s<=54 ? 2.029:2.48;
  const run = (x0, x1, y, col) => {
    b.tint(col, 2);
    for (let i = -144; i <= 888; i++) {
      const s = i / 4, { up, at } = street(s), base = b.p.length / 3;
      for (const x of [x0, Math.min(x1,edgeX(s))]) b.add(at(x, y).toArray(), up.toArray(), x, s);
      if (i > -144) b.quad(base - 2, base - 1, base + 1, base);
    }
  };
  run(-2.48, 2.48, 0, jade);
  b.put(parent, k.road, '濕街');
  for (let s = -36; s < 222; s += 1.5) {
    const { basis } = street(s + .75);
    edge.with(basis, () => {
      const left=s>=180?2:2.5,right=Math.min(left,edgeX(s+.75)+.02);
      edge.panel((right-left)*.5,-.38,0,right+left,.58,1.65,ink,1);
      if(s===48 || s===52.5)
        edge.panel(2.158,-.071,s===48?.718:-.718,.639,.198,.122,slateTrim(0),11);
      for (const d of [-1, 1]) {
        const w=d<0?left:right;
        edge.panel(d * (w - .12), -.028, 0, .24, .14, 1.552, 0x343e32, 11);
        edge.panel(d * (w - .30), .006, 0, .112, .026, 1.57, 0x171b16);
        edge.panel(d * (w - .41), .003, 0, .072, .017, 1.55, 0x756f4e, 11);
        if (ctx.Q && s % 6 === 0) for (let j = -6; j <= 6; j++)
          edge.panel(d * (w - .30), .022, j * .064, .115, .016, .023, rim);
      }
    });
  }
  edge.put(parent, k.finish, '連續抹面、排水槽和鑄鐵溝蓋');
}

// 建築的第二組 UV 另記距地高度、立面編號，讓窗格與樓板對齊。
function slab(b, x, z, w, h, d, col, type = 1) {
  const start = b.p.length / 3;
  b.panel(x, h / 2, z, w, h, d, col, type, .12);
  for (let i=start; i<b.p.length/3; i++) {
    const y = b.p[i*3+1], normalY = b.n[i*3+1];
    b.lm[i*2] = y/h;
    const face = Math.floor((i-start)/4);
    // 外環長樓的四面共用同一排門牌。上下面只留屋面漆。
    b.lm[i*2+1] = type === 3 ? [0,52,0,0,104,108][face] : Math.floor(7*x + 5*z) + face;
    if (type === 3 && normalY) b.c[i*4+3] = 2;
    if (!normalY) {
      b.uv[i*2] += (Math.abs(b.n[i*3]) > .5 ? d : w) / 2;
      b.uv[i*2+1] = y;
    }
  }
}

// 兩側街頁的塔屋會朝向鏡頭。採光罩、通風百葉、止水墩和天線都鎖在樓板上。
function roofWorks(b, px, y, pz, w, d, style, side) {
  const light = style<.46 ? rim : 0x92836b, shade = style<.29 ? 0x737960 : ink;
  const span = Math.min(w*.68,3.53), depth = d*.29;
  const x = px-side*(w-span)*.23;
  b.panel(px,y-.251,pz,w+.461,.128,d*.562,shade);
  if (style<.36) {
    b.panel(x,y+.128,pz,span,.252,depth,shade);
    b.panel(x,y+.251,pz,span-.18,.041,depth-.174,style<.135?white:0x171713,style<.135?4:2);
    for(let j=-2;j<=2;j++) b.panel(x,y+.305,pz+depth*.162*j,span-.069,.097,depth*.083,light);
  } else if (style<.72) {
    b.panel(x,y+.113,pz,span,.226,depth,light);
    b.panel(x,y+.221,pz,span-.177,.073,depth-.192,style>.573?white:0x212f27,style>.573?5:2);
    for(let j=-1;j<=1;j++) b.panel(x+span*.231*j,y+.298,pz,.081,.114,depth+.16,light);
    b.panel(x,y+.293,pz,span+.05,.097,.08,light);
  } else {
    for(let j=-2;j<=2;j++) b.panel(px+w*.19*j,y+.054,pz,.116,.109,d*.545,light);
    b.panel(px,y+.01,pz+d*.272,w+.455,.247,.18,light);
  }
  // 兩張街頁夾住的天井。連通塔屋與女兒牆的通風管、弧形接頭與管箍留在剪影上。
  if (d<9.68 && w>1.74) {
    const x0=px+side*w*.38, z0=pz+d*.193;
    b.panel(x0,y+.071,z0,.396,.143,.38,shade);
    const end=x0-side*Math.min(1.427,w*.51);
    b.tube([[x0,y+.083,z0],[x0,y+.449,z0],[x0-side*.116,y+.576,z0],
      [end+side*.116,y+.576,z0],[end,y+.693,z0],[end,y+1.059,z0]],.091,light,0,5);
    b.panel(end,y+1.103,z0,.619,.098,.553,shade);
    b.panel(end,y+.957,z0,.311,.198,.313,light);
    if(style>.482){
      const post=px-side*w*.423;
      for(const j of [-1,1]) b.panel(post,y+.477,pz+j*d*.212,.093,1.093,.092,light);
      b.panel(post,y+.956,pz,.089,.11,d*.453,light);
      b.panel(post,y+.592,pz,.074,.071,d*.452,light);
    }
  }
  if (style<.23 || style>.86) {
    const ax=px+side*(w*.5-.17), az=pz-d*.176;
    b.panel(ax,y+.146,az,.43,.292,.446,ink);
    b.rod([ax,y+.297,az],[ax,y+2.617,az],.052,light,6);
    for(const [h,len] of [[2.54,1.81],[2.17,1.171],[1.77,.931]])
      b.panel(ax,y+h,az,len,.054,.068,light);
  }
}

// 外牆以一層 3 m、一開間 3.25 m 排列。複層挑檐、塔屋和落水管投出不同輪廓。
function block(b, rnd, x, z, w, h, d, col, close) {
  const top = h + .21, style = rnd(), cap = style < .27 ? rim : style < .76 ? 0x797966 : 0x464834;
  slab(b, x, z, w, h, d, col);
  b.panel(x, h - .09, z, w + .62, .32, d + .60, ink);
  b.panel(x, top-.09, z, w + .75, .18, d + .7, cap, 2, .045);
  const plant = w * (.21 + rnd() * .32), height = .95 + style * 2.68;
  const px = x + Math.sign(x) * (w - plant) * rnd() * .39;
  const pz = z - d*.095;
  b.panel(px, top + height/2, pz, plant, height, d * .47, col, 2, .047);
  b.panel(px, top + height, pz, plant + .32, .226, d * .54, cap, 2, .041);
  if (!close) {
    // 屋後的樓也會倒懸在巷口。用挑檐、梯間頂蓋和角柱打斷遠處的整片方格。
    if (h<48 && (b.fine || Math.abs(x)<35)) {
      b.panel(px,top+height+.145,pz,plant*.717,.106,d*.306,ink);
      for(const s of [-1,1]) b.panel(px+s*plant*.152,top+height+.218,pz,.094,.091,d*.338,cap);
      for(const v of [-1,1]) {
        b.panel(x+v*(w/2-.1),top+.34,z,.18,.68,d+.01,col,2);
        b.panel(x,top+.23,z+v*(d/2-.09),w,.46,.18,cap,2);
        b.panel(x+v*(w/2-.36),h/2,z+d/2,.26,h,.27,cap);
      }
      for(let j=3; j<h; j+=style>.36 ? 6 : 3) {
        const span=w*(style>.61 ? .82 : .5);
        b.panel(x,j,z+d/2-.04,span,.23,1.6,cap);
        b.panel(x,j+.43,z+d/2+.64,span,.704,.2,col);
        b.panel(x,j+.81,z+d/2+.65,span+.2,.074,.25,rim);
      }
    }
    return;
  }
  const side = x > 0 ? -1 : 1, x0 = x + side * w / 2;
  roofWorks(b,px,top+height+.113,pz,plant,d,style,side);
  if (b.fine && d<9.68) {
    // 從折口看見的是塔屋頂面。貼屋面走的水喉、架高的水塔和鐵皮通道連到梯間。
    const a=x0-side*1.35, z0=z-d*.203, deck=top+.561;
    for(const v of [-1,1]) b.panel(a+v*.521,top+.244,z0,.167,.627,1.483,ink);
    b.panel(a,deck,z0,1.497,.122,1.55,cap);
    const tint=style>.51?0x8e8168:0x596a60;
    if (style<.605) {
      b.turn(a,deck+.054,z0,[[0,0],[.614,0],[.731,.116],[.731,1.746],[.61,1.91],[.19,1.963],[.19,2.079],[0,2.079]],tint,10);
      b.panel(a,deck+1.825,z0+.811,.152,.139,.482,rim);
      b.panel(a,top+1.319,z0+.943,.15,2.638,.164,rim);
      b.panel((a+x)/2,top+.14,z0+.943,Math.abs(a-x),.142,.142,rim);
    } else {
      for(const d0 of [-1,1]) b.panel(a+d0*.59,deck+.49,z0,.124,1.066,1.423,ink);
      b.panel(a,deck+1.064,z0,1.619,.136,1.888,rim);
      b.panel(a,deck+.595,z0,1.282,1.06,1.276,tint,style>.917?5:2);
      for (const x0 of [-.34,0,.34]) b.panel(a+x0,deck+1.172,z0,.064,.087,1.877,ink);
    }
    const vent=x-side*w*.372, vz=z+d*.163;
    const r=Math.min(w*.151,.911);
    b.panel(vent,top+.112,vz,r*1.8,.224,d*.468,cap);
    b.panel(vent,top+.219,vz,r*1.624,.073,d*.416,style>.761?white:ink,style>.761?4:2);
    for(let j=-2;j<=2;j++) b.panel(vent,top+.273,vz+j*d*.077,r*1.911,.107,d*.029,cap);
    b.panel(x0,top+.15,z-.17*d,.364,.582,d*.367,cap);
    for(const a of [-1,1]) b.panel(x0+side*.113,top+.569,z-.17*d+a*.14*d,.107,1.153,.118,ink);
    b.panel(x0+side*.139,top+1.066,z-.17*d,.121,.105,d*.347,rim);
  }
  b.foot(px, top, pz, plant*.89, d*.51, .84);
  b.panel(x - side*(w/2-.08), top+.29, z, .18, .58, d+.075, col, 2);
  b.panel(x0, top+.236, z, .15, .472, d+.074, col);
  b.panel(x0, top+.49, z, .235, .072, d+.1, rim);
  if (b.fine) {
    const sx=px+side*plant/2, slot=Math.min(1.88,height*.655);
    b.panel(sx,top+slot*.55,pz,.13,slot,d*.241,ink);
    b.panel(sx+side*.082,top+slot*.622,pz,.057,slot*.51,d*.187,0x8b7d5c,style>.817?4:2);
    for(const d0 of [-1,1]) b.panel(sx+side*.126,top+slot*.55,pz+d0*d*.074,.068,slot*.98,.076,rim);
    b.panel(sx+side*.318,top+slot*1.1,pz,.781,.103,d*.294,cap);
    b.panel(sx+side*.196,top+.095,pz,.502,.195,d*.255,cap);
  }
  if (b.fine && style > .27) {
    // 住戶加的格柵頂棚和立柱。欄杆下方預留排水縫。
    const a = x - side*(w/2-.69), depth = Math.min(2.3,d*.4), width = Math.min(w*.4,4);
    const c = a+side*width/2, zc = z+d/2-depth/2-.49;
    b.foot(c, top, zc, width*.86, depth*.79, .67);
    for (const sign of [-1,1]) {
      const px = c + sign*(width/2-.107);
      for (const v of [-1,1]) b.panel(px,top+1.07,zc+v*(depth/2-.11), .105,2.14,.105,ink);
      b.panel(px,top+2.12,zc,.143,.136,depth,jade);
    }
    for (let n=0; n<8; n++) b.panel(c, top+2.23, zc+depth*((n+.5)/8-.5), width+.17,.096,depth/10,rim);
  }
  for (const q of [-1, 1]) {
    b.panel(x0 + side * .10, h / 2, z + q * (d / 2 - .23), .29, h, .38, rim);
    b.panel(x, top+.305, z + q * (d / 2 - .05), w, .61, .20, col);
    b.panel(x, top+.63, z+q*(d/2-.05), w+.13,.07,.245,cap);
    if (b.fine && style<.61) {
      b.panel(px, top+height*.56, pz+q*d*.245, plant*.72,height*.44,.107, ink);
      for(let j=0;j<4;j++) b.panel(px, top+height*(.382+j*.105), pz+q*(d*.245+.07), plant*.71,.066,.125,cap);
    }
    if (b.fine) b.rod([x0 + side * .23, .16, z + q * (d / 2 - .66)], [x0 + side * .23, h + .33, z + q * (d / 2 - .66)], .11, rim, 6);
    // 相鄰兩張街頁之間有伸縮縫，窗台與排水管不跨過去。
    if (b.fine) {
      const out = z+q*d/2;
      b.panel(x-side*(w*.5-.36), h/2, out+q*.123, .186, h, .181, cap);
      for(let floor=1;floor<h/3;floor++) {
        const y=floor*3, part=(floor+Math.floor(style*13)+(q===1?1:0))%5;
        const size=part===3 ? w-.46 : w*(.33+part*.081);
        const cx=x+side*(w-size)*(part%2 ? .32:-.34);
        b.panel(cx,y-.24,out+q*.247,size,.123,.675,part===1 ? jade:cap);
        b.panel(cx,y-.287,out+q*.563,size+.08,.153,.115,rim);
        if (part>1) {
          b.panel(cx,y-2.71,out+q*.261,size,.18,.688,ink);
          b.panel(cx,y-2.34,out+q*.548,size,.65,.121,part===3 ? col : cap,2);
          b.panel(cx,y-1.968,out+q*.558,size+.101,.091,.18,rim);
          for(const d0 of [-1,1]) b.panel(cx+d0*size*.47,y-2.32,out+q*.24,.121,.83,.554,ink);
        }
      }
    }
  }
  const choice = rnd();
  for (let i = 3; i < h; i += choice < .62 ? 3 : 6) {
    const len = d * (choice < .39 ? .89 : .50);
    const mid = z + (d - len) * (choice - .5) * .65;
    b.panel(x0 + side * .48, i, mid, 1.19, .19, len, 0x8b9885);
    b.panel(x0 + side * .94, i + .38, mid, .18, .67, len, col);
    b.panel(x0 + side * .97, i + .81, mid, .25, .11, len, white);
    if (choice >= .42) b.panel(x, i, z, w + .28, .21, d + .78, rim);
    if (b.fine) for (let a = -1; a <= 1; a++) b.panel(x0 + side * .95, i + .55, mid + a * (len / 2 - .1), .19, 1.07, .15, ink);
  }
  const tx = x0-side*1.46, tz = z + .26 * d;
  if (style < .78 && d>4.2 && (d>9.4 || Math.abs(tx-px)>plant*.5+1.62)) {
    const a = top + .28, tint = style > .33 ? rim : 0x798779;
    b.foot(tx, top, tz, 1.77, 1.61, .94);
    b.panel(tx, top+.14, tz, 1.64,.28,1.64,ink,2,.044);
    b.turn(tx, a, tz, [[0, 0], [.74, 0], [.86, .31], [.86, 2.39], [.64, 2.58], [.31, 2.62], [.31, 2.74],[0, 2.74]], tint, 14);
    if(b.fine && d>9.6 && Math.abs(tx)<36) {
      for(const h of [.46,1.397,2.337]) b.turn(tx,a+h,tz,[[.86,0],[.89,.029],[.887,.073],[.856,.092]],0x58523b,18);
      b.turn(tx,a+2.719,tz,[[.32,0],[.359,.036],[.36,.105],[0,.11]],ink,16);
      b.tube([[tx,a+2.2,tz+.566],[tx,a+2.18,tz+.904],[tx,a+2.08,tz+.962],[tx,a+.072,tz+.962],
        [tx,a-.226,tz+.962],[tx+.96*side,a-.227,tz+.962]],.048,rim,0,7);
    }
    for (const h0 of [.42, 2.25]) b.turn(tx, a, tz, [[.86, h0], [.92, h0], [.92, h0 + .11], [.86, h0 + .11]], jade, 12);
    if (b.fine) {
      b.rod([tx, a+1.98, tz-.81], [tx, a+1.98, tz-1.18], .085, rim);
      b.rod([tx, top, tz-1.18], [tx,a+2.06,tz-1.18], .084, rim);
      b.panel(tx,top+.09,tz-1.18,.39,.18,.38,ink,2);
    }
  }
}

// 天井外另有兩排公寓。一排立在地面，一排從上城倒掛下來。屋頂在不同樓層
// 收頭，採光井、露台和外露的水管會在遠處天光上投出缺口。
export function skyline(b, x, z, floors, seed, high) {
  const width = 3.25*(2 + seed%3), depth = seed%2 ? 9.75 : 6.5, h = floors*3;
  const paint = paints[seed%6], cap = slateTrim((seed+1)%6);
  const front = z + depth/2, s = seed%2 ? 1 : -1;
  slab(b,x,z,width,h,depth,paint);
  b.panel(x,h,z,width+.58,.273,depth+.44,ink,2);
  const riser=x-s*width*.244, lip=x+s*(width/2-.21);
  b.panel(riser,h+1.106,z,width*.427,2.23,depth*.57,paint);
  b.panel(riser,h+2.218,z,width*.479,.217,depth*.619,cap);
  b.panel(riser,h+1.311,z+depth*.284,width*.326,.752,.18,ink);
  b.panel(riser+s*width*.156,h+1.102,z+depth*.298,.169,2.22,.21,jade);
  b.panel(lip,h+.536,z,.211,1.09,depth,cap);
  b.panel(lip,h/2,front+.111,.227,h+1.817,.243,cap);
  b.panel(x,h+.392,front-.076,width,.813,.166,paint);
  const px=x+s*width*.247, pz=z+depth*.16;
  if (seed%3!==1) {
    for(const d of [-1,1]) b.panel(px+d*.733,h+.627,pz,.179,1.24,1.508,ink);
    b.turn(px,h+1.21,pz,[[0,0],[.848,0],[1.021,.17],[1.021,2.34],[.876,2.52],[.305,2.6],[.305,2.83],[0,2.83]],rim,16);
    b.panel(px+s*1.092,h+1.933,pz,.135,3.86,.135,ink);
    b.panel(px+s*.559,h+3.813,pz,1.194,.14,.151,cap);
    if(high) for(const y of [1.737,3.368])
      b.turn(px,h+y,pz,[[1.018,0],[1.066,.032],[1.062,.129],[1.018,.149]],ink,16);
  } else {
    b.panel(px,h+1.305,pz,2.266,2.583,depth*.639,jade);
    b.panel(px,h+2.584,pz,2.687,.178,depth*.754,cap);
    for(const d of [-1,1]) b.panel(px+d*.67,h+1.537,pz+depth*.328,.96,1.644,.124,d>0?ink:rim,seed%2 && d<0?4:2);
  }
  if(high || seed%3===0) {
    const mast=riser-s*width*.156;
    b.panel(mast,h+3.99,z,.11,3.468,.11,ink);
    for(const [a,l] of [[5.57,2.406],[5.12,1.49],[4.736,.96]]) b.panel(mast,h+a,z,l,.068,.076,ink);
    b.panel(lip-s*.491,h/2,front+.14,.113,h+.64,.117,ink);
    b.panel(x-s*(width*.5-.18),h/2,front-.24,.696,h,.93,jade);
  }
  for(let j=high?1:2;j<floors;j+=high?1:2) {
    const y=j*3, open=(3*j+seed)%7, span=width*(open===2?.92:.681), inset=(width-span)*.31*s;
    const over=open<3?.87:1.324;
    b.panel(x+inset,y,front+over*.432,span,.244,over,cap);
    if(high && open!==1) {
      b.panel(x+inset,y+.572,front+over*.896,span-.16,.858,.144,open>4?ink:paint);
      b.panel(x+inset,y+1.051,front+over*.899,span+.04,.093,.224,rim);
      if(open===2 || open===5) {
        b.panel(x+inset+s*span*.345,y+1.46,front+over*.433,.196,2.84,over,jade);
        b.panel(x+inset+s*span*.207,y+2.625,front+.972,span*.48,.164,1.856,cap);
      }
    }
    if(j%3===0 || high) {
      const out=x-s*(width/2+.513);
      b.panel(out,y-.11,z,.998,.188,depth*.753,cap);
      b.panel(out-s*.403,y+.371,z,.176,.913,depth*.712,paint);
      if(high && j%3!==0)b.panel(out-s*.411,y+.879,z,.221,.127,depth*.744,cap);
    }
  }
}

function lightWells(ctx,scene,k) {
  const high=ctx.Q>0;
  // 外圍街廓的座標在地面上，樓層的 UV 和排水方向跟著整排旋轉。
  const row = (name,base,yaw,inverted,plots) => k.defer(()=>{
    const b=new Parts(false);
    for (const [x,z,n,i] of plots) skyline(b,x,z,n,i,high);
    const block=b.put(scene,k.tower,name);
    block.position.set(...base);
    block.rotation.set(inverted?Math.PI:0,yaw,0,'YXZ');
  });
  row('天井下城', [0,-52,-146], 0, false,
    [[-30,5,35,3],[-17,-7,30,2],[-4,10,28,4],[7,0,22,7],[17,14,31,6],[31,6,29,5]]);
  row('天井上城', [0,134,-146], 0, true,
    [[-23,-17,32,1],[-12,2,24,5],[1,-11,27,6],[13,7,31,7],[26,-13,29,3]]);
  row('公寓後街', [-94,-38,12], PI/2, false,
    [[-78,3,26,4],[-66,1,15,6],[-54,1,19,2],[-42,4,17,7],[-29,0,21,5],[-15,2,23,6],
      [-2,5,12,4],[10,3,22,5],[25,1,17,1],[36,6,24,7],[51,5,18,6],[61,0,25,4]]);
  row('倒掛的後街', [-94,96,12], PI/2, true,
    [[-53,-3,18,3],[-38,0,24,5],[-26,-6,18,6],[-9,-4,21,5],[5,1,25,2],[21,-4,18,7],[38,-1,17,3]]);
}

// 萬窗長樓。每四個開間共用一道立管，兩戶共用一塊外推板，住戶再各自加窗或搭棚。
// 只在朝向街道的長立面裝挑板，外環其餘三面保留原有的門牌和背光窗。
// 一張街頁很長。用實際邊界判斷兩側的樓群，否則包住整排樓的球會劃進隔壁幾條街。
// 陽台沿外環散布 169 公尺，同一式樣只送進視野內的實例。倒影另有自己的近戶清單。
function vista(scene) {
  const pages=[], rows=[], hidden=[];
  const frustum=new THREE.Frustum(), pv=new THREE.Matrix4(), bounds=new THREE.Box3();
  const before=scene.onBeforeRender, after=scene.onAfterRender;
  function reveal() {
    for(const mesh of hidden)mesh.visible=true;
    hidden.length=0;
  }
  scene.onBeforeRender=(renderer,sc,cam,rt)=>{
    reveal(); // compileAsync 會呼叫 onBeforeRender，卻沒有成對的 onAfterRender。
    before(renderer,sc,cam,rt);
    frustum.setFromProjectionMatrix(pv.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse),cam.coordinateSystem);
    for(const mesh of pages) {
      if (!mesh.visible) continue;
      bounds.copy(mesh.geometry.boundingBox).applyMatrix4(mesh.matrixWorld);
      if (!frustum.intersectsBox(bounds)) { mesh.visible=false; hidden.push(mesh); }
    }
    for(const {mesh,matrices,volumes,last} of rows) {
      let count=0,dirty=false;
      for(let i=0;i<matrices.length;i++) {
        if (!frustum.intersectsSphere(volumes[i])) continue;
        if (last[count]!==i) {
          mesh.setMatrixAt(count,matrices[i]);last[count]=i;dirty=true;
        }
        count++;
      }
      mesh.geometry.instanceCount=count;
      if(!count && mesh.visible) { mesh.visible=false; hidden.push(mesh); }
      if(dirty)mesh.instanceMatrix.needsUpdate=true;
    }
  };
  scene.onAfterRender=(...args)=>{
    reveal();
    after(...args);
  };
  return (mesh,matrices)=>{
    if(!matrices) { mesh.geometry.computeBoundingBox(); pages.push(mesh); return; }
    mesh.frustumCulled=false;
    const volumes=matrices.map(m=>mesh.geometry.boundingSphere.clone().applyMatrix4(m));
    rows.push({mesh,matrices,volumes,last:matrices.map((_,i)=>i)});
  };
}

function galleries(ctx, scene, k, clip) {
  const rnd = ctx.KIT.rnd(517), high=ctx.Q>0;
  const groups=Array.from({length:6},()=>[]);
  for(let storey=0;storey<92;storey++) for(let pair=0;pair<26;pair++) {
    const style = (pair*7+Math.floor(storey/9)*3)%11;
    const choice = rnd();
    if (storey<8 || storey>71 || choice < (style===2 ? .79 : high ? .198 : .415)) continue;
    const idx = (style+Math.floor(rnd()*3))%6;
    const z = -120.5+(pair+.5)*6.5;
    groups[idx].push(T(107.49,-61+storey*3,z).multiply(Y(-PI/2)));
  }
  groups.forEach((ms,i)=>k.defer(()=>{
    const b=new Parts(false), d=[.63,1.26,1.76,1.33,1.97,.89][i], color=paints[i];
    {
      b.panel(0,0,d/2,6.47,.183,d+.061,slateTrim(i));
      b.panel(0,.474,d-.062,6.39,i===1 ? .436:.73,.138,color);
      b.panel(0,.864,d-.056,6.46,.121,.22,rim);
      if(high) {
        for (const side of [-1,1]) {
          b.panel(3.117*side,.51,d*.5,.127,.92,d,ink);
          if(i===1 || i===5) b.panel(side*1.593,2.673,d*.49,2.97,.102,d+.266,slateTrim(i));
        }
        if (i===2 || i===3) {
          b.panel(-1.522,1.73,d-.281,3.01,1.756,.119,0x181f1a);
          for(let j=0;j<4;j++) b.panel(-2.82+j*.882,1.74,d-.17,.093,1.89,.174,rim);
          b.panel(-1.47,2.677,d*.5,3.36,.15,d+.09,rim);
        } else if(i===4) {
          b.panel(.064,2.47,.742,5.86,.087,.127,ink);
          for(const [x,h] of [[-1.77,1.31],[-.73,.935],[1.32,1.14]])
            b.panel(x,2.46-h/2,.762,.814,h,.068,x>0?rim:0x976636);
        } else if(i===0) {
          b.panel(2.17,1.24,.226,1.083,.856,.47,rim);
          b.panel(2.07,1.24,.49,.743,.655,.096,ink);
        }
      }
    }
    clip(instances(scene,b.geometry(),k.tower,ms,'外環雙戶陽台'),ms);
  }));
}
const slateTrim = i=>[rim,0x9d9f89,white,0x615943,0x988b6d,0x80735e][i];

// 線桿在第三張街頁的屋頂，另一端用絕緣子接在共用外梯的角柱。樓身抽高時一起拉緊。
function dropWire(scene,moving,k) {
  const b=new Parts(k.detail), pole=T(-27.718,24.211,-1.407);
  b.with(pole,()=>{
    b.panel(0,.143,0,.569,.286,.578,ink,11,.043);
    b.turn(0,0,0,[[.183,.273],[.178,.53],[.094,6.51],[.078,6.664],[0,6.664]],0x4c3322,12,9);
    for(const y of [4.88,6.13]) {
      b.panel(0,y,0,.168,.129,2.27,0x533a24,9,.027);
      for(const d of [-1,1]){
        b.rod([0,y-.728,0],[0,y,d*.84],.026,ink,6,11);
        for(const s of [.429,.936])b.turn(0,y,s*d,[[.029,0],[.036,.139],[.089,.16],[.081,.208],[.049,.222],[.076,.257],[.052,.307],[0,.317]],rim,10,1);
      }
      b.turn(0,y-.291,0,[[.123,0],[.142,.021],[.142,.141],[.112,.154]],0x73634d,10,11);
    }
    b.panel(0,3.683,.17,.522,.775,.444,0x434738,11,.037);
    b.panel(0,3.683,.408,.446,.681,.068,rim,1,.021);
    b.tube([[0,4.67,.43],[0,4.31,.53],[0,4.163,.308],[0,4.03,.281]],.042,ink);
    for(const d of [-1,1])b.rod([d*.617,.013,-d*.509],[0,2.298,0],.049,ink,7,11);
  });
  b.put(moving,k.finish,'頂樓木電桿、配線箱與礙子');
  const end=new Parts(k.detail), at=new THREE.Vector3(-6.59,23.32,-19.323);
  end.panel(.218,0,0,.558,1.692,.173,ink,11,.017);
  for(const h of [-1.261,0]) {
    end.panel(.089,h,0,.286,.109,2.27,0x54472b,9,.015);
    for(const v of [-.936,-.429,.429,.936]){
      end.turn(0,h,v,[[.039,0],[.039,.142],[.086,.173],[.052,.232],[.074,.267],[0,.294]],rim,10,1);
    }
  }
  end.put(scene,k.finish,'外梯的引入線').position.copy(at);
  const wires=new Parts(k.detail);
  for(let j=0;j<(k.detail?8:4);j++){
    const h=j>=4?-1.25:0, width=[-.936,-.429,.429,.936][j%4];
    wires.tube(Array.from({length:23},(_,a)=>{
      const u=a/22;
      return [25*u,h-4*u*(1-u)*(1.795+.365*(j%3)+.214*sin(j)),width+.124*sin(PI*u)];
    }),j%3===0?.027:.016,0x0b100c,0,5);
  }
  const cable=wires.put(scene,k.finish,'被街頁拉動的八條電話線');
  cable.matrixAutoUpdate=false;
  const from=new THREE.Vector3();
  return ()=>{
    moving.updateWorldMatrix(true,false);
    from.set(-27.718,30.601,-1.407).applyMatrix4(moving.matrixWorld);
    cable.matrix.set((at.x-from.x)/25,0,0,from.x,(at.y+.257-from.y)/25,1,0,from.y,
      (at.z-from.z)/25,0,1,from.z,0,0,0,1);
    cable.matrixWorldNeedsUpdate=true;
  };
}

export function city(ctx, scene, k, lane) {
  pavement(ctx, lane, k);
  const clip= vista(scene);
  const rnd = ctx.KIT.rnd(509), pages = [], length = 15, bend = 8;
  for (let j = -10; j < 18; j++) {
    const page = group(lane, null, '街頁 ' + j);
    const moving = group(page), lots=[];
    const curve = j >= 0 && j < bend, near = j > -8 && j < 16;
    for (const sign of [-1, 1]) {
      let edge = 7.8 + rnd() * 1.7;
      for (let n = 0; n < 6; n++) {
        const w = 3.25 * (n === 0 ? 2 + Math.floor(rnd() * 2) : 3 + Math.floor(rnd() * 3));
        const h = 3 * Math.floor(4 + 5 * rnd() + Math.min(n, 2));
        const d = curve ? Math.min(9.75, 14.7 - h * .39) : 9.75 + (rnd() < .55 ? 3.25 : 0);
        const x = sign * (edge + w / 2), z = curve ? 0 : (rnd() - .5) * (length - d - .5);
        edge += w + 1.2 + rnd() * 3.4;
        const detail = ctx.KIT.rnd((j+11)*101+n*3+sign);
        lots.push([detail, x, z, w, h, d, paints[Math.floor(rnd() * paints.length)], near && n < (ctx.Q ? 3 : 1)]);
      }
    }
    // 每張街頁按路的兩側分開。轉彎後只送繪看得到的半邊，遠處的外牆仍留著屋頂輪廓。
    k.defer(()=>{
      for (const side of [-1,1]) {
        const b=new Parts(ctx.Q>0);
        b.panel(side*53.7,-1.1,0,92,2.2,length+.4,ink);
        for (const lot of lots) if (Math.sign(lot[1])===side) block(b,...lot);
        clip(b.put(moving,k.tower,'集合住宅'));
      }
    });
    pages.push({ page, moving, j });
  }

  // 隔街的高層住宅薄霧中仍看得出階梯狀屋頂。
  const far = new Parts(false);
  for (const side of [-1, 1]) for (let i = 0; i < 24; i++) {
    if (side > 0 && i >= 9 && i <= 19) continue;
    const h = 81 + 3 * Math.floor(rnd() * 64);
    block(far, rnd, side * (109 + rnd() * 19), 216 - 18 * i, 19.5, h, 16.25, paints[i % 6], false);
  }
  // 遠方一整棟，兩長面各 52 開間、短面各 4 開間，92 層共 10,304 扇窗。
  slab(far, 114, -36, 13, 276, 169, rim, 3);
  for (let j=0; j<=13; j++)
    far.panel(107, 138, -120.5+13*j, 1.04,276,.67,0x817866);
  for (let i=1; i<=23; i++) far.panel(114, i*12-.18, -36, 15.44,.454,170,0x5e7464);
  for (let i = -7; i <= 7; i++) {
    block(far, rnd, i * 19, 143 + rnd() * 22, 16.25, 96 + 3 * Math.floor(rnd() * 53), 19.5, paints[(i + 8) % 6], false);
  }
  far.put(scene, k.tower, '街區外環').position.y = -61;
  galleries(ctx,scene,k,clip);
  lightWells(ctx,scene,k);
  const stretch=dropWire(lane,pages.find(p=>p.j===-3).moving,k);

  return (t, state, shift, night) => {
    let y = -10, z = -72;
    const closed = ctx.KIT.smooth(2.78, PI, state), angle = state + sin(t * .17) * .05 * (1 - closed);
    for (const { page, moving, j } of pages) {
      const a = angle * Math.min(1, (j + .5) / bend);
      if (j < 0) page.position.set(0, y, z - (j + .5) * length);
      else {
        const dy = (length - 2.05 * closed) * sin(a), dz = -length * cos(a);
        page.position.set(0, y + dy / 2, z + dz / 2); y += dy; z += dz;
      }
      page.rotation.x = j < 0 ? 0 : a;
      moving.scale.y = .87 + .08*closed + .09 * sin(j * 3.5 + .27 * t) +
        .16 * shift * sin(j * 2.4 + 2 * t) + .1 * night * sin(j * 1.52);
      moving.position.x = .69 * sin(j * 1.6) * shift;
    }
    stretch();
  };
}
