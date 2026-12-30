"""印刷世界的建模工具：直角零件、旋轉體、真字型擠出、輪廓線抽取、打包。Y 朝上，1 單位＝1 公尺。
每個面帶一個「油墨」編號，明暗由網頁的著色器依面向決定；線條是另外抽出來的邊。"""
import numpy as np, json, gzip, base64, glob, os, functools
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity as af
import mapbox_earcut as ear
F=np.float32
PAPER,BLACK,GREY,FLAT,HATCH,INKFLAT=0,1,2,3,4,5  # 紙、墨、灰（網點）、不分明暗的紙、排線、不分明暗的墨
FD=os.environ.get('FONTS','/tmp/f3')
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
D=np.pi/180
def _m(V,Fc,N,ink): V=np.asarray(V,float); N=np.asarray(N,float); N=N/np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]; Fc=np.asarray(Fc,int).reshape(-1,3); n=np.cross(V[Fc[:,1]]-V[Fc[:,0]],V[Fc[:,2]]-V[Fc[:,0]]); b=(n*N[Fc].sum(1)).sum(1)<0; Fc=Fc.copy(); Fc[b]=Fc[b][:,::-1]; Fc=Fc[np.linalg.norm(n,axis=1)>1e-10]; return dict(V=V,F=Fc,N=N,I=np.full(len(V),ink) if np.isscalar(ink) else np.asarray(ink))
def join(ms):
    o=0; r=dict(V=[],F=[],N=[],I=[])
    for m in ms:
        if m is None or not len(m['V']): continue
        r['V'].append(m['V']); r['F'].append(m['F']+o); r['N'].append(m['N']); r['I'].append(m['I']); o+=len(m['V'])
    return {k:np.concatenate(x) for k,x in r.items()}
def xf(m,t=(0,0,0),R=None,s=1.,ink=None): R=np.eye(3) if R is None else R; s=np.array(s)*np.ones(3); N=(m['N']/s)@R.T; f=m['F'][:,::-1] if s.prod()<0 else m['F']; return dict(V=(m['V']*s)@R.T+np.array(t),F=f,N=N/np.linalg.norm(N,axis=1)[:,None],I=m['I'] if ink is None else np.full(len(m['V']),ink))
def bx(c,h,ink=0,R=None): # 直角方塊：中心、半邊長
    V=[];N=[];Fc=[]
    for a in range(3):
        for s in (-1,1):
            n=np.zeros(3); n[a]=s; u=np.zeros(3); u[(a+1)%3]=1; w=np.zeros(3); w[(a+2)%3]=1; o=len(V); V+=[(n+u*i+w*j)*h for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; N+=[n]*4; Fc+=[(o,o+1,o+2),(o,o+2,o+3)]
    V=np.array(V); N=np.array(N)
    if R is not None: V=V@R.T; N=N@R.T
    return _m(V+np.array(c),Fc,N,ink)
def b2(x0,x1,y0,y1,z0,z1,ink=0): return bx(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0)/2,abs(y1-y0)/2,abs(z1-z0)/2),ink)
def _axis(a,b): a=np.array(a,float); b=np.array(b,float); d=b-a; l=np.linalg.norm(d); d/=l; t=np.array([0,1,0]) if abs(d[1])<.9 else np.array([1,0,0]); x=np.cross(t,d); x/=np.linalg.norm(x); return a,b,l,np.stack([x,d,np.cross(x,d)],1)
def bar(a,b,w,ink=1,t=None): a,b,l,R=_axis(a,b); return bx((a+b)/2,(w/2,l/2,(t or w)/2),ink,R)
def lathe(pr,seg=32,ink=0,a0=0,a1=2*np.pi,sharp=28,ax=None): # pr：[(半徑, 高)]；同一點重複＝硬邊
    P=[np.array(p,float) for p in pr]; full=abs(a1-a0-2*np.pi)<1e-6; A=np.linspace(a0,a1,seg+1); V=[];N=[];Fc=[];sn=[]
    for i in range(len(P)-1): d=P[i+1]-P[i]; n=np.array([d[1],-d[0]]); sn.append(n/max(np.linalg.norm(n),1e-9))
    for i in range(len(P)-1):
        na=sn[i-1] if i>0 and np.linalg.norm(P[i]-P[i-1])>1e-9 and sn[i-1]@sn[i]>np.cos(sharp*D) else sn[i]; nb=sn[i+1] if i<len(sn)-1 and sn[i+1]@sn[i]>np.cos(sharp*D) else sn[i]; o=len(V)
        for a in A:
            for p,n in ((P[i],na+sn[i]),(P[i+1],nb+sn[i])): V.append((np.cos(a)*p[0],p[1],np.sin(a)*p[0])); N.append((np.cos(a)*n[0],n[1],np.sin(a)*n[0]))
        for j in range(seg): k=o+j*2; Fc+=[(k,k+1,k+2),(k+1,k+3,k+2)]
    m=_m(V,Fc,N,ink)
    if ax is not None: a,b=ax; a,b,l,R=_axis(a,b); m=xf(m,a,R)
    return m
