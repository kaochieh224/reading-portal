// 後巷也會成為正街。窗、加蓋、女兒牆都在住戶自己的座標內，翻過去仍對著樓板。
import { T, X, Y, Z } from './fabrication.js';

const sides = [-1, 1], deep = 0x171b18, ink = 0x12261e, jade = 0x3c5f4e;
const snow = 0xd9cba6, milk = 0x8fa595, slate = 0x607665;
const repairs = [0x4e6656, 0xaea07b, 0x867559, 0x485545, 0xa49774, 0x657562];
const sash = [0xaea181, 0xd0bd96, 0x7d8b78, 0x867a5d, 0xc8c9a5, 0x665944];
const { PI } = Math;

// 窗心為原點，+Z 朝外。每組格柵都和窗框之間空一段，晾衣時才能伸出手。
export function casement(b, w, h, seed, lamp, detail, transit = false) {
  const trim = sash[seed%6], awning = seed%4 !== 2, bars = seed%3 !== 1;
  const hh = h/2, hw = w/2;
  const pane = lamp ? (transit ? 9 : 4) : (transit ? 8 : 3);
  b.panel(0,0,.033,w+.26,h+.22,.12,deep);
  b.panel(0,0,.105,w,h,.044,lamp ? 0xf1dca9 : (seed%4===1 ? 0x627063 : 0x2c3f38),pane,0,lamp ? .54 : .68);
  for (const d of sides) {
    b.panel(d*(hw+.015),0,.158,.103,h+.12,.126,trim);
    b.panel(0,d*hh,.161,w+.12,.092,.133,trim);
  }
  const split = (seed%5-2)*w*.058;
  b.panel(split,0,.17,.073,h,.102,ink);
  if (detail) {
    b.panel(0,hh*.54,.175,w,.058,.106,trim);
    if (seed%3===2) {
      const span = (hw+split)*.83;
      b.panel(-hw+span/2,0,.146,span,h-.12,.035,lamp ? milk : slate,0,0,.59);
      for (let j=0;j<5;j++) b.panel(-hw+span*(j+.5)/5,0,.171,.043,h-.13,.042,ink);
    }
    if (seed%7===0) for(let i=0;i<4;i++)
      b.panel((hw+split)/2,hh*(.76-.15*i),.218,hw-split,.097,.087,slate);
  }
  b.panel(0,-hh-.095,.211,w+.34,.125,.48,trim);
  if (awning) {
    const span = seed%5 ? .72 : 1.01, c = seed%3 ? jade : slate;
    b.with(T(0,hh+.27,span/2-.012).multiply(X(.17)), () => {
      b.panel(0,0,0,w+.42,.093,span,c);
      b.panel(0,-.026,span/2,w+.48,.143,.086,trim);
      if (detail) for(let i=-2;i<=2;i++) b.panel(w*i*.21,.063,0,.048,.046,span,trim);
    });
    if (detail) for(const d of sides) b.with(T(hw*d,hh-.01,span*.34).multiply(X(-.73)),()=>
      b.panel(0,0,0,.071,.078,span*.98,ink));
  }
  if (detail && bars) {
    const n = Math.max(4,Math.round(w/.236)), depth = seed%2 ? .39 : .284;
    for(const y of [-hh*.87,hh*.87]) {
      b.panel(0,y,depth,w+.125,.057,.064,trim);
      for (const d of sides) b.panel(d*hw,y,depth/2,.057,.063,depth,ink);
    }
    for (let j=0;j<=n;j++) {
      const x = w*(j/n-.5);
      b.panel(x,0,depth,.042,h*.97,.054,trim);
      if (seed%3===0 && j%2) for(const d of sides)
        b.with(T(x,0,depth+.02).multiply(Z(d*.665)),()=>b.panel(0,0,0,.046,.54,.04,milk));
    }
  }
}

