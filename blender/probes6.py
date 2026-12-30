"""從瀏覽器用的靜態光照貼圖取樣。執行 col6.py 後執行 probes6.py <site>。"""
import json, base64, struct, sys, math
from pathlib import Path
import bpy, cv2, numpy as np
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree

root=Path(sys.argv[1])/'assets'
meta=json.loads((root/'meta.json').read_bytes())
def jpg(name):
    rgb=cv2.imread(str(root/(name+'.jpg')))[:,:,::-1]
    return (rgb.astype('f')/255)**2

def save(name,x,scale,quality):
    rgb=(np.sqrt(np.clip(x/scale,0,1))*255+.5).astype('uint8')
    p=root/(name+'.jpg')
    if not cv2.imwrite(str(p),rgb[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,quality,cv2.IMWRITE_JPEG_OPTIMIZE,1]):
        raise IOError(p)
    print('##',name,x.shape,p.stat().st_size,flush=True)

def read(name):
    data=base64.b64decode(json.loads((root/(name+'.json')).read_bytes())['glb'])
    n=struct.unpack_from('<I',data,12)[0]
    j=json.loads(data[20:20+n])
    def attr(i):
        a=j['accessors'][i]; b=j['bufferViews'][a['bufferView']]
        dt=np.dtype({5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']])
        k=dict(VEC2=2,VEC3=3,VEC4=4,SCALAR=1)[a['type']]
        off=28+n+b.get('byteOffset',0)+a.get('byteOffset',0)
        x=np.ndarray((a['count'],k),dt,data,off,strides=(b.get('byteStride',dt.itemsize*k),dt.itemsize))
        return x.astype('f')/np.iinfo(dt).max if a.get('normalized') else x
    for node in j['nodes']:
        if node['name']=='buttress': continue  # 移動的構件不烘進探針
        batch=node.get('extensions',{}).get('EXT_mesh_gpu_instancing')
        for p in j['meshes'][node['mesh']]['primitives']:
            a=p['attributes']; idx=attr(p['indices']).reshape(-1,3)
            mat=j['materials'][p['material']]['name']
            xyz=attr(a['POSITION']); uv=attr(a['TEXCOORD_0']) if 'TEXCOORD_0' in a else np.zeros((len(xyz),2),'f')
            if batch:
                if mat!='lens': continue
                at=batch['attributes']
                for t,q,s in zip(*(attr(at[k]) for k in ('TRANSLATION','ROTATION','SCALE'))):
                    r=np.asarray(Quaternion((q[3],*q[:3])).to_matrix(),'f')
                    yield mat,(xyz*s)@r.T+t,uv,idx
            else: yield mat,xyz,uv,idx

def build():
    xyz=[]; uv=[]; triangles=[]; ids=[]; count=0
    for i,name in enumerate(('gate','hall')):
        for mat,p,t,idx in read(name):
            xyz.append(p); uv.append(t); triangles.append(idx.astype('i')+count)
            ids.extend([2 if mat in ('lens','lamp') else i]*len(idx)); count+=len(p)
    idx=np.concatenate(triangles); points=np.concatenate(xyz)
    bvh=BVHTree.FromPolygons(points.tolist(),idx.tolist(),all_triangles=True)
    return bvh,points[idx],np.concatenate(uv)[idx],np.array(ids,'i')

def lm(name):
    k=meta[name]
    d=jpg(name+'_D')*k['D']*(1.7 if name=='gate' else 1.5)
    a=jpg(name+'_A')*k['A']*(.24 if name=='gate' else 1.25 if name=='hall' else 2.2)
    if name!='floor': a*=np.array([1,.70,.43],'f')
    # 輻照度先乘表面的漫反射率，光源本身用另外的材質編號。
    return (d+a)*np.array([.34,.317,.30] if name!='floor' else [.35,.253,.20],'f')

bvh,points,uv,ids=build()
maps=[lm(name) for name in ('gate','hall','floor')]
sky=jpg('sky_dk')*meta['sky']['dk']
def sample(t,q):
    h,w=t.shape[:2]; x,y=np.clip(q,0,.999999).T
    return t[(h*y).astype('i'),(w*x).astype('i')]

def trace(origins,rays):
    # mathutils 的 BVH 回傳面索引，依交點的重心座標內插貼圖。
    hits=np.empty((len(rays),4),'f')
    for i,(o,d) in enumerate(zip(origins,rays)):
        p,_,f,_=bvh.ray_cast(Vector(o),Vector(d),280)
        if f is None: hits[i,3]=-1
        else: hits[i]=(*p,f)
    idx=hits[:,3].astype('i')
    c=np.empty((len(rays),3),'f')
    skyward=(idx<0)&(rays[:,1]>=0)
    d=rays[skyward]
    q=np.stack([np.arctan2(d[:,0],-d[:,2])/(2*math.pi)+.5,np.arccos(d[:,1])/(math.pi*1629/3072)],axis=1)
    c[skyward]=sample(sky,q)
    g=(idx<0)&~skyward
    o=origins[g]; d=rays[g]; p=o-d*(o[:,1]/d[:,1])[:,None]
    c[g]=sample(maps[2],(p[:,[0,2]]+[64,140])/[128,184])
    c[(idx>=0)&(ids[idx]==2)]=[2.85,1.92,1.15]
    dot=lambda a,b: (a*b).sum(1)
    for k in (0,1):
        m=(idx>=0)&(ids[idx]==k); t=idx[m]; a,b,z=points[t].transpose(1,0,2)
        n=np.cross(b-a,z-a); n/=np.maximum(dot(n,n),1e-22)[:,None]; p=hits[m,:3]-a
        u=dot(np.cross(p,z-a),n); v=dot(np.cross(b-a,p),n)
        st=(uv[t]*np.stack([1-u-v,u,v],1)[:,:,None]).sum(1)
        c[m]=sample(maps[k],st)
    return c

# 16 層，每層 32×40。上下半球各一份，著色器依表面朝向混合。
X,Y,Z,N=32,16,40,128
yy,zz,xx=np.meshgrid(np.linspace(.4,70,Y),np.linspace(-138,26,Z),np.linspace(-60,60,X),indexing='ij')
pos=np.stack([xx,yy,zz],-1).reshape(-1,3)
t=np.arange(N); az=t*2.39996322973; y=(t+.5)*2/N-1; r=np.sqrt(1-y*y)
rays=np.stack([r*np.sin(az),y,-r*np.cos(az)],axis=1).astype('f')
cells=[]
for o in np.split(pos,40):
    col=trace(np.repeat(o,N,axis=0),np.tile(rays,(len(o),1))).reshape(-1,2,N//2,3)
    cells.append(np.minimum(col,.68).mean(2))
field=np.concatenate(cells).reshape(Y,Z,X,2,3)
# 很靠近燈帶時，混合相鄰的探針以免一條射線造成閃爍。
for i in range(Y):
    for j in range(2): field[i,:,:,j]=cv2.GaussianBlur(field[i,:,:,j],(3,3),.59)
save('irradiance',field.transpose(3,0,1,2,4).reshape(2*Y*Z,X,3),.30,98)
# 一張圖上下排列四個等距圓柱投影，分別對應左右牆、門口與塔內。
w,h=640,320
v,u=np.mgrid[:h,:w]
a=((u+.5)/w-.5)*2*math.pi; b=(v+.5)/h*math.pi
r=np.stack([np.sin(a)*np.sin(b),np.cos(b),-np.cos(a)*np.sin(b)],-1).reshape(-1,3)
imgs=[]
for p in ((-22,4,14),(0,4,13),(22,4,14),(0,24,-74)):
    img=trace(np.broadcast_to(p,r.shape),r).reshape(h,w,3)
    imgs.append(img)
save('reflection',np.concatenate(imgs),1.5,91)
