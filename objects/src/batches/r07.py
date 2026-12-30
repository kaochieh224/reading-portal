"""Hand props and instruments. All printed motifs are original. Dimensions in mm."""
from metalwork import *


def open_blade(p):
    p.hero=(28,67)
    p.focus((-50,16,1),131,12,64)
    horn="Resin.Horn"
    h=8.55
    # Dark horn with chased silver flourishes between the bolsters.
    outline=[(-58,-6),(-54,-10),(-21,-8),(19,-8),(49,-10),(58,-6),
             (58,6),(50,10),(15,8),(-20,8),(-56,10),(-58,7)]
    cutout(p,outline,WARM,h,6.86,.018,(5,2,1),Y,(-54,0,0),binding=COLD)
    profile=[(-43,-8),(-18,-6.88),(0,-6.8),(27,-7.5),(43,-7.4),(46,-5),
             (46,6),(42,8),(18,7),(-8,6.73),(-43,8),(-46,6),(-46,-6)]
    for s in SIGNS:
        side=h+s*5.87
        scale=cutout(p,profile,horn,side,5.36,.054,(5,2,1),Y,(-54,0,0),binding=ABS)
        mottled(scale,lambda x,y,z:.54+.31*cos(.45*x+z*.71),(.62,.49,.38))
        for x in (-106,-2):
            p.slab(WARM,(x,h+5.82*s,0),(13.4,5.4,19),3.5)
        if p.hi:
            for x in (-105,-91,-37,-2):
                p.d(COLD,(x,h+s*8.45,0),1.63,1.33,n=(12,6,3))
            for j in range(p.q(7,4,1)):
                x=-94+j*p.q(9.2,15,21)
                y=h+s*8.42
                # Mirrored chased leaves next to the narrow spine.
                for t in SIGNS:
                    p.curve("Nickel.Smoked",[(x,y,.3*t),(x+6,y,1.61*t),(x+7,y,6.9*t),(x+11,y,4.33*t)],
                            (.72,.27),n=(5,3,3),k=(7,4,2))
                if p.near:
                    for t in SIGNS:
                        p.wire(ABS,[(x+1.17,y+.025*s,t*1.64),(x+4.4,y,t*4.76),(x+5.8,y,t*4.34)],
                               [.49,.57,.21],n=5)
                    p.d(EDGE,(x+5.9,y,0),.98,.99,n=8,bevel=0)
    blade(p,0,h,0,[(0,7.6,2.1,0),(7,8.7,2.11,0),(14,7.5,2.37,0),(59,6.7,2.21,.31),
            (90,5.7,1.84,.61),(103,3.38,1.09,.46),(118,.26,.23,.064)],ALU,EDGE,.23)
    # Quillons flare in opposite directions and curl back along the blade.
    for s in SIGNS:
        p.curve(WARM,[(-5,h,s*6),(-9,h,s*18),(-1,h,s*18),(2.6,h,s*(19 if p.hi else 20.4))],
               (6.12,2.5),n=(14,8,4),k=(12,5,2))
        if p.hi:
            p.s(COLD,(3.02,h,s*19),(3.1,3.2,3.74),n=(15,8,4),m=(8,4,2),warp=.025)
            p.d(ANTHRACITE,(-23.7,h+8.46*s,0),4.23,1.77,n=(21,8,4))
            p.d(COLD,(-23.7,h+9.25*s,0),3.04,1.2,n=(17,8,4))
            p.screw((-3,h+s*8.51,0),2.8,(0,s,0),COLD)
        else:p.d(COLD,(-23,h+s*8.91,0),3.8,1.7,n=5)
    if p.hi:
        p.slab(ANTHRACITE,(-57,17.12,0),(11,1.23,3.9),1.6)
        p.slab(EDGE,(-54,17.71,0),(5,.69,3.84),1.3)
        if p.near:
            for i in range(5):
                p.slab(GRIP,(-55.53+.79*i,18.07,0),(.35,.12,2.98),.15,steps=1)
            p.wire(ANTHRACITE,[(26,10.54,2.3),(42,10.54,2.54),(62,10.36,2.91)],
                   [.073,.44,.12],n=6)
            rubs(p,(-105,17.045,1),(5,1.8),EDGE,Y,33,4)
            rubs(p,(-7,16.99,-3.2),(4,1.34),PIT,Y,11,4)