def cyl(a,b,r,ink=0,seg=24,r2=None): a_,b_,l,R=_axis(a,b); r2=r if r2 is None else r2; return xf(lathe([(0,0),(r,0),(r2,l),(0,l)],seg,ink),a_,R)
def ring(r0,r1,y0,y1,ink=0,seg=48): return lathe([(r0,y0),(r1,y0),(r1,y1),(r0,y1),(r0,y0)],seg,ink)
def tube(P,r,ink=1,seg=8):
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T[0],[0,1,0] if abs(T[0][1])<.9 else [1,0,0]); V=[];N=[];Fc=[]
    for i,p in enumerate(P): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); [ (V.append(p+n*r),N.append(n)) for n in (u*np.cos(a)+w*np.sin(a) for a in np.linspace(0,2*np.pi,seg,endpoint=False)) ]
    for i in range(len(P)-1):
        for j in range(seg): a,b=i*seg+j,i*seg+(j+1)%seg; Fc+=[(a,b,a+seg),(b,b+seg,a+seg)]
    return _m(V,Fc,N,ink)
# ---- 平面形狀擠出
def polys(g): return [] if g.is_empty else [q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>1e-9]
def ext(g,y0,y1,ink=0,top=None,R=None,t=(0,0,0),bottom=False): # 形狀在 xz 平面（z 往下是字的下方），往 y 擠
    ms=[]
    for q in polys(g):
        rs=[np.array(r.coords)[:-1] for r in [q.exterior,*q.interiors]]; P=np.concatenate(rs); e=np.cumsum([len(r) for r in rs]).astype(np.uint32); f=ear.triangulate_float64(P,e).reshape(-1,3); up=np.tile([0,1.,0],(len(P),1)); ms.append(_m(np.c_[P[:,0],np.full(len(P),y1),P[:,1]],f,up,ink if top is None else top))
        if bottom: ms.append(_m(np.c_[P[:,0],np.full(len(P),y0),P[:,1]],f,-up,ink))
        if y1-y0<1e-6: continue
        for k,r in enumerate(rs):
            ccw=(np.roll(r[:,0],-1)*r[:,1]-r[:,0]*np.roll(r[:,1],-1)).sum()<0; ccw=ccw if k==0 else not ccw; d=np.roll(r,-1,0)-r; n=np.c_[d[:,1],-d[:,0]]*(1 if ccw else -1); n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]; m=len(r); na=np.where(((n*np.roll(n,1,0)).sum(1)>.86)[:,None],n+np.roll(n,1,0),n); nb=np.where(((n*np.roll(n,-1,0)).sum(1)>.86)[:,None],n+np.roll(n,-1,0),n); rn=np.roll(r,-1,0)
            V=np.concatenate([np.c_[r[:,0],np.full(m,y0),r[:,1]],np.c_[rn[:,0],np.full(m,y0),rn[:,1]],np.c_[rn[:,0],np.full(m,y1),rn[:,1]],np.c_[r[:,0],np.full(m,y1),r[:,1]]]); z=np.zeros(m); N=np.concatenate([np.c_[na[:,0],z,na[:,1]],np.c_[nb[:,0],z,nb[:,1]],np.c_[nb[:,0],z,nb[:,1]],np.c_[na[:,0],z,na[:,1]]]); i=np.arange(m); ms.append(_m(V,np.concatenate([np.c_[i,i+m,i+2*m],np.c_[i,i+2*m,i+3*m]]),N,ink))
    if not ms: return None
    return xf(join(ms),t,R)
