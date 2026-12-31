// 房間、街道與牆外的光各自計算，色彩在最後一次合成才轉到螢幕空間。
import * as THREE from 'three/webgpu';
import {
  Fn, If, Loop, int, uniform, texture, attribute, uv, vec2, vec3, vec4, float, clamp, mix, normalize, dot, pow,
  max, min, abs, exp, length, mod, smoothstep, fract, step, floor, sin, cos, reflect, cross,
  dFdx, dFdy, positionLocal, positionGeometry, modelWorldMatrix, normalWorld, positionWorld, cameraPosition, screenUV, hash
} from 'three/tsl';
import { batch } from './fabrication.js';
import { V, H, R } from './path.js';

export const basic = opts => new THREE.MeshBasicNodeMaterial({ fog: false, toneMapped: false, ...opts });
const P = positionWorld, sat = x => clamp(x, 0, 1), view = () => normalize(cameraPosition.sub(P));
const is = (k,i) => step(abs(k.sub(i)), .25);
const amber = vec3(1,.39,.093), fluorescent = vec3(.51,1,.742), skylight = vec3(.67,.875,.797);
const maps = ['patina', 'paper', 'facade', 'bounce'];
const preload = maps.map(name => {
  const image = new Image();
  image.crossOrigin = 'anonymous';
  image.src = new URL(name + '.jpg', import.meta.url);
  return image;
});

// 四張版各有完整的對花循環。微分在取小數之前算，避免接縫被取成整張圖的平均顏色。
export function printInk(map, coord, index) {
  const section = mod(floor(index.add(.5)), 4);
  const offset = vec2(mod(section, 2), floor(section.mul(.5)));
  const q = coord.mul(.775).toVar();
  const pos = fract(q).mul(.497).add(.0015).add(offset.mul(.5));
  const c = texture(map,pos).grad(dFdx(q).mul(.5),dFdy(q).mul(.5)).rgb.toVar();
  return c.mul(c);
}

function negative(ctx,clock,openCase) {
  return (tex,bloom) => Fn(() => {
    // 保留站上的過場模糊、曝光和眩光。另做黑位、趾部曲線與高光暈染。
    const u=screenUV.toVar(), stock=ctx.X.composite(tex,bloom).rgb.toVar();
    // 開啟的共用影碟盒由主站另畫。只在替代盒打開時調整藍墨，保留書本與前景介面的原色。
    const cobalt=max(stock.b.sub(max(stock.r,stock.g)),0).mul(openCase);
    stock.addAssign(vec3(.284,.381,-.932).mul(cobalt));
    const neg=stock.mul(.804).add(stock.mul(stock).mul(.196));
    const c=neg.add(smoothstep(.34,.9,stock).mul(stock.oneMinus()).mul(.219)).toVar();
    const l=dot(c,vec3(.25,.67,.08)).toVar();
    const warm=smoothstep(.016,.31,c.r.sub(c.g)).toVar();
    const shade=smoothstep(.064,.62,l).oneMinus().mul(warm.oneMinus());
    const tint=mix(vec3(1),vec3(.835,1.012,.89),shade);
    const halation=clamp(bloom.rgb,0,.67).mul(mix(vec3(.107,.141,.11),vec3(.22,.121,.05),warm));
    const toe=vec3(.014,.022,.018).mul(smoothstep(0,.4,l).oneMinus());
    const developed=c.mul(tint).add(toe).add(halation).toVar();
    const high=smoothstep(.67,1,l).mul(smoothstep(-.06,.22,c.r.sub(c.b)));
    developed.assign(mix(developed,vec3(.997,.886,.7),high.mul(.23)));
    const center=u.sub(.5), v=dot(center,center);
    developed.mulAssign(float(1).sub(v.mul(v).mul(.64)));
    const cell=floor(u.div(ctx.X.PU.px)), frame=floor(clock.mul(18)).mul(7499);
    const grain=hash(dot(cell,vec2(1,4099)).add(frame).toUint()).sub(.5);
    const strength=smoothstep(.02,.15,l).mul(smoothstep(.52,.94,l).oneMinus());
    return vec4(sat(developed.add(grain.mul(strength.mul(.024).add(.006)))),1);
  })();
}

// 法線擾動沿表面的經緯，翻上牆的部分不會被世界的上下方向拉長。
function slope(n,coord,bump) {
  const pu=cross(dFdy(P),n), pv=cross(n,dFdx(P));
  const a=dFdx(coord), b=dFdy(coord);
  const t=pu.mul(a.x).add(pv.mul(b.x)).toVar(), b0=pu.mul(a.y).add(pv.mul(b.y)).toVar();
  const weight=float(1).div(max(max(dot(t,t),dot(b0,b0)),1e-12).sqrt());
  return normalize(n.sub(t.mul(bump.x).add(b0.mul(bump.y)).mul(weight)));
}

// 兩盞相隔一戶的燈。沿原步道還原光源高度和燈管方向，包含倒懸那一面。
// 有面積的燈源。以燈罩或燈管的視角加寬 GGX，高光跟視線一起移動。
function directSpecular(n,v,vector,radius,f0,rough) {
  const r2=dot(vector,vector).max(.0021);
  const l=normalize(vector.add(vec3(.0001))), h=normalize(l.add(v).add(vec3(.0001)));
  const nl=sat(dot(n,l)).toVar(), nv=sat(dot(n,v)).max(.025).toVar(), nh=sat(dot(n,h)).toVar();
  const a=rough.mul(rough).add(float(radius).div(r2.sqrt()).mul(.478)).clamp(.053,1).toVar();
  const a2=a.mul(a), base=nh.mul(nh).mul(a2.sub(1)).add(1);
  const d=a2.div(base.mul(base).mul(Math.PI));
  const c=nv.mul(nl.mul(nl).mul(a2.oneMinus()).add(a2).sqrt());
  const e=nl.mul(nv.mul(nv).mul(a2.oneMinus()).add(a2).sqrt());
  const g=float(.5).div(c.add(e).max(.007));
  const fresnel=mix(f0,vec3(1),pow(sat(dot(v,h)).oneMinus(),5));
  return fresnel.mul(d.mul(g).mul(nl).min(42)).div(r2.add(.23));
}

