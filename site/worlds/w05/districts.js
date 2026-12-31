// 作品對街的生活空間、跨街構造和摺線盡頭。共有的不是一整排同樣的立面。
import { Parts, T, X, Y, Z, group, instances } from './fabrication.js';
import { street, H } from './path.js';
import { jade, rim, ink, white } from './city.js';
import { windowBay, stair, tank, rail, scooter, table, supper, bowl, shoes, tubeLight, drapes, portiere, flake, wiring, scrolls, remnant, flatInterior, flatSurface, radioMeal, tornHouse, umbrella, postBoxes, teaCart, clogs, basket, watcher, plant } from './fittings.js';
import { walkup, shell, living, outline, planWalls, distant } from './homes.js';
import { casement, service, partyWall, curb, soffit } from './tenements.js';

const { PI, sin } = Math, sides = [-1, 1];
const rise = 14*.194, maxFloors = Math.floor(30/rise)-1;
const bottle = 0x2b483b, slate = 0x637869, tar = 0x101512;
const mount = (s, side, x) => street(s).basis.clone().multiply(T(x * side, 0, 0)).multiply(Y(-side * PI/2));

function basement(b,i) {
  // 半地下窗頂貼著街面。梯間底部另留一個比正常樓高還深的井。
  b.panel(0, -14.11, -2.04, 5.92, 32.42, .3, ink, 1, .037);
  for (const d of sides) b.panel(2.86*d, -14.11, -.62, .176, 32.42, 3.18, jade, 1, .032);
  b.panel(0,-15.56,1.03,5.78,29.8,.169,ink,1,.02);
  b.panel(2.17, -.16, -.45, 1.27, .31, 2.74, rim, 1, .03);
  b.panel(-2.45, -2.84, -.35, .71, .24, 2.72, rim, 1, .021);
  b.panel(0, 2.01, -.65, 5.98, .21, 3.27, rim, 1, .025);
  // 井口的舊花紙先貼到窗框背後，拖線上的燈在雨碗正上方。
  b.panel(0,-.458,-1.876,5.538,4.66,.032,0xffedcf,12,0,1.66);
  b.panel(0,-2.471,-1.846,5.556,.531,.079,0x4b2a19,9,.012);
  b.panel(0,-2.179,-1.826,5.565,.079,.115,0x885c36,9,.011);
  b.panel(0,1.754,-1.82,5.577,.167,.129,rim,1);
  b.tube([[.727,1.935,-1.36],[.714,1.479,-1.372],[.696,.763,-1.366]],.014,ink);
  b.turn(.696,.563,-1.366,[[.054,0],[.078,.092],[.044,.197],[0,.208]],0x936539,11,10);
  b.turn(.696,.356,-1.366,[[0,0],[.09,.019],[.106,.086],[.052,.21]],white,12,20);
  b.turn(.696,.516,-1.366,[[.225,0],[.218,.024],[.088,.106],[.069,.109]],jade,14);
  b.turn(.696,.516,-1.366,[[.089,.094],[.208,0]],white,14,20);
  if(b.fine) {
    flake(b,1.648,.172,-1.86,.641,.972,i+7,12);
    flake(b,-2.177,.834,-1.86,.566,.522,i+10,12);
    b.with(T(2.756,-.392,-.486).multiply(Y(-PI/2)),()=>wiring(b,0,1.364,0,2.271,i,true));
  }
  windowBay(b, -.42, -.63, -1.849, 2.19, .99, true);
  b.with(T(0,-1.674,0),()=>service(b,5.92,3.784,-2.196,i,-.42,1.044,2.19,.99,true,false));
  b.with(T(0,-1.847,0),()=>partyWall(b,5.913,3.897,-.62,3.142,i));
  // 井的下端在倒掛時也露在外面。百葉沿著平台一層層排列，立管接到最底下的集水槽。
  for(const d of sides){
    b.rod([d*2.431,-30.278,-2.327],[d*2.431,-1.751,-2.327],.088,slate,8,11);
    b.panel(d*2.468,-16.167,1.149,.169,28.327,.144,jade,11);
    b.panel(d*2.449,-30.131,-2.284,.435,.329,.357,0x454135,11,.035);
  }
  for (let j=1;j<=10;j++) {
    const y=-1.773-j*rise;
    const tint=(i+j)%4?slate:0x726149;
    b.panel(0,y+1.291,1.134,1.937,.71,.069,tint,11);
    b.panel(0,y+1.289,1.174,1.776,.534,.042,ink,3);
    for(const d of sides){
      b.panel(d*2.431,y+.022,-2.257,.232,.131,.359,tint,11);
      b.panel(d*2.944,y+1.248,-.566,.078,.62,1.379,ink,11);
      if(!b.fine)continue;
      b.panel(d*.796,y+1.171,-2.264,.072,1.058,.079,tint);
      for(let l=-1;l<2;l++)b.panel(d*2.992,y+1.248+l*.163,-.566,.027,.091,1.211,tint,11);
    }
    if(b.fine)for(let s=0;s<4;s++)b.panel(0,y+1.113+s*.117,1.193,1.764,.044,.083,slate,11);
    b.panel(0,y,-2.225,5.893,.179,.127,slate,1);
    b.panel(0,y,1.132,5.782,.174,.111,ink);
    b.panel(0,y+1.17,-2.204,2.571,1.057,.09,j%3?ink:slate,3);
    for(const d of sides)b.panel(d*2.904,y,-.53,.148,.179,3.277,slate);
  }
  b.panel(0,-30.389,-.55,5.894,.212,3.285,ink);
  soffit(b,5.89,1.085,i,false,-30.493,3.23);
  bowl(b, -.49, -1.188, -1.64, .172, true);
  b.with(T(-2.1, -2.72, .31), () => stair(b, 0, 0, 0, 14, .906, .194, .262));
  b.panel(-.33, .031, .94, 3.94, .062, .084, rim);
  for (const z of [-.77, .114]) b.rod([-2.33, 1.32, z], [2.34, 1.32, z], .043, slate);
  b.with(T(-2.73, 0, -.93).multiply(Y(PI/2)), () => windowBay(b, 0, -.54, 0, 1.2, .86, false, true));
}

