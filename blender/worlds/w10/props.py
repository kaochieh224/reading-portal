"""第 10 世界的零件：長滿銅綠的青銅、骨白石碑、鑄成青銅的木板。單位公尺，底部在 y=0，正面朝 +z；船頭朝 -z。
M 欄是材質（0 青銅、.25 石與骨、.5 鑄成青銅的木紋、.75 草與布、1 磨亮的銅），船的造型是自己設計的，不仿造真實艦艇，也沒有武器"""
import pickle,sys,os; from lib import *; from shapely.geometry import Polygon,Point,box as sb,LineString; from shapely.ops import unary_union as UU; from shapely import affinity as af
BR,DB,GN,DG,BO,SW,GR,PO='#5a4631','#3a2e22','#6fa08b','#2f5a4e','#e6ddc8','#8a9a8c','#5f8a4a','#b08a52'; P={}; HI=lambda: LOD[0]==1; PI=np.pi
def prop(f): P[f.__name__]=f; return f
def pick(*n):
    def d(f):
        for i,k in enumerate(n): P[k]=(lambda i=i: f(i))
        return f
    return d
seg=lambda n: max(5,int(n*LOD[0])); T_=lambda a,b: a if HI() else b; circ=lambda x,y,r,n=24: Point(x,y).buffer(r,max(2,n//4) if HI() else 2)
def mt(m,k): m['M']=np.full(len(m['V']),k,F); return m
bx=lambda c,h,col=BR,r=.45,b=None,k=0.,R=None,g=0: mt(beam(c,h,col,r,b if HI() else 0,g,R),k)
wd=lambda c,h,R=None,col=BR,b=.012: bx(c,h,col,.6,b,.5,R)
st=lambda c,h,R=None,col=BO,b=.02: bx(c,h,col,.85,b,.25,R)
br=lambda a,b,w,col=BR,k=0.,t=None,r=.45: mt(bar(a,b,w,col,r,0,t),k)
rd=lambda a,b,r,col=BR,k=0.,n=10,ro=.42: mt(rod(a,b,r,col,ro,seg(n)),k)
tb=lambda p,r,col=BR,n=8,k=0.: mt(tube(p,r,col,.42,seg(n)),k)
tn=lambda pr,col=BR,n=28,k=0.,r=.42: mt(lathe(pr,seg(n),col,r,sharp=40),k)
ex=lambda s,a,b,col=BR,bev=.02,k=0.,r=.45: mt(ext(s,a,b,col,r,0,0,bev if HI() else 0),k)
hop=lambda m,p,R=None,s=1.: xf(m,p,R,s)
def nzs(x,y,sd=0): # 平滑亂數 0..1
    r=np.random.RandomState(sd); d=0; w=0
    for i in range(5): a=r.uniform(-1,1,2)*(1+i*.8); k=1/(1+i*.6); d=d+k*np.sin(x*a[0]*3+y*a[1]*3+r.rand()*6.3); w+=k
    return d/w*.5+.5
# ---- 船殼：把一格格的曲面變成有厚度的板，缺口的邊緣也有厚度
def skin(X,mask,th,col=BR,k=0.,step=None):
    """X: (n,m,3) 外側點；mask: (n-1,m-1) 留下哪些板；th 厚度；step 每一列板往外凸的量，做出疊板"""
    n,m,_=X.shape; du=np.gradient(X,axis=0); dv=np.gradient(X,axis=1); N=np.cross(du,dv); N/=np.maximum(np.linalg.norm(N,axis=-1),1e-9)[...,None]; c=X.mean((0,1)); N=N*np.sign(((X-c)*N).sum(-1).mean() or 1)
    V=[];Nn=[];Fc=[]
    i,j=np.nonzero(mask); s=np.zeros((n-1,m-1)) if step is None else step
    def quad(a,b,c_,d,nn):
        o=len(V)*4; V.append(np.stack([a,b,c_,d],1)); Nn.append(np.stack([nn]*4,1) if nn.ndim==2 else nn)
    P0,P1,P2,P3=X[i,j],X[i+1,j],X[i+1,j+1],X[i,j+1]; N0,N1,N2,N3=N[i,j],N[i+1,j],N[i+1,j+1],N[i,j+1]; S_=s[i,j][:,None]
    q=lambda e: (P0+N0*e,P1+N1*e,P2+N2*e*0+N2*(e-S_*0),P3+N3*e)
    lo=S_; hi=S_*.0 # 板的下緣凸出、上緣收進去
    A=(P0+N0*lo,P1+N1*lo,P2+N2*hi,P3+N3*hi); B=tuple(p-nn*th for p,nn in zip((P0,P1,P2,P3),(N0,N1,N2,N3)))
    out=[(A,np.stack([N0,N1,N2,N3],1)),(B,-np.stack([N0,N1,N2,N3],1))]
    M=np.pad(mask,1); 
    for a,b,di,dj in ((0,1,0,-1),(1,2,1,0),(2,3,0,1),(3,0,-1,0)):
        e=~M[i+1+di,j+1+dj]
        if step is not None and dj==-1: e=e|True
        if not e.any(): continue
        t=A[b][e]-A[a][e]; nn=np.cross(t,(N0[e])); nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None]; ce=(A[0][e]+A[2][e])/2; nn*=np.sign((((A[a][e]+A[b][e])/2-ce)*nn).sum(1))[:,None]; out.append(((A[a][e],A[b][e],B[b][e],B[a][e]),np.stack([nn]*4,1)))
    V=np.concatenate([np.stack(a,1).reshape(-1,3) for a,_ in out]); Nn=np.concatenate([b.reshape(-1,3) for _,b in out]); o=np.arange(len(V)//4)[:,None]*4; Fc=np.concatenate([o+[0,1,2],o+[0,2,3]]); return mt(fixw(_mk(V,Fc,Nn,col)),k)
def _mk(V,Fc,N,col,r=.45): n=len(V); return dict(V=np.asarray(V,F),F=np.asarray(Fc,np.int32),N=np.asarray(N,F),C=np.tile(hexc(col),(n,1)).astype(F),R=np.full(n,r,F),G=np.zeros(n,F),M=np.zeros(n,F))
def sect(kind,u,v): # 船身斷面：u 0 船頭..1 船尾，v 0 龍骨..1 船舷；回傳 (半寬比例, 高度比例, 前後位移)
    u=np.asarray(u,float); v=np.asarray(v,float)
    if kind=='A': f=np.sin(np.clip(u*1.06+.02,0,1)*PI)**.55*(1-.32*np.clip((u-.7)/.3,0,1)); w=f*(v**.46)*(1-.20*np.clip((v-.62)/.38,0,1)**1.5); y=v*(1+.42*np.clip((u-.72)/.28,0,1)**1.3+.26*np.clip((.22-u)/.22,0,1)**1.6); dz=-.10*np.clip((.2-u)/.2,0,1)*v**1.4+.05*np.clip((u-.8)/.2,0,1)*v
    else: f=np.minimum(1,np.clip(u/.30,0,1)**.62)*np.minimum(1,np.clip((1-u)/.16,.0,1)**.5+.10); w=f*np.minimum(1,(v/.24)**.5)*(1-.05*v); y=v*(1+.10*np.clip((.3-u)/.3,0,1)**1.5); dz=-.015*np.clip((.1-u)/.1,0,1)*v
    return w,y,dz
def hull(kind,L_,B_,D_,nu,nv,hole,sd,th=.5,stp=.35):
    u=np.linspace(0,1,nu); v=np.linspace(.02,1,nv); U_,V_=np.meshgrid(u,v,indexing='ij'); w,y,dz=sect(kind,U_,V_); m=[]
    for s in (-1,1):
        X=np.stack([s*(w*B_/2+.35),y*D_,(U_-.5+dz)*L_],-1); uc,vc=(u[1:]+u[:-1])/2,(v[1:]+v[:-1])/2; uu,vv=np.meshgrid(uc,vc,indexing='ij'); q=nzs(uu*L_*.030,vv*D_*.05,sd+(s>0)*7); mask=q>hole+.10*np.sin(uu*9+s)*0+(.14*np.clip((vv-.75)/.25,0,1)); mask&=np.random.RandomState(sd+3).rand(*mask.shape)>.035
        m.append(skin(X,mask,th,BR,0. if kind=='B' else .5,np.full(mask.shape,stp)*(1 if kind=='A' else (np.add.outer(np.arange(nu-1),np.arange(nv-1))%2)*.6)))
    return m
def ribs(kind,L_,B_,D_,us,w,cut=None,sd=1,top=1.,nn=11): # 肋骨：從龍骨往上彎，方斷面、上端收細
    m=[]; r=np.random.RandomState(sd)
    for u in us:
        for s in (-1,1):
            t=top if cut is None else top*(1-cut*r.rand()**2); v=np.linspace(.015,t,T_(nn,6)); a,y,dz=sect(kind,np.full_like(v,u),v); Q=np.stack([s*np.maximum(a*B_/2-.2,0),y*D_,(u-.5+dz)*L_],1); m.append(sweep(Q,w*np.linspace(1.15,.75,len(v)),w*np.linspace(1.5,.9,len(v)),(0,0,1)))
    return m
def sweep(Q,a,b,ax,col=BR,k=.5): # 方斷面掃掠：a 是 ax 方向的半寬、b 是另一向
    Q=np.asarray(Q,float); n=len(Q); a=np.broadcast_to(a,n); b=np.broadcast_to(b,n); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; X=np.tile(np.array(ax,float),(n,1)); X-=d*(X*d).sum(1)[:,None]; X/=np.maximum(np.linalg.norm(X,axis=1),1e-6)[:,None]; Y=np.cross(d,X); V=[];N=[];Fc=[]
    c=[(1,1),(-1,1),(-1,-1),(1,-1)]; e=.22 if HI() else 0
    pr=[(x*(1-e*(k2==0)),y*(1-e*(k2==1))) for x,y in c for k2 in ((0,1) if x*y<0 else (1,0))] if e else c
    pr=np.array(pr,float); 
    for q in range(len(pr)):
        p0,p1=pr[q],pr[(q+1)%len(pr)]; nn=np.array([p1[1]-p0[1],p0[0]-p1[0]]); nn/=max(np.linalg.norm(nn),1e-9); nn=nn if nn@(p0+p1)>0 else -nn; o=sum(len(x) for x in V)
        for p in (p0,p1): V.append(Q+X*(a*p[0])[:,None]+Y*(b*p[1])[:,None]); N.append(X*nn[0]+Y*nn[1])
        i=np.arange(n-1); Fc+=[np.stack([o+i,o+i+1,o+n+i],1),np.stack([o+i+1,o+n+i+1,o+n+i],1)]
    for z,s in ((0,-1),(n-1,1)): o=sum(len(x) for x in V); V.append(Q[z]+X[z]*(a[z]*pr[:,:1])+Y[z]*(b[z]*pr[:,1:])); N.append(np.tile(d[z]*s,(len(pr),1))); Fc.append(np.array([[o,o+i,o+i+1] for i in range(1,len(pr)-1)]))
    return mt(fixw(_mk(np.concatenate(V),np.concatenate(Fc),np.concatenate(N),col)),k)
def keel(kind,L_,B_,D_,w): u=np.linspace(0,1,T_(30,12)); a,y,dz=sect(kind,u,np.full_like(u,.02)); return [sweep(np.stack([u*0,y*D_-.3*w,(u-.5+dz)*L_],1),w,w*1.4,(1,0,0))]
def stem(kind,L_,B_,D_,w): v=np.linspace(0,1.12,T_(12,6)); m=[]; 
def endpost(kind,L_,D_,w,u): v=np.linspace(0,1.14,T_(12,6)); a,y,dz=sect(kind,np.full_like(v,u),v); return [sweep(np.stack([v*0,y*D_,(u-.5+dz)*L_],1),w,w*1.5,(1,0,0))]
def deckb(kind,L_,B_,D_,us,v,w): # 甲板樑
    m=[]
    for u in us: a,y,dz=sect(kind,u,v); m.append(wd((0,float(y)*D_,(u-.5+float(dz))*L_),(max(float(a)*B_/2-.3,.2),w*.8,w),b=.05))
    return m
def rail_(kind,L_,B_,D_,u0,u1,w): # 船舷壓條
    m=[]
    for v,g in ((1.0,1.),(.70,.8),(.44,.7)):
        for s in (-1,1): u=np.linspace(u0,u1,T_(26,10)); a,y,dz=sect(kind,u,np.full_like(u,v)); m.append(sweep(np.stack([s*(a*B_/2+.55),y*D_,(u-.5+dz)*L_],1),w*g,w*g*.8,(0,1,0)))
    return m
def mast(x,z,y0,h,r,lean,yards,brk=0): # 桅杆：鐵箍、橫桁、垂下的索具
    d=np.array([np.sin(lean[0]),1,np.sin(lean[1])]); d/=np.linalg.norm(d); a=np.array([x,y0,z],float); m=[rd(a,a+d*h,r,k=.5,n=14)]+[tn([(r*1.02,-.4),(r*1.18,-.35),(r*1.18,.35),(r*1.02,.4)],n=14) for _ in ()]
    m+=[hop(tn([(r*.9,-.5),(r*1.2,-.4),(r*1.2,.4),(r*.9,.5)],PO,14),a+d*q) for q in np.arange(5,h,9)] if HI() else []
    for f,w in yards:
        c=a+d*h*f; t=np.array([1,.10*np.sin(f*20),.05]); m.append(rd(c-t*w,c+t*w,r*.5,k=.5,n=10))
        if HI(): m+=[tb([c+t*w*q,c+t*w*q*.7+(0,-h*.12,0),c+t*w*q*.25+(0,-h*.17,0),c+(0,-h*.10,0)],.10,DB,5) for q in (-1,1)]
    if HI(): m+=[tb([a+d*h*.92,(a+d*h*.5)+(s*4,-2,0),(s*13,y0-2,z+dz)],.13,DB,5) for s in (-1,1) for dz in (-3,3)]
    return m
@prop
def shipA(): # 木船時代：長 150、寬 38、深 32，船頭與船尾高高翹起，側面破開露出肋骨
    K='A',150.,38.,30.; m=hull(*K,T_(76,30),T_(19,8),.40,5)+ribs(*K,np.linspace(.05,.95,T_(34,16)),.62,.15,2,1.06)+keel(*K,1.1)+endpost('A',150.,30.,1.2,.012)+endpost('A',150.,30.,1.0,.985)+rail_(*K,.02,.98,.55)
    m+=deckb(*K,np.linspace(.12,.9,T_(24,8)),.78,.5)+deckb(*K,np.linspace(.12,.9,T_(24,8)),.46,.5)
    m+=[wd((x,23.6,z),(1.0,.18,7.),b=.03) for x in np.arange(-13,14,T_(2.3,4.6)) for z in (-22,-6.5,24) if (x*7+z)%5>1.4]
    m+=mast(0,-32,4,62,1.25,(.10,-.12),((.58,17),(.80,11)))+mast(0,6,4,74,1.4,(.07,.03),((.52,20),(.74,14),(.90,8)))+mast(0,42,8,38,1.1,(-.16,.12),((.7,12),))
    m+=[rd((0,33,-72),(0,50,-104),1.0,k=.5,n=12)]+[wd((s*9.6,38.4,56+q*5.0),(.35,2.4,2.3),b=.05) for s in (-1,1) for q in range(3)]+[wd((x,36,71.5),(1.25,5,.35),b=.05) for x in np.arange(-8,9,2.8)]+[bx((x,37,72),(.7,1.5,.3),DB) for x in (-6.6,-2.2,2.2,6.6)]
    return join(m)
@prop
def shipB(): # 鐵甲船時代：長 190、寬 30、深 26，三根煙囪、層層艙樓、吊艇架、船尾的螺旋槳
    K='B',190.,30.,24.; m=hull(*K,T_(80,30),T_(15,7),.33,11,.35,.22)+ribs(*K,np.linspace(.04,.96,T_(36,16)),.45,0,3,1.,9)+keel(*K,.9)+endpost('B',190.,24.,1.0,.006)+rail_(*K,.01,.99,.4)+deckb(*K,np.linspace(.08,.94,T_(26,8)),.97,.35)
    H=24.; m+=[bx((x,H+.1,z),(3.6,.2,8.6),b=.04) for x in (-7.4,0,7.4) for z in (-52,-34,-16,2,20,38,56) if not (x==0 and z in (-16,38))]
    for i,(z,l,w,h) in enumerate(((-8,46,9.5,2.1),(-14,32,8.2,2.0),(-24,12,8.6,1.8),(-26,7,6.5,1.6))):
        y=H+.3+sum((2.1,2.0,1.8,1.6)[:i])*2; m+=[bx((0,y+h,z),(w,h,l/2),b=.12),bx((0,y+h*2+.12,z),(w+.9,.15,l/2+.9),b=.05)]
        if HI(): m+=[ (lambda p,R: bx(p,(.42,.5,.12),DB,.3,R=R))((s*(w+.04),y+h*1.1,z+q),ry(PI/2)) for s in (-1,1) for q in np.arange(-l/2+1.6,l/2-1,2.9)]+[rd((s*(w+.8),y+h*2+.2,z+q),(s*(w+.8),y+h*2+1.4,z+q),.06,n=5) for s in (-1,1) for q in np.arange(-l/2,l/2+1,3.2)]+[rd((s*(w+.8),y+h*2+1.4,z-l/2-.8),(s*(w+.8),y+h*2+1.4,z+l/2+.8),.07,n=5) for s in (-1,1)]
    for z,h,t in ((-12,24,.05),(2,24,.07),(15,17,.20)): m+=[hop(tn([(2.9,0),(3.2,.5),(2.9,1.2),(2.8,h-2.6),(3.2,h-2.3),(3.2,h-1.2),(2.85,h-1),(2.9,h),(2.4,h),(2.4,h-3)],n=30),(0,H+7.5,z),rx(t))]+([tb([(2.6*np.cos(a),H+7.5+h*.86,z+2.6*np.sin(a)+t*h*.8),(9*np.cos(a),H+8,z+9*np.sin(a))],.08,DB,5) for a in (.6,2.5,3.8,5.6)] if HI() else [])
    m+=mast(0,-38,H,40,.55,(.03,-.08),((.72,7),))+mast(0,52,H,32,.5,(-.05,.1),((.7,6),))
    if HI(): m+=[tb([(s*13.4,H,z),(s*13.4,H+4.2,z),(s*14.6,H+5.4,z),(s*16.4,H+5.0,z)],.22,n=7) for s in (-1,1) for z in np.arange(-26,34,8.5)]+[rd((s*(13.9 if abs(z)<55 else 12),H+.2,z),(s*(13.9 if abs(z)<55 else 12),H+1.5,z),.07,n=5) for s in (-1,1) for z in range(-54,60,4)]
    m+=[prop3((s*6.5,4.6,90),4.2) for s in (-1,1)]+[rd((s*6.5,4.6,70),(s*6.5,4.6,90),.5,n=12) for s in (-1,1)]+[bx((0,7,95),(.35,6.5,2.8),b=.15)]
    return join(m)
def prop3(p,r): # 四葉螺旋槳，軸朝 z
    m=[mt(xf(lathe([(0,-1.0),(.8,-.8),(1.0,0),(.7,1.0),(0,1.5)],seg(16),PO,.35),(0,0,0),rx(PI/2)),1.)]
    for k in range(4):
        n,q=T_(9,5),T_(6,3); s,t=np.meshgrid(np.linspace(0,1,n),np.linspace(-1,1,q),indexing='ij'); w=np.sin(np.clip(s*.86+.14,0,1)*PI)**.6*1.35; an=.95-.55*s; y=.8+s*(r-.8); X=np.stack([t*w*np.cos(an)*1.0,y,t*w*np.sin(an)],-1); b=skin(X,np.ones((n-1,q-1),bool),.12,PO,1.); m.append(xf(b,(0,0,0),rz(k*PI/2)))
    return xf(join(m),p)
@prop
def shipC(): # 只剩肋骨：長 150，像教堂的拱頂
    K='A',150.,42.,36.; m=ribs(*K,np.linspace(.05,.95,T_(26,18)),.95,.55,8,1.10,13)+keel(*K,1.5)+endpost('A',150.,36.,1.7,.012)+endpost('A',150.,36.,1.4,.985)
    u=np.linspace(.08,.92,T_(24,10))
    for v,sd in ((.30,1),(.52,2)):
        for s in (-1,1): a,y,dz=sect('A',u,np.full_like(u,v)); Q=np.stack([s*(a*21-.5),y*36,(u-.5+dz)*150],1); g=len(u)//3; m+=[sweep(Q[i:i+g+1],.5,.35,(0,1,0)) for i in (0,g*2) ]
    return join(m)
@prop
def hullX(): # 轉輪艙的外殼：一段斷開的船身，兩端露出肋骨；中心在艙的正中間，甲板在 y=0
    K='A',112.,25.,19.; u=np.linspace(.23,.79,T_(46,20)); v=np.linspace(.02,1,T_(17,8)); U_,V_=np.meshgrid(u,v,indexing='ij'); w,y,dz=sect('A',U_,V_); m=[]
    for s in (-1,1):
        X=np.stack([s*(w*12.5+.3),y*19,(U_-.5+dz)*112],-1); uc=np.abs((u[1:]+u[:-1])/2-.51)/.28; vc=(v[1:]+v[:-1])/2; uu,vv=np.meshgrid(uc,vc,indexing='ij'); q=nzs(uu*6+s,vv*4,20+(s>0)*3); m.append(skin(X,(q>.30+.42*np.clip((uu-.78)/.22,0,1)+.18*np.clip((vv-.8)/.2,0,1))&(uu<.99),.3,BR,.5,np.full((len(u)-1,len(v)-1),.16)))
    m+=ribs(*K,np.linspace(.205,.815,T_(30,14)),.32,.25,4,1.12)+[xf(join(rail_('A',112.,25.,19.,.23,.79,.28)),(0,0,0))]+mast(0,-12,14,34,.62,(.09,-.10),((.6,9),(.82,6)))+mast(0,16,14,20,.55,(-.12,.06),())
    return xf(join(m),(0,-5.2,-1.))
# ---- 山一樣的船錨與鎖鍊
@prop
def anchor(): # 高 80；兩支彎臂與鏟形的爪
    P_=[(-30,17,0),(-26,8,0),(-16,2.4,0),(0,0,0),(16,2.4,0),(26,8,0),(30,17,0)]; Q=np.array(curve(P_,T_(6,3))); w=np.interp(np.linspace(0,1,len(Q)),[0,.5,1],[2.2,4.6,2.2]); m=[sweep(Q+[0,3.5,0],w*.75,w,(0,0,1),k=0.)]
    m+=[sweep([(0,2,0),(0,30,0),(0,62,0),(0,72,0)],[3.4,2.9,2.4,2.5],[3.8,3.2,2.6,2.7],(0,0,1),k=0.),rd((0,64,-22),(0,64,22),1.9,k=.5,n=16)]+[hop(tn([(1.9,-1),(2.6,-.8),(2.6,.8),(1.9,1)],PO,16),(0,64,q),rx(PI/2)) for q in (-20,-8,8,20)]
    for s in (-1,1): m.append(hop(ex(Polygon([(0,9),(5.5,1),(4.8,-7),(0,-10),(-4.8,-7),(-5.5,1)]),-.8,.8,bev=.4),(s*29.6,19,0),ry(s*PI/2)@rx(-.42)))
    m.append(mt(tube([(5.2*np.cos(a),76+5.2*np.sin(a),0) for a in np.linspace(0,2*PI,T_(33,14))],1.25,BR,.42,seg(12)),0.)); return join(m)
@prop
def link(): # 鎖鍊的一環：長 16、寬 10，中間有橫檔；一輛火車穿得過
    a=np.linspace(0,2*PI,T_(37,17)); Q=[(3.6*np.cos(t),0,(4.4 if np.sin(t)>0 else -4.4)*(1 if abs(np.sin(t))>1e-6 else 0)+3.6*np.sin(t)) for t in a]; return join([tb(Q,1.35,n=14),rd((-3.4,0,0),(3.4,0,0),.85,n=12)])
# ---- 飛行的殘骸
@pick('dbA','dbB','dbC','dbD','dbE','dbF','dbG','dbH')
def db(i):
    if i==0: u,v=np.meshgrid(np.linspace(-1,1,T_(9,5)),np.linspace(-1,1,T_(7,4)),indexing='ij'); X=np.stack([u*1.8,.55*np.sin(u*2.1+v)+.2*v*v,v*1.3],-1); r=np.random.RandomState(4).rand(u.shape[0]-1,u.shape[1]-1)>.10; return join([skin(X,r,.07)]+[tb([(x,.55*np.sin(x/1.8*2.1+q)+.2*q*q-.12,q*1.3) for q in np.linspace(-1,1,6)],.07) for x in (-1.2,0,1.2)])
    if i==1: return join([mt(tube([(1.3*np.cos(a),1.3*np.sin(a),0) for a in np.linspace(0,5.3,T_(26,12))],.12,BR,.42,seg(9)),.5)]+[rd((0,0,0),(1.25*np.cos(a),1.25*np.sin(a),0),.06,k=.5,n=7) for a in np.linspace(0,5.2,8)]+[hop(tn([(0,-.2),(.26,-.16),(.26,.16),(0,.2)],PO,14,1.),(0,0,0),rx(PI/2))])
    if i==2: return join([br((x,y,-2.4),(x,y,2.4),.08) for x in (-.4,.4) for y in (-.4,.4)]+[br((x,-.4,z),(x,.4,z+.8),.05) for x in (-.4,.4) for z in np.arange(-2.4,2.3,.8)]+[br((-.4,y,z),(.4,y,z),.05) for y in (-.4,.4) for z in np.arange(-2.4,2.5,.8)])
    if i==3: return join([tn([(.32,-1.6),(.40,-1.6),(.40,-1.45),(.32,-1.4),(.32,1.2),(.42,1.25),(.42,1.45),(.27,1.45),(.27,-1.6),(.32,-1.6)],n=18)]+[rd((.36*np.cos(a),1.2,.36*np.sin(a)),(.36*np.cos(a),1.5,.36*np.sin(a)),.035,PO,n=6) for a in np.arange(8)*PI/4])
    if i==4: return join([tn([(0,0),(.44,.0),(.55,.35),(.58,.65),(.55,.95),(.44,1.3),(0,1.3)],n=20,k=.5)]+[tn([(r,y-.05),(r+.03,y-.04),(r+.03,y+.04),(r,y+.05)],PO,20) for r,y in ((.50,.18),(.58,.5),(.58,.8),(.50,1.12))])
    if i==5: return prop3((0,0,0),2.2)
    if i==6: return join([rd((0,0,-4),(0,.3,3.4),.20,k=.5,n=10),rd((-1.6,.1,-1.4),(1.6,.3,-1.2),.10,k=.5,n=8),tb([(1.6,.3,-1.2),(1.2,-.6,.4),(.3,-.4,1.8),(0,.2,3)],.03,DB,5),tb([(-1.6,.1,-1.2),(-1.0,-.8,.2),(-.4,-.3,2)],.03,DB,5)])
    return join([wd((.0+q*.06,0,q*.42),(1.7+(q*37%5)*.12,.05,.19),ry((q*13%5-2)*.03)) for q in range(-3,4)]+[wd((s,-.12,0),(.10,.08,1.5),b=.02) for s in (-1.1,1.1)])
@prop
def helm(): # 立成路標的方向盤（船舵輪），插在一根歪斜的柱子上
    m=[tb([(0,-.6,0),(.03,.9,.02),(-.02,2.1,0)],.075,n=9,k=.5)]; R=lambda q: hop(q,(0,2.15,.12),rx(-.12)); w=[mt(tube([(.62*np.cos(a),.62*np.sin(a),0) for a in np.linspace(0,2*PI,T_(33,14))],.05,BR,.42,seg(9)),.5),mt(tube([(.44*np.cos(a),.44*np.sin(a),0) for a in np.linspace(0,2*PI,T_(29,12))],.03,PO,.3,seg(7)),1.),hop(tn([(0,-.09),(.13,-.07),(.13,.07),(.05,.11),(0,.11)],PO,16,1.),(0,0,0),rx(PI/2))]+[rd((.1*np.cos(a),.1*np.sin(a),0),(.86*np.cos(a),.86*np.sin(a),0),.028,k=.5,n=7) for a in np.arange(8)*PI/4]
    return join(m+[R(join(w)),st((.25,.05,.1),(.35,.16,.28),ry(.4)),st((-.3,.02,-.1),(.28,.12,.22),ry(1.1))])
@prop
def wreckP(): # 沙暴公路的作品底座：半埋的船首碎片，頂面切平。頂在 y=1
    r=np.random.RandomState(3); m=[solid([(box((0,.45,0),(.72,.5,.6),.12),BR,.1),(box((.5,.2,.3),(.5,.32,.45),.1),BR,.15),(box((-.55,.15,-.2),(.45,.35,.5),.1),BR,.15)],(-1.5,-.4,-1.2),(1.5,1.2,1.2),T_(.06,.14),T_(900,160),.5,cuts=[(box((0,1.5,0),(3,.5,3)),0)],amp=.04,freq=2.)]
    return join([mt(q,0.) for q in m]+[tn([(0,.98),(.62,.98),(.66,1.0),(.66,1.05),(.62,1.07),(0,1.07)],PO,36,1.)]+[tb([(-.9,.1,.5),(-.7,.7,.55),(-.2,.85,.62),(.5,.6,.66),(1.0,.0,.6)],.06,k=0.)]+[tn([(0,0),(.05,0),(.05,.03),(.03,.05),(0,.05)],PO,8) and hop(tn([(0,0),(.05,0),(.05,.03),(.03,.05),(0,.05)],PO,8),(x,.55+.1*np.sin(x*5),.66),rx(PI/2)) for x in np.linspace(-.5,.6,6)])
# ---- 長堤
@prop
def jetP(): # 一節 4 公尺：九塊厚木板、兩根縱樑、四根木樁
    r=np.random.RandomState(2); m=[wd((r.uniform(-.06,.06),-.08+r.uniform(-.012,.012),-2+.222+i*.444),(3.1+r.uniform(-.06,.08),.075,.205),ry(r.uniform(-.008,.008))) for i in range(9)]+[wd((s*2.2,-.32,0),(.16,.17,2.02)) for s in (-1,1)]
    m+=[rd((s*2.75,-7,z),(s*2.72,.75+.12*np.sin(z*3+s),z),.19,k=.5,n=12) for s in (-1,1) for z in (-1.4,)]+[br((-2.7,-2.6,-1.4),(2.7,-.5,-1.4),.09,k=.5)]+[tb([(s*2.95,.45,-1.4),(s*2.74,.50,-1.2),(s*2.53,.45,-1.4),(s*2.74,.42,-1.6),(s*2.95,.45,-1.4)],.035,DB,6) for s in (-1,1)]
    if HI(): m+=[hop(tn([(0,0),(.028,0),(.02,.014),(0,.016)],PO,7),(s*2.2+q*.06,-.005,-1.78+i*.444)) for s in (-1,1) for i in range(9) for q in (-1,1)]
    return join(m)
@prop
def crate(): # 木箱，1.0 見方，四邊有框、斜撐與鐵角
    m=[]
    for a in range(4): R=ry(a*PI/2); m+=[hop(q,(0,0,0),R) for q in [wd((x,.5,.45),(.105,.44,.02)) for x in np.linspace(-.35,.35,4)]+[wd((0,y,.485),(.5,.06,.022)) for y in (.06,.94)]+[wd((s*.44,.5,.485),(.06,.39,.022)) for s in (-1,1)]+[br((-.38,.14,.485),(.38,.86,.485),.045,k=.5,t=.02)]]
    m+=[wd((x,.98,0),(.115,.02,.49)) for x in np.linspace(-.375,.375,4)]+[bx((s*.46,y,t*.46),(.055,.07,.055),PO,.35,b=.01) for s in (-1,1) for t in (-1,1) for y in (.05,.95)]; return join(m)
@prop
def boll(): return join([tn([(0,0),(.34,0),(.34,.08),(.2,.14),(.17,.55),(.24,.66),(.30,.72),(.28,.84),(.12,.90),(0,.91)],n=24)]+[mt(tube([(.21*np.cos(a),.25+.008*a,.21*np.sin(a)) for a in np.linspace(0,18,T_(70,26))],.03,DB,.7,6),.5)])
@prop
def shoe(): # 一雙青銅的鞋，鞋頭朝 -z
    m=[]
    for s in (-1,1):
        f=U(ell((s*.075,.045,-.09),(.05,.045,.10)),ell((s*.07,.05,.06),(.042,.05,.08)),cap((s*.068,.08,.07),(s*.066,.14,.085),.044,.046),k=.03); m.append(solid([(f,BR,0),(ell((s*.075,.010,-.09),(.054,.016,.108)),DB,.01),(ell((s*.070,.010,.055),(.046,.016,.092)),DB,.01)],(s*.075-.08,-.01,-.22),(s*.075+.08,.25,.18),T_(.011,.024),T_(900,90),.45,cuts=[(ell((s*.066,.17,.085),(.032,.10,.040)),.006),(box((s*.066,.235,.08),(.1,.05,.1)),0)]))
    return join([mt(q,0.) for q in m]+([tb([(s*.05,.10-.01*i,.02-.03*i),(s*.09,.10-.01*i,.015-.03*i)],.006,PO,5) for s in (-1,1) for i in range(3)] if HI() else []))
@prop
def bellp(): # 堤頭的鐘架
    return join([wd((s*.75,1.7,0),(.10,1.7,.10)) for s in (-1,1)]+[wd((0,3.42,0),(1.05,.10,.14)),br((-.7,2.6,0),(-.2,3.35,0),.05,k=.5),br((.7,2.6,0),(.2,3.35,0),.05,k=.5),tn([(.0,3.0),(.10,3.0),(.18,2.9),(.24,2.6),(.36,2.35),(.42,2.28),(.38,2.28),(.20,2.6),(.0,2.8)],PO,30,1.),rd((0,2.2,0),(0,2.9,0),.03),tn([(0,2.08),(.07,2.12),(.07,2.2),(0,2.25)],PO,10)])
@prop
def stepP(): # 一雙鞋印，鞋頭朝 -z
    return xf(join([ex(UU([af.translate(af.scale(circ(0,0,1,16),.048,.10),s*.085,.05+.03*s),af.translate(af.scale(circ(0,0,1,16),.038,.055),s*.080,-.115+.03*s)]),-.001,.002,DB,0,.25,.9) for s in (-1,1)]),(0,0,0),rx(-PI/2))
# ---- 帷幕
@prop
def gateF(): # 掛薄片的架子：寬 5、高 6.4
    m=[]
    for s in (-1,1): m+=[tn([(0,0),(.30,0),(.30,.10),(.20,.16),(.11,.26),(.095,3),(.085,6.2),(.13,6.26),(.13,6.36),(.05,6.5),(0,6.52)],n=16)]; m[-1]=hop(m[-1],(s*2.5,0,0)); m+=[tb([(s*2.5,5.6,0),(s*2.2,5.75,0),(s*1.95,6.05,0)],.04,PO,7,1.)]
    return join(m+[rd((-2.75,6.05,0),(2.75,6.05,0),.05,PO,1.,9)]+[hop(tn([(.055,-.02),(.085,-.015),(.085,.015),(.055,.02)],PO,12,1.),(x,6.05,0),rz(PI/2)) for x in np.linspace(-2.3,2.3,T_(12,5))])
@prop
def tabL(): # 矮几：捲足、浮雕邊；頂在 y=.62
    leg=LineString([(0,.52),(-.07,.38),(-.02,.20),(.09,.09),(.10,.0),(.0,-.0)]).buffer(.045,3); m=[wd((0,.57,0),(.95,.045,.52),b=.02),wd((0,.60,0),(.90,.022,.47)),wd((0,.49,.44),(.80,.045,.03)),wd((0,.49,-.44),(.80,.045,.03))]
    for s in (-1,1):
        for t in (-1,1): m.append(hop(ex(leg,-.04,.04,k=.5),(s*.80,0,t*.42),ry(0 if s<0 else PI)))
    if HI(): m+=[hop(tn([(0,0),(.05,0),(.035,.02),(0,.025)],PO,10,1.),(x,.49,t*.47),rx(t*PI/2)) for x in np.linspace(-.64,.64,7) for t in (-1,1)]
    return join(m)
@prop
def mirB(): # 蓋著布的銅鏡：圓鏡、雲頭架（布在網頁裡做）
    m=[hop(tn([(0,-.05),(.62,-.05),(.70,-.02),(.70,.02),(.64,.05),(.60,.03),(0,.03)],PO,44,1.,.12),(0,1.55,0),rx(PI/2)),wd((0,.05,0),(.75,.05,.28))]+[tb([(s*.55,.1,0),(s*.80,.6,0),(s*.78,1.2,0),(s*.70,1.55,0)],.045,n=9,k=.5) for s in (-1,1)]+[tb([(s*.70,1.55,0),(s*.82,1.95,0),(s*.70,2.2,0),(s*.62,2.08,0)],.03,PO,8,1.) for s in (-1,1)]; return join(m)
@prop
def rockM(): # 遠山：鑿出來的稜面，底 60、高 46
    rs=np.random.RandomState(5); f=U(*[cap((x,-6,z),(x*.6,h,z*.6),r,r*.16) for x,z,h,r in ((0,0,40,21),(-17,4,29,18),(16,-3,33,17),(6,12,20,16),(-6,-12,24,16),(29,5,16,15),(-31,-2,17,15),(9,-6,37,14))],k=5); m=solid([(f,BR,0)],(-46,-1,-32),(46,50,32),T_(1.15,2.6),T_(3600,600),.5,amp=3.2,freq=.20); return mt(m,0.)
# ---- 轉輪艙
@prop
def frameR(): # 船身裡的一道肋：寬 13、高 9.4 的拱，底下接甲板
    a=np.linspace(0,PI,T_(19,9)); Q=[(-6.4,-1.2,0),(-6.55,1.6,0)]+[(6.55*np.cos(PI-t),3.4+6.0*np.sin(t),0) for t in a]+[(6.55,1.6,0),(6.4,-1.2,0)]; m=[sweep(np.array(Q,float),.20,.34,(0,0,1))]
    if HI(): m+=[hop(tn([(0,0),(.07,0),(.05,.04),(0,.05)],PO,8),(6.2*np.cos(PI-t),3.4+5.66*np.sin(t),s*.1)) for t in a[2:-2:2] for s in (-1,1)]
    return join(m+[wd((0,-.42,0),(6.4,.24,.17)),br((-6.3,1.0,0),(-5.2,-.3,0),.12,k=.5),br((6.3,1.0,0),(5.2,-.3,0),.12,k=.5)])
@prop
def panH(): # 肋與肋之間的艙壁：一節 4 公尺，直牆貼著 x=6.5 內面，有三層裝轉輪的托架
    m=[]; n=T_(11,5)
    for s in (-1,1): m+=[wd((s*6.78,-.9+i*(5.2/n)+.2,0),(.09,5.2/n*.48,1.99),rz(s*-.02)) for i in range(n)]
    for i in range(T_(14,7)): t=(i+.5)/T_(14,7)*PI; m.append(wd((6.85*np.cos(t),3.5+6.25*np.sin(t),0),(.72*T_(1,2),.08,1.99),rz(t-PI/2)))
    for s in (-1,1): m+=[bx((s*6.42,y,0),(.05,.05,1.98),PO,.35) for y in (.62,1.74,2.86,3.98)]+[rd((s*6.55,y+.56,-1.98),(s*6.55,y+.56,1.98),.035,DB,n=7) for y in (.62,1.74,2.86)]
    return join(m)
@prop
def grate(): # 甲板：一節 4 公尺，中間是格柵，兩側木板
    m=[wd((s*(1.75+.42*i+.2),-.07,0),(.20,.06,1.99)) for s in (-1,1) for i in range(10)]+[bx((s*1.52,-.06,0),(.06,.07,1.99)) for s in (-1,1)]+[bx((x,-.05,0),(.022,.045,1.98),b=0) for x in np.linspace(-1.4,1.4,T_(17,7))]+[bx((0,-.06,z),(1.46,.03,.03),b=0) for z in np.linspace(-1.8,1.8,T_(9,4))]; return join(m)
@pick('rotA','rotB','rotC')
def rot(i): # 轉輪：半徑 .5，軸朝 z，邊緣有缺口或刻字的凸齒（沒有字）
    r=.5; n=(26,20,13)[i]; s=UU([circ(0,0,.43,40)]+[af.rotate(sb(.40,-.030-.012*i,.5,.030+.012*i),k*360/n,origin=(0,0)) for k in range(n)]) if HI() else circ(0,0,.48,16)
    if i==1: s=s.difference(UU([af.rotate(circ(.27,0,.075,12),k*72,origin=(0,0)) for k in range(5)]))
    m=[ex(s,-.07,.07,bev=.012),hop(tn([(0,-.10),(.13,-.10),(.15,-.07),(.15,.10),(.12,.13),(.05,.14),(.05,.18),(0,.18)],PO,18,1.),(0,0,0),rx(PI/2)),bx((0,.33,.085),(.022,.07,.02),PO,.3,k=1.)]
    if i==2 and HI(): m+=[tb([(.15*np.cos(a),.15*np.sin(a),.09),(.38*np.cos(a+.5),.38*np.sin(a+.5),.09)],.016,PO,5,1.) for a in np.arange(6)*PI/3]
    if i==0: m.append(hop(tn([(.34,-.02),(.38,-.02),(.38,.02),(.34,.02),(.34,-.02)],PO,30,1.),(0,0,.08),rx(PI/2)))
    return join(m)
@prop
def benchW(): # 工作檯：抽屜、虎鉗、捲線；頂在 y=.92
    m=[wd((0,.88,0),(1.1,.045,.44)),wd((0,.72,0),(1.0,.11,.38))]+[wd((s*.96,.36,t*.33),(.07,.36,.07)) for s in (-1,1) for t in (-1,1)]+[wd((0,.18,0),(1.0,.03,.36))]
    for x in (-.5,.5): m+=[wd((x,.72,.39),(.42,.085,.015)),tb([(x-.09,.72,.41),(x-.07,.70,.45),(x+.07,.70,.45),(x+.09,.72,.41)],.012,PO,6,1.)]
    m+=[hop(tn([(0,0),(.10,0),(.10,.02),(.03,.04),(.03,.16),(.10,.18),(.10,.20),(0,.20)],PO,16,1.),(.82,.21,.05)),bx((-.55,.30,0),(.28,.10,.22))]; return join(m)
@pick('noteP','noteC')
def note(i): # 釘在牆上的紙，算到一半；第二種被圈起來
    m=[bx((0,0,0),(.15,.21,.003),BO,.8,b=0,k=.25)]; r=np.random.RandomState(4+i); m+=[bx((-.12+w/2+x,.16-j*.034,.004),(w/2,.004,.002),DB,.8,b=0) for j in range(9) for x,w in [(r.uniform(0,.05),r.uniform(.05,.19))] if j<7-i]
    if i: m.append(mt(tube([(.115*np.cos(a)*1.05,-.02+.07*np.sin(a),.008) for a in np.linspace(.2,6.7,T_(30,12))],.005,PO,.3,5),1.))
    return join(m+[hop(tn([(0,0),(.012,0),(.008,.008),(0,.01)],PO,8,1.),(0,.19,.004),rx(PI/2))])
@prop
def pipeB(): # 艙頂的管束與閥
    return join([rd((x,y,-2),(x,y,2),r,n=10) for x,y,r in ((0,0,.13),(.34,.05,.09),(-.3,.06,.07))]+[hop(tn([(.13,-.08),(.20,-.07),(.20,.07),(.13,.08)],PO,16),(0,0,z),rx(PI/2)) for z in (-1.3,1.3)]+[mt(tube([(.17*np.cos(a),-.36,.17*np.sin(a)) for a in np.linspace(0,2*PI,17)],.02,PO,.3,6),1.),rd((0,-.36,0),(0,0,0),.03)])
# ---- 牆的這一側
@prop
def wallG(): # 花園的牆：一節 4 公尺、高 3.6；灰泥、石帽、底座
    r=np.random.RandomState(7); m=[st((0,1.75,0),(2.0,1.75,.16)),st((0,.22,0),(2.0,.22,.22)),st((0,3.56,0),(2.0,.07,.26)),st((0,3.66,0),(2.0,.05,.18))]+([st((x,y,.165),(.36+r.uniform(-.05,.05),.13,.012),b=.008) for y in np.arange(.7,3.3,.62) for x in np.arange(-1.6,1.7,.9) if r.rand()<.38] if HI() else []); return join(m)
@prop
def gateG(): # 上了鎖的門：鎖與門閂在花園這一面
    m=[st((s*.82,1.7,0),(.17,1.7,.26)) for s in (-1,1)]+[st((0,3.3,0),(1.0,.16,.28))]+[wd((x,1.55,0),(.105,1.5,.045)) for x in np.linspace(-.54,.54,6)]+[bx((0,y,.06),(.62,.05,.02),b=.01) for y in (.5,2.6)]+[bx((0,1.45,.09),(.70,.055,.035),PO,.3,k=1.)]+[bx((s*.5,1.45,.10),(.05,.13,.05)) for s in (-1,1)]+[bx((.12,1.22,.14),(.11,.10,.04),PO,.3,k=1.),tb([(.05,1.30,.14),(.05,1.42,.14),(.12,1.47,.14),(.19,1.42,.14),(.19,1.30,.14)],.016,k=1.)]; return join(m)
@prop
def lineP(): # 晾衣架的柱子
    return join([rd((0,0,0),(0,2.3,0),.05,n=10),br((-.6,2.2,0),(.6,2.2,0),.035),br((-.4,2.17,0),(0,1.8,0),.022),br((.4,2.17,0),(0,1.8,0),.022),st((0,.02,0),(.18,.05,.18))]+[tn([(0,0),(.02,0),(.02,.05),(0,.05)],PO,7) and hop(tn([(0,0),(.02,0),(.02,.05),(0,.05)],PO,7),(x,2.23,0)) for x in (-.5,0,.5)])
@prop
def sprk(): return join([tn([(0,0),(.16,0),(.16,.03),(.05,.06),(.035,.20),(0,.20)],PO,16,1.),rd((-.24,.22,0),(.24,.22,0),.016,PO,1.,7),rd((-.24,.22,0),(-.24,.28,.03),.014,PO,1.,6),rd((.24,.22,0),(.24,.28,-.03),.014,PO,1.,6),tb([(.05,.03,.0),(.3,.02,.1),(.7,.02,.0),(1.3,.02,.3)],.018,DG,6)])
@prop
def flowB(): # 花壇：矮磚邊與一排修剪過的花
    r=np.random.RandomState(6); m=[st((x,.09,z),(.17,.10,.07),b=.015) for x in np.linspace(-1.8,1.8,11) for z in (-.42,.42)]+[bx((0,.07,0),(1.95,.06,.38),DB,.95,b=0)]
    for i in range(T_(26,9)):
        x,z=r.uniform(-1.8,1.8),r.uniform(-.32,.32); h=r.uniform(.22,.44); m.append(mt(tube([(x,.1,z),(x+.02,.1+h*.5,z),(x+r.uniform(-.05,.05),.1+h,z)],.010,GR,.6,4),.75)); m.append(hop(mt(lathe([(0,0),(.06,.02),(.075,.05),(.03,.06),(0,.045)],T_(8,5),(BO,'#d9c7a0','#c9d2c0')[i%3],.7),.25),(x,.09+h,z),rx(.3)))
        for a in range(T_(3,1)): t=r.uniform(0,6.3); m.append(mt(_leaf((x,.12,z),t,.16,GR),.75))
    return join(m)
def _leaf(p,t,l,col): p=np.array(p,float); d=np.array([np.cos(t),0,np.sin(t)]); s=np.array([-d[2],0,d[0]])*l*.13; V=[p-s*.6,p+s*.6,p+d*l*.55+[0,l*.6,0]+s,p+d*l*.55+[0,l*.6,0]-s,p+d*l+[0,l*.7,0]]; n=np.array([-d[0]*.5,.8,-d[2]*.5]); return _mk(V,[[0,1,2],[0,2,3],[3,2,4]],np.tile(n,(5,1)),col,.7)
@pick('tuftA','tuftB')
def tuft(i): # 一叢草，草葉各自彎曲
    r=np.random.RandomState(9+i); n=T_(34,12); m=[]
    for k in range(n):
        a=r.uniform(0,6.3); q=r.uniform(0,.30); h=r.uniform(.10,.24)*(1+i*.8); b=r.uniform(.1,.6)*h; p=np.array([q*np.cos(a*3),0,q*np.sin(a*3)]); d=np.array([np.cos(a),0,np.sin(a)]); s=np.array([-d[2],0,d[0]])*.008; mid=p+d*b*.35+[0,h*.6,0]; V=[p-s,p+s,mid+s*.8,mid-s*.8,p+d*b+[0,h,0]]; m.append(_mk(V,[[0,1,2],[0,2,3],[3,2,4]],np.tile([d[0]*-.4,.9,d[2]*-.4],(5,1)),GR,.7))
    g=join(m); g['C']*=np.repeat(r.uniform(.75,1.2,n),5)[:,None].astype(F); return mt(g,.75)
@prop
def treeG(): # 修剪成圓球的樹
    r=np.random.RandomState(8); f=[(ell((x,y,z),(q,q*.92,q)),GR,.25) for x,y,z,q in ((0,2.7,0,.95),(.4,2.4,.3,.6),(-.42,2.5,-.2,.62),(.1,3.1,-.3,.6))]; return join([mt(solid(f,(-1.4,1.3,-1.4),(1.4,4,1.4),T_(.10,.22),T_(1800,260),.8,amp=.09,freq=4.),.75),tb([(0,0,0),(.03,1,.02),(0,2,0)],[.10,.075,.06],BR,9,.5),tb([(0,1.5,0),(.25,1.9,.15),(.35,2.3,.2)],.035,BR,7,.5)])
@prop
def chairG(): # 花園椅，朝著牆的反方向
    return join([bx((x,.44,.02),(.035,.014,.24)) for x in np.linspace(-.2,.2,6)]+[bx((x,.72,-.25),(.03,.26,.012),R=rx(-.15)) for x in np.linspace(-.2,.2,6)]+[tb([(s*.25,0,.24),(s*.25,.43,.24),(s*.25,.45,-.2),(s*.25,.98,-.31)],.018,n=7) for s in (-1,1)]+[tb([(s*.25,.43,-.2),(s*.25,0,-.32)],.018,n=7) for s in (-1,1)]+[tb([(-.25,.98,-.31),(.25,.98,-.31)],.018,n=7)])
@prop
def wcan(): # 澆水壺
    return join([tn([(0,0),(.13,0),(.14,.02),(.13,.24),(.11,.26),(.11,.23),(0,.22)],PO,22,1.),tb([(.12,.05,0),(.24,.16,0),(.32,.32,0)],[.025,.02,.016],PO,8,1.),hop(tn([(0,0),(.05,0),(.045,.02),(.016,.05),(0,.05)],PO,12,1.),(.345,.36,0),rz(2.5)),tb([(-.12,.06,0),(-.24,.14,0),(-.20,.30,0),(0,.36,0),(.10,.27,0)],.012,PO,7,1.)])
@pick('steleA','steleB')
def stele(i): # 沒有名字的石碑
    s=UU([sb(-.42,-.3,.42,1.25),circ(0,1.25,.42,32)]) if i==0 else Polygon([(-.45,-.3),(.45,-.3),(.42,1.5),(.1,1.72),(-.40,1.55)]); m=[ex(s,-.09,.09,BO,.03,.25,.85),ex(s.buffer(-.07),.09,.10,'#d8cfb8',.005,.25,.85),st((0,.04,0),(.6,.10,.28))]; return join(m)
@prop
def tally(): # 刻滿短線的牆，最後一組沒有刻完；寬 6、高 3.2
    r=np.random.RandomState(3); m=[st((0,1.6,0),(3.0,1.7,.22),b=.05)]; n=0
    for j in range(T_(9,9)):
        for i in range(17):
            x,y=-2.7+i*.33,2.95-j*.31; last=j==8 and i>=9
            if j==8 and i>9: continue
            k=2 if last else 4
            if not HI(): m.append(bx((x+.06,y,.222),(.08,.09,.004),DB,.9,b=0)); continue
            m+=[bx((x+q*.05+r.uniform(-.006,.006),y,.222),(.008,.09+r.uniform(-.015,.01),.005),DB,.9,b=0,R=rz(r.uniform(-.08,.08))) for q in range(k)]
            if not last: m.append(bx((x+.075,y,.224),(.008,.13,.005),DB,.9,b=0,R=rz(-1.0+r.uniform(-.1,.1))))
    return join(m)
@prop
def seal(): # 沙底下的青銅圓盤：同心浮雕，每一圈是一個時代；直徑 6
    m=[tn([(0,0),(.5,.0),(.55,.05),(.75,.05),(.8,.0),(1.4,.0),(1.45,.06),(1.6,.06),(1.65,0),(2.35,0),(2.4,.07),(2.6,.07),(2.65,0),(2.9,0),(3.0,-.05),(3.0,-.3)],PO,72)]
    for k in range(18): a=k*2*PI/18; m.append(hop(ex(Polygon([(-.16,-.05),(.16,-.05),(.11,.06),(-.11,.06)]) if k%3 else Polygon([(-.12,-.06),(.12,-.06),(0,.13)]),0,.06,PO,.015),(1.95*np.cos(a),0,1.95*np.sin(a)),ry(-a-PI/2)@rx(-PI/2),1.4))
    m+=[hop(tn([(0,0),(.09,0),(.06,.05),(0,.06)],PO,10),(1.1*np.cos(a),0,1.1*np.sin(a))) for a in np.arange(12)*PI/6]; return join(m)
@pick('standA','nicheS')
def stand(i): # 作品底座：低矮的青銅圓座；頂在 y=.30
    return join([tn([(0,0),(.60,0),(.64,.03),(.64,.09),(.54,.13),(.50,.18),(.52,.23),(.60,.26),(.60,.30),(0,.30)],BR,40),tn([(.40,.298),(.45,.298),(.45,.312),(.40,.312),(.40,.298)],PO,40,1.)]+[hop(tn([(0,0),(.022,0),(.014,.014),(0,.016)],PO,7,1.),(.59*np.cos(a),.06,.59*np.sin(a))) for a in np.arange(T_(20,8))*2*PI/T_(20,8)]) if i==0 else join([st((0,.30,0),(.62,.30,.34)),st((0,.62,0),(.70,.05,.40)),st((0,.05,0),(.70,.06,.40))])
if __name__=='__main__':
    from view import *; fn='/tmp/w10/props.pkl'; D=pickle.load(open(fn,'rb')) if os.path.exists(fn) and len(sys.argv)>1 else {}; w=sys.argv[1:] or list(P)
    fs=lambda m: m.setdefault('S',np.zeros(len(m['V']),np.int8)); ims=[]
    for k in w:
        try:
            LOD[0]=1.; g=join([P[k]()]); l=None
            if len(g['F'])>500: LOD[0]=.34; l=join([P[k]()]); LOD[0]=1.
            b=(g['V'].max(0)-g['V'].min(0)).max(); c=(g['V'].max(0)+g['V'].min(0))/2; fs(g); v2=dict(g); v2['C']=np.clip(g['C']*2.2,.05,1); im=np.asarray(view(v2,c+np.array([.75,.40,.95])*b*(.8 if b>70 else .95),c,45,400 if b<70 else 640,320 if b<70 else 400))
        except Exception as e: import traceback; LOD[0]=1.; print('!!',k,repr(e)[:200],traceback.extract_tb(e.__traceback__)[-1].line[:160]); continue
        if l is not None: fs(l)
        D[k]=g; D.pop(k+'_lo',None)
        if l is not None and len(l['F'])<.75*len(g['F']): D[k+'_lo']=l
        print(k,len(g['F']),len(l['F']) if l else '',end=' | ',flush=True); ims.append(Image.fromarray(im).resize((400,320)))
    pickle.dump(D,open(fn,'wb')); print('\n',len(D),sum(len(m['F']) for m in D.values())); sheet(ims,8,'/tmp/w10/props.png')
