"""第 1 世界：配置、靜態建築、光照烘焙與打包。輸出 site/worlds/w01/geo.json 與 layout.json"""
import pickle,sys,os; from lib import *; from lib import _simp; import horse,props
from horse import NA,NB,HIP,FOOT; from props import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w01'; os.makedirs(OUT,exist_ok=True); FAST='fast' in sys.argv
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==1]; rs=np.random.RandomState(1); D=np.pi/180
SUN=np.array([-.62,.46,.64]); SUN/=np.linalg.norm(SUN); SEA=478.
pol=lambda th,r,y=0: np.array([r*np.sin(th*D),y,r*np.cos(th*D)])
# ---- 路線：四段入門沿著木馬外圍的弧線
ARC=[(-12.5,5.5,300),(56,77,290),(147,167,282),(233,254,262)]
def pathpts():
    q=[]
    for a,b,r in ARC: q+= [pol(t,r) for t in np.linspace(a-3,b+3,14)]
    return np.array(q)
PP=pathpts()[:,[0,2]]
def dpath(X,Z): d=np.full(X.shape,1e9); [np.minimum(d,np.hypot(X-x,Z-z),out=d) for x,z in PP]; return d
sm=lambda a,b,x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ht(X,Z):
    X,Z=np.asarray(X,float),np.asarray(Z,float); d=dpath(X,Z); r=np.hypot(X,Z); n=lambda f,a: np.sin(X*f+np.sin(Z*f*.8+a)*1.6+a)*np.sin(Z*f*1.1+np.sin(X*f*.7+a*2)*1.4+a*1.7)
    dune=7*(n(.021,.3)+.55)+3.5*n(.047,1.9)+26*sm(330,620,r)*(n(.0085,2.2)*.5+.62); w=sm(9,70,d)*(.25+.75*sm(200,260,r)); low=.8+.28*n(.16,.7)+.12*n(.37,2)
    h=low*(1-w)+dune*w; th=np.degrees(np.arctan2(X,Z)); b=sm(44,16,np.abs(th+3))*sm(250,285,r)*sm(420,350,r); wet=.12+.62*n(.055,1.1)+.22*n(.16,2.7); return h*(1-b)+wet*b # 海灘只比水面高一點
slots=[]; INST={}; keys=[]; W=[0.]
def put(k,p,ry_=0,s=1,c=0,extra=(),grp='out',R=None): INST.setdefault(k,[]).append(dict(p=[round(float(x),3) for x in p],r=round(float(ry_),4),s=s if hasattr(s,'__len__') else round(float(s),4),c=c,x=list(extra),g=grp,R=None if R is None else [round(float(x),4) for x in np.asarray(R).ravel()]))
def key(w,p,q,fov=52,roll=0,up=None): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll]+([*map(float,up)] if up is not None else []))
def slot(si,i,p,n,sz,big,mv,ped=None,py=0,**k): n=np.array(n,float); n/=np.linalg.norm(n); slots.append(dict(id=SC[si]['works'][i],p=[round(float(x),3) for x in p],n=[round(float(x),4) for x in n],sz=sz,big=int(big),mv=mv,ped=ped,py=round(float(py),3),s=si,ph=round(i*1.7+si,2),**k))
_H=[]
def clear(p,cands): # 挑一個沒被木馬擋住的鏡頭位置
    if not _H:
        if not os.path.exists('/tmp/w1/horse.pkl'): return cands[0]
        from embreex import rtcore_scene as rsc; from embreex.mesh_construction import TriangleMesh; h=pickle.load(open('/tmp/w1/horse.pkl','rb')); sc=rsc.EmbreeScene(); TriangleMesh(sc,h['V'][h['F']].astype(F)); _H.append(sc)
    C=np.array(cands,F); d=np.array(p,F)-C; ds=L(d); t=_H[0].run(np.tile(np.array(p,F),(len(C),1)),(-d/ds[:,None]).astype(F),query='DISTANCE')
    ok=np.where(t>ds+2.5)[0]; print('鏡頭',ok[0] if len(ok) else '全被擋'); return C[ok[0]] if len(ok) else C[int(np.argmax(t))]
