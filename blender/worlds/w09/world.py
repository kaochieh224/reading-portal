"""第 9 世界：七圈同心街道、圓坑、布景背後的配置、鏡頭路線、道具烘焙與打包。輸出 site/worlds/w09/geo.json、layout.json
每個場景的座標：x 往外圈、y 往上、z 往後（沿 -z 走是沿著街道前進），M() 把它彎成圓弧；inst 的第六欄是場景編號"""
import pickle,sys,os; from lib import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w09'; os.makedirs(OUT,exist_ok=True)
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==9]; rs=np.random.RandomState(9); PI=np.pi
INST={}; slots=[]; keys=[]; W=[0.]
RR=[128.,110.,92.,74.,56.,38.]; LEN=[52,52,52,52,62,56]; A0=[]; a=0.
for R,l in zip(RR,LEN): A0.append(a); a+=l/R+9/R
FL=-52.; R7=11.4; A0.append(a+.12) # 布景背後的地板高度、繞著瞭望塔走的半徑
def ang(r,z): return A0[r]+(-z)/(RR[r] if r<6 else R7)
def M(r):
    def f(p): t=ang(r,p[2]); R=(RR[r] if r<6 else R7)+p[0]; return np.array([R*np.sin(t),p[1]+(0 if r<6 else FL),R*np.cos(t)])
    return f
yaw=lambda r,z: ang(r,z)-PI/2
def D(r,z): t=yaw(r,z); c,s=np.cos(t),np.sin(t); return lambda p: np.array([c*p[0]+s*p[2],p[1],-s*p[0]+c*p[2]])
def raw(k,p,r=0,s=1,room=-1,x=(),e=None): q=[*[round(float(a),3) for a in p],round(float(r),4),([round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4)),room,[round(float(a),3) for a in x]]; q+=[[round(float(a),4) for a in e]] if e else []; INST.setdefault(k,[]).append(q)
def put(r,k,p,ry=0,s=1,x=(),e=None): t=yaw(r,p[2]); raw(k,M(r)(p),ry+t,s,r,x,[e[0],e[1]+t,e[2]] if e else None)
def wkey(w,p,q,fov=54,roll=0): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll])
def key(r,w,p,q,fov=54,roll=0): wkey(w,M(r)(p),M(r)(q),fov,roll)
isbig=lambda i: i%4==1
def work(r,i,x,z,h=0.,cam=None,dist=5.0,eye=1.75,ny=None,ds=.62): # 作品：家具頂上一個會轉的小展示台，物件浮在上面
    big=isbig(i); sz=2.2 if big else 1.65; sd=np.sign(x) or 1; k=ds*(1.3 if big else 1); ny=np.array([-sd*.42,0,.91]) if ny is None else np.array(ny,float); ny/=np.linalg.norm(ny); f=np.arctan2(ny[0],ny[2]); top=h+.80*k
    put(r,'disp',(x,h,z),f,k,[len(slots)]); c=np.array([x,top+.14+sz*.58,z]); slots.append(dict(id=SC[r]['works'][i],p=[round(float(q),3) for q in M(r)(c)],n=[round(float(q),4) for q in D(r,z)(ny)],sz=sz,big=int(big),s=r,y=round(float(M(r)((0,top,0))[1]),3)))
    if cam is None: cam=(-sd*1.0,eye,z+(dist+(1.5 if big else 0))*.9)
    key(r,1,cam,(c[0]*.80,c[1]-.18,z),54+(3 if big else 0),-.015*sd)
def row(n,x=(3.0,3.4),z0=-5.0,z1=-47.): return [((1 if i%2 else -1)*(x[1] if i%4==1 else x[0]),z0+(z1-z0)*i/(n-1)) for i in range(n)]
# ---- 全景：從空中看七圈街道、圓坑、太陽與天空的裂縫
wkey(0,(-150,92,196),(6,-6,-10),56); wkey(2.0,(-92,40,170),(0,2,20),56,.03); wkey(1.2,M(0)((9,7,26)),M(0)((0,1.5,-6)),58); wkey(.8,M(0)((0,2.0,9)),M(0)((0,1.7,-10)),58)
def nxt(r): # 跨到裡面一圈：兩塊固定的踏板
    l=LEN[r]; p=M(r)((-7.5,2.1,-l-1)); q=M(r+1)((0,1.4,-7)) if r<5 else M(5)((-14,1.4,-l-6)); wkey(1.3,p,q,58)
