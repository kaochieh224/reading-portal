"""Periodic wool stitch relief for knitted props. Reused at different gauges."""
import numpy as np
from textures import pbr
import textures as tx


def stockinette():
    tx.R=np.random.default_rng(9641)
    n=256
    y,x=np.mgrid[0:n,0:n]/n
    rough=tx.field(5,(n,n))
    fuzz=tx.field(123,(n,n))
    u=x*8+.025*rough
    v=y*10+.041*tx.field(9,(n,n))
    # Two overlapping tilted strands. The crossing strand alternates sides.
    strands=[]
    for s in (-1,1):
        along=(v+s*.064+.15) % 1
        bend=np.sin(np.pi*(along-.5))
        delta=(u+s*(.255+.119*bend)+.5)%1-.5
        bulk=np.sqrt(np.clip(1-(delta/.248)**2,0,1))
        approach=.55+.45*np.power(np.sin(np.pi*along),.47)
        ply=.026*np.cos(np.pi*2*(along*4+delta*3*s))
        strands.append((bulk*approach+ply))
    mesh=np.maximum(*strands)
    flake=.032*fuzz+.03*tx.field(53,(n,n))+.02*rough
    pile=np.clip(.44+.481*mesh+flake,.21,1)
    pbr('knit',np.dstack((pile,pile*.992,pile*.95))*255,mesh+flake,
        np.clip(.97-.18*mesh-.51*flake,.51,1),1,1.9)


if __name__=='__main__':
    stockinette()

