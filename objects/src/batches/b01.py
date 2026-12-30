"""Speculative technologies, domestic dreams and field instruments."""
from workshop import *


def p_dc580713(p):  # Airlock wheel, dipped rim, six webs and a keyed bronze hub
    p.hero=(26,43)
    p.focus((68,47,75),140,-32,35)
    p.d(GUN,(0,6,0),62,12,n=(60,24,8))
    p.d(BLACK,(0,14,0),52,6,n=(44,16,6))
    p.l(IRON,O,[(32,15),(33,21),(27,27),(25,56),(27,59),(22,64)] if p.hi
        else [(28,13),(25,71)],n=(44,20,6))
    p.t(RED,(0,48,0),140,(13,14),n=(68,32,10),m=(10,8,4))
    for i in range(6):
        with p.group(angle=i*60,axis=Y):
            p.beam(RED,(0,38,20),(0,48,136),16,11)
            if p.near:
                p.rod(IRON,(0,46,115),(0,47.3,130),9)
                p.rod(RED,(0,45,100),(0,46.8,116),8.9)
                p.screw((0,12,56),3.9,Y)
                p.d(RUST,(0,12,56),5,1.5,n=12)
                p.screw((0,61.8,19),2.25,Y,BRASS)
    if p.hi:
        p.d(BRASS,(0,64,0),18,6,n=(36,16,5))
        p.d(BLACK,(0,68,0),11,5,n=6)
        p.d(SATIN,(0,71,0),6.5,2.7,n=(20,12,6))
    if p.near:
        p.d(IRON,(0,-.3,0),23,1.6,n=20)
        p.d(INK,(0,-1.02,0),12,1.1,n=6)
        for j in range(6):
            x,z=radial(j,6,47)
            p.d(RUBBER,(x,0,z),5,1.2,n=8,bevel=0)
        p.t(BRASS,(0,29,0),25,2)
        p.t(IRON,(0,17,0),47,1.8)
        for i in range(12):
            with p.group(axis=Y,angle=30*i+14):
                p.t(HIDE,(0,48,140),13.4,1.22,X,n=20,m=6)


def p_800b0110(p):  # Nursery blocks with routed edges, mismatched faces and raised letter strokes
    p.focus((-22,60,23),65)
    p.hero=(25,18)
    for i,(x,y,tilt,paint) in enumerate([(-44,22,-1,BLUE),(0,22,0,WINE),(44,22,1,GREEN),
              (-22,65.8,-4,OCHRE),(22,65.8,-4,RED),(0,109.6,6,TEAL)]):
        with p.group((x,y,0),Y,tilt):
            p.b(ASH,(x,y,0),(43.2,44,43),4,2,steps=(4,2,0))
            for side in ([1,-1] if p.near else [1]):
                p.b(paint,(x,y,side*21.5),(37,37,1.22),3,steps=(3,1,0))
                if p.hi:
                    p.b(ASH,(x,y,side*22.04),(32,32,.7),2,steps=(3,0,0))
            if p.hi:
                lines=[(-10,-10,-10,10),(-10,10,0,0),(0,0,10,10),(10,10,10,-10)]
                if i%2: lines=[(-9,-10,0,10),(0,10,9,-10),(-6,-3,6,-3)]
                for x1,y1,x2,y2 in lines:
                    p.b(paint,(x+(x1+x2)/2,y+(y1+y2)/2,22.52),
                        (hypot(x2-x1,y2-y1)+1.2,3.85,.64),1.1,
                        roll=atan2(y2-y1,x2-x1)*180/pi,steps=(2,0,0))
            if p.near:
                for sign in SIGNS:
                    p.b(paint,(x+sign*21.45,y,0),(34,34,1.3),3,axis=X)
                    p.d(ASH,(x+sign*21.9,y,0),13,1.1,X,n=20)
                    p.d(paint,(x+sign*22.5,y,0),8,1,X,n=6)


def p_1bdf8f08(p):  # Floating disc brake with a load-bearing calliper shoe
    p.focus((95,72,11),137)
    p.r(SATIN,(0,157,0),154,102,9,Z,n=(80,32,10))
    p.r(BRASS,(0,157,-3),107,89,10,Z,n=(60,24,8))
    p.r(GUN,(0,157,-5),49,28,18,Z,n=(48,18,6))
    for i in range(6):
        with p.group((0,157,0),Z,i*60):
            p.b(GUN,(4,224,-5),(23,56,10),5,roll=-10)
            if p.hi:
                p.d(IRON,(0,256,3),7.2,7,Z,n=(20,8,4))
                p.d(BLACK,(0,256,6.5),3.5,2,Z,n=6)
            if p.near:
                p.d(INK,(0,195,4),5.6,1,Z,n=16)
                for j in range(3):
                    for r in (118,140):
                        x,y=radial(j,30,r,r*.012)
                        p.d(GUN,(x,y+157,4.55),2.15,.6,Z,n=8,bevel=0)
                        p.d(GUN,(x,y+157,-4.58),2.15,.6,Z,n=8,bevel=0)
    p.slab(BLACK,(0,6,0),(141,12,79),10)
    for j in SIGNS:
        p.b(RED,(0,26,j*18),(122,43,26.5),13)
        if p.hi:
            for x in SIGNS:
                p.d(RED,(x*31,28,j*29),17,12,Z,n=(32,12,6))
                p.screw((x*31,28,j*35),6,(0,0,j))
    if p.near:
        p.bolts(0,0,0,118,54,5,axis=(0,-1,0))
        p.slab(GUN,(0,-.3,0),(71,1.7,32),5,steps=1)
        for r in (113,149):
            p.r(IRON,(0,157,4.45),r+.44,r-.44,.49,Z,n=56,bevel=0)


