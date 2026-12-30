"""入口第三版：粗獷主義金字塔。整座由清水混凝土巨塊層層疊出，正面量體忽進忽退；中央一道裂縫從簷口貫穿到頂，入口上方懸著一塊巨大的懸臂簷，底面是深格梁。"""
import math,random,bpy,bmesh
from mathutils import Vector,Matrix,noise
import geo
from geo import box,plate,finish,bm_mesh
from models2 import F,chev,off,arch,stele
import models4
from models4 import shelf,rose
from models3 import V,tube,xf,cyl
_p,_b=plate,box
def plate(n,o,h,f,a,b,m,bevel=0,seg=1): return _p(n,o,h,f,a,b,m,bevel,1)     # 混凝土一律平切角，不要圓潤
def box(n,x0,x1,y0,y1,z0,z1,m,bevel=.012,seg=1): return _b(n,x0,x1,y0,y1,z0,z1,m,bevel,1)
pi=math.pi; geo.MATS.update({'conc':(.34,.325,.31),'sand':(.36,.26,.18),'iron':(.09,.085,.09)})
T0=(5.5,8.2); TH=[9.5,8.6,8.2,7.4,6.8,6.0,5.2,4.6]; ZT=[sum(TH[:i]) for i in range(len(TH)+1)]; TOP=ZT[-1]   # 1 單位約 6 公尺：塔身 340 公尺，門洞 49 公尺
hw=lambda z:52*(1-z/64)                      # 塔身半寬
pt=lambda z:max(0,11.4*(1-z/16.9))           # 門洞框外緣半寬
yf=lambda z:z*.30                            # 整體後傾
YZ=lambda x:((0,1,0),(0,0,1),(1,0,0),(x,0,0))
def slab(name,x0,x1,prof,m='conc',bev=.07,seg=2): return plate(name,prof,[],YZ((x0+x1)/2),-(x1-x0)/2,(x1-x0)/2,m,bev,seg)   # 側面輪廓沿 x 擠出
def lit(x,y,z,w,h): box('w',x-w/2,x+w/2,y-.012,y+.05,z-h/2,z+h/2,'lamp',0)
def bay(s,x0,x1,z0,z1,d,i,rnd):
    """一格牆：底厚頂薄的斜牆＋頂部深縫；縫裡與牆面是指甲大小的窗"""
    xa,xb=sorted((s*x0,s*x1)); g=.03; y0=yf(z0)+d; b=(z1-z0)*.20; h=z1-z0; bk=13 if z1<17 else 13+yf(z0)*.8; slot=.85+.25*rnd.random()
    slab('blk',xa+g,xb-g,[(y0,z0+g),(y0+b*(h-slot)/h,z1-slot),(bk,z1-slot),(bk,z0+g)]); ys=y0+b+1.35
    slab('rec',xa+g,xb-g,[(ys,z1-slot-.01),(ys,z1+.01),(bk,z1+.01),(bk,z1-slot-.01)],bev=0); cap=y0+b*.8-.55*(rnd.random()<.6)
    slab('cap',xa+g*2,xb-g*2,[(cap,z1-.34),(cap,z1-g),(bk,z1-g),(bk,z1-.34)],bev=.05)
    n=int((xb-xa)/.55)
    for q in range(n):
        if rnd.random()<.42: lit(xa+.35+q*.55,ys,z1-slot+.26,.16,.30)
    wy=lambda z:y0+b*(z-z0)/h
    if xb-xa>4 and rnd.random()<.75:   # 牆面窗帶：直向深溝，裡面零星亮燈
        cx=rnd.uniform(xa+1.4,xb-1.4); c=rnd.choice((3,4,6)); zz0,zz1=z0+h*.18,z1-slot-h*rnd.uniform(.12,.4)
        for q in range(c):
            x=cx+(q-(c-1)/2)*.42
            slab('mul',x-.29,x-.13,[(wy(zz0)-.42,zz0),(wy(zz1)-.42,zz1),(wy(zz1)+.1,zz1+.25),(wy(zz0)+.1,zz0-.5)],bev=.02,seg=1)
            zz=zz0+.2
            while zz<zz1-.3:
                if rnd.random()<.30: lit(x,wy(zz)-.02,zz,.10,.26)
                zz+=.52
    if xb-xa>5 and rnd.random()<.5:    # 突出的觀景箱
        w_=rnd.uniform(2.2,3.6); cx=rnd.uniform(xa+w_/2+.4,xb-w_/2-.4); zc=z0+h*rnd.uniform(.35,.6); yy=wy(zc)
        slab('pod',cx-w_/2,cx+w_/2,[(yy-2.6,zc+.5),(yy-2.6,zc+1.9),(yy+.5,zc+2.1),(yy+.5,zc-1.5)],bev=.06)
        for q in range(int(w_/.32)-1):
            if rnd.random()<.6: lit(cx-w_/2+.4+q*.32,yy-2.6,zc+1.25,.14,.34)
