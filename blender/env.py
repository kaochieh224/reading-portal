import cv2,numpy as np
for t in('dk','dy'):
    a=cv2.imread(f'/tmp/pano/{t}.hdr',-1).astype(np.float32); h,w=a.shape[:2]; b=np.zeros((w//2,w,3),np.float32); b[:h]=a; b[h:]=a[-60:].mean((0,1)); m=np.median(b[:h//2].max(2)); print(t,a.shape,'zenith',a[:200].mean((0,1))[::-1],'hor front',a[h-230:h-200,w//2-100:w//2+100].mean((0,1))[::-1],'gnd',a[-60:].mean((0,1))[::-1],a.max())
    cv2.imwrite(f'/tmp/pano/env_{t}.hdr',cv2.resize(b,(2048,1024),interpolation=cv2.INTER_AREA))
