"""沙漠教堂版模型。公尺、z 向上、正面朝 -Y。gate 巨門／shelf 漂浮書架／arch 尖拱肋／stele 紀錄片碑"""
import math,random,bpy,bmesh
from mathutils import Vector,noise
import geo
from geo import box,plate,sweep,finish,bm_mesh
pi=math.pi; F=((1,0,0),(0,0,1),(0,1,0),(0,0,0))   # 平面 (x,z)，沿 +Y 擠出
geo.MATS.update({'basalt':(.10,.095,.11),'rock':(.14,.115,.11)})
# 巨門：高捷參考圖中的外框與線條比例（像素 ÷ 14.27）
TRI=[(27.05,30.0),(25.3,28.4),(22.7,26.5),(19.6,23.5),(16.2,20.4),(12.5,16.9),(9.0,12.8),(5.5,8.2),(3.64,5.6)]
def chev(a,b): return [(-a[0],0),(0,a[1]),(a[0],0),(b[0],0),(0,b[1]),(-b[0],0)]
def off(t,d): # 沿斜邊法線往外 d
    w,h=t; k=math.hypot(w,h)/w; H=h+d*k; return (w*H/h,H)
STEP=1.15
def gate():
    for i in range(7):
        y=i*STEP; a,b=TRI[i],TRI[i+1]
        plate(f'ring{i}',chev(a,b),[],F,y,9.6+(.0 if i%2 else .05),'basalt',.05,2)
        plate(f'line{i}',chev(off(b,.30),off(b,.16)),[],F,y-.045,y+.02,'lamp',0)
    for i,y in enumerate((8.6,11.6,14.8,18.2)): plate(f'halo{i}',chev(off(TRI[8],.10+i*.5),off(TRI[8],i*.5)),[],F,y,y+.14,'lamp',0)
    for s in(-1,1):  # 門檻石
        box('plinth%d'%s,min(s*5.62,s*27.6),max(s*5.62,s*27.6),-.5,10,-.4,.16,'basalt',.05)
def shelf():
    W,B0,E=2.44,-2.36,2.27; y0,y1=-.36,.72
    plate('back',[(-W,B0),(W,B0),(W,E),(0,4.28),(-W,E)],[],F,.60,y1,'basalt',.02)
    for s in(-1,1): box('side%d'%s,min(s*2.31,s*W),max(s*2.31,s*W),y0,.62,B0,E,'basalt',.018)
    box('mid',-.032,.032,y0+.05,.62,B0+.1,E-.05,'basalt',.01)
    for i,z in enumerate((-2.175,-.725,.725)): box(f'board{i}',-W-(.10 if i==0 else -.02),W+(.10 if i==0 else -.02),y0-(.05 if i==0 else -.012),.64,z-(.20 if i==0 else .07),z,'basalt',.014)
    box('eave',-W-.16,W+.16,y0-.10,y1+.02,E-.10,E+.06,'basalt',.018)
    base=E+.05; T=[(2.62,2.12),(2.24,1.80),(1.86,1.48),(1.50,1.18)]; up=lambda p:[(u,v+base) for u,v in p]
    tri=lambda t:[(-t[0],0),(0,t[1]),(t[0],0)]
    for i in range(3):
        y=y0-.08+i*.085; a,b=T[i],T[i+1]
        def ring(a,b,z0=0): 
            k=lambda t,h:(t[0]*(1-h/t[1]),h); bh=.10+i*.0; ax=k(a,0)[0]; p=[(-ax,0),(0,a[1]),(ax,0)]; q=[(-k(b,bh)[0],bh),(k(b,bh)[0],bh),(0,b[1])]; return p,q
        p,q=ring(a,b); plate(f'gable{i}',up([(u,v+i*.004) for u,v in p]),[up([(u,v+i*.004) for u,v in q])],F,y,.62-i*.004,'basalt',.012)
        o1,o2=(b[0]*1.030,b[1]*1.030),(b[0]*1.0,b[1]*1.0); c=[(-o1[0]+.09,.055),(0,o1[1]+.03),(o1[0]-.09,.055),(o2[0]-.07,.055),(0,o2[1]+.005),(-o2[0]+.07,.055)]
        plate(f'gline{i}',up(c),[],F,y-.016,y+.006,'lamp',0)
    plate('field',up([(-1.42,.03),(1.42,.03),(0,1.14)]),[],F,y0+.19,.60,'basalt',0)
    for i,z in enumerate((E-.10,.725-.07,-.725-.07)):   # 層板下緣的燈條
        for s in(-1,1): box(f'led{i}{s}',min(s*.07,s*2.27),max(s*.07,s*2.27),y0+.075,y0+.105,z-.018,z+.004,'lamp',0)
    # 底部斷裂的岩塊
    random.seed(7); bm=bmesh.new(); nx,ny=26,9; X=lambda i:-2.50+5.0*i/nx; Y=lambda j:-.38+1.08*j/ny; top=[];bot=[]
    for i in range(nx+1):
        r0=[];r1=[]
        for j in range(ny+1):
            x,y=X(i),Y(j); u=abs(x)/2.5; v=abs((y-.16)/.54); fall=max(0,1-u**1.7)*max(0,1-v**2.4); n=noise.fractal(Vector((x*1.1,y*1.7,3.1)),1,2,4); r=noise.noise(Vector((x*3.1,y*3.3,9)))
            e=(i in(0,nx) or j in(0,ny)); r0.append(bm.verts.new((x,y,-2.37))); r1.append(bm.verts.new((x*(1-.10*(not e)*u),y,-2.37-(.03 if e else .10+fall*(1.25+n*.95+r*.30)))))
        top.append(r0);bot.append(r1)
    for i in range(nx):
        for j in range(ny): bm.faces.new((top[i][j],top[i+1][j],top[i+1][j+1],top[i][j+1])); bm.faces.new((bot[i][j],bot[i][j+1],bot[i+1][j+1],bot[i+1][j]))
    lp=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,ny+1)]+[(i,ny) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(ny-1,0,-1)]
    for (a,b),(c,d) in zip(lp,lp[1:]+lp[:1]): bm.faces.new((top[a][b],bot[a][b],bot[c][d],top[c][d]))
    finish('root',bm_mesh(bm),'rock',0,ang=24)
    for k,(x,y,z,s) in enumerate(((-1.25,.1,-3.75,.20),(.55,.25,-4.35,.26),(1.45,-.05,-3.55,.13),(-.35,.3,-4.75,.12),(1.02,.35,-4.05,.09))):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=s)
        for v in bm.verts: n=v.co.normalized(); v.co=n*s*(.75+.7*noise.noise(n*1.7+Vector((k*5,0,0)))); v.co.z*=1.5; v.co+=Vector((x,y,z))
        finish(f'shard{k}',bm_mesh(bm),'rock',0,ang=18)