function streetBay(b, i, x, w) {
  const warm = i % 4 === 0 || i===2;
  shell(b, w, 3.67, x, warm, false, i);
  service(b,w,3.67,x-4.266,i+36,-.32,1.68,2.84,1.77,warm,false);
  partyWall(b,w,3.67,x-2.1,4.029,i+1);
  soffit(b,w,x,i,b.fine,-.32);
  if(i===8)curb(b,w,3.87,x-2.1,4.273,i,true);
  windowBay(b, -.32, 1.68, x - 4.02, 2.84, 1.77, warm, !warm);
  if(warm) {
    drapes(b,-.32,1.68,x-4.02,2.84,1.77,i);
    scrolls(b,-.32,1.68,x-3.714,2.864,1.76,7);
  }
  wiring(b,0,3.238,x-4.025,w-.54,i+3);
  if(b.fine) {
    flake(b,1.734,.713,x-4.035,.629,.874,i+9);
    flake(b,2.237,1.585,x-4.035,.68,.656,i+3);
  }
  if(i===0){
    b.with(T(-w/2+.006,0,-.326).multiply(Y(-PI/2)),()=>{
      postBoxes(b,.012,1.413,0,3);
      wiring(b,.036,2.596,0,2.516,3,false);
      flake(b,.784,.78,-.002,.529,.823,15);
      flake(b,-.477,.409,-.002,.312,.428,13);
      b.tube([[.612,2.473,.081],[.612,1.975,.048],[.615,1.872,.14],[.541,1.741,.113]],.024,ink);
    });
    teaCart(b,1.182,-.726,-.284);
    watcher(b,1.642,2.953,-.34,-.542);
    umbrella(b,2.51,0,.323,6);
    basket(b,1.923,0,-.107);
  }
  if(i===2) {
    radioMeal(b);
    b.with(T(-w/2+.228,0,x-2.08).multiply(Y(PI/2)),()=>{
      b.panel(0,1.877,0,3.849,3.52,.02,white,12);
      b.panel(0,.237,.024,3.866,.462,.049,0x633d21,9);
      b.lift(0,.489,.010,3.664,3.02,12);
      if(b.fine)flake(b,-1.511,1.702,.01,.516,.731,17,12);
    });
    return;
  }
  if(i===3 || i===7)plant(b,-2.307,0,-.033,i,true);
  if (i % 3 === 0) {
    b.with(T(-.46, 0, x - .82).multiply(Y(i%2 ? -.23 : .26)), () => scooter(b));
    b.rod([1.67, .031, x-.33], [1.67, 2.91, x-.33], .089, slate);
    b.panel(1.67, 2.89, x - .96, .21, .15, 1.38, rim, 0, .031);
    b.panel(1.67, .113, x-.33, .37, .226, .37, ink, 1, .041);
  } else if (i % 3 === 1) {
    b.panel(0, .075, -.67, 4.99, .158, 1.28, slate, 1, .024);
    b.with(T(-.97, .16, -.84), () => table(b, 0, 0, 0, 1.66, .767, .78));
    b.with(T(-.97, .927, -.84), () => supper(b, 4, 1));
  } else {
    // 遷走留下的褪色輪廓和兩枚固定扣。
    for (const d of sides) {
      b.panel(d * 1.17, .012, -.64, .05, .02, 1.48, rim);
      b.panel(0, .013, -.64 + d * .73, 2.32, .023, .054, rim);
      b.panel(d * .79, .011, -.31, .086, .019, .094, ink);
    }
  }
}

function midnight(b, hands) {
  // 雙層木殼、壓圈、象牙面盤和玻璃擺箱。鐘擺在兩支針重合時也正好回到垂直。
  const walnut=0x713d20, bronze=0xbc8845;
  b.with(X(PI/2), () => {
    b.turn(0,0,0,[[0,-.68],[3.36,-.68],[3.67,-.42],[3.71,-.19],[3.691,.035],[3.55,.23],[3.28,.25],[3.14,.01],[0,.01]],walnut,84,9);
    b.turn(0,0,0,[[3.47,.182],[3.54,.203],[3.51,.264],[3.43,.274],[3.4,.18]],bronze,72,10);
    b.turn(0,0,0,[[3.284,.23],[3.222,.272],[3.131,.259],[3.087,.221],[3.087,.047]],0xcf974e,80,10);
    b.turn(0,0,0,[[3.105,.023],[3.074,.038],[0,.038]],0xe0c18a,84,25);
    for(const r of [2.97,2.591,1.65,1.571]) b.turn(0,0,0,[[r,.052],[r-.031,.052]],0x633921,72,9);
    b.turn(0,0,0,[[.264,.13],[.268,.418],[.206,.495],[0,.5]],0xb28146,32,10);
    b.turn(0,0,0,[[.124,.493],[.081,.57],[0,.59]],ink,20,11);
  });
  for(let j=0;j<60;j++) b.with(Z(PI*j/30),()=>{
    b.panel(0,2.791,.08,j%5?.032:.126,j%5?.161:.365,.065,tar,0,.012);
    if(j%5)return;
    b.with(T(0,2.309,.084).multiply(Z(PI/4)),()=>b.panel(0,0,0,.213,.213,.071,0x2e1e15,9,.022));
    for(const d of sides)b.rod([.19*d,2.236,.061],[.106*d,2.498,.061],.019,ink,6);
    b.with(T(0,3.368,.248).multiply(X(PI/2)),()=>b.turn(0,0,0,[[.046,0],[.049,.075],[0,.087]],bronze,10,10));
  });
  b.panel(0,.776,.145,.161,2.027,.113,tar,0,.023);
  for(const d of sides)b.tube([[0,-.281,.165],[d*.086,.378,.169],[d*.204,.881,.169],[d*.153,1.35,.169],[0,1.927,.169]],.036,tar);
  hands.panel(0,1.057,.302,.109,3.372,.081,tar,0,.021);
  hands.panel(0,1.11,.346,.032,3.214,.012,bronze,10);
  b.panel(0,-4.517,-.391,2.679,3.624,.531,walnut,9,.082);
  b.panel(0,-4.711,-.092,2.118,2.764,.096,0x1b190f,3,.045);
  for(const d of sides) {
    b.turn(d*1.169,-6.25,.023,[[.17,0],[.19,.275],[.119,.36],[.138,2.816],[.195,2.907],[.196,3.253]],0x87532d,12,9);
    b.panel(d*1.003,-4.61,.04,.057,3.097,.084,bronze,10,.012);
  }
  b.panel(0,-6.178,-.052,2.92,.261,.791,walnut,9,.052);
  b.panel(0,-6.317,-.045,2.612,.129,.58,bronze,10,.025);
  b.rod([0,-3.232,.13],[0,-5.219,.13],.061,bronze,10,10);
  b.with(T(0,-5.193,.075).multiply(X(PI/2)),()=>{
    b.turn(0,0,0,[[0,0],[.613,0],[.688,.144],[.648,.211],[.471,.253],[.075,.31],[0,.357]],bronze,36,10);
    b.turn(0,0,0,[[.547,.227],[.526,.276],[.463,.268]],0xb08b45,36,10);
  });
  b.panel(0,3.398,-.418,4.892,.28,.761,walnut,9,.057);
  for(const d of sides)b.turn(d*2.041,3.387,-.387,[[.186,0],[.146,.245],[.232,.419],[.135,.561],[0,.702]],bronze,16,10);
  b.panel(0, .13, -.84, 14.5, 1.28, .92, jade, 1, .068);
  for (const d of sides) {
    const foot = d < 0 ? 4.16 - 9.6 : -9.6;
    b.panel(d * 5.17, (foot+2.064)/2, -1.06, .63, 2.064-foot, .94, bottle, 1, .052);
    b.panel(d * 5.17, foot+.137, -1.06, .935, .274, 1.218, rim, 1, .046);
    for (const r of [-1, 1]) b.with(T(d*4.01, r*1.77, -.61).multiply(Z(-d*r*.77)), () =>
      b.panel(0, 0, 0, 4.84, .32, .35, rim, 0, .054));
  }
}

