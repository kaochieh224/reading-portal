"""合併零件 → 移除看不到的面 → 展光照 UV → Cycles 烘焙（A 暖燈 / B 天光）→ 匯出 GLB。用法: bake.py <資產> <解析度> <samples>"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,bmesh,numpy as np,cv2,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
import geo,models5 as models,dn
A,RES,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); PASS=sys.argv[4]; FIX=True; OUT='/tmp/bake'; os.makedirs(OUT,exist_ok=True); pi=math.pi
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
tgt,gl=make(A); R=random.uniform; views=[]; LA=[];LB=[]
gd=geo.box('gnd',-80,80,-80,80,-.6,-.35 if A=='arch' else -.03,'metal',0) if A in('s8a','s8b','s8c','cradle') else None
if A=='deck': views=[(R(-9,9),R(-6,6),R(.6,9)) for _ in range(120)]+[tuple(Vector((R(-1,1),R(-1,1),R(-1,1))).normalized()*R(14,30)) for _ in range(90)]
elif A in('coil','spine'): views=[tuple(Vector((R(-1,1),R(-1,1),R(-1,1))).normalized()*R(10,30)) for _ in range(130)]
elif A in('s8a','s8b','s8c','cradle'): views=[(R(-9,9),R(-9,9),R(.4,5)) for _ in range(190)]
elif A=='gate': views=[(R(-40,40),R(-70,-3),R(.4,20)) for _ in range(120)]+[(R(-1.5,1.5),R(-2,16),R(.8,4)) for _ in range(60)]
elif A in('camp','scaffold','lantern'): views=[(R(-14,14),R(-16,16),R(.5,9)) for _ in range(170)]
elif A=='rose': views=[tuple(Vector((R(-1,1),R(-1,1),R(-1,1))).normalized()*R(24,60)) for _ in range(120)]+[(R(-9,9),R(-9,9),R(-4,4)) for _ in range(30)]
elif A=='arch': views=[(R(-8,8),R(-30,30),R(1,18)) for _ in range(120)]+[(R(-30,30),R(-40,40),R(1,30)) for _ in range(60)]
else: views=[tuple(Vector((R(-1,1),R(-1,1),R(-1,1))).normalized()*R(6,14)) for _ in range(170)]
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
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; wt=w.node_tree; bg=wt.nodes['Background'].inputs[1]; bg.default_value=0; lm=bpy.data.materials.get('lamp').node_tree.nodes['Principled BSDF'].inputs; lm['Emission Color'].default_value=(1,1,1,1)
ev=wt.nodes.new('ShaderNodeTexEnvironment'); mp=wt.nodes.new('ShaderNodeMapping'); tc=wt.nodes.new('ShaderNodeTexCoord'); wt.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,-pi/2); wt.links.new(mp.outputs[0],ev.inputs[0]); wt.links.new(ev.outputs[0],wt.nodes['Background'].inputs[0]); w.cycles.sampling_method='AUTOMATIC'
EV={t:bpy.data.images.load(f'/tmp/pano/ge_w8.hdr') for t in('dk','dy')}
sn=bpy.data.lights.new('sun','SUN'); sn.angle=math.radians(2.2); sn.color=(1,.88,.72); so=bpy.data.objects.new('sun',sn); so.matrix_world=look((0,0,30),(.62,.30,-.50)); bpy.context.collection.objects.link(so)
im=bpy.data.images.new('b',RES,RES,float_buffer=True,alpha=False)
for m in tgt.data.materials:
    nt=m.node_tree; nd=nt.nodes.new('ShaderNodeTexImage'); nd.image=im; nt.nodes.active=nd
scale={}
for tag in PASS:
    sn.energy=3.4 if tag=='Y' and FIX else (1.2 if tag=='Y' else 0)
    lm['Emission Strength'].default_value=22 if tag=='A' else 0; bg.default_value=0 if tag=='A' else 1
    if tag!='A': ev.image=EV['dk' if tag=='D' else 'dy']
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=6,margin_type='EXTEND',use_clear=True)
    raw=np.array(im.pixels[:],dtype=np.float32).reshape(RES,RES,4)[...,:3]; msk=raw.sum(2)>0; px=dn.denoise(raw)*msk[...,None]; px=px[::-1]
    if tag=='A': px=np.repeat(px.mean(2,keepdims=True),3,2)
    mx=float(np.percentile(px.max(2)[px.max(2)>0],99.4)); print('## mean',tag,px[px.max(2)>0].mean(0)); e=np.sqrt(np.clip(px/mx,0,1)); u=(e*255+.5).astype(np.uint8)
    cv2.imwrite(f'{OUT}/{A}_{tag}.jpg',u[...,0] if tag=='A' else u[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,90]); scale[tag]=mx; print('## pass',A,tag,mx,flush=True)
print('## scale',A,scale)
bpy.ops.object.select_all(action='DESELECT'); tgt.matrix_world=Matrix(); tgt.select_set(True)
if gl: gl.matrix_world=Matrix(); gl.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{A}.glb',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_image_format='NONE',export_animations=False)
print('## done',A,flush=True); print('## size',os.path.getsize(f'{OUT}/{A}.glb'))
