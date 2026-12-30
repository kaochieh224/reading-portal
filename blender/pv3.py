"""快速四視角預覽：pv3.py <資產>"""
import sys,os,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,geo; from mathutils import Vector
import importlib; A=sys.argv[1]; M=importlib.import_module(sys.argv[2] if len(sys.argv)>2 else 'models3'); geo.reset(); M.ASSETS[A]()
sc=bpy.context.scene; ps=geo.PARTS; print('##',A,len(ps),'parts',sum(len(p.data.loop_triangles) or (p.data.calc_loop_triangles() or len(p.data.loop_triangles)) for p in ps),'tris')
pts=[p.matrix_world@v.co for p in ps for v in p.data.vertices]; lo=Vector([min(p[i] for p in pts) for i in range(3)]); hi=Vector([max(p[i] for p in pts) for i in range(3)]); c=(lo+hi)/2; r=(hi-lo).length/2
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.75,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
l=bpy.data.lights.new('s','SUN'); l.energy=4; l.angle=.05; o=bpy.data.objects.new('s',l); o.rotation_euler=(.8,.2,.6); bpy.context.collection.objects.link(o)
for n,m in bpy.data.materials.items():
    if n=='lamp': m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.9,.8,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=6
sc.render.engine='CYCLES'; sc.cycles.samples=20; sc.cycles.use_denoising=False; sc.render.resolution_x=760; sc.render.resolution_y=560; sc.view_settings.view_transform='AgX'
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); bpy.context.collection.objects.link(co); sc.camera=co; cam.lens=50
os.makedirs('/tmp/qa3/pv',exist_ok=True)
for i,d in enumerate(((0,-1,.28),(.75,-.75,.45),(1,0,.2),(-.35,1,.4))):
    d=Vector(d).normalized(); co.location=c+d*r*2.35; co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/tmp/qa3/pv/{A}_{i}.png'; bpy.ops.render.render(write_still=True)