def p_ee077406(p):
    p.hero=(26,19)
    p.focus((29,47,98),136,-8,11)
    # The lower cradle joins the temples behind the ears. The two loops are padded inside.
    for cy,r,deep in [(73,96,27),(11,94,22)]:
        if cy<30:
            band=sweep(p,GRIP,(0,cy,0),[(r,-11),(r,11),(r-12,11),(r-12,-11)],
                       (-102,102),(31,16,6),Y)
            band.transform(lambda x,y,z:(x*.94,y,-z*1.13))
        else:
            p.r(COAL,(0,cy,0),r,r-13,deep,Y,n=(34,21,10)).transform(
                lambda x,y,z:(x*.94,y,z*1.13))
            if p.hi:
                p.r(GRIP,(0,cy,0),r-11,r-16,23,Y,n=(28,15,7),bevel=0).transform(
                    lambda x,y,z:(x*.94,y,z*1.13))
                for dy in ((-11,) if p.near else ()):
                    p.t(ABS,(0,cy+dy,0),95.8,1.91,Y,n=(24,18,7),m=(4,3,3)).transform(
                         lambda x,y,z:(x*.94,y,z*1.13))
    for s in SIGNS:
        p.b(COAL,(s*84,45,1),(49,78,14),6,axis=X,roll=-4,steps=(3,1,0))
        p.d(ANTHRACITE,(s*93,55,3),27.6,19,X,n=(20,11,6))
        if p.hi:
            p.d(GRIP,(s*104,55,3),23,6,X,n=(15,8,4),bevel=0)
            p.b(COLD,(s*76,75,53),(9,38,19),2.3)
            p.b(WARM,(s*63,74,79),(25,12,14),3,roll=s*13)
            p.rod(COLD,(s*65,77,76),(s*70,34,94),2.01,n=(9,5,3))
            p.b(RED,(s*72,51,86),(17,6,9),1.43,steps=(2,1,0))
            raised(p,(s*65,77,86),3.42,Z,ALU,n=7)
            p.rod(WARM,(s*70,34,94),(s*52,37,106),2.31,n=(8,5,3))
        else:
            p.rod(WARM,(s*55,68,89),(s*52,35,104),4.54,n=4)
        for v in SIGNS:
            # Polished springs, curved eyelid blades and a fine adjustment collar.
            pts=[(53*s,37,106),(45*s,37+v*12,109),(30*s,37+v*11,113),(19*s,37+v*10,109)]
            p.curve(COLD,pts,1.36 if p.hi else 2.76,n=(6,4,3),k=(9,5,2))
            if p.hi:
                p.b(COLD,(28*s,37+v*10.1,110),(18,3.77,7.4),1.5,steps=(2,1,0))
                p.rod(WARM,(s*61,37+v*.16,103),(s*56,37+v*12,106),1.21,n=(8,4,3))
                p.rod(ANTHRACITE,(s*56,37+v*12,106),(s*36,37+v*10.88,111),1.08,n=(8,4,3))
        if p.hi:
            p.d(WARM,(s*53,37,105),4.77,7,Z,n=(15,7,3))
            dial(p,(s*56,37,110),3.68,8,Z,ANTHRACITE,(10,6,3),0)
            raised(p,(s*53,37,114),1.97,mat=ALU,n=6)
        # Leads fan out from the binding posts along the back of the band.
        for i in range(p.q(5,3,1)):
            a=(.36+.35*i)*s
            x,z=83*sin(a),102*cos(a)
            h=96+7*cos(1.63*i)
            mat=(ABS,"Paint.Garnet","Rubber.Soot","Cloth.Khaki",COAL,"Paint.Wine")[i]
            if p.far:h=104
            p.d(ANTHRACITE,(x,87,z),4.43,17 if p.far else 10,n=(7,5,4),bevel=0)
            if p.hi:
                p.d(mat,(x,93,z),3.81,6,n=(7,5,3),bevel=0)
                p.d(COLD,(x,89,z),5.5,2.41,n=(7,5,4),bevel=0)
            cord=p.curve(mat,[(x,94,z),(x+10*s,h+38,z+14),(s*((185 if p.far else 169)+9*cos(i)),h-4*i,-70+27*i),
                   (s*(148+8*sin(i)),45,-94+i*10),(s*(126+22*sin(i)),6,-117-8*i),
                   (s*50,5,-182-i*6),(s*32,6,(-232 if p.far else -184)-i*5)],(1.84,1.41),n=(4,4,3),k=(11,7,4))
            cord.transform(lambda x,y,z:(x,max(1.88,y),z))
        if p.hi:
            p.curve(TREAD,[(s*97,55,8),(s*171,16,141),(s*126,2,157),(s*36,6,100)],
                    3.41,k=(19,9,4),n=(6,4,3))
    if p.near:
        for j in range(8):
            a=(j-3.5)*.361
            x,z=89.8*sin(a),108.1*cos(a)
            raised(p,(x,72,z),2.73,(sin(a),0,cos(a)),WARM,n=7)



