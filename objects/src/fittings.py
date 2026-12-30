"""Shared assemblies. Dimensions follow the object's own drawings in mm."""
from workshop import *


def handle(p, c, width, height, radius, mat=LEATHER, ends=BRASS, axis=Z):
    loc=frame(c,axis)
    w=width*.5
    r=min(height*.57,width*.18)
    k=p.q(8,3,1)
    pts=[loc(-w,0,0)]
    for side in SIGNS:
        for j in range(k+1):
            a=(j/k if side<0 else 1-j/k)*pi/2
            pts.append(loc(side*(w-r+r*cos(a)),height-r+r*sin(a),0))
    pts.append(loc(w,0,0))
    p.wire(mat,pts,radius,n=(10,6,4))
    if p.hi:
        for s in SIGNS:
            p.d(ends,loc(s*w,0,0),radius*1.6,radius*1.65,
                unit(sub(loc(0,1,0),c)),n=(12,7,4))


def latch(p,c,r,metal=BRASS,axis=Z):
    local=frame(c,axis)
    p.b(metal,c,(r*2,r*2.5,r*.45),r*.15,axis=axis,steps=(2,0,0))
    if p.hi:
        p.b(GUN,local(0,.1*r,r*.24),(1.46*r,1.52*r,.24*r),.15*r,axis=axis,steps=(2,0,0))
        p.b(metal,local(0,.44*r,.42*r),(1.11*r,1.85*r,.33*r),.1*r,axis=axis,steps=(2,0,0))
        p.screw(local(0,-r*.84,r*.23),.19*r,axis=axis,mat=SATIN)


def wheel(p, c, radius, depth, spokes=8, tyre=GRIP, hub=SATIN, metal=IRON, axis=Z,
          thickness=.21, n=(44,20,8)):
    loc=frame(c,axis)
    r=radius
    k=p.count(n)
    inner=r*(1-thickness)
    p.r(tyre,c,r,inner,depth,axis,k,start=pi/k)
    p.d(hub,c,r*.19,depth*1.39,axis,(24,10,5))
    if p.hi:
        p.r(metal,c,inner+r*.018,inner*.89,depth*.75,axis,(36,14,6),bevel=0)
        for j in range(spokes):
            x,y=radial(j,spokes,1)
            a,b=loc(x*r*.15,y*r*.15,0),loc(x*inner*.94,y*inner*.94,0)
            p.rod(hub,a,b,r*.035,n=(8,4,3),bevel=0)
        for s in SIGNS:
            p.d(metal,loc(0,0,s*depth*.71),.113*r,depth*.19,axis,6)
            p.screw(loc(0,0,s*depth*.8),.058*r,mul(axis,s),BRASS)
    else:
        for j in range(2):
            p.b(hub,c,(inner*2.06,r*.09,depth*.31),0,0,axis=axis,roll=j*90)


def grille(p, c, w,h, count, mat=BLACK, axis=Z, vertical=False):
    if p.far: return
    loc=frame(c,axis)
    for i in range(count):
        s=(i+.5)/count-.5
        pos=loc(w*s,0,0) if vertical else loc(0,h*s,0)
        a,b=(w/count*.56,h) if vertical else (w,h/count*.56)
        p.b(mat,pos,(a,b,min(w,h)*.04),min(a,b)*.41,axis=axis,steps=(2,0,0))


def stitched(p, a,b,n,color=LINEN,rad=.56):
    if not p.near:return
    for i in range(n):
        p.rod(color,mix(a,b,i/n),mix(a,b,(i+.66)/n),rad,n=5,bevel=0)


def stand(p, width, depth, height, mat=GUN, top=SATIN):
    p.slab(mat,(0,height*.32,0),(width,height*.64,depth),min(width,depth)*.13)
    p.slab(top,(0,height*.76,0),(width*.92,height*.48,depth*.91),min(width,depth)*.12)
    if p.near:
        p.bolts(0,height,0,width*.73,depth*.69,min(width,depth)*.032,axis=Y)
