"""tile.py out.jpg cols width in1 in2 ... 拼圖"""
import cv2,numpy as np,sys
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[cv2.imread(f) for f in sys.argv[4:]]; h=int(I[0].shape[0]*w/I[0].shape[1]); I=[cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA) for i in I]
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]),[1,88])
