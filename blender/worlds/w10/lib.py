"""青銅沙海的建模工具：距離場、掃掠、帶孔擠出、船殼放樣 → 多次反彈光照烘焙 → 打包。座標與網頁相同（Y 朝上，1 單位＝1 公尺）。頂點欄位：C 底色、R 粗糙度、G 自發光、M 材質編號"""
import numpy as np, json, base64, gzip, multiprocessing as mp, time
from skimage import measure
import fast_simplification as fs
F=np.float32
def hexc(h): c=np.array([int(h[i:i+2],16) for i in (1,3,5)])/255.; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
v=lambda *a: np.array(a,F)
L=lambda q: np.sqrt((q*q).sum(-1))
# ---- 基本形
def sph(c,r): c=v(*c); return lambda p: L(p-c)-r
def ell(c,r): c=v(*c); r=v(*r); return lambda p: (lambda k: k*(k-1)/np.maximum(L((p-c)/(r*r)),1e-6))(L((p-c)/r))
def box(c,h,r=.0): c=v(*c); h=v(*h)-r; return lambda p: (lambda q: L(np.maximum(q,0))+np.minimum(q.max(-1),0)-r)(np.abs(p-c)-h)
def cap(a,b,r1,r2=None):
    a=v(*a); b=v(*b); r2=r1 if r2 is None else r2; ab=b-a; n=(ab*ab).sum()
    def f(p): t=np.clip(((p-a)*ab).sum(-1)/n,0,1); return L(p-a-t[...,None]*ab)-(r1+(r2-r1)*t)
    return f
def cyl(a,b,r,k=0,r2=None): # 圓柱或圓台，k 是圓角
    a=v(*a); b=v(*b); ab=b-a; h=np.sqrt((ab*ab).sum()); u=ab/h; r2=r if r2 is None else r2
    def f(p): q=p-a; y=(q*u).sum(-1); rr=r+(r2-r)*np.clip(y/h,0,1); x=L(q-y[...,None]*u)-rr+k; yy=np.abs(y-h/2)-h/2+k; return np.minimum(np.maximum(x,yy),0)+np.sqrt(np.maximum(x,0)**2+np.maximum(yy,0)**2)-k
    return f
def tor(c,ax,R,r):
    c=v(*c); u=v(*ax); u/=np.sqrt((u*u).sum())
    def f(p): q=p-c; y=(q*u).sum(-1); return np.sqrt((L(q-y[...,None]*u)-R)**2+y*y)-r
    return f
def path(pts,r): # 沿折線的管
    pts=[v(*q) for q in pts]; r=r if hasattr(r,'__len__') else [r]*len(pts); g=[cap(pts[i],pts[i+1],r[i],r[i+1]) for i in range(len(pts)-1)]; return U(*g)
def curve(P,n=6): # Catmull-Rom
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def U(*f,k=0):
    if k<=0: return lambda p: np.minimum.reduce([g(p) for g in f])
    def h(p):
        d=f[0](p)
        for g in f[1:]: e=g(p); t=np.maximum(k-np.abs(d-e),0)/k; d=np.minimum(d,e)-t*t*t*k/6
        return d
    return h
def S(a,b,k=0):
    if k<=0: return lambda p: np.maximum(a(p),-b(p))
    def h(p): d=a(p); e=-b(p); t=np.maximum(k-np.abs(d-e),0)/k; return np.maximum(d,e)+t*t*t*k/6
    return h
def I(a,b): return lambda p: np.maximum(a(p),b(p))
def T(f,t=(0,0,0),R=None,s=1.):
    t=v(*t); R=np.eye(3,dtype=F) if R is None else R.astype(F); return lambda p: f(((p-t)@R)/s)*s
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def lump(p,f,seed=0): # 手捏的不平整，-1..1
    rs=np.random.RandomState(seed); d=0
    for i in range(5): k=rs.normal(size=3); k*=f*(1+i*.45)/np.sqrt((k*k).sum()); d=d+np.sin(p@k.astype(F)+rs.rand()*6.28)*(1/(1+i*.5))
    return d/2.6
