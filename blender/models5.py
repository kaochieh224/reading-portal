"""世界 8 補件：象徵物件的對接座（三支磁力臂托住漂浮的物件）與船塢中軸燈脊"""
import bpy,bmesh,math,random
from mathutils import Vector as V,Matrix
import geo
from geo import *
import models3
from models3 import *
def cradle():
    random.seed(4); lathe('bs',[(0,0),(.86,0),(.90,.02),(.90,.07),(.84,.11),(.62,.13),(.58,.17),(.50,.18),(0,.18)],'basalt',(0,0,0),56); tube('bl',[(.60*math.cos(t),.60*math.sin(t),.148) for t in [2*pi*q/56 for q in range(56)]],.013,'lamp',6,True)
    for q in range(12): t=2*pi*q/12; bolt((.74*math.cos(t),.74*math.sin(t),.118),(0,0,1),.022)
    lathe('hub',[(.10,.18),(.30,.18),(.32,.20),(.32,.25),(.26,.29),(.16,.30),(.14,.27),(.10,.27)],'metal',(0,0,0),40); lathe('em',[(0,.20),(.10,.20),(.115,.215),(.10,.235),(0,.235)],'lamp',(0,0,0),28)
    for k in range(3):   # 三支彎臂，末端是電磁鐵
        M=Matrix.Rotation(2*pi*k/3+pi/2,4,'Z'); pr=[(.40+.46*math.sin(t*pi*.62),.16+.98*t) for t in [q/11 for q in range(12)]]
        bm=bmesh.new(); rows=[]
        for q,(x,z) in enumerate(pr):
            a=pr[max(0,q-1)]; b=pr[min(11,q+1)]; d=V(b[0]-a[0],0,b[1]-a[1]).normalized(); n=V(d.z,0,-d.x); w=.085-.042*q/11; h=.050-.018*q/11; c=V(x,0,z); y=V(0,1,0); rows.append([bm.verts.new(c+n*u+y*v) for u,v in((-h,-w*.6),(-h*.6,-w),(h*.6,-w),(h,-w*.6),(h,w*.6),(h*.6,w),(-h*.6,w),(-h,w*.6))])
        for r0,r1 in zip(rows,rows[1:]):
            for q in range(8): bm.faces.new((r0[q],r0[(q+1)%8],r1[(q+1)%8],r1[q]))
        bm.faces.new(rows[0]); bm.faces.new(rows[-1]); xf(finish('arm',bm_mesh(bm),'paint',.006,1),M)
        e=V(pr[-1][0],0,pr[-1][1]); xf(cyl('mag',e+V(.05,0,-.02),e+V(-.13,0,.06),.060,'metal',20),M); xf(cyl('mag2',e+V(-.128,0,.059),e+V(-.145,0,.067),.040,'lamp',16),M)
        for s in(.25,.45,.65): i=int(s*11); x,z=pr[i]; xf(tube('ho',[(x+.10*math.cos(t)*.75,.12*math.sin(t),z+.02*math.cos(t)) for t in [2*pi*q/16 for q in range(16)]],.012,'brass',6,True),M)
        xf(tube('cb',[(.31,.05,.24),(.42,.10,.26),(.56,.09,.38),(.70,.075,.62),(.80,.06,.90),(.84,.03,1.06)],.016,'rubber',7),M); xf(box('ft',.30,.52,-.13,.13,.115,.20,'metal',.012),M); [xf(bolt((.47,s*.10,.20),(0,0,1),.014),M) for s in(-1,1)]
    tube('cbl',[(0,-.84,.05),(.05,-1.05,.03),(-.06,-1.35,.022),(.02,-1.7,.02)],.030,'rubber',8); box('pl',-.26,.26,.885,.915,.02,.085,'brass',.004,1)
def spine():   # 一段 8 公尺的燈脊桁架，沿 Y 排列
    for t in [2*pi*q/6 for q in range(6)]: box('x',0,0,0,0,0,0,'metal',0) if False else cyl('lg',(1.5*math.cos(t),-4,1.5*math.sin(t)),(1.5*math.cos(t),4,1.5*math.sin(t)),.085,'metal',10)
    for y in(-3.9,-2,0,2,3.9):
        P=[(1.5*math.cos(t),y,1.5*math.sin(t)) for t in [2*pi*q/6 for q in range(6)]]
        for a,b in zip(P,P[1:]+P[:1]): cyl('rg',a,b,.055,'basalt',8)
        for p in P: lathe_=box('nd',p[0]-.13,p[0]+.13,p[1]-.13,p[1]+.13,p[2]-.13,p[2]+.13,'basalt',.03)
    for k in range(4):
        y0=-3.9+k*1.95
        for q in range(6): a=2*pi*q/6; b=2*pi*(q+1)/6; cyl('dg',(1.5*math.cos(a),y0,1.5*math.sin(a)),(1.5*math.cos(b),y0+1.95,1.5*math.sin(b)),.032,'metal',7)
    cyl('tube',(0,-3.7,0),(0,3.7,0),.62,'lamp',24)
    for y in(-3.7,3.7): cyl('cp',(0,y-.12,0),(0,y+.12,0),.78,'metal',24)
    for y in(-3.7,3.7):
        for q in range(6): t=2*pi*q/6; cyl('sk',(.72*math.cos(t),y,.72*math.sin(t)),(1.47*math.cos(t),y+(.2 if y>0 else -.2),1.47*math.sin(t)),.04,'metal',8)
    for y in(-2.4,0,2.4): tube('hp',[(.70*math.cos(t),y,.70*math.sin(t)) for t in [2*pi*q/30 for q in range(30)]],.05,'metal',8,True)
ASSETS.update(cradle=cradle,spine=spine)
