"""配置八塊印版、採石場階地、鏡頭與作品 → site/worlds/w03/geo-*.json、layout.json"""
from lib import *
import pickle,sys
OUT=os.path.dirname(os.path.abspath(__file__))+'/../../../site/worlds/w03/'; P=pickle.load(open('/tmp/w3/props.pkl','rb')); rs=np.random.RandomState(5)
PT=62; PL=[(0,0),(1,0),(1,-1),(2,-1),(2,-2),(1,-2),(1,-3),(0,-3)]; C=[(x*PT,6*i,z*PT) for i,(x,z) in enumerate(PL)]
PATH=[[(-30,8),(30,8)],[(-30,8),(8,8),(8,-30)],[(8,30),(8,-18),(30,-18)],[(-30,-18),(8,-18),(8,-30)],[(8,30),(8,8),(-30,8)],[(30,8),(-8,8),(-8,-30)],[(-8,30),(-8,8),(-30,8)],[(30,8),(-17,8)]]
SL=[[(-24,1.5),(-19,15),(-13.5,1.5),(-8.5,15),(-3,1.5),(2,15),(7.5,1.5),(12.5,15),(18,1.5),(23,15)],
 [(-25,15),(-18,1.5),(-14.5,15),(-7.5,1.5),(-4,15),(18,20),(15,10),(15,-1),(15,-12),(15,-23)],
 [(13,24),(2.5,19),(13,13),(2.5,8.5),(13,2),(2.5,-2),(2.5,-12.5),(14.5,-24.5),(21,-12),(24.5,-24.5)],
 [(-25,-10.5),(-19,3.5),(-14,-10.5),(-8,3.5),(-3,-10.5),(3,3.5),(8,-10.5),(14,3.5),(19,-10.5)],
 [(19,24),(21,12),(24,-1),(24,-13),(-2,20),(-12,20),(-22,20),(-27,-3),(-27,-15)],
 [(25,15),(14,15),(3,15),(-8,15.5),(26,1.5),(1,1.5),(-15,4),(-15,-7),(-15,-18)],
 [(-1.5,26),(-15,26),(-1.5,15.5),(-15.5,16),(0,4),(-11,1),(-21,1),(-26,15)],
 [(24,1),(27,15.5),(13,1),(17,15.5),(2,1),(7,15.5),(-3,15.5),(-9,1),(-13,15.5),(-20,0),(-24,14)]]
sc=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../../../docs/worlds/scenes.json')); w3=[s for s in sc['scenes'] if s['world']==3]
A8,B8=-45*D,45*D; slots=[]
for i,s in enumerate(w3):
    ids=s['works']; assert len(ids)==len(SL[i]),(i,len(ids),len(SL[i]))
    for id_,(x,z) in zip(ids,SL[i]): a=A8 if i<4 else B8; e=22*D; slots.append(dict(id=id_,s=i,p=[round(C[i][0]+x,2),C[i][1]+4.0,round(C[i][2]+z,2)],n=[round(np.sin(a)*np.cos(e),4),round(np.sin(e),4),round(np.cos(a)*np.cos(e),4)],sz=4.6))
assert len(slots)==76 and len({q['id'] for q in slots})==76
# ---- 靜態配置：名稱 → [版, x, y, z, 轉角, sx, sy, sz, 影子落在的高度]
I={}
def put(k,pl,x,y,z,r=0,s=1,y0=None): s=s if hasattr(s,'__len__') else (s,)*3; I.setdefault(k,[]).append([pl,round(x,3),round(y,3),round(z,3),round(r,4),*[round(float(q),3) for q in s],round(y if y0 is None else y0,3)])
for i in range(8):
    put('bed',i,0,0,0); put('chase',i,0,0,0); put(f'tt{i}',i,-27.5 if i not in (2,6) else -27.5,.03,24.5 if i not in (6,) else 24.5,0,.62 if i in (2,4,6) else .8)
    for x in (-26.8,26.8):
        for z in (-26.8,26.8): put('reg',i,x,.03,z,0,.8)
# 階梯：依路線方向放在低的那塊版的邊緣
for i in range(7):
    a,b=np.array(PATH[i][-2],float),np.array(PATH[i][-1],float); d=(b-a)/np.linalg.norm(b-a); p=b-d*8.6; r=np.arctan2(-d[0],-d[1]); put('stair',i,p[0],0,p[1],r)