isbig=lambda i: i%4==2
def at_arc(j,k,off): a,b,r=ARC[j]; return pol(a+(b-a)*k,r+off)
TINTS=['#f07f72','#8fd6bf','#f2c46b','#f9c1b4','#3e8e7e','#e2705e','#a9d3dc','#9a6a86','#fff1e3']
# 全景
key(0,(-330,34,560),(24,205,0),52); key(3.2,(-190,26,470),(20,196,0),56); key(3.2,(-105,9,352),(-10,120,60),60,.03)
for j in range(4):
    N=len(SC[j]['works']); 
    for i in range(N):
        k=(i+.5)/N; sd=1 if i%2 else -1; big=isbig(i); sz=3.3 if big else 2.1; off=sd*(6.6 if big else 5.1); c=at_arc(j,k,0); p=at_arc(j,k,off); n=c-p; g=float(ht(p[0],p[2])); gy=float(ht(c[0],c[2]))
        ped=['shell','hand','brick'][(i+j)%3] if j==0 else 'brick'; h=1.0*(1.5 if big else 1); y=max(g,0)+h+sz/2+.12
        if j==0: y=max(g,.25)+(.62 if ped=='shell' else 1.0)*(1.7 if big else 1)+sz/2+.1; slot(j,i,(p[0],y,p[2]),n,sz,big,'tide',ped,y-sz/2-.1)
        elif j==1: # 門廊：小屋在路旁浮著
            f=n/np.linalg.norm(n); hs=1.25 if big else 1.0; yy=gy+.95+.35*np.sin(i*2.2); hp=p-f*3.0*hs; ry0=np.arctan2(f[0],f[2]); y=yy+.22*hs+sz/2+(.5 if not big else .1); slot(j,i,(p[0],y,p[2]),n,sz,big,'house',None,0,hp=[round(float(x),3) for x in (hp[0],yy,hp[2])],hr=round(float(ry0),4),hs=hs,tint=i%9)
        elif j==2: # 方塊堆裡的凹槽
            f=n/np.linalg.norm(n); ry0=np.arctan2(f[0],f[2]); q=1.55*(1.5 if big else 1); e=np.cross([0,1,0],f); b0=min(g,gy)-.35; y=b0+q+sz/2+.08; slot(j,i,(p[0],y,p[2]),n,sz,big,'still',None)
            for a in range(-1,2):
                for l in range(4):
                    for dd in range(2):
                        if a==0 and dd==0 and l in (1,2): continue
                        o=p-f*(dd*q)+e*(a*q*1.42 if l in(1,2) else a*q); put('cubeA' if (a+l+dd+i)%2 else 'cubeB',(o[0]+rs.uniform(-.06,.06),b0+l*q,o[2]+rs.uniform(-.06,.06)),ry0+rs.randint(4)*np.pi/2+rs.uniform(-.05,.05),q*rs.uniform(.97,1.0),rs.randint(9))
            if i==4: put('sprout',(p+e*q*1.0+f*.45+[0,0,0])*[1,0,1]+[0,b0+4*q-.02,0],0,1.6)
        else: slot(j,i,(p[0],gy+1.22+sz/2+.05,p[2]),n,sz,big,'belt',None)
        a=k-(5.2 if big else 3.6)/(ARC[j][2]*(ARC[j][1]-ARC[j][0])*D); e=at_arc(j,a,-sd*.9); key(1,(e[0],float(ht(e[0],e[2]))+(1.75 if not big else 1.35),e[2]),(p[0],slots[-1]['p'][1]+(.1 if big else -.05),p[2]),50 if not big else 56,-sd*.03)
    if j==0: key(1.6,pol(26,322,36),(40,170,20),62,.08); key(1.2,pol(45,318,16),pol(66,296,12),60,.04)
    if j==1: key(1.6,pol(100,330,70),(90,230,0),64,.08); key(1.3,pol(132,316,30),pol(155,290,12),60,.04)
    if j==2: key(1.6,pol(188,330,60),(-60,190,0),64,.06); key(1.4,pol(220,300,26),pol(240,268,6),60,.04)
# ---- 進入後腿：門、豎井、腹腔
key(1.3,(-190,20,150),(-127,40,70),58); key(1.0,(-131,31,96),(-127,33,70),58); key(1.3,(FOOT+(HIP-FOOT)*.30),(FOOT+(HIP-FOOT)*.8+[0,8,0]),70,0,(.2,.5,-.8)); key(1.3,(HIP+[2,6,-3]),(-40,196,-26),68,0,(.1,.9,-.35)); key(1.2,(-72,188,-22),(-30,190,-42),62)
RY=185.7; NT=len(SC[4]['works'])
for i in range(NT):
    x=(i-(NT-1)/2)*11.7; big=isbig(i); sz=3.2 if big else 2.1; m=i%3; lx,ly,lz=[(-3.4,3.05,-.5),(0,3.3,-.2),(3.5,3.1,-.4)][m]
    if big: lx,ly,lz=(1.7 if m!=1 else 0),1.35+sz/2,.9
    put('carriage',(x,RY,-42),0,1,i%9,[i],'in'); slot(4,i,(x+lx,RY+ly,-42+lz),(0,0,1),sz,big,'train',None,0,car=i); key(1,(x+lx-3.0,RY+(1.9 if not big else 2.4),-42+lz+5.6+(1.2 if big else 0)),(x+lx,RY+ly,-42+lz),54,.02)
put('suitcase',(-20,RY,-33.6),.5,1.2,0,[],'in')
key(1.2,(70,188,-26),(60,178,6),64,.1); FY=162.6; N=10
for i in range(N):
    x=58-i*11.6; sd=1 if i%2 else -1; big=isbig(i); sz=3.2 if big else 2.1; z=14+sd*(6.4 if big else 5.0); hang=i%4==3; y=FY+2.15 if not big else FY+2.7; slot(5,i,(x,y,z),(0,0,-sd),sz,big,'hang' if hang else 'boat',None,0,hr=round(float(rs.uniform(-.6,.6)),3)); key(1,(x+(4.2 if not big else 5.6),FY+1.75,14-sd*.8),(x,y,z),52,.02*sd)
rt=np.random.RandomState(9)
for i in range(46): 
    x=rt.uniform(-92,88); z=rt.uniform(-24,44)
    if abs(z-14)<9.5: z=14+np.sign(z-14+.01)*rt.uniform(9.5,20)
    if z>38: z=rt.uniform(26,36)
    put('treeB' if i%3 else 'treeA',(x,144+.0*i,z),rt.rand()*6.28,rt.uniform(.85,1.2),0,[],'in')
key(1.3,(-68,176,16),(-60,200,4),64,-.06); CY=205.; key(1.0,(-60,CY+2.6,2),(-46,CY+1.8,0),62)
doors=[]
for i in range(10):
    x=-46.2+i*5.1; sd=1 if i%2 else -1; big=isbig(i); sz=2.5 if big else 1.9; slot(6,i,(x,CY+(1.95 if not big else 2.1),sd*5.2),(0,0,-sd),sz,big,'door','brick' if not big else None,CY,door=len(doors)); doors.append([x,CY,sd,1]); doors.append([x+.4,CY,-sd,0]); key(1,(x+.62,CY+1.8,-sd*1.55),(x+.02,CY+1.85,sd*4),58)