// 立管旁保留檢修空間。舊窗機有側百葉、風口和兩支腳座。
export function compressor(b, x, y, z, detail) {
  b.panel(x,y,z+.296,.89,.62,.601,0x8b8f79,0,.033);
  b.panel(x-.092,y,z+.606,.59,.484,.046,deep);
  if (!detail) return;
  b.with(T(x-.092,y,z+.634).multiply(X(PI/2)),()=>{
    b.turn(0,0,0,[[.25,0],[.25,.041],[.202,.041],[.202,0]],milk,12);
    b.turn(0,0,0,[[.078,0],[.078,.045],[0,.045]],slate,9);
    if (b.fine) for (let i=0;i<6;i++)
      b.with(Y(i*PI/3),()=>b.panel(.146,.024,0,.161,.019,.038,slate));
  });
  for(let i=-2;i<=2;i++) b.panel(x+.309,y+i*.085,z+.614,.157,.041,.041,ink);
  for(const d of sides) b.panel(x+d*.31,y-.358,z+.285,.109,.11,.676,ink);
}

function cistern(b, x, y, z, size, color, detail) {
  b.with(T(x,y,z).scale({x:size,y:size,z:size}),()=>{
    b.panel(0,.13,0,1.48,.26,1.56,ink);
    b.turn(0,.26,0,[[.61,0],[.73,.19],[.73,1.74],[.61,1.86],[.28,1.96],[.28,2.07],[0,2.07]],color,detail?22:12);
    for(const h of [.64,1.73]) b.turn(0,h,0,[[.729,0],[.77,.021],[.77,.117],[.729,.124]],jade,detail?22:12);
    if (detail) {
      b.rod([-.61,1.83,0],[-.98,1.83,0],.064,milk);
      b.rod([-.96,0,0],[-.96,1.84,0],.061,slate);
      b.panel(-.93,.104,0,.297,.208,.35,ink);
    }
  });
}

function canopy(b, w, h, z, seed, detail) {
  const trim = sash[seed%6], accent = repairs[(seed+1)%6], sign = seed%2 ? -1 : 1;
  const x = (w*.5-.174), depth = 4.71;
  // 屋頂壓頂和排水槽，間隔留溢流口。
  for (const d of sides) {
    const px = x*d, pz = z+d*(depth*.5-.09);
    b.panel(px,h+.295,z,.14,.59,depth,accent,1);
    b.panel(px,h+.608,z,.212,.081,depth+.042,trim);
    b.panel(0,h+.26,pz,w-.36,.52,.162,accent,1);
    b.panel(0,h+.56,pz,w-.24,.089,.218,trim);
    if(detail) b.panel(d*(x-.47),h+.092,z-depth*.5-.034,.193,.126,.221,deep);
  }
  const cx = w*.199*sign, cw = w*(seed%3===0 ? .51 : .399), hh = 1.27+seed%5*.278;
  if(seed%5!==1) {
    b.panel(cx,h+hh*.5,z+.32,cw,hh,2.46,repairs[seed%6],1);
    b.panel(cx,h+hh,z+.32,cw+.23,.158,2.67,deep);
    b.panel(cx,h+hh+.095,z+.32,cw+.37,.103,2.85,trim,1);
    b.panel(cx,h+hh*.55,z-.94,cw*.7,hh*.456,.147,deep);
    for (let j=0;j<4;j++) b.panel(cx,h+hh*(.386+.109*j),z-1.046,cw*.726,.066,.136,trim);
    if (detail) {
      b.panel(cx+sign*(cw/2+.047),h+.888,z+.31,.141,1.78,.92,ink);
      b.panel(cx+sign*(cw/2+.121),h+1.28,z+.31,.044,.47,.68,milk);
      for (let j=-2;j<=2;j++) b.panel(cx+j*cw/5.1,h+hh+.166,z+.32,.064,.05,2.84,accent);
    }
  } else {
    for (const d of sides) for (const c of sides)
      b.panel(cx+d*cw*.43,h+1.07,z+c*1.14,.117,2.14,.118,ink);
    b.with(T(cx,h+2.14,z).multiply(X(.109)),()=>{
      b.panel(0,0,0,cw+.32,.122,2.85,accent);
      for (let j=-3;j<=3;j++) b.panel(cw*j/6,.092,0,.087,.082,2.88,trim);
    });
  }
  if(seed%4!==0) cistern(b,-sign*w*.213,h,z-.56,.75+seed%4*.096,trim,detail);
  if(detail && seed%3!==2) {
    const x = -sign*w*.356;
    b.rod([x,h,z+1.52],[x,h+2.85,z+1.52],.052,slate);
    for(const [a,len] of [[2.71,1.46],[2.38,.97]]) b.panel(x,h+a,z+1.52,len,.044,.055,milk);
  }
}

