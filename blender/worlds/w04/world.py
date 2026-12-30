"""第 4 世界：七節鏡筒的配置、鏡頭路線、道具烘焙與打包。輸出 site/worlds/w04/geo.json、layout.json"""
import pickle,sys,os; from lib import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w04'; os.makedirs(OUT,exist_ok=True)
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==4]; rs=np.random.RandomState(4); PI=np.pi
LEN=[48,54,72,72,66,54,48]; GAP=12; DROP=6; Z0=[0.]
for l in LEN[:-1]: Z0.append(Z0[-1]-l-GAP)
Y0=[-DROP*i for i in range(7)]; RB=[43,39,35,33,32,33,29]; ZE=Z0[-1]-LEN[-1]; IR=[0,Y0[6]+16,-600,62]
INST={}; slots=[]; keys=[]; W=[0.]
def put(k,p,r=0,s=1,g='',x=(),e=None): q=[*[round(float(a),3) for a in p],round(float(r),4),([round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4)),g,[round(float(a),3) for a in x]]+([[round(float(a),4) for a in e]] if e is not None else []); INST.setdefault(k,[]).append(q); return q
def key(w,p,q,fov=52,roll=0): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll])
isbig=lambda i: i%4==2
def slot(si,i,p,n,sz,mv='',**k): n=np.array(n,float); n/=np.linalg.norm(n); slots.append(dict(id=SC[si]['works'][i],p=[round(float(a),3) for a in p],n=[round(float(a),4) for a in n],sz=sz,big=int(isbig(i)),s=si,mv=mv,**k))
def work(si,i,x,z,y=0,dist=5.4,h=1.75,face=.75,mv='',fov=52,base=1.15,cx=None,w=1): # 一般作品：斜斜面向來的人
    sz=2.5 if isbig(i) else 1.75; sd=np.sign(x); c=np.array([x,Y0[si]+y+base+sz/2,z]); n=np.array([-sd*(1-face),0,face]); slot(si,i,c,n,sz,mv,y=round(Y0[si]+y,3)); d=dist+(1.7 if isbig(i) else 0); key(w,(cx if cx is not None else -sd*1.3,Y0[si]+h,z+d*.86),(c[0]*.86,c[1]-.12,z),fov+(3 if isbig(i) else 0),-.02*sd)
def deck(si,wide=False):
    n=LEN[si]//6
    for k in range(n):
        z=Z0[si]-3-k*6; put('film',(0,Y0[si],z),0,1,'deck',[k])
        if si in (1,2,6): 
            for s in (-1,1): put('curb',(s*3.95,Y0[si]-.02,z),0,1) if si==6 else 0
        if k%2==0: put('sprocket',(0,Y0[si]-1.12,z-3),0,1,'spr')
    if si<6: put('steps',(0,Y0[si],Z0[si]-LEN[si]),0,1)
# 鏡筒：前環與托殼
for i in range(7):
    cy=Y0[i]+RB[i]*.34; put('barrel',(0,cy,Z0[i]+4),0,RB[i],'bar',[i]); put('cradle',(0,cy,Z0[i]+2),0,(RB[i],RB[i],LEN[i]+6),'bar',[i]); put('barrel',(0,cy,Z0[i]-LEN[i]-3),0,(RB[i]*.985,RB[i]*.985,RB[i]*.6),'bar',[i]); deck(i)
# ---- 全景：站在快門外面往裡看
key(0,(0,64,190),(0,-8,-200),50); key(2.6,(-10,40,112),(2,2,-60),54,.02); key(1.5,(0,14,52),(0,9,-20),56); key(1.0,(0,5.2,20),(0,6.5,-30),56)
# ---- 1 抽屜旅館：左右對稱，只做正面平移與 90 度轉彎
z0=Z0[0]; 
for s in (-1,1):
    for j,z in enumerate((-9.5,-23.2)): put('carcass',(s*14.2,.84,z),-s*PI/2,1,'')
    for j,z in enumerate((-9.5,-23.2)):
        for f in range(6): put(('drawA','drawB','drawC')[(f+j)%3],(s*14.2,.84+.12+f*4.2,z),-s*PI/2,1,'draw',[f,j,s])
    put('carcass',(s*13.5,.84,-43.6),0,1)
    for f in range(6): put(('drawB','drawC','drawA')[f%3],(s*13.5,.96+f*4.2,-43.6),0,1,'draw',[f,2,s])