def p_9a62074a(p):  # Vent grating with staggered folded louvres
    p.focus((97,188,28),153)
    p.b(BLACK,(0,120,-21),(330,240,39),14)
    p.b(GUN,(0,121,0),(303,212,12),10)
    p.b(INK,(0,120,6),(272,184,10),8)
    if p.hi:
        p.border(SATIN,(0,120,9),285,195,12,5)
        p.bolts(0,120,6,286,196,4)
        p.bolts(0,120,-40.5,301,211,5,axis=BACK)
    for x in SIGNS:
        p.b(GREY,(x*133,120,18),(13,185,41),4)
        if p.near:
            p.b(GUN,(x*135,120,39),(5,162,2),2)
            for i in range(3):
                p.screw((x*135,43+i*77,40),3)
    for i in range(8):
        with p.group((0,43+i*22,23),X,-24):
            p.b(IRON,(0,43+i*22,23),(257,6,34),2)
            if p.near:
                p.b(SATIN,(0,41+i*22,39),(256,6,4),1)
                p.b(BLACK,(0,45+i*22,8),(255,5,4),1)
    if p.near:
        for j in range(12):
            p.b(RUBBER,(-110+j*20,120,-41),(9,180,2),2)


def p_ee6a022d(p):  # Field motion detector with a hooded radar screen
    p.focus((-18,142,51),105,-24,13)
    p.b(GRIP,(0,50,0),(64,100,55),13)
    p.slab(GUN,(0,6,0),(74,12,64),7)
    p.b(SAGE,(0,146,0),(164,119,80),16,4)
    p.b(GUN,(0,146,39),(154,105,14),13)
    p.b(RUBBER,(-18,146,45),(109,84,11),12)
    p.b(LENS,(-18,146,50),(96,71,7),13)
    p.b(BLACK,(-17,190,55),(112,7,36),3)
    p.b(GREEN,(0,146,-41),(117,79,16),8)
    p.d(GUN,(60,176,47),14,17,Z)
    p.d(RED,(57,111,47),9,8,Z)
    if p.hi:
        p.b(IRON,(0,204,0),(137,6,53),2)
        for j in range(5):
            p.slab(BOOT,(0,16+j*13,0),(66,6,57),11)
        for j in range(4):
            p.b(BLACK,(56,132+j*7,46),(21,3,5),1)
        for rad in (15,28,41):
            pts=[(-18+sin(a)*rad,119+cos(a)*rad,53.52)
                 for a in [j*pi/24 for j in range(-11,12)]]
            p.wire(GLOW,pts,.52,(6,4,3))
        p.d(GLOW,(-33,139,53.6),2.4,.7,Z,n=12)
        p.bolts(0,146,45.9,139,91,2.8)
    if p.near:
        p.t(BRASS,(60,176,55),11,1.7,Z,n=28)
        p.b(IVORY,(59,181,55.6),(2,9,.8),.6)
        p.b(INK,(0,146,-49),(88,65,2),4)
        p.bolts(0,146,-50,79,56,2.5,axis=BACK)
        for i in range(7):
            p.b(GUN,(0,122+8*i,-51),(57,3.4,4),1)
        for i in range(11):
            p.b(BLACK,(-55+11*i,207,0),(6,1,43),.3)
        for a in range(0,360,20):
            x,y=radial(a,360,13.8)
            p.d(GRIP,(60+x,176+y,50),1.1,7,Z,n=6,bevel=0)
        p.rod(GLOW,(-18,119,53.6),(8,147,53.6),.63,n=5)



def p_ab7fa529(p):  # Faceted prism held by a triangular bronze bezel
    p.focus((0,29,4),24)
    ring=[(-22,0),(22,0),(22,2),(2,36),(-2,36),(-22,2)]
    p.cut(BRASS,ring,7.8)
    with p.group((0,13,0),scale=(.87,.87,1)):
        p.cut("Optics.Cyan",ring,9.6 if p.far else 9.1,edge=GLASS)
    if p.hi:
        for i,mat in enumerate(("Optics.Blue","Optics.Violet","Optics.Cyan",GLOW,AMBER,RED)):
            x=-13.6+5.3*i
            p.cut(mat,[(x,3),(x+4.6,3),(x*.12,27)],.65,4.72)
        for side in SIGNS:
            for x in (-17,17):
                p.screw((x,2.5,side*4.53),1.16,(0,0,side),BRASS)
    p.d(COPPER,(0,36,0),3.6,3)
    p.t(BRASS,(0,42,0),5.8,1.25,Z,(48,20,8))
    if not p.near: p.t(HIDE,(0,49,0),3.3,1,X,n=8,m=4)
    if p.near:
        p.t(HIDE,(0,49,0),3.3,1,X,n=28,m=8)
        for j in range(18):
            p.d(HIDE,(-17+j*2,1.3,3.86),.34,.42,Z,n=8,bevel=0)


def p_86701f98(p):  # Classroom enamel board, discontinuous ink strokes and a clipped marker
    p.hero=(31,14)
    p.focus((83,195,17),256)
    p.b(GUN,(0,196,0),(560,392,25),21)
    p.b(BONE,(0,196,12),(533,364,5),9)
    p.b(OAK,(0,196,-12),(531,363,5),6)
    p.slab(SATIN,(0,22,32),(361,9,50),6)
    p.d(COAL,(83,33,34),9,120,X,n=(24,12,5))
    p.d(RED,(147,33,34),10,36,X,n=(20,12,5))
    if p.hi:
        p.bolts(0,196,12.5,531,362,5.2)
        p.bolts(0,196,-14.5,498,327,5.2,axis=BACK)
        p.border(SATIN,(0,196,13),549,380,16,3.8)
        p.b(IVORY,(59,35,42),(42,8,2),1)
    k=p.q(112,48,16)
    def ink(i,r=128):
        a=i*TAU/k
        rr=r+.026*r*sin(a*4)+.014*r*cos(a*7)
        return (sin(a)*rr,203+cos(a)*rr,14.45)
    p.wire(INK,[ink(i) for i in range(k)],[6.7+3*sin(j*TAU*3/k)+1.1*cos(j*TAU*8/k)
            for j in range(k)],(7,5,3),closed=True,taper=lambda i,x,y:(x,y*.36))
    if p.near:
        for i in range(37):
            a=p.rng.randrange(k)
            r=128+p.rng.uniform(-5,5)
            p.rod(INK,ink(a,r),ink(a,r+p.rng.choice(SIGNS)*p.rng.uniform(8,28)),p.rng.uniform(.5,2.7),n=6,bevel=0)
        for _ in range(32):
            p.d(INK,ink(p.rng.randrange(k),p.rng.uniform(101,162)),p.rng.uniform(.6,3.2),.32,Z,n=7,bevel=0)
        p.b(GUN,(144,43,37),(27,3,6),1)


