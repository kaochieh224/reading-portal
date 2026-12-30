"""第 7 世界：長桌、兩把椅子、十個懸空房間的配置、鏡頭路線、道具烘焙與打包。輸出 site/worlds/w07/geo.json、layout.json
每個房間有自己的座標（沿 -z 走，長 46），再放到長桌四周；inst 的最後一欄是房間編號（-1 是長桌，-2 是巨大的椅子）"""
import pickle,sys,os; from lib import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w07'; os.makedirs(OUT,exist_ok=True)
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==7]; rs=np.random.RandomState(7); PI=np.pi; RL=46.
INST={}; slots=[]; keys=[]; W=[0.]
# 房間的位置：x、y、z、朝向（路往哪裡走）。右邊五個往 -z，左邊五個往 +z，最後回到長桌的斷口
RM_=[(46,-3,104,0.),(52,3,44,.05),(47,-2,-16,-.04),(54,5,-76,.05),(46,0,-136,.25),(-34,-6,-178,PI*.88),(-52,2,-124,PI+.05),(-46,-4,-64,PI-.05),(-53,4,-4,PI+.05),(-46,-2,56,PI-.02)]
def M(r): x,y,z,a=RM_[r]; c,s=np.cos(a),np.sin(a); return lambda p: np.array([x+c*p[0]+s*p[2],y+p[1],z-s*p[0]+c*p[2]])
def D(r): a=RM_[r][3]; c,s=np.cos(a),np.sin(a); return lambda p: np.array([c*p[0]+s*p[2],p[1],-s*p[0]+c*p[2]])
def raw(k,p,r=0,s=1,room=-1,x=(),e=None): q=[*[round(float(a),3) for a in p],round(float(r),4),([round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4)),room,[round(float(a),3) for a in x]]; q+=[[round(float(a),4) for a in e]] if e else []; INST.setdefault(k,[]).append(q)
def put(r,k,p,ry=0,s=1,x=(),e=None): raw(k,M(r)(p),ry+RM_[r][3],s,r,x,[e[0],e[1]+RM_[r][3],e[2]] if e else None)
def wkey(w,p,q,fov=54,roll=0): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll])
def key(r,w,p,q,fov=54,roll=0): wkey(w,M(r)(p),M(r)(q),fov,roll)
isbig=lambda i: i%4==1
def work(r,i,n,x,z,h=0,kind='nest',cam=None,dist=5.2,eye=1.75,side=0):
    sz=2.3 if isbig(i) else 1.7; sd=np.sign(x) or 1; sc=1.35 if isbig(i) else 1.0; ny=np.array([-sd*.42,0,.91]) if not side else np.array([-sd*1.,0,.02]); ny/=np.linalg.norm(ny); f=np.arctan2(ny[0],ny[2]); top=h+(.60*sc if kind=='nest' else 0)
    if kind=='nest': put(r,'nest',(x,h,z),f,sc,[len(slots)])
    c=np.array([x,top+.16+sz*.60,z]); slots.append(dict(id=SC[r]['works'][i],p=[round(float(a),3) for a in M(r)(c)],n=[round(float(a),4) for a in D(r)(ny)],sz=sz,big=int(isbig(i)),s=r,y=round(float(M(r)((0,top,0))[1]),3),h=int(kind!='nest')))
    if cam is None: cam=(-sd*1.1,eye,z+(dist+(1.6 if isbig(i) else 0))*.9)
    key(r,1,cam,(c[0]*.84,c[1]-.12,z),54+(3 if isbig(i) else 0),-.02*sd)
def row(n,x=(3.0,3.6),z0=-5.5,z1=-42.5): return [((1 if i%2 else -1)*(x[1] if i%3==1 else x[0]),z0+(z1-z0)*i/(n-1)) for i in range(n)]
# ---- 長桌、桌腳、椅子
for s in (-1,1):
    for k in range(6): raw('tab'+'AB'[k%2],(0,0,s*(22+k*20)),0 if k%2 else PI,1,-1)
    raw('tabX',(0,0,s*12),0 if s<0 else PI,1,-1); raw('stitchB',(-3.2,.1,s*8.8),0 if s>0 else PI,1,-1)
    for z in (30,118):
        for x in (-5.4,5.4): raw('leg',(x,-2,s*z),0,1,-2)
    raw('chair',(0,-30,s*150),0 if s<0 else PI,1.02,-2)
