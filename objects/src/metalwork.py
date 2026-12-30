"""Small metalworking, stamping and print operations. Millimetres."""
from retouch import *

COLD,WARM,COAL,RED="Nickel.Cold","Nickel.Smoked","Enamel.Cinder","Enamel.Taillight"
DUSK,MUD="Polymer.Stone","Polymer.Field"
TREAD="Rubber.Charcoal"
GRIP="Hide.Slate"
AZURE,PIXEL="Light.Azure","Light.Pixel"


def raised(p,c,r,axis=Z,mat=WARM,n=(10,6,3),d=.42):
    return p.l(mat,c,[(r,-.23*r),(r,.09*r),(.78*r,d*r),(.45*r,d*1.13*r)]
               if p.near else [(r,-.23*r),(.83*r,d*r)],axis,n=n,crease=63)


def dial(p,c,r,length,axis=Z,mat=ABS,n=(24,11,6),rib=12):
    """Bakelite switch with a metal collet, moulded flutes and a short pointer."""
    local=frame(c,axis)
    p.d(mat,c,r,length,axis,n=n)
    if p.hi:p.d(WARM,local(0,0,-length*.29),r*1.09,length*.32,axis,n=n,bevel=0)
    if p.near:
        for i in range(rib):
            a=TAU*i/rib
            p.d(mat,local(r*cos(a),r*sin(a),length*.13),.073*r,.61*length,axis,n=5,bevel=0)
        p.b(COLD,local(0,r*.49,.5*length),(r*.14,r*.65,.12*r),.03*r,axis=axis,steps=1)


def line(p,mat,pts,width,n=(6,4,3),closed=False):
    return p.wire(mat,pts,width/2,n=n,closed=closed)


def stamp(part,mat,c,w,h,axis=Z,*,turn=False,area=(0,0,1,1),both=False):
    """Planar image on the flat centre of an existing, solid part."""
    local=frame(O,axis)
    u,v=local(1,0,0),local(0,1,0)
    if turn:u,v=mul(u,-1),mul(v,-1)
    lo,hi=min(dot(q,axis) for q in part.vertices),max(dot(q,axis) for q in part.vertices)
    a,b,r,s=area
    for f in part.faces:
        pts=[part.vertices[j] for j in f.ids]
        if not all(abs(dot(q,axis)-hi)<.0001 for q in pts):
            if not both or not all(abs(dot(q,axis)-lo)<.0001 for q in pts):continue
        f.mat=mat
        f.uv=tuple((a+(r-a)*(.5+dot(sub(q,c),u)/w),b+(s-b)*(.5-dot(sub(q,c),v)/h)) for q in pts)
    return part


def sweep(p,mat,c,profile,span,n=(32,13,6),axis=Z,**kw):
    """A solid angular sector with a specified radial profile and cut ends."""
    a,b=map(radians,span)
    local=frame(c,axis)
    sections=[]
    cnt=p.count(n)
    for i in range(cnt+1):
        t=a+(b-a)*i/cnt
        sections.append([local(r*sin(t),r*cos(t),d) for r,d in profile])
    return p.loft(mat,sections,**kw)


def tracer(p,mat,c,r,angles,width,n=(28,10,4),axis=Z):
    a,b=map(radians,angles)
    local=frame(c,axis)
    count=p.count(n)
    return line(p,mat,[local(r*sin(a+(b-a)*i/count),r*cos(a+(b-a)*i/count),0)
                for i in range(count+1)],width,n=(5,3,3))

