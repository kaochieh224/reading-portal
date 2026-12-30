"""A miniature rose. All shoot junctions are evaluated on the same stem spline."""
from math import sin, cos, pi, exp
from random import Random

from config import ROSE, WEAR
from parts import (TAU, X, Y, Z, add, sub, dot, cross, mul, unit, point, mix,
                   grid, adaptive_grid, bezier, bend_samples, sweep, sheet, loft, lathe, surface_y)

CLAY = "Clay.Bisque"
GLAZE = "Glaze.Pine"
SLIP = "Glaze.Spruce"
STEM = "Flora.Stalk"
LEAF = "Flora.Leaf"
PETAL = "Flora.Carmine"


def chip_lip(wall, profile, n, wheel):
    """Replace a short arc with a recessed, broken body and a projecting glaze."""
    lip = {22: .171, 23: .14, 24: .123, 25: .098, 26: .011, 27: -.48}

    def height(k):
        return lip.get(k, .19+(66.4-profile[k][1])*.0153)

    keep = []
    for index, face in enumerate(wall.faces):
        k, i = divmod(index, n)
        if 18 <= k < 25 and i in (3, 4):
            continue
        if face.mat in (GLAZE, SLIP) and 11 <= k < 27:
            u, v = i/n, (i+1)/n
            face.uv = ((u, height(k)), (v, height(k)), (v, height(k+1)), (u, height(k+1)))
        keep.append(face)
    wall.faces = keep
    # The first two samples describe the thin rim of the glaze and its return.
    chipped = {20: (44.64, 61.44), 21: (43.18, 61.90),
               22: (41.86, 63.03), 23: (40.77, 63.66), 24: (40.12, 64.69)}
    params = [0., .081, .163, .232, .292, .379, .445, .5, .582, .671, .741, .8, .87, .929, 1.]
    rows = [(0., .5, 1.)]+[params]*6+[(0., .5, 1.)]
    ids, chart, values = [], [], []
    for k, row in enumerate(rows, 18):
        for j, u in enumerate(row):
            a = (3+u*2)*TAU/n
            r, h = wheel(k, 0, a, *profile[k])
            loss = 0.
            if k in chipped and 0 < u < 1:
                q = (u-.477+.018*sin(3*k+.84*j))/.418
                loss = max(0, 1-abs(q)**1.47)**1.05
                loss *= 1+.091*cos(1.6*j)+.024*sin(.8*j+1.1*k)
                r += (chipped[k][0]-r+.163*sin(11*k+j*5))*loss
                h += (chipped[k][1]-h+.175*cos(13*k+j*1.76))*loss
                a += .0051*loss*sin(7.7*k+2.1*j)
            pos = (r*sin(a), h, r*cos(a))
            if u in (0., .5, 1.):
                idx = k*n+3+int(2*u)
                wall.vertices[idx] = pos
            else:
                idx = wall.vertex(pos)
            ids.append(idx)
            values.append((k, loss))
            chart.append((a/TAU, height(k)))
    for tri in adaptive_grid([len(row) for row in rows]):
        k = min(values[i][0] for i in tri)
        depth = sum(values[i][1] for i in tri)/3
        mat = SLIP if k == 18 else GLAZE
        if depth > {20: .544, 21: .29, 22: .17, 23: .401, 24: .452}.get(k, 1.1):
            mat = "Clay.Chip" if k > 20 else "Clay.Fracture"
        wall.face([ids[i] for i in tri], mat, [chart[i] for i in tri] if mat in (GLAZE, SLIP) else ())