for i in range(20): q=rs.uniform(-47,3); put('shoe',(q,CY+.02,rs.uniform(-1.7,1.7)),rs.rand()*6.28,1,i%9,[],'in',None)
key(.9,(5.5,CY+1.9,0),(12,CY+1.8,1),62); S0=1.; x0=9.; rooms=[]
for i in range(9):
    s=S0*1.19**i; big=isbig(i); sz=3.0 if big else 2.1; sz=min(sz,2.2*s) ; lp=[(1.35,1.02,-1.25),(3.45,1.06,-1.45),(3.35,1.44,-2.05)][i%3]; p=np.array([x0+lp[0]*s,CY+lp[1]*s+sz/2,lp[2]*s]); rooms.append([round(x0,3),round(s,4)]); put('room',(x0,CY,0),0,s,(i*2)%9,[i],'in'); slot(7,i,p,(0,0,1),sz,big,'still',None)
    if i: out=s<1.95; key(.45,(x0-.2,CY+max(1.75,min(1.2*s,.8*(p[1]-CY))),(2.5*s+2.0) if out else .35*s),(x0+2*s,p[1]-.3,(.2 if not out else 1.0)*s),60)
    key(1,(max(p[0]-2.2,x0+.45),p[1]+.1,p[2]+5.4+(1 if big else 0)),p,54,.02); x0+=5*s+.14
key(1.0,(101,212,17),(103,230,6),66,.05); key(1.1,(103,229,7),(112,250,0),70,0,(-.5,.8,0)); U_=(NB-NA)/np.linalg.norm(NB-NA); ax=lambda t: NA+(NB-NA)*t
for i in range(10):
    t=.09+.078*i; a=.9+i*1.45; dr=np.array([np.cos(a),0,np.sin(a)]); big=isbig(i); sz=2.9 if big else 2.1; p=ax(t)+dr*(6.6 if not big else 7.2); slot(8,i,p,-dr,sz,big,'maze','brick' if i%2 else 'hand',p[1]-sz/2-.1); q=p-dr*7.6+[0,.25,0]; key(1,q,p,56,.03); put('step',(p[0]+dr[0]*1.2,p[1]-sz/2-(1.05 if not big else 1.5),p[2]+dr[2]*1.2),np.pi/2-a,(1.3,1.6,2.6),i%9,[],'in')
RINGS=25; pan=[]
X_=np.cross(U_,[0,0,1]); X_/=np.linalg.norm(X_)
for r in range(RINGS):
    c=ax(.0+r*.0405)
    for q in range(17):
        a=q/17*6.2832+(r%2)*.18; d=X_*np.cos(a)+np.array([0,0,1])*np.sin(a); tg=np.cross(U_,-d); ex=ax(.93); 
        if r>=22 and d@np.array([.1,.1,.99])>.72: continue
        put('panel',c+d*14.6,0,.98,(r+q)%4,[r,q],'in',np.stack([tg,U_,-d],1))
e=ax(.965)+U_*4; put('step',e+[-6,-3,-2],.4,(1,1,1),2,[],'in'); put('tinydoor',e+[-6,-2.95,-2],.6,1.4,0,[],'in'); put('lantern',e+[-7,-2.95,-1.4],0,.9,0,[],'in')
key(1.0,ax(.90),ax(.93)+[4,3,20],66); key(1.1,ax(.93)+[9,9,78],(200,385,20),64,-.05); TB=np.array([176.,407.5,0]); MH=4.35; mods=[3,4,5,6,8,9,10,12,13]
key(1.3,(232,416,54),TB+[0,10,0],60,-.05)
for i,m in enumerate(mods):
    a=.7+m*.92; d=np.array([np.cos(a),0,np.sin(a)]); big=isbig(i); sz=2.8 if big else 2.1; y=TB[1]+m*MH+.05+sz/2; p=TB+d*2.0; p[1]=y; slot(9,i,p,d,sz,big,'tower',None,0,mod=m); q=clear(p,[p+R_@d*(6.0 if not big else 7.0)*z_+[0,h_,0] for z_ in (1,.85,.7) for h_ in (.3,2.2,4) for R_ in [ry(a_) for a_ in (.3,-.3,.6,-.6,.9,-.9,0)]]); key(1,q,p,54,.04)
for m in range(14):
    a=.7+m*.92; d=np.array([np.cos(a),0,np.sin(a)]); e=np.cross([0,1,0],d); y=TB[1]+m*MH; ry0=np.arctan2(d[0],d[2])
    for s in (1,-1):
        o=TB+e*s*3.15; put('blkCube' if (m+s)%3 else 'blkCyl',(o[0],y,o[2]),ry0,.80,(m*3+s+1)%9,[m],'tower')
    put('blkSlab',(TB[0],y+3.28,TB[2]),ry0,(1,1,1.75),(m*2+3)%9,[m],'tower')
top=TB+[0,14*MH,0]; put('blkCube',top+[2.6,0,0],.5,.72,0,[14],'tower') # 最後一塊積木放在空位旁
key(1.2,(214,471,44),TB+[0,58,0],62,.05); key(2.2,(-60,428,300),(60,236,30),62,.10)
# ---- 場景道具
put('mailbox',at_arc(1,.5,-3.6)*[1,0,1]+[0,float(ht(*at_arc(1,.5,-3.6)[[0,2]])),0],1.0,1.2)
for i in range(9): a=pol(rs.uniform(50,90),rs.uniform(312,430)); put('house',a+[0,rs.uniform(18,230),0],rs.rand()*6.28,rs.uniform(1.2,2.2),i%9,[i,1],'fly')
CT=[] # 不停堆高又倒下的塔
for i in range(11): 
    th=[143,150,158,166,172,146,154,162,170,139,176][i]; r=[312,318,322,316,308,250,246,248,252,300,290][i]; CT.append([*pol(th,r),float(ht(*pol(th,r)[[0,2]]))])
