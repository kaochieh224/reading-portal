import sys,os; sys.path.insert(0,os.path.dirname(__file__))
import bpy; from geo import *; import models
K=models.BK; W,H,T,b=K['W'],K['H'],K['T'],K['board']
reset(); models.book()
P={p.name:p for p in PARTS}
for n in('ribbon','headband-1','headband1'): P[n].name=n
P['cover'].name='book_cover'; P['pages'].name='book_pages'
for o in list(PARTS):
    for p in o.data.polygons:
        if p.area>.05: p.use_smooth=False
hx=-W/2+K['bulge']+.05
# 展開用：前封（鉸鏈在原點）、內頁塊
f=box('open_board',0,W/2-hx,0,b,-H/2,H/2,'cloth',.004); 
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='/tmp/bake/book.glb',use_selection=True,export_yup=True,export_image_format='NONE',export_animations=False)
reset(); models.dvd()
for p in PARTS: p.name='dvd_'+p.name
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='/tmp/bake/dvd.glb',use_selection=True,export_yup=True,export_image_format='NONE',export_animations=False)
