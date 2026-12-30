"""暮色與日景全景：大氣散射＋侵蝕地形（Cycles），再疊上大氣透視與受光雲層"""
import cv2,numpy as np,json; rng=np.random.default_rng(2); OUT='/tmp/site3/assets/'; import os; os.makedirs(OUT,exist_ok=True)
Zr=cv2.imread('/tmp/pano/dk_z.hdr',-1)[...,0]; h,w=Zr.shape; el=np.radians(90-(np.arange(h)+.5)/3072*180)[:,None].astype(np.float32); az=((np.arange(w)+.5)/w*2*np.pi-np.pi)[None].astype(np.float32); sky=Zr<1
dx,dy,dz=np.cos(el)*np.sin(az),np.cos(el)*np.cos(az),np.sin(el)*np.ones_like(az)
def lat(n,s): return np.random.default_rng(s).random((n,n)).astype(np.float32)
def vn(x,y,s,n=256):
    g=lat(n,s); xi=np.floor(x).astype(int);yi=np.floor(y).astype(int); u=x-xi;v=y-yi; u=u*u*(3-2*u);v=v*v*(3-2*v); a=lambda i,j:g[(yi+j)%n,(xi+i)%n]; return (a(0,0)*(1-u)+a(1,0)*u)*(1-v)+(a(0,1)*(1-u)+a(1,1)*u)*v
def fbm(x,y,s,o=7,g=.52):
    r=0;a=.5
    for k in range(o): r=r+a*vn(x,y,s+k); x,y=x*1.93*.86-y*1.93*.51+3.1,x*1.93*.51+y*1.93*.86+7.7; a*=g
    return r
t=1/np.maximum(dz,.012); H=np.hypot(dx*t,dy*t); X=dx*t*.42; Y=dy*t*.42  # 投到雲層平面
wx=fbm(X*.7+9,Y*.7,20,4)-.5; wy=fbm(X*.7,Y*.7+5,30,4)-.5
c1=fbm(X*.55+wx*1.6+wy*.3,Y*1.5+wy*1.9,40,8,.56); c2=fbm(X*2.1+wx*2.2,Y*3.6+wy*2.6,60,7,.58)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
cov=ss(.50,.74,c1*.72+c2*.28)*ss(.0,.11,dz); cov*=1-.55*ss(.5,1,dz)
cir=ss(.52,.80,fbm(X*.35+wx*2.4,Y*3.4+wy*.8,80,8,.6))*.42*ss(.02,.18,dz)
sun=np.exp(-(az/.85)**2)
A=json.loads('{}')
def out(name,img,scale):
    mx=float(np.percentile(img,99.95)); e=np.sqrt(np.clip(img/mx,0,1))*255; e+=(rng.random(e.shape)-.5)*1.1; cv2.imwrite(OUT+name+'.jpg',np.clip(e+.5,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); A[name]={'mx':mx,'k':scale}; print(name,mx,os.path.getsize(OUT+name+'.jpg'))
# 暮色
k=1.45; a=cv2.imread('/tmp/pano/dk.hdr',-1)[...,::-1]*k; e=np.degrees(el)
glow=lambda s,az0:np.exp(-np.maximum(e,0)/s)*np.exp(-(az/az0)**2)
S=a*np.array([.86,.72,.80],np.float32); S=S*(1-.78*glow(10,1.5)[...,None])
S=S+glow(2.6,1.0)[...,None]*np.array([.95,.30,.060])+glow(6.5,1.25)[...,None]*np.array([.50,.125,.062])+glow(15,1.7)[...,None]*np.array([.115,.036,.070])
lit=np.array([1.0,.30,.12])*(np.exp(-e/8)*sun*1.05)[...,None]+np.array([.30,.085,.13])*(np.exp(-e/22)*(.25+.75*sun))[...,None]+np.array([.012,.016,.036])
edge=np.clip(1.6-cov*1.15,.25,1.5)[...,None]; S=S*(1-cov[...,None]*.80)+lit*edge*cov[...,None]*.80; S=S*(1-cir[...,None]*.5)+lit*cir[...,None]*.8
hz=S[int(h-3072*.045)][None]*np.array([.40,.40,.62]); hzc=cv2.GaussianBlur(np.repeat(hz,3,0).astype(np.float32),(0,0),60)[1][None]
T=a*np.array([.95,.74,.72]); f=(1-np.exp(-Zr/11000))[...,None]*.85; T=T*(1-f)+hzc*f; out('sky_dk',np.where(sky[...,None],S,T).astype(np.float32),k)
# 日景：參考圖的灰藍薄霧
k=.105; a=cv2.imread('/tmp/pano/dy.hdr',-1)[...,::-1]; a=np.minimum(a,30)*k; g=a.mean(2,keepdims=True); S=(a*.52+g*.48)*np.array([.93,.93,1.0]); hz=np.array([.88,.86,.86]); q=np.exp(-np.maximum(e,0)/9)[...,None]; S=S*(1-q*.8)+hz*q*.8; S=S*(.72+.28*q)
cl=ss(.46,.80,c1*.6+c2*.4)*ss(.01,.2,dz); S=S*(1-cl[...,None]*.45)+np.array([.86,.86,.88])*(.72+.35*(c2[...,None]))*cl[...,None]*.45
T=a*np.array([1.0,.93,.88]); f=(1-np.exp(-Zr/9000))[...,None]*.92; T=T*(1-f)+hz*.95*f; out('sky_dy',np.where(sky[...,None],S,T).astype(np.float32),k)
json.dump(A,open('/tmp/pano/sky.json','w'))
v=[]
for n in('sky_dk','sky_dy'):
    i=cv2.imread(OUT+n+'.jpg').astype(np.float32)/255; x=(i*i*A[n]['mx']); x=x*.9; y=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14); v.append((np.clip(y,0,1)**(1/2.2)*255).astype(np.uint8)[h-950:h,1700:4500])
cv2.imwrite('/tmp/s3/s.jpg',cv2.resize(np.vstack(v),None,fx=.7,fy=.7))
# 烘焙用環境：與畫面同一套調色；avg＝水平平均（給朝向不一的漂浮書架）
def toenv(img,name,gnd):
    full=np.zeros((3072,img.shape[1],3),np.float32); full[:h]=img; full[h:]=np.array(gnd,np.float32); lo=np.array(gnd,np.float32); full[int(3072*.5):]=lo
    s=cv2.resize(full,(1024,512),interpolation=cv2.INTER_AREA)[...,::-1]; cv2.imwrite(f'/tmp/pano/ge_{name}.hdr',s); av=np.repeat(s.mean(1,keepdims=True),1024,1)*.75+s*.25; cv2.imwrite(f'/tmp/pano/ge_{name}_avg.hdr',av)
import sys
for n,g in(('sky_dk',(.040,.020,.034)),('sky_dy',(.50,.39,.31))):
    i=cv2.imread(OUT+n+'.jpg')[...,::-1].astype(np.float32)/255; toenv(i*i*A[n]['mx'],n[-2:],g)