function roof(b, i) {
  b.panel(0, -.34, -1.10, 5.88, .68, 4.29, slate, 1, .07);
  b.panel(0, -2.35, -1.55, 5.73, 4.14, 3.84, bottle, 1, .06);
  b.panel(0, -4.15, -1.21, 5.96, .35, 4.43, ink, 0, .035);
  b.panel(0, .513, -2.93, 5.8, 1.026, .17, rim, 1, .032);
  stair(b, -2.38, 0, -.12, 14, 1.17, .209, .28);
  b.panel(2.12, 2.811, -.89, 1.22, .222, 2.91, rim, 1, .042);
  rail(b, 2.12, 2.93, .47, 1.17);
  for (const x of [1.66, 2.55]) b.panel(x, 1.45, .334, .104, 2.91, .18, jade, 0, .015);
  tank(b, -.68, 0, -1.85, i % 2 ? .81 : .65);
  b.with(T(0,-4.415,0),()=>{
    service(b,5.73,3.774,-3.47,i,.192,1.59,2.74,1.418,false,false);
    partyWall(b,5.73,3.774,-1.55,3.833,i);
    b.with(T(-.165,1.741,.378),()=>casement(b,2.61,1.413,i,i%4===3,b.fine));
  });
  soffit(b,5.731,.37,i,b.fine,-4.42,3.783);
}

function shaft(b, w, warm, seed, doorway = false) {
  // 移動的一戶把背窗收進樓板。前後兩列拉開 4.36 m 時，窗台和對面欄杆也得能錯身。
  const z=doorway?-3.263:-3.55, width=.11-z, center=(z+.11)/2;
  b.with(T(0,1.46,z-.015).multiply(Y(PI)),()=>{
    if(doorway)windowBay(b,(seed%3-1)*.32,0,0,2.07,1.27,warm,seed%2===0);
    else casement(b,2.07,1.27,seed,warm,b.fine && seed%2===0);
  });
  partyWall(b,w,3.04,center,width-.01,seed,doorway && seed<62?-1:0);
  const x=w/2-.296;
  b.rod([x,.08,z-.161],[x,3.006,z-.161],.054,rim,7);
  for (const y of [.23,2.914])b.panel(x,y,z-.061,.178,.134,.36,ink);
  b.panel(0, 1.52, center, w, 3.04, width, bottle, 1, .06);
  b.panel(0, 2.99, -1.53, w+.06, .21, 4.21, rim, 1, .03);
  windowBay(b, doorway ? -.88 : 0, 1.43, .12, w * (doorway ? .39 : .62), 1.34, warm, true);
  if (doorway) b.panel(1.24, .096, .311, 1.3, .058, .49, rim, 0, .012);
  rail(b, 0, .1, .52, w-.28, .74, slate);
  b.panel(0, -.012, -1.52, w+.06, .183, 4.19, ink, 0, .04);
  if(doorway) {
    // 滑車本身埋在樓板裡。只露出槽鋼、滾輪檢修蓋和兩邊的鉚釘。
    for(const d of sides) {
      const x=d*(w/2-.329);
      b.panel(x,-.091,-1.525,.191,.058,4.082,0x473827,11,.012);
      b.panel(x,-.118,-1.526,.11,.016,4.073,0x191d16,11);
      b.panel(d*(w/2-.003),.017,-1.516,.069,.119,4.02,slate,11,.009);
      if(!b.fine)continue;
      for(const z of [-3.028,-1.477,.064]){
        b.panel(x,-.117,z,.263,.029,.202,slate,11,.007);
        for(const s of sides)b.rod([x+s*.099,-.12,z],[x+s*.099,-.141,z],.024,0x94703e,7,10);
      }
    }
    b.panel(0,-.088,-1.518,w-1.24,.049,3.749,seed%2?bottle:0x5a6253,1,.016);
    for(const z of [-2.57,-1.5,-.445])b.panel(0,-.105,z,w-.829,.046,.071,ink,11,.004);
    if(b.fine){
      const x=seed%2?-.86:.86;
      b.panel(x,-.111,-.936,.79,.043,.641,0x23352a,11,.011);
      for(let j=-3;j<=3;j++)b.panel(x,-.127,-.923+j*.067,.623,.024,.021,0x787a61,11);
    }
  }
}

function shortDoor(b) {
  // 上層空屋的門跟著這一戶走，退進牆面之後只留下門檻。
  b.panel(0, 1.13, 0, 1.14, 2.26, .105, ink, 0, .024);
  b.panel(0, 1.13, .067, .94, 2.09, .065, rim, 1, .021);
  b.panel(0, 1.77, .104, .72, .36, .034, white, 4, .013);
  for (const d of sides) b.panel(d*.535, 1.14, .092, .075, 2.27, .13, rim, 0, .016);
  b.rod([.33, 1, .15], [.33, 1.26, .15], .035, jade);
  for (const y of [1, 1.26]) b.rod([.33, y, .10], [.33, y, .156], .033, jade);
}

