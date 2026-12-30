"""Woven tapes, loose ties and seams. Dimensions in millimetres."""
from botany import *


def ribbon(p,controls,width,thick,mat,side=Z,twist=0,edge=None,k=(16,7,3),cols=(5,3,2),bow=.041,lay=False):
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
        if lay and t>.34:
            flat=unit(cross(tangent,Y))
            fade=max(0,min(1,(t-.34)/.41))
            axis=unit(mix(axis,flat,fade))
            c=(c[0],c[1]*(1-fade)+fade*(2.1+.16*cos(t*7)),c[2])
        normal=unit(cross(tangent,axis))
        w=width if isinstance(width,(float,int)) else (1-t)*width[0]+t*width[1]
        for j in range(m):
            u=j/(m-1)-.5
            lift=4*u*u*w*bow*(1+.45*cos(11*t+u))
            verts.append(point(c,axis,u*w,normal,lift))
    tris=[f for a,b,c,d in grid(len(spine),m) for f in ((a,b,c),(a,c,d))]
    part=p.put(sheet("woven",mat,verts,tris,thick,edge=edge,crease=64,underside=(.87,.82,.81)))
    if lay:
        for i in range(len(spine)):
            ids=[i*m+j+s*len(verts) for j in range(m) for s in (0,1)]
            move=max(0,.13-min(part.vertices[j][1] for j in ids))
            for j in ids:part.vertices[j]=add(part.vertices[j],(0,move,0))
    return part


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


def imprint(p,c,word,h,mat=INK,axis=Y,angle=180,thick=.11,pitch=.89):
    """A stroke stamp. Stagger the height of adjoining strokes to avoid coplanar seams."""
    first=len(p.parts)
    mark(p,c,word,h,mat,axis,angle,thick,pitch)
    for i,stroke in enumerate(p.parts[first:]):
        off=h*thick*.086*sin(i*2.29)
        stroke.transform(lambda x,y,z:add((x,y,z),mul(axis,off)))


@contextmanager
def top_print(p,target,y0=0):
    """Wrap the upcoming shallow relief onto the top of a warped or gathered surface."""
    offset=len(p.parts)
    target.transform(lambda x,y,z:(x,-z,y))
    try:
        with surface_print(p,target,y0):
            yield
            for item in p.parts[offset:]:item.transform(lambda x,y,z:(x,-z,y))
        for item in p.parts[offset:]:item.transform(lambda x,y,z:(x,z,-y))
    finally:
        target.transform(lambda x,y,z:(x,z,-y))


def long_grain(part, pitch=420, cross_pitch=None):
    """Quarter-sawn standing timber. End grain projects across the cut."""
    from parts import polygon_normal
    vs=part.vertices
    for f in part.faces:
        normal=polygon_normal(vs,f.ids)
        axis=max(range(3),key=lambda i:abs(normal[i]))
        a,b=[(1,2),(0,2),(1,0)][axis]
        f.uv=tuple((vs[i][a]/pitch,-vs[i][b]/(cross_pitch or pitch)) for i in f.ids)
    return part


def seal_ends(part):
    """Triangulate the two end sections of a loft with a concave cross-section."""
    from parts import polygon_normal
    caps=part.faces[-2:]
    del part.faces[-2:]
    for face in caps:
        n=polygon_normal(part.vertices,face.ids)
        axis=max(range(3),key=lambda i:abs(n[i]))
        u,v=(axis+1)%3,(axis+2)%3
        pts=part.vertices
        def turn(i,j,k):
            a,b,c=pts[i],pts[j],pts[k]
            return (b[u]-a[u])*(c[v]-a[v])-(b[v]-a[v])*(c[u]-a[u])
        order=list(face.ids if n[axis]>0 else reversed(face.ids))
        while len(order)>2:
            for j,b in enumerate(order):
                a,c=order[j-1],order[(j+1)%len(order)]
                if turn(a,b,c)<=1e-7:continue
                if any(min(turn(a,b,i),turn(b,c,i),turn(c,a,i))>=-1e-6
                       for i in order if i not in (a,b,c)):continue
                part.face((a,b,c))
                order.pop(j)
                break
            else:raise ValueError("degenerate end section")
    return part