// 戶內窗的位置要和後巷相同。窗楣上方有自己的雨披，立管跨過窗台再穿過樓板。
// 鄰屋相距有時只有十多公分，側牆只容得下嵌在牆裡的百葉、銅皮滴水與補過的灰縫。
export function partyWall(b,w,h,mid,depth,seed,skip=0) {
  const brass=sash[seed%6], skin=repairs[seed%6];
  for(const d of sides) {
    if (d===skip) continue;
    b.with(T(d*w/2,0,mid).multiply(Y(d*PI/2)),()=>{
      b.panel(0,.128,.004,depth,.218,.042,skin,1);
      b.panel(0,h-.111,.01,depth,.159,.052,brass);
      const x=(seed%2?1:-1)*depth*.133;
      b.panel(x,1.69,.008,depth*.386,1.19,.037,ink);
      b.panel(x,1.69,.028,depth*.36,1.081,.011,seed%4 ? 0x25372b:0x766d51,3);
      b.panel(x,1.105,.026,depth*.434,.083,.053,brass);
      if(!b.fine)return;
      b.panel(x,1.698,.035,.053,1.163,.018,skin);
      for(let j=-2;j<=2;j++) b.with(T(x,1.761+j*.193,.036).multiply(X(.142)),()=>{
        b.panel(0,0,0,depth*.372,.09,.018,brass);
      });
      const u=-Math.sign(x)*depth*.338;
      b.panel(u,h/2,.008,.128,h,.037,skin);
      b.panel(u,h/2,.032,.046,h,.027,ink);
      for(const y of [.68,h-.54])b.panel(u,y,.033,.163,.056,.035,brass);
    });
  }
}

export function service(b,w,h,rear,i,x,y,pw,ph,lit,wall=true) {
  const dir=i%2?1:-1, trim=sash[i%6], patina=repairs[(i+4)%6];
  b.with(T(0,0,rear).multiply(Y(PI)),()=>{
    if(wall)b.panel(0,h/2,.009,w-.034,h-.056,.044,patina,28);
    b.panel(0,.153,.052,w,.247,.132,ink);
    b.panel(0,h-.157,.061,w-.036,.161,.179,trim);
    b.with(T(-x,y,.036),()=>casement(b,pw,ph,i+2,lit,b.fine));
    const a=dir*(w/2-.266);
    b.tube([[a,-.08,.184],[a,h-.55,.184],[a,h-.415,.112],[a,h-.389,-.052]],.069,patina,0,8);
    for (const level of [.412,h-.73]) {
      b.panel(a,level,.113,.21,.081,.186,deep);
      if (b.fine)b.turn(a,level-.047,.184,[[.069,0],[.092,.012],[.092,.092],[.067,.1]],trim,9,11);
    }
    if(!b.fine || w<4.48) return;
    if(i%3===0)compressor(b,-dir*2.079,.531,.042,true);
    else {
      const px=-dir*2.274;
      b.panel(px,.786,.098,.498,.638,.208,patina);
      b.panel(px,.786,.226,.447,.578,.053,ink);
      for(let j=-2;j<=2;j++)b.panel(px,.8+j*.095,.27,.4,.037,.059,trim);
      b.tube([[px,.465,.166],[px,.37,.166],[px+dir*.167,.341,.128],[a,.353,.104]],.025,deep);
    }
    b.tube([[-a,h-.232,.174],[-a*.338,h-.315,.274],[a*.312,h-.397,.225],[a,h-.31,.129]],.019,ink);
  });
}

