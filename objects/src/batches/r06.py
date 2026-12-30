"""Close-up props and original vehicle silhouettes from the last part of series A."""
from metalwork import *


def spar(p,mat,a,b,w,h=None):
    return p.b(mat,mix(a,b,.5),(w,h or w,length(sub(b,a))),0,0,axis=unit(sub(b,a)),steps=0)


def p_c6957c12(p):
    from formalwear import display
    p.hero=(29,11)
    p.focus((5,513,138),332,18,17)
    display(p,"Wool.Bordeaux","Wool.Garnet",broad=True)
    p.parts[4].transform(lambda x,y,z:(x*(1-.33*max(0,min(1,(y-531)/73))),y,z))
    navy="Silk.Tie"
    tie=section(p,navy,[(266,-3,134,5,7),(301,-1,135,36,9),(402,2,138,34,9),
               (536,3,127,19,11),(587,0,111,18,14)],n=(18,10,4),m=(3,2,1),power=.5)
    p.b(navy,(1,588,123),(56,52,42),17,10,roll=3)
    if p.hi:
        with surface_print(p,tie,0):
            for i in range(5):
                for j,mat in enumerate(("Wool.Bordeaux","Cotton.Collar") if p.near else ("Wool.Bordeaux",)):
                    y=321+54*i+10*j
                    p.b(mat,(0,y,0),(54-6*i,11-6*j,5),0,0,roll=27,steps=0)
        p.b("Wool.Garnet",(141,387,111),(79,18,25),6,roll=3,steps=2)
        if p.near:
            p.b("Cotton.Collar",(137,403,115),(51,31,13),3,roll=12,steps=2)
            p.b("Wool.Garnet",(136,392,121),(69,16,11),3,roll=1,steps=2)
            for x in (-6,8):
                p.b("Cotton.Collar",(x,595+x*.4,143),(29,3,8.41),1,roll=23,steps=1)


def p_b30d3b9f(p):
    """Fallen airframe, no insignia. Split port door skin and broken rotor spars."""
    p.hero=(-34,21)
    p.focus((-3174,2406,1073),5757,-39,21)
    paint="Airframe.Olive"
    stain="Alloy.Cinder"
    window="Glass.Scout"
    dust="Earth.Rubble"
    soil=section(p,dust,[(0,-507,0,6412,3121),(163,-575,0,6712,3314),
                 (369,-586,0,6162,3071)],n=(33,16,6),m=(2,1,1),power=.49)
    star_caps(soil)
    soil.transform(lambda x,y,z:(x+117*sin(z*.0092),y*(1+.18*sin(z*.006+x*.011)),z+155*sin(x*.006)))
    facet(soil)
    with p.group(center=(0,1590,0),axis=X,angle=31):
        body=section(p,paint,[(-6724,1312,0,461,601),(-5919,1651,0,928,1194),
              (-4813,1814,0,1261,1415),(-2942,1761,0,1358,1507),(-166,1782,0,1310,1411),
              (1804,1913,0,1036,1092),(2996,2101,0,451,492)],X,power=.66,
              n=(26,12,6),m=(3,1,1))
        facet(body.transform(lambda x,y,z:(x,y-182*exp(-((x+3069)/1111)**2-((z-1265)/786)**2),z)))
        mottled(body,lambda x,y,z:.24+.75*exp(-((x+3155)/1800)**2)+.21*sin(x*.004+y*.012),(.29,.242,.23))
        section(p,paint,[(1057,2147,0,752,731),(3088,2189,0,453,441),
                (6030,2541,0,325,331),(8444,2861,0,241,254)],
                X,power=.85,n=(18,9,4),m=(2,1,1))
        p.b(stain,(8166,3511,0),(822,2035,402),173,56,roll=-22,steps=(4,1,0))
        p.b(paint,(7402,2862,0),(721,193,2784),64,steps=(3,1,0))
        p.d(CAST,(8532,4194,234),214,561,Z,n=(14,8,4))
        for a in (26,114):
            p.b(stain,(8530,4194,481),(2305,145,82),37,roll=a,steps=(2,0,0))
        p.b(stain,(-2216,3069,0),(4208,564,1831),215,154,steps=(4,1,0))
        p.d(CAST,(-2371,3611,0),404,1007,n=(19,9,5))
        p.d(WARM,(-2371,4031,0),621,257,n=(18,8,4))
        for i in range(4):
            a=radians(9+90*i)
            u=(cos(a),0,sin(a))
            w=(4361,4256,2820,3424)[i]
            tip=add((-2371,4033,0),mul(u,w))
            if p.far:
                spar(p,CAST,add((-2371,4033,0),mul(u,68)),add(tip,(0,-1018,0)),234,286)
                continue
            def path(t):return add((-2371,4048-357*t**2-711*t**7,0),mul(u,w*t))
            for j in range(3):
                t=(0,.27,.79,1)
                spar(p,CAST if j!=1 else stain,path(t[j]),path(t[j+1]),341 if j else 162,135)
            if p.near:
                spar(p,"Metal.Dust",path(.97),path(1.009),361,141)
        if p.hi:
            for s in SIGNS:
                p.d(stain,(-1056,2946,899*s),532,3129,X,n=(21,10,5))
                for t in SIGNS:
                    p.d(CAST,(-1056+t*1526,2946,899*s),472,251,X,n=(16,9,5))
                    p.d(ABS,(-1056+t*1648,2946,899*s),360,81,X,n=(16,9,5),bevel=0)
                p.b(window,(-5829,2184,571*s),(422,1229,1210),72,roll=-32,steps=2)
                p.b(window,(-4691,2393,1289*s),(1169,962,311),116,roll=8,steps=2)
                p.b(stain,(-2195,1874,1462*s),(3370,2016,147),142,steps=2)
                for j in range(3):
                    x=-3250+j*1033
                    p.b(ABS,(x,2257,1541*s),(867,853,146),81,roll=-2*(j-1),steps=2)
                if s>0:continue
                p.rod(CAST,(-3642,1127,s*1056),(-4048,524,s*1919),146,n=(10,6,4))
                p.d(TREAD,(-4048,523,s*1922),437,301,Z,n=(17,9,4))
                if p.near:
                    p.d(WARM,(-4048,523,s*2073),218,111,Z,n=14)
                    p.wire(PIT,[(-4465,1318,1254*s),(-4325,677,1657*s),(-3446,517,1682*s)],68,n=6)
                    for j in range(4):
                        p.b("Steel.Spalled",(-3295+699*j,1395,1514*s),(434,149+63*j,113),
                            24,roll=18-11*j,steps=1)
            p.b(paint,(-1304,1661,1724),(2166,1036,133),74,roll=-17,steps=2)
            p.wire(CAST,[(-1996,1736,1478),(-1821,2022,1789),(-797,1712,1731)],87,n=6)
        else:
            p.b(window,(-5873,2151,0),(449,1100,2475),steps=0,roll=-32)
    if p.hi:
        for i in range(p.q(29,10,3)):
            a=i*TAU/p.q(29,10,3)
            w=174+184*(sin(i*3)+1)
            x=-1358+4604*cos(a)
            z=(2326+393*sin(36*i))*sin(a)
            p.b("Stone.Ash" if i%3 else "Stone.Waterline",(x,262+w*.69,z),
                (w*2.1,1.31*w,w*1.76),w*.18,roll=44*sin(i*7),steps=(1,0,0))
    else:
        p.b(stain,(-2371,367,1931),(1681,614,1716),steps=0)


def p_58475dc0(p):
    p.hero=(21,31)
    p.focus((-42,18,11),95,-22,33)
    gold="Gold.Ring"
    p.slab("Cloth.Vest",(0,1,0),(193,2,39),6,.6)
    for s,word in zip(SIGNS,("LOVE","HATE")):
        with p.group(center=(46*s,0,0),axis=Y,angle=-5*s):
            p.b("Alloy.Pitted",(46*s,15,9.1),(86,5 if p.hi else 25,7.4 if p.far else 5),2.41,steps=(3,1,0))
            p.b(gold,(46*s,3.8,11),(87,4.6,7),1,steps=1)
            for j,c in enumerate(word):
                x=46*s+(j-1.5)*21
                p.r(gold,(x,13,-1),10.85,8.64,15,Y,n=(22,10,4),bevel=.62 if p.near else 0)
                if p.far:continue
                with p.group(shift=(x,15,13)):
                    def stroke(a,b,w=5.6):
                        dx,dy=b[0]-a[0],b[1]-a[1]
                        p.b(gold,((a[0]+b[0])/2,(a[1]+b[1])/2,.059*(a[0]+b[1])),
                              (hypot(dx,dy)+1.81,w,8.14),.61,.51,roll=atan2(dy,dx)*180/pi,steps=(2,0,0))
                    if c=="O":
                        closed_loft(p,gold,[[frame((0,0,z),Z)(u,v,0) for u,v in rounded_rect(w,h,r,p.q(5,2,1))]
                           for w,h,r,z in [(18,24,4,-4),(19,25,4.5,3.1),(18,24,4,4),
                                          (8,15,2.2,4),(7,14,1.9,3),(7,14,1.9,-4)]])
                    if c in "LEH":stroke((-6,-10),(-6,10))
                    if c in "LE":stroke((-7,-10),(8,-10),5)
                    if c in "ET":stroke((-8,10),(8,10),5)
                    if c=="H":stroke((6,-10),(6,10))
                    if c in "HE":stroke((-6,0),(6,0),4.5)
                    if c=="T":stroke((0,-12),(0,10))
                    if c in "AV":
                        y=11 if c=="V" else -11
                        for t in SIGNS:stroke((7*t,y),(t,-y))
                        if c=="A":stroke((-5,-4),(5,-4),3.83)
                    if p.near:
                        p.d(WARM,(0,-9.5,-4.1),1.64,5.1,Z,n=9,bevel=0)



