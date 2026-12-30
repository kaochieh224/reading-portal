"""第 6 世界：五層展廳的配置、鏡頭路線、道具烘焙與打包。輸出 site/worlds/w06/geo.json、layout.json"""
import pickle,sys,os; from lib import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w06'; os.makedirs(OUT,exist_ok=True)
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==6]; rs=np.random.RandomState(6); PI=np.pi
LEN=[48,50,82,52,60]; RAMP=18; DROP=12; Z0=[0.]
for l in LEN[:-1]: Z0.append(Z0[-1]-l-RAMP)
Y0=[-DROP*i for i in range(5)]; ZE=Z0[-1]-LEN[-1]; HAND=[20,-190,ZE-165,46]
INST={}; slots=[]; keys=[]; W=[0.]
def put(k,p,r=0,s=1,g='',x=()): q=[*[round(float(a),3) for a in p],round(float(r),4),([round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4)),g,[round(float(a),3) for a in x]]; INST.setdefault(k,[]).append(q); return q
def key(w,p,q,fov=52,roll=0): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll])
isbig=lambda i: i%4==2
TOP=dict(easel=(1.05,1.15),cafeT=(.75,1.25),plin=(1.005,1.),stool=(.67,1.45),ledge=(.80,1.2))
def work(si,i,x,z,kind,dist=5.4,h=1.8,face=.72,fov=52,w=1,cx=None):
    sz=2.4 if isbig(i) else 1.75; sd=np.sign(x); t,sc=TOP[kind]; sc*=1.18 if isbig(i) else 1; r=-sd*(np.arctan2(1-face,face)+.0); y=Y0[si]; put(kind,(x,y,z),r,sc,'hold',[i]); n=np.array([-sd*(1-face),0,face]); n/=np.linalg.norm(n); c=(x,y+t*sc+.10+sz*.60,z-.0)
    slots.append(dict(id=SC[si]['works'][i],p=[round(float(a),3) for a in c],n=[round(float(a),4) for a in n],sz=sz,big=int(isbig(i)),s=si,y=round(y+t*sc,3))); d=dist+(1.8 if isbig(i) else 0); key(w,(cx if cx is not None else -sd*1.2,y+h,z+d*.88),(c[0]*.86,c[1]-.15,z),fov+(3 if isbig(i) else 0),-.02*sd)
def ramp(si): put('stair',(0,Y0[si],Z0[si]-LEN[si]),0,1); key(1.1,(0,Y0[si]+1.9,Z0[si]-LEN[si]+1.5),(0,Y0[si]-5,Z0[si]-LEN[si]-16),58); key(.9,(0,Y0[si]-5.2,Z0[si]-LEN[si]-11),(0,Y0[si+1]+1.6,Z0[si+1]-12),57)
# ---- 全景：站在麥田上空往斷崖與巨手看
key(0,(34,15,112),(8,62,-260),54); key(2.4,(15,13,60),(6,40,-200),55,.02); key(1.4,(0,5.5,20),(0,3.5,-30),56); key(.8,(0,2.0,5),(0,1.9,-20),54)
# ---- 斷崖：兩側的五個年代，和正面
for s in (-1,1):
    for k in range(11): z=-58-k*27.4; put('str'+'ABC'[(k+(s>0))%3],(s*(23.5+rs.uniform(-.8,2.4)+(5 if k==0 else 0)),-64+rs.uniform(-3,2),z),-s*PI/2+rs.uniform(-.05,.05),(1,1+rs.uniform(-.03,.06),1),'cliff')
    for k in range(3): put('str'+'BCA'[k],(s*(24+k*29),-68-k*7,ZE-8-k*9),PI-s*.12*k,(1.08,1.02,1),'cliff'); put('str'+'CAB'[k],(s*(26+k*30),-138,ZE-20-k*12),PI,(1.1,1,1),'cliff')
    for k in range(9): put('bld'+'AB'[k%2],(s*rs.uniform(14,40),Y0[0]-1.2,-46-rs.uniform(0,8)),rs.uniform(0,6),rs.uniform(1.4,3.2),'')
