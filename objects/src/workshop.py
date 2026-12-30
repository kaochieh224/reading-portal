"""Prop workshop, right-handed Y up, dimensions in millimetres.

Every call produces a sealed component. Silhouette and fittings are selected by
each assembly. Mesh density follows the same three budgets across all batches.
"""
from math import sin, cos, atan2, sqrt, pi, radians, hypot, ceil, floor
from contextlib import contextmanager
from random import Random
from parts import (TAU, O, X, Y, Z, add, mul, sub, unit, dot, cross, length, mix, point, frame,
                   bezier, rounded_rect, plate, loft, lathe, sheet, grid, sweep, Part, stitch)
from config import CONTACT_EPS_MM
from materials import FINISHES

# Palette aliases used by assembly drawings.
BRASS, SATIN, GUN, IRON, RUST, COPPER = ("Alloy.Patina", "Metal.Satin", "Steel.Blue",
                                        "Steel.Worn", "Steel.Rust", "Metal.Copper")
BLACK, RUBBER, GRIP, INK, GLINT = ("Metal.BlackOxide", "Rubber.Soot", "Rubber.Fretted",
                                    "Enamel.Carbon", "Metal.Chrome")
BONE, RED, COAL, GREEN, BLUE, OCHRE, SAGE, WINE, GREY, TEAL = (
    "Paint."+s for s in ("Ivory", "Oxide", "Coal", "Forest", "Navy", "Ochre", "Sage",
                         "Burgundy", "Slate", "Sea"))
PAPER, STAIN, KRAFT, TILE, PORCELAIN, SOIL = ("Paper.Aged", "Paper.Tide", "Paper.Kraft",
                                             "Glaze.Pine", "China.Bone", "Earth.Loam")
ASH, OAK, DARK, WALNUT, CHERRY = ("Timber."+s for s in ("Ash","Oak","Ebony","Walnut","Oiled"))
LINEN, CANVAS, DENIM, KHAKI, CLOTH, FELT = ("Cloth."+s for s in (
    "Linen", "Canvas", "Indigo", "Khaki", "Wine", "Coal"))
HIDE, LEATHER, BOOT = "Hide.Saddle", "Hide.Tobacco", "Hide.Black"
GLASS, BOTTLE, LENS, MILK, MIRROR = ("Glass.Smoke", "Glass.Bottle", "Optics.Iris",
                                      "Glass.Milk", "Glass.Mirror")
AMBER, GLOW, IVORY, VERMILION, LEAF = ("Light.Amber", "Light.Phosphor", "Enamel.Ivory",
                                         "Enamel.Vermilion", "Flora.Leaf")
SIGNS = (-1, 1)
BACK = (0,0,-1)


def radial(i, n, r, phase=0):
    a = phase+TAU*i/n
    return r*sin(a), r*cos(a)


def rotate(v, axis, angle):
    c, s = cos(angle), sin(angle)
    return add(add(mul(v, c), mul(cross(axis,v), s)), mul(axis, (1-c)*dot(axis, v)))


def ellipse(center, radii, n, plane=Z):
    m = frame(center, plane)
    return [m(radii[0]*cos(i*TAU/n), radii[1]*sin(i*TAU/n), 0) for i in range(n)]


def corners(w, h):
    return [(i*w, j*h) for i in SIGNS for j in SIGNS]


