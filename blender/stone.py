"""玄武岩細部：孔洞、鑿痕、礦脈（可無縫拼接）。stone.jpg: R 高度 G 粗糙 B 反照率變化；stone_n.jpg: 法線"""
import cv2,numpy as np; N=1024; rng=np.random.default_rng(5)
def n2(f,s):
    r=np.random.default_rng(s); g=r.random((f,f)).astype(np.float32); x=np.arange(N)/N*f; i=x.astype(int); t=(x-i).astype(np.float32); t=t*t*(3-2*t); j=(i+1)%f; a=g[i][:,i]*(1-t)+g[i][:,j]*t; b=g[j][:,i]*(1-t)+g[j][:,j]*t; return a*(1-t)[:,None]+b*t[:,None]
def fb(f,s,o=6,g=.5): r=0;a=.5;S=0
def fbm(f,s,o=6,g=.5):
    r=0;a=1;S=0
    for k in range(o): r=r+a*n2(min(f*2**k,N//2),s+k); S+=a; a*=g
    return r/S
h=fbm(4,1,8,.55)*.55
pts=rng.random((2600,2))*N; pit=np.zeros((N,N),np.float32)
for (x,y) in pts:
    r=rng.gamma(1.6,2.0)+1.1; R=int(r*2+2); xs=(np.arange(-R,R+1)+int(x)); ys=(np.arange(-R,R+1)+int(y)); d=np.hypot((xs-x)[None],(ys-y)[:,None]*rng.uniform(.7,1.4)); v=np.clip(1-d/r,0,1)**.7*min(1,r/5); ix=np.ix_(ys%N,xs%N); pit[ix]=np.maximum(pit[ix],v)
h-=pit*.42
yy,xx=np.mgrid[0:N,0:N]; ch=np.sin((xx*8+yy*22)/N*2*np.pi+fbm(6,30,4)*9); m=np.clip((fbm(3,50,4)-.47)*7,0,1); h+=np.clip(ch,-.2,1)*.055*m
rd=1-np.abs(fbm(5,70,6,.55)*2-1); ve=np.clip((rd-.965)/.03,0,1); h-=ve*.05; h+=(rng.random((N,N))-.5)*.05; h=(h-h.min())/(h.max()-h.min())
hb=np.pad(h,8,mode='wrap'); hb=cv2.GaussianBlur(hb,(0,0),.7)[8:-8,8:-8]; gx=(np.roll(hb,-1,1)-np.roll(hb,1,1))*9; gy=(np.roll(hb,-1,0)-np.roll(hb,1,0))*9; l=np.sqrt(gx*gx+gy*gy+1); n=np.stack([-gx/l,-gy/l,1/l],-1)*.5+.5
ro=np.clip(.62+.30*(fbm(7,90,5)-.5)*2+pit*.3-ve*.35,0,1); al=np.clip(.5+(fbm(5,110,7,.6)-.5)*1.5-pit*.35+ve*.45,0,1)
O='/tmp/site3/assets/'; q=[cv2.IMWRITE_JPEG_QUALITY,88]; cv2.imwrite(O+'stone.jpg',(np.stack([al,ro,h],-1)*255).astype(np.uint8),q); cv2.imwrite(O+'stone_n.jpg',(n[...,::-1]*255).astype(np.uint8),q)