# ---- 真正的字型（全部是 OFL 授權）
FONTS={'sans':'fontsource-inter/package/files/inter-latin-900-normal.woff2','med':'fontsource-inter/package/files/inter-latin-500-normal.woff2','grot':'fontsource-archivo-black/package/files/archivo-black-latin-400-normal.woff2','bodoni':'fontsource-libre-bodoni/package/files/libre-bodoni-latin-700-normal.woff2'}
@functools.lru_cache(None)
def _font(p): f=TTFont(p); return f,f.getBestCmap(),f.getGlyphSet(),f['head'].unitsPerEm
@functools.lru_cache(None)
def _cjk(ch,k):
    c=_idx(k).get(ord(ch)); assert c,ch; return c
@functools.lru_cache(None)
def _idx(k):
    fn=f'/tmp/w3/idx-{k}.json'
    if os.path.exists(fn): return {int(a):b for a,b in json.load(open(fn)).items()}
    r={}
    for p in glob.glob(f'{FD}/fontsource-noto-{k}-tc/package/files/*-900-normal.woff2'):
        for c in TTFont(p).getBestCmap(): r.setdefault(c,p)
    json.dump(r,open(fn,'w')); return r
@functools.lru_cache(None)
def glyph(ch,font='sans',tol=.004):
    """回傳（形狀, 字寬），1 em＝1，基線在 z=0，字往 -z 長"""
    p=_cjk(ch,'serif' if font in ('song',) else 'sans') if ord(ch)>0x2e80 else f'{FD}/{FONTS.get(font,FONTS["sans"])}'; f,cm,gs,em=_font(p); g=gs[cm[ord(ch)]]; pen=DecomposingRecordingPen(gs); g.draw(pen); cs=[]; c=[]
    def q(a,b,d,n=6): return [tuple((1-t)**2*np.array(a)+2*t*(1-t)*np.array(b)+t*t*np.array(d)) for t in np.linspace(0,1,n+1)[1:]]
    def k(a,b,e,d,n=8): return [tuple((1-t)**3*np.array(a)+3*t*(1-t)**2*np.array(b)+3*t*t*(1-t)*np.array(e)+t**3*np.array(d)) for t in np.linspace(0,1,n+1)[1:]]
    for op,a in pen.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op=='qCurveTo':
            a=list(a)
            if a[-1] is None: a=a[:-1]; s=tuple((np.array(a[-1])+a[0])/2); c=[s]; a.append(s)
            for i in range(len(a)-1): e=a[i+1] if i==len(a)-2 else tuple((np.array(a[i])+a[i+1])/2); c+=q(c[-1],a[i],e)
        elif op=='curveTo': c+=k(c[-1],*a)
        elif op in ('closePath','endPath') and len(c)>2: cs.append(c); c=[]
    P=[Polygon(np.array(c)/em*[1,-1]).buffer(0) for c in cs if len(c)>2]; P.sort(key=lambda p:-p.area); o=Polygon()
    w=lambda c: np.sign((lambda r:(r[:-1,0]*r[1:,1]-r[1:,0]*r[:-1,1]).sum())(np.array(c+[c[0]])))
    cs.sort(key=lambda c:-Polygon(c).buffer(0).area); s0=w(cs[0]) if cs else 1; o=unary_union([Polygon(np.array(c)/em*[1,-1]).buffer(0) for c in cs if w(c)==s0]); h=[Polygon(np.array(c)/em*[1,-1]).buffer(0) for c in cs if w(c)!=s0]
    if h: o=o.difference(unary_union(h))
    return o.simplify(tol),g.width/em