# ---- 網格
_g={}
def _comb(p,P,C):
    d=None
    for g,kk in P:
        e=g(p)
        if d is None: d=e
        elif kk>0: t=np.maximum(kk-np.abs(d-e),0)/kk; d=np.minimum(d,e)-t*t*t*kk/6
        else: d=np.minimum(d,e)
    for g,kk in C:
        e=-g(p)
        if kk>0: t=np.maximum(kk-np.abs(d-e),0)/kk; d=np.maximum(d,e)+t*t*t*kk/6
        else: d=np.maximum(d,e)
    a,fr,sd=_g['amp']; return d+lump(p,fr,sd)*a if a else d
def _cull(c,r): # 只留下這一塊附近用得到的零件
    D=np.array([g(c)[0] for g,_ in _g['P']]); m=D.min(); P=[q for q,d in zip(_g['P'],D) if d<max(m,0)+2.2*r+2*q[1]]; return P,[q for q in _g['C'] if q[0](c)[0]<1.1*r+2*q[1]],m
def _ev(b):
    o,vx,n=_g['o'],_g['v'],_g['n']; B=_g['B']; R=vx*B*.87; c=np.array([[o[q]+vx*(b[q]+B/2) for q in range(3)]],F); P,C,m=_cull(c,R); d0=_comb(c,P,C)[0] if P else 1e3
    if abs(d0)>R*1.15+2*_g['amp'][0]: return b,None,d0
    ax=[o[q]+vx*np.arange(s,min(s+B,n[q]),dtype=F) for q,s in enumerate(b)]; X=np.stack(np.meshgrid(*ax,indexing='ij'),-1); return b,_comb(X,P,C).astype(F),d0
def _near(X): return _cull(((X.min(0)+X.max(0))[None]/2).astype(F),float(L(X-(X.min(0)+X.max(0))/2).max())+1e-3+_g['v'])
def _ids(X): P,_,_=_near(X); D=np.stack([g(X) for g,_ in P],0); return np.array([_g['idx'][id(q)] for q in P])[D.argmin(0)]
def _snap(a): # 把邊界點推到兩種顏色等距離的線上
    X,A,B=a; X=X.astype(F).copy(); P,_,_=_near(X); c=_g['cid'][[_g['idx'][id(q)] for q in P]]; e=_g['v']*.3
    def df(x): D=np.stack([g(x) for g,_ in P],0); da=np.where(c[:,None]==A,D,1e3).min(0); db=np.where(c[:,None]==B,D,1e3).min(0); return np.clip(da-db,-1e2,1e2)
    X0=X.copy()
    for _ in range(3): d=df(X); g=np.stack([(df(X+v(*(e*np.eye(3)[i])))-df(X-v(*(e*np.eye(3)[i]))))/(2*e) for i in range(3)],-1); n=(g*g).sum(-1); s_=np.where(n>.02,d/np.maximum(n,.02),0)[:,None]*g; l=L(s_); s_*=np.minimum(1,_g['v']*.8/np.maximum(l,1e-6))[:,None]; X-=s_
    m=L(X-X0)<_g['v']*1.3; return np.where(m[:,None],X,X0)
def _fin(a): # 法線：硬接縫用自己那塊的法線，融合處用整體的
    V=_g['V'][a[0]:a[1]]; vc=_g['vc'][a[0]:a[1]]; e=_g['v']*.6; P,C,_=_near(V); fd=lambda h: np.stack([h(V+v(*(e*np.eye(3)[i])))-h(V-v(*(e*np.eye(3)[i]))) for i in range(3)],-1); N=fd(lambda x:_comb(x,P,C)); D=np.stack([g(V) for g,_ in P],0); ids=np.array([_g['idx'][id(q)] for q in P]); c=_g['cid'][ids]
    ks=np.array([q[1] for q in P]); soft=((D<3*_g['v'])*ks[:,None]).max(0)
    if (vc>=0).any():
        for u in np.unique(vc): 
            Q=[q for q,k in zip(P,c) if k==u]
            if Q: m=(vc==u)&(soft<=0); 
            if Q and m.any(): N=np.where(m[:,None],fd(lambda x:_comb(x,Q,C)),N)
    return N/np.maximum(L(N),1e-9)[:,None],ids[D.argmin(0)]