def fin(x,w_,z0,z1,d,over,bk=13):      # 扶壁：從底到頂越來越薄的直板
    slab('fin',x-w_/2,x+w_/2,[(yf(z0)+d-1.6,z0),(yf(z0)+d-1.2,z0+(z1-z0)*.35),(yf(z1)+d-.2,z1+over),(yf(z1)+d+2.2,z1+over+.5),(bk,z1+over),(bk,z0)],bev=.08)
def buttress(x,w_,y0,ztop,ytop):       # 飛扶壁：一整片斜板，挖出尖拱
    a=[(y0,-.6),(y0,4.6),(y0+1.8,6.2),(ytop,ztop),(ytop+3,ztop),(ytop+3,ztop-4.4),(y0+6.6,5.0),(y0+4.6,2.6),(y0+4.6,-.6)]
    plate('fly',a,[],YZ(x),-w_/2,w_/2,'conc',.10,2)
    for k in range(3): t=(k+.6)/3.2; yy=y0+4.6+(ytop-y0-4.6)*t; zz=4.4+(ztop-7.4)*t; box('tie',x-w_*.72,x+w_*.72,yy-.35,yy+.35,zz+.9,zz+2.0,'conc',.05)
def stair(x0,x1,y0,z0,z1,n):           # 一般人的樓梯，在這個尺度裡只是一道細紋
    for i in range(n): box('st',x0,x1,y0+i*.075,y0+n*.075+.3,z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n,'conc',0)