def lancet(s,z0,n=26):
    R=2*s; a1=math.acos(.5); L=[(s,-.3),(s,z0*.5),(s,z0)]+[(-s+R*math.cos(a1*i/n),z0+R*math.sin(a1*i/n)) for i in range(1,n+1)]; return L
def arch():
    s,z0=11.0,5.0; P=lancet(s,z0); P=P+[(-x,z) for x,z in P[-2::-1]]; path=[]
    for i,(x,z) in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[min(len(P)-1,i+1)]); t=(b-a).normalized(); n=Vector((t.y,-t.x)); 
        if i==len(P)//2: n=Vector((0,-1))*1.0
        n=-n if n.dot(Vector((x,z-8)))<0 else n; path.append(((x,0,z),(n.x,0,n.y),(0,1,0)))
    w,d=.30,.42; sweep('rib',path,[(-w,-d*.35),(-w*.45,-d*.5),(-w*.45,-d),(w*.45,-d),(w*.45,-d*.62),(w,-d*.4),(w,d*.4),(w*.45,d*.62),(w*.45,d),(-w*.45,d),(-w*.45,d*.5),(-w,d*.35)],'basalt')
    q=[(p,n1,n2) for p,n1,n2 in path]; sweep('riblight',q,[(-w-.012,-.035),(-w+.02,-.035),(-w+.02,.035),(-w-.012,.035)],'lamp')
    for k in(-1,1): box('foot%d'%k,k*s-.62,k*s+.62,-.62,.62,-.4,.34,'basalt',.05); box('foot2%d'%k,k*s-.47,k*s+.47,-.5,.5,.33,.62,'basalt',.04)
def stele():
    X,Z=1.86,1.10; plate('frame',[(-X,-Z),(X,-Z),(X,Z),(-X,Z)],[[(-1.70,-.955),(1.70,-.955),(1.70,.955),(-1.70,.955)]],F,-.085,.085,'basalt',.02); box('backp',-1.72,1.72,-.02,.075,-.97,.97,'basalt',0)
    plate('sline',[(-1.77,-1.025),(1.77,-1.025),(1.77,1.025),(-1.77,1.025)],[[(-1.745,-1.0),(1.745,-1.0),(1.745,1.0),(-1.745,1.0)]],F,-.092,-.080,'lamp',0)
    box('keel',-.9,.9,-.05,.05,-1.30,-1.09,'basalt',.03)
ASSETS=dict(gate=gate,shelf=shelf,arch=arch,stele=stele)
