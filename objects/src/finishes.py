"""Periodic workshop finishes. Regenerate with NumPy and Pillow, CPU only."""
import numpy as np
from textures import field, mix, pbr, ramp, light, cells, N, X, Y, R


def make():
    dust = field(N)
    cloud = field(5)+.49*field(14)+.27*field(43)
    pits = ramp(1.15, 2.14, .51*field(58)+.12*cloud+.65*dust)

    # Growth rings wrap around elliptical knots. Open grain follows the fibres.
    grain = field((105, 7))*.51+field((280, 19))*.42
    axis = Y+.028*field((3, 2))+.005*field((15, 4))
    knot = ((X-.58)**2+((Y-.36)*2.1)**2)
    axis += .035*np.exp(-knot*33)+.008*np.sin(6.283*X)
    lines = np.sin(axis*np.pi*40+.26*grain)
    fibre = ramp(.37, .97, lines)*.72+.33*grain
    heart = np.exp(-knot*180)
    oak = light((205, 171, 123), 1+.071*cloud-.24*fibre-.36*heart-.12*pits+.029*dust)
    pbr("timber", oak, -.7*fibre+grain*.36+.12*dust-.41*pits,
        .51+.094*fibre+.037*dust+.063*cloud, intensity=.36)

    # Cloth has alternating warp and weft crossings, with fuzz raised at snags.
    w = np.sin((X*54+.032*field(17))*np.pi*2)
    f = np.sin((Y*48+.05*field(19))*np.pi*2)
    threads = (f+w+np.abs(f-w))*.24+.21*field((196, 9))+.2*field((8, 141))
    lint = ramp(1.52, 2.85, dust+field(66)*.39)
    pbr("twill", light((223, 217, 199), .91+.061*cloud+.21*threads+.13*lint),
        threads+.23*dust+lint*.43, .83-.08*threads+.04*cloud, intensity=.52)

    # Leather grain, branching stress fissures, polish and rubbed-through pigment.
    pebble, margin = cells(30, .21)
    _, fold = cells(7, .25)
    crease = (1-ramp(.0, .043, fold)) * ramp(-1, .55, cloud+.4*field(23))
    cracks = 1-ramp(.01, .14, margin)
    patina = ramp(.53, 2.21, cloud+.35*dust+.23*field(30))
    hide = light((165, 104, 60), .9+.11*cloud-.13*cracks-.38*crease+.06*dust+.18*patina)
    pbr("hide", hide, -cracks*.28-crease*.64-pebble*.22+dust*.11,
        .57+.13*cracks+.07*cloud-.25*patina, intensity=.42)

    # Old painted metal. Bare flecks reflect more light than the surviving paint.
    scuff = field((137, 7))*.42+.38*dust
    patch = ramp(.95, 2.37, .87*cloud+.38*field(39)+.15*dust)
    bare = ramp(1.56, 2.13, .5*cloud+scuff+.43*field(40))+.68*pits
    bare = np.clip(bare, 0, 1)
    enamel = light((232, 232, 226), .94-.17*patch+.037*cloud+.032*scuff-.36*bare)
    pbr("lacquer", enamel, -.86*bare+.16*scuff+.04*dust,
        .36+.23*patch+.091*scuff+.07*cloud, .22+.78*bare, intensity=.32)
    tarnish = ramp(.2, 2., .76*cloud+.45*field(13)+.3*scuff)
    iron = mix(light((157, 159, 153), 1+.16*scuff-.32*pits), (100, 68, 46), tarnish*.89)
    pbr("steel", iron, .2*scuff-.81*pits+.15*field(78),
        .36+.33*tarnish+.08*dust, 1-.68*tarnish-.22*pits, intensity=.38)

    # Small pinholes in fired slip are separate from the crackled green glaze.
    freckles = ramp(1.45, 2.23, field(81)+.34*dust)
    slip = light((228, 216, 191), .97+.043*cloud+.02*dust-.38*freckles)
    pbr("slip", slip, .11*field(34)-.73*freckles+.05*dust,
        .26+.07*field(7)+.28*freckles+.02*dust, intensity=.35)


if __name__ == "__main__":
    make()
