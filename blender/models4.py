"""沙漠教堂第二版。gate 砌石巨門（線燈藏在退縮縫裡）／shelf 哥德壁龕書閣／camp 門前營地與鷹架／lantern 步道燈／rose 玫瑰窗石框／arch、stele 沿用"""
import math,random,bpy,bmesh
from mathutils import Vector,Matrix,noise
import geo
from geo import box,plate,sweep,finish,bm_mesh,lathe
from models2 import F,TRI,chev,off,lancet,arch,stele
from models3 import V,tube,xf,cyl,bolt,rbox,mug,book,lamparm
pi=math.pi; STEP=1.15
geo.MATS.update({'sand':(.36,.26,.18),'gilt':(.62,.42,.16),'canvas':(.42,.36,.27),'iron':(.09,.085,.09)})
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def gate():
    random.seed(12)
    for i in range(7):
        y=i*STEP; a,b=TRI[i],TRI[i+1]; b2=off(b,.10)
        plate(f'ring{i}',chev(a,b),[],F,y+.34,9.6+(.0 if i%2 else .05),'basalt',0)
        wd=a[1]-b[1]; rows=2 if i in(1,2,3,4,5) else 2
        for s in(-1,1):   # 每一圈由石塊砌成，留縫、微錯位、偶有缺角
            for r in range(rows):
                f0,f1=r/rows,(r+1)/rows; o0,o1=lerp(a,b2,f0),lerp(a,b2,f1)
                P=lambda o,t:(s*o[0]*(1-t),o[1]*t); ln=math.hypot(*o0); t=0.; first=True
                while t<1-1e-6:
                    w=random.uniform(1.5,3.0)/ln; t1=min(1,t+w); t1=1 if 1-t1<.9/ln else t1; g=.016/ln
                    k0,k1=t+g,t1-(g if t1<1 else 0); gx=.016; q=[P(lerp(a,b2,f0+.012),k0),P(lerp(a,b2,f0+.012),k1),P(lerp(a,b2,f1-.012),k1),P(lerp(a,b2,f1-.012),k0)]
                    if random.random()<.16:
                        c=random.randrange(4); p=q[c]; u=lerp(p,q[c-1],random.uniform(.08,.2)); v=lerp(p,q[(c+1)%4],random.uniform(.05,.14)); m=lerp(lerp(u,v,.5),lerp(q[c-1],q[(c+1)%4],.5),.06); q=q[:c]+[u,m,v]+q[c+1:]
                    if s<0: q=q[::-1]
                    d=random.uniform(-.035,.045); plate('blk',q,[],F,y+d,y+.40,'basalt',.035,1); t=t1
        # 退縮縫裡的線燈：洗亮後一圈的石面
        plate(f'line{i}',chev(off(b,.088),off(b,.028)),[],F,y+.20,y+.335,'lamp',0); plate(f'wash{i}',chev(b,off(b,-.035)),[],F,y+.55,y+.75,'lamp',0)
    for i,y in enumerate((8.6,11.6,14.8,18.2)):
        o=.10+i*.5; plate(f'halo{i}',chev(off(TRI[8],o+.06),off(TRI[8],o-.10)),[],F,y,y+.22,'iron',.02,1); plate(f'halol{i}',chev(off(TRI[8],o-.10),off(TRI[8],o-.13)),[],F,y+.06,y+.16,'lamp',0)
    for s in(-1,1): # 門檻與兩層台基
        for k,(e,z) in enumerate(((0,.42),(.9,.21))): 
            x=5.62-(.0 if k==0 else .5)
            while x<27.8+e: x1=min(27.8+e,x+random.uniform(1.8,3.2)); box('pl',min(s*(x+.012),s*(x1-.012)),max(s*(x+.012),s*(x1-.012)),-.62-e,10.2,-.5,z+random.uniform(-.012,.012),'basalt',.035,2); x=x1
    for k in range(3): box('st%d'%k,-5.1,5.1,-1.5+k*.45,10.0,-.4,.05+k*.0-.03*(2-k),'basalt',.02) if k==2 else None
    # 吹積在牆腳的沙
    for s in(-1,1):
        bm=bmesh.new(); nx,ny=44,12; G=[]
        for i in range(nx+1):
            u=i/nx; x=s*(6.5+u*25); row=[]
            for j in range(ny+1):
                v=j/ny; w=1.4+3.2*(noise.noise(Vector((x*.13,3,s)))*.5+.5)+2.0*u; h=(.30+1.35*max(0,noise.noise(Vector((x*.11,7,s)))+.35))*min(1,u*6)*min(1,(1-u)*5); yy=-.3-w*v; z=h*(1-v)**1.7*(1+.18*noise.noise(Vector((x*.9,yy*1.3,2))))-.03-.10*(v>.97); row.append(bm.verts.new((x,yy,z)))
            G.append(row)
        for i in range(nx):
            for j in range(ny): bm.faces.new((G[i][j],G[i][j+1],G[i+1][j+1],G[i+1][j]))
        me=bpy.data.meshes.new('m'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); 
        if sum(f.normal.z for f in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
        bm.to_mesh(me); bm.free(); finish('sand',me,'sand',0,ang=80)
def ogive(w,h,n=18): # 尖拱上緣（中心 0、半寬 w、拱高 h）
    R=(w*w+h*h)/(2*w); cx=w-R; a1=math.atan2(h,-cx); L=[(cx+R*math.cos(a1*i/n),R*math.sin(a1*i/n)) for i in range(n+1)]; return L+[(-x,z) for x,z in L[-2::-1]]
def shelf():
    random.seed(5); W,B0,E=2.44,-2.36,2.27; y0,y1=-.36,.72
    plate('back',[(-W,B0),(W,B0),(W,E+.1),(-W,E+.1)],[],F,.60,y1,'basalt',.01)
    for s in(-1,1): box('side%d'%s,min(s*2.31,s*W),max(s*2.31,s*W),y0,.62,B0,E,'basalt',.018)
    box('mid',-.032,.032,y0+.05,.62,B0+.1,E-.05,'basalt',.010)
    for i,z in enumerate((-2.175,-.725,.725)):
        box(f'board{i}',-2.33,2.33,y0+.02,.64,z-.065,z,'basalt',.012); box(f'nose{i}',-2.31,2.31,y0-.012,y0+.03,z-.085,z-.02,'gilt',.008)
    for i,z in enumerate((E-.06,.725-.065,-.725-.065)):   # 燈藏在前緣後方，往下往後洗
        for s in(-1,1): box(f'led{i}{s}',min(s*.08,s*2.26),max(s*.08,s*2.26),y0+.06,y0+.085,z-.012,z+.003,'lamp',0)
    # 側柱：退縮的扶壁與尖塔
    for s in(-1,1):
        def pr(x0,x1,z0,z1,yy0,yy1,m='basalt',b=.016): return box('bt',min(s*x0,s*x1),max(s*x0,s*x1),yy0,yy1,z0,z1,m,b)
        pr(2.40,3.02,-2.612,-2.30,-.56,.755); pr(2.44,2.94,-2.30,-.2,-.50,.70); 
        for k in range(2): pr(2.53+k*.19,2.67+k*.19,-2.05,-.45,-.515,-.49,'iron',.004)
        plate('ws',[(-.56,-.2),(.72,-.2),(.72,-.05),(-.46,.10),(-.56,-.08)],[],((0,1,0),(0,0,1),(1,0,0),(s*2.70,0,0)),-.27,.27,'basalt',.012,1)
        pr(2.46,2.88,-.05,2.30,-.42,.66); pr(2.54,2.80,.25,2.0,-.436,-.41,'iron',.004); plate('ws',[(-.48,2.28),(.70,2.28),(.70,2.42),(-.36,2.60),(-.48,2.42)],[],((0,1,0),(0,0,1),(1,0,0),(s*2.67,0,0)),-.235,.235,'basalt',.012,1)
        pr(2.50,2.82,2.45,4.15,-.26,.40)
        for zz in(4.12,): pr(2.45,2.87,zz,zz+.09,-.31,.45,'gilt',.01)
        # 尖塔
        bm=bmesh.new(); b=[bm.verts.new((s*2.66+a*.155,.07+c*.155*2,4.2)) for a,c in((-1,-1),(1,-1),(1,1),(-1,1))]; tp=bm.verts.new((s*2.66,.07,5.95)); [bm.faces.new((b[i],b[(i+1)%4],tp)) for i in range(4)]; bm.faces.new(b); finish('pin',bm_mesh(bm),'basalt',.008,ang=20)
        for k in range(5):
            z=4.5+k*.27; w=.155*(1-(z-4.2)/1.75)
            for a in(-1,1): xf(lathe('cr',[(0,-.035),(.045,-.01),(.05,.02),(0,.05)],'gilt',segs=8),Matrix.Translation((s*2.66+a*(w+.02),.07,z)))
        lathe('fin',[(0,0),(.03,.02),(.022,.06),(.065,.12),(.05,.17),(.016,.2),(.012,.30),(0,.34)],'gilt',(s*2.66,.07,5.9),14)
    # 尖拱：三層退縮拱圈，線燈在最深一道
    base=E+.04; H0=3.25; up=lambda P:[(x,z+base) for x,z in P]
    box('sill',-2.50,2.50,y0-.10,.72,E-.03,E+.055,'basalt',.016); box('sillg',-2.46,2.46,y0-.115,y0-.09,E-.005,E+.03,'gilt',.004)
    Os=[(2.44,H0),(2.20,2.95),(1.98,2.67),(1.78,2.41)]
    for i in range(3):
        a,b=Os[i],Os[i+1]; y=y0-.02+i*.17; A=up(ogive(*a)); B=up(ogive(*b)); plate(f'arc{i}',A+B[::-1],[],F,y,.64-i*.004,'basalt',.014,2)
        P=[]; n=len(B)
        for q,(x,z) in enumerate(B):
            p0,p1=B[max(0,q-1)],B[min(n-1,q+1)]; t=Vector((p1[0]-p0[0],p1[1]-p0[1])).normalized(); nn=Vector((-t.y,t.x)); P.append((V(x,y,z),V(nn.x,0,nn.y),V(0,1,0)))
        if i<2: sweep(f'rl{i}',P,[(-.005,-.02),(.045,-.03),(.06,.0),(.045,.03),(-.005,.02)],'gilt' if i==0 else 'basalt')
        else: sweep('al',[(p+V(0,.10,0),a_,b_) for p,a_,b_ in P],[(-.02,-.012),(.004,-.012),(.004,.012),(-.02,.012)],'lamp')
    plate('tym',up(ogive(*Os[3])),[],F,.30,.60,'basalt',0)
    # 山牆窗花：圓、三葉與垂直桿
    cz=base+1.36
    def ring(cx,z,r,w=.035,m='basalt',n=40,y=.20): sweep('tr',[(V(cx+r*math.cos(t),y,z+r*math.sin(t)),V(math.cos(t),0,math.sin(t)),V(0,1,0)) for t in [2*pi*q/n for q in range(n)]],[(-w,-.02),(-w*.4,-.06),(w*.4,-.06),(w,-.02),(w,.10),(-w,.10)],m,closed=True)
    ring(0,cz,.62,.045); ring(0,cz,.50,.012,'gilt',y=.16)
    for q in range(6): t=pi/2+q*pi/3; ring(.30*math.cos(t),cz+.30*math.sin(t),.165,.020,n=24)
    ring(0,cz,.11,.02,'gilt',20)
    for x in(-1.18,-.62,0,.62,1.18):
        zt={0:cz-.63}.get(x,base+(1.02 if abs(x)>1 else .98)); 
        if x==0: continue
        box('mu',x-.03,x+.03,.14,.32,base+.62,zt+ (.35 if abs(x)<1 else .1),'basalt',.012)
    box('lab',-1.62,1.62,y0+.36,.32,base+.12,base+.56,'iron',.02); box('labg',-1.58,1.58,y0+.345,y0+.37,base+.15,base+.165,'gilt',.003); box('labg',-1.58,1.58,y0+.345,y0+.37,base+.515,base+.53,'gilt',.003)
    lathe('apex',[(0,0),(.06,.03),(.045,.10),(.13,.22),(.10,.31),(.03,.36),(.022,.60),(0,.68)],'gilt',(0,.05,base+H0-.04),18)
    # 倒階梯底座與斷裂的岩心
    z=-2.62; hw,hd0,hd1=2.98,-.52,.74
    box('bs',-hw+.02,hw-.02,hd0,hd1,-2.62,-2.36,'basalt',.02)
    for k in range(6): h=(.10,.16,.13,.20,.16,.24)[k]; sh=(.10,.34,.70,1.10,1.55,2.02)[k]; box('kb',-hw+sh,hw-sh,hd0+.05+k*.075,hd1-k*.07,z-h,z+.004,'basalt',.018); (box('kg',-hw+sh+.03,hw-sh-.03,hd0+.05+k*.075-.008,hd0+.09+k*.075,z-h+.02,z-h+.034,'gilt',.002,1) if k in(1,3) else None); z-=h
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts:
        n=v.co.normalized(); p=Vector((n.x*1.02,n.y*.36,n.z*(.95 if n.z<0 else .2))); f=noise.fractal(p*2.2,1,2,6)*.13+abs(noise.noise(p*5))*-.10; st=.05*math.sin((p.z+f)*26); v.co=p*(1+f*1.4+st)+Vector((0,.12,z+.08))
    finish('core',bm_mesh(bm),'rock',0,ang=35)
    for k,(x,y,zz,s) in enumerate(((-.9,.1,z-.9,.13),(.5,.25,z-1.35,.18),(1.15,-.05,z-.6,.09),(-.25,.3,z-1.8,.08),(.85,.3,z-1.0,.05),(-.5,0,z-1.25,.05))):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in bm.verts: n=v.co.normalized(); v.co=n*s*(1+.5*noise.noise(n*1.7+Vector((k*5,0,0)))+.18*noise.noise(n*5)); v.co.z*=1.35; v.co+=Vector((x,y,zz))
        finish(f'shard{k}',bm_mesh(bm),'rock',0,ang=30)
def rose():
    r=19.4; prof=[(r,-.60),(r+.25,-.72),(r+.5,-.62),(r+.62,-.40),(r+.95,-.36),(r+1.1,-.62),(r+1.55,-.70),(r+1.8,-.45),(r+1.85,.40),(r+1.5,.62),(r+.5,.62),(r+.2,.40),(r,.40),(r,-.60)]
    def lz(name,p,m,n=120): return xf(lathe(name,p,m,segs=n),Matrix())
    lz('frame',prof[:-1]+[prof[0]] if False else prof,'basalt',144) if False else None
    sweep('fr',[(V(math.cos(t)*r,math.sin(t)*r,0),V(math.cos(t),math.sin(t),0),V(0,0,1)) for t in [2*pi*q/144 for q in range(144)]],[(a-r,b) for a,b in prof[:-1]],'basalt',closed=True)
    sweep('fl',[(V(math.cos(t)*r,math.sin(t)*r,0),V(math.cos(t),math.sin(t),0),V(0,0,1)) for t in [2*pi*q/144 for q in range(144)]],[(.76,-.43),(.82,-.43),(.82,-.37),(.76,-.37)],'lamp',closed=True)
    for q in range(48):
        t=2*pi*(q+.5)/48; M=Matrix.Rotation(t,4,'Z')@Matrix.Translation((r+1.33,0,0)); xf(box('vs',-.52,.52,-.42 if q%4 else -.60,.42 if q%4 else .60,-.86 if q%4 else -1.05,.70,'basalt',.05,2),M)
        if q%4==0: xf(box('vg',-.34,.34,-.36,.36,-1.09,-1.04,'gilt',.03,2),M); xf(box('vt',.5,1.7,-.30,.30,-.45,.45,'basalt',.06,2),M); xf(box('vt2',1.6,2.5,-.16,.16,-.25,.25,'basalt',.05,2),M)
def lantern():
    lathe('b',[(0,0),(.13,0),(.14,.015),(.12,.04),(.03,.055),(.022,.10),(0,.10)],'iron',(0,0,0),20); tube('p',[(0,0,.08),(0,0,1.25),(.03,0,1.42),(.12,0,1.50),(.21,0,1.46)],.014,'iron',8); c=(.21,0,1.12)
    lathe('t',[(0,.34),(.02,.33),(.03,.29),(.085,.235),(.09,.225),(.0,.225)],'iron',c,16); lathe('bb',[(0,0),(.075,0),(.08,.012),(.07,.03),(0,.03)],'iron',c,16)
    for q in range(4): t=pi/4+q*pi/2; cyl('r',(c[0]+.066*math.cos(t),.066*math.sin(t),c[2]+.02),(c[0]+.066*math.cos(t),.066*math.sin(t),c[2]+.235),.005,'iron',6)
    lathe('g',[(0,.03),(.030,.035),(.040,.09),(.030,.16),(.012,.20),(0,.205)],'lamp',c,14)
def camp():
    random.seed(9)
    # 帆布帳：門簾掀著，裡面一盞燈、一張行軍床、一疊沒看完的書
    P=lambda u,v:None; W,D,Hh=1.35,1.7,2.05
    def cloth(name,f,nu,nv,m='canvas',t=.012):
        bm=bmesh.new(); G=[[bm.verts.new(f(i/nu,j/nv)) for j in range(nv+1)] for i in range(nu+1)]
        for i in range(nu):
            for j in range(nv): bm.faces.new((G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]))
        me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o=finish(name,me,m,0,ang=70); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=t; me2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me2; return o
    for s in(-1,1): cloth('roof',lambda u,v:V(s*W*(1-v)**1.0*(1+.0),-D+2*D*u,Hh*v-.10*math.sin(pi*v)*(1+.5*math.cos(2*pi*u*2))+.025*math.sin(u*23+v*5)*(1-v)),18,12)
    cloth('backw',lambda u,v:V((-1+2*u)*W*(1-v),D-.02+.03*math.sin(u*9),Hh*v),10,10); cloth('flapL',lambda u,v:V(-W*(1-v)+.52*u*(1-v),-D+.02+.10*math.sin(u*7+v*3)*(1-v)-.12*u,Hh*v),8,10); cloth('flapR',lambda u,v:V(W*(1-v)-.34*u*(1-v),-D-.05-.30*u*(1-v),Hh*v),8,10)
    for y in(-D,D): cyl('pole',(0,y,0),(0,y,Hh+.10),.022,'wood',10)
    tube('ridge',[(0,-D-.05,Hh+.01),(0,0,Hh-.02),(0,D+.05,Hh+.01)],.018,'wood',8)
    for s in(-1,1):
        for y in(-D,0,D): tube('guy',[(s*W*.98,y,.04),(s*(W+.55),y*1.12,.0)],.005,'canvas',5); cyl('peg',(s*(W+.55),y*1.12,-.05),(s*(W+.60),y*1.13,.12),.012,'wood',6)
    box('bed',-.95,-.35,-.6,1.4,.34,.38,'canvas',.02); [cyl('bl',(x,y,0),(x,y,.36),.016,'wood',8) for x in(-.92,-.38) for y in(-.55,1.35)]; lathe('lamp1',[(0,0),(.05,0),(.055,.10),(.04,.15),(0,.16)],'lamp',(.35,.5,.62),12); box('cr0',.05,.65,.25,.75,0,.60,'wood',.012)
    # 書箱：用繩子綁好的書、敞開的木箱
    def crate(x,y,z,rz,w=.62,d=.42,h=.38,lid=False):
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')
        for k in range(3):
            zz=.02+k*(h/3)
            for sy in(-1,1): xf(box('cs',-w/2,w/2,sy*d/2-.009,sy*d/2+.009,zz,zz+h/3-.012,'wood',.003,1),M)
            for sx in(-1,1): xf(box('cs',sx*w/2-.009,sx*w/2+.009,-d/2,d/2,zz,zz+h/3-.012,'wood',.003,1),M)
        for sx in(-1,1):
            for sy in(-1,1): xf(box('cc',sx*(w/2-.025)-.02,sx*(w/2-.025)+.02,sy*(d/2-.025)-.02,sy*(d/2-.025)+.02,0,h,'wood',.003,1),M)
        xf(box('cf',-w/2,w/2,-d/2,d/2,0,.018,'wood',0),M)
        if lid: xf(box('lid',-w/2-.01,w/2+.01,-d/2-.01,d/2+.01,h,h+.018,'wood',.004,1),M)
        else:
            q=-w/2+.03
            while q<w/2-.07: t=random.uniform(.025,.055); hh=random.uniform(.24,.33); xf(box('bk',q,q+t-.003,-d/2+.04,-d/2+.04+random.uniform(.17,.24),.02,.02+hh,random.choice(('red','cloth','canvas','iron','paper')),.003,1),M); q+=t
    crate(2.35,-1.6,0,.25); crate(3.05,-1.3,0,-.2,lid=True); crate(2.98,-1.33,.40,.12,lid=True); crate(2.5,-.8,0,.9,lid=True)
    for k,(w,m) in enumerate(((.24,'red'),(.22,'canvas'),(.23,'cloth'),(.19,'iron'))): book(2.52,-.82,.40+k*.042,w*.75,w,.04,.9+k*.18,m)
    # 折疊桌與導覽圖、椅子
    M=Matrix.Translation((-2.6,-1.4,0))@Matrix.Rotation(.35,4,'Z'); xf(box('tp',-.55,.55,-.32,.32,.70,.725,'wood',.006),M)
    for y in(-.26,.26): 
        for a in(-1,1): xf(cyl('tl',(a*.45,y,0),(-a*.45,y,.70),.013,'iron',8),M)
    xf(box('map',-.40,.32,-.22,.20,.7255,.727,'paper',0),M); xf(lathe('cmp',[(0,0),(.035,0),(.037,.012),(0,.014)],'brass',(.2,.1,.727),18),M); xf(lathe('ln',[(0,0),(.04,0),(.045,.09),(.03,.13),(0,.14)],'lamp',(-.42,.18,.727),12),M)
    M=Matrix.Translation((-2.35,-2.25,0))@Matrix.Rotation(2.9,4,'Z')
    for x in(-.24,.24): xf(cyl('fc',(x,-.24,0),(x,.26,.86),.012,'iron',8),M); xf(cyl('fc',(x,.24,0),(x,-.22,.46),.012,'iron',8),M)
    o=cloth('fs',lambda u,v:V(-.23+.46*u,-.21+.36*v,.445-.05*math.sin(pi*v)-.02*math.sin(pi*u)),6,8); xf(o,M); o=cloth('fb',lambda u,v:V(-.23+.46*u,.10+.16*v,.56+.28*v-.0),6,6); xf(o,M)
    # 三腳工作燈
    for q in range(3): t=q*2*pi/3; cyl('tri',(4.6+.55*math.cos(t),.9+.55*math.sin(t),0),(4.6,.9,1.35),.013,'iron',8)
    cyl('trm',(4.6,.9,1.2),(4.6,.9,2.1),.016,'iron',10); rbox('wl',(4.6,.9,2.18),(.34,.12,.24),'red',.015,-.5,.35); rbox('wlg',(4.63,.955,2.20),(.30,.02,.20),'lamp',.004,-.5,.35)