def pot(out, level, rnd):
    # From the recessed underside, up the outside, over a rolled lip and back
    # down the inside. The drain goes all the way through the stoneware.
    if level == 0:
        profile = [(4.2, 3.8), (23, 3.8), (24.5, 3.3), (24.9, .65),
                   (25.6, 0), (28.2, 0), (29, .72), (29.3, 3.8), (30.4, 5.1),
                   (31.4, 6.5), (32.6, 13.2), (32.9, 14.2), (33.1, 15.6),
                   (39.9, 51.6), (40.3, 54), (41.5, 54.6), (43.4, 55.2),
                   (44.2, 56.4), (44.4, 58.7), (44.5, 60.3), (45, 65.1),
                   (44.7, 66.4), (43.6, 67.2), (41.3, 67.2), (40, 66.4),
                   (39.4, 65), (38.2, 57.4), (28.7, 11.8), (26.7, 9),
                   (4.2, 9), (3.7, 8.5), (3.7, 4.4)]
        bands = {**{k: CLAY for k in (*range(11), *range(27, 32))}, 18: SLIP}
        bands.update({k: "Clay.Foot" for k in (0, 1, 2, 3, 4, 5, 6, 30, 31)})
        # Uneven wheel throwing and a dipped boundary between glaze and biscuit.
        n = 44
        def wheel(k, i, a, r, y):
            if k < 6 or k > 27:
                return r, y
            wobble = .22*sin(3*a+y/48)+.089*cos(7*a-.45)
            shift = .16*cos(3*a+1.2)
            if k in (10, 11, 12):
                shift += .65*sin(4*a+.9)+.33*cos(11*a)+.28*sin(17*a)
            return r+wobble, y+shift
        wall = lathe("thrown pot", GLAZE, profile, n, loop=True, bands=bands,
                     shape=wheel, crease=52)
        chip_lip(wall, profile, n, wheel)
        out.append(wall)
    elif level == 1:
        profile = [(4, 3), (25, 3), (26, 0), (29.3, 0), (32.9, 14.2),
                   (40.4, 54), (44.2, 56), (44.4, 58.7), (44.5, 60.3),
                   (45, 66.4), (40, 67), (28, 9), (4, 9)]
        # Preserve the dipped glaze line and mineral trails around the wheel.
        uv = [None]*4+[.19+(66.4-y)*.0153 for r, y in profile[4:10]]+[.098, -.48, None]
        out.append(lathe("pot", GLAZE, profile, 20, loop=True, uv=uv,
                         bands={0: CLAY, 1: CLAY, 2: CLAY, 3: CLAY, 7: SLIP}))
    else:
        # A single closed section includes the recessed soil in the far LOD.
        p = lathe("pot", GLAZE, [(29, 0), (32.9, 14.2), (45, 66.4),
                  (39.4, 66.4), (38, 60), (0, 62)], 10,
                  uv=(None, .989, .19, .098, .011, None),
                  bands={0: CLAY, 4: "Earth.Loam"})
        p.faces[-1].mat = "Clay.Foot"
        out.append(p)
        return
    def dirt(k, i, a, r, h):
        return r, h+(rnd.uniform(-.82, .82) if k > 0 else 0)
    # The soil meets the tapered wall just below the lip.
    profile = ([(29.5, 11), (38.62, 59), (35, 60), (28, 60.8), (19, 61.4),
                (9, 61.8), (0, 62)] if level == 0 else
               [(35.5, 56), (38.6, 60), (0, 62)])
    out.append(lathe("potting soil", "Earth.Loam", profile, (24, 12, 8)[level],
                     shape=dirt if not level else None, crease=39))
    if not level:
        soil = out[-1]
        for k in range(15):
            a, r = rnd.uniform(0, TAU), rnd.uniform(6, 34)
            x, z = cos(a)*r, sin(a)*r
            size = rnd.uniform(.86, 2.25)
            y = surface_y(soil, x, z)+.08
            stone = lathe("grit", "Earth.Bark" if k % 4 else "Earth.Pumice",
                          [(0, -2.6), (.94, -.5), (.83, .4), (0, .85)], 5)
            stone.transform(lambda u, v, w: (x+(u+.35*w)*size,
                            y+(v*.82+.29*sin(3*k+u*1.7+w))*size, z+w*size*.72))
            out.append(stone)


def stem(t):
    return bezier((-.6, 57, 0), (-12, 111, 4), (10, 134, -8), (6, 178, -4), t)