def p_72dd47d8(p):  # Rocking horse carved in sections, dowels and curved skids
    p.hero=(24,19)
    p.focus((32,67,9),62)
    for z in SIGNS:
        k=p.q(25,11,5)
        p.loft(CHERRY,[[(x,y+(x/65)**2*15,z*16+d) for y,d in ((0,-4),(0,4),(7,4),(7,-4))]
                       for x in [-65+130*i/k for i in range(k+1)]],weighted=True)
        for s in SIGNS:
            p.beam(OAK,(s*38,10,z*16),(s*22,44,z*11),8,11,roll=14)
            p.screw((s*37,12,z*20),2.1,(0,0,z),BRASS)
    p.s(OAK,(0,43,0),(38,16,19),n=(28,12,6),m=(14,7,4))
    p.hull(OAK,[(40,26,27,9,18,0),(53,24,23,8,26,0),(72,15,19,6,31,0)])
    with p.group((38,72,0),Z,-20):
        p.s(CHERRY,(38,72,0),(20,11,11),n=(28,12,6),m=(14,6,4))
        if p.hi:
            for side in SIGNS:
                p.d(DARK,(39,75,10.4*side),2.1,1.5,Z,n=(16,7,4))
                p.d(WALNUT,(52,73,6*side),1.5,2,Z,n=(16,6,3))
            p.t(BOOT,(48,72,0),9,1.2,X,n=(32,14,6),m=(6,4,3))
    for side in (SIGNS if p.hi else [1]):
        p.l(OAK,(28,80,side*5),[(4,-4),(3,6),(.72,10)],n=(16,8,4))
    p.curve(WALNUT,[(-31,46,1),(-52,57,0),(-41,32,0),(-62,28,-2)],(5,2),n=(10,6,3),k=(20,9,3))
    if p.far: p.d(WALNUT,(27,62,0),2.7,55,Z,n=4)
    if p.hi:
        p.s(LEATHER,(-5,56,0),(18,5,17),n=(24,10,5),m=(12,5,4))
        p.d(WALNUT,(27,62,0),2.7,55,Z,n=(20,8,5))
        for i in range(6):
            p.b(WALNUT,(12+i*1.7,55+i*4,0),(7,5,14),2,roll=12)
        for s in SIGNS:
            p.screw((27,62,s*27.5),1.9,(0,0,s),BRASS)
            p.b(BOOT,(-4,46,s*17),(6,24,3.8),1)
            p.t(BRASS,(-4,32,s*17),5,1.3,Z,n=(24,10,6),m=(6,4,3))
    if p.near:
        for i in range(4):
            p.curve(CHERRY,[(-31,45,2+i),(-50,56,3+i),(-39,32,i),(-60+i,27,i)],
                    (1.3,.4),k=14,n=6)


def p_de57d467(p):  # Iris scanner with articulated column and bellows eyecup
    p.focus((-33,148,86),113,27,19)
    p.slab(GUN,(0,10,0),(170,20,156),14)
    p.slab(IRON,(0,2,0),(147,6,134),12)
    if p.hi:
        p.pads((0,-1,0),(120,106),9,5)
        p.slab(GUN,(0,-1,0),(90,2,61),4)
        p.bolts(0,-2,0,75,48,3,axis=(0,-1,0))
        p.text((0,-2,0),'V 24',11,axis=(0,-1,0))
    p.d(IRON,(0,31,0),31,25)
    p.d(BLACK,(0,74,0),20,72)
    p.b(GREEN,(0,149,0),(162,105,103),22)
    p.b(BLACK,(0,149,-52),(139,78,12),9)
    p.d(GUN,(-26,153,63),44,31,Z)
    p.l(GRIP,(-26,153,74),[(42,0),(36,12),(39,20),(47,29),(45,34),(35,34),(28,15)]
         if p.hi else [(40,0),(46,32),(31,32)],Z,n=(50,24,8))
    p.d(LENS,(-26,153,88),28,7 if p.hi else 30,Z)
    p.d(BRASS,(52,162,55),16,14,Z)
    if p.hi:
        p.t(SATIN,(-26,153,72),44,2.1,Z,n=(48,18,8),m=(6,4,3))
        p.t("Optics.Cyan",(-26,153,93),21,2.5,Z,n=(40,16,8),m=(8,4,3))
        p.d("Optics.Violet",(-26,153,93),15,5,Z)
        p.d(LENS,(-26,153,96),9,2.7,Z)
        p.b(RUBBER,(52,117,52),(39,16,6),4)
        p.d(GLOW,(51,117,55),4.5,2,Z,n=(16,8,4))
        p.d(GUN,(0,90,0),25,21)
        p.bolts(0,149,-58,119,60,4,axis=BACK)
        p.bolts(0,149,51.5,139,84,3.5)
    if p.near:
        for i in range(9): p.b(GUN,((i-4)*12,149,-58),(6,37,3),1)
        p.ticks((52,162,51.6),23,24)
        p.b(INK,(56,167,62),(3,12,1.2),1,roll=-36)
        for y in (44,49,85): p.t(BRASS,(0,y,0),20,1.35,n=28,m=6)
        for i,j in corners(66,60): p.screw((i,20,j),4,Y)


