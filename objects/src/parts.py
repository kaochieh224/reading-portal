"""Closed parametric solids. Local coordinates are right-handed, +Y up, +Z front."""
from bisect import bisect_right
from dataclasses import dataclass, field
from math import sqrt, pi, sin, cos, radians, dist

TAU = 2 * pi
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
O = (0, 0, 0)
WHITE = (1.0, 1.0, 1.0)


def add(a, b):
    return a[0]+b[0], a[1]+b[1], a[2]+b[2]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1], a[2]-b[2]


def mul(a, s):
    return a[0]*s, a[1]*s, a[2]*s


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def cross(a, b):
    return a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]


def length(v):
    return sqrt(dot(v, v))


def unit(a):
    return mul(a, 1/length(a))


def mix(a, b, t):
    return add(mul(a, 1-t), mul(b, t))


def point(origin, u, x, v, y):
    return add(origin, add(mul(u, x), mul(v, y)))


def frame(p, axis=Z, roll=0):
    w = unit(axis)
    u = unit(cross(Y if abs(w[1]) < .94 else Z, w))
    v = cross(w, u)
    a, b = cos(roll), sin(roll)
    return lambda x, y, z: point(add(p, mul(w, z)), u, a*x-b*y, v, b*x+a*y)


def bezier(a, b, c, d, t):
    return mix(mix(mix(a, b, t), mix(b, c, t), t),
               mix(mix(b, c, t), mix(c, d, t), t), t)


def bend_samples(curve, n=128):
    """Reparameterize a rim to put more of its samples at tight bends.

    For a small chord the deviation varies with the square of its length.
    Retain a uniform component to avoid long unsupported spans on straight runs.
    """
    pts = [curve(i/n) for i in range(n+1)]
    weights = []
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        deviation = length(cross(sub(b, a), unit(sub(c, a))))
        weights.append(sqrt(deviation))
    weights = [weights[0], *weights, weights[-1]]
    floor = .54*sum(weights)/len(weights)+1e-10
    integral = [0.]
    for x, y in zip(weights, weights[1:]):
        integral.append(integral[-1]+floor+.5*(x+y))

    def sample(t):
        s = t*integral[-1]
        i = min(bisect_right(integral, s)-1, n-1)
        return (i+(s-integral[i])/(integral[i+1]-integral[i]))/n
    return sample


def polygon_normal(vs, ids):
    n, a = O, vs[ids[0]]
    for j in range(2, len(ids)):
        n = add(n, cross(sub(vs[ids[j-1]], a), sub(vs[ids[j]], a)))
    return n


@dataclass
class Face:
    ids: tuple
    mat: str
    uv: tuple
    tint: tuple


@dataclass
class Part:
    name: str
    mat: str
    crease: float = 52
    weighted: bool = False
    vertices: list = field(default_factory=list)
    colors: list = field(default_factory=list)
    faces: list = field(default_factory=list)

    def vertex(self, p, rgb=WHITE):
        self.vertices.append(p)
        self.colors.append(rgb)
        return len(self.vertices)-1

    def face(self, ids, mat=None, uv=(), tint=WHITE):
        ids = tuple(ids)
        assert len(ids) >= 3 and (not uv or len(uv) == len(ids)), self.name
        self.faces.append(Face(ids, mat or self.mat, tuple(uv), tint))

    def transform(self, fn):
        self.vertices = [fn(*v) for v in self.vertices]
        return self

    def orient(self):
        """Walk shared edges so even reflected, tapered shells wind outwards."""
        edges = {}
        adjacency = [[] for _ in self.faces]
        for i, f in enumerate(self.faces):
            for a, b in zip(f.ids, f.ids[1:]+f.ids[:1]):
                assert a != b, self.name
                key = min(a, b), max(a, b)
                if key in edges:
                    j, forward = edges.pop(key)
                    flip = (a < b) == forward
                    adjacency[i].append((j, flip))
                    adjacency[j].append((i, flip))
                else:
                    edges[key] = (i, a < b)
        assert not edges, (self.name, "open shell", list(edges)[:3])
        rev = {0: False}
        stack = [0]
        while stack:
            i = stack.pop()
            for j, flip in adjacency[i]:
                want = rev[i] ^ flip
                if j not in rev:
                    rev[j] = want
                    stack.append(j)
                assert rev[j] == want, self.name
        assert len(rev) == len(self.faces), self.name
        volume6 = 0.
        for i, face in enumerate(self.faces):
            n = polygon_normal(self.vertices, face.ids)
            volume6 += (-1 if rev[i] else 1)*dot(n, sub(self.vertices[face.ids[0]], self.vertices[0]))
        assert abs(volume6) > 1e-10, (self.name, volume6)
        for i, face in enumerate(self.faces):
            if rev[i] ^ (volume6 < 0):
                face.ids = face.ids[::-1]
                face.uv = face.uv[::-1]


