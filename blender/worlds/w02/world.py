"""第 2 世界：五圈唱盤的配置、道具烘焙、地面光照圖與打包。輸出 site/worlds/w02/geo.json、layout.json、floor.jpg"""
import pickle,sys,os; from lib import *; from lib import _simp; from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../../site/worlds/w02'; os.makedirs(OUT,exist_ok=True); FAST='fast' in sys.argv
SC=[s for s in json.load(open(HERE+'/../../../site/worlds/scenes.json'))['scenes'] if s['world']==2]; rs=np.random.RandomState(2); D=np.pi/180
pol=lambda th,r,y=0: np.array([r*np.sin(th*D),y,r*np.cos(th*D)]); RAD=[81,64.8,48.6,32.4,16.2] # 世界觀文件的 45、36…9 公尺等比放大 1.8 倍，作品才不會互擠
tan=lambda th: np.array([np.cos(th*D),0,-np.sin(th*D)]); yaw=lambda d: float(np.arctan2(d[0],d[2])) # 讓 +z 朝向 d
yawx=lambda d: float(np.arctan2(-d[2],d[0])) # 讓 +x 朝向 d
slots=[]; INST={}; keys=[]; W=[0.]
def put(k,p,r=0,s=1,x=(),g='',R=None): q=dict(p=[round(float(a),3) for a in p],r=round(float(r),4),s=[round(float(a),3) for a in s] if hasattr(s,'__len__') else round(float(s),4),x=[round(float(a),3) for a in x],g=g,R=None if R is None else [round(float(a),4) for a in np.asarray(R).ravel()]); INST.setdefault(k,[]).append(q); return q
def key(w,p,q,fov=52,roll=0,up=None): W.append(W[-1]+w); keys.append([W[-1],*map(float,p),*map(float,q),fov,roll]+([*map(float,up)] if up is not None else []))
def slot(si,i,p,n,sz,big,mv,**k): n=np.array(n,float); n/=np.linalg.norm(n); slots.append(dict(id=SC[si]['works'][i],p=[round(float(x),3) for x in p],n=[round(float(x),4) for x in n],sz=sz,big=int(big),mv=mv,s=si,ph=round(i*1.7+si,2),**k)); return slots[-1]
isbig=lambda i: i%4==2
TY=1.75; CY=20.; A1,A2,A3,A4=(0,88),(110,224),(238,392),(406,636)
# ---- 全景
key(0,(-150,330,1010),(30,190,0),50); key(3.0,(-60,170,470),(10,60,0),58,.04); key(2.0,(-30,34,176),(24,10,60),62,.08); key(1.4,pol(-13,83,8),pol(8,81,TY+1.5),62,.05)
# ---- 1 不能減速的跑道
N=len(SC[0]['works']); at=lambda A,k: A[0]+(A[1]-A[0])*k
for i in range(N):
    th=at(A1,(i+.5)/N); sd=1 if i%2 else -1; big=isbig(i); sz=3.1 if big else 2.1; r=RAD[0]+sd*4.45; t=tan(th); c=pol(th,r); y=TY+1.12+sz/2+.1; put('truck',(c[0]+t[0]*.9,TY,c[2]+t[2]*.9),yawx(t),1.0,[i],'truck'); slot(0,i,(c[0],y,c[2]),pol(th,RAD[0])-c,sz,big,'truck',car=i); a=th-(6.2 if big else 4.9)/RAD[0]/D; e=pol(a,RAD[0]-sd*.75,TY+1.75); key(1,e,(c[0],y-.05,c[2]),52 if not big else 56,-.03*sd)