def p_a221a1cb(p):  # Empty pram on four wheels, crossed frame and folding hood
    p.hero=(31,18)
    p.focus((-205,647,173),495,-27,24)
    for x,z in corners(255,204):
        p.r(GRIP,(x,112,z),112,79,38,Z,n=(44,18,6),start=pi/p.q(44,18,6))
        if p.hi:
            p.d(GREY,(x,112,z),83,21,Z,n=(28,12,6))
            p.d(SATIN,(x,112,z),32,51,Z,n=(20,10,5))
            p.screw((x,112,z+(25 if z>0 else -25)),11,Z if z>0 else BACK,BRASS)
        else:
            p.b(IRON,(x,112,z),(166,22,28),0)
    for x in SIGNS:
        for z in SIGNS:
            p.beam(IRON,(x*255,112,z*192),(-x*234,418,z*149),22,28)
        if p.hi:p.d(SATIN,(x*255,112,0),13,402,Z,n=(16,8,5))
    p.hull(DENIM,[(390,522,310,85),(434,621,352,115),(604,711,401,120),
                  (605,665,354,103),(448,560,294,86)],steps=(6,2,0),bands={2:HIDE,3:CANVAS})
    if p.hi:
        p.border(HIDE,(0,605,0),691,379,110,14,Y,n=(8,4,3))
        p.slab(LINEN,(15,451,0),(523,47,282),78)
    p.skin(DENIM,lambda u,v:(-80-265*cos(v*pi*.5),602+252*sin(v*pi*.5)+22*sin(pi*u),
                              (u-.5)*(352-28*v)),(17,8,3),(8,4,2),14,back=CANVAS)
    for z in SIGNS:
        p.rod(IRON,(-285,555,158*z),(-513,828,197*z),14,n=(16,7,4))
        if p.hi:
            p.d(IRON,(-83,567,z*194),32,20,Z,n=(24,10,6))
            p.wire(HIDE,[(-80-265*cos(v*pi/20),602+252*sin(v*pi/20),z*(176-14*v/10))
                         for v in range(11)],11,n=(8,4,3))
            for i in (1,4,7,10):
                p.rod(SATIN,(-83,567,z*191),(-80-265*cos(i*pi/20),604+252*sin(i*pi/20),
                       z*(176-14*i/10)),6,n=(9,4,3))
    p.d(BOOT,(-513,828,0),22,421,Z,n=(22,8,4))



def p_944d93f4(p):  # Paired bell alarm clock with both hands at twelve
    p.focus((20,121,25),108,22,19)
    p.d(TEAL,(0,81,0),70,55,Z,n=(64,28,10))
    p.d(BONE,(0,81,28),63,5,Z,n=(56,24,9))
    p.d(GUN,(0,81,-28),56,6,Z,n=(36,17,6))
    for i in SIGNS:
        p.beam(BRASS,(i*28,28,0),(i*46,7,0),10,14)
        p.slab(BOOT,(i*46,4,0),(22,8,31),8)
        p.rod(BRASS,(i*26,135,0),(i*43,163,0),4,n=(16,8,4))
        with p.group((i*41,153,0),Z,-i*27):
            p.l(TEAL,(i*41,153,0),[(30,-5),(30,1),(27,9),(20,16),(10,20),(5,20)]
                if p.hi else [(30,-5),(19,19)],n=(32,14,6))
            p.d(BRASS,(i*41,174,0),6,6,n=(16,7,4))
    p.b(INK,(0,103,31),(4,57,2),1)
    if p.far: p.b(BRASS,(0,72,-36),(42,9,16),0)
    if p.hi:
        p.t(BRASS,(0,81,28),64,4,Z,n=(64,24,8),m=(8,4,3))
        p.d(GUN,(0,81,33),5.5,6,Z,n=(20,8,5))
        p.d(BRASS,(0,158,0),6,19)
        p.d(BLACK,(0,167,0),8,18,X,n=(20,8,4))
        for j in range(12):
            x,y=radial(j,12,55)
            p.b(GUN,(x,y+81,30.6),(3.6,9,1),0,0,roll=-30*j)
        for i in SIGNS:
            p.d(BRASS,(i*21,72,-35),9,12,Z,n=(18,8,4))
            p.b(IRON,(i*21,72,-41),(23,7,4),2,roll=i*25)
    if p.near:
        p.ticks((0,81,30.6),61,60,360,GUN,length=.066)
        p.b(RED,(0,97,32.1),(1.5,55,1),.45)
        for j in (3,6,9,12):
            x,y=radial(j,12,43)
            p.text((x,y+81,30.57),str(j),10,pale=True)
        for j in range(3):
            x,y=radial(j,3,45)
            p.screw((x,y+81,-31),3.3,BACK)


def p_995cb44b(p):  # Hinged medical panel with a monochrome vital-sign display
    p.focus((-41,141,40),164)
    p.slab(GUN,(0,11,0),(265,22,161),15)
    p.slab(BONE,(0,32,0),(272,29,168),16)
    p.b(GREY,(0,82,-33),(87,94,58),13)
    with p.group((0,133,0),X,-14):
        p.b(BONE,(0,147,0),(315,179,52),23,6)
        p.b(GUN,(-30,147,26),(220,143,12),17)
        p.b(LENS,(-30,147,32),(202,126,5),13)
        p.b(SAGE,(117,151,27),(55,139,8),10)
        p.d(RED,(116,109,32),18,11,Z)
        if p.hi:
            p.bolts(0,147,26,288,148,4.1)
            p.b(GUN,(0,146,-26),(207,101,9),12)
            p.bolts(0,146,-30.5,187,88,4,axis=BACK)
            for i in range(3):
                p.b(GRIP,(116,146+24*i,31),(30,14,6),3)
            for j in range(2):
                pts=[(x,123+j*44+dy,34.45) for x,dy in [(-115,0),(-87,0),(-79,7),
                     (-72,-10),(-63,27),(-54,-5),(-45,0),(4,0),(16,4),(23,0),(48,0)]]
                for a,b in zip(pts,pts[1:]):
                    p.rod(GLOW if j else 'Optics.Cyan',mix(a,b,-.025),mix(a,b,1.015),1.22,n=(7,4,3),bevel=.3)
            p.text((30,193,34.6),"72 BPM",14)
            p.text((116,201,34.1),"02",10)
            for i in range(6):
                p.b(BLACK,(12*i-40,119,-31),(7,18,3),2)
    if p.near:
        for x in (-96,93):
            p.slab(GRIP,(x,46,11),(53,4,58),6)
        p.d(BRASS,(0,91,-65),18,16,Z,n=20)


