"""Unbranded mechanical 35 mm SLR. The lens axis points at +Z."""
from math import sin, cos, pi
from random import Random

from config import CAMERA
from parts import TAU, X, Y, Z, add, mul, plate, loft, lathe, sweep, sheet, grid, rounded_rect

SATIN = "Metal.Satin"
BRIGHT = "Metal.Chrome"
STEEL = "Metal.Gunmetal"
BLACK = "Metal.BlackOxide"
GOLD = "Metal.Brass"
GRIP = "Rubber.Pebble"
RUBBER = "Rubber.Charcoal"
ENAMEL = "Enamel.Carbon"
RED = "Enamel.Vermilion"
BONE = "Enamel.Ivory"
GLASS = "Optics.Blue"
PUPIL = "Optics.Iris"
VIOLET = "Optics.Violet"
CYAN = "Optics.Cyan"
CENTER = (4, 37, 0)


def fastener(out, p, axis, radius, roll, metal=BRIGHT):
    """Domed head and a blued driver slot seated across its flat."""
    r = radius
    out.append(lathe("fastener", metal, [(r, -.23*r), (r, .09*r),
                     (.83*r, .24*r)], 8, p, axis))
    out.append(plate("slot", ENAMEL, add(p, mul(axis, .24*r)),
                     (r*1.21, r*.21, r*.08), axis=axis, roll=roll))


def housing(out, lod):
    if lod == 2:
        outline = rounded_rect(138, 46.5, 8.9, 1)
        out.append(loft("cover", SATIN, [[(x, y, z) for x, z in outline]
                        for y in (0, 6.5, 61, 73)], bands={1: GRIP}, weighted=True))
    else:
        n = (4, 2)[lod]
        out.append(plate("vulcanite", GRIP, (0, 34.3, 0), (137, 45.6, 56.2),
                         9.2, (.47 if not lod else 0), n, axis=Y))
        out.append(plate("baseplate", SATIN, (0, 3.25, 0), (138, 46, 6.5),
                         9.4, .74 if not lod else 0, n, axis=Y))
        if not lod:
            rub(out[-1], n)
        out.append(plate("top plate", SATIN, (0, 67.24, 0), (138, 46, 11.6),
                         9.4, .86 if not lod else 0, n, axis=Y))
        if not lod:
            rub(out[-1], n)
            loose_corner(out)
            for y in (6.75, 61.28):
                out.append(plate("gasket", BLACK, (0, y, 0), (137.6, 46, .81), 9.3, 0, 3, axis=Y))
        out.append(plate("lens standard", SATIN, (4, 37.2, 24.2),
                         (60.5, 64.1, 5.8), 4.1, .76 if not lod else 0, n))

    # Pentaprism casting: two raked shoulders, small ridge and a shallow front step.
    shape = [(-24, 66), (24, 66), (24, 77), (11, 91), (-11, 91), (-24, 77)]
    profiles = [(-22.9, .97), (-21.9, 1), (21, 1), (25.9, .945), (26.7, .89)]
    if lod > 0:
        profiles = [(-22, 1), (25, 1)]
    out.append(loft("prism housing", SATIN,
                    [[(4+x*s, 78+(y-78)*s, z) for x, y in shape] for z, s in profiles],
                    crease=33, weighted=True))
    if lod == 2:
        out.append(plate("prism inset", BLACK, (4, 78.1, 25.1), (30, 8.4, 1.4)))
        out.append(plate("flash shoe", STEEL, (4, 91.5, -5), (18.6, 20.2, 3.1), axis=Y))
    else:
        out.append(plate("prism inset", BLACK, (4, 78.1, 26.7 if lod == 0 else 25.1),
                         (30, 8.4, 1.4), 1.2, .35 if not lod else 0, 1))
        out.append(plate("flash shoe", STEEL, (4, 91, -5),
                         (18.6, 20.2, 1.7), 1.1, 0, 1, axis=Y))
        for x in (-4, 12):
            out.append(plate("shoe channel", BRIGHT, (x, 92, -5),
                             (2, 18, 2.6), axis=Y))
            if not lod:
                out.append(plate("shoe lip", SATIN, (x+(-.84 if x > 4 else .84), 93.4, -5),
                                 (3.8, 18, .85), 0, .22, axis=Y))
        if not lod:
            out.append(lathe("contact", GOLD, [(2.15, 91.78), (2.0, 92.21)], 12, (4, 0, -4)))
            for x in (-7.5, 15.5):
                fastener(out, (x, 78.1, 27.39), Z, 1.13, .24*x, GOLD)


