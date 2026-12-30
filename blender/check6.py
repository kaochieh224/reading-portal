"""入口實體檢查。先查單一實體，再循接觸關係找支承，避免整組零件一起懸空。"""
from mathutils.bvhtree import BVHTree
import bmesh
import numpy as np

def inspect(parts, eps=.002):
    bodies=[]; tested={}; defects=[]; ntri=0
    for ob in parts:
        me=ob.data
        if me not in tested:
            bm=bmesh.new(); bm.from_mesh(me)
            if any(not e.is_manifold for e in bm.edges): defects.append([ob.name,'open'])
            if any(f.calc_area() < 1e-10 for f in bm.faces): defects.append([ob.name,'zero area'])
            if abs(bm.calc_volume()) < 1e-10: defects.append([ob.name,'zero volume'])
            bm.free()
            tested[me]=[tuple(t.vertices) for t in me.loop_triangles]
        v=[ob.matrix_world@a.co for a in me.vertices]; tris=tested[me]
        ntri+=len(tris)
        bodies.append((ob.name,BVHTree.FromPolygons(v,tris,all_triangles=True),v))
    bounds=np.array([(np.min(v,0),np.max(v,0)) for _,_,v in bodies])
    # 以 x 軸掃過每個實體的包圍盒，窄相交用世界座標 BVH。
    lo,hi=bounds[:,0],bounds[:,1]
    root=list(range(len(parts)+1)); soil=len(parts)
    def find(i):
        while root[i]!=i:
            root[i]=root[root[i]]; i=root[i]
        return i
    def link(i,j):
        root[find(i)]=find(j)
    def touches(i,j):
        _,a,u=bodies[i]; _,b,v=bodies[j]
        if a.overlap(b): return True
        for tree,points in ((a,v),(b,u)):
            if any(tree.find_nearest(p,eps)[0] is not None for p in points): return True
        # 兩片滑面若呈十字相貼，兩邊的頂點都可能落在接觸區以外。
        # 從包圍盒交集中心投影到第一個實體，再量到另一個實體的實際表面距離。
        c=(np.maximum(lo[i],lo[j])+np.minimum(hi[i],hi[j]))*.5
        for src,dst in ((a,b),(b,a)):
            p=src.find_nearest(c)[0]
            if p is not None and dst.find_nearest(p,eps)[0] is not None: return True
        return False
    active=[]
    for i in np.argsort(lo[:,0]):
        if lo[i,2]<=eps: link(i,soil)
        active=[j for j in active if hi[j,0]>=lo[i,0]-eps]
        for j in active:
            if find(i)==find(j): continue
            if any(hi[i,k]<lo[j,k]-eps or hi[j,k]<lo[i,k]-eps for k in (1,2)): continue
            if touches(i,j): link(i,j)
        active.append(i)
    unsupported=[(n,((lo[i]+hi[i])/2).round(4).tolist()) for i,(n,_,_) in enumerate(bodies) if find(i)!=find(soil)]
    return dict(parts=len(parts),triangles=ntri,unsupported=unsupported,defects=defects,contactTolerance=eps)

def coplanar(parts):
    """找出不同實體之間朝向一致、在地面以上有面積交集的共面三角形。"""
    import cv2
    xyz=[]; owners=[]
    for i,ob in enumerate(parts):
        m=ob.data
        pos=np.array([ob.matrix_world@v.co for v in m.vertices])
        tri=np.array([t.vertices[:] for t in m.loop_triangles],dtype='i')
        xyz.append(pos[tri]); owners.extend([i]*len(tri))
    pts=np.concatenate(xyz)
    n=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    area2=np.linalg.norm(n,axis=1)
    n/=np.maximum(1e-15,area2[:,None])
    normals=np.rint(n*10000).astype('i')
    plane=np.rint((pts[:,0]*n).sum(1)*10000).astype('i')
    lo=pts.min(1); hi=pts.max(1)
    order=np.lexsort((lo[:,0],plane,*normals.T))
    cuts=(np.diff(plane[order])!=0)|np.any(np.diff(normals[order],axis=0),axis=1)
    bounds=np.r_[0,np.flatnonzero(cuts)+1,len(order)]
    hits=set()
    for j in np.flatnonzero(np.diff(bounds)>1):
        ids=order[bounds[j]:bounds[j+1]]
        perpendicular=np.argmax(abs(n[ids[0]]))
        x,y=axes=[k for k in range(3) if k!=perpendicular]
        if x!=0: ids=ids[np.argsort(lo[ids,x])]
        active=[]
        for i in ids:
            if hi[i,2]<=0: continue
            active=[h for h in active if hi[h,x]>lo[i,x]+1e-6]
            for h in active:
                if owners[h]==owners[i] or min(hi[h,y],hi[i,y])-max(lo[h,y],lo[i,y])<1e-6: continue
                A,B=[np.ascontiguousarray(pts[k][:,axes],dtype='f') for k in (i,h)]
                a,p=cv2.intersectConvexConvex(A,B)
                if a<=3e-6 or a>min(area2[i],area2[h])*.51: continue
                pt=pts[i,0].copy(); pt[axes]=p.reshape(-1,2).mean(0)
                pt[perpendicular]-=np.dot(pt-pts[i,0],n[i])/n[i,perpendicular]
                if pt[2]>0 and abs(np.dot(pt-pts[h,0],n[h]))<.000015:
                    hits.add(tuple(sorted((parts[owners[i]].name,parts[owners[h]].name))))
            active.append(i)
    return sorted(hits)