def p_09f48ce4(p):
    p.hero=(-31,22)
    p.focus((-254,534,-209),809,32,17)
    nut="Veneer.Nut"
    leather="Hide.Lounge"
    seam="Hide.Piping"
    p.slab("Timber.Ebony",(45,13,0),(1349,26,1449),70,6,steps=(4,1,0))
    def star(x,z,r,h,k):
        p.d(CAST,(x,(h+92)/2 if p.hi else (h+18)/2,z),45,h-45 if p.hi else h+8,n=(18,8,4))
        if p.far:return
        for i in range(k):
            a=TAU*i/k+.32
            dx,dz=r*cos(a),r*sin(a)
            p.d(TREAD,(x+dx,47,z+dz),25,48,n=(11,6,4),bevel=4)
            spar(p,ANTHRACITE,(x,115,z),(x+dx,62,z+dz),44,42)
            if p.near:spar(p,COLD,(x,133,z),(x+dx,78,z+dz),33,14)
    def pad(w,h,t,seat=True):
        # Form the veneer and welt around a bowed cushion in local XY.
        def curve(x,y):
            return (.105*w*(2*x/w)**4+7*(2*y/h)**2)
        if p.far:
            p.b(leather,(0,0,0),(w,h,t),steps=0)
            return
        def bent(u,v):
            a,b=2*u-1,2*v-1
            x,y=.5*w*a*(1-.12*b**6),.5*h*b*(1-.116*a**6)
            return x,y,-.39*t+curve(x,y)
        p.skin(nut,bent,(9,5,2),(15,8,2),30)
        def form(x,y,z):
            valley=sum(exp(-((x-s*w*.203)/39)**2-((y+5)/43)**2) for s in SIGNS)
            fold=cos(.13*y+.097*x)*exp(-((abs(x)-.38*w)/68)**2)*3.1
            return x,y,z+curve(x,y)+max(0,min(1,z/t+.31))*(fold-53*valley)
        cushion=section(p,leather,[(-t*.36,0,0,.435*w,.44*h),(-t*.23,0,0,.477*w,.49*h),
                (t*.21,0,0,.471*w,.492*h),(t*.46,0,0,.439*w,.451*h),
                (t*.54,0,0,.36*w,.38*h),(t*.56,0,0,.21*w,.24*h),(t*.57,0,0,.087*w,.087*h)],
                Z,n=(26,11,4),m=(2,1,1),power=.39)
        facet(star_caps(cushion).transform(form))
        if p.near:
            with surface_print(p,cushion,0):
                for s in SIGNS:
                    p.d(seam,(s*w*.203,-4,-1),16,10,Z,n=14,bevel=3)
                    p.d(GRIP,(s*w*.203,-4,4),13,9,Z,n=13,bevel=3)
            pts=[(x,y,curve(x,y)+t*.31) for x,y in rounded_rect(.915*w,.956*h,87,7)]
            p.wire(seam,pts,4.3,n=5,closed=True)
    star(-162,-188,328,311,5)
    star(238,408,236,301,4)
    with p.group(axis=X,angle=-76,shift=(-162,341,-179)):pad(728,623,144)
    with p.group(axis=X,angle=-97,shift=(237,331,426)):pad(661,514,137)
    for y,z,h,w in ((588,-458,262,673),(857,-584,278,682)):
        with p.group(axis=X,angle=-26,shift=(-163,y,z)):pad(w,h,167,False)
    for s in SIGNS:
        x=-161+260*s
        spar(p,CAST,(x,356,-304),(x,603,-563),49,53)
        spar(p,ANTHRACITE,(x,522,-506),(x,933,-704),44,46)
        p.b(leather,(-163+s*394,564,-204),(149,107,432),46,33,roll=4*s,steps=(5,1,0))
        p.b(nut,(-163+s*341,452,-197),(42,235,346),14,steps=(3,1,0))
        if p.near:
            for y,z in ((613,-571),(828,-682)):
                p.d(COLD,(x,y,z),17,61,Z,n=9,bevel=0)
                p.d(CAST,(x,y,z-31),9,9,Z,n=6,bevel=0)



def lock_of_fur(p,mat,a,b,c,w,n=4):
    """A pointed tuft swept out from a fabric backing, broad at the shoulder."""
    sections=[]
    for q,r in ((a,.76*w),(b,w)):
        plane=frame(q,unit(sub(c,a)))
        sections.append([plane(r*cos(i*TAU/n),r*.56*sin(i*TAU/n),0) for i in range(n)])
    return p.loft(mat,[*sections,[c]],crease=80)


def p_0fa30027(p):
    p.hero=(28,12)
    p.focus((2,394,51),266,21,14)
    russet="Fur.Fox"
    umber="Fur.Sienna"
    cream="Fur.Milk"
    p.d("Timber.Walnut",(4,10,-13),107,20,n=(36,16,8))
    p.d(OXIDE,(0,257,-36),8,487,n=(14,7,4))
    p.rod(CAST,(0,490,-37),(0,490,41),9,n=(13,7,3))
    # A flat woven neckband, folded back at the knot.
    c=p.count((44,20,7))
    band=p.wire("Wool.Bordeaux",[(85*sin(i*TAU/c),501-23*cos(i*TAU/c),68*cos(i*TAU/c)-22)
          for i in range(c)],8,n=(12,6,4),closed=True)
    band.transform(lambda x,y,z:(x,492+2*(y-492),z))
    section(p,russet,[(400,-1,69,18,21),(417,1,72,36,39),(467,-7,59,57,48),
         (484,-4,60,46,42),(491,-3,60,13,20)],n=(24,12,6),m=(3,1,1),power=.61)
    p.wire(umber,[(-45,478,36),(-40,455,94),(0,438,111),(34,418,91),(35,436,59)],11,n=(12,6,3))
    def center(t):
        return -24+37*sin(t*4.43-.45)+51*t,34+391*t,60+11*sin(t*5)
    def radius(t):
        return 13+55*max(0,sin(t*pi))**.63+10*t
    n,m=p.q(32,16,8),p.q(21,13,6)
    rings=[]
    for k in range(m+1):
        t=k/m
        x,y,z=center(t)
        ring=[]
        for i in range(n):
            a=TAU*i/n
            r=radius(t)*p.q(1,1.04,1.24)*(1+.023*sin(5*a+2*k)+.049*sin(7*a+9*t))
            ring.append((x+r*cos(a),y+(0 if k in (0,m) else 4*sin(a*5+t*3)),z+.75*r*sin(a)))
        rings.append(ring)
    body=p.loft(russet,rings,bands={i:cream for i in range(round(.18*m))},caps=(cream,umber))
    facet(mottled(star_caps(body),lambda x,y,z:.42-.38*sin(.037*x+.03*z)+.16*sin(.15*x+y*.007),(.72,.37,.27)))
    if p.far:return
    for i in range(p.q(257,56,0)):
        t=p.rng.uniform(.079,.88)
        a=i*2.39
        x,y,z=center(t)
        r=radius(t)
        along=(cos(a),0,.77*sin(a))
        c=(x,y,z)
        a1=add(c,mul(along,r*.76))
        shoulder=add(add(c,(0,-11,1)),mul(along,r*1.121))
        point=add(add(c,(p.rng.uniform(-9,4),-p.rng.uniform(29,60),-1)),
                  mul(along,r+p.rng.uniform(5,14)))
        mat=cream if t<.235+sin(7*a)*.032 else (umber if (i%5 in (1,3) or sin(a)<-.24) else russet)
        lock_of_fur(p,mat,a1,shoulder,point,p.rng.uniform(2.15,5.07),p.q(3,3,3))
    if p.near:
        for i in range(37):
            a=i*2.4
            x,z=cos(a),sin(a)
            lock_of_fur(p,umber if i%4==1 else russet,(-6+35*x,462,59+31*z),
                        (-7+53*x,454,59+45*z),(61*x-9,421+p.rng.uniform(0,18),60+49*z),5.51)



def p_c4ceac3c(p):
    p.hero=(35,9)
    p.focus((27,541,27),410,-28,22)
    limb="Bark.Oak"
    twig="Bark.Twig"
    frost="Frost.Drift"
    p.slab("Timber.Ebony",(-25,12,-5),(668,24,198),74,5,steps=(5,2,0))
    p.wire(limb,[(-198,19,-7),(-224,155,12),(-211,247,-16),(-243,421,-7),
            (-192,557,2),(-113,569,1),(110,586,-5),(217,630,-7),(303,638,11)],
            [54,43,42,37,31,26,21,12,4],n=(22,12,4))
    p.wire(twig,[(-231,396,-6),(-283,492,12),(-283,604,4),(-316,711,14)],
           [23,17,10,3],n=(14,8,3))
    p.wire(twig,[(152,604,-6),(170,649,-8),(221,708,-17)],
           [11,7,2],n=(11,6,3))
    if p.hi:
        for pts in [[(-280,557,8),(-342,606,15),(-364,671,4)],[(231,631,-4),(264,670,-17),(294,685,-24)],
             [(-217,260,-12),(-161,299,16),(-151,328,54)],[(-193,557,3),(-211,581,14),(-237,651,13)],
             [(-284,600,7),(-252,664,18),(-248,706,25)],[(181,663,-8),(191,701,-6),(179,734,7)]]:
            p.wire(twig,pts,[9,4,1.3],n=(9,5,3))
            if p.near:
                x,y,z=pts[-1]
                p.wire("Flora.Wilt",[(x,y,z),(x-7,y-28,z+7),(x+6,y-49,z+12)],[2.4,12,1.3],n=7)
        for x,y,z,r in [(-219,553,1,28),(-143,566,0,28),(142,598,-5,18),(211,626,-7,14),
                        (-289,613,7,11),(-236,628,13,9),(-340,604,12,9)]:
            p.s(frost,(x,y+r*.91,z),(1.38*r,.22*r,.71*r),n=(13,7,4),m=(5,3,2),warp=.074)
    p.wire(limb,[(-76,570,0),(-41,578,0),(47,586,-4),(83,579,-4)], [19,25.5,21,17],n=(14,7,4))
    # Vary both hems and the bias. Folds turn continuously over the bough.
    m,n=p.q(43,22,9),p.q(28,16,6)
    def drape(u,v):
        f=2*u-1
        a=(v-.5)*13
        angle=max(-pi/2,min(pi/2,a))
        h=min(1,max(0,(abs(a)-pi/2)/(6.5-pi/2)))
        flow=sin(13.3*u+5*h+2*h*sin(4*v))+sin(23*u-3*h)*.51
        r=29.65-3.1*f+flow*(2.2+15*h)+29*h
        x=(89+30*h)*f-9+37*sin(h*4.8)*sin(angle)+h*h*(73 if v<.5 else -27)
        y=578+.071*x+cos(angle)*r-h*((418-47*f) if v<.5 else (301+61*f))+17*sin(5*u+3*v)*h*h
        return x,y,-sin(angle)*r-.017*x+21*h*sin(3*h+u)
    cloth=p.skin("Silk.Lilac",drape,m,n,1.24,edge="Silk.Selvedge")
    mottled(cloth,lambda x,y,z:.17+.36*cos(.031*x+y*.041)+.37*(y<211),(.63,.57,.82))
    if p.far:return
    for u in (0,1):
        p.wire("Silk.Selvedge",[drape(u,i/(m-1)) for i in range(m)],1.81,n=(5,3,3))
    for v in (0,1):
        p.wire("Silk.Selvedge",[drape(i/(n-1),v) for i in range(n)],2.3,n=(5,3,3))
        if p.near:
            for i in range(n):
                x,y,z=drape(i/(n-1),v)
                p.wire("Silk.Lilac",[(x,y,z),(x-1,y-7,z+.5),(x+p.rng.uniform(-3,1),y-p.rng.uniform(9,21),z-2)],
                        [1.2,1.1,.4],n=4)