def _simp(f,V,vc,tris,err=.06): # 整塊一起減面；接縫兩側的點會一起移動，不會裂開
    if tris and len(f)>tris*1.05: import meshoptimizer as mo; V=np.ascontiguousarray(V,F); d=np.zeros(f.size,np.uint32); n=mo.simplify(d,np.ascontiguousarray(f.ravel(),np.uint32),V,target_index_count=int(tris)*3,target_error=err,options=0); f=d[:n].reshape(-1,3).astype(np.int32)
    u,g=np.unique(f,return_inverse=True); V=V[u]; vc=vc[u]; od,f=order(dict(V=V,F=g.reshape(-1,3).astype(np.int32))); return f,V[od],vc[od]
def mesh(parts,lo,hi,vox,tris=None,amp=0.,freq=1.,seed=1,cuts=(),split=True):
    """parts: [(距離場, 顏色, 融合半徑)]，cuts: [(距離場, 融合半徑)]；回傳 dict(V,F,N,C)"""
    t0=time.time(); col=np.stack([hexc(p[1]) if isinstance(p[1],str) else np.array(p[1]) for p in parts]); o=np.array(lo,F); n=np.ceil((np.array(hi)-lo)/vox).astype(int)+1; A=np.full(n,1e3,F); big=n.prod()>3e6; B=24 if big else 16
    _g.update(P=[(p[0],p[2] if len(p)>2 else 0) for p in parts],C=list(cuts),amp=(amp,freq,seed),o=o,v=F(vox),n=n,B=B); _g['idx']={id(q):i for i,q in enumerate(_g['P'])}; bs=[(i,j,k) for i in range(0,n[0],B) for j in range(0,n[1],B) for k in range(0,n[2],B)]
    def pm(f,a,c=8):
        if big or len(parts)>12:
            with mp.get_context('fork').Pool(4) as pl: return pl.map(f,a,chunksize=c)
        return [f(x) for x in a]
    for (i,j,k),x,d in pm(_ev,bs):
        if x is None: A[i:i+B,j:j+B,k:k+B]=d
        else: A[i:i+x.shape[0],j:j+x.shape[1],k:k+x.shape[2]]=x
    V,f,_,_=measure.marching_cubes(A,0,spacing=(vox,)*3,allow_degenerate=False); V=V.astype(F)+o; f=f.astype(np.int32); uc,cid=np.unique(col.round(4),axis=0,return_inverse=True); cid=cid.ravel(); _g['cid']=cid; _g['nc']=len(uc)
    # 依顏色切開，接縫沿著兩塊黏土真正的交線走，邊界才會乾淨
    vol=lambda X: np.concatenate(pm(_ids,[X[i:i+3000] for i in range(0,len(X),3000)]))
    if len(uc)>1 and split:
        od,f=order(dict(V=V,F=f)); V=V[od].astype(F); fc=cid[vol(V[f].mean(1))]; mn=np.full(len(V),999); mx=np.full(len(V),-1); [ (np.minimum.at(mn,f[:,i],fc),np.maximum.at(mx,f[:,i],fc)) for i in range(3)]; bd=np.where(mn!=mx)[0]
        if len(bd): V[bd]=np.concatenate(pm(_snap,[(V[bd[i:i+800]],mn[bd[i:i+800]],mx[bd[i:i+800]]) for i in range(0,len(bd),800)]))
        subs=[(c,f[fc==c]) for c in range(len(uc)) if (fc==c).any()]
    else: subs=[(None,f)]
    Vs,Fs,o_=[],[],0
    for c,g in subs: u,g=np.unique(g,return_inverse=True); Vs.append(V[u]); Fs.append((c,g.reshape(-1,3).astype(np.int32)+o_)); o_+=len(u)
    V=np.concatenate(Vs).astype(F); f=np.concatenate([g for _,g in Fs]); vc=np.concatenate([np.full(len(x),-1 if c is None else c) for x,(c,_) in zip(Vs,Fs)]); f,V,vc=_simp(f,V,vc,tris); _g['V']=V; _g['vc']=vc; r=pm(_fin,[(i,min(i+600,len(V))) for i in range(0,len(V),600)]); N=np.concatenate([x[0] for x in r]); C=np.where(vc[:,None]>=0,uc[np.maximum(vc,0)],col[np.concatenate([x[1] for x in r])])
    fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]])
    if (fn*N[f[:,0]]).sum()<0: f=f[:,::-1]
    print(f'  {len(V)} 點 {len(f)} 面 {time.time()-t0:.1f}s',flush=True); return dict(V=V,F=f.astype(np.int32),N=N.astype(F),C=C.astype(F))