function corridor(n,light,clock) {
  const top=smoothstep(36,51,P.y), wall=smoothstep(68,76,P.z.negate())
    .mul(smoothstep(2,7,P.y)).mul(smoothstep(50,56,P.y).oneMinus()).toVar();
  const floorY=mix(P.y,float(H).sub(P.y),top);
  const height=mix(floorY,P.z.add(72+R),wall).toVar();
  const s=mix(mix(P.z.negate(),P.z.add(210),top),P.y.add(84-R),wall).toVar();
  const across=abs(P.x).toVar(), lane=mod(s,6).sub(3).toVar();
  const apt=floor(s.div(6)).toVar(), sign=step(0,P.x).mul(2).sub(1);
  const party=smoothstep(6.445,6.593,across).oneMinus().mul(smoothstep(2.738,2.97,abs(lane)).oneMinus());
  const side=mod(apt,2).mul(2).sub(1).mul(sign).toVar();
  const z3=smoothstep(131,140,s).mul(smoothstep(177,182,s).oneMinus()).toVar();
  const z4=smoothstep(176,181,s).toVar(), first=smoothstep(73,82,s).oneMinus();
  const frame=inside=>vec3(inside.x.mul(sign),mix(inside.y.mul(top.mul(-2).add(1)),inside.z,wall),
    mix(inside.z.mul(top.mul(2).sub(1)),inside.y,wall));
  const illuminate=(p,w,coef)=>{
    const r=frame(p).toVar();
    const angular=sat(dot(n,normalize(r.add(vec3(.001)))).mul(.77).add(.23));
    return angular.add(.063).mul(coef).div(dot(r,r).mul(w).add(.64));
  };
  const end=abs(lane).sub(.99).max(0);
  const z0=lane.negate().mul(end.div(abs(lane).add(.01)));
  const flicker=sin(clock.mul(5.6).add(apt.mul(4.8))).mul(.023)
    .sub(smoothstep(.926,.992,sin(clock.mul(.97).add(apt.mul(3.2)))).mul(.14)).add(.964);
  const circuit=light.mul(flicker).mul(sat(first.add(z4))).mul(side.mul(.37).add(.63));
  const bar=vec3(float(3.02).sub(across).sub(z4.mul(1.16)),float(3.51).sub(height),z0);
  const tube=illuminate(bar,.89,4.42)
    .mul(circuit).mul(smoothstep(3.44,4.48,height).oneMinus());
  const sewing=step(156,s).mul(step(s,162)).mul(step(P.x,-1)).toVar();
  const dinner=step(162,s).mul(step(s,168)).mul(step(1,P.x)).toVar();
  const custom=sewing.add(dinner);
  const window=vec3(float(6.13).sub(across),float(1.7).sub(height),lane.negate());
  const spill=illuminate(vec3(float(6.13).sub(across),float(1.7).sub(height),lane.negate()),.94,5.72)
    .mul(light).mul(mix(step(.49,fract(apt.mul(.387).add(side.mul(.285)))),float(1),z3));
  const apartment=illuminate(vec3(float(4.42).sub(across),float(1.21).sub(height),lane.negate().add(1.69)),1.7,5.52)
    .mul(light).mul(z3);
  const roomMask=smoothstep(3.24,4.3,height).oneMinus().mul(smoothstep(1.39,2.69,across));
  // 對街兩戶用各自的燈具位置。燈罩下半部比上半部透光。
  const downlight=(source,w)=>{
    const v=source.sub(P).toVar();
    const nd=sat(dot(n,normalize(v.add(.0001))).mul(.78).add(.22));
    return nd.add(.079).mul(w).div(dot(v,v).mul(1.21).add(.283));
  };
  const mealBulb=vec3(4.781,55.462,-44.66), machineBulb=vec3(-5.076,56.096,-51.854);
  const radio=downlight(vec3(-4.006,2.132,-14.487),3.28).mul(light).mul(step(P.x,-1.652)).mul(step(12,s)).mul(step(s,18));
  const supper=downlight(mealBulb,2.67).mul(dinner).mul(light);
  const tailor=downlight(machineBulb,1.117).mul(sewing).mul(light);
  const tungsten=downlight(vec3(-5.69,55.929,-53.215),1.218).mul(sewing).mul(light);
  const lamp=vec3(-3.47,18.1,-78.18).sub(P);
  const emergency=exp(length(lamp).mul(-1.47)).mul(8.93);
  const projectedH=height.add(float(6.278).sub(across).mul(.416));
  const slot=lane.sub(float(6.27).sub(across).mul(.407));
  const blinds=smoothstep(.056,.223,abs(fract(slot.mul(1.81)).sub(.5)));
  const ray=smoothstep(1.135,1.713,abs(slot)).oneMinus().mul(smoothstep(.434,.892,abs(projectedH.sub(1.73))).oneMinus());
  const frameMask=blinds.mul(ray).mul(.648).add(.352);
  const daylight=spill.mul(frameMask).mul(roomMask);
  const land=smoothstep(83,85,s).mul(smoothstep(126,128,s).oneMinus());
  const landing=mod(s.add(.333),12).sub(6);
  const backup=illuminate(vec3(float(2.218).sub(across),float(3.158).sub(height),landing.negate()),1.32,4.51)
    .mul(land).mul(light.mul(-.63).add(1)).mul(smoothstep(-.23,1.94,P.x));
  const cold=fluorescent.mul(tube.add(backup)).add(fluorescent.mul(tailor).mul(.431))
    .add(fluorescent.mul(daylight).mul(sewing).mul(1.047));
  const residents=spill.mul(.593).add(apartment.mul(.536)).mul(roomMask).mul(custom.mul(-.92).add(1));
  const cellar=step(abs(mod(apt,4).sub(1)),.1).mul(first).mul(step(0,P.x));
  const well=illuminate(vec3(float(4.766).sub(across),float(.44).sub(height),lane.add(.696).negate()),1.61,5.27);
  const gold=amber.mul(residents.add(emergency).add(radio).add(supper).add(tungsten).add(daylight.mul(.493).mul(dinner)).add(tailor.mul(.619))
    .add(well.mul(cellar).mul(light).mul(smoothstep(.06,1,across))));
  const direct=mix(mix(frame(window),mealBulb.sub(P),dinner),machineBulb.sub(P),sewing);
  const specDir=mix(direct,lamp,wall);
  const edge=abs(lane).toVar();
  const enclosure=smoothstep(1.94,3.12,across).mul(smoothstep(7.41,9.84,across).oneMinus())
    .mul(smoothstep(3.24,4.19,height).oneMinus()).mul(smoothstep(-.62,0,height));
  const reveal=smoothstep(2.33,3.02,edge).mul(enclosure);
  const occlusion=height.mul(4.61).negate().min(0).exp().mul(.47).add(reveal.mul(.24));
  return {cold:cold.mul(party),gold:gold.mul(party),height,s,z3,z4,enclosure,occlusion,lane,bar:frame(bar),circuit,specDir,sewing,
    specPower:mix(light.mul(roomMask),float(1.4),wall).mul(party)};
}

// 積水的平面反射。只畫目前這段直街的近戶，直接借它們的網格和材質，門扇和縮下去的牆也會跟著動。
// 兩段彎道無法共用一面鏡，交界處逐漸換回沿弧長投影的窗影。
function puddles(ctx,scene) {
  const source=[];
  const add=mesh=>{source.push(mesh);return mesh;};
  if(ctx.Q<2)return {add,dispose(){}};
  const target=new THREE.RenderTarget(4,4,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipMapLinearFilter});
  target.texture.name='近戶的水中倒影';
  const mirror=new THREE.PerspectiveCamera(), set=new THREE.Scene();
  const pos=V(), normal=V(), axis=V(-1,1,1), plane=new THREE.Plane();
  const clip=new THREE.Vector4(), q=new THREE.Vector4(), frustum=new THREE.Frustum(), view=new THREE.Matrix4();
  const center=V(), use=uniform(0), eq=uniform(new THREE.Vector4());
  const draws=new Map(), pool=[], lenses=[], centerGlass=uniform(V()), silverUse=uniform(0);
  const silver=new THREE.RenderTarget(4,4,{type:THREE.HalfFloatType});
  silver.texture.name='梳妝鏡';
  const axisCol=V(), wanted=V();
  const S=ctx.KIT.smooth;
  set.background=new THREE.Color(0x2b3b34);
  mirror.matrixAutoUpdate=false;
  function capture(renderer,camera,rt,dst,isStreet) {
    const lift=plane.distanceToPoint(pos);
    // 鏡頭的位置和三軸都以目前平面反射，再反轉水平軸，保留右手座標與面朝向。
    const m=mirror.matrix.copy(camera.matrixWorld).scale(axis);
    for(let j=0;j<3;j++)axisCol.setFromMatrixColumn(m,j).reflect(normal).toArray(m.elements,4*j);
    m.setPosition(axisCol.copy(pos).addScaledVector(normal,-2*lift));
    mirror.coordinateSystem=camera.coordinateSystem;
    mirror.near=camera.near;mirror.far=camera.far;
    mirror.matrixWorldNeedsUpdate=true;
    mirror.updateMatrixWorld(true);
    // 把近裁面轉到反射面，避免把樓板背面或牆後的家具畫進來。
    plane.applyMatrix4(mirror.matrixWorldInverse);
    clip.set(...plane.normal,plane.constant);
    const p=mirror.projectionMatrix.copy(camera.projectionMatrix), e=p.elements;
    e[8]*=-1;
    q.set((Math.sign(clip.x)+e[8])/e[0],(Math.sign(clip.y)+e[9])/e[5],-1,(1+e[10])/e[14]);
    const gpu=renderer.coordinateSystem===THREE.WebGPUCoordinateSystem;
    clip.multiplyScalar((gpu?1:2)/clip.dot(q));
    e[2]=clip.x;e[6]=clip.y;e[10]=clip.z+(gpu?0:1);e[14]=clip.w;
    mirror.projectionMatrixInverse.copy(p).invert();
    frustum.setFromProjectionMatrix(view.multiplyMatrices(p,mirror.matrixWorldInverse),mirror.coordinateSystem);
    pool.length=0;
    for(const mesh of source) {
      let visible=true;
      for(let parent=mesh;parent;parent=parent.parent)if(!parent.visible){visible=false;break;}
      if(!visible||!frustum.intersectsObject(mesh))continue;
      center.copy(mesh.geometry.boundingSphere.center).applyMatrix4(mesh.matrixWorld);
      const d=center.distanceToSquared(pos);
      if(d>23*23)continue;
      let pair=draws.get(mesh);
      if(!pair) {
        const copy=new THREE.Mesh(mesh.geometry,mesh.material);
        copy.matrixAutoUpdate=false;
        set.add(copy);pair={copy,mesh,d};
        draws.set(mesh,pair);
      }
      pair.d=d;pool.push(pair);
    }
    pool.sort((a,b)=>a.d-b.d);
    for(const {copy} of draws.values())copy.visible=false;
    let budget=isStreet?168000:70000;
    for(const {copy,mesh} of pool){
      const count=mesh.geometry.index.count/3;
      if(count>budget)continue;
      budget-=count;
      copy.matrix.copy(mesh.matrixWorld);copy.matrixWorldNeedsUpdate=true;copy.visible=true;
    }
    const scale=Math.min(isStreet?.417:.375,890/rt.width,550/rt.height);
    dst.setSize(Math.max(2,Math.round(rt.width*scale)),Math.max(2,Math.round(rt.height*scale)));
    const prior=renderer.getRenderTarget(), auto=renderer.autoClear;
    try {
      renderer.setRenderTarget(dst);renderer.autoClear=true;
      renderer.render(set,mirror);
    } finally {
      renderer.setRenderTarget(prior);renderer.autoClear=auto;
    }
  }
  scene.onBeforeRender=(renderer,_,camera,rt)=>{
    use.value=0;silverUse.value=0;
    if(!rt?.depthTexture||rt.isWebGLCubeRenderTarget||!camera.isPerspectiveCamera)return;
    const {y,z}=pos.setFromMatrixPosition(camera.matrixWorld);
    const onWall=z<-72 && y>R && y<H-R;
    const along=onWall?Math.min(y-R,H-R-y):z+72;
    normal.set(0,onWall?0:y>H/2?-1:1,onWall?1:0);
    plane.set(normal,onWall?72+R:y>H/2?H:0);
    const lift=plane.distanceToPoint(pos);
    if(along>.1 && lift>.12 && lift<5.4) {
      use.value=S(.12,.55,lift)*(1-S(3.2,5.4,lift))*S(.1,4,along);
      eq.value.set(...normal,plane.constant);
      capture(renderer,camera,rt,target,true);
    }
    if(y<H-6)return;
    let nearest=7.65;
    frustum.setFromProjectionMatrix(view.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse),camera.coordinateSystem);
    for(const mesh of lenses){
      if(!frustum.intersectsObject(mesh)||mesh.matrixWorld.elements[5]>-.51)continue;
      center.copy(mesh.geometry.boundingSphere.center).applyMatrix4(mesh.matrixWorld);
      const d=center.distanceTo(pos);
      if(d>nearest)continue;
      wanted.set(0,0,1).transformDirection(mesh.matrixWorld);
      if(wanted.dot(axisCol.copy(pos).sub(center))<.09)continue;
      centerGlass.value.copy(center);normal.copy(wanted);
      nearest=d;
    }
    if(nearest<7.65){
      plane.setFromNormalAndCoplanarPoint(normal,centerGlass.value);
      silverUse.value=1-S(5.71,7.65,nearest);
      capture(renderer,camera,rt,silver,false);
    }
  };
  return {add,use,eq,target,silver,lenses,centerGlass,silverUse,dispose(){
    target.dispose();silver.dispose();set.clear();draws.clear();source.length=lenses.length=0;
  }};
}