def p_0c8959f4(p):
    from batches.b08 import p_0c8959f4 as case
    p.hero=(31,25)
    p.focus((378,284,210),444,26,16)
    if p.far:
        outline=[(-558,0),(-453,-185),(-299,-212),(-157,-159),(16,-184),(162,-81),(530,-73),(555,0)]
        outline+=[(x,-z) for x,z in reversed(outline[1:-1])]
        for lid in (False,True):
            with p.group((0,153,-217),X,-108 if lid else 0):
                channel(p,outline,[(213,8),(155,0),(197,17)] if lid else [(0,9),(151,0),(19,18)],
                        "Hide.Black","Cloth.Plum","Hide.Porter",steps=1,fillet=1)
        p.d("Alloy.OldNickel",(-331,153,-214),22,151,X,n=4)
    else:
        older=Kit(p.lod+1,p.seed)
        case(older)
        for part in older.parts:p.put(part)
    with p.group(shift=(392,0,194)):
        main="Fur.Fox"
        stripe="Wool.Bark"
        bib="Fur.Milk"
        # Stuffed cotton tabby. Hand stitched wedge ears, bead eyes and a white bib.
        body=section(p,main,[(0,0,0,68,76),(58,0,0,115,127),(147,1,-13,111,119),
             (235,-8,4,88,92),(312,-22,6,63,62)],n=(23,14,6),m=(3,2,1),power=.88)
        mottled(body,lambda x,y,z:.46+.21*sin(x*.061+y*.05)+.31*sin(y*.211+x*.037),(.59,.37,.14))
        head=p.s(main,(-26,342,19),(117,98,95),n=(28,16,7),m=(14,9,3),warp=.028)
        if p.hi:
            for panel,ishead in ((body,False),(head,True)):
                for f in panel.faces:
                    x,y,z=(sum(col)/len(col) for col in zip(*[panel.vertices[j] for j in f.ids]))
                    bar=(ishead and abs(x+26)>80 and sin(.149*(y+.17*z))>.28 or
                         not ishead and (abs(x)>57 or z<0) and sin(.099*(y+.21*z)+.19*sin(z*.15))>.33)
                    if bar:f.tint=(.41,.32,.23)
        for s in SIGNS:
            x=-26+77*s
            section(p,main,[(372,x,21,34,47),(407,x+2*s,15,39,28),
                (462,x+21*s,1,6,7)],n=(13,8,4),m=(3,2,1))
            if p.far:continue
            p.s(main,(s*85,65,13),(55,64,91),n=(16,10,5),m=(8,6,3))
            p.wire(main,[(s*58-2,211,54),(s*48-3,151,85),(s*46-3,31,112)],
                   [33,38,28],n=(13,8,4))
            p.s(bib,(s*45-2,24,125),(37,24,47),n=(16,10,4),m=(8,4,3))
            p.s(bib,(-25+s*24,315,103),(34,28,21),n=(16,9,5),m=(8,5,3))
            p.s("Glass.Obsidian",(-26+47*s,350,105),(13,15,9),n=(14,8,4),m=(8,4,3))
            if p.near:
                section(p,"Hide.Folio",[(393,x,48,24,6),(411,x+s*6,42,18,7),
                   (445,x+21*s,19,3,4)],n=12,m=2)
                p.s("Glaze.Whey",(-22+s*47,356,112),(3,3,2),n=7,m=4)
                for k in range(3):
                    p.wire(stripe,[(-25+s*76,327+14*k,64),(-25+s*95,327+16*k,57),
                        (-25+s*111,331+18*k,-4),(-25+s*85,332+19*k,-35)],[1.4,6.6,7.6,3],n=6)
                    p.wire(stripe,[(-26+s*(4+k*16),417,-18),(-26+s*(6+k*15),437-k*2,13),
                        (-26+s*(9+k*13),409-k*3,79),(-26+s*(16+k*11),378,98)],[4,9,8,1],n=6)
                    p.wire(STITCH,[(-23+s*35,309+5*k,115),(-18+s*72,311+5*k,132),
                            (-23+s*114,296+15*k,148)],1.19,n=4)
                for j in range(5):
                    h=81+27*j
                    r=117-9*max(0,j-2)
                    p.wire(stripe,[(s*r*.56,h,-53),(s*r*.9,h+4,-52),(s*r*.933,h+2,4),(s*r*.68,h-15,67)],
                           [3,7.9,7.1,2],n=6)
        if p.hi:
            p.s(bib,(0,207,70),(62,90,45),n=(20,12,6),m=(11,7,4))
            p.s("Hide.Charred",(-24,327,123),(13,8,7),n=(13,8,4),m=(6,4,3))
        tail=p.curve(main,[(85,45,-11),(210,31,28),(158,31,221),(-8,35,192)],
                (30,22),n=(16,10,4),k=(34,17,4))
        if p.near:
            for i in range(9):
                for f in tail.faces[(3*i+4)*16:(3*i+5)*16]:f.mat=stripe
            p.s(bib,(-12,34,191),(31,22,23),n=14,m=7)
            for i in range(10):
                a=i*.157-.85
                p.rod(STITCH,(-26+112*sin(a),343+96*cos(a),25),
                       (-26+121*sin(a+.073),343+100*cos(a+.073),25),2.31,n=5,bevel=0)



def p_83bcd077(p):
    from coachwork import tyre,nose_lamp,pillar,WINDOW,DOVE,CAB
    panel=p.b
    def body_plate(mat,c,size,r=None,edge=None,**kw):
        if p.near and (min(size)<193 or max(size)<575):
            edge=0
            kw['steps']=1 if max(size)>142 else 0
        if p.mid and min(size)<128:kw['steps']=0
        return panel(mat,c,size,r,edge,**kw)
    p.hero=(38,14)
    p.focus((648,1002,701),2249,25,11)
    ochre=CAB
    def road(part):
        return mottled(part,lambda x,y,z:max(0,1-(y-307)/681)+.21*sin(.026*x+.007*y)+
                       .43*exp(-((x+1767)/441)**2),(.59,.431,.296))
    for s in SIGNS:
        for x in (-1308,1311):
            tyre(p,(x,309,735*s),322,209,s,"hub")
    p.slab(CAST,(0,409,0),(4140,163,1268),178,34,steps=(3,1,0))
    p.slab("Hide.Lounge",(0,508,0),(4126,56,1601),76,steps=(2,1,0))
    if p.far:
        for x,w in ((-1454,1331),(1398,1525)):
            p.slab(ochre,(x,824,0),(w,814,1768),154,steps=1)
        body_plate(ochre,(-166,811,-794),(1556,744,101),steps=0)
        p.slab(WINDOW,(16,1493,0),(4154,583,1551),156,steps=1)
        p.slab(DOVE,(0,1840,0),(4226,189,1735),steps=1)
        for x in (-2151,2218):
            body_plate(DOVE,(x,415,0),(186,117,1768),steps=0)
        for s in SIGNS:
            body_plate(ALU,(1785,1341,896*s),(99,123,269),steps=0)
        return
    # Rear deck and curved front cowl are separate from the wheel arches.
    for s in SIGNS:
        end=road(p.slab(ochre,(1911*s,798,0),(587,854,1758),213,63,steps=(5,2,0)))
        p.slab(DOVE,(2160*s,399,0),(258,156,1821),91,33,steps=(4,1,0))
        p.slab(TREAD,(2202*s,415,0),(194,62,1725),63,12,steps=(3,1,0))
        p.slab(DOVE,(1859*s,1206,0),(664,63,1774),210,0,steps=(3,1,0))
        for h in SIGNS:
            x=1310*h
            path=[(-544,-384),(-371,-384)]+[(round(-361*cos(j*pi/12)),round(-431+359*sin(j*pi/12)))
                                                     for j in range(1,12)]
            path.extend([(371,-384),(522,-384),(522,401),(-544,401)])
            road(cutout(p,path,ochre,s*804,155,.012,1,c=(x,772,0)))
            if p.near:
                lip=[(x-360*cos(j*pi/18),352+360*sin(j*pi/18),s*876) for j in range(19)]
                p.wire("Paint.Ochre",lip,16,n=5)
        if s<0:
            road(body_plate(ochre,(6,789,-828),(1607,788,110),19,9,steps=2))
        # Upper frame and individual panes, no side wall in the open doorway.
        for x,w in [(-1455,1246),(1335,1068)]+([(1,1614)] if s<0 else []):
            body_plate(DOVE,(x,1471,818*s),(w,644,98),46,19,steps=(3,1,0))
            body_plate(ABS,(x,1464,819*s),(w-115,502,134),72,11,steps=(3,1,0))
            body_plate(WINDOW,(x,1464,825*s),(w-156,462,150),67,8,steps=(3,1,0))
        for x in (777,-801):
            body_plate(DOVE,(x,1473,816*s),(79,639,112),18,steps=(2,0,0))
        body_plate("Paint.Cloud",(791,795,823*s),(54,822,108),12,steps=1)
        body_plate(OXIDE,(1059,972,885*s),(179,41,38),13,steps=2)
        if p.mid:
            body_plate(ALU,(1785,1341,896*s),(99,123,269),steps=0)
        if p.near:
            body_plate(DOVE,(1579,1461,889*s),(24,499,36),7,steps=1)
            p.rod(COLD,(1834,1234,830*s),(1831,1347,1021*s),13,n=7,bevel=0)
            body_plate(ALU,(1834,1393,1018*s),(53,189,151),22,axis=X,steps=3)
            body_plate(ANTHRACITE,(1966,1518,s*775),(149,611,106),17,roll=17,steps=2)
            for j in range(5):
                body_plate(OXIDE,(-2018,1277+67*j,858*s),(145,29,27),10,steps=1)
            for j in range(8):
                x=(851+j*116 if j<5 else -1590-j*59)
                body_plate("Steel.Spalled",(x,p.rng.uniform(744,871),s*880),(p.rng.uniform(37,144),
                        p.rng.uniform(5,23),6.6),2,0,roll=p.rng.uniform(-9,8),steps=1)
    p.slab(DOVE,(-61,1846,0),(4257,211,1714),271,71,steps=(6,2,0))
    p.slab("Paint.Cloud",(-61,1774,0),(4312,55,1788),227,0,steps=2)
    for s in SIGNS:
        x=2028 if s>0 else -2099
        with p.group((x,1466,0),Z,17 if s>0 else -6):
            body_plate(DOVE,(x,1466,0),(1602,658,133),83,axis=X,steps=3)
            body_plate(ABS,(x+54*s,1462,0),(1470,568,62),71,axis=X,steps=3)
            body_plate(WINDOW,(x+79*s,1462,0),(1424,524,48),57,axis=X,steps=2)
            if p.near and s>0:
                for z in (-312,381):
                    pillar(p,(x+111,1218,z-163),(x+111,1329,z+240),19,OXIDE)
        nose_lamp(p,(2204,831,517*s),138,False)
        body_plate(RED,(-2203,842,651*s),(109,242,58),37,axis=X,steps=2)
    body_plate(ANTHRACITE,(2199,951,0),(603,181,29),22,axis=X,steps=2)
    if p.near:
        for i in range(4):
            body_plate("Steel.Worn",(2214,889+i*41,0),(568,13,12),3,axis=X,steps=1)
        for x in (826,1772):
            body_plate(OXIDE,(x,819,879),(8,691,9),steps=0)
    if p.near:
        for h in (724,910):
            body_plate("Hide.Porter",(21,h,-773),(1512,36,28),9,steps=1)
        body_plate("Paint.Dove",(27,546,-464),(1311,36,601),7,steps=1)
    # Offset the sliding door on its upper and lower runners.
    body_plate(ANTHRACITE,(-1313,1745,897),(1567,43,127),9,steps=1)
    body_plate(ANTHRACITE,(-1261,550,900),(1191,52,128),8,steps=1)
    road(body_plate(ochre,(-1326,867,955),(1508,681,78),36,20,steps=3))
    body_plate(DOVE,(-1326,1471,950),(1498,607,86),33,steps=2)
    body_plate(ABS,(-1326,1473,991),(1356,491,35),58,steps=2)
    body_plate(WINDOW,(-1326,1473,1002),(1319,453,29),44,steps=2)
    body_plate(COLD,(-776,1016,1004),(162,42,46),12,steps=2)
    body_plate("Metal.Dust",(51,418,778),(1459,126,409),23,steps=2)
    for x in (-879,1220):
        body_plate("Hide.Porter",(x,739,0),(511,204,1300),77,53,steps=(3,0,0))
        body_plate("Hide.Lounge",(x-186,1038,0),(185,651,1348),70,34,roll=7,steps=(3,0,0))
        body_plate(OXIDE,(x,600,0),(381,149,921),steps=0)



