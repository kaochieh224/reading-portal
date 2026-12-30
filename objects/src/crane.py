"""Duplex washi crane. Valley and mountain folds share mid-surface vertices."""
from math import cos, sin, pi
from random import Random

from config import CRANE
from parts import add, sub, mul, unit, cross, mix, sheet, grid, sweep, loft, O

FACE = "Paper.Aged"
FOLD = "Paper.Return"
VERSO = "Paper.Ivory"
CUT = "Paper.Cut"
LINT = "Paper.Fuzz"


def crease_panel(out, name, nodes, tris, samples, *, bends=None, tint=FACE,
                 reverse=VERSO, thick=.23, axes=(0, 1), offset=(.08, .13),
                 pitch=93, pressed=(), mirror=False, crease=35, unroll=None):
    """Subdivide a folded net, keeping both sides of each crease registered.

    Edge displacements are shared quadratic control offsets. Subtle springback
    bows each triangular facet without separating its joints. Each outside
    edge has its own real, fibre-coloured paper cross section.
    """
    bends = bends or {}
    lookup, points, colors, thickness, uv, faces = {}, [], [], [], [], []
    n = samples
    for index, tri in enumerate(tris):
        a, b, c = (nodes[i] for i in tri)
        normal = unit(cross(sub(b, a), sub(c, a)))
        rows = {}
        for i in range(n+1):
            for j in range(n+1-i):
                counts = (n-i-j, i, j)
                key = tuple(sorted((v, k) for v, k in zip(tri, counts) if k))
                if key not in lookup:
                    w = [k/n for k in counts]
                    v = O
                    for p, s in zip((a, b, c), w):
                        v = add(v, mul(p, s))
                    bright = .91
                    for q, r in ((0, 1), (1, 2), (2, 0)):
                        pair = tuple(sorted((tri[q], tri[r])))
                        shift = bends.get(pair)
                        if shift:
                            v = add(v, mul(shift, 4*w[q]*w[r]))
                        if pair in pressed and 1-w[q]-w[r] < .0001:
                            bright = 1.
                    lift = 27*w[0]*w[1]*w[2]*(.13+.24*sin(3.14*index+.82))
                    v = add(v, mul(normal, lift))
                    x, y, z = v
                    lookup[key] = len(points)
                    points.append(v)
                    colors.append((bright, bright*.988, bright*.946))
                    thickness.append(thick*(1+.068*sin(.23*x+.39*z+.26*y)))
                    u0, v0 = unroll(v) if unroll else (v[axes[0]], v[axes[1]])
                    uv.append((offset[0]+u0/pitch, offset[1]-v0/pitch))
                rows[i, j] = lookup[key]
        for i in range(n):
            for j in range(n-i):
                faces.append((rows[i, j], rows[i+1, j], rows[i, j+1]))
                if i+j < n-1:
                    faces.append((rows[i+1, j], rows[i+1, j+1], rows[i, j+1]))
    if mirror:
        faces = [f[::-1] for f in faces]
    part = sheet(name, tint, points, faces, thickness, colors=colors, back=reverse,
                 edge=CUT, crease=crease, uv=uv)
    out.append(part)
    # Return the actual centreline for binding ridges or lifting a few fibres.
    def edge(a, b):
        return [points[lookup[tuple(sorted((v, k) for v, k in ((a, n-j), (b, j)) if k))]]
                for j in range(n+1)]
    return edge


def feathery_edge(out, path, rng, count):
    for _ in range(count):
        i = rng.randrange(len(path)-1)
        a, b = path[i], path[i+1]
        p = mix(a, b, rng.uniform(.1, .9))
        along = unit(sub(b, a))
        lift = (rng.uniform(-.25, .25), rng.uniform(.16, .56), rng.uniform(-.3, .3))
        q = add(add(p, lift), mul(along, rng.uniform(.27, .82)))
        mid = add(mix(p, q, .54), (.04, .073, .06))
        out.append(sweep("loose fibre", LINT, [p, mid, q], [.058, .038, 0], 3))


