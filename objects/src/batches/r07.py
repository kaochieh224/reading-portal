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
    p.focus((-35,1,8),26,1,-83)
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
                pts=[(1.86*(j-3)+(int(a)-2)*.319,(3-int(b))*.55) for a,b in zip(seq[::2],seq[1::2])]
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



def p_de57d467(p):
    p.hero=(32,17)
    p.focus((57,214,56),319,-21,15)
    case="Enamel.Cinder"
    for x,z in corners(216,103):
        p.d(TREAD,(x,9,z),25,18,n=(15,8,4),bevel=0)
    p.slab(ABS,(0,41,0),(545,65,292),26,9,steps=(5,2,0))
    p.b(case,(-101,108,-16),(319,119,232),13,steps=(5,1,0))
    p.b(ANTHRACITE,(146,128,-31),(231,148,195),11,steps=2)
    p.slab(CAST,(16,82,0),(519,26,268),23,5,steps=(3,1,0))
    for j,(x,y,z,w,h) in enumerate(((146,121,136,139,121),(-178,153,123,77,57),(-73,154,123,82,59))):
        p.b(case,(x,y,z-36),(w+27,h+31,89),12,steps=(4,2,0))
        p.b(OXIDE,(x,y,z+6),(w+9,h+9,17),7,steps=2 if p.hi else 0)
        q=p.b("Glass.Scout",(x,y,z+14),(w,h,12),9,2.6,steps=(5,1,0))
        if j==0:
            stamp(q,"Monitor.Iris",(x,y,z+14),w,h)
        elif j==1 and p.hi:
            for k in range(4):
                p.b("Light.Celadon",(x-27+14*k,y,z+20),(1.1,34,1.6),0,0,steps=0)
            p.wire("Light.Celadon",[(x-32+4*k,y-6+sin(k*.78)*9,z+20) for k in range(17)],1.21,n=4)
        else:
            stamp(q,"Monitor.Iris",(x,y,z+14),w,h,area=(.178,.14,.87,.78))
        if p.near:
            p.b(case,(x,y+h*.5+9,z+7),(w+28,11,48),3,steps=2)
            if j==0:
                for t in SIGNS:p.screw((x+t*75,y-63,z+8),4,Z,ALU)
    # Pleated camera bellows and articulated chrome optical probe.
    p.b(COAL,(134,202,-37),(143,137,141),11,steps=1)
    if p.hi:
        for j in range(p.q(8,5,3)):
            p.slab(GRIP,(128,201+j*p.q(9,15,22),-27),(178-4*j,7.7,155-2*j),9,3,steps=(2,1,0))
        for i in range(8):
            p.b("Paint.Cream" if i%4 else RED,(-228+i*24,63,146),(16,17,9),3,steps=(2,0,0))
        p.b(ABS,(-117,23,145),(253,17,11),2,steps=1)
        p.b(ANTHRACITE,(245,86,72),(48,116,143),4,steps=1)
        for j in range(4):
            p.b("Paint.Cream",(245,44+j*24,146),(19,17,14),3,steps=1)
        if p.near:
            p.b(ALU,(31,113,96),(46,52,36),3,steps=2)
            p.d(ABS,(31,113,121),16,22,Z,n=15)
            p.b("Metal.Dust",(-156,137,-132),(170,39,13),3,steps=1)
            for j in range(15):
                p.b(TREAD,(-224+10*j,137,-139),(4,29,5),1,steps=1)
            rubs(p,(98,49,146),(59,9),CAST,Z,-18,6)
    p.b(ANTHRACITE,(128,274,-27),(128,23,136),7,steps=(3,1,0))
    p.d(WARM,(103,290,-24),29,47,n=(18,9,4))
    path=[(103,296,-26),(-26,417,-28),(-152,424,48)]
    p.wire(ALU,path,11,n=(11,6,3))
    if p.hi:
        p.wire(ABS,[(98,289,-11),(-39,409,-11),(-151,414,63)],4.4,n=(9,5,3))
        for x,y,z in path:
            p.d(ANTHRACITE,(x,y,z),21,38,Z,n=(15,8,3))
            p.d(ALU,(x,y,z+21),12,11,Z,n=(12,6,3))
        p.curve(TREAD,[(139,185,-86),(161,337,-161),(-94,447,-129),(-156,387,42)],5,
                n=(6,4,3),k=(26,11,4))
    p.b(COAL,(-158,388,53),(88,79,72),9,steps=(3,1,0))
    p.d(CAST,(-157,389,101),32,56,Z,n=(23,12,5))
    p.d("Glass.Obsidian",(-157,389,127),23,11,Z,n=(19,9,4))
    if p.near:
        p.t(COLD,(-157,389,127),26,3,Z,n=23,m=6)
        p.s("Glass.Cornea",(-157,389,132),(21,21,8),n=18,m=8)
        for j in range(3):p.r(ABS,(-157,389,97+j*7),34,30,4,Z,n=18,bevel=0)



