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
                cap=boot.faces.pop()
                ids=cap.ids
                ring=ids
                for shrink,loss,mat in ((.91,1,edge),(.82,4,"Hide.Lining"),(.76,37,"Hide.Black")):
                    inner=[]
                    for j in ids:
                        a,h,b=boot.vertices[j]
                        inner.append(boot.vertex((s*5+(a-s*5)*shrink,h-loss,-62+(b+62)*shrink)))
                    stitch(boot,ring,inner,mat)
                    ring=inner
                boot.face(ring,"Hide.Black")
                if p.near:
                    for a in SIGNS:
                        # Rolled side seam following the heel counter.
                        path=[(a*42+2*s,193,-64),(a*41+s,177,-53),(a*39+s,141,-31),
                              (a*41,118,0),(a*46,101,43),(a*41,82,75)]
                        p.wire(edge,path,2.08,n=5)
                        for z in (-83,78):
                            p.r("Hide.Tobacco",(a*69,31,z),24,14,1.94,X,n=14,bevel=0)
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


def foil(p,mat,stations,side,n=(12,6,4),m=(3,1,1),**options):
    """Cambered span sections, from the root to the rounded tip. X, Y, Z, half chord, rise."""
    count=p.count(n)
    rings=[]
    for x,y,z,c,h in loft_spline(stations,p.count(m)):
        ring=[]
        for j in range(count):
            a=j*TAU/count
            ring.append((side*x,y+h*(sin(a)*(.94+.29*cos(a))+.18*sin(a)**2),z+c*cos(a)))
        rings.append(ring)
    return facet(p.loft(mat,rings,crease=68,**options))


def p_b8eb293d(p):
    """A sand runner with an articulated shoulder beam and two narrow, upturned tail planes."""
    p.hero=(39,26)
    p.focus((0,1942,2580),6340,31,25)
    bronze="Enamel.Sand"
    dark="Metal.Dust"
    glass="Glass.Scout"
    cabin=[(-5990,2570,0,131,187),(-5210,2470,0,183,176),(-3401,2086,0,274,270),
        (-2531,1942,0,611,559),(-1570,1861,0,1089,844),(-590,1804,0,1296,938),
        (990,1791,0,1371,962),(1842,1767,0,1279,895),(2470,1663,0,1011,751),
        (3385,1442,0,784,387),(3834,1431,0,557,331),(3975,1447,0,291,232)]
    if p.far:cabin=[cabin[i] for i in (0,2,4,6,8,10,11)]
    body=section(p,bronze,[(z,0,y,w,d) for z,y,_,w,d in cabin],Z,n=(29,14,7),
               m=(2,1,1),power=.72)
    mottled(body,lambda x,y,z:.86*max(0,(1790-y)/768)+.24*sin(z*.0027+x*.002),(.47,.47,.43))
    dome=p.s(glass,(0,2032,2396),(1197,1042,1674),n=(28,14,7),m=(16,7,3),warp=.013)
    p.b(dark,(0,2701,35),(2171,576,2684),249,steps=(4,1,0))
    if p.hi:
        for i in range(8):
            p.b(ANTHRACITE,(0,2992,887-i*219),(898,49,127),12,steps=0)
        for s in SIGNS:
            path=[]
            for j in range(14):
                a=(j/13-.37)*pi*.846
                path.append((s*1125*sin(a),2032+1050*cos(a),2408+552*cos(a)))
            p.wire(bronze,path,54,n=(7,4,3))
            p.curve(bronze,[(s*427,1247,3521),(s*788,1691,4749),(s*934,3168,3167),
                    (s*623,3076,1968)],45,n=(7,4,3),k=(14,6,2))
            p.s(dark,(s*1027,1691,2410),(342,241,1482),n=(18,8,4),m=(9,4,3))
            p.b(ANTHRACITE,(s*1291,1620,130),(310,641,1833),108,steps=(2,0,0))
            for j in range(p.q(6,3,1)):
                p.b(bronze,(s*1452,1627,706-j*231),(61,542,127),9,steps=0)
            p.s(ABS,(s*661,1737,-1582),(431,573,819),n=(16,9,5),m=(10,5,3))
            if p.near:
                p.d(PIT,(s*661,1821,-2134),327,453,Z,n=19)
                p.d(INK,(s*661,1821,-2372),256,102,Z,n=20)
                p.d("Light.Shade",(s*557,1424,3682),122,212,Z,n=14)
                p.d(CAST,(s*557,1424,3591),161,259,Z,n=15)
        p.curve(bronze,[(0,1403,3830),(0,2365,4610),(0,3267,3241),
                 (0,2962,1161)],38,n=(7,4,3),k=(17,9,4))
    for s in SIGNS:
        for j in range(3):
            z=1068-j*1050
            x=1306+35*j
            y=2743+132*j
            if p.hi:
                p.d(CAST,(s*1059,y-119,z),286,680,X,n=(16,7,4),bevel=0)
                p.d(ANTHRACITE,(s*1301,y,z),236,391,n=(13,6,3),bevel=0)
                p.d(WARM,(s*1301,y+183,z),119,117,n=(9,6,3),bevel=0)
            stations=[(926,y,z,143,62),(1910,y+207,z,292,76),
                    (4023,y+311+225*j,z+117-655*j,429,68),
                    (7060-j*454,y+515+289*j,z+505-1418*j,294,47),
                    (8315-j*573,y+611+337*j,z+444-1650*j,74,26)]
            if p.far:stations=[stations[i] for i in (0,2,4)]
            wing=foil(p,dark if j!=1 else bronze,stations,s,n=(10,5,4),m=(2,1,1))
            mottled(wing,lambda x,y,z:.68*max(0,(abs(x)-5931)/1808),(.29,.29,.33))
            if p.near:
                p.wire(WARM,[(s*a,b,c+r-11) for a,b,c,r,h in loft_spline(stations,2)],
                       [36,36,34,29,27,25,22,18,14],n=5)
        stabilizer=foil(p,bronze,[(30,2493,-5154,389,128),(697,2760,-5500,484,78),
            (1684,3335,-5874,154,54)],s,n=(12,6,4),m=(3,1,1))
        for j in (0,1):
            z=1323-2418*j
            foot=(s*(1775+255*j),123,z+380-839*j)
            anchor=(s*782,1451,z)
            if p.far:
                p.rod(dark,anchor,foot,129,n=3,bevel=0)
            else:
                knee=(s*1921,751,z-86+j*200)
                p.rod(dark,anchor,knee,137,n=(10,5,3),bevel=0)
                p.rod(ALU,knee,foot,89,n=(10,5,3),bevel=0)
                p.d(dark,knee,215,248,X,n=(15,6,3),bevel=0)
                p.rod(ANTHRACITE,(s*1003,1153,z-129),foot,62,n=(7,4,3),bevel=0)
            p.slab(dark,foot,(371,246,1023),123,steps=(2,0,0))