def p_7744f71c(p):
    """Solid prop cylinder, cast handpiece and a length of old rubber hose."""
    p.hero=(31,17)
    p.focus((32,498,48),318,33,24)
    steel="Steel.Worn"
    body=p.l(ALU,O,[(59,0),(76,5),(82,17),(83,42),(83,389),(81,412),(74,433),(62,448),
                     (41,461),(26,465),(22,475),(22,487)] if p.near else
                    [(70,0),(82,17),(83,405),(68,440),(23,472),(22,487)],
             n=(47,25,8),bands={0:CAST,1:WARM,2:WARM},crease=72)
    mottled(body,lambda x,y,z:.12+.24*cos(.08*x+.061*z)+.71*exp(-y/41),(.29,.26,.2))
    p.d(WARM,(0,494,0),27,43,n=(21,12,5))
    p.d(CAST,(0,522,0),14,44,n=(21,10,4))
    p.d(OXIDE,(0,547,0),41,15,n=(21,11,5))
    p.b(ANTHRACITE,(36,500,2),(79,34,35),9,steps=2)
    p.b(WARM,(72,502,2),(44,42,41),9,steps=2)
    if p.hi:
        for y in (26,44,390):
            p.r("Metal.Dust",(0,y,0),84,80,4.3,n=(33,16,5),bevel=0)
        p.r(steel,(0,450,0),58,46,7,n=(33,15,5),bevel=0)
        p.b("Steel.Spalled",(-16,237,81),(41,72,6),5,roll=5,steps=2)
        p.d(CAST,(78,500,22),16,26,Z,n=(14,8,4))
        p.d("Paint.Dove",(78,500,34),13,7,Z,n=(18,9,4),bevel=0)
        p.b(ABS,(76,502,37),(1.73,16,2),0,0,roll=26,steps=0)
        if p.near:
            for i in range(7):
                a=TAU*i/7
                p.d(OXIDE,(37*cos(a),547,37*sin(a)),8.1,16,n=12)
            for j in range(19):
                x=-37+j*4
                z=sqrt(82**2-x*x)
                y=p.rng.uniform(358,392)
                p.b(COLD if j%4 else PIT,(x,y,z),(p.rng.uniform(1,3.4),p.rng.uniform(5,25),5.5),
                      .51,0,roll=p.rng.uniform(-25,25),steps=1)
    tube="Hide.Tobacco"
    p.curve(tube,[(79,501,7),(242,535,33),(305,138,52),(213,75,54),
               (171,46,59),(129,116,67),(127,175,78)],10.7,n=(12,8,4),k=(39,17,5))
    with p.group((126,169,75),Z,14):
        p.l(steel,(126,164,76),[(12,-13),(13,6),(28,15),(28,44),(33,49),(32,135),
              (34,178),(32,207),(28,210)] if p.hi else [(16,-13),(32,37),(32,205)],Y,n=(29,16,4),bands={0:PIT,2:WARM,5:COLD})
        p.d(ANTHRACITE,(126,376,76),26,11,n=(25,13,5),bevel=0)
        if p.hi:
            p.d(PIT,(126,305,101),13,33,Z,n=(17,10,5))
            p.b(ANTHRACITE,(127,257,107),(15,93,18),5,steps=2)
            for y in (183,209,344,367):
                p.r(WARM,(126,y,76),35.1,26,5.4,n=(23,11,4),bevel=0)
            if p.near:
                for j in range(5):
                    p.r(WARM,(126,222+6*j,76),32.91,30,2.2,n=22,bevel=0)
    p.wire("Hide.Saddle",[(33,362,69),(51,356,99),(85,330,109),(101,321,88)],13,
            n=(11,7,4))



def p_bb5c11ba(p):
    """An open racer with a stepped planing hull and a gull-shaped wing saddle."""
    p.hero=(48,17)
    p.focus((70,2082,575),3901,44,16)
    red="Paint.Fairing"
    snow="Paint.Dove"
    copper="Paint.Ochre"
    if p.far:
        hull=[(-3660,0,981,71,96),(-910,0,683,397,384),(887,0,529,641,489),
              (2721,0,581,511,394),(3749,0,734,53,91)]
    else:
        hull=[(-3660,0,981,71,96),(-3151,0,993,155,157),(-1121,0,718,369,391),
              (-18,0,621,553,487),(826,0,529,641,519),(2204,0,527,613,476),
              (3081,0,568,421,365),(3527,0,639,203,234),(3749,0,734,53,91)]
    hull=section(p,red,hull,Z,n=(24,12,5),m=(3,2,1),power=.84)
    hull.transform(lambda x,y,z:(x,max(y,116)-116,z))
    p.slab(copper,(0,40,1007),(261,102,1967),116,steps=(3,1,0))
    for f in hull.faces:
        if all(hull.vertices[i][1]<246 for i in f.ids):f.mat=copper
    mottled(hull,lambda x,y,z:.85*exp(-y/147)+.21*cos(.004*z)+.08*sin(x*.073),(.51,.35,.19))
    if p.hi:
        for s in SIGNS:
            p.wire(copper,[(s*x,y,z) for x,y,z in [(248,552,-2055),(421,353,-833),
                  (575,267,419),(611,232,1671),(520,284,2620),(292,370,3346),(38,611,3730)]],
                  26,n=(8,5,3))
        p.s(OXIDE,(0,895,1722),(353,127,504),n=(23,13,5),m=(10,6,3))
        p.s("Glass.Sky",(0,975,2043),(347,243,273),n=(26,12,5),m=(10,5,3))
        p.b("Hide.Porter",(0,1021,1449),(487,318,146),74,41,steps=3)
    # Custom curved wing sections. The wing is carried above the boat.
    for s in SIGNS:
        if p.hi:
            wing=section(p,red,[(-42,1537,610,171,926),(705,1544,594,196,951),
               (1846,1582,525,152,901),(3266,1684,381,128,718),(4509,1801,191,88,511),
               (4994,1846,92,57,283),(5130,1849,31,16,42)],
               X,n=(22,11,5),m=(3,1,1))
            wing.transform(lambda x,y,z:(x*s,y-51*(z/1520)**2,z))
            mottled(wing,lambda x,y,z:.51+.38*sin(.0035*x)+.19*cos(.053*z),(.81,.6,.48))
            for t in SIGNS:
                p.rod(CAST,(226*s,663,588+t*424),(1193*s,1552,565+t*570),53,n=(9,5,3))
                p.rod(RED,(3050*s,1657,440+396*t),(2973*s,481,520+t*461),41,n=(10,6,3))
            for x,z in ((563,389),(1370,910)):
                p.rod(ANTHRACITE,(x*s,1577,z),(s*249,2061,z),41,n=(8,5,3),bevel=0)
            if p.near:
                p.rod(COLD,(564*s,455,911),(2934*s,1643,534),11,n=5,bevel=0)
                p.rod(COLD,(2973*s,484,66),(2331*s,1632,11),14,n=5,bevel=0)
                p.wire("Paint.Carmine",[(1800*s,1586,-304),(3201*s,1692,-362),(4374*s,1796,-371)],
                       14,n=5)
        else:
            spar(p,red,(0,1515,671),(5145*s,1849,13),1410,234)
            spar(p,CAST,(211*s,578,591),(1231*s,1591,539),105)
            spar(p,CAST,(3067*s,1681,460),(2978*s,473,519),104)
        floatbody=section(p,red,[(-379,2976*s,524,77,75),(86,2976*s,411,194,149),
                    (952,2976*s,391,209,191),(1433,2976*s,456,146,148),(1651,2976*s,568,58,67)],
                    Z,n=(15,9,4),m=(2,1,1))
        for f in floatbody.faces:
            if all(floatbody.vertices[i][1]<390 for i in f.ids):f.mat=copper
    p.slab(red,(0,961,-3130),(2932,113,1039),454,43,steps=(7,3,0))
    fin=section(p,red,[(-3660,0,1463,36,514),(-3200,0,1448,62,587),
                     (-2825,0,1359,66,517),(-2455,0,1166,58,303),(-2154,0,891,56,92)],
                   Z,n=(14,8,4),m=1,power=.53,bands={1:snow,2:"Paint.Green",3:"Paint.Green"})
    engine=section(p,red,[(-441,0,2161,126,131),(-64,0,2172,319,348),(649,0,2178,382,404),
                       (1203,0,2167,332,327),(1382,0,2166,228,235)],
                       Z,n=(24,13,5),m=(2,1,1),power=.73)
    p.b(CAST,(0,1801,541),(302,527,545),54,steps=(2,1,0))
    p.d(ANTHRACITE,(0,2166,1387),207,121,Z,n=(24,11,4))
    p.d(ALU,(0,2166,1596),114,367,Z,n=(19,11,4))
    if p.hi:
        for s in SIGNS:
            for j in range(4):
                p.rod(OXIDE,(s*287,2161,197+j*201),(s*436,2198,112+j*201),51,n=(10,5,3),bevel=0)
            with p.group((0,2166,0),Z,54 if s>0 else 234):
                section(p,"Timber.Walnut",[(2171,0,1662,62,45),(2700,37,1656,103,51),
                         (3185,73,1650,83,34),(3361,84,1647,21,18)],
                          n=(14,7,4),m=(3,1,1),bands={7:snow,8:copper})
        p.s(ALU,(0,2166,1766),(129,129,188),n=(16,9,4),m=(9,5,3))
    else:
        p.b("Timber.Walnut",(0,2166,1653),(199,2378,144),steps=0,roll=54)



