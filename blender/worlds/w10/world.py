"""第 10 世界：五波沙丘、巨艦、長堤、帷幕、轉輪艙、花園的配置、鏡頭路線、道具烘焙與打包。輸出 site/worlds/w10/geo.json、layout.json
步道沿 -z 前進，x 是左右；H(z) 是步道的高度。inst 的第六欄是場景編號"""
import pickle,sys,os; from lib import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w10'; os.makedirs(OUT,exist_ok=True)
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==10]; rs=np.random.RandomState(10); PI=np.pi
INST={}; slots=[]; keys=[]; W=[0.]; Z0=[0.,-62.,-124.,-194.,-258.]; ZE=-322.
from scipy.interpolate import PchipInterpolator as PC
HK=[(60,0),(20,.2),(4,.6),(-12,3.6),(-28,1.0),(-44,3.8),(-57,2.0),(-62,1.6),(-112,1.6),(-120,2.4),(-136,6.2),(-153,2.8),(-170,6.6),(-184,2.0),(-191,1.2),(-250,1.2),(-257,0),(-360,0)]; H=PC(*np.array(sorted(HK)).T)
def raw(k,p,r=0,s=1,room=-1,x=(),e=None): q=[*[round(float(a),3) for a in p],round(float(r),4),([round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4)),room,[round(float(a),3) for a in x]]; q+=[[round(float(a),4) for a in e]] if e else []; INST.setdefault(k,[]).append(q)
def gy(r,z): return float(H(z)) if r in (0,2) else {1:1.6,3:1.2,4:0.}[r]
def put(r,k,p,ry=0,s=1,x=(),e=None): z=Z0[r]+p[2]; raw(k,(p[0],p[1]+gy(r,z),z),ry,s,r,x,e)
def wkey(w,p,q,fov=54,roll=0): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll])
def key(r,w,p,q,fov=54,roll=0): f=lambda a: (a[0],a[1]+gy(r,Z0[r]+a[2]),Z0[r]+a[2]); wkey(w,f(p),f(q),fov,roll)
isbig=lambda i: i%4==1
def work(r,i,x,z,h=0.,cam=None,dist=5.0,eye=1.75,ny=None,ds=.62,g0=None): # 作品：底座上一個會轉的青銅圓座，物件浮在上面
    big=isbig(i); sz=2.2 if big else 1.65; sd=np.sign(x) or 1; k=ds*(1.25 if big else 1); ny=np.array([-sd*.42,0,.91]) if ny is None else np.array(ny,float); ny/=np.linalg.norm(ny); f=np.arctan2(ny[0],ny[2]); top=h+.31*k; g=gy(r,Z0[r]+z)
    put(r,'standA',(x,h,z),f,k,[len(slots)]); c=np.array([x,top+.14+sz*.58,z]); slots.append(dict(id=SC[r]['works'][i],p=[round(float(q),3) for q in (c[0],c[1]+g,Z0[r]+z)],n=[round(float(q),4) for q in ny],sz=sz,big=int(big),s=r,y=round(g+top,3)))
    if cam is None: cam=(-sd*1.0,eye,z+(dist+(1.5 if big else 0))*.9)
    key(r,1,cam,(c[0]*.80,c[1]-.18,z),54+(3 if big else 0),-.015*sd)
