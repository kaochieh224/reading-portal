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


def mark(p,c,word,h,mat=INK,axis=Z,angle=0,thick=.11,pitch=.89):
    """Raised, single-stroke type with no backing plate. Use on flat stock."""
    if not p.near:return
    from lettering import GLYPHS, PATHS
    loc=frame(c,axis,radians(angle))
    w=h*thick
    for j,ch in enumerate(word):
        for stroke in PATHS[GLYPHS.index(ch)].split():
            points=[((j-(len(word)-1)/2)*h*pitch+(int(a)-2)*h*.158,(3-int(b))*h/6)
                    for a,b in zip(stroke[::2],stroke[1::2])]
            for (x,y),(u,v) in zip(points,points[1:]):
                p.b(mat,loc(.5*(x+u),.5*(y+v),0),(hypot(u-x,v-y)+.71*w,w,.31*w),
                    0,0,roll=angle+atan2(v-y,u-x)*180/pi,axis=axis)


def pot(p,c,r,axis=Z,mat="Alloy.Tin",knob="Resin.Polish",value=30):
    """Panel-mounted potentiometer with knurled edge and enamel index."""
    face=frame(c,axis)
    p.d(mat,c,1.14*r,.35*r,axis,n=(30,13,5))
    p.d(knob,face(0,0,.45*r),r,.75*r,axis,n=(29,13,5))
    if p.near:
        flutes(p,face(0,0,.43*r),r,.49*r,19,axis,mat,.049)
        u,v=radial(value,360,r*.64)
        p.b(IVORY,face(u,v,.824*r),(.13*r,.58*r,.043*r),.03*r,roll=-value,axis=axis,steps=1)
        tarnish(p,face(0,0,.16*r),1.08*r,axis,fill="Dust.Seam",steps=5)


def flange(p,c,r,axis=Z,n=6,mat="Alloy.Pitted",hole=.55):
    """A drilled flange for a spigot, pipe, wheel or inspection window."""
    p.r(mat,c,r,r*hole,.165*r,axis,n=(46,18,7))
    if p.near:
        face=frame(c,axis)
        for i in range(n):
            x,y=radial(i,n,(1+hole)*.5*r)
            p.d("Alloy.OldNickel",face(x,y,.112*r),r*.068,.085*r,axis,n=6)
            tarnish(p,face(x,y,.0825*r),r*.089,axis,steps=3)


def lens(p,c,r,length,axis=Z,barrel="Alloy.Blackened",glass=LENS,trim="Alloy.Tin"):
    """Optical cell, external focus tube and nested retaining rings."""
    loc=frame(c,axis)
    contour=[(.84,-.08),(.98,.02),(1,.19),(.96,.23),(.92,.27),(.93,.65),
             (1,.69),(1,.96),(.96,1),(.81,1),(.78,.92),(.74,.76)]
    if p.far:contour=[(1,-.05),(1,.99)]
    p.l(barrel,c,[(r*x,length*h) for x,h in contour],axis,n=(42,18,7),bands={2:trim,6:GRIP,8:trim})
    if p.hi:
        p.d(glass,loc(0,0,length*.776),.755*r,.095*length,axis,n=(42,16,7))
        p.t(trim,loc(0,0,length*.24),.961*r,r*.044,axis,n=(38,16,5),m=(6,4,3))
        if p.near:
            p.t("Optics.Blue",loc(0,0,length*.824),r*.59,.043*r,axis,n=38,m=6)
            p.t("Dust.Seam",loc(0,0,length*.896),r*.766,.032*r,axis,n=38,m=6)
            flutes(p,loc(0,0,length*.813),r,length*.21,33,axis,"Resin.Polish",.029)


def blade(p,x,y,z,stations,mat=IRON,edge="Alloy.File",grain=.2):
    """Section drawing of a blade on its side. The ridge softens towards the point."""
    sections=[]
    for u,w,h,d in stations:
        if p.far:
            loop=[(-w,-.01*h),(0,-h),(w,.02*h),(0,h)]
        else:
            loop=[(-w,-.06*h),(-.84*w,-.38*h),(-grain*w,-h),(w,-h*.67),
                  (w,h*.67),(-grain*w,h),(-.84*w,.38*h),(-w,.06*h)]
        sections.append([(x+u,y+b,z+d+a) for a,b in loop])
    item=p.loft(mat,sections,crease=29)
    if p.hi:
        for i,f in enumerate(item.faces[:-2]):
            if i%8 in (0,6,7):f.mat=edge
    return item


def pierced(p, mat, fn, rows, cols, holes, thick, edge=None, underside=(.83,.81,.76)):
    """Form a sheet after punching rounded slots in its flat pattern.

    Holes are located on grid lines (left, right, bottom, top). The intervening
    faces are removed, the boundary nodes pushed to an ellipse and the entire
    remaining perimeter stitched to the return face in one continuous shell.
    """
    m,n=p.count(rows),p.count(cols)
    blocked=set()
    uv={}
    for a,b,c,d in holes:
        assert 0<a<b<n-1 and 0<c<d<m-1
        for i in range(c,d+1):
            for j in range(a,b+1):
                if i<d and j<b:blocked.add(i*n+j)
                if i in (c,d) or j in (a,b):
                    u,v=(2*j-b-a)/(b-a),(2*i-c-d)/(d-c)
                    r=hypot(u,v)
                    uv[i*n+j]=((a+b)*.5+.5*(b-a)*u/r,(c+d)*.5+.5*(d-c)*v/r)
    faces=[f for f in grid(m,n) if f[0] not in blocked]
    order=sorted(set(i for f in faces for i in f))
    ids={v:k for k,v in enumerate(order)}
    coords=[(u/(n-1),v/(m-1)) for u,v in (uv.get(i,(i%n,i//n)) for i in order)]
    points=[fn(*q) for q in coords]
    tris=[tuple(ids[k] for k in t) for a,b,c,d in faces for t in ((a,b,c),(a,c,d))]
    return p.put(sheet("pierced",mat,points,tris,thick,edge=edge,underside=underside))

