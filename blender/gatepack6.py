"""入口光照圖集和網頁網格。保留背面與封口，近處優先分配光照像素。"""
import json, math, struct, os
from collections import defaultdict
import numpy as np
from mathutils import Matrix
import facade6

def layout(me, res):
    # 以主軸投影連通面，明確保留各島邊界。相鄰的共面三角只用一個 UV 島。
    u=me.uv_layers.new(name='lm')
    P=np.empty((len(me.vertices),3),'f'); me.vertices.foreach_get('co',P.ravel())
    vid=np.empty(len(me.loops),'i'); me.loops.foreach_get('vertex_index',vid)
    normals=np.empty((len(me.polygons),3),'f'); me.polygons.foreach_get('normal',normals.ravel())
    axis=np.argmax(abs(normals),1)
    grp=list(range(len(axis)))
    def group(i):
        while grp[i]!=i:
            grp[i]=grp[grp[i]]
            i=grp[i]
        return i
    edges={}
    for i,p in enumerate(me.polygons):
        k=axis[i]; face=k+(3 if normals[i,k]<0 else 0)
        for li in p.loop_indices:
            e=me.loops[li].edge_index
            if e in edges:
                j,f=edges[e]
                if f==face: grp[group(i)]=group(j)
            else: edges[e]=(i,face)
    links=defaultdict(list)
    for i,p in enumerate(me.polygons): links[group(i)].extend(p.loop_indices)
    charts=[]
    for face,loops in links.items():
        k=axis[face]; V=P[vid[loops]]
        q=V[:,[(k+1)%3,(k+2)%3]]
        if normals[face,k]<0: q=q[:,::-1]
        a=q.min(0); size=q.max(0)-a
        if size[0]<size[1]: q=q[:,::-1]; a=a[::-1]; size=size[::-1]
        x,y,z=map(abs,V.mean(0))
        # 門框、檢修平台與簷底使用較大比例，背牆、遠側樓層仍有獨立光照。
        gain=1.0
        if x<14 and z<24: gain=2.15
        elif z<6 and x<28: gain=1.62
        elif z>26 or x>35: gain=.65
        if normals[face,1]>.8 and V[0,1]>12.5: gain*=.48
        if normals[face,2]<-.9 and z<1: gain*=.3
        charts.append((loops,(q-a)/np.maximum(size,1e-8),size*gain))
    sizes=np.array([a[2] for a in charts])
    pad=2 if res>=1800 else 1
    def pack(density):
        wh=np.maximum(np.ceil(sizes*density).astype(int),1)+2*pad+1
        loc=np.zeros_like(wh); x=y=row=0
        for i in np.argsort(-wh[:,1],kind='stable'):
            w,h=wh[i]
            if x+w>res: x=0; y+=row; row=0
            if y+h>res or w>res: return None
            loc[i]=x+pad,y+pad
            x+=w; row=max(row,h)
        return loc,wh-(2*pad+1)
    lo=0.; hi=80.
    for _ in range(15):
        mid=(lo+hi)/2
        if pack(mid) is not None: lo=mid
        else: hi=mid
    if not lo: raise ValueError('入口光照圖尺寸不足，請提高解析度')
    loc,wh=pack(lo)
    uv=np.zeros((len(me.loops),2),'f')
    for i,(ls,q,_) in enumerate(charts): uv[ls]=(q*wh[i]+loc[i]+.5)/res
    u.data.foreach_set('uv',uv.ravel()); me.update()
    print('## charts',len(charts),'px/unit',round(lo,3),flush=True)

def quantize_uv(tex,triangles):
    # 以同一個 UV 頂點為單位取整，避免細倒角量化後的三角形壓扁或翻面。
    uv,ids=np.unique(tex,axis=0,return_inverse=True)
    ids=ids.ravel(); tri=ids[triangles]
    q=np.rint(uv*65535).astype('i8')
    target=uv.astype('f8')*65535
    def winding(v):
        a,b,c=v[tri].transpose(1,0,2)
        return np.sign((b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]))
    sign=winding(target)
    bad=np.flatnonzero(sign*winding(q)<=0)
    near={j:[] for j in np.unique(tri[bad])}
    for i,f in enumerate(tri.tolist()):
        for k,j in enumerate(f):
            if j in near: near[j].append((i,f[k-2],f[k-1]))
    def errors(j,x,y):
        return sum(((q[b,0]-x)*(q[c,1]-y)-(q[c,0]-x)*(q[b,1]-y))*sign[i]<=0 for i,b,c in near[j])
    # 每次只挪一格，優先消除最多退化面，其次取最接近原座標者。所有共邊一起更新。
    for face in bad:
        choices=[]
        for j in tri[face]:
            x,y=q[j]; n=errors(j,x,y)
            if not n: continue
            for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                delta=errors(j,a,b)-n
                if delta<0: choices.append((delta,(a-target[j,0])**2+(b-target[j,1])**2,j,a,b))
        if choices:
            _,_,j,a,b=min(choices); q[j]=a,b
    if np.any(sign*winding(q)<=0) or q.min()<0 or q.max()>65535:
        raise ValueError('光照 UV 量化後有退化、翻面或越界，請檢查圖島尺度。')
    return q[ids].astype('H')