def p_ee6a022d(p):
    """Handheld tracker, with a side CRT, looped rubber hoses and a rear grip."""
    p.hero=(35,18)
    p.focus((6,104,60),192,-20,16)
    p.slab(DUSK,(-34,8,2),(112,16,92),5)
    p.hull(MUD,[(8,96,86,7,-37,2),(37,107,94,8,-35,2),(61,108,97,9,-34,2),
                (77,126,104,11,-44,2),(130,126,104,11,-44,2),(154,126,96,8,-44,0)],
            steps=(4,2,0))
    p.b(DUSK,(-53,161,0),(145,52,105),5)
    p.b(MUD,(6,193,0),(264,21,101),6)
    p.b(MUD,(-53,212,0),(117,21,69),3)
    # Rear handle, with bottom return and cut rubber ribs on the underside.
    p.b(DUSK,(58,43,0),(132,24,41),6)
    p.b(MUD,(116,120,0),(39,158,52),9,roll=-6)
    p.b(DUSK,(117,111,0),(40,104,53),8,roll=-6)
    p.b(ABS,(-54,163,55),(116,36,14),4)
    p.b(MUD,(-30,139,-58),(118,69,23),7)
    # Angled CRT housing on the operator's side.
    with p.group((22,83,49),Y,26):
        p.b(DUSK,(24,83,55),(99,87,82),7)
        p.b(ABS,(24,83,96),(102,90,14),7)
        p.b(INK,(24,80,104),(86,72,8),7)
        p.b(AZURE,(24,80,108),(73,59,3),5)
        p.b(ABS,(24,127,108),(106,8,26),2)
        if p.hi:
            for r in (15,24,33):
                tracer(p,PIXEL,(24,57,109.52),r,(-84,84),1.12,n=(20,11,4))
            p.b(PIXEL,(24,58,109.57),(65,1.36,.43),.4,edge=0,steps=0)
            p.d(PIXEL,(37,78,109.69),2.57,.84,Z,n=(10,6,3))
            if p.near:
                mark(p,(24,99,109.54),"08.6",7,PIXEL)
                for s in SIGNS:
                    p.screw((24+45*s,50,103),2.67,Z,ALU)
                    p.screw((24+45*s,116,103),2.61,Z,ANTHRACITE)
    # Two different return loops, not concentric radar ribs.
    for j,(x,y,z,w) in enumerate([(-119,163,6,58),(-103,106,-21,58)]):
        p.curve(TREAD,[(x,y,z-16),(x-w*1.15,y+28,z-21),(x-w,y-14,z+27),
                       (x,y-16,z+13)],5.14 if not j else 3.9,k=(24,12,5),n=(9,5,3))
        if p.hi:
            for v in (-1,1):
                p.d(ANTHRACITE,(x-4,y-8-8*v,z-1.5+14.5*v),8.9,17,X,n=(12,6,3))
    if p.hi:
        p.b(COAL,(-66,86,55),(58,66,11),3)
        for k in range(5):
            for j in range(4):
                p.b("Paint.Fog" if k>0 else "Paint.Garnet",(-84+12*j,108-k*11,62),
                    (10,8,7),1.3,steps=(1,0,0))
        for j in range(7):
            p.b(GRIP,(93.3+.83*j,82+8.31*j,0),(6.46,3.61,41),1.35,steps=(1,0,0))
        for j in range(5):
            p.b(COAL,(-58,118+9*j,-70),(47,4,4),1,steps=1)
        p.b(COAL,(88,173,0),(42,13,22),3)
        p.b(RED,(80,165,0),(16,7,14),2)
        p.b(ANTHRACITE,(-41,47,-49),(50,26,12),3)
        p.curve(TREAD,[(-52,43,-51),(-156,18,-109),(-126,32,36),(-84,49,24)],
                2.7,n=(6,4,3),k=(20,9,3))
        p.d(ABS,(-74,213,32),11,13,Z,n=(18,8,3))
        if p.near:
            for j in range(11):
                p.b("Rubber.Soot",(-95+8*j,163,62),(3.3,29,2),.68,steps=1)
            for x,y,z in [(-115,194,50.4),(104,194,50.36),(-11,157,62),(-104,157,62),
                          (-13,213,34.47),(117,121,26.39)]:
                p.screw((x,y,z),3.27,Z,ANTHRACITE)
            rubs(p,(54,191,50.5),(32,6),WARM,Z,4,8)
            rubs(p,(114,126,26.49),(13,5),ABS,Z,68,7)