// 兩戶從各自的屋頂加蓋。四段外梯各跨 2 m，在重力反向處交換扶手。
function meeting(scene, k, fine) {
  const g = group(scene, mount(21, -1, 4.65), '上下共用的外梯');
  const y0 = 4.08 + 3.12 + .11, y1 = H - 3.91 - 4*3.12 - .11;
  const b = new Parts(fine), floor = (y1 - y0 - 8)/8;
  for (const side of sides) {
    const m = T(0, side > 0 ? y0 : y1, 0).multiply(Z(side > 0 ? 0 : PI));
    b.with(m, () => {
      for (let j = 0; j < 4; j++) {
        const y = j * floor;
        b.panel(0, y+floor/2, -.15, 4.87, floor, 2.76, j%2 ? ink : jade, 1, .045);
        b.panel(0, y+.11, .142, 5.21, .219, 3.57, rim, 0, .026);
        b.panel(0, y+floor-.134, 1.48, 5.16, .171, .83, rim, 0, .029);
        windowBay(b, -.25, y+1.56, 1.24, 3.1, 1.82, j===3 && side<0, j%2===0);
        rail(b, 0, y+.21, 1.84, 4.98, .83);
        b.with(T(0,y+1.63,-1.541).multiply(Y(PI)), () => {
          const seed=side>0?j:5+j;
          if(j!==1 || side<0) b.with(T(0,-1.63,-.006),()=>remnant(b,4.864,floor,seed));
          const z=j!==1 || side<0?.092:0, lit=j===1 || (j===3 && side<0);
          windowBay(b,.438,0,z,1.68,1.377,lit,j%2!==1);
          if(lit) drapes(b,.438,0,z,1.68,1.377,seed,false);
          if(j===1 && side===1) {
            b.panel(-1.46, .53, .08, .83, .59, .25, ink, 1, .029);
            for(let i=0; i<5; i++) b.panel(-1.46,.33+.1*i,.227,.74,.04,.087, rim);
          }
        });
      }
      b.panel(0, 4*floor-.116, .148, 5.38, .232, 3.68, rim, 1, .034);
    });
  }
  const y = y0+4*floor;
  for (const d of sides) {
    b.panel(2.55*d, (y1+y0)/2, -.545, .267, y1-y0, 1.58, bottle, 1, .05);
    b.rod([2.38*d,y0,1.57], [2.38*d,y1,1.57], .09, rim, 12);
    b.panel(2.32*d, y+4, .12, .43, .84, 3.15, ink, 1, .036);
  }
  for (let j = 0; j < 4; j++) {
    const d = j%2 ? -1 : 1, f = j < 2 ? 1 : -1;
    b.with(T(0, y+(j < 2 ? j*2 : 12-j*2), .27 + d*f*.77)
      .multiply(Z(f>0 ? 0 : PI)).multiply(Y(f*d>0 ? 0 : PI)), () =>
      stair(b, -1.64, 0, 0, 11, 1.23, 2/11, 3.28/11, f>0 ? white : rim));
    if (j < 3) b.panel(d*2.034, y+(j+1)*2, .23, .8, .225, 3.09, rim, 1, .023);
  }
  b.put(g, k.finish, '對接處');
  return g;
}

// 摺線內的梯段是一整塊斜板，上面接踏步。兩側包邊壓住底板，欄柱以套環坐在階鼻上。
const flightRise = 2.16, halfRun = 1.345, stepCount = 11;
const landingX = 1.805, landingZ = 1.586;
function returnFlight(b, i, halfRun=1.345) {
  const run=halfRun*2;
  const slope = Math.atan2(flightRise,run), length = Math.hypot(flightRise,run);
  const dx = run/stepCount, dy = flightRise/stepCount, radius = .036;
  const inlay = i%2 ? 0x8e926e : 0xc9bb97, base = i%2 ? slate : bottle;
  b.with(T(0,flightRise/2-.151,0).multiply(Z(slope)),()=>{
    b.panel(0,0,0,length+.047,.244,1.213,base,1,.024);
    // 連續抹面的梯腹，兩根木托條鎖在斜梁下。
    b.panel(0,-.148,0,length+.022,.062,1.178,0x79816a,1,.014);
    for(const d of sides)b.panel(0,-.202,d*.381,length-.063,.076,.094,0x54301c,9,.015);
    for (const side of sides) {
      b.panel(0,-.017,.626*side,length+.065,.334,.122,ink,1,.026);
      b.panel(0,-.124,.69*side,length+.077,.071,.044,inlay,0,.015);
      b.panel(0,-.178,.617*side,length+.08,.063,.15,bottle,0,.014);
    }
  });
  for(let n=0;n<stepCount;n++) {
    const x=-halfRun+(n+.5)*dx, y=(n+1)*dy;
    b.panel(x,y-dy*.69,0,dx+.009,dy*1.4,1.205,base,1,.012);
    b.panel(x-dx/2,y-dy*.55,0,.034,dy*.916,1.211,i%2?bottle:slate,1,.006);
    b.panel(x-.013,y-.028,0,dx+.038,.056,1.326,inlay,0,.012);
    b.panel(x-dx*.5-.03,y-.042,0,.044,.083,1.329,white,0,.013);
    if (b.fine) for(const d of sides) {
      b.panel(x,y-.078,.649*d,dx-.012,.14,.057,i%2?rim:jade,0,.009);
      b.panel(x-dx*.5+.054,y+.001,d*.293,.023,.005,.536,slate);
    }
  }
  for(const d of sides) {
    const z=d*.548;
    for(const n of (b.fine ? [0,2,4,6,8,10] : [0,5,10])) {
      const x=-halfRun+(n+.5)*dx, y=(n+1)*dy;
      b.panel(x,y+.041,z,.139,.081,.149,ink,0,.016);
      b.rod([x,y+.056,z],[x,y+.886,z],.033,slate,9);
      if (b.fine) for (const h of [.072,.819]) b.turn(x,y+h,z,[[.053,0],[.057,.017],[.053,.066],[.031,.081]],rim,10);
    }
    for(const h of [1.001,.439]) b.rod([-halfRun,h,z],[halfRun,h+flightRise,z],h===.439 ? .024 : radius*1.35,h===.439 ? slate : white,12);
  }
}

function landing(b,d,y) {
  const x=d*landingX;
  b.panel(x,y-.166,0,.914,.332,landingZ*2,ink,1,.027);
  b.panel(x,y-.253,0,.933,.092,landingZ*2+.026,rim,0,.016);
  b.panel(x,y-.037,0,.934,.084,landingZ*2+.077,0xbeb094,1,.021);
  for(const sign of sides) {
    const z=sign*1.087;
    // 挑板後端錨在牆上。每個斜撐有兩個接板和可見的固定頭。
    b.panel(d*2.164,y-.718,z,.147,.936,.273,ink,0,.022);
    b.panel(x,y-.415,z,.776,.173,.216,slate,0,.023);
    b.with(T(d*1.854,y-.764,z).multiply(Z(-d*.861)),()=>b.panel(0,0,0,.925,.151,.143,slate,0,.021));
    for (const h of [.543,1.042]) b.rod([d*2.021,y-h,z],[d*2.136,y-h,z],.048,rim);
    b.panel(x,y-.162,sign*landingZ,.911,.278,.109,jade,1,.023);
    b.panel(x,y-.088,sign*(landingZ+.056),.919,.042,.042,rim);
    for(const u of [halfRun+.083,1.71,2.04]) {
      b.panel(d*u,y+.032,sign*1.339,.134,.066,.121,ink,0,.014);
      b.rod([u*d,y,1.339*sign],[u*d,y+1.016,1.339*sign],.039,slate);
    }
    for(const h of [.439,1.001]) b.rod([d*halfRun,y+h,1.339*sign],[d*2.056,y+h,1.339*sign],h===.439 ? .026:.052,rim,10);
  }
  for(const h of [.439,1.001]) b.rod([d*halfRun,y+h,-.242],[d*halfRun,y+h,.242],h===.439 ? .026:.049,white,12);
  b.rod([d*halfRun,y,0],[d*halfRun,y+1.002,0],.042,slate,10);
}