put('cart',at_arc(2,.50,-12.5)*[1,0,1]+[0,.75,0],2.2,1.1)
put('toybox',at_arc(3,.52,1.9)*[1,0,1]+[0,float(ht(*at_arc(3,.52,1.9)[[0,2]])),0],np.arctan2(*(-at_arc(3,.5,0))[[0,2]])+.2,1.0)
for i in range(130): # 岸邊散落的珊瑚、海星、小石
    j=rs.randint(4); k=rs.uniform(-.25,1.25); s=rs.choice([-1,1])*rs.uniform(2.6,17); a=at_arc(j,k,s)
    if any(np.hypot(a[0]-q['p'][0],a[2]-q['p'][2])<2.6 for q in slots): continue
    n=['coral','star','pebble','pebble','pebble'][rs.randint(5)]; 
    if n=='coral' and abs(s)<8: n='star'
    put(n,(a[0],float(ht(a[0],a[2]))+.02,a[2]),rs.rand()*6.28,rs.uniform(.5,1.3)*(1.6 if n=='coral' else .6 if n=='pebble' else .8),rs.randint(9))
for i in range(60):
    a=pol(rs.rand()*360,rs.uniform(180,520)); n=['coral','pebble'][rs.randint(2)]
    if float(dpath(np.array([a[0]]),np.array([a[2]]))[0])<34: continue
    put(n,(a[0],float(ht(a[0],a[2]))-.1,a[2]),rs.rand()*6.28,rs.uniform(3,8) if n=='coral' else rs.uniform(4,14),rs.randint(9))
BIG=[('duck',-52,470,46,.6),('drum',24,520,40,.3),('blkCube',-78,430,15,.5),('blkCube',-84,455,11,1.1),('blkArch',-71,500,13,.2),('topspin',100,520,52,0),('ship',128,560,60,2.0),('bear',205,520,62,.4),('blkCyl',180,470,17,.3),('blkSlab',188,430,14,.8),('drum',285,560,46,1.0),('duck',318,640,60,2.4),('star',38,430,34,.4),('blkCube',300,430,12,.7),('house',228,600,16,.4)]
for i,(n,th,r,s,ro) in enumerate(BIG): a=pol(th,r); put(n,(a[0],float(ht(a[0],a[2]))-s*.12,a[2]),ro,s,i%9,[],'big',(ry(ro)@rz(.10*np.sin(i*2.1))@rx(.12*np.cos(i*1.7))))
a0,b0=pol(-16,298),np.array([-60,0,96.]) # 腳印：走向木馬的小腳、離開的大腳
for i in range(110): t=i/110; q=a0+(b0-a0)*t+np.array([1,0,.35])*np.sin(t*7)*7+np.array([.36,0,0])*(1 if i%2 else -1)*.45; y=float(ht(q[0],q[2])); put('foot',(q[0],y+.03,q[2]),np.pi+np.arctan2(a0[0]-b0[0],a0[2]-b0[2])+.0,.62)
for i in range(64): t=i/64; q=b0+[14,0,0]+(pol(-6,302)-b0)*t+np.array([1,0,.3])*np.sin(t*5+1)*6+np.array([.5,0,0])*(1 if i%2 else -1)*.5; put('foot',(q[0],float(ht(q[0],q[2]))+.03,q[2]),np.arctan2(pol(-6,302)[0]-b0[0],pol(-6,302)[2]-b0[2]),1.15)
put('shoes',(b0[0]-60,float(ht(-125,92))+.05,b0[2]-4),.2,1,0)
# ---- 靜態建築
def boxseg(a,b,hw,y0,y1,r=.08): # 平面上的長條
    a=v(a[0],a[2]); b=v(b[0],b[2]); ab=b-a; n=(ab*ab).sum()
    def f(p): q=p[...,[0,2]]; t=np.clip(((q-a)*ab).sum(-1)/n,0,1); d=L(q-a-t[...,None]*ab)-hw+r; h=np.abs(p[...,1]-(y0+y1)/2)-(y1-y0)/2+r; return np.minimum(np.maximum(d,h),0)+np.sqrt(np.maximum(d,0)**2+np.maximum(h,0)**2)-r
    return f
BELT=[]
def sweep(pts,y): # 輸送帶：圓角側框、內凹的橡膠帶、一條條防滑凸紋
    P=np.array(curve([(q[0],h,q[2]) for q,h in zip(pts,y)],6)); d=np.gradient(P,axis=0); d/=L(d)[:,None]; e=np.stack([-d[:,2],0*d[:,0],d[:,0]],1); s_=np.r_[0,np.cumsum(L(np.diff(P,axis=0)))]
    pr=[(-1.0,.66,DEEP),(-1.16,.70,MINT),(-1.22,.80,MINT),(-1.22,1.12,MINT),(-1.17,1.22,MINT),(-1.05,1.25,MINT),(-.96,1.21,MINT),(-.93,1.14,MINT),(-.92,1.10,INK),(-.5,1.13,INK),(0,1.14,INK),(.5,1.13,INK),(.92,1.10,INK),(.93,1.14,MINT),(.96,1.21,MINT),(1.05,1.25,MINT),(1.17,1.22,MINT),(1.22,1.12,MINT),(1.22,.80,MINT),(1.16,.70,MINT),(1.0,.66,DEEP)]
    n=len(P); k=len(pr); V=np.stack([P+e*x+np.array([0,h,0])+np.array([0,1,0])*(.035*(np.sin(s_*5.2)>.2)*(c==INK)+.018*np.sin(s_*.9+j)*(c==MINT))[:,None] for j,(x,h,c) in enumerate(pr)],1); du=np.gradient(V,axis=0); dv=np.gradient(V,axis=1); N=np.cross(du,dv); N/=np.maximum(L(N),1e-9)[...,None]; i=np.arange(n*k).reshape(n,k); a,b,c,g=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(); f=np.concatenate([np.stack([a,b,c],1),np.stack([b,g,c],1)])
    if N[n//2,k//2,1]<0: N=-N
    V=V.reshape(-1,3); N=N.reshape(-1,3); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]])
    if (fn*N[f[:,0]]).sum()<0: f=f[:,::-1]
    C=np.tile(np.stack([hexc(c) for _,_,c in pr]),(n,1)); C=C*(1-.35*(np.repeat(np.sin(s_*5.2)<.2,k)&(np.tile([c==INK for _,_,c in pr],n)))[:,None]); return dict(V=V.astype(F),F=f.astype(np.int32),N=N.astype(F),C=C.astype(F))
