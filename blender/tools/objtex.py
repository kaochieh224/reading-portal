import cv2,numpy as np
D='/tmp/objtex/'; TX=['steel','nickel','brass','lacquer','grain','hide','stencil','timber','twill','washi','slip']; S=512; c=[];n=[];m=[]
rd=lambda f:cv2.resize(cv2.imread(D+f),(S,S),interpolation=cv2.INTER_CUBIC)
for t in TX:
    q='nickel' if t=='brass' else t; c.append(rd(t+'.png')); N=rd(q+'-n.png'); R=rd(q+'-mr.png'); n.append(np.stack([R[...,1],N[...,1],N[...,2]],-1)); m.append(R[...,0])   # BGR → r=nx g=ny b=rough
o='/tmp/site3/assets/obj_'
cv2.imwrite(o+'c.jpg',np.vstack(c),[1,86]); cv2.imwrite(o+'n.jpg',np.vstack(n),[1,88]); cv2.imwrite(o+'m.jpg',cv2.resize(np.vstack(m),(256,256*len(TX))),[1,82])