def grid(fn,xs,zs,col): # 高度場地形
    X,Z=np.meshgrid(xs,zs,indexing='ij'); Y=fn(X,Z); V=np.stack([X,Y,Z],-1); e=.4; N=np.stack([-(fn(X+e,Z)-fn(X-e,Z))/(2*e),np.ones_like(X),-(fn(X,Z+e)-fn(X,Z-e))/(2*e)],-1); N/=L(N)[...,None]; a,b=X.shape; i=np.arange(a*b).reshape(a,b); q=lambda s,t: i[s:a-1+s,t:b-1+t].ravel()
    Fc=np.concatenate([np.stack([q(0,0),q(0,1),q(1,0)],1),np.stack([q(1,0),q(0,1),q(1,1)],1)]); return dict(V=V.reshape(-1,3).astype(F),F=Fc.astype(np.int32),N=N.reshape(-1,3).astype(F),C=col(X,Y,Z).reshape(-1,3).astype(F))
def join(ms):
    o=0; r=dict(V=[],F=[],N=[],C=[],M=[],R=[],G=[],S=[])
    for m in ms: r['S'].append(m.get('S',np.zeros(len(m['V']),np.int8))); r['R'].append(m.get('R',np.full(len(m['V']),.2,F))); r['G'].append(m.get('G',np.zeros(len(m['V']),F))); r['V'].append(m['V']); r['F'].append(m['F']+o); r['N'].append(m['N']); r['C'].append(m['C']); r['M'].append(m.get('M',np.zeros(len(m['V']),F))); o+=len(m['V'])
    return {k:np.concatenate(x) for k,x in r.items()}
def xf(m,t=(0,0,0),R=None,s=1.): R=np.eye(3) if R is None else R; r=dict(m); r['V']=(m['V']*s@R.T+np.array(t)).astype(F); r['N']=(m['N']@R.T).astype(F); return r
# ---- 光照烘焙：天光＋太陽＋燈，多次反彈
def _tr(a):
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    if 'sc' not in _g or _g['scid']!=_g['bid']: _g['sc']=rs.EmbreeScene(); TriangleMesh(_g['sc'],_g['tri']); _g['scid']=_g['bid']
    return _job(a,_g['sc'])
def _job(a,sc):
    i0,i1,mode,seed=a; V,N=_g['V'][i0:i1],_g['N'][i0:i1]; n=len(V); rs=np.random.RandomState(seed); eps=_g['eps'][i0:i1,None]; O=V+N*eps
    if mode=='sun':
        s=np.zeros(n,F); K=_g['ks']
        for q in range(K): d=_g['sun']+rs.normal(size=(n,3))*_g['sj']; d=(d/L(d)[:,None]).astype(F); s+=sc.run(O,d,query='INTERSECT')<0
        E=np.zeros((n,3),F); 
        for (p,c,r,rg) in _g['lights']:
            dv=np.array(p,F)-O; ds=L(dv); m=np.where((ds<rg)&((dv*N).sum(-1)>0))[0]
            if not len(m): continue
            for q in range(4):
                w=dv[m]+rs.normal(size=(len(m),3)).astype(F)*r; dd=L(w); u=(w/dd[:,None]).astype(F); h=sc.run(O[m],u,query='DISTANCE'); vis=h>dd-r*2; nl=np.maximum((u*N[m]).sum(-1),0); E[m]+=(vis*nl/(dd*dd+r*r)*np.clip(1-(dd/rg)**2,0,1))[:,None]*np.array(c,F)/4
        return s/K,E
    K=_g['kr']; acc=np.zeros((n,3),F); t=np.where(np.abs(N[:,:1])>.7,v(0,1,0),v(1,0,0)); X=np.cross(N,t); X/=L(X)[:,None]; Y=np.cross(N,X)
    for q in range(K):
        u=(q+rs.rand(n))/K; a_=6.2832*((q*.61803+rs.rand(n)*.25+rs.rand())%1); r=np.sqrt(u); d=(X*(r*np.cos(a_))[:,None]+Y*(r*np.sin(a_))[:,None]+N*np.sqrt(1-u)[:,None]).astype(F); h=sc.run(O,d,query='INTERSECT'); m=h<0; acc[m]+=_g['sky'](d[m]); acc[~m]+=_g['fr'][h[~m]]
    return acc/K