put('carcass',(0,6.6,-44.2),0,1); [put(('drawA','drawC','drawB')[f%3],(0,6.72+f*4.2,-44.2),0,1,'draw',[f,3,0]) for f in range(6)]; put('arch',(0,.5,-43.8),0,1)
for k in range(8): [put('pallet',(s*10.8,0,-3-k*6),0,1) for s in (-1,1)]
for i in range(8):
    s=-1 if i%2==0 else 1; z=[-6.4,-15.2,-24.0,-32.8][i//2]; sz=2.5 if isbig(i) else 1.75; c=(s*8.2,1.1+.42+sz/2,z); put('minidr',(s*7.2,0,z),-s*PI/2,1,'mini',[i]); slot(0,i,c,(-s,0,0),sz,'mini',y=1.03)
    if s<0: key(.8,(0,1.95,z+4.6),(0,2.6,z-14),52); 
    key(1,(-s*1.4,2.0,z),(c[0],c[1]-.1,z),52 if not isbig(i) else 56)
put('desk',(0,0,-39.2),0,1.25); put('keys',(0,.0,-47.4),0,1.35); put('cart',(-6.2,0,-37.5),.5,1.1); put('lampF',(5.9,0,-38.6),0,1.15); 
key(.9,(0,2.0,-32.6),(0,2.3,-46),50); sz=1.75; slot(0,8,(0,2.56+.0+.9,-39.9),(0,0,1),sz,'',y=1.5); key(1,(0,2.15,-34.6),(0,2.55,-40),50); key(1.1,(4.6,2.0,-40.5),(3.2,1.2,-52),56,.02); key(1.0,(1.2,.6,-51.5),(0,-3.5,-70),58)
# ---- 2 紙板月亮
z0=Z0[1]; Y=Y0[1]
for k in range(9): [put('pallet',(s*10.8,Y,z0-3-k*6),0,1) for s in (-1,1)]
for r in range(8):
    z=z0-4-r*6.6
    for s in (-1,1):
        kind=['waveA','hillA','cloudA','waveA','cloudB','hillA','waveA','cloudA'][r]
        if kind[0] in 'wh': put(kind,(s*(15.6+.6*(r%3)),Y,z),0,(1,1+.25*(r%2),1),'slide',[r,s,1.6+.5*(r%3),.21+.05*r])
        put(['cloudA','cloudB'][r%2],(s*(11.5+3*(r%2)),Y+9.5+1.8*(r%3),z-1.2),0,1.25+.25*(r%2),'slide',[r+3,s,2.6,.16+.03*r])
    put('truss',(-6,Y+15.6+.4*(r%2),z-1.2),0,1); put('truss',(6,Y+15.6+.4*(r%2),z-1.2),0,1)
    for k in range(3): put('starA',(rs.uniform(-15,15),Y+rs.uniform(9.5,13.5),z+rs.uniform(-2,2)),0,rs.uniform(.7,1.3),'star',[rs.rand()*6])
put('moon',(3.2,Y+12.6,z0-47),0,1.25,'moon'); put('shell',(0,0,0),0,1.5,'shell'); put('loco',(-10.8,Y,z0-20),PI/2,1.12,'loco')
for x,rad in ((-2.35,.62),(-1.15,.62),(.35,1.5),(2.3,1.5)): put('wheel',(x,rad,0),0,rad*1.35,'wheel',[x,rad])
for k in range(9): put('track',(-10.8,Y+.02,z0-3-k*6),PI/2,(1,1,1.35))
for i in range(8):
    s=1 if i%2==0 else -1; z=z0-6.2-i*5.7; put('track',(s*5.9,Y+.02,z),PI/2,(.62,1,1)); put('dolly',(s*5.9,Y,z),PI/2,1,'dolly',[i]); work(1,i,s*5.9,z,.40,base=.75,mv='dolly',dist=5.2)
put('cinecam',(6.6,Y,z0-51.6),PI*.86,1.25); put('crank',(6.6,Y,z0-51.6),PI*.86,1.25,'crank'); key(.8,(0.6,Y+2.2,z0-47),(5.0,Y+2.2,z0-52.5),54); key(1.0,(0,Y+1.0,z0-55),(0,Y-3.2,z0-74),58)
# ---- 3 夢的遊行
z0=Z0[2]; Y=Y0[2]
for k in range(12): [put('pallet',(s*10.8,Y,z0-3-k*6),0,1) for s in (-1,1)]
for z in (-13,-34,-55): [put('pwall',(s*10.4,Y,z0+z),0,(1.18,1.05,1),'pwall',[z0+z,s]) for s in (-1,1)]
KIND=['fridge','gramo','doll','drum','tvset','tuba','horse','gclock','armch','umb','cage','lampF','suit','doll','fridge','drum']; n=0
for s in (-1,1):
    for j in range(15): k=KIND[(j*3+(5 if s>0 else 0))%16]; put(k,(s*(8.6 if j%2 else 11.8),Y,0),0,{'suit':1.5,'cage':1.6,'gramo':1.35,'horse':1.3,'fridge':1.25,'umb':1.5,'tvset':1.2}.get(k,1.25),'par',[j/16.,s,n]); n+=1
put('bed',(-10,Y,0),0,1.25,'par',[15/16.,-1,n]); put('bed',(10,Y,0),0,1.25,'par',[15/16.,1,n+1])
for i in range(12): s=-1 if i%2==0 else 1; work(2,i,s*5.5,z0-7-i*5.35)
key(1,(0,Y+1.0,z0-72),(0,Y-3.2,z0-92),58)
# ---- 4 走不完的走廊
z0=Z0[3]; Y=Y0[3]; used={}
for i in range(12):
    s=1 if i%2==0 else -1; # 壁龕中心：右牆 z=zc-1.3*... 由旋轉決定
    k=i; used[(s,k)]=i
for k in range(12):
    zc=z0-3-k*6; put('ceil',(0,Y+3.62,zc),0,1)
    for s in (-1,1):
        put('hall',(s*3.7,Y,zc),-s*PI/2,1,'hall',[k]); put('backpan',(s*4.78,Y,zc),s*PI/2,1)
        nz=zc+(-s)*(-1.3)*1. # 局部 x=-1.3 轉到世界
        nz=zc+(1.3 if s<0 else -1.3)*(1) 
        i=used.get((s,k)); 
        if i is None: put(['suit','cage','gramo'][k%3],(s*4.25,Y+.70-(.9*.62 if k%3==1 else 0),nz),-s*PI/2,.62); continue
        sz=1.35 if not isbig(i) else 1.55; c=(s*4.12,Y+.72+.16+sz/2,nz); slot(3,i,c,(-s,0,0),sz,'niche',y=Y+.70); key(1,(-s*2.1,Y+1.7,nz+2.5),(c[0],c[1]-.05,nz-.1),50,.02*s)
put('hall',(0,Y,0),0,1,'door'); key(.8,(0,Y+1.75,z0-66.5),(0,Y+1.6,z0-80),58); key(.9,(0,Y+1.0,z0-73),(0,Y-3.2,z0-92),58)
# ---- 5 慢快門街道
z0=Z0[4]; Y=Y0[4]
for k in range(11): [put('pallet',(s*10.8,Y,z0-3-k*6),0,1) for s in (-1,1)]
for s in (-1,1):
    for k in range(9):
        z=z0-3.8-k*7.1
        if (s,k) in ((1,3),(-1,5)): continue
        put(('shopA','shopB','shopC')[(k*2+(s>0))%3],(s*(7.0+.35*((k*5)%3)),Y,z),-s*PI/2,1)
put('kiosk',(7.6,Y,z0-3.8-3*7.1),-PI/2,1.1); put('stairc',(-8.3,Y,z0-3.8-5*7.1),PI/2,1.1); put('wclock',(6.2,Y+7.4,z0-30.5),-PI/2-.6,1.05,'clock'); put('scooter',(-6.0,Y,z0-14.5),.2,1.15); put('scooter',(6.1,Y,z0-49.5),PI+.3,1.15)
for i in range(11): s=1 if i%2==0 else -1; work(4,i,s*5.0,z0-7-i*5.3,dist=5.2)
key(1,(0,Y+1.0,z0-66),(0,Y-3.2,z0-86),58)
# ---- 6 城中之城
z0=Z0[5]; Y=Y0[5]; zc=z0-27; put('ware',(0,Y-.02,zc),0,(1,1,1.16),'ware',[0]); put('bench',(8.4,Y,z0-5.5),-.5,1.35); 
CITY=[(-18,-16,'bldA',.62),(-11.5,-19,'bldD',.62),(-18,-8,'bldC',.55),(-18.5,14,'bldC',.6),(-11.5,17,'bldB',.62),(-17,20.5,'bldD',.6),(18,-18,'bldC',.58),(11.5,-19.5,'bldB',.6),(18.5,-10,'bldB',.62),(11,-11,'bldA',.6),(17.5,-2,'bldA',.66),(11.2,-2.5,'bldD',.62),(18,6,'bldC',.62),(11.2,6,'bldB',.6),(18,14,'bldD',.66),(11.2,14.5,'bldA',.62),(17,20.5,'bldB',.6)]
nest=(-13.2,0,2.4); SCN=.27
for lv in range(4): # 每層縮成 0.27 倍，放在上一層的同一個位置
    a=SCN**lv; ox=sum(nest[0]*SCN**q for q in range(lv)); oz=sum(nest[2]*SCN**q for q in range(lv)); oy=sum(1.3*SCN**q for q in range(lv))
    for j,(x,z,k,sc) in enumerate(CITY): put(k,(ox+x*a,Y+oy,zc+oz+z*a),0,sc*a,'city',[lv,j,a])
    if lv: put('ware',(ox,Y+oy,zc+oz),0,(a,a,a),'ware',[lv]); put('bench',(ox-0,Y+oy-1.3*SCN**(lv-1),zc+oz),0,(3.5*SCN**(lv-1),1.3*SCN**(lv-1),7.6*SCN**(lv-1)),'plat')
put('crane',(8,Y+12.6,zc+3),0,1.2,'crane')
for i in range(8): s=-1 if i%2==0 else 1; work(5,i,s*5.6,z0-7.5-i*5.8)
key(1,(0,Y+1.0,z0-54),(0,Y-3.2,z0-74),58)
# ---- 7 顯影液宇宙
z0=Z0[6]; Y=Y0[6]; put('tank',(0,Y-.3,z0-24),0,(1.12,1,1.12)); 
for i in range(7): 
    s=1 if i%2==0 else -1; z=z0-6.5-i*5.2; sz=2.5 if isbig(i) else 1.75; c=(s*5.7,Y+1.05+sz/2,z); slot(6,i,c,(-s*.3,0,.7),sz,'hang',y=Y-1.); key(1,(-s*1.3,Y+1.75,z+(5.0 if not isbig(i) else 6.6)),(c[0]*.86,c[1]-.05,z),52+(3 if isbig(i) else 0),-.02*s)
put('tongs',(12,Y-1.0,z0-12),.4,(5,5,5),'tong'); put('tongs',(-14,Y-1.0,z0-33),2.2,(5,5,5),'tong')
for s in (-1,1):
    for j in range(16): put('paper',(s*(10+ (j%4)*2.7),Y+7.6+(j%3)*.5,z0-4-j*2.6),rs.uniform(-.3,.3),1.35,'print',[rs.rand()*6,s])
put('chairL',(0,Y,ZE-1.0),PI+.35,1.25,'chair'); key(1.0,(1.2,Y+1.75,ZE+5.4),(0,Y+.9,ZE-1),50); key(1.6,(0,Y+5.0,ZE+11),(0,Y+12,-560),58); key(1.2,(0,Y+16,ZE+30),(0,Y+15,-560),60)
# ---- 峽谷裡的巨物：三種剪接輪流出現
def CW(z): t=(150-z)/760; return 128+(66-128)*np.clip(t,0,1)
for k in range(16):
    z=70-k*42; s=-1 if k%2 else 1; w=CW(z)
    put('reel',(s*(w-20),-8*k/3+rs.uniform(6,40),z),s*rs.uniform(-1.2,-.5),rs.uniform(11,17),'setA',[k,s]); put('enlarg',(s*(w-22),-60-3*k,z),-s*1.1,rs.uniform(56,80),'setB',[k,s]); put('safe',(s*rs.uniform(22,50),rs.uniform(26,50)-2*k,z),0,rs.uniform(5,9),'setC',[k,s])
for k in range(34): put('can',(rs.choice([-1,1])*rs.uniform(54,72),rs.uniform(-70,-46)-.05*k,60-k*17),rs.uniform(0,6),rs.uniform(5,11),'pile',[k])
for k in range(75): z=60-k*8.6; w=CW(z)*.8; a=rs.uniform(0,2*PI); r=rs.uniform(.25,.9)*w; put(('dustA','dustB','dustC')[k%3],(r*np.cos(a),max(r*np.sin(a)*.7-.05*(60-z),-.05*(60-z)+14 if abs(r*np.cos(a))<14 else -99),z),rs.uniform(0,6),rs.uniform(1.6,5.5),'dust',[rs.uniform(0,6),rs.uniform(0,6)])
for i in range(7): put('mount',(0,Y0[i]+38,Z0[i]-LEN[i]/2),0,[15,14,13,12,11.5,11,10][i],'lens',[i])
for s in (-1,1):
    for k in range(68): put('rail',(s*5.2,60-.084*k*10*1.0,110-k*10),0,(1.6,1.6,1),'rail') if 0 else None
for k in range(9): a=k*2*PI/9; put('blade',(0,0,0),0,1,'iris',[k])
put('iring',(IR[0],IR[1],IR[2]),0,IR[3]*1.04,'ir')
print({k:len(q) for k,q in INST.items()},len(slots)); assert len(slots)==67 and len({q['id'] for q in slots})==67
kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],z0=Z0,y0=Y0,len=LEN,rb=RB,ir=IR,ze=ZE),open(OUT+'/layout.json','w'),separators=(',',':')); print('配置',os.path.getsize(OUT+'/layout.json')//1000,'KB')
if 'cam' in sys.argv: sys.exit()
PR=pickle.load(open('/tmp/w4/props.pkl','rb')); fn='/tmp/w4/bake.pkl'; E_=pickle.load(open(fn,'rb')) if os.path.exists(fn) and 'all' not in sys.argv else {}
sky=lambda d: np.repeat(.62+.38*d[:,1:2],3,1).astype(F); OPEN='blade iring mount barrel cradle film steps holdF post clip moon cloudA cloudB waveA hillA starA wheel shell crank truss ceil hall sprocket handH handM wclock reel dustA dustB dustC safe crane paper tongs pwall drawA drawB drawC'.split(); D_={}
for k,g in PR.items():
    b=k.replace('_lo',''); sig=(len(g['F']),round(float(np.abs(g['V']).sum()),2),round(float(g['C'].sum()),2))
    if k not in E_ or E_[k][0]!=sig:
        r=(g['V'].max(0)-g['V'].min(0)).max()*3; gp=dict(V=np.array([[-r,g['V'][:,1].min()-.002,-r],[-r,g['V'][:,1].min()-.002,r],[r,g['V'][:,1].min()-.002,-r],[r,g['V'][:,1].min()-.002,r]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.25,F))
        m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=np.maximum(g['C'],.03))]+([] if b in OPEN else [gp])); em=np.zeros((len(m['V']),3),F); em[:len(g['V'])]=g['G'][:,None]*g['C']*2.2; e,_=bake(m,sky,(0,1,0),(0,0,0),(),rays=112,bounces=2,emi=em,ks=1); E_[k]=(sig,smooth(g,e[:len(g['V'])],1))
    D_[k]=pack(g,E_[k][1])
pickle.dump(E_,open(fn,'wb')); save(OUT+'/geo.json',D_)