def p_b3cd381b(p):
    from batches.b09 import p_b3cd381b as shirts
    shirts(p)
    p.hero=(23,13)
    p.focus((2,657,47),445,-21,15)
    plaid="Cotton.Plaid"
    denim="Cloth.Denim"
    # Keep the nested cloth and cuffs. The worn plaid now folds over the denim.
    p.parts=[a for a in p.parts if a.mat not in ("Timber.Birch","Alloy.Foxed")]
    stock={"Cloth.Ranch":denim,"Cloth.Indigo":plaid,"Cloth.Warp":"Cloth.Indigo",
           "Cloth.Night":"Cloth.Flax","Cloth.Soft":"Cloth.Muslin"}
    for a in p.parts:
        outside=a.mat=="Cloth.Indigo"
        if outside:
            mottled(a,lambda x,y,z:.13+.25*cos(y*.031+z*.17),(.77,.61,.48))
        for f in a.faces:
            f.mat=stock.get(f.mat,f.mat)
            if outside and f.mat==plaid and a.name.endswith('.skin') and len(f.ids)==4:
                f.uv=tuple(((a.vertices[j][0]+a.vertices[j][2]*.66)/124,
                            a.vertices[j][1]/127) for j in f.ids)
    p.curve(WARM,[(0,695,-8),(0,769,-8),(-41,766,-7),(-41,812,-7),
                  (-39,876,-7),(49,858,-7),(42,807,-7)],3.75,n=(8,5,3),k=(17,8,4))
    if p.hi:
        for s in SIGNS:
            p.rod(WARM,(0,725,-8),(s*203,647,0),4.16,n=(7,5,3),bevel=0)
        p.rod(WARM,(-204,648,0),(203,648,0),4.09,n=(7,5,3),bevel=0)


def p_dbd6700a(p):
    from batches.b09 import p_dbd6700a as gloves
    gloves(p)
    p.hero=(-18,47)
    p.focus((23,22,8),169,17,50)
    p.stock.update({"Hide.Oxblood":"Nappa.Smoke","Hide.Tobacco":"Nappa.Seam",
        "Hide.Pullup":"Hide.Slate","Hide.Lining":"Nappa.Seam","Hide.Nap":"Hide.Smoke"})
    for panel in p.parts:
        if panel.mat=="Hide.Oxblood":
            # The knuckles and finger pads retain a smoother, slightly lighter sheen.
            mottled(panel,lambda x,y,z:.28+.31*sin(z*.056+x*.081)+.26*cos(x*.19-z*.029),(.62,.69,.76))