def gate():
    rnd=random.Random(17); random.seed(41); Z1=ZT
    for i in range(len(TH)):
        z0,z1=Z1[i],Z1[i+1]; W=hw(z0)
        for s in(-1,1):
            x=max(pt(z0)-1.2,.55) if i<2 else .55
            if i==1: x=max(x,3.2)
            k=0
            while x<W-.5:
                wd=rnd.choice((5.5,7.5,9.5,12)) if i<5 else rnd.choice((4,5.5,7)); x1=min(W,x+wd)
                if W-x1<3: x1=W
                d=(0,-2.4,1.2,-1.0,-3.2)[(k*2+i+(s>0))%5]*(.7 if i>4 else 1); 
                if i in(1,2) and x<9.4: d=max(d,1.0)
                if x>W*.8: d=max(d,0)
                bay(s,x,x1,z0,z1,d,i,rnd)
                if k and rnd.random()<.8: fin(s*x,rnd.choice((.9,1.2,1.7)),z0,z1,d-.4,rnd.uniform(.8,3.4) if i>1 else rnd.uniform(.4,1.4),13+yf(z0)*.8)
                x=x1; k+=1
    # 塔尖：兩片錯開的巨板，中間裂縫從簷口貫穿到頂
    slab('ap1',-3.4,-.55,[(yf(38)-3.6,22),(yf(50)-1.5,60),(yf(50)+1.5,72),(yf(50)+7,72),(yf(50)+9,38),(12,22)],bev=.12)
    slab('ap2',.55,4.2,[(yf(38)-1.8,22),(yf(50)+.6,56),(yf(50)+3.0,63.5),(yf(50)+8,63.5),(yf(50)+9,38),(12,22)],bev=.12)
    slab('ap3',4.5,6.4,[(yf(38)-.6,22),(yf(44)+2.0,48),(yf(44)+7,48),(12,22)],bev=.1); slab('ap4',-6.0,-3.7,[(yf(38)-1.4,22),(yf(44)+1.4,52),(yf(44)+7,52),(12,22)],bev=.1)
    slab('crk',-.40,.40,[(yf(22)+3.4,20),(yf(58)+1.6,58),(yf(58)+1.9,58),(yf(22)+3.7,20)],'lamp',0); slab('crb',-.8,.8,[(yf(22)+3.8,14),(yf(58)+2.0,60),(yf(58)+6,60),(13,14)],bev=0)
    # 懸臂簷：底面斜收，挖出深格梁
    prof=[(-8.6,16.6),(-8.6,22.8),(11,22.8),(11,14.2),(2.6,14.2),(-3.6,15.7)]
    for s in(-1,1): plate('brow',prof,[],YZ(0),*(sorted((s*.5,s*10.4))),'conc',.12,2)
    slab('brs',-.6,.6,[(1.5,14.3),(1.5,22.4),(10.8,22.4),(10.8,14.3)],bev=0)
    for q in range(11):
        cx=-9.5+q*1.9
        if abs(cx)>.3: plate('rib',[(-8.3,16.65),(-3.6,15.75),(2.6,14.25),(2.6,13.4),(-3.6,14.7),(-8.3,15.6)],[],YZ(cx),-.17,.17,'conc',.03,1)
    for y,z in((-8.0,16.0),(-5.6,15.5),(-3.0,14.95),(-.6,14.3),(1.6,13.8)): box('rbx',-10.3,10.3,y-.16,y+.16,z-.42,z+.55,'conc',.03,1)
    for q in range(34):
        if abs(q-16.5)>1.2 and rnd.random()<.6: lit(-9.9+q*.6,-8.6,21.6,.14,.34)
    # 門洞：五道厚重的人字框，一道比一道深
    e=[0,.95,1.9,2.95,4.05,5.6]; y=[8.2,6.0,3.7,1.3,-1.6]
    for k in range(5):
        a,b=off(T0,e[k+1]),off(T0,e[k]); g=.03
        for s in(-1,1):
            nseg=4+k//2
            for q in range(nseg):   # 每道框分段澆置，留施工縫
                t0,t1=q/nseg,(q+1)/nseg; L=lambda p,t:(s*p[0]*(1-t),p[1]*t); u=g/a[1]*(1 if q else 0); vv=g/a[1]*(1 if q<nseg-1 else 0)
                P=[L(a,t0+u),L(b,t0+u),L(b,t1-vv),L(a,t1-vv)]; P=P if s<0 else P[::-1]; plate('fr',P,[],F,y[k]+random.uniform(-.03,.03),13.0,'conc',.06,2)
        if k==3: plate(f'ln{k}',chev(off(b,.05),off(b,-.012)),[],F,y[k]+1.25,y[k]+1.42,'lamp',0)
        for s in(-1,1):   # 框緣的壁燈：一盞燈比一層樓高
            for q in range(1,6): t=q/6.5; lit(s*(off(T0,e[k]+.45)[0]*(1-t)),y[k]-.04,off(T0,e[k]+.45)[1]*t,.07,.20)
    for s in(-1,1):
        buttress(s*15.5,2.2,-17,26,6.0); buttress(s*27,2.6,-20,24,5.4); buttress(s*39,2.6,-17,15.5,3.0)
        box('bas',min(s*7,s*54),max(s*7,s*54),-5.5,12,-.8,.9,'conc',.10); box('bas2',min(s*11.5,s*56),max(s*11.5,s*56),-9.5,12,-.8,.35,'conc',.10)
        stair(min(s*12.4,s*13.6),max(s*12.4,s*13.6),-10.6,0,.35,8); stair(min(s*18.6,s*20.2),max(s*18.6,s*20.2),-6.4,.35,.9,12)
        for q in range(9): x=s*(12.6+q*4.6); box('door',x-.13,x+.13,-5.53,-5.4,.35,.35+.36,'lamp',0) if q%2==0 else None
        for q in range(20): x=s*(12+q*2.1); box('post',x-.035,x+.035,-9.3,-9.23,.35,.95,'iron',0); lit(x,-9.32,.98,.08,.08)
        for q in range(3):  # 鋼索：從塔身拉到沙地的錨座
            x=s*(20+q*7.5); xt=s*(6+q*7); zt=44-q*8; yt=yf(zt)-1.0; A=(x,-27+q*2.5,.6); tube('cab',[tuple(A[c]+((xt,yt,zt)[c]-A[c])*t-(3.2*math.sin(pi*t) if c==2 else 0) for c in range(3)) for t in [k/14 for k in range(15)]],.075,'iron',6); box('anc',x-1.1,x+1.1,A[1]-1.3,A[1]+1.0,-.6,1.0,'conc',.12)
    plate('back',[(-13.5,-.6),(13.5,-.6),(13.5,19),(-13.5,19)],[[(-8.9,-.55),(8.9,-.55),(0,13.6)]],F,6.5,12.8,'conc',0)   # 門框兩側的實牆，補住驗收抓到的破口