def streams(me, M, uv=False):
    """平移旋轉到 glTF 右手座標。硬邊以角法線拆點。"""
    n=len(me.vertices); v=np.empty((n,3),'f'); me.vertices.foreach_get('co',v.ravel())
    v=v@np.array(M.to_3x3(),'f').T+np.array(M.translation,'f')
    norm=np.empty((len(me.loops),3),'f'); me.corner_normals.foreach_get('vector',norm.ravel())
    norm=norm@np.array(M.to_3x3().inverted().transposed(),'f').T
    norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-9)
    vi=np.empty((len(me.loops),),'i'); me.loops.foreach_get('vertex_index',vi)
    tex=np.zeros((len(me.loops),2),'f')
    if uv:
        me.uv_layers['lm'].data.foreach_get('uv',tex.ravel()); tex[:,1]=1-tex[:,1]
    idx=np.empty((len(me.loop_triangles),3),'i'); me.loop_triangles.foreach_get('loops',idx.ravel())
    if uv: tex=quantize_uv(tex,idx)
    data=np.hstack([v[vi],norm,tex])
    mi=np.empty(len(idx),'i'); me.loop_triangles.foreach_get('material_index',mi)
    for i in np.unique(mi):
        yield me.materials[i].name,data[idx[mi==i].reshape(-1)]

def write_glb(me,path):
    """整座入口只有一份 GLB。大構件合批，重複的窗、燈、門和支架共用原型。"""
    J=dict(asset={'version':'2.0','generator':'pyramid / gate6'},scene=0,scenes=[{'nodes':[]}],
           nodes=[],meshes=[],materials=[],buffers=[],bufferViews=[],accessors=[],
           extensionsUsed=['EXT_mesh_gpu_instancing','KHR_mesh_quantization'],
           extensionsRequired=['EXT_mesh_gpu_instancing','KHR_mesh_quantization'])
    raw=bytearray(); mats={}; triangle_count=0
    def acc(v,k,normalized=False,pos=False,stride=None):
        a=np.ascontiguousarray(v)
        while len(raw)%4: raw.append(0)
        view=dict(buffer=0,byteOffset=len(raw),byteLength=a.nbytes)
        if stride: view['byteStride']=stride
        raw.extend(a.tobytes())
        ac=dict(bufferView=len(J['bufferViews']),count=len(a),componentType={'f':5126,'b':5120,'H':5123,'I':5125}[a.dtype.char],type=k)
        if normalized: ac['normalized']=True
        if pos: ac.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        J['bufferViews'].append(view); J['accessors'].append(ac)
        return len(J['accessors'])-1
    def primitive(name,d,lm):
        nonlocal triangle_count
        if name not in mats:
            mats[name]=len(J['materials']); J['materials'].append(dict(name=name))
        # 位置保留 float32，遠近構件接觸點不因量化分離。法線 i8×4、光照 UV u16×2。
        n=np.rint(d[:,3:6]*127).astype('b')
        t=d[:,6:].astype('H')
        p=np.ascontiguousarray(d[:,:3],'f')
        key=np.hstack((p.view('B'),n.view('B'),t.view('B')))
        _,ii,ix=np.unique(key,axis=0,return_index=True,return_inverse=True)
        attrs={'POSITION':acc(p[ii],'VEC3',pos=True),
               'NORMAL':acc(np.pad(n[ii],((0,0),(0,1))),'VEC3',True,stride=4)}
        if lm: attrs['TEXCOORD_0']=acc(t[ii],'VEC2',True)
        triangle_count+=len(ix)//3
        return dict(attributes=attrs,indices=acc(ix.astype('H' if len(ii)<65535 else 'I'),'SCALAR'),material=mats[name],mode=4)
    C=Matrix.Rotation(-math.pi/2,4,'X'); Ci=C.inverted()
    def node(label,parts,placements=None):
        groups=defaultdict(list); lm=placements is None
        for mesh,M in parts:
            for mat,stream in streams(mesh,C@M,lm): groups[mat].append(stream)
        prim=[]
        for name,rows in groups.items():
            data=np.vstack(rows)
            # 依三角形分段，讓每批都能用 16 位元索引。
            for i in range(0,len(data),65532): prim.append(primitive(name,data[i:i+65532],lm))
        ent=dict(name=label,mesh=len(J['meshes']))
        if placements:
            trs=[(C@m@Ci).decompose() for m in placements]
            trans=acc(np.array([p[:] for p,q,s in trs],'f'),'VEC3')
            rot=acc(np.array([(q.x,q.y,q.z,q.w) for p,q,s in trs],'f'),'VEC4')
            scale=acc(np.array([s[:] for p,q,s in trs],'f'),'VEC3')
            ent['extensions']={'EXT_mesh_gpu_instancing':dict(attributes=dict(TRANSLATION=trans,ROTATION=rot,SCALE=scale))}
        J['scenes'][0]['nodes'].append(len(J['nodes']))
        J['meshes'].append(dict(name=label,primitives=prim)); J['nodes'].append(ent)
    node('gate',[(me,Matrix.Identity(4))])
    for name,(parts,placements) in facade6.kits.items(): node(name,parts,placements)
    raw.extend(b'\0'*(-len(raw)%4)); J['buffers']=[dict(byteLength=len(raw))]
    js=json.dumps(J,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    with open(path,'wb') as f:
        f.write(struct.pack('<4sIII4s',b'glTF',2,len(js)+len(raw)+28,len(js),b'JSON'))
        f.write(js); f.write(struct.pack('<I4s',len(raw),b'BIN\0')); f.write(raw)
    print('## mesh',triangle_count,'unique triangles',os.path.getsize(path),'bytes',flush=True)