def p_38026b9d(p):
    p.hero=(-29,11)
    p.focus((4,619,74),398,23,18)
    wool="Felt.Crimson"
    cuff="Felt.Cuff"
    p.slab("Stone.Ash",(0,15,0),(566,30,448),28,6,steps=(3,1,0))
    if p.hi:
        for j in range(4):
            for i in range(3):
                p.slab("Stone.Chalk" if (j+i*3)%4==1 else "Stone.Waterline",
                    ((i-1)*174+12*(-1)**j,32,(j-1.5)*109),(172,28+p.rng.uniform(-5,5),106),13,6,
                    steps=(2,1,0))
    p.d(CAST,(0,49,0),104,55,n=(21,10,5))
    p.d(OXIDE,(0,183,0),15,253,n=(14,8,4))
    body=garment(p,wool,[(227,2,2,191,127),(279,1,-2,189,125),(344,-3,0,174,109),
               (498,1,0,139,93),(617,0,1,146,99),(711,0,0,145,86),
               (763,0,-4,112,68),(783,0,-7,61,51)],
               n=(38,20,6),steps=(4,2,1),phase=.4,fold=.069)
    mottled(body,lambda x,y,z:.73*exp(-(y-227)/54)+.35*sin(x*.128+y*.053),(.49,.34,.28))
    p.d("Timber.Ebony",(0,779,-6),59,87,n=(26,12,6))
    p.d(cuff,(0,779,-6),69,46,n=(24,12,6),bevel=9)
    if p.hi:
        with surface_print(p,body,0):
            for s in SIGNS:
                for j in range(4):
                    y=427+72*j
                    x=s*(44+3*j)
                    p.d("Hide.Charred",(x,y,2),13,11,Z,n=(17,9,4),bevel=3)
                    if p.near:
                        p.d("Hide.Oxblood",(x,y,7),10,5,Z,n=13,bevel=1)
                        p.b("Wool.Garnet",(x,y,10),(9,3,3),1,roll=24,steps=1)
                p.wire(cuff,[(s*(84+j*6),335+j*10,2) for j in range(8)],6,n=(8,4,4))
            p.wire(cuff,[(14+6*sin(i*.24),236+i*17,1.6) for i in range(29)],4,n=(7,4,3))
        if p.near:
            with surface_print(p,body,0):
                for j in range(37):
                    x=-149+j*8
                    p.rod("Wool.Garnet",(x,251,0),(x+4,251,0),1.77,n=4,bevel=0)
    for s in SIGNS:
        garment(p,wool,[(369,197*s,39,49,59),(427,194*s,26,49,55),(550,177*s,10,48,61),
                    (656,156*s,7,58,63),(716,131*s,6,59,53),(744,106*s,5,43,42)],
                    n=(19,11,5),steps=(3,2,1),phase=2*s,fold=.078)
        if p.far:continue
        section(p,cuff,[(361,197*s,40,53,60),(371,198*s,39,57,65),(416,195*s,32,56,62),
                (422,195*s,32,51,60)],n=(18,9,4),m=1)
        p.d("Hide.Charred",(s*218,396,92),10,13,Z,n=(13,7,4))
        # Two rounded turn-down collar ends rolled over the front.
        cutout(p,[(s*x,y) for x,y in ((4,736),(47,784),(132,733),(87,670),(40,663))],
               cuff,100,24,.021,steps=(6,2,1)).transform(lambda x,y,z:(x,y,z-.54*(y-692)-.002*x*x))
        if p.near:
            with surface_print(p,body,0):
                p.b(wool,(s*101,379,4),(85,19,13),8,roll=55*s,steps=2)



def p_4b40c795(p):
    p.hero=(-21,15)
    p.focus((-2,34,-5),70,18,21)
    # Unmistakable prop card on a small, inclined desk clip.
    p.slab("Hide.Black",(0,1,-7),(49,2,24),3,.42)
    p.b(ANTHRACITE,(0,2.1,-.1),(42,2.7,4),.6,.35)
    p.b(COLD,(0,2.77,.81),(43,3.16,1.4),.56,.25)
    with p.group(axis=X,angle=-17):
        p.b(ABS,(0,5,-1.4),(35,8,2.6),.8)
        card=p.b("Resin.Cream",(0,29.2,.66),(85.6,53.98,.92),3.28,.13,steps=(12,5,2))
        stamp(card,"Print.Islands",(0,29.2,.66),85.6,53.98)
        if p.near:
            # Scuffed laminate edges and a bent, discoloured patch on the unprinted back.
            for i in range(26):
                x=p.rng.uniform(-37,37)
                y=p.rng.choice((54.9,3.4))
                p.b("Paint.Dove",(x,y,1.111),(p.rng.uniform(.6,3),.21,.12),0,0,
                    roll=p.rng.uniform(-22,18),steps=0)
            p.b("Paper.Aged",(19,34,.16),(29,11,.19),1,.04,roll=5)
            for j in range(3):
                p.b("Paint.Cloud",(-14,21+j*4,.124),(34-j*3,.31,.21),0,0,steps=0)



def p_6cf50bf0(p):
    from coachwork import WINDOW,CAB,DOVE,nose_lamp
    from taxitrim import checkband
    p.hero=(37,13)
    p.focus((935,677,661),2431,34,7)
    # A squat sky cab on four counter-rotating lift pods. No production badges.
    pan=section(p,ANTHRACITE,[(-2380,631,0,95,462),(-1956,535,0,256,997),(-656,508,0,253,1081),
                 (899,499,0,247,1068),(1916,511,0,213,946),(2452,604,0,93,416)],
                X,n=(19,10,5),m=(2,1,1),power=.59)
    body=section(p,CAB,[(-2371,728,0,102,511),(-2021,801,0,224,932),(-1395,828,0,291,1042),
             (0,798,0,259,1062),(1176,831,0,254,1056),(2094,775,0,180,844),(2451,674,0,77,398)],
             X,n=(28,14,8),m=(3,1,1),power=.57)
    def dent(x,y,z):
        return x,y-83*exp(-((x-1700)/289)**2-((z-470)/351)**2),z-36*exp(-((x+971)/274)**2-((y-916)/117)**2)
    facet(body.transform(dent))
    mottled(body,lambda x,y,z:.26+.32*cos(y*.028)+.549*exp(-((x+1891)/512)**2)+
                       .15*sin(x*.021+z*.0041),(.43,.29,.18))
    section(p,WINDOW,[(-1481,1013,0,63,714),(-969,1183,0,232,908),(-314,1249,0,305,889),
         (531,1193,0,229,823),(1254,988,0,75,742)],X,n=(21,11,5),m=(3,1,1),power=.55)
    p.slab(CAB,(-252,1490,0),(1751,161,1735),377,65,steps=(5,2,0))
    p.b(OXIDE,(-168,1574,0),(595,146,356),59,21,steps=(3,1,0))
    p.b("Light.Shade",(-134,1645,0),(473,122,314),46,21,steps=(4,1,0))
    for s in SIGNS:
        for x in (-1402,1374):
            c=x,0,711*s
            p.l(OXIDE,c,[(249,0),(285,38),(269,141),(318,179),(329,266),(274,364)]
                  if p.hi else [(253,0),(306,277),(241,425)],Y,n=(21,11,5),bands={1:CAST,3:WARM})
            if p.hi:
                p.r(CAST,(x,77,711*s),326,249,48,n=(14,7,5),bevel=0)
                p.d("Light.Azure",(x,7,711*s),167,23,n=(14,9,4),bevel=0)
                p.d(PIT,(x,21,711*s),93,67,n=(13,8,4),bevel=0)
                if p.near:
                    for j in range(6):
                        a=TAU*j/6
                        p.d(ANTHRACITE,(x+285*cos(a),126,711*s+285*sin(a)),28,108,n=6,bevel=0)
        if p.far:continue
        # Rolled waist panel with an enamel checker insert.
        p.b(CAB,(-104,826,s*1036),(2902,303,121),98,steps=(3,1,0))
        checkband(p,(-99,795,1094*s),2817,127,s)
        p.b(COLD,(-101,722,1091*s),(2912,27,38),10,0,steps=0)
        p.b(CAB,(-338,1234,s*872),(106,528,81),29,13,roll=9,steps=2)
        p.b(CAB,(774,1236,s*747),(112,767,152),26,roll=53,steps=1)
        p.b(CAB,(-1178,1223,s*755),(168,721,217),76,roll=-51,steps=2)
        p.b(ABS,(-75,945,s*1089),(212,39,37),14,steps=2)
        p.b(CAST,(-1580,509,s*991),(716,227,128),66,steps=2)
        p.d(RED,(-2258,777,s*626),102,205,X,n=(16,8,4))
        for i in range(2):
            nose_lamp(p,(2417-i*101,614,s*(247+i*205)),97,True)
        if p.near:
            for k in range(6):
                p.b(ALU,(-1844+k*104,514,s*1057),(34,171,27),6,0,roll=18,steps=1)
            for j in range(13):
                x=-1184+177*j
                p.b("Metal.Dust" if j%3 else WARM,(x,685+p.rng.uniform(-9,9),s*1082),
                     (p.rng.uniform(26,158),p.rng.uniform(4,17),33),0,0,roll=p.rng.uniform(-6,9),steps=0)
    if p.hi:
        p.b(CAST,(2335,463,0),(798,93,108),22,axis=X,steps=2)
        for s in SIGNS:
            p.d(ANTHRACITE,(-2283,523,s*334),174,361,X,n=(21,11,4))
            p.r(WARM,(-2461,523,s*334),166,121,62,X,n=(14,9,4),bevel=0)
            p.d("Light.Carmine",(-2456,523,s*334),117,44,X,n=(21,12,4),bevel=0)
        if p.near:
            with p.group(shift=(0,0,159)):
                imprint(p,(-131,1654,0),"TAXI",79,OXIDE,axis=Z,angle=0,thick=.16,pitch=.92)