# 1 重播的街道
for i,(x,z) in enumerate(row(9,(3.7,4.0))): work(0,i,x,z,0,ds=.95)
for k in range(6): put(0,'mbox',((-1)**k*4.6,0,-7.6-k*8),PI/2*(-1)**k*-1,1.1); put(0,'hydr',((-1)**(k+1)*4.7,0,-9-k*8.2),k,1)
put(0,'busst',(5.6,0,-20),-PI/2,1); put(0,'starl',(-1.6,0,-33.5),.6,1.5); nxt(0)
# 2 越縮越小的房間：長桌兩排，十二把椅子
for s in (-1,1):
    for k in range(12): put(1,'tableL',(s*3.1,0,-3-k*4),0,(1,1,1.0))
    for k in range(6): put(1,'chairW',(s*4.75,0,-6-k*8),s*-PI/2,1.12,[k+(6 if s>0 else 0)])
    for k in range(13): put(1,'wallR',(s*7.0,0,-1-k*4),-s*PI/2,1,[s])
    for k in range(3): put(1,'fanS',(s*5.6,0,-11-k*15),-s*PI/2+.3,1.25,[k])
for k in range(12): put(1,'noteO' if k==7 else 'noteF',((-1)**k*2.35,1.06,-5-k*3.9),rs.uniform(-.5,.5),1.5)
for i,(x,z) in enumerate(row(9,(3.1,3.2))): work(1,i,x,z,1.06,eye=2.0)
nxt(1)
# 3 監聽閣樓
for k in range(12): put(2,'truss',(0,2.4,-1-k*4.6),0,(1.12,1,1))
for s in (-1,1):
    for k in range(12): put(2,'tileP',(s*4.75,5.95,-3.2-k*4.6),0,(2.2,2.0,1),[k],(0,s*PI/2,0) if 0 else (-.73,-s*PI/2,0))
    for k in range(5): put(2,'desk',(s*4.9,0,-9.5-k*9),-s*PI/2,1); put(2,'recd',(s*4.9,1.02,-9.5-k*9),-s*PI/2,1.1,[k+(5 if s>0 else 0)])
    for k in range(6): put(2,'cabF',(s*5.3,0,-5.6-k*8.4),-s*PI/2,1.05)
put(2,'typew',(-4.55,1.02,-28.6),PI/2+.3,1.1); put(2,'phones',(4.5,1.02,-19.5),.4,1.2); put(2,'phones',(-4.5,1.02,-37.5),1.4,1.2)
for i,(x,z) in enumerate(row(9,(2.9,3.1))): [put(2,'cabF',(x+q*.44,0,z),-.42*np.sign(x),1.0) for q in (-1,1)]; work(2,i,x,z,1.32,eye=2.15)
nxt(2)
# 4 下沉的客廳
for s in (-1,1):
    for k in range(17): put(3,'railS',(s*1.9,0,-1.5-k*3),0,1)
    for k in range(4): put(3,'sofaP' if (k+(s>0))%2 else 'armch',(s*5.4,0,-10-k*12),-s*PI/2+.3,1.25,[k]); put(3,'lampT',(s*6.0,.68*1.2,-13.2-k*12),0,1.2,[k]); put(3,'teat',(s*6.0,0,-13.2-k*12),0,1.2,[k])
for k in range(3): put(3,'tv',((-1)**k*7.2,0,-16-k*13),-(-1)**k*PI/2,1.5,[k])
for i,(x,z) in enumerate(row(9,(3.5,3.7))): put(3,'teat',(x,0,z),i,1.5,[-1]); work(3,i,x,z,1.02)
for k,(x,z) in enumerate(((-3.0,-7.4),(3.1,-24.5),(-3.1,-38.5))): put(3,'cup',(x*1.3,.02,z),k,1.3,[k]); put(3,'spoon',(x*1.3,.12,z),k,1.3,[k])
nxt(3)
# 5 後院油井
put(4,'derrick',(10.2,0,-30),0,1); put(4,'lane',(-6.6,0,-24),0,1); [put(4,'pinB',(-6.6+(i-j/2)*.3,.17,-29.9-j*.26),0,.62) for j in range(4) for i in range(j+1)]; [put(4,'ballB',(-6.6+.1*i,.39,-17.6-i*.6),i,1,[i]) for i in range(2)]
for k,(x,z,r) in enumerate(((10,-8,-1),(10,-51,-1),(-9.4,-8,1),(-9.4,-46,1))): put(4,'houseB' if k%2 else 'houseA',(x,0,z),r*PI/2,.82,[k])
for k in range(5): put(4,'sprink',((-1)**k*4.7,0,-10-k*10),0,1.4,[k])
for k in range(8): put(4,'fence',(5.6,0,-3-k*3.05) if k<5 else (5.6,0,-44-(k-5)*3.05),PI/2,1)
for i,(x,z) in enumerate(row(11,(3.2,3.4),-5,-57)): put(4,'picnic',(x*1.05,0,z),PI/2,(.8,.95,.85)); work(4,i,x,z,1.0)
nxt(4)
# 6 重搭的家
for s in (-1,1):
    for k in range(13): put(5,'wallR',(s*5.9,0,-1-k*4),-s*PI/2,1,[s,k])
    for k in range(3): put(5,'bedS' if (k+(s>0))%2 else 'jars',(s*(4.4 if (k+(s>0))%2 else 5.3),0,-12.4-k*15),-s*PI/2 if not (k+(s>0))%2 else -s*PI/2,1.1 if (k+(s>0))%2 else 1.25)
