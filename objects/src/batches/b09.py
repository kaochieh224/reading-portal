"""Bodies and roles. Pages, garments, sports equipment and other tangible traces."""
from tailoring import *



def p_c426b2d5(p):  # Hotel register, bruised cloth boards, splayed carbon sheets, ruled columns and stowed pen
    p.hero=(23,47)
    p.focus((63,34,-28),237,24,49)
    cloth="Cloth.Olive"
    ink="Paper.Carbon"
    red="Pigment.Print"
    p.slab(cloth,(0,3,0),(457,6,294),6)
    p.slab("Hide.Black",(0,4.3,0),(39,8.4,295),5)
    p.d("Hide.Porter",(0,13,0),11,297,Z,n=(18,8,4))
    for s in SIGNS:
        for j in range(p.q(4,2,1)):
            n=p.q(4,2,1)
            p.slab("Paper.Cut" if j%2 else PAPER,
                   (s*(113+.57*j),5.36+(j+.5)*17/n,.61*j),
                   (211+.52*j,17.32/n,281.3-j*.86),2.6,steps=(2,1,0))
        def page(u,v):
            x=5.3+216*u
            z=(v-.5)*277
            y=22.3+(1-u)*12.4*sin(u*2.44+.41)+2.74*sin(v*4.57)*u**3
            return (s*x,y,z)
        sheet=p.skin("Paper.Tide" if s>0 else PAPER,page,(8,6,3),(19,10,4),1.61,edge="Paper.Cut")
        mottled(sheet,lambda x,y,z:.5*max(0,1-abs(x)/65)+.12*sin(x*.09),(.52,.44,.31))
        if p.hi:
            with top_print(p,sheet):
                for i in range(p.q(13,7,2)):
                    z=-87+i*(203/p.q(12,6,1))
                    p.skin(red if i==0 else ink,lambda u,v:(s*(19+192*u),.04,z+v*(1.47 if i==0 else .64)),
                          2,(10,6,3),.45)
                for x in (41,117,161,210):
                    p.skin(ink,lambda u,v:(s*x+v*.73,.06,-87+203*u),2,(7,5,3),.49)
                if p.near:
                    imprint(p,(s*89,.04,-108),"HOTEL" if s<0 else "1987",14,INK)
                    imprint(p,(s*177,.044,-107),"NO. 23",6.1,red)
                    if s>0:
                        for i in range(3):imprint(p,(29,.061,-78+i*16.9),str(301+i*3),5.9,INK)
                    for j in range(5):
                        x=s*79
                        z=-78+16.9*j
                        p.skin("Paint.Midnight",lambda u,v:(x+s*(u-.5)*(52+9*sin(12*j)),
                                .041,z+v*1.15+sin((31+7*j)*u)*3.3*cos(13*u+4.8*j)+1.36*sin(8*u+j*3)+cos(5*j)*3.5*u),2,15,.46)
    with p.group((113,33,73),Y,-9):
        p.d("Resin.Moulded",(113,33,73),6.3,131,X,n=(24,11,5))
        if p.hi:
            p.d("Alloy.Tin",(63,33,73),6.82,32,X,n=(22,9,5))
            p.d("Alloy.Pitted",(149,33,73),6.64,7,X,n=(17,7,4))
            p.l("Alloy.OldNickel",(178,33,73),[(6,-3),(5,3),(.7,15)],X,n=(19,8,5))
            p.b("Alloy.Zinc",(72,39,73),(43,2.43,4.2),1,axis=Z)
    if p.hi:
        p.slab("Paper.Ruby",(222,18,-74),(19,1.29,52),4)

def p_5d5f249c(p):  # Crushed oil colour tube, crimped tail and a fresh curl of cobalt paint
    p.hero=(28,28)
    p.focus((46,9,1),74,31,32)
    blue="Pigment.Cobalt"
    metal="Alloy.Tin"
    # Paired radii, asymmetric centreline and creases from the artist's fingers.
    rows=[(-78,21,1.8,2.4),(-68,21,2,3.3),(-59,20.4,3.5,5.9),
          (-46,19.6,5,8.4),(-31,18.4,5.6,7.6),(-18,17.4,8.1,9.1),(-5,16.6,11.12,11.5),
          (11,15.8,12.9,13.2),(21,15,14.3,14.28),(28,14.7,14.6,14.66),(32,14.2,14.32,14.7)]
    if p.far:rows=rows[::2]
    levels=loft_spline(rows,p.q(4,2,1))
    rings=[]
    m=p.q(38,17,8)
    for x,w,r,y in levels:
        def vertex(a):
            u,v=cos(a),sin(a)
            roll=max(0,min(1,(17-x)/62))
            crinkle=roll*min(1,max(0,(x+78)/19))*(.77*sin(.35*x+u*4)+.52*sin(u*7-.1*x)+.35*sin(13*u+.54*x))
            return (x,max(.14,y+(r-.44)*v+crinkle),u*w+roll*(.9*sin(.23*x)+.43*sin(2*a+.32*x)))
        rings.append([vertex(TAU*j/m) for j in range(m)])
    shell=star_caps(p.loft("Paper.Return",rings,bands={i:(metal if x<-48 or x>26
        else blue if -42<x<-27 or 8<x<22 else "Paper.Return") for i,(x,*_) in enumerate(levels)}))
    mottled(shell,lambda x,y,z:.51+.16*sin(z*.63)+.23*sin(y*.37+x*.17),(.42,.33,.26))
    p.slab(metal,(-76,2.7,0),(9,5.4,44),1.44)
    p.l(metal,(0,14.75,0),[(14.36,30.5),(14.52,32.5),(13.9,34.16),(6.3,39.5),
                (5.4,42),(5.38,51)] if p.hi else [(14.5,31),(5.4,40),(5.4,51)],X,n=(34,15,7))
    p.curve(blue,[(49,14.8,0),(66,14.6,-1),(54,4,8),(68,4,11),
                 (72,4,12),(79,3,9),(80,1,6)],(4.59,1.58),n=(18,9,4),k=(24,9,3)).transform(
                      lambda x,y,z:(x,max(.06,y*(1-.43*max(0,min(1,(x-62)/9)))),z))
    if p.hi:
        p.s(blue,(73,1.92,9.7),(9.72,1.89,5.37),n=(18,9,5),m=(9,6,3),warp=.051)
        for x in (42.5,45.6,48.7):
            p.t(metal,(x,14.78,0),5.28,.86,X,n=(24,11,5),m=(7,4,3))
        if p.near:
            with top_print(p,shell):
                imprint(p,(-9,.04,.1),"BLEU",6.31,INK)
                for i in range(7):
                    x=11+2*i
                    p.skin(blue,lambda u,v:(x+3*u,.04,3.7+2.7*sin(i*2)+1.3*u+.73*v),3,6,.32)
            for i in range(9):
                p.d("Alloy.Pitted",(-75.98,5.16,-17+4.14*i),.62,6,X,n=6,bevel=0)
            p.t(blue,(50.74,14.73,0),4.64,.94,X,n=23,m=5)


