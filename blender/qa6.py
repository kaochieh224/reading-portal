"""入口第二版模型驗收：固定正交相機。以 ref 輪廓比 IoU、熱力圖、最差區域裁切；四視角前後對照；浮空零件與重疊面檢查。用法 qa4.py <資產>"""
import sys,os,math,json; sys.path.insert(0,os.path.dirname(__file__)); import bpy,cv2,numpy as np,random
from mathutils import Vector; from mathutils.bvhtree import BVHTree
import geo,models4,models6; A=sys.argv[1]; OUT='/tmp/qa3/out'; R=480; CAM={'gate':((0,5,31),116),'shelf':((0,.1,1.2),13.5)}[A]
def rend(mod,tag):
    geo.reset(); geo.PARTS.clear(); random.seed(3); mod.ASSETS[A](); ps=list(geo.PARTS); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.use_denoising=False; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.6; l=bpy.data.lights.new('s','SUN'); l.energy=4; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.9,.2,-.7); bpy.context.collection.objects.link(lo); sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=R;
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=CAM[1]; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); sc.camera=o; out=[]
    for i,a in enumerate((0,45,90,180)):
        t=math.radians(a); d=Vector((math.sin(t),-math.cos(t),0)); o.location=Vector(CAM[0])+d*80; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); c.clip_end=300; p=f'{OUT}/{A}_{tag}_{i}.png'; sc.render.filepath=p; bpy.ops.render.render(write_still=True); out.append(cv2.imread(p,-1))
    return out,ps
new,ps=rend(models6,'new'); dg=bpy.context.evaluated_depsgraph_get(); T=[]
for p in ps:
    if p.type=='MESH' and len(p.data.polygons): T.append((p.name,BVHTree.FromObject(p,dg),[p.matrix_world@v.co for v in p.data.vertices]))
flo=[]; BB=np.array([(np.min(v,0),np.max(v,0)) for _,_,v in [(a,b,np.array(c)) for a,b,c in T]])
for i,(n,t,vs) in enumerate(T):   # 離任何其他零件超過 6 公分＝沒有支撐
    c=np.where((BB[:,0]<=BB[i,1]+.07).all(1)&(BB[:,1]>=BB[i,0]-.07).all(1))[0]; sv=vs[::max(1,len(vs)//12)]; near=9
    for j in c:
        if j==i: continue
        near=min(near,min((T[j][1].find_nearest(v)[3] or 9) for v in sv)); near=0 if T[j][1].overlap(t) else near
        if near<=.06: break
    if near>.06: flo.append((n,round(near,2)))
old,_=rend(models4,'old')
px=R/CAM[1]; cx,_,cz=CAM[0]; M=np.zeros((R,R),np.uint8); P=lambda pts:np.int32([[(R/2+(x-cx)*px)*16,(R/2-(z-cz)*px)*16] for x,z in pts]); fill=lambda pts,c=255:cv2.fillPoly(M,[P(pts)],c,cv2.LINE_AA,4)
if A=='gate': k=62/428; q=lambda x,y:((x-779)*k,(568-y)*k); fill([q(393,568),q(780,140),q(1165,568)]); fill([(-5.5,0),(0,8.2),(5.5,0)],0)
rep={'parts':len(ps),'unsupported':flo[:12]}; row=lambda I:np.hstack([(i[...,:3]*(i[...,3:]/255)+235*(1-i[...,3:]/255)).astype(np.uint8) for i in I]); S=[row(old),row(new)]
if A=='gate':
    def score(im): m=(im[...,3]>127); r=M>127; lo=int(R/2-(.9-cz)*px); m=m[:lo];r=r[:lo]; return round(float((m&r).sum()/(m|r).sum()),4),m,r
    a,_,_=score(old[0]); b,m,r=score(new[0]); rep['IoU_old'],rep['IoU_new']=a,b; h=np.full((R,R,3),245,np.uint8); h[:m.shape[0]][m&r]=(200,200,200); h[:m.shape[0]][m&~r]=(40,40,230); h[:m.shape[0]][~m&r]=(230,120,30); d=(m^r).astype(np.uint8); k2=cv2.boxFilter(d.astype(np.float32),-1,(60,60)); y,x=np.unravel_index(k2.argmax(),k2.shape); y0,x0=max(0,y-40),max(0,x-40); crop=cv2.resize(new[0][y0:y0+80,x0:x0+80,:3],(R,R),interpolation=cv2.INTER_CUBIC); S.append(np.hstack([h,crop,np.full((R,R*2,3),255,np.uint8)]))
cv2.imwrite(f'{OUT}/{A}.jpg',np.vstack(S)); json.dump(rep,open(f'{OUT}/{A}.json','w')); print('##',rep)