def row(n,x=(3.0,3.4),z0=-5.0,z1=-50.): return [((1 if i%2 else -1)*(x[1] if i%4==1 else x[0]),z0+(z1-z0)*i/(n-1)) for i in range(n)]
SL=lambda x,z,i,r: raw('seal',(x,float(H(z))-.20,z),i,.72,r,[i],[-float(np.arctan(H(z+.5)-H(z-.5))),0,0])
# ---- 抵達：站在肋骨的影子裡，看得見埋著的巨艦
wkey(0,(0,7.0,66),(-4,17,-40),60); wkey(1.8,(2.5,3.2,40),(-2,9,-40),60,.02); wkey(1.1,(0,2.2,14),(0,4.4,-20),58)
# 1 沙暴公路
for i,(x,z) in enumerate(row(9,(3.5,3.9))): put(0,'wreckP',(x,-.28,z),i*1.7+(0 if x>0 else PI),1.0); work(0,i,x,z,.79); SL(x*1.02,z,i,0)
put(0,'helm',(-3.0,0,1.5),.5,1.15); put(0,'helm',(4.6,.0,-55.0),-.5,1.0)
for k in range(26): z=-3-k*1.35-20; put(0,'shoe',(6.6+.12*np.sin(k),.0,z),rs.uniform(-.06,.06),1.35,[k])
put(0,'tally',(-7.4,-.25,-36),PI/2-.12,1.0); wkey(1.2,(0,3.9,-59),(0,3.0,-80),58)
# 2 沒有船來的長堤
for k in range(13): put(1,'jetP',(0,0,-k*4),0,1,[k])
for k in range(6): put(1,'boll',((-1)**k*2.75,0,-3.2-k*8.9),k,1.0)
for i,(x,z) in enumerate(row(9,(1.95,2.1),-5,-46)): put(1,'crate',(x,0,z),rs.uniform(-.12,.12),(1.05,.9,1.05)); put(1,'crate',(x+np.sign(x)*.15,0,z-1.25),rs.uniform(-.3,.3),.62) if i%3==1 else 0; work(1,i,x,z,.90,cam=(-np.sign(x)*.9,1.85,z+4.9+(1.3 if isbig(i) else 0)))
for k in range(90): s=1 if k%2 else -1; z=-1.6-(k//2)*1.05; put(1,'stepP',(s*(2.45 if all(abs(z-q[1])>1.3 or np.sign(q[0])!=s for q in row(9,(1.95,2.1),-5,-46)) else 1.15)+rs.uniform(-.08,.08),.004,z+rs.uniform(-.12,.12)),-s*PI/2+rs.uniform(-.12,.12),1.25)
put(1,'bellp',(0,0,-49.2),0,1.05); key(1,1.0,(1.2,2.0,-44.5),(0,2.6,-56),58); wkey(1.2,(4.2,3.6,-113.5),(0,5.5,-134),58)
# 3 風中的帷幕
for i,(x,z) in enumerate(row(10,(3.1,3.4),-6,-56)): put(2,'tabL',(x,-.13,z),-.42*np.sign(x),(1.0,1,1.0)); work(2,i,x,z,.49); SL(x,Z0[2]+z,i,2)
gx=[]
for k in range(34):
    s=1 if k%2 else -1; z=-1.5-(k//2)*3.6+rs.uniform(-.6,.6); x=s*(6.6+(k%3)*3.1+rs.uniform(-.4,.4)); a=s*(-.75+rs.uniform(-.3,.3)); q=1+.12*(k%3); y=-.4 if k%3 else -.1; put(2,'gateF',(x,y,z),a,q,[k])
put(2,'mirB',(-5.6,0,-32.5),1.15,1.0); wkey(1.2,(0,3.9,-189.5),(0,3.6,-205),60)
# 沒有名字的石碑
for k in range(44): x=11+(k%6)*3.0+rs.uniform(-.5,.5); z=-184-(k//6)*3.4+rs.uniform(-.5,.5); raw('steleA' if k%3 else 'steleB',(-x,0,z),PI/2+rs.uniform(-.12,.12),rs.uniform(.9,1.15),-2,[k],[rs.uniform(-.06,.06),PI/2,rs.uniform(-.07,.07)])
# 4 轉輪艙
raw('hullX',(0,1.2,-222),0,1,3)
for k in range(14): put(3,'panH',(0,0,-2-k*4),0,1); put(3,'frameR',(0,0,-k*4),0,1); put(3,'grate',(0,0,-2-k*4),0,1)
for k in range(14): put(3,'pipeB',(1.6,8.6,-2-k*4),0,1.2)
for i,(x,z) in enumerate(row(9,(3.7,3.9),-5,-49)): put(3,'benchW',(x,0,z),-np.sign(x)*PI/2,1.0); work(3,i,x,z,.92,cam=(-np.sign(x)*1.1,1.9,z+4.9+(1.3 if isbig(i) else 0)))
c_=0
for s in (-1,1):
    for k in range(17): z=-6-k*2.45+rs.uniform(-.3,.3); put(3,'noteC' if (s>0 and k==9) else 'noteP',(s*6.62,rs.uniform(4.3,5.0),z),-s*PI/2,rs.uniform(1.2,1.5),[],[0,-s*PI/2,rs.uniform(-.12,.12)])
wkey(1.3,(0,3.1,-251.5),(-1.5,2.4,-268),58)
# 5 牆的這一側
for k in range(16): put(4,'wallG',(-6.4,0,-1-k*4),PI/2,1)
for k in range(9): (put(4,'wallG',(-4.4+k*4,0,-63),0,1) if k!=1 else put(4,'gateG',(-.4,0,-63),0,1.12))
for i in range(9): z=-6-i*6.0; put(4,'nicheS',(-4.6,0,z),PI/2,1.0); work(4,i,-4.6,z,.67,cam=(-.3,1.75,z+4.4+(1.3 if isbig(i) else 0)),ny=(.62,0,.78))
for k in range(4): z=-7-k*9.5; [put(4,'lineP',(7.2+3.2*q,0,z),PI/2 if 0 else 0,1,[k]) for q in (0,1.9)]
for k in range(3): put(4,'sprk',(3.6+k%2*1.0,0,-12-k*17),k,1.4,[k])
for k in range(7): put(4,'flowB',(2.6,0,-4-k*8.4),PI/2,1.0); put(4,'treeG',(15.5+(k%2)*1.6,0,-3-k*8.6),k*2.1,1.15+.2*(k%3))
put(4,'chairG',(4.4,0,-20.5),-1.2,1.15); put(4,'chairG',(4.7,0,-22.2),-1.7,1.15); put(4,'wcan',(3.5,0,-38.6),.8,1.5)
key(4,1.2,(1.2,1.9,-53.5),(-.6,1.9,-63),56); key(4,1.0,(-.2,1.9,-58.0),(-.4,1.75,-63),50)
# ---- 三個時代的巨艦：位置、方向、傾斜、埋多深。船身傾斜不超過 6 度
SP=[(-62,-34,.42,.07,-6,1.15),(74,-70,-.35,-.08,-7,1.2),(-92,-140,-.25,.09,-8,1.3),(82,-176,.55,-.07,-9,1.15),(-120,-262,.95,.08,-7,1.35),(128,18,1.1,.06,-9,1.3),(-150,60,-.8,-.09,-10,1.4),(20,-420,1.35,.07,-8,1.7),(170,-300,.2,-.06,-10,1.6),(-210,-60,.1,.05,-12,1.7)]
for j,k in enumerate(('shipA','shipB','shipC')):
    for i,(x,z,a,t,y,s) in enumerate(SP): b=np.random.RandomState(i*7+j); raw(k,(x+b.uniform(-8,8),y-(3 if j==1 else 0),z+b.uniform(-10,10)),a+b.uniform(-.2,.2)+(PI if b.rand()<.4 else 0),s*(1.0 if j!=2 else 1.12),j,[i,t*(.8 if j==1 else 1)])
raw('shipC',(-2,-9.5,74),.05,1.12,9,[0,.03]) # 抵達時頭頂的肋骨，永遠都在
raw('anchor',(118,-12,-112),-.6,1.5,-1,[],[.10,-.6,.42])
Q=np.array(curve([(140,96,-96),(116,62,-120),(96,28,-150),(74,9,-168),(50,3.4,-150),(36,1.5,-128),(27,-2.5,-112)],40)); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
for n,s in enumerate(np.arange(0,L_[-1]-4,11.2)): p=[np.interp(s,L_,Q[:,a]) for a in range(3)]; q=[np.interp(s+4,L_,Q[:,a]) for a in range(3)]; d=np.array(q)-p; d/=np.linalg.norm(d); raw('link',p,0,1,-1,[n],[float(-np.arcsin(d[1])),float(np.arctan2(d[0],d[2])),(n%2)*PI/2+.1])
for k in range(15): a=-2.9+k*.40; R=330+60*np.sin(k*2.1); raw('rockM',(R*np.sin(a)*(1 if k%2 else 1.1),-6,-160+R*np.cos(a)),k*1.3,[1.5+.5*np.sin(k),1.5+.7*np.sin(k*1.7),1.5],-1)
print({k:len(q) for k,q in INST.items()},len(slots)); assert len(slots)==46 and len({q['id'] for q in slots})==46
L_=sum(np.linalg.norm(np.array(keys[i+1][1:4])-np.array(keys[i][1:4])) for i in range(len(keys)-1)); print('路長',round(L_))
kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; hz=[round(float(H(z)),3) for z in np.arange(60,-361,-2.)]
json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],z0=Z0,hz=hz),open(OUT+'/layout.json','w'),separators=(',',':')); print('配置',os.path.getsize(OUT+'/layout.json')//1000,'KB')
if 'cam' in sys.argv: sys.exit()
PR=pickle.load(open('/tmp/w10/props.pkl','rb')); fn='/tmp/w10/bake.pkl'; E_=pickle.load(open(fn,'rb')) if os.path.exists(fn) and 'all' not in sys.argv else {}
sky=lambda d: np.repeat(.68+.32*d[:,1:2],3,1).astype(F); FREE='dbA dbB dbC dbD dbE dbF dbG dbH link anchor rotA rotB rotC noteP noteC panH frameR pipeB hullX jetP grate stepP seal'.split(); D_={}
for k in [k for k in PR if k.replace('_lo','') in P_] if (P_:=set(INST)|{'dbA','dbB','dbC','dbD','dbE','dbF','dbG','dbH','rotA','rotB','rotC','tuftA','tuftB'}) else ():
    g=PR[k]; b=k.replace('_lo',''); sig=(len(g['F']),round(float(np.abs(g['V']).sum()),2),round(float(g['C'].sum()),2))
    if k not in E_ or E_[k][0]!=sig:
        r=(g['V'].max(0)-g['V'].min(0)).max()*3; y0=(6. if b.startswith('ship') else g['V'][:,1].min()-.002); gp=dict(V=np.array([[-r,y0,-r],[-r,y0,r],[r,y0,-r],[r,y0,r]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.6,F))
        m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=np.clip(g['C']*1.6,.05,.9))]+([] if b in FREE or b.startswith('ship') else [gp])); e,_=bake(m,sky,(0,1,0),(0,0,0),(),rays=96 if len(g['F'])<9000 else 64,bounces=2,ks=1); E_[k]=(sig,smooth(g,e[:len(g['V'])],1))
    D_[k]=pack(g,E_[k][1],g['S']/127.)
pickle.dump(E_,open(fn,'wb')); save(OUT+'/geo.json',D_); print('沒用到：',[k for k in PR if k not in D_ and '_lo' not in k])