def p_b3cd381b(p):  # Two ranch shirts, a faded checked shirt emerging below a worn denim overshirt
    p.hero=(19,15)
    p.focus((15,628,66),524,-14,12)
    check="Cloth.Ranch"
    canvas="Cloth.Indigo"
    band="Cloth.Night"
    inner=garment(p,check,[(-8,0,0,202,49),(74,1,3,206,54),(177,12,6,203,56),
        (352,2,0,191,53),(499,-7,5,212,53),(625,0,0,228,57),
        (686,0,-5,182,53),(727,1,0,83,50)],n=(25,13,7),steps=(3,2,1),fold=.062,base=True)
    inner.transform(lambda x,y,z:(x*(.886 if y<684 else .913),y,z*.84))
    def denim(u,v):
        # Under the shoulders the fronts pull apart. Their lower edges hang unevenly.
        opening=.143+.27*(1-v)**4+.49*v**5
        a=opening+u*(TAU-2*opening)
        angle=sin(a)*.91
        y=43+664*v+12*cos(a*2.7+.4)-32*v**6*angle**2
        w=216+12*cos(.011*y)-29*v**8
        waves=sin(a*12+v*5.3)+.64*sin(a*6+v*17)
        return (w*sin(a)+3.17*waves+8*cos(9*v),y,77*cos(a)+3.4*waves+5*sin(5*a+14*v))
    if p.hi:
        top=p.skin(canvas,denim,(19,10,4),(30,17,7),5.2,edge=band)
        mottled(top,lambda x,y,z:.39+.29*sin(x*.061+y*.008)+.41*max(0,1-y/148),(.43,.51,.62))
        for u in (0,1):
            p.wire(band,[denim(u,j/23) for j in range(24)],5.1,n=(7,4,3))
        with surface_print(p,inner,0):
            p.skin("Cloth.Warp",lambda u,v:((u-.5)*17,.0+63+v*643,1.1),(21,9,4),3,3.2)
            for i in range(6):
                p.d("Hide.Raw",(1,145+98*i,2.57),6.49,4,Z,n=(10,6,3),bevel=0)
    else:
        p.hull(canvas,[(58,443,172,46),(616,466,175,41),(691,297,139,48)],steps=1)
    for s in SIGNS:
        seq=[(83,s*259,27,47,47),(108,s*265,28,47,48),
            (181,s*278,24,52,51),(295,s*285,12,48,45),(426,s*282,-12,54,48),
            (525,s*260,-6,64,59),(601,s*236,0,77,65),(677,s*193,-3,47,39)]
        if p.far:seq=seq[::2]+[seq[-1]]
        garment(p,canvas,seq,n=(16,9,4),steps=(3,2,1),fold=.082,phase=s*2)
        if p.far:
            p.skin(canvas,lambda u,v:(s*(21+128*u+39*v),714-39*u-137*v*(1-u*.39),
                    32+56*v+34*sin(pi*u)+15*u),2,3,8)
        if p.hi:
            cuff=garment(p,check,[(35+11*s,s*265,25,46,42),(77,s*262,27,48,49),
                     (103,s*260,27,46,47)],n=(16,8,5),steps=(2,1,1),fold=.039)
            p.d("Alloy.Pitted",(260*s,72+9*s,71),7,12,Z,n=(11,6,4))
            if p.near:
                p.skin(canvas,lambda u,v:(s*(59+167*u+8*sin(v*pi)),705-34*u+13*sin(v*pi)-24*abs(2*v-1),
                        (v-.5)*(125-19*u)),10,9,9,edge=band)
                p.skin(band,lambda u,v:(s*(232+47*u),106+17*v,
                        67+5*sin(pi*u)),4,6,8)
            # Turned-down cuffs, outside collar and the check points beneath.
            p.skin(canvas,lambda u,v:(s*(21+128*u+39*v),714-39*u-137*v*(1-u*.39),
                    32+56*v+34*sin(pi*u)+15*u),(9,4,2),(11,6,2),8,edge="Cloth.Soft")
            p.skin(check,lambda u,v:(s*(4+91*u+32*v),743-27*u-120*v*(1-u*.4),
                    29+59*v+29*sin(pi*u)),(6,3,2),(8,4,2),8,edge=CANVAS)
            if p.near:
                with surface_print(p,top,0):
                    def pocket(u,v):
                        return s*(73+103*u),419+111*v-21*(1-v)**5*sin(pi*u),2.14
                    p.skin("Cloth.Indigo",pocket,8,10,6.2,edge=band)
                    binding(p,lambda t:(s*(76+97*t),515,5),"Cloth.Warp",1.35,11)
                if s<0:
                    with surface_print(p,cuff,0):
                        for j in range(4):
                            p.skin("Pigment.Print",lambda u,v:(-276+v*(5+sin(u*6)*3)+j*4,
                                71+1.3*j+16*u*sin(2*j+1),.23),6,3,1.11)
    hook="Alloy.Foxed"
    p.curve(hook,[(0,705,-8),(0,795,-8),(-47,748,-8),(-47,807,-8),
            (-47,875,-8),(53,870,-8),(48,802,-8)],6.92,n=(11,6,3),k=(19,10,4))
    if p.hi:
        p.rod("Timber.Birch",(-196,650,-2),(2,726,-9),19,n=(16,8,4))
        p.rod("Timber.Birch",(195,650,-2),(0,727,-9),19,n=(16,8,4))

def p_dc6903d4(p):  # Summer peach with a bruised shoulder, deformed suture and curling leaf
    p.hero=(35,24)
    p.focus((4,65,4),75,-24,26)
    path=[(8,0),(13,1.4),(21,5.9),(29,13),(35,21),(39,31),(41,44),(39.5,54),
           (35,64),(29,71),(21,74),(14,73.5),(8,70),(5.6,66.6),(3.4,64.2)]
    rings=[]
    m=p.q(69,33,11)
    for rad,y in loft_spline(path,p.q(3,2,1)):
        def peach(a):
            sin_a,cos_a=sin(a),cos(a)
            valley=cos_a**2*max(0,1-abs(sin_a)*3.63)**3
            profile=rad*(1-.103*valley+.035*cos(a*3+1.3)+.024*sin(2*a+.1*y))
            z=cos_a*profile*(1.052 if p.far else 1)
            x=sin_a*profile*(1.039 if p.far else 1)
            return x-.047*y,max(0,y+y/75*(2.11*sin(a)-3.26*valley)),z
        rings.append([peach(i*TAU/m) for i in range(m)])
    fruit=star_caps(p.loft("Skin.Down",rings,crease=68))
    mottled(fruit,lambda x,y,z:.23+.37*cos(x*.065-z*.086)+.3*(y/69)+.097*sin(z*.27),
             (1.0,.25,.34))
    mottled(fruit,lambda x,y,z:.94*max(0,1-((x-26)**2+(y-56)**2+(z-22)**2)/133),(.52,.41,.28))
    p.curve("Bark.Twig",[(-3,62,0),(-1,71,-2),(-6,76,0),(-8,81,0)],
            (2.67,2.08),n=(17,8,4),k=(13,6,3))
    blade_leaf(p,[(-7,78,-1),(-22,83,-15),(-49,72,-14),(-51,51,-11)],17,
           side=Z,mat="Flora.Leaf",twist=.87,cup=.21)
    if p.near:
        with surface_print(p,fruit,0):
            for i in range(14):
                x=18+8.1*cos(i*.97)
                y=50.34+9.13*sin(i*.93)*cos(i)
                p.s("Skin.RussetEye",(x,y,.021),(.53+.47*sin(i)**2,.76,.18),n=7,m=4)

def p_dbd6700a(p):  # Pair of abandoned wrist gloves, with seamed finger gussets and raised points on the back
    p.hero=(24,49)
    p.focus((13,23,10),148,-21,46)
    hide="Hide.Oxblood"
    thread="Hide.Tobacco"
    for s in SIGNS:
        with p.group(O,Y,-14*s,shift=(s*30,13.6 if s>0 else 0,s*17)):
            rows=[(-31,72,12.2,5,0,6.1),(-18,83,13.4,6,0,6.7),(1,87,15,7,0,7.5),
               (32,80,16.4,6.3,-2*s,8.2),(56,68,12.7,6,-3*s,6.35),
               (67,74,13,6,0,6.5),(92,87,14,6,1*s,7),(117,92,16,7,0,8)]
            if p.far:rows=[rows[i] for i in (0,2,4,7)]
            palm=p.hull(hide,rows,Z,steps=(6,2,0))
            star_caps(palm)
            palm.transform(lambda x,y,z:(x,max(0,y+1.22*sin(z*.23+x*.07)+.72*cos(x*.36)-.45),z))
            mottled(palm,lambda x,y,z:.76-.63*y/13+.26*sin(z*.094+x*.088),(.46,.36,.28))
            for j in range(4):
                x=(-31+20.66*j)*s
                length_=(78,86,79,61)[j]
                end=x+(-7+j*5.2)*s
                seq=[(-19,20.8,11,5,x,6),(-36,20.3,13,6,x*.98,6.5),
                      (-48,18.6,12.5,5.2,x,6.4),(-28-length_*.6,17.4,10.9,5.1,(x+end)*.5,5.6),
                      (-17-length_,16.8,11.6,5.7,end,5.9),(-24-length_,12.4,9.6,4.6,end,5),
                      (-27-length_,5.7,5.6,2.7,end,5.5)]
                if p.far:seq=[seq[i] for i in (0,3,6)]
                finger=p.hull(hide,seq,Z,steps=(4,1,0),bands={4:thread})
                finger.transform(lambda x,y,z:(x,max(0,y+.63*sin(z*.34+x*.039)-.12),z))
                if p.near:
                    with top_print(p,finger):
                        p.skin(thread,lambda u,v:(x*(1-v)+end*v+(u-.5)*.86,.14,-34-(length_-16)*v),14,3,.51)
            p.curve(hide,[(-26*s,9,36),(-53*s,9,25),(-71*s,10,-6),(-68*s,9,-31)],
                    (14,8),k=(16,8,4),n=(13,7,4)).transform(lambda x,y,z:(x,7.88+(y-9)*.52,z))
            if p.far:p.slab(thread,(0,15.2,62),(63,4.5,21),3)
            if p.hi:
                p.b("Hide.Lining",(0,7.27,116),(84,12,7),6)
                p.b("Hide.Charred",(0,7.48,119.67),(74,6,1.44),3)
                p.b(hide,(-68*s,8,-31),(14,9.5,11),4)
                with top_print(p,palm):
                    for j in (-1,0,1):
                        p.skin(thread,lambda u,v:(-s*2+j*(17-8*v)+(u-.5)*2.11,.49,
                              -17+65*v),(13,7,3),3,1.52)
                    p.skin("Hide.Pullup",lambda u,v:((u-.5)*61,1,63+16*v+4*sin(u*2)),
                             (5,3,2),(9,4,2),2.84)
                    p.d("Alloy.OldNickel",(22*s,2.71,74),4.9,2.62,n=(13,7,4))
                    if p.near:
                        binding(p,lambda t:(-38+76*t,.22,106),thread,.61,21)
                        rubs(p,(-7,.007,13),(14,1.71),"Hide.Nap",Y,12,5)

