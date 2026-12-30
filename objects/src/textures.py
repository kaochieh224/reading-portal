"""Generate tileable PBR swatches with NumPy + Pillow. No network or source photos."""
import math
import sys
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
from config import TEXTURES, WEAR, MAP_SIZE

R = np.random.default_rng(WEAR["seed"])
N = 384
Y, X = np.mgrid[0:N, 0:N]/N


def save(name, a):
    im = Image.fromarray(np.uint8(np.clip(a, 0, 255)))
    key = name.removesuffix("-n").removesuffix("-mr")
    im = im.resize(MAP_SIZE.get(key, MAP_SIZE["default"]), Image.Resampling.LANCZOS)
    if name.endswith("-n"):
        n = np.asarray(im, dtype=float)/127.5-1.
        n /= np.linalg.norm(n, axis=2)[:, :, None]
        im = Image.fromarray(np.uint8(np.rint((1+n)*127.5)))
    elif name.endswith("-mr"):
        # Non-colour data, always preserve the G and B channels independently.
        g = np.asarray(im).copy()
        g[:, :, 1] = (g[:, :, 1]//3)*3
        im = Image.fromarray(g)
    else:
        im = im.quantize(colors=256, dither=Image.Dither.NONE)
    im.save(TEXTURES/(name+".png"), compress_level=9)


def field(res, dims=(N, N)):
    """Smooth periodic value noise. Rectangular output for sleeves and type."""
    h, w = dims
    sy, sx = (res, res) if isinstance(res, int) else res
    a = R.normal(size=(sy, sx))
    for n, k in ((w, sx), (h, sy)):
        idx = np.arange(n)*k/n
        frac = idx % 1
        t = frac**2*(3-2*frac)
        i = np.int32(idx)
        a = (a[:, i]*(1-t)+a[:, (i+1) % k]*t).T
    return a


def ramp(a, b, x):
    t = np.clip((x-a)/(b-a), 0, 1)
    return t*t*(3-2*t)


def mix(a, b, k):
    u = np.asarray(k)[..., None]
    return np.asarray(a)*(1-u) + np.asarray(b)*u


def light(color, multiplier):
    return np.asarray(color)*np.asarray(multiplier)[..., None]


def pbr(name, rgb, height, roughness, metal=1., intensity=.5, wrap=True):
    save(name, rgb)
    if height is not None:
        if wrap:
            dx = (np.roll(height, 1, 1)-np.roll(height, -1, 1))*intensity
            dy = (np.roll(height, -1, 0)-np.roll(height, 1, 0))*intensity
        else:
            dy, dx = np.gradient(height*intensity*2)
            dx = -dx
        v = np.dstack([dx, dy, np.ones_like(dx)])
        save(name+"-n", np.rint((v/np.linalg.norm(v, axis=2)[:, :, None]+1)*127.5))
    g = np.asarray(roughness)
    save(name+"-mr", np.dstack((np.full_like(g, 255.), np.rint(255*g),
                                np.broadcast_to(np.rint(255*metal), g.shape))))


def cells(count, warp, aspect=1):
    """Distance to a worn pebble centre and to its nearest irregular border."""
    dims = N, N*aspect
    y, x = np.mgrid[0:N, 0:N*aspect]/N
    u = x*count+field((14, 14*aspect), dims)*warp+field((47, 47*aspect), dims)*warp*.21
    v = y*count+field((10, 10*aspect), dims)*warp+field((39, 39*aspect), dims)*warp*.18
    sites = R.uniform(.05, .95, (count, count*aspect, 2))
    q, r = np.int32(np.floor(u)), np.int32(np.floor(v))
    ds = []
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            jitter = sites[(r+j) % count, (q+i) % (count*aspect)]
            ds.append((u-q-i-jitter[:, :, 0])**2+(v-r-j-jitter[:, :, 1])**2)
    a, b = np.sqrt(np.partition(ds, 1, axis=0)[:2])
    return a, b-a


def ceramics():
    fine = field(N)
    grit = field(166)+.45*fine
    cloud = field(5)+.55*field(14)+.27*field(49)
    pits = ramp(1.76, 2.8, grit)
    lime = ramp(1.08, 2.58, cloud+grit*.36)
    clay = light((151, 83, 52), 1+.093*cloud+.07*grit)
    clay = mix(clay, (71, 40, 26), pits)
    clay = mix(clay, (213, 166, 112), lime*.6)
    relief = .4*fine+.26*grit+.55*field(50)-pits*1.4
    pbr("terracotta", clay, relief, .78+.073*grit, intensity=.31)
    moss = ramp(-.3, .9, cloud+.48*field(25)+.31*grit)*WEAR["moss"]
    foot = mix(clay*.71, (59, 71, 25), moss)
    foot = mix(foot, (161, 152, 111), ramp(1.4, 2.84, field(9)+.75*grit)*.75)
    pbr("damp-clay", foot, relief+moss*2, .81-.19*moss+.05*grit, intensity=.42)
    fired_glaze()
    a, gap = cells(23, .34)
    humus = .9*field(33)+.55*cloud+.68*grit+.37*field(94)
    soil = mix((42, 31, 23), (96, 71, 41), ramp(-1.1, 2.5, humus))
    soil = mix(soil, (134, 96, 60), pits*.8)
    pbr("loam", soil, humus+.41*gap-a, .87+.03*humus, intensity=.78)


def fired_glaze():
    _, lines = cells(10, .127, 4)
    y = np.arange(N)[:, None]/N
    def noise(v, u=None):
        return field((v, u or 4*v), lines.shape)
    grit = noise(166)+.45*noise(N)
    cloud = noise(5)+.55*noise(14)+.27*noise(49)
    pits = ramp(1.76, 2.8, grit)
    fissure = ramp(.073, .002, lines)*ramp(-1.75, .9, noise(5)+.25*grit)*WEAR["glaze_crazing"]
    # Long chalk drips start at the rim. Dendritic salt accretes by the foot.
    scale = noise(5, 216)*.53+noise(22, 320)*.25+noise(2, 72)*.62
    salt = ramp(1.14, 2.28, scale+.33*cloud+.25*grit+1.01*ramp(.75, 1, y)+
                .54*ramp(.19, .04, y))*WEAR["salt_bloom"]
    pot = light((65, 89, 79), 1+.083*cloud+.026*grit+.04*noise(95, 8))
    pot = mix(pot, (26, 27, 19), fissure+pits*.75)
    pot = mix(pot, (191, 182, 154), salt)
    glaze = .09*grit+.29*cloud-.74*fissure+.45*salt-pits*.68
    pbr("craquele", pot, glaze, .32+.05*cloud+.026*grit+.34*salt+.19*fissure,
        intensity=.29)


def botany():
    x, t = X*2-1, 1-Y
    dust, blotch = field(256), field(7)+.48*field(23)
    # Veins fan outward from the petal base. Drying follows the free edge.
    fan = x*(1-.17*Y)+.011*field(9)+.003*field(27)
    veins = np.sin(fan*97+1.4*field(7))+.45*np.sin(fan*182+.4*field(24))
    cell = field(N)
    dry = ramp(.88, 1, t+.021*blotch+.02*dust)+.64*ramp(.9, 1, abs(x)+.025*blotch)
    dry = np.clip(dry, 0, 1)*WEAR["petal_dehydration"]
    rose = mix((76, 12, 25), (184, 39, 54), ramp(.04, .88, t))
    rose = light(rose, 1+.042*veins+.061*blotch+.029*dust)
    rose = mix(rose, light((85, 28, 27), 1+.15*blotch+.07*dust), dry)
    pbr("velvet", rose, .18*cell+.17*veins+.26*blotch+.37*dry*dust,
        .57+.067*blotch+.041*veins+.24*dry, intensity=.36, wrap=False)
    u = abs(x)
    wave = Y*6.3 + u*(.73+.56*Y) - .31*u*u+.04*field(7)
    veins = ramp(.085, .009, abs(wave-np.round(wave)))*(1-.74*u)
    capillary = field(67)+.35*field(142)
    dry = ramp(.81, .99, u+.067*blotch+.032*capillary)*WEAR["leaf_scorch"]
    vein = .55*veins + .79*ramp(.058, .006, u)
    leaf = light((49, 87, 45), 1+.17*blotch+.049*capillary+.037*dust)
    leaf = mix(leaf, (122, 132, 60), vein)
    leaf = mix(leaf, light((119, 72, 32), 1+.21*blotch+.079*dust), dry)
    pbr("pinnate", leaf, .13*capillary+vein*2.32+.25*dry*dust+.113*dust,
        .49+.08*blotch+.31*dry+.04*dust, intensity=.49, wrap=False)


def paper():
    grain, fleck = field(N), field(165)
    cloud = .7*field(4)+.54*field(13)+.31*field(67)
    lint = Image.new("L", (N, N))
    pen = ImageDraw.Draw(lint)
    for _ in range(7400):
        x, y = R.integers(N, size=2)
        a = R.uniform(0, math.pi)
        size = R.uniform(.75, 6.3)
        dx, dy = math.cos(a)*size, math.sin(a)*size
        value = int(R.uniform(10, 100))
        for i in ([0, -N] if x+dx >= N else [0, N] if x+dx < 0 else [0]):
            for j in ([0, -N] if y+dy >= N else [0]):
                pen.line([(x+i, y+j), (x+i+dx*.48-.4, y+j+dy*.5), (x+i+dx, y+j+dy)], value)
    strands = np.asarray(lint)/100
    age = ramp(.2, 2.05, cloud+.28*fleck)*WEAR["paper_oxidation"]
    rust = ramp(1.8, 3.04, fleck+.37*grain+.6*cloud)
    # A dried-out irregular tide line; chart placement controls which panel got wet.
    d = ((X-.55)**2/.049+(Y-.51)**2/.025)**.5 + cloud*.083+fleck*.021+grain*.009
    tideline = (.31*ramp(1.1, .95, d)+.65*ramp(.078, .01, abs(1-d)))*WEAR["tide_mark"]
    for name, base, stain in [("washi", (176, 164, 137), (114, 87, 56)),
                              ("kozo", (211, 201, 173), (141, 110, 69))]:
        rgb = light(base, 1+.032*grain+.026*cloud+.021*fleck)
        rgb = mix(rgb, stain, np.clip(.51*age+rust*.83, 0, 1))
        rgb = mix(rgb, (234, 222, 192), strands*.31)
        if name == "washi":
            pbr(name, rgb, .19*grain+.15*fleck+.51*strands+.31*cloud,
                .72+.064*cloud+.05*grain, intensity=.33)
            save("washi-stained", mix(rgb, stain, tideline*.66))
        else:
            save(name, rgb)


def metals():
    fine = field(N)
    cloud = field(6)+.41*field(29)+.24*field(118)
    # Hairlines have a direction on brushed stock. Tarnish gathers in scratches.
    brush = field((N, 4))+.28*field((270, 33))
    lines = Image.new("L", (N, N))
    draw = ImageDraw.Draw(lines)
    for i in range(169):
        x, y = R.uniform(0, N, 2)
        a, r = R.normal(.13, .62), R.uniform(1, 42)
        draw.line((x, y, x+r*np.cos(a), y+r*np.sin(a)), int(R.uniform(35, 237)))
    scratch = np.asarray(lines)/255
    ox = ramp(.19, 2.07, cloud+.24*fine)
    for name, base, tarnish in [("nickel", (160, 154, 139), (81, 70, 53)),
                                ("brass", (178, 125, 63), (59, 74, 47))]:
        c = light(base, 1+.039*brush+.018*fine+.054*cloud)
        c = mix(c, tarnish, ox*.71)
        c = mix(c, (209, 176, 109), scratch*WEAR["lacquer_loss"])
        if name == "nickel":
            pbr(name, c, .071*fine+.069*brush-.43*scratch+.095*cloud,
                .375+.058*brush+.044*cloud+.27*ox-.11*scratch,
                .98-.44*ox, intensity=.33)
        else:
            save(name, c)
    a, b = cells(43, .14)
    h = .58*np.tanh(7*b)+.29*(1-a)+.043*fine+.064*field(78)
    powder = ramp(.83, .12, h)*WEAR["dust"]
    c = light((41, 39, 34), 1+.093*cloud+.15*h+.039*fine)
    c = mix(c, (123, 99, 74), powder*.69)
    pbr("grain", c, h, .59-.09*h+.08*cloud+.24*powder, intensity=1.24)
    s, t = np.mgrid[0:96, 0:1536]
    d = np.abs((t/16+s/16) % 1-.5)
    e = np.abs((t/16-s/16) % 1-.5)
    h = np.clip(np.minimum(d, e)*3.25, 0, 1)
    dirt = field((8, 96), h.shape)
    fine = field(h.shape, h.shape)
    powder = WEAR["dust"]*(1-h)*ramp(-.35, 1.9, dirt+.5*fine)
    c = light((44, 43, 40), .73+.28*h+.075*dirt+.049*fine)
    c = mix(c, (148, 119, 83), powder)
    pbr("crosshatch", c, h+.018*fine, .57-.16*h+.27*powder+.043*dirt, intensity=1.36)
# Generic enamel-inlaid measuring ring. A small original single-stroke numeral set.
DIGITS = {
    '0': [[(1,0),(4,0),(5,1),(5,7),(4,8),(1,8),(0,7),(0,1),(1,0)]],
    '1': [[(1,1.5),(3,0),(3,8)],[(1,8),(5,8)]],
    '2': [[(0,1.5),(1,0),(4,0),(5,1.2),(5,2.9),(0,8),(5.4,8)]],
    '3': [[(0,0),(5,0),(2.2,3.6),(4,3.6),(5,4.7),(5,7),(4,8),(.6,8),(0,7.3)]],
    '4': [[(4,8),(4,0),(0,5.5),(5.5,5.5)]],
    '5': [[(5,0),(.3,0),(0,3.7),(3.6,3.4),(5,4.4),(5,7),(4,8),(1,8),(0,7)]],
    '6': [[(4.7,.3),(3,0),(1,1),(0,4),(0,7),(1,8),(4,8),(5,7),(5,4.7),(4,3.7),(1,3.7),(0,4.7)]],
    '8': [[(1,4),(0,3),(0,1),(1,0),(4,0),(5,1),(5,3),(4,4),(1,4),(0,5),(0,7),(1,8),(4,8),(5,7),(5,5),(4,4)]],
}


def scale():
    img = Image.new("RGB", (8192, 384), (34, 36, 40))
    d = ImageDraw.Draw(img)
    col = (252, 240, 217)
    marks = [""]*8+["2", "2.8", "4", "5.6", "8", "11", "16", "22"]
    for k, txt in enumerate(marks):
        x = 256+512*k
        ink = (250, 131, 58) if k in (4, 12) else col
        if not txt:
            continue
        d.line((x, 14, x, 103), ink, width=13)
        d.line((x+256, 14, x+256, 60), col, width=8)
        widths = [3 if c == '.' else 7 for c in txt]
        left = x-10*(sum(widths)-2)
        for c, w in zip(txt, widths):
            if c == '.':
                d.ellipse((left-6, 290, left+18, 314), fill=ink)
            else:
                for stroke in DIGITS[c]:
                    d.line([(left+a*20, 148+b*20) for a, b in stroke], ink, width=18, joint="curve")
            left += w*20

    rgb = np.float64(img.resize((2048, 96), Image.Resampling.LANCZOS))
    size = rgb.shape[:2]
    enamel = rgb[:, :, 0]/255
    grain = field(size, size)
    tarnish = field((7, 148), size)+.5*field((28, 419), size)
    wear = np.clip(WEAR["print_loss"]*(.65+.46*tarnish+.37*grain), 0, .98)
    c = mix(rgb, (43, 39, 33), wear)
    c = light(c, 1+.067*grain+.07*tarnish)
    pbr("scale", c, -.63*enamel+.047*grain, .38+.23*wear+.052*tarnish,
        1-.83*enamel, intensity=.63)


if __name__ == "__main__":
    TEXTURES.mkdir(exist_ok=True)
    ceramics()
    botany()
    paper()
    metals()
    scale()