def scaffold():
    random.seed(3); L,Dp=2.1,1.15   # 巨門仍在清理：四層施工架、踏板、梯子與垂下的麻繩
    for lv in range(5):
        z=lv*1.95; nb=3 if lv<4 else 2
        for i in range(nb+1):
            for y in(0,Dp):
                if lv<4: cyl('up',(i*L,y,z),(i*L,y,z+1.95),.024,'iron',10); lathe('cl',[(.024,-.04),(.04,-.03),(.04,.03),(.024,.04)],'gilt',(i*L,y,z+1.93),10)
            cyl('tr',(i*L,-.1,z+1.90 if lv<4 else z-.05),(i*L,Dp+.1,z+1.90 if lv<4 else z-.05),.022,'iron',8)
        if lv<4:
            for y in(0,Dp):
                cyl('lg',(-.12,y,z+1.90),(nb*L+.12,y,z+1.90),.022,'iron',8)
                if lv>0: cyl('lg2',(-.12,y,z+.95),(nb*L+.12,y,z+.95),.020,'iron',8)
            i=lv%3; cyl('dg',(i*L,0,z),((i+1)*L,0,z+1.90),.018,'iron',8)
        if lv>0:
            for k in range(5): a=random.uniform(-.15,.05); box('pk',-.12+a,nb*L+.12+a,.05+k*.215,.05+k*.215+.20,z-.028,z+.012,'wood',.004,1)
    for i in range(4):
        for y in(0,Dp): box('sole',i*L-.11,i*L+.11,y-.11,y+.11,0,.03,'wood',.004)
    for s in(-.19,.19): cyl('ld',(5.0+s,-.9,0),(5.0+s,-.05,4.3),.018,'wood',8)
    for k in range(13): t=(k+.7)/14; cyl('rg',(4.81,-.9+.85*t,4.3*t),(5.19,-.9+.85*t,4.3*t),.013,'wood',8)
    tube('rope',[(1.2,-.12,7.7),(1.22,-.16,5),(1.18,-.15,2.2),(1.25,-.18,.9),(1.15,-.25,.62)],.013,'canvas',6); lathe('bkt',[(0,0),(.12,0),(.155,.27),(.165,.275),(.150,.27),(.115,.015),(0,.015)],'iron',(1.15,-.25,.28),20); mug(2.6,.4,3.912); rbox('tl',(3.3,.55,2.06),(.42,.22,.18),'red',.02,.2)
    for x,y,z in((2.1,-.06,3.6),(6.3,-.06,5.55)): lathe('wl',[(0,0),(.05,.0),(.06,.05),(.045,.12),(0,.13)],'lamp',(x,y-.05,z),12); lathe('wc',[(.02,.12),(.07,.115),(.03,.17),(0,.18)],'iron',(x,y-.05,z),12)
ASSETS=dict(gate=gate,shelf=shelf,rose=rose,lantern=lantern,camp=camp,scaffold=scaffold,arch=arch,stele=stele)