def p_f06a8507(p):
    """An elliptical-wing, single-seat fighter at the end of a powerless glide."""
    p.hero=(39,24)
    p.focus((0,1402,2002),4689,-42,21)
    sage="Paint.Field"
    soil="Paint.Earth"
    pale="Canvas.Wing"
    soot="Paint.Soot"
    glass="Glass.Scout"
    def paint(item,limit):
        for f in item.faces:
            x,y,z=tuple(sum(q)/len(q) for q in zip(*(item.vertices[i] for i in f.ids)))
            if y<limit(x,y,z):f.mat=pale
            elif .89*sin(.0038*x+.00062*z)+cos(.00346*z+.0014*x-.003*y)+.37*cos(.008*z-.003*x)<-.25:
                f.mat=soil
        mottled(item,lambda x,y,z:.81*exp(-((y-1653)/261)**2-((z-1120)/1061)**2)*min(1,abs(x)/220),
                  (.19,.18,.17))
        return item
    stations=[(-4890,0,1328,76,111),(-4391,0,1360,136,267),(-2764,0,1411,279,378),
              (-1437,0,1458,393,527),(-474,0,1421,467,628),(557,0,1411,481,640),
              (1628,0,1397,454,614),(2302,0,1438,402,539),(2943,0,1522,346,406),
              (3090,0,1537,313,333)]
    if p.far:stations=[stations[i] for i in (0,2,4,6,9)]
    fuselage=section(p,sage,stations,Z,n=(24,12,6),m=(3,2,1),power=.82)
    paint(fuselage,lambda x,y,z:1146)
    canopy=section(p,glass,[(-1302,0,1752,168,185),(-738,0,1897,301,345),
            (75,0,1948,345,407),(386,0,1863,331,363),(709,0,1732,173,181)],
            Z,n=(17,10,4),m=(2,1,1),power=.89)
    fin=[(-1069,-416),(-489,149),(-191,503),(282,581),(572,429),(609,-138),(367,-581)]
    cutout(p,fin,sage,0,109,.052,(4,2,1),axis=X,c=(0,1738,-4391))
    for side in SIGNS:
        rows=[(144,1141,369,1542,195),(1502,1219,515,1394,162),(3208,1329,633,1026,123),
            (4318,1400,591,835,98),(5231,1463,442,494,68),(5528,1482,376,212,42),
            (5591,1482,371,77,21)]
        if p.far:rows=[rows[i] for i in (0,2,4,6)]
        wing=foil(p,sage,rows,side,n=(14,8,4),m=(3,1,1))
        paint(wing,lambda x,y,z:1131+abs(x)*.061)
        foil(p,sage,[(41,1370,-4274,602,91),(941,1401,-4402,451,64),
                   (1714,1443,-4551,84,32)],side,n=(11,6,4),m=(3,2,1))
        c=(side*1010,312,1033)
        p.d(TREAD,c,314,182,X,n=(24,12,8),bevel=0).transform(
             lambda x,y,z:(x,max(p.q(14,48,95),y),z))
        p.rod(PIT,c,(side*1390,1271,831),87,n=(9,5,3),bevel=0)
        if p.hi:
            p.d(ALU,c,154,228,X,n=(14,8,5),bevel=0)
            p.d(ANTHRACITE,c,81,265,X,n=(10,6,5),bevel=0)
            p.b(pale,(side*1456,858,969),(119,518,544),21,axis=Z,roll=-side*17,steps=1)
            p.b(soot,(side*2181,1092,113),(696,295,919),82,steps=(3,1,0))
            p.b(ABS,(side*2181,1092,571),(606,178,39),49,steps=(2,0,0))
            # Bespoke concentric dot marking on the upper wing. No squadron device.
            if p.near:
                wing.transform(lambda x,y,z:(x,-z,y))
                with p.group(axis=X,angle=-90):
                    with surface_print(p,wing,0):
                        p.d("Cloth.Indigo",(side*3912,-650,-1),487,29,Z,n=29,bevel=0)
                        p.d("Timber.Red",(side*3912,-650,9),249,23,Z,n=25,bevel=0)
                wing.transform(lambda x,y,z:(x,z,-y))
            else:
                p.d("Cloth.Indigo",(side*3912,1450,781),425,67,(-side*.054,1,.016),n=11,bevel=0)
            if p.near:
                fuselage.transform(lambda x,y,z:(-side*z,y,side*x))
                with p.group(axis=Y,angle=90*side):
                    with surface_print(p,fuselage,0):
                        # A single thin paint film wrapped around the curved skin.
                        p.l("Cloth.Indigo",(1514*side,1442,0),
                            [(0,-12),(96,-12),(190,-12),(263,-12),(304,-12),(304,8),
                             (263,8),(190,8),(96,8),(0,8)],Z,n=26,crease=49,
                             bands={4:"Paper.Ivory",5:"Paper.Ivory",8:"Timber.Red"})
                fuselage.transform(lambda x,y,z:(side*z,y,-side*x))
                for i in range(6):
                    z=1723+i*145
                    p.rod(soot,(side*356,1638,z),(side*(524-9*i),1648,z-127),56,n=8,bevel=0)
                p.rod(soot,(side*581,1184,1773),(side*583,1183,2087),31,n=8,bevel=0)
    # A stopped propeller, under a spun metal cap.
    for j in range(3):
        with p.group((0,1537,3274),Z,29+120*j):
            blade=section(p,soot,[(1631,0,3234,67,43),(2211,33,3248,127,64),
                    (2821,38,3274,105,38),(3003,0,3270,37,23)],n=(12,7,3),m=(2,1,1))
            for f in blade.faces:
                if min(blade.vertices[i][1] for i in f.ids)>2800:f.mat="Cloth.Saffron"
    p.l(sage,(0,1537,3036),[(331,0),(358,154),(299,431),(171,622),(0,715)]
        if p.hi else [(344,0),(318,311),(0,715)],Z,n=(28,14,6),bands={0:PIT})
    p.rod(PIT,(0,1234,-3792),(0,162,-4093),27,n=(8,5,3),bevel=0)
    p.d(TREAD,(0,140,-4093),161,119,X,n=(14,8,6),bevel=0).transform(
             lambda x,y,z:(x,max(p.q(14,48,95),y),z))
    if p.hi:
        for z,y,w,h in ((-739,1897,291,337),(75,1948,342,401),(399,1873,318,342)):
            pts=[(w*cos(i*pi/14),y+h*sin(i*pi/14),z) for i in range(15)]
            p.wire(sage,pts,23,n=(6,4,3))
        p.rod(soot,(0,1844,-1590),(0,2474,-1565),26,n=(9,4,3),bevel=0)
        if p.near:
            p.wire(ANTHRACITE,[(0,2417,-1563),(0,2293,-4271)],6.3,n=5)
            p.r(PIT,(0,1537,3152),365,341,34,Z,n=28,bevel=0)


def p_10940689(p):
    """A charred, lumpy torus, with a luminous core and a loose plastic eye."""
    p.hero=(26,15)
    p.focus((-22,117,28),135,-12,17)
    ash="Crust.Charcoal"
    glint="Light.Ivory"
    seed="Seed.Black"
    h=103
    n,m=p.q(62,34,13),p.q(30,16,7)
    def bread(a,t):
        bump=.64*cos(7*a+t*2)+.45*sin(23*a+2.31*cos(t*3))+.41*sin(12*t+6*a)
        r=50.2+2.15*cos(5*a+.4)+(30.5+1.74*bump)*cos(t)
        return r*sin(a),h+r*cos(a),23.6*sin(t)+bump*1.9+.91*cos(17*a)
    dough=Part("baked ring",ash,61)
    rings=[]
    for i in range(n):
        rings.append([dough.vertex(bread(i*TAU/n,k*TAU/m)) for k in range(m)])
    for i in range(n):
        stitch(dough,rings[i],rings[(i+1)%n])
    p.put(facet(dough))
    mottled(dough,lambda x,y,z:.52+.31*cos(y*.43+x*.21)+.25*cos(1.71*x+z*.43),
                 (.33,.24,.2))
    p.s(glint,(0,h,-16),(26,25,10),n=(26,14,7),m=(10,6,3))
    p.r("Glass.Halo",(0,h,-2),34,14,10,Z,n=(34,17,6),bevel=0)
    # Low-profile clear easel, hidden behind the torus from the front.
    p.slab("Stone.Ash",(0,4,-7),(145,8,91),27,steps=(3,1,0))
    p.b("Glass.Cornea",(0,36,-26),(51,64,19),7,steps=(2,1,0))
    if p.hi:
        for i in range(p.q(163,24,0)):
            a=p.rng.random()*TAU
            b=p.rng.uniform(.18,2.89) if i%5 else p.rng.uniform(3.6,6.05)
            if p.mid:a,b=round(a*n/TAU)*TAU/n,round(b*m/TAU)*TAU/m
            c=bread(a,b)
            normal=(sin(a)*cos(b),cos(a)*cos(b),sin(b))
            c=add(c,mul(normal,-.46))
            mat=p.rng.choice([seed,seed,seed,ash,"Hide.Raw","Felt.Soil","Timber.Ash"])
            with p.group(c,normal,p.rng.random()*360):
                p.s(mat,c,(p.rng.uniform(1.53,3.14),1.37,1.64),n=(5,4,3),m=(3,3,3),warp=.047)
        c=(29,10,18)
        with p.group(c,X,-83):
            p.d("Paper.Ivory",c,13.8,3,Z,n=(27,14,5))
            p.d(INK,add(c,(-4,-1,2)),7.6,2.23,Z,n=(19,10,5))
            p.l("Glass.Cornea",c,[(13,0),(13.67,3),(11,6),(5,8),(0,8.6)],
                Z,n=(22,9,5),crease=67)


def p_fbd4e9b7(p):
    """An empty arena helmet on its rolled lower flange. Separate pierced bar grille."""
    p.hero=(30,14)
    p.focus((14,188,129),287,-36,14)
    steel="Steel.Arena"
    rust="Steel.Scale"
    lining="Hide.Charred"
    profile=[(113,185),(131,193),(133,214),(127,240),(118,265),(93,292),(60,309),
             (31,317),(0,320)]
    if p.mid:profile=profile[::2]
    if p.far:profile=[(113,189),(132,239),(82,295),(0,319)]
    skull=p.l(steel,O,profile,n=(47,24,9),bands={0:rust},crease=64)
    skull.transform(lambda x,y,z:(x,y,z*1.16-11))
    mottled(skull,lambda x,y,z:.12+.62*exp(-((y-202)/12)**2)+.18*cos(z*.23+x*.064),(.43,.31,.26))
    def apron(u,v):
        a=1.012+4.259*u
        r=118+12*v+10*(1-v)**5
        h=9+199*v+24*(1-v)*cos(a)**2
        return (r*sin(a),h,r*1.13*cos(a)-9)
    p.skin(rust,apron,(9,5,3),(31,16,7),11.1,edge=lining,crease=61)
    p.r(rust,(0,10,-9),136,107,19,Y,n=(37,16,7),bevel=0).transform(
            lambda x,y,z:(x,y,z*1.127+4))
    # An integral high forehead and a swept ridge crossing the riveted crown.
    fin=[(-147,-61),(-124,21),(-82,74),(-12,99),(96,85),(169,57),
         (85,24),(51,5),(-12,1),(-97,-41)]
    cutout(p,fin,steel,0,31,.044,(3,2,1),axis=X,c=(0,309,0),binding=WARM)
    def grille(u,v):
        a=(u-.5)*2.17
        r=137+11*sin(pi*v)
        return (r*sin(a),12+194*v,r*cos(a)+11-14*(1-v))
    p.skin(steel,lambda u,v:grille(u,v*.456),(6,4,2),(19,10,5),11,edge=rust)
    for j in range(p.q(11,7,3)):
        u=j/(p.q(11,7,3)-1)
        pts=[grille(u,.40+.62*i/4) for i in range(5)]
        p.wire(steel,pts if p.hi else pts[::2],6.3 if j%2 else 8.1,n=(7,4,3))
    if p.hi:
        for v in (.453,.637,.825,.989):
            p.wire(steel if v>.5 else rust,[grille(i/19,v) for i in range(20)],
                6.9 if v<.92 else 11,n=(7,4,3))
        for j in range(11):
            a=(j+1)*TAU/12
            c=(121*sin(a),219,141*cos(a)-11)
            raised(p,c,9,(sin(a),0,cos(a)),WARM)
        p.t(steel,(0,212,-11),129,7,Y,n=(39,18,6),m=(6,4,3)).transform(
                lambda x,y,z:(x,y,-11+(z+11)*1.16))
        for s in SIGNS:
            p.d(steel,(s*126,170,3),44,36,X,n=(21,11,5))
            p.d(PIT,(s*143,170,3),26,13,X,n=(15,7,4),bevel=0)
            p.d(ALU,(s*152,170,3),15,9,X,n=(11,5,4),bevel=0)
            if p.near:
                p.b(lining,(s*127,115,21),(15,147,36),5,roll=-s*4,steps=2)
                for y in (61,88,118):
                    raised(p,(s*(132+.07*(y-115)),y,21),6,(s,0,0),PIT)
    for s in SIGNS:
        for j in range(p.q(3,3,1)):
            c=(s*(115-14*j),238+23*j,4-j*11)
            profile=[(18,-9),(23,4),(17,13),(8,46),(2,71)]
            p.l(steel,c,profile if p.near else [profile[i] for i in (0,1,4)] if p.mid
                else [(19,-6),(3,73)],(s,.38+j*.33,-.12),n=(13,7,4),bands={0:rust})
        if p.near:
            with surface_print(p,skull,0):
                for j in range(4):
                    p.wire(WARM,[(s*(24+8*j),221,0),(s*(46+6*j),253,.6),
                           (s*(60+5*j),277,0)],[1.2,1.07,.24],n=5)