def p_f1052444(p):
    with p.group(axis=Z,angle=-87,shift=(0,138,-8.55)),p.group(axis=X,angle=90):
        open_blade(p)
    p.hero=(33,14)
    p.focus((1,184,1),147,19,13)
    p.slab("Timber.Walnut",(0,13,0),(160,26,94),14,3,steps=(3,1,0))
    if p.near:
        rubs(p,(4,26,1),(21,11),"Timber.Scrape",Y,16,11)



def p_7ed6e168(p):
    """Enamel music casket with a featureless porcelain wind-up figurine."""
    p.hero=(27,21)
    p.focus((0,91,45),189,19,16)
    shell="Enamel.Turquoise"
    ormolu="Gold.Ring"
    pearl="Glaze.Whey"
    p.l(shell,O,[(43,0),(49,4),(48,8),(60,13),(72,23),(81,36),(85,51),
         (85,60),(82,66),(76,66),(71,56),(64,49)] if p.hi else
            [(48,0),(79,26),(85,64),(68,51)],n=(43,23,9),bands={0:ormolu,2:GILT,7:ormolu,9:pearl})
    p.d(ormolu,(0,49,0),71,7,n=(32,18,7),bevel=0)
    p.d("Cloth.Teal",(0,54,0),62,6,n=(34,16,6),bevel=0)
    p.d(ormolu,(0,66,-80),7.1 if p.hi else 14.1,57,X,n=(18,9,4))
    with p.group((0,66,-82),X,-16):
        p.l(shell,(0,145,-83),[(12,-32),(37,-28),(61,-19),(76,-9),(82,-1),(80,5),
            (73,8),(60,5)],Z,n=(36,19,7),bands={1:ormolu,4:ormolu,6:GILT})
        p.d("Glass.Silvered",(0,145,-79),68,7,Z,n=(37,17,6),bevel=0)
        if p.near:
            p.t(ormolu,(0,145,-76),70,2.1,Z,n=39,m=6)
            p.d(ormolu,(0,145,-114),21,5,Z,n=20)
            p.s("Mineral.Opal",(0,145,-117),(14,15,7),n=12,m=6)
            for i in range(8):
                with p.group(center=(0,145,-85),axis=Z,angle=45*i):
                    p.wire(GILT,[(0,162,-114),(8,174,-113),(12,192,-107),(-2,209,-99)],1.71,n=5)
    if p.hi:
        p.t(ormolu,(0,63,0),82.6,2.6,n=(38,18,6),m=(6,4,3))
        p.t(GILT,(0,12,0),58,2.17,n=(34,15,6),m=(6,4,3))
        p.d(ormolu,(0,42,82),22,9,Z,n=(24,12,4),bevel=1.86)
        for i in range(6):
            a=TAU*i/6
            p.d(GILT,(18*cos(a),42+18*sin(a),85),8,7,Z,n=(11,6,3),bevel=.91)
        p.d(shell,(0,42,87),14,6,Z,n=(15,10,4))
        p.d(OXIDE,(0,44,90),5,2,Z,n=(12,7,4),bevel=0)
        p.b(OXIDE,(0,38,90),(5.4,12,2),.74,steps=1)
        if p.near:
            for i in range(1,10):
                with p.group(axis=Y,angle=36*i):
                    for s in SIGNS:
                        p.wire(ormolu,[(.41*s,20,68),(8*s,30,78),(19*s,44,81),(14*s,53,84),
                              (6*s,49,85),(10*s,42,83)],1.63,n=5)
        p.d(WARM,(86,41,0),4,17,X,n=(12,7,4))
        for s in SIGNS:p.r(GILT,(97,41+s*7,0),8,5,5,Z,n=(12,6,4),bevel=0)
    else:p.b(ormolu,(89,41,0),(29,23,9),steps=0)
    # Turntable, single supporting leg and lifted arms. No facial features.
    p.d(ormolu,(0,60,11),29,11,n=(23,12,5))
    p.rod(pearl,(-7,63,11),(-1,96,14),4.6,n=(11,6,4))
    star_caps(p.l("Paint.Cream",(0,0,13),[(23,83),(26,86),(18,99),(7,109),(11,123),(6,128)]
           if p.hi else [(25,86),(9,109),(8,130)],n=(25,12,5),
           bands={0:ormolu,3:GILT},shape=lambda k,i,a,r,h:(r*(1+.051*cos(8*a)),h)))
    p.s(pearl,(-2,136,12),(9,11,9),n=(16,10,5),m=(8,6,3))
    if p.hi:
        p.s("Enamel.Sand",(-4,142,8),(9,7,8),n=(12,7,4),m=(7,4,3))
        p.curve(pearl,[(7,119,12),(21,127,10),(34,150,11),(9,158,14)],(3.9,2.17),n=(7,4,3),k=(12,6,3))
        p.curve(pearl,[(-7,120,13),(-21,129,12),(-34,124,12),(-39,136,13)],(3.63,2.54),n=(7,4,3),k=(11,6,3))
        p.rod(pearl,(5,96,8),(31,77,4),3.9,n=(9,6,3))
    else:p.rod(pearl,(8,119,11),(17,152,8),4,n=4)