def p_144e6c01(p):  # Three opened tarot cards with original relief drawings of moon, tower and harvest blade
    p.hero=(9,52)
    p.focus((4,4,11),125,6,59)
    red="Pigment.Print"
    gold="Paint.Ochre"
    for i in (-1,1,0):
        y={-1:0,1:1.14,0:2.31}[i]
        with p.group(O,Y,i*-19,shift=(i*52,y,i*4)):
            board=p.slab("Paper.Tide",(0,.61,0),(72,1.22,129),4.53,steps=(6,2,1))
            mottled(board,lambda x,y,z:.12+.38*(abs(z)/65)**7+.19*sin(.18*x),(.58,.49,.33))
            if p.far:p.slab(red,(0,1.51,-3),(59,1.12,85),3)
            if p.hi:
                p.border(INK,(0,1.24,0),65,122,4,.71,Y,n=(5,4,3),steps=(4,2,1))
                p.slab("Paper.Ruby" if i==0 else "Paper.Teal",(0,1.24,-3),(59,.31,88),1.6)
                imprint(p,(0,1.28,52),["XIII","XVI","XVIII"][i],7.4,INK)
                if i==-1:
                    p.d(gold,(0,1.39,-12),19,.56,n=(37,17,5))
                    p.d("Paper.Teal",(6,1.76,-17),17,.46,n=(32,14,5))
                    p.slab("Hide.Raw",(0,1.49,24),(46,.76,2.11),.49)
                    if p.near:
                        for j in range(9):
                            x,z=radial(j,9,22)
                            p.d("Hide.Raw",(x,1.51,z-12),1.46,.58,n=7,bevel=0)
                if i==1:
                    p.slab("Paper.Kraft",(2,1.48,3),(24,.7,61),1,roll=-7)
                    for j in range(4):
                        p.slab(INK,(j*1.8-2,1.88,-18+j*13),(5,.6,8),1,roll=-7)
                    p.slab(gold,(2,1.43,-22),(39,.62,3.93),1,roll=35)
                if i==0:
                    p.slab("Paper.Kraft",(-7,1.49,5),(3.42,.73,71),1,roll=-12)
                    p.skin("Hide.Raw",lambda u,v:(-17+42*u,
                        1.61,-30+27*u*u+v*(13-11.3*u)),(4,3,2),(23,10,3),.57)
                    if p.near:
                        for j in range(3):
                            x=4+7.6*j
                            z=24-9*sin(j*2.6)
                            p.slab(gold,(x,1.4,z+6),(1.15,.42,12),.5)
                            for i in range(5):
                                dx,dz=radial(i,5,2.53)
                                p.d("Paint.Cream",(x+dx,1.46,z+dz),1.63,.53,n=8,bevel=0)
                            p.d(INK,(x,1.54,z),1.52,.44,n=9,bevel=0)
                if p.near:
                    for s in SIGNS:
                        for t in SIGNS:
                            p.t(red,(s*25,1.32,53*t),2.58,.48,n=14,m=5)

def p_c4ceac3c(p):  # Fan rake with spring steel tines tucked under a riveted bow and trapped autumn leaves
    p.hero=(26,13)
    p.focus((31,161,15),659,-21,22)
    steel="Steel.Blue"
    metal="Alloy.Pitted"
    shaft=p.l("Timber.Handle",O,[(17,377),(17,553),(16,959),(18,1420),(18,1530),(14,1537)]
          if p.hi else [(17,364),(17,1537)],n=(27,13,5))
    long_grain(shaft)
    mottled(shaft,lambda x,y,z:.51+.25*cos(y*.011)+.22*sin(z*.51),(.54,.37,.21))
    p.l("Alloy.Pipe",O,[(24,337),(26,374),(21,387),(21,487),(24,491),(24,507)]
           if p.hi else [(25,338),(23,507)],n=(21,11,4))
    p.hull("Oxide.Crust",[(305,164,32,9),(346,137,38,11),(391,49,36,9)],steps=(4,1,0))
    count=p.q(19,17,9)
    for i in range(count):
        a=2*i/(count-1)-1
        x=276*a+3.27*sin(i*5.1)
        path=[(x*.212,337,0),(x*.733,122,2),(x*.931,49+3*sin(i*3.5),3),
              (x*.974,26,6),(x,4.1,23),(x+2*cos(i),3.4,45+3*sin(i*2.64))]
        if p.far:
            path=[path[0],path[2],path[-2],path[-1]]
        elif p.mid:path.pop(1)
        tine=formed(p,steel if i%4 else metal,path,p.q(13,15,26),4.7,across=X,steps=(1,0,0))
        tine.transform(lambda x,y,z:(x,max(0,y-2.5),z))
        if p.near:
            for f in tine.faces[-9:]:f.mat="Alloy.File"
    p.b("Alloy.Pipe",(0,123,4),(435,35,13),4)
    if p.hi:
        p.b("Alloy.Foxed",(0,333,19),(128,32,12),6)
        for x in (-45,45):
            p.d("Alloy.Pitted",(x,333,25),8,14,Z,n=6)
        p.d("Oxide.Wash",(0,461,0),6.1,51,Z,n=(11,6,4))
        p.t("Hide.Tobacco",(0,1466,0),18,2.81,n=(24,10,5),m=(6,4,3))
        for c in (-80,79):
            blade_leaf(p,[(c-43,130,8),(c-29,91,19),(c+17,44,22),
                     (c+52+.17*c,39+.19*c,9)],53+.15*c,side=(.5,.63,.28),mat="Flora.Wilt" if c<0 else "Timber.Husk",ripple=.27)
        if p.near:
            for i in range(19):
                p.d("Alloy.Tin",(-198+22*i,123,11),4.82,6,Z,n=9)
            for i in range(6):
                p.t("Wax.Thread",(0,513+5*i,0),17.15,2.04,n=15,m=5)

def p_0aa1fccb(p):  # Rally megaphone, pressed fibre cone, a trigger switch, back grille and a loose wrist strap
    p.hero=(49,18)
    p.focus((-66,134,22),226,-33,15)
    body="Paint.Cream"
    grip="Paint.Midnight"
    rim="Rubber.Soot"
    metal="Metal.Dull"
    base=(0,151,0)
    profile=[(37,-53),(52,-43),(66,-6),(81,30),(103,72),(136,121),(147,137),
             (147,144),(141,146),(133,130),(98,78),(73,31),(57,-9),(41,-32)]
    if p.far:profile=[(38,-54),(74,18),(147,138),(143,146),(70,24),(40,-29)]
    horn=p.l(body,base,profile,X,n=(53,25,11),bands={0:grip,6:rim,7:rim,10:"Paint.Ivory",12:"Paint.Fog"})
    mottled(horn,lambda x,y,z:.11+.36*max(0,(100-y)/85)+.26*cos(z*.036),(.45,.37,.28))
    p.l(rim,base,[(141,133),(150,134),(153,138),(153,145),(149,149),(139,148),
                 (137,142)] if p.hi else [(147,133),(153,136),(153,147),(139,147)],X,
                 n=(53,25,10),loop=True).transform(lambda x,y,z:(x,max(0,y),z))
    p.l(grip,base,[(39,-168),(49,-163),(58,-151),(61,-120),(61,-62),(56,-48),(50,-34)]
                if p.hi else [(47,-165),(61,-148),(57,-36)],X,n=(35,15,6))
    stock=p.hull(grip,[(0,44,36,9,-127,0),(8,49,38,11,-127,0),(72,39,34,12,-106,0),
                (114,71,45,14,-92,0),(133,92,61,19,-86,0)] if p.hi else
                [(0,48,34,8,-127,0),(128,82,64,14,-86,0)],steps=(7,3,0))
    mottled(stock,lambda x,y,z:.54+.28*cos(y*.082+x*.26),(.38,.39,.35))
    if p.hi:
        p.l("Paint.Fog",base,[(27,-37),(31,20),(47,71),(51,81),(45,85),(17,90)],
               X,n=(36,17,5))
        p.d("Alloy.Woven",(-165,151,0),40,11,X,n=(32,13,5))
        p.d("Paint.Havana",(-78,89,0),19,27,Z,n=(17,7,4))
        p.t(metal,(-67,151,0),61,3.2,X,n=(34,15,6),m=(7,4,3))
        p.b("Paint.Garnet",(-68,87,0),(26,27,29),6,roll=16)
        p.b("Alloy.Pitted",(-143,22,0),(28,24,40),7)
        ribbon(p,[(-151,15,13),(-209,14,42),(-210,9,95),(-184,8,102),
                    (-142,10,109),(-139,38,51),(-137,30,12)],12,3,"Cloth.Strap",
                   side=Y,twist=.42,bow=.032)
        if p.near:
            for j in range(-3,4):
                p.b("Rubber.Case",(-171,151+9*j,0),(4.3,3.75,73-6*abs(j)),1.61,steps=2)
            for i in range(6):
                p.b("Resin.Polish",(-121+2.1*i,27+i*9,0),(35,3.54,36),1.7,steps=2)
            with surface_print(p,horn,0):
                for j in range(9):
                    p.skin("Clay.Chip",lambda u,v:(43+j*2.81+21*u,167+7*sin(j)+v*1.52+31*u,.18),
                            3,8,.91)
    else:
        p.b(rim,(-163,21,42),(74,18,103),4)