_g['bid']=0
def bake(m,sky,sun=(.3,.8,.4),sunc=(0,0,0),lights=(),rays=96,bounces=2,sj=.05,eps=None,emi=None,ks=12):
    """m：合併後的網格。回傳 E（天光＋反彈＋燈的輻照度/π，rgb）、S（太陽可見度）"""
    t0=time.time(); s=np.array(sun,F); s/=np.sqrt((s*s).sum()); n=len(m['V']); fl=m['F']; tri=m['V'][fl]; el=np.zeros(n,F)+1e-3; ed=L(tri[:,1]-tri[:,0]); np.maximum.at(el,fl[:,0],ed*.02)
    _g.update(V=m['V'],N=m['N'],tri=tri.astype(F),eps=np.clip(el,.004,.12) if eps is None else np.full(n,eps,F),sky=sky,sun=s,ks=ks,kr=rays,sj=sj,lights=list(lights)); _g['bid']+=1
    ch=[(i,min(i+12000,n)) for i in range(0,n,12000)]
    def run(mode,sd):
        with mp.get_context('fork').Pool(4) as pl: return pl.map(_tr,[(a,b,mode,sd+i) for i,(a,b) in enumerate(ch)],chunksize=1)
    r=run('sun',1); Sv=np.concatenate([x[0] for x in r]); Ed=np.concatenate([x[1] for x in r]); nl=np.maximum((m['N']@s),0); D=Ed+(Sv*nl)[:,None]*np.array(sunc,F); em=np.zeros((n,3),F) if emi is None else emi; E=np.zeros((n,3),F)
    for b in range(bounces): _g['fr']=((D+E)*m['C']+em)[fl].mean(1).astype(F); E=np.concatenate(run('gi',100*b+7))
    print(f'  烘焙 {n} 點 {len(lights)} 燈 {time.time()-t0:.1f}s',flush=True); return Ed+E,Sv
def smooth(m,x,it=1):
    f=m['F']; e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); w=np.zeros(len(x),F); np.add.at(w,e[:,0],1); y=x.astype(F)
    for _ in range(it): a=np.zeros_like(y); np.add.at(a,e[:,0],y[e[:,1]]); y=.4*y+.6*a/np.maximum(w,1).reshape((-1,)+(1,)*(y.ndim-1))
    return y
# ---- 打包：位置 u16×3＋材質 u16、法線 i8×3＋太陽、底色 u8×4、光 u8×4、索引
def order(m):
    f=m['F']; u=np.unique(f); re=np.full(len(m['V']),-1); c=m['V'][f].mean(1); s=c.min(0); q=((c-s)/max((c.max(0)-s).max(),1e-6)*63).astype(int); key=sum((((q[:,a]>>b)&1)<<(3*b+a)) for a in range(3) for b in range(6)); f=f[np.argsort(key,kind='stable')]; seq,ix=np.unique(f.ravel(),return_index=True); od=seq[np.argsort(ix)]; re[od]=np.arange(len(od)); return od,re[f]
