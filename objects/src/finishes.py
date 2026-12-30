"""Periodic workshop finishes. Regenerate with NumPy and Pillow, CPU only."""
import numpy as np
from textures import field, pbr, ramp, light, N, X, Y, R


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

    # Preserve the original slip seed. The intervening leather and paint maps
    # now live in patina.py and must not be overwritten by this script.
    for count in (30,7):
        R.normal(size=14**2+47**2+10**2+39**2)
        R.uniform(.05,.95,(count,count,2))
    R.normal(size=23**2+30**2+137*7+39**2+40**2+13**2+78**2)

    # Small pinholes in fired slip are separate from the crackled green glaze.
    freckles = ramp(1.45, 2.23, field(81)+.34*dust)
    slip = light((228, 216, 191), .97+.043*cloud+.02*dust-.38*freckles)
    pbr("slip", slip, .11*field(34)-.73*freckles+.05*dust,
        .26+.07*field(7)+.28*freckles+.02*dust, intensity=.35)


if __name__ == "__main__":
    make()