def p_27a809f5(p):  # Plaited sanctuary cord drawn across a threshold, knotted on rough wooden jambs
    p.hero=(19,19)
    p.focus((452,576,56),596,-21,12)
    wood="Bark.Oak"
    colors=("Cloth.Wine","Cloth.Straw","Cloth.Indigo")
    for s in SIGNS:
        x=s*539
        h=874+s*42
        seq=[(69,0),(72,62),(62,h*.52),(64,h*.73),(52,h*.94),(47,h)]
        post=p.l(wood,(x,0,0),seq if p.hi else seq[::2]+[seq[-1]],n=(21,10,5))
        post.transform(lambda a,b,c:(a+5*cos(.01*b+s)+.03*(a-x)*sin(.13*c),
               b+min(1,b/321)*(4*sin(a*.11)+6*sin(c*.21)),c+4*sin(.011*b+s)))
        mottled(post,lambda a,b,c:.71-b/1123+.31*cos(.073*c),(.47,.46,.39))
        if p.hi:
            for j in range(3):
                p.t(colors[j],(x,569+20*j,0),65,12,n=(22,12,5),m=(6,4,3))
            p.curve(colors[(1+s)%3],[(x,583,69),(x-104*s,524,85),
                     (x+36*s,443,112),(x-52*s,355,105)],(15,12),
                     n=(9,5,3),k=(21,9,4))
            p.s("Cloth.Jute",(x-50*s,354,102),(24,29,22),n=(12,7,4),m=(7,4,3),warp=.065)
            if p.near:
                for j in range(9):
                    d=6*sin(j*1.75)
                    a=x-48*s+13*cos(j*2.35)
                    p.curve(colors[j%3],[(a,343,105+d),(a+15,320,100+d),
                      (a-16*s,294,98+3*d),(a-12*s,267+11*sin(j),103+4*d)],
                       (4.55,1.86),k=7,n=5)
    m=p.q(124,31,8)
    for j in range(p.q(3,3,1)):
        def pt(t):
            a=TAU*(p.q(11,4,0)*t+j/3)
            return -548+1096*t,597-111*4*t*(1-t)+12*sin(a),61+12*cos(a)+6*sin(t*6.21)
        p.wire(colors[j],[pt(i/m) for i in range(m+1)],p.q(11.9,12.71,21),
                       n=(7,5,4))
    if p.far:
        for s in SIGNS:p.rod("Cloth.Straw",(s*534,591,38),(s*490,274,116),21,n=4)


def p_538df7bf(p):  # Soft crescent-tail bodyboard with deck plug, leash and sand caught on a split rail
    p.hero=(-15,49)
    p.focus((-210,59,322),451,-11,45)
    base="Rubber.Case"
    top="Cloth.Teal"
    rail="Paint.Midnight"
    # Continuous cross-sections keep the slick in contact as the nose rises.
    profile=[(-516,189,69),(-496,294,54),(-456,383,36),(-381,447,18),
        (-265,485,0),(-96,509,0),(91,499,0),(281,469,0),(424,431,3),
        (460,414,5),(477,361,7)]
    if p.far:profile=profile[::2]
    for mat,y,d in [(base,6,12),(rail,28,35),(top,52,18)]:
        layers=loft_spline(profile,p.q(3,2,1))
        part=p.hull(mat,[(z,w, d,4.7,0,y+max(0,h)) for z,w,h in layers],Z,steps=(3,1,0))
        if mat==top:deck=part
    mottled(deck,lambda x,y,z:.19+.48*(x/266)**2+.33*cos(z*.011+x*.004),(.59,.66,.49))
    p.d("Resin.Moulded",(-129,66,346),36,24,n=(26,12,5))
    p.curve("Rubber.Fretted",[(-129,79,346),(-277,91,548),(-394,58,336),(-381,29,151),
             (-374,21,16),(-268,32,25),(-307,38,169)],8,
             n=(12,7,4),k=(30,14,6))
    p.r("Cloth.Night",(-314,38,199),54,41,65,n=(32,13,6))
    if p.hi:
        p.d(INK,(-129,76,346),19,7,n=(20,8,4))
        p.b("Hide.Charred",(-357,38,221),(24,55,62),11,roll=8)
        p.t("Cloth.Binding",(-314,63,199),47,6,n=(24,12,4),m=(7,4,3))
        with top_print(p,deck):
            for s in SIGNS:
                p.skin("Paint.Fog",lambda u,v:(s*(176-71*v+u*(14+9*v)),.58,-363+696*v),
                       (26,9,3),3,2)
            if p.near:
                p.skin("Rubber.Soot",lambda u,v:(-181+51*u,.71,254+v*88+u*13),
                       11,8,2.77)
                for i in range(18):
                    x=-173+24*sin(i*2.2)
                    z=250+42*sin(i*4.94)
                    p.s("Mineral.Salt",(x,.86,z),(2.3,1.5,3.9),n=7,m=4,warp=.04)
                rubs(p,(-94,.046,-120),(65,4),"Cloth.Warp",Y,43,5)

def p_c01ab4fb(p):  # Broken arming sword with an oblique fracture, pierced pommel and a rewrapped grip
    p.hero=(16,42)
    p.focus((155,19,0),376,14,42)
    steel="Alloy.Tempered"
    trim="Alloy.OldNickel"
    guard="Steel.Blue"
    p.r(guard,(-242,23,0),45,14,46,n=(41,18,7))
    p.r(trim,(-242,23,0),28,13,50,n=(32,12,5)).transform(
        lambda x,y,z:(x,max(0,y+2.42),z))
    p.l("Hide.Charred",(0,23,0),[(18,-224),(18.8,-200),(20,-185),(22,-121),
              (20,-53),(19,-26),(21,-11)] if p.hi else [(18,-221),(21,-12)],
              X,n=(30,12,6))
    for x in (-204,-31):
        p.d(trim,(x,23,0),23,19,X,n=(22,9,5))
    path=[(25,23,-147),(23,22,-126),(-7,23,-56),(-10,23,0),(-7,23,56),(23,22,126),(25,23,147)]
    if p.far:path[0],path[-1]=(25,23,-152),(25,23,152)
    formed(p,guard,loft_spline(path,p.q(5,2,1)),32,24,Y)
    p.slab("Alloy.Pitted",(-4,23,0),(61,42,99),18)
    if p.hi:
        p.skin("Hide.Tobacco",lambda u,v:(-193+151*v+12*u,
               23.62+(19.9+1.87*sin(v*pi))*cos(v*TAU*12),(19.9+1.87*sin(v*pi))*sin(v*TAU*12)),
               (177,64,3),3,2.97,edge="Hide.Nap")
        p.d(trim,(-5,45,0),18,8,n=(23,9,5))
        for s in SIGNS:
            p.d("Alloy.Foxed",(24,23,139*s),19,29,Z,n=(16,8,5))
    # The thickness of the diamond section is exposed all along the torn tip.
    cuts=[(0,36,6.1),(42,37,6),(83,32,5.6),(156,30,5),(225,29,4.8),(289,28,4.32)]
    if p.far:cuts=cuts[::3]+cuts[-1:]
    teeth=[18,43,18,51,34,6,22,20,-17,12,-9,-23,-6]
    if not p.near:teeth=teeth[::3] if p.mid else [51,7,-6]
    rows=[]
    for x,w,h in cuts:
        def corner(j,up):
            u=2*j/(len(teeth)-1)-1
            height=h*(1-.82*abs(u))
            return (x+(teeth[j] if x>260 else 0),23+up*height,w*u)
        rows.append([corner(j,1) for j in range(len(teeth))]+
                    [corner(j,-1) for j in reversed(range(len(teeth)))])
    knife=p.loft(steel,rows,caps=(guard,"Alloy.Bare"),crease=35)
    # Bridge matched vertices on the two bevels, preserving the serrated break.
    ends=knife.faces[-2:]
    del knife.faces[-2:]
    for cap in ends:
        ids=cap.ids
        for k in range(len(teeth)-1):
            knife.face((ids[k],ids[k+1],ids[-2-k],ids[-1-k]),trim)
    if p.near:
        with top_print(p,knife):
            for j in range(12):
                x=67+j*15
                p.skin("Alloy.File",lambda u,v:(x+13*u,.07,13+10*u+.5*v+3*sin(j)),3,7,.34)
        p.t("Alloy.Blackened",(-242,49.76,0),19,2.4,n=31,m=6)