def channel(p,outline,levels,mat,inside,rim,steps=(6,3,1),fillet=2):
    """Open shaped case, measured from outside bottom to lip to inside floor.

    Counterclockwise outline in X,Z. Each level gives height and horizontal inset.
    Straight offsets keep the lining the same thickness at concave shoulders.
    """
    k=p.count(steps)
    ring=loft_spline([outline[-1]]+list(outline)+list(outline[:2]),k)[k:-k-1]
    normals=[]
    for i,(x,z) in enumerate(ring):
        a,b=ring[i-1],ring[(i+1)%len(ring)]
        normals.append(unit((a[1]-b[1],0,b[0]-a[0])))
    def row(y,d):
        return [add((x,y,z),mul(v,d)) for (x,z),v in zip(ring,normals)]
    part=seal_ends(p.loft(mat,[row(*q) for q in levels],crease=57,weighted=True,
                caps=(mat,inside),bands={i:rim if i==fillet else inside
                             for i in range(fillet,len(levels)-1)}))
    for face in part.faces[-(len(ring)-2):]:
        face.mat=inside
    return part,row


def garment(p,mat,stations,n=(26,13,6),steps=(3,2,1),fold=.051,phase=0,base=False):
    """Draped fabric around a form. Each station is y, centre x/z, and half width/depth."""
    sections=[]
    cols=p.count(n)
    for y,x,z,w,d in loft_spline(stations,p.count(steps)):
        ring=[]
        for j in range(cols):
            a=TAU*j/cols
            wave=phase+.0035*y+5*a
            t=fold*(sin(wave)+.74*cos(8*a+.016*y)+.61*sin(.028*y+2*a))
            dy=(1.6*sin(6*a)+.9*cos(3*a+.01*y))*d*fold
            ring.append((x+w*sin(a)*(1+.48*t),max(0,y+dy) if base else y+dy,
                         z+d*cos(a)*(1+t)+.45*t*d))
        sections.append(ring)
    item=star_caps(p.loft(mat,sections,crease=69))
    mottled(item,lambda x,y,z:.29+.23*cos(x*.029+y*.004)+.16*sin(y*.035+z*.013),(.6,.53,.46))
    return item


def perforated_wheel(p,c,ri,ro,h,holes,radius,mat,edge,axis=Y,phase=0,blank=0):
    """A punched annulus with evenly spaced bores. Radius is measured to the through wall."""
    from parts import Part, stitch
    if p.far:return p.r(mat,c,ro,ri,h,axis,n=10)
    q=p.q(4,2,1)
    sectors=holes+blank
    mesh=Part("perforated ring",mat,42)
    loc=frame(c,axis)
    nodes={}
    def rim(k,v,side):
        key=(k%(sectors*q),v,side)
        if key not in nodes:
            a=phase+TAU*k/(sectors*q)
            r=ri+(ro-ri)*v/q
            nodes[key]=mesh.vertex(loc(r*cos(a),r*sin(a),side*h*.5))
        return nodes[key]
    loop=([(i,0) for i in range(q)]+[(q,i) for i in range(q)]+
          [(q-i,q) for i in range(q)]+[(0,q-i) for i in range(q)])
    for sector in range(holes):
        a=phase+TAU*(sector+.5)/sectors
        walls=[]
        for side in SIGNS:
            edge_ids=[rim(q*sector+j,k,side) for j,k in loop]
            opening=[]
            inset=[]
            for j,k in loop:
                u,v=j/q-.5,k/q-.5
                d=hypot(u,v)
                def node(rad,y):
                    r=(ro+ri)*.5+rad*v/d
                    t=rad*u/d
                    return mesh.vertex(loc(r*cos(a)-t*sin(a),r*sin(a)+t*cos(a),side*y))
                opening.append(node(radius*1.068,h*.5))
                if p.near:inset.append(node(radius,h*.357))
            stitch(mesh,edge_ids,opening,mat)
            if inset:stitch(mesh,opening,inset,edge)
            walls.append(inset or opening)
        stitch(mesh,*walls,edge)
    for sector in range(holes,sectors):
        for side in SIGNS:
            for j in range(q):
                for k in range(q):
                    mesh.face(tuple(rim(sector*q+j+a,k+b,side) for a,b in ((0,0),(1,0),(1,1),(0,1))))
    for v in (0,q):
        stitch(mesh,[rim(i,v,-1) for i in range(q*sectors)],[rim(i,v,1) for i in range(q*sectors)],edge)
    return p.put(mesh)


def bent_stamp(p,c,word,h,mat,axis=Y,angle=180,thick=.11):
    """Subdivide the long strokes before draping over a strongly curved surface."""
    first=len(p.parts)
    imprint(p,c,word,h,mat,axis,angle,thick)
    for i,item in enumerate(p.parts[first:],first):
        pts=item.vertices
        distance=length(sub(pts[1],pts[0]))
        steps=ceil(distance/(.21*h))
        if steps<2:continue
        sections=[[mix(pts[a],pts[b],k/steps) for a,b in ((0,1),(3,2),(7,6),(4,5))]
                  for k in range(steps+1)]
        p.parts[i]=loft(item.name,item.mat,sections,crease=40)