def pack(m,E=None,Sv=None):
    od,f=order(m); n=len(od); V=m['V'][od]; lo=V.min(0); s=float((V.max(0)-lo).max()); E=np.ones((n,3),F) if E is None else E[od]; kE=float(max(np.percentile(E,99.7),1e-3)); Sv=np.ones(n) if Sv is None else Sv[od]; M=m.get('M'); M=np.zeros(n) if M is None else M[od]
    a=np.c_[(V-lo)/s*65535,M*65535].round().clip(0,65535).astype(np.int64); b=np.c_[m['N'][od]*127,Sv*127].round().clip(-127,127).astype(np.int64)&255; c=np.c_[np.sqrt(m['C'][od].clip(0,1))*255,m['R'][od]*255].round().astype(np.int64); e=np.c_[np.sqrt((E/kE).clip(0,1))*255,m['G'][od]*255].round().astype(np.int64)
    dl=lambda x: np.diff(x,axis=0,prepend=0)
    p=(dl(a)&65535); zz=lambda x: np.where(x>=32768,(65535-x)*2+1,x*2)&65535; p=zz(p); B=b''.join([(p[:,i]&255).astype('u1').tobytes()+(p[:,i]>>8).astype('u1').tobytes() for i in range(4)]+[(dl(q)[:,i]&255).astype('u1').tobytes() for q in (b,c,e) for i in range(q.shape[1])])
    i=np.diff(f.ravel().astype(np.int64),prepend=0); z=np.where(i<0,-2*i-1,2*i); B+=b''.join((z>>(8*k)&255).astype('u1').tobytes() for k in range(3)); return dict(n=n,i=f.size,lo=[round(float(x),4) for x in lo],s=round(s,5),e=round(kE,5)),B
def save(fn,D):
    h={}; B=b''; 
    for k,(a,b) in D.items(): a['o']=len(B); h[k]=a; B+=b; B+=b'\0'*(-len(B)%4)
    z=gzip.compress(B,9); json.dump({'h':h,'z':base64.b64encode(z).decode()},open(fn,'w'),separators=(',',':')); print(fn,len(z)*4//3//1000,'KB',sum(a['i'] for a,_ in D.values())//3,'面')

# ---- 硬表面：回傳 dict(V,F,N,C,R,G,M)。M 是金屬度
def _m(V,F_,N,col,rough,glow,M=0): n=len(V); N=np.nan_to_num(np.asarray(N,float)); l=np.linalg.norm(N,axis=1); N[l<.3]=(0,1,0); N/=np.linalg.norm(N,axis=1)[:,None]; return dict(V=np.asarray(V,F),F=np.asarray(F_,np.int32),N=np.asarray(N,F),C=np.tile(hexc(col),(n,1)).astype(F),R=np.full(n,rough,F),G=np.full(n,glow,F),M=np.full(n,M,F) if np.isscalar(M) else np.asarray(M,F))
LOD=[1.]
def lathe(pr,seg=32,col='#c9ced1',rough=.12,glow=0,ax='y',M=None,a0=0,a1=2*np.pi,sharp=30):
    """pr: [(r,y[,M])]，由下往上、由內往外；折角大於 sharp 度就分開法線"""
    P=np.array([q[:2] for q in pr],float); W=np.array([q[2] if len(q)>2 else 0 for q in pr],float); d=np.diff(P,axis=0); d/=np.maximum(np.linalg.norm(d,axis=1),1e-9)[:,None]; nn=np.stack([d[:,1],-d[:,0]],1); a=np.linspace(a0,a1,seg+1); V=[];N=[];Mm=[];Fc=[]; rows=[]; seg=max(6,int(round(seg*LOD[0]))); a=np.linspace(a0,a1,seg+1)
    for i in range(len(d)): # 每段兩列，平滑處共用平均法線
        for j,k in ((i,i-1),(i+1,i+1)):
            n=nn[i].copy()
            if 0<=k<len(d) and nn[i]@nn[k]>np.cos(np.radians(sharp)): n=nn[i]+nn[k]; n/=np.linalg.norm(n)
            r,y=P[j]; V.append(np.stack([r*np.cos(a),np.full(seg+1,y),r*np.sin(a)],1)); N.append(np.stack([n[0]*np.cos(a),np.full(seg+1,n[1]),n[0]*np.sin(a)],1)); Mm.append(np.full(seg+1,W[j]))
        b=(2*i)*(seg+1); q=np.arange(seg); A,B,C_,D_=b+q,b+q+1,b+seg+1+q,b+seg+2+q
        if P[i][0]>1e-6: Fc.append(np.stack([A,C_,B],1))
        if P[i+1][0]>1e-6: Fc.append(np.stack([B,C_,D_],1))
    V=np.concatenate(V); N=np.concatenate(N); m=_m(V,np.concatenate(Fc),N,col,rough,glow,np.concatenate(Mm)); m=fixw(m)
    if ax=='z': m=xf(m,(0,0,0),rx(np.pi/2))
    if ax=='x': m=xf(m,(0,0,0),rz(-np.pi/2))
    return m
def fixw(m): f=m['F']; V=m['V']; fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); b=(fn*m['N'][f].mean(1)).sum(1)<0; f=f.copy(); f[b]=f[b][:,::-1]; m['F']=f; return m
def beam(c,h,col='#c9ced1',rough=.18,b=None,glow=0,R=None): # 倒角長方體，中心與半邊長
    c=np.array(c,float); h=np.array(h,float); b=min(h.min()*.35,.05) if b is None else b; V=[];N=[];Fc=[]; E3=np.eye(3)
    def quad(q,n): i=len(V); V.extend(q); N.extend([n]*4); Fc.extend([[i,i+1,i+2],[i,i+2,i+3]])
    for a in range(3):
        u,w=(a+1)%3,(a+2)%3
        for s in (1,-1): quad([E3[a]*s*h[a]+E3[u]*p*(h[u]-b)+E3[w]*q*(h[w]-b) for p,q in ((1,1),(1,-1),(-1,-1),(-1,1))],E3[a]*s)
        if b>0:
            for s in (1,-1):
                for t in (1,-1): quad([E3[a]*l*(h[a]-b)+E3[u]*s*(h[u]-b*(1-k))+E3[w]*t*(h[w]-b*k) for l,k in ((1,0),(1,1),(-1,1),(-1,0))],(E3[u]*s+E3[w]*t)/2**.5)
    V=np.array(V); N=np.array(N)
    if R is not None: V=V@R.T; N=N@R.T
    return fixw(_m(V+c,Fc,N,col,rough,glow))
