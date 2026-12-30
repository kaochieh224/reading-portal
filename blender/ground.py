import numpy as np,cv2
from scipy.spatial import cKDTree
N=2048; rng=np.random.default_rng(5)
def nz(f,seed,oct=5):
    r=np.random.default_rng(seed); o=np.zeros((N,N),np.float32); a=1.
    for k in range(oct):
        g=r.random((f,f)).astype(np.float32); g=np.pad(g,2,mode='wrap'); s=N//f; big=cv2.resize(g,((f+4)*s,)*2,interpolation=cv2.INTER_CUBIC); o+=a*big[2*s:2*s+N,2*s:2*s+N]; a*=.5; f*=2
    return (o-o.min())/(o.max()-o.min())
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
def vor(n,warp,seed):
    r=np.random.default_rng(seed); g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)+.5+(r.random((n*n,2))-.5)*.92
    P=np.concatenate([g+np.array([i,j])*n for i in(-1,0,1) for j in(-1,0,1)]); ids=np.tile(np.arange(n*n),9)
    wx=(nz(16,seed+1)-.5)*warp+(nz(64,seed+3)-.5)*warp*.30; wy=(nz(16,seed+2)-.5)*warp+(nz(64,seed+4)-.5)*warp*.30
    q=np.stack([xx/N*n+wx,yy/N*n+wy],-1).reshape(-1,2); d,i=cKDTree(P).query(q,k=2,workers=4); a,b=P[i[:,0]],P[i[:,1]]
    e=np.abs(((q-(a+b)/2)*(b-a)).sum(1))/np.linalg.norm(b-a,axis=1); return e.reshape(N,N).astype(np.float32),ids[i[:,0]].reshape(N,N)
e1,c1=vor(15,.42,10); e2,c2=vor(34,.40,20)
w1=.026+.075*nz(8,31)**2; w2=.022+.075*nz(8,32)**2.2; keep=nz(8,33)
k1=np.clip(1-e1/w1,0,1); k2=np.clip(1-e2/w2,0,1)*np.clip((keep-.26)*5,0,1); crack=np.clip(np.maximum(k1,k2*.85),0,1); crack=crack*crack*(3-2*crack)
r=np.random.default_rng(9); h1=r.random(15*15)[c1]; h2=r.random(34*34)[c2]
edge=np.minimum(e1/.16,e2/.11+(1-np.clip((keep-.26)*5,0,1))); curl=np.exp(-np.clip(edge,0,9)*2.2)  # 泥片邊緣微微翹起
grain=nz(256,40,3); fine=r.normal(0,1,(N,N)).astype(np.float32); fine=cv2.GaussianBlur(fine,(0,0),.8,borderType=cv2.BORDER_WRAP if False else cv2.BORDER_REFLECT); big=nz(4,41)
H=.55+.10*h1+.05*h2+.16*curl*(1-crack)+.05*grain+.02*fine-.75*crack
gx=np.roll(H,-1,1)-np.roll(H,1,1); gy=np.roll(H,-1,0)-np.roll(H,1,0); nx,ny=-gx*5.5,-gy*5.5; l=np.sqrt(nx*nx+ny*ny+1)
base=np.array([.545,.445,.375]); tone=(.80+.16*h1+.09*h2+.22*(big-.5)+.16*(grain-.5)+.035*fine+.10*curl)[...,None]; alb=base*tone*(1+np.stack([.03*(h2-.5),0*h2,-.06*(h2-.5)],-1)); dark=np.array([.10,.070,.052]); alb=alb*(1-crack[...,None]*.93)+dark*crack[...,None]*.6
ao=1-.45*np.clip(cv2.GaussianBlur(crack,(0,0),7),0,1)*(1-crack); alb*=ao[...,None]
cv2.imwrite('/tmp/site2/assets/ground.jpg',(np.clip(alb,0,1)[...,::-1]*255).astype(np.uint8),[1,84]); cv2.imwrite('/tmp/site2/assets/ground_n.jpg',(np.clip(np.stack([crack,ny/l*.5+.5,nx/l*.5+.5],-1),0,1)*255).astype(np.uint8),[1,84])
print(alb.mean((0,1)))