def p_21cf504f(p):
    """Vacuum helmet, recessed lining and a broken crescent of reflected sky."""
    p.hero=(25,13)
    p.focus((14,234,173),356,-19,14)
    white="Ceramic.Orbital"
    shell="Ceramic.Hatch"
    visor="Glass.Shield"
    liner="Cloth.Night"
    p.l(white,O,[(141,0),(163,11),(166,29),(155,38),(151,56),(137,89),
        (129,91),(111,67),(109,0)] if p.hi else [(141,0),(166,19),(120,92),(91,0)],
        loop=True,n=(36,19,7),bands={0:ABS,2:WARM,4:shell,6:liner,7:liner})
    c=(0,219,-7)
    prof=[(47,-191),(106,-163),(145,-122),(171,-81),(186,-33),(183,19),
        (181,67),(166,102),(149,97),(149,65),(137,-11),(106,-100),(47,-127),(0,-127)]
    if p.mid:prof=[prof[j] for j in (0,1,3,5,7,8,10,12,13)]
    if p.far:prof=[prof[j] for j in (0,2,4,7,8,11,13)]
    h=p.l(white,c,prof,Z,n=(47,24,10),bands={j:liner for j in range(p.q(8,5,4),len(prof))},crease=69)
    h.transform(lambda x,y,z:(x*.942,219+1.045*(y-219),z+.084*(y-219)))
    mottled(h,lambda x,y,z:.17+.44*max(0,-(y-99)/71)+.22*cos(z*.112),(.71,.68,.56))
    face=[(0,189),(39,184),(79,173),(109,156),(144,115),(159,79)]
    if p.mid:face=[face[j] for j in (0,2,3,4,5)]
    if p.far:face=[face[j] for j in (0,3,5)]
    prof=face+[(r,h-9) for r,h in reversed(face)]
    window=p.l(visor,c,prof,Z,n=(42,19,8),crease=74)
    window.transform(lambda x,y,z:(x,219+(y-219)*1.068,z+.084*(y-219)))
    if p.hi:
        for r,z,rad,mat in ((158,97,8,ABS),(149,98,4.6,COLD)):
            rim=p.t(mat,(0,219,z-7),r,rad,Z,n=(39,23,6),m=(7,4,3))
            rim.transform(lambda x,y,z:(.963*x,219+1.076*(y-219),z+.084*(y-219)))
        for j in range(6):
            a=(j+.5)*TAU/6
            p.b(ABS,(157*sin(a),33,157*cos(a)),(26,22,26),4,steps=1)
        # The highlight is on a second, curved, partially transparent visor layer.
        with surface_print(p,window,0):
            for mat,w,off in (("Glass.Horizon",17,0),("Glass.Sky",5,13)):
                def band(u,v):
                    x=198*u-90
                    scale=.072+.928*sin(pi*u)**.59
                    ripple=1.6*sin(32*u)*v*scale
                    return x,196+.49*x-.0024*x*x+scale*(v*w+off-w)+ripple,.12+.11*off
                facet(p.skin(mat,band,3,(23,9,4),1.43))
        if p.near:
            for k in range(5):
                a=(k-2)*.16
                p.b(ABS,(111*sin(a),221+111*cos(a),-66),(18,51,56),7,roll=-a*57,steps=1)
            p.b(shell,(0,232,-179),(179,108,72),19,steps=3)
            for j in range(5):
                p.b(ABS,(0,201+13*j,-215),(122,5,9),1,steps=1)
    for s in SIGNS:
        p.b(shell,(s*162,244,1),(114 if p.far else 89,161,157),24,steps=(3,1,0))
        p.b(white,(s*174,295,47),(77,95,111),13,steps=(3,1,0))
        p.d(ANTHRACITE,(s*174,302,101),36,41,Z,n=(20,11,4),bevel=0)
        p.d("Light.Ivory",(s*174,302,118),26,25,Z,n=(18,9,4),bevel=0)
        if p.hi:
            p.d(white,(s*204,229,-15),54,33,X,n=(23,12,5))
            p.d(WARM,(s*218,229,-15),32,15,X,n=(17,8,4),bevel=0)
            p.s("Glass.Cornea",(s*174,302,133),(28,28,8),n=(14,7,4),m=(8,4,3))
            p.b(RED,(s*192,192,78),(33,19,9),2.5,steps=1)
            if p.near:
                for j in range(4):
                    a=j*pi/2+.82
                    raised(p,(s*220,229+42*cos(a),-15+42*sin(a)),5,(s,0,0),PIT)
                p.curve(CAST,[(s*169,204,-54),(s*217,144,-136),(s*103,58,-139),
                        (s*87,38,-104)],11,n=7,k=14)
                p.r(ABS,(s*174,302,129),35,24,13,Z,n=24,bevel=0)


def p_c7926310(p):
    """A long four-door sedan. Pointed rear fenders, a low pillar line and a bright sill."""
    from coachwork import JADE,WINDOW,DOVE,pillar,tyre,nose_lamp
    p.hero=(32,15)
    p.focus((1138,724,912),2987,53,23)
    field=JADE
    car=[(-2753,1744,267,91,0,701),(-2615,1936,498,88,0,615),
        (-2222,1987,530,103,0,602),(-1554,2013,532,86,0,608),(-791,2024,537,93,0,616),
        (477,2022,546,108,0,624),(1521,2016,532,98,0,629),(2283,1962,486,85,0,633),
        (2656,1872,407,112,0,621),(2731,1782,343,85,0,614)]
    if p.far:car=[car[j] for j in (0,2,4,6,8,9)]
    frame=p.hull(field,car,X,steps=(3,1,0))
    mottled(frame,lambda x,y,z:.7*max(0,(529-y)/206)+.17*sin(.014*x+.002*z),(.53,.5,.39))
    glass=p.hull(WINDOW,[(819,2924,1846,183,-311,0),(914,2840,1791,173,-325,0),
                       (1284,2251,1586,223,-407,0),(1378,2043,1449,236,-403,0)],steps=(5,2,0))
    p.hull(field,[(1332,2226,1601,232,-409,0),(1391,2159,1541,209,-408,0),
                  (1430,1618,1247,243,-431,0)],steps=(5,1,0))
    for s in SIGNS:
        for x in (-1626,1653):
            tyre(p,(x,343,s*963),359,223,s)
            if p.hi:
                # Thin protective bead at the lip of each wheel opening.
                arc=[(x+405*cos(a),345+411*sin(a),s*(1003 if x<0 else 996))
                     for a in [j*pi/16 for j in range(17)]]
                p.wire(WARM,arc,14,n=(5,3,3))
        p.b(COLD,(s*2698,444,0),(246,161,1943),38,steps=(3,1,0))
        p.hull(field,[(-2791,89,397,17,s*898,836),(-2495,184,342,31,s*905,826),
                      (-1584,118,113,21,s*874,858),(-839,61,71,14,s*897,815)],axis=X,
                      steps=(2,1,0))
        p.b(RED,(-2791,846,s*898),(96,294,87),23,steps=(3,1,0))
        if not p.near:
            p.b(COLD,(702,916,s*1031),(181,171,286),0,0,steps=0)
        if p.hi:
            pillar(p,(-1751,847,s*835),(-1367,1358,s*673),102,field)
            pillar(p,(-412,870,s*890),(-401,1367,s*779),68,COLD)
            pillar(p,(1069,862,s*827),(635,1354,s*715),67,COLD)
            p.wire(COLD,[(-2607,848,s*851),(-1821,882,s*900),(-1321,882,s*904),
                           (-206,887,s*905),(975,899,s*883),(1924,881,s*880),(2593,822,s*858)],
                           19,n=(6,4,3))
            p.wire(COLD,[(-2723,789,s*903),(-2209,723,s*982),(-1481,691,s*1004),
                          (-160,681,s*1012),(1750,657,s*999),(2671,631,s*906)],16,n=(6,4,3))
            p.b(COLD,(0,381,s*986),(2471,46,94),8,steps=1)
            pillar(p,(-2762,1034,s*894),(-1599,911,s*883),35,COLD)
            for x in (-1213,-277):
                p.b(COLD,(x,787,s*1011),(172,34,52),11,steps=(2,0,0))
            if p.near:
                for x in (-1305,-397,834):
                    p.wire(ANTHRACITE,[(x,877,889*s),(x,814,997*s),(x,626,1010*s),
                        (x-41,429,1001*s),(x-50,382,971*s)],6.5,n=4)
                p.wire(COLD,[(760,867,s*955),(729,959,s*1057),(684,979,s*1073)],23,n=7)
                p.d(COLD,(664,983,s*1080),98,106,X,n=16,bevel=0)
                p.d("Glass.Mirror",(611,983,s*1080),89,9,X,n=16,bevel=0)
                for j in range(4):
                    p.b(ALU,(2212+47*j,571,s*976),(13,139,14),3,roll=17,steps=0)
                for z in (551,773):nose_lamp(p,(2724,722,s*z),115)
    if p.hi:
        p.slab(ANTHRACITE,(0,328,0),(4379,136,1462),156,steps=(3,1,0))
        for x in (-1626,1653):
            p.rod(CAST,(x,317,-911),(x,317,911),58,n=(11,5,4),bevel=0)
        if p.near:
            p.hull(CAST,[(-748,277,133,42,0,265),(921,289,187,41,0,286),
                (1676,531,207,56,0,289)],X,steps=2)
            for s in SIGNS:
                p.wire(PIT,[(1776,283,521*s),(1014,244,538*s),(-1091,233,545*s),
                    (-1648,233,381*s),(-2100,397,461*s),(-2721,366,484*s)],41,n=7)
                p.b(COLD,(-2764,561,s*660),(56,89,293),6,steps=1)
                p.b(ALU,(-2762,562,s*653),(77,27,210),5,steps=1)
        p.b(ANTHRACITE,(2722,651,0),(72,226,975),21,steps=1)
        for j in range(p.q(18,8,3)):
            p.b(WARM,(2762,650,(j+.5)*930/p.q(18,8,3)-465),(28,219,18),4,steps=0)
        p.b(WARM,(-2754,683,0),(42,44,1696),13,steps=1)
        p.b("Ceramic.Hatch",(-2813,451,0),(27,131,313),7,steps=1)
        p.b("Ceramic.Hatch",(2816,441,0),(27,131,313),7,steps=1)
        if p.near:
            p.b(COLD,(2177,878,0),(927,39,36),8,steps=1)
            for j in range(3):
                scar(p,(2331-172*j,871+j*6,-308+j*184),95,14,"Metal.Dust",Y,173,14)