class Kit:
    def __init__(self, lod, seed):
        self.lod = lod
        self.near, self.mid, self.far = lod == 0, lod == 1, lod == 2
        self.hi = not self.far
        self.seed, self.rng, self.parts = seed, Random(seed), []
        self.target = None
        self.hero = (33, 22)
        self.scale = 1.
        self.stock = {}

    def q(self, a, b, c):
        return (a, b, c)[self.lod]

    def count(self, n):
        return n[self.lod] if isinstance(n, tuple) else n

    def focus(self, c, width, az=-24, el=26):
        self.target = (az, el, c, width)

    @contextmanager
    def group(self, center=O, axis=Z, angle=0, shift=O, scale=(1,1,1)):
        """Transform an assembly about its own pivot, angles in degrees."""
        start = len(self.parts)
        yield
        def transform(x, y, z):
            v = tuple((t-u)*k for t,u,k in zip((x,y,z),center,scale))
            return add(add(center, shift), rotate(v, unit(axis), radians(angle)))
        for part in self.parts[start:]:
            part.transform(transform)

    def put(self, part):
        assert part.mat in FINISHES, part.mat
        part.name = f"{len(self.parts)}.{part.name}"
        self.parts.append(part)
        return part

    def b(self, mat, c, size, r=None, edge=None, *, roll=0, axis=Z, steps=(4,1,0)):
        """Routed or bent panel. Width and height along its face, depth along axis."""
        w, h, t = size
        k = self.count(steps)
        assert min(size)>0, size
        r = min(w,h)*.08 if r is None else min(r, min(w,h)*.489)
        if not k: r = 0
        e = min(min(size)*.16, max(w,h)*.014) if edge is None else edge
        e = min(e, min(size)*.41, r*.84 if r else e) if self.near else 0
        part = plate("panel", mat, c, size, r, e, k, axis=axis, roll=radians(roll))
        if self.near and e and r:
            # Localised finish loss on exposed shoulders only, never painted shadows.
            count = len(part.vertices)//4
            exposed = {"Paint": "Steel.Cast", "Steel": SATIN, "Timber": "Timber.Ash",
                       "Hide": HIDE, "China": "Clay.Bisque"}.get(mat.split(".")[0])
            if exposed and min(w,h)>9 and self.rng.random() < .77:
                j = self.rng.choice([0,2])*count+self.rng.randrange(4)*(k+1)
                for f in part.faces[j:j+self.rng.randint(1, min(k,3))]:
                    f.mat = exposed
                    f.tint = (.78,.69,.59)
        return self.put(part)

    def slab(self, mat, c, size, r=None, edge=None, **kw):
        """Horizontal plate with world X,Y,Z dimensions."""
        return self.b(mat, c, (size[0],size[2],size[1]), r, edge, axis=Y, **kw)

    def l(self, mat, c, profile, axis=Y, n=(48,20,8), *, loop=False, start=0, **kw):
        return self.put(lathe("turn", mat, profile, self.count(n), c, axis,
                              loop=loop, start=start, **kw))

    def d(self, mat, c, r, depth, axis=Y, n=(40,16,8), bevel=None, *, start=0):
        h = depth/2
        assert r>0 and h>0
        b = min(r*.09,h*.29) if bevel is None else min(bevel,.85*h,.8*r)
        prof = [(r,-h), (r,h)]
        if self.near and b:
            prof = [(r-b,-h),(r,-h+b),(r,h-b),(r-b,h)]
        return self.l(mat,c,prof,axis,n,start=start,crease=65,weighted=True)

    def r(self, mat, c, ro, ri, depth, axis=Y, n=(48,20,8), bevel=None, *, start=0):
        assert ro>ri>0 and depth>0, (ro,ri,depth)
        h = depth/2
        b = min((ro-ri)*.24, h*.26) if bevel is None else min((ro-ri)*.43,h*.78,bevel)
        prof = [(ro,-h),(ro,h),(ri,h),(ri,-h)]
        if self.near and b:
            prof = [(ro-b,-h),(ro,b-h),(ro,h-b),(ro-b,h),(ri+b,h),(ri,h-b),
                    (ri,b-h),(ri+b,-h)]
        return self.l(mat,c,prof,axis,n,start=start,loop=True,crease=64,weighted=True)

    def t(self, mat, c, radius, tube, axis=Y, n=(48,20,9), m=(10,6,4), *, start=0):
        a,b = tube if isinstance(tube,tuple) else (tube,tube)
        assert radius>a>0 and b>0, (radius,tube)
        k = self.count(m)
        return self.l(mat,c,[(radius+a*cos(TAU*i/k), b*sin(TAU*i/k)) for i in range(k)],
                      axis,n,loop=True,crease=100,start=start)

    def s(self, mat, c, radii, n=(32,16,8), m=(18,8,4), *, foot=.04, warp=0):
        """Ellipsoidal shell with a small flattened seat, optional hand-shaped lobes."""
        x,y,z = radii
        k = self.count(m)
        limit = -pi/2+max(.06, (2*foot)**.5)
        prof = [(cos(a), sin(a)) for a in (limit+(pi/2-limit)*i/k for i in range(k))]+[(0,1)]
        p = self.l(mat,O,prof,Y,n,crease=69)
        phase = self.rng.random()*6
        def shape(u,v,w):
            y0 = (v-sin(limit))*2/(1-sin(limit))-1
            swell = 1+warp*(sin(atan2(u,w)*5+phase)*.55+sin(v*5+phase)*.45)
            return add(c,(u*x*swell,y*y0,w*z*swell))
        return p.transform(shape)

    def wire(self, mat, pts, radius, n=(10,6,4), *, closed=False, **kw):
        return self.put(sweep("wire", mat, pts, radius, self.count(n), closed=closed, **kw))

    def rod(self, mat, a, b, rad, n=(16,8,5), bevel=None):
        vec = sub(b,a)
        return self.d(mat,mix(a,b,.5),rad,length(vec),unit(vec),n,bevel)

    def beam(self, mat, a, b, w, t, *, roll=0, edge=None):
        v = sub(b,a)
        return self.b(mat,mix(a,b,.5),(w,t,length(v)),min(w,t)*.12,edge,axis=unit(v),
                      roll=roll,steps=(2,0,0))

    def curve(self, mat, pts, radius, n=(10,6,4), k=(24,10,5), **kw):
        m = self.count(k)
        assert (len(pts)-1)%3 == 0
        spine = [bezier(*pts[i:i+4], j/m) for i in range(0,len(pts)-1,3)
                 for j in range(m)]+[pts[-1]]
        if isinstance(radius,tuple):
            radius = [radius[0]+(radius[1]-radius[0])*j/(len(spine)-1) for j in range(len(spine))]
        return self.wire(mat, spine, radius, n, **kw)

    def loft(self, mat, sections, **kw):
        return self.put(loft("loft",mat,sections,**kw))

    def hull(self, mat, levels, axis=Y, *, steps=(4,1,0), **kw):
        """Convex rounded stations (height,width,depth,radius[, centre x,z])."""
        rings = []
        for a,w,h,r,*rest in levels:
            x,z = rest or (0,0)
            corners = rounded_rect(w,h,min(r,.489*min(w,h)), self.count(steps))
            if axis == Y: rings.append([(x+u,a,z+v) for u,v in corners])
            elif axis == Z: rings.append([(x+u,z+v,a) for u,v in corners])
            else: rings.append([(a,z+v,x+u) for u,v in corners])
        return self.loft(mat,rings,**kw)

    def cut(self, mat, outline, depth, z=0, *, axis=Z, c=O, edge=None):
        # Convex cut-out; irregular contours must use a triangulated skin.
        local = frame(c,axis)
        layers = [[local(x,y,z+d*depth/2) for x,y in outline] for d in SIGNS]
        return self.loft(mat,layers,bands={0:edge or mat},crease=32)

    def skin(self, mat, fn, rows, cols, thick, **kw):
        m,n = self.count(rows), self.count(cols)
        verts = [fn(j/(n-1),i/(m-1)) for i in range(m) for j in range(n)]
        return self.put(sheet("skin",mat,verts,grid(m,n),thick,**kw))

    def border(self, mat, c, width, height, r, rad, axis=Z, n=(8,5,4), steps=(6,2,1)):
        face = frame(c,axis)
        path = [face(x,y,0) for x,y in rounded_rect(width,height,r,self.count(steps))]
        return self.wire(mat,path,rad,n,closed=True)

    def screw(self, c, r, axis=Z, mat=SATIN):
        if not self.near: return
        self.l(mat,c,[(r,-r*.25),(r,r*.08),(.82*r,r*.27)],axis,12,weighted=True)
        self.b(BLACK,add(c,mul(axis,r*.27)),(r*1.21,r*.19,r*.068),0,0,
               axis=axis,roll=self.rng.randrange(170))

    def bolts(self, x, y, z, w, h, rad, mat=SATIN, axis=Z):
        if self.near:
            for u,v in corners(w/2,h/2):
                self.screw(frame((x,y,z),axis)(u,v,0),rad,axis,mat)

    def ticks(self, c, r, count, span=270, mat=BONE, axis=Z, length=.12, thick=.018, start=None):
        if not self.near: return
        face = frame(c,axis)
        for i in range(count):
            a = radians((-span/2 if start is None else start)+span*i/(count if span==360 else count-1))
            h = r*length*(1 if i%5==0 else .56)
            p = face(sin(a)*(r-h/2),cos(a)*(r-h/2),0)
            self.b(mat,p,(thick*r,h,.009*r),0,0,axis=axis,roll=-a*180/pi)

    def dial(self, c, r, angle=50, mat=BRASS, face=BONE, marks=INK):
        x,y,z=c
        self.d(mat,c,r,.31*r,Z,(48,20,7))
        if self.hi:
            self.d(face,(x,y,z+.17*r),r*.87,.055*r,Z)
            self.t(mat,(x,y,z+.18*r),r*.92,.065*r,Z,m=(8,4,3))
            self.ticks((x,y,z+.198*r),r*.79,31,mat=marks)
            a=radians(angle)
            self.b(RED,(x+.28*r*sin(a),y+.28*r*cos(a),z+.213*r),(.055*r,.92*r,.042*r),
                   0,0,roll=-angle)
            self.d(mat,(x,y,z+.245*r),r*.113,.07*r,Z,(16,8,4))

    def vessel(self, mat, c, profile, wall, n=(52,24,9), inside=None, rim=None):
        """Spin the outer contour up and the inner contour back down to the foot."""
        r,h=profile[0]
        assert r>wall>0
        shell = list(profile)+[(max(wall*.33,a-wall),b) for a,b in reversed(profile[1:])]
        shell += [(r-wall,h+min(wall,(profile[1][1]-h)*.7))]
        bands = {j:inside or mat for j in range(len(profile),len(shell)-1)}
        bands[len(profile)-1]=rim or mat
        return self.l(mat,c,shell,Y,n,bands=bands,crease=58)

    def leaf(self, c, end, width, sag, mat=LEAF, axis=X, vein=True):
        path = sub(end,c)
        side = unit(cross(unit(path),unit(cross(axis,path))))
        def form(u,v):
            w = width*(.035+.965*sin(pi*v)**.73)
            mid = add(mix(c,end,v), (0,sag*sin(pi*v),0))
            return add(add(mid, mul(side, (u-.5)*w)), (0,(u-.5)**2*w*.41,0))
        if self.far:
            return self.skin(mat,form,3,2,max(.14,width*.018))
        self.skin(mat,form,(13,7,3),(7,3,2),max(.12,width*.012),
                  edge="Flora.Margin",underside=(.76,.78,.56))
        if self.near and vein:
            self.wire("Flora.Vein",[form(.5,v/12) for v in range(12)],width*.011,5)

    def finish(self):
        # Lock the assembly to the centre of the actual contact patch, not its AABB.
        vertices = [p for part in self.parts for p in part.vertices]
        floor_y=min(p[1] for p in vertices)
        foot=[p for p in vertices if p[1]-floor_y <= CONTACT_EPS_MM/self.scale]
        mx,_,mz = [(max(d)+min(d))/2 for d in zip(*foot)]
        center=(mx,floor_y,mz)
        if self.target:
            az,el,c,w=self.target
            self.target=(az,el,mul(sub(c,center),self.scale),w*self.scale)
        for i,p in enumerate(self.parts):
            p.transform(lambda x,y,z: mul(sub((x,y,z),center),self.scale))
            for f in p.faces:
                f.mat = self.stock.get(f.mat, f.mat)
            # Pigment and nap vary slowly across a component, even on plain metals.
            ext=max(max(a)-min(a) for a in zip(*p.vertices))
            k=(i*19+self.seed%881)*.33
            grain=.068 if p.mat.split(".")[0] in ("Metal","Steel","Glass") else .12
            for j,(x,y,z) in enumerate(p.vertices):
                u=(x*.83+z*.32+y*1.21)/ext
                loss=grain*(.49+.29*sin(k+u*5)+.22*sin(7*k+y/ext*13))
                p.colors[j]=tuple(t*f for t,f in zip(p.colors[j],(1-loss*.81,1-loss,1-loss*1.19)))
        return self.parts

    def text(self, c, word, h, axis=Z, pale=False, *, pitch=.76, roll=0, depth=None):
        """Stamped characters with worn ink. Each one has a sealed backing."""
        if not self.near: return
        from lettering import GLYPHS
        local=frame(c,axis,radians(roll))
        t=depth if depth is not None else h*.035
        for j,char in enumerate(word):
            if char==" ": continue
            i=GLYPHS.index(char)
            u=6+50*(i%10)
            v=6+50*(i//10+5*int(pale))
            pos=local((j-(len(word)-1)/2)*h*pitch,0,0)
            panel=self.b(PAPER if pale else INK,pos,(pitch*h*.992,h,t),0,0,axis=axis,roll=roll)
            face=panel.faces[-1]
            face.mat="Print.Stencil"
            face.uv=tuple(((u+x)/512,(v+y)/512) for x,y in ((49,1),(1,1),(1,49),(49,49)))

    def pads(self, c, span, r, t, mat=GRIP):
        for x,z in corners(span[0]*.5,span[1]*.5):
            self.d(mat,add(c,(x,0,z)),r,t,Y,(16,8,4))
            if self.near:
                self.d(GUN,add(c,(x,-t*.48,z)),r*.48,t*.15,Y,12)