raw('sweater',(0,-1.6,-149),0,1.02,-2)
for k in range(9): raw('teacup',((-1)**k*rs.uniform(2.2,3.6),.14,[-24,30,52,-58,74,-84,96,-108,118][k]),rs.uniform(0,6),[.30,.24,.34,.26,.36,.30,.25,.33,.62][k],-1)
raw('study',(3.0 if False else M(0)((0,0,0))[0]*0+2.9,3.05,118),2.6,.94,-1); INST['teacup'][8][0:3]=[2.9,.14,118]; INST['teacup'][8][4]=.86
# ---- 每個房間的地塊、吊橋
for r in range(10):
    put(r,'island',(0,-.25,-23),0,(1,1,1.02))
def link(a,b): # 房間之間的吊橋：中間往下垂
    p,q=a,b; d=q-p; l=np.linalg.norm(d); n=max(2,int(round(l/5.9))); yaw=np.arctan2(-d[0],-d[2]); P=[p+d*t+np.array([0,-np.sin(t*PI)*l*.045,0]) for t in np.linspace(0,1,n+1)]; 
    for i in range(n): u,v_=P[i],P[i+1]; e=v_-u; g=np.linalg.norm(e); raw('bridge',(u+v_)/2,yaw,(1,1,g/6.0),-1,(),[np.arctan2(e[1],np.hypot(e[0],e[2])),yaw,0])
    return P