def wings(out, lod, rng):
    for s in (1, -1):
        # Two unequal tips and a shallow curled trailing edge from storage.
        tip = (12.8, 65.5, 86.9) if s > 0 else (3.5, 77.1, -86.9)
        a, b = (-23.2, 23.2, s*2.2), (23.4, 23.4, s*2.2)
        c = (-.6, 29, s*14.3)
        heel = (0, .26, s*8.8)
        nodes = [heel, a, c, b, tip, (-9.8, .26, s*6.7), (9.8, .26, s*6.7)]
        bends = {(1, 4): (-.63, .89, .66*s), (3, 4): (.75, -1.07, -.7*s),
                 (2, 4): (.85, 1.94, -.3*s), (0, 2): (.12, .26, .71*s),
                 (0, 3): (.38, -.19, .23*s), (0, 1): (-.25, .17, .09*s)}
        wing = "Paper.Tide" if s < 0 else FACE
        def flatten(v):
            # Measure travel along the folded sheet. Projecting the steep
            # gusset on XZ stretches the fibres into vertical stripes.
            x, y, z = v
            h = y-29+.25*abs(x)
            return x, z+s*(min(h, 0)*1.09+max(h, 0)*.16)
        main = crease_panel(out, "wing", nodes, [(0, 1, 2), (0, 2, 3), (1, 4, 2),
                            (2, 4, 3), (0, 5, 1), (0, 3, 6)],
                            (10, 4, 1)[lod], bends=bends, tint=wing, reverse=wing, axes=(0, 2),
                            pitch=80, offset=(.38, 1.04 if s > 0 else -.08),
                            pressed=((0, 2), (2, 4)), mirror=s > 0, crease=23, unroll=flatten)
        # Tent-like back. It meets the wing roots at their common fold.
        ridge = (.6, 47.2, 0)
        crease_panel(out, "back", [a, c, b, ridge], [(0, 1, 3), (1, 2, 3)],
                     (6, 3, 1)[lod], bends={(1, 3): (.1, .24, .43*s)},
                     reverse=FACE, mirror=s < 0, offset=(.91, .42))
        if lod == 2:
            continue
        # Small reverse fold, with an exposed off-white paper edge under the wing.
        edge = main(1, 4)
        rail, colors = [], []
        for j, p in enumerate(edge):
            q = j/(len(edge)-1)
            v = mix(p, c, .103*(1-q)**.84+.003)
            rail.extend([add(p, (.01, -.054, .06*s)), add(v, (0, -.55*(1-q)-.24, .23*s))])
            colors.extend([(.99, .93, .83), (.91, .75, .55)])
        out.append(sheet("wing hem", VERSO, rail, grid(len(edge), 2), .168,
                         colors=colors, edge=CUT, back=VERSO, crease=37))
        # The lower gusset has a separate coloured return and a visible opening.
        crease_panel(out, "wing pocket", [nodes[5], a, (-4.3, 22, 10.95*s)],
                     [(0, 1, 2)], (5, 2)[lod], tint=FOLD, reverse=FOLD, thick=.19,
                     bends={(0, 1): (-.12, .06, .32*s), (1, 2): (0, .26, .31*s)})
        if lod == 0:
            spine = main(2, 4)
            out.append(sweep("burnished fold", CUT, spine,
                             [.119+.026*cos(j*.6) for j in range(len(spine))], 5, crease=81))
            feathery_edge(out, edge, rng, 8)
            feathery_edge(out, main(3, 4), rng, 6)
    # Close the centre pleats across the gap between the two wing roots.
    # A folded valley, rather than a flat cap, remains visible from overhead.
    for side in (-1, 1):
        x, y = (-23.2, 23.2) if side < 0 else (23.4, 23.4)
        valley = [(x, y, -2.2), (x-side*3.8, y-.7, 0), (x, y, 2.2)]
        crease_panel(out, "back pleat", valley+[(.6, 47.2, 0)],
                     [(0, 1, 3), (1, 2, 3)], (5, 3, 1)[lod],
                     tint=FACE, reverse=FACE, axes=(2, 1), offset=(.32, .81), crease=22)
        skirt = [(side*9.8, .26, -6.7), (side*11.6, .26, 0), (side*9.8, .26, 6.7)]
        crease_panel(out, "belly gusset", skirt+valley, [(0, 1, 3), (1, 4, 3),
                     (1, 2, 4), (2, 5, 4)], (5, 3, 1)[lod], tint=FOLD, reverse=VERSO,
                     axes=(2, 1), offset=(.35, .83), crease=24,
                     bends={(1, 4): (-side*.94, .17, .086)})