def st_belts():
    f=[]; SW=[]; LG=[]; ST=pol(263,345)
    for off,e in ((5.1,3),(-5.1,-3),(11.5,8)):
        pts=[at_arc(3,k,off) for k in np.linspace(-.12,1.02,14)]+[pol(258,280+e),pol(261,298+e*.7),pol(262.5,322)]; pts=np.array(curve(pts,2)); y=np.array([float(ht(q[0],q[2])) for q in pts]); y=y*0+np.median(y[:26]); BELT.append([[round(float(q[0]),2),round(float(h)+1.2,2),round(float(q[2]),2)] for q,h in zip(pts,y)])
        SW.append(sweep(pts,y))
        for i in range(1,len(pts)-1):
            q=pts[i]; d=pts[i+1]-pts[i-1]; d=d/np.linalg.norm(d); LG.append((q+[0,y[i],0],np.arctan2(-d[2],d[0])))
    leg=mesh([(cyl((0,-1.4,z),(0,.74,z),.10,.03),GOLD) for z in (.86,-.86)]+[(cyl((0,-.10,z),(0,.10,z),.2,.04),CORAL) for z in (.86,-.86)]+[(cyl((0,.55,-1.0),(0,.55,1.0),.09,.03),DEEP)]+[(cyl((0,.86,z*1.24),(0,.86,z*1.30),.13,.02),CORAL) for z in (1,-1)],(-.35,-1.5,-1.45),(.35,1.1,1.45),.05,620,.008,5); SW+=[xf(leg,p,ry(r)) for p,r in LG]
    d=-ST/np.linalg.norm(ST); ry0=np.arctan2(d[0],d[2]); R=ry(ry0); g=lambda s: T(s,(ST[0],0,ST[2]),R) # 大灶：巨大的爐口
    f+=[(g(ell((0,22,-8),(30,36,26))),CORAL,3),(g(tor((0,15,15),(0,-.12,1),14.5,3.2)),PALE,1.5),(g(cap((0,50,-10),(3,86,-12),9,7)),CORAL,5),(g(tor((3,86,-12),(0,1,0),8,2.4)),CREAM,1),(g(cap((-20,4,14),(20,4,14),4)),CREAM,3)]+[(g(sph((s*24,30+6*q,10-q*3),2.4)),GOLD,1) for s in (1,-1) for q in range(3)]
    m=mesh(f,(ST[0]-34,-3,min(ST[2]-34,-165)),(-150,98,80),.30,34000,.03,.8,cuts=[(g(ell((0,14,14),(12.5,13,22))),2)]); inn=g(ell((0,14,14),(13.2,13.8,22.6)))(m['V'])<0; m['C'][inn]=hexc('#7a3a2a'); return join([m]+SW)
def st_dock():
    c=pol(9,322); d=pol(9,1); e=pol(99,1); f=[]; a=c-e*9; b=c+e*9
    f+=[(boxseg(a,b,2.6,1.0,1.42,.12),CREAM),(boxseg(a+d*2.2,b+d*2.2,.3,1.42,1.5,.03),GOLD)]
    for i in np.linspace(0,1,6):
        for s in (-1.8,1.8): q=a+(b-a)*i+d*s; f.append((cyl((q[0],-2,q[2]),(q[0],1.1,q[2]),.26,.05),WOOD))
    for i in (0.12,.88): q=a+(b-a)*i-d*1.4; f+=[(cyl((q[0],1.3,q[2]),(q[0],4.3,q[2]),.13,.03),DEEP)]
    f+=[(boxseg(a+(b-a)*.06-d*1.4,a+(b-a)*.94-d*1.4,1.7,4.25,4.5,.1),CORAL),(boxseg(a+(b-a)*.3-d*1.2,a+(b-a)*.6-d*1.2,.42,1.85,1.98,.05),WOOD),(boxseg(a+(b-a)*.3-d*1.62,a+(b-a)*.6-d*1.62,.07,2.1,2.75,.05),WOOD)]
    for i in (.34,.56): q=a+(b-a)*i-d*1.2; f.append((boxseg(q-d*.3,q+d*.3,.08,1.4,1.9,.04),DEEP))
    for s in (3.9,5.3): f.append((boxseg(c+d*s-e*95,c+d*s+e*150,.12,.10,.32,.04),INK)) # 淺水下的鐵軌
    for i in np.arange(-94,150,1.5): q=c+e*i+d*4.6; f.append((boxseg(q-d*1.25,q+d*1.25,.24,-.05,.13,.05),WOOD))
    return mesh(f,(-60,-2.2,270),(210,4.8,352),.13,26000,.02,2)
