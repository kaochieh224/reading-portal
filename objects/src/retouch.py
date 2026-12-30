"""Shared stock and small assemblies used by the revised drawings."""
from tailoring import *
from math import exp, copysign, atan, acos, asin
from parts import polygon_normal

ALU, EDGE, ANTHRACITE = "Aluminium.Hairline","Aluminium.Edge","Aluminium.Dark"
ABS, MEDICAL = "Resin.Graphite","Resin.Audiology"
CAST, PIT, TIN, OXIDE = "Steel.Cast","Alloy.Pitted","Alloy.Tin","Alloy.Blackened"
LIME, GILT, INOX, STITCH = "Stone.Gypsum","Alloy.Gilt","Alloy.File","Wax.Thread"


def satin(p, **extra):
    p.stock.update({"Alloy.OldNickel":ALU,TIN:ALU,"Alloy.Zinc":ANTHRACITE,
                    "Metal.Dull":ALU,"Metal.Stained":ANTHRACITE,"Metal.Grey":ANTHRACITE,
                    "Alloy.Foxed":ANTHRACITE,OXIDE:ABS, "Steel.Worn":ALU})
    p.stock.update(extra)


def tint(part,rgb):
    part.colors[:]=[rgb]*len(part.vertices)
    return part


def remap(part,old,new):
    for face in part.faces:
        if face.mat==old:face.mat=new
    if part.mat==old:part.mat=new
    return part


def supercos(x, power=.68):
    return copysign(abs(x)**power,x)


def section(p,mat,levels,axis=Y,n=(36,16,7),m=(3,1,1),power=.74,**kw):
    """Loft stations of (position, centre u/v, radii u/v), with a rounded square profile."""
    cols=p.count(n)
    rings=[]
    for t,x,z,w,d in loft_spline(levels,p.count(m)):
        ring=[]
        for j in range(cols):
            a=j*TAU/cols
            u,v=x+w*supercos(cos(a),power), z+d*supercos(sin(a),power)
            ring.append((u,t,v) if axis==Y else (t,u,v) if axis==X else (u,v,t))
        rings.append(ring)
    return p.loft(mat,rings,**kw)


def facet(part,condition=None):
    """Split warped panels along the short diagonal before averaging corner normals."""
    from glb import triangles
    faces=part.faces
    part.faces=[]
    for f in faces:
        if len(f.ids)!=4 or condition and not condition(f):
            part.faces.append(f)
        else:
            for inds in triangles(part.vertices,f.ids):
                part.face([f.ids[i] for i in inds],f.mat,[f.uv[i] for i in inds] if f.uv else (),f.tint)
    return part


def relief(p,mat,fn,rows,cols,edge=None,crease=64):
    """Cast relief with a separate solid backing, arbitrary (front, back) station pairs."""
    m,n=p.count(rows),p.count(cols)
    part=Part("relief",mat,crease)
    for i in range(m):
        for j in range(n):
            for pos in fn(j/(n-1),i/(m-1)):part.vertex(pos)
    rim={}
    for poly in grid(m,n):
        a,b,c,d=poly
        for face in ((a,b,c),(a,c,d)):
            part.face([i*2 for i in face])
            part.face([i*2+1 for i in face],edge)
        for a,b in zip(poly,poly[1:]+poly[:1]):
            if (b,a) in rim:del rim[b,a]
            else:rim[a,b]=1
    for a,b in rim:part.face((2*a,2*b,2*b+1,2*a+1),edge)
    return p.put(part)