// 較近的天台有防水收邊、排水口與能開啟的氣窗。共用外梯穿樓的地方不加天窗。
export function curb(b,w,level,mid,depth,seed,hatch) {
  const trim=sash[seed%6], fill=repairs[(seed+3)%6];
  b.with(T(0,level,mid),()=>{
    for (const d of sides) {
      const x=d*(w/2-.166);
      b.panel(x,.183,0,.148,.372,depth-.149,fill,1);
      b.panel(x,.392,0,.205,.086,depth-.099,trim);
    }
    b.panel(0,.21,-depth/2+.117,w-.205,.427,.203,jade,1);
    b.panel(0,.44,-depth/2+.117,w-.138,.104,.259,trim);
    for (const x of [w/2-.532,-w/2+.532]) {
      b.panel(x,.109,-depth/2-.051,.231,.177,.243,ink);
      b.panel(x,.056,-depth/2+.272,.283,.092,.319,deep);
    }
    if(!hatch)return;
    const x=seed%2 ? -1.422:-1.103;
    b.panel(x,.108,.087,1.174,.214,1.576,ink,1);
    b.with(T(x,.218,.087).multiply(X(-.072)),()=>{
      b.panel(0,.06,0,1.242,.097,1.621,trim);
      b.panel(0,.103,0,1.085,.042,1.422,deep,3);
      for(let j=-2;j<=2;j++)b.panel(0,.152,j*.263,1.176,.079,.063,fill);
    });
    for(const s of sides)b.panel(x+.586,.168,.523*s,.176,.146,.118,slate);
    if(seed%3!==1 || !b.fine)return;
    b.rod([w*.38,.003,1.29],[w*.38,2.07,1.29],.027,ink);
    b.panel(w*.38,2,1.29,.864,.047,.045,trim);
    for(let i=-2;i<=2;i++)b.panel(w*.38+.161*i,2,1.29,.027,.021,.375+i*.063,slate);
  });
}

