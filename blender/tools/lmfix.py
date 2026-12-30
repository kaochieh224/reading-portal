import cv2,numpy as np,sys
def fix(p,o,K=9,S=2.2):
    i=cv2.imread(p).astype(np.float32); g=i.max(2); k=np.ones((K,K),np.uint8)
    m=(cv2.erode(g,np.ones((3,3),np.uint8))>5) if 0 else g>7
    cov=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,k)>0; good=m&(g>cv2.blur(g*m,(9,9))/np.maximum(cv2.blur(m.astype(np.float32),(9,9)),1e-3)*.62)   # 缺樣本的黑點與其 JPEG 暈
    w=good.astype(np.float32); s=lambda x:cv2.GaussianBlur(x,(0,0),S); f=s(i*w[...,None])/np.maximum(s(w),1e-3)[...,None]
    r=np.where((cov&~good)[...,None],f,i); r=np.where(cov[...,None],r,cv2.dilate(r,k)); cv2.imwrite(o,np.clip(r,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); return r
if __name__=='__main__':
    for p,o in zip(sys.argv[1::2],sys.argv[2::2]): fix(p,o)
