"""世界 8「還沒發生的未來」：環形船塢。公尺、z 向上。deck 環段（15°，內半徑 46）／coil 巨環機的環段／s8a 月台／s8b 工作台／s8c 溫室"""
import math,random,bpy,bmesh
from mathutils import Vector,Matrix,noise
import geo
from geo import box,plate,sweep,finish,bm_mesh,lathe,arc
pi=math.pi; R0=46.0; SEG=2*pi/24; L=R0*SEG/2
geo.MATS.update({'basalt':(.10,.095,.11),'rock':(.14,.115,.11),'metal':(.32,.33,.36),'paint':(.62,.60,.56),'rubber':(.03,.03,.035),'red':(.55,.03,.045),'brass':(.55,.38,.16),'cloth':(.22,.23,.26),'paper':(.80,.76,.66),'plant':(.07,.18,.05),'soil':(.06,.04,.03),'wood':(.20,.11,.055)})
def V(*a): return Vector(a)
def tube(name,pts,r,m,n=10,closed=False):
    P=[Vector(p) for p in pts]; path=[]; up=None
    for i,p in enumerate(P):
        a=P[i-1] if i or closed else P[0]; b=P[(i+1)%len(P)] if i<len(P)-1 or closed else P[-1]; t=(b-a).normalized()
        if up is None: up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized(); path.append((p,up.copy(),t.cross(up)))
    return sweep(name,path,[(r*math.cos(2*pi*k/n),r*math.sin(2*pi*k/n)) for k in range(n)],m,closed=closed,ang=50)
def xf(ob,M): ob.data.transform(M); return ob
def cyl(name,p0,p1,r,m,segs=20,ch=.12):
    p0,p1=Vector(p0),Vector(p1); h=(p1-p0).length; c=min(r*ch,h*.2); o=lathe(name,[(r-c,0),(r,c),(r,h-c),(r-c,h)],m,segs=segs); return xf(o,Matrix.Translation(p0)@(p1-p0).to_track_quat('Z','Y').to_matrix().to_4x4())
def bolt(p,d,r=.03,m='metal'):
    o=lathe('bolt',[(r*1.5,0),(r*1.5,r*.3),(r*1.02,r*.3),(r,r*.95),(r*.8,r*1.15)],m,segs=6,smooth_ang=20); return xf(o,Matrix.Translation(Vector(p))@Vector(d).to_track_quat('Z','Y').to_matrix().to_4x4())