// 30 m 外的街廓。樓梯轉到牆上後，頂樓也會正對來客。
export function backLane(b, {w,h,f,floors,seed,block,detail,shared}) {
  const body = repairs[seed%6], trim = sash[seed%6], hand = seed%2 ? 1 : -1;
  const baseZ=f-4.43, top=h+floors*3.12+.096, pipeX=hand*(w/2-.281);
  // 地下室與騎樓朝後巷另有一扇氣窗。
  b.with(T(0,0,f-4.167).multiply(Y(PI)),()=>{
    b.panel(0,h*.14,.036,w-.13,h*.28,.19,body,1);
    b.with(T(-.136,h*.63,.015),()=>casement(b,w*.465,Math.min(1.21,h*.38),seed+12,false,detail));
  });
  for(let j=0;j<floors;j++) {
    const y=h+3.12*j, id=seed*5+j;
    b.with(T(0,y,baseZ).multiply(Y(PI)),()=>{
      // 同棟的積垢程度相近，重漆過的一層會比較新。第二組 UV 的負 V 只給未烘焙的外牆用。
      const c = id%7===0 ? slate : body, first=b.p.length/3;
      const age=id%7===0 ? .052 : .127+(seed%5)*.209;
      b.panel(0,1.56,.012,w-.061,3.08,.081,c,1);
      for(let v=first;v<b.p.length/3;v++) {
        b.lm[2*v+1]=-age;
        b.uv[2*v]+=(seed%8)/3.64;
        b.uv[2*v+1]+=(id%8)/3.64;
      }
      b.panel(0,.11,.087,w+.06,.224,.238,ink);
      b.panel(0,.221,.131,w+.082,.094,.31,trim);
      const z = id%3===2 ? hand*.452 : -hand*.365;
      b.with(T(z,1.753,.058),()=>casement(b,w*(.39+(id%3)*.053),1.51,id+2,id%23===3,detail));
      if(w>4.8 && id%3!==2) compressor(b,hand*1.81,1.094,.061,detail);
      if (id%4===2 && w>4.8) {
        b.panel(-hand*1.91,1.64,.084,.65,1.21,.112,deep);
        for (let k=-2;k<=2;k++) b.panel(-hand*1.91,1.64+k*.204,.21,.74,.087,.211,trim);
      }
      if (detail && id%5===0) for (let k=0;k<5;k++)
        b.panel((k-2)*.36,.489,.061,.344,.341,.051,k%2?slate:milk);
    });
    for(const d of sides) b.with(T(d*w*.5,y,f-2.43).multiply(Y(d*PI/2)),()=>{
      b.panel(0,.108,.003,4.03,.174,.23,trim);
      b.with(T(.25,1.69,.005),()=>casement(b,1.67,1.46,id+7+d,false,detail && d===hand));
    });
    if (detail) b.panel(pipeX,y+.35,baseZ-.185,.217,.115,.391,ink);
  }
  b.rod([pipeX,.063,baseZ-.274],[pipeX,top+.56,baseZ-.274],.074,trim,10);
  b.panel(pipeX,top+.51,baseZ-.092,.196,.132,.591,trim);
  if (shared) return;
  if (block===1) {
    b.with(T(0,top+.007,f-2.04).multiply(X(-PI/2)),()=>{
      // 面向天空的採光井，兩側有窄維修廊和支架。
      b.panel(0,0,.029,w-.21,3.91,.212,body,1);
      b.with(T(hand*.39,.17,.139),()=>casement(b,w*.53,1.59,seed+13,seed%7===2,detail));
      for(const d of sides) {
        const x=(w*.5-.262)*d;
        b.panel(x,0,.224,.23,4.08,.418,ink);
        b.panel(x,0,.45,.26,4.1,.082,trim);
        b.panel(0,d*1.92,.331,w-.17,.196,.671,slate);
        b.panel(0,d*1.92,.686,w-.076,.23,.065,trim);
      }
      if (detail) compressor(b,-hand*(w*.5-.912),-.57,.164,true);
    });
    return;
  }
  canopy(b,w,top,f-1.96,seed,detail);
}

// 從下方仰看住戶的樓板。把樑縫、排水管和吊架做在會翻到正面的那一側。
export function soffit(b,w,f,i,detail,bottom=-.953,depth=4.18) {
  const z=f-depth*.5, accent=repairs[(i+1)%6];
  b.with(T(0,bottom+.953,z).scale({x:1,y:1,z:depth/4.18}).multiply(T(0,0,-z)),()=>{
  for (const d of sides) {
    b.panel(d*(w*.5-.131),-1.087,z,.253,.293,4.092,accent,1);
    b.panel(0,-1.093,z+d*1.921,w-.18,.307,.241,slate);
  }
  b.panel(0,-1.044,z,w-.46,.23,.161,ink);
  b.panel(0,-.994,z+.944,w*.576,.124,1.21,accent,1);
  b.panel(0,-1.063,z+.944,w*.52,.051,.913,deep);
  for(let j=-2;j<=2;j++) b.panel(0,-1.14,z+.944+j*.167,w*.534,.089,.073,milk);
  if(detail) {
    b.rod([-w/2,-1.31,z-.84],[w/2,-1.31,z-.84],.091,milk);
    for(const d of sides) b.panel(d*w*.27,-1.132,z-.84,.107,.483,.255,ink);
    for(const d of sides)b.panel(d*w*.23,-1.318,z-.84,.073,.23,.224,accent);
    b.tube([[-w*.33,-1.079,z+1.4],[-w*.33,-1.277,z+.908],[-w*.33,-1.31,z-.787]],.051,slate);
  }
  });
}

