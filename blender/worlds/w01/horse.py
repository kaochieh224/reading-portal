"""巨構：擱淺的搖搖木馬。外形、腹腔、後腿豎井、脖子通道一次挖好"""
from lib import *
CORAL,PALE,CREAM,MINT,DEEP,GOLD='#f07f72','#f9c1b4','#fff1e3','#8fd6bf','#3e8e7e','#f2c46b'
NA,NB=np.array([98,226,0.]),np.array([166,346,0.]) # 脖子通道軸線
HIP,FOOT=np.array([-88,152,34.]),np.array([-127,34,62.]) # 入口後腿的豎井
def parts():
    body=U(cap((-76,196,0),(78,200,0),67),ell((-86,200,0),(66,70,69)),ell((88,204,0),(62,68,66)),k=20)
    neck=cap((92,222,0),(170,352,0),50,33); head=U(ell((180,374,0),(38,37,31)),cap((190,368,0),(243,331,0),29,20),ell((246,328,0),(21,19,21)),k=16)
    ear=lambda s: S(cap((166,398,s*17),(158,432,s*24),11,4),cap((174,400,s*17),(165,430,s*25),7,1.5),2)
    leg=lambda x,z: U(cap((x*.70,160,z*.62),(x*.90,92,z*.88),31,19),cap((x*.90,92,z*.88),(x,30,z),18,15),k=10)
    P=[(U(body,neck,head,ear(1),ear(-1),k=14),CORAL)]
    for x in (-127,127):
        for z in (-62,62): P.append((leg(x,z),CORAL,14)); P.append((cyl((x,14,z),(x,42,z),24,6,18),CREAM,2))
    P.append((U(ell((247,327,0),(23,20.5,22.5)),k=0),PALE,3))
    for s in (1,-1): # 眼睛、鼻孔、嘴角、轡頭扣
        P+= [(ell((196,381,s*28),(8,9,4.5)),'#2b2320',1.5),(sph((199,385,s*31.5),2.2),CREAM,.6),(tor((196,381,s*27.5),(.1,.1,s),9.5,1.8),PALE,1.5)]
    P.append((I(tor((222,346,0),(.82,-.57,0),25.5,4.2),lambda p: p[...,0]*0-1),MINT,1.5)); P.append((T(tor((0,0,0),(1,0,0),35.5,3.6),(186,371,0),rz(-.25)),MINT,1.5))
    for s in (1,-1): P.append((sph((226,351,s*25),6),GOLD,1)); P.append((cap((226,351,s*26),(150,300,s*42),2.6),MINT,1)); P.append((cap((150,300,s*42),(62,262,s*30),2.6),MINT,1))
    rs=np.random.RandomState(5) # 鬃毛：一條條搓好的黏土
    for i in range(17):
        t=i/16; a=np.array([184,410,0])*(t)+np.array([78,268,0])*(1-t); a[0]-=14*np.sin(t*3.1); s=1 if i%2 else -1; w=rs.rand()
        P.append((path(curve([a+[6,-6,0],a+[-9,6,s*5],a+[-17,-10-6*w,s*15],a+[-11,-30-12*w,s*(24+4*w)]],4),np.linspace(8.5,4,13)),CREAM,3))
    for i in range(4): P.append((path(curve([(188,406,i*5-8),(203,408,i*7-10),(214,395,i*8-12)],4),np.linspace(6.5,3.2,9)),CREAM,3))
    for i in range(9): a=i*.7; P.append((path(curve([(-146,214,0),(-172,226+3*np.sin(a),5*np.cos(a)),(-196,196+8*np.sin(a*1.7),14*np.cos(a)),(-203+7*np.sin(a),142,17*np.cos(a)),(-188+10*np.sin(a),100+14*np.cos(a*2),13*np.cos(a))],5),np.linspace(9,3.5,21)),CREAM,3))
    sad=S(I(U(cap((-24,197,0),(34,199,0),73.5)),box((4,262,0),(37,46,74),9)),cap((-60,196,0),(80,199,0),66.5)); P.append((sad,MINT,1.5)); P.append((I(S(cap((-60,196,0),(80,199,0),76),cap((-60,196,0),(80,199,0),66)),U(box((-33,262,0),(4,48,80),2),box((41,262,0),(4,48,80),2),k=1)),GOLD,1)); P.append((U(cap((-26,272,-16),(-26,272,16),9),cap((34,268,0),(38,284,0),7,5),sph((38,287,0),7),k=5),DEEP,3))
    rk=lambda z: I(I(tor((0,520,z),(0,0,1),507,9.5),box((0,30,z),(212,60,12),3)),lambda p: np.abs(p[...,2]-z)-7.5)
    for z in (-62,62): P.append((rk(z),DEEP,2)); P+= [(sph((x,520-np.sqrt(507**2-x*x),z),14),GOLD,3) for x in (-206,206)]
    for x in (-160,-54,54,160): y=520-np.sqrt(507**2-x*x); P.append((cap((x,y+2,-62),(x,y+2,62),7),GOLD,2))
    return P
def cut():
    cav=U(cap((-74,196,0),(76,199,0),56),k=0); open_=box((0,196,60),(66,33,40),16)
    neck=cap(NA-(NB-NA)*.12,NB,21,20); ex=NA+(NB-NA)*.93; skull=cap(ex,ex+[8,8,62],9.5); top=cap(NB,(172,362,0),18,15)
    shaft=cap(HIP+(HIP-FOOT)*.12,FOOT,9.5); door=box((-127,31.5,84),(5,9,24),4.9)
    win=[]
    for x,y,r in [(-104,216,7),(-120,190,5.5),(-94,176,4.5),(92,176,5),(104,206,7),(82,226,4.5),(-82,232,4.5)]: win.append(cyl((x,y,0),(x+(x>0)*14-(x<0)*14,y,90),r)) # 正面圓窗
    for x,y,r in [(-90,205,8),(-50,210,8),(-10,212,8),(30,212,8),(70,208,8),(-70,178,5),(10,180,5),(56,180,5)]: win.append(cyl((x,y,0),(x*1.05,y+4,-90),r))
    for t in (.2,.38,.56,.74): c=NA+(NB-NA)*t; win.append(cyl(c,c+[14,-8,52],4.2)); win.append(cyl(c+(NB-NA)*.07,c+(NB-NA)*.07+[14,-8,-52],4.2))
    c=U(cav,open_,neck,k=6); return c,U(shaft,door,skull,top,*win),[(cav,3),(open_,3),(neck,3),(shaft,1.2),(door,1),(skull,1.5),(top,1)]+[(w,1) for w in win]
def build():
    a,b,cuts=cut(); P=parts()
    P.append((I(S(cap((-76,196,0),(78,200,0),69.6),cap((-76,196,0),(78,200,0),62)),I(S(box((0,196,60),(70.5,37.5,60),19),box((0,196,60),(66,33,70),16)),lambda p:-p[...,2]+20)),GOLD,1.5)) # 開口的收邊
    m=mesh(P,(-222,0,-86),(276,440,86),1.15,130000,amp=.55,freq=.11,cuts=cuts)
    # 內壁換成奶白，讓光在腹腔裡彈
    V=m['V']; ins=(a(V)<1.2)|(b(V)<.9); m['C'][ins]=hexc('#f6cdbb'); deep=ins&(V[:,1]<176)&(np.abs(V[:,0])<130); m['C'][deep]=hexc('#7cc3ad'); return m
if __name__=='__main__':
    import pickle; m=build(); pickle.dump(m,open('/tmp/w1/horse.pkl','wb'))