# ---------------- 塔內：層層內縮的混凝土巨塔 ----------------
CY=74.0; HT=[12,10.5,10,9.5,9,8,6.5,4.5]; HZ=[sum(HT[:i]) for i in range(len(HT)+1)]; RI=lambda z:60-35*z/70     # 塔心、各層高、內緣半寬
def hall():
    rnd=random.Random(23); random.seed(5)
    for k in range(4):
        n0=len(geo.PARTS); M=Matrix.Translation((0,CY,0))@Matrix.Rotation(k*pi/2,4,'Z')      # 區域座標：牆面朝 +y（塔心），x 沿牆
        for i in range(len(HT)):
            z0,z1=HZ[i],HZ[i+1]; r=RI(z0); x=-r-5; y=-r; j=0
            while x<r+5-.5:
                wd=rnd.choice((8,10,13,16)); x1=min(r+5,x+wd)
                if r+5-x1<5: x1=r+5
                if k==0 and i==0:
                    if x<-9.4<x1: x1=-9.4
                    if x>=-9.5 and x<9: x=9.4; continue
                typ=rnd.choice('aabcdde') if i<6 else rnd.choice('aad'); d=rnd.choice((0,0,.9,-1.2,1.8)); g=.04; bk=y-9; slot=.8; w_=x1-x; cx=(x+x1)/2; h=z1-z0
                if abs(cx)>r-3: typ='a'; d=0
                f=y+d
                if typ=='b' and w_>7:      # 尖拱深龕：一整面牆挖空，底端亮著一道光
                    a=w_/2-1.5; hh=h-2.0; lc=[(cx-a,z0+.6),(cx+a,z0+.6),(cx+a,z0+hh*.5),(cx,z0+hh),(cx-a,z0+hh*.5)]
                    for q in range(3): t=q*.55; plate('nic',[(x+g,z0+g),(x1-g,z0+g),(x1-g,z1-slot),(x+g,z1-slot)],[[(cx+(u-cx)*(1-t/a),z0+.6+(v-z0-.6)*(1-t/hh)) for u,v in lc]],((1,0,0),(0,0,1),(0,-1,0),(0,f-q*1.7,0)),0,1.68,'conc',.06)
                    box('nb',x+g,x1-g,bk,f-5.6,z0+g,z1-slot,'conc',0); box('nl',cx-.10,cx+.10,f-5.6,f-5.5,z0+1.0,z0+hh*.74,'lamp',0); 
                    for q in range(3): box('nst',cx-a+.4+q*.35,cx+a-.4-q*.35,f-5.4,f-1.8-q*1.0,z0+.6+q*.3,z0+.9+q*.3,'conc',.03)
                else:
                    slab('blk',x+g,x1-g,[(f+.5,z0+g),(f,z1-slot),(bk,z1-slot),(bk,z0+g)],bev=.08)
                    if typ=='c':           # 直向深百葉
                        for q in range(int((w_-1.6)/1.05)): xx=x+1.0+q*1.05; slab('lou',xx-.16,xx+.16,[(f+1.7,z0+h*.16),(f+1.2,z1-slot-.6),(f-.1,z1-slot-.2),(f-.1,z0+h*.06)],bev=.03); 
                        for q in range(int((w_-1.6)/1.05)-1):
                            if rnd.random()<.5: xx=x+1.52+q*1.05; zc=z0+h*rnd.uniform(.25,.75); box('w',xx-.12,xx+.12,f+.25,f+.34,zc,zc+.5,'lamp',0)
                    if typ=='d':           # 懸挑平台，底下是斜撐
                        dp=rnd.uniform(4.5,8.5); a=min(w_/2-.7,rnd.uniform(2.6,5)); zc=z0+h*rnd.uniform(.25,.55); slab('ter',cx-a,cx+a,[(f+dp,zc),(f+dp,zc+.75),(f-.5,zc+.75),(f-.5,zc-dp*.38),(f+.6,zc-dp*.38)],bev=.06)
                        box('par',cx-a,cx+a,f+dp-.18,f+dp,zc+.75,zc+1.0,'conc',.02); box('dor',cx-.22,cx+.22,f-.02,f+.42,zc+.75,zc+1.45,'lamp',0)
                        for q in range(int(a*2/.62)-1):
                            if rnd.random()<.5: box('w',cx-a+.5+q*.62,cx-a+.64+q*.62,f+dp-.02,f+dp+.03,zc+.24,zc+.52,'lamp',0)
                        nst=14; [box('st',cx+a+.02,cx+a+.62,f+dp-.4-q*.28-.28,f+dp-.4-q*.28,zc+.6+q*.17,zc+.78+q*.17,'conc',0) for q in range(min(nst,int((dp-.6)/.28)))]
                    if typ=='e':           # 凸窗箱
                        a=min(w_/2-1,rnd.uniform(1.8,3.2)); zc=z0+h*.5; slab('pod',cx-a,cx+a,[(f+3.4,zc-.3),(f+3.4,zc+1.6),(f-.2,zc+2.4),(f-.2,zc-2.2)],bev=.06); [box('w',cx-a+.4+q*.42,cx-a+.56+q*.42,f+3.38,f+3.43,zc+.35,zc+.85,'lamp',0) for q in range(int((2*a-.6)/.42)) if rnd.random()<.7]
                box('rec',x,x1,bk,y-1.6,z1-slot-.02,z1+.02,'conc',0)       # 層間陰影縫，縫裡是整排小窗
                for q in range(int(w_/.8)):
                    if rnd.random()<.34: box('w',x+.4+q*.8,x+.58+q*.8,y-1.62,y-1.56,z1-slot+.22,z1-slot+.54,'lamp',0)
                if i<len(HT)-1:            # 上一層的底面：深格梁
                    r2=RI(z1); 
                    if abs(cx)<r2+2: [box('cof',xx-.22,xx+.22,y-1.2,y+(r-r2)+.4,z1-.75,z1+.05,'conc',0) for xx in [x+1.3*(q+.5) for q in range(int(w_/1.3))]]
                x=x1; j+=1
        for s in(-1,1):                    # 巨肋：從沙地斜斜升到塔頂的圓窗，每一根都比街道寬
            for fx in(.36,.80):
                xb,xt=s*fx*62,s*fx*25.5; 
                pts=[((xb,-61.5,-1)),((xt,-24.6,70))]; A,B=map(Vector,pts); D=(B-A).normalized(); U=Vector((1,0,0)); U=(U-D*U.dot(D)).normalized(); N=D.cross(U); N=N if N.y>0 else -N; w2=1.5 if fx<.5 else 2.1; bm=bmesh.new(); prof=[(-w2,-3),(w2,-3),(w2,1.2),(w2*.5,2.7),(-w2*.5,2.7),(-w2,1.2)]; sg=7
                for q in range(sg):
                    a=A.lerp(B,q/sg)+D*(.05 if q else 0); b=A.lerp(B,(q+1)/sg)-D*.05; va=[bm.verts.new(a+U*u+N*v) for u,v in prof]; vb=[bm.verts.new(b+U*u+N*v) for u,v in prof]; [bm.faces.new((va[c],va[(c+1)%6],vb[(c+1)%6],vb[c])) for c in range(6)]; bm.faces.new(va[::-1]); bm.faces.new(vb)
                finish('meg',bm_mesh(bm),'conc',.10,1)
        for p in geo.PARTS[n0:]: p.data.transform(M@p.matrix_world); p.matrix_world=Matrix()
    # 塔頂圈梁：圓窗就鎖在這裡
    for q in range(48):
        a0,a1=q*2*pi/48+.004,(q+1)*2*pi/48-.004; P=lambda r,a:(r*math.cos(a),CY+r*math.sin(a)); ro=25.5+((q%4)==0)*1.4
        bm=bmesh.new(); lo=[bm.verts.new((*P(r,a),z)) for r,a,z in((22.4,a0,68.2),(22.4,a1,68.2),(ro+9,a1,67.0),(ro+9,a0,67.0))]; hi=[bm.verts.new((v.co.x,v.co.y,74)) for v in lo]; bm.faces.new(lo[::-1]); bm.faces.new(hi); [bm.faces.new((lo[c],lo[(c+1)%4],hi[(c+1)%4],hi[c])) for c in range(4)]; finish('rg',bm_mesh(bm),'conc',.08,1)
    # 橫越半空的天橋
    for (x0,y0),(x1,y1),z,wd in(((-52,CY+22),(50,CY+34),20.5,2.0),((-34,CY-40),(-30,CY+40),39.0,1.7),((36,CY-36),(29,CY+38),50.5,1.4)):
        A,B=Vector((x0,y0,z)),Vector((x1,y1,z)); L=(B-A).length; D=(B-A)/L; S=Vector((-D.y,D.x,0)); m0=len(geo.PARTS); n=int(L/9)
        for q in range(n):
            u0,u1=L*q/n+.04,L*(q+1)/n-.04; plate('brg',[(u0,0),(u1,0),(u1,1.1),(u0,1.1)],[],((1,0,0),(0,0,1),(0,1,0),(0,0,0)),-wd,wd,'conc',.06); plate('brb',[(u0,0),(u1,0),((u0+u1)/2+1.3,-1.5),((u0+u1)/2-1.3,-1.5)],[],((1,0,0),(0,0,1),(0,1,0),(0,0,0)),-wd*.32,wd*.32,'conc',.05)
            for s in(-1,1): box('rl',u0,u1,s*wd-.09,s*wd+.09,1.1,1.42,'conc',.02); [box('w',u0+1+e*2,u0+1.12+e*2,s*(wd+.09)-.02,s*(wd+.09)+.02,.55,.75,'lamp',0) for e in range(4)]
        M=Matrix((( D.x,S.x,0,A.x),(D.y,S.y,0,A.y),(0,0,1,A.z),(0,0,0,1)))
        for p in geo.PARTS[m0:]: p.data.transform(M@p.matrix_world); p.matrix_world=Matrix()