# 3-01
for k in range(26): a=rs.rand()*6.28; q=abs(rs.normal())*3; put(f'so{k%14}',0,24+np.cos(a)*q*.8,.02+max(0,1.6-q*.5)*rs.rand(),22+np.sin(a)*q*.6,rs.rand()*6.28,rs.uniform(1.2,1.9))
put('shelf',0,-27,0,-6,.5,1.6); put('ladder',0,-14,0,-8.6,0,1.5); put('stool',0,-11,0,-8,0,1.6); put('cabinet',0,26.5,0,-9,-.3,1.8); put('lamp',0,26.5,2.84,-9,0,1.3,2.84)
# 3-02
put('t_top',1,-13,0,-14,0,.80); put('t_ruler',1,-13,0,-14,0,.80); put('stool',1,1.4,0,-26,0,1.7); put('cabinet',1,26,0,-27,-.4,1.8); put('shelf',1,22,0,-28,0,1.6)
EX=[] # [名稱, 組好的位置, 縮放, 轉角, 拆開的位移]
def grp(ks,c,s,r,off):
    for k,o in zip(ks,off): EX.append([k,[c[0],1.28,c[1]],s,r,[round(v,2) for v in o]])
grp(['r_back','r_board','r_batt','r_cone','r_body','r_dial','r_face','r_knob','r_knob2','r_ant'],(-20,-9),.86,.35,[(-3,0,-7),(-1.5,2,-4),(-7,.5,-3),(1,7,-1),(0,1,0),(6,1.6,3),(0,0,5),(5,0,7.5),(1.5,0,8.6),(3,7,0)])
grp(['c_seat','c_back','c_legs','c_x','c_spine','c_screw'],(-10,-19),1.05,-.5,[(0,6,0),(0,8,-1),(0,0,0),(0,2.2,0),(0,4,-2),(0,9.5,0)])
grp(['l_base','l_arm1','l_arm2','l_joint','l_spring','l_shade','l_bulb'],(-2.5,-10),.9,.3,[(0,0,0),(-1,2.2,0),(1.5,3.2,0),(-3.4,3.6,1.6),(-4.4,.8,2.6),(4.6,3.4,0),(4.6,.4,2.0)])
grp(['k_case','k_face','k_gear','k_h1','k_h2','k_glass'],(-24,-19.5),1.0,.2,[(0,0,0),(0,3.4,0),(0,1.6,0),(0,4.8,0),(0,5.7,0),(0,7.2,0)])
# 3-03
for k in range(6): put(f'pn{k}',2,18.5,0,25-k*6.1,-np.pi/2)
for k in range(3): put(f'pn{6+k}',2,14-0+k*6.6-3,0,-28.2,0,(1,.72,1))
I['pn_flat']=[[2,-6.0,.3,25-k*6.1,0,k] for k in range(8)]
put('heap',2,24,0,3,0,1.2); put('broom',2,26.4,0,.5,.6,1.3); put('ladder',2,-24,0,-24,.4,1.2); put('shelf',2,-26,0,-20,.6,1.5)
# 3-04
M=(-13,-24.6); 
for k in ('m_frame','m_mag'): put(k,3,M[0],0,M[1],0,.86)
put('m_key',3,-26.6,0,-25,.2,1.0); put('stool',3,-25.8,0,-22.6,0,2); put('galley',3,25,1.6,-26,.2,.9); put('cabinet',3,25,0,-26,.2,(2.7,1.02,1.9)); put('conv',3,-2,0,-4.2,0,(1.35,1,1)); put('conv',3,-2,0,10,0,(1.35,1,1)); put('lamp',3,27.2,1.6,-26.4,0,1.2,1.6)
put('ink',3,20,0,-26,0,1.6); put('ink',3,21.8,0,-24.4,0,1.3); put('brayer',3,17.6,0,-24.6,.7,1.6)
# 3-05
put('ladder',4,27,0,24,.3,1.1)
# 3-06
put('g_stage',5,13,0,-12.5); put('g_pros',5,12.4,0,-28,0,.92); put('g_rail',5,-23.5,0,-14,np.pi/2,(.9,1,1)); put('stool',5,-24.5,0,-24.5,0,1.8); put('ladder',5,-27.5,0,-27,.2,1.4)
# 3-07
put('b_press',6,17,0,-20,0,1.15); put('b_sig',6,3,0,-24,.1,1.1); put('b_sig',6,3.4,1.58,-24,.35,1.0,1.58); put('b_sig',6,25,0,22,-.2,1.0); put('cabinet',6,-27,0,-26.6,.3,1.8); put('shelf',6,-22,0,-27.4,0,1.7); put('lamp',6,-27,2.84,-26.6,1,1.2,2.84); put('b_sig',6,-14,0,-21,-.15,1.2)
# 3-08
put('a_wall',7,0,0,-26); put('ladder',7,-27.4,0,-16,.2,2.2); put('cabinet',7,27,0,-14,-.2,1.8); put('galley',7,24.6,.02,-21,.3,.8)
# ---- 採石場：20 公尺見方的字塊，越往北越高，南側往下挖
T=[]; occ=[(c[0],c[2]) for c in C]
def base(x,z):
    h=-.232*z*1.0-15; h+=max(0,-z-222)*.62+max(0,x-160)*.30+max(0,-48-x)*.30; h-=max(0,z-34)*.25; return h
