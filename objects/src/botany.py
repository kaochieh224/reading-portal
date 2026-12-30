"""Curled, backed plant surfaces with fibre direction following the growth axis."""
from joinery import *


def blade_leaf(p, path, width, side=X, mat=LEAF, ripple=.13, vein=True,
               grids=((16,8),(7,4),(3,2)), cup=.12, twist=.31, tip=.68):
    m,n=p.q(*grids)
    phase=p.rng.uniform(.7,4.3)
    coords,pts,colors,thick,rib=[],[],[],[],[]
    for j in range(m):
        t=j/(m-1)
        axis=unit(sub(bezier(*path,min(1,t+.015)),bezier(*path,max(0,t-.015))))
        v=unit(cross(axis,side))
        u=rotate(unit(cross(v,axis)),axis,twist*(t-.37))
        v=unit(cross(axis,u))
        mid=bezier(*path,t)
        rib.append(mid)
        w=width*(.066+.934*sin(pi*t**1.12)**tip)
        for i in range(n):
            q=2*i/(n-1)-1
            off=.5*w*q*(1+.058*q*sin(t*9+phase))
            lift=w*(q*q*cup+.174*ripple*sin(11*t+q*3+phase)*q*q+.046*q*sin(t*8+phase))
            pts.append(point(mid,u,off,v,lift))
            coords.append((.5+.493*q,.995-.99*t))
            k=.94-.069*abs(q)+.049*sin(t*5+phase+q)
            tint=(k,k*(.99-.17*t**9),k*(.95-.24*t**8))
            colors.append(tint)
            thick.append(max(.165,width*.012)*(1.29-.43*t-.22*abs(q)))
    edge="Flora.Margin" if mat==LEAF else mat
    faces=[tri for a,b,c,d in grid(m,n) for tri in ((a,b,c),(a,c,d))]
    p.put(sheet("blade",mat,pts,faces,thick,uv=coords,edge=edge,colors=colors,
                crease=71,underside=(.87,.88,.79)))
    if p.near and vein:
        p.wire("Flora.Vein",rib[:-1],[max(.15,width*.013*(1-.78*t/m)) for t in range(m-1)],5)

