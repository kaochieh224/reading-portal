import * as THREE from 'three/webgpu';
import { Fn, uniform, attribute, vec2, vec3, float, normalize, dot, abs, sin, fract, smoothstep, length, clamp, cross, mix, exp,
  cameraPosition, positionWorld, positionGeometry, normalGeometry, normalWorld, uv } from 'three/tsl';
import { street, V, H, R } from './path.js';
import { basic } from './materials.js';
import { Parts, T, X, Y, Z, instances } from './fabrication.js';
import { jade, rim, ink, white } from './city.js';

const { sin: wave, cos, PI } = Math;

// 每滴有尖尾。以鏡頭附近的週期空間取樣，不為每滴雨建立一個 Object3D。
export function rain(ctx, scene, clock, gain, amount) {
  const count = amount ?? (ctx.Q ? 6100 : 1940), pos = [], drops = [], ids = [];
  const rnd = ctx.KIT.rnd(331);
  for (let i = 0; i < count; i++) {
    const centroid = [rnd(),rnd(),rnd()], v = (i%2 ? 1 : -1)*(.63+rnd()*.56);
    for (const [s,h] of [[-1,0],[1,0],[0,1],[0,-.19]]) {
      pos.push(...centroid); drops.push(v,s,h);
    }
    const j = i*4; ids.push(j,j+1,j+2, j,j+3,j+1);
  }
  const geom = new THREE.BufferGeometry();
  geom.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));
  geom.setAttribute('drop',new THREE.Float32BufferAttribute(drops,3));
  geom.setIndex(ids);
  const m = basic({ transparent: true, depthWrite: false, side: THREE.DoubleSide });
  m.forceSinglePass = true;
  const data = attribute('drop','vec3');
  m.positionNode = Fn(() => {
    const v = data.x, delta = vec3(.19, v.mul(-9.3), .22).mul(clock);
    const center = fract(positionGeometry.add(delta.sub(cameraPosition).div(28)).add(.5)).sub(.5).mul(28);
    const width = data.y.mul(.0038);
    return center.add(cameraPosition).add(vec3(width, v.mul(data.z).mul(.256), width.mul(.76)));
  })();
  const distance = length(positionWorld.sub(cameraPosition));
  const floorH=abs(positionWorld.y).min(abs(positionWorld.y.sub(H)));
  const wallH=abs(positionWorld.z.add(72+R));
  const indoors=smoothstep(2.31,2.58,abs(positionWorld.x))
    .mul(smoothstep(4.17,4.887,floorH.min(wallH)).oneMinus());
  const dust=amount ? vec3(.696,.739,.606) : vec3(.66,.743,.577)
    .add(vec3(1,.36,.068).mul(smoothstep(.6,2.63,abs(positionWorld.x))).mul(.698));
  m.colorNode = dust;
  m.opacityNode = smoothstep(.64,2.42,distance).mul(smoothstep(6,14,distance).oneMinus()).mul(gain)
    .mul(data.z.mul(-.55).add(.74)).mul(amount ? 1:indoors.oneMinus());
  const mesh = new THREE.Mesh(geom,m);
  mesh.name = '向兩邊落的雨'; mesh.frustumCulled = false; mesh.renderOrder = 4;
  scene.add(mesh); return mesh;
}

export function linen(b, color, width, height, kind, fine = true) {
  const rows = fine ? 13:8, cols = fine ? 17:9;
  for (const sign of [-1, 1]) {
    for (let i = 0; i <= rows; i++) for (let j = 0; j <= cols; j++) {
      const u = j/cols - .5, v = i/rows;
      const w = kind === 0 ? (i < 1 ? .53 : v<.371 ? 1 : .66) : 1;
      const x = width * w * u, y = height * v * (kind===0 && v<.371 ? 1-.69*Math.max(0, Math.abs(u)-.31) : 1);
      const bend = wave(u*19.7+v*.83)*.031 + wave(u*34.1-v*.63)*.011;
      const z = bend * (.44+v*.54) + v*v*.093 + sign*.009;
      const q = b.p.length/3;
      b.tint((i === 11 || (kind === 1 && i%4===1)) ? 0xa28a61 : color, 6, .81 + .19*cos(19.7*u+.83*v));
      b.add([x,-y,z],[cos(19.7*u+.83*v)*.41*sign, -.2*v, sign],u,v);
      if (i && j) b.quad(q-cols-2,q-cols-1,q,q-1,sign>0);
    }
  }
  const skip = (cols+1)*(rows+1), start = b.p.length/3 - 2*skip;
  for (let j=0;j<cols;j++) {
    const a=start+j, c=a+rows*(cols+1);
    b.quad(a,a+1,a+1+skip,a+skip);
    b.quad(c+1,c,c+skip,c+1+skip);
  }
  for(let i=0;i<rows;i++) for (const side of [0,cols]) {
    const q=start+i*(cols+1)+side;
    b.quad(q,q+cols+1,q+cols+1+skip,q+skip,side===0);
  }
}

