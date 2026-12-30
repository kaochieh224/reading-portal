"""沙漠盆地高程：域扭曲脊狀噪聲＋熱力與水力侵蝕近似，中央是平坦鹽漠"""
import numpy as np, cv2
N=1536; EXT=16000.; rng=np.random.default_rng(4)
def noise(freq,seed):
    r=np.random.default_rng(seed); n=int(freq)+3; g=r.random((n,n)).astype(np.float32); x=np.linspace(0,freq,N,dtype=np.float32); xi=x.astype(int); f=x-xi; f=f*f*f*(f*(f*6-15)+10)
    a=g[xi][:,xi]*(1-f)[None]+g[xi][:,xi+1]*f[None]; b=g[xi+1][:,xi]*(1-f)[None]+g[xi+1][:,xi+1]*f[None]; return (a*(1-f)[:,None]+b*f[:,None])*2-1
def remap(a,dx,dy): y,x=np.mgrid[0:N,0:N].astype(np.float32); return cv2.remap(a,x+dx.astype(np.float32),y+dy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
wx=noise(4,1)*70+noise(11,2)*22; wy=noise(4,3)*70+noise(11,4)*22
h=np.zeros((N,N),np.float32); amp=1; w=1
for o in range(9): n=1-np.abs(noise(5*2.03**o,10+o)); n=n*n; h+=n*amp*w; w=np.clip(n*1.5,0,1); amp*=.48
h=remap(h/h.max(),wx,wy); y,x=np.mgrid[0:N,0:N]; X=(x/N-.5)*EXT; Y=(y/N-.5)*EXT; R=np.hypot(X*.92,Y); az=np.arctan2(X,Y)
front=np.exp(-(az/.42)**2)   # 正前方留低，讓地平線的光透出來
m=np.clip((R-2300-900*noise(6,40))/3000,0,1); m=m*m*(3-2*m); H=h**1.55*m*(1250-880*front)+m*60
# 台地階層
s=(H+noise(9,70)*55)/120; H=H+.20*120*0+.0*H; H=.80*H+.20*(-noise(9,70)*55+120*(np.floor(s)+np.clip((s-np.floor(s))*2.2-.6,0,1)))*1.0
# 水力侵蝕：雨滴逐顆沖刷、搬運、沉積
import numba as nb
@nb.njit(fastmath=True)
def erode(H,n,seed,cs):
    np.random.seed(seed); N=H.shape[0]
    for _ in range(n):
        x=np.random.random()*(N-4)+1; y=np.random.random()*(N-4)+1; dx=dy=0.; sp=1.; wa=1.; sd=0.
        for _ in range(70):
            i=int(x); j=int(y); u=x-i; v=y-j; a=H[j,i];b=H[j,i+1];c=H[j+1,i];d=H[j+1,i+1]; gx=((b-a)*(1-v)+(d-c)*v)/cs; gy=((c-a)*(1-u)+(d-b)*u)/cs; h0=a*(1-u)*(1-v)+b*u*(1-v)+c*(1-u)*v+d*u*v
            dx=dx*.08-gx*.92; dy=dy*.08-gy*.92; l=(dx*dx+dy*dy)**.5
            if l<1e-6: break
            dx/=l; dy/=l; x+=dx; y+=dy
            if x<1 or y<1 or x>=N-2 or y>=N-2: break
            i2=int(x); j2=int(y); u2=x-i2; v2=y-j2; h1=H[j2,i2]*(1-u2)*(1-v2)+H[j2,i2+1]*u2*(1-v2)+H[j2+1,i2]*(1-u2)*v2+H[j2+1,i2+1]*u2*v2; dh=(h1-h0)/cs
            cap=max(-dh,.01)*sp*wa*9
            if sd>cap or dh>0:
                q=min(dh*cs,sd) if dh>0 else (sd-cap)*.3
                sd-=q; H[j,i]+=q*(1-u)*(1-v);H[j,i+1]+=q*u*(1-v);H[j+1,i]+=q*(1-u)*v;H[j+1,i+1]+=q*u*v
            else:
                q=min((cap-sd)*.35,-dh*cs); sd+=q
                H[j,i]-=q*(1-u)*(1-v);H[j,i+1]-=q*u*(1-v);H[j+1,i]-=q*(1-u)*v;H[j+1,i+1]-=q*u*v
            sp=(max(sp*sp-dh*4,0))**.5; wa*=.985
H=H.astype(np.float64); erode(H,900000,3,EXT/N); H=H.astype(np.float32)
H+=(noise(300,60)*2.2+noise(640,61)*1.2)*np.clip(m*3,0,1); H+=noise(40,62)*.5*(1-m); np.save('/tmp/pano/H.npy',H.astype(np.float32)); print(H.min(),H.max())
v=((H-H.min())/(H.max()-H.min())*255).astype(np.uint8); cv2.imwrite('/tmp/pano/H.png',cv2.resize(v,(700,700)))