def p_71c76046(p):  # Baseball cap half concealed in the opened mouth of a worn backpack
    p.hero=(29,25)
    p.focus((6,381,54),331,-24,32)
    cloth="Cloth.Olive"
    panel="Cloth.Night"
    dome="Cloth.Wine"
    p.slab("Hide.Porter",(0,16,0),(331,32,169),52)
    garment(p,cloth,[(22,0,0,165,92),(84,3,2,178,103),(172,0,-3,171,106),
        (291,-4,-6,168,99),(343,-2,-14,154,88),(368,2,-23,142,79)],
        n=(33,19,6),steps=(4,2,1),fold=.05,phase=3.4)
    p.s(panel,(2,365,-17),(138,14,82),n=(27,13,5),m=(7,5,3))
    p.hull(panel,[(29,256,57,23,0,77),(67,291,94,28,0,111),
        (160,286,99,29,-2,111),(194,255,82,28,0,109)],steps=(7,2,0))
    # Worn red cap, six broad gores and a bowed visor.
    c=(7,0,12)
    cap=p.l(dome,c,[(102,349),(102,382),(99,402),(91,427),(75,449),(45,465),
              (25,471),(10,473)] if p.hi else [(104,350),(99,417),(35,473)],
               n=(42,21,7))
    cap.transform(lambda x,y,z:(x*.95,y+min(3.5,hypot(x-7,z-12)*.021)*sin(6*atan2(x-7,z-12)),(z-12)*.91+12))
    def visor(u,v):
        dx=(u-.5)*2
        return (8+96*dx*(1-.11*v),391-18*v-31*dx*dx,
                    61+91*v-dx*dx*(18+24*v))
    p.skin(dome,visor,(11,6,3),(23,11,4),8,edge="Hide.Oxblood")
    p.d("Hide.Oxblood",(7,473,12),9,9,n=(18,9,4))
    for s in SIGNS:
        ribbon(p,[(s*73,316,-52),(s*135,436,-284 if p.hi else -310),(s*181,34,-176),(s*99,53,-24)],
                    43,10,panel,side=X,twist=.19*s,k=(29,13,5),edge=cloth)
        if p.far:p.b(panel,(s*150,126,0),(59,125,105),21)
        if p.hi:
            p.b("Alloy.Blackened",(s*119,104,154),(29,54,29),7)
            p.b("Cloth.Strap",(s*119,104,167),(16,32,7),3)
            p.b(panel,(s*155,126,0),(49,124,113),21)
            p.b("Hide.Porter",(s*145,174,0),(69,49,114),12)
    if p.hi:
        p.curve("Cloth.Night",[(-54,346,-62),(-67,431,-117),(41,457,-83),(51,351,-65)],
                    12,k=(17,8,3),n=(10,5,3))
        p.b("Hide.Tobacco",(0,113,161),(72,39,13),7)
        p.bolts(0,113,167.4,56,24,4.12,"Alloy.Zinc")
        if p.near:
            binding(p,lambda t: add(visor(t,.918),(0,4.51,0)),"Wax.Thread",1.62,24)
            for i in range(6):
                a=TAU*i/6
                p.curve("Cloth.Plum",[(6+95*sin(a),381,12+92*cos(a)),
                    (6+94*sin(a),431,12+90*cos(a)),(6+64*sin(a),464,12+61*cos(a)),
                    (7,474,12)],1.94,n=7,k=15)

def p_e52b7d93(p):  # Handmade ballroom score paddle with an uneven ten, a chipboard edge and a tape repair
    p.hero=(27,14)
    p.focus((12,313,8),279,-19,26)
    chip="Timber.Ply"
    card="Paper.Ivory"
    paint="Pigment.Print"
    handle=p.hull("Timber.Birch",[(0,41,17,7),(4,48,21,7),(19,46,19,7),
             (121,41,18,6),(216,48,17,6),(268,52,16,5)] if p.hi else
             [(0,43,18,7),(263,52,17,6)],steps=(6,3,0))
    long_grain(handle)
    blank=p.d(chip,(0,322,13),147,16,Z,n=(71,31,12))
    mottled(blank,lambda x,y,z:.35+.37*cos(x*.056+y*.09),(.53,.39,.24))
    p.d(paint,(0,322,21),144,4,Z,n=(71,31,12))
    face=p.d("Paper.Tide",(0,322,23.2),133,3,Z,n=(69,30,10))
    mottled(face,lambda x,y,z:.37+.22*sin(x*.08+y*.09),(.66,.51,.39))
    with p.group((0,322,24),Z,-5):
        ring=p.r(INK,(43,321,25.31),53,29,2.92,Z,n=(45,19,7),bevel=.37)
        ring.transform(lambda x,y,z:(x+1.18*sin(y*.1),321+(y-321)*1.42,z))
        p.b(INK,(-52,318,25.21),(27,147,2.78),5,roll=2)
        p.b(INK,(-69,379,25.51),(54,23,2.64),5,roll=25)
        p.b(INK,(-50,254,25.29),(73,21,2.71),5)
    if p.far:p.b("Hide.Porter",(0,224,-3),(97,41,18),7)
    if p.hi:
        p.t("Paint.Ochre",(0,322,24.71),127,1.68,Z,n=(68,28,6),m=(6,4,3))
        p.b("Hide.Porter",(0,224,-3),(97,41,18),7)
        p.bolts(0,224,-12,76,22,4.3,"Alloy.Bare",BACK)
        p.hull("Cloth.Strap",[(25,51,25,8),(43,52,23,7),(76,48,24,6),(99,47,22,7)])
        if p.near:
            for y in (37,55,73,91):
                p.border("Cloth.FeltWorn",(0,y,0),48-(y-37)*.044,22.5,6.5,1.57,Y,
                         n=6,steps=4)
            rubs(p,(-45,323,26.59),(22,4),card,Z,34,7)
            for i in range(8):
                x,y=radial(i+.44*sin(i*4.2),68,140.76+1.62*cos(i*2.17),.94)
                p.d("Timber.Scrape",(x,322+y,23.21),2.16+1.75*sin(i*.83),1.13,Z,n=9)

def p_b672a156(p):  # Box air cleaner with an inset filter, tangential outlet grille, filter latch and marked selector
    p.hero=(33,16)
    p.focus((21,440,72),344,-16,31)
    body="Paint.SageMilk"
    rim="Paint.Cream"
    frame_="Resin.Moulded"
    p.pads((0,11,0),(279,141),22,22)
    p.slab(frame_,(0,38,0),(338,49,218),32)
    shell=p.hull(body,[(46,324,212,31),(72,341,232,34),(384,351,243,39),
              (427,355,239,39),(451,338,221,36)],steps=(8,4,1))
    mottled(shell,lambda x,y,z:.73-y/571+.2*sin(z*.174+x*.019),(.43,.39,.34))
    p.b(rim,(0,227,117),(305,343,36),26)
    p.b("Alloy.Woven",(0,222,136),(277,284,11),16)
    p.slab("Resin.Polish",(0,453,-19),(269,15,127),17)
    p.slab("Alloy.Woven",(0,462,-23),(239,6,96),13)
    p.d("Resin.Polish",(77,431,109),33,58,Z,n=(27,13,5))
    if p.hi:
        for i in range(12):
            y=98+23*i
            with p.group((0,y,144),X,12):
                p.b("Paint.Cream",(0,y,144),(273,8,19),3,steps=(2,1,0))
        for x in (-88,79):
            p.b("Paint.Havana",(x,220,143),(6,277,17),2,steps=(1,0,0))
        p.b("Paint.Havana",(0,383,135),(64,16,14),5)
        for i in range(13):
            p.slab(body,(-107+18*i,467,-23),(7,9,99),3,steps=(2,1,0))
        p.d("Alloy.File",(76,431,139),29,7,Z,n=(25,12,4))
        p.b("Paint.Cream",(63,442,142),(6,17,4),2,roll=39)
        p.b("Glass.Signal",(-71,422,117),(19,19,16),8)
        p.b(frame_,(0,261,-120),(278,261,18),14)
        p.bolts(0,261,-129,243,227,7,IRON,BACK)
        p.curve(GRIP,[(-123,93,-95),(-147,105,-249),(133,174,-246),(61,99,-108)],
            7.4,n=(10,6,4),k=(21,11,4))
        if p.near:
            imprint(p,(-23,384,135.4),"AIR",13,INK,Z,0)
            for i in range(6):
                p.b("Alloy.Pitted",(0,108+22*i,-127),(203,6,9),3,steps=2)
    else:
        p.b(GRIP,(-4,130,-166),(191,37,112),14)
        p.b(body,(0,462,-23),(261,16,88),9)