def walk(a,b,w=1.5,look=None): P=link(a,b); m=P[len(P)//2]; d=(b-a)/np.linalg.norm(b-a); wkey(w,m+np.array([0,1.9,0])-d*3,m+d*14+np.array([0,1.6,0]),58)
# 全景：桌子的一端、兩把椅子的距離
wkey(0,(40,34,196),(0,2,-30),56); wkey(2.2,(17,15,150),(-2,4,-60),54,.02); wkey(1.3,(1.2,3.4,112),(0,2.2,20),58); wkey(1.0,(4.4,2.2,96),(30,0,96),58)
E0=lambda r: M(r)((0,0,.6)); E1=lambda r: M(r)((0,0,-46.6)); link(np.array([7.2,0,96.]),E0(0)); wkey(1.0,(16,1.4,97.4),M(0)((0,1.6,-6)),58)
def nxt(r):
    if r<9: walk(E1(r),E0(r+1))
B=lambda s,*a: (s*a[0],a[1],a[2])
# 1 海邊小屋
for k in range(6): put(0,'hut'+'AB'[k%2],(0,0,-6-k*6.1),0,1,[k])
for k,(n,p,ry,s) in enumerate((('bed',(-6.8,1.3,-9),.5,1.1),('fridge',(3.9,0,-16.2),-1.5,1.1),('sofa',(6.9,1.7,-21),-1.0,1.1),('lampF',(-3.7,0,-19.5),0,1),('tableR',(-7.2,2.4,-27),0,1.1),('chairS',(-6.2,2.1,-29),2,1.2),('cabinet',(7.0,1.1,-33),-1.2,1.1))): put(0,n,p,ry,s,[k])
for i,(x,z) in enumerate(row(9,(2.7,3.0))): work(0,i,9,x,z,dist=4.6)
nxt(0)
# 2 山
put(1,'tent',(-5.6,0,-12),.7,1.5); put(1,'fire',(4.9,0,-20),0,1.3); put(1,'shirts',(5.3,0,-35.5),-.7,1.25); put(1,'saddle',(-5.2,0,-30),.8,1.25); put(1,'tent',(6.6,0,-10),-1.0,1.2)
for k in range(16): s=(-1)**k; put(1,'sheep',(s*rs.uniform(5.4,8.2),0,-3-k*2.6),rs.uniform(0,6),rs.uniform(.9,1.4),[k])
for k in range(18): s=(-1)**k; put(1,'pine',(s*rs.uniform(7.4,9.0),-.2,-2-k*2.5),rs.uniform(0,6),rs.uniform(.8,1.7))
for k in range(12): s=(-1)**k; put(1,['rock','log'][k%3==0],(s*rs.uniform(4.2,6.4),0,-4-k*3.4),rs.uniform(0,6),rs.uniform(.5,1.1))
for i,(x,z) in enumerate(row(9)): work(1,i,9,x,z)
nxt(1)
# 3 水裡的房間
for k in range(8):
    for s in (-1,1): put(2,'apt'+'AB'[(k+(s>0))%2],(s*7.0,-.1,-3-k*6),-s*PI/2,1)
F3=[('tub',(4.8,2.6,-12)),('sofa',(-4.6,3.6,-17)),('cabinet',(4.9,3.0,-24)),('tableR',(-4.4,2.6,-29)),('lampF',(3.9,3.8,-33)),('chairS',(-3.4,4.2,-23)),('chairS',(3.4,4.4,-39)),('fridge',(-5.0,2.4,-39)),('bed',(1.8,4.9,-28)),('chairS',(-4.8,4.6,-9)),('teacup',(2.2,4.4,-18))]
for k,(n,p) in enumerate(F3): put(2,n,p,k,.05 if n=='teacup' else 1.15,[k])
for k in range(34): put(2,['egg','ticket'][k%2],(rs.uniform(-5.5,5.5),rs.uniform(.6,5.4),-2-k*1.25),rs.uniform(0,6),rs.uniform(.9,1.6),[k])
for i,(x,z) in enumerate(row(8)): work(2,i,8,x,z)
nxt(2)
# 4 相片
for k in range(8):
    for s in (-1,1): put(3,'clothes',(s*(4.9+.5*(k%2)),3.6,-2-k*6),0,1); put(3,'clothes',(s*7.6,5.2,-4-k*6),0,1.2)
for k in range(44):
    s=(-1)**k; a=k%4>1; put(3,'photo'+'B'*(k%3==1),(s*(7.6 if a else 4.95+.5*((k//4)%2)),(5.2 if a else 3.6)-.98,-1.6-(k//2)*2.05),-s*(PI/2-.35)+rs.uniform(-.1,.1),1.05 if not a else 1.25,[k])
for i,(x,z) in enumerate(row(11,(2.9,3.3))): work(3,i,11,x,z)
nxt(3)
# 5 月光海浪
put(4,'dinner',(-5.0,0,-23),.4,1.25); put(4,'chairS',(-6.3,0,-22.3),1.9,1.2); put(4,'chairS',(-3.8,0,-23.9),-1.2,1.2)
raw('moon',M(4)((13,19,-62)),RM_[4][3]-.35,1.15,-2); put(4,'umbr',(6.0,1.8,-12),0,1.7); put(4,'umbr',(6.4,1.8,-33),1,1.6)
for i,(x,z) in enumerate(row(11,(2.9,3.4))): work(4,i,11,x,z)
nxt(4)
# 6 港口
for k in range(9): put(5,'pier',(0,.12,-2.6-k*5.02),0,1)
put(5,'boat',(-6.6,.1,-11),.5,1.35,[0]); put(5,'boat',(6.9,.1,-22),-2.6,1.6,[1]); put(5,'boat',(-7.2,.1,-34),2.4,1.35,[2]); put(5,'light',(11.4,-1.4,-41),0,1.25); put(5,'wrapped',(3.6,.12,-13.6),-.9,1.4)
for k in range(10): s=(-1)**k; put(5,'crate',(s*rs.uniform(4.2,5.0),-.1,-5-k*4.2),rs.uniform(0,3),rs.uniform(.8,1.3))
for i,(x,z) in enumerate(row(10,(2.7,3.0))): work(5,i,10,x,z,.05)
nxt(5)
# 7 地底列車
for k in range(7): s=(-1)**k; put(6,'platf',(s*5.9,0,-6-k*6),-s*PI/2,1.05)
for k in range(5): s=(-1)**(k+1); put(6,'hole',(s*5.4,.05,-6-k*8.4),rs.uniform(0,6),(.80,1,.8),[k]); put(6,'car',(s*5.4,-3.6,-6-k*8.4),.2,.9,[k])
for k in range(4): put(6,'pickax',((-1)**k*4.0,0,-9-k*9.5),rs.uniform(0,6),1.2)
for i,(x,z) in enumerate(row(10,(2.7,3.0))): work(6,i,10,x,z)
nxt(6)
# 8 城牆與圖書館
for k in range(7):
    s=(-1)**k; put(7,'wallA',(s*7.4,-.2,-3-k*6.8),-s*(PI/2-.35),1,[k]); put(7,'wallA',(-s*8.6,-.2,-5-k*6.8),s*(PI/2+.2),(1,1.0,1),[k+7])
put(7,'wallB',(0,-.2,-1.5),0,1,[90]); put(7,'wallB',(0,-.2,-24),.08,1,[91]); put(7,'stoolS',(3.0,0,-4.4),0,1.25)
for k in range(6): s=(-1)**k; put(7,'shelf',(s*4.8,0,-9-k*6.2-(2 if k>2 else 0)),-s*1.1,1.05)
for i,(x,z) in enumerate(row(10,(2.7,3.0),-7.0)): work(7,i,10,x,z)
nxt(7)
# 9 橫向長廊：鏡頭轉成側面，作品在門洞裡
for k in range(10): put(8,'gal'+'AB'[k%2],(-3.6,0,-.6-k*4.98),PI/2,1,[k]); put(8,'gal'+'BA'[k%2],(-7.4,0,-2-k*4.98),PI/2,(1,1.08,1),[k+10])
key(8,.7,(3.0,1.9,.5),(-3.6,2.1,-2.4),52)
for i in range(11): z=-2.0-i*4.2; work(8,i,11,-2.1,z,0,cam=(5.0 if isbig(i) else 4.0,2.0,z+.35),side=1)
key(8,.8,(2.6,2.0,-46),(0,1.7,-56),56); nxt(8)
# 10 雨林
for k in range(11): s=(-1)**k; put(9,'tree'+'AB'[k%2],(s*rs.uniform(6.0,8.6),-.3,-2-k*3.6),rs.uniform(-.5,.5)+(-s*1.2),rs.uniform(.72,1.05),[k])
for k in range(24): put(9,'vine',(rs.uniform(-6.5,6.5),rs.uniform(9.5,12),-2-k*1.9),rs.uniform(0,6),rs.uniform(.6,.9),[k])
put(9,'stilt',(-8.2,-.4,-20),PI/2,.95); put(9,'supper',(5.9,0,-27),-.6,1.15)
for k,(x,z,a) in enumerate(((5.0,-25.6,2.6),(6.3,-25.2,2.6),(6.0,-28.8,-.5),(7.9,-28.0,-.9),(4.0,-29.6,-1.3))): put(9,'chairS',(x,0,z),a,1.15)
for i,(x,z) in enumerate(row(11,(2.9,3.3))): work(9,i,11,x,z)
# 回到長桌的斷口
link(E1(9),np.array([-7.2,0,24.])) if False else None; e=E1(9); P=link(e,np.array([-7.2,0.,96.])) ; wkey(1.2,(e+P[-1])/2+np.array([0,2,0]),(0,6,60),60); wkey(1.4,(-1.5,2.4,70),(0,3,0),60); wkey(1.6,(-1.0,2.1,26),(0,6,-120),58); wkey(1.4,(.6,2.6,13.2),(0,13,-150),62)
print({k:len(q) for k,q in INST.items()},len(slots)); assert len(slots)==100 and len({q['id'] for q in slots})==100
L_=sum(np.linalg.norm(np.array(keys[i+1][1:4])-np.array(keys[i][1:4])) for i in range(len(keys)-1)); print('路長',round(L_))
kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; import props
json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],rooms=RM_,rl=RL,dirs=[[round(float(x),4) for x in d] for d in props.DIRS()]),open(OUT+'/layout.json','w'),separators=(',',':')); print('配置',os.path.getsize(OUT+'/layout.json')//1000,'KB')
if 'cam' in sys.argv: sys.exit()
PR=pickle.load(open('/tmp/w7/props.pkl','rb')); fn='/tmp/w7/bake.pkl'; E_=pickle.load(open(fn,'rb')) if os.path.exists(fn) and 'all' not in sys.argv else {}
sky=lambda d: np.repeat(.72+.28*d[:,1:2],3,1).astype(F); FREE='tabA tabB tabX stitchB leg chair sweater island bridge hoop moon vine lint lint2 book ball shoe umbr egg ticket flame photo photoB clothes hole pier stack'.split(); D_={}
for k,g in PR.items():
    b=k.replace('_lo',''); sig=(len(g['F']),round(float(np.abs(g['V']).sum()),2),round(float(g['C'].sum()),2))
    if k not in E_ or E_[k][0]!=sig:
        r=(g['V'].max(0)-g['V'].min(0)).max()*3; y0=g['V'][:,1].min()-.002; gp=dict(V=np.array([[-r,y0,-r],[-r,y0,r],[r,y0,-r],[r,y0,r]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.55,F))
        m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=np.maximum(g['C'],.03))]+([] if b in FREE else [gp])); em=np.zeros((len(m['V']),3),F); em[:len(g['V'])]=g['G'][:,None]*g['C']*1.6; e,_=bake(m,sky,(0,1,0),(0,0,0),(),rays=96,bounces=2,emi=em,ks=1); E_[k]=(sig,smooth(g,e[:len(g['V'])],1))
    D_[k]=pack(g,E_[k][1],g['S']/127.)
pickle.dump(E_,open(fn,'wb')); save(OUT+'/geo.json',D_)
