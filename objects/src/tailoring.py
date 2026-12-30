"""Woven tapes, loose ties and seams. Dimensions in millimetres."""
from botany import *


def ribbon(p,controls,width,thick,mat,side=Z,twist=0,edge=None,k=(16,7,3),cols=(5,3,2),bow=.041):
    """A strip cut across the roll. Parallel-transport its weft along the warp."""
    n=p.count(k)
    m=p.count(cols)
    assert (len(controls)-1)%3==0
    spine=[bezier(*controls[i:i+4],j/n) for i in range(0,len(controls)-1,3)
           for j in range(n)]+[controls[-1]]
    verts=[]
    for i,c in enumerate(spine):
        t=i/(len(spine)-1)
        tangent=unit(sub(spine[min(i+1,len(spine)-1)],spine[max(0,i-1)]))
        side=unit(sub(side,mul(tangent,dot(tangent,side))))
        axis=rotate(side,tangent,t*twist)
        normal=unit(cross(tangent,axis))
        w=width if isinstance(width,(float,int)) else (1-t)*width[0]+t*width[1]
        for j in range(m):
            u=j/(m-1)-.5
            lift=4*u*u*w*bow*(1+.45*cos(11*t+u))
            verts.append(point(c,axis,u*w,normal,lift))
    tris=[f for a,b,c,d in grid(len(spine),m) for f in ((a,b,c),(a,c,d))]
    return p.put(sheet("woven",mat,verts,tris,thick,edge=edge,crease=64,underside=(.87,.82,.81)))


def grommet(p,c,r,axis=Z,metal="Alloy.OldNickel",lining=INK):
    p.r(metal,c,r,.56*r,r*.39,axis,n=(21,10,5))
    if p.hi:
        p.d(lining,add(c,mul(axis,-.062*r)),.62*r,.18*r,axis,n=(13,7,4))
        if p.near:
            p.t(metal,add(c,mul(axis,r*.137)),r*.79,.152*r,axis,n=19,m=6)


def binding(p,path,mat="Wax.Thread",rad=.52,stitches=25):
    if p.near:
        for j in range(stitches):
            a,b=(path((j+t)/stitches) for t in (.09,.82))
            p.rod(mat,a,b,rad,n=5,bevel=0)