def p_3c2b10c8(p):
    """A traditional marionette carved from pine, seated on the left-over block."""
    p.hero=(43,14)
    p.focus((0,377,74),289,52,14)
    pine="Timber.Unsealed"
    edge="Timber.Oiled"
    grain="Timber.Oak"
    nail=CAST
    p.hull(grain,[(0,269,202,18,0,-67),(13,288,213,21,0,-66),
           (125,282,204,23,2,-67),(144,273,202,19,0,-67)],steps=(3,1,0))
    p.l(pine,(0,0,-22),[(46,141),(65,157),(59,197),(51,240),(64,280),
            (79,301),(64,321),(39,329)] if p.hi else [(56,141),(49,238),(76,299),(49,329)],
            n=(17,10,5),crease=20).transform(lambda x,y,z:(x,y,-22+.69*(z+22)))
    p.d(edge,(0,334,-17),23,64,n=(15,9,4),bevel=0)
    def grainchip(k,i,a,r,y):return r*(1+.035*sin(7*a+2*y)+.027*sin(3*a-y*.03)),y
    stave="Timber.Birch"
    with p.group((0,371,-14),Y,17):
        profile=[(27,339),(49,349),(65,385),(68,427),(60,452),(45,465),(26,472)]
        if p.far:profile=profile[::2]
        head=p.l(pine,(0,0,-11),profile,n=(23,13,7),shape=grainchip,crease=28,bands={5:"Timber.Birch"})
        head.transform(lambda x,y,z:(x+.023*(y-408),y,z*.92))
        nose=p.l(stave,(0,395,34),[(16,0),(14,41),(10,104),
             (7,158),(6,178)] if p.hi else [(15,0),(9,104),(6,178)],Z,n=(13,8,4),crease=36)
        nose.transform(lambda x,y,z:(x+.041*z,y+.104*z+2*sin(z*.06),z))
        for s in SIGNS:
            p.s(pine,(s*62,397,-12),(13,21,15),n=(14,8,4),m=(7,4,3))
            if p.hi:
                p.d(edge,(s*64,397,-12),7,19,X,n=(10,6,4),bevel=0)
                p.s("Timber.Ebony",(s*26,415,42),(8,8,9),n=(14,8,4),m=(8,4,3))
        if p.hi:
            p.wire(pine,[(5,412,147),(21,432,161),(27,439,165)],[5,3.4,2.2],n=5)
            with surface_print(p,head,0):
                p.curve(edge,[(-24,374,0),(-19,367,0),(13,362,0),(24,372,0)],2.3,n=(6,4,3),k=(9,4,3))
                if p.near:
                    for s in SIGNS:
                        p.wire(edge,[(s*17,433,.1),(s*35,435,.2)],2.33,n=6)
                    for j in range(5):
                        p.wire(grain,[(9+j*3,383,.1),(12+j*3,395,.1)],.75,n=4)
            p.d(CAST,(0,462,-12),6,38,n=(9,5,4))
            p.t(PIT,(0,485,-12),11,3,Z,n=(13,8,4),m=(6,3,3))
    for s in SIGNS:
        # Shoulder, elbow and hip are cross-dowelled; each forearm hangs at its own angle.
        shoulder=(s*77,297,-12)
        elbow=(s*112,229,8)
        hand=(s*122,159,31) if s<0 else (s*147,243,85)
        hip=(s*39,167,-12)
        knee=(s*47,151,91)
        ankle=(s*61,46,103)
        for i,(a,b,r) in enumerate([(shoulder,elbow,21),(elbow,hand,16),(hip,knee,25),(knee,ankle,19)]):
            axis=unit(sub(b,a))
            h=length(sub(b,a))
            p.l(pine,a,[(r*.67,2),(r,h*.16),(r*.94,h*.62),(r*.69,h*.91),
                  (r*.58,h*.98)] if p.hi else [(r,1),(r*.78,h)],axis,
                  n=(12,7,4),crease=29,bands={0:grain})
        for c,r in ((shoulder,24),(elbow,18),(knee,22)):
            if p.hi:
                p.d(edge,c,r,r*1.82,X,n=(15,8,4))
                p.d(nail,c,r*.29,r*2.04,X,n=(9,5,3),bevel=0)
        p.s(pine,hand,(17,26,18),n=(13,7,4),m=(7,4,3))
        if p.hi:
            p.rod(grain,hand,add(hand,(-22*s,3,16)),8,n=(7,5,3),bevel=0)
            if p.near:
                for j in range(3):
                    x,y,z=add(hand,(s*(j-1)*9,-17,3))
                    p.wire(stave,[(x,y,z),(x,y-13,z+4),(x-s*3,y-19,z+12)],
                           [5,4.81,3.11],n=6)
        p.hull(pine,[(4,49,89,12,s*61,121),(18,54,91,18,s*61,121),
               (33,49,81,17,s*61,116),(47,35,45,11,s*61,102)] if p.hi else
               [(4,51,89,0,s*61,121),(53,38,51,0,s*61,104)],steps=(2,1,0))
        if p.near:
            for j in range(3):
                p.d(PIT,(s*(22+j*5),270+18*j,-62),4.61,29,Z,n=9,bevel=0)
                p.d(nail,(s*(22+j*5),270+18*j,-78),7,3,Z,n=9,bevel=0)
            p.s(grain,(s*21,223,-54),(9,17,3),n=11,m=6)
    if p.far:p.d(PIT,(0,478,-12),9,41,n=4,bevel=0)
    if p.near:
        for j in range(7):
            scar(p,(88-j*22,51+18*cos(j),38.71),39,3,"Timber.Scrape",Z,9+j,6.96)
        p.wire(PIT,[(77,135,-107),(77,172,-108),(64,184,-106)],3,n=8)
        p.d(CAST,(63,184,-106),6.3,4,(1,-1,0),n=9,bevel=0)