for i in range(26): th=-10+i*4.2; put('track',pol(th,RAD[0],TY),yawx(tan(th)),(1.09,1,1),[th],'track')
put('gate',pol(97.5,RAD[0],TY),yawx(tan(97.5)),1); 
# 售票亭、書櫃：貼在一座三十五公尺高的喇叭腳邊
BS=pol(107,97); f=-BS/np.linalg.norm(BS); put('cabB',BS+f*0,yaw(f),8.,[],'stack'); put('cabA',BS+tan(107)*20-f*2,yaw(f),7.5,[],'stack'); put('booth',BS+f*4.2+tan(107)*(-3.4),yaw(f)+.12,1); put('shelf',BS+f*1.9+tan(107)*(-6.6),yaw(f),1)
key(1.0,pol(93,81,TY+2.4),pol(103,90,7),62,.05); key(1.2,pol(101,73,3.4),BS+f*3+[0,4.5,0],64,.03); key(.9,pol(106,66.5,2.6),pol(118,64.8,4),62,-.04)
# ---- 2 錯格街區
N=len(SC[1]['works']); RB=6.1; pitch=(A2[1]-A2[0])/N
def bld(k,th,sd,x): r=RAD[1]+sd*RB; c=pol(th,r); n=pol(th,RAD[1])-c; return put(k,c,yaw(n),1,x,'bld')
for i in range(N):
    th=at(A2,(i+.5)/N); sd=1 if i%2 else -1; big=isbig(i); sz=3.0 if big else 2.0; st=i%4; bld('bldC' if big else 'bldA',th,sd,[st,i])
    for q in (-1,1):
        t2=th+q*pitch*.68*(RAD[1]/(RAD[1]+sd*RB)); 
        if A2[0]-4<t2<A2[1]+4: bld('bldB',t2,sd,[(st+q)%4,-1])
    c=pol(th,RAD[1]+sd*(RB-.72)); n=pol(th,RAD[1])-c; e=np.cross([0,1,0],n/np.linalg.norm(n))
    if big: c=pol(th,RAD[1]+sd*(RB+1.5)); y=9.9+.45+sz/2+.15; h=y-.4
    else: c=c+e*(-1.8); y=3.76+sz/2+.12; h=3.3
    slot(1,i,(c[0],y,c[2]),n,sz,big,'step',st=st); a=th-(6.6 if big else 4.7)/RAD[1]/D; key(1,pol(a,RAD[1]-sd*(1.6 if not big else 2.4),h),(c[0],y-.1,c[2]),54,.03*sd)
for i in range(16): th=A2[0]+3+i*7.1; sd=1 if i%3 else -1; r=RAD[1]+sd*(RB-.10); c=pol(th,r,.35); put('poster',c,yaw(pol(th,RAD[1])-pol(th,r)),rs.uniform(.8,1.1),[i%4],'poster')
# 控台：演唱會散場後沒人關
cb=pol(231,60); d=-cb/np.linalg.norm(cb); put('console',cb,yaw(-d)+np.pi+.3,1.25); put('chair',cb-d*0+pol(231,1)*0+np.array([1.9,0,.4]),0,1.2,[],'chair')
for s in (-1,1): put('light',cb+tan(231)*s*3.2+[0,2.2,0],yaw(d),1.3)
key(1.1,pol(227.5,66.5,2.6),cb+[0,1.2,0],58,.03); key(1.2,pol(234,55,12),pol(248,50,22),64,.07)
# ---- 3 等化器城市
N=len(SC[2]['works'])
for i in range(N):
    th=at(A3,(i+.5)/N); sd=1 if i%2 else -1; big=isbig(i); sz=3.1 if big else 2.1; w=5.4 if big else 3.8; r=RAD[2]+sd*(6.6 if big else 5.4); c=pol(th,r); y=CY-1.1+.55+sz/2; put('tower',c,th*D,(w,CY-1.1,w),[i,CY-1.1,i/N,1],'own'); slot(2,i,(c[0],y,c[2]),pol(th,RAD[2])-c,sz,big,'top',tw=i); a=th-(6 if big else 4.6)/RAD[2]/D; key(1,pol(a,RAD[2]-sd*1.0,CY+.75),(c[0],y,c[2]),52 if not big else 56,.04*sd)
PP=np.array([[*pol(t,RAD[j])[[0,2]]] for j,A in enumerate((A1,A2,A3,A4)) for t in np.arange(A[0]-8,A[1]+8,2)]); own=np.array([np.array(q['p'])[[0,2]] for q in INST['tower']]); tw=[]
KEEP=[8.6,13.0,5.2,14.0]; zone_=np.concatenate([[j]*len(np.arange(A[0]-8,A[1]+8,2)) for j,A in enumerate((A1,A2,A3,A4))]); kd=np.array(KEEP)[zone_]
def free(x,z,w,ex=()):
    d=np.hypot(PP[:,0]-x,PP[:,1]-z)
    if (d<kd+w*.7).any() or np.hypot(x,z)<27+w or np.hypot(x-BS[0],z-BS[2])<34 or np.hypot(x-cb[0],z-cb[2])<9+w: return False
    return all(np.hypot(x-a,z-b)>(w+c)*.60+.5 for a,b,c in ex) and all(np.hypot(x-a,z-b)>w*.6+3.2 for a,b in own)
