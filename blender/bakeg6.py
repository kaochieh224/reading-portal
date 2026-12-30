"""地面光照。bakeg6.py <ADY 或單一通道> <樣本數>。讓靜態門廳與塔內建築投影，移動件交給即時光源。"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,bmesh,numpy as np,cv2,random
from mathutils import Vector,Matrix,Euler
import geo,models6 as models,lighting6 as light
TAGS,SPP=sys.argv[1],int(sys.argv[2]); pi=math.pi; W,H=1280,1840; geo.reset()
C=Matrix.Rotation(pi/2,4,'X'); Ci=C.inverted(); T=Matrix.Translation; RY=lambda a:Matrix.Rotation(a,4,'Y')
def YXZ(x,y,z): return Matrix.Rotation(y,4,'Y')@Matrix.Rotation(x,4,'X')@Matrix.Rotation(z,4,'Z')
def make(name):
    geo.PARTS.clear(); random.seed(3); models.ASSETS[name](); obs=[p for p in geo.PARTS if 'glass' not in p.name and p.get('kit')!='buttress']
    for p in geo.PARTS:
        if p.get('kit')=='buttress': bpy.context.collection.objects.unlink(p)
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=name; o.data.transform(o.matrix_world); o.matrix_world=Matrix(); return o
lamps=[]
def warm(o,cols):
    for i,m in enumerate(o.data.materials):
        if m.name.startswith(('lamp','lens')):
            n=m.copy(); b=n.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value=(*cols[0],1); lamps.append((b['Emission Strength'],32 if m.name.startswith('lens') else cols[1])); o.data.materials[i]=n
            if len(cols)>2:
                nt=n.node_tree; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=-13; r.inputs[2].default_value=13; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*cols[0],1); x.inputs[7].default_value=(*cols[2],1); nt.links.new(g.outputs[0],s.inputs[0]); nt.links.new(s.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],x.inputs[0]); nt.links.new(x.outputs[2],b['Emission Color'])
WARM=(1,.60,.30); GATE=((1,.36,.62),22,(.34,.27,1))
def put(o,Ms):
    for i,M in enumerate(Ms):
        q=o if i==0 else bpy.data.objects.new(o.name+str(i),o.data); q.matrix_world=C@M@Ci
        if i: bpy.context.collection.objects.link(q)
for n,Ms,c in(('gate',[Matrix()],(WARM,22)),('hall',[Matrix()],(WARM,22))):
    o=make(n); warm(o,c); put(o,Ms)
x0,x1,z1,z0=-64,64,44,-140
me=bpy.data.meshes.new('g'); me.from_pydata([(x0,-z1,0),(x1,-z1,0),(x1,-z0,0),(x0,-z0,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(name='u'); [setattr(u.data[i],'uv',v) for i,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]  # v=1 → z=-140
g=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(g); sm=geo.mat('sand'); me.materials.append(sm)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=3; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=5; light.cycles(sc)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; wt=w.node_tree; bg=wt.nodes['Background'].inputs[1]; bg.default_value=0
ev=wt.nodes.new('ShaderNodeTexEnvironment'); mp=wt.nodes.new('ShaderNodeMapping'); tc=wt.nodes.new('ShaderNodeTexCoord'); wt.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,-pi/2); wt.links.new(mp.outputs[0],ev.inputs[0]); wt.links.new(ev.outputs[0],wt.nodes['Background'].inputs[0])
sn=bpy.data.lights.new('sun','SUN'); sn.angle=math.radians(2.2); sn.color=(1,.88,.72); sn.energy=3.4; so=bpy.data.objects.new('sun',sn); so.matrix_world=T((0,0,30))@Vector((.62,.30,-.50)).to_track_quat('-Z','Y').to_matrix().to_4x4(); bpy.context.collection.objects.link(so)
im=bpy.data.images.new('b',W,H,float_buffer=True,alpha=False); nd=sm.node_tree.nodes.new('ShaderNodeTexImage'); nd.image=im; sm.node_tree.nodes.active=nd
bpy.ops.object.select_all(action='DESELECT'); g.select_set(True); bpy.context.view_layer.objects.active=g
scale={}
for tag in TAGS:
    for socket,power in lamps: socket.default_value=power if tag=='A' else 0
    bg.default_value=0 if tag=='A' else 1
    sn.energy=3.4 if tag=='Y' else 0
    if tag!='A': ev.image=bpy.data.images.load(light.pano(f'ge_{"dk" if tag=="D" else "dy"}.hdr'))
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=True)
    scale[tag]=light.encode(im,'floor',tag,[W,H],92)
print('## scale floor',scale,flush=True)