// 取壁紙圖集裡的一個對花週期。只把這一款交給出發地，接縫不會取到隔壁房間的花紋。
function wallpaper(ctx, paper) {
  const skin={color:0xd9cba6,rough:.574,metal:0,map:null,normal:null};
  if(!paper.image) return skin;
  const c=document.createElement('canvas'), size=ctx.Q?384:192;
  c.width=c.height=size;
  const g=c.getContext('2d'), half=paper.image.width/2;
  g.drawImage(paper.image,half,half,half,half,0,0,size,size);
  const map=new THREE.CanvasTexture(c);
  map.colorSpace=THREE.SRGBColorSpace;
  map.flipY=false;
  const ink=g.getImageData(0,0,size,size).data, pixels=new Uint8Array(4*size*size);
  const relief=(x,y)=>ink[4*((x+size)%size+((y+size)%size)*size)+1];
  for(let j=0;j<size;j++) for(let i=0;i<size;i++) {
    const n=4*(j*size+i);
    pixels[n]=128+.149*(relief(i-1,j)-relief(i+1,j));
    pixels[n+1]=128+.149*(relief(i,j-1)-relief(i,j+1));
    pixels[n+2]=pixels[n+3]=255;
  }
  const normal=new THREE.DataTexture(pixels,size,size);
  for(const t of [map,normal]) {
    t.wrapS=t.wrapT=THREE.RepeatWrapping;
    t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;
    t.needsUpdate=true;ctx.own.push(t);
  }
  return {...skin,map,normal};
}