function laundry(ctx, scene, k) {
  const lines = new Parts(false), clothes = new Parts(false), r = ctx.KIT.rnd(713);
  const colors = [white,rim,0x4c5244,0xd4c2a3,0x916540,0xb4b398];
  function span(a, b, sag, count, pad, start, scale = 1) {
    const at = s => a.clone().lerp(b,s).add(V(0,-sag*4*s*(1-s),0));
    for (let j=0; j<24; j++) lines.rod(at(j/24).toArray(),at((j+1)/24).toArray(),.018*scale,ink,6);
    for (let i=0; i<count; i++) {
      const f = pad+(1-2*pad)*(i+.12+r()*.52)/count, pos = at(f);
      const lift = i%3===1 ? -1 : 1;
      const slope = Math.atan2(b.y-a.y-sag*4*(1-2*f),b.x-a.x);
      const m = T(...pos).multiply(Z(slope)).multiply(X(lift<0 ? PI : 0));
      const w = (.69+r()*.19)*scale;
      clothes.with(m,() => linen(clothes,colors[(i+start)%6],w,(.62+r()*.39)*scale,(i+start)%3,ctx.Q>0));
      for(const d of [-1,1]) lines.with(m,()=>lines.panel(d*w*.206,.018,0,.035,.13,.043,rim));
    }
  }
  // 一端在共梯的扶手，另一端在對面樓頂的鐵桿。較長的第二條繩沿外牆走，避開客廳。
  const a = V(-2.41,24.05,-18.62), b = V(3.07,29.3,-18.64);
  lines.rod([-3.08,24.05,-18.62], a.toArray(), .058, rim);
  lines.rod([3.07,H-16.85,-18.64], b.toArray(), .074, rim);
  lines.rod([4.46,H-16.85,-18.64], [3.07,H-21.36,-18.64], .059, ink);
  span(a,b,.98,7,.09,0,1.03);
  const low = V(-3.95,14.29,-55.64), high = V(6.86,41.82,-55.64);
  lines.rod([-3.95,7.29,-55.64], low.toArray(), .078, rim);
  lines.rod([6.86,H+.14,-55.64], high.toArray(), .078, rim);
  lines.rod([5.82,H+.14,-55.64], [6.86,H+.14,-55.64], .11, ink);
  lines.rod([5.82,H,-55.64], [6.86,H-3.86,-55.64], .071, rim);
  span(low,high,1.25,16,.06,1,1.35);
  for (const [s, h, c] of [[3,5.33,4],[21,4.97,1],[38.7,7.14,2],[62,5.47,3],[189,4.41,5]]) {
    const q = street(s);
    const a = q.at(-2.49,h), b = q.at(2.49,h+.15);
    span(a,b,.39,5,.11,c);
    for (const d of [-1,1]) lines.rod(q.at(d*2.86,h+.07+.07*d).toArray(),q.at(d*2.39,h+.07+.07*d).toArray(), .046,ink);
  }
  lines.put(scene,k.finish,'曬衣桿、繩與衣夾');
  const mat=basic({side:THREE.DoubleSide});
  mat.positionNode=Fn(()=>{
    const hem=uv().y, t=k.clock.mul(1.76).add(positionGeometry.x.mul(1.48));
    return positionGeometry.add(vec3(sin(t.mul(.85)).mul(.09),sin(t.mul(.44)).mul(.035),sin(t).mul(.27)).mul(hem.mul(hem)));
  })();
  mat.colorNode=Fn(()=>k.fog(attribute('coat','vec4').rgb.mul(abs(dot(normalize(normalWorld),normalize(vec3(.38,.5,.81)))).mul(.85).add(.38))))();
  clothes.put(scene,mat,'往相反方向垂的衣服');
}