def blade(out, level, name, mat, path, half_width, twist, bite=0):
    # The ridge, margins and the central vein follow the same petiole curve.
    rows, cols = ((23 if bite else 12, 5), (5, 3), (3, 2))[level]
    if name == "sepal":
        rows, cols = ((5, 3), (3, 2), (3, 2))[level]
    direction = unit(sub(path[-1], path[0]))
    lateral = unit(cross(Y, direction))
    normal = cross(direction, lateral)
    width = add(mul(lateral, cos(twist)), mul(normal, sin(twist)))
    up = unit(cross(direction, width))
    if level == 2:
        # Keep all seven leaflets. Four vertices around a lenticular midrib
        # and a pair of tapered ends give each a closed, eight-triangle shell.
        center = bezier(*path, .46)
        base = sub(path[0], mul(direction, .32))
        p = loft(name, mat, [[base], [add(center, mul(width, -half_width)),
                 add(center, mul(up, .56)), add(center, mul(width, half_width)),
                 add(center, mul(up, -.42))], [path[-1]]], crease=70)
        uv = ((.5, 1), (.01, .59), (.5, .54), (.99, .5), (.5, .54), (.5, .01))
        for f in p.faces:
            f.uv = tuple(uv[i] for i in f.ids)
            f.tint = (.78, .77, .69)
        out.append(p)
        return
    points, colors, mid, coords, thickness = [], [], [], [], []
    phase = path[-1][0]*.093+path[-1][2]*.19
    for i in range(rows):
        t = i/(rows-1)
        center = bezier(*path, t)
        mid.append(add(center, mul(up, .095)))
        width0 = (.018+.982*sin(pi*t)**.88)*(1.19-.38*t)*half_width
        for j in range(cols):
            q = 2*j/(cols-1)-1
            edge = abs(q) == 1
            erosion = 0
            if bite*q > 0:
                # Unequal bites. Let the inner samples follow the missing
                # tissue so the cut cannot fold through its own mid-surface.
                if bite > 0:
                    loss = .35*exp(-((t-.464)/.083)**2)+.09*exp(-((t-.57)/.034)**2)
                else:
                    loss = .32*exp(-((t-.64)/.074)**2)+.099*exp(-((t-.275)/.06)**2)
                erosion = loss*abs(q)
            tooth = (.041*cos(pi*i+q*.9)+.029*sin(34*t+phase+q)) if edge else 0
            radius = width0*(1+tooth+.069*q*sin(5*t+phase)-erosion)
            lift = radius*(.48*abs(q)-.26*q*q+.56*q*(t-.45)+.088*sin(9*t+phase)*q)
            if edge:
                lift += .65*sin(t*14+q*1.9+phase)*sin(t*pi)
            p = point(center, width, radius*q, up, lift)
            points.append(p)
            tint = .8+.18*t-.079*abs(q)+.066*cos(6*t+q)
            colors.append((tint, tint*(1-erosion*.81), tint*(.91-erosion*.64)))
            coords.append((.5+.493*q*(1-erosion*.57), .994-.988*t))
            thickness.append((.285-.098*t-.035*abs(q)) if level == 0 else .38)
    out.append(sheet(name, mat, points, grid(rows, cols), thickness,
                     colors=colors, underside=(.94, .83, .76), crease=68,
                     uv=coords, edge="Flora.Margin" if mat == LEAF else "Flora.Sepal"))
    if level == 0 and mat == LEAF:
        out.append(sweep("midrib", "Flora.Vein", mid[::2],
                         [.255*(1-.79*i/(rows-1)) for i in range(0, rows, 2)], 4, crease=95))