def beam(c,h,col,b=.03): # 倒角長方體：六個面加十二條斜邊，法線正確
    c=np.array(c,float); h=np.array(h,float); V=[];N=[];Fc=[]
    def quad(q,n):
        i=len(V); V.extend(q); N.extend([n]*4); a=np.cross(q[1]-q[0],q[2]-q[0]); Fc.extend([[i,i+1,i+2],[i,i+2,i+3]] if a@n>0 else [[i,i+2,i+1],[i,i+3,i+2]])
    E3=np.eye(3)
    for a in range(3):
        u,w=(a+1)%3,(a+2)%3
        for s in (1,-1): quad([c+E3[a]*s*h[a]+E3[u]*p*(h[u]-b)+E3[w]*q*(h[w]-b) for p,q in ((1,1),(1,-1),(-1,-1),(-1,1))],E3[a]*s)
        for s in (1,-1):
            for t in (1,-1): n=(E3[u]*s+E3[w]*t)/2**.5; quad([c+E3[a]*l*(h[a]-b)+E3[u]*s*(h[u]-b*(1-k))+E3[w]*t*(h[w]-b*k) for l,k in ((1,0),(1,1),(-1,1),(-1,0))],n)
    n=len(V); return dict(V=np.array(V,F),F=np.array(Fc,np.int32),N=np.array(N,F),C=np.tile(hexc(col),(n,1)).astype(F))
def st_inner(): # 腹腔裡的軌道平台、步道與走廊
    f=[(box((0,184.95,-38.6),(66,.55,9.6),.2),CREAM),(box((0,185.55,-30.6),(66,.12,1.9),.08),WOOD),(box((0,184.4,-29.2),(66,.5,.3),.15),GOLD)]
    for x in np.arange(-60,61,15): f+=[(path(curve([(x,184.4,-31),(x,180,-34),(x,172,-42),(x,164,-51)],4),np.linspace(.9,1.5,13)),CORAL,.4),(cyl((x,185.5,-29.2),(x,187,-29.2),.09,.03),GOLD)]
    f.append((cap((-64,187,-29.2),(64,187,-29.2),.09),GOLD)); f.append((cap((-64,186.3,-29.2),(64,186.3,-29.2),.05),GOLD))
    f+=[(box((29,204.42,0),(84,.42,11),.2),CREAM),(box((29,204.0,0),(84,.4,.7),.15),CORAL),(box((29,204.0,8),(84,.4,.6),.15),CORAL),(box((29,204.0,-8),(84,.4,.6),.15),CORAL)]
    for x in np.arange(-48,96,16): 
        for z in (-8,8): f+=[(path(curve([(x,204,z),(x+1,190,z*1.1),(x-1,172,z*1.0),(x,138,z*1.2)],4),np.linspace(1.0,1.7,13)),'#b87a5a',.4)]+[(cap((x,194,z*1.08),(x+q*6,203.6,z),.5),'#b87a5a',.3) for q in (1,-1)]
    rail=[beam((x,185.72,z),(2.95,.13,.07),INK) for z in (-43.75,-40.25) for x in np.arange(-63,66,6)]+[beam((x,185.54,-42+rs.uniform(-.06,.06)),(.26+rs.uniform(-.02,.03),.08,2.6),WOOD) for x in np.arange(-64,65,1.8)]
    return join([mesh(f,(-68,136,-54),(116,205.6,16),.30,60000,.05,1.2)]+rail)
def st_corr():
    f=[(box((-22.6,CY+2.9,0),(28.2,2.9,7.6),.12),'#dcbfa6'),(box((-22.6,CY+5.85,0),(28.5,.22,7.9),.12),CORAL)]; cuts=[(box((-22.6,CY+2.65,0),(29.5,2.55,1.95),.08),.02)]
    for x,y,sd,real in doors:
        cuts.append((box((x,y+2.25,sd*2.4),(1.02,2.12,1.2),.04),.02)); f.append((S(box((x,y+2.3,sd*1.95),(1.26,2.36,.10),.05),box((x,y+2.2,sd*2),(1.02,2.14,1),.03)),CREAM)); cuts.append((box((x,y+2.55,sd*4.9 if real else sd*3.6),(2.25,2.45,2.35 if real else 1.0),.1),.02))
    for sd in (1,-1): f+=[(box((-22.6,CY+.18,sd*1.9),(28.1,.16,.07),.03),CREAM),(box((-22.6,CY+1.25,sd*1.93),(28.1,.05,.06),.03),GOLD),(box((-22.6,CY+5.0,sd*1.85),(28.1,.12,.12),.06),CREAM)]
    f.append((box((-22.6,CY+.03,0),(28.1,.05,1.0),.03),RED))
    # 踢腳、護牆板不可以擋住門洞：最後再挖一次
    for i in range(6): f+=[(cap((-46+i*9.6,CY+5.2,0),(-46+i*9.6,CY+4.5,0),.03),GOLD),(cyl((-46+i*9.6,CY+4.2,0),(-46+i*9.6,CY+4.5,0),.34,.03,.12),GOLD),(sph((-46+i*9.6,CY+4.18,0),.15),'#ffe2a6')]
    m0=[(box((x,CY+2.25,sd*2.0),(1.02,2.12,.5),.04),.01) for x,y,sd,r in doors]; pre=[(box((-22.6,CY+2.65,0),(29.5,2.55,1.72),.06),.0)]
    main=[f[0],f[1]]; a=mesh(main,(-51.6,CY-.1,-8),(6.4,CY+6.3,8),.13,30000,.01,3,cuts=cuts); b=mesh(f[2:],(-51.6,CY-.1,-2.4),(6.4,CY+6,2.4),.09,26000,.005,4,cuts=m0); return join([a,b])
def st_flap(): # 從腹部掉下來的那片門，半埋在沙灘上
    c=pol(24,196); f=[(I(S(cyl((-60,0,0),(60,0,0),70,2),cyl((-90,0,0),(90,0,0),62)),box((0,68,0),(62,34,34),14)),CORAL)]; R=ry(.5)@rx(1.25); g=T(f[0][0],(c[0],-46,c[2]),R); return mesh([(g,CORAL)],(c[0]-90,-6,c[2]-90),(c[0]+90,60,c[2]+90),1.0,7000,.4,.14)
