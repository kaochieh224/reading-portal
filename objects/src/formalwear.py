"""Pressing the roll line and collars over an empty tailor's display form."""
from metalwork import *


def display(p,suit="Wool.Dinner",lapel="Silk.Lapel",shirt="Cotton.Collar",broad=False):
    p.l("Timber.Ebony",O,[(172,0),(177,13),(167,22),(71,38),(53,51),(36,55),(29,149)]
        if p.hi else [(177,0),(172,32),(32,58),(28,126)],n=(25,13,6))
    torso=section(p,suit,[(103,0,0,172,88),(118,0,0,180,100),(229,-1,2,169,103),
                  (401,1,0,196,123),(494,0,-4,210,118),(552,0,-3,212,102),
                  (597,0,-6,167,85),(632,0,-7,76,76)],power=.67,n=(31,17,6),m=(3,2,1))
    torso.transform(lambda x,y,z:(x+1.8*sin(y*.044+z*.033),y,z+min(1,abs(x)/152)*3*sin(y*.03+x*.14)))
    p.l("Timber.Walnut",(0,0,-7),[(72,592),(68,669),(61,682),(52,687)],n=(29,14,6))
    p.d(shirt,(0,634,-2),80,61,n=(29,16,6),bevel=5)
    def bib(u,v):
        x=(2*u-1)*(8+v*(92 if broad else 80))
        y=278+339*v
        return x,y,122+7*sin(v*pi)-36*v**4-11*(x/100)**2
    facet(p.skin(shirt,bib,(14,8,3),(9,4,2),13))
    for s in SIGNS:
        garment(p,suit,[(111,s*216,1,49,62),(131,s*216,4,53,67),
                (270,s*216,-1,51,72),(401,s*208,2,57,76),
                (517,s*189,0,64,78),(563,s*176,-1,53,63),(581,s*161,0,38,48)],
                n=(17,10,4),steps=(3,1,1),phase=s,fold=.042)
        if p.far:continue
        def facing(u,v):
            y=233+v*378-42*u*v
            notch=max(0,1-abs(v-.8)*14)
            x=s*(-4+v*(91 if broad else 78)+u*(21+v*(97 if broad else 68)-32*notch))
            return x,y,120+12*sin(v*pi)-28*v**4-23*(x/180)**2+9*cos(pi*u)
        facet(p.skin(lapel,facing,(25,10,3),(5,3,2),11,edge=suit))
        p.cut(shirt,[(s*6,607),(s*45,651),(s*104,587),(s*(96 if broad else 64),515 if broad else 557)],11,120).transform(lambda x,y,z:(x,y,z-max(0,y-591)*.97))
        if p.near:
            p.wire(suit,[facing(.94,v/26) for v in range(1,27)],1.7,n=5)
            for i in range(3):
                x=s*(229+i)
                p.d("Hide.Black",(x,148+18*i,66),7,9,Z,n=10,bevel=1)
            p.wire(lapel,[(s*61,244,106),(s*92,239,104),(s*139,237,79)],4,n=5)
    if p.hi:
        for y in (177,253):
            p.d("Hide.Black",(1,y,111),12,16,Z,n=(16,8,4))
        p.wire(suit,[(-4,115,100),(-4,221,109),(13,270,120)],4,n=5)