put('hand',HAND[:3],.10,HAND[3],'hand')
for k in range(9): put('scaff',(HAND[0]-58+rs.uniform(-1,1),-110+k*19.9,HAND[2]+22),.4,5,'scaff')
for k in range(6): put('scaff',(HAND[0]+54,-110+k*19.9,HAND[2]+28),-.3,5,'scaff')
put('tools',(3.3,Y0[4]-.5,ZE-6.0),-.6,2.2); 
# 城門一樣的空畫框
for x,y,z,r,s in ((-30,-2,-30,.5,17),(36,-2,-44,-.55,21),(-13,-49.2,ZE-30,.30,24),(46,-60,ZE-70,-.5,30),(-60,-70,ZE-90,.6,36)): put('gate',(x,y,z),r,s,'gate')
# ---- 1 旋轉的夜空
for i in range(8): s=-1 if i%2==0 else 1; work(0,i,s*4.1,-7-i*5.2,'easel',dist=5.6)
for x,z,s in ((-17,-12,1.3),(-24,-20,1.6),(19,-26,1.5),(27,-14,1.2),(-14,-38,1.0),(34,2,1.7),(-36,4,1.8)): put('hay',(x,-.2,z),rs.uniform(0,6),s,'')
for k in range(15): s=-1 if k%2 else 1; put('pop'+'AB'[k%2],(s*(12.5+(k*5.3)%26),-.3,6-k*3.7),k,1+.1*(k%5),'pop',[k])
put('farm',(-27,-.3,-36),.75,1.3); put('farm',(30,-.3,-36),-.7,1.1); put('chairV',(-2.6,0,-1.5),.6,1.15); put('tubes',(-1.7,0,-.6),.4,1.1); 
for k in range(5): put('lampV',((-1)**k*3.0,0,-4-k*10.2),(0 if k%2 else PI),1.05,'lamp',[k])
for k in range(10): put('fence',((-1)**k*9.5,-.1,-2-(k//2)*9.4),PI/2,(1.6,1.05,1))
ramp(0)
# ---- 2 午夜街角
z0=Z0[1]; Y=Y0[1]
for s in (-1,1):
    for k in range(6): put('fac'+'ABC'[(k+(s>0)*2)%3],(s*9.6,Y,z0-4-k*8.1),-s*PI/2,1,'fac'); put('awn',(s*9.6,Y-.05,z0-6.1-k*8.1+(3.9 if s<0 else 0)),-s*PI/2,1,'awn') if k%2==(s>0) else 0
for i in range(8):
    s=1 if i%2==0 else -1; z=z0-6-i*5.3; work(1,i,s*4.7,z,'cafeT'); 
    for a in (.9,2.6): put('cafeC',(s*4.7+1.25*np.cos(a+i)+s*.9,Y,z-1.0+.5*np.sin(a+i)),a*2+i,1.15)
    if i%2: put('cup',(s*4.7-s*.42,Y+.94,z+.36),i,1.4)
put('tower',(-9.0,Y,z0-54.5),0,.92,'tower'); put('car',(5.4,Y,z0-50),.35,1,'era0'); put('carri',(5.4,Y,z0-50),.35,1.1,'era1'); put('adcol',(6.6,Y,z0-2.5),0,1); put('adcol',(-7.0,Y,z0-29),0,1)
for k in range(5):
    for s in (-1,1): put('lampE',(s*7.1,Y,z0-8.5-k*9.6),PI/2,1.1,'era0'); put('lampG',(s*7.1,Y,z0-8.5-k*9.6),0,1.2,'era1')
ramp(1)
# ---- 3 不剪接的長廊
z0=Z0[2]; Y=Y0[2]; H=8.0
for k in range(10):
    z=z0-1.2-k*H; put('archw',(0,Y,z),0,1,'dom',[k]); put('skyl',(0,Y,z-H/2-.5),0,(1,1,1.1),'dom',[k])
    for s in (-1,1): put('hw'+'AB'[(k+(s>0))%2],(s*6.4,Y,z-H/2-.5),-s*PI/2,(1.1,1,1),'dom',[k])
    i=k; s=-1 if i%2==0 else 1; work(2,i,s*3.5,z-H/2-.4,'plin',dist=5.2)
    put('bench',(-s*4.3,Y,z-H/2-.5),PI/2,1) if k%3!=1 else put('gchair',(-s*5.3,Y,z-H/2),s*PI/2,1.1); put('stan',(s*3.5-s*.2,Y,z-H/2+1.3),0,1) if k%2==0 else 0
put('archw',(0,Y,z0-1.2-10*H),0,1,'dom',[10]); ramp(2)
# ---- 4 火光畫室
z0=Z0[3]; Y=Y0[3]
for s in (-1,1):
    for k in range(6): put('studw',(s*8.6,Y,z0-4.2-k*8.2),-s*PI/2,(1.025,1,1),'stud'); put('drape',(s*8.1,Y+1.4,z0-8.3-k*8.2),-s*PI/2,(.8,1,1),'')
put('canvB',(0,Y,z0-50),0,(1.05,1.12,1),'')
KS=['easel','stool','plin','stool','easel','plin','plin','stool','easel','stool']
for i in range(10): s=1 if i%2==0 else -1; work(3,i,s*4.0,z0-4.6-i*4.3,KS[i])
for k,(n,x,z,r,sc) in enumerate((('ladd',-6.4,-9,.6,1.1),('ladd',6.6,-29,-.5,1.1),('vani',6.6,-13,-PI/2,1.15),('vani',-6.7,-34,PI/2,1.15),('torso',-6.6,-21,.7,1.2),('torso',6.4,-39,-.6,1.2),('stove',-6.8,-44,.9,1.15),('jars',-5.4,-10.6,0,1.6),('jars',5.6,-21,0,1.6),('rolls',7.2,-6,-.4,1.2),('rolls',-7.3,-27,.5,1.2),('chairV',5.6,-14.2,2.4,1.1),('stool',-1.6,-46,0,1.1),('stool',1.0,-45.4,0,1.1))): put(n,(x,Y,z0+z),r,sc)
for k in range(8): s=(-1)**k; put('candl',(s*6.2,Y,z0-5-k*5.6),0,1.6,'candl',[k])
ramp(3)
# ---- 5 影子洞穴
z0=Z0[4]; Y=Y0[4]
for s in (-1,1):
    for k in range(7): put('cav'+'ABC'[(k*2+(s>0))%3],(s*(7.9+.5*(k%2)),Y-.6,z0-3-k*9.2),-s*PI/2+rs.uniform(-.1,.1),(1,1.05,1),'cave')
    for k in range(7): put('stl'+'AB'[k%2],(s*rs.uniform(5.8,7.2),Y-.2,z0-7-k*8.2),rs.uniform(0,6),rs.uniform(.6,1.1),''); put('stl'+'BA'[k%2],(s*rs.uniform(1.0,5.0),Y+10.6,z0-4-k*8.4),rs.uniform(0,6),(1,-rs.uniform(.8,1.5),1),'top')
for k in range(7): put('cav'+'CAB'[k%3],(0,Y+13.2,z0-2-k*9.4),0,(1.35,1,1.2),'roof')
for i in range(14): s=-1 if i%2==0 else 1; work(4,i,s*3.9,z0-5-i*3.75,'ledge',dist=5.0)
for k in range(8): s=(-1)**k; put('torch',(s*5.6,Y+2.4,z0-6.8-k*7.0),-s*PI/2,1.5,'torch',[k])
put('pigm',(-1.9,Y,z0-31),.5,1.6); put('pigm',(2.2,Y,z0-14),2.1,1.4); put('mouth',(0,Y,ZE),0,1.05)
for k in range(12): s=(-1)**k; put('bld'+'AB'[k%2],(s*rs.uniform(6,16),Y-1,ZE-3-rs.uniform(0,14)),k,rs.uniform(1.,2.4))
key(1,(0,Y+1.9,ZE+7),(0,Y+4,ZE-40),56); key(1.3,(-1,Y+2.4,ZE-4),(8,Y+50,HAND[2]),62); key(1.4,(-9,Y+7,ZE-13),(12,Y+108,HAND[2]),70)
print({k:len(q) for k,q in INST.items()},len(slots)); assert len(slots)==50 and len({q['id'] for q in slots})==50
kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; import props
json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],z0=Z0,y0=Y0,len=LEN,ze=ZE,ramp=RAMP,hand=HAND,hall=H,dirs=[[round(float(x),4) for x in d] for d in props.DIRS()]),open(OUT+'/layout.json','w'),separators=(',',':')); print('配置',os.path.getsize(OUT+'/layout.json')//1000,'KB')
if 'cam' in sys.argv: sys.exit()
PR=pickle.load(open('/tmp/w6/props.pkl','rb')); fn='/tmp/w6/bake.pkl'; E_=pickle.load(open(fn,'rb')) if os.path.exists(fn) and 'all' not in sys.argv else {}
sky=lambda d: np.repeat(.62+.38*d[:,1:2],3,1).astype(F); OPEN='strA strB strC hand scaff gate gfr awn tower hndH hndM archw hwA hwB skyl studw drape feath cavA cavB cavC torch flame mouth bldA bldB flake post stair facA facB facC'.split(); D_={}
for k,g in PR.items():
    b=k.replace('_lo',''); sig=(len(g['F']),round(float(np.abs(g['V']).sum()),2),round(float(g['C'].sum()),2))
    if k not in E_ or E_[k][0]!=sig:
        r=(g['V'].max(0)-g['V'].min(0)).max()*3; gp=dict(V=np.array([[-r,g['V'][:,1].min()-.002,-r],[-r,g['V'][:,1].min()-.002,r],[r,g['V'][:,1].min()-.002,-r],[r,g['V'][:,1].min()-.002,r]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.25,F))
        m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=np.maximum(g['C'],.03))]+([] if b in OPEN else [gp])); em=np.zeros((len(m['V']),3),F); em[:len(g['V'])]=g['G'][:,None]*g['C']*2.2; e,_=bake(m,sky,(0,1,0),(0,0,0),(),rays=112,bounces=2,emi=em,ks=1); E_[k]=(sig,smooth(g,e[:len(g['V'])],1))
    D_[k]=pack(g,E_[k][1],g['S']/127.)
pickle.dump(E_,open(fn,'wb')); save(OUT+'/geo.json',D_)