def p_7ec9cf80(p):
    """A painted panel with four mitred mouldings, repaired paper back and twisted hanging wire."""
    p.hero=(23,10)
    p.focus((-19,336,27),448,-11,14)
    stock="Timber.Walnut"
    old="Metal.Pewter"
    brass="Alloy.Gilt"
    p.b(stock,(0,332,-14),(646,646,34),6,steps=2)
    p.b("Paper.Wallpaper",(0,330,-32),(537,546,6),6,steps=1)
    picture=p.b("Cloth.Canvas",(0,332,11),(553,553,31),4,1,steps=(3,1,0))
    stamp(picture,"Print.Nocturne",(0,332,26),557,556)
    profile=[(252,7),(251,29),(257,37),(261,37),(266,32),(269,23),(283,23),(291,27),
        (297,45),(306,53),(314,54),(322,49),(331,33),(332,26),(332,-23),(310,-27),
        (293,-21),(293,1)]
    if p.mid:profile=[profile[j] for j in (0,2,5,7,9,11,13,14,16)]
    if p.far:profile=[profile[j] for j in (0,2,9,13,14)]
    for j in range(4):
        with p.group((0,332,0),Z,j*90):
            rings=[]
            for i in range(p.q(12,5,2)):
                u=i/(p.q(12,5,2)-1)
                rings.append([((2*u-1)*(r-1.3),332-r,z) for r,z in profile])
            moulding=p.loft(stock,rings,crease=42)
            lines=({0:brass,1:old,2:brass,4:"Timber.Oiled",6:old,9:brass,
                    11:"Timber.Oak",13:old} if p.near else {0:brass})
            for i,f in enumerate(moulding.faces[:-2]):
                f.mat=lines.get(i%len(profile),stock)
            seal_ends(moulding)
            mottled(moulding,lambda x,y,z:.17+.61*max(0,(abs(x)-183)/119)+.11*sin(x*.11),
                    (.62,.56,.5))
            if p.hi:
                p.b(ANTHRACITE,(-2,38,-27),(24,74,14),4,steps=(2,0,0))
                raised(p,(0,31,-33),8,BACK,PIT)
                if p.near:
                    for i in range(19):
                        p.s(brass if i%7 else old,(-264+i*29,55,24),(6.1,7.22,4.85),n=6,m=4,warp=.06)
                    for s in SIGNS:
                        p.b("Timber.Oiled",(s*293,40,40),(17,49,17),4,roll=38*s,steps=2)
                        for idx in range(3):
                            scar(p,(s*(162+43*idx),23,53.43),32+7*idx,1.91,stock,Z,4-idx,1.6)
    if p.far:
        p.b(ANTHRACITE,(0,431,-44),(213,16,24),0,0,steps=0)
    if p.hi:
        for s in SIGNS:
            p.d(PIT,(s*266,411,-37),14,19,Z,n=(16,9,5),bevel=0)
        p.wire("Alloy.Bare",[(-266,411,-44),(-181,463,-46),(0,519,-51),
               (153,478,-48),(266,411,-44)],3.38,n=(9,5,3))
        if p.near:
            p.b("Paper.Aged",(138,192,-35),(149,85,2.27),5,roll=5,steps=1)
            imprint(p,(139,190,-36.19),"OIL 17",17,CAST,BACK,-5,.116,1.05)


def p_b6bd6df4(p):
    """A removable spine guard, laid against its two folded webbing loops."""
    p.hero=(22,13)
    p.focus((0,298,61),393,-16,11)
    shell="Enamel.Cinder"
    rubber="Rubber.Charcoal"
    mat="Cloth.Night"
    pigment="Paint.Marker"
    back=section(p,mat,[(15,0,-12,129,33),(75,0,-13,156,41),(222,0,-26,146,33),
        (345,0,-43,172,44),(461,0,-47,199,46),(520,0,-45,148,43),
        (548,0,-46,94,26)],n=(26,14,7),m=(3,2,1),power=.64)
    shield=section(p,shell,[(36,0,1,77,42),(92,0,3,113,54),(232,0,0,105,58),
        (326,0,0,115,61),(433,0,-1,132,68),(506,0,-6,107,52),(524,0,-17,66,39)],
        n=(30,14,7),m=(3,1,1),power=.63)
    p.b(GRIP,(0,27,-11),(278,55,113),25,steps=(3,1,0))
    # Transferred vinyl on a cylinder, chipped along the standing stroke.
    with surface_print(p,shield,0):
        def swath(x,y,w,h,bias,depth):
            return p.skin(pigment,lambda u,v:(x+w*u,y+h*v+bias*u,depth),
                    (11 if h>100 else 4,6,2),(7,4,2),7.1)
        swath(-58,110,129,49,0,.31)
        swath(-12,157,51,282,0,.72)
        swath(-58,327,59,51,61,1.19)
    if p.hi:
        for s in SIGNS:
            for i in range(5):
                x=(118+i*9)*s
                c=(x,103+78*i,-14-6*i)
                p.b(shell,c,(95+4*i,83,78),21,roll=13*s,steps=(3,1,0))
                p.b(rubber,add(c,(0,-19,38)),(78+3*i,13,8),4,roll=13*s,steps=1)
                raised(p,add(c,(18*s,13,39)),6,Z,WARM)
            def web(u,v):
                return (s*(96+76*v+53*(u-.5)),55+419*v,-34-144*sin(pi*v))
            strip=p.skin("Cloth.Strap",web,(19,11,3),(5,3,2),14,edge=GRIP)
            p.b(GRIP,(s*122,158,-138),(83,58,33),8,axis=Z,steps=(2,0,0))
            if p.near:
                for j in range(9):
                    p.wire(STITCH,[web(.004,j/10),web(.004,(j+.61)/10)],1.77,n=5)
                p.wire(WARM,[(s*89,176,-144),(s*154,176,-144),
                    (s*154,143,-144),(s*89,143,-144)],4,n=6,closed=True)
        if p.near:
            with surface_print(p,shield,0):
                for x,y in ((16,381),(34,266),(-24,145),(16,121)):
                    for i in range(4):
                        p.wire(ABS,[(x+i-12,y+i*5,-1.1),(x+i,y+7+i*5,5.1)],
                                  [2.51,.87],n=4)
    else:
        for s in SIGNS:
            p.wire(mat,[(100*s,43,-32),(120*s,242,-163),(131*s,462,-39)],26,n=4)
            p.b(shell,(155*s,388,-21),(102,216,56),0,0,steps=0)


def p_6796d14e(p):
    """Gallery display, hardening line and a small drawn guardian lion on the blade."""
    p.hero=(25,18)
    p.focus((26,176,9),191,12,14)
    varnish="Enamel.Carbon"
    wood="Timber.Walnut"
    ito="Cloth.Night"
    brass="Alloy.Gilt"
    p.slab(wood,(224,9,-9),(756,18,146),23,steps=(4,2,0))
    def bow(x):return 34*(x/755)**2
    for x in (51,490):
        p.b(wood,(x,84,-34),(31,151,46),7,steps=(3,1,0))
        for y in ((68,157) if p.far else (57,145)):
            p.b(wood,(x,y+bow(x),-9),(34,24,91),6,steps=(2,1,0))
            if p.hi:
                p.b("Hide.Charred",(x,y+15+bow(x),6),(35,13,36),4,steps=1)
                p.b(wood,(x,y+11+bow(x),30),(35,33,14),5,steps=1)
    # Forged ridge and the irregular edge are consecutive bands of a closed blade.
    steps=p.q(64,21,6)
    rings=[]
    for j in range(steps+1):
        t=j/steps
        x=12+t*745
        point=max(0,(t-.938)/.062)
        d=1-.138*t-.791*point**1.69
        h=182+bow(x)-13.1*point*point
        temper=7+.87*sin(83*t)+.62*sin(187*t)
        cross=[(-17,-2.7),(-15,-4),(-7,-5.4),(temper,-2.8),(15,-.8),(17,0),
               (15,.8),(temper,2.8),(-7,5.4),(-15,4),(-17,2.7)]
        if p.far:cross=[cross[k] for k in (0,2,5,8,10)]
        rings.append([(x,h+v*d,.8+w*(.29+.71*d)) for v,w in cross])
    blade=p.loft(COLD,rings,crease=37)
    lines={0:ANTHRACITE,1:WARM,2:ALU,3:"Alloy.Tempered",
             4:EDGE,5:EDGE,6:"Alloy.Tempered",7:ALU,8:WARM} if p.hi else {1:EDGE,2:EDGE}
    for i,f in enumerate(blade.faces[:-2]):f.mat=lines.get(i%len(cross),COLD)
    p.d(brass,(2,182,0),42,11,X,n=(36,16,7))
    p.b("Metal.Pewter",(19,182,0),(28,38,18),3,steps=(3,1,0))
    p.hull(ito,[(-282,29,39,12,0,184),(-242,27,38,11,0,183),(-72,24,34,11,0,182),
               (-3,29,38,11,0,182)],X,steps=(4,2,0))
    # Gloss-black scabbard underneath, with three tarnished fittings.
    levels=[(-18,0),(0,1),(138,2),(342,3),(510,4),(651,5),(728,6),(744,7)]
    sleeve=p.hull(varnish,[(x,25-idx*.4,44-idx*.3,11,0,91+bow(x)) for x,idx in
                    (levels if p.hi else levels[::2])],X,steps=(4,2,0))
    if p.hi:
        for x in (-12,73,735):
            p.hull(WARM if x<0 else ANTHRACITE,[(x-7,27,46,12,0,91+bow(x-7)),
                       (x+7,27,46,12,0,91+bow(x+7))],X,steps=(4,2,0))
        p.d(brass,(-279,184,0),21,14,X,n=(19,9,4))
        p.d(PIT,(-12,182,0),20,14,X,n=(17,8,4))
        for side in SIGNS:
            if side>0:p.hull("Cloth.Flax",[(-254,28,14,4,0,183),(-26,28,14,4,0,182)],
                   X,steps=(1,0,0))
            if p.near:
                for j in range(11):
                    x=-262+20*j
                    for d in SIGNS:
                        z=side*(13.7+d*.85)
                        p.wire(ito,[(x,166,z*.53),(x+6,174,z),(x+10,183,z),
                                   (x+15,192,z),(x+20,200,z*.52)] if d>0 else
                               [(x,200,z*.52),(x+5,192,z),(x+10,183,z),
                                (x+14,174,z),(x+20,166,z*.53)],4.22,n=6)
                for i in range(6 if side>0 else 0):
                    a=TAU*i/6
                    p.d(WARM,(2,182+32*cos(a),32*sin(a)),4,13,X,n=9,bevel=0)
        if p.near:
            with surface_print(p,blade,0):
                # Fine chasing in a running-lion gesture, no stock emblem.
                for path in ([(44,179),(48,178),(49,176),(52,177),(55,177),(57,182),(58,187),
                        (53,191),(49,189),(46,190),(47,185),(43,184),(44,181)],
                        [(54,177),(55,172),(51,171),(46,172),(43,171)],
                        [(57,185),(64,185),(70,181),(77,184),(82,181),(81,176),
                        (84,173),(81,172),(76,177),(73,176),(68,176),(64,178),(61,174),(57,172)],
                        [(81,181),(84,187),(90,189),(92,186),(89,184),(87,186)],
                        [(49,183),(51,184),(52,182)],[(67.8,176.2),(65,171),(61,171)]):
                    p.wire(ANTHRACITE,[(x,y,.17) for x,y in path],.68,n=5)
            p.curve("Cloth.Strap",[(77,89,10),(100,119,23),(121,91,19),(163,101,11)],4.5,n=7,k=18)
            with surface_print(p,sleeve,0):
                for x in (51,244,678):
                    rubs(p,(x,91+bow(x),0),(26,7),PIT,Z,8,3)