for ix in range(-14,24):
    for iz in range(-27,12):
        x,z=ix*20.7+10,iz*20.7+10; dd=min(max(abs(x-a),abs(z-b)) for a,b in occ)
        if dd<40.5: continue
        r=rs.rand(); s=1; h=base(x,z)+round(rs.normal()*1.1)*4
        near=min(dd-40,60)/60; h=min(h,min((c[1]+max(0,(max(abs(x-c[0]),abs(z-c[2]))-40))*.42-7) for c in C if max(abs(x-c[0]),abs(z-c[2]))<130) if dd<130 else 1e9)
        k=rs.randint(14) if r<.62 else -1; T.append([k,round(x,1),round(h,1),round(z,1),int(rs.randint(4)),round(rs.rand(),3)])
GI=[] # 放大的巨型字塊：山壁上的地標
for k,x,z,s in ((5,-10,-330,58),(12,70,-352,72),(0,150,-335,60),(3,228,-300,64),(9,-95,-270,56),(6,250,-190,58)): GI.append([k,x,round(base(x,z)-6,1),z,0,s]); T=[t for t in T if max(abs(t[1]-x),abs(t[3]-z))>s*.5+9]
# ---- 鏡頭：長焦、俯角 33 度，方位每次轉 90 度
FV=18; tn=np.tan(FV/2*D); el=33*D
def cam(tx,ty,tz,H,a,e=el): d=H/2/tn; return [round(v,2) for v in (tx+np.sin(a)*np.cos(e)*d,ty+np.sin(e)*d,tz+np.cos(a)*np.cos(e)*d,tx,ty,tz)]+[FV,0]
K=[]; L_=0; seq=[]
for i in range(8):
    pts=np.array(PATH[i],float); seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); tot=seg.sum()
    for t in np.linspace(0,1,8)[(0 if i==0 else 1):]:
        d=t*tot; j=0
        while j<len(seg)-1 and d>seg[j]: d-=seg[j]; j+=1
        p=pts[j]+(pts[j+1]-pts[j])*d/seg[j]; seq.append((i,t,p,L_+t*tot))
    L_+=tot
for (i,t,p,l) in seq:
    e_=min(t,1-t)*2; w=.55*np.clip(e_*2,0,1); fx={0:(0,3),1:(-3,-2),2:(6,0),3:(-2,-8),4:(-2,-2),5:(3,-3),6:(-4,2),7:(0,-6)}[i]; q=p*(1-w)+np.array(fx)*w; H=52-9*np.clip(e_*2.2,0,1)+{1:2,3:5,5:4,7:14}.get(i,0)*np.clip(e_*2,0,1); ts=np.clip((t-.12)/.5,0,1) if i==4 else (0 if i<4 else 1); ts=ts*ts*(3-2*ts); a=A8+(B8-A8)*ts; ty=C[i][1]+3+{0:3,3:4,5:3,7:10}.get(i,0)*np.clip(e_*2,0,1)
    K.append([l/L_,*cam(C[i][0]+q[0],ty,C[i][2]+q[1],H,a)])
u0,u1=.075,.955; keys=[[0,*cam(75,20,-95,250,A8)],[.035,*cam(50,12,-60,150,A8)]]+[[round(u0+(u1-u0)*k[0],5),*k[1:]] for k in K]+[[1,*cam(62,30,-120,235,B8)]]
# 紅線：貫穿八塊版
RL=[]
for i in range(8):
    pts=np.array(PATH[i],float); d=(pts[-1]-pts[-2])/np.linalg.norm(pts[-1]-pts[-2])
    RL+=[[C[i][0]+x,C[i][1]+.10,C[i][2]+z] for x,z in pts[:-1]]
    if i<7: e=pts[-1]-d*8.4; RL+=[[C[i][0]+e[0],C[i][1]+.10,C[i][2]+e[1]],[C[i][0]+pts[-1][0],C[i][1]+6.35,C[i][2]+pts[-1][1]]]
    else: RL.append([C[i][0]+pts[-1][0],C[i][1]+.1,C[i][2]+pts[-1][1]])
L=dict(slots=slots,keys=keys,plates=C,inst=I,ex=EX,terra=T,giant=GI,red=[[round(float(v),2) for v in p] for p in RL],alpha=json.load(open('/tmp/w3/alpha.json')),path=PATH,machine=M)
json.dump(L,open(OUT+'layout.json','w'),separators=(',',':'),ensure_ascii=False)
if 'cam' not in sys.argv:
    G={k:pack(m,l) for k,(m,l) in P.items()}; ks=sorted(G); a={k:G[k] for k in ks if k[:2] in ('so','gl','sl','tt','pw','pn')}; b={k:v for k,v in G.items() if k not in a}
    for n,g in (('a',a),('b',b)): json.dump(g,open(OUT+f'geo-{n}.json','w'),separators=(',',':'))
print({f:os.path.getsize(OUT+f)//1024 for f in os.listdir(OUT)},len(T),'塊',len(keys),'鍵')
