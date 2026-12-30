"""黏土表面貼圖（可無縫拼接）：指紋、壓痕、刮刀痕、細顆粒。RG＝法線，B＝凹處"""
import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
S=1024; rs=np.random.RandomState(3); H=np.zeros((S,S),np.float32); g=lambda s,a: (lambda x: x/x.std()*a)(gaussian_filter(rs.normal(size=(S,S)).astype(np.float32),s,mode='wrap'))
H+=g(90,.55)+g(34,.30)+g(11,.07)+g(1.1,.012); Y,X=np.mgrid[0:S,0:S].astype(np.float32)
for i in range(34): # 指紋：同心或迴旋的脊線，外圍漸淡，中間微凹
    cx,cy=rs.rand(2)*S; a=rs.rand()*6.28; r=rs.uniform(58,88); dx=(X-cx+S/2)%S-S/2; dy=(Y-cy+S/2)%S-S/2; u=(dx*np.cos(a)+dy*np.sin(a))/r; v=(-dx*np.sin(a)+dy*np.cos(a))/(r*1.35); d=np.sqrt(u*u+v*v); m=np.clip(1-d,0,1)**.6*(d<1); w=.10*np.sin(u*5+i)+.07*np.sin(v*7+i*2); q=np.sqrt((u*.95+w)**2+(v*.72+.28+w*.5)**2); H+=-m*.55*(1-d*d)+np.sin(q*r*.78)*m*.085*rs.uniform(.5,1.1)
for i in range(40): # 刮刀痕
    cx,cy=rs.rand(2)*S; a=rs.rand()*6.28; l,w=rs.uniform(60,190),rs.uniform(3,9); dx=(X-cx+S/2)%S-S/2; dy=(Y-cy+S/2)%S-S/2; u=dx*np.cos(a)+dy*np.sin(a); v=-dx*np.sin(a)+dy*np.cos(a)+u*u*.0009*rs.uniform(-1,1); H-=np.exp(-(v/w)**2)*np.clip(1-(u/l)**2,0,1)*.20*rs.uniform(.4,1)
for i in range(60): cx,cy=rs.rand(2)*S; dx=(X-cx+S/2)%S-S/2; dy=(Y-cy+S/2)%S-S/2; H-=np.exp(-(dx*dx+dy*dy)/rs.uniform(12,60))*.25
gx=(np.roll(H,-1,1)-np.roll(H,1,1))*3.2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*3.2; cav=H-gaussian_filter(H,14,mode='wrap'); im=np.stack([gx*127+127.5,gy*127+127.5,cav/cav.std()*36+140],-1); Image.fromarray(im.clip(0,255).astype('u1')).save('../../../site/worlds/w01/clay.jpg',quality=88)