def p_fafaa5e0(p):
    """A solid, inert display casting on a flake of paving."""
    p.hero=(16,56)
    p.focus((-30,32,7),161,16,65)
    base=cutout(p,[(-143,75),(-158,-38),(-119,-83),(-25,-93),(132,-86),(151,-72),
                   (146,39),(128,74),(71,86),(-96,89)],"Stone.Ash",8,16,.049,
                   (4,2,1),axis=Y,binding="Stone.Gypsum")
    mottled(base,lambda x,y,z:.29+.26*cos(z*.06-x*.01)+.32*(16-y)/16,(.41,.41,.43))
    if p.near:
        for i in range(32):
            x=p.rng.uniform(-115,109)
            z=p.rng.choice(SIGNS)*p.rng.uniform(52,75)
            p.s("Stone.Basalt",(x,15.71,z),(p.rng.uniform(.7,2.9),.45,1.17),n=5,m=3)
    with p.group(axis=Y,angle=-7,shift=(-8,34.96,10)):
      with p.group(axis=X,angle=-90):
        p.b(COLD,(-11,0,0),(88,55,19),11,steps=(5,2,0))
        # A turned drum. Shallow scoops encircle the outside of the casting.
        def indent(k,i,a,r,h):
            return (r-1.45*max(0,cos(a*6))**1.5 if k in (2,3,4) else r),h
        p.l(ALU,O,[(18,-24),(21,-21),(21,-16),(21,6),(21,16),(21,21),(19,23)]
            if p.hi else [(21,-22),(21,23)],X,n=(48,18,7),shape=indent,
            bands={0:WARM,4:COLD,5:ANTHRACITE},crease=58)
        p.b(COLD,(71,14,0),(117,21,18),7,steps=(4,1,0))
        p.d(WARM,(85,12,0),10.8,90,X,n=(23,12,6))
        p.b(COLD,(57,25,0),(147,6,15),1.9,steps=(3,1,0))
        p.d(COLD,(61,2,0),7.2,67,X,n=(23,9,5))
        p.b(COLD,(-52,19,0),(24,8,13),3,roll=-27,steps=(3,1,0))
        outline=[(-48,4),(-31,-12),(-35,-33),(-48,-45),(-59,-77),
                 (-67,-82),(-101,-77),(-101,-64),(-89,-40),(-72,-7)]
        grip=cutout(p,outline,"Timber.Walnut",0,39,.042,(4,2,1),binding="Timber.Oiled")
        mottled(grip,lambda x,y,z:.26-.44*sin(y*.097),(.27,.23,.2))
        p.t(COLD,(-25,-32,0),20,3.1,Z,n=(29,14,7),m=(7,5,3))
        if p.hi:
            p.curve(CAST,[(-30,-21,0),(-29,-32,0),(-33,-37,0),(-41,-38,0)],2.71,n=(7,5,3))
            p.d(ANTHRACITE,(130,12,0),6,1.2,X,n=(19,8,4),bevel=0)
            p.b(OXIDE,(119,30,0),(11,7,5),1.7,steps=(2,1,0))
            p.b(COLD,(-43,27,0),(14,11,9),2,steps=(3,1,0))
            for s in SIGNS:
                p.d(WARM,(-75,-51,s*19),5,2.3,Z,n=(13,7,5),bevel=0)
                p.d(COLD,(-75,-51,s*20),2.7,1.52,Z,n=(11,6,4),bevel=0)
                axis=(0,0,s)
                for a,b in ((-35,12),(-32,-14),(27,5)):
                    raised(p,(a,b,s*9.4),3,axis,WARM)
                if p.near:
                    for i in range(12):
                        x=-93+2.24*i
                        z=19.34*s
                        p.wire("Timber.Incision",[(x,-66,z),(x+18,-33,z)],.37,n=4)
                    p.b(WARM,(-43,1,s*10),(18,9,5),3,steps=3)
                    for j in range(4):
                        p.b(CAST,(-49+3*j,1,s*12.41),(1.3,6,.68),.43,steps=1)
            if p.near:
                for j in range(5):
                    scar(p,(78+j*4,16+j*.71,9.01),19-j*2,.34,WARM,Z,-5,.85)
                for j in range(4):
                    scar(p,(-85+j*2,-63-j,19.5),6,.37,"Timber.Ash",Z,23,.48)
                for k in range(6):
                    p.b(ANTHRACITE,(39+k*9.7,27.1,7.5),(5,1.3,.83),.45,steps=1)