def p_a192ae30(p):
    p.hero=(32,18)
    p.focus((166,831,312),1469,29,14)
    metal="Gold.Ring"
    nut="Timber.Walnut"
    vel="Felt.Velvet"
    disk="Veneer.Nut"
    p.slab(nut,(0,126,0),(881,117,1930),377,41,steps=(7,2,0))
    p.slab(vel,(0,195,0),(738,66,1647),289,21,steps=(5,1,0))
    for s in SIGNS:
        x=311*s
        p.slab(GILT,(x,41,0),(96,82,1512),42,16,steps=(4,1,0))
        if p.hi:
            p.curve(metal,[(x,38,629),(x,33,1083),(x,363,986),(x,252,746)],
                     29,n=(8,5,3),k=(18,9,4))
            p.curve(metal,[(x,621,-343),(450*s,603,636),(481*s,526,846),(x,139,716)],
                     21,n=(10,6,4),k=(24,13,5))
            p.rod(GILT,(x,137,-609),(x,738,-585),27,n=(12,6,4))
            p.d(nut,(x,713,-590),111,119,X,n=(17,8,4))
            p.rod(GILT,(x,143,134),(377*s,613,166),22,n=(9,5,3),bevel=0)
        else:
            spar(p,GILT,(x,115,-568),(x,723,-568),99)
    # Large flywheel on a hollow, rolled rim. Counterweight on the reverse.
    p.d(nut,(0,931,-764),739 if p.hi else 759,98,Z,n=(41,23,9))
    p.d(metal,(0,931,-723),705,48,Z,n=(43,21,8),bevel=0)
    p.d(CAST,(0,931,-683),176,347,Z,n=(25,10,5))
    if p.hi:
        p.t(GILT,(0,931,-758),736,33,Z,n=(39,21,8),m=(7,4,3))
        for i in range(p.q(36,12,6)):
            a=i*TAU/p.q(36,12,6)
            r=421 if i%3==0 else 629
            q=(r*cos(a),931+r*sin(a),-704)
            p.b(nut if i%3 else GILT,q,((687-r)*2,18 if i%3 else 23,26),
                0,0,roll=a*180/pi,steps=0)
            if p.near and i%3==0:
                p.d(WARM,(557*cos(a),931+557*sin(a),-696),24,21,Z,n=11,bevel=0)
        if p.near:
            p.d(GILT,(0,931,-821),262,55,Z,n=23,bevel=0)
            p.d(OXIDE,(0,931,-847),126,39,Z,n=18)
            for s in SIGNS:
                p.b(CAST,(234*s,931+234*s,-813),(717,88,33),21,roll=45,steps=2)
    p.b(nut,(0,306,-223),(568,216,653),60,steps=2)
    p.slab(vel,(0,462,-224),(621,151,643),96,57,steps=(5,2,0))
    with p.group(axis=X,angle=-12,shift=(0,769,-505)):
        p.b(nut,(0,0,-48),(628,723,146),122,36,steps=(6,2,0))
        if p.far:p.b(vel,(0,0,13),(566,721,142),steps=0)
        else:
            def tuck(u,v):
                x,y=(u-.5)*561,(v-.5)*684
                pit=sum(exp(-((x-a)/34)**2-((y-b)/41)**2) for a in (-138,0,138) for b in (-170,0,170))
                return x,y,71+45*sin(u*pi)*sin(v*pi)-39*pit
            pad=p.skin(vel,tuck,(23,9,3),(17,7,3),98,edge="Cloth.Wine")
            if p.near:
                with surface_print(p,pad,0):
                    for x in (-138,0,138):
                        for y in (-170,0,170):p.d(metal,(x,y,0),12,14,Z,n=9,bevel=0)
    if p.hi:
        for s in SIGNS:
            p.b(nut,(s*308,543,-251),(85,296,552),38,steps=2)
            p.b(vel,(s*313,683,-246),(109,123,568),52,steps=2)
    p.d(nut,(0,687,402),102,864,X,n=(22,11,5))
    for s in SIGNS:
        p.rod(GILT,(s*342,148,345),(s*342,696,415),24,n=(10,6,4),bevel=0)
        if p.hi:
            for j in range(2):
                p.d(metal,(s*(274+j*132),687,402),117,36,X,n=(17,8,4),bevel=0)
    p.rod(metal,(72,745,428),(185,981,356),25,n=(13,7,4))
    if p.near:p.s("Light.Parchment",(184,979,359),(27,26,27),n=12,m=6)
    p.s("Crystal.Pressed",(184,979,359),(83,83,83),n=(12,8,4),m=(8,5,3)).crease=12



def p_b9e71235(p):
    p.hero=(57,13)
    p.focus((7895,2528,891),6139,56,12)
    red="Paint.Fairing"
    yellow="Paint.Cab"
    soot="Alloy.Cinder"
    def press(mat,c,size,angle=0):
        return p.b(mat,c,size,0,0,roll=angle,steps=0)
    # Long frame, six axles per two powered bogies and a recessed centre tank.
    press(ANTHRACITE,(0,1272,0),(21114,419,3134))
    rail=press(red,(0,1519,0),(20788,204,3200))
    mottled(rail,lambda x,y,z:.21+.73*(y<1500),(.21,.18,.13))
    p.b(soot,(0,788,0),(6859,1339,2251),365,steps=(3,1,0))
    box=p.b(red,(-3130,2875,0),(13180,2598,2291),114,52,steps=(3,1,0))
    mottled(box,lambda x,y,z:.72*(y<2211)+.69*exp(-((x+9145)/1264)**2),(.39,.22,.22))
    p.b(red,(5271,2921,0),(4049,2863,3139),295,96,steps=(4,1,0))
    p.b(red,(8102,2301,0),(2210,1587,2712),207,94,steps=(4,1,0))
    p.b(red,(9970,1296,0),(594,1338,2550),65,steps=(3,0,0))
    p.b(soot,(10137,786,0),(489,1320,2785),57,steps=(2,0,0))
    p.b(soot,(5572,4388,0),(3981,231,3291),69,steps=(2,0,0))
    p.b("Glass.Scout",(7329,3766,0),(376,959,2533),74,roll=13,steps=(2,0,0))
    for s in SIGNS:
        press(CAST,(6766*s,782,0),(5885,679,2356))
        for j in range(3):
            x=s*(4741+1971*j)
            if p.far:
                p.b(soot,(x,493,0),(1016,986,2322),steps=0)
                continue
            wheel=p.d(CAST,(x,492,0),528,2312,Z,n=(19,11,4),bevel=0)
            wheel.transform(lambda x,y,z:(x,max(y,0),z))
            for t in SIGNS:
                p.d(soot,(x,538,1250*t),396,359,Z,n=(16,8,4),bevel=0)
                if p.near:
                    p.d(WARM,(x,529,t*1437),191,124,Z,n=11,bevel=0)
                    press(CAST,(x,804,t*1399),(775,301,111))
        if p.far:
            press("Glass.Scout",(5632,3743,s*1541),(2363,917,121))
            continue
        press(soot,(s*6743,813,1304),(5552,283,214))
        press(soot,(s*6743,813,-1304),(5552,283,214))
        for j in range(2):
            p.b("Glass.Scout",(5157+j*1284,3726,1557*s),(1111,833,132),74,steps=2)
        press(yellow,(2461,2842,s*1150),(1231,2716,56),32)
        press(yellow,(-4241,2612,s*1149),(10632,285,64))
        press(yellow,(8170,2382,s*1348),(2109,332,63))
        press(yellow,(4961,1640,s*1581),(2433,114,114))
        imprint(p,(5686,2668,1572*s),"777",710,OXIDE,axis=(0,0,s),angle=0,thick=.17,pitch=.85)
        p.b(OXIDE,(7511,4135,s*891),(971,339,179),30,axis=X,steps=1)
        if p.near:
            imprint(p,(7601,4124,891*s),"777",246,"Light.Ivory",axis=X,angle=0,thick=.15,pitch=1.05)
        p.b(CAST,(-7976,3495,s*1148),(2967,891,44),37,steps=1)
        if p.near:
            for j in range(10):
                press(ANTHRACITE,(-7983,3129+j*79,s*1178),(2853,42,56))
            for j in range(7):
                x=-5709+1068*j
                press("Paint.Carmine",(x,2924,s*1151),(15,2116,23))
                for h in range(3):
                    press(soot,(x+416,3271+h*97,s*1159),(611,43,44))
            for x in range(-9455,3395,1300):
                spar(p,CAST,(x,1485,1521*s),(x,2519,1521*s),39)
            spar(p,CAST,(-9666,2509,1521*s),(3221,2509,1521*s),45)
            p.wire("Paint.Dove",[(7351,1573,1521*s),(7934,2352,1521*s),
                 (9187,2352,1521*s),(10243,1748,1542*s),(10243,1467,1445*s)],48,n=6)
            for h in range(4):
                press(CAST,(9631+167*h,1424-261*h,1347*s),(471,93,522))
        for j in range(3):
            p.b(yellow,(10377,722,(211+398*j)*s),(192,1012,67),0,0,roll=-22*s,axis=X,steps=0)
        p.d("Light.Shade",(9228,2355,652*s),157,177,X,n=(16,9,4),bevel=0)
    if p.hi:
        press(CAST,(10547,1092,0),(748,344,376))
        press(CAST,(10894,1151,0),(358,451,648))
        press(soot,(7573,3636,0),(165,1033,106),11)
        for i in range(3):
            p.d(soot,(-1843-1829*i,4229,0),847,158,n=(21,10,5),bevel=0)
            if p.near:
                p.r(CAST,(-1843-1829*i,4306,0),786,683,54,n=18,bevel=0)
                p.d(PIT,(-1843-1829*i,4307,0),277,71,n=11,bevel=0)
        p.b(soot,(-8179,4194,0),(3305,507,2699),114,steps=2)



def p_6018c751(p):
    p.hero=(27,14)
    p.focus((0,221,47),231,21,13)
    iron="Cast.Sand"
    hide="Hide.Tobacco"
    p.slab("Steel.Spalled",(0,8,-23),(202,16,144),21,4,steps=(4,1,0))
    with p.group(axis=X,angle=-9,shift=(0,210,19)):
        # Oil-darkened hide sleeve over a steel ring. Links occupy the worn crown.
        rim=p.t(hide,(0,0,0),193,18,Z,n=(57,39,15),m=(10,6,4))
        mottled(rim,lambda x,y,z:.49+.46*sin(.082*y)+.34*sin(x*.012),(.42,.33,.25))
        p.d(PIT,(0,0,-19),61,103,Z,n=(33,13,5))
        for a in (0,180,270):
            with p.group(axis=Z,angle=a):
                p.b(CAST,(99,0,-3),(201,46,23),19,6,steps=(3,1,0))
                if p.near:
                    p.b(OXIDE,(119,0,9),(84,29,5),11,steps=2)
                    for x in (87,147):
                        p.d("Steel.Rust",(x,0,14),7,11,Z,n=8,bevel=0)
        skull=section(p,iron,[(-54,0,52,37,23),(-28,0,46,42,35),(-13,0,42,62,41),
                (12,0,44,57,40),(44,0,40,69,43),(73,0,37,47,33),(81,0,36,16,22)],
                n=(36,19,6),m=(3,2,1),power=.83)
        def sockets(x,y,z):
            r=sum(exp(-((x-30*s)/16)**2-((y-14)/15)**2) for s in SIGNS)
            return x,y,z-26*r*max(0,min(1,(z-50)/18))
        facet(skull.transform(sockets))
        mottled(skull,lambda x,y,z:.57+.35*cos(y*.24)+.18*sin(x*.53),(.53,.55,.52))
        if p.hi:
            for s in SIGNS:
                p.s(COAL,(s*30,13,67),(21,19,8),n=(22,10,5),m=(9,5,3))
                p.wire(iron,[(s*6,24,79),(s*28,34,78),(s*48,37,69),(s*55,15,60)],
                       [6,8,7,4],n=(10,6,3))
            p.cut(COAL,[(1,6),(-12,-21),(11,-21)],11,81)
            p.b(OXIDE,(0,-49,62),(73,42,27),12,steps=2)
            for j in range(7):
                x=(j-3)*10
                p.b(iron,(x,-48-3*cos(j),76-.012*x*x),(8.21,27-abs(x)*.21,17),3,steps=(2,0,0))
            for i in range(p.q(18,10,6)):
                a=.174+i*2.794/p.q(17,9,5)
                with p.group(axis=Z,angle=a*180/pi):
                    with p.group(center=(192,0,18),axis=Y,angle=44 if i%2 else -32):
                        q=p.t("Steel.Rust" if i%3==1 else PIT,(192,0,18),10.3,4.35,Z,
                              n=(12,8,4),m=(5,3,3))
                        q.transform(lambda x,y,z:(x,y*(1.89 if p.near else 2.57),z))
            if p.near:
                for t in SIGNS:
                    # Flattened leather lacing winds around the two grips.
                    for i in range(10):
                        a=(.11+.066*i)*-1
                        with p.group(axis=Z,angle=a*180/pi if t>0 else 180-a*180/pi):
                            p.t("Hide.Pullup",(193,0,0),17.74,2.71,unit((t*.21,1,.07)),n=11,m=4)
        else:
            p.b(iron,(0,-54,60),(81,28,48),steps=0)