def bar(a,b,w,col='#c9ced1',rough=.18,glow=0,t=None): # 兩點之間的方管
    a=np.array(a,float); b=np.array(b,float); d=b-a; l=np.linalg.norm(d); d/=l; u=np.cross(d,[0,1,0]) if abs(d[1])<.95 else np.cross(d,[1,0,0]); u/=np.linalg.norm(u); return beam((a+b)/2,(w,t or w,l/2),col,rough,min(w,t or w)*.3,glow,np.stack([u,np.cross(d,u),d],1))
def tube(pts,r,col='#c9ced1',rough=.12,seg=10,glow=0): # 沿曲線的圓管
    P=np.array(pts,float); n=len(P); r=np.full(n,r) if np.isscalar(r) else np.array(r); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; u=np.cross(d[0],[0,1,0] if abs(d[0][1])<.9 else [1,0,0]); u/=np.linalg.norm(u); V=[];N=[]; a=np.linspace(0,2*np.pi,seg+1)
    for i in range(n): u=u-d[i]*(u@d[i]); u/=np.linalg.norm(u); w=np.cross(d[i],u); q=np.cos(a)[:,None]*u+np.sin(a)[:,None]*w; V.append(P[i]+q*r[i]); N.append(q)
    i=np.arange(n-1)[:,None]*(seg+1)+np.arange(seg)[None]; A,B,C_,D_=i.ravel(),i.ravel()+1,i.ravel()+seg+1,i.ravel()+seg+2; Fc=np.concatenate([np.stack([A,B,C_],1),np.stack([B,D_,C_],1)]); return fixw(_m(np.concatenate(V),Fc,np.concatenate(N),col,rough,glow))
def rod(a,b,r,col='#c9ced1',rough=.12,seg=12,glow=0,cap=.25): # 倒角圓柱
    a=np.array(a,float); b=np.array(b,float); l=np.linalg.norm(b-a); k=r*cap; m=lathe([(0,0),(r-k,0),(r,k),(r,l-k),(r-k,l),(0,l)],seg,col,rough,glow); d=(b-a)/l; u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]); u/=np.linalg.norm(u); return xf(m,a,np.stack([u,d,np.cross(u,d)],1))