export async function materials(ctx, scene) {
  // 半解析度遮蔽剛好讀到兩個深度像素的邊界，平面會出現等距橫紋。往相鄰像素內走千分之一。
  // 只在本站 HDR 主畫面之後使用。下一次 render 會用當下的解析度重新設定 px。
  const depthPitch=renderer=>{
    const rt=renderer.getRenderTarget();
    if(ctx.Q>0 && rt?.depthTexture && !rt.isWebGLCubeRenderTarget)
      ctx.X.PU.px.value.set(1.001/rt.width,1.001/rt.height);
  };
  scene.onAfterRender=depthPitch;
  const repeat={wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,anisotropy:4};
  const [patina,paper,windowMap,bounce]=await Promise.all(maps
    .map(name=>ctx.img(name+'.jpg',name==='bounce'?{}:repeat)));
  preload.length=0;
  const light=uniform(1),up=uniform(V(0,1,0)),clock=uniform(0),shut=uniform(0),change=uniform(V(0,0,0));
  // 同一片濕空氣照亮天際和遠樓。兩股風的速度與高度不同，細霧沿大霧團的邊緣捲起。
  const vapour=Fn(([p,t])=>{
    const wind=vec2(t.mul(.0241),t.mul(-.016));
    const main=ctx.X.nz3(p.add(wind),3).toVar();
    const rim=ctx.X.nz3(p.mul(3.17).add(main.xy.mul(.213)).sub(wind.mul(.62)),2).toVar();
    const wisp=ctx.X.nz3(p.mul(9.48).sub(rim.yx.mul(.125)).add(wind.mul(2.27)),1).b;
    return smoothstep(-.637,.731,main.r.mul(.928).add(rim.g.mul(.416)).add(wisp.mul(.174)));
  });
  const sky=Fn(([d])=>{
    const q=vec2(d.x.add(d.y.mul(.258)).sub(d.z.mul(.336)),d.y.add(d.z.mul(.551)));
    const veil=vapour(q.mul(2.37).add(cameraPosition.xz.mul(.0064)),clock).toVar();
    const well=exp(abs(d.x.add(d.z.mul(.285)).add(d.y.mul(.132))).mul(-3.75));
    const back=mix(well,smoothstep(.37,.956,abs(d.x)).mul(.47),smoothstep(-.8,.31,d.z));
    const edge=sin(d.y.mul(4.35).sub(d.x.mul(2.61)).add(clock.mul(.056))).mul(.12);
    const lightwell=back.mul(.67).add(edge).add(veil.mul(.56)).clamp(.035,1.08);
    return mix(vec3(.041,.079,.063),vec3(.488,.628,.482),lightwell)
      .mul(veil.mul(.381).add(.728)).mul(light.mul(.71).add(.29));
  });
  // 在路面局部座標取樣。每條視線積到第一個不透明表面，雨遮、鐵窗、家具和欄杆會擋住霧光。
  // 窗框用投影的方式截出光束。短距離內只對天空下的巷道與戶內積分。
  const steps=ctx.Q>0?25:9, sampleCount=uniform(steps,'int');
  const scatter=Fn(([eye,distance])=>{
    const accum=vec3(0).toVar(), wind=clock.mul(.031);
    const origin=cameraPosition;
    const top=smoothstep(36,51,origin.y);
    const wall=smoothstep(72,78,origin.z.negate()).mul(smoothstep(1.2,6,origin.y))
      .mul(smoothstep(51,56,origin.y).oneMinus());
    const pos=vec3(origin.x,mix(mix(origin.y,float(H).sub(origin.y),top),origin.z.add(72+R),wall),
      mix(mix(origin.z.negate(),origin.z.add(210),top),origin.y.add(84-R),wall)).toVar();
    const dir=vec3(eye.x,mix(eye.y.mul(top.mul(-2).add(1)),eye.z,wall),
      mix(eye.z.mul(top.mul(2).sub(1)),eye.y,wall)).toVar();
    const jitter=fract(fract(dot(screenUV.div(ctx.X.PU.px),vec2(.06711056,.00583715))).mul(52.982).add(fract(ctx.X.PU.fr.mul(.618034)))).toVar();
    const stride=min(distance,15.27).div(steps).toVar();
    If(abs(pos.x).lessThan(7.4).and(abs(pos.y).lessThan(10.7)),()=>{
      Loop({start:int(0),end:sampleCount,type:'int'},({i})=>{
        const run=stride.mul(float(i).add(jitter));
        const p=pos.add(dir.mul(run)).toVar(), x=abs(p.x), s=p.z, h=p.y;
        const apt=floor(s.div(6)), lane=mod(s,6).sub(3);
        const coldEnd=smoothstep(177,182,s), market=smoothstep(71,83,s).oneMinus();
        const flats=step(138,s).mul(step(s,180));
        const opposed=step(0,p.x).mul(2).sub(1).mul(mod(apt,2).mul(-2).add(1));
        const clocked=fract(apt.mul(.411).add(opposed.mul(.238)));
        const sample=ctx.X.nz3(vec2(p.x.add(h.mul(.85)),s.mul(.61).sub(h.mul(.56))).mul(.334)
          .add(vec2(wind.mul(1.37),wind.negate())),2).toVar();
        const haze=smoothstep(-.446,.517,sample.x.add(sample.y.mul(.711))).mul(.921).add(.143).toVar();
        const pool=exp(h.max(0).mul(-2.45)).mul(smoothstep(-.21,.1,h))
          .mul(smoothstep(2.4,4.7,x).oneMinus()).mul(haze);
        const dx=x.sub(mix(float(3.37),float(1.84),coldEnd)).toVar();
        const dy=h.sub(3.48), ds=abs(lane.add(.27)).sub(.806).max(0);
        const r2=dx.mul(dx).add(dy.mul(dy)).add(ds.mul(ds)).toVar();
        const halo=float(.076).div(r2.add(.093)).mul(smoothstep(3.5,4,h).oneMinus());
        const shaft=exp(pow(abs(dx.add(h.sub(3.48).mul(.34))),2).add(ds.mul(ds)).mul(-2.361)).mul(smoothstep(3.14,3.7,h).oneMinus())
          .mul(smoothstep(.21,2.4,h)).mul(.179);
        const tube=halo.add(shaft).mul(max(market,coldEnd)).mul(opposed.mul(.281).add(.651));
        const paneDistance=mix(float(6.24),float(2.41),coldEnd).sub(x).toVar();
        const coldGlass=step(156,s).mul(step(s,162)).mul(step(p.x,-.25));
        const slope=mix(opposed.mul(.433).add(.138),float(-.499),coldGlass);
        const u=lane.add(slope.mul(paneDistance)).add(market.mul(.32)).toVar();
        const v=h.add(paneDistance.mul(mix(float(.289),float(.416),coldGlass))).sub(mix(float(1.7),float(1.92),coldEnd));
        const mask=smoothstep(.862,1.133,abs(u)).oneMinus().mul(smoothstep(.523,.75,abs(v)).oneMinus());
        const post=smoothstep(.079,.203,abs(fract(u.mul(1.81)).sub(.5)));
        const opening=mask.mul(post.mul(.966).add(.034)).mul(smoothstep(.025,.096,abs(v.sub(.314))));
        const decay=exp(paneDistance.max(0).mul(-.314)).mul(smoothstep(-.17,.08,paneDistance));
        const inside=step(.41,clocked).max(flats).max(step(apt,.1));
        const doorway=exp(abs(u).mul(-10)).mul(smoothstep(2.382,2.559,h).oneMinus()).mul(coldEnd);
        // 合頁旁的三角亮區沿門後的燈斜投，光錐和地上的照明取同一方向。
        const leaf=abs(lane.sub(x.sub(2.056).mul(.262)).sub(1.058));
        const doorDust=smoothstep(.049,.658,leaf).oneMinus().mul(step(.5,abs(mod(apt,3).sub(1))))
          .mul(coldEnd).mul(smoothstep(1.37,3.38,x)).mul(smoothstep(3.16,4.67,x).oneMinus())
          .mul(smoothstep(.134,1.31,h).oneMinus()).mul(.127);
        const lampSide=mix(step(.2,mod(apt.add(2),3)),step(mod(apt,3),.1),step(opposed,0));
        const slices=opening.mul(mix(inside,lampSide.mul(.36),coldEnd)).add(doorway.mul(2.37));
        const pane=slices.mul(decay).mul(.311).mul(smoothstep(5,8,x).oneMinus().mul(.363).add(.637));
        // 巷口的紅簾只拉開了一半。拱形縫隙、玻璃橫檔和直欞把光錐裁成斜束。
        const laneLight=step(0,s).mul(step(s,5.48)).mul(step(p.x,-.83));
        const flare=u.mul(.931).add(v.mul(.316));
        const curtain=smoothstep(.61,.97,abs(flare)).oneMinus();
        const mullion=smoothstep(.048,.141,abs(fract(flare.mul(1.43)).sub(.5)));
        const cone=opening.mul(curtain).mul(mullion).mul(decay).mul(laneLight).mul(1.362);
        const steam=ctx.X.nz3(vec2(s.mul(.638).add(p.x.mul(.887)),h.mul(1.23).add(s.mul(.366)))
          .add(vec2(wind.mul(.49),wind.mul(-1.73))),3).b.mul(.614).add(.521).clamp(.17,1.028);
        const billow=smoothstep(.219,.863,steam.add(sample.z.mul(.408))).toVar();
        const moist=haze.mul(1.287).add(.206).mul(billow.mul(.937).add(.128));
        const mist=moist.mul(light);
        const desk=p.sub(vec3(-3.47,1.459,94.461));
        const lastLamp=exp(dot(desk,desk).mul(-1.956)).mul(moist).mul(.339);
        const windowLight=mix(amber,vec3(.519,.921,.789),coldGlass);
        const cell=smoothstep(2.46,2.791,abs(lane)).oneMinus();
        const roomGate=smoothstep(2.3,3.02,x).mul(cell.oneMinus()).oneMinus();
        const glow=fluorescent.mul(tube).add(windowLight.mul(pane.add(cone).add(doorDust))).mul(mist).mul(roomGate);
        const outside=smoothstep(83,86,s).mul(smoothstep(126,128,s).oneMinus());
        const cellLamp=vec3(p.x.sub(2.218),h.sub(3.158),mod(s.add(.333),12).sub(6)).toVar();
        const emergency=fluorescent.mul(float(.145).div(dot(cellLamp,cellLamp).add(.191)))
          .mul(outside).mul(steam).mul(light.mul(-.65).add(1));
        // 冷天光穿過橢圓氣窗。四周花瓣分割霧裡的亮部，前兩段扶手先截住視線。
        const dep=float(221.397).sub(s);
        const aperture=vec2(p.x.sub(dep.mul(.218)),h.sub(12.24).add(dep.mul(1.483)).mul(.533));
        const oc=dot(aperture,aperture).toVar();
        const arc=smoothstep(.673,1.421,oc).oneMinus().mul(smoothstep(-.34,.48,dep))
          .mul(smoothstep(4.01,6.26,dep).oneMinus());
        const bars=smoothstep(.021,.116,abs(fract(aperture.x.mul(2.13)).sub(.5)));
        const radial=mix(vec3(.411,.759,.549),vec3(1,.567,.247),smoothstep(.106,.23,oc).oneMinus());
        const well=radial.mul(arc).mul(bars.mul(.079).add(.027)).mul(moist);
        const highFog=exp(abs(h.sub(.66)).mul(-1.28)).mul(haze).mul(steam)
          .mul(smoothstep(2.01,3.21,x).oneMinus()).mul(smoothstep(1.7,5.1,run));
        const low=skylight.mul(pool.add(highFog.mul(billow).mul(1.37))).mul(light.mul(.053).add(.023));
        const dust=skylight.mul(haze).mul(.0011);
        accum.addAssign(glow.add(well).add(emergency).add(amber.mul(lastLamp)).add(low).add(dust).mul(stride).mul(exp(run.mul(-.105))));
      });
    });
    return accum;
  });
  // 近端的水汽由排水口和光錐補。街心移動的霧與遠處天光用不同的透射率。
  const distanceFog=(color,beams=true)=>{
    const r=P.sub(cameraPosition),d=max(.001,length(r)).toVar(),ray=r.div(d);
    const push=sin(change.z.mul(Math.PI)).add(shut.mul(1.362)),wind=clock.mul(.039);
    const center=cameraPosition.add(ray.mul(min(d.mul(.508),26))).toVar();
    const bank=vec2(center.x.add(center.y.mul(.72)),center.z.sub(center.y.mul(.26)))
      .add(vec2(wind,wind.mul(-1.8))).mul(.032);
    const a=ctx.X.nz3(bank.mul(2.13).add(vec2(push.mul(.213),wind.mul(.021))),2).toVar();
    const b=ctx.X.nz3(bank.mul(5.361).add(a.yz.mul(.143)).sub(wind.mul(.15)),3).toVar();
    const scud=ctx.X.nz3(bank.mul(15.97).add(b.xy.mul(.245)).add(vec2(.07,wind.mul(.267))),2).b;
    const density=smoothstep(-.436,.611,a.r.mul(.847).add(b.g.mul(.459)).add(scud.mul(.236))).toVar();
    const middle=d.sub(4.1).max(0);
    const thicket=exp(abs(P.x).mul(-.20)).mul(smoothstep(4.6,15.5,d));
    const depth=middle.mul(.0111).add(middle.mul(middle).mul(.000148)).mul(density.mul(.958).add(.438))
      .add(thicket.mul(.963).mul(density)).add(d.mul(.00426));
    const trans=exp(depth.negate()).mul(.989).add(.011).toVar();
    // 由上城兩排屋頂間的光井向下。近端仍照出鐵窗，到了外街只讀到側光和剪影。
    const far=smoothstep(21,172,d);
    const occlusion=smoothstep(43,86,d).mul(smoothstep(95,176,d).oneMinus());
    const shaded=ctx.X.nz3(vec2(P.z.add(P.y.mul(.47)),P.x.sub(P.y.mul(.19))).mul(.0183)
      .add(vec2(wind.mul(.043),wind.mul(-.105))),2).g;
    const silhouette=occlusion.mul(shaded.mul(.414).add(.542));
    const shaftX=ray.x.add(ray.z.mul(.263)).add(ray.y.mul(.33));
    const shaft=exp(abs(shaftX.sub(.144)).mul(-14)).mul(.866)
      .add(exp(abs(shaftX.sub(.278)).mul(-23)).mul(.484)).mul(smoothstep(.04,.82,ray.z.negate()));
    const well=shaft.mul(smoothstep(12,64,d)).mul(a.g.mul(.4).add(.871)).mul(density.mul(.416).add(.255));
    const back=sky(ray).mul(far.mul(.613).add(.369));
    const undertone=mix(vec3(.026,.048,.036),vec3(.073,.118,.083),sat(ray.y.mul(.586).add(.54)));
    const layers=mix(undertone,back,far).mul(silhouette.mul(-.846).add(1));
    const edge=exp(abs(P.y.sub(28).sub(b.r.mul(6))).mul(-.057)).mul(smoothstep(26,84,d));
    const veil=layers.mul(density.mul(.756).add(.591)).mul(light.mul(.422).add(.578))
      .add(skylight.mul(well.mul(.133).add(edge.mul(density).mul(.067))).mul(light));
    const bright=smoothstep(.61,1.91,dot(color,vec3(.37,.55,.08)));
    const lamp=bright.mul(exp(d.mul(-.0103))).mul(smoothstep(73,177,d).mul(-.848).add(.939));
    const result=mix(veil,clamp(color,0,32),mix(trans,float(1),lamp));
    return beams ? result.add(scatter(ray,d)) : result;
  };
  const fog=Fn(([color])=>distanceFog(color));
  const sun=Fn(([n])=>{
    const a=dot(n,normalize(vec3(-.63,.72,.29))).max(0);
    const b=dot(n,normalize(vec3(.33,-.49,-.78))).max(0);
    return skylight.mul(a.mul(.96).add(.23)).add(vec3(.65,.71,.50).mul(b.mul(.75)));
  });
  const env=Fn(([d,r])=>{
    const seam=abs(d.x.add(d.z.mul(.43)).add(d.y.mul(.27))).toVar();
    const strip=exp(seam.mul(-12).div(r.add(.27)));
    const ledge=exp(abs(d.z.add(.48)).mul(-18).div(r.add(.3)));
    const line=exp(abs(d.y.add(.514).sub(d.x.mul(.32))).mul(-51));
    return skylight.mul(strip.mul(2.17).add(ledge.mul(1.18)).add(abs(d.y).mul(.196)).add(.023))
      .add(fluorescent.mul(line).mul(light).mul(1.925)).div(r.mul(1.8).add(.8));
  });
  // 封面每一件各有材質。用同一組遠霧，省去逐件編譯的積分迴圈，也讓近處小字少吃一層霧光。
  const proof=uniform(1);
  const W={proof,lamp:amber,up:()=>up,env,sun,fog:Fn(([c])=>{
    // 站上有些書衣的底色偏鈷藍。只調整藍墨的反射，文字、象牙色書頁和暖色照舊。
    const dye=c.b.sub(max(c.g,c.r)).max(0);
    const cover=c.add(vec3(.14,.349,-.913).mul(dye).mul(proof));
    return distanceFog(cover,false);
  })};
  const dome=new THREE.Mesh(new THREE.SphereGeometry(1250,24,12),basic({side:THREE.BackSide,depthWrite:false}));
  dome.material.colorNode=sky(normalize(positionLocal));dome.renderOrder=-10;dome.frustumCulled=false;scene.add(dome);
  const contact=basic({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1});
  contact.colorNode=vec3(.0009,.0014,.001);
  contact.opacityNode=pow(sat(float(1).sub(dot(uv(),uv()))),2).mul(attribute('coat','vec4').x);
  const finish=basic(); finish.contact=contact; finish.layers=[];
  if(!ctx.RM)finish.positionNode=Fn(()=>{
    const data=attribute('lm','vec2').y;
    const swing=sin(clock.mul(.673).add(modelWorldMatrix.element(3).z.mul(.491))
      .add(positionGeometry.y.mul(.968)).add(positionGeometry.x.mul(.278)));
    const drift=swing.mul(.624).add(sin(clock.mul(1.183).add(positionGeometry.y.mul(2.213))).mul(.287)).add(.327);
    const amount=step(1.51,data).mul(data.sub(2));
    return positionGeometry.add(vec3(0,amount.mul(abs(drift)).mul(.092),amount.mul(drift)));
  })();
  finish.colorNode=Fn(()=>{
    const paint=attribute('coat','vec4'), type=paint.w, tc=uv(), lm=attribute('lm','vec2');
    const kind=i=>is(type,i);
    const split=kind(28), painted=split.add(kind(1)), glass=kind(3).add(kind(32)), gauze=kind(22);
    const metal=kind(10).add(kind(11)), wood=kind(9), boards=kind(16), cloth=kind(6).add(kind(27));
    const printed=step(11.75,type).mul(step(type,15.25)).toVar();
    const specific=step(1.8,lm.x);
    const coords=mix(abs(lm).mul(vec2(1/3,.25)),lm.sub(vec2(2,0)),specific);
    const baked=texture(bounce,coords).rgb.toVar();
    const E=baked.mul(baked).mul(2), age=sat(lm.y.negate().add(.26));
    const tex=tc.mul(vec2(.262,.273)).add(paint.rg.mul(.48)).toVar();
    const mark=texture(patina,tex).rgb.toVar(),fine=texture(patina,tc.mul(1.138)).rgb.toVar();
    const washed=texture(patina,tex.mul(vec2(1.397,.46)).add(vec2(.236,clock.mul(.019)))).g.toVar();
    const wet=smoothstep(.497,.784,mark.g.mul(.64).add(washed.mul(.36))).toVar();
    const rain=smoothstep(.616,.821,washed).mul(wet);
    const island=mark.b.mul(.761).add(fine.r.mul(.244)).toVar();
    const scale=age.mul(.61).add(.327);
    const peel=smoothstep(.327,.363,island).oneMinus().mul(scale).mul(painted).toVar();
    const edgePaint=abs(island.sub(.351)).toVar();
    const blister=smoothstep(.002,.024,edgePaint).oneMinus().mul(scale).mul(painted);
    const scan=floor(P.y.mul(3.3)).mul(.00292).add(floor(P.z.mul(3.3)).mul(.00091))
      .add(floor(tc.y.mul(7)).mul(.0061)).add(P.x.mul(.00097)).add(.301);
    const address=sat(scan.add(mark.r.mul(.156)).add(fine.b.mul(.068))).toVar();
    const phase=smoothstep(-.019,.017,change.z.sub(address)).toVar();
    const period=mix(change.x,change.y,phase).toVar();
    const n0=normalize(normalWorld), height=mark.b.mul(.62).add(fine.b.mul(.21)).add(mark.g.mul(.17));
    const normalScale=painted.mul(.237).add(glass.mul(.19)).add(printed.mul(.237)).add(.057);
    const N=slope(n0,tex,vec2(fine.g.sub(.5).add(mark.g.sub(.5)),height.sub(.52)).mul(normalScale)).toVar();
    const v=view().toVar(), d=reflect(v.negate(),N).toVar(), F=pow(sat(dot(v,N).oneMinus()),5).toVar();
    const zone=corridor(N,light,clock);
    const level=tc.y.toVar(), wallTop=smoothstep(1.158,1.174,level);
    const line=smoothstep(.014,.028,abs(level.sub(1.158))).oneMinus();
    const old=vec3(.122,.173,.117), chalk=vec3(.466,.413,.295);
    const repaint=mix(paint.rgb,vec3(.126,.186,.13).add(paint.rgb.mul(.28)),step(.5,period));
    const redux=mix(repaint,vec3(.167,.163,.087).add(paint.rgb.mul(.39)),step(1.5,period));
    const skin=mix(paint.rgb,redux,painted);
    const upper=mix(vec3(.238,.319,.25),vec3(.594,.526,.38),sat(paint.r.mul(2).add(mark.r.mul(.18))));
    const divided=mix(skin.mul(.72).add(vec3(.01,.039,.027)),upper,wallTop).mul(line.mul(-.78).add(1));
    const base=mix(skin,divided,split).toVar();
    const stipple=texture(patina,tc.yx.mul(vec2(.83,.428))).b;
    const wear=mark.b.mul(.263).add(.759).mul(fine.g.mul(.142).add(.94)).mul(mark.r.mul(.42).add(.783)).mul(stipple.mul(.218).add(.886));
    const stain=smoothstep(.42,.763,mark.g).mul(mark.r.mul(-.626).add(.74)).mul(painted.mul(.68).add(.25));
    const rust=smoothstep(.67,.872,mark.g).mul(smoothstep(.38,.694,mark.r)).mul(painted);
    base.mulAssign(wear.mul(stain.mul(.73).oneMinus()));
    base.assign(mix(base,vec3(.245,.099,.039),rust.mul(.62)));
    // 較舊的兩道漆從翹起的邊緣露出。靠下緣的積水把鏽色帶出一道毛邊。
    const older=mix(vec3(.354,.229,.129),old,smoothstep(.291,.659,mark.r));
    base.assign(mix(base,mix(older,chalk,smoothstep(.66,.845,mark.r)),peel));
    base.mulAssign(float(1).add(blister.mul(smoothstep(.347,.359,island).mul(1.27).sub(.568))));
    // 同一面牆跨卷對花。泡皺往接縫集中，撕破後先見前一層紙。
    const seam=abs(fract(tc.x.div(.645)).sub(.5));
    const lifted=exp(seam.mul(-66)).mul(mark.g).toVar();
    const printUV=tc.add(vec2(wet.mul(.009).add(lifted.mul(.02)),fine.r.mul(.007))).toVar();
    const idx=type.sub(12).add(period).toVar();
    const paperColor=printInk(paper,printUV,idx);
    const tear=smoothstep(.73,.79,mark.r.add(fine.b.mul(.083))).mul(smoothstep(.06,.356,mark.g).oneMinus());
    const under=printInk(paper,printUV.add(.14),idx.add(1));
    const fade=smoothstep(.19,.77,mark.r).mul(.284);
    const print=mix(mix(paperColor,vec3(.52,.374,.205),fade.mul(.64)),under,tear)
      .mul(lifted.mul(-.58).add(1)).mul(wear).mul(paint.rgb);
    base.assign(mix(base,print,printed));
    const wash=exp(abs(address.sub(change.z)).mul(-116)).mul(printed.add(painted));
    base.assign(mix(base,old.mul(.78),wash));
    const textile=printInk(paper,tc.mul(2.46),float(3));
    base.assign(mix(base,textile.mul(paint.rgb).mul(1.61),kind(29)));
    base.assign(mix(base,mix(textile,vec3(.925,.729,.413),float(.24)),kind(31)));
    // 飯碗上的紅冠和兩片墨綠葉。車製件以弧長取樣。
    const motif=vec2(fract(tc.x.mul(6.43)).sub(.5),tc.y.mul(12.8).sub(.56)).toVar();
    const petal=smoothstep(.166,.191,length(motif.add(vec2(.098,-.047)))).oneMinus();
    const blade=smoothstep(.119,.146,length(vec2(motif.x.mul(.59),motif.y.add(.12).sub(motif.x.mul(.42))))).oneMinus();
    base.assign(mix(base,mix(mix(paint.rgb,vec3(.02,.12,.075),blade),vec3(.41,.057,.018),petal),kind(30)));
    // 木地板的板縫、木瘤與薄漆露底。扶手與門框另外按自己的長軸取紋理。
    const lumber=wood.add(boards);
    const across=tc.x.mul(5.58),plank=floor(across),joint=abs(fract(across).sub(.5));
    const lineY=tc.y.mul(.478).add(fract(sin(plank.mul(7.4)).mul(328.51)));
    const edge=smoothstep(.465,.499,joint).add(smoothstep(.493,.5,abs(fract(lineY).sub(.5)))).min(1);
    // 樹節把纖維推向兩側。細紋取自兩個尺度的刮痕，方向沿木料長邊。
    const knot=vec2(fract(tc.x.mul(1.469).add(.313)).sub(.5),
      fract(tc.y.mul(.619).add(.322)).sub(.5)).toVar();
    const burl=exp(dot(knot,knot).mul(-138)).toVar();
    const fiber=tc.x.add(mark.g.mul(.083)).add(knot.x.mul(burl).mul(1.073)).add(mark.r.mul(.061));
    const swale=texture(patina,vec2(fiber.mul(1.668),tc.y.mul(.274))).rgb.toVar();
    const grain=texture(patina,vec2(fiber.mul(6.331).add(swale.g.mul(.369)),tc.y.mul(.62))).g;
    const vein=mix(swale.g,grain,.418).mul(.629).add(.651);
    const knots=burl.mul(swale.r.mul(.487).add(.226));
    const varnish=vein.mul(swale.b.mul(.595).add(.568)).mul(mark.b.mul(.442).add(.732))
      .mul(knots.oneMinus()).mul(fine.r.mul(.157).add(.909));
    const rub=smoothstep(.687,.84,stipple.mul(.535).add(fine.g.mul(.525)));
    const hand=exp(abs(zone.height.sub(1.05)).mul(-4.54)).mul(zone.z4).mul(wood);
    const scratch=smoothstep(.808,.967,swale.r.mul(.537).add(fine.r.mul(.611))).mul(wood);
    const crown=fract(plank.mul(.34)).mul(.38).add(.78);
    base.assign(mix(base,paint.rgb.mul(varnish).mul(mix(float(1),edge.mul(-.807).add(1).mul(crown),boards))
      .add(vec3(.183,.102,.035).mul(smoothstep(.73,.849,fine.b)).mul(grain)),lumber));
    base.addAssign(vec3(.155,.061,.021).mul(rub.mul(hand).add(scratch.mul(.76))));
    const twill=sin(tc.x.mul(178).sub(tc.y.mul(173))).mul(.071);
    const weave=sin(tc.x.mul(517)).mul(sin(tc.y.mul(721))).mul(.194).add(.889).add(twill);
    base.assign(mix(base,paint.rgb.mul(weave).mul(wear),cloth.add(gauze)));
    const finishRough=clamp(float(.62).sub(wet.mul(.29)).sub(lumber.mul(.21)).sub(glass.mul(.354))
      .sub(metal.mul(.242)).sub(hand.mul(.172)).add(rub.mul(.11)).add(cloth.mul(.436)).add(printed.mul(.29)),.087,.97);
    const rough=mix(finishRough,clamp(finishRough,.35,.6),painted);
    const glint=env(d,rough).toVar();
    const cove=exp(abs(zone.height.sub(.13)).mul(-7.4)).mul(.45).add(exp(abs(zone.height.sub(3.87)).mul(-5)).mul(.31));
    const room=zone.enclosure.toVar(), lightmap=mix(sun(N),skylight.mul(E.x.mul(3.97).add(.049)),step(.0001,abs(lm.x)).mul(specific.oneMinus()));
    const overhang=smoothstep(.03,.95,abs(n0.y)).mul(step(0,n0.y.negate())).mul(.39);
    const shade=room.mul(-.631).add(.824).mul(zone.z4.mul(-.29).add(1));
    const ambient=lightmap.mul(overhang.oneMinus()).mul(shade).mul(light.mul(.52).add(.48));
    const bulb=E.y.mul(step(lm.x,-.001)).mul(light);
    const soft=zone.cold.add(zone.gold).add(amber.mul(bulb).mul(.714)).toVar();
    const occlusion=clamp(float(1).sub(room.mul(zone.occlusion.add(cove))),.18,1);
    // 家具在場的十一戶。按燈路開關三個烘焙通道，桌燈和天光在停電時仍在。
    const cell=floor(coords.y.mul(4)).mul(3).add(floor(coords.x.mul(3))).toVar();
    const tailor=is(cell,2), safe=is(cell,5), ledger=is(cell,8);
    const arcade=is(cell,4).add(is(cell,7)).add(is(cell,9));
    const overcast=is(cell,7).add(ledger).add(is(cell,10)).add(is(cell,11));
    const lit=baked.mul(baked).mul(4).toVar();
    const cycle=mod(clock,24);
    const apartmentLights=float(1).sub(smoothstep(1,4,cycle).mul(smoothstep(14,17,cycle).oneMinus())
      .mul(zone.z3).mul(.98));
    const key=mix(amber,fluorescent,arcade).mul(lit.y).mul(arcade.mul(-.85).add(3.92))
      .mul(safe.add(light.mul(safe.oneMinus()))).mul(apartmentLights);
    const fill=mix(amber,fluorescent,tailor.add(overcast)).mul(lit.z).mul(light)
      .mul(tailor.mul(2.115).add(1.56)).mul(apartmentLights);
    const cool=skylight.mul(lit.x).mul(1.042).mul(light.mul(.46).add(.54));
    const indirect=cool.add(key).add(fill).add(vec3(.024,.034,.028)).toVar();
    const street=ambient.add(soft).add(vec3(.025,.036,.03)).mul(occlusion);
    const energy=mix(street,indirect.add(street.mul(.096)),specific);
    const c=base.mul(energy).toVar();
    const gloss=F.mul(.229).add(.027).add(wet.mul(.044)).add(metal.mul(.155)).add(glass.mul(.158));
    const alloy=mix(paint.rgb,vec3(.675,.366,.104),kind(10));
    const f0=mix(vec3(.036),alloy,metal.mul(.842));
    const reflection=glint.mul(gloss).mul(rough.oneMinus()).mul(peel.oneMinus()).mul(occlusion);
    c.addAssign(reflection.mul(mix(vec3(1),alloy,metal.mul(.839))));
    c.addAssign(mix(soft,indirect,specific).mul(gloss).mul(rough.oneMinus()).mul(.181));
    c.addAssign(alloy.mul(glint).mul(metal).mul(.44));
    const direct=directSpecular(N,v,zone.specDir,.208,f0,rough.max(.167));
    const tubes=directSpecular(N,v,zone.bar,.164,f0,rough.max(.206));
    const falloff=occlusion.mul(smoothstep(7,18,length(P.sub(cameraPosition))).oneMinus());
    c.addAssign(direct.mul(amber).mul(zone.specPower).mul(falloff).mul(1.748));
    c.addAssign(tubes.mul(fluorescent).mul(zone.circuit).mul(falloff).mul(1.774));
    // 外梯旁被拆走的房間。剩下的壁燈照著壁紙和木踢腳，透過樓板的地方維持暗面。
    const landing=P.sub(vec3(-6.34,27.457,-20.522));
    const lampHeight=mod(landing.y.add(1.557),3.12).sub(1.56);
    const reach=landing.x.mul(landing.x).add(landing.z.mul(landing.z)).add(lampHeight.mul(lampHeight));
    const remnant=exp(reach.mul(-.872)).mul(smoothstep(23.51,26.6,P.y))
      .mul(smoothstep(38.5,40,P.y).oneMinus()).mul(light);
    c.addAssign(amber.mul(remnant).mul(base).mul(2.713));
    // 天井的高窗，和門扇下方漏到地板的光。
    const threshold=abs(P.x).sub(2.056).toVar(), apt=floor(zone.s.div(6));
    const hinge=mod(apt,2).mul(-2).add(1).mul(P.x);
    const brightRoom=step(.5,abs(mod(apt,3).sub(1))).mul(zone.z4).mul(light).mul(step(0,hinge));
    const slit=exp(abs(zone.lane).mul(-4.8)).mul(exp(abs(threshold).mul(-1.7)))
      .mul(smoothstep(.23,1.224,zone.height).oneMinus());
    // 門檻向室內退一點，漆木地板上留一片逐漸散掉的燈光，近門緣有一段斜影。
    const gap=abs(zone.lane.sub(threshold.mul(.262)).sub(1.058));
    const cone=smoothstep(.196,1.341,gap).oneMinus().mul(smoothstep(-.287,.784,threshold))
      .mul(exp(abs(threshold.sub(1.414)).mul(-.727))).mul(exp(abs(zone.height).mul(-2.31)));
    const jamb=exp(abs(abs(zone.lane).sub(2.195)).mul(-3.57)).mul(exp(abs(threshold.sub(1.506)).mul(-1.09)))
      .mul(smoothstep(.3,2.21,zone.height).oneMinus());
    c.addAssign(amber.mul(brightRoom).mul(slit.mul(.89).add(cone.mul(6.927)).add(jamb.mul(2.38))).mul(base));
    const well=P.sub(vec3(-.61,H-4.169,9.21));
    c.addAssign(fluorescent.mul(exp(dot(well,well).mul(-.213))).mul(base).mul(1.219));
    // 門上銅件由門縫與樓道燈各自照亮，靠近邊緣處留下磨痕。
    const rose=P.sub(vec3(0,H-12.24,11.392));
    const fall=dot(rose,rose);
    const pool=exp(fall.mul(-.219));
    c.addAssign(vec3(.916,.629,.268).mul(pool).mul(base).mul(1.889));
    c.assign(mix(c,vec3(.687,1.19,.914).mul(fine.g.mul(.83).add(mark.b.mul(.73)).add(.611)).mul(light.mul(.641).add(.461)),kind(33)));
    c.assign(mix(c,amber.mul(4.871).mul(light.mul(.931).add(.112)),kind(34)));
    c.assign(mix(c,fluorescent.mul(light.mul(-2.41).add(4.97)),kind(35)));
    const brassFace=kind(10).mul(zone.z4).mul(stain.mul(.695).add(.243));
    c.addAssign(brassFace.mul(mix(fluorescent,amber,smoothstep(.12,.84,abs(zone.lane))))
      .mul(F.mul(.418).add(.088)).mul(light));
    const curve=smoothstep(.15,.62,abs(fract(tc.x.mul(11.3)).sub(.5))).mul(.189);
    const wriggle=wet.mul(rain).mul(.145);
    const pane=texture(windowMap,vec2(d.z.add(P.z.mul(.023)),d.y.add(P.y.mul(.034))).mul(.48).add(wriggle)).rgb;
    const lamp=sat(paint.r.mul(1.82).add(.13));
    const frosting=fine.b.mul(.42).add(.645).add(curve).add(wriggle);
    const dim=vec3(.012,.021,.016).add(glint.mul(.047));
    c.addAssign(glass.mul(pane.r.mul(.121).add(wriggle)).mul(skylight));
    const milked=mix(vec3(.956,.474,.179),vec3(.56,1,.812),kind(32));
    const bloom=mix(lamp.mul(2.489),fine.g.mul(.59).add(.797),kind(32));
    c.assign(mix(c,milked.mul(frosting).mul(bloom).mul(light).add(dim),kind(4).add(kind(32))));
    c.assign(mix(c,skylight.mul(frosting).mul(paint.rgb).mul(.937).add(dim),kind(8)));
    c.assign(mix(c,paint.rgb.mul(.693).add(skylight.mul(.056)),kind(5)));
    const tv=skylight.mul(sin(tc.y.mul(310)).mul(.038).add(.142)).mul(light)
      .mul(sin(tc.y.mul(9).sub(clock.mul(1.17))).mul(.18).add(.78));
    c.assign(mix(c,tv.add(glint.mul(.15)),kind(7)));
    const starter=sin(clock.mul(1.347).add(floor(zone.s.div(6)).mul(7.18)));
    const blink=smoothstep(.987,.999,starter).mul(sin(clock.mul(67)).mul(.5).add(.5));
    const start=sin(clock.mul(5.78).add(P.z.mul(.024))).mul(.022).add(.978).sub(blink.mul(.52));
    c.assign(mix(c,fluorescent.mul(light).mul(start).mul(5.61).add(dim),kind(17)));
    c.assign(mix(c,paint.rgb.mul(frosting).mul(.264).mul(light).add(dim).add(glint.mul(.186)),kind(18)));
    const planar=reflect(v.negate(),normalize(n0.add(vec3(fine.gb.sub(.5).mul(.023),0))));
    const facing=vec2(planar.z.mul(.497),planar.y.mul(.385)).add(vec2(.396,.21));
    const opposite=texture(windowMap,facing.mul(.388)).rgb;
    const silver=mix(vec3(.018,.043,.029),skylight.mul(.386),opposite.r)
      .add(opposite.g.mul(amber).mul(.379)).add(glint.mul(.082));
    c.assign(mix(c,silver.mul(mark.r.mul(.358).add(.72)),kind(19)));
    const source=kind(20).mul(light).add(kind(21));
    c.addAssign(amber.mul(source).mul(frosting).mul(paint.rgb).mul(3.69));
    const lace=abs(fract(tc.mul(vec2(10.6,8.5)).add(vec2(sin(tc.y.mul(27)).mul(.123),0))).sub(.5));
    const loop=abs(length(lace.mul(vec2(1.44,.93)).sub(vec2(.19,.149))).sub(.166));
    const scallop=smoothstep(.028,.064,loop).oneMinus();
    const stitch=abs(lace.y.sub(.452).add(lace.x.mul(lace.x).mul(.984)));
    const laceInk=max(scallop,smoothstep(.022,.07,stitch).oneMinus());
    const laceLight=mix(amber,fluorescent,zone.sewing).mul(light)
      .mul(laceInk.mul(-.91).add(1.342)).mul(frosting);
    c.assign(mix(c,laceLight.add(c.mul(laceInk).mul(.337)),gauze));
    const velvet=abs(n0.x).mul(.34).add(abs(n0.z).mul(.087)).add(.121);
    const nap=F.mul(.251).add(velvet).add(zone.z4.mul(.27));
    c.addAssign(mix(amber,skylight,zone.sewing).mul(kind(27)).mul(light).mul(paint.rgb).mul(nap));
    c.assign(mix(c,vec3(.0006,.0011,.00074),kind(24)));
    const face=normalize(P.sub(vec3(0,41.639,-70.037)).add(.001));
    const raking=dot(face,normalize(vec3(-.671,-.47,.421))).mul(.423).add(.814);
    c.addAssign(paint.rgb.mul(vec3(.979,.822,.597)).mul(raking).mul(kind(25)));
    const exposed=painted.mul(smoothstep(2.79,3.52,abs(P.x)).mul(-.848).add(1))
      .mul(abs(n0.y).mul(-.813).add(1));
    c.addAssign(skylight.mul(rain).mul(.118).mul(glass.add(exposed)));
    return fog(c);
  })();


  const tower=basic(); tower.contact=contact;
  tower.colorNode=Fn(()=>{
    const paint=attribute('coat','vec4'), lm=attribute('lm','vec2'), type=paint.w;
    const win=is(type,1).add(is(type,3)),giant=is(type,3);
    const tex=uv().div(vec2(3.25,3.0)).toVar();
    const f=texture(windowMap,tex.add(lm.y).mul(.125)).rgb.toVar();
    const stain=texture(patina,uv().mul(.125)).rgb.toVar();
    const N=normalize(normalWorld), d=reflect(view().negate(),N).toVar();
    const seed=dot(floor(tex),vec2(3.343,6.712)).add(lm.y.mul(.363)).add(paint.r.mul(53));
    const id=fract(sin(seed).mul(103.77)).toVar();
    const address=dot(floor(tex),vec2(1,112)).add(floor(lm.y.add(.5)));
    const awake=step(15.5,mod(address.mul(653).add(317),10304)).oneMinus();
    const lit=mix(step(.883,id),awake,giant);
    const shadow=mix(float(1),smoothstep(0,.92,lm.x).mul(.77).add(.23),win);
    const trim=mix(float(1),f.r.mul(f.r).add(.034),win);
    const rust=smoothstep(.71,.875,stain.g).mul(stain.r).mul(.56);
    const used=mix(paint.rgb,vec3(.221,.106,.052),rust).mul(stain.b.mul(.465).add(.741));
    const level=smoothstep(.318,.328,fract(tex.y));
    const tone=mix(used.mul(.667),used.mul(1.209).add(vec3(.064,.064,.04)),level);
    const c=mix(used,tone,win).mul(trim).mul(sun(N).mul(.915).add(.044)).mul(shadow).toVar();
    c.addAssign(env(d,float(.42)).mul(float(.009).add(win.mul(f.b).mul(.27))));
    const lamp=mix(fluorescent,amber,step(.953,id));
    c.addAssign(lamp.mul(light).mul(lit).mul(f.g).mul(win).mul(5.35));
    const dormer=is(type,4).add(is(type,5));
    const hatch=mix(vec3(1,.412,.116),vec3(.576,.895,.679),is(type,5));
    c.assign(mix(c,hatch.mul(stain.r.mul(1.762).add(1.496)).mul(light).add(.019),dormer));
    // 改寫時每層漆膜先出現陰影，然後由下往上換色。位置跟著樓身，沒有固定的亮線。
    const floorID=floor(tex.y);
    const front=change.z.sub(floorID.mul(.034).add(stain.r.mul(.111))
      .add(floor(tex.x.mul(4)).mul(.003)).add(.211).clamp(.033,.969));
    const color=mix(change.x,change.y,smoothstep(-.003,.004,front));
    const patinaColor=mix(vec3(1),vec3(1.28,1.065,.803),smoothstep(.3,1,color));
    const deep=mix(patinaColor,vec3(.61,.883,.706),smoothstep(1.45,1.5,color));
    c.mulAssign(mix(vec3(1),deep,win).mul(float(1).sub(exp(abs(front).mul(-142)).mul(win).mul(.559))));
    return fog(c);
  })();

  // 在道路弧長座標內，把水面的反射向量投到兩側立面。燈管與室內窗光各自有方向與長度。
  const puddle=puddles(ctx,scene), road=basic();
  if(puddle.silver) {
    const silver=basic();
    silver.colorNode=Fn(()=>{
      const dust=texture(patina,uv().mul(.712)).rgb.toVar();
      const ripple=dust.rg.sub(.5).mul(.008);
      const local=texture(puddle.silver.texture,screenUV.flipX().add(ripple)).rgb;
      const lit=puddle.silverUse.mul(smoothstep(.72,1.114,length(P.sub(puddle.centerGlass))).oneMinus());
      const loss=smoothstep(.293,.417,abs(uv().x)).mul(smoothstep(.327,.62,dust.g));
      const glass=mix(vec3(.081,.1,.075),local.mul(.89).add(skylight.mul(.024)),lit);
      return fog(mix(glass,vec3(.153,.089,.037),loss).mul(dust.r.mul(.197).add(.892)));
    })();
    finish.silver={silver,lenses:puddle.lenses};
  }
  road.colorNode=Fn(()=>{
    const x=uv().x,s=uv().y, v=view().toVar();
    const damp=texture(patina,uv().mul(vec2(.205,.115))).rgb.toVar();
    const grain=texture(patina,uv().mul(vec2(.692,1.92))).rgb.toVar();
    const wave=texture(patina,uv().mul(vec2(.51,.715)).add(vec2(.019,clock.mul(.018)))).rgb.toVar();
    const wet=smoothstep(.257,.712,damp.r.add(grain.r.mul(.126))).toVar();
    const cell=uv().mul(1.182), id=floor(cell);
    const seed=fract(sin(dot(id,vec2(3.821,7.147))).mul(175.749));
    const delta=fract(cell).sub(.5).add(vec2(seed,fract(seed.mul(43))).sub(.5).mul(.45));
    const age=fract(clock.mul(.737).add(seed)), front=length(delta).sub(age.mul(.477));
    const ring=sin(front.mul(86)).mul(exp(abs(front).mul(-23))).mul(wet)
      .mul(smoothstep(.12,.62,age).oneMinus()).mul(smoothstep(6,17,length(P.sub(cameraPosition))).oneMinus()).toVar();
    const disturbance=grain.gb.sub(.5).mul(wet.mul(-.175).add(.245)).add(wave.gr.sub(.5).mul(.14))
      .add(delta.mul(ring).mul(1.3)).add(damp.bg.sub(.5).mul(.127));
    const n=slope(normalize(normalWorld),uv(),disturbance).toVar();
    const d=reflect(v.negate(),n).toVar();
    const a=clamp(s.sub(72).mul(Math.PI/24),0,Math.PI/2).add(clamp(s.sub(126).mul(Math.PI/24),0,Math.PI/2));
    const h=d.y.mul(cos(a)).add(d.z.mul(sin(a))).toVar(),f=d.y.mul(sin(a)).sub(d.z.mul(cos(a))).toVar();
    const dir=step(0,d.x).mul(2).sub(1);
    const len=float(3.16).sub(x.mul(dir)).div(max(abs(d.x),.015)).toVar();
    const u=s.add(f.mul(len)).toVar(), y=h.mul(len).toVar();
    const sky=smoothstep(4.6,32,y).mul(.357).add(smoothstep(33,96,len).mul(.274));
    const windows=texture(windowMap,vec2(u,y).div(vec2(26,24))).rgb.toVar();
    const bay=mod(u,6).sub(3).toVar(),slot=floor(u.div(6));
    const season=mod(slot,2).mul(2).sub(1).mul(dir);
    const stop=abs(bay), radial=wet.mul(.83).add(.087);
    const strip=smoothstep(.078,.737,abs(y.sub(3.41))).oneMinus().mul(smoothstep(.8,1.34,stop).oneMinus());
    const tube=strip.mul(season.mul(.33).add(.67)).mul(3.502);
    const bar=abs(fract(bay.mul(1.45)).sub(.5));
    const pane=smoothstep(.917,1.68,stop).oneMinus().mul(smoothstep(.52,1.12,abs(y.sub(1.84))).oneMinus())
      .mul(smoothstep(.023,.119,bar).mul(.73).add(.23));
    const lit=smoothstep(.527,.641,fract(sin(slot.mul(4.13).add(dir.mul(1.27))).mul(13.457)));
    const litEnd=smoothstep(178,182,s).mul(smoothstep(206,219,s).oneMinus());
    const gold=amber.mul(pane).mul(lit.mul(.725).add(.275)).mul(litEnd.mul(-.856).add(1)).mul(2.154);
    const lampDistance=abs(s.sub(93.675));
    const emergency=amber.mul(exp(lampDistance.mul(-.41))).mul(pane).mul(step(d.x,0)).mul(1.13);
    const base=vec3(.043,.052,.041).mul(damp.b.mul(.898).add(.43)).mul(grain.b.mul(.611).add(.47));
    const opening=skylight.mul(sky.mul(.804)).add(skylight.mul(windows.r.mul(.137).add(windows.b.mul(.11))));
    const gloss=pow(sat(dot(v,n).oneMinus()),3).mul(.64).add(.31);
    const c=base.mul(light.mul(.515).add(.485)).mul(wet.mul(-.517).add(.89)).toVar();
    const below=exp(abs(y.sub(.393)).mul(-2.71)).mul(exp(abs(bay).mul(-9))).mul(litEnd);
    const inferred=opening.mul(.67).add(fluorescent.mul(tube).add(gold).add(amber.mul(below).mul(1.861)).mul(light)).add(emergency.mul(1.47));
    const image=inferred.toVar();
    if(puddle.target){
      const distance=length(P.sub(cameraPosition));
      const fade=smoothstep(8,18,distance).oneMinus().mul(puddle.use)
        .mul(smoothstep(.031,.3,abs(dot(puddle.eq.xyz,P).add(puddle.eq.w))).oneMinus());
      const offset=disturbance.mul(vec2(.075,.214)).mul(smoothstep(.019,3.67,distance).mul(.82).add(.45));
      const coords=screenUV.flipX().add(offset);
      const lod=wet.oneMinus().mul(2.53).add(.39);
      const reflected=texture(puddle.target.texture,coords.clamp(.002,.998)).level(lod).rgb.toVar();
      const border=smoothstep(.0,.091,min(min(coords.x,coords.y),min(coords.x.oneMinus(),coords.y.oneMinus())));
      const sharpen=clamp(reflected,0,5).mul(1.857).add(opening.mul(.123));
      image.assign(mix(inferred,sharpen,fade.mul(border).mul(.697)));
    }
    const beam=exp(abs(y.sub(2.72)).mul(-1.524)).mul(exp(abs(bay).mul(-1.31)));
    const diffuse=light.mul(beam).mul(litEnd.mul(-.63).add(1)).mul(.182);
    c.addAssign(image.add(mix(fluorescent,amber,lit).mul(diffuse)).mul(gloss).mul(radial));
    c.addAssign(skylight.mul(abs(ring)).mul(.146));
    const verge=smoothstep(1.66,2.46,abs(x));
    c.mulAssign(verge.mul(-.56).add(1));
    const end=smoothstep(191,215,s).mul(smoothstep(.08,.58,abs(d.x)).oneMinus());
    c.addAssign(fluorescent.mul(end).mul(wet).mul(.26));
    return fog(c);
  })();
  batch(finish); batch(tower);
  const openCase=uniform(0), film=negative(ctx,clock,openCase), last={};
  const grade=(tex,bloom)=>{last.frame=tex;return film(tex,bloom);};
  return {W,dome,vapour,skin:wallpaper(ctx,paper),finish,road,tower,puddle,light,up,clock,change,shut,windowMap,patina,paper,
    fog,env,depthPitch,grade,openCase,last,detail:ctx.Q>0};
}