def extremities(out, lod, rng):
    # A return on both sides of the neck. The two long creases meet the
    # reverse-folded beak along an oblique, closed hinge.
    ties = []
    for s in (1, -1):
        nodes = [(-2.7, 3.4, s*1.92), (-23.3, 20.3, s*1.46),
                 (-61, 65, s*.62), (-56.8, 75.8, s*.32),
                 (-11.7, 26.1, s*1.2), (-36.4, 44.6, s*3.41)]
        n = (6, 3, 1)[lod]
        folds = [(0, 1, 5), (0, 5, 4), (1, 2, 5), (2, 3, 5), (5, 3, 4)]
        line = crease_panel(out, "neck", nodes, folds, n, mirror=s > 0, reverse=FOLD,
                            bends={(1, 2): (-.76, .32, .12*s), (3, 4): (.32, -.64, .16*s)},
                            offset=(.96, .25), pitch=57, pressed=((0, 5), (3, 5)), crease=16)
        head = [nodes[2], nodes[3], (-81.2, 55.5, s*.16), (-64.4, 68.5, 2.16*s)]
        beak = crease_panel(out, "beak", head, [(0, 1, 3), (1, 2, 3), (2, 0, 3)],
                           (5, 2, 1)[lod], mirror=s < 0, tint=FACE, reverse=FOLD,
                           bends={(1, 2): (-.21, .29, -.025*s)},
                           offset=(.84, .86), pitch=51, crease=18)
        nodes = [(2.62, 3.49, s*1.89), (25.8, 22.7, s*1.52),
                 (81.6, 69.33, s*.19), (10.3, 29.8, s*.68), (25.1, 28.97, s*2.87)]
        tail = crease_panel(out, "tail", nodes, [(0, 1, 4), (1, 2, 4), (4, 2, 3), (4, 3, 0)],
                            (6, 3, 1)[lod], mirror=s < 0, reverse=FOLD,
                            bends={(1, 2): (.97, -.69, .12*s), (2, 3): (.39, .8, .14*s)},
                            offset=(.63, .44), pitch=72, pressed=((2, 4),), crease=19)
        ties.append((line(1, 2), tail(1, 2), beak(2, 0), line(0, 1), tail(0, 1)))
        if lod == 0:
            feathery_edge(out, beak(1, 2), rng, 5)
            feathery_edge(out, line(1, 2), rng, 6)
            feathery_edge(out, tail(2, 3), rng, 5)
            for path in (line(1, 2), line(5, 3), tail(4, 2), beak(0, 2)):
                out.append(sweep("polished crease", CUT, path, .163, 5, crease=81))
            # A doubled edge along the rear of the neck. The torn top layer
            # is narrow enough to show the yellowed, unprinted paper beneath.
            ribbon = []
            for i, p in enumerate(line(4, 3)):
                t = i/n
                ribbon.extend([add(p, (0, 0, .051*s)),
                               add(p, (-1.42*(1-t)-.065, -.54*(1-t), (.27+.71*(1-t))*s))])
            out.append(sheet("neck fold", VERSO, ribbon, grid(n+1, 2), .174, edge=CUT))
        if lod < 2:
            # Trapped cream reverse in the slight opening between the long folds.
            a, b = (-22.97, 20.13, s*1.35), (-60.94, 64.86, s*.52)
            crease_panel(out, "neck lining", [a, b, (-22.68, 19.83, s*.04)],
                         [(0, 1, 2)], (3, 1)[lod], tint=VERSO, reverse=VERSO, thick=.16)
    for j, (front, rear) in enumerate(zip(*ties)):
        pleat = []
        for a, b in zip(front, rear):
            c = mix(a, b, .5)
            if j >= 3:
                pleat.extend([a, b])
            else:
                pleat.extend([a, add(c, (0, abs(a[2])*.56, 0)), b])
        out.append(sheet("inside reverse", FOLD, pleat, grid(len(front), 2 if j >= 3 else 3), .148,
                         back=FACE, edge=CUT, crease=29))
    # Folded spines close the outermost seams, including the top of the beak.
    for a, b, w, h in [((-56.8, 75.8, 0), (-81.2, 55.5, 0), .32, .16),
                        ((10.3, 29.8, 0), (81.6, 69.33, 0), .68, .19)]:
        out.append(sheet("return", FACE, [add(a, (0, 0, -w)), add(a, (0, 0, w)),
                         add(b, (0, 0, h)), add(b, (0, 0, -h))], [(0, 1, 2, 3)],
                         .18, edge=CUT))


def opened_base(out, level):
    # Open the lower square into two flat folds. Its outline is shared by the
    # wing and gusset panels. The paper itself, not a pedestal, bears the weight.
    contour = [(-11.6, 0), (-9.8, -6.7), (0, -8.8), (9.8, -6.7),
               (11.6, 0), (9.8, 6.7), (0, 8.8), (-9.8, 6.7)]
    out.append(loft("spread base", FACE,
                    [[(x*q, y, z*q) for x, z in contour] for y, q in [(.13, .99), (.35, 1)]],
                    caps=(VERSO, FACE), crease=18))
    for s in (-1, 1):
        # Two turned corners on the underside, laid on the floor. Clip their
        # inner edges short of the centre to preserve the narrow valley.
        half = [(-11.42, .19), (-9.74, 6.56), (0, 8.68), (9.74, 6.56), (11.42, .19)]
        out.append(loft("lower return", FOLD,
                        [[(x, y, z*s) for x, z in half] for y in (0, .178)],
                        caps=(FACE, VERSO), crease=25))
    if level < 2:
        # Opposed pocket folds tucked under the breast and tail.
        for s in (-1, 1):
            pts = [(11.6*s, .25, 0), (9.8*s, .25, 6.7), (9.8*s, .25, -6.7),
                   (s*5.8, 5.93, .2), (s*1.5, .34, 0)]
            crease_panel(out, "tucked fold", pts, [(0, 1, 3), (1, 4, 3), (4, 2, 3),
                         (2, 0, 3)], (4, 2)[level], axes=(0, 2), tint=FOLD)


def model(level):
    out = []
    rng = Random(CRANE.seed)
    opened_base(out, level)
    wings(out, level, rng)
    extremities(out, level, rng)
    return out