def prism(poly,z0,z1,col='#c9ced1',rough=.18,glow=0,b=.0): # 凸多邊形往 z 擠出
    P=np.array(poly,float); n=len(P); V=[];N=[];Fc=[]
    for z,s in ((z0,-1),(z1,1)): i=len(V); V+= [[x,y,z] for x,y in P]; N+=[[0,0,s]]*n; Fc+=[[i,i+k,i+k+1] for k in range(1,n-1)]
    c=P.mean(0)
    for k in range(n): p,q=P[k],P[(k+1)%n]; e=q-p; nn=np.array([e[1],-e[0]])/max(np.linalg.norm(e),1e-9); nn=nn if nn@((p+q)/2-c)>0 else -nn; i=len(V); V+=[[*p,z0],[*q,z0],[*q,z1],[*p,z1]]; N+=[[*nn,0]]*4; Fc+=[[i,i+1,i+2],[i,i+2,i+3]]
    return fixw(_m(V,Fc,N,col,rough,glow))
def ring(r0,r1,y0,y1,col='#c9ced1',rough=.18,glow=0,seg=96,b=.04,a0=0,a1=2*np.pi): return lathe([(r0+b,y0),(r1-b,y0),(r1,y0+b),(r1,y1-b),(r1-b,y1),(r0+b,y1),(r0,y1-b),(r0,y0+b),(r0+b,y0)],seg,col,rough,glow,a0=a0,a1=a1)

def met(m,x): m['M']=np.full(len(m['V']),x,F); return m
def ext(shape,z0,z1,col='#c9ced1',rough=.4,glow=0,M=0,bev=0.): # shapely 多邊形（可帶孔）往 z 擠出，邊緣可倒角
    import mapbox_earcut as ec; from shapely.geometry.polygon import orient
    out=[]; gs=getattr(shape,'geoms',[shape])
    for g in gs:
        if g.is_empty or g.area<1e-6: continue
        g=orient(g); rings=[np.array(r.coords)[:-1] for r in [g.exterior,*g.interiors]]; V=[];N=[];Fc=[]; b=min(bev,(z1-z0)*.45); face=g
        fc=[orient(q) for q in getattr(g.buffer(-b,join_style=2),'geoms',[g.buffer(-b,join_style=2)]) if not q.is_empty] if b>0 else [g]
        for q in fc:
            R=[np.array(r.coords)[:-1] for r in [q.exterior,*q.interiors]]; P=np.concatenate(R); t=ec.triangulate_float64(P,np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3)
            for z,s_ in ((z1,1),(z0,-1)): o=sum(len(x) for x in V); V.append(np.c_[P,np.full(len(P),z)]); N.append(np.tile([0,0,s_],(len(P),1))); Fc.append(t+o)
        for r in rings:
            n=len(r); e=np.roll(r,-1,0)-r; l=np.maximum(np.linalg.norm(e,axis=1),1e-9)[:,None]; nn=np.c_[e[:,1],-e[:,0]]/l; vn=nn+np.roll(nn,1,0); vn/=np.maximum((vn*nn).sum(1),.3)[:,None]; q_=np.roll(np.arange(n),-1); same=(nn*np.roll(nn,1,0)).sum(1)>.8; ns=np.where(same[:,None],vn,nn); ne=np.where(np.roll(same,-1)[:,None],np.roll(vn,-1,0),nn)
            def band(a,za,c,zc,nz):
                o=sum(len(x) for x in V); V.append(np.stack([np.c_[a,np.full(n,za)],np.c_[a[q_],np.full(n,za)],np.c_[c[q_],np.full(n,zc)],np.c_[c,np.full(n,zc)]],1).reshape(-1,3)); N.append(np.stack([np.c_[ns,np.full(n,nz)],np.c_[ne,np.full(n,nz)],np.c_[ne,np.full(n,nz)],np.c_[ns,np.full(n,nz)]],1).reshape(-1,3)); i=np.arange(n)*4+o; Fc.append(np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i,i+2,i+3],1)]))
            band(r,z0+b,r,z1-b,0)
            if b>0: i_=r-vn*b; band(r,z1-b,i_,z1,1); band(r,z0+b,i_,z0,-1)
        out.append(fixw(_m(np.concatenate(V),np.concatenate(Fc),np.concatenate(N),col,rough,glow,M)))
    return join(out)
def solid(parts,lo,hi,vox,tris,rough=.5,M=0.,**k): # 距離場做的有機形狀
    m=mesh(parts,lo,hi,vox,tris,**k); n=len(m['V']); m['R']=np.full(n,rough,F); m['G']=np.zeros(n,F); m['M']=np.full(n,M,F); return m