def cached(n,f):
    fn=f'/tmp/w1/{n}.pkl'
    if os.path.exists(fn) and n not in sys.argv: return pickle.load(open(fn,'rb'))
    print(n); m=f(); pickle.dump(m,open(fn,'wb')); return m
if __name__=='__main__':
    PR=pickle.load(open('/tmp/w1/props.pkl','rb')); H=cached('horse',horse.build); st_b=cached('belts',lambda:(st_belts(),BELT)); BELT=st_b[1]
    xs=np.sign(np.linspace(-1,1,341)); q=np.linspace(-1,1,341); xs=q*400*(.55+.45*np.abs(q)**3)*2.3/1.0; col=lambda X,Y,Z: (lambda t: hexc('#eda08e')*(1-t[...,None])+hexc('#fbd8c4')*t[...,None])(sm(-1,16,Y+2*np.sin(X*.03)*np.cos(Z*.027)))
    # 路線附近加密
    def warp(a): 
        g=np.linspace(-920,920,4001); w=1/(1+0*g)*(1+1.6*np.exp(-(np.abs(g)/330)**6)); c=np.cumsum(w); c=(c-c[0])/(c[-1]-c[0]); return np.interp(np.linspace(0,1,a),c,g)
    G=cached('ground',lambda: grid(ht,warp(232),warp(232),col)); ST=dict(horse=H,ground=G,belts=st_b[0],dock=cached('dock',st_dock),inner=cached('inner',st_inner),corr=cached('corr',st_corr),flap=cached('flap',st_flap))
    # 天光：頭頂是透下來的海光，側面是晨霧
    def sky(d): y=d[:,1:2]; k=sm(-.05,.75,y); a=np.array([.98,.62,.52]); b=np.array([.42,.82,.70]); s=np.maximum(d@SUN,0)[:,None]; return (a*(1-k)*.62+b*k*.92+np.array([1,.52,.36])*s**4*.5).astype(F)
    lamps=[((x['p'][0],RY+5.3,-41.6),(20,15,9),.5,26) for x in INST['carriage'] if 0]
    lamps+= [((x['p'][0]+.0,RY+4.2,-37.6),(14,10.4,6.6),.6,30) for x in INST['carriage'][::2]]; lamps+=[((-46+i*9.6,CY+4.0,0),(5,3.7,2.4),.2,14) for i in range(6)]
    lamps+=[((x+2.5*s,CY+3.0*s,2.9*s),tuple(np.array([8,6.2,4.2])*s*s),.3*s,14*s) for x,s in rooms]; dc=[(1,.45,.30),(.35,.85,.65),(1,.75,.30),(.95,.6,.55),(.35,.6,1)]
    lamps+=[((x,y+4.2,sd*(5.0 if r else 3.6)),tuple(np.array(dc[i%5])*(6 if r else 3)),.3,7) for i,(x,y,sd,r) in enumerate(doors)]
    lamps+=[(tuple(ax(t)+X_*(17.5*np.cos(a))+np.array([0,0,17.5*np.sin(a)])),(62,30,18),1.2,40) for t,a in zip(np.arange(.05,1,.10),np.arange(10)*2.4)]+[(tuple(ax(t)),(24,17,12),1.,34) for t in (.12,.35,.58,.8)]
    lamps+=[(tuple(FOOT+(HIP-FOOT)*t+[0,0,0]),(34,19,10),1.,40) for t in (.2,.5,.8)]+[((x,176,z),(60,44,24),1.5,60) for x,z in ((-70,10),(-20,-6),(30,24),(74,4))]
    S3=pol(263,345); fd=-S3/np.linalg.norm(S3); lamps+=[(tuple(S3+fd*12+[0,12,0]),(2600,900,220),5,150)]
    m=join(list(ST.values())); occ=[]
    for n,s in (('carriage',INST['carriage']),('room',INST['room'])):
        for q in s: occ.append(xf(PR[n],q['p'],None,q['s']))
    for q in INST['treeA']+INST['treeB']: occ.append(xf(PR['treeA'],q['p'],ry(q['r']),q['s']))
    for n in ('cubeA','cubeB'): occ+=[xf(PR[n],q['p'],ry(q['r']),q['s']) for q in INST[n]]
    for q in slots:
        if q['mv']=='house': occ.append(xf(PR['house'],q['hp'],ry(q['hr']),q['hs']))
    for n,L_ in INST.items(): occ+=[xf(PR[n],q['p'],np.array(q['R']).reshape(3,3),q['s']) for q in L_ if q['g'] in ('big','tower') and not hasattr(q['s'],'__len__') and q['R']]
    # 光探針：每個實例取六個方向的平均
    pr=[q for L_ in INST.values() for q in L_]; PT=[] # 探針放在外側，朝外量，才不會被物件自己擋黑
    for n,L_ in INST.items():
        V_=PR[n]['V'] if n in PR else np.array([[-1,0,-1],[1,2,1]]); c_=(V_.max(0)+V_.min(0))/2; h_=np.abs(V_-c_).max(0).max()
        for q in L_: s_=float(np.mean(q['s'])); R_=np.eye(3) if q['R'] is None else np.array(q['R']).reshape(3,3); PT.append((np.array(q['p'])+R_@(c_*s_),h_*s_*1.12))
    PT+=[(np.array(q['p']),q['sz']*.75) for q in slots]; ax6=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],F)
    PV=np.array([[c+h*a if a[1]>-.5 else c+h*np.array([.75,-.2,.75]) for a in ax6] for c,h in PT]).reshape(-1,3); PV[:,1]=np.where(PV[:,1]<100,np.maximum(PV[:,1],ht(PV[:,0],PV[:,2])+.25),PV[:,1]); probe=dict(V=PV.astype(F),N=np.tile(ax6,(len(PT),1)),C=np.zeros((len(PT)*6,3),F),F=np.zeros((0,3),np.int32)); A=join([m]+occ+[probe]); print(len(A['V']),len(A['F']))
    if 'cams' in sys.argv: # 檢查每件作品的鏡頭視線
        from embreex import rtcore_scene as rsc; from embreex.mesh_construction import TriangleMesh; sc=rsc.EmbreeScene(); TriangleMesh(sc,A['V'][A['F']].astype(F)); K_=np.array([k[1:7] for k in keys])
        for i,q in enumerate(slots):
            p=np.array(q['p']); k=np.linalg.norm(K_[:,3:]-p,axis=1).argmin(); c=K_[k,:3]; d=p-c; l=np.linalg.norm(d); off=[[0,0,0],[0,.3,0],[0,-.3,0]]; O=np.array([c]*3,F); D=np.array([d+np.array(o)*q['sz'] for o in off]); D=(D/np.linalg.norm(D,axis=1)[:,None]).astype(F); t=sc.run(O,D,query='DISTANCE'); near=sc.run(np.repeat(c[None],6,0).astype(F),np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],F),query='DISTANCE').min()
            if (t<l-q['sz']*.45).sum()>0 or near<.35: print(q['s']+1,q['id'],'視距',round(float(l),1),'擋在',t.round(1),'最近',round(float(near),2))
        sys.exit()
    if 'reuse' in sys.argv: E,Sv=pickle.load(open('/tmp/w1/bake.pkl','rb'))
    else: E,Sv=bake(A,sky,SUN,np.array([1.0,.70,.54])*1.7,lamps,rays=24 if FAST else 112,bounces=1 if FAST else 3,sj=.045,ks=6 if FAST else 20)
    pickle.dump((E,Sv),open('/tmp/w1/bake.pkl','wb')); np0=len(PT)*6; pe=E[-np0:].reshape(-1,6,3).mean(1); ps=Sv[-np0:].reshape(-1,6)[:,[1,2,4]].mean(1); lum=pe.mean(1,keepdims=True); pe=(pe*.6+lum*np.array([1.02,1.02,.92])*.4)*np.maximum(.34/np.maximum(lum,1e-3),1)**.8
    n0=len(m['V']); mm={k:x[:n0] if k!='F' else m['F'] for k,x in A.items()}; E=smooth(m,E[:n0],2); Sv=smooth(m,Sv[:n0],1); D_={}; o=0
    for k,g in ST.items(): n=len(g['V']); D_[k]=pack(g,E[o:o+n],Sv[o:o+n]); o+=n
    ref=.62
    for q,e,s in zip(pr+slots,pe,ps): q['l']=[round(float(x/ref),3) for x in e]; q['v']=round(float(s),2)
    used=set(INST)|{'shell','hand','brick','house','balloons','cubeA','cubeB','duck','drum','ship','bear','topspin','boat','leaf','bubble','fish','lantern','pebble','treeA'}
    gp=dict(V=np.array([[-80,0,-80],[-80,0,80],[80,0,-80],[80,0,80]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.45,F),M=np.zeros(4,F))
    white=lambda d: np.repeat(.55+.45*d[:,1:2],3,1).astype(F)*1.0; dim=lambda d: np.repeat(np.maximum(d[:,2:3],0)*.5+.05,3,1).astype(F)*np.array([1,.86,.78],F)
    for k in sorted(used):
        g=PR[k]; g.setdefault('M',np.zeros(len(g['V']),F)); g2=dict(g); g2['C']=np.where(g['M'][:,None]>.5,.6,g['C']).astype(F)
        if k in ('carriage','room'):
            L_=[((0,5.0,-.2),(9,7,4.8),.25,14),((-3.9,5.2,.6),(3.6,2.8,1.9),.3,9),((3.7,5.2,.6),(3.6,2.8,1.9),.3,9)] if k=='carriage' else [((2.5,3.05,0),(5.6,4.4,3.1),.15,9),((3.35,2.2,-1.9),(1.6,2.2,2.0),.3,5)]; e,_=bake(join([g2]),dim,SUN,(0,0,0),L_,rays=32 if FAST else 128,bounces=2,ks=1)
        else: a=join([g2,gp]) if k not in ('house','balloons','fish','bubble','panel','step','leaf','blkCube','blkArch','blkCyl','blkSlab','topspin') else join([g2]); e,_=bake(a,white,SUN,(0,0,0),(),rays=24 if FAST else 96,bounces=1,ks=1); e=e[:len(g['V'])]
        e=smooth(g,e,1); D_[k]=pack(g,e)
        if len(g['F'])>700: # 遠處用的低面數版本，光照從原模型取
            f2,v2,j=_simp(g['F'],g['V'],np.arange(len(g['V'])),max(int(len(g['F'])*(.10 if len(g['F'])>6000 else .22)),160),.4)
            D_[k+'_lo']=pack(dict(V=v2,F=f2,N=g['N'][j],C=g['C'][j],M=g['M'][j]),e[j])
    A_={k:D_[k] for k in ('horse','belts','dock','inner','corr','flap')}; save(OUT+'/geo-a.json',A_); save(OUT+'/geo-b.json',{k:D_[k] for k in D_ if k not in A_})
    kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; 
    json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],belts=BELT,doors=doors,rooms=rooms,towers=CT,tb=TB.tolist(),mh=MH,sun=SUN.tolist(),tints=TINTS,ref=ref),open(OUT+'/layout.json','w'),separators=(',',':'),default=lambda x: x.item() if hasattr(x,'item') else x); print(os.path.getsize(OUT+'/layout.json')//1000,'KB', len(slots),'件')
