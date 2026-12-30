"""objzip.py <site/assets> <世界編號>…：把 obj<N>.json 與 obj/<N>_*.json 裡的模型無損壓縮（重排頂點、差值、拆位元組、deflate）
解碼在 site/objects.js 的 unzip()。只重排頂點順序，外形、顏色與三角形完全不變。"""
import os,json,sys,glob,base64,zlib,numpy as np
from concurrent.futures import ProcessPoolExecutor
def parse(q):
    b=base64.b64decode(q['d']); n=q['n']; w=2 if n<65536 else 4
    return [np.frombuffer(b,'u1',n*t,o*n).reshape(n,t)[:,:s] for o,t,s in((0,8,6),(8,4,3),(12,4,4),(16,4,3),(20,4,4))],np.frombuffer(b,'<u%d'%w,q['i'],24*n).astype(np.int64)
def planes(a,w):  # a: n×k 整數，w 位元組寬；逐頂點差值後拆成位元組平面
    d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),a.dtype)); 
    d=((d.astype(np.int64)+(1<<(8*w-1)))%(1<<(8*w)))-(1<<(8*w-1)); z=np.where(d>=0,2*d,-2*d-1).astype(np.uint32)
    return b''.join(((z[:,c]>>(8*k))&255).astype('u1').tobytes() for c in range(a.shape[1]) for k in range(w))
def pack(q):
    V,I=parse(q); n=q['n']; u,f,inv=np.unique(I,return_index=True,return_inverse=True); o=u[np.argsort(f)]; r=np.empty(n,np.int64); r[o]=np.arange(len(o)); J=r[I]; m=len(o)
    P=V[0][o].copy().view('<u2').astype(np.int64); U=V[2][o].copy().view('<u2').astype(np.int64)
    hw=np.maximum.accumulate(np.r_[-1,J[:-1]])+1; D=(hw-J).astype(np.uint32); w=1+(D.max()>255)+(D.max()>65535)
    raw=planes(P,2)+planes(V[1][o].view('i1').astype(np.int64),1)+planes(U,2)+planes(V[3][o].astype(np.int64),1)+planes(V[4][o].astype(np.int64),1)+b''.join(((D>>(8*k))&255).astype('u1').tobytes() for k in range(w))
    c=zlib.compressobj(9,zlib.DEFLATED,-15); z=c.compress(raw)+c.flush(); e={k:v for k,v in q.items() if k!='d'}; e.update(n=int(m),c=base64.b64encode(z).decode(),w=int(w)); return e
def one(f):
    J=json.load(open(f)); a=len(json.dumps(J)); 
    if 'd' in J: J=pack(J)
    else:
      for k,q in J.items():
        if k!='_' and 'd' in q: J[k]=pack(q)
    s=json.dumps(J,ensure_ascii=False,separators=(',',':')); open(f,'w').write(s); return a,len(s)
if __name__=='__main__':
    A=sys.argv[1]; F=[f for N in sys.argv[2:] for f in [f'{A}/obj{N}.json',*glob.glob(f'{A}/obj/{N}_*.json'),*([f for f in glob.glob(f'{A}/obj/*.json') if '_' not in os.path.basename(f)] if N=='8' else [])]]
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(one,F))
    print(len(F),'檔',sum(r[0] for r in R)//1000,'KB →',sum(r[1] for r in R)//1000,'KB')
