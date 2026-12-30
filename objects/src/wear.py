"""Stock-specific wear marks used in the assembly drawings."""
from workshop import *


def projection(part, axis, width, height, c=O, finish=None, top_only=False):
    local=frame(O,axis)
    u,v=local(1,0,0),local(0,1,0)
    top=max(dot(q,axis) for q in part.vertices)
    for f in part.faces:
        pts=[part.vertices[j] for j in f.ids]
        if top_only and any(abs(dot(q,axis)-top)>.0001 for q in pts): continue
        if finish: f.mat=finish
        f.uv=tuple((.5+dot(sub(q,c),u)/width,.5-dot(sub(q,c),v)/height) for q in pts)
    return part


def scar(p, c, w, h, mat="Alloy.Bare", axis=Z, roll=0, thick=None):
    """A tapered flake inlaid in an exposed edge, long axis along local x."""
    if not p.near:return
    q=frame(c,axis,radians(roll))
    t=thick or min(h*.22,w*.009)
    p.cut(mat,[(w*x,h*y) for x,y in ((-.54,-.06),(-.19,-.51),(.29,-.32),(.49,.04),
          (.22,.27),(-.3,.4))],t,c=c,axis=axis).transform(
        lambda x,y,z:add(c,rotate(sub((x,y,z),c),axis,radians(roll))))


def rubs(p, c, size, mat="Alloy.Bare", axis=Z, angle=0, count=5):
    if not p.near:return
    w,h=size
    loc=frame(c,axis,radians(angle))
    for i in range(count):
        roll=angle+p.rng.uniform(-12,12)
        pt=loc(p.rng.uniform(-.25,.25)*w,p.rng.uniform(-.41,.41)*h,0)
        scar(p,pt,w*p.rng.uniform(.22,.78),h*p.rng.uniform(.05,.29),mat,axis,roll)


def upholstery(p, pts, r, mat="Wax.Thread", n=18):
    if not p.near:return
    for i in range(n):
        a,b=(bezier(*pts,t/n) for t in (i+.09,i+.8))
        p.rod(mat,a,b,r,5,bevel=0)


def tarnish(p, center, radius, axis=Z, fill="Oxide.Crust", scale=1.0, steps=8):
    if not p.near:return
    loc=frame(center,axis)
    for j in range(steps):
        a=p.rng.uniform(0,TAU)
        w=radius*p.rng.uniform(.095,.32)*scale
        pt=loc(radius*sin(a),radius*cos(a),0)
        scar(p,pt,w,w*p.rng.uniform(.17,.61),fill,axis,-a*180/pi)


def fret(part, mat, level=.63, axis=Y, c=O, phase=0, check=None):
    """Broken finish on a rotating grip, high point of a casting or turned lip."""
    loc=frame(O,axis)
    u,v=loc(1,0,0),loc(0,1,0)
    for f in part.faces:
        vs=[part.vertices[i] for i in f.ids]
        pt=tuple(sum(coords)/len(coords) for coords in zip(*vs))
        d=sub(pt,c)
        if check and not check(*d): continue
        a=atan2(dot(v,d),dot(u,d))+phase
        h=dot(d,axis)
        if .52*sin(6*a-.2)+.33*cos(11*a+.64)+.24*sin(23*a+.1*h)+.1*sin(48*a)>level:
            f.mat=mat
    return part


def flutes(p,c,r,h,n=24,axis=Y,mat="Alloy.Tin",w=.036):
    """Reeded circumference extending just past the shoulder of a knob."""
    if not p.near:return
    loc=frame(c,axis)
    for i in range(n):
        x,z=radial(i,n,r*.996)
        p.d(mat,loc(x,z,0),w*r,h,axis,6,bevel=0)


def harness(p,pts,r,mat=GRIP,clamps="Alloy.Tin",k=(24,10,4),n=(10,6,3)):
    """One insulated lead with ribbed strain relief and a crimp at each end."""
    p.curve(mat,pts,r,n=n,k=k)
    if p.near:
        for j in (0,-1):
            loc=pts[j]
            d=unit(sub(pts[1 if j==0 else -2],loc))
            for t in (.29,1.05,1.76):
                p.d(clamps if t<.7 else RUBBER,add(loc,mul(d,t*r)),r*(1.6-.18*t),
                    r*(1 if t<.7 else .47),d,n=12)


def mottled(part, mask, tint):
    """Pigment loss varies continuously along the surface of one part."""
    for i,q in enumerate(part.vertices):
        amount=max(0,min(1,mask(*q)))
        part.colors[i]=tuple(min(1,a*(1+amount*(b-1))) for a,b in zip(part.colors[i],tint))
    return part


@contextmanager
def surface_print(p, target, z0):
    """Conform a thin stamp to the front of a curved component in local space."""
    from glb import triangles
    begin=len(p.parts)
    yield
    items=p.parts[begin:]
    if not items:return
    pts=[q for a in items for q in a.vertices]
    x0,y0=min(q[0] for q in pts),min(q[1] for q in pts)
    x1,y1=max(q[0] for q in pts),max(q[1] for q in pts)
    patches=[]
    for f in target.faces:
        data=[target.vertices[j] for j in f.ids]
        if (max(q[0] for q in data)<x0 or min(q[0] for q in data)>x1 or
            max(q[1] for q in data)<y0 or min(q[1] for q in data)>y1):continue
        for a,b,c in triangles(target.vertices,f.ids):
            base=data[a]
            u,v=sub(data[b],base),sub(data[c],base)
            det=u[0]*v[1]-u[1]*v[0]
            if abs(det)>1e-8:patches.append((base,u,v,det))
    def sample(x,y,z):
        heights=[]
        for (a,b,c),u,v,det in patches:
            s=((x-a)*v[1]-(y-b)*v[0])/det
            t=((y-b)*u[0]-(x-a)*u[1])/det
            if min(s,t,1-s-t)>-1e-5:heights.append(c+u[2]*s+v[2]*t)
        assert heights, (x,y,"outside stamp area")
        return x,y,max(heights)+z-z0
    for part in items:part.transform(sample)