def stitch(part, a, b, mat=None, v=None, tint=WHITE):
    """Join two equally sampled sections, or collapse one end to a pole."""
    n = max(len(a), len(b))
    for i in range(n):
        j = (i+1) % n
        if len(a) == 1:
            ids = a[0], b[i], b[j]
        elif len(b) == 1:
            ids = a[i], a[j], b[0]
        else:
            ids = a[i], a[j], b[j], b[i]
        uv = ()
        if v is not None:
            u0, u1 = i/n, (i+1)/n
            uv = ((u0, v[0]), (u1, v[0]), (u1, v[1]), (u0, v[1]))
            if len(a) == 1:
                uv = (((u0+u1)/2, v[0]), uv[3], uv[2])
            elif len(b) == 1:
                uv = (uv[0], uv[1], ((u0+u1)/2, v[1]))
        part.face(ids, mat, uv, tint)


def lathe(name, mat, profile, n, center=O, axis=Y, *, loop=False,
          crease=52, weighted=False, bands=None, uv=False, start=0, shape=None):
    """Radii and axial positions, optionally a closed section around a true bore."""
    part = Part(name, mat, crease, weighted)
    if axis == Y:
        place = lambda a, r, h: add(center, (r*sin(a), h, r*cos(a)))
    elif axis == Z:
        place = lambda a, r, h: add(center, (r*sin(a), r*cos(a), h))
    else:
        local = frame(center, axis)
        place = lambda a, r, h: local(r*sin(a), r*cos(a), h)
    rows = []
    for k, (r, h) in enumerate(profile):
        ids = []
        for i in range(n if r else 1):
            a = start+TAU*i/n
            radius, height = (r, h) if shape is None else shape(k, i, a, r, h)
            ids.append(part.vertex(place(a, radius, height)))
        rows.append(ids)
    for k in range(len(rows) if loop else len(rows)-1):
        j = (k+1) % len(rows)
        band = bands.get(k, mat) if bands else mat
        v = None
        if isinstance(uv, (tuple, list)):
            if uv[k] is not None and uv[j] is not None:
                v = (uv[k], uv[j])
        elif uv and len(rows[k]) == len(rows[j]) and profile[k][1] != profile[j][1]:
            v = (1-k/(len(rows)-1), 1-j/(len(rows)-1))
        stitch(part, rows[k], rows[j], band, v)
    if not loop:
        for end in (rows[0], rows[-1]):
            if len(end) > 1:
                part.face(end)
    return part


def loft(name, mat, sections, *, crease=52, weighted=False, bands=None, caps=None):
    """Convex sections in any plane, with deliberate shoulders between sections."""
    p = Part(name, mat, crease, weighted)
    rows = [[p.vertex(v) for v in section] for section in sections]
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        stitch(p, a, b, bands.get(i) if bands else None)
    for i, row in enumerate((rows[0], rows[-1])):
        if len(row) > 1:
            p.face(row, caps[i] if caps else None)
    return p