def rub(part, n):
    # Loss of plating along the returns and more heavily handled radii.
    width = 4*(n+1)
    for i, f in enumerate(part.faces[:3*width]):
        row, k = divmod(i, width)
        if row != 1 and (k in (0, 1, 2, 6, 7, 8, 12, 13, 15, 16) or (row == 0 and k == 9)):
            f.mat = GOLD


def loose_corner(out):
    """A real folded return, its backing visible above a worn patch of glue."""
    patch = [(45, 7.1, 22.81), (58.7, 7.1, 22.81),
             (58.53, 15.31, 22.81), (47.2, 12.29, 22.81)]
    out.append(sheet("exposed cement", "Rubber.Backing", patch, [(0, 1, 2, 3)], .23))
    pts = []
    for i in range(9):
        t = i/8
        for j in range(12):
            u = j/11
            x = 43.6+15.4*u-1.33*t**3*u
            y = 18.7-11.67*t+(.29*sin(12*u)+.16*cos(28*u)+6.27*u**3)*t**3
            z = 22.49+.64*t+3.87*t**3*u**2+.16*t*sin(u*9)
            pts.append((x, y, z))
    out.append(sheet("lifted grip", GRIP, pts, [f[::-1] for f in grid(9, 12)], .61,
                     back="Rubber.Backing", edge="Rubber.Backing"))


def collar(out, name, metal, r, h, d, n, origin=CENTER, axis=Z, bevel=.35, start=0):
    # Skip internal bevels under the sleeve. Both axial ends remain sealed.
    b = min(bevel, d*.38)
    prof = ([(r-b, h), (r, h+b), (r, h+d-b), (r-b, h+d)] if b else
            [(r, h), (r, h+d)])
    p = lathe(name, metal, prof, n, origin, axis, weighted=True, start=start)
    out.append(p)
    return p


def sleeve(out, name, metal, r, h, d, n=36, shift=0):
    p = lathe(name, metal, [(r, h), (r, h+d)], n, CENTER, Z, start=shift, uv=True)
    p.faces[-2].mat = p.faces[-1].mat = BLACK
    for f in p.faces[:-2]:
        f.uv = tuple((1-u, v) for u, v in f.uv)
    out.append(p)


