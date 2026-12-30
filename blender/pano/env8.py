"""世界 8 的環境：環狀船塢（軸向＝+Y）。上方是船塢中軸的燈脊，右側（+Y）是巨大行星，另一側是暗星雲"""
import cv2,numpy as np
W,H=1024,512; el=np.pi/2-(np.arange(H)+.5)/H*np.pi; az=(np.arange(W)+.5)/W*2*np.pi-np.pi; el,az=np.meshgrid(el,az,indexing='ij'); d=np.stack([np.cos(el)*np.sin(az),np.cos(el)*np.cos(az),np.sin(el)],-1)
im=np.ones((H,W,3))*np.array([.010,.013,.022]); im+=np.clip(-d[...,1:2],0,1)**2*np.array([.016,.022,.060])
sp=np.exp(-(d[...,0]/.075)**2)*(d[...,2]>0)*np.clip(d[...,2],0,1)**.3; im+=sp[...,None]*np.array([1.0,.80,.58])*.95   # 中軸燈脊
p=np.array([.25,.90,.36]); p/=np.linalg.norm(p); c=(d@p); r=np.arccos(np.clip(c,-1,1)); disk=np.clip((.56-r)/.02,0,1); 
L=np.array([.78,.10,.62]); L/=np.linalg.norm(L); t=(d-p*c[...,None])/.56; n=t-p*np.sqrt(np.clip(1-(t**2).sum(-1),0,1))[...,None]; lit=np.clip((n@L)*1.2+.12,0,1); band=.5+.5*np.sin(n[...,2]*17+np.sin(n[...,2]*41)*.6); col=np.array([.95,.62,.40])*(1-band[...,None])+np.array([.70,.52,.50])*band[...,None]; im=im*(1-disk[...,None])+disk[...,None]*(lit[...,None]*col*.80+.006)
im+=(np.exp(-np.clip(r-.56,0,9)/.05)*(r>.56)*np.clip((d-p*c[...,None])@L*2.2+.2,0,1))[...,None]*np.array([.9,.5,.34])*.35
cv2.imwrite('/tmp/pano/ge_w8.hdr',im[...,::-1].astype(np.float32)); cv2.imwrite('/tmp/s3/w8.jpg',(np.clip(im[...,::-1],0,1)**(1/2.2)*255).astype(np.uint8))
