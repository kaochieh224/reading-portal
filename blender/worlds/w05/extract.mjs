// Node 24。從實際擺好的住戶匯出面、光照 UV 和遮光物，不另外維護一套替身模型。
// node extract.mjs <輸出.json> [three 所在專案的根目錄]
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {registerHooks,createRequire} from 'node:module';
const [out,modules=process.cwd()]=process.argv.slice(2);
if(!out)throw Error('請指定輸出檔');
const req=createRequire(resolve(modules,'package.json'));
registerHooks({resolve(s,c,next){
  if(s==='three/webgpu'||s==='three/tsl'||s==='three')
    return {url:pathToFileURL(req.resolve(s)).href,shortCircuit:true};
  return next(s,c);
}});
globalThis.Image=class {};
const root=new URL('../../../site/',import.meta.url);
const THREE=await import('three/webgpu');
const KIT=await import(new URL('worlds/kit.js',root));
const {build}=await import(new URL('worlds/w05/world.js',root));
const data=f=>JSON.parse(readFileSync(new URL(f,root),'utf8'));
const scenes=data('worlds/scenes.json').scenes.filter(s=>s.world===5), all=data('data.json');
const items=scenes.flatMap(scene=>scene.works.map(id=>({...all.find(o=>o.id===id),scene})));
const ctx={n:5,Q:2,COARSE:false,RM:false,items,scenes,KIT,
  U:{day:{value:0},sp:{value:new THREE.Vector4()}},img:async()=>new THREE.Texture(),
  objects:async()=>({pack:{},media:()=>new THREE.Group()})};
const world=await build(ctx),cam=new THREE.PerspectiveCamera();
const transparent=new Set([4,8,17,20,21,22,24,32]);
const v=new THREE.Vector3(), m=new THREE.Matrix4();
const round=x=>Math.round(x*1e6)/1e6;
function room(i,opposite){
  const slot=world.slots[i];
  cam.position.copy(slot.p);world.tick(21.63,cam,null,0);
  world.scene.updateMatrixWorld(true);
  const group=world.scene.getObjectByName(opposite?'對街 '+i:'住戶 '+slot.o.id);
  const inverse=group.matrixWorld.clone().invert();
  const ply={v:[],f:[],uv:[],cast:[]};
  const add=(g,mat)=>{
    const p=g.attributes.position,light=g.attributes.lm,tint=g.attributes.coat,ix=g.index.array;
    const first=ply.v.length;
    for(let j=0;j<p.count;j++){
      v.fromBufferAttribute(p,j).applyMatrix4(mat);
      ply.v.push([round(v.x),round(v.y),round(v.z)]);
      ply.uv.push([round(light.getX(j)-2),round(light.getY(j))]);
    }
    for(let j=0;j<ix.length;j+=3){
      const a=ix[j],b=ix[j+1],c=ix[j+2];
      if(transparent.has(tint.getW(a)))continue;
      const exposure=light.getX(a)>1.5 && light.getX(b)>1.5 && light.getX(c)>1.5;
      (exposure?ply.f:ply.cast).push([first+a,first+b,first+c]);
    }
  };
  group.traverseVisible(o=>{
    if(!o.isMesh||!o.material.depthWrite||!o.geometry.attributes.coat)return;
    const mat=inverse.clone().multiply(o.matrixWorld);
    if(o.instanceMatrix) {
      for(let j=0;j<o.geometry.instanceCount;j++){
        m.fromArray(o.instanceMatrix.array,j*16);
        add(o.geometry,m.premultiply(mat));
      }
    } else add(o.geometry,mat);
  });
  if(ply.f.length<8)throw Error('缺少光照 UV');
  console.log(i,opposite,ply.f.length,'receivers',ply.cast.length,'casters');
  return ply;
}
// 順序對應室內面板的圖格 1–11，左右兩側分屬同一個地址。
const rooms=[room(27,true),room(26,true),room(27,false),room(0,true),room(15,false),
  room(2,true),room(31,false),room(32,false),room(33,false),room(28,true),room(23,true)];
writeFileSync(out,JSON.stringify(rooms));
world.dispose();