rt=np.random.RandomState(11)
for _ in range(9000):
    if len(tw)>=128: break
    r=rt.uniform(33,74) if len(tw)<62 else rt.uniform(92,172); th=rt.uniform(226,402) if r<90 else rt.uniform(130,430); w=rt.uniform(3.4,6.6) if r<90 else rt.uniform(6,12); x,_y,z=pol(th,r)
    if abs(r-57.6)<w*.6+1.6 or (r>90 and abs(r-118)<w*.6+2): continue # 讓出飛行車道
    if free(x,z,w,tw): tw.append((x,z,w)); h=rt.uniform(12,34) if r<90 else rt.uniform(30,86); put('tower',(x,0,z),th*D,(w,h,w),[-1,h,((th-226)/176)%1,0],'city')
HT=max((q for q in INST['tower'] if q['g']=='city'),key=lambda q:q['x'][1]); HT['x'][1]=96; HT['s'][1]=96; put('light',(HT['p'][0],99,HT['p'][2]),0,5,[],'search')
key(1.0,pol(394,46,CY+1),pol(404,36,8),62,.08); key(1.0,pol(402,37,9),pol(415,32,2),62,.05)
# ---- 4 琴槌森林
N=len(SC[3]['works'])
for i in range(N):
    th=at(A4,(i+.5)/N); sd=1 if i%2 else -1; big=isbig(i); sz=2.9 if big else 2.0; r=RAD[3]+sd*(5.0 if big else 4.3); c=pol(th,r); ps=1.5 if big else 1.05; y=1.0*ps+sz/2+.22; slot(3,i,(c[0],y,c[2]),pol(th,RAD[3])-c,sz,big,'still',ped=ps); a=th-(5.8 if big else 4.5)/RAD[3]/D; key(1,pol(a,RAD[3]-sd*1.0,1.75),(c[0],y-.05,c[2]),54 if not big else 58,.03*sd)
hm=[]; al=[np.array(q['p']) for q in slots if q['s']==3]
for r,n in ((41.6,3.9),(46.6,4.6),(22.6,4.0)):
    for th in np.arange(A4[0]-2,A4[1]+4,n/r/D):
        c=pol(th,r); t=tan(th); hd=c+t*11.7
        if r>43 and free(c[0],c[2],1) is None: continue
        if any(np.hypot(c[0]-a-0,c[2]-b)<w*.72+1.2 or np.hypot(hd[0]-a,hd[2]-b)<w*.72+1.6 for a,b,w in tw) : continue
        if any(np.hypot(c[0]-q['p'][0],c[2]-q['p'][2])<4.2 or np.hypot(hd[0]-q['p'][0],hd[2]-q['p'][2])<4.6 for q in INST['tower'][:12]): continue
        if r>43 and 100<th%360<230 : continue
        put('hammer',c,yaw(pol(th,1)),1,[round(th,2),r,len(hm)%8],'ham',np.stack([-pol(th,1)*-1,[0,1,0],np.cross(pol(th,1),[0,1,0])],1)); hm.append(hd)
for s in (-1,1):
    for th in np.arange(A4[0]+1,A4[1],10.): put('agraffe',pol(th,RAD[3]+s*2.5*0+s*9.4*0+s*6.9 if 0 else RAD[3]+s*7.6),yawx(tan(th)),(1,1,.62),[],'agr')
PN=pol(A4[0]+8.2,RAD[3]+3.4); put('piano',PN,yaw(pol(A4[0]+8.2,RAD[3]-2)-PN),1.15,[],'piano') if 0 else None
key(1.0,pol(640,28,2.2),pol(655,14,1.4),60,.05); key(1.0,pol(652,17.5,2.0),pol(690,4,1.6),62,.04)
# ---- 5 縮小的圈
for i in range(4): th=700+i*90; big=isbig(i); sz=2.9 if big else 2.2; ps=1.5 if big else 1.1; y=ps+sz/2+.22; c=pol(th,8.6); slot(4,i,(c[0],y,c[2]),-c,sz,big,'still',ped=ps); key(1.15,pol(th-62,3.5,1.8),(c[0],y,c[2]),56,.03)
put('spindle',(0,0,0),0,1)
for i in range(42):
    for _ in range(60):
        c=pol(rs.uniform(0,360),rs.uniform(10.8,21)); 
        if all(np.hypot(c[0]-q['p'][0],c[2]-q['p'][2])>.9 for q in INST.get('pack_',[])) and all(np.hypot(c[0]-pol(t,r)[0],c[2]-pol(t,r)[2])>2.2 for t,r in ((640,28),(646,22),(652,17.5),(662,12))) and all(np.hypot(c[0]-q['p'][0],c[2]-q['p'][2])>2.4 for q in slots): put('pack_',c,rs.uniform(0,6.28),rs.uniform(.95,1.25),[i],'pack'); break