def p_eb21c183(p):  # Closed aluminium notebook with separate lid, latch cut, patch from a removed label and I/O sockets
    p.hero=(-31,29)
    p.focus((-94,13,79),209,-57,23)
    alu="Alloy.OldNickel"
    trim="Metal.Grey"
    seal="Resin.Polish"
    p.pads((0,1.92,0),(274,175),9.8,3.84)
    p.hull(trim,[(3.1,308,201,14),(5,316,211,15),(8,322,217,16),
             (16.3,322,219,16),(17.1,320,218,16)] if p.hi else
             [(3,313,207,14),(17,320,219,16)],steps=(8,3,1))
    p.slab(seal,(0,17.62,0),(320,2.07,215),15)
    cover=p.hull("Metal.Dull",[(18,321,218,15),(22,322,218,16),(25,319,216,16),
                (26.3,315,211,16)] if p.hi else [(18,322,218,16),(26.3,318,213,16)],steps=(11,4,1))
    mottled(cover,lambda x,y,z:.24+.35*(abs(x)/160)**4+.12*sin(z*.06),(.67,.62,.53))
    p.d(seal,(0,17,-105),6.72,219,X,n=(25,11,4))
    if p.hi:
        p.b("Alloy.File",(0,16,109),(76,6,3.31),3)
        p.b("Resin.Smoke",(0,17.4,110.38),(66,3.7,2.71),1.8)
        p.b("Light.Phosphor",(124,11,109.3),(13,1.34,2.7),.53)
        for s in SIGNS:
            p.d(alu,(s*118,17,-105.4),6.82,28,X,n=(20,10,4))
        p.slab("Resin.Moulded",(0,3.24,-55),(232,1.45,76),6)
        p.slab("Alloy.Woven",(0,3.1,2),(189,1.38,22),5)
        for j,offset in enumerate((-74,-43,4,31,67)):
            w=[21,19,14,14,7][j]
            p.b("Alloy.Tin",(-160.82,11.24,offset),(w+3,7.74,1.62),1.62,axis=X,steps=(2,1,0))
            p.b(INK,(-161.65,11.37,offset),(w,5.49,1.81),1,axis=X,steps=(2,1,0))
        p.b("Alloy.Blackened",(161,11,17),(114,3.4,2.13),1.6,axis=X)
        if p.near:
            p.d("Alloy.Pitted",(-161,11.23,88),3.77,1.83,X,n=18)
            p.d(INK,(-162,11.23,88),2.52,1,X,n=16)
            for x,z in corners(118,76):
                p.screw((x,3.19,z),2.7,(0,-1,0),"Steel.Blue")
            for i in range(16):
                p.slab(trim,(-85+11*i,2.47,2),(4,1.8,18),1.21,steps=1)
            for z in (0,30):
                p.b(alu,(-162.68,12.16,z+2),(10,1.66,.78),.67,axis=X,steps=1)
            p.border("Dust.Seam",(77,26.36,-35),86,52,5,.58,Y,n=6,steps=6)
            rubs(p,(-61,26.31,51),(103,8),alu,Y,43,7)
            rubs(p,(104,26.31,-57),(28,6),"Alloy.File",Y,-3,8)

def p_11392a42(p):  # Worn kendo men, stitched indigo hood with iron bars and layered throat protector
    p.hero=(32,18)
    p.focus((19,169,92),249,-27,19)
    pad="Cloth.Night"
    cloth="Cloth.Indigo"
    metal="Alloy.OldNickel"
    red="Hide.Oxblood"
    # Elliptical, open-backed crown with a thick rolled edge enclosing the grille.
    c=(0,219,0)
    profile=[(97,-113),(106,-83),(113,-14),(109,45),(99,74),(89,88),
               (81,83),(76,66),(84,15),(85,-71),(82,-108)]
    if p.far:profile=[(97,-113),(111,-10),(97,79),(77,81),(82,-109)]
    hood=p.l(pad,c,profile,Z,loop=True,n=(39,17,7),bands={3:cloth,4:pad,5:red,6:red,7:BOOT})
    def oval(x,y,z):
        return x,219+(y-219)*1.27,z
    hood.transform(oval)
    if p.hi:
        p.t("Hide.Black",(0,219,79),91,9.73,Z,n=(39,17,7),m=(7,4,3)).transform(oval)
        p.t("Paint.Garnet",(0,219,84),81,5.35,Z,n=(39,17,7),m=(6,4,3)).transform(oval)
    count=p.q(13,11,3)
    for i in range(count):
        h=.93*(2*i/(count-1)-1)
        y=219+h*103
        x=88*sqrt(1-h*h)
        p.curve(metal,[(-x,y,82),(-.42*x,y,82+x*.56),
               (.42*x,y,82+x*.56),(x,y,82)],p.q(3.64,4,7),n=(8,5,3),k=(11,6,2))
    p.curve("Alloy.Pitted",[(0,108,81),(0,156,138),(0,289,138),(0,328,81)],6.43,
            n=(12,6,4),k=(22,9,4))
    throat=p.hull(pad,[(0,77,45,17,0,78),(21,121,41,17,0,84),
          (81,103,48,18,0,78),(125,123,49,17,0,64)] if p.hi else
          [(0,102,41,9,0,77),(125,114,43,9,0,68)],steps=(4,2,0))
    for s in SIGNS:
        def flap(u,v):
            a=pi*(u-.49)*.86
            return (s*(123+v*47-55*(1-v*.45)*sin(a)**2+5*cos(v*7+.5*a)),
                   232-v*177+19*sin(a+.21)+v*11*cos(a*3.1),-14+112*sin(a)+13*v)
        p.skin(cloth,lambda u,v:flap(u,v),(11,6,3),(14,7,3),21,edge=pad)
        if p.hi:
            p.wire("Cloth.Warp",[flap(i/16,1) for i in range(17)],11.29,n=(7,4,3))
            if p.near:
                for u in (.12,.31,.49,.67,.86):
                    p.wire("Cloth.Night",[add(flap(u,i/12),(s*9,0,0)) for i in range(13)],3.53,n=6)
            p.curve("Cloth.Warp",[(95*s,231,-46),(156*s,212,-106),
                     (5*s,157,-151),(7*s,211,-113)],9,n=(9,5,3),k=(17,7,3))
    if p.hi:
        p.b(pad,(0,205,-111),(43,45,41),12)
        with surface_print(p,throat,0):
            for i in range(-2,3):
                p.b("Cloth.Binding",(i*16,57,1),(6,74,6),2.4,steps=(2,1,0))
            if p.near:
                binding(p,lambda t:(-41+82*t,19+14*(t-.5)**2,.4),"Cloth.Warp",1.36,17)

def p_ea931e05(p):  # Taxi visor with cloth-bound edge, sliding vanity mirror, ticket strap and pivot clip
    p.hero=(31,17)
    p.focus((-64,99,23),286,24,23)
    felt="Cloth.Duck"
    trim="Paint.Havana"
    case="Resin.Smoke"
    fabric=p.b(felt,(0,97,0),(422,194,29),39,10,steps=(10,4,1))
    mottled(fabric,lambda x,y,z:.54+.27*sin(x*.037+y*.014)+.22*cos(.07*y),(.55,.42,.36))
    p.b(trim,(-31,96,16),(235,123,14),17,steps=(7,3,1))
    p.b("Glass.Silvered",(-31,96,23),(210,101,7.62),9)
    p.b("Resin.Moulded",(55,96,31),(89,112,13),11)
    p.d("Alloy.Tin",(-127,191,0),9,139,X,n=(19,9,4))
    p.curve("Alloy.OldNickel",[(-194,191,0),(-234,192,0),(-223,198,-47),(-223,232,-55)],
               8,k=(21,8,4),n=(11,6,4))
    p.slab("Paint.Cream",(-223,235,-55),(56,12,54),12)
    if p.hi:
        p.border("Cloth.Warp",(0,97,13),401,174,31,3.82,steps=(10,3,1))
        p.border("Alloy.Pitted",(-31,96,25),216,103,11,3.16,steps=(7,3,1))
        p.b("Resin.Polish",(28,96,37),(13,64,6),6)
        p.d(case,(126,191,0),10,93,X,n=(22,10,6))
        for x in (95,163):p.d("Paint.Peach",(x,184,0),14,24,X,n=(13,6,4))
        p.b("Cloth.Warp",(150,96,16),(31,178,9),6)
        p.b("Cloth.Warp",(150,96,-15),(31,180,7),6)
        p.b("Paper.Tide",(153,111,16),(83,51,2),2,roll=-14)
        if p.near:
            p.bolts(-223,235,-28,33,5,3.16,"Alloy.Pitted")
            rubs(p,(-95,57,26.81),(58,4),"Alloy.Pitted",Z,11,6)
            for s in SIGNS:
                binding(p,lambda t:(-152+304*t,97+76*s,14.4),"Wax.Thread",.67,41)
            for j in range(8):
                p.b("Alloy.Pitted",(-41+16*j,45,26),(6,4,2),1,steps=1)