def p_e2ab7212(p):
    p.hero=(22,36)
    p.focus((-21,27,5),173,18,46)
    metal="Alloy.Pitted"
    oxid="Steel.Spalled"
    orange="Tin.Marmalade"
    printmat="Tin.Rosette"
    p.slab(oxid,(0,1.55,0),(222,3.1,104),12,.6,steps=(6,3,0))
    def ring(y,i):
        return [(x,y,z) for x,z in rounded_rect(223-2*i,105-2*i,13-i,p.q(8,3,1))]
    box=closed_loft(p,orange,[ring(1,1.2),ring(4,0),ring(28,0),ring(30,.6),ring(30,2.7),ring(2,3.6)]
                    if p.hi else [ring(1,0),ring(30,0),ring(30,3),ring(1,3)],bands={3:metal,4:metal})
    if p.hi:
        outer=len(ring(4,0))
        for f in box.faces[outer:outer*2]:
            f.mat=printmat
            points=[box.vertices[i] for i in f.ids]
            if abs(sum(x for x,y,z in points))<385:
                f.uv=tuple((x/143+.5,.194 if y<5 else .013) for x,y,z in points)
            else:
                f.uv=tuple((z/143+.5,.194 if y<5 else .013) for x,y,z in points)
        p.border(metal,(0,29,0),221,103,12,1.64,Y,n=(6,4,3),steps=(6,2,1))
        p.border("Tin.Marmalade",(0,3,0),223,105,13,1.31,Y,n=(6,4,3),steps=(6,2,1))
    with p.group((0,30,-52),X,-106):
        lid=p.slab(orange,(0,35,0),(228,6,109),14,1.5,steps=(7,3,1))
        stamp(lid,printmat,(0,35,0),228,109,Y,turn=True)
        p.slab("Alloy.Tin",(0,32,0),(216,2.4,97),10,steps=(4,1,0))
        if p.hi:
            p.border(oxid,(0,31.3,0),220,101,11,2.58,Y,n=(6,4,3),steps=(6,2,1))
            p.border(metal,(0,30.7,0),196,82,11,1.21,Y,n=(6,4,3),steps=(6,2,1))
        if p.near:
            rubs(p,(33,30.84,9),(49,18),PIT,Y,11,10)
    for s in SIGNS:p.d(metal,(s*76,30,-54),4.16,39,X,n=(16,8,4))
    for i,(x,z) in enumerate(((67,21),(53,-14),(83,-14))):
        p.s("Crystal.Pressed",(x,17,z),(14.4,14.4,14.4),n=(19,11,5),m=(12,6,3))
        if p.hi:
            p.curve(("Pigment.Cobalt","Enamel.Turquoise","Enamel.Vermilion")[i],
                   [(x-13,9,z),(x+9,25,z-5),(x-4,20,z+10),(x+13,26,z)],3.18,n=(7,5,3),k=(13,7,3))
    for i in range(3 if p.hi else 1):
        with p.group(axis=Y,angle=9*i-3,shift=(6+7*i,3.22+i*.86,5)):
            card=p.slab("Paper.Aged",O,(41,1,65),3,.27,steps=2)
            if p.hi:stamp(card,"Ink.Rosette",O,41,65,Y,turn=True)
    if p.far:
        p.b(RED,(-57,17,2),(75,31,21),steps=0)
        return
    # A cast miniature with its tyres soldered to a narrow oval foot.
    with p.group(axis=Y,angle=10,shift=(-59,0,3)):
        p.slab(GILT,(0,5,0),(88,4.6,24),10,1.27)
        for s in SIGNS:
            p.t(ANTHRACITE,(24*s,22,0),15,2.22,Z,n=(23,11,4),m=(6,4,3))
            if p.near:
                for j in range(4):
                    a=j*pi/4
                    x,y=14.5*cos(a),14.5*sin(a)
                    p.rod(COLD,(s*24+x,22+y,0),(s*24-x,22-y,0),.63,n=4,bevel=0)
            else:p.rod(COLD,(24*s,7,0),(24*s,36,0),1,n=4)
        p.wire(RED,[(-24,22,0),(-11,38,0),(16,38,0),(0,20,0)],1.73,n=5)
        p.wire(WARM,[(-24,22,0),(0,20,0),(-11,39,0)],1.59,n=5)
        p.rod(CAST,(24,22,0),(12,46,0),1.92,n=6)
        p.rod("Paint.Dove",(-11,39,0),(8,56,0),7.4,n=(13,7,3))
        p.s("Timber.Ash",(13,60,0),(6.2,7.33,6.01),n=(13,7,4),m=(7,4,3))
        p.d(RED,(14,65,0),6.7,4.1,n=(12,7,4),bevel=0)
        for s in SIGNS:
            p.wire(RED,[(-11,39,s*3.3),(s*6,33+4*s,s*4.6),(s*6,20+4*s,s*4)],
                   [4,3,2.36],n=(8,5,3))
            p.wire("Enamel.Ivory",[(6,54,s*4),(9,44,s*5),(16,47,s*4)],2.41,n=(6,4,3))
            p.rod(GILT,(16,46,s*5),(13,45,s*.2),1.5,n=5)
        p.rod(COLD,(-7,19,5),(8,21,-5),1.67,n=5)