// 氣流的根固定在排水孔、舊梯井或桌上的器物。按當地重力上升，越高越散。
function vapour(ctx,scene,k) {
  const b=new Parts(false), count=ctx.Q?22:11;
  function plume(anchor,up,r,h,tone,seed,alpha) {
    b.tint(tone,seed,alpha);
    for(let j=0;j<=count;j++)for(const d of [-1,1]){
      const i=b.p.length/3;
      b.add(anchor.toArray(),up.toArray(),d,j/count,r,h);
      if(j && d===1)b.quad(i-3,i-2,i,i-1);
    }
  }
  for(let j=0;j<36;j++) {
    const s=j*6+.75, a=street(s);
    if(j%3!==2)plume(a.at((j%3?1:-1)*(s>180?1.702:2.196),.04),a.up,
      .96+.28*cos(j*7.49),.91+.47*wave(j*3.817),j%4?0xacc2a5:0xffb85f,j,.427);
    if(j%4===1 && j<12)plume(a.at(3.127,.122,2.32),a.up,1.113,2.931,0x8cab94,j+10,.365);
  }
  for(const d of [-1,1]) {
    plume(V(-4.73,H*.5-4.18*d,-21),V(0,d,0),2.15,6.4,0xaac1a1,42+d,.638);
    plume(V(d*1.343,H-.126,7.478),V(0,-1,0),1.04,3.626,0xa0bf99,21+d,.554);
  }
  const top=V(0,-1,0);
  for(let j=0;j<2;j++) {
    plume(V(-3.723,.812,-14.729),V(0,1,0),.082,.593+j*.137,0xffe7bd,63+j,.466);
    plume(V(-4.136,1.516,-4.354),V(0,1,0),.218,1.176,0xffdab0,60+j,.621);
    plume(V(5.016,H-.907,-44.811),top,.165,.726,0xffe8c5,57+j,.682);
    plume(V(-4.663,H-.813,-51.016),top,.086,.862,0xf4f6d9,72+j,.782);
  }
  const mat=basic({side:THREE.DoubleSide,transparent:true,depthWrite:false});
  mat.forceSinglePass=true;
  const tint=attribute('coat','vec4'), scale=attribute('lm','vec2');
  mat.positionNode=Fn(()=>{
    const root=positionGeometry, up=normalGeometry, seed=tint.w;
    const right=normalize(cross(up,cameraPosition.sub(root)).add(vec3(.0005,0,.0001)));
    const q=uv().y, small=smoothstep(54,56,seed), h=q.mul(scale.y);
    const wind=sin(q.mul(8.3).sub(k.clock.mul(1.209)).add(seed.mul(5.37)))
      .add(sin(q.mul(13.76).sub(k.clock.mul(.719)).add(seed.mul(2.7))).mul(.344));
    const smoke=smoothstep(70,71,seed), curl=smoothstep(62,63,seed);
    const eddy=sin(q.mul(14.76).sub(k.clock.mul(.924)).add(seed.mul(.263)));
    const swing=wind.mul(small.mul(.196).add(curl.mul(.316)).add(.18)).add(smoke.mul(eddy.mul(.362).sub(1.021))).mul(q);
    const radius=q.mul(.76).add(.26).mul(uv().x).add(swing);
    const pressure=sin(k.change.z.mul(PI)).add(k.shut.mul(1.619)).mul(small.oneMinus());
    return root.add(up.mul(h)).add(right.mul(radius.mul(scale.x)))
      .add(vec3(q.mul(pressure.mul(2.35).add(.218)).mul(scale.x),0,0));
  })();
  const phase=tint.w, a=uv().x, v=uv().y;
  const sample=Fn(()=>ctx.X.nz3(vec2(a.mul(.662).add(phase),v.mul(1.25).sub(k.clock.mul(.169))),2))();
  const wispy=smoothstep(54,56,phase);
  const swirl=sample.y.mul(.59).add(sample.z.mul(.337)).add(.653);
  const smoke=smoothstep(70,71,phase);
  const edge=exp(a.mul(a).mul(wispy.mul(-4).sub(4.31).sub(smoke.mul(5.33))));
  const falloff=smoothstep(.002,.133,v).mul(smoothstep(.386,1,v).oneMinus());
  const view=smoothstep(.13,.84,length(positionWorld.sub(cameraPosition)));
  mat.colorNode=mix(tint.rgb.mul(.49),tint.rgb.mul(.887),wispy).mul(k.light.mul(.741).add(.259));
  const knots=sin(v.mul(27.2).sub(k.clock.mul(2.197)).add(phase.mul(6.301))).mul(.116).add(.883);
  mat.opacityNode=edge.mul(falloff).mul(clamp(swirl,.17,1)).mul(knots).mul(view)
    .mul(wispy.mul(.187).add(.448)).mul(smoke.mul(.33).add(1));
  const m=b.put(scene,mat,'梯井、溝蓋、茶壺與煙灰缸的水氣和煙');
  m.frustumCulled=false;m.renderOrder=2;
}