def p_40b6725d(p):  # Rabbit food bowl with a hand-painted cobalt band, torn greens, straw and bitten carrot stubs
    p.hero=(32,36)
    p.focus((12,67,11),168,22,51)
    white="China.Bone"
    band="China.Cobalt"
    p.l("Clay.Foot",O,[(63,0),(78,0),(82,5),(83,10),(67,12),(63,9)],
        n=(38,16,6),loop=True)
    profile=[(71,8),(84,10),(90,16),(95,28),(98,49),(98,56),(101,58),
                  (101,63),(98,67),(92,67),(89,64),(88,53),(84,34),(76,24),(59,21)]
    if p.far:profile=[(69,9),(91,16),(101,60),(98,67),(89,65),(78,27)]
    bowl=p.l(white,O,profile,n=(47,21,9),bands={3:band,6:band,7:band,13:"Clay.Bisque"})
    mottled(bowl,lambda x,y,z:.4+.31*sin(x*.031+z*.041)+.25*cos(.077*y),(.57,.47,.31))
    p.s("Earth.Bark",(0,27,3),(79,13,72),n=(16,9,5),m=(7,5,3),warp=.056)
    if p.near:
        for j in range(33):
            a=j*2.401
            z,x=radial(j,21,22+43*sin(a)**2)
            y=31+6.15*cos(a)**2
            p.rod(["Timber.Husk","Flora.Bast","Cloth.Warp"][j%3],(x,y,z),
                (x+14*cos(a),y+6,z+9*sin(a)),5.3,n=7,bevel=0)
    for i in range(p.q(4,3,1)):
        x,z=radial(i,4,16)
        with p.group((x,54,z),Y,i*109):
            blade_leaf(p,[(x,34,z),(x+14,61,z),(x+47,103 if p.hi else 119,z+5),(x+71,66,z+4)],
                 39,side=Z,mat=LEAF if i%2 else "Pigment.Green",ripple=.23,cup=.18)
    for j in range(2):
        c=(3+7*j,49+8*j,31-18*j)
        with p.group(c,Y,j*17-14):
            piece=p.l("Skin.Orange",c,[(5,-51),(9.6,-48),(13,-16),(16,25),(17,35),
                (15,41),(8,43)] if p.hi else [(5,-51),(15,32),(9,43)],
                X,n=(17,9,5),bands={0:"Skin.Golden",5:"Skin.Golden"})
            piece.transform(lambda x,y,z:(x+1.53*sin(.56*z+.11*y),y+.002*(x-12)**2,z))
    if p.hi:
        p.t(band,(0,61,0),100.4,1.36,n=(41,20,6),m=(6,4,3))
        for j in range(15):
            a=j*2.399
            x,z=45*sin(a),45*cos(a)
            p.curve("Flora.Bast",[(x,31,z),(x+21,53,z+13),(41*sin(a*3),58+11*cos(a*2.1),z-7),(x+12,64,z-25)],
                     1.45,n=(6,4,3),k=(9,5,2))
        if p.near:
            for i in range(14):
                x,z=radial(i,14,96.2)
                p.d("China.Bone",(x,39,z),4.23,2.11,unit((x,0,z)),n=9,bevel=0)

def p_62646294(p):  # Silver thimble, scalloped punch marks, oxidised grooves and a worn rolled edge
    p.hero=(28,25)
    p.focus((.2,11,4),20,-28,28)
    silver="Alloy.OldNickel"
    dark="Alloy.Blackened"
    line="Alloy.Pitted"
    # The cavity and rolled edge are part of the same continuous spun wall.
    lip=[(2.4,20.45),(5.23,19.98),(6.34,19.14),(6.95,17.53),(8.44,4.08),
         (8.74,.43),(8.97,0),(9.78,0),(10.23,.31),(10.42,.69),(10.26,1.23),
         (9.58,1.63),(9.62,2.01),(9.81,2.38),(9.73,2.94),(9.31,3.24),(9.3,4.68)]
    shoulder=[(7.65,18.71),(7.33,19.5),(6.81,20.37),(5.94,20.84),(4.53,21.24),
              (2.86,21.52),(1.3,21.59)]
    if p.far:
        p.l(silver,O,[(5,20),(7,18),(8.8,0),(10.23,0),(10.3,2.1),
               (9.5,3.2),(7.82,18),(6,20.76),(2.5,21.57)],n=15)
        return
    teeth=p.q(4,1,1)
    rows=[(9.31-1.53*(j/(8*teeth)),4.92+13.26*(j/(8*teeth))) for j in range(8*teeth+1)]
    thimble=p.l(silver,O,lip+rows+shoulder,n=(84,32,11),bands={0:line,1:line,2:line,3:line,
             4:line,5:dark,8:"Alloy.Bare",11:dark,14:line,15:dark})
    def draw(x,y,z):
        a=atan2(x,z)
        r=hypot(x,z)
        if 4.91<y<18.23:
            row=(y-4.92)*8/13.26
            qx=(a*21/TAU+(int(row)%2)*.5)%1-.5
            qy=row%1-.5
            r-=.39*max(0,1-5.36*(qx*qx+qy*qy))**1.29
        return r*sin(a),y,r*cos(a)
    if p.near:thimble.transform(draw)
    mottled(thimble,lambda x,y,z:.47+.21*cos(1.35*y)+.23*sin(1.61*x+.92*z),(.45,.41,.35))
    p.t("Alloy.File",(0,3.93,0),9.43,.29,n=(53,18,8),m=(7,4,3))
    p.t("Alloy.Foxed",(0,18.53,0),7.7,.22,n=(42,19,8),m=(6,4,3))
    if p.near:
        for j in range(24):
            x,z=radial(j,24,9.6)
            p.s("Alloy.Tin",(x,2.4,z),(.36,.41,.36),n=7,m=4)
        p.r(line,(0,21.48,0),2.3,1.96,.29,n=23,bevel=0)


def p_b905dbcc(p):  # Dent in a painted steel bumper, distorted rubbing strip and exposed sub-frame
    p.hero=(-28,21)
    p.focus((-477,173,47),628,28,23)
    paint="Paint.Petrol"
    metal="Alloy.Zinc"
    rubber="Rubber.Soot"
    def dent(x,y):
        dx=(x+531)/189
        return (104*max(0,1-dx*dx-((y-159)/213)**2)**1.34+
                39*max(0,1-((x+466+.19*(y-140))/46)**2-((y-142)/139)**2))
    def section(u,v):
        a=2*u-1
        x=891*a
        y=42+244*v
        depth=18+51*sin(v*pi)**.7
        return x,y+9*cos(x*.02)*max(0,1-((x+537)/223)**2),depth-369*abs(a)**8-dent(x,y)
    bumper=p.skin(paint,section,(15,8,4),(79,38,11),19,edge="Alloy.Pitted")
    mottled(bumper,lambda x,y,z:.51-y/559+.49*max(0,1-((x+522)/161)**2),(.33,.31,.29))
    p.b("Alloy.Pitted",(0,141,-123),(1412,133,77),24,steps=(4,2,0))
    for s in SIGNS:
        p.b("Steel.Cast",(s*492,74,-156),(137,148,124),14)
        p.b("Alloy.Foxed",(s*276,139,-54),(151,151,193),11)
        if p.hi:
            p.b("Alloy.Blackened",(s*588,119,-149),(104,41,87),9)
            p.d("Alloy.OldNickel",(s*492,83,-219),27,33,Z,n=6)
    p.skin(rubber,lambda u,v:add(section(u,.54+.16*v),(0,0,12)),(5,3,2),(71,32,9),22)
    if p.hi:
        p.b("Alloy.Pitted",(28,155,69),(478,161,32),19)
        p.b("Resin.Smoke",(28,155,84),(436,124,11),13)
        p.bolts(28,155,89.5,401,92,12,"Alloy.Tin")
        for s in SIGNS:
            x=648*s
            z=section((x/891+1)*.5,.28)[2]
            p.b("Rubber.Case",(x,101,z),(118,51,39),12,roll=-s*6)
            p.b("Glass.Amber",(x,101,z+18),(96,35,17),11,roll=-s*6)
        if p.near:
            for j in range(11):
                def scarred(u,v):
                    t=.147+.021*sin(j*37)+u*(.048+.014*cos(j*1.26))
                    return add(section(t,.27+.021*j+.14*u+.023*v*sin(.2+pi*u*.88)),(0,0,10))
                p.skin(metal if j%4 else "Oxide.Crust",scarred,3,11,8)
            p.skin("Alloy.File",lambda u,v:add(section(u,.876+.028*v),(0,0,11)),3,71,8)
            for s in SIGNS:
                for j in range(4):
                    p.b("Paint.Sienna",(648*s+17*j-26,101,section((648*s/891+1)*.5,.28)[2]+26),(4,29,4),1,steps=1)
    else:
        p.b(IRON,(26,155,67),(459,146,45),7)

