"""A short nap with clumps, bald patches and short contrasting fibres."""
from random import Random
from math import pi,cos,sin
from PIL import Image,ImageDraw
import numpy as np
from textures import pbr
import textures as tx


def plush():
    # Periodic embroidering. Map the same clumps into fibre colour, grain and roughness.
    r=Random(825)
    size=256
    im=Image.new("L",(size*2,)*2,100)
    pen=ImageDraw.Draw(im)
    for j in range(13830):
        x=r.random()*size
        y=r.random()*size
        angle=cos(x*.073631+y*.049087)*.72+.51*sin(y*.14726)+r.gauss(0,.34)
        col=r.randint(39,214)
        h=r.uniform(2.4,12)
        w=r.choice((1,1,1,2,2,3))
        u=sin(angle)*h
        v=cos(angle)*h
        for a in (0,-size,size):
            if x+a < -13 or x+a>size+13:continue
            for b in (0,-size,size):
                if y+b<-13:continue
                pts=[(2*(x+a),2*(y+b)),(2*(x+a+u*.47+.66),2*(y+b+v*.5)),(2*(x+a+u),2*(y+b+v))]
                pen.line(pts,fill=col,width=w)
    a=np.asarray(im.resize((size,size),Image.Resampling.LANCZOS),dtype=float)/255
    tx.R=np.random.default_rng(139185)
    b=tx.field(11,a.shape)
    c=tx.field(71,a.shape)
    d=np.clip(.59+.27*a+.042*c+.071*b,.19,1.)
    rgb=np.stack((d,d*.985,d*.934),axis=2)*255
    pbr("mohair",rgb,a*1.58+.055*b+.08*c,.96-.2*a,1.,1.75)


if __name__=='__main__':
    plush()