def foliage(out, level):
    n = (13, 7, 3)[level]
    shank = sweep("stem", STEM, [stem(i/n) for i in range(n+1)],
                  [2.28-.83*i/n+.12*sin(4*i) for i in range(n+1)], (9, 6, 4)[level])
    for i, (x, y, z) in enumerate(shank.vertices):
        t = y/178
        shank.colors[i] = (.76+.19*cos(8*t+x), .65+.16*sin(14*t+z*.8)+.17*t,
                           .75+.18*cos(x+z))
    out.append(shank)
    if level < 2:
        for t, a in ((.195, 2.7), (.455, -.1), (.648, 3.8), (.827, 1.85)):
            pos = stem(t)
            side = (cos(a), 0, sin(a))
            v = [point(pos, side, d, Y, h) for d, h in
                 ((.9, 0), (2.4, -.3), (3.8, -1.2), (5.1, -3.1))]
            out.append(sweep("prickle", "Flora.Thorn", v, [1.44, 1.04, .55, 0], 6))

    shoots = [
        (.295, (-22, 108, 6), [((-68, 119, 19), 11.7, -.87), ((-44, 91, 34), 8.2, -.42),
                                ((-34, 135, -21), 8.6, -.58)]),
        (.535, (21, 130, -2), [((67, 147, -13), 12.4, .93), ((53, 117, 28), 9.2, .64),
                                ((34, 161, -28), 7.6, .77)]),
        (.724, (-7, 154, -8), [((-34, 169, -29), 8.1, -.86)]),
    ]
    for t, node, leaves in shoots:
        root = stem(t)
        if level == 2:
            out.append(sweep("petiole", STEM, [root, node], [1.56, .93], 3))
        else:
            out.append(sweep("petiole", STEM, [root, add(mix(root, node, .47), (0, -.8, 1)), node],
                             [1.36, 1.1, .69], (6, 4)[level]))
        for k, (tip, w, twist) in enumerate(leaves):
            path = node, add(mix(node, tip, .36), (0, 7, .8)), add(mix(node, tip, .71), (0, 6, -1)), tip
            blade(out, level, "leaf", LEAF, path, w, twist,
                  (1 if tip[0] > 0 else -1) if not k and t < .7 else 0)


