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
    p.d("Timber.Walnut",(0,10,-13),103,20,n=(36,17,7))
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
    n,m=p.q(32,16,6),p.q(21,13,6)
    rings=[]
    for k in range(m+1):
        t=k/m
        x,y,z=center(t)
        ring=[]
        for i in range(n):
            a=TAU*i/n
            r=radius(t)*(1+.023*sin(5*a+2*k)+.049*sin(7*a+9*t))
            ring.append((x+r*cos(a),y+(0 if k in (0,m) else 4*sin(a*5+t*3)),z+.75*r*sin(a)))
        rings.append(ring)
    body=p.loft(russet,rings,bands={i:cream for i in range(round(.18*m))},caps=(cream,umber))
    facet(mottled(star_caps(body),lambda x,y,z:.42-.38*sin(.037*x+.03*z)+.16*sin(.15*x+y*.007),(.72,.37,.27)))
    if p.far:return
    for i in range(p.q(218,46,0)):
        t=p.rng.uniform(.079,1)
        a=i*2.39
        x,y,z=center(t)
        r=radius(t)
        along=(cos(a),0,.77*sin(a))
        c=(x,y,z)
        a1=add(c,mul(along,r*.76))
        shoulder=add(add(c,(0,-11,1)),mul(along,r*1.021))
        point=add(add(c,(p.rng.uniform(-9,4),-p.rng.uniform(29,60),-1)),
                  mul(along,r+p.rng.uniform(4,18)))
        mat=cream if t<.235+sin(7*a)*.032 else (umber if (i%5 in (1,3) or sin(a)<-.24) else russet)
        lock_of_fur(p,mat,a1,shoulder,point,p.rng.uniform(3.4,8.81),p.q(4,3,3))
    if p.near:
        for i in range(37):
            a=i*2.4
            x,z=cos(a),sin(a)
            lock_of_fur(p,umber if i%4==1 else russet,(-6+35*x,462,59+31*z),
                        (-7+53*x,454,59+45*z),(61*x-9,421+p.rng.uniform(0,18),60+49*z),5.51)

