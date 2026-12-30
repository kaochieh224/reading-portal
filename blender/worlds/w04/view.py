"""快速檢視：用光線投射把網格算成圖，不必開瀏覽器"""
import numpy as np, pickle, sys
from PIL import Image
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
F=np.float32
def view(m,eye,at,fov=50,W=640,H=400,E=None,up=(0,1,0),sun=(.4,.7,.6)):
    sc=rs.EmbreeScene(); TriangleMesh(sc,m['V'][m['F']].astype(F)); e,a=np.array(eye,float),np.array(at,float); f=a-e; f/=np.linalg.norm(f); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f); t=np.tan(np.radians(fov/2)); x=(np.arange(W)+.5)/W*2-1; y=1-(np.arange(H)+.5)/H*2; X,Y=np.meshgrid(x*t*W/H,y*t); D=(f+X[...,None]*r+Y[...,None]*u).reshape(-1,3).astype(F); O=np.tile(e.astype(F),(len(D),1)); h=sc.run(O,D,output=1); g=h['primID']; ok=g>=0; im=np.tile(np.array([.62,.8,.75]),(len(D),1)); T=m['F'][g[ok]]; b=np.stack([1-h['u'][ok]-h['v'][ok],h['u'][ok],h['v'][ok]],1)[...,None]; N=(m['N'][T]*b).sum(1); C=(m['C'][T]*b).sum(1); s=np.array(sun)/np.linalg.norm(sun)
    L=(E[T]*b).sum(1) if E is not None else (np.maximum(N@s,0)*.75+.3+.15*N[:,1])[:,None]; im[ok]=np.clip(C*L,0,1)**(1/2.2); return Image.fromarray((im.reshape(H,W,3)*255).astype('u1'))
def sheet(ims,cols,fn): w,h=ims[0].size; n=len(ims); S=Image.new('RGB',(w*cols,h*((n+cols-1)//cols))); [S.paste(i,(k%cols*w,k//cols*h)) for k,i in enumerate(ims)]; S.save(fn)
