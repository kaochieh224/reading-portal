import bpy,sys,math,numpy as np; TAG=sys.argv[1]; WID=int(sys.argv[2]); SPP=int(sys.argv[3])
EL=float(sys.argv[4]); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; H=np.load('/tmp/pano/H.npy'); N=H.shape[0]; EXT=16000.
v=np.zeros((N*N,3),np.float32); y,x=np.mgrid[0:N,0:N]; v[:,0]=((x/N-.5)*EXT).ravel(); v[:,1]=((y/N-.5)*EXT).ravel(); v[:,2]=H.ravel()-1.0
i=np.arange(N*N).reshape(N,N); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('t'); me.vertices.add(N*N); me.vertices.foreach_set('co',v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth(); ob=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(ob)
m=bpy.data.materials.new('r'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.1
n=nt.nodes.new; L=nt.links.new; geo=n('ShaderNodeNewGeometry'); sep=n('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'],sep.inputs[0]); nz=n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.0016; nz.inputs['Detail'].default_value=8; L(geo.outputs['Position'],nz.inputs['Vector'])
ma=n('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; L(nz.outputs[0],ma.inputs[0]); ma.inputs[1].default_value=90; L(sep.outputs[2],ma.inputs[2]); mo=n('ShaderNodeMath'); mo.operation='MULTIPLY'; L(ma.outputs[0],mo.inputs[0]); mo.inputs[1].default_value=1/165.; fr=n('ShaderNodeMath'); fr.operation='FRACT'; L(mo.outputs[0],fr.inputs[0])
cr=n('ShaderNodeValToRGB'); L(fr.outputs[0],cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.30,.175,.105,1); e[1].color=(.27,.15,.09,1); 
for p,c in((.2,(.36,.23,.15,1)),(.38,(.24,.12,.07,1)),(.55,(.42,.29,.20,1)),(.72,(.27,.14,.085,1)),(.86,(.34,.2,.125,1))): q=e.new(p); q.color=c
sn=n('ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'],sn.inputs[0]); mr=n('ShaderNodeMapRange'); L(sn.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=.86; mr.inputs[2].default_value=.97; mx=n('ShaderNodeMix'); mx.data_type='RGBA'; L(mr.outputs[0],mx.inputs[0]); L(cr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.40,.29,.205,1); L(mx.outputs[2],b.inputs['Base Color']); ob.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; wt=w.node_tree; s=wt.nodes.new('ShaderNodeTexSky'); s.sky_type='MULTIPLE_SCATTERING'; s.sun_disc=False; s.sun_elevation=math.radians(EL); s.sun_rotation=math.radians(float(sys.argv[5])); s.altitude=900; s.aerosol_density=1.6; s.air_density=1.0; s.ozone_density=2.2; bg=wt.nodes['Background']; wt.links.new(s.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1
if EL>0: s.sun_disc=True; s.sun_size=math.radians(.8)
# 大氣透視
vs=None
cam=bpy.data.cameras.new('c'); cam.type='PANO'; co=bpy.data.objects.new('c',cam); bpy.context.collection.objects.link(co); sc.camera=co; co.location=(0,0,2.2); co.rotation_euler=(math.pi/2,0,0); cam.panorama_type='EQUIRECTANGULAR'; cam.clip_end=40000
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=False; sc.cycles.max_bounces=4; sc.render.resolution_x=WID; sc.render.resolution_y=WID//2; sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_y=.47; sc.render.border_max_y=1; sc.view_layers[0].use_pass_z=True
sc.render.image_settings.file_format='HDR'; sc.render.filepath=f'/tmp/pano/{TAG}.hdr'
bpy.ops.render.render(write_still=True)
# 距離圖（大氣透視用）
em=nt.nodes.new('ShaderNodeEmission'); cd=nt.nodes.new('ShaderNodeCameraData'); nt.links.new(cd.outputs['View Distance'],em.inputs[1]); nt.links.new(em.outputs[0],nt.nodes['Material Output'].inputs[0]); em.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=0; sc.cycles.samples=4; sc.render.filepath=f'/tmp/pano/{TAG}_z.hdr'; bpy.ops.render.render(write_still=True); print('## done',TAG)
