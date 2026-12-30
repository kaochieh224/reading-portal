"""合併零件 → 移除看不到的面 → 展光照 UV → Cycles 烘焙（A 暖燈 / B 天光）→ 匯出 GLB。用法: bake.py <資產> <解析度> <samples>"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,bmesh,numpy as np,cv2,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
import geo,models,dn
A,RES,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); OUT='/tmp/bake'; os.makedirs(OUT,exist_ok=True); pi=math.pi
geo.reset(); random.seed(3); T=Matrix.Translation; RZ=lambda a:Matrix.Rotation(a,4,'Z')
def make(name,glass=True):
    geo.PARTS.clear(); models.ASSETS[name](); ps=list(geo.PARTS)
    def join(obs,nm):
        c=bpy.context; bpy.ops.object.select_all(action='DESELECT')
        for o in obs: o.select_set(True)
        c.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=c.object; o.name=nm
        bm=bmesh.new(); bm.from_mesh(o.data); hid=[i for i,m in enumerate(o.data.materials) if m.name=='hidden']
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in hid],context='FACES'); bm.to_mesh(o.data); bm.free(); return o
    g=[p for p in ps if 'glass' in p.name]; s=[p for p in ps if 'glass' not in p.name]
    return join(s,name),(join(g,name+'_glass') if g else None)
def inst(o,M):
    if o is None: return
    q=bpy.data.objects.new(o.name+'_i',o.data); q.matrix_world=M; bpy.context.collection.objects.link(q); return q
def area(M,sx,sy,e): l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; o=bpy.data.objects.new('a',l); o.matrix_world=M; bpy.context.collection.objects.link(o); return o
def point(p,r,e): l=bpy.data.lights.new('p','POINT'); l.shadow_soft_size=r; l.energy=e; o=bpy.data.objects.new('p',l); o.location=p; bpy.context.collection.objects.link(o); return o
def look(p,d): return T(p)@Vector(d).to_track_quat('-Z','Y').to_matrix().to_4x4()
tgt,gl=make(A); _mk=make
def make(name):  # 只當實例來源的零件移到遠處，否則會與烘焙對象重疊而擋光
    r=_mk(name)
    for o in r:
        if o: o.location=(0,0,-900)
    return r
LA=[];LB=[]; views=[]
flip=lambda k:T((0,6*k+6,0))@RZ(pi)  # 對側半開間
if A in('bay','pier','portal'):
    bay,_=(tgt,None) if A=='bay' else make('bay'); pr,_=(tgt,None) if A=='pier' else make('pier')
    ks=range(-2,3) if A!='portal' else range(-3,0)
    for k in ks:
        if not(A=='bay' and k==0): inst(bay,T((0,6*k,0)))
        inst(bay,flip(k))
        for y in((6*k,) if k<max(ks) else (6*k,6*k+6)):
            if not(A=='pier' and y==0): inst(pr,T((0,y,0)))
            inst(pr,T((0,y,0))@RZ(pi))
        for side in(0,1):
            for yy in(1.8,4.2):
                p=Vector((4.62,yy,5.25)); d=Vector((.42,0,-1)); M=look(p,d)@RZ(0); 
                a=area(T((0,6*k,0))@M if not side else flip(k)@M,.07,1.1,62); a.data.spread=2.5; LA.append(a)
            M=look((5.95,3,6.9),(-1,0,-.25)); LB.append(area(T((0,6*k,0))@M if not side else flip(k)@M,3.4,1.5,95))
        LA.append(point((0,6*k,7.68),.32,150)); LB.append(area(look((0,6*k+3,12.42),(0,0,-1)),2.0,5.9,420))
    if A=='portal': tgt.matrix_world=T((0,.3,0)); 
    for i in range(170): views.append((random.uniform(-2.2,2.2),random.uniform(-7,13) if A!='portal' else random.uniform(-14,6),random.choice([1,1,1,-1])*random.uniform(.6,8)))
elif A in('wedge','panel','door','zoe'):
    we,_=(tgt,None) if A=='wedge' else make('wedge'); pa,pg=(tgt,None) if A=='panel' else make('panel'); do,_=(tgt,None) if A=='door' else make('door')
    for k in range(20):
        a=2*pi*k/20
        if not(A=='wedge' and k==0): inst(we,RZ(a))
        o=do if k==(0 if A=='door' else 10) else pa
        if not(k==0 and A in('panel','door')): inst(o,RZ(a))
        if o is pa: LB.append(area(RZ(a)@look((12.9,0,2.72),(-1,0,0)),1.8,3.2,60))
        LA.append(area(RZ(a)@look((11.95,0,6.05),(-.45,0,1)),.3,3.2,75))
    LA.append(point((0,0,2.3),.35,700)); LB.append(area(look((0,0,13.3),(0,0,-1)),3.6,3.6,900))
    for i in range(170): a=random.uniform(0,2*pi); r=random.uniform(2.6 if A=='zoe' else .5,8); views.append((r*math.cos(a),r*math.sin(a),random.choice([1,1,-1])*random.uniform(.8,10)))
elif A=='facade':
    po,_=make('post')
    for s in(-1,1):
        for x,y in((3.6,-6.2),(9.2,-6.2)): inst(po,T((s*x,y,0))); LA.append(point((s*x,y-.0,4.03),.25,520))
        for x in(4.4,7.9): LA.append(area(look((s*x,.45,3.7),(0,-1,0)),1.6,4.4,50))
        for x in(4.4,7.9): LA.append(area(look((s*x,-.95,.36),(0,.35,1)),.5,.12,30))
    LA.append(area(look((0,1.7,3.2),(0,-1,-.1)),3.4,5.2,330)); LB.append(area(look((-26,-34,30),(26,34,-26)),14,14,26000))
    gd=geo.box('gnd',-60,60,-60,60,-.2,-.05,'dark',0)
    for i in range(170): views.append((random.uniform(-16,16),random.uniform(-26,-1.5),random.uniform(.4,14)))
    for i in range(20): views.append((random.uniform(-1.4,1.4),random.uniform(-.5,1.4),random.uniform(1,4)))
elif A in('pendant','post'):
    LA.append(point((0,0,4.03 if A=='post' else 0),.33,60)); LB.append(area(look((3,-4,12),(-3,4,-10)),6,6,900)); views=[(random.uniform(-6,6),random.uniform(-6,6),random.uniform(-6,6)) for _ in range(120)]
# 可見性剔除
dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; bpy.context.view_layer.update()
bm=bmesh.new(); bm.from_mesh(tgt.data); MW=tgt.matrix_world
bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])  # 凹多邊形的中心可能落在洞裡，先切三角再判斷可見性
n0=len(bm.faces); kill=[]
for f in bm.faces:
    c=f.calc_center_median(); vs=[v.co for v in f.verts]; pts=[c]+[c.lerp(v,.94) for v in vs]+[c.lerp((vs[i]+vs[i-1])/2,.9) for i in range(len(vs))]+[c.lerp(v,.5) for v in vs]; ok=False
    for p in pts:
        wp=MW@p+(MW.to_3x3()@f.normal)*.004
        for v in views:
            d=wp-Vector(v); L=d.length
            if d.dot(MW.to_3x3()@f.normal)>=0: continue
            h=sc.ray_cast(dg,Vector(v),d/L,distance=L-.006)
            if not h[0] or (h[4] and 'glass' in h[4].name): ok=True;break
        if ok: break
    if not ok: kill.append(f)
bmesh.ops.delete(bm,geom=kill,context='FACES'); bm.to_mesh(tgt.data); bm.free(); print('## cull',A,n0,'->',n0-len(kill))
# 光照 UV
bpy.ops.object.select_all(action='DESELECT'); tgt.select_set(True); bpy.context.view_layer.objects.active=tgt
while tgt.data.uv_layers: tgt.data.uv_layers.remove(tgt.data.uv_layers[0])
tgt.data.uv_layers.new(name='lm'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0.0,area_weight=.3); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=2.5/RES)
bpy.ops.object.mode_set(mode='OBJECT')
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.max_bounces=5; sc.cycles.diffuse_bounces=4; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=6
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
im=bpy.data.images.new('b',RES,RES,float_buffer=True,alpha=False)
for m in tgt.data.materials:
    nt=m.node_tree; nd=nt.nodes.new('ShaderNodeTexImage'); nd.image=im; nt.nodes.active=nd
scale={}
for tag,on,off in(('A',LA,LB),('B',LB,LA)):
    for l in on: l.hide_render=False
    for l in off: l.hide_render=True
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=4,margin_type='EXTEND',use_clear=True)
    raw=np.array(im.pixels[:],dtype=np.float32).reshape(RES,RES,4)[...,:3]; msk=raw.sum(2)>0; px=dn.denoise(np.repeat(raw.mean(2,keepdims=True),3,2)).mean(2)*msk; px=px[::-1]
    mx=float(np.percentile(px[px>0],99.3)); e=np.sqrt(np.clip(px/mx,0,1)); u=(e*255).astype(np.uint8)
    cv2.imwrite(f'{OUT}/{A}_{tag}.jpg',u,[cv2.IMWRITE_JPEG_QUALITY,88]); scale[tag]=mx
print('## scale',A,scale)
bpy.ops.object.select_all(action='DESELECT'); tgt.matrix_world=Matrix(); tgt.select_set(True)
if gl: gl.matrix_world=Matrix(); gl.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{A}.glb',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_animations=False)
print('## done',A,os.path.getsize(f'{OUT}/{A}.glb'))
