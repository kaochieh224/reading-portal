"""自動視覺驗收：固定相機算圖 → 輪廓 IoU → 熱力圖／裁切 → 縫隙、穿模、共面檢查 → 前後對比圖。
用法: python qa.py <輪次> [資產...]"""
import sys,os,json,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,numpy as np,cv2
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import geo,models,refs
OUT='/tmp/qa'; RES=480; rnd=int(sys.argv[1]); names=sys.argv[2:] or ['book','bay','pier','facade','portal','wedge','panel','zoe']
# 相機固定：中心(x,y,z)、寬度；第 0 輪起不得更動
CAM={'dvd':((0,0,0),1.42),'book':((0,0,0),1.42),'bay':((3.1,3,6.0),14.6),'pier':((3.1,0,6.0),14.6),'facade':((0,.2,5.5),24.2),'portal':((0,0,6),14.2),'wedge':((7,0,6.4),15.6),'panel':((13,0,2.8),5.6),'zoe':((0,0,1.6),5.2)}
FRONT={'dvd':-90,'book':-90,'pier':180,'bay':180,'facade':-90,'portal':-90,'wedge':180,'panel':180,'zoe':-90}   # 相機所在方位角
OFF={'front':0,'q45':45,'side':90,'back':180}
SIDE={'bay':-90,'pier':-90,'facade':180,'wedge':-90}   # 有側面參考者，相機方位固定
REFV={'dvd':['front','end'],'pier':['front','side'],'book':['front','end'],'bay':['front','side'],'facade':['front','side'],'portal':['front'],'wedge':['side'],'panel':['front'],'zoe':['front']}
def cam_for(n,v):
    c,w=CAM[n]
    if v=='end': return c,w,0,90
    az=FRONT[n]+OFF[v]
    if v=='side' and n in SIDE: az=SIDE[n]
    return c,w,az,(14 if v=='q45' else 0)
def uv_center(n,v):
    (x,y,z),w,az,el=cam_for(n,v)
    if v=='end': return x,y,w
    a=math.radians(az); r=(-math.sin(a),math.cos(a)); return x*r[0]+y*r[1],z,w
REFFLIP={('bay','front'):-1,('wedge','side'):1,('panel','front'):-1,('facade','side'):-1}
def setup():
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=10; s.cycles.use_denoising=True; s.cycles.max_bounces=3
    s.render.resolution_x=s.render.resolution_y=RES; s.render.film_transparent=True; s.view_settings.view_transform='Standard'; s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
    cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; c=bpy.data.objects.new('c',cd); s.collection.objects.link(c); s.camera=c; cd.clip_end=200
    l=bpy.data.lights.new('l','SUN'); l.energy=2.6; l.angle=.05; lo=bpy.data.objects.new('l',l); s.collection.objects.link(lo); return c,lo
