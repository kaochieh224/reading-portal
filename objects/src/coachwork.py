"""Wheels, glazing and pressed trim. The longitudinal direction is +X."""
from metalwork import *

WINDOW="Glass.Scout"
DOVE="Paint.Dove"
DUST="Metal.Dust"
JADE="Paint.Jade"
CAB="Paint.Cab"


def tyre(p,c,r,width,s,style="chrome",road=0):
    """A loaded tyre, with profile and brake hub scaled from the axle."""
    x,y,z=c
    t=width*.5
    if p.near:
        prof=[(.57,-.72),(.77,-1),(.91,-.98),(.986,-.72),(1,-.43),
              (1,.49),(.979,.78),(.884,1),(.776,1.04),(.64,1),(.55,.77)]
    elif p.mid:prof=[(.7,-1),(1,-.57),(1,.68),(.84,1),(.55,.89)]
    else:prof=[(.996,-.9),(.996,.9)]
    n=p.q(19 if style=="spoke" else 25,13,7)
    bands=({8:DOVE,9:WARM} if p.near else {3:DOVE}) if style=="chrome" else {}
    outer=p.l(TREAD,c,[(r*a,b*t) for a,b in prof],(0,0,s),n=n,bands=bands,crease=60)
    # The odd number of segments puts a pair of points on the road.
    nodes=sorted({round(q[1],6) for q in outer.vertices})
    seat=max(road+.001,min(road+.07*r,nodes[1]))
    if p.far:seat=road+r*.101
    elif p.mid:seat=road+r*.097
    outer.transform(lambda a,b,d:(a,max(0,b-seat)+road,d))
    mottled(outer,lambda x,y,z:.82*max(0,1-(y-road)/(.95*r)),(.57,.51,.37))
    if not p.hi:return
    hub=add(c,(0,0,s*t*.77))
    if style=="spoke":
        p.d(CAST,c,r*.72,width*1.07,Z,n=(20,10,5),bevel=0)
        if p.near:
            for i in range(10):
                a=TAU*i/10
                p.rod(DUST,(x+r*.12*cos(a),y+r*.12*sin(a),z+s*t*1.29),
                      (x+r*.74*cos(a),y+r*.74*sin(a),z+s*t*1.07),.031*r,n=5,bevel=0)
        p.d(COLD,hub,r*.21,t*1.95,Z,n=(12,7,4),bevel=0)
    else:
        p.l(ANTHRACITE,hub,[(r*.61,-.28*t),(r*.579,.15*t),(r*.48,.21*t),
            (r*.37,.41*t),(r*.23,.52*t)] if p.near else [(r*.61,-.31*t),(r*.47,.33*t)],
            (0,0,s),n=(19,10,5),bands={0:WARM,2:COLD,3:ALU})
        if p.near:
            p.d(WARM,add(c,(0,0,s*t*1.32)),r*.161,t*.21,Z,n=11,bevel=0)
    return outer


def pillar(p,a,b,width,mat=COLD,n=(7,4,3)):
    return p.rod(mat,a,b,width/2,n=n,bevel=0)


def nose_lamp(p,c,r,lit=False,axis=X):
    loc=frame(c,axis)
    p.d(COLD,c,r,r*.71,axis,n=(17,9,5),bevel=0)
    if p.hi:
        p.d("Light.Shade" if lit else DOVE,loc(0,0,.39*r),r*.824,.23*r,axis,n=(16,8,4),bevel=0)
    if p.near:
        p.l("Glass.Cornea",c,[(r*.84,r*.36),(r*.89,r*.45),(r*.77,r*.55),(r*.37,r*.69),
            (0,.72*r)],axis,n=17,crease=66)

