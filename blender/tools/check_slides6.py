"""檢查移動包絡與承壓滑塊。輸入 motion6.mjs 由實際 GLB 讀出的 sweep.json。"""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import geo, models6, facade6

file=Path(sys.argv[1])
data=json.loads(file.read_text(encoding='utf8'))
spec=data['rods']
lower,upper=(data['checks'][key] for key in ('strokeMin','strokeMax'))
geo.reset(); models6.ASSETS['gate']()
parts=geo.PARTS
byname=lambda o: o.name.split('.')[0]
class Body:
    def __init__(self,o):
        self.name=byname(o)
        self.v=[o.matrix_world@a.co for a in o.data.vertices]
        self.lo,self.hi=np.min(self.v,0),np.max(self.v,0)
        self.tris=[t.vertices[:] for t in o.data.loop_triangles]
        self.edges=[e.vertices[:] for e in o.data.edges]
        self.tree=BVHTree.FromPolygons(self.v,self.tris,all_triangles=True)

def envelope(body,delta):
    # 只做平移。兩個端面加上每條邊掃過的四邊形，保留斜板背後凹進去的空間。
    n=len(body.v)
    v=[p+delta*k for k in (lower,upper) for p in body.v]
    faces=body.tris+[(i+n,j+n,k+n) for i,j,k in body.tris]
    faces.extend((i,j,j+n,i+n) for i,j in body.edges)
    return BVHTree.FromPolygons(v,faces)

bodies=[Body(o) for o in parts]
moving=[i for i,o in enumerate(parts) if o.get('kit')=='buttress']
fixed=[i for i,o in enumerate(parts) if o.get('kit')!='buttress']
proto,matrices=facade6.kits['buttress']
n=len(proto)
assert len(moving)==n*len(spec)==n*len(matrices)
names=[bodies[j].name for j in moving[:n]]
lo=np.array([bodies[i].lo for i in fixed]); hi=np.array([bodies[i].hi for i in fixed])
steps=sorted(set([lower,-lower*.24,1-(upper-1)*.24,upper]+list(np.linspace(0,1,129))))
bad=[]; checks=0; padChecks=0; worst=8; peak=0.; minOverlap=float("inf"); hulls=[]
for a,M in zip(spec,matrices):
    i=a['i']; idx=moving[i*n:(i+1)*n]
    assert (M.translation-Vector((a['x'],-a['z'],a['y']))).length<.0001,'GLB 與來源安裝位置不符，請重新匯出'
    delta=Vector((0,-a['dz'],a['dy']))
    end=moving[(i+1)*n] if i+1<len(spec) else len(parts)
    tracks=[bodies[j] for j in range(idx[-1]+1,end) if bodies[j].name=='rail']
    assert len(tracks)==2
    masks=[(names[k],bodies[j]) for k,j in enumerate(idx)]
    for name,b in masks:
        shift=np.array(delta); L=b.lo+np.minimum(lower*shift,upper*shift)
        H=b.hi+np.maximum(lower*shift,upper*shift)
        tree=envelope(b,delta)
        checks+=1
        for j in np.flatnonzero(((lo<=H)&(hi>=L)).all(1)):
            wall=bodies[fixed[j]]
            if name=='pad-slide' and wall in tracks: continue  # 滑動接觸另驗
            if tree.overlap(wall.tree):
                bad.append([i+1,name,parts[fixed[j]].name])
        for j,l,h,other in hulls:
            if j!=i and np.all(l<=H) and np.all(h>=L) and tree.overlap(other): bad.append([i+1,name,j+1])
        hulls.append((i,L,H,tree))
    for t in steps:
        offset=delta*t
        contacts=0
        for name,b in masks:
            if name!='pad-slide': continue
            s=-1 if b.lo[0]<M.translation.x else 1
            track=tracks[0 if s<0 else 1]
            z=(b.lo[2]+b.hi[2])*.5+offset.z
            x=(track.lo[0]+track.hi[0])*.5
            start=track.tree.ray_cast(Vector((x,track.lo[1]-1,z)),Vector((0,1,0)))[0]
            finish=track.tree.ray_cast(Vector((x,track.hi[1]+1,z)),Vector((0,-1,0)))[0]
            if not start or not finish: continue
            a0=max(start.y+.023,b.lo[1]+offset.y+.009); a1=min(finish.y-.023,b.hi[1]+offset.y-.009)
            if a1<=a0: continue
            p=Vector((b.lo[0] if s<0 else b.hi[0],(a0+a1)*.5,z))
            # 同一見證點必須同時位於實際滑塊表面和導軌表面。
            d=max(track.tree.find_nearest(p)[3],b.tree.find_nearest(p-offset)[3])
            if d<.002:
                contacts+=1; peak=max(peak,d); minOverlap=min(minOverlap,a1-a0)
            padChecks+=1
        worst=min(worst,contacts)
        if contacts<8: bad.append([i+1,'支承',float(t),contacts])
report=dict(sweptParts=checks,posesPerColumn=len(steps),testedContacts=padChecks,minPads=worst,
            maxContactGap=round(float(peak),7),minShoeOverlap=round(float(minOverlap),6),interference=bad)
print({**report,'interference':bad[:12]},len(bad))
(file.parent/'support.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
if bad: raise SystemExit(1)