def rbox(name,c,s,m,bevel=.012,rz=0,rx=0,seg=2):
    o=box(name,-s[0]/2,s[0]/2,-s[1]/2,s[1]/2,-s[2]/2,s[2]/2,m,bevel,seg); return xf(o,Matrix.Translation(Vector(c))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X'))
def ibeam(name,x0,x1,y,z0,h,w,m,t=.03):
    p=[(-w/2,0),(w/2,0),(w/2,t),(t/2,t),(t/2,h-t),(w/2,h-t),(w/2,h),(-w/2,h),(-w/2,h-t),(-t/2,h-t),(-t/2,t),(-w/2,t)]; return plate(name,p,[],((0,1,0),(0,0,1),(1,0,0),(0,y,z0)),x0,x1,m,0)
def bend():
    for o in geo.PARTS:
        me=o.data
        for v in me.vertices:
            x,y,z=v.co; a=x/R0; v.co=((R0-z)*math.sin(a),y,R0-(R0-z)*math.cos(a))
def deck():
    random.seed(8); xs=[-L+i*(2*L/4) for i in range(5)]; g=.012
    for i in range(4):   # 甲板：中央走道與兩側板件，留組裝縫
        for j,(a,b) in enumerate(((-6.6,-5.1),(-4.25,-2.1),(-1.9,0),(0,1.9),(2.1,4.25),(5.1,6.6))):
            k=2 if j in(2,3) else 1
            for q in range(k):
                x0=xs[i]+(xs[1]-xs[0])*q/k; x1=x0+(xs[1]-xs[0])/k
                sub=4; pts=[(x0+g+(x1-x0-2*g)*s/sub,a+g) for s in range(sub+1)]+[(x1-g-(x1-x0-2*g)*s/sub,b-g) for s in range(sub+1)]
                plate('pan',pts,[],((1,0,0),(0,1,0),(0,0,1),(0,0,0)),-.05,random.uniform(-.004,.004),'paint' if j in(2,3) else 'metal',.009,2)
                if j in(2,3):
                    for u in(x0+.09,x1-.09):
                        for v in(a+.09,b-.09): bolt((u,v,.0),(0,0,1),.018)
        for y in(-4.68,4.68):   # 線槽格柵
            for s in range(9): x=xs[i]+.17+s*.33; box('gr',x-.02,x+.02,y-.42,y+.42,-.045,-.01,'metal',.004,1)
    for y in(-4.68,4.68):
        for k,(dy,r) in enumerate(((-.24,.05),(-.10,.035),(.02,.06),(.18,.04),(.29,.025))):
            tube('cab',[(-L+2*L*s/14,y+dy+.03*math.sin(s*1.7+k),-.16+.012*math.sin(s*2.3+k*2)) for s in range(15)],r,'rubber' if k%2 else 'red' if k==2 else 'rubber',8)
        box('tray',-L,L,y-.44,y+.44,-.30,-.26,'metal',.006,1)
    for y in(-2.0,2.0): box('edge',-L,L,y-.022,y+.022,-.035,.004,'lamp',0); 
    for y in(-6.2,-3.2,0,3.2,6.2): ibeam('ib',-L,L,y,-.62,.50,.24,'basalt')
    for x in(-L+1.5,-L+4.5,L-4.5,L-1.5):
        plate('rib',[(-6.75,-.55),(6.75,-.55),(6.75,-.12),(-6.75,-.12)],[[(y-.55,-.45),(y+.55,-.45),(y+.55,-.22),(y-.55,-.22)] for y in(-4.7,-1.6,1.6,4.7)],((0,1,0),(0,0,1),(1,0,0),(x,0,0)),-.04,.04,'basalt',.008,1)
    for s in(-1,1):   # 側緣、欄杆與外彎的肋臂
        plate('curb',[(6.62,-.62),(7.02,-.62),(7.10,-.2),(7.10,.30),(6.98,.40),(6.72,.40),(6.62,.28)],[],((0,s,0),(0,0,1),(1,0,0),(0,0,0)),-L,L,'basalt',.02)
        box('curbl',-L,L,min(s*6.60,s*6.63),max(s*6.60,s*6.63),.10,.135,'lamp',0)
        for z in(.72,1.02): tube('rail',[(-L+2*L*q/6,s*(6.86+z*.03),z) for q in range(7)],.024,'metal',8)
        for x in(-L+1.5,-L+4.5,L-4.5,L-1.5):
            cyl('post',(x,s*6.86,.38),(x,s*6.90,1.10),.032,'metal',12)
        for x in(-L+3.01,L-3.01):
            pr=[(6.80+1.9*math.sin(t*1.25)-.0,.30+5.4*t) for t in [q/12 for q in range(13)]]; pr=[(y-1.7*max(0,(z-3.2)/2.5)**2,z) for y,z in pr]
            path=[(V(x,s*y,z),V(0,s*1,0),V(1,0,0)) for y,z in pr]; W=[.30-.17*q/12 for q in range(13)]
            bm=bmesh.new(); rows=[]
            for (p,n1,n2),w in zip(path,W):
                prof=[(-w,-.05),(-w*.8,-.05),(-w*.8,-.13),(w*.8,-.13),(w*.8,-.05),(w,-.05),(w,.05),(w*.8,.05),(w*.8,.13),(-w*.8,.13),(-w*.8,.05),(-w,.05)]; rows.append([bm.verts.new(p+n1*a+n2*b) for a,b in prof])
            for r0,r1 in zip(rows,rows[1:]):
                for q in range(12): bm.faces.new((r0[q],r0[(q+1)%12],r1[(q+1)%12],r1[q]))
            bm.faces.new(rows[0]); bm.faces.new(rows[-1]); finish('arm',bm_mesh(bm),'basalt',.012,1)
            tube('arml',[p-n1*(w+.006) for (p,n1,n2),w in zip(path,W)],.014,'lamp',6)
            rbox('armb',(x,s*6.86,.42),(.62,.44,.06),'metal',.012)
            for bx in(-.24,.24):
                for by in(-.15,.15): bolt((x+bx,s*6.86+by,.45),(0,0,1),.026)
        tube('pipe',[(-L+2*L*q/6,s*7.28,-.05) for q in range(7)],.10,'metal',12); tube('pipe',[(-L+2*L*q/6,s*7.24,-.30) for q in range(7)],.06,'red',10)
        for x in(-L+.8,-.4,L-1.6): plate('clamp',[(6.9,-.40),(7.42,-.40),(7.42,.09),(6.9,.09)],[[(7.28+.105*math.cos(t),-.05+.105*math.sin(t)) for t in [2*pi*q/14 for q in range(14)]],[(7.24+.065*math.cos(t),-.30+.065*math.sin(t)) for t in [2*pi*q/12 for q in range(12)]]],((0,s,0),(0,0,1),(1,0,0),(x,0,0)),-.03,.03,'metal',.004,1)
    bend()
def coil():
    a=pi/18; r=10.0; n=12
    prof=[(-.62,-.50),(-.42,-.66),(.42,-.66),(.62,-.50),(.62,-.16),(.50,-.10),(.50,.10),(.62,.16),(.62,.50),(.42,.66),(-.42,.66),(-.62,.50),(-.62,.16),(-.50,.10),(-.50,-.10),(-.62,-.16)]
    P=[(V(r*math.cos(t),r*math.sin(t),0),V(math.cos(t),math.sin(t),0),V(0,0,1)) for t in [-a+.012+(2*a-.024)*i/n for i in range(n+1)]]; sweep('body',P,prof,'basalt',ang=30)
    for s in(-1,1): sweep('ln',[(p,n1*1,n2) for p,n1,n2 in P],[(s*.51,-.045),(s*.53,-.045),(s*.53,.045),(s*.51,.045)],'lamp')
    for k in(-.62,-.2,.2,.62):   # 箍與線圈
        t=a*k; M=Matrix.Rotation(t,4,'Z')@Matrix.Translation((r,0,0)); o=plate('hoop',[(-.76,-.58),(-.52,-.80),(.52,-.80),(.76,-.58),(.76,.58),(.52,.80),(-.52,.80),(-.76,.58)],[[(-.60,-.50),(-.41,-.645),(.41,-.645),(.60,-.50),(.60,.50),(.41,.645),(-.41,.645),(-.60,.50)]],((1,0,0),(0,0,1),(0,1,0),(0,0,0)),-.13,.13,'metal',.018,2); xf(o,M)
        for x,z,d in((.77,.35,(1,0,0)),(.77,-.35,(1,0,0)),(-.77,.35,(-1,0,0)),(-.77,-.35,(-1,0,0)),(.3,.81,(0,0,1)),(-.3,.81,(0,0,1)),(.3,-.81,(0,0,-1)),(-.3,-.81,(0,0,-1))): b=bolt((x,0,z),d,.05); xf(b,M)
    for k in range(9):
        t=a*(-.16+.04*k); o=tube('w',[(.70*math.cos(q)*1.0,0,.74*math.sin(q)) for q in [2*pi*i/20 for i in range(20)]],.045,'brass',6,closed=True); xf(o,Matrix.Rotation(t,4,'Z')@Matrix.Translation((r,0,0)))
    box('cap',9.0,9.42,-.5,.5,-.28,.28,'metal',.05,2); cyl('noz',(8.55,0,0),(9.05,0,0),.17,'brass',18); lathe('tip',[(.05,0),(.11,.02),(.11,.05),(.05,.07)],'lamp',(8.5,0,-.03),12)
def bench(cx,cy,w=2.4,d=.8,h=.92):
    rbox('top',(cx,cy,h),(w,d,.06),'wood',.012); rbox('lip',(cx,cy+d/2-.02,h+.12),(w,.03,.18),'metal',.006)
    for sx in(-1,1):
        for sy in(-1,1): rbox('leg',(cx+sx*(w/2-.08),cy+sy*(d/2-.08),h/2-.02),(.06,.06,h-.04),'metal',.008); rbox('foot',(cx+sx*(w/2-.08),cy+sy*(d/2-.08),.012),(.12,.12,.024),'rubber',.005)
        rbox('br',(cx+sx*(w/2-.08),cy,.22),(.04,d-.2,.04),'metal',.006)
    rbox('sh',(cx,cy,.24),(w-.18,d-.16,.025),'metal',.005)
def mug(x,y,z,m='paint'): lathe('mug',[(.0,.0),(.036,0),(.040,.006),(.041,.09),(.038,.092),(.036,.012),(.0,.010)],m,(x,y,z),24); tube('mh',[(x+.040+.028*math.sin(t),y,z+.048+.028*math.cos(t)*-1) for t in [pi*q/8 for q in range(9)]],.005,m,6)
def book(x,y,z,w,d,h,rz,m): 
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')
    for nm,b in(('c0',(-w/2,w/2,-d/2,d/2,0,.004)),('c1',(-w/2,w/2,-d/2,d/2,h-.004,h)),('sp',(-w/2,-w/2+.004,-d/2,d/2,0,h))): xf(box(nm,*b,m,.001,1),M)
    xf(box('pg',-w/2+.006,w/2-.005,-d/2+.005,d/2-.005,.004,h-.004,'paper',0),M)
def lamparm(x,y,z,ry=0):
    lathe('lb',[(0,0),(.09,0),(.10,.012),(.09,.03),(.02,.035),(.018,.05),(0,.05)],'basalt',(x,y,z),28); a,b,c=V(x,y,z+.04),V(x-.14,y+.06,z+.42),V(x+.20,y-.10,z+.60); cyl('l1',a,b,.009,'metal',10); cyl('l2',b,c,.009,'metal',10); cyl('lj',b-V(0,.025,0),b+V(0,.025,0),.018,'brass',14)
    d=V(.35,-.25,-.9).normalized(); o=lathe('ls',[(.022,-.06),(.03,-.05),(.085,.06),(.087,.062),(.080,.060),(.024,-.045),(.0,-.045)],'red',segs=28); xf(o,Matrix.Translation(c+d*.05)@d.to_track_quat('Z','Y').to_matrix().to_4x4()); o=lathe('bulb',[(0,0),(.05,.005),(.055,.02),(0,.03)],'lamp',segs=20); xf(o,Matrix.Translation(c+d*.05)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
def s8a():
    random.seed(1); w=.62   # 出發前的月台：四座置物櫃，一扇門開著，靴子與背包還在等人
    for i in range(4):
        x=-2.2+i*w; plate('lk',[(-w/2+.004,.08),(w/2-.004,.08),(w/2-.004,2.12),(-w/2+.004,2.12)],[],((1,0,0),(0,0,1),(0,1,0),(x,1.0,0)),.5,.52,'paint',.004,1)
        for sx in(-1,1): box('ls',x+sx*(w/2-.004)-.01,x+sx*(w/2-.004)+.01,.95,1.52,.08,2.12,'paint',.004,1)
        box('lt',x-w/2,x+w/2,.94,1.53,2.10,2.14,'paint',.008); box('lbm',x-w/2,x+w/2,.94,1.53,.05,.09,'paint',.006); box('shf',x-w/2+.02,x+w/2-.02,.98,1.50,1.70,1.715,'metal',.003,1)
        hinge=Matrix.Translation((x-w/2+.012,.945,0))@Matrix.Rotation(-1.9 if i==2 else 0,4,'Z')
        d=plate('dr',[(0,.10),(w-.024,.10),(w-.024,2.09),(0,2.09)],[[(.18+.0,1.84+q*.05),(w-.2,1.84+q*.05),(w-.2,1.86+q*.05),(.18,1.86+q*.05)] for q in range(4)],((1,0,0),(0,0,1),(0,-1,0),(0,0,0)),0,.022,'red' if i==2 else 'paint',.004,1); xf(d,hinge)
        for z in(.35,1.85): xf(cyl('hg',(0,-.012,z-.05),(0,-.012,z+.05),.011,'metal',10),hinge)
        xf(box('hd',w-.10,w-.075,-.055,-.02,1.05,1.22,'metal',.006),hinge); xf(box('tag',.20,.40,-.0255,-.022,1.60,1.68,'brass',.001,1),hinge)
    box('kick',-2.52,-.02,1.0,1.5,0,.06,'basalt',.006)
    # 長椅
    for k in range(4): box('sl',.45,2.75,.86+k*.12,.965+k*.12,.43,.465,'wood',.008)
    for x in(.75,2.45): 
        plate('bl',[(.84,0),(.92,0),(.98,.36),(1.24,.36),(1.30,0),(1.38,0),(1.33,.43),(.89,.43)],[],((0,1,0),(0,0,1),(1,0,0),(x,0,0)),-.03,.03,'basalt',.006); 
        for y in(.88,1.34): bolt((x,y,.0),(0,0,1),.012)
    def boot(x,y,rz):
        M=Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z'); P=[]
        for z,cx,rx,ry in((0,.06,.15,.052),(.03,.06,.155,.056),(.07,.05,.145,.055),(.11,.02,.105,.052),(.16,-.015,.070,.050),(.24,-.022,.064,.052),(.32,-.022,.070,.057),(.335,-.022,.066,.053),(.325,-.022,.056,.044),(.20,-.022,.050,.04)): P.append([(cx+rx*math.cos(t),ry*math.sin(t)*(1+.12*math.cos(t)),z) for t in [2*pi*q/20 for q in range(20)]])
        bm=bmesh.new(); rs=[[bm.verts.new(p) for p in r] for r in P]
        for a,b in zip(rs,rs[1:]):
            for q in range(20): bm.faces.new((a[q],a[(q+1)%20],b[(q+1)%20],b[q]))
        bm.faces.new(rs[0]); bm.faces.new(rs[-1]); xf(finish('boot',bm_mesh(bm),'rubber',0,ang=40),M); xf(box('sole',-.10,.215,-.058,.058,-.0,.022,'cloth',.01),M)
    boot(1.05,.55,-1.45); boot(1.27,.50,-1.7)
    # 背包與保溫瓶
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=6,use_grid_fill=True)
    for v in bm.verts:
        p=v.co*2; n=p.normalized(); q=p.lerp(n*1.18,.42); v.co=V(q.x*.17,q.y*.11,q.z*.24)*(1+.05*noise.noise(p*1.6)); 
    xf(finish('pack',bm_mesh(bm),'cloth',0,ang=60),Matrix.Translation((2.15,1.08,.70))@Matrix.Rotation(.2,4,'Z')@Matrix.Rotation(-.10,4,'X')); rbox('pk2',(2.13,.96,.62),(.22,.06,.17),'cloth',.025,.2); tube('strap',[(2.05+.02*math.sin(q),1.19,.90-.05*q) for q in range(8)],.012,'rubber',6)
    lathe('th',[(0,0),(.038,0),(.041,.008),(.041,.20),(.036,.215),(.034,.22),(.034,.275),(.030,.285),(0,.285)],'metal',(1.62,1.05,.467),24)
    # 停住的發車看板
    for x in(-.0,2.9): cyl('bp',(x+.0,1.72,0),(x,1.72,3.35),.045,'metal',16); rbox('bpf',(x,1.72,.02),(.26,.26,.04),'metal',.008); [bolt((x+a,1.72+b,.04),(0,0,1),.014) for a in(-.09,.09) for b in(-.09,.09)]
    box('bd',-.12,3.02,1.62,1.80,2.45,3.30,'basalt',.02)
    for r in range(4):
        for c in range(16): x=.0+c*.186; box('fl',x,x+.17,1.605,1.618,2.50+r*.195,2.585+r*.195,'rubber',.003,1); box('fl',x,x+.17,1.605-(.012 if random.random()<.07 else 0),1.618,2.59+r*.195,2.675+r*.195,'rubber',.003,1)
    box('bdl',-.08,2.98,1.60,1.625,2.455,2.47,'lamp',0)
def s8b():
    random.seed(2); bench(0,1.0,2.6,.85); lamparm(-1.05,1.22,.952); mug(.82,.78,.952)
    book(.30,.84,.95,.21,.28,.026,.25,'red'); book(.32,.85,.976,.19,.26,.018,.05,'cloth'); box('sheet',-.45,.12,.72,1.12,.951,.953,'paper',0); cyl('pen',(-.02,.78,.957),(.10,.86,.957),.0045,'red',8)
    cyl('roll',(.95,1.28,.985),(1.25,1.10,.985),.032,'paper',18)
    # 組到一半的原型：剖開的球形核心、旋臂與晶格
    c=V(-.45,1.12,1.20); lathe('pb',[(0,0),(.13,0),(.14,.015),(.12,.04),(.03,.05),(.025,.10),(0,.10)],'metal',(c.x,c.y,.952),32)
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=20,radius=.155); 
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x>.02 and v.co.y<-.01],context='VERTS'); me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o=finish('core',me,'paint',0,ang=50); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.012; me2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me2; xf(o,Matrix.Translation(c))
    for k in range(5): tube('cr',[c+V((.03+.022*k)*math.cos(t),(.03+.022*k)*math.sin(t),-.05+.025*k) for t in [2*pi*q/28 for q in range(28)]],.004,'brass',6,True)
    lathe('ck',[(0,-.03),(.02,-.02),(.028,0),(.02,.02),(0,.03)],'lamp',tuple(c),16)
    for q in range(6): t=2*pi*q/6; cyl('scr',(.12+.05*math.cos(t),1.22+.05*math.sin(t),.952),(.12+.05*math.cos(t),1.22+.05*math.sin(t),.968),.007,'brass',8)
    # 虎鉗
    box('v1',1.05,1.25,.60,.80,.95,1.0,'basalt',.01); box('v2',1.06,1.10,.585,.80,1.0,1.10,'basalt',.008); box('v3',1.15,1.19,.585,.80,1.0,1.10,'basalt',.008); cyl('v4',(1.19,.69,1.03),(1.33,.69,1.03),.012,'metal',12); cyl('v5',(1.325,.60,1.03),(1.325,.78,1.03),.007,'metal',8)
    # 工具櫃，第二格沒關好
    box('tb',1.75,2.55,.72,1.32,.10,.98,'red',.012); 
    for i in range(5): dy=-.20 if i==1 else 0; z=.14+i*.165; box('td',1.785,2.515,.695+dy,1.25+dy,z,z+.145,'red',.008); box('tdh',1.85,2.45,.668+dy,.690+dy,z+.10,z+.118,'metal',.005)
    for x in(1.85,2.45):
        for y in(.80,1.24): o=lathe('cs',[(.0,-.018),(.045,-.018),(.05,-.010),(.05,.010),(.045,.018),(0,.018)],'rubber',segs=18); xf(o,Matrix.Translation((x,y,.05))@Matrix.Rotation(pi/2,4,'Y')); box('cf',x-.03,x+.03,y-.03,y+.03,.09,.105,'metal',.003,1)
    for k in range(3): cyl('tl',(1.90+k*.17,.62,.34+.10),(1.98+k*.17,.78,.34+.10),.010+.004*k,'metal',10)
    # 凳子推開了、線盤、地上的電纜
    sx,sy=-.35,.05; lathe('st',[(0,.60),(.16,.60),(.175,.61),(.175,.64),(.16,.655),(0,.655)],'wood',(sx,sy,0),32)
    for q in range(4): t=pi/4+q*pi/2; cyl('sl',(sx+.10*math.cos(t),sy+.10*math.sin(t),.60),(sx+.21*math.cos(t),sy+.21*math.sin(t),0),.013,'metal',10)
    tube('sr',[(sx+.165*math.cos(t),sy+.165*math.sin(t),.24) for t in [2*pi*q/28 for q in range(28)]],.008,'metal',8,True)
    M=Matrix.Translation((-2.15,.95,.36))@Matrix.Rotation(.3,4,'Z')@Matrix.Rotation(pi/2,4,'X')
    for z in(-.22,.20): xf(lathe('sd',[(.05,z),(.355,z),(.36,z+.005),(.36,z+.018),(.355,z+.022),(.05,z+.022)],'wood',segs=40),M)
    for k in range(7): xf(tube('sw',[((.23+.012*(k%2))*math.cos(t),(.23+.012*(k%2))*math.sin(t),-.18+k*.058) for t in [2*pi*q/30 for q in range(30)]],.028,'rubber',8,True),M)
    tube('fc',[(-1.98,.66,.14),(-1.9,.52,.03),(-1.6,.34,.022),(-1.2,.42,.022),(-.95,.70,.022),(-1.0,1.05,.022),(-1.12,1.30,.03),(-1.15,1.36,.5),(-1.12,1.30,.95)],.016,'rubber',8)
    # 牆板：掛著的草圖、日曆停在那一天
    box('wb',-1.35,1.35,1.52,1.56,1.05,2.25,'metal',.01)
    for x in(-1.25,1.25): box('wp',x-.03,x+.03,1.55,1.62,0,2.32,'basalt',.008)
    for (x,z,w,h,r) in((-.95,1.75,.42,.56,.03),(-.42,1.82,.36,.48,-.05),(.05,1.62,.50,.36,.02),(.55,1.86,.30,.42,-.02)): o=box('pp',-w/2,w/2,1.512,1.514,-h/2,h/2,'paper',0); xf(o,Matrix.Translation((x,0,z))@Matrix.Rotation(r,4,'Y')); o=cyl('pin',(x,1.500,z+h/2-.03),(x,1.514,z+h/2-.03),.009,'red',10)
    box('cal',.92,1.20,1.50,1.515,1.62,1.98,'paper',.002,1); box('calh',.92,1.20,1.495,1.512,1.92,1.98,'red',.002,1); 
    for r in range(4):
        for q in range(7): box('cd',.94+q*.036,.965+q*.036,1.4985,1.5005,1.65+r*.06,1.68+r*.06,'red' if (r,q)==(1,3) else 'cloth',0)
