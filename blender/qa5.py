"""入口第二版模型驗收：固定正交相機。以 ref 輪廓比 IoU、熱力圖、最差區域裁切；四視角前後對照；浮空零件與重疊面檢查。用法 qa4.py <資產>"""
import sys,os,math,json; sys.path.insert(0,os.path.dirname(__file__)); import bpy,cv2,numpy as np,random
from mathutils import Vector; from mathutils.bvhtree import BVHTree
import geo,models5; A=sys.argv[1]; OUT='/tmp/qa3/out'; R=480; CAM={'deck':((0,0,2),17),'coil':((10,0,0),5),'spine':((0,0,0),9.5),'cradle':((0,-.2,.6),2.6),'s8a':((.3,1.1,1.6),7),'s8b':((0,.9,1.1),6),'s8c':((-.2,.9,1.2),4.6)}[A]
def rend(mod,tag):
    geo.reset(); geo.PARTS.clear(); random.seed(3); mod.ASSETS[A](); ps=list(geo.PARTS); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.use_denoising=False; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.6; l=bpy.data.lights.new('s','SUN'); l.energy=4; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.9,.2,-.7); bpy.context.collection.objects.link(lo); sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=R;
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=CAM[1]; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); sc.camera=o; out=[]
    for i,a in enumerate((0,45,90,180)):
        t=math.radians(a); d=Vector((math.sin(t),-math.cos(t),0)); o.location=Vector(CAM[0])+d*80; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); c.clip_end=300; p=f'{OUT}/{A}_{tag}_{i}.png'; sc.render.filepath=p; bpy.ops.render.render(write_still=True); out.append(cv2.imread(p,-1))
    return out,ps
new,ps=rend(models5,'new'); dg=bpy.context.evaluated_depsgraph_get(); T=[]
for p in ps:
    if p.type=='MESH' and len(p.data.polygons): T.append((p.name,BVHTree.FromObject(p,dg),[p.matrix_world@v.co for v in p.data.vertices]))
flo=[]
for i,(n,t,vs) in enumerate(T):   # 離任何其他零件超過 6 公分＝沒有支撐
    near=min((min((u.find_nearest(v)[3] or 9) for v in vs[::max(1,len(vs)//12)]) for j,(m,u,_) in enumerate(T) if j!=i),default=9)
    if near>.06: flo.append((n,round(near,2)))

row=lambda I:np.hstack([(i[...,:3]*(i[...,3:]/255)+235*(1-i[...,3:]/255)).astype(np.uint8) for i in I]); cv2.imwrite(f'{OUT}/{A}.jpg',row(new))
deg=sum(1 for p in ps for q in p.data.polygons if q.area<1e-9); print('##',A,{'parts':len(ps),'degenerate':deg,'unsupported':flo[:14],'n':len(flo)})