def p_3aa77ba6(p):  # Swipe reader with a recessed keypad and access light
    p.b(GUN,(0,80,0),(90,160,32 if p.far else 29),9)
    p.b(GRIP,(0,80,15),(84,151,9),7)
    p.b(COAL,(-7,111,21),(57,67,8),8)
    p.b(SATIN,(33,80,20),(13,150,16),5)
    p.b(INK,(24,80,19),(5,144,5),1)
    p.b(RED,(-7,137,25),(34,5,2),2)
    p.b(GUN,(-7,43,20),(54,62,5),4)
    if p.hi:
        for i,k in enumerate("123456789*0#"):
            x,y=-23+16*(i%3),64-14*(i//3)
            p.b(RED if i==9 else GREEN if i==11 else BLACK,(x,y,23),(14,12,5),2.5,
                steps=(2,0,0))
            p.text((x,y,25.54),k,8)
        p.bolts(0,80,-14.5,69,138,3,axis=BACK)
        p.b(GUN,(0,80,-15),(38,68,4),6)
        p.border(IRON,(-7,104,25),36,26,4,.88,n=(6,4,3))
        for j in range(4):p.b(GREY,(-8,98+j*4,25),(24,1.7,1.2),.5)
        p.bolts(-8,80,19.5,51,141,1.9)
        p.text((-7,126,25),"ACCESS",6)
    p.focus((-7,45,26),83,-27,32)


def p_6f2e6fc3(p):  # Retractable lancet, spring collar, shallow grip flutes
    p.hero=(37,13)
    p.focus((0,88,3),53,22,24)
    p.l(BONE,O,[(10,0),(11,1),(11,14),(10,16),(10,65),(12,67),(12,78),
          (11.4,79)] if p.hi else [(11,0),(11,79)],n=(48,18,8))
    p.d(TEAL,(0,81,0),12.1,7)
    p.l(IRON,O,[(10,84),(10,88),(5.5,97),(5.3,101),(4.7,102)] if p.hi else
        [(10,83),(5,102)],n=(40,18,7))
    p.d(BLACK,(0,102,0),3,2,n=(32,14,5))
    p.b(RED,(0,50,10),(9,18,4),4)
    if p.hi:
        for y in (12,17,64,88):p.d(GUN,(0,y,0),11.15 if y<16 else 10.22,1.4,n=(32,12,5))
        p.text((0,27,10),"05",4)
        p.t(BRASS,(0,101,0),5.22,.44,n=(35,16,6),m=(6,4,3))
    if p.near:
        for j in range(25):
            x,z=radial(j,25,11.9)
            p.d(GRIP,(x,73,z),.57,8,n=8,bevel=.16)
        for j in range(6):p.b(GREY,(0,45+j*2,11.99),(6,.56,.28),.12)
        p.d(SATIN,(0,0,0),7,.7,n=24)
        p.screw((0,-.35,0),1.4,(0,-1,0))


def p_30a16e09(p):  # Neural interface plug with two rows of contacts, crimp and curved cable
    p.hero=(28,28)
    p.focus((0,18,36),57,30,28)
    p.b(GRIP,(0,16,0),(57,34 if p.far else 32,52),8)
    p.b(GUN,(0,16,24),(60,31,14),7)
    p.b(BRASS,(0,16,35),(47,22,13),7)
    p.b(BLACK,(0,16,41),(42,17,4),6)
    p.d(BLACK,(0,16,-36),13,25,Z)
    p.curve(GRIP,[(0,16,-46),(0,9,-130),(118,5.4,-76),(92,8.1,8)],6.2,
            n=(16,8,4),k=(36,15,9))
    p.d(GUN,(92,8.1,8),8,15,(0,0,1))
    if p.hi:
        p.bolts(0,16,31,51,19,2.3)
        for i in range(7):
            for j in SIGNS:
                p.d(BRASS,((i-3)*5,16+j*3.6,43.4),1.48,2,Z,n=(12,6,4))
        for z in range(5):p.d(GUN,(0,16,-28-4*z),14.4-.25*z,2,Z,n=(24,10,4))
        p.b(IRON,(0,16,-23),(59,31,6),6)
        p.b(COAL,(0,32,1),(31,3,23),3)
        p.b(RED,(0,33,9),(23,2,3),1)
        p.text((0,33.5,0),"IN",7,Y,roll=180)


def p_de44c1c9(p):  # Sectioned wrist coupling, bundled tendons and hinge ears
    p.focus((0,93,13),91,-32,41)
    p.l(BONE,O,[(50,0),(51,4),(42,40),(38,43),(38,54)] if p.hi else [(50,0),(38,54)])
    p.d(GUN,(0,55,0),39,11)
    p.d(BRASS,(0,61,0),33,6)
    p.d(BLACK,(0,76,0),21,27)
    p.d(IRON,(0,92,0),31,10)
    p.r(GUN,(0,100,0),30,18,11)
    for side in SIGNS:
        p.b(IRON,(side*23,108,0),(11,29,23),3)
        p.d(IRON,(side*23,122,0),12,12,X,n=(24,10,5))
        p.d(BRASS,(side*29,122,0),7,4,X,n=(16,8,4))
        p.screw((side*31,122,0),4,(side,0,0),BLACK)
    if p.hi:
        for i in range(10):
            x,z=radial(i,10,26)
            p.rod(COPPER if i%2 else GRIP,(x,63,z),(x*.93,89,z*.93),3,n=(12,6,4))
            p.screw((x*.91,105.5,z*.91),2.3,Y)
        p.d(GRIP,(0,97,0),15,5)
        for i in range(3):
            p.t(GUN,(0,13+8*i,0),49-2*i,1.76,n=(36,16,6),m=(6,4,3))
        p.d(GUN,(0,0,0),35,2)
        p.d(BRASS,(0,-1,0),21,1.8)



def p_741fab95(p):  # Single asymmetrical listening piece with silicone bud and mic ports
    p.focus((3,21,3),23,26,23)
    p.hero=(46,22)
    p.hull(BONE,[(0,8,9,3,0,0),(1,9,10,3.8,0,0),(18,10,12,4,1,0),
                 (25,12,15,5,1,0),(29,10,12,4,1,0)])
    p.s(BONE,(1,26,0),(8.5,9,9.2))
    p.d(BRASS,(8,26,0),6.4,6,X)
    p.l(RUBBER,(10,26,0),[(4,0),(6.8,1),(7,2),(6.5,4),(5,6),(3.5,6),(3.4,4)]
        if p.hi else [(6.7,0),(4,6)],X)
    if p.hi:
        p.d(GUN,(14,26,0),3.44,1,X)
        p.d(GUN,(-6.9,27,0),4.9,1.6,X)
        p.d(BRASS,(-7.5,27,0),3.7,.84,X)
        p.d(INK,(-8,27,0),2.9,.63,X)
        p.b(BLACK,(.6,6,5),(3.9,6.5,1.2),1.5)
        p.slab(BRASS,(0,1,0),(9.3,1.3,10.3),3.95)
        p.d(RED,(1,13,5.8),.97,.49,Z,n=(18,8,4))
        for i in range(4):
            p.d(INK,(.5,4+i*1.3,5.63),.51,.28,Z,n=(12,6,4))
        if p.near:
            for j in range(8):
                y,z=radial(j,8,2.12)
                p.d(INK,(14.54,26+y,z),.44,.22,X,n=8,bevel=0)


def p_f90e7384(p):  # Mechanical wristwatch laid with the straps extended
    p.hero=(22,52)
    p.focus((0,14,0),52,20,58)
    p.d(IRON,(0,5,0),20,10)
    p.d(BRASS,(0,10,0),20.4,3.2)
    p.d(LENS,(0,12,0),17.7,1.6)
    for sign in SIGNS:
        p.slab(LEATHER,(sign*59,5,0),(84,5.5,21),5)
        p.slab(GUN,(sign*20,5,0),(10,7,25),3)
        if p.hi:
            p.d(IRON,(sign*21,5,0),1.4,27,Z,n=(16,8,4))
            for side in SIGNS:
                p.rod(HIDE,(sign*26,7.71,side*8),(sign*96,7.71,side*8),.43,n=(6,4,3))
            if p.near:
                for i in range(8):
                    for side in SIGNS:
                        p.slab(CANVAS,(sign*(31+i*8),8.07,side*8),(4.2,.34,.5),.09)
    p.b(BRASS,(-106,5,0),(15,3.6,25),1)
    p.d(BRASS,(0,6,21),4,6,Z,n=(28,10,5))
    if p.hi:
        p.slab(BOOT,(-106,6,0),(10,2.2,19),1)
        p.b(BRASS,(-106,7.1,0),(16,1.1,1.45),.4)
        p.slab(HIDE,(-80,8,0),(6,2,23),1)
        p.t(SATIN,(0,12,0),18.5,1,n=(52,20,6),m=(8,4,3))
        for i in range(12):
            x,z=radial(i,12,15)
            p.slab(BONE,(x,12.87,z),(1,.3,2.6),.3,roll=i*30,steps=(1,0,0))
        for a,h,mat,y in [(35,13,BRASS,13.09),(-53,10,IVORY,13.4),(168,16,RED,13.62)]:
            p.slab(mat,(sin(radians(a))*h*.39,y,cos(radians(a))*h*.39),
                   (.54 if mat==RED else 1.2,.42,h),.11,roll=a)
        p.d(BRASS,(0,13.5,0),1.6,1.55,n=(16,6,4))
        for i in range(6):
            p.d(INK,(51+7*i,7.76,0),1.28,.39,n=(12,6,4))
        p.d(GUN,(0,0,0),16,1)
        p.ticks((0,12.88,0),17,60,360,IVORY,Y,.069)
    else:
        p.d(BRASS,(0,13,0),3,3,n=5)


def p_b1c54378(p):  # Silver bars in individual leather loops on a weight belt
    p.hero=(25,30)
    p.focus((29,54,15),123)
    p.b(LEATHER,(0,46,0),(333,84,12),13)
    for i in range(4):
        x=-116+i*63
        p.hull(SATIN,[(0,56,39,5,x,23),(6,59,41,5,x,23),(88,55,40,5,x,23),(94,49,34,5,x,23)])
        p.b(HIDE,(x,37,43),(61,28,4),2)
        p.text((x,68,43),"999",11)
        for j in SIGNS:
            p.b(HIDE,(x+j*29,37,23),(4,28,41),1)
            p.screw((x+j*24,37,45),3,Z,BRASS)
    p.b(BRASS,(134,44,8),(59,72,8),7)
    p.b(BOOT,(135,44,12),(47,61,6),5)
    if p.hi:
        p.b(BRASS,(121,45,16),(39,6,6),2)
        for i in range(6):p.d(GUN,(31-i*29,46,-6),6,2,Z,n=(16,8,4))
        p.bolts(0,46,-6,288,58,4,axis=BACK)


def p_7991345f(p):  # Pre-crime lottery ball in a shallow catch cup
    p.hero=(31,26)
    p.focus((0,44,29),46,-22,24)
    p.l(GUN,O,[(29,0),(32,2),(32,6),(29,8),(27,16),(29,19),(26,21),(21,19),(18,13)]
        if p.hi else [(31,0),(29,19),(21,19),(18,13)])
    ball=p.s(CHERRY,(0,43,0),(33,33,33),n=(52,24,9),m=(31,14,7))
    n=p.q(52,24,9)
    for idx,face in enumerate(ball.faces):
        i,j=divmod(idx,n)
        if len(face.ids)!=4: continue
        u,v=j/n,i/p.q(31,14,7)
        w,h=1/n,1/p.q(31,14,7)
        face.uv=((u,v),(u+w,v),(u+w,v+h),(u,v+h))
    p.t(BRASS,(0,18,0),28,1.9,n=(48,20,8),m=(8,4,3))
    if p.hi:
        p.t(BLACK,(0,4,0),31.7,1.21,n=(48,16,8),m=(8,4,3))
        p.b(WALNUT,(0,43,31.7),(27,9,4.2),2)
        p.text((0,43,33.83),"A.ROE",6)
        for i in SIGNS:
            p.d(BRASS,(i*11.8,43,33.88),1.03,.56,Z,n=(12,6,4))


def p_a1e4e6cd(p):  # Lunar rover tyre with transverse steel cleats and wheel hub
    p.hero=(34,41)
    p.focus((128,169,67),285,-24,43)
    p.l(GRIP,O,[(218,0),(247,15),(263,42),(263,136),(247,170),(208,182),(147,166),(144,22),(193,0)]
        if p.hi else [(256,0),(258,171),(146,174),(146,0)],loop=True,n=(64,30,12))
    p.d(GUN,(0,98,0),151,103)
    p.r(IRON,(0,146,0),160,125,27,n=(44,16,7))
    p.d(SAGE,(0,147,0),84,43)
    p.d(BRASS,(0,168,0),56,37,n=(12,8,6))
    if p.hi:
        count=p.q(36,22,10)
        for i in range(count):
            with p.group(axis=Y,angle=i*360/count):
                p.b(IRON,(0,89,262),(16,138,10),4,roll=13 if i%2 else -13,steps=(1,0,0))
        for j in range(8):
            x,z=radial(j,8,106)
            p.d(BLACK,(x,149,z),16,6,n=(16,7,4))
            x,z=radial(j,8,65)
            p.d(SATIN,(x,169,z),10,12,n=6)
        p.d(IRON,(0,47,0),103,19,n=(36,12,6))
        p.d(BLACK,(0,37,0),53,14,n=(28,12,6))
        p.t(RUBBER,(0,176,0),187,6,n=(48,20,6),m=(6,4,3))



def p_246b3595(p):  # Adjustable dream research band with staggered electrodes
    p.hero=(35,37)
    p.focus((0,34,97),120,23,23)
    p.r(BOOT,(0,23,0),102,91,44,n=(60,28,10))
    p.b(BONE,(0,31,100),(87,62,32),16)
    p.b(GREY,(0,31,116),(70,46,8),9)
    p.d(TEAL,(0,31,120),17,10,Z)
    p.d(GLOW,(0,31,125),7,3,Z)
    for s in SIGNS:
        p.d(IRON,(101*s,24,0),24,18,X,n=(28,12,6))
        p.d(BRASS,(112*s,24,0),15,10,X,n=(24,10,5))
        p.screw((117*s,24,0),6,(s,0,0))
    if p.hi:
        for i in range(8):
            with p.group(axis=Y,angle=i*45+22.5):
                p.b(HIDE,(0,22,91),(28,31,13),5)
                p.d(COPPER,(0,22,85),11,5,Z,n=(16,7,4))
        p.bolts(0,31,120,57,34,2.7)
        p.b(GUN,(0,23,-102),(59,41,9),7)
        p.t(GRIP,(0,44,0),97,5,n=(48,22,8),m=(8,4,3))
        p.t(GRIP,(0,4,0),97,4,n=(48,22,8),m=(8,4,3))
        if p.near:
            for i in range(5):
                p.b(INK,((i-2)*8,23,-107),(4,23,3),1)
            p.text((0,58,116),"REM",5)


def p_021fc6d0(p):  # Cortical recording cap, sprung ribs and stacked induction coils
    p.hero=(32,28)
    p.focus((-52,99,28),144)
    p.r(GUN,(0,13,0),108,89,26,n=(56,24,9))
    p.r(GRIP,(0,27,0),106,91,11,n=(48,22,8))
    k=p.q(20,10,4)
    for i in range(4 if p.hi else 2):
        with p.group(axis=Y,angle=(45 if p.hi else 90)*i):
            path=[(98*cos(pi*j/k),25+112*sin(pi*j/k),0) for j in range(k+1)]
            p.wire(BLACK,path,7,(8,5,3))
            if p.near:
                p.wire(COPPER,[(x,y,6.6) for x,y,z in path],2.8,6)
                for s in SIGNS:
                    p.screw((108*s,16,0),4.3,(s,0,0))
    p.d(GRIP,(0,136,0),30,17)
    p.d(IRON,(0,146,0),20,9)
    if p.hi:
        for y,r in ((55,94),(80,83),(103,66)):
            p.t(COPPER,(0,y,0),r,3,n=(48,24,8),m=(8,4,3))
        for j in SIGNS:
            p.b(BOOT,(78*j,20,63),(28,32,24),4,roll=8*j)
            p.d(RED,(78*j,20,77),9,8,Z,n=(18,8,4))
        p.t(BRASS,(0,145,0),21,2.5,n=(32,14,6),m=(6,4,3))
        p.d(RED,(0,151,0),12,5,n=(20,8,4))


def p_c4488538(p):  # Moulded Bakelite payphone receiver with captive lead
    p.focus((-92,43,7),109,-25,54)
    p.hero=(24,34)
    for i in SIGNS:
        p.l(GRIP,(i*93,0,0),[(30,0),(36,2),(37,7),(35,11),(33,13),(32,28),
            (27,38),(19,42)] if p.hi else [(35,0),(32,28),(21,41)],n=(44,18,8))
        if p.hi:
            p.t(GUN,(i*93,12,0),33,2.35,n=(36,18,8),m=(6,4,3))
            p.d(BLACK,(i*93,0,0),27,2,n=(36,16,6))
            for j in range(7):
                x,z=radial(j,7,15)
                p.d(INK,(i*93+x,-1,z),3.1,1,n=(10,5,4),bevel=0)
            p.d(INK,(i*93,-1,0),5,1,n=(12,6,4))
    steps=p.q(24,9,5)
    profiles=[]
    for i in range(steps+1):
        t=i/steps
        x=212*t-106
        u=abs(2*t-1)
        profiles.append((x,34+10*u**3-14*u**22,26+10*u**4-11*u**22,10,
                         0,36+19*sin(pi*t)-4*u**12))
    p.hull(COAL,profiles,axis=X,steps=(4,1,0),weighted=True)
    p.d(GUN,(127,19,0),9,22,X,n=(20,9,4))
    p.curve(BOOT,[(133,19,0),(187,20,-2),(164,6,79),(100,6,72)],5,n=(12,7,4),k=(25,10,5))
    if p.near:
        for i in range(5):p.d(IRON,(128+2.5*i,19,0),9.7-i*.71,1.9,X,n=24)
        p.text((0,68,0),"01",12,Y,roll=180)
        for s in SIGNS:
            p.t(GUN,(s*93,6,0),36.5,1.3,n=36,m=6)
            p.t(COAL,(s*93,24,0),32.8,1.24,n=36,m=6)
        p.rod(GUN,(102,6,72),(92,6,71),6,n=16)


def p_f1a02fa9(p):  # Hydraulic ram with banjo fitting and forked clevis
    p.focus((0,231,12),155,-35,20)
    p.slab(GUN,(0,9,0),(96,18,82),9)
    p.d(RUST,(0,82,0),37,135)
    p.d(BLACK,(0,28,0),41,19)
    p.d(GUN,(0,145,0),41,22)
    p.d(SATIN,(0,205,0),22,112)
    p.d(BRASS,(0,256,0),28,17,n=(12,12,6))
    for s in SIGNS:
        p.b(GUN,(0,277,s*18),(46,47,14),7)
        p.d(GUN,(0,299,s*18),23,15,Z,n=(32,14,5))
    p.d(BRASS,(0,299,0),12,68,Z,n=(28,12,6))
    p.curve(COPPER,[(35,33,0),(65,33,0),(65,143,0),(35,143,0)],5.5,n=(10,6,3),k=(21,10,4))
    if p.hi:
        for y in (33,143):
            p.d(BRASS,(40,y,0),10,15,X,n=6)
        for x,z in corners(29,29):p.d(IRON,(x,87,z),4,150,n=(12,6,4))
        p.t(BRASS,(0,155,0),31,4.3,n=(44,15,6),m=(8,4,3))
        p.bolts(0,0,0,72,58,5,axis=(0,-1,0))
        p.d(IRON,(0,299,35),15,4,Z,n=(20,9,4))
        p.screw((0,299,37),7,Z)
        for j in range(4):p.d(GUN,(0,78+j*7,0),38,3,n=(32,12,6))


def p_1ef006f9(p):  # Station supply regulator with return tube and dial
    p.focus((0,137,24),113,29,22)
    p.d(GUN,(0,7,0),52,14)
    p.d(BRASS,(0,23,0),36,25,n=(12,12,6))
    p.d(RUST,(0,58,0),27,52)
    p.d(BRASS,(0,65,0),21,129,X,n=(32,14,5))
    p.d(GUN,(0,96,0),16,42)
    p.d(GUN,(0,156,0),51,28,Z,n=(52,20,8))
    p.d(BONE,(0,156,15),45,7,Z,n=(48,20,8))
    p.b(RED,(8,166,19),(3,55,2),1,roll=-32)
    for i in SIGNS:
        p.d(IRON,(62*i,65,0),25,29 if p.far else 23,X,n=6)
    p.d(RED,(-78,65,0),30,19,X,n=(32,16,6))
    if p.hi:
        p.t(BRASS,(0,156,16),45,4,Z,n=(60,20,6),m=(9,4,3))
        p.ticks((0,156,18.6),41,41,270,GUN,length=.18)
        p.d(GUN,(0,156,20),5,5,Z,n=(20,9,4))
        p.text((0,135,18.6),"O2",10,pale=True)
        p.text((0,177,18.6),"120",7,pale=True)
        p.d(SATIN,(0,156,-14),35,6,Z)
        p.screw((0,156,-17),9,BACK)
        p.r(SATIN,(76,65,0),17,11,13,X,n=(24,12,4))
        p.d(INK,(74,65,0),12,4,X,n=(24,10,4))
        for j in range(8):
            y,z=radial(j,8,29)
            p.d(RED,(-78,65+y,z),3.2,15,X,n=(10,5,3))


def p_8a6ac7c5(p):  # Leather boot planter, welt, patched tongue, six eyelets and a young shoot
    p.hero=(29,20)
    p.focus((51,230,2),167,28,33)
    p.hull(GRIP,[(0,274,102,48),(10,283,111,51),(20,283,111,51)],steps=(9,3,1))
    p.hull(HIDE,[(17,279,109,49),(29,278,107,49),(53,269,105,48),(67,243,102,45,6,0),
           (79,173,96,41,38,0),(109,124,96,43,70,0),(188,119,100,46,78,0),
           (193,111,90,43,78,0),(163,94,79,36,78,0)] if p.hi else
           [(17,279,109,49),(61,260,104,47),(85,155,94,39,51,0),(190,117,97,45,78,0)],
           steps=(8,3,1),bands={0:LEATHER,6:BOOT,7:LEATHER})
    p.s(SOIL,(78,180,0),(54,19,45),n=(24,12,6),m=(10,6,4),warp=.07)
    p.curve("Flora.Stalk",[(77,191,0),(52,222,0),(89,260,-1),(63,294,0)],
            (3.6,1.5),n=(9,6,3),k=(18,9,4))
    p.leaf((69,232,0),(-6,263,8),44,16,axis=(.14,.53,1))
    p.leaf((71,257,0),(124,289,14),42,13,axis=(.14,-.56,1))
    p.leaf((67,285,0),(36,321,-8),25,7,axis=(.34,0,1))
    if p.hi:
        p.border(LEATHER,(0,23,0),277,108,49,2.5,Y,n=(7,4,3))
        p.border(BOOT,(78,190,0),115,97,44,4,Y,n=(8,4,3))
        for s in SIGNS:
            p.b(LEATHER,(45,138,s*44),(41,92,7),8,roll=-7)
            for i in range(4):
                x,y=27+i*3,109+19*i
                p.d(BRASS,(x,y,s*48),5,4,Z,n=(14,7,4))
                p.d(INK,(x,y,s*50),2.7,1.4,Z,n=(10,6,3))
        if p.near:
            for j in range(3):
                p.curve(BOOT,[(27+3*j,109+19*j,-48),(1+3*j,116+19*j,-32),
                       (1+3*j,121+19*j,32),(30+3*j,128+19*j,48)],2.5,k=16,n=7)
            for j in range(10):
                p.slab(RUBBER,(-113+25*j,0,0),(14,5,65),3,steps=2)
            p.b(LEATHER,(110,98,-39),(29,92,8),6,roll=8)
            p.b(LEATHER,(110,98,39),(29,92,8),6,roll=8)
            p.curve(LEATHER,[(129,164,0),(168,182,0),(135,223,0),(120,187,0)],6,k=12,n=8)