key(1.1,pol(1036,5.5,4.5),pol(1080,60,16),64,.05); key(1.3,(-20,52,96),(0,12,0),62,.05); key(2.0,(60,210,560),(-20,150,0),52)
# 鋼琴放在森林入口路旁，蓋子鎖著
th=A4[0]-7.5; c=pol(th,RAD[3]-4.6); put('piano',c,yaw(pol(th,RAD[3])-c),1.1,[],'piano'); c=pol(A4[0]+20.5,RAD[3]+5.6); put('shelf',c,yaw(pol(A4[0]+20.5,RAD[3])-c),1.1,[],'shelf')
# 跑道兩側往後退的喇叭堆
for sd,r,n,a0,a1 in ((1,97,24,-34,100),(-1,66,17,-40,96)):
    for i in range(n): k=['cabB','cabC','cabA','cabB','horn'][(i*2+(sd>0))%5]; s=(rs.uniform(1.9,3.2) if sd>0 else rs.uniform(1.0,1.6)); put(k,(0,0,0),0,s,[sd,r,i/n,a0,a1],'run')
# ---- 山壁：喇叭圓錐的圓堆積。wall(z,y) → 位置與朝向
def wall(s,z,y): x=s*(330+46*np.sin(z/310+s)+y*.10); e=.5; dx=(330+46*np.sin((z+e)/310+s)-330-46*np.sin((z-e)/310+s))/(2*e); n=np.array([-1,.10,s*s*dx]); n=np.array([-s,.14*1,s*dx*s]); return np.array([x,y,z]),n/np.linalg.norm(n)
rw=np.random.RandomState(5); CONES=[]
for s,first in ((-1,[(-330,500,520),(520,300,250),(-1010,320,260)]),(1,[(210,360,340),(-520,440,400),(860,300,270),(-1180,280,240)])):
    L_=list(first)
    for R_ in (170,120,84,56,36,24):
        for _ in range({170:300,120:500,84:900,56:1600,36:2400,24:2600}[R_]):
            z,y=rw.uniform(-1450,1250),rw.uniform(R_*.75,1180 if R_>40 else 420); r=R_*rw.uniform(.85,1.12)
            if all(np.hypot(z-a,y-b)>(r+c)*1.03 for a,b,c in L_): L_.append((z,y,r))
            if len(L_)>190: break
    for z,y,r in L_: p,n=wall(s,z,y); CONES.append((p,n,r)); u=np.cross([0,1,0],n); u/=np.linalg.norm(u); put('giant',p,0,r,[r,rw.rand()],'wall',np.stack([u,np.cross(n,u),n],1))
print({k:len(q) for k,q in INST.items()},len(slots))
def cached(n,f):
    fn=f'/tmp/w2/{n}.pkl'
    if os.path.exists(fn) and n not in sys.argv: return pickle.load(open(fn,'rb'))
    print(n); m=f(); pickle.dump(m,open(fn,'wb')); return m