def p_70f78da6(p):
    p.hero=(28,3)
    p.focus((16,1667,217),1142,21,11)
    dark="Fur.Coffee"
    warm="Fur.Russet"
    fur=[]
    p.slab("Timber.Ebony",(0,19,1),(974,38,772),108,11,steps=(5,1,0))
    for s in SIGNS:
        section(p,dark,[(33,s*231,42,192,237),(438,s*203,18,209,208),
                (935,s*162,0,207,194)],n=(17,11,6),m=(2,1,1))
        garment(p,warm,[(679,s*509,33,140,147),(1090,s*459,13,154,163),
                        (1494,s*351,-26,114,141),(1554,s*304,-25,76,86)],
                        n=(17,10,6),steps=(2,1,1),fold=.069,phase=s)
        for y in (413,741,994):
            fur.append((y,s*203,28,213,223,18))
        for y in (1016,1375):
            fur.append((y,s*458,26,166,151,16))
    garment(p,dark,[(612,0,21,349,263),(876,0,0,413,289),(1287,0,0,371,241),
            (1487,0,0,394,265),(1634,-8,10,226,199),(2194,-8,12,248,208),
            (2640,5,1,271,237),(2772,0,0,245,207),(2800,0,0,99,87)],
            n=(24,16,8),steps=(3,1,1),fold=.053)
    fur.extend([(1118,0,2,419,282,41),(1497,-2,9,393,261,45),(1657,0,2,255,212,30),
                (2054,-6,12,246,214,37),(2451,-7,13,249,236,38),(2758,0,0,263,239,42)])
    if p.far:
        for s in SIGNS:
            p.b(dark,(s*473,931,14),(371,767,355),steps=0,roll=s*-13)
        return
    if p.near:
        for i in range(73):
            a=i*2.3999
            u,v=cos(a),sin(a)
            if i<40:
                x=0
                c=(147*u,2764,135*v)
                d=(286*u,2718+32*sin(i),243*v)
                tip=(323*u,2114+178*sin(i*8),291*v)
            else:
                x=321 if i%2 else -321
                c=(x+32*u,1502,51*v)
                d=(x+202*u,1422+41*sin(i),191*v)
                tip=(1.41*x+232*u,992+127*sin(i*5),234*v)
            tuft=lock_of_fur(p,dark if i%3 else warm,c,d,tip,21+9*sin(i*3),3)
            tuft.crease=113
    # Tufts track the lengthwise grain of each coat of hide, parting at the sleeves.
    for y,x,z,w,d,count in fur:
        n=count if p.near else (count+2)//3
        for j in range(n):
            a=(j+p.rng.random()*.51)*TAU/n
            dx,dz=cos(a),sin(a)
            r=p.rng.uniform(39,102)
            h=p.rng.uniform(435,710)
            top=y-p.rng.uniform(-9,152)
            bottom=max(29+p.rng.uniform(0,28),top-h)
            end=x+(w+r)*dx+p.rng.uniform(-41,39)
            root=((x*.87 if y==1375 else x)+w*.44*dx,top,z+d*.41*dz)
            shoulder=(x+dx*(w+34),top-.211*(top-bottom),z+dz*(d+37))
            tip=(end,bottom,z+dz*(d+r)+p.rng.uniform(-12,12))
            strand=p.rng.choice((warm,warm,warm,dark,dark,dark,"Fur.Sable"))
            hair=lock_of_fur(p,strand,root,shoulder,tip,p.rng.uniform(12,35)*(1 if p.near else 1.6),3)
            hair.crease=112
            for f in hair.faces:
                f.uv=tuple(((hair.vertices[i][0]*dz-hair.vertices[i][2]*dx)*.035,
                       hair.vertices[i][1]*.0007) for i in f.ids)



