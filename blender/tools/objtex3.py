"""objtex3.py <objects/textures> <輸出 assets/tex> <世界編號>…：每種表面只存一次，所有世界共用
每種表面一張直條 WebP，由上而下是底色、法線 x、法線 y、粗糙、金屬，每格 384。世界需要哪幾種寫在 obj<N>.json 的 _.tx。"""
import cv2,numpy as np,sys,os,json
D,O,*W=sys.argv[1:]; S=384; os.makedirs(O,exist_ok=True); A=os.path.dirname(O.rstrip('/')); n=set(x for w in W for k in json.load(open(f'{A}/obj{w}.json'))['_']['tx'] for x in k.split('|') if x)
def rd(f,d):
    p=f'{D}/{f}.png'; return cv2.resize(cv2.imread(p),(S,S),interpolation=cv2.INTER_AREA) if os.path.exists(p) else np.full((S,S,3),d,np.uint8)
g=lambda a:np.repeat(a[...,None],3,2)
for t in sorted(n):
    c,N,R=rd(t,255),rd(t+'-n',(255,128,128)),rd(t+'-mr',255); cv2.imwrite(f'{O}/{t}.webp',np.vstack([c,g(N[...,2]),g(N[...,1]),g(R[...,1]),g(R[...,0])]),[cv2.IMWRITE_WEBP_QUALITY,82])
print(len(n),'種',sum(os.path.getsize(f'{O}/{f}') for f in os.listdir(O))//1000,'KB')