def text(s,size=1.,font='med',gap=0.,anchor='l',tol=.012): # 一行字
    x=0; o=[]
    for ch in s:
        if ch==' ': x+=.3; continue
        g,w=glyph(ch,font,tol); o.append(af.translate(g,x,0)); x+=w+gap
    x-=gap; g=unary_union(o); d={'l':0,'c':-x/2,'r':-x}[anchor]; return af.scale(af.translate(g,d,0),size,size,origin=(0,0))
def fit(ch,font='sans',tol=.004): # 置中並縮到 1×1
    g,_=glyph(ch,font,tol); a,b,c,d=g.bounds; s=1/max(c-a,d-b); return af.scale(af.translate(g,-(a+c)/2,-(b+d)/2),s,s,origin=(0,0))
# ---- 輪廓線
def edges(m,crease=30):
    V=m['V']; q=np.round(V*4000).astype(np.int64); u,g=np.unique(q,axis=0,return_inverse=True); g=g.ravel(); f=g[m['F']]; P=np.zeros((len(u),3)); P[g]=V; n=np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]); l=np.linalg.norm(n,axis=1); n/=np.maximum(l,1e-12)[:,None]; ink=m['I'][m['F'][:,0]]; E={}
    for i,(t,L_) in enumerate(zip(f,l)):
        if L_<1e-10: continue
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): E.setdefault((min(a,b),max(a,b)),[]).append(i)
    A=[];B=[];N1=[];N2=[];K=[];I=[]
    for (a,b),t in E.items():
        if a==b: continue
        i=t[0]; j=t[1] if len(t)>1 else None; d=1 if j is None else n[i]@n[j]
        if j is not None and len(t)==2 and d>.9995 and ink[i]==ink[j]: continue
        hard=j is None or len(t)>2 or d<np.cos(crease*D) or ink[i]!=ink[j]; A.append(P[a]);B.append(P[b]);N1.append(n[i]);N2.append(n[j if j is not None else i]);K.append(hard);I.append(ink[i])
    return [np.array(x).reshape(-1,3) if k<4 else np.array(x) for k,x in enumerate((A,B,N1,N2,K,I))]
def pack(m,lines=True):
    V=m['V']; lo=V.min(0); hi=V.max(0); s=np.maximum(hi-lo,1e-6); Q=lambda p: np.round((p-lo)/s*65535).astype('<u2'); n8=lambda n: np.round(np.clip(n,-1,1)*127).astype(np.int8); key=np.c_[Q(V),n8(m['N']),m['I']].astype(np.int64); u,i0,g=np.unique(key,axis=0,return_index=True,return_inverse=True); f=g.ravel()[m['F']]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; Vq=Q(V[i0]); E=edges(m) if lines else None; big=len(i0)>65535
    c=(lo+hi)/2; r=dict(n=len(i0),f=len(f),lo=lo.round(4).tolist(),s=s.round(4).tolist(),r=round(float(np.linalg.norm(V-c,axis=1).max()),3),c=c.round(3).tolist(),big=int(big)); B=[Vq.T.tobytes(),n8(m['N'][i0]).T.tobytes(),m['I'][i0].astype(np.uint8).tobytes(),f.astype('<u4' if big else '<u2').tobytes()]
    if lines: A,B_,N1,N2,K,I=E; r['e']=len(A); B+=[Q(A).T.tobytes(),Q(B_).T.tobytes(),n8(N1).T.tobytes(),n8(N2).T.tobytes(),(K.astype(np.uint8)+I.astype(np.uint8)*2).tobytes()]
    else: r['e']=0
    r['d']=base64.b64encode(gzip.compress(b''.join(B),9)).decode(); return r
