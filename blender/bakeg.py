"""地面光照：整條動線（閘門、書架、拱、營地、施工架、步道燈）一起投影與反彈。用法 bakeg.py <pass:A|D|Y> <spp>"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,bmesh,numpy as np,cv2,random
from mathutils import Vector,Matrix,Euler
import geo,models4 as models,dn
TAG,SPP=sys.argv[1],int(sys.argv[2]); pi=math.pi; W,H=1024,2048; geo.reset()
C=Matrix.Rotation(pi/2,4,'X'); Ci=C.inverted(); T=Matrix.Translation; RY=lambda a:Matrix.Rotation(a,4,'Y')
def YXZ(x,y,z): return Matrix.Rotation(y,4,'Y')@Matrix.Rotation(x,4,'X')@Matrix.Rotation(z,4,'Z')
def make(name):
    geo.PARTS.clear(); random.seed(3); models.ASSETS[name](); obs=[p for p in geo.PARTS if 'glass' not in p.name]
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=name; o.data.transform(o.matrix_world); o.matrix_world=Matrix(); return o
def warm(o,cols):
    for i,m in enumerate(o.data.materials):
        if m.name.startswith('lamp'):
            n=m.copy(); b=n.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value=(*cols[0],1); b['Emission Strength'].default_value=cols[1] if TAG=='A' else 0; o.data.materials[i]=n
            if len(cols)>2:
                nt=n.node_tree; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=-13; r.inputs[2].default_value=13; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*cols[0],1); x.inputs[7].default_value=(*cols[2],1); nt.links.new(g.outputs[0],s.inputs[0]); nt.links.new(s.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],x.inputs[0]); nt.links.new(x.outputs[2],b['Emission Color'])
WARM=(1,.60,.30); GATE=((1,.36,.62),22,(.34,.27,1))
def put(o,Ms):
    for i,M in enumerate(Ms):
        q=o if i==0 else bpy.data.objects.new(o.name+str(i),o.data); q.matrix_world=C@M@Ci
        if i: bpy.context.collection.objects.link(q)
SH=[]
for i in range(14):
    k=i>>1; side=-1 if i%2 else 1; z=-17-7.2*k; a=.56; th=math.atan2(-side*math.cos(a),math.sin(a)); y=5.75+.45*math.sin(k*2.1+side*1.3)
    SH.append(T((side*(6.9+.4*math.sin(k*1.7)),y,z))@RY(th)@YXZ(.02*math.sin(i*3.1),0,.035*math.sin(i*1.9)))
random.seed(8); LN=[]
for k in range(8):
    for s in(-1,1): LN.append(T((s*(2.75+.25*math.sin(k*2.3+s)),0,45-k*5.4+s*.7))@RY((0 if s<0 else pi)+.5*math.sin(k*1.9+s)))
for n,Ms,c in(('gate',[Matrix()],GATE),('scaffold',[T((9.2,0,4.6))],(WARM,260)),('camp',[T((-9.6,0,20))@RY(.55)],(WARM,260)),('lantern',LN,(WARM,1100)),('arch',[T((0,0,-13.2-7.2*k)) for k in range(6)],(WARM,14)),('shelf',SH,(WARM,18))):
    o=make(n); warm(o,c); put(o,Ms)
x0,x1,z1,z0=-32,32,52,-76
me=bpy.data.meshes.new('g'); me.from_pydata([(x0,-z1,0),(x1,-z1,0),(x1,-z0,0),(x0,-z0,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(name='u'); [setattr(u.data[i],'uv',v) for i,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]  # v=1 → z=-76
g=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(g); sm=bpy.data.materials.get('sand'); me.materials.append(sm)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=3; sc.cycles.use_adaptive_sampling=False; sc.cycles.sample_clamp_indirect=5
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; wt=w.node_tree; bg=wt.nodes['Background'].inputs[1]; bg.default_value=0 if TAG=='A' else 1
if TAG!='A':
    ev=wt.nodes.new('ShaderNodeTexEnvironment'); mp=wt.nodes.new('ShaderNodeMapping'); tc=wt.nodes.new('ShaderNodeTexCoord'); wt.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,-pi/2); wt.links.new(mp.outputs[0],ev.inputs[0]); wt.links.new(ev.outputs[0],wt.nodes['Background'].inputs[0]); ev.image=bpy.data.images.load(f'/tmp/pano/ge_{"dk" if TAG=="D" else "dy"}.hdr')
if TAG=='Y': sn=bpy.data.lights.new('sun','SUN'); sn.angle=math.radians(2.2); sn.color=(1,.88,.72); sn.energy=3.4; so=bpy.data.objects.new('sun',sn); so.matrix_world=T((0,0,30))@Vector((.62,.30,-.50)).to_track_quat('-Z','Y').to_matrix().to_4x4(); bpy.context.collection.objects.link(so)
im=bpy.data.images.new('b',W,H,float_buffer=True,alpha=False); nd=sm.node_tree.nodes.new('ShaderNodeTexImage'); nd.image=im; sm.node_tree.nodes.active=nd
bpy.ops.object.select_all(action='DESELECT'); g.select_set(True); bpy.context.view_layer.objects.active=g
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=True)
px=dn.denoise(np.array(im.pixels[:],dtype=np.float32).reshape(H,W,4)[...,:3])[::-1]; mx=float(np.percentile(px.max(2),99.7)); e=np.sqrt(np.clip(px/mx,0,1)); cv2.imwrite(f'/tmp/bake/floor_{TAG}.jpg',(e*255+.5).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92]); print('## scale floor',{TAG:mx},'corner',px[-40:,:40].mean((0,1)),flush=True)
