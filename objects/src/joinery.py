"""Sectioned joinery, formed stock and hardware. Units are millimetres."""
from fittings import *
from wear import *


def closed_loft(p, mat, rings, bands=None, crease=54, weighted=True):
    """Bend a closed profile around a hollow perimeter, with no cap across the void."""
    part=Part("return",mat,crease,weighted)
    rows=[[part.vertex(v) for v in ring] for ring in rings]
    for j,a in enumerate(rows):
        stitch(part,a,rows[(j+1)%len(rows)],(bands or {}).get(j))
    return p.put(part)


def moulding(p, c, width, height, rail, depth, mat=WALNUT, top=None, axis=Z, radius=None):
    """Profile from the outside of a mitred frame to the rabbet on its inside."""
    r=rail
    profile=([(0,-.43),(.035,.21),(.085,.44),(.17,.51),(.235,.42),
              (.3,.18),(.46,.1),(.68,.06),(.81,.18),(.9,.32),(.96,.21),
              (1,.08),(1,-.45),(.13,-.5)]
             if p.near else [(0,-.5),(0,.45),(.23,.5),(.72,.16),(1,.21),(1,-.5)]
             if p.mid else [(0,-.5),(0,.5),(1,.5),(1,-.5)])
    face=frame(c,axis)
    rings=[]
    for u,z in profile:
        curve=max(.1,(radius-u*r)) if radius else 0
        outline=rounded_rect(width-2*u*r,height-2*u*r,curve,p.q(6,2,0))
        rings.append([face(x,y,z*depth) for x,y in outline])
    indices=[2,3,8,9] if p.near else [1,3] if p.mid else []
    return closed_loft(p,mat,rings,{j:top or mat for j in indices})


def hinge(p, c, width, height, mat="Alloy.Tin", axis=Z):
    """Pair of leaves, rolled knuckles and pin, on a vertical split."""
    x,y,z=c
    loc=frame(c,axis)
    t=.063*width
    if p.far:return
    for s in SIGNS:
        p.b(mat,loc(s*width*.241,0,0),(.43*width,height,t),width*.046,axis=axis,steps=(2,0,0))
        if p.near:
            for a in SIGNS:p.screw(loc(s*width*.32,a*height*.32,t*.49),.064*width,axis,mat)
    pin=unit(sub(loc(0,1,0),c))
    p.d("Alloy.Blackened",loc(0,0,t*.57),t*.95,height*1.03,pin,n=(12,6,3))
    if p.near:
        for i in (-1,0,1):
            p.d(mat,loc(0,i*height/3,t*.58),t*1.55,.311*height,pin,n=10)


def formed(p, mat, spine, width, thickness, across=Z, edge=None, steps=(2,1,0)):
    """Rolled rectangular stock along a curve in a plane, with rounded arrises."""
    sec=[]
    for i,pt in enumerate(spine):
        d=sub(spine[min(i+1,len(spine)-1)],spine[max(i-1,0)])
        up=unit(cross(across,d))
        w=width[i] if isinstance(width,list) else width
        profile=rounded_rect(w,thickness,(edge or min(w,thickness)*.26),p.count(steps))
        sec.append([point(pt,across,x,up,y) for x,y in profile])
    return p.loft(mat,sec,crease=65)


def loft_spline(samples, steps):
    """Cubic interpolation of measured cross sections in drawing order."""
    rows=[]
    for i,(a,b) in enumerate(zip(samples,samples[1:])):
        left=samples[max(0,i-1)]
        right=samples[min(i+2,len(samples)-1)]
        for j in range(steps):
            t=j/steps
            rows.append(tuple(y+(.5*t)*((z-x)+t*((2*x-5*y+4*z-w)+t*(-x+3*y-3*z+w)))
                        for x,y,z,w in zip(left,a,b,right)))
    return rows+[samples[-1]]


def chafe(p, c, xz, axis=Y, raw="Timber.Scrape", angle=0):
    rubs(p,c,xz,raw,axis,angle,5)
    if p.near:
        scar(p,c,.88*xz[0],.068*xz[1],"Dust.Seam",axis,angle+1.7)


def footing(p,w,d,h,mat,cap,foot=0):
    p.slab(mat,(0,h*.36,0),(w,h*.72,d),.129*min(w,d))
    p.slab(cap,(0,h*.81,0),(w*.92,h*.38,d*.91),.1*min(w,d))
    if p.hi and foot:
        p.pads((0,.01,0),(.77*w,.76*d),foot,h*.24)