// 厚牆拆成窗間柱、窗楣和矮牆。窗框退進洞口，窗外亮度不受午夜熄燈影響。
function wellWindow(b, w, h, tint, slats, pane) {
  b.panel(0,0,-.209,w+.117,h+.125,.08,tint,pane,.012);
  for(const d of sides) {
    b.panel(d*(w*.5+.044),0,.051,.097,h+.23,.57,slate,1,.021);
    b.panel(d*(w*.5+.02),0,.346,.143,h+.136,.084,rim,0,.023);
    b.panel(0,d*(h*.5+.05),.089,w+.29,.123,.731,ink,1,.021);
    b.panel(0,d*(h*.5+.052),.456,w+.347,.141,.114,white,0,.021);
    b.panel(d*(w/2-.06),0,-.055,.063,h,.174,bottle);
  }
  b.panel(0,0,.022,.075,h,.132,ink,0,.009);
  for(const y of [-.267,.266]) b.panel(0,h*y,-.029,w,.067,.088,slate);
  if(slats) {
    for(let j=-3;j<=3;j++) b.panel(j*w/8,0,.203,.034,h,.049,ink,0,.009);
    for(const d of sides) {
      b.panel(0,d*h*.366,.222,w,.056,.052,rim);
      for(let i=-1;i<=1;i++) b.with(T(w*i/4,0,.205).multiply(Z(d*.443)),()=>
        b.panel(0,0,0,.037,w*.58,.047,slate,0,.006));
    }
  }
}

// 天井的轉角平台連接垂直的兩道梯。一邊靠牆，一邊有斜撐，扶手在內角連成一線。
function cornerLanding(b,side,front,h) {
  const x=side*1.675, z=front*1.496;
  b.panel(x,h-.173,z,1.174,.348,1.076,ink,1,.025);
  b.panel(x,h-.045,z,1.202,.09,1.086,0xa4a68a,1,.019);
  b.panel(x,h-.289,z,1.201,.071,1.106,rim,0,.013);
  for(const dz of [-.307,.307]) {
    b.panel(side*2.166,h-.91,z+dz,.174,1.13,.159,bottle,0,.018);
    b.panel(side*1.78,h-.408,z+dz,.917,.188,.152,slate,0,.013);
    b.with(T(side*1.789,h-.867,z+dz).multiply(Z(-side*.88)),()=>
      b.panel(0,0,0,1.126,.162,.156,slate,0,.021));
    for(const j of [.512,1.308]) b.rod([side*2.027,h-j,z+dz],[side*2.211,h-j,z+dz],.057,rim,8);
  }
  const u=side*1.119,v=front*.976;
  for (const [px,pz] of [[u,v],[u,front*1.85],[side*1.661,front*1.85],[side*2.116,front*1.85],[side*2.116,v]]) {
    b.panel(px,h+.04,pz,.151,.078,.144,ink,0,.012);
    b.rod([px,h+.041,pz],[px,h+1.018,pz],.037,slate,9);
    b.turn(px,h+.887,pz,[[.038,0],[.071,0],[.071,.091],[.046,.134]],rim,10);
  }
  for(const y of [1.001,.439]) {
    const r=y>.7 ? .048:.024;
    b.rod([u,h+y,front*1.85],[side*2.116,h+y,front*1.85],r,rim);
    b.rod([side*2.116,h+y,front*1.85],[side*2.116,h+y,v],r,rim);
    b.rod([u,h+y,front*.741],[u,h+y,v],r,rim);
  }
}

// 橢圓花窗立在井壁。從階底仰看時短軸和長軸接近等長。
// 一圈圈鑄鐵管嵌入深窗洞，透進來的是天光。琥珀色只留在中央的小片玻璃。
function lightWell(b) {
  b.with(T(0,12.24,-1.792).scale({x:1,y:1.875,z:1}),()=>{
    b.with(X(PI/2),()=>{
      b.turn(0,0,0,[[1.55,-.64],[1.57,.059],[1.511,.168],[1.39,.17],[1.307,.081],[1.22,.072],[1.126,-.157],[1.55,-.64]],ink,64,1);
      b.turn(0,0,0,[[1.498,.091],[1.47,.189],[1.409,.217],[1.365,.164],[1.35,.086]],white,64);
      b.turn(0,0,0,[[1.265,.06],[1.237,.119],[1.171,.128],[1.132,.007]],rim,64);
      b.turn(0,0,0,[[1.16,-.116],[0,-.116]],0xb8cbad,64,33);
      b.turn(0,0,0,[[.35,-.106],[0,-.106]],white,32,34);
      b.turn(0,0,0,[[.417,-.117],[.426,.023],[.345,.054],[.318,-.121]],jade,36);
    });
    for(let i=0;i<12;i++) b.with(Z(i*PI/6),()=>{
      // 壓條是有斷面的弧，不在亮片上畫花紋。
      b.with(T(0,.776,-.018).multiply(X(PI/2)),()=>{
        b.with(Y(0).scale({x:.562,y:1,z:1}),()=>
          b.turn(0,0,0,[[.408,-.027],[.408,.063],[.325,.063],[.325,-.027],[.408,-.027]],i%2 ? bottle:jade,20));
      });
      b.panel(0,1.309,.152,.069,.125,.119,slate,0,.017);
      b.panel(0,1.098,.031,.069,.216,.182,ink,0,.013);
      if(b.fine) {
        b.rod([0,1.305,.181],[0,1.305,.24],.033,0xb69251,9,10);
        b.rod([0,.385,.034],[0,.385,.093],.029,0xb69251,9,10);
        b.with(T(0,.797,-.046).multiply(Z(.318)),()=>b.panel(0,0,0,.012,.711,.069,0x755437,10));
      }
    });
    for (const d of sides) b.panel(.13*d,0,.015,.044,.61,.122,ink,0,.012);
  });
}