# ---------------- 展台：從巨塔崩落、停在半空的一塊混凝土階地，上面 14 個高低不同的台座 ----------------
SLOTS=[]
def ledge():
    rnd=random.Random(9); SLOTS.clear(); rows=[(5,0.0,0.0),(5,2.5,1.75),(4,4.9,3.5)]
    for n,y0,z0 in rows:
        plate('trd',[(y0-1.3,-1.0),(y0-1.3,z0),(6.6,z0),(6.6,-1.0)],[],YZ(0),-6.3+(n<5)*.9,6.3-(n<5)*.6,'conc',.07) if n==5 and y0==0 else plate('trd',[(y0-1.25,z0-1.9),(y0-1.25,z0),(6.6,z0),(6.6,z0-1.9)],[],YZ(0),-6.0+(n<5)*1.1,6.0-(n<5)*.5,'conc',.07)
        for q in range(n):
            x=(q-(n-1)/2)*2.42+rnd.uniform(-.12,.12)+(.35 if n==4 else 0); h=rnd.choice((.28,.5,.8,1.15)); y=y0-.1+rnd.uniform(-.1,.1); w_=.78
            box('ped',x-w_,x+w_,y-.62,y+.72,z0-.05,z0+h,'conc',.05); box('pdt',x-w_+.12,x+w_-.12,y-.5,y+.6,z0+h,z0+h+.07,'conc',.02); box('pl',x-.42,x+.42,y-.632,y-.60,z0+h-.02,z0+h+.0,'lamp',0); SLOTS.append((x,y,z0+h+.07))
    for q in range(16):      # 底部的斷面：崩開的塊體與裸露鋼筋
        x=rnd.uniform(-5.6,5.6); y=rnd.uniform(-.6,6); s=rnd.uniform(.8,2.0); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); 
        for v in bm.verts: v.co=Vector((v.co.x*s*1.25,v.co.y*s,v.co.z*s*rnd.uniform(.8,1.25)))*(1+.35*noise.noise(v.co*1.7+Vector((q,0,0))))+Vector((x,y,-1.1-(1-abs(x)/7)*1.3-s*.2)); 
        finish('brk',bm_mesh(bm),'conc',0,1,smooth=False)
    for q in range(22): x=rnd.uniform(-6,6); y=rnd.uniform(-1,6.2); z=-1.6-rnd.random()*1.4; tube('reb',[(x,y,z),(x+rnd.uniform(-.2,.2),y+rnd.uniform(-.2,.2),z-.6),(x+rnd.uniform(-.6,.6),y+rnd.uniform(-.5,.5),z-rnd.uniform(1.0,2.0))],.028,'iron',4)
    for q in range(12): box('st',6.02,6.9,-1.0+q*.42,-.55+q*.42,-.45+q*.30,-.12+q*.30,'conc',0)      # 側邊的小樓梯
    box('w1',-6.05,-5.95,1.4,1.75,-.75,-.05,'lamp',0); [box('w',x-.07,x+.07,-1.33,-1.28,-.62,-.36,'lamp',0) for x in(-4.8,-3.9,-3.0,1.2,2.1,4.7)]
def lazy(f):
    def g():
        geo.LAZY=True
        try: f()
        finally: geo.LAZY=False; geo.relink()
    return g
ASSETS=dict(gate=lazy(gate),hall=lazy(hall),ledge=lazy(ledge),shelf=shelf,rose=rose)