def p_eb06bd0d(p):  # Unused specimen pot, moulded scale, unfilled label and tamper band under a ribbed screw cap
    p.hero=(26,25)
    p.focus((-6,45,25),68,-16,24)
    cap="Paint.SageMilk"
    milk="Crystal.Flint"
    seal="Paint.Forest"
    c=O
    body=p.l(milk,c,[(20,0),(24,0),(25,1.5),(25.61,11),(27,49),(27,59),
          (29,62),(29,65),(26.5,65),(26,55),(24,6),(23,3),(19,2)]
          if p.hi else [(21,0),(25,0),(27,62),(26,64)],n=(57,26,10))
    mottled(body,lambda x,y,z:.22+.34*cos(y*.12)+.13*sin(.19*z),(.83,.84,.73))
    p.l(cap,c,[(27.16,59),(30,60),(30.56,61),(30.56,72),(30,74),
               (28,75),(26,75),(25,73.79),(22,73.6)] if p.hi else
               [(30,59),(31,72),(28,75)],n=(57,25,12),bands={0:seal,1:seal,6:seal})
    if p.hi:
        p.r(seal,(0,58.7,0),30,26,2.86,n=(43,18,6))
        p.t("Paint.Cream",(0,73.74,0),21.5,.68,n=(43,18,6),m=(6,4,3))
        p.d("Paint.Cream",(0,73.5,0),18.4,.86,n=(46,18,5))
        def label(u,v,shift=0):
            a=-.41+2.62*(u-.5)
            y=13+38*v
            r=25.7+.029*(y-11)+shift
            return r*sin(a),y,r*cos(a)
        p.skin("Paper.Return",label,(6,4,3),(24,11,3),.43,edge="Paper.Cut")
        for j in range(3):
            p.skin("Paint.Midnight",lambda u,v:label(.081+.843*u,.181+j*.25+.018*v,.189),
                   2,(16,8,3),.36)
        if p.near:
            for i in range(53):
                x,z=radial(i,53,30.32)
                p.d(cap,(x,66.82,z),.75,9.7,n=7,bevel=0)
            for j in range(9):
                p.skin("Paper.Teal",lambda u,v:label(1.099+u*(.067 if j%2 else .154),
                       -.036+.122*j+v*.018,-.051),3,6,.65)
            imprint(p,(0,73.95,0),"60 ML",5.9,"Paint.Forest")
            p.b("Paper.Ruby",(3,55,28),(9,15,2.69),1.42,roll=5)

def p_5efdf9c5(p):  # Salt-stained square piano on turned feet with ivory keys, worn keyslip and one brass pedal
    p.hero=(29,16)
    p.focus((184,745,249),837,-24,22)
    veneer="Timber.Fingerboard"
    wood="Timber.Violin"
    trim="Timber.Handle"
    case="Timber.Walnut"
    for x,z in corners(691,253):
        shape=[(41,0),(44,38),(37,49),(29,71),(31,129),(43,265),(57,391),
            (42,446),(42,491),(61,532),(63,557),(55,593),(67,624),(67,665)]
        if p.far:shape=[(42,0),(61,613)]
        leg=p.l(veneer,(x,0,z),shape,n=(14,7,5),
              bands={0:"Alloy.Foxed",1:trim,3:"Timber.Salt",8:trim,11:wood})
        mottled(leg,lambda a,y,b:.32+max(0,1-y/337)+.24*sin(y*.024),(.62,.56,.49))
        if p.hi:
            p.b(veneer,(x,603,z),(136,119,133),14,steps=(2,1,0))
    base=p.slab(wood,(0,639,0),(1587,98,697),49,steps=(2,1,0))
    mottled(base,lambda x,y,z:.57+.22*sin(x*.047)+.11*cos(x*.002),(.35,.29,.23))
    p.b(case,(0,768,-63),(1558,203,551),44,23,steps=(2,1,0))
    p.slab("Timber.Oiled",(0,873,-71),(1597,53,569),44,steps=(2,1,0))
    p.slab(veneer,(0,901,-68),(1581,19,562),51,steps=(2,1,0))
    p.b(veneer,(-31,754,204),(1228,98,83),13)
    p.slab(DARK,(-31,694,283),(1204,37,179),13)
    p.b(wood,(-31,675,369),(1228,38,19),5,steps=(2,1,0))
    for s in SIGNS:p.b(case,(s*674-31,737,256),(165,146,207),24,steps=(2,1,0))
    p.b("Timber.Walnut",(-63,442,-18),(52,384,64),9,steps=(1,1,0))
    p.b("Timber.Walnut",(43,442,-18),(52,384,64),9,steps=(1,1,0))
    p.b(veneer,(-12,241,-13),(194,86,125),11,steps=(2,1,0))
    p.rod("Alloy.Patina",(-54,245,-19),(-54,199,161),16,n=(11,6,4))
    p.b("Alloy.Foxed",(-54,199,164),(59,29,97),12)
    if p.hi:
        for i in range(50):
            x=-606+23.47*i
            m="Paper.Cut" if i%17==0 else "Hide.Raw"
            if p.near:
                top=726+1.4*cos(i*2.451)
                p.hull(m,[(707,22.57,152,1,x,283),(top-2,22.57,152,1,x,283),
                      (top,20.8,150,1,x,283)],steps=0)
            else:p.slab(m,(x,716,283),(22.57,21,152),2,steps=0)
            if i%7 not in (2,6) and i!=49:
                p.slab("Timber.Ebony",(x+11.18,731,261),(13,27,78),2,steps=0)
        p.b(wood,(-31,776,238),(1214,54,23),7,steps=(2,1,0))
        for x in (-458,395):
            p.b("Alloy.Foxed",(x,866,213),(118,33,11),6,steps=(1,1,0))
            p.d("Alloy.Pitted",(x,874,223),9,124,X,n=(11,6,4))
        p.b("Timber.Plank",(0,774,-340),(1438,142,19),9)
        p.b("Alloy.Foxed",(-31,778,251),(145,32,8),9)
        if p.near:
            p.bolts(-31,778,255,123,19,3.4,"Alloy.Tin")
            chafe(p,(192,910.5,77),(351,37),Y,"Timber.Salt",6)
            rubs(p,(316,675,378.5),(296,19),"Timber.Scrape",Z,2,7)
    else:p.slab("China.Bone",(-31,720,283),(1194,29,155),13)

def p_64aa4821(p):  # Steel sliding van door with deep burgundy finish, privacy glazing, lower roller and recessed pull
    p.hero=(27,15)
    p.focus((284,814,83),951,-24,24)
    metal="Paint.Claret"
    liner="Paint.Asphalt"
    seal="Rubber.Soot"
    p.b("Alloy.Pitted",(0,112,0),(1332,154,77),23)
    shell=p.b(metal,(0,544,0),(1388,974,148),57,24,steps=(8,3,1))
    mottled(shell,lambda x,y,z:.52+.25*sin(.008*x+.014*y)+.37*max(0,1-y/418),(.37,.29,.25))
    with p.group((0,951,0),X,-9):
        p.b(metal,(0,1292,0),(1377,744,126),69,19,steps=(6,3,1))
        for s in SIGNS:
            p.b(seal,(0,1293,s*62),(1256,603,43),58,steps=(6,3,1))
            p.b("Glass.Tinted",(0,1293,s*83),(1191,552,21),54,steps=(7,3,1))
            if p.hi:
                p.b(liner,(246,1296,s*97),(33,549,14),7)
                p.border("Rubber.Case",(0,1293,91*s),1197,553,54,12,steps=(7,3,1))
    p.b(BOOT,(0,361,74),(1369,99,43),19)
    p.b(liner,(408,847,74),(274,135,51),59)
    p.b("Alloy.Blackened",(405,853,101),(203,53,54),24)
    for x in (-603,603):
        p.d("Alloy.Pitted",(x,39,-33),46,146,Z,n=(22,10,6),start=p.q(0,pi/10,pi/6)).transform(
              lambda x,y,z:(x,max(0,y),z))
    if p.hi:
        p.b("Resin.Moulded",(0,564,-74),(1277,763,65),72)
        p.b("Cloth.Grille",(0,671,-107),(1093,359,17),43)
        p.b("Rubber.Case",(0,390,-111),(998,94,84),31)
        p.b("Alloy.Zinc",(408,849,125),(136,24,18),7)
        p.b("Rubber.Soot",(0,147,71),(1331,24,23),8)
        p.b("Alloy.Pipe",(-604,119,-92),(103,198,49),19)
        for y in (287,837):
            p.b("Steel.Rust",(690,y,-11),(27,149,88),11)
            p.d("Alloy.Pitted",(701,y,-77),29,169,Y,n=(19,9,4))
        if p.near:
            p.bolts(0,539,-107,1193,608,14,"Alloy.File",BACK)
            rubs(p,(-311,486,74),(403,17),"Alloy.Bare",Z,3,9)
            rubs(p,(428,709,74),(161,23),"Oxide.Wash",Z,13,7)
            p.d("Alloy.Foxed",(559,839,74),24,14,Z,n=22)
    else:
        p.b(liner,(0,536,-83),(1286,843,79),16)