def rounded_rect(w, h, r, steps):
    if not steps or not r:
        return [(w*x/2, h*y/2) for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    assert 0 < r <= min(w, h)/2, (w, h, r)
    points = []
    for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(steps+1):
            a = (i+j/steps)*pi/2
            points.append((sx*(w/2-r)+r*cos(a), sy*(h/2-r)+r*sin(a)))
    return points


def plate(name, mat, center, dims, r=0, b=0, steps=2, *, axis=Z, roll=0):
    """Rounded corners on the broad face plus a separate machined edge break."""
    w, h, d = dims
    assert 0 <= b < min(d, w, h)/2, (name, dims, b)
    local = frame(center, axis, roll)
    profile = ((-d/2, b), (-d/2+b, 0), (d/2-b, 0), (d/2, b)) if b else ((-d/2, 0), (d/2, 0))
    return loft(name, mat, [[local(x, y, z) for x, y in
                              rounded_rect(w-2*t, h-2*t, max(.01, r-t) if r else 0, steps)]
                             for z, t in profile], weighted=True, crease=66)


def sweep(name, mat, spine, radii, n=7, *, closed=False, crease=64, taper=None):
    """Parallel-transport frame along a spatial centreline. No Frenet flips."""
    p = Part(name, mat, crease)
    rows, side = [], None
    for k, center in enumerate(spine):
        before = spine[k-1] if k or closed else center
        after = spine[(k+1) % len(spine)] if k+1 < len(spine) or closed else center
        tangent = unit(sub(after, before))
        if side is None:
            side = unit(cross(tangent, X if abs(tangent[0]) < .85 else Y))
        else:
            side = unit(sub(side, mul(tangent, dot(side, tangent))))
        up = cross(tangent, side)
        radius = radii[k] if isinstance(radii, (tuple, list)) else radii
        row = []
        for i in range(n if radius else 1):
            a = i*TAU/n
            u, v = radius*cos(a), radius*sin(a)
            if taper:
                u, v = taper(k, u, v)
            row.append(p.vertex(point(center, side, u, up, v)))
        rows.append(row)
    for prev, nxt in zip(rows, rows[1:]):
        stitch(p, prev, nxt)
    if closed:
        stitch(p, rows[-1], rows[0])
    else:
        for row in (rows[0], rows[-1]):
            if len(row) > 1:
                p.face(row)
    return p


def sheet(name, mat, points, polygons, thickness, *, colors=None, back=None,
          edge=None, uv=None, crease=62, underside=WHITE):
    """Offset an oriented, open mid-surface and seal its perimeter with a cut edge."""
    p = Part(name, mat, crease)
    normals = [O]*len(points)
    rim = {}
    for poly in polygons:
        n = unit(polygon_normal(points, poly))
        for i, j in zip(poly, poly[1:]+poly[:1]):
            normals[i] = add(normals[i], n)
            if (j, i) in rim:
                del rim[j, i]
            else:
                assert (i, j) not in rim, name
                rim[i, j] = True
    count = len(points)
    for s in (1, -1):
        for i, v in enumerate(points):
            t = thickness[i] if isinstance(thickness, list) else thickness
            p.vertex(add(v, mul(unit(normals[i]), s*t*.5)), colors[i] if colors else WHITE)
    for face in polygons:
        coords = [uv[i] for i in face] if uv else ()
        p.face(face, uv=coords)
        p.face([v+count for v in face], mat=back, uv=coords, tint=underside)
    for i, j in rim:
        p.face((i, j, j+count, i+count), edge)
    return p


def grid(rows, cols):
    return [(i, i+1, i+cols+1, i+cols) for j in range(rows-1)
            for i in range(j*cols, (j+1)*cols-1)]


def adaptive_grid(widths):
    """Stitch rows of increasing resolution, without T-junctions."""
    faces = []
    start = 0
    for a, b in zip(widths, widths[1:]):
        i = j = 0
        while i+1 < a or j+1 < b:
            left, right = start+i, start+a+j
            if j+1 == b or (i+1 < a and (i+.5)/(a-1) <= (j+.5)/(b-1)):
                faces.append((left, left+1, right))
                i += 1
            else:
                faces.append((left, right+1, right))
                j += 1
        start += a
    return faces


def surface_y(part, x, z):
    """Vertical ray for seating small details on a faceted support."""
    heights = []
    for face in part.faces:
        ids = face.ids
        for j in range(2, len(ids)):
            a, b, c = (part.vertices[i] for i in (ids[0], ids[j-1], ids[j]))
            d, e = sub(b, a), sub(c, a)
            det = d[0]*e[2]-e[0]*d[2]
            if abs(det) < 1e-9:
                continue
            u = ((x-a[0])*e[2]-(z-a[2])*e[0])/det
            v = ((z-a[2])*d[0]-(x-a[0])*d[2])/det
            if min(u, v, 1-u-v) >= -1e-8:
                heights.append(a[1]+d[1]*u+e[1]*v)
    return max(heights)