def p_644c8c5d(p):
    p.hero=(29,32)
    p.focus((0,63,4),96,-1,70)
    tin=ALU
    green="Paint.English"
    n=p.q(64,28,12)
    prof=[(32,2),(38.5,2),(40,0),(43,0),(44,1.2),(44,3.4),(42.5,5.3),(42.6,9),
         (42.8,55),(42.5,57),(44,58),(44,62),(43,63),(41,63),(39.3,60.5),(36,60.3)]
    if p.far:prof=[(37,2),(40,0),(44,0),(42.5,7),(42.7,54),(44,62.8),(37,61)]
    elif p.mid:prof=prof[1:14]+[prof[-1]]
    can=p.l(tin,O,prof,n=n,crease=58)
    mottled(can,lambda x,y,z:.71*exp(-y/9)+.44*exp(-((x-37)/7)**2-(z/13)**2),(.52,.42,.27))
    band=p.l(green,O,[(42,6.1),(43.1,6.1),(43.1,56.7),(42,56.7)],n=n,start=-pi/2,loop=True)
    for j,f in enumerate(band.faces[n:2*n]):
        a=.004+.992*(j%(n//2))/(n//2)
        b=a+.992/(n//2)
        f.mat="Tin.Orchard"
        f.uv=((a,.996),(b,.996),(b,.004),(a,.004))
    if p.hi:
        for y in (3.7,58.4):
            p.t(WARM,(0,y,0),43.65,.57,n=(48,23,5),m=(5,4,3))
        p.t("Steel.Worn",(0,60.34,0),34,.77,n=(44,21,5),m=(7,4,3))
        p.t(PIT,(0,2.1,0),31.1,.76,n=(33,18,5),m=(6,4,3))
        p.d(EDGE,(0,61.22,-7),3.8,3.11,n=(19,8,4))
        p.slab(COLD,(0,61.63,-12),(8,2.78,15),3,steps=2)
        p.t(ALU,(0,62.2,-20),8.61,(2.71,1.67),n=(25,12,5),m=(8,4,3))
        imprint(p,(0,60.32,12),"1 MAY 1994",6.67,INK,thick=.148,pitch=.81)
        if p.near:
            rubs(p,(17,60.3,-8),(14,2),WARM,Y,24,7)
            for i in range(6):
                x,z=radial(i,78,43.13,1.67+.051*sin(i))
                p.s("Oxide.Crust",(x,4.81+.54*cos(i),z),(1.1,.6+.34*sin(i),2.41+cos(i)),n=8,m=4)
            for j in range(5):
                p.b("Paper.Fuzz",(43.07,17+7*j,0),(.37,5.2,.42),.094,steps=1)



def p_7f3ade04(p):
    p.hero=(34,22)
    p.focus((0,49,42),137,-21,29)
    hide="Hide.Slate"
    film="Enamel.Cinder"
    glass="Glass.Obsidian"
    p.slab(ALU,(0,5,0),(144,10,59),12,2)
    p.slab(ABS,(0,39,0),(143,67,58),12,1.5)
    p.slab(hide,(0,37.69,0),(143.64,56,58.88),12,1.2)
    p.slab(ALU,(-1,73,0),(144,13,59),12,2)
    p.hull(ALU,[(66,82,53,6,3,2),(77,79,54,6,4,2),(95,42,49,4,4,0),
               (98,36,47,3,4,0)],steps=(4,2,0))
    p.b(film,(4,83,-25),(41,23,14),4,steps=2)
    p.b(glass,(4,84,-33),(28,13,5),2)
    p.b(ABS,(0,41,30),(71,67,13),5,2)
    p.d(COLD,(0,39,39),34,13,Z,n=(32,16,7))
    p.l(film,(0,39,0),[(31,44),(33,46),(33,52),(31,53),(31,59),(33,61),
           (33,78),(31,79),(32,84),(31.5,91),(29,91),(28,88),(24,86),(21,77)]
          if p.hi else [(31,43),(33,58),(32,91),(23,81)],Z,n=(37,17,7),
           bands={2:WARM,3:ALU,6:ALU,10:OXIDE,12:ANTHRACITE})
    p.s(glass,(0,39,77),(22,22,9),n=(28,14,6),m=(12,6,3))
    p.d(ALU,(54,82,0),12,15,n=(18,9,4))
    p.d(ANTHRACITE,(-52,83,0),12,15,n=(21,9,4))
    if p.far:
        for s in SIGNS:
            p.b(COLD,(s*77,64,16),(16,9,6),steps=0)
        return
    p.d(EDGE,(-53,89,0),9,5,n=(18,9,4))
    p.b(COLD,(-44,84,-8),(30,8,4),2,axis=Y,roll=-22,steps=2)
    p.b(ALU,(3,99,0),(23,27,3),2,axis=Y,steps=2)
    p.b(CAST,(52,89,1),(6,20,4),1,axis=Y,steps=2)
    p.b(ABS,(-11,37,-29),(109,52,6),5,steps=2)
    p.b(hide,(-14,37,-32),(93,45,3.6),3,steps=2)
    p.d(COLD,(-39,60,33),7,9,Z,n=(13,8,4))
    p.d(ABS,(44,55,31),5,11,Z,n=(13,7,4))
    p.d(OXIDE,(-53,75,17),7,17,n=(13,8,4))
    p.d(COLD,(-53,84,17),5,7,n=(14,8,4))
    p.d(WARM,(0,1,0),8,2.31,n=(18,10,4),bevel=0)
    for s in SIGNS:
        p.b(COLD,(s*69,64,15),(12,8,12),1.7,steps=2)
        p.t(COLD,(s*78,65,18),7,1.64,Z,n=(15,8,3),m=(5,3,3))
        p.b(film,(s*65,38,-27),(7,56,6),1.8,steps=2)
    if p.near:
        p.s("Glass.Cornea",(0,39,83),(20,20,5),n=23,m=8)
        p.r(EDGE,(0,39,90.7),31.75,30,1.61,Z,n=33,bevel=0)
        p.d(ABS,(0,.64,0),4.5,1.72,n=17,bevel=0)
        for i in range(35):
            with p.group((0,39,0),Z,i*360/35):
                p.b(GRIP,(0,71.76,69.1),(2.74,1.64,16),.47,.21,steps=0)
                p.b(ABS,(0,69.81,56.6),(1.1,2.81,3.7 if i%3 else 5.62),0,0,steps=0)
        for j,ch in enumerate("50128"):
            with p.group((0,39,0),Z,31-14*j):
                imprint(p,(0,67.6,90.93),ch,2.1,"Paint.Dove",axis=Z,angle=0)
        for s in SIGNS:
            p.b(ANTHRACITE,(s*10+3,100.39,1),(4,3,25),.6,steps=1)
            p.screw((s*48,0,8),2.41,(0,-1,0),COLD)
            rubs(p,(52*s,73,29.5),(12,4),WARM,Z,-9*s,7)
        for i in range(16):
            with p.group((54,82,0),Y,22.5*i):
                p.b(ABS,(54,89.53,8.8),(.61,.49,2.43 if i%2 else 1.08),0,0,steps=0)
        p.b(OXIDE,(4,82.7,28.24),(27,8,3),1,steps=1)
        imprint(p,(4,83.13,29.79),"R 35",4.14,"Paint.Dove",Z,angle=0)
        p.b("Paper.Aged",(-14,37,-34),(26,21,1.4),1.3,steps=2)
        imprint(p,(-14,36,-34.71),"400",6.2,INK,axis=mul(Z,-1),angle=0)



def p_144e6c01(p):
    p.hero=(-8,54)
    p.focus((0,15,5),129,-12,66)
    # One packet lies across the back as a rest for the reading.
    c="Paper.Aged"
    cloth="Felt.Velvet"
    p.slab(cloth,(0,2,0),(204,4,149),14,1.6,steps=(8,4,2))
    p.slab("Paper.Return",(0,17,-30.31),(114,26,63),3,1.24)
    if p.hi:
        p.slab("Paper.Cut",(0,6.2,-30.31),(114.3,3,63.7),3,1)
        p.slab(c,(0,29.15,-30.31),(114.7,1.83,63.3),3,.42)
        p.border("Felt.Cuff",(0,3.77,0),196,141,10,.86,Y,n=(7,4,3),steps=(9,4,1))
    if p.near:
        for i in range(14):
            p.slab(("Paper.Cut",c,"Paper.Fuzz")[i%3],(.28*sin(i),7.84+1.43*i,-30.31+.2*cos(i)),
                   (114.44+.1*sin(i),.66,63.4+.19*sin(i)),3,.152,steps=3,roll=.27*cos(i))
        for s in SIGNS:
            for j in range(28):
                p.b(STITCH,(s*100.41,3.5,j*4.46-60),(.63,1.15,2.17),.18,steps=0)
    for j,s in enumerate((-1,1,0)):
        with p.group((0,0,0),X,21,(0,24.03+(.56 if s==0 else 0),17)):
            with p.group(O,Y,-s*14.8,(s*48,0,-5 if s else 0)):
                # Contact edge rests at the front lip of the packet.
                a=p.slab(c,O,(63,1.16,114),3,.24,steps=(8,4,1))
                i=s+1
                stamp(a,"Ink.Fortunes",O,63,114,Y,turn=True,area=(i/3,0,(i+1)/3,1))
                if p.near:
                    for t in SIGNS:
                        rubs(p,(t*29.4,.585,-26+8*j),(5.5,1.33),"Paper.Fuzz",Y,77,4)
                    rubs(p,(-18+5*j,.586,54.53),(12,2.9),"Paper.Return",Y,-2,8)



def p_944d93f4(p):
    # Enormous backlit dial flanked by the remnants of the service gallery.
    c=(0,2240,0)
    p.hero=(20,13)
    p.focus((-270,3340,263),2720,17,10)
    shade="Clock.Viridian"
    iron=OXIDE
    p.b(CAST,(0,93,0),(3390,186,973),31,12)
    for s in SIGNS:
        x=s*1270
        p.b(PIT,(x,568,-41),(291,811,494),53,15)
        p.rod(CAST,(x,163,-24),(x+s*516,1514,-22),140,n=(10,7,4),bevel=0)
    p.d(CAST,c,2010,392,Z,n=(54,32,16),bevel=0)
    lens=p.d("Alloy.Pitted",(0,2240,187),1853,110,Z,n=(58,32,14),bevel=0)
    stamp(lens,shade,c,3704,3704,Z,area=(.24,.24,.76,.76))
    p.r(iron,(0,2240,221),2033,1798,155,Z,n=(56,27,14),bevel=0)
    p.b(OXIDE,(0,2740,282),(109,1805,97),41,5)
    p.d(CAST,(0,2240,329),143,89,Z,n=(20,12,5))
    if p.far:return
    for r,z,t in [(1332,242,41),(462,248,49)]:
        p.r(iron,(0,2240,z),r,r-t,42,Z,n=(44,18,11),bevel=0)
    for j,label in enumerate(("XII","I","II","III","IV","V","VI","VII","VIII","IX","X","XI")):
        with p.group(c,Z,-j*30):
            imprint(p,(0,3787,242.3),label,276,ANTHRACITE,Z,0,.151,.759)
            p.b(iron,(0,3480,241),(36,160,44),8,steps=0)
            p.curve(PIT,[(0,3565,240),(912,3249,242),(-174,2940,241),
                     (-113,2177,244)],22,n=(4,3,3),k=(17,5,3))
            if p.near:
                p.d(WARM,(0,4161,299),63,37,Z,n=6,bevel=0)
                for i in (-1,0,1):
                    with p.group(c,Z,8*i):
                        p.b(OXIDE,(0,3937,243),(17,57 if i else 96,26),steps=0)
    p.b(CAST,(0,3080,341),(39,1738,49),7,steps=1)
    p.b(WARM,(0,3111,368),(11,1579,13),3,steps=0)
    p.d(WARM,(0,2240,371),86,36,Z,n=(18,8,4))
    p.d(CAST,(0,2240,-220),494,114,Z,n=(24,11,5),bevel=0)
    for s in SIGNS:
        x=s*1293
        p.b(PIT,(x,1183,-210),(130,2123,98),11,steps=0)
        p.rod(CAST,(s*348,211,-244),(x,1587,-245),56,n=(8,6,4),bevel=0)
    if p.near:
        for i in range(8):
            with p.group(c,Z,i*45):
                p.b(iron,(0,3220,-198),(145,1940,92),18,steps=0)
                p.d(WARM,(0,2597,-279),42,43,Z,n=6,bevel=0)
        # Safety rail and its return posts give a human scale to the four-metre housing.
        for i in range(9):
            p.rod(CAST,((i-4)*394,148,404),((i-4)*394,984,404),20,n=5,bevel=0)
        for y in (575,973):
            p.rod(CAST,(-1620,y,404),(1620,y,404),26,n=7,bevel=0)
        for s in SIGNS:
            p.b(iron,(s*1261,326,203),(352,92,95),9,steps=1)
            for i in range(3):
                a=1.9+.39*i
                rubs(p,(1956*s*sin(a),2240+1956*cos(a),298.46),(94,43),
                     "Oxide.Crust",Z,-a*57*s,2)



def p_a25e670f(p):
    p.hero=(-16,24)
    p.focus((-116,0,13),377,11,24)
    # A broad maple face. The cap sits just proud of the worn leather winding.
    outline=[(-361,0),(-353,-55),(-333,-74),(-268,-75),(-7,-75),(91,-74),
             (116,-65),(142,-39),(169,-25),(289,-25),(324,-29),(341,-20),(344,0)]
    blade=cutout(p,outline+[(x,-y) for x,y in outline[-2:0:-1]],"Timber.Willow",0,
                 30,.014,(6,3,1),Z,binding="Timber.Maple")
    blade.transform(lambda x,y,z:(x,max(y,-74.31),z))
    p.hull("Hide.Piping",[(192,31.4,51,10,0,0),(201,33,52,11,0,0),
             (279,33,52,11,0,0),(284,31.43,51.4,11,0,0)],X,steps=(6,2,0))
    p.d("Timber.Incision",(320,0,15.4),10,1.2,Z,n=(20,10,4),bevel=0)
    p.wire(STITCH,[(316,2,15),(326,6,22),(345,11,19),(387,15,8),(401,8,-1),
               (413,-3,-5),(410,-19,-10),(391,-24,-12),(341,-15,-18),(326,-13,-21),
               (316,-3,-14)],3.6,n=(8,5,5))
    if p.far:return
    # Pressed felt tip strokes narrow as the pen lifts.
    def felt(path,width=6,ink=VERMILION):
        with p.group((0,0,15.03+.087*sin(path[0][0])),scale=(1,1,.14)):
            a=[(x,y,15.05) for x,y in path]
            p.wire(ink,a,[width*(.95+.088*cos(i*2)) if i<len(a)-1 else width*.72
                          for i in range(len(a))],n=(5,3,3))
    felt([(-214,-42),(-208,0),(-201,42)])
    felt([(-206,40),(-180,48),(-163,45),(-155,37),(-154,26),(-161,14),
          (-180,5),(-199,2)],6)
    felt([(-196,4),(-180,-3),(-153,-37)])
    felt([(-127,41),(-132,-15),(-128,-32),(-116,-40),(-97,-38),(-82,-23),(-72,42)],6)
    felt([(-51,-37),(-42,43)])
    felt([(-42,43),(-14,-2),(5,-42)])
    felt([(5,-42),(13,37)],6)
    felt([(57,57),(48,15),(41,-15)],8.3)
    felt([(39,-32),(37,-45)],7)
    felt([(-206,-59),(-83,-56),(7,-55),(67,-61)],3.2)
    if not p.near:return
    for j in range(8):
        with p.group((201+j*10,0,0),Z,6):
            p.b("Hide.Lounge",(201+j*10,0,16.43),(3.4,48,1.27),.61,steps=1)
            p.b("Hide.Lounge",(201+j*10,0,-16.43),(3.4,48,1.27),.61,steps=1)
    p.d("Timber.Incision",(320,0,-15.31),10,1.4,Z,n=18,bevel=0)
    for s in SIGNS:
        rubs(p,(-245,s*59,15),(153,10),"Timber.Scrape",Z,1,15)
        rubs(p,(-311,s*45,-15),(61,21),"Timber.Pine",Z,7,10)
        rubs(p,(127,s*16,15),(57,18),"Timber.Pine",Z,5,7)
    felt([(-312,26),(-276,31)],3,INK)
    felt([(-276,31),(-302,-21)],3,INK)
    felt([(-236,32),(-249,32),(-265,23),(-274,-10),(-267,-23),(-255,-24)],3,INK)
    felt([(-255,-24),
          (-245,-12),(-244,-3),(-252,6),(-264,3),(-271,-4)],3,INK)
    felt([(-299,-37),(-259,-42),(-236,-36)],1.5,INK)
    for j in range(9):
        x=74+j*7
        felt([(x-2,14),(x+1,-16)],1.43,INK)
    for x in (68,103):
        felt([(x,-8),(x+32,7)],1.6,INK)
    for i in range(5):
        rubs(p,(-167+41*i,-55,15.01),(19,7),"Timber.Birch",Z,24,4)
    imprint(p,(-189,21,-15),"JUNE",19,"Timber.Incision",mul(Z,-1),-7,.091)



def p_e013761b(p):
    p.hero=(17,50)
    p.focus((686,29,137),610,9,51)
    steel=CAST
    p.r(PIT,(0,41,0),319,274,82,Y,n=(55,24,12),bevel=5)
    p.d(steel,(0,74 if p.far else 68,0),86,143 if p.far else 130,n=(29,15,7))
    for k in range(6):
        with p.group(O,Y,k*60):
            if p.near:
                p.hull(steel,[(57,64,75,11,0,47),(102,45,46,12,0,44),
                       (228,38,35,9,0,42),(282,54,64,7,0,42)],Z,steps=2)
            else:
                p.b(steel,(0,42,175),(39,43,239),6,steps=0)
    if p.hi:
        p.r(OXIDE,(0,45,0),323,309,48,n=(49,20,8),bevel=0)
        p.r(WARM,(0,129,0),75,34,23,n=(22,12,6),bevel=1.6)
        p.d(ANTHRACITE,(0,131,0),32,13,n=(25,9,5))
    if p.near:
        for i in range(6):
            x,z=radial(i,6,57,.39)
            p.d(OXIDE,(x,140,z),10,15,n=6,bevel=2)
            x,z=radial(i,6,295,.038)
            p.d("Oxide.Crust",(x,81,z),16,6,n=10,bevel=0)
            p.d(steel,(x,84,z),9.8,6,n=9,bevel=1)
        for j in range(10):
            a=1.51+j*.201
            rubs(p,(299*sin(a),81.973,299*cos(a)),(36,12),
                 "Oxide.Crust" if j%3 else WARM,Y,57*a,2)
    # Interlocked oblong links. The chain rests on alternate shoulders as it turns.
    course=[(319,18.5,0)]
    for j in range(20):
        a=.17+.68*sin(.32*j+.08)
        course.append(add(course[-1],(42.3*cos(a),0,42.3*sin(a))))
    if p.far:
        p.wire(steel,course[::3]+course[-1:],9,n=4)
    else:
        p.b(CAST,(312,23,0),(42,34,41),4,steps=1)
        for i,(a,b) in enumerate(zip(course,course[1:])):
            w=unit(sub(b,a))
            v=rotate(Y,w,radians(86-90*(i%2)+7*sin(i)))
            c=mix(a,b,.5)
            ring=[]
            n=p.q(6,4,2)
            for side in SIGNS:
                for j in range(n+1):
                    r=j*pi/n
                    ring.append(add(c,add(mul(w,side*(13+12*sin(r))),mul(v,side*12*cos(r)))))
            p.wire(PIT if i%3 else OXIDE,ring,4.85,n=(5,4,3),closed=True)
    cx,_,cz=course[-1]
    with p.group(shift=(cx+88,0,cz)):
        p.r(OXIDE,(0,24,0),94,81,48,n=(36,16,9),bevel=2)
        if not p.hi:return
        p.r("Hide.Slate",(0,25,0),85,76,38,n=(32,14,8),bevel=0)
        p.b(steel,(0,25,93),(58,35,23),4,steps=2)
        p.b(steel,(0,24,-94),(21,38,24),4,steps=1)
        p.d(COLD,(0,25,-104),7,52,n=(13,7,4))
        p.d(WARM,(0,25,104),9,6,Z,n=(15,7,4))
        if p.near:
            p.b(INK,(0,23,107.1),(4,9,1),.7,steps=2)
            for j in SIGNS:
                p.d(PIT,(j*21,26,104),4.3,4,Z,n=9,bevel=1)
                for k in range(3):
                    a=j*(.54+.36*k)
                    p.d(WARM,(95*sin(a),26,95*cos(a)),5.81,7,
                        (sin(a),0,cos(a)),n=10,bevel=1)



def p_995cb44b(p):
    p.hero=(35,21)
    p.focus((-258,976,315),1764,58,12)
    shell="Resin.Bay"
    seat="Foam.Pewter"
    inner="Aluminium.Dark"
    strip="Light.Celadon"
    # Sliding table enters the bore of a pearl ceramic scanning head.
    p.slab(inner,(-192,49,0),(2872,98,1411),221,32)
    p.hull(shell,[(70,2777,1372,218,-217,0),(130,2731,1310,205,-210,0),
                 (212,2057,865,145,-350,0),(337,1439,745,146,-480,0)])
    c=(-1083,978,0)
    if p.far:
        p.r(shell,c,901,653,887,X,n=15)
    else:
        pro=[(765,-439),(827,-426),(860,-391),(891,-292),(902,281),(887,353),
             (846,422),(807,447),(698,444),(660,396),(643,341),(637,-279),
             (644,-359),(689,-436)]
        p.l(shell,c,pro if p.near else [pro[i] for i in (1,3,5,7,8,10,11,13)],X,
            n=(56,28,13),loop=True,crease=52,
            bands={10:inner,11:inner,12:COLD} if p.near else {5:inner,6:COLD})
    p.slab(shell,(472,681,0),(2305,173,881),180,52,steps=(8,3,1))
    p.slab(seat,(435,787,0),(2167,125,780),144,42,steps=(8,3,1))
    p.hull(shell,[(116,530,685,128,677,0),(244,462,610,132,658,0),
                 (508,333,552,96,547,0),(650,685,630,112,421,0)],steps=(5,2,0))
    p.b(shell,(1564,837,0),(191,436,816),60,46,steps=(6,2,0))
    if p.far:return
    p.d(shell,(1592,906,0),240,152,X,n=(33,16,6))
    p.d(MEDICAL,(1660,906,0),157,28,X,n=(30,13,6))
    p.d(shell,(1674,906,0),139,20,X,n=(27,13,6))
    for x in (-212,327):
        p.slab(shell,(x,582,0),(86,85,714),47,16)
    p.slab(ALU,(111,545,0),(1269,37,468),31,8)
    p.slab("Resin.Cream",(-452,854,0),(347,94,433),95,34,steps=(6,2,0))
    p.r(strip,(-732,978,0),669,632,26,X,n=(54,25,9),bevel=0)
    p.r(COLD,(-1402,978,0),649,626,49,X,n=(46,24,9),bevel=0)
    p.r("Resin.Audiology",(-1100,978,0),907,885,28,X,n=(60,24,9),bevel=0)
    for s in SIGNS:
        p.slab(inner,(366,669,s*436),(1441,37,46),14,6,steps=2)
        p.b(shell,(1314,804,s*418),(398,136,70),53,21,steps=(6,2,0))
        p.b(inner,(1377,823,s*448),(172,76,28),19,4,steps=2)
        p.b(shell,(-636,1026,s*783),(41,268,222),19,7,steps=2)
    if p.near:
        p.r(seat,(-1480,978,0),882,839,20,X,n=50,bevel=0)
        p.r(ALU,(-642,978,0),787,762,22,X,n=59,bevel=0)
        for s in SIGNS:
            p.d(ALU,(-627,1080,s*787),48,56,X,n=17)
            p.d(strip,(-599,1080,s*787),33,8,X,n=17,bevel=0)
            for i in range(6):
                p.b(COLD,(-634,913+i*17,s*820),(56,7,89),1,steps=0)
                p.b(PIXEL,(1333+i*21,814,s*462),(12,16+15*cos(i*.78),3),1,steps=0)
            for j in range(4):
                a=-.454+j*.285
                p.d(WARM,(-854,978+902*sin(a),s*902*cos(a)),17,17,
                    (0,sin(a),s*cos(a)),n=10,bevel=0)
        for i in range(12):
            with p.group(c,X,30*i):
                p.b(inner,(-995,1610,0),(301,29,81),6,steps=1)
                p.b("Light.Fluorescent",(-987,1594,0),(214,18,34),4,steps=1)
        p.slab("Resin.Cream",(262,839,0),(861,35,692),117,16)
        for i in range(3):
            p.slab(seat,(953+103*i,834,0),(69,56,608),33,17)



def p_5af265ab(p):
    p.hero=(29,20)
    p.focus((-40,188,96),277,-19,8)
    frame_mat="Resin.Cream"
    n=p.q(50,23,12)
    m=p.q(13,7,3)
    c=(0,129,0)
    def shell_point(az,t,offs=0):
        # A scooped brow, rolled lip and separate dark lining.
        a=(.635*exp(-(abs(atan2(sin(az),cos(az)))/.495)**4))*(1-t)+t*1.52
        return (sin(az)*cos(a)*(154+offs),129+(147+offs)*sin(a),cos(az)*cos(a)*(165+offs))
    rings=[[shell_point(TAU*i/n,j/m,d) for i in range(n)]
           for d,levels in [(0,range(m+1)),(-8,range(m,-1,-1))] for j in levels]
    closed_loft(p,ALU,rings,crease=55,bands={j:ANTHRACITE for j in range(m+1,2*m+1)})
    if p.hi:
        p.d(WARM,(0,274,0),13,10,n=(16,8,4))
        p.wire(COLD,rings[0],5.5,n=(6,4,3),closed=True)
    for s in SIGNS:
        x=s*194
        p.b(frame_mat,(x,15,-9),(93,30,238),11,6)
        p.b(frame_mat,(x,81,8),(69,123,77),14,6)
        p.d(frame_mat,(x,142,8),44,61,X,n=(23,11,5))
        p.d(WARM,(s*158,143,8),29,46,X,n=(18,8,4))
        if p.hi:
            p.d(ALU,(s*225,142,8),34,14,X,n=(17,10,5))
            p.d(ABS,(s*233,142,8),26,12,X,n=(15,9,4))
            p.b(MEDICAL,(x,59,47),(51,37,8),6,steps=1)
            p.b(WARM,(x,94,9),(73,8,79),4,steps=1)
            p.d("Light.Amber",(x,59,52),6,5,Z,n=8)
            p.rod(ALU,(x,25,-102),(x,104,-19),9,n=(13,7,4),bevel=0)
            p.rod(CAST,(x,22,80),(x,76,29),11,n=(10,6,4),bevel=0)
        if p.near:
            p.screw((s*239,142,8),16,(s,0,0),COLD)
            for i in SIGNS:
                p.screw((x+i*21,30,85),6,Y,COLD)
                p.b(COLD,(x+13*i,72,46),(3,48,6),.9,steps=1)
            p.curve(ABS,[(x,126,-20),(x,127,-175),(s*83,8,-157),(s*53,215,-117)],
                    5.1,n=6,k=14)
    if p.far:return
    for j,(count,tilt) in enumerate(((13,.17),(10,.43),(8,.701),(4,.888))):
        for k in range(count):
            a=TAU*(k+.5*(j%2))/count
            pt=shell_point(a,tilt)
            w=unit(sub(pt,c))
            main=j%2==0
            if not p.near and not main:continue
            p.d(PIT if main else WARM,pt,14 if main else 9,8,w,n=(9,6,4),bevel=0)
            if p.near:
                p.l(COLD,add(pt,mul(w,3)),[(10,-1),(10,2),(7,6),(3,7)]
                    if main else [(6,-1),(6,2),(4,4)],w,n=8)
                if main:
                    p.d(CAST,add(pt,mul(w,10)),2.88,1.8,w,n=6,bevel=0)



def p_246b3595(p):
    p.hero=(-22,14)
    p.focus((-12,141,6),121,24,21)
    white="Resin.Bay"
    pearl="Resin.Cream"
    # The narrow stem bows above the ear. Three feelers turn in over the temple.
    base=p.hull(white,[(0,27,17,7,-7,0),(2,33,21,10,-6,.1),
                  (10,29,20,9,-4,.4),(25,15,14,6,1,0),
                  (33,8,9,3,1,0)],steps=(8,3,1))
    trunk=[(1,30,0),(3,87,2),(-61,105,0),(-51,139,1),
           (-42,169,4),(8,161,14),(31,136,25)]
    p.curve(white,trunk,(4.41,2.01),n=(18,9,5),k=(29,14,5))
    prongs=[
        [(-42,105,1),(-31,124,1),(-5,137,7),(19,114,17)],
        [(-39,154,4),(-39,181,-11),(15,183,-17),(27,153,-15)],
    ]
    for h in prongs:
        p.curve(white,h,(2.95,1.61),n=(16,8,4),k=(26,14,5))
    if p.far:return
    p.slab("Foam.Pewter",(-6.1,4,.1),(33.2,1.66,21.29),10.1,.42)
    p.d(ALU,(1,29.2,0),6.12,2.8,n=(21,12,5))
    p.d("Glass.Opal",(-5,14.7,8.8),4.51,3.7,Z,n=(20,9,4))
    p.d(COLD,(-4,13.81,-9.7),6.31,3.49,Z,n=(18,9,4))
    p.d(ANTHRACITE,(-4,13.81,-11),4.74,2.6,Z,n=(16,8,4))
    for i,path in enumerate(prongs+[trunk]):
        t=path[-1]
        w=unit(sub(t,path[-2]))
        p.d(ALU,t,2.4,2.4,w,n=(14,7,4))
        p.s(pearl,add(t,mul(w,1.91)),(2.61,3.03,2.48),n=(14,7,4),m=(7,4,3))
        if p.near:
            p.d("Light.Celadon",add(t,mul(w,4.25)),1.47,.94,w,n=13)
            p.r(ANTHRACITE,add(t,mul(w,-.61)),2.53,1.86,.58,w,n=16,bevel=0)
    if not p.near:return
    with surface_print(p,base,0):
        p.screw((-15.8,8,0),1.35,Z,ALU)
        p.screw((3.13,9,0),1.2,Z,ALU)
    p.d("Light.Fluorescent",(-5,14.74,10.58),2.91,.69,Z,n=21)
    for i in range(5):
        p.b(ANTHRACITE,(-9+2.3*i,6,-10.26),(.63,2.21,1.2),.3,steps=2)
    rubs(p,(-6,4,10.741),(4.31,.46),MEDICAL,Z,-2,6)