def flower(out, level, rnd):
    axis = unit((.13, .79, .61))
    u = unit(cross(axis, Z))
    v = cross(axis, u)
    origin = stem(1)

    def at(a, r, h):
        return point(add(origin, mul(axis, h)), u, r*cos(a), v, r*sin(a))

    if level < 2:
        out.append(lathe("hip", "Flora.Sepal", [(1.65, -2.6), (5.5, .3), (7.2, 6.4),
                         (6.8, 9.3), (3, 12)], (11, 7)[level], origin, axis))
    else:
        out.append(lathe("hip", "Flora.Sepal", [(2.4, -4), (7.2, 8), (0, 13)], 4, origin, axis))
        # At a distance preserve the cup and rolled silhouette as one closed,
        # scalloped shell. No transparent cards or disconnected petal tips.
        def lobes(k, i, a, r, h):
            if not r or not k:
                return r, h
            angle = a*(5-k//3)+k*1.14
            return r*(1+.047*sin(angle)+.038*cos(3*a)), h+1.35*cos(angle)+.6*sin(2*a)
        out.append(lathe("corolla", PETAL, [(3, 4), (35.6, 21.6), (29, 26.5),
                         (21.5, 24), (23.5, 34.4), (14.1, 29.2), (15, 38),
                         (6.8, 33), (7, 40.1), (0, 33.9)], 10, origin, axis,
                         uv=(.91, .021, .22, .89, .068, .94, .12, .9, .09, .93),
                         shape=lobes, crease=69))
        return
    if level < 2:
        for k in range(5):
            a = k*TAU/5+.26
            path = at(a, 3.9, 1.2), at(a, 11, 5.1), at(a+.15, 17, 8), at(a+.37, 21, 1+k*.35)
            blade(out, level, "sepal", "Flora.Sepal", path, 3.45, sin(a)*.55)

    # Spiral lap joints. Inner petals stand high, outer lips open and turn down.
    layers = [
        (5, 1.12, (4, 10, 23.9, 36.8), (4.3, 5.6, 31.5, 21)),
        (5, 1.12, (3, 11, 18.4, 29), (5.2, 10, 35, 30)),
        (4, 1.37, (2, 10.2, 13.4, 20.4), (6.7, 17, 37.4, 36.5)),
        (4, 1.46, (1, 6.9, 9.2, 11.5), (8.1, 21, 40.5, 39)),
        (3, 1.72, (.6, 4, 6.5, 3.8), (9.1, 21, 37, 40.4)),
    ]
    for layer, (count, span, radii, heights) in enumerate(layers):
        if level == 1 and layer == 4:
            continue
        for k in range(count):
            start = k*TAU/count+layer*2.37+.26+rnd.uniform(-.075, .075)
            phase = rnd.uniform(0, TAU)
            size, tilt = rnd.uniform(.955, 1.045), rnd.uniform(-1.2, 1.2)
            widths = ((6, 8, 10, 13, 17, 25, 42), (6, 8, 9, 12, 15, 22, 36),
                      (5, 6, 8, 10, 16, 33), (5, 6, 8, 11, 16, 30), (5, 6, 7, 13, 29))[layer]
            if level == 1:
                widths = (3, 4, 5, 11)
            def petal(q, u):
                phi = (u-.5)*pi
                s = sin(phi)
                t = q*(.592+.408*cos(phi))
                w = (1-t)**3, 3*(1-t)**2*t, 3*t*t*(1-t), t**3
                h0 = sum(a*b for a, b in zip(heights, w))
                r0 = sum(a*b for a, b in zip(radii, w))
                a = start+span*s*(.66+.39*sin(pi*.8*t))+.43*t
                wave = sin(phase+5.7*s)+.39*sin(phase*.8+10.2*s)
                curl = WEAR["petal_dehydration"]*(1-.225*layer)
                fold = (1.54+1.14*wave+.52*sin(17*s+phase)+.25*cos(22*s-2*phase))*curl*q**6
                h = h0+tilt*t-(5.3-layer*.67)*t*s*s+(1.14-.18*layer)*t**3*wave-fold
                r = r0*size*(1+.161*s-.05*s*s)+(.32+.67*wave)*t**4-.48*fold
                return at(a, r, h), (.5+.493*s, .992-.986*q), .315-.18*q+.022*wave

            rim = bend_samples(lambda u: petal(1, u)[0])
            points, coords, thickness = [], [], []
            for j, cols in enumerate(widths):
                # Concentrate samples at the lip. The terminal row sweeps a
                # half-ellipse into the sides instead of ending in square cuts.
                q = 1-(1-j/(len(widths)-1))**1.45
                for i in range(cols):
                    fraction = i/(cols-1)
                    pos, uv, width = petal(q, fraction+(rim(fraction)-fraction)*q)
                    points.append(pos)
                    coords.append(uv)
                    thickness.append(width if not level else .32)
            out.append(sheet("petal", PETAL, points, adaptive_grid(widths), thickness,
                             uv=coords, edge="Flora.Cut", crease=72))
    if not level:
        # The last rolled petal winds into the bud; its long edge is a helix,
        # not a flat disk. The root tucks inside the receptacle.
        points, uv = [], []
        widths = (8, 12, 19, 27, 32)
        for j, n in enumerate(widths):
            t = (0, .47, .83, .955, 1)[j]
            for i in range(n):
                s = i/(n-1)
                a = 1.38+TAU*1.18*s+.6*t
                r = (3.18-2.82*s)*(.71+.35*t)+.24*sin(t*pi)
                h = 10.2+(29.35+1.38*sin(s*pi)+.44*cos(9*s))*t
                points.append(at(a, r, h))
                uv.append((.04+.92*s, .98-.94*t))
        out.append(sheet("bud", PETAL, points, adaptive_grid(widths), .131,
                         edge="Flora.Cut", uv=uv, crease=55))


def model(level):
    out = []
    pot(out, level, Random(ROSE.seed))
    foliage(out, level)
    flower(out, level, Random(ROSE.seed+1))
    return out