// 一段捲起的紙連著牆面，內側露出沒有光的空格。平時各戶輪流掀開一兩幅，
// 重組時沿著樓層掃過。母牆沉下去，厚度、方向和貼回去的位置都跟著它走。
function peeling(scene,k) {
  const pool=new Map(), size=k.detail?206:74;
  for(const kind of [1,12,13,14,15]) {
    const b=new Parts(false), paint=kind===1;
    const h=paint?.423:.796, num=k.detail?9:5;
    // 上沿黏在牆上。破口沿對角線逐漸變長，只有一個下角捲起，背面沿紙邊露出。
    const flap=(u,v,peel)=>{
      const r=1-v, tip=kind%2?u:1-u;
      const jag=.049*wave(13.13*u+kind)+.058*wave(31.61*u)+.037*wave(21*v+13*u);
      const sag=(paint?.626:.767)+tip*.287+jag*(paint?1:.672);
      const curl=tip**1.74*r**2.28;
      const edge=Math.max(0,(tip+r*.825-1.291)/.534);
      const a=edge*2.832;
      const width=paint?.865+.073*wave(v*18.2)+.058*wave(v*32):.977;
      const x=(u-.5)*width*(1-.142*r*r);
      const y=h*(1-sag*r-.042*wave(9*u+kind));
      if(!peel)return [x,y,.0013];
      const d=h*(.087+.114*tip)*r*r;
      return [x+(kind%2?-1:1)*(.141*curl+.133*(1-cos(a))),
        y+h*(.072*r*r+.134*curl+.138*(1-cos(a))),
        .0029+d+.042*curl+.043*wave(a)+.012*r*wave(u*7+v*4)];
    };
    b.tint(0x080b09,24);
    for(let j=0;j<=num;j++)for(let i=0;i<=num;i++) {
      const id=b.p.length/3;
      b.add(flap(i/num,j/num,false),[0,0,1],i/num,j/num);
      if(i&&j)b.quad(id-num-2,id-num-1,id,id-1);
    }
    b.sheet(num,num,(u,v)=>flap(u,v,true),paint?.0021:.0029,
      paint?0x607361:white,kind,.645,h,paint?0x715735:0xb59a69,1);
    const mesh=instances(scene,b.geometry(),k.finish,Array.from({length:size},()=>T(0,0,0)),'剝離的漆膜與紙背');
    mesh.frustumCulled=false;mesh.visible=false;
    pool.set(kind,mesh);
  }
  const m=T(0,0,0),base=T(0,0,0),center=V();
  return cam=>{
    const t=k.change.value.z, event=t>0 && t<1;
    for(const dst of pool.values()){dst.geometry.instanceCount=0;dst.visible=false;}
    for(const {mount,mesh,width,height,kind} of k.finish.layers) {
      let visible=true;
      for(let q=mesh;q;q=q.parent)if(!q.visible){visible=false;break;}
      if(!visible || mesh.scale.y<.16)continue;
      mesh.updateWorldMatrix(true,false);
      base.multiplyMatrices(mesh.matrixWorld,mount);
      center.setFromMatrixPosition(base);
      if(center.distanceToSquared(cam.position)>(k.detail?48*48:23*23))continue;
      const off=center.y*.0089+center.z*.000907+center.x*.00097+.276;
      const dst=pool.get(kind), n=Math.max(3,Math.round(width/.645));
      const skew=wave(center.x*3.81+center.z*.79+kind*.534);
      const delay=(.5+.5*skew)*26.6;
      const phase=((k.clock.value+delay)%32+32)%32;
      const col=Math.floor((skew*.499+.5)*n);
      for(let i=0;i<n && dst.geometry.instanceCount<size;i++) {
        const delta=Math.abs(i-col);
        if(!event && (phase>9 || delta>1 || (delta && skew>-.72)))continue;
        const v=event ? (t-off-.026*wave(i*37.3+height)-.007*wave(i+width))/.25
          : (phase-1.48*delta)/(7.32-.626*delta);
        if(v<=0||v>=1)continue;
        const roll=wave(PI*v)**.782*(event?1:delta?.34:.767);
        const at=event?v:(.273+.337*roll+.086*skew);
        const row=.071+(height-.972)*at;
        m.makeScale(width/n,roll,roll).setPosition(((i+.5)/n-.5)*width,row,.0007);
        dst.setMatrixAt(dst.geometry.instanceCount++,m.premultiply(base));
      }
    }
    for(const dst of pool.values())if(dst.geometry.instanceCount){dst.visible=true;dst.instanceMatrix.needsUpdate=true;}
  };
}

export function weather(ctx,scene,k) {
  if(!ctx.RM) rain(ctx,scene,k.clock,uniform(.417));
  laundry(ctx,scene,k);
  vapour(ctx,scene,k);
  const turn=ctx.RM ? ()=>{} : peeling(scene,k);
  return (t,cam)=>turn(cam);
}