def p_854980e4(p):
    """A narrow rolled band with a square glazed status aperture."""
    p.hero=(-31,21)
    p.focus((1,17,74),106,23,17)
    band=ALU
    gasket="Rubber.Soot"
    with p.group(scale=(1.125,1,1)):
        collar=p.l(band,O,[(68,3),(69,1),(72,1),(73,2),(73,24),(72,25),(69,25),(68,24)]
              if p.hi else [(68,1),(73,1),(73,25),(68,25)],loop=True,
              n=(64,34,13),bands={1:EDGE,2:COLD,4:COLD,5:EDGE,6:WARM})
        mottled(collar,lambda x,y,z:.26+.31*sin(x*.18+y*.113)+.16*sin(x*.61),(.71,.68,.64))
        p.r(gasket,(0,13,0),69.5,66.36,24.6,n=(51,23,9),bevel=.74)
        if p.hi:
            for y in (1.7,24.31):
                p.r(EDGE,(0,y,0),73.38,71.96,1.81,n=(48,18,6),bevel=0)
            for s in SIGNS:
                p.b(ANTHRACITE,(73*s,13,0),(4,23,1.1),.32,axis=X,steps=2)
                p.b(band,(73.53*s,13,0),(9,19,1.5),.64,axis=X,steps=2)
                if p.near:
                    for y in (6,19):
                        p.screw((74*s,y,0),2.13,(s,0,0),WARM)
    p.b(WARM,(0,13,-71),(35,26,7),2)
    p.d(COLD,(0,13,-74),4,26,n=(18,10,4))
    p.b(ANTHRACITE,(0,13,71),(44,27,9),3.15)
    p.b(ALU,(0,13,76),(43,28,9),3.36,1.43,steps=(5,2,0))
    p.b(ABS,(0,12,80),(17,17,3.25),1.45,.81)
    p.b("Glass.Obsidian",(0,12,81.56),(14.3,14.3,1.31),1.15)
    if p.hi:
        p.b(GRIP,(0,23,80.43),(10,1.44,1.3),.51,steps=1)
        p.bolts(0,13,80.46,35,19,1.17,WARM)
        p.b(RED,(3.8,7.61,82.21),(2.06,.76,.59),.21,steps=2)
        if p.near:
            p.b(CAST,(0,13,-78),(4,8,7),1.18)
            rubs(p,(-13,12,80.5),(4,12),WARM,Z,-36,7)
            for s in SIGNS:
                with p.group(axis=Y,angle=s*36),p.group(shift=(4.38*s,0,2.5)):
                    for j in range(3):
                        p.b("Steel.Worn",(s*(3.1-j*3),4+5*j,73.72),(8.33,.31,2.96),0,0,
                            roll=16*j-31,steps=0)