if __name__=='__main__':
    PR=pickle.load(open('/tmp/w2/props.pkl','rb')); ref=.62; GL=np.array(hexc('#b6ff1a'))*3.2
    if 'map' in sys.argv:
        im=[]; ms=[]
        for n,L_ in INST.items():
            for q in L_:
                if q['g'] in('wall','run'): continue
                g=PR[n]
                if len(g['F'])>3000: f2,v2,j=_simp(g['F'],g['V'],np.arange(len(g['V'])),900,.6); g=dict(V=v2,F=f2,N=g['N'][j],C=g['C'][j])
                R=ry(q['r']) if q['R'] is None else np.array(q['R']).reshape(3,3); s=np.array(q['s'])*np.ones(3); ms.append(dict(V=((g['V']*s)@R.T+q['p']).astype(F),N=(g['N']@R.T).astype(F),C=g['C'],F=g['F']))
        for q in slots: ms.append(xf(beam((0,0,0),[q['sz']*.42]*3,'#b6ff1a'),q['p']))
        for r in RAD: ms.append(ring(r-7.6,r+7.6,-1,0,'#8a9092'))
        m=join(ms); m['C']=np.maximum(m['C'],.1); from view import *; sheet([view(m,(0,330,.1),(0,0,0),50,1100,900,up=(0,0,-1)),view(m,(-90,130,210),(0,5,0),50,1100,900)],2,'/tmp/w2/map.png')
    # 道具：自身遮蔽＋燈條的綠光多次反彈
    white=lambda d: np.repeat(.55+.45*d[:,1:2],3,1).astype(F); gp=dict(V=np.array([[-90,0,-90],[-90,0,90],[90,0,-90],[90,0,90]],F),F=np.array([[0,1,2],[2,1,3]]),N=np.tile(v(0,1,0),(4,1)),C=np.full((4,3),.35,F))
    def bk(): 
        r={}
        for k in PR:
            g=dict(PR[k]); g['C']=np.maximum(g['C'],.03); m=join([dict(V=g['V'],F=g['F'],N=g['N'],C=g['C'])]+([gp] if k.replace('_lo','') in ('bldA','bldB','bldC','truck','booth','console','chair','piano','shelf','pack_','cabA','cabB','cabC','horn','car','agraffe','spindle') else [])); em=np.zeros((len(m['V']),3),F); em[:len(g['V'])]=g['G'][:,None]*GL; e,_=bake(m,white,(0,1,0),(0,0,0),(),rays=24 if FAST else 128,bounces=1 if FAST else 2,emi=em,ks=1); r[k]=smooth(PR[k],e[:len(g['V'])],1)
        return r
    E_=cached('pbake',bk); D_={}
    for k,g in PR.items():
        if k[-3:]=='_lo': continue
        D_[k]=pack(g,E_[k])
        if len(g['F'])>700 and k+'_lo' in PR and len(PR[k+'_lo']['F'])<.72*len(g['F']):
            l=PR[k+'_lo']; D_[k+'_lo']=pack(l,E_[k+'_lo'])
    save(OUT+'/geo.json',D_)
    # 地面光照圖：靜態道具在金屬地面上的遮蔽與綠光
    def fl():
        ms=[]; em=[]
        for n,L_ in INST.items():
            for q in L_:
                if q['g'] in ('wall','run','ham','search','chair') : continue
                g=PR[n]; 
                if len(g['F'])>3000: f2,v2,j=_simp(g['F'],g['V'],np.arange(len(g['V'])),1500,.3); g=dict(V=v2,F=f2,N=g['N'][j],C=g['C'][j],G=g['G'][j])
                R=ry(q['r']) if q['R'] is None else np.array(q['R']).reshape(3,3); s=np.array(q['s'])*np.ones(3); m=dict(V=((g['V']*s)@R.T+q['p']).astype(F),N=(g['N']@R.T).astype(F),C=np.maximum(g['C'],.03),F=g['F']); ms.append(m); em.append(g['G'][:,None]*GL)
        for q in slots:
            if q.get('ped'): g=PR['plinth']; ms.append(xf(dict(V=g['V'],F=g['F'],N=g['N'],C=g['C']),(q['p'][0],0,q['p'][2]),None,q['ped'])); em.append(g['G'][:,None]*GL)
        n=768 if not FAST else 384; H=108.; a=(np.arange(n)+.5)/n*2*H-H; X,Z=np.meshgrid(a,a); P=np.stack([X,0*X+.02,Z],-1).reshape(-1,3).astype(F); i=np.arange(n*n).reshape(n,n); A,B,C_,D2=[x.ravel() for x in (i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:])]; g=dict(V=P,F=np.concatenate([np.stack([A,C_,B],1),np.stack([B,C_,D2],1)]).astype(np.int32),N=np.tile(v(0,1,0),(n*n,1)),C=np.full((n*n,3),.3,F)); m=join([g]+ms); e,_=bake(m,white,(0,1,0),(0,0,0),(),rays=20 if FAST else 72,bounces=1,emi=np.concatenate([np.zeros((n*n,3),F)]+em).astype(F),ks=1); return e[:n*n].reshape(n,n,3)
    e=cached('floor',fl); print('地面',e.min(),e.max()); Image.fromarray((np.sqrt((e/1.6).clip(0,1))*255).astype('u1')).save(OUT+'/floor.jpg',quality=90)
    kk=np.array([k[0] for k in keys]); U0=kk/kk[-1]; json.dump(dict(slots=slots,inst=INST,keys=[[round(float(u),5)]+[round(float(x),3) for x in k[1:]] for u,k in zip(U0,keys)],rad=RAD,ty=TY,ref=ref),open(OUT+'/layout.json','w'),separators=(',',':')); print(os.path.getsize(OUT+'/layout.json')//1000,'KB',len(slots),'件')
