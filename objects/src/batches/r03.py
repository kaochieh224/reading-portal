"""Everyday objects, vehicles and small places. Self-contained assembly variants."""
from metalwork import *


def p_c68c7d9c(p):
    """Worn rink shoes, one rolled slightly ahead of the other."""
    p.hero=(35,18)
    p.focus((78,165,12),272,36,19)
    leather="Hide.Pearl"
    edge="Hide.Scuffed"
    clay="Wheel.Clay"
    p.slab("Timber.Oiled",O,(424,12,381),39,steps=(4,1,0))
    if p.near:
        for i in range(4):
            p.slab("Timber.Incision",(-116+i*79,6,0),(1.21,1.31,375),0,0,steps=0)
    for s in SIGNS:
        with p.group(axis=Y,angle=s*(18+6*s),shift=(84*s,5.8,-26*s)):
            levels=[(76,0,4,47,128),(87,0,4,49,128),(98,-1,2,49,124),
                (109,-1,-5,48,116),(120,0,-18,45,102),(127,s,-35,43,84),
                (142,s,-47,42,66),(157,2*s,-54,42,56),(180,s,-53,41,54),
                (196,2*s,-55,44,56),(234,4*s,-61,47,58),(253,5*s,-62,46,56)]
            if p.mid:levels=[levels[k] for k in (0,2,4,6,8,10,11)]
            if p.far:levels=[levels[k] for k in (0,3,6,11)]
            boot=section(p,leather,levels,n=(18,12,6),m=(2,1,1),power=.81,
                         crease=59,caps=(edge,"Hide.Lining"))
            boot.transform(lambda x,y,z:(x*(1+.074*sin(.228*y+.023*z)*exp(-((y-181)/28)**2)),
                y+min(1,max(0,(y-134)/106))*(.075*x*s-.058*z),z+.027*x))
            mottled(boot,lambda x,y,z:.14+.77*max(0,(z-102)/23)+.26*sin(y*.215)+.11*cos(x*.51),
                    (.57,.44,.37))
            p.slab("Hide.Tobacco",(0,74,3),(98,15,261),42,steps=(4,2,0))
            p.slab(CAST,(0,64,-4),(57,10,213),13,steps=(2,0,0))
            for z in (-83,78):
                if p.hi:
                    p.rod(ANTHRACITE,(-64,31,z),(64,31,z),7,n=(9,5,4),bevel=0)
                    p.b(PIT,(0,45,z),(39,39,29),5,steps=(1,0,0))
                for a in SIGNS:
                    c=(a*51,31,z)
                    if p.far:
                        p.b(clay,(a*38,35,z),(50,72,57),0,0,steps=0)
                    else:
                        p.l(clay,c,[(22,-18),(29,-16),(31,-11),(31,12),(29,17),(22,18)]
                            if p.near else [(29,-17),(31,0),(29,17)],
                            (a,0,0),n=(16,8,4),crease=56).transform(lambda x,y,z:(x,max(0,y),z))
                        if p.near:
                            p.d(ANTHRACITE,(a*69,31,z),16,5,X,n=12,bevel=0)
                            p.d(COLD,(a*73,31,z),9,6,X,n=6,bevel=0)
            if p.hi:
                p.l(clay,(0,46,119),[(21,-18),(23,-15),(17,9),(12,28)],(0,.86,-.51),n=(13,7,4))
                p.l("Hide.Lining",(s*4,254,-60),[(38,-12),(39,2),(34,5),(29,-1)],
                    n=(18,9,4)).transform(lambda x,y,z:(x,y+.066*s*x-.024*z,-60+(z+60)*1.22))
                with surface_print(p,boot,0):
                    for side in SIGNS:
                        pts=[(side*(20+.044*(j-4)**2),131+16*j,.04) for j in range(8)]
                        p.wire(edge,pts,3.61,n=(5,3,3))
                        for j in range(6):
                            h=155+14*j
                            if p.near:p.d(WARM,(side*19,h,1),5,4,Z,n=7,bevel=0)
                            p.wire(STITCH,[(side*19,h,2),(0,h+7,3.3+side),
                                         (-side*19,h+13,2)],2.13,n=(5,3,3))
                    if p.near:
                        for i in range(11):
                            x=-32+6*i
                            p.wire(edge,[(x,104,.25),(x+4,104,.25)],1.07,n=4)
                        for side in SIGNS:
                            p.curve(STITCH,[(side*2,226,1),(side*35,250,2),(side*35,211,3),
                                          (side*3,215,1)],2.11,n=6,k=10)