def p_2dba8aa6(p):
    p.hero=(29,12)
    p.focus((-289,412,57),853,19,14)
    black="Enamel.Cinder"
    steel=WARM
    grip="Hide.Porter"
    h=341
    def tube(a,b,r,mat=black,n=(10,6,3)):
        t=p.rod(mat,a,b,r,n=n,bevel=0)
        if p.near and mat==black:
            for f in t.faces:
                if p.rng.random()<.113:f.tint=(.59,.42,.29)
        return t
    for s in SIGNS:
        x=551*s
        c=x,h,0
        if p.hi:
            tyre=p.t(TREAD,c,325,(26,21),Z,n=(40,26,10),m=(7,6,3),start=p.q(0,pi/26,0))
            rim=p.r(WARM,c,307,287,31,Z,n=(38,21,8),bevel=0)
        else:
            tyre=p.r(TREAD,c,352,287,48,Z,n=11,bevel=0)
        tyre.transform(lambda x,y,z:(x,max(0,y-7.2*max(0,1-y/65)),z))
        p.d(CAST,c,32,133,Z,n=(16,8,4),bevel=0)
        if p.hi:
            # Alternating crossings between each hub flange and the steel rim.
            for j in range(p.q(26,12,3)):
                a=TAU*j/p.q(26,12,3)
                m=(-1)**j
                tube((x+26*cos(a+.68*m),h+26*sin(a+.68*m),41*m),
                     (x+296*cos(a),h+296*sin(a),0),2.06,steel,n=(4,3,3))
            sweep(p,black,c,[(362,-29),(376,-27),(381,3),(376,29),(362,29)],
                  (-91,58) if s>0 else (-113,73),n=(21,12,5))
            for t in SIGNS:
                tube((x,h,46*t),(x-360,h+78,27*t),5,steel,n=(6,4,3))
                p.d(ALU,(x,h,67*t),16,11,Z,n=6,bevel=0)
                if p.near:
                    p.d(COLD,(x,h,77*t),11,13,Z,n=6,bevel=0)
        else:tube((x-318,h,0),(x+311,h,0),11)
    centre=(-74,303,0)
    tube(centre,(-233,886,0),16)
    tube((-218,813,0),(354,818,0),16.8)
    tube(centre,(395,687,0),19)
    tube((389,681,0),(339,874,0),21)
    tube((345,843,0),(301,1021,0),14,steel)
    p.d(OXIDE,centre,36,161,Z,n=(16,8,4),bevel=0)
    for s in SIGNS:
        if p.hi:
            p.wire(black,[(382,705,0),(405,624,47*s),(467,423,51*s),(551,h,52*s)],
                   [15,13,12,10],n=(9,6,3))
            tube((-551,h,s*53),(-220,805,2*s),10)
            tube((-551,h,s*56),(-74,305,31*s),11)
            tube((-641,h+373,s*56),(-553,h,s*58),7,steel,n=(6,4,3))
        else:
            tube((391,696,0),(551,h,0),18)
            tube((-551,h,0),(-219,809,0),16)
            tube((-551,h,0),centre,18)
            break
    if p.far:
        tube((302,1017,-269),(302,1017,269),23,steel)
        p.b(grip,(-197,921,0),(264,88,173),steps=0)
        return
    # Rolled handlebar, bell and rod brakes.
    p.wire(steel,[(227,990,-239),(352,1042,-206),(396,1009,-161),(387,993,0),
          (396,1009,161),(352,1042,206),(227,990,239)],13,n=(11,6,3))
    tube((291,997,0),(399,990,0),19,steel)
    for s in SIGNS:
        tube((209,981,243*s),(319,1028,215*s),22,grip)
        if p.near:
            tube((259,947,229*s),(361,989,202*s),6.2,steel,n=6)
            tube((352,981,204*s),(351,1041,201*s),6.2,steel,n=6)
    p.s(steel,(389,1043,148),(27,24,26),n=(12,8,4),m=(6,4,3))
    p.b(OXIDE,(-559,758,0),(509,24,182),11,steps=1)
    tube((-370,753,63),(-222,806,5),9)
    tube((-239,833,0),(-225,909,0),17,steel)
    section(p,grip,[(-339,941,0,22,71),(-261,940,0,39,94),
                    (-141,924,0,26,49),(-66,917,0,16,13)],
                 X,n=(17,9,4),m=(3,1,1),power=.72)
    p.r(steel,(-74,303,71),103,86,19,Z,n=(27,13,5),bevel=0)
    p.r(steel,(-551,h,66),61,42,13,Z,n=(17,9,4),bevel=0)
    for q in (0,pi/2):
        dx,dy=96*cos(q),96*sin(q)
        tube((-74+dx,303+dy,70),(-74-dx,303-dy,70),9,ALU,n=(6,4,3))
    tube((-551,h-52,68),(-551,h+52,68),9,steel)
    for s in SIGNS:
        tube((-551,h+50*s,72),(-74,303+96*s,72),6.43,OXIDE)
        tube((-74,303,s*81),(-74+114*s,303+117*s,91*s),13.4,ALU)
        p.b(TREAD,(-74+114*s,303+117*s,132*s),(87,29,98),7,steps=(2,0,0))
    if p.near:
        tube((-552,347,-62),(-389,9,-261),12,CAST)
        p.b(TREAD,(-389,9,-261),(45,18,43),6,steps=1)
        for x in (-197,302):
            p.d(CAST,(x,816,1),23,55,X,n=11,bevel=0)
        for j in range(8):
            x=-146+j*59
            p.b("Steel.Rust",(x,817,15),(15+p.rng.random()*21,4.3,4),.54,roll=11*sin(j),steps=1)
        p.d(ALU,(459,824,0),47,119,X,n=16,bevel=0)
        p.d("Glass.Mirror",(517,824,0),43,9,X,n=17)
        tube((379,763,0),(433,814,0),11,steel)