function endStair(b) {
  // 窄天井照亮折返梯。最後一戶的門楣、雨遮、信箱與門把沿著另一邊重力安裝。
  const back=-2.65, wall=2.503, h=17.28;
  for (const d of sides) {
    b.panel(d*1.571,8.88,back,1.851,18.51,.486,0x284238,1,.04);
    b.panel(d*.781,4.178,back+.25,.138,8.622,.163,slate,0,.026);
    b.panel(d*2.107,8.809,back+.384,.335,18.24,.57,jade,1,.042);
    b.panel(d*2.115,8.819,back+.673,.244,18.25,.085,rim,0,.02);
    b.with(T(d*wall,0,0).multiply(Y(-d*PI/2)),()=>{
      for(const side of sides) {
        b.panel(side*1.611,8.788,0,1.06,18.4,.517,side===d?ink:bottle,1,.036);
        b.panel(side*2.09,8.787,.241,.172,18.438,.284,slate,1,.031);
        b.panel(side*2.096,8.8,.396,.098,18.466,.057,rim,0,.015);
        b.panel(side*1.398,8.799,.27,.118,18.438,.194,jade,0,.027);
      }
      const offset=d>0?0:2.16;
      for(let j=-1;j<4;j++) {
        const y=4.32*j+offset;
        const lo=Math.max(-.48,y-1.21), hi=Math.min(h+.71,y+1.21);
        if(hi>lo) b.panel(0,(hi+lo)/2,0,2.231,hi-lo,.52,j%2?jade:bottle,1,.028);
        const cy=y+2.16;
        if(cy<.34 || cy>h-.18) continue;
        b.with(T(0,cy,0),()=>wellWindow(b,2.149,1.932,cy===4.32 ? white:rim,j%2===0,
          d<0 && j===0 ? 4:8));
      }
      if(d<0) {
        b.panel(0,.236,0,2.211,1.458,.527,ink,1,.025);
        b.panel(0,17.16,0,2.21,1.676,.527,jade,1,.025);
      }
      if(d>0) b.panel(0,17.112,0,2.209,1.984,.52,jade,1,.024);
      // 靠外側的牆緣留一道管井，三通與管箍跟著每層平台走。
      const x=d*1.781;
      b.rod([x,0,.449],[x,18,.449],.078,0x7e876f,13);
      for(let i=0;i<8;i++) {
        const y=i*flightRise+.79;
        b.panel(x,y,.328,.19,.119,.22,ink,0,.013);
        b.turn(x,y-.06,.449,[[.078,0],[.108,.024],[.108,.12],[.077,.144]],ink,12);
      }
    });
  }
  // 井底的鉸鏈狀長窗透出另一片天空。低窗框讓人站在門外也能看見。
  b.panel(0,.526,back,1.357,1.971,.494,jade,1,.024);
  for(let i=0;i<2;i++) {
    const y=3.105+3.28*i;
    b.with(T(0,y,back),()=>wellWindow(b,1.278,2.859,i===1?white:rim,i%2===0,8));
    b.panel(0,y+1.636,back,1.388,.478,.556,ink,1,.026);
  }
  b.panel(0,12.99,back,1.373,9.956,.49,jade,1,.025);
  lightWell(b);
  if(b.fine) {
    // 外露總線接到各平台的舊瓷座。把修補的兩段纏線留在窗洞外側。
    for(const d of sides){
      const x=d*1.741;
      for(let j=0;j<3;j++) {
        const px=x+d*j*.062;
        b.tube([[px,.006,-2.32],[px,7.679,-2.331],[px-d*.083,8.487,-2.225],
          [px,9.135,-2.27],[px,17.633,-2.27]],.016+j*.004,tar,11);
      }
      for(let j=0;j<8;j++) {
        const y=.84+j*2.157;
        b.panel(x+d*.066,y,-2.307,.259,.094,.278,ink,11,.014);
        b.panel(x+d*.066,y,-2.153,.229,.076,.038,slate,11,.009);
        b.rod([x,y,-2.172],[x,y,-2.115],.018,0x976d48,8,10);
      }
      for(const y of [2.166,6.476]) {
        b.panel(x,y,-2.286,.41,.579,.25,bottle,1,.019);
        b.panel(x,y,-2.142,.333,.498,.054,rim,0,.009);
        for(let k=0;k<4;k++)b.panel(x,y+.063*k,-2.112,.23,.022,.021,ink);
        b.tube([[x,y-.276,-2.261],[x+.014,y-.6,-2.219],[x-.147*d,y-.72,-2.14],
          [x-.284*d,y-.71,-2.181],[x-.381*d,y-.625,-2.411]],.016,tar,11);
      }
    }
  }
  // 前兩段來回，後六段轉向天井的三面，中央留空。
  for(let j=0;j<8;j++) {
    const height=j*flightRise;
    if(j<2) {
      const d=j ? -1 : 1;
      b.with(T(0,height,-.79*d).multiply(Y(j ? PI:0)),()=>returnFlight(b,j));
      landing(b,d,height+flightRise);
    } else {
      const side=j%4===2 || j%4===1 ? -1:1, front=j%4<2 ? 1:-1;
      const parallel=j%2===0;
      const m=parallel ? T(side*1.665,height,0).multiply(Y(-front*PI/2))
        : T(0,height,front*1.302).multiply(Y(side>0 ? 0:PI));
      b.with(m,()=>returnFlight(b,j,parallel ? .976:1.119));
      cornerLanding(b,side,front,height+flightRise);
    }
  }
  // 反向住戶，雨遮朝下，門檻接最後一個平台。
  b.panel(-.067,h+.137,-1.28,4.567,.283,1.55,slate,1,.033);
  b.with(T(0,h,-2.048).multiply(Z(PI)).scale({x:1,y:.68,z:1}),()=>{
    b.panel(0,1.516,0,2.231,3.027,.228,ink,1,.04);
    b.panel(0,1.334,.133,1.831,2.631,.131,jade,1,.023);
    b.panel(0,1.785,.225,1.477,1.326,.073,white,4,.017);
    b.panel(0,.463,.245,1.643,.711,.15,0x997a52,1,.021);
    for(const d of sides) b.panel(d*.979,1.372,.207,.154,2.75,.257,rim,0,.032);
    for(let j=-2;j<=2;j++) b.panel(j*.25,1.78,.306,.054,1.367,.064,ink);
    b.panel(0,1.771,.312,1.57,.078,.064,bottle);
    b.panel(0,2.791,.211,2.27,.271,.328,rim,0,.029);
    b.panel(0,3.074,.483,2.525,.148,1.156,slate,1,.029);
    b.panel(0,3.114,1.047,2.596,.13,.162,white,0,.026);
    b.rod([.78,.949,.359],[.78,1.288,.359],.042,white);
    for (const y of [.95,1.29]) b.rod([.78,y,.166],[.78,y,.375],.037,rim);
    b.panel(-1.46,1.133,.097,.622,.651,.327,jade,1,.023);
    b.panel(-1.46,1.281,.265,.497,.076,.032,tar);
  });
}