put(5,'crane',(13.5,0,-30),PI*.9,1.25); put(5,'statue',(-8.5,14,-36),PI*.5,1.0)
for i,(x,z) in enumerate(row(10,(3.0,3.2),-5,-51)): put(5,'tvcab',(x,0,z),-.42*np.sign(x),1.0); work(5,i,x,z,.90)
# 從圓坑邊的小門下去
R=23.6; t=A0[5]+(LEN[5]+7)/RR[5]; q=lambda R,t,y: np.array([R*np.sin(t),y,R*np.cos(t)]); wkey(1.2,q(31,t-.12,2.0),q(20,t+.02,-2),58)
raw('hatch',q(26.2,t,0),t,1.15,6); raw('hoist',q(24.6,t,0),t,1.0,6); raw('chairB',q(0,0,-21.9),t+.0,1.25,-1)
wkey(1.0,q(25.6,t,1.9),q(8,t,-14),64); wkey(1.4,q(24.2,t,-14),q(0,t,-34),66); wkey(1.8,q(23.4,t,FL+9),q(0,t,FL+8),64)
A0[6]=t+.05
# 7 布景背後的瞭望塔
raw('tower',(0,FL,0),0,1,6); raw('mirrC',(0,FL+17.0,0),t,1.0,6)
n=14
for i in range(n):
    z=-3.5-i*(2*PI*.90*R7)/n; put(6,'cell',(6.0,0,z),-PI/2,1.12,[i]); work(6,i,4.75,z,.12,cam=(-1.9,1.9,z+2.6),ny=(-1,0,.12),ds=.7)
for l in range(1,4):
    m=16+l*3; [raw('cell',((19+l*2.4)*np.sin(t2),FL+l*4.6,(19+l*2.4)*np.cos(t2)),t2+PI,1.12,-3-l,[l,t2]) for t2 in np.arange(m)*2*PI/m]
for k in range(9): t2=t+.4+k*.68; R=27+rs.uniform(-1,5); raw('flatB',(R*np.sin(t2),FL,R*np.cos(t2)),t2,1.15,6); raw('stand',(9.0*np.sin(t2+.3),FL,9.0*np.cos(t2+.3)),t2+.3+(0 if k%2 else PI),.9,6,[k])
for k in range(26): t2=rs.uniform(0,2*PI); R=rs.uniform(22,31); raw('sandb',(R*np.sin(t2),FL,R*np.cos(t2)),rs.uniform(0,6),1.2,6)
wkey(1.6,q(9.5,t-.65,FL+9),q(0,0,FL+19),64); wkey(1.3,q(13,t-.1,FL+20),q(0,0,FL+18.6),58)
print({k:len(q) for k,q in INST.items()},len(slots)); assert len(slots)==71 and len({q['id'] for q in slots})==71
L_=sum(np.linalg.norm(np.array(keys[i+1][1:4])-np.array(keys[i][1:4])) for i in range(len(keys)-1)); print('路長',round(L_))
kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; import props
json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],rr=RR,len=LEN,a0=[round(float(x),5) for x in A0],fl=FL,r7=R7,td=round(float(t),5)),open(OUT+'/layout.json','w'),separators=(',',':')); print('配置',os.path.getsize(OUT+'/layout.json')//1000,'KB')
if 'cam' in sys.argv: sys.exit()
PR=pickle.load(open('/tmp/w9/props.pkl','rb')); fn='/tmp/w9/bake.pkl'; E_=pickle.load(open(fn,'rb')) if os.path.exists(fn) and 'all' not in sys.argv else {}
sky=lambda d: np.repeat(.72+.28*d[:,1:2],3,1).astype(F); FREE='chairB lampH suns tileP bldA bldB reel fanB spoon hatch hoist tileB derrick crane railS'.split(); D_={}
for k,g in PR.items():
    b=k.replace('_lo',''); sig=(len(g['F']),round(float(np.abs(g['V']).sum()),2),round(float(g['C'].sum()),2))
    if k not in E_ or E_[k][0]!=sig:
        r=(g['V'].max(0)-g['V'].min(0)).max()*3; y0=g['V'][:,1].min()-.002; gp=dict(V=np.array([[-r,y0,-r],[-r,y0,r],[r,y0,-r],[r,y0,r]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.55,F))
        m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=np.maximum(g['C'],.03))]+([] if b in FREE else [gp])); em=np.zeros((len(m['V']),3),F); em[:len(g['V'])]=g['G'][:,None]*g['C']*1.6; e,_=bake(m,sky,(0,1,0),(0,0,0),(),rays=96,bounces=2,emi=em,ks=1); E_[k]=(sig,smooth(g,e[:len(g['V'])],1))
    D_[k]=pack(g,E_[k][1],g['S']/127.)
pickle.dump(E_,open(fn,'wb')); save(OUT+'/geo.json',D_)