def p_027b775c(p):
    """Half-turned three-layer puzzle with individually worn vinyl squares."""
    p.hero=(33,29)
    p.focus((1,43,19),57,-20,28)
    black="Rubber.Soot"
    frost="Frost.Drift"
    colors=["Paint.Dove","Enamel.Taillight","Paint.Marker","Satin.Orange",
            "Enamel.Turquoise","Dye.Lapis"]
    snow=p.s(frost,(0,4,0),(58,6,54),n=(29,15,8),m=(10,6,4),foot=.37,warp=.046)
    mottled(snow,lambda x,y,z:max(0,(3-y)*.18),(.43,.45,.58))
    if p.near:
        for j in range(16):
            a=j*TAU/16
            k=p.rng.uniform(.63,1)
            p.s(frost,(41*k*cos(a),6.3,42*k*sin(a)),
                    (5*k,3.4*k,6.2*k),n=7,m=5,warp=.057)
    # Three solid cores carry the radiused cubies even at a partial turn.
    # Rotate stickers with their small cubes, preserving centres and opposite colours.
    stickers={}
    for x in (-1,0,1):
        for y in (-1,0,1):
            for z in (-1,0,1):
                for i,v in enumerate((Y,Z,(0,-1,0),BACK,X,(-1,0,0))):
                    if dot((x,y,z),v)==1:stickers[((x,y,z),v)]=i
    def turn(q,axis):
        return tuple(round(v) for v in rotate(q,axis,pi/2))
    for axis in (Y,Z,X,BACK,(0,-1,0),X,Z):
        stickers={(turn(q,axis),turn(v,axis)) if dot(q,axis)==1 else (q,v):i
                  for (q,v),i in stickers.items()}
    ids=[]
    for j in (-1,0,1):
        for side in range(4):
            for i in (-1,0,1):
                q,v=(i,j,1),Z
                for _ in range(side):q,v=turn(q,Y),turn(v,Y)
                ids.append(stickers[q,v])
    for s in SIGNS:
        for i in range(9):ids.append(stickers[(i%3-1,s,i//3-1),(0,s,0)])
    for j in range(3):
        with p.group(axis=Y,angle=31 if j==2 else 0,shift=(0,17.75+18.66*j,0)):
            p.b(black,O,(51,18.82 if j==1 else 18.72,51),1.58,steps=(2,1,0))
            if p.hi:
                for a in range(-1,2):
                    for b in range(-1,2):
                        if j==1 and not (a or b):continue
                        p.b(ABS,(18.55*a,0,18.55*b),(18.24,18.21,18.24),1.63,.94,steps=(2,1,0))
            for side in range(4):
                with p.group(axis=Y,angle=side*90):
                    if p.far:
                        p.b(colors[(side*3+j)%6],(0,0,26.6),(54,16.76,3.39),0,0,steps=0)
                        continue
                    for i in range(3):
                        c=((i-1)*18.55,0,27.71)
                        f=p.b(colors[ids[j*12+side*3+i]],c,(16.43,16.39,.76),1.86,.135,
                              roll=p.rng.uniform(-1.15,1.15),steps=(1,1,0))
                        mottled(f,lambda x,y,z:.27+.27*sin(x*.62+y*.18),(.44,.43,.41))
                        if p.near and (i+side+2*j)%4==1:
                            rubs(p,add(c,(3.7,6.4,.377)),(4.1,1.45),black,Z,14,3)
            if j!=1:
                s=1 if j else -1
                if p.far:
                    p.slab("Paint.Dove",(0,9.29*s,0),(53,1.89,53),0,0,steps=0)
                else:
                    for i in range(9):
                        p.slab(colors[ids[36+9*(j//2)+i]],(18.55*((i%3)-1),9.18*s,18.55*(i//3-1)),
                             (16.49,.87,16.49),1.64,.21,steps=(1,1,0))



def p_20d4f7ec(p):
    """The low, splayed lower jaw and the high arch of a stranded rib cage."""
    p.hero=(-41,27)
    p.focus((-1770,823,10),4860,-39,28)
    bone="Bone.Beach"
    chalk="Stone.Chalk"
    ground="Earth.Tide"
    bed=p.s(ground,(0,170,0),(6320 if p.far else 6080,170,2052 if p.far else 1965),n=(34,19,9),m=(9,6,3),warp=.059,foot=.83)
    mottled(bed,lambda x,y,z:.72*cos(.0026*x+.004*z)+.53,(.41,.46,.54))
    if p.hi:
        for i in range(p.q(19,7,0)):
            a=i*2.4
            r=p.rng.uniform(.46,.84)
            cx=5512*r*cos(a)
            cz=1760*r*sin(a)
            size=p.rng.uniform(153,319)
            p.s("Stone.Shale" if i%3 else "Stone.Waterline",(cx,277,cz),
                (size*1.4,size*.63,size),n=(7,5,4),m=(4,3,2),foot=.22,warp=.137)
    # Narrow rostrum, paired billowing cheeks and a cleft between the jawbones.
    skull=section(p,bone,[(-5320,294,0,50,91),(-4440,441,0,136,294),
          (-3130,648,0,187,441),(-2680,714,0,401,721),(-2171,761,0,453,837),
          (-1740,689,0,293,374)],X,n=(16,10,5),m=(3,1,1),power=.88)
    mottled(skull,lambda x,y,z:.66-y/1662+.17*sin(z*.011),(.52,.56,.58))
    for s in SIGNS:
        p.curve(bone,[(-5172,272,41*s),(-4073,271,s*788),(-2398,354,s*1099),
                 (-1924,524,s*604)],(45,154),n=(9,6,3),k=(15,8,3))
        if p.hi:
            p.curve(chalk,[(-4912,381,46*s),(-3051,627,273*s),(-2693,1263,s*651),
                 (-2166,1034,s*357)],(34,106),n=(7,5,3),k=(12,6,3))
            p.wire(bone,[(-2673,804,547*s),(-2422,862,s*920),(-2120,795,s*886),
                        (-1958,711,s*504)],[87,157,109,165],n=(9,5,3))
            p.s("Stone.Waterline",(-2304,749,s*794),(157,126,49),n=(10,6,4),m=(6,3,2))
    def spine(t):
        return (-1891+t*7242,385+1030*exp(-((t-.291)*3.679)**2)-193*t,
                -449*t*sin(t*4.52)+84*sin(t*5.5))
    cols=p.q(18,13,7)
    path=[spine(i/cols) for i in range(cols+1)]
    p.wire("Stone.Gypsum",path,[149-(i/cols)*85 for i in range(cols+1)],n=(9,6,4))
    if p.far:
        p.wire(bone,[path[2],add(path[2],(55,208,0)),add(path[2],(121,328,0))],
               [70,61,51],n=3)
    if p.hi:
        for i,c in enumerate(path[:-1]):
            t=i/cols
            h=1.1-t*.73
            p.d(bone,c,184*h,254*h,X,n=(9,6,4),bevel=0)
            p.wire(bone,[c,add(c,(37,204*h,0)),add(c,(112*h,413*h,0))],
                   [81*h,78*h,44*h],n=(6,4,3))
            if p.near and i>9:
                for s in SIGNS:
                    p.rod(chalk,c,add(c,(157,38,s*462*h)),49*h,n=5,bevel=0)
    for i in range(p.q(11,8,4)):
        t=.046+.411*i/(p.q(11,8,4)-1)
        x,y,z=spine(t)
        w=691+369*sin(t*7.3)
        for s in SIGNS:
            fix=124*(sin(i*43+s)+.51)
            p.curve(bone,[(x,y,z),(x+31,y+37,s*w+z),(x+244,625+fix,s*w+z),
                    (x+329+fix,215+fix*.59,s*.533*w+z)],(86,38),
                    n=(7,5,3),k=(10,6,3))


def p_8acc3dc0(p):
    """Freshly peeled poles, tips crossed above an empty space on the lawn."""
    p.hero=(-25,16)
    p.focus((0,1856,0),1200,-34,14)
    green="Sward.Meadow"
    bark="Bark.Sapling"
    light="Bark.Peeled"
    low=p.s("Earth.Humus",(0,103,0),(1659,103,1477),n=(33,18,8),m=(7,5,3),
            warp=.058,foot=.76)
    hill=p.s(green,(0,167,0),(1661,136,1481),n=(37,21,8),m=(9,5,3),warp=.048,foot=.38)
    mottled(hill,lambda x,y,z:.16+.64*sin(.006*z-.003*x)+.15*cos(.008*x),(.4,.61,.53))
    if p.near:
        for i in range(51):
            a=i*2.396
            r=p.rng.uniform(.55,.87)
            x,z=r*cos(a)*1540,r*sin(a)*1360
            for j in range(3):
                tip=p.rng.uniform(302,396)-72*r
                p.wire(green if j%2 else "Paint.Moss",[(x,186,z),
                    (x+(j-1)*34+31,tip,z+p.rng.uniform(-26,29))],[8.5,1.2],n=3)
    # Axes converge at the crotch. Each tree keeps its taper and a few side stubs.
    for i in range(10):
        a=TAU*i/10+.19+.091*sin(i*2)
        r=1046+147*cos(i*7.13)
        top=2293+108*sin(i*2.31)+94*sin(i*16)
        def point(t):
            root=r*(1-t)
            return (root*cos(a)+43*sin(t*7.6+i*3)+36,
                   181+1748*t,root*sin(a)+32*cos(t*8.4-i*7))
        n=p.q(15,9,4)
        knots=[point((top-181)/1748*j/n) for j in range(n+1)]
        stick=p.wire(light if i%4 else bark,knots,[46-j*25/n+4*sin(i+6*j) for j in range(n+1)],
                     n=(9,6,3))
        mottled(stick,lambda x,y,z:.32+.4*cos(y*.017)+.33*sin(z*.027+y*.006),(.41,.36,.22))
        if p.hi:
            for j in range(p.q(3,1,0)):
                c=knots[round((.24+.28*j+.092*sin(i))*n)]
                d=add(c,(cos(i+j)*108,156+sin(9*i)*57,sin(i+j)*127))
                p.wire(bark,[c,add(c,(34*cos(i+j),72,43*sin(i+j))),d],[22,16,7.7],n=(6,4,3))
            if p.near:
                for j in range(4):
                    q=knots[1+(j*3+i)%14]
                    p.s(bark,add(q,(32*cos(j),0,36*sin(j))),(21,54+12*sin(i),23),n=6,m=4,warp=.08)
    if p.hi:
        for i in range(3):
            p.t("Cloth.Flax",(51,1918+i*13,1),92+i*3.28,11,axis=(.09,1,-.04),
                n=(20,12,6),m=(6,4,3))



def p_e35612b9(p):
    """A hired saloon with fabric top, double running boards and an outside spare."""
    from coachwork import WINDOW,tyre,pillar,nose_lamp
    p.hero=(46,18)
    p.focus((1632,904,0),2075,60,21)
    cab="Paint.MidnightCab"
    roof="Hide.Charred"
    trim="Metal.Pewter"
    paving="Stone.Shale"
    p.slab(paving,O,(5110,171 if p.far else 134,2531),224,steps=(2,1,0))
    if p.near:
        for i in range(10):
            for j in range(7):
                if i in (2,3,4,5,6,7) and j in (2,3,4):continue
                x=(i-4.5)*485+(j%2-.5)*190
                p.slab("Stone.Waterline" if (i*2+j)%5==0 else "Earth.Bluff",
                      (x,55,350*(j-3)),(481,p.rng.uniform(39,52),346),33,0,steps=0)
    for s in SIGNS:
        for x in (-1442,1494):
            tyre(p,(x,490,826*s),409,189,s,"spoke",76 if p.near else 64)
            if p.hi:
                a=(-98,116) if x<0 else (-116,82)
                sweep(p,COAL,(x,491,823*s),[(442,-157),(481,-151),(481,146),(449,163)],
                      a,n=(13,9,4),crease=48)
        p.b(COAL,(0,394,s*763),(2267,91,353),29,steps=(2,1,0))
        p.b(trim,(s*2121,494,0),(86,105,1862),23,steps=(2,1,0))
        if p.hi:
            p.b(cab,(-119,600,s*711),(1751,314,66),46,steps=(2,1,0))
            for x in (-1192,-279,558):
                pillar(p,(x,1147,s*682),(x,1838,s*661),82,COAL)
            for x in (-881,-119):
                p.b(trim,(x,1144,722*s),(166,38,82),15,steps=(1,0,0))
            p.b(COAL,(-490,1242,701*s),(2187,59,74),12,steps=1)
            p.b(trim,(-490,1221,s*733),(2189,15,28),4,steps=1)
            p.wire(COLD,[(1598,752,299*s),(1721,912,542*s),(1795,908,578*s)],
                    29,n=(7,4,3))
            nose_lamp(p,(1791,937,568*s),176,True)
            p.b(RED,(-1873,639,s*695),(89,134,121),24,steps=(2,0,0))
            if p.near:
                for j in range(7):
                    p.b(ANTHRACITE,(1015+58*j,993,s*530),(22,236,32),7,roll=-12,steps=1)
                for x in (-1144,-307,531):
                    p.wire(CAST,[(x,1226,s*708),(x,806,s*732),(x-52,478,s*727)],7,n=4)
                p.rod(trim,(543,1241,679*s),(633,1411,873*s),16,n=7,bevel=0)
                p.d(WARM,(637,1433,871*s),64,41,X,n=14,bevel=0)
    p.b(CAST,(0,445,0),(4181,196,1317),37,steps=(2,1,0))
    lower=p.hull(cab,[(457,2473,1348,197,-536,0),(581,2590,1460,225,-582,0),
         (940,2608,1496,201,-582,0),(1255,2496,1419,170,-577,0)],steps=(3,2,0))
    mottled(lower,lambda x,y,z:max(0,(918-y)/531),(.51,.39,.29))
    p.hull(WINDOW,[(1212,2478,1402,146,-596,0),(1819,2315,1331,206,-568,0)],steps=(2,1,0))
    p.hull(roof,[(1764,2638,1544,196,-579,0),(1861,2593,1527,223,-573,0),
                (1924,2258,1322,248,-558,0)],steps=(2,1,0))
    p.hull(cab,[(541,1257,742,157,0,853),(770,1119,729,159,0,859),
             (1749,1028,721,176,0,859),(1881,978,657,154,0,853)],X,steps=(2,1,0))
    p.b(trim,(1896,887,0),(1057,815,106),117,axis=X,steps=(2,1,0))
    if p.hi:
        p.b(ANTHRACITE,(1952,884,0),(916,696,41),114,axis=X,steps=(2,1,0))
        p.d(TREAD,(-1845,1143,0),395,226,X,n=(27,13,5),bevel=28)
        p.d(trim,(-1976,1143,0),266,46,X,n=(18,9,4),bevel=0)
        p.d(COAL,(-2008,1143,0),196,45,X,n=(16,9,4),bevel=0)
        p.b(trim,(1303,1221,0),(1262,23,53),7,steps=1)
        for j in range(p.q(15,7,2)):
            p.b(trim,(1974,884,(j-(7 if p.near else 3))*(57 if p.near else 115)),
                (21,593,17),0,0,steps=0)
        p.b(trim,(2100,457,0),(117,121,448),12,steps=1)
        p.d(trim,(1800,1282,0),54,122,Y,n=(11,7,4))
        if p.near:
            for x in (-1442,1494):
                p.rod(CAST,(x,487,-886),(x,487,886),72,n=9,bevel=0)
            p.b(CAST,(-782,364,0),(1158,143,553),42,steps=2)
            p.wire(CAST,[(1011,397,-331),(-892,313,-351),(-1312,312,-562),
                    (-2148,352,-601)],47,n=8)



def p_d0319107(p):
    """Four bays of an elevated covered walk, seen down its axis."""
    p.hero=(17,9)
    p.focus((0,1838,3020),4210,2,1)
    tile="Tile.Dusk"
    seam="Steel.Scale"
    beam="Paint.Petrol"
    pale="Paint.Fog"
    light="Light.Fluorescent"
    road=7230
    p.slab(beam,(0,92,0),(3330,184,road),68,steps=(0,0,0))
    p.slab(tile,(0,217,0),(3090,106,road),94,steps=(0,0,0))
    p.b(tile,(0,3425,0),(3293,236,road),81,steps=(0,0,0))
    for s in SIGNS:
        p.b(tile,(1520*s,672,0),(263,977,road),74,steps=(0,0,0))
        if p.far:
            p.b(tile,(1560*s,2790,0),(173,1227,road),0,0,steps=0)
            for j in range(5):
                p.b(beam,(1550*s,1700,1775*(j-2)),(193,1190,274),0,0,steps=0)
            continue
        p.b(beam,(1528*s,2960,0),(188,943,road),34,steps=(0,0,0))
        p.b(seam,(1098*s,71,0),(282,215,road),22,steps=(0,0,0))
        p.b(seam,(1369*s,1153,0),(243,98,road),22,steps=(0,0,0))
        p.b(beam,(1354*s,361,0),(179,191,road),32,steps=(0,0,0))
        p.rod(ALU,(1288*s,1325,-3601),(1288*s,1325,3601),49,n=(11,6,3),bevel=0)
        for j in range(4):
            z=1780*(j-1.5)
            # Voussoirs fill the spandrel above each round-headed opening.
            rings=[]
            n=p.q(14,7,4)
            for k in range(n+1):
                a=-pi/2+pi*k/n
                bottom=1751+754*cos(a)
                rings.append([(s*xx,yy,z+754*sin(a)) for xx,yy in
                    [(1438,bottom),(1627,bottom),(1627,2658),(1438,2658)]])
            vous=p.loft(tile,rings)
            mottled(vous,lambda x,y,z:.11+.26*sin(z*.0029)+.18*cos(y*.011),(.35,.4,.5))
            sweep(p,pale,(s*1534,1751,z),[(715,-112),(766,-112),(766,107),(715,107)],
                  (-90,90),axis=X,n=(14,7,4))
            if p.near:
                for d in SIGNS:
                    p.b(pale,(s*1532,1450,z+726*d),(226,629,73),22,steps=0)
                for k in range(6):
                    p.b(beam,(s*1387,758,z-711+281*k),(77,602,41),4,steps=0)
        if p.hi:
            p.b(CAST,(s*433,103,0),(63,146,road),23,steps=0)
            for j in range(5):
                z=(j-2)*1760
                p.b(ALU,(s*1331,1258,z),(113,161,62),17,steps=0)
    for j in range(5):
        z=1762*(j-2)
        if p.hi:
            # The transverse ribs follow a broad arch below the flat roof.
            n=p.q(15,8,5)
            arc=[]
            for i in range(n+1):
                a=-pi/2+i*pi/n
                arc.append([(r*sin(a),2444+h*cos(a),z+d) for r,h,d in
                    ((1398,738,76),(1569,930,76),(1569,930,-76),(1398,738,-76))])
            p.loft(pale,arc,crease=50)
            for s in SIGNS:
                p.b(tile,(s*1526,1732,z),(241,1765,316),46,steps=(0,0,0))
                p.b(pale,(s*1467,1779,z),(157,1403,171),15,steps=(0,0,0))
            p.b(ANTHRACITE,(0,3170,z),(1478,167,293),30,steps=(0,0,0))
        p.b(light,(0,3063 if p.hi else 3275,z),(1281,117,211),44,steps=(1,0,0))
    if p.near:
        for j in range(-8,9):
            z=j*417
            p.b(beam,(0,269,z),(2629,5,11),0,0,steps=0)
            if j%2==0:p.b(beam,(0,11,z),(3210,121,94),11,steps=0)
        p.b(seam,(0,258,0),(18,26,7199),0,0,steps=0)
        for s in SIGNS:
            p.wire(seam,[(s*1197,2912,-3540),(s*1197,2912,3540)],28,n=6)


def p_538df7bf(p):
    """A vacuum-plated dashboard ornament on a slice of padded instrument cowl."""
    p.hero=(27,17)
    p.focus((0,106,15),167,28,19)
    gold="Paint.Golden"
    band="Alloy.Gilt"
    lining="Cloth.Night"
    glass="Glass.Halo"
    # A cut section showing the seam at the base of the inclined windshield.
    body=section(p,GRIP,[(-139,33,0,52,81),(-118,35,0,52,95),
        (0,36,0,52,95),(118,35,0,52,95),(139,33,0,52,81)],
        X,n=(20,10,6),m=(2,1,1),power=.37)
    body.transform(lambda x,y,z:(x,y*.62,z))
    p.slab(ABS,(0,-8.8,0),(254,11,195 if p.far else 183),11,steps=(2,1,0))
    p.b(TREAD,(0,53,-76),(245,17,27),6,steps=(3,1,0))
    def windshield(u,v):
        x=256*(u-.5)
        return (x,51+115*v,-79+48*v+15*(x/123)**2)
    p.skin(glass,windshield,(6,4,2),(16,8,3),4.3,edge="Glass.Shield")
    if p.near:
        p.wire("Glass.Shield",[windshield(i/14,1) for i in range(15)],1.66,n=5)
    if p.hi:
        p.b(ABS,(0,31,93),(213,21,14),6,steps=(3,1,0))
        for j in range(p.q(3,2,1)):
            p.b(WARM,(0,24+j*6,99),(195,2.2,4),.68,steps=1)
        if p.near:
            for s in SIGNS:
                for i in range(11):
                    p.b(TREAD,(s*92,53,-47+8*i),(22,3,3.2),1.2,steps=1)
            with surface_print(p,body,0):
                p.wire(STITCH,[(x,47,0) for x in range(-125,126,10)],.79,n=5)
    with p.group(shift=(0,51,15)):
        p.d(COAL,(0,4,0),48,10,Y,n=(34,15,7))
        p.l(gold,O,[(44,6),(49,9),(50,13),(47,16),(51,31),(53,34),(53,37),(49,39),(46,36),(43,21),(40,9)]
            if p.hi else [(45,7),(53,37)],n=(35,18,7),loop=p.hi,crease=61,bands={3:band,6:band})
        p.s(lining,(0,32,0),(45,19,45),n=(19,12,6),m=(8,5,3))
        for i in range(p.q(8,8,5)):
            with p.group(axis=Y,angle=i*360/p.q(8,8,5)):
                p.curve(gold,[(0,32,47),(0,80,68),(0,67,22),(0,76,1)],(5.7,3.2),
                    n=(8,5,3),k=(12,6,3))
                if p.hi:
                    petal=[(-11,0),(-16,7),(-9,11),(-6,9),(-4,15),(0,21),
                           (4,15),(6,9),(10,12),(16,7),(11,0),(6,-2),(5,-6),(-6,-6)]
                    cutout(p,petal,gold,0,6.8,.07,(1,1,1),c=(0,36,50))
                    p.d(WARM,(0,24,49),6.6,3.4,Z,n=(11,6,4),bevel=0)
                    p.s("Glass.Scout" if i%2 else "Paint.Burgundy",(0,24,51),(4.6,5.2,2.9),n=(9,6,4),m=(5,3,2))
                    if p.near:
                        for j in range(4):
                            a=j*pi/32
                            p.s(gold,(48.1*sin(a),13.78,48.1*cos(a)),(2.4,2.4,2.4),n=6,m=3)
        p.s(band,(0,78,0),(11,10,11),n=(16,8,5),m=(9,5,3))
        p.b(gold,(0,92,0),(5,21,5),1.23,steps=(2,1,0))
        p.b(gold,(0,95,0),(17,5,5),1,steps=(2,1,0))