export function districts(ctx, scene, k, slots, queue) {
  const S = ctx.KIT.smooth, fine = ctx.Q > 0;
  const units = [], lifts = [], stairwells = [], walls = [], swaps = [];
  for (const q of slots) {
    const { i, s, block } = q;
    if (Math.min(Math.abs(s-78), Math.abs(s-132)) < 6) continue;
    const root = group(scene, mount(s,-q.side,block===3 ? 2.96 : 3.4), '對街 ' + i);
    const g = group(root);
    const unit = { g, at: root.position, far: distant(root, k, q, .96, 5.88, block===3 ? 3.91 : 4.08, true) };
    function detail() {
      if (!unit.detail) return;
      unit.detail = null;
      const b = new Parts(fine);
      b.room=i===27?1:i===26?2:i===0?4:i===2?6:i===28?10:i===23?11:0;
      if (block === 0) {
        if (i%4 === 1) {
          basement(b,i);
          const step = new Parts(fine);
          stair(step, -1.82, -2.716, 0, 14, .78, .194, .26);
          step.panel(-2.18, -2.825, -.52, .74, .218, 2.13, rim, 1, .035);
          const flights = Array.from({length:maxFloors},(_,j) =>
            Y(j%2 ? 0 : PI).setPosition(-.28,-rise*(j+1),j%2 ? .31 : -.74));
          const floors = instances(g,step.geometry(),k.finish,flights,'新的一層');
          floors.frustumCulled = false;
          const cover = new Parts(false);
          cover.panel(0, -.13, -.44, 5.59, .26, 2.84, tar);
          const base = cover.put(g, k.finish, '梯井底部');
          const depth = ctx.RM ? 2 : 0;
          stairwells.push({ floors, flights, base, g:root, last:false, depth, aim:depth });
          walkup(b, 5.88, 2.12, .96, 2, i);
        } else {
          streetBay(b, i, .96, 5.88);
          if(i===2)tornHouse(b,.96,fine);
          if (i !== 2 && i !== 8) walkup(b, 5.89, 3.67, .96, (i*5)%3+1, i+17);
        }
      } else if (block === 1) {
        roof(b, i);
        const a = new Parts(fine);
        for (let j = 0; j < 4; j++) a.with(T(0, j*3.07, -3.1), () => shaft(a, 5.78, j === 1 && i%2===0, i*4+j));
        curb(a,5.78,12.30,-4.65,4.079,i,false);
        tank(a, -.72, 12.30, -4.02, .89);
        const tower = a.put(g, k.finish, '抽高的樓頂加蓋');
        lifts.push({ tower, i });
      } else if (block === 2) {
        outline(b, 5.82, .96);
        if(!flatInterior(b,i)) living(b,{side:-q.side,i:i+16},.96,i%2?jade:slate);
        const wall = new Parts(fine); wall.room=b.room; planWalls(wall, 5.82, .96, i+16);
        flatSurface(wall,i);
        walls.push(k.puddle.add(wall.put(g, k.finish, '對街分戶牆')));
        b.panel(0, -1.04, -1.11, 5.78, 1.76, 4, ink, 1, .052);
        soffit(b,5.78,.89,i,b.fine,-1.919,4);
        for(const d of sides) {
          b.panel(0,-1.643,-1.11+d*2,5.729,.109,.149,rim);
          b.panel(d*2.838,-1.108,-1.11,.163,1.588,3.944,jade,1);
          for(let j=-4;j<=4;j++)b.panel(j*.546,-.879,-1.11+d*2,.084,1.391,.112,slate);
        }
      } else {
        b.panel(0, -.184, -.57, 6, .362, 3.16, rim, 1, .033);
        service(b,5.98,3.84,-1.791,i+19,0,1.92,3.6,1.28,i%3===0,false);
        partyWall(b,5.978,3.84,-.73,2.119,i);
        soffit(b,5.94,1.01,i,b.fine,-.365,3.14);
        b.panel(0, 1.92, -.73, 5.98, 3.84, 2.12, bottle, 28, .069);
        windowBay(b, 0, 1.92, .341, 3.6, 1.28, i%3===0, true);
        b.panel(0, 3.86, -.278, 6, .32, 2.72, rim, 1, .035);
        b.panel(0, 3.49, .97, 4.8, .09, .12, ink, 0, .02);
        tubeLight(b,0,3.419,1.10,1.573);
        wiring(b,0,3.246,.346,5.036,i+1);
        portiere(b,i);
        b.lift(0,.084,.33,4.968,3.316);
        if (i%3===0) scrolls(b,0,1.92,.709,3.58,1.289,8);
        if (b.fine) {
          flake(b,1.946,.607,.33,.684,.627,i+13);
          flake(b,-2.031,1.762,.33,.429,.958,i+2);
          b.tube([[-2.61,3.47,1.008],[-2.104,3.531,.761],[-1.421,3.51,.796],[-.88,3.481,1.126]],.016,ink);
        }
        for (const d of sides) {
          b.panel(2.71*d, 2, .686, .42, 4, .61, slate, 28, .058);
          // 滑軌只夾樓板兩端。最靠入口的一列窗台向外伸，門架改由窗外挑臂承重。
          const edge=i===30 && d===-1, post=d*(edge?3.937:2.865);
          const nodes=[-.047,.579];
          for(const y of [3.925,10.631]) {
            b.panel((post+d*2.58)/2,y,.238,Math.abs(post)-2.363,.136,1.134,ink,11,.015);
            for(const z of nodes)b.panel(post,y,z,.232,.135,.267,slate,11,.014);
          }
          for(const z of nodes){
            b.panel(post,7.283,z,.146,6.708,.104,ink,11,.017);
            for(const s of sides)b.panel(post,7.283,z+s*.062,.177,6.708,.031,s<0?slate:rim,1);
          }
          for(let h=0;h<4;h++) {
            const y=4.155+1.583*h;
            b.panel(post,y,.266,.177,.112,.614,slate,11,.01);
            b.rod([post,y+.042,nodes[h%2]],[post,y+1.553,nodes[1-h%2]],.043,0x514537,6,11);
            if(fine)for(const z of nodes)b.rod([post,y,z],[post+d*.116,y,z],.039,0xa27e42,6,10);
          }
          if(edge) {
            b.rod([post,3.937,.21],[-2.731,3.311,.21],.087,slate,8,11);
            for(const y of [3.995,10.651]){
              b.panel(-3.342,y,.246,1.34,.047,.335,rim,11);
              for(let j=0;j<7;j++)b.panel(-3.891+.17*j,y-.027,.438,.053,.091,.085,0x604e37,11);
            }
            b.tube([[post,10.49,-.196],[post-.14,10.27,-.272],[post-.174,8.722,-.271],
              [post-.117,6.801,-.24],[post-.054,3.962,-.124],[-3.131,3.94,-.153],[-2.782,3.621,-.142]],.044,ink,11,7);
            for(const y of [4.312,6.767,9.737])b.panel(post-.081,y,-.153,.29,.078,.414,0x926d46,10);
          }
        }
        if (i%2) clogs(b,-1.416,0,.654);
        else shoes(b,.62,0,.64,i);
        if(i===33 || i===34) {
          postBoxes(b,1.093,.888,.339,3);
          watcher(b,-1.701,2.869,.353,i===33?.872:-.816);
          umbrella(b,-1.856,0,.572,9);
          basket(b,-2.184,0,.658);
          b.tube([[-2.209,.211,.42],[-2.211,2.322,.481],[-2.238,2.754,.46],[-2.272,3.044,.515],[-2.132,3.117,.557]],.042,0x33281b);
        }
        for (let j = 0; j < 2; j++) {
          const flat = new Parts(fine); shaft(flat, 5.34, j === i%2, i*2+j,true);
          if (i===30) flat.with(T(-2.67,1.56,-1.73).multiply(Y(-PI/2)), () => {
            if (j===1) {
              flat.with(T(.12,.211,.045),()=>casement(flat,2.382,1.13,5,true,true));
              flat.panel(-1.387,-.333,.069,.22,2.224,.122,bottle,1,.024);
              flat.rod([-1.387,.754,.174],[-1.387,-1.469,.174],.057,rim,9);
              for(const y of [-1.151,.411]) flat.panel(-1.387,y,.122,.166,.076,.271,ink);
            }
            else {
              flat.with(T(.088,.11,.012),()=>casement(flat,2.242,1.452,15,false,true));
              flat.panel(-.094,-.92,.096,2.918,.158,.286,rim,0,.026);
              for (const d of sides) flat.panel(d*1.193,-1.066,.086,.135,.187,.178,slate,0,.012);
            }
          });
          const mesh = flat.put(g, k.finish, '換位的空屋');
          const bDoor = new Parts(fine); shortDoor(bDoor);
          const door = bDoor.put(mesh, k.finish, '只出現五秒的門');
          door.position.set(1.24, .13, .175);
          swaps.push({ mesh, door, j, i });
        }
        walkup(b, 5.93, 10.67, .87, 2, 32+i);
      }
      k.puddle.add(b.put(g, k.finish, '巷口'));
    }
    unit.detail = detail;
    units.push(unit);
    queue.push(detail);
  }
  // 共梯與盡頭的天井很高，鏡頭往上翻時很早就看得到。遠處保留每一梯與窗洞，
  // 到三十公尺內才送繪扶手座、止滑條、窗花銅釘和電線接頭。
  let bridge, farBridge, stairs, farStairs;
  k.defer(()=>{bridge=meeting(scene,k,fine);});
  if(fine)k.defer(()=>{farBridge=meeting(scene,k,false);farBridge.name='外梯遠景';});
  const clock = new Parts(fine), hands = new Parts(fine); midnight(clock,hands);
  const dial = clock.put(group(scene, street(118).basis), k.finish, '午夜'); dial.position.y = 9.6;
  const hand = hands.put(dial,k.finish,'十二點');
  k.puddle.add(dial);k.puddle.add(hand);
  k.defer(()=>{
    const end = new Parts(fine); endStair(end);
    stairs=group(scene,street(219.6).basis);
    k.puddle.add(end.put(stairs,k.finish,'通往天花板的八段梯'));
  });
  if(fine)k.defer(()=>{
    const end=new Parts(false); endStair(end);
    farStairs=group(scene,street(219.6).basis);
    end.put(farStairs,k.finish,'井口遠景');
  });

  return (t, cam, sel, dt, e, night, since) => {
    if(farStairs) {
      stairs.visible=cam.position.distanceToSquared(stairs.position)<900;
      farStairs.visible=!stairs.visible;
    }
    if(farBridge) {
      const {x,y,z}=cam.position;
      const h=Math.max(0,8.1-y,y-(H-16.1));
      bridge.visible=(x+4.65)**2+(z+21)**2+h*h<900;
      farBridge.visible=!bridge.visible;
    }
    hand.rotation.z = since == null && !ctx.RM ? .34 : .34*(1-S(0,1.15,since ?? 2));
    for (const unit of units) {
      const { g, at, far } = unit;
      const d = at.distanceTo(cam.position);
      g.visible = d < 30;
      if (g.visible) unit.detail?.();
      far.visible = !g.visible && d < 124;
    }
    const phase = t % 24;
    for (const w of walls) w.scale.y = 1 - .996*S(1,4,phase)*(1-S(14,17,phase));
    for (const a of stairwells) {
      const pass = cam.position.distanceTo(a.g.position) < 6;
      if (pass && !a.last && !ctx.RM && !sel) a.aim++;
      a.last = pass;
      if (!sel) a.depth = Math.min(a.aim, a.depth + dt*1.13);
      // 梯井繼續下沉，超過 30 m 的部分隱入暗處。新的一層共用既有梯段。
      const level = Math.floor(a.depth), grow = S(level,level+1,a.depth);
      a.floors.geometry.instanceCount = Math.min(maxFloors,level+(grow>.001 ? 1 : 0));
      a.base.position.y = -(level+grow+1)*rise-.019;
      if (level!==a.built || grow>0) {
        if (level>0 && level<=maxFloors) a.floors.setMatrixAt(level-1,a.flights[level-1]);
        if (grow>0 && level<maxFloors) {
          const m = a.flights[level].clone();
          m.elements[5] = grow;
          a.floors.setMatrixAt(level,m);
        }
        a.built = level;
        a.floors.instanceMatrix.needsUpdate = true;
      }
    }
    for (const { tower, i } of lifts) {
      const split = sin(PI*e.k);
      tower.scale.y = .95 + .18 * sin(t*.63 + i*3.6) + .32*sin(t*.36 + i)*split + .38*night*sin(i*4.1);
      tower.position.x = .25*Math.max(night,split)*sin(i*2.4);
      tower.position.y = 0;
      tower.rotation.y = sin(t*.32+i)*.039*split;
    }
    for (const { mesh, door, i, j } of swaps) {
      // 兩扇先沿滑軌分開一戶的進深，才互換樓層，最後推回牆面。
      const phase = (t + i*2.73) % 18, swap = S(6,8,phase) - S(15,17,phase);
      const pull = S(5,6,phase)-S(8,9,phase)+S(14,15,phase)-S(17,18,phase);
      const level = j + (1-2*j)*swap;
      mesh.position.set(0, 4.17 + level * 3.27, .32 + (j===0 ? -1.52 : 2.84)*pull);
      const p = (phase + j*9) % 18;
      door.visible = p < 5;
      door.scale.y = .001 + .999*S(0,.32,p)*(1-S(4.68,5,p));
    }
  };
}