def lens(out, lod):
    n = (40, 20, 10)[lod]
    if lod == 2:
        # The mount, sleeves and glass share a single section. Keep the same
        # charts as the near lens to avoid a flash of solid black on switch.
        p = lathe("assembly", BLACK, [(31, 22), (31, 31), (27, 33), (27, 43),
                  (28, 48), (28, 66), (28, 82), (20, 82), (17, 77), (10, 79),
                  (0, 79.5)], n, CENTER, Z, start=-TAU*.21875,
                  bands={0: SATIN, 1: SATIN, 2: "Metal.Scale", 3: SATIN,
                         4: "Metal.Knurl", 6: STEEL, 7: ENAMEL, 8: GLASS, 9: PUPIL})
        for i, f in enumerate(p.faces):
            if i//n in (2, 4):
                u = 1-i%n/n+(.21875 if i//n == 4 else 0)
                f.uv = ((u, 1), (u-1/n, 1), (u-1/n, 0), (u, 0))
        out.append(p)
        return
    if lod == 0:
        mount = [(30.1, 25), (32.3, 27), (32.3, 28.4), (31.8, 29.1),
                 (30.1, 29.3), (30.1, 31.6), (28.8, 32.6), (26.6, 32.7),
                 (26.2, 42.3), (27.5, 43.6), (27.5, 47.6), (25.3, 49.2),
                 (25.3, 66.1), (27.6, 66.7), (27.6, 71.2), (26, 71.5),
                 (26, 74.6), (28.15, 75.2), (28.15, 81.6), (27.5, 82.3),
                 (26.1, 82.3), (25.6, 81.7), (25.3, 79.4), (24.9, 79.1),
                 (20.65, 79.1), (19.9, 78.45), (19.9, 77.5), (18.4, 76.1),
                 (18.45, 75.55), (16.9, 74.3)]
        bands = {0: SATIN, 1: BRIGHT, 2: SATIN, 3: BLACK, 4: SATIN, 5: BRIGHT,
                 6: SATIN, 8: SATIN, 9: SATIN, 10: BRIGHT, 13: STEEL, 14: SATIN,
                 18: BRIGHT, 19: SATIN, 20: STEEL, 21: ENAMEL, 23: ENAMEL, 24: STEEL,
                 25: ENAMEL, 26: BLACK, 27: VIOLET, 28: PUPIL}
    else:
        mount = [(32, 25), (32, 29), (27, 32), (27, 43), (28, 43), (28, 47),
                 (27, 48), (27, 74), (28, 76), (28, 82), (25, 82), (18, 77), (18, 74)]
        bands = {0: SATIN, 1: BRIGHT, 4: SATIN, 5: SATIN, 9: SATIN, 10: ENAMEL}
    out.append(lathe("focusing helicoid", BLACK, mount, n, CENTER, Z, bands=bands, weighted=True))
    if not lod:
        sleeve(out, "aperture scale", "Metal.Scale", 26.87, 33.05, 9, n, -TAU*.21875)
        sleeve(out, "focus grip", "Metal.Knurl", 28.36, 50.6, 14.6, n)
        for z in (49.7, 65.17):
            collar(out, "focus rim", BLACK, 28.6, z, 1.12, n, bevel=.31)
        for z in (76.5, 78.35):
            out.append(lathe("filter ridge", STEEL, [(28, z), (28.45, z+.12),
                             (28.46, z+.58), (28, z+.62)], 32, CENTER, Z, loop=True))
        out.append(plate("aperture index", RED, (4, 64.54, 45.5), (1.06, .24, 3.8)))
        for k in range(-8, 9):
            a = k*.103
            r = 27.62
            pos = (4+r*sin(a), 37+r*cos(a), 68.7)
            out.append(plate("distance tick", BONE if k else RED, pos, (.39, .22, 3.7 if k%4 == 0 else 1.83),
                             roll=-a))
        for k in range(3):
            a = .18+k*TAU/3
            p = (4+29.25*sin(a), 37+29.25*cos(a), 32.28)
            fastener(out, p, Z, .83, k+.45, STEEL)
    else:
        sleeve(out, "scale", "Metal.Scale", 27.2, 33, 9, n, -TAU*.21875)
        sleeve(out, "rubber", "Metal.Knurl", 28.45, 49, 17, n)

    # Convex optical element with a coated shoulder and a dark central pupil.
    profile = ([(18.2, 73.9), (18.2, 75.6), (17.8, 76.1), (16.3, 76.7),
                (15.3, 77.1), (13.1, 77.7), (11.4, 78.1), (9, 78.55),
                (5, 79), (0, 79.18)] if not lod else
               [(18.2, 73.9), (17.8, 76.1), (14, 77.6), (9, 78.5), (0, 79.18)])
    bands = ({0: BLACK, 1: CYAN, 2: GLASS, 3: VIOLET, 4: GLASS, 5: GLASS,
              6: GLASS, 7: PUPIL, 8: PUPIL} if not lod else {1: VIOLET, 3: PUPIL})
    out.append(lathe("coated element", GLASS, profile, n, CENTER, Z, bands=bands))


def controls(out, lod):
    # Front view puts the right-hand controls at negative X.
    n = (24, 12, 6)[lod]
    for x, z, r in [(-31.5, -.5, 9.8), (49.3, .3, 11.5), (-53, -.5, 9.8)]:
        pos = (x, 0, z)
        if lod == 2:
            collar(out, "control", SATIN if x != -31.5 else BLACK, r, 72.5, 7, n,
                   pos, Y, 0)
            continue
        if not lod:
            collar(out, "seat", BLACK, r+.38, 72.58, 2.22, n, pos, Y)
        height = 5.5 if x != -53 else 3.6
        metal = BLACK if x == -31.5 else SATIN
        profile = ([(r-.36, 74.45), (r, 74.95), (r, 74.3+height), (r-.48, 74.8+height)]
                   if not lod else [(r, 72.8), (r, 74.8+height)])
        def knurl(k, i, a, radius, h):
            return radius-(.52 if k in (1, 2) and i%2 else 0), h
        out.append(lathe("milled dial", metal, profile, n*2 if not lod else n,
                         pos, shape=knurl if not lod else None, weighted=True))
        if x == -31.5 and not lod:
            collar(out, "speed cap", SATIN, 4.3, 80.16, .74, 14, pos, Y, 0)
            for k in range(12):
                a = TAU*k/12+.17
                p = (x+7.38*cos(a), 80.31, z+7.38*sin(a))
                out.append(plate("detent", RED if not k else BONE, p,
                                 (2.12 if k%3 == 0 else 1.33, .49, .21), axis=Y, roll=-a))
        if x == 49.3:
            out.append(plate("rewind crank", BRIGHT, (49.3, 80.85, .3),
                             (18.3, 4.76, 1.25), 1, .32 if not lod else 0, 1, axis=Y, roll=.38))
            if not lod:
                collar(out, "crank pin", STEEL, 1.75, 81.12, .84, 10, (55.4, 0, -2.1), Y, .15)
                collar(out, "rewind grip", BLACK, 2.24, 81.3, 2, 10, (42.9, 0, 2.9), Y, .21)
    if lod < 2:
        collar(out, "release bezel", STEEL, 5.1, 72.8, 2.7, n, (-45.6, 0, 13.6), Y, .48)
        collar(out, "release", BRIGHT, 3.91, 75.09, 2.7, n, (-45.6, 0, 13.6), Y, .44)
        collar(out, "advance hub", STEEL, 6, 78.2, 1.98, n, (-53, 0, -.5), Y, .32)
        arm = [(-48, -3), (-52, 1), (-66, -12), (-62, -14)]
        out.append(loft("advance lever", SATIN, [[(x, y, z) for x, z in arm] for y in (76.1, 78.65)]))
        out.append(plate("lever elbow", GOLD, (-65.4, 77.39, -16.5),
                         (4.5, 10.8, 2.43), axis=Y, roll=-.32))
        out.append(plate("thumb pad", RUBBER, (-67.6, 77.46, -20.5),
                         (7.2, 16, 3.65), 1.4, .53 if not lod else 0, 2, axis=Y, roll=-.32))
    if not lod:
        fastener(out, (-53, 80.2, -.5), Y, 2.33, -.2)
        collar(out, "cable thread", BLACK, 1.19, 77.72, .27, 10, (-45.6, 0, 13.6), Y, 0)


def fittings(out, lod, rng):
    if lod == 2:
        out.append(plate("finder", RUBBER, (4, 74, -24), (29, 14, 7)))
        for side in (-1, 1):
            out.append(plate("lug", STEEL, (71.3*side, 53.7, 5.2), (9, 6.1, 4.5)))
        return
    n = (3, 1)[lod]
    out.append(plate("film door", BLACK, (0, 34, -23.18), (120.1, 54.9, 1.81),
                     2.4, .54 if not lod else 0, n))
    out.append(plate("door covering", GRIP, (0, 34, -24.23),
                     (115, 50.57, .86), 2.46, .22 if not lod else 0, n))
    out.append(plate("eyecup", RUBBER, (4, 74.3, -24.7), (31.4, 16.8, 7.9),
                     3.5, 1.25 if not lod else 0, n))
    out.append(plate("finder trim", STEEL, (4, 74.3, -28.7), (23.7, 13, 1.08),
                     1.66, .32 if not lod else 0, n))
    out.append(plate("viewfinder", GLASS, (4, 74.3, -29.22), (18, 9, .75),
                     1.03, .22 if not lod else 0, n))
    # Mechanical self-timer, flash sync socket and lens release.
    pos = (-44, 38, 0)
    collar(out, "timer socket", STEEL, 6.97, 22.5, 2.51, (20, 10)[lod], pos, Z)
    collar(out, "timer cap", SATIN, 5.87, 24.6, 3.18, (20, 10)[lod], pos, Z)
    out.append(plate("timer lever", SATIN, (-47.6, 30, 26.3), (5.5, 20.6, 2.4),
                     2, .45 if not lod else 0, n, roll=-.418))
    collar(out, "timer dot", RED, 1.59, 27.45, .41, (12, 7)[lod], (-50.41, 23.78, 0), Z, 0)
    collar(out, "lens lock", SATIN, 4.2, 22.62, 5, (14, 8)[lod], (40, 37, 0), Z)
    if lod == 1:
        for s in (-1, 1):
            out.append(plate("lug base", SATIN, (69*s, 54.3, 5.2), (6.5, 8.4, 7.6), 1.1, 0, 1))
            out.append(lathe("strap eye", SATIN, [(3.7, -1.55), (3.7, 1.55),
                             (1.96, 1.55), (1.96, -1.55)], 8, (73*s, 54.3, 5.2), Z, loop=True))
            path = [(s*(75.8-2.8*cos(i*TAU/10)), 48.03+5*cos(i*TAU/10),
                     5.2+5.95*sin(i*TAU/10)) for i in range(10)]
            out.append(sweep("strap ring", BRIGHT, path, .8, 4, closed=True, crease=95))
        out.append(plate("memo tray", BLACK, (4, 34.88, -25.46), (36, 32, 2.4)))
        out.append(plate("film tab", BONE, (4, 36.16, -26.8), (29, 25.53, .63)))
        out.append(plate("film code", RED, (4, 43.2, -27.13), (24, 4.48, .23)))
        for k in range(-4, 5):
            a = k*.206
            # Seat each mark on the 20-sided sleeve, not its bounding circle.
            r = 27*cos(pi/20)/cos(a % (TAU/20)-pi/20)
            pos = (4+r*sin(a), 37+r*cos(a), 68.7)
            out.append(plate("distance tick", BONE if k else RED, pos, (.59, .34, 3.7 if k%2 == 0 else 1.83),
                             roll=-a))
        return
    fastener(out, (-44, 38, 27.8), Z, 2.27, .81, STEEL)
    collar(out, "lock cap", RUBBER, 3.3, 27.51, .61, 14, (40, 37, 0), Z, .17)
    out.append(lathe("sync socket", BRIGHT, [(3.65, 22.6), (3.65, 25.7), (3.22, 26.18),
                     (2.21, 26.18), (2.21, 23.8)], 14, (53, 52, 0), Z, bands={3: BLACK}))
    collar(out, "sync pin", GOLD, .82, 23.71, 1.68, 9, (53, 52, 0), Z, .12)
    for s in (-1, 1):
        x = s*67
        out.append(plate("lug plate", SATIN, (x, 54.3, 5.2), (10.5, 11.3, 4.2),
                         1.6, .5, 2, axis=X))
        collar(out, "lug boss", BRIGHT, 3.15, 68.5, 3.08, 12, (0, 54.3, 5.2), (s, 0, 0))
        # Folded strap eye with a captive metal split ring.
        out.append(lathe("strap eye", SATIN, [(3.7, -1.55), (3.7, 1.55),
                         (1.96, 1.55), (1.96, -1.55)], 12, (73*s, 54.3, 5.2), Z, loop=True))
        path = [(s*(75.8-2.8*cos(i*TAU/16)), 48.03+5*cos(i*TAU/16),
                 5.2+5.95*sin(i*TAU/16)) for i in range(16)]
        out.append(sweep("strap ring", BRIGHT, path, .73, 5, closed=True, crease=76))
        for z in (-16.2, 16.2):
            fastener(out, (55*s, .04, z), (0, -1, 0), 1.42, rng.uniform(-1, 1), STEEL)
    for i in range(5):
        collar(out, "hinge barrel", STEEL if i%2 else BLACK, 2.32,
               8.55+i*10.2, 10, 10, (59.6, 0, -22.1), Y, .28)
    out.append(plate("door catch", SATIN, (-60.1, 34, -22.92),
                     (3.93, 43.5, 3.8), 1.24, .54, 2))
    # Slide-in film reminder holder: open at the top.
    out.append(plate("memo tray", BLACK, (4, 34.88, -25.46),
                     (36, 32, 2.4), 1.27, .52, 2))
    out.append(plate("film tab", BONE, (4, 36.16, -26.8),
                     (29, 25.53, .63), .65, 0, 1))
    for x in (-11, 19):
        out.append(plate("memo runner", STEEL, (x, 34.7, -26.95),
                         (3.22, 28.9, 2.12), .81, .26, 1))
    for y, w, h, material in ((43.2, 24, 4.48, RED), (34.62, 17, 1.3, BLACK),
                               (32.1, 17, .83, BLACK), (29.84, 12.74, .69, BLACK)):
        out.append(plate("emulsion code", material, (4, y, -27.13), (w, h, .23)))
    for x in (-18, 26):
        fastener(out, (x, 70, -23.02), (0, 0, -1), 1.56, rng.uniform(-1, 1), STEEL)


def underside(out, lod):
    if lod == 2:
        return
    # Fittings are counterbored into a metal shoe. A continuous four-pad datum
    # will sit below the screw faces, even after the per-LOD Y offset.
    out.append(lathe("tripod insert", BRIGHT, [(6.83, .31), (6.83, -.7),
                     (6.35, -1.01), (3.26, -1.01), (3.05, -.83), (3.05, .32)],
                     (20, 10)[lod], (4, 0, 0), loop=True, bands={4: BLACK}))
    if not lod:
        collar(out, "socket shadow", ENAMEL, 3.22, -.12, .27, 14, (4, 0, 0), Y, 0)
        collar(out, "clutch ring", BLACK, 4.68, -.88, 1.13, 16, (-33, 0, 6), Y, .23)
        collar(out, "rewind latch", BRIGHT, 2.8, -1.15, .53, 12, (-33, 0, 6), Y, .15)
        collar(out, "service cover", STEEL, 8.74, -.52, .72, 20, (46, 0, 1), Y, .22)
        collar(out, "service plug", SATIN, 8, -.82, .44, 20, (46, 0, 1), Y, .15)
        out.append(plate("coin slot", BLACK, (46, -.84, 1), (10.1, 1.12, .15), axis=Y, roll=-.35))
    for x in (-43, 43):
        for z in (-16, 16):
            out.append(plate("foot", RUBBER, (x, -.54, z), (11.2, 5.82, 1.69), 1.86,
                             .4 if not lod else 0, 2 if not lod else 0, axis=Y))


def residue(out, rng):
    # Covering meets the lower gasket. Dust is trapped in this seam and at
    # the lower end of the filter recess, rather than all over the optics.
    for i in range(26):
        if i < 16:
            a = rng.uniform(2.16, 4.19)
            r = rng.uniform(23.54, 24.58)
            x, y, z = 4+sin(a)*r, 37+cos(a)*r, 79.108
        else:
            x, y, z = rng.uniform(-58, -35), rng.uniform(7.18, 7.6), 22.81
        size = rng.uniform(.11, .34)
        out.append(lathe("dust", "Residue.Dust", [(0, -.21), (size, 0),
                         (0, size*.6)], 4, (x, y, z), Z))
    for i in range(3):
        # Brass showing through the black finish beside the thread.
        a, b = ((.27, .17), (2.66, .094), (4.97, .29))[i]
        pts = []
        for j in range(6):
            t = j/5
            w = .09+sin(t*pi)*rng.uniform(.19, .81)
            for r in (26.69-w*.4, 26.68+w):
                pts.append((4+r*sin(a+b*t), 37+r*cos(a+b*t), 82.307))
        out.append(sheet("filter wear", GOLD, pts, grid(6, 2), .095))


def model(level):
    rng = Random(CAMERA.seed)
    out = []
    housing(out, level)
    lens(out, level)
    controls(out, level)
    fittings(out, level, rng)
    underside(out, level)
    if not level:
        residue(out, rng)
    if level < 2:
        for obj in out:
            obj.transform(lambda x, y, z: (x, y+1.385, z))
    return out