def p_eb2c8093(p):
    p.hero=(31,28)
    p.focus((48,95,62),312,15,33)
    rug=p.slab("Cloth.Wine",(0,5,0),(434 if p.hi else 469,10,361),14,2,steps=(6,2,0))
    stamp(rug,"Carpet.Madder",(0,5,0),434,361,Y,turn=True)
    if p.hi:
        for s in SIGNS:
            n=p.q(30,15,0)
            for j in range(n):
                z=((j+.54)/n-.5)*339
                p.wire("Cloth.Flax",[(213*s,6,z),(223*s,5,z-1),
                       (p.rng.uniform(230,237)*s,4,z+p.rng.uniform(-3,6))],
                       [4,3.6,1.76],n=(5,3,3))
    # Reserve three round sockets in a latitude mesh and continue them into the ball.
    c=(-63,114,-34)
    n,m=p.q(44,25,12),p.q(24,14,6)
    ball=Part("finger grip","Enamel.Lane",65)
    holes=[(n//2+i,round(.52*m)+j) for i,j in ((-2,2),(2,2),(0,-2))] if p.hi else []
    def normal(i,j):
        a=(i-n//2)*TAU/n
        b=(j/m-.5)*pi
        return rotate((cos(b)*sin(a),sin(b),cos(b)*cos(a)),X,-.67)
    def vertex(u,r):
        x,y,z=add(c,mul(u,r))
        return ball.vertex((x,max(9.2,y),z))
    index={}
    def node(i,j):
        key=(i%n if j not in (0,m) else 0,j)
        if key not in index:index[key]=vertex(normal(*key),108)
        return index[key]
    for i in range(n):
        for j in range(m):
            if any(i<=a<=i+1 and j<=b<=j+1 for a,b in holes):continue
            row=(node(i,j),node(i+1,j),node(i+1,j+1),node(i,j+1))
            ball.face(tuple(dict.fromkeys(row)))
    for i,j in holes:
        ring=[(i-1,j-1),(i,j-1),(i+1,j-1),(i+1,j),(i+1,j+1),(i,j+1),(i-1,j+1),(i-1,j)]
        outer=[node(*k) for k in ring]
        u=normal(i,j)
        for d,r,mat in [(107,11.7,"Resin.Smoke"),(104,10.7,ABS),(69,10,COAL)]:
            pts=[]
            for k in ring:
                a=normal(*k)
                pts.append(vertex(add(u,mul(unit(sub(a,mul(u,dot(a,u)))),r/d)),d))
            stitch(ball,outer,pts,mat)
            outer=pts
        ball.face(outer,COAL)
    p.put(facet(ball))
    if p.near:
        with surface_print(p,ball,0):
            for i in range(32):
                x=p.rng.uniform(-124,-13)
                y=p.rng.uniform(59,148)
                p.b("Resin.Smoke",(x,y,-.13),(p.rng.uniform(3,17),.71,.53),0,0,
                     roll=p.rng.uniform(-55,12),steps=0)
    g=(101,9,68)
    profile=[(34,0),(40,2),(41,5),(44,99),(43,101),(40,101),(39,98),(37,17),(32,13)]
    p.l("Crystal.Pressed",g,profile if p.hi else [(38,0),(43,101)],Y,n=(43,19,7))
    if p.far:return
    liquid=p.l("Liquid.Malt",g,[(36.5,12),(37.77,22),(38,45),(38.7,51),
                    (39,67),(39.6,79),(35,82),(25,81),(12,82)],Y,n=(33,16,6),
               bands={2:"Organic.Cocoa",3:"Organic.Sponge",4:"Organic.Milk",5:"Organic.Milk",
                      6:"Organic.Milk",7:"Organic.Milk"})
    liquid.faces[-1].mat="Organic.Milk"
    facet(star_caps(liquid).transform(lambda x,y,z:(x,y+(2.6*sin(x*.124+z*.061)+2.2*cos(x*.211))*
                                     (1 if 42<y<86 else 0),z)))
    for x,z,a in [(81,61,13),(119,56,-21),(111,83,-12)]:
        p.b("Ice.Clear",(x,88,z),(24,23,25),5,4,roll=a,steps=(3,1,0))
    if p.near:
        for j in range(17):
            a=p.rng.uniform(0,TAU)
            y=p.rng.uniform(31,99)
            p.s("Glass.Cornea",(101+42*cos(a),y,68+42*sin(a)),(1.81,2.8,1.82),n=7,m=4)



def p_abfcdfbb(p):
    from batches.b04 import p_abfcdfbb as broom
    p.hero=(23,20)
    p.focus((188,204,42),596,-22,15)
    old=Kit(min(2,p.lod+1),p.seed)
    broom(old)
    with p.group((-699,26,0),Z,16):
        for a in old.parts:p.put(a)
        if p.hi:
            for i in range(p.q(47,27,8)):
                a=2.4*i
                c,s=cos(a),sin(a)
                reach=p.rng.uniform(81,112)
                path=[(-311,81+32*c,32*s),(-461,84+53*c,76*s),(-586,80+79*c,81*s),
                      (-p.rng.uniform(672,813),84+reach*.67*c,reach*s)]
                p.curve(("Hair.Flax","Cane.Straw","Timber.Rail","Timber.Salt")[i%4],
                        path,(5.6,1.25),n=(4,4,4),k=(5,4,3))
    for part in p.parts:
        part.transform(lambda x,y,z:(x,max(0,y),z))
    red="Paint.Fairing"
    bow="Felt.Crimson"
    radio=p.b(red,(241,78,4),(223,156,89),20,13,steps=(6,3,0))
    mottled(radio,lambda x,y,z:.11+.63*exp(-y/37)+.22*sin(x*.079),(.54,.46,.28))
    if p.far:
        spar(p,"Hide.Saddle",(241,136,3),(243,328,3),16)
        for s in SIGNS:p.b(bow,(-90+s*77,238,36),(165,104,61),steps=0,roll=27*s)
        return
    p.wire("Hide.Saddle",[(148,146,0),(216,308,-22),(227,342,-12),(248,343,9),
                  (261,298,18),(331,146,3)],8,n=(9,6,4))
    p.b("Enamel.Cinder",(239,125,48),(186,24,9),7,steps=2)
    p.d("Cloth.Grille",(194,61,49),46,9,Z,n=(24,12,4))
    for x in (274,319):
        p.d("Enamel.Carbon",(x,43,49),17,27,Z,n=(13,8,4))
        if p.near:p.d(ALU,(x,44,62),11,6,Z,n=13,bevel=0)
    if p.near:
        for j in range(9):
            y=61+9*(j-4)
            w=2*sqrt(46**2-(y-61)**2)
            p.b(red,(194,y,53),(w,4.8,6),1,steps=1)
        for j in range(19):
            p.b("Light.Parchment",(161+j*8,124,52),(2,13 if j%4==0 else 7,3),steps=0)
        p.b("Paint.Marker",(214,126,54),(5,21,6),steps=0)
        p.b(RED,(239,76,-41),(139,73,17),6,steps=2)
        p.rod(COLD,(326,151,5),(371,238,8),5,n=9,bevel=0)
    # A cloth bow tied to the shaft, with turned loops and soft tails.
    with p.group(shift=(-84,241,14),axis=Z,angle=13):
        p.b(bow,(0,0,9),(61,63,56),21,steps=(3,1,0))
        for s in SIGNS:
            def lobe(u,v):
                a=.39+v*(TAU-.78)
                x=14+65*(1-cos(a))
                return s*(x+8*sin(4*u)),.27*x+(u-.5)*(42+x*.57),25+26*sin(a)+6*sin(u*7+a)
            p.skin(bow,lobe,(15,9,3),(6,4,2),3.1,edge="Felt.Cuff")
            def ribbon(u,v):
                return s*(17+67*v+(u-.5)*(38+21*v)+16*sin(v*6)),1-154*v+11*u,24+14*sin(8*v+u)
            p.skin(bow,ribbon,(10,7,3),(5,4,2),3.25,edge="Felt.Cuff")



def p_c7bc7cf7(p):
    from batches.b04 import p_c7bc7cf7 as sugar
    p.hero=(-25,25)
    p.focus((3,9,-3),52,22,23)
    red="Paint.Fairing"
    # Tilt the padded needle card on a low fabric-covered wedge.
    p.cut("Cloth.Indigo",[(-21,0),(21,0),(21,14),(-21,1.4)],67,0,axis=X)
    first=len(p.parts)
    p.slab("Cloth.Denim",(0,.85,0),(69,1.7,44),2.7,.51,steps=(4,2,0))
    if p.near:
        for z in (-20,20):
            for j in range(14):
                x=-31+4.6*j
                p.rod("Cloth.Flax",(x,1.68,z),(x+3,1.71,z+.15),.18,n=5,bevel=0)
    with p.group(shift=(-22,1.57,-6),axis=Y,angle=-17):
        if p.far:p.b("Mineral.Sugar",(0,7.25,0),(15.5,14.6,15.5),steps=0)
        else:
            block=Kit(p.lod+1,p.seed)
            sugar(block)
            for q in block.parts:p.put(q)
    # The pressed handles are handed pieces, pivoting on one visible pin.
    with p.group(shift=(8.1,5.22,-3),axis=Y,angle=12),p.group(axis=X,angle=-90):
        for s in SIGNS:
            if p.far:
                p.b(red,(2,2.4*s,0),(41,4,7.6),steps=0,roll=8*s)
                continue
            path=[(-17.6,.4),(-15.9,4.94),(-11,7.94),(-4,6.92),(1.18,3.5),
                    (21,7.91),(22.4,5.13),(3,0),(0,-2.7),(-3.9,1.28),(-10.9,5.52),(-15.4,.09)]
            jaw=cutout(p,[(x,s*y) for x,y in path],red,s*1.46,4.44,.026,(4,2,1))
            if p.near:
                for i in range(6):
                    p.b("Enamel.Taillight",(9+i*1.89,(5.3+i*.42)*s,1.46*s),(.67,.98,4.14),.14,
                       roll=11*s,steps=1)
        p.d(ALU,(0,0,0),1.73,8.71,Z,n=(22,12,4))
        if p.hi:
            p.d(WARM,(0,0,4.1),2.39,1.22,Z,n=(18,9,4))
            p.wire("Steel.Worn",[(3,.37,-.21),(9,2.42,-.21),(13,3.91,.03)],.49,n=(8,6,3))
            if p.near:
                p.wire(COLD,[(3.63*cos(j*.25),3.63*sin(j*.25),.15+j*.064) for j in range(53)],.39,n=6)
    with p.group(shift=(1,4.52,13),axis=Y,angle=-11):
        p.l(COLD,O,[(.068,-26),(.456,-20),(.602,-14),(.673,17),(.91,19.32)] if p.hi else
                    [(.1,-26),(.69,18)],X,n=(21,10,4),bands={0:ALU})
        p.s("Paint.Cab",(20,0,0),(3.14,3.09,3.13),n=(26,14,6),m=(13,7,3))
        p.d(GILT,(15,0,0),3.22,1.34,X,n=(19,10,5))
        if p.hi:
            p.d("Hide.Saddle",(10.8,0,0),1.17,7.6,X,n=(16,10,4))
            p.wire("Wax.Thread",[(7+.071*j,1.19*cos(j*.51),1.19*sin(j*.51)) for j in range(104)]
                  if p.near else [(7,1,0),(14,1,0)],.21,n=(5,4,3))
    for part in p.parts[first:]:
        part.transform(lambda x,y,z:add((0,7.35,0),rotate((x,y,z),X,.291)))



def p_8e5016a8(p):
    p.hero=(24,17)
    p.focus((21604,43481,1191),17732,42,5)
    rib=OXIDE
    c=0,34102,0
    cabin="Timber.Walnut"
    window="Glass.Scout"
    n=15
    def point_at(j,r,z):return r*sin(TAU*j/n),34102+r*cos(TAU*j/n),z
    p.slab("Stone.Waterline",(0,392,0),(36319,784,17186),2196,steps=(4,1,0))
    p.d(CAST,c,2093,14792,Z,n=(19,11,4),bevel=0)
    for s in SIGNS:
        for t in SIGNS:
            lo=(14965*s,665,7000*t)
            hi=(424*s,33945,5102*t)
            spar(p,CAST,lo,hi,902)
            if p.hi:
                lo2=(12440*s,661,6812*t)
                spar(p,rib,lo2,hi,466)
                p.b(OXIDE,(13832*s,1410,6890*t),(4212,1957,1855),76,steps=0)
                if p.near:
                    for i in range(6):
                        spar(p,PIT,mix(lo,hi,i/7),mix(lo2,hi,(i+.5)/7),158)
                        spar(p,CAST,mix(lo2,hi,(i+.5)/7),mix(lo,hi,(i+1)/7),143)
    if p.far:
        p.r(rib,c,29181,27449,4252,Z,n=n,bevel=0,start=0)
    else:
        for s in SIGNS:
            p.r(rib,(0,34102,2094*s),29166,28449,419,Z,n=30,bevel=0)
            if p.near:p.r(CAST,(0,34102,2094*s),26701,26363,353,Z,n=30,bevel=0)
    for i in range(n):
        if p.hi or i%3==0:
            spar(p,CAST,c,point_at(i,28696,0),239 if p.hi else 579)
        x,y,z=point_at(i,28827,0)
        if p.far:
            if i%2:
                p.b(cabin,(x,y-1107,0),(3118,2661,4217),steps=0)
            continue
        p.d(WARM,(x,y,0),273,5076,Z,n=(7,4,3),bevel=0)
        p.b(cabin,(x,y-1976,0),(2877,1584,3956),steps=0)
        p.b(window,(x,y-884,0),(2673,1076,3881),steps=0)
        p.b(CAST,(x,y-156,0),(3138,471,4399),steps=0)
        if p.near:
            for s in SIGNS:
                for j in (-1,1):
                    spar(p,cabin,(x+j*1191,y-1432,1943*s),(x+j*1191,y-164,1943*s),191)
                spar(p,OXIDE,point_at(i,28869,s*2075),point_at(i+.5,26544,s*2075),152)
                spar(p,OXIDE,point_at(i+.5,26544,s*2075),point_at(i+1,28869,s*2075),152)
                spar(p,rib,(0,34102,s*3337),point_at(i+.53,28792,s*2071),119)
            p.b("Timber.Coach",(x,y-2121,1978),(2024,296,116),steps=0)



def p_f97d5467(p):
    p.hero=(-23,16)
    p.focus((-18,69,34),136,-11,25)
    wood="Timber.Birch"
    tin="Alloy.Tin"
    p.slab("Timber.Ebony",(0,4,0),(236,8,156),14,1.6)
    with p.group(axis=X,angle=-8,shift=(34,7,-29)):
        screen=p.b("Cloth.Linen",(0,93,-1),(129,167,3),1.2,0,steps=(2,1,0))
        stamp(screen,"Print.Screen",(0,93,-1),129,167,area=(.505,.001,.998,.999))
        for s in SIGNS:
            p.b(wood,(65*s,94,0),(15,184,15),2,steps=(3,1,0))
            p.b("Timber.Ash",(0,94+84*s,0),(119,15,15),2,steps=(3,1,0))
            if p.near:
                for i in range(5):
                    p.b(WARM,(s*61,31+32*i,-7.7),(3,8,1.41),.5,steps=2)
                for t in SIGNS:
                    p.d(OXIDE,(s*65,94+83*t,7.1),2.5,3,Z,n=9,bevel=.3)
                for j in range(8):
                    x=p.rng.uniform(-54,54)
                    p.b("Paint.Fairing",(x,177+4*sin(j),7.4),(p.rng.uniform(1,12),p.rng.uniform(1,4),1.32),
                          .4,roll=p.rng.uniform(-32,31),steps=1)
        p.b("Paint.Carmine",(0,4,0),(147,11,22),3,steps=(3,1,0))
    for s in SIGNS:
        x=34+53*s
        p.b("Timber.Turned",(x,8.5,-26),(27,9,68),3,steps=(3,1,0))
    c=(-51,7.7,22)
    n=p.q(52,28,8)
    p.d(tin,add(c,(0,55,0)),36.5,110,n=n,bevel=2)
    for h in (2,108):
        p.r("Steel.Worn",add(c,(0,h,0)),38.4,34.5,4.22,n=n,bevel=.83)
    if p.hi:
        for i in range(3):
            p.t(WARM,add(c,(0,110.07,0)),19.7+i*5.11,.83,n=(36,17,8),m=(6,4,3))
    # A one-piece, turned paper label with the front and back printed alike.
    wrap=p.l("Paper.Ivory",c,[(36.32,6),(37.1,6),(37.1,104.3),(36.32,104.3)],
             Y,n=n,start=-pi/2,loop=True,bands={1:"Print.Soup"})
    for j,f in enumerate(wrap.faces[n:2*n]):
        a=.004+.491*(j%(n//2))/(n//2)
        b=a+.491/(n//2)
        f.uv=((a,.995),(b,.995),(b,.005),(a,.005))
    if p.near:
        for j in range(11):
            p.b("Paper.Fuzz",(-13.97,18+7*j,22),(.39,p.rng.uniform(1.1,5),.5),.07,steps=1)
        for j in range(8):
            p.s("Paint.Fairing",(21+j*9,8,11+4*sin(j)),(2.1+j%2,.31,1.73),n=9,m=4)