def shoot(cam,light,n,v,path):
    c,w,az,el=cam_for(n,v); a,e=math.radians(az),math.radians(el)
    d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); 
    cam.data.ortho_scale=w; cam.location=Vector(c)+d*60
    if v=='end': cam.rotation_euler=(0,0,0)
    else: cam.rotation_euler=(math.pi/2-e,0,a+math.pi/2)
    r=Vector((-math.sin(a),math.cos(a),0)); L=(d*1.0+r*-.8+Vector((0,0,1.1))).normalized(); light.rotation_euler=L.to_track_quat('Z','Y').to_euler()
    s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def checks(parts):
    rep={'float':[],'coplanar':[],'gap':[]}; T=[]
    for o in parts:
        me=o.data; me.calc_loop_triangles(); vs=[v.co.copy() for v in me.vertices]; tr=[tuple(t.vertices) for t in me.loop_triangles]
        T.append((o.name,BVHTree.FromPolygons(vs,tr),me,vs))
    bb=[(np.min([tuple(v) for v in t[3]],0),np.max([tuple(v) for v in t[3]],0)) for t in T]; n=len(T); adj=[set() for _ in T]
    for i in range(n):
        for j in range(i+1,n):
            if np.any(bb[i][0]>bb[j][1]+.003) or np.any(bb[j][0]>bb[i][1]+.003): continue
            hit=bool(T[i][1].overlap(T[j][1]))
            if not hit:
                small,big=(i,j) if len(T[i][3])<len(T[j][3]) else (j,i)
                hit=any((T[big][1].find_nearest(v,.003)[0] is not None) for v in T[small][3][::max(1,len(T[small][3])//300)])
            if hit: adj[i].add(j); adj[j].add(i)
            # 共面（z-fighting）
            cnt=0;loc=None
            for a,b in((i,j),(j,i)):
                for p in T[a][2].polygons:
                    if p.area<2e-3: continue
                    q,nn,_,dd=T[b][1].find_nearest(p.center,.0006)
                    if q is not None and nn.dot(p.normal)>.995: cnt+=1; loc=tuple(round(c,3) for c in p.center)
            if cnt: rep['coplanar'].append((T[i][0],T[j][0],cnt,loc))
    seen=set(); comps=[]
    for i in range(n):
        if i in seen: continue
        st=[i];c=[]
        while st:
            k=st.pop()
            if k in seen: continue
            seen.add(k);c.append(k);st+=adj[k]
        comps.append(c)
    comps.sort(key=len,reverse=True)
    for c in comps[1:]: rep['float'].append([T[k][0] for k in c])
    for nme,_,me,_ in T:
        e=sum(1 for x in __import__('collections').Counter(k for p in me.polygons for k in p.edge_keys).values() if x==1)
        if e: rep['gap'].append((nme,e))
    return rep
def tris(parts): return sum(len(o.data.loop_triangles) or 0 for o in parts)
def lab(im,t,col=(30,30,30)): cv2.putText(im,t,(8,20),cv2.FONT_HERSHEY_SIMPLEX,.5,col,1,cv2.LINE_AA); return im
def onwhite(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im is None: return np.full((RES,RES,3),235,np.uint8)
    a=im[...,3:]/255.; return (im[...,:3]*a+np.array([238,238,238])*(1-a)).astype(np.uint8)
os.makedirs(f'{OUT}/r{rnd}',exist_ok=True); D=f'{OUT}/r{rnd}'; prev=f'{OUT}/r{rnd-1}'; log={}; rowsA=[]; rowsB=[]; REF=refs.refs()
for n in names:
    geo.reset(); cam,li=setup(); models.ASSETS[n](); parts=list(geo.PARTS); rep=checks(parts); m={'parts':len(parts),'tris':tris(parts),**rep,'iou':{}}
    for v in OFF: shoot(cam,li,n,v,f'{D}/{n}_{v}.png')
    if n in('book','dvd'): shoot(cam,li,n,'end',f'{D}/{n}_end.png')
    for o in parts:
        if 'glass' in o.name: o.hide_render=True
    worst=None; cells=[]
    for v in REFV[n]:
        mp=f'{D}/{n}_{v}_m.png'; shoot(cam,li,n,v,mp); M=(cv2.imread(mp,-1)[...,3]>127).astype(np.uint8)*255
        cu,cv_,w=uv_center(n,v); f=REFFLIP.get((n,v),1); spec=REF[n,v]
        if f<0: spec=tuple([[(-p[0],p[1]) for p in poly] if poly[0]!='ringfill' else poly for poly in g] for g in spec)
        RM=refs.draw(spec,(cu,cv_,w),RES)
        inter=np.sum((M>0)&(RM>0)); un=np.sum((M>0)|(RM>0)); iou=inter/max(1,un); 
        ed=lambda m_:cv2.morphologyEx(m_,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)); dt=cv2.distanceTransform(255-ed(RM),cv2.DIST_L2,5); e=ed(M)>0; dev=dt[e]
        m['iou'][v]=dict(iou=round(float(iou),4),edge_mean_px=round(float(dev.mean()),2),edge_max_px=round(float(dev.max()),1))
        X=((M>0)!=(RM>0)).astype(np.uint8); hd=cv2.distanceTransform(X,cv2.DIST_L2,5); heat=cv2.GaussianBlur(np.clip(hd*28,0,255).astype(np.uint8),(9,9),0)
        base=cv2.cvtColor(255-(RM//5),cv2.COLOR_GRAY2BGR); cm=cv2.applyColorMap(np.clip(heat.astype(int)*3,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO); al=np.clip(heat[...,None]/40.,0,1); hm=(base*(1-al)+cm*al).astype(np.uint8)
        cv2.drawContours(hm,cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0],-1,(190,90,0),1)
        cv2.imwrite(f'{D}/{n}_{v}_heat.png',hm); cells.append(lab(hm,f'{n}/{v} IoU {iou:.4f} edge {dev.mean():.2f}px'))
        k=np.unravel_index(np.argmax(heat),heat.shape); 
        if worst is None or heat[k]>worst[0]: worst=(int(heat[k]),v,int(k[1]),int(k[0]))
    foc=worst; pj=f'{prev}/log.json'
    if os.path.exists(pj):
        pl=json.load(open(pj)).get(n)
        if pl: foc=pl['worst']
    m['worst']=worst; _,v,cx,cy=foc; s=70; cx=min(max(cx,s),RES-s); cy=min(max(cy,s),RES-s)
    crop=lambda p:cv2.resize(onwhite(p)[cy-s:cy+s,cx-s:cx+s],(RES,RES),interpolation=cv2.INTER_CUBIC)
    while len(cells)<2: cells.append(np.full((RES,RES,3),255,np.uint8))
    cells+=[lab(crop(f'{prev}/{n}_{v}.png'),f'before crop {v}'),lab(crop(f'{D}/{n}_{v}.png'),'after crop')]
    rowsA.append(np.hstack(cells))
    hv=lambda d,t:np.hstack([lab(cv2.resize(onwhite(f'{d}/{n}_{v}.png'),(300,300),interpolation=cv2.INTER_AREA),f'{t} {n} {v}') for v in OFF])
    rowsB.append(np.hstack([hv(prev,'before'),hv(D,'after')]) if os.path.isdir(prev) and os.path.exists(f'{prev}/{n}_front.png') else hv(D,'after'))
    log[n]=m; print('##',n,json.dumps(m,ensure_ascii=False)[:700])
json.dump(log,open(f'{D}/log.json','w'),ensure_ascii=False,indent=1)
W=max(r.shape[1] for r in rowsB); rowsB=[np.pad(r,((0,0),(0,W-r.shape[1]),(0,0)),constant_values=255) for r in rowsB]
cv2.imwrite(f'{D}/A_mask_heat_crop.png',cv2.resize(np.vstack(rowsA),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA)); cv2.imwrite(f'{D}/B_views.png',np.vstack(rowsB))
