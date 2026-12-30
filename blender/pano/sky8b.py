"""世界 8 的天空：帶狀雲的氣態行星、薄環、銀河塵帶與星點（sqrt 編碼）"""
import cv2,numpy as np
W,H=4096,2048; rng=np.random.default_rng(8); el=np.pi/2-(np.arange(H)+.5)/H*np.pi; az=(np.arange(W)+.5)/W*2*np.pi-np.pi; el,az=np.meshgrid(el,az,indexing='ij'); el=el.astype(np.float32); az=az.astype(np.float32)
d=np.stack([np.cos(el)*np.sin(az),np.sin(el),-np.cos(el)*np.cos(az)],-1)   # three.js 座標：-Z 在中央
G=[rng.random((64,64,64)).astype(np.float32) for _ in range(3)]
def n3(p,g=0):
    q=p*1.0; i=np.floor(q).astype(np.int32); f=q-i; f=f*f*(3-2*f); r=0; v=G[g]
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): r=r+v[(i[...,0]+a)&63,(i[...,1]+b)&63,(i[...,2]+c)&63]*(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2])
    return r
def fbm(p,o=5,g=0): return sum(n3(p*2**k+k*7.3,g)*.5**(k+1) for k in range(o))
im=np.zeros((H,W,3),np.float32)+np.array([.0016,.0020,.0036])
# 塵帶
pl=np.array([.35,.80,-.48]); pl/=np.linalg.norm(pl); b=np.abs(d@pl); w=fbm(d*3.1+4,6)*1.0; w2=fbm(d*7+11,5,1); milk=np.exp(-(b/.30)**2)*np.clip(w*1.9-.55,0,1)**1.4; dust=np.clip(w2*2.4-.95,0,1)*np.exp(-(b/.16)**2)
im+=(milk*(1-dust*.92))[...,None]*(np.array([.085,.070,.082])*.55+w[...,None]*np.array([.030,.055,.13])*.55); em=np.clip(fbm(d*2.3+31,6,2)*2.6-1.32,0,1)**1.6; im+=(em*(1-dust*.7))[...,None]*np.array([.16,.040,.050])*.42
# 星
for cnt,a,s in((26000,.10,0),(2600,.5,0),(240,2.2,1)):
    z=rng.uniform(-1,1,cnt); t=rng.uniform(0,2*np.pi,cnt); y=((np.arccos(z)/np.pi)*H).astype(int).clip(0,H-1); x=(t/(2*np.pi)*W).astype(int)%W; col=np.array([1,.86,.72])*(1-rng.random((cnt,1)))+np.array([.70,.82,1])*rng.random((cnt,1)); v=(rng.random(cnt)**3*a)[:,None]*col
    L=np.zeros_like(im); np.add.at(L,(y,x),v.astype(np.float32)); L=cv2.GaussianBlur(L,(0,0),.7+s*.55)*(4 if not s else 11); im+=L*(1-dust[...,None]*.8)
# 行星
p=np.array([.62,.10,-.78]); p/=np.linalg.norm(p); R=.80; sR=np.sin(R); ct=d@p; r=np.arccos(np.clip(ct,-1,1)); L=np.array([.30,.42,.85]); L/=np.linalg.norm(L)
dist=1/sR; B=ct*dist; disc=B*B-dist*dist+1; hit=disc>0; t=B-np.sqrt(np.clip(disc,0,None)); n=d*t[...,None]-p*dist
ax=np.array([.42,.88,.22]); ax/=np.linalg.norm(ax); u=np.cross(ax,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(ax,u); lat=n@ax; lon=np.arctan2(n@v,n@u); q=np.stack([np.cos(lon)*2.2,lat*9,np.sin(lon)*2.2],-1); wv=(fbm(q*1.2+3,5)-.5)*.13+(fbm(q*4.1+9,4,1)-.5)*.045; la=lat+wv
band=.5+.5*np.sin(la*19+1.2*np.sin(la*7.3)); b2=.5+.5*np.sin(la*47+wv*30); fine=fbm(np.stack([lon*3,la*60,lon*0],-1),4,2); A=np.array([.74,.19,.022]); C=np.array([.96,.36,.075]); D=np.array([.25,.048,.008]); col=A+(C-A)*band[...,None]; col=col*(1-.38*b2[...,None])+D*(.38*b2[...,None]); col=col*(.72+.56*fine[...,None])
st=np.exp(-(((lon+1.0+np.pi)%(2*np.pi)-np.pi)/.34)**2-((la+.30)/.085)**2); col=col*(1-st[...,None]*.7)+np.array([.30,.05,.015])*st[...,None]*.7
nl=n@L; lit=np.clip(nl*1.05+.04,0,1)**.85; lim=np.clip(-(n*d).sum(-1),0,1); term=np.exp(-((nl+.02)/.13)**2)
pc=col*(lit*(lim**.42))[...,None]*1.30+col*term[...,None]*np.array([.30,.07,.03])*.30+np.array([.0012,.0016,.0030]); aa=np.clip((R-r)*W/(2*np.pi)*.8+.5,0,1)
im=im*(1-aa)[...,None]+np.where(hit[...,None],pc,0)*aa[...,None]
out=np.clip(r-R,0,9); az2=d-p*ct[...,None]; az2/=np.linalg.norm(az2,axis=-1,keepdims=True)+1e-6; s=np.clip((az2@L)*1.25+.22,0,1)**1.3; im+=((np.exp(-out/.010)*.55+np.exp(-out/.055)*.10)*(r>R-.002)*s)[...,None]*np.array([1.0,.44,.14]); im+=(np.exp(-np.clip(R-r,0,9)/.028)*(r<R)*np.clip(nl+.25,0,1)*.30)[...,None]*np.array([1,.46,.16])
# 薄環
den=d@ax; oc=-p*dist; tr=((p*dist)@ax)/np.where(np.abs(den)<1e-5,1e-5,den); X=d*tr[...,None]-p*dist; rr=np.linalg.norm(X,axis=-1); ok=(tr>0)&((~hit)|(tr<t)); rb=np.clip((rr-1.07)/.02,0,1)*np.clip((1.31-rr)/.02,0,1); g=.35+.65*n3(np.stack([rr*46,rr*0,rr*0],-1)); g*=.6+.4*n3(np.stack([rr*170,rr*0+3,rr*0],-1),1); g*=1-.93*np.exp(-((rr-1.20)/.009)**2); al=np.where(ok,rb*g,0)*.60
sh=(X@L); perp=np.linalg.norm(X-L*sh[...,None],axis=-1); shd=np.where((sh<0)&(perp<1),.03,1); im=im*(1-al[...,None])+al[...,None]*np.array([.60,.40,.26])*(shd*.62)[...,None]
# 恆星本身在行星右上外側
c=np.arccos(np.clip(d@L,-1,1)); im+=(np.exp(-(c/.012)**2)*40+np.exp(-c/.03)*.9+np.exp(-c/.16)*.05)[...,None]*np.array([1,.86,.70])
mx=float(np.percentile(im,99.97)); mx=2.2; e=np.sqrt(np.clip(im/mx,0,1))*255+rng.uniform(-.5,.5,im.shape); cv2.imwrite('/tmp/site3/assets/sky8.jpg',e[...,::-1].clip(0,255).astype(np.uint8),[1,90]); print('mx',mx)
v=(np.clip(im*1.5,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]; cv2.imwrite('/tmp/s4/sky8.jpg',np.vstack([cv2.resize(v,(1600,800),interpolation=cv2.INTER_AREA),v[300:1000,1800:3400]]))