def s8c():
    random.seed(3); c=V(-.6,1.0,0); r=1.25   # 最後一株植物：圓頂框架，一張椅子朝外坐著看家的方向
    ph=(1+5**.5)/2; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); E=[(e.verts[0].co.copy(),e.verts[1].co.copy()) for e in bm.edges if min(e.verts[0].co.z,e.verts[1].co.z)>-.05]; N=[v.co.copy() for v in bm.verts if v.co.z>-.05]; bm.free(); b=V(c.x,c.y,.42)
    for p,q in E: cyl('gs',b+p,b+q,.014,'metal',8)
    for p in N: xf(lathe('gn',[(0,-.012),(.035,-.012),(.04,0),(.035,.012),(0,.012)],'brass',segs=12),Matrix.Translation(b+p)@p.to_track_quat('Z','Y').to_matrix().to_4x4())
    lathe('gb',[(0,0),(r+.10,0),(r+.13,.03),(r+.13,.34),(r+.08,.40),(r-.06,.42),(r-.10,.36),(0,.36)],'basalt',(c.x,c.y,0),56); tube('gl',[(c.x+(r+.135)*math.cos(t),c.y+(r+.135)*math.sin(t),.30) for t in [2*pi*q/56 for q in range(56)]],.010,'lamp',6,True)
    lathe('so',[(0,.37),(r-.12,.37),(r-.4,.43),(.5,.47),(0,.50)],'soil',(c.x,c.y,0),40)
    def branch(p,d,l,rr,k):
        q=p+d*l; m=(p+q)/2+V(random.uniform(-1,1),random.uniform(-1,1),0)*l*.10; tube('tr',[p,m,q],rr,'wood',7)
        if k==0:
            for s in range(7): leaf(q+V(random.uniform(-1,1),random.uniform(-1,1),random.uniform(-.6,.8))*.10)
            return
        for s in range(2 if k<3 else 3): t=random.uniform(0,2*pi); nd=(d+V(math.cos(t),math.sin(t),.25)*.62).normalized(); branch(q,nd,l*.72,rr*.66,k-1)
    def leaf(p):
        t=random.uniform(0,2*pi); s=random.uniform(.05,.085); bm=bmesh.new(); A=[bm.verts.new(x) for x in((0,0,0),(.35,.22,.06),(.75,.18,.05),(1,0,-.06),(.75,-.18,.05),(.35,-.22,.06),(.5,0,-.02))]
        for i,j in((0,1),(1,2),(2,3),(3,4),(4,5),(5,0)): bm.faces.new((A[i],A[j],A[6]))
        xf(finish('lf',bm_mesh(bm),'plant',0,ang=80),Matrix.Translation(p)@Matrix.Rotation(t,4,'Z')@Matrix.Rotation(random.uniform(-.5,.7),4,'Y')@Matrix.Scale(s,4))
    branch(V(c.x,c.y,.45),V(.05,.02,1).normalized(),.34,.028,3)
    # 椅子
    x,y=1.55,.75; M=Matrix.Translation((x,y,0))@Matrix.Rotation(2.6,4,'Z')
    xf(box('se',-.24,.24,-.22,.24,.43,.465,'wood',.012),M)
    for a,bb in((-.21,-.19),(.21,-.19)): xf(cyl('cl',(a,bb,0),(a,bb,.44),.017,'metal',10),M)
    for a in(-.21,.21): xf(tube('cbk',[(a,.22,0),(a,.22,.44),(a,.27,.75),(a,.31,.95)],.017,'metal',10),M)
    for z in(.70,.80,.90): xf(box('cs',-.22,.22,.255+(z-.7)*.2,.275+(z-.7)*.2,z-.035,z+.035,'wood',.008),M)
    o=box('ob',-.13,.13,-.10,.09,.467,.482,'paper',.002,1); xf(o,M); o=box('obc',-.135,.135,-.105,.095,.463,.468,'red',.001,1); xf(o,M)
    # 毯子搭在椅背
    bm=bmesh.new(); G=[]
    for i in range(15):
        row=[]
        for j in range(15):
            u=-.24+.40*i/14; t=j/14; s=t*1.0-.42; yy=.31+(.035 if s>0 else -.035)*min(1,abs(s)*8)+.012*math.sin(i*1.3+j*.5); zz=.975-abs(s)*.9+.006*math.sin(i*1.1); row.append(bm.verts.new((u+.02*math.sin(j*.7),yy,zz)))
        G.append(row)
    for i in range(14):
        for j in range(14): bm.faces.new((G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]))
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o=finish('bl',me,'cloth',0,ang=60); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.012; me2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=me2; xf(o,M)
    # 澆水壺
    lathe('wc',[(0,0),(.095,0),(.10,.01),(.085,.19),(.06,.215),(.055,.215),(.075,.18),(.088,.02),(0,.015)],'metal',(.72,.35,0),28); tube('wsp',[(.80,.35,.05),(.92,.35,.14),(1.02,.35,.25)],.014,'metal',8); lathe('wr',[(0,0),(.03,.02),(.032,.026),(0,.028)],'brass',(1.02,.35,.245),16); tube('wh',[(.66+.0,.35,.20),(.58,.35,.24),(.545,.35,.15),(.60,.35,.05),(.63,.35,.04)],.008,'metal',8); mug(1.95,1.05,0,'red')
ASSETS=dict(deck=deck,coil=coil,s8a=s8a,s8b=s8b,s8c=s8c)
