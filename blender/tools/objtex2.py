"""objtex2.py <世界編號> <objects/textures> <輸出資料夾>：依 objpack.py 收集到的清單拼出這個世界的貼圖，每列 8 格、每格 384"""
import cv2,numpy as np,sys,os
W,D,O=sys.argv[1:4]; S=384; L=open(f'/tmp/tx{W}.txt').read().split('\n'); R=-(-len(L)//8)
rd=lambda f,d:cv2.resize(cv2.imread(f'{D}/{f}.png'),(S,S),interpolation=cv2.INTER_AREA) if f and os.path.exists(f'{D}/{f}.png') else np.full((S,S,3),d,np.uint8)
C,N,M=[np.zeros((R*S,8*S,3),np.uint8) for _ in range(3)]
for i,k in enumerate(L):
    c,n,r=k.split('|'); y,x=i//8*S,i%8*S; q=np.s_[y:y+S,x:x+S]; C[q]=rd(c,255); nn=rd(n+'-n' if n else '',(255,128,128)); rr=rd(r+'-mr' if r else '',255)
    N[q]=np.stack([rr[...,1],nn[...,1],nn[...,2]],-1); M[q]=rr[...,:1]
o=f'{O}/obj{W}_'; cv2.imwrite(o+'c.jpg',C,[1,84]); cv2.imwrite(o+'n.jpg',N,[1,76,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); cv2.imwrite(o+'m.jpg',cv2.resize(M[...,0],None,fx=.5,fy=.5),[1,82]); print(len(L),'層',R,'列')