def p_72dd47d8(p):
    p.hero=(29,21)
    p.focus((29,68,4),77,41,16)
    lime="Timber.Oiled"
    sap="Timber.Rail"
    def hew(levels,axis=Y,n=(12,8,5)):
        q=section(p,lime,levels,axis,n=n,m=1,power=.62)
        q.crease=14
        facet(q)
        for f in q.faces:
            k=p.rng.uniform(.61,1)
            f.tint=(k,k*.98,k*.94)
            if p.near and p.rng.random()<.094:f.mat=sap
        return q
    hew([(-47,54,0,9,10),(-42,55,0,15,15),(-26,53,0,16,15),
          (-7,55,0,11,13),(17,56,0,14,14),(29,59,0,16,14),(34,61,0,11,10)],X)
    hew([(49,19,1,12,12),(61,23,1,14,14),(74,28,0,11,11),(91,37,0,11,9),(99,39,0,7,7)])
    hew([(32,92,0,7,8),(38,93,0,11,11),(47,91,-.5,9,10),(59,84,-1,7,7),
         (64,83,-1,5.3,5)],X)
    for s in SIGNS:
        hew([(95,39,5*s,5,3.3),(101,39,7*s,4,3.1),(110,37,8*s,1.4,1.2)],n=(7,5,4))
        for t in SIGNS:
            x=23 if t>0 else -35
            y=.76 if p.near and s==1 and t<0 else 0
            hew([(y,x,8*s,8.6,6.1),(4,x,8*s,8.4,6.1),
                 (21,x+t*(1 if t>0 else -5),8*s,5,4.8),
                 (39,x-t*2,8*s,8,6.2),(51,x-t*1,7*s,11,7.1)],n=(10,7,4))
    if p.near:
        # Actual V-cut strokes recessed into the rear hoof.
        from lettering import PATHS,GLYPHS
        strokes=[]
        for j,ch in enumerate("6.10.21"):
            for seq in PATHS[GLYPHS.index(ch)].split():
                pts=[(1.86*(j-3)+(int(a)-2)*.319,(int(b)-3)*.55) for a,b in zip(seq[::2],seq[1::2])]
                strokes+=list(zip(pts,pts[1:]))
        def engrave(u,v):
            x,z=(u-.5)*14.9,(v-.5)*5.11
            z+=.05*sin(1.54*x)
            depth=0
            for (a,b),(c,d) in strokes:
                s,t=c-a,d-b
                k=max(0,min(1,((x-a)*s+(z-b)*t)/max(.0001,s*s+t*t)))
                depth=max(depth,.314-.99*hypot(x-a-k*s,z-b-k*t))
            return -35+x,.646+depth,8+z
        stampface=p.skin(lime,lambda u,v:((u-.5)*14.9,.61,(v-.5)*5.11),17,58,1.23)
        stampface.transform(lambda x,y,z:(-35+x,y if y>.1 else .083+engrave(x/14.9+.5,z/5.11+.5)[1]-.646,8+z))
        facet(stampface)
        for f in stampface.faces:
            if sum(stampface.vertices[i][1] for i in f.ids)/len(f.ids)>.236:f.mat="Timber.Incision"
        for s in SIGNS:
            p.d("Timber.Incision",(47,94,s*9.52),.84,2.61,Z,n=9,bevel=0)
            for i in range(4):
                p.wire("Timber.Scrape",[(9-7*i,58,12*s),(6-7*i,56,13.74*s),(-2-7*i,55,12*s)],
                       [.09,.31,.06],n=4)

