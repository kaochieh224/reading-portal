"""Keepsakes and tools that have outlived their first owners."""
from tailoring import *



def p_59b23140(p):  # Rescued dog's oval collar, pierced tongue, split ring and battered number tag
    p.hero=(28,39)
    p.focus((16,16,73),113,-9,27)
    hide="Hide.Oxblood"
    rim="Hide.Nap"
    steel="Alloy.OldNickel"
    def belt(u,v,offset=0):
        a=-.48+u*(TAU+.81)
        r=1.8*sin(a*3+.16)+offset+7.44*min(1,max(0,(u-.766)*14))
        flare=1.6*abs(2*v-1)**1.6
        return ((91+r+flare)*sin(a),30*v+1.15*v*sin(7*a), (73+r+flare)*cos(a))
    if p.near:
        collar=pierced(p,hide,belt,13,135,[(j,j+2,5,7) for j in range(103,130,5)],
                       4.46,edge=rim)
    else:collar=p.skin(hide,belt,(7,5,2),(61,49,23),5.37,edge=rim)
    collar.transform(lambda x,y,z:(x,max(y,0) if y>1.3 else 0,z))
    mottled(collar,lambda x,y,z:max(0,1-abs(y-25)/7)*(.5+.5*cos(z*.2+x*.079)),(.44,.27,.18))
    if p.hi:
        for v in (.12,.884):
            binding(p,lambda t:belt(t,v,2.37),"Wax.Thread",.56,63)
        with p.group(O,Y,-21):
            p.border(steel,(0,19.46,82),26,33,4,2.61,n=(9,6,3),steps=(5,3,0))
            p.rod("Metal.Dull",(-13,16,80),(14,16,83),1.52,n=(11,7,4))
            p.d("Alloy.Pitted",(12,17.58,82),3.31,31,Y,n=(16,7,4))
            p.b(LEATHER,(25,16,79),(10,31,8),2.1)
        for i in (39,55):
            with p.group(O,Y,i):
                x=17*sin(radians(i))*cos(radians(i))
                z=73+17*sin(radians(i))**2+1.8*sin(radians(i)*3+.16)
                p.d(steel,(x,14,z+2),3.51,4.2,Z,n=(19,8,4))
    else:p.b("Alloy.Pitted",(-26,19.39,76),(32,38,12),4)
    p.b(LEATHER,(24,16,76),(14,30,15),3)
    p.t(steel,(24,23,86),9.71,1.71,X,n=(28,14,6),m=(7,5,3))
    with p.group((24,15,93),X,14):
        p.d("Alloy.Zinc",(24,15,93),13.41,2.12,Z,n=(38,17,7))
        if p.hi:
            p.t(steel,(24,15,93.81),12,.82,Z,n=(38,15,6),m=(6,4,3))
            imprint(p,(24,14,94.08),"25",7.71,INK,Z,0)
            rubs(p,(21,8,94.07),(8,1.68),"Alloy.Bare",Z,25,4)

def p_333ddcb8(p):  # Ash-shaft mountaineering axe, drop-forged adze, pick teeth and faded wrist leash
    p.hero=(34,19)
    p.focus((-23,576,0),349,-24,26)
    head="Metal.Grey"
    tip="Alloy.Bare"
    wood="Timber.Handle"
    shaft=p.hull(wood,[(32,22,19,9),(55,28,22,9),(100,32,23,11),(282,28,23,10),
            (520,32,22,10),(568,35,25,11),(611,40,25,11)] if p.hi else
            [(28,24,19,9),(311,28,21,8),(615,37,25,11)],steps=(8,4,0))
    long_grain(shaft)
    p.l(tip,O,[(3,0),(4,6),(11,32),(17,41),(17,63),(13,69)] if p.hi else
          [(4,0),(17,44),(17,61)],n=(18,11,5))
    neck=p.hull(head,[(539,34,24,9),(559,39,28,9),(597,44,36,11),(629,45,31,8)],
        steps=(6,3,0))
    if p.hi:
        pick=[(-16,-19),(-39,-15),(-77,-19),(-124,-39),(-153,-67),
              (-154,-73),(-135,-59),(-119,-49),(-93,-43),(-34,-41),(-16,-49)]
        cutout(p,pick,head,0,11,.041,steps=(9,3,1),c=(0,638,0),binding=tip)
        for j in range(8):
            x=-121+9.97*j
            h=588+(j**.5)*3.03
            p.cut(tip,[(x-2,h+10),(x+9,h+8),(x+10,h-8)],7)
        p.hull(head,[(8,28,27,5,0,608),(40,24,19,5,0,615),(82,47,13,4,0,607),
               (102,67,9,2,0,597),(107,73,2.71,1.3,0,594)],X,steps=(4,1,0),
               bands={3:tip})
        for j in (563,593,617):
            p.d("Alloy.Foxed",(0,j,0),5.42,36,Z,n=(16,8,3))
        p.d("Paint.Forest",(0,489,0),20,32,n=(19,10,4))
        p.r("Alloy.Pitted",(20,492,0),12,6,12,Z,n=(19,9,4))
        ribbon(p,[(27,494,0),(117,392,-7),(103,267,-6),(67,269,0),
                (26,271,6),(13,385,7),(16,488,1)],17,3.21,
               "Cloth.Strap",Z,.39,"Cloth.Olive",k=(21,10,3))
        if p.near:
            for j in range(3):
                p.t("Alloy.File",(0,[563,593,617][j],17.66),5,.92,Z,n=18,m=6)
            for s in SIGNS:
                rubs(p,(-69,612,5.51*s),(45,5),"Oxide.Wash",Z,8,6)
                rubs(p,(-109,601,5.51*s),(22,6),"Alloy.Bare",Z,25,5)
            for y in (471,504,540,71):
                p.t("Alloy.Pitted",(0,y,0),16.5,2.29,n=23,m=6)
            for j in range(10):
                p.d("Cloth.Binding",(0,126+j*6,0),16.8,6.36,n=16,bevel=.66)
            with surface_print(p,neck,0):
                rubs(p,(0,575,.015),(14,4),"Oxide.Crust",Z,26,4)
    else:
        p.wire(head,[(-155,566,0),(-113,595,0),(-73,604,0),(9,609,0)],[3,8,13,17],n=5)
        p.hull(head,[(11,21,29,4,0,612),(108,72,6,2,0,596)],X,steps=0)
        p.wire("Cloth.Strap",[(11,482,0),(67,417,0),(84,348,0),(79,294,0),
                (65,269,0),(46,274,0),(15,377,3),(10,450,4)],6.41,n=4)

def p_98662fce(p):  # Courier top box with wraparound reflector, pressed wing ribs and rack clamps
    p.hero=(30,24)
    p.focus((34,268,167),386,-24,26)
    metal="Alloy.Zinc"
    shell="Paint.Claret"
    trim="Rubber.Soot"
    for s in SIGNS:
        p.slab("Alloy.Blackened",(s*138,14,0),(53,28,318),7)
        if p.hi:
            for t in SIGNS:
                p.slab(metal,(s*138,6,t*89),(77,12,32),6)
                for j in SIGNS:
                    p.d("Alloy.Pitted",(s*138+j*31,5,t*89),6,10,n=(7,6,3))
    box=p.hull(shell,[(25,390,276,24),(34,423,301,37),(71,458,337,49),(241,482,354,53),
                 (279,487,358,54)] if p.hi else [(25,409,290,31),(279,489,357,44)],steps=(9,4,1))
    mottled(box,lambda x,y,z:.71*max(0,1-abs(y-37)/77),(.25,.28,.25))
    p.slab(trim,(0,275,0),(498,21,370),53,steps=(8,4,1))
    lid=p.hull(shell,[(280,494,367,51),(314,492,360,57),(333,467,344,51),
            (347,419,301,44),(350,396,275,39)] if p.hi else
            [(280,498,372,45),(350,421,302,47)],steps=(9,4,1))
    mottled(lid,lambda x,y,z:.43+.33*cos(x*.018)*sin(z*.014),(1.32,1.23,1.14))
    latch(p,(0,261,184),30,metal)
    if p.hi:
        for s in SIGNS:
            p.b("Alloy.Tin",(s*127,264,-177),(72,53,12),7)
            p.d("Alloy.Foxed",(s*127,272,-188),10,79,X,n=(16,9,4))
            p.b("Metal.Dull",(s*131,216,176),(158,47,13),9,steps=(4,1,0))
            p.b("Enamel.Vermilion",(s*131,216,184),(149,41,9),8)
            if p.near:
                for j in range(11):
                    p.b("Paint.Claret",(s*131-57+11.4*j,216,188.39),(2.1,36,1.2),.8,steps=(1,0,0))
            p.b(metal,(s*237,155,-26),(163,25,14),4,axis=X)
            for z in (84,-84):
                p.b("Paint.Wine",(s*237,139,z),(37,152,19),9,axis=X,steps=(4,1,0))
            for x in range(4):
                p.slab("Resin.Polish",(s*(123+x*22),350,0),(12,7,198),5,steps=(3,1,0))
        with surface_print(p,box,0):
            p.b("Paper.Tide",(8,128,.14),(176,73,1.84),4,roll=-3)
        with surface_print(p,box,0):
            imprint(p,(7,126,1.2),"084",41,INK,Z,-3,.1)
        rubs(p,(169,224,188.53),(41,7),"Dust.Talc",Z,17,6)
        rubs(p,(38,350.03,50),(79,18),"Paint.Primer",Y,-42,7)
        if p.near:
            with surface_print(p,box,0):
                rubs(p,(-128,108,.015),(51,14),metal,Z,12,6)
                rubs(p,(142,166,.009),(73,8),"Paint.Primer",Z,-27,5)
            p.d("Alloy.OldNickel",(0,274,201),11,8,Z,n=19)
            p.b(INK,(0,274,205),(3,15,1),1)
    else:
        p.b("Enamel.Vermilion",(0,211,178),(409,46,17),4)
        p.b(metal,(0,274,-181),(326,29,32),3)
        p.b(metal,(0,266,194),(38,43,21),3)

def p_9aa4be16(p):  # Miniature tape camcorder with a swivel screen, recording tally and cracked hand strap
    p.hero=(30,26)
    p.focus((-7,47,43),106,-26,28)
    grey="Paint.Fog"
    dark="Resin.Moulded"
    metal="Metal.Grey"
    p.slab("Resin.Smoke",(0,7,-3),(65,14,112),7)
    p.hull(grey,[(-62,57,68,12,0,44),(-55,71,79,13,0,43),
            (11,73,80,15,0,43),(47,72,74,17,0,44),(54,66,66,17,0,45)] if p.hi else
            [(-60,70,78,13,0,42),(54,71,76,13,0,43)],Z,steps=(6,3,0))
    p.d(metal,(-8,58,18),27.1,87,Z,n=(31,16,6))
    lens(p,(-8,58,60),25,24,Z,"Resin.Smoke","Optics.Violet","Alloy.OldNickel")
    p.b(dark,(4,38,-65),(46,58,21),6)
    p.d(GRIP,(-11,76,-56),14,38,Z,n=(22,12,6))
    p.d("Rubber.Case",(-11,76,-75),16,12,Z,n=(24,12,5))
    p.d("Resin.Polish",(35,42,32),7.2,53,n=(19,9,4))
    with p.group((36,42,32),Y,-13):
        p.b(grey,(79,42,32),(82,62,9.61),5)
        p.b(dark,(79,42,36.6),(76,57,3),4)
        p.b("Optics.Iris",(77,42,38.24),(68,49,1.1),2)
        if p.hi:
            p.d("Enamel.Vermilion",(49,61,38.83),2.17,.56,Z,n=(14,7,5))
            imprint(p,(60,61,38.82),"REC",4.32,"Paper.Aged",Z,0)
            imprint(p,(97,23,38.82),"00:15",4.16,"Paper.Aged",Z,0)
            for y in (29,43,56):
                p.b(GRIP,(115,y,38.1),(4,8,2),1.26,steps=(2,1,0))
            p.bolts(79,42,27.31,69,51,1.42,"Alloy.Tin",BACK)
            rubs(p,(72,23,27.18),(20,4),"Alloy.Bare",BACK,23,5)
    if p.hi:
        p.b("Alloy.File",(35,44,-11),(72,57,6),5,axis=X)
        p.b("Alloy.Blackened",(-35,38,-5),(87,60,7),6,axis=X)
        p.b("Resin.Smoke",(-38,37,-3),(81,51,6),8,axis=X)
        p.b("Rubber.Soot",(-11,76,-81),(21,16,1),4)
        p.d("Glass.Tinted",(-11,76,-81.4),6.3,1.5,Z,n=(15,9,4))
        p.d("Paint.Carmine",(26,56,-59),7.85,7,Z,n=(17,8,4))
        p.slab("Resin.Smoke",(1,81,24),(39,10,42),4)
        grille(p,(-6,86,23),18,29,8,GRIP,Y)
        p.d("Alloy.OldNickel",(-12,21,55),5,6,Z,n=(16,8,4))
        p.b("Resin.Polish",(16,25,54),(23,14,6),4)
        p.b("Glass.Opal",(15,25,57),(18,10,3),2)
        p.d("Glass.Signal",(24,43,54),3.5,4,Z,n=(14,7,4))
        p.d("Alloy.File",(0,.5,3),7,1.6,n=(13,8,4))
        p.d(GRIP,(0,-.1,3),4.6,.6,n=(12,7,4))
        ribbon(p,[(-32,32,-50),(-68,43,-48),(-62,29,45),(-32,28,38)],
               22,4.4,"Hide.Black",Y,.19,"Hide.Nap",k=(21,9,4))
        if p.near:
            p.d("Alloy.Woven",(29,77,-25),6,24,Z,n=16)
            p.b("Resin.Smoke",(29,81,-23),(12,5,11),1)
            rubs(p,(15,27,58.502),(7,1.56),"Alloy.Bare",Z,-33,4)
    else:p.b(BOOT,(-42,35,-4),(31,21,85),2)

def p_2e6729aa(p):  # Espresso and a notched ashtray, one cigarette across the lip on a checkerboard tray
    p.hero=(22,44)
    p.focus((42,39,6),191,31,51)
    china="China.Bone"
    tray="Resin.Smoke"
    p.slab(tray,(0,5,0),(287,9.36,189),21,steps=(8,4,0))
    p.border("Alloy.Foxed",(0,10.1,0),278,181,17,5.32,Y,n=(8,5,3))
    if p.hi:
        for j in range(6):
            for k in range(9):
                if (j+k)%2:
                    p.slab("Paint.Linseed",((k-4)*28.8,9.78,(j-2.5)*28.8),
                           (28.49,.84,28.49),.31,steps=(0,0,0))
    x=-61
    p.l(china,(x,9.52,0),[(29,0),(37,0),(44,2),(65,11),(66,13),(63,14),
        (58,13),(36,6),(28,5)] if p.hi else [(38,0),(65,12),(59,15),(30,6)],n=(43,21,8))
    p.vessel(china,(x,14.16,0),[(21,0),(24,1),(24,4),(28,7),(32.5,14),
           (35,25),(36,52),(35.6,56)] if p.hi else [(24,0),(35,19),(36,56)],
           3.56,n=(50,23,8),inside="China.Ochre",rim="China.Bone")
    p.curve(china,[(x-34,58,0),(x-66,71,0),(x-68,28,0),(x-31,31,0)],
          (5.3,4.5),k=(24,12,4),n=(10,6,3))
    p.d("Organic.Roast",(x,53,0),32.58,6,n=(39,17,6))
    if p.near:p.d("Liquid.Malt",(x,57.3,0),32.68,3.6,n=52)
    y=9.43
    ash="Glass.Bottle"
    dish=p.l(ash,(66,y,0),[(39,0),(48,0),(52,3),(55,13),(58,34),(55,38),(47,38),
            (45,36),(39,12),(34,9)] if p.hi else
            [(48,0),(57,36),(45,36),(35,8)],n=(64,27,9))
    if p.hi:
        def notches(a,b,c):
            angle=atan2(a-66,c)
            return (a,b-6.4*max(0,cos(angle*4))**18*min(1,max(0,(b-y-13)/21)),c)
        dish.transform(notches)
        p.t("China.Ink",(x,65,0),35.96,.97,n=(43,18,5),m=(6,4,3))
        p.t("Skin.Caramel",(x,58.82,0),31.63,1.02,n=(45,17,5),m=(7,4,3))
        with p.group((66,24,0),Y,29):
            p.d("Paper.Return",(64,22,3),4.25,37,X,n=(13,6,4))
            p.d("Paper.Kraft",(83,22,3),4.2,17.3,X,n=(13,6,4))
            p.d("Stone.Ash",(45,22,3),4.58,5.5,X,n=(13,6,4))
        for j in range(p.q(17,5,1)):
            a,b=radial(j,17,7+21*p.rng.random())
            p.s("Stone.Ash" if j%3 else "Earth.Humus",(66+a,19.34,b),(4.4,2.1,3.6),
                 n=(7,5,4),m=(4,3,2),warp=.035)
    with p.group((66,44.9,54),X,-15):
        p.d("Paper.Ivory",(66,44.9,32),4.15,64,Z,n=(22,9,5))
        p.d("Paper.Saffron",(66,44.9,71),4.24,23,Z,n=(19,9,4))
        if p.hi:
            p.d("Stone.Ash",(66,44.9,-2),4.2,7.7,Z,n=(16,8,4))
            p.d("Earth.Humus",(66,44.9,1),4.48,3.54,Z,n=(19,7,3))
            p.d("Wax.Thread",(66,44.9,63),4.48,2,Z,n=(16,6,3))

def p_c9b9ef7f(p):  # A bent dry twig caught under an engraved wedding band
    p.hero=(30,21)
    p.focus((1,83,1),86,-16,36)
    bark="Bark.Oak"
    light="Bark.Twig"
    sap="Timber.Salt"
    band="Alloy.Gilt"
    n=p.q(32,14,6)
    trunk=p.loft(bark,[[(x,r*(.86+cos(a)) if cos(a)>-.82 else 0,
                     z+(r+.51*sin(5*a+.13*x))*sin(a))
                 for j in range(n) for a in [(j+.5)*TAU/n]]
                 for x,r,z in [(-66,15,-9),(-49,18,-7),(-22,19,1),(-13,20,3),
                                 (4,18,2),(27,14,1),(41,13,3),(53,11,7)]])
    star_caps(trunk)
    for cap in trunk.faces[-2*n:]:cap.mat=sap
    branch=p.curve(light,[(-14,21,0),(-13,51,7),(6,46,1),(2,81,0),
                (-1,113,-4),(9,108,-2),(15,146,2)],(11,3.72),n=(21,10,4),k=(18,9,4))
    branch.transform(lambda x,y,z:(x+.57*sin(.93*z+.45*y),y,z+.54*cos(.64*x+.47*y)))
    branch.faces[-1].mat=sap
    p.curve(bark,[(-3,59,1),(-13,85,7),(-39,78,4),(-43,109,12)],
             (6.7,2.4),n=(15,8,4),k=(19,8,3))
    p.curve(light,[(2,78,1),(17,70,-2),(25,91,-8),(40,86,-6)],
             (5.3,1.9),n=(13,7,3),k=(17,7,3))
    p.curve(light,[(6,115,-2),(-12,123,-9),(-13,139,-2),(-20,142,4)],
             (4,1.11),n=(13,7,4),k=(16,6,3))
    c=(4,84,1)
    with p.group(c,Z,-18):
        p.r(band,c,12.3,9.52,7,Y,n=(61,24,7),bevel=1.05)
        if p.hi:
            for s in SIGNS:
                p.t("Alloy.Leaf",(4,84+s*2.18,1),12.18,.39,n=(49,19,6),m=(6,4,3))
            if p.near:
                for j in range(24):
                    with p.group(c,Y,j*15):
                        p.b("Alloy.Foxed",(4,84,13.24),(1.95,.49,.22),.22,roll=34,steps=(2,1,0))
    if p.hi:
        for x,y,z,r in [(-36,87,8,2.8),(5,79,3,5.1),(-9,46,11,6),(25,17,9,8)]:
            p.s("Bark.Sapling",(x,y,z),(r,r*1.13,r),n=(13,7,4),m=(7,4,3),warp=.044)
        blade_leaf(p,[(-41,99,9),(-50,114,12),(-60,107,16),(-68,99,22)],13,
               side=Z,mat="Flora.Wilt",ripple=.23,grids=((15,7),(6,4),(3,2)),twist=.87)
        p.curve("Bark.Twig",[(30,16,-1),(36,23,-18),(37,40,-18),(45,41,-23)],
                 (4,1.7),n=(10,6,4),k=(14,7,3))
    else:
        p.rod(light,(-40,100,10),(-67,102,19),4.4,n=4)
        p.rod(bark,(27,11,2),(45,40,-21),3.1,n=3)

def p_045c062c(p):  # Split-flap bedside alarm left one minute before midnight
    p.hero=(33,21)
    p.focus((17,54,41),153,-17,15)
    shell="Timber.Walnut"
    trim="Alloy.OldNickel"
    dark="Rubber.Soot"
    p.b(shell,(0,56,-3),(231,105,113),19,5,steps=(10,5,1))
    p.slab("Resin.Smoke",(0,4,-2),(184,8,90),8)
    p.b("Alloy.Blackened",(0,56,51),(221,96,13),15,steps=(8,4,1))
    p.b(INK,(0,56,57),(202,81,5),8)
    p.d("Resin.Polish",(118,58,-1),29,17,X,n=(34,16,6))
    p.d("Paint.Ochre",(-57,110,-22),11,14,n=(28,13,5))
    if p.far:p.b("Resin.Smoke",(0,55,-60),(199,71,10),8)
    if p.hi:
        p.border(trim,(0,56,57.5),211,86,11,2.58,n=(7,5,4))
        for j,x in enumerate([-71,-27,27,71]):
            for s in SIGNS:
                with p.group((x,56,59),X,s*1.73):
                    p.b("Resin.Moulded" if s>0 else "Resin.Smoke",(x,56+16.2*s,60),
                        (42,31.57,4.56),2,steps=(4,1,0))
                    p.b(dark,(x,56+33.4*s,59),(39,4,3.61),1,steps=(1,1,0))
            if p.near:
                imprint(p,(x,56,62.83),"1159"[j],47,"Paper.Return",Z,0,.153)
                p.b(INK,(x,56,64.21),(41,1.58,1.95),.27)
                for s in SIGNS:p.d(trim,(x+s*19,56,62.7),1.69,5.6,X,n=11)
        for s in SIGNS:
            p.d(IVORY,(0,56+8*s,60),2.32,3,Z,n=(12,6,3))
            p.b("Metal.Grey",(s*66,52,-60),(69,63,6),6)
            grille(p,(s*66,54,-63),51,41,7,"Resin.Polish",BACK)
        p.d(INK,(126,58,-1),21,5,X,n=(19,9,4))
        if p.near:
            p.d(trim,(128,58,-1),12,2,X,n=18)
            p.t("Alloy.Pitted",(124,58,-1),27.5,2.18,X,n=31,m=7)
            for x in [22,44,66]:
                p.d("Resin.Polish",(x,109,-2),7.7,9,n=13)
            rubs(p,(87,108.46,21),(29,7),"Timber.Scrape",Y,30,5)
            p.bolts(0,52,-59.5,209,63,2.75,"Alloy.Pitted",BACK)

def p_db158886(p):  # Partly packed moving carton, punched handholds, stretched tape and folded bedding
    p.hero=(32,33)
    p.focus((54,336,24),691,-22,47)
    board="Paper.Kraft"
    cut="Paper.Cut"
    tape="Paper.Saffron"
    p.slab(board,(0,4,0),(573,8,405),5)
    for s in SIGNS:
        panel=p.skin(board,lambda u,v:((u-.5)*571,4+v*374,
                s*(199+2*v*sin(pi*u)+1.2*sin(5*u)*sin(pi*v))), (9,5,2),(19,8,3),7.5,edge=cut)
        mottled(panel,lambda x,y,z:max(0,1-abs(y-6)/128)*(.75+.18*cos(.05*x)),
                (.38,.28,.19))
        if s>0 and p.hi:
            with surface_print(p,panel,0):
                label=p.skin("Paper.Aged",lambda a,b:(-66+246*(a-.5)+9*b,102+111*b-12*a,.25),6,11,1.64)
                p.b(tape,(162,183,.43),(56,356,2.4),2)
                p.b(tape,(-212,113,.31),(48,200,2.33),2)
            with surface_print(p,label,0):
                imprint(p,(-69,151,.194),"4B",53,INK,Z,-5,.093)
            with surface_print(p,panel,0):
                for i in range(3):
                    p.b("Print.Inkwash",(155,151+i*21,1.08),(163,5,2.4),1,roll=i*2)
        if p.hi:
            def side(u,v):
                return (s*(282+7.2*sin(pi*u)*v),4+373*v,(u-.5)*399)
            pierced(p,board,side,(17,11,3),(25,15,3),
                    [(8,16,12,14)] if p.near else [(5,9,7,9)],7.71,edge=cut)
        else:p.b(board,(s*281,191,0),(11,376,401),3)
        with p.group((0,374,s*201),X,s*(98 if s>0 else 47)):
            p.skin(board,lambda u,v:((u-.5)*563,374+192*v,201*s+v*(11*sin(7*u)-12*v)),
                   (7,4,2),(19,9,3),7,edge=cut)
        with p.group((s*282,374,0),Z,s*(117 if s<0 else -65)):
            p.skin(board,lambda u,v:(s*(282+v*7*sin(6*u)),374+192*v,(u-.5)*391),
                   (7,4,2),(17,7,3),7,edge=cut)
    p.slab("Cloth.Ranch",(-37,120,4),(468,232,351),62)
    p.slab("Cloth.Fleece",(-14,277,-13),(456,106,311),68)
    p.slab("Cloth.Wool",(-35,344,-1),(391,58,283),41)
    if p.hi:
        for j in (0,1):
            ribbon(p,[(-152+51*j,372,49),(-160+43*j,403,109),(-35+43*j,396,63),
                   (82+42*j,365,90)],49,5.4,"Cloth.Strap",Z,.79)
        with p.group((0,334,-79),Y,-7):
            p.slab("Timber.Birch",(52,379,-68),(279,29,125),9)
            p.slab("Paper.Press",(52,392,-68),(262,9,108),5)
        if p.near:
            for j in range(21):
                x=50+7.42*j
                p.rod("Paper.Tide",(x,0,196),(x+2,0,202),1.74,n=5,bevel=0)

def p_11fd28ec(p):  # Mechanical cuckoo clock with little doors, carved eaves and hanging cone weights
    p.hero=(27,18)
    p.focus((-3,311,52),285,-15,23)
    oak="Timber.Violin"
    dark="Timber.Ebony"
    roof="Timber.Walnut"
    iron="Alloy.Boiler"
    p.cut(oak,[(-101,203),(101,203),(101,361),(0,449),(-101,361)],118,0,edge=roof)
    p.slab(roof,(0,204,0),(237,17,145),8)
    p.slab(oak,(0,191,0),(217,16,131),8)
    for s in SIGNS:
        p.beam(roof,(0,448,0),(s*141,342,0),21,163,roll=90)
        if p.hi:
            p.beam(dark,(0,438,73),(s*135,337,73),12,9)
            p.b("Timber.Maple",(s*91,273,62),(11,127,9),2)
            p.b(roof,(s*20,374,62),(39,55,8),5)
        p.rod(iron,(s*54,185,6),(s*54,85+s*44,7),2.25,n=(7,5,3))
        y=63+s*44
        p.l(iron,(s*54,y,7),[(4,-18),(9,-15),(17,-1),(18,15),(15,31),(6,44),(4,51)]
                 if p.hi else [(6,-18),(18,8),(8,48)],n=(17,10,5))
        if p.near:
            for j,r in enumerate((9,14,16,18,18,17,15,15.1)):
                p.t("Alloy.Foxed",(s*54,y+j*6-11,7),r,(2.3,3.19),n=13,m=5)
            for j in range(7):
                with p.group((0,447,0),Z,-s*37):
                    p.slab("Timber.Nut",(s*(j*23+13),457+j*.1,0),(27,4,159),3,steps=(2,1,0))
    p.rod("Timber.Handle",(0,203,27),(6,44,28),6,n=(13,7,4))
    p.d("Alloy.Foxed",(5,37,32),37,13,Z,n=(40,19,9))
    p.d(iron,(5,2,32),7,7,n=(13,7,4))
    p.d("Alloy.Gilt",(5,37,39),30,5,Z,n=(28,11,5))
    p.dial((0,279,67),66,42,"Alloy.Foxed","Paper.Tide",INK)
    if p.far:p.b(roof,(0,373,83),(43,54,51),4)
    if p.hi:
        p.b(dark,(0,374,65),(53,57,4),12)
        p.b(oak,(0,346,78),(70,9,43),3)
        for s in SIGNS:
            with p.group((s*26,373,68),Y,s*63):
                p.b(roof,(s*13,373,68),(26,50,4),4)
        p.s("Timber.Handle",(0,365,83),(11,16,12),n=(16,9,4),m=(10,6,3))
        p.s("Timber.Nut",(0,382,88),(9,9,9),n=(14,9,4),m=(10,6,3))
        p.l(OCHRE,(0,382,93),[(4,0),(5,3),(.51,17)],Z,n=(11,6,4))
        p.b(INK,(-13,284,81.5),(30,4.33,3),1,roll=-23)
        p.d("Alloy.Gilt",(0,279,84),6,8,Z,n=(13,8,4))
        if p.near:
            for s in SIGNS:p.d(INK,(s*6.6,384,93),1.58,3,Z,n=9)
            p.ticks((0,279,80.1),52,12,360,"Paint.Claret",Z,.19,.059)
            p.d("Alloy.Blackened",(0,391,-60),7,4,Z,n=17)


def p_409952a5(p):  # Two slightly parted fusuma with tarnished recessed pulls, paper seams and faded marsh grass
    p.hero=(29,14)
    p.focus((330,743,20),985,-19,20)
    timber="Timber.Ebony"
    track="Timber.Oiled"
    skin="Paper.Return"
    for y in (24,1783):
        p.slab(track,(0,y,0),(1804,48,148),6)
        if p.hi:
            for z in (-51,0,51):
                p.slab("Timber.Nut",(0,48 if y==24 else 1759,z),(1784,8,11),2)
    for j in SIGNS:
        x=-229 if j==1 else 427
        z=j*26
        surface=p.b(skin,(x,905,z),(873,1723,30),4)
        long_grain(surface,1683,1597)
        mottled(surface,lambda x,y,z:.29+.44*max(0,1-y/455)+.1*sin(.007*x),(.46,.39,.23))
        for s in SIGNS:
            long_grain(p.b(timber,(x+s*435,905,z),(26,1726,43),5))
            p.b(timber,(x,903+s*843,z),(858,31,41),3)
        hx=x-357*j
        p.d("Alloy.Blackened",(hx,918,z+16),57,11,Z,n=(41,22,8))
        if p.hi:
            p.r("Alloy.Foxed",(hx,918,z+24),58,44,14,Z,n=(36,17,5))
            p.t("Alloy.Pitted",(hx,918,z+30),54,4,Z,n=(32,13,5),m=(7,4,3))
            p.d("Hide.Charred",(hx,918,z+21),39,4,Z,n=(27,12,4))
            for s in SIGNS:
                p.screw((hx,918+s*49,z+30),4.82,Z,"Alloy.Bare")
            for y in [374,1191]:
                p.b("Paper.Tide",(x,y,z+15),(837,3.74,1.41),1,steps=(2,0,0))
            rubs(p,(hx-7,843,z+15),(91,27),"Paper.Tide",Z,-17,7)
            chafe(p,(x+435*j,814,z+21.5),(67,13),Z,"Timber.Ash",83)
            if p.near:
                for i in range(5):
                    a=x-284+113*i
                    r=p.rng.uniform(-103,97)
                    ht=p.rng.uniform(268,663)
                    p.curve("Pigment.Dry",[(a,79,z+15),(a+33,143,z+15),
                        (a+118,ht+38,z+15),(a+r,ht,z+15)],(6.44,1.51),n=5,k=12)
                    p.curve("Print.Inkwash",[(a,79,z+15),(a-116,218,z+15),
                        (a-28,.59*ht,z+15),(a-r,ht*.76,z+15)],(8.13,1.48),n=5,k=13)
                rubs(p,(hx+5,924,z-15),(119,26),"Paper.Tide",BACK,19,5)
    rubs(p,(-796,48,27),(86,19),"Timber.Scrape",Y,5,4)

def p_96996277(p):  # Salt-streaked fishing winch with double flanges, cross-wound cable and crank
    p.hero=(33,22)
    p.focus((38,159,81),391,-20,29)
    cast="Paint.Petrol"
    rim="Alloy.Boiler"
    wire="Alloy.File"
    p.slab("Steel.Cast",(0,16,0),(424,32,288),26,steps=(6,3,0))
    p.slab(cast,(0,34,0),(397,27,240),19)
    p.d("Metal.Stained",(0,171,0),31,475,X,n=(34,16,6))
    p.d("Alloy.Pitted",(0,171,0),73,232,X,n=(41,18,7))
    for s in SIGNS:
        base=p.hull(cast,[(40,83,233,15,s*151,0),(55,72,221,15,s*151,0),
             (175,42,117,17,s*151,0),(204,40,93,14,s*151,0),(226,36,53,11,s*151,0)]
             if p.hi else [(40,74,228,15,s*151,0),(218,39,77,10,s*151,0)],steps=(6,2,0))
        mottled(base,lambda x,y,z:max(0,1-y/152),(.31,.19,.16))
        p.d(rim,(s*112,171,0),125,14,X,n=(48,22,8))
        if p.hi:
            p.t("Oxide.Crust",(s*113,171,0),123,5,X,n=(37,17,5),m=(6,4,3))
            p.d("Metal.Grey",(s*178,171,0),54,22,X,n=(22,11,5))
            p.d("Alloy.Foxed",(s*193,171,0),38,19,X,n=(19,9,4))
            for t in SIGNS:
                p.d("Alloy.Blackened",(s*184,33,t*116),14,20,n=(6,6,4))
                if p.near:p.d("Alloy.File",(s*184,43,t*116),8,11,n=6)
            if p.near:
                base.transform(lambda x,y,z:(-s*z,y,s*x))
                with surface_print(p,base,0):
                    chafe(p,(4,93,.019),(46,14),Z,"Alloy.Pitted",32)
                for part in [base]+p.parts[-6:]:
                    part.transform(lambda x,y,z:(s*z,y,-s*x))
    turns=p.q(15,11,6)
    m=p.q(26,17,7)
    if p.hi:
        p.wire(wire,[(-104+202*t,171+r*sin(a),r*cos(a)) for i in range(turns*m+1)
                    for t in [i/(turns*m)] for a in [t*turns*TAU] for r in [76+1.1*t]],
                    p.q(6.28,8.44,4),n=(6,4,3))
        p.curve("Alloy.OldNickel",[(97,171,80),(101,265,58),(-61,262,135),
                     (-81,58,138)],6.46,n=(8,5,4),k=(34,15,3))
        p.b(rim,(-79,41,129),(72,32,34),8)
    else:p.d(wire,(0,171,0),88,219,X,n=8)
    p.beam("Metal.Grey",(222,171,0),(227,281,113),37,21)
    p.d("Alloy.Blackened",(272,281,113),15,118,X,n=(14,7,4))
    p.l("Timber.Handle",(278,281,113),[(16,-45),(24,-42),(26,-35),(21,-25),
              (20,31),(26,40),(24,47),(19,51)] if p.hi else [(22,-46),(25,51)],X,n=(18,9,5))
    if p.near:
        for j in range(6):
            y,z=radial(j,6,44)
            p.d("Alloy.Pitted",(190,171+y,z),8,12,X,n=6)


def p_243414ee(p):  # Worn driver's service cap with piped crown, a curved patent peak and clip-on ticket number
    p.hero=(34,23)
    p.focus((10,46,87),189,-14,16)
    wool="Cloth.Night"
    cord="Cloth.Binding"
    peak="Hide.Charred"
    band="Hide.Black"
    n=p.q(50,25,12)
    def line(y,w,d,z0,sag=0,k=0):
        return [(sin(a)*w*(1+k*sin(4*a+.12)),y+sag*cos(a)+k*45*sin(a*3.17),
             z0+d*cos(a)*(1+k*cos(7*a+.3))) for i in range(n) for a in [i*TAU/n]]
    levels=[line(0,89,108,-5),line(4,92,111,-5),line(38,95,113,-5,2),
            line(46,97,117,-5,4,.015),line(58,107,122,-3,10,.026),
            line(84,117,126,-1,19,.019),line(94,115,124,0,22,.023),
            line(99,94,99,0,20,.023),line(97,57,62,1,9,.02),line(99,21,21,0,2)]
    if p.far:levels=[levels[0],levels[2],line(95,119,128,0,24),levels[-1]]
    lining=[line(78,67,79,-3,7),line(61,90,103,-3,4),line(0,83,101,-5)]
    canopy=p.loft(wool,lining+levels,bands={0:FELT,1:band,2:"Hide.Porter",3:band,4:wool,5:"Cloth.Indigo"},crease=54)
    star_caps(canopy)
    mottled(canopy,lambda x,y,z:.56+.31*cos(.016*x+.018*z),(.6,.61,.74))
    def visor(u,v):
        a=(2*u-1)*1.25
        r=1+.61*v*(1-.82*(2*u-1)**2)
        return (89*r*sin(a),21-13*v+4*cos(a*3),100*r*cos(a)-3)
    lip=p.skin(peak,visor,(9,5,2),(37,19,7),5.15,edge="Hide.Nap")
    mottled(lip,lambda x,y,z:.34+.34*sin(.051*x+.019*z),(.49,.39,.28))
    if p.hi:
        p.wire("Cloth.Ranch",levels[6],2.81,n=(8,5,3),closed=True)
        p.wire("Cloth.Strap",levels[2],2.92,n=(8,5,3),closed=True)
        p.wire(cord,[visor(j/(n-1),1) for j in range(n)],2.87,n=(8,5,3))
        p.curve(band,[(-88,29,22),(-107,40,142),(107,32,141),(88,28,22)],
             6.23,n=(8,5,3),k=(41,21,5))
        for s in SIGNS:
            p.d("Alloy.Foxed",(s*92,30,27),9.52,12,X,n=(18,9,4))
            p.d("Alloy.OldNickel",(s*96,30,27),6.12,6,X,n=(13,7,3))
        p.b("Alloy.Pitted",(0,73,122),(65,27,11),6.1)
        p.b("Resin.Polish",(0,73,127),(57,21,5),4)
        imprint(p,(0,73,129.56),"047",14.3,"Alloy.Tin",Z,0)
        if p.near:
            p.wire("Hide.Nap",line(2.89,84,103,-5),2.77,n=7,closed=True)
            with top_print(p,lip):
                def on_brim(t,k):
                    x,_,z=visor(.04+.92*t,k)
                    return (x,.01,z)
                binding(p,lambda t:on_brim(t,.887),"Wax.Thread",.61,46)
                binding(p,lambda t:on_brim(t,.79),"Cloth.Khaki",.59,41)
            rubs(p,(11,82,129.52),(22,3),"Alloy.File",Z,-17,4)


def p_853f1e20(p):  # Instant photograph with a grease-pencil circle, a shaky note and a black developer pouch
    p.hero=(19,62)
    p.focus((-2,2,11),99,-14,69)
    rows,cols=p.q(26,13,5),p.q(22,11,5)
    p.skin("Paper.Ivory",lambda u,v:((u-.5)*88,.45,(.5-v)*107),
                rows,cols,.87,edge="Paper.Fuzz",back="Paper.Return")
    p.skin("Paper.Carbon",lambda u,v:((u-.5)*83,.017,37-87*v),
                 rows,cols,.28,edge="Paper.Fuzz")
    p.skin("Paper.Tide",lambda u,v:((u-.5)*84,.024,50-11*v),5 if p.near else 2,
              cols,.49,edge="Paper.Fuzz")
    picture=p.skin("Film.Instant",lambda u,v:((u-.5)*79.5,.93,32-80*v),
                  rows,cols,.27,back="Paper.Carbon",edge="Paper.Fuzz",
                  uv=[(j/(cols-1),1-i/(rows-1)) for i in range(rows) for j in range(cols)])
    mottled(picture,lambda x,y,z:.33+.19*sin(.046*x+.086*z),(.82,.87,.74))
    if p.hi:
        path=[(-8+9.1*sin(a)*(.94+.046*cos(3*a)),1.078,-2+22*cos(a)+2*sin(a))
                   for i in range(p.q(43,19,7)) for a in [1.1+TAU*i/p.q(43,19,7)]]
        p.wire("Paint.Garnet",path,.78,n=(7,4,3),closed=True)
        if p.near:
            for i,letter in enumerate("MOTEL"):
                imprint(p,(-30+9.76*i,.902,43+.6*sin(i*2)),letter,9.7+sin(i),INK,
                     Y,186-6.71*cos(2*i),.126)
            p.curve(INK,[(-23,.89,49),(-10,.91,46),(9,.93,50),(23,.88,46)],
                    (.28,.44),n=6,k=16)
            for i in range(7):
                p.slab("Alloy.File",(-31+3*i,-.12,31),(.94,.1,3.28),.06,steps=(1,0,0))
            rubs(p,(24,1.064,-33),(14,1.8),"Paper.Tide",Y,-48,6)
            writing=len(p.parts)
            for j,c in enumerate("REMEMBER"):
                imprint(p,(-23+j*6.36,-.078,-8+sin(j*.44)),c,6.3+.34*sin(j),
                        "Paper.Aged",(0,-1,0),6.5*sin(j*2.44),.082)
            imprint(p,(10,-.074,8),"MOTEL",7.6,"Paper.Tide",(0,-1,0),4.1,.078)
            for stroke in p.parts[writing:]:
                stroke.transform(lambda x,y,z:(x,-.143+(y+.08)*.34,z))
    def curl(x,y,z):
        h=2.11*(x/44)**4*(1+.28*sin(z*.096))+1.63*((z-11)/65)**6
        return (x,.29+y+max(0,h-.31),z)
    for part in p.parts:part.transform(curl)

def p_cfc642ab(p):  # Banded garden snail shell, continuous growth spiral and thickened mouth
    p.hero=(-34,27)
    p.focus((2,-4,3),34,-23,11)
    n=p.q(36,18,8)
    steps=p.q(109,55,18)
    span=p.q(16.1,15.9,10.43)
    def section(t,f=1):
        a=-.61+t
        r=15.21*.796**t
        def pt(b):
            width=(.667+.006*sin(23*t+cos(b*3)))*f
            rho=r*(1+width*cos(b))
            return (rho*cos(a),rho*sin(a),15.25-r+.965*r*f*sin(b))
        return [pt(j*TAU/n) for j in range(n)]
    levels=[(span*(1-j/steps),1) for j in range(steps+1)]
    if p.near:
        levels+=[(-.023,1.034),(-.057,1.049),(-.088,1.027),(-.086,.976),(-.061,.938),
                 (-.009,.921)]+[(j*.103,.919-.036*j) for j in range(1,16)]
    elif p.mid:levels+=[(-.06,1.013),(-.09,.936),(.01,.902),(.22,.832),(.5,.72),(.81,.6)]
    else:levels+=[(-.079,.9),(.29,.61)]
    shell=p.loft("Shell.Banded",[section(t,f) for t,f in levels],crease=66)
    for i,face in enumerate(shell.faces[:-2]):
        j,k=divmod(i,n)
        if j>=steps:face.mat="Shell.Lip"
        else:
            lo,hi=levels[j][0]*.38,levels[j+1][0]*.38
            face.uv=((k/n,lo),((k+1)/n,lo),((k+1)/n,hi),(k/n,hi))
    shell.faces[-1].mat="Timber.Nut"
    star_caps(shell)
    bottom=min(y for x,y,z in shell.vertices)
    limit=bottom+p.q(.64,.85,2.17)
    shell.transform(lambda x,y,z:(x,max(limit,y)*p.q(1,1,1.097),z*p.q(1,1,1.046)))
    mottled(shell,lambda x,y,z:max(0,1-abs(y-limit)/4),(.77,.64,.57))


def p_b168ceb6(p):  # Overstuffed rolling holdall with a pulled zip, scuffed runners and a creased address sleeve
    p.hero=(28,23)
    p.focus((101,237,104),533,-12,24)
    bag="Cloth.Olive"
    base="Hide.Porter"
    tape="Cloth.Strap"
    binding_mat="Hide.Nap"
    p.slab(GRIP,(0,51,0),(715,36,313),48,steps=(7,3,0))
    sides=p.hull(bag,[(52,705,304,46),(66,736,331,56),(114,759,341,56),
            (197,755,351,62),(282,730,339,79),(331,687,290,87),(364,599,205,78),
            (379,542,127,53)] if p.hi else [(43,709,321,35),(221,769,371,45),
            (342,694,267,33),(380,527,162,54)],steps=(8,4,1))
    star_caps(sides)
    sides.transform(lambda x,y,z:(x+5*sin(z*.05+y*.031),y+4.53*sin(x*.023+z*.007),
                       z+6.7*sin(x*.027+y*.039)+3.7*sin(.13*y)))
    mottled(sides,lambda x,y,z:max(0,1-(y-56)/104),(.36,.24,.19))
    for s in SIGNS:
        z=s*122
        p.b("Rubber.Case",(334,47,z),(83,71,66),19)
        p.d(GRIP,(352,37,z),37,51,Z,n=(24,12,6),start=pi*.5)
        if p.hi:
            p.d("Metal.Stained",(352,37,z),19,59,Z,n=(16,8,5))
            p.d("Resin.Polish",(352,37,z),8,67,Z,n=(11,7,3))
            p.slab(base,(-7,33,s*89),(631,19,34),13)
        p.slab(GRIP,(-294,19,s*99),(65,38,49),11)
        x=166*s
        p.curve(tape,[(-167,303,s*139),(-163,433,s*128),(-76,474,s*84),
                 (8,471,s*81),(115,469,s*84),(165,391,s*94),(164,306,s*136)],
                 15.4,n=(9,6,3),k=(14,8,3))
        if p.hi:
            p.rod(base,(-57,468,s*84),(65,466,s*82),20,n=(17,9,4))
            for t in SIGNS:
                ribbon(p,[(x,319,t*128),(x,267,t*198),(x,121,t*177),(x,43,t*156)],
                        45,6.7,tape,X,.116,edge=binding_mat,k=(17,8,3),cols=(4,3,2))
                p.b(base,(x,282,t*162),(57,87,33),12)
                p.b("Alloy.Pitted",(x,314,t*180),(51,13,11),3)
                if p.near:
                    for u in SIGNS:
                        stitched(p,(x+u*19,253,t*178.5),(x+u*19,310,t*178.5),10,LINEN,.97)
    if p.hi:
        p.b(base,(2,189,174),(252,131,18),22,roll=-3)
        p.b("Paper.Tide",(2,188,183),(208,83,4),6,roll=-3)
        p.b("Resin.Smoke",(2,232,185),(231,11,8),4,roll=-3)
        imprint(p,(3,189,185.11),"204",42,INK,Z,-3,.097)
        p.curve(GRIP,[(-363,249,0),(-338,426,0),(324,426,-14),(362,245,0)],
                   8,n=(8,5,4),k=(35,15,5))
        p.t("Alloy.Foxed",(187,375,6),16,4,Z,n=(19,9,4),m=(6,4,3))
        if p.near:
            p.b("Alloy.Zinc",(207,377,9),(49,16,8),4,roll=15)
            rubs(p,(-45,186,185.01),(31,7),"Paper.Fuzz",Z,-23,6)


def p_1dcdd033(p):  # Forest lantern with a vented cap, wire guard, wick and carrying hoop
    p.hero=(31,19)
    p.focus((9,124,16),234,-21,18)
    body="Alloy.Blackened"
    trim="Alloy.Foxed"
    wire="Metal.Stained"
    basin=p.l(body,O,[(46,1),(57,0),(62,0),(64,2),(64,9),(61,11),(58,32),(62,39),(62,43),
            (58,46),(39,54),(38,58),(43,61),(41,71),(32,74)] if p.hi else
            [(63,0),(58,41),(33,72)],n=(47,20,8),bands={3:trim,7:trim,10:"Oxide.Wash"})
    mottled(basin,lambda x,y,z:.55+.35*sin(z*.117+.19*x),(.49,.37,.24))
    globe=[(30,69),(39,73),(48,81),(54,94),(57,108),(56,120),
          (42,163),(39,182),(41,199),(43,205)]
    if p.hi:
        p.l("Crystal.Optical",O,globe+[(r-2,y) for r,y in reversed(globe)],n=(40,16,8),
                 loop=True,crease=65)
    else:p.l("Crystal.Optical",O,[(38,69),(59,110),(42,207)],n=8)
    p.l(body,O,[(38,197),(58,199),(64,207),(63,211),(47,216),(41,231),(34,238),
            (33,254),(47,258),(46,263),(29,266),(21,270),(19,277)]
             if p.hi else [(41,198),(62,210),(31,246),(44,261),(18,277)],
            n=(47,18,7),bands={2:trim,5:trim,8:"Alloy.Pitted"})
    for s in SIGNS:
        p.curve(body,[(s*42,35,0),(s*82,52,0),(s*68,158,0),(s*68,197,0),
                  (s*69,224,0),(s*46,225,0),(s*32,227,0)],8.6,n=(10,6,3),k=(13,7,3))
        if p.hi:
            p.d(trim,(s*68,211,0),10,24,X,n=(15,9,4))
            p.curve(wire,[(s*33,73,24),(s*84,105,46),(-s*59,144,64),(-s*41,201,29)],
                     2.21,n=(7,4,3),k=(24,11,5))
            p.curve(wire,[(s*34,73,-28),(s*79,119,-51),(-s*67,157,-59),(-s*41,201,-32)],
                     2.17,n=(6,4,3),k=(23,10,5))
    p.curve("Alloy.File",[(-69,207,0),(-122,352,0),(-53,376,4),(2,374,3),
                 (63,372,3),(123,340,0),(69,207,0)],3.4,n=(8,5,3),k=(21,11,4))
    p.d("Alloy.Boiler",(0,74,0),18,19,n=(19,10,4))
    p.l("Light.Flame",O,[(4,82),(10,91),(12,105),(8,121),(5,129),(1,148)]
           if p.hi else [(6,81),(14,101),(1,146)],n=(21,12,4)).transform(
                lambda x,y,z:(x+sin(y*.097)*3.3,y,z*.72))
    if not p.near:p.d(trim,(0,53,56),13.5,21,(0,.74,.67),n=(13,9,5))
    if p.near:
        p.t(trim,(0,105,0),57.1,2.3,n=41,m=6)
        p.d("Alloy.Pitted",(0,50,49),13,23,(0,.74,.67),n=18)
        p.d("Alloy.Foxed",(0,60,58),15,9,(0,.74,.67),n=22)
        for j in range(13):
            with p.group(O,Y,j*360/13):
                p.b(INK,(0,246,33.04),(6,14,2),2,steps=(2,0,0))
        for s in SIGNS:p.screw((s*80,211,0),6.1,(s,0,0))

def p_8859f97c(p):  # Handheld shell whistle, stepped shoulder, pink rolled lip and plaited neck cord
    p.hero=(39,29)
    p.focus((34,43,11),131,-12,27)
    n=p.q(50,24,10)
    def rim(u,depth=0):
        a,j=u
        cy=38.21+8.3*sin(a*.043)
        def node(t):
            r=(j-depth)*(1+.071*sin(7*t+.067*a)+.044*cos(11*t+.23*a))
            flare=max(0,a-28)/46
            return (a+flare*(6.2*cos(3*t)+8.6*sin(t)),
                    cy+r*cos(t)*(1+.22*flare), -4.1*cos(a*.064)+r*sin(t))
        return [node(k*TAU/n) for k in range(n)]
    profile=[(-92,8),(-86,11),(-78,10),(-72,18),(-65,18),(-60,14),(-54,27),
             (-44,28),(-40,21),(-34,33),(-23,36),(-13,32),(-6,27),(0,38),
             (12,41),(21,40),(32,34),(49,32),(61,37),(68,42),(73,39)]
    if p.mid:profile=[profile[i] for i in (0,3,5,6,8,10,12,13,14,16,17,19,20)]
    if p.far:profile=[profile[i] for i in (0,6,10,12,14,16,19,20)]
    if p.near:profile=loft_spline([profile[0]]+profile+[profile[-1]],2)[2:-2]
    inside=[(a,j-5.13) for a,j in reversed(profile[-(9 if p.near else 5):])] if p.hi else [(67,34),(42,23)]
    shell=p.loft("Shell.Lip",[rim(u) for u in profile+inside],crease=71)
    for i,f in enumerate(shell.faces[:-2]):
        j,k=divmod(i,n)
        if j<len(profile)-3:
            f.mat="Shell.Banded"
            u=k/n+.031*j
            v=j*.035
            f.uv=((u,v),(u+1/n,v),(u+1/n+.031,v+.035),(u+.031,v+.035))
        elif j>=len(profile)-2:f.tint=(.85,.40,.32)
    star_caps(shell)
    low,high=min(pt[1] for pt in shell.vertices),max(pt[1] for pt in shell.vertices)
    span=max(pt[0] for pt in shell.vertices)
    shell.transform(lambda x,y,z:(x*86.2/span if x>0 else x,.25+(y-low)*104/(high-low),z))
    p.s("Shell.Lip",(63,1.39,1.35),(4.1,1.39,3.26),foot=.19,n=(17,10,6),m=(7,5,3))
    if p.hi:
        p.r("Hide.Blonde",(-93,54,-4),8.94,4.6,8,X,n=(26,12,5))
        p.d("Timber.Nut",(-94,54,-4),6.1,5,X,n=(16,7,4))
        p.t("Cloth.Strap",(-78,49,0),13,3.32,X,n=(24,14,6),m=(8,5,3))
        p.t("Wax.Thread",(-80,49,0),13,1.13,X,n=(25,14,6),m=(7,4,3))
    cord="Cloth.Jute"
    p.curve(cord,[(-79,48,8),(-81,42,48),(-134,2,96),(-62,3.2,104),
             (29,4,108),(-36,17,43),(-77,41,10)],2.9,n=(9,6,4),k=(35,17,6))
    if p.near:
        p.d("Cloth.Strap",(-78,46,17),7.62,11,Z,n=21)
        for j in (1,2,3):
            p.t("Cloth.Khaki",(-78,46,11+3*j),7.5,1.05,Z,n=16,m=6)

def p_d00ff4a0(p):  # Water-rounded river stone in a double hemp sling, with an untied end
    p.hero=(29,35)
    p.focus((3,61,14),167,-23,36)
    stone="Stone.Shale"
    cord="Cloth.Jute"
    body=p.s(stone,(0,41,0),(81,41,62),n=(49,23,9),m=(22,12,6),foot=.12,warp=.062)
    def scuff(x,y,z):
        return (x+2.3*sin(y*.104+.11*z)+.065*z,y+.048*y*sin(x*.061+.019*z),
                z*(.96+.016*cos(.08*y))+.038*x)
    body.transform(scuff)
    mottled(body,lambda x,y,z:.33+.32*sin(x*.098+y*.21+z*.061),(.41,.38,.29))
    for f in body.faces:
        x,y,z=body.vertices[f.ids[0]]
        if p.near and 15.1<y+.18*x+.07*z<18.68:f.mat="Stone.Waterline"
    for j in range(2):
        n=p.q(61,31,12)
        rope=[]
        for k in range(n):
            a=TAU*k/n
            if j==0:
                pt=scuff(*(7+5*sin(a),41+43*cos(a),64*sin(a)))
            else:
                pt=scuff(*(85*sin(a),41+45.46*cos(a),-2+3*cos(a)))
            rope.append(pt)
        row=p.wire(cord,rope,4.87,n=(9,6,3),closed=True)
        row.transform(lambda x,y,z:(x,max(-3.3,y) if p.hi else 9.73+y*.9,z))
    p.curve(cord,[(5,85,3),(8,119,-7),(41,76,35),(73,35,48),
                (111,-21,75),(160,3,69),(146,8,25)],4.92,k=(26,13,5),n=(9,5,3)).transform(
             lambda x,y,z:(x,3.81+y*.59 if y<5 else y+1,z))
    if p.hi:
        p.t("Cloth.Khaki",(7,88,4),11,4.7,(.53,.8,.15),n=(26,11,5),m=(8,5,3))
        p.t("Cloth.Strap",(4,88,1),8,4.6,(.73,.23,.56),n=(21,11,5),m=(8,5,3))
        p.curve(cord,[(5,88,7),(-29,96,22),(-23,74,43),(-41,61,52)],
                 (5,3.5),k=(20,10,4),n=(9,5,3))
        if p.near:
            for j in range(6):
                x,z=radial(j,6,2.6)
                p.curve("Wax.Thread",[(146+x,9,25+z),(143+x,11,17+z),(139,12+z,14),
                       (135+x*3.4,8+z*2.9,9+x)],(.94,.45),n=5,k=9)

def p_c3aecb90(p):  # Broken-in baseball mitt with a cupped heel, laced webbing and stitched wrist opening
    p.hero=(31,27)
    p.focus((-21,139,14),239,-13,38)
    leather="Hide.Tobacco"
    heel="Hide.Porter"
    welt="Hide.Nap"
    lace="Hide.Blonde"
    saddle="Hide.Saddle"
    heel_levels=[(0,104,51,20,23,-11),(5,118,57,22,23,-11),
                  (35,139,61,23,16,-8),(69,154,46,21,11,-3)]
    if p.hi:
        heel_levels=[(32,84,34,15,19,-9),(0,83,32,14,23,-11)]+heel_levels
    cuff=p.hull(heel,heel_levels,steps=(7,3,1),bands={0:BOOT,1:"Hide.Pullup"})
    star_caps(cuff)
    palm=p.hull(leather,[(33,113,55,21,20,-7),(56,151,63,29,9,-4),(89,193,63,24,6,-7),
           (131,192,58,23,7,-9),(158,168,46,21,12,-7)],steps=(8,4,1)).transform(
           lambda x,y,z:(x,y+6.2*cos(.031*x),z+.00221*x*x))
    star_caps(palm)
    pocket=p.s(heel,(13,104,18),(83,69,13),n=(29,16,6),m=(14,6,3),foot=.07)
    pocket.transform(lambda x,y,z:(x,y,z+.0024*(x-11)**2+.0021*(y-109)**2))
    mottled(pocket,lambda x,y,z:max(0,1-hypot(x-9,y-119)/71),(.34,.24,.19))
    for i,(x,y,angle,w) in enumerate([(-41,131,6,44),(-4,135,1,43),(34,134,-7,45),
            (70,112,-15,46),(-58,68,39,59)]):
        h=[137,144,137,139,126][i]
        with p.group((x,y,0),Z,angle):
            z=3+(.00305*x*x)+12*(i==4)
            profile=[(y-21,w*.95,43,17,x,z),(y+11,w*1.15,46,21,x,z+3),
                (y+h*.39,w*1.14,45,19,x,z+9),(y+h*.78,w,42,18,x,z+20),
                (y+h*.92,w*.86,37,17,x,z+31),(y+h*.99,w*.5,26,10,x,z+36),
                (y+h,w*.26,16,5,x,z+37)]
            finger=p.hull(saddle if i!=4 else leather,profile if p.hi else
                   [profile[0],profile[2],profile[-2]],steps=(5,2,0))
            mottled(finger,lambda a,b,c:max(0,1-abs(b-y-.91*h)/57),(.57,.48,.42))
            if p.hi:
                p.curve(welt,[(x-w*.32,y+6,z+21),(x-w*.5,y+h*.61,z+20),
                   (x-w*.38,y+h*.92,z+51),(x+4,y+h*.965,z+48)],
                   2.42,n=(6,4,3),k=(17,8,3))
                p.curve(heel,[(x,y+21,z-15),(x+6,y+h*.51,z-14),
                         (x-7,y+h*.87,z-2),(x,y+h*.95,z+24)],
                         2.49,n=(6,4,3),k=(14,7,3))
                for j in (0,1):
                    p.d("Hide.RawSeam",(x+(-1)**j*8,y+h*.808,z+41),5.8,11,Z,n=(9,5,3))
    p.b(leather,(-86,169,26),(81,59,15),14,roll=27)
    if p.far:
        p.b(heel,(22,33,-43),(110,22,10),8,roll=-6)
    if p.hi:
        for j in (0,1):
            p.beam(heel,(-121,156+25*j,35),(-52,187+25*j,42),13,12)
            p.beam(lace,(-117+37*j,129+16*j,39),(-128+39*j,192+20*j,41),9,8)
        p.b("Hide.Black",(22,22,-38),(87,35,12),14)
        p.b(heel,(22,33,-43),(110,22,10),8,roll=-6)
        p.b("Hide.Pullup",(23,19,20),(95,24,9),8)
        if p.near:
            for s in SIGNS:
                stitched(p,(-13,19+s*7,24.45),(62,19+s*7,24.45),15,"Wax.Thread",1.2)
            p.border("Hide.Lining",(23,2,-11),86,34,14,3.6,Y,n=7,steps=4)
            with surface_print(p,pocket,0):
                p.curve(welt,[(-45,101,.01),(-31,42,.01),(31,42,.01),(72,84,.01)],1.83,k=26,n=6)
                p.curve(heel,[(-29,107,.01),(-17,94,.01),(42,85,.01),(54,105,.01)],1.1,k=19,n=6)
                rubs(p,(5,122,.03),(29,8),"Hide.Nap",Z,13,6)
            for j in range(3):
                a=[(-51,242,48),(-6,252,44),(47,244,48),(99,216,61)]
                q,r=a[j],a[j+1]
                p.curve(lace,[q,add(q,(11,0,13)),add(r,(-8,5,12)),r],3.56,n=7,k=12)

def p_ff587d2d(p):  # Bakelite rotary telephone with a drilled finger wheel, cradle switches and a coiled cord
    p.hero=(31,36)
    p.focus((4,81,21),177,-17,58)
    body="Resin.Polish"
    dark="Resin.Smoke"
    tin="Alloy.OldNickel"
    p.slab(GRIP,(0,7,0),(216,14,219),23)
    base=p.hull(body,[(7,216,215,23),(13,222,221,25),(22,222,220,26),(34,216,210,28),
            (72,192,193,33),(79,188,188,32),(84,182,182,28)]
             if p.hi else [(7,218,221,26),(28,225,218,29),(82,186,184,31)],steps=(6,4,1))
    base.transform(lambda x,y,z:(x,y-max(0,y-32)/52*z*.323,z))
    p.b(body,(0,109,-63),(139,51,71),14)
    for s in SIGNS:
        p.d(tin,(s*51,135,-62),8,16,n=(11,9,4),bevel=0)
        p.d(dark,(s*106,141,-59),36,38,n=(16,14,6),bevel=0)
        p.l(body,(s*106,0,-59),[(33,124),(39,128),(40,136),(36,143),
                 (33,162),(29,174),(23,177)] if p.hi else [(38,122),(36,149),(26,178)],
                 n=(24,16,6))
        if p.hi:
            for z in (-88,-39):
                p.b(body,(s*51,130,z),(23,51,22),8,steps=(2,1,0))
            p.d("Alloy.Blackened",(s*106,124,-59),30,6,n=(15,9,4),bevel=0)
            if p.near:
                for j in range(7):
                    x,z=radial(j,7,16)
                    p.d("Rubber.Charcoal",(s*106+x,121,-59+z),3.31,1.11,n=7,bevel=0)
    p.hull(body,[(-113,52,34,15,-59,157),(-76,47,31,11,-59,163),
             (-42,37,28,12,-59,167),(0,36,25,11,-59,169),(45,37,29,11,-59,167),
             (75,48,31,13,-59,163),(113,53,31,14,-59,157)] if p.hi else
             [(-113,53,32,15,-59,157),(0,38,25,11,-59,169),(113,53,32,15,-59,157)],
             X,steps=(4,2,0))
    with p.group((0,77,22),X,17.9):
        p.d(dark,(0,79,22),67,11,n=(31,19,7))
        p.d("Paper.Tide",(0,85,22),61,3,n=(37,17,7))
        perforated_wheel(p,(0,90,22),25,49,5.62,10,7.83,"Metal.Grey",tin,phase=3.61,blank=2)
        p.d("Resin.Moulded",(0,90,22),26.68,12,n=(27,16,6))
        if p.hi:
            p.d("Paper.Return",(0,96,22),21,1.21,n=(27,11,4))
            p.t(tin,(0,96.14,22),21.3,1.47,n=(24,11,4),m=(5,4,3))
            p.b("Alloy.File",(25,92,66),(28,9,9),2,roll=61)
            imprint(p,(0,96.62,22),"303",10,INK)
            for j in range(10):
                a=(j+.5)*TAU/12+3.61
                imprint(p,(-54.8*cos(a),86.502,22+54.8*sin(a)),str((j+1)%10),7.41,INK)
    if p.hi:
        m=p.q(111,53,7)
        coil=[(-133-16.7*sin(pi*t)+8.5*cos(t*TAU*12),135-113*t+5.69*sin(t*TAU*12),
             -56+103*t+6.25*sin(t*TAU*12)) for j in range(m+1) for t in [j/m]]
        p.wire(GRIP,coil,3.22,n=(5,4,3))
        p.curve(GRIP,[coil[-1],(-123,16,55),(-115,17,54),(-102,21,47)],3.25,
                 n=(7,5,4),k=(17,8,3))
        p.d("Rubber.Case",(-109,21,47),7.2,15,X,n=(14,6,4))
    else:p.wire(GRIP,[(-132,136,-62),(-156,63,12),(-143,27,38),(-93,23,46)],6,n=3)

def p_fbd4cae3(p):  # A memorial candle softened at the lip, marigold heads and wax pooled on a pottery saucer
    p.hero=(32,24)
    p.focus((-1,174,6),159,-18,26)
    wax="Soap.Bloom"
    bowl="Clay.Iron"
    p.l(bowl,O,[(34,0),(51,0),(63,5),(88,18),(89,22),(86,24),(72,21),
        (54,13),(45,11)] if p.hi else [(49,0),(89,19),(79,23),(43,10)],n=(53,27,9))
    p.l("China.Ochre",O,[(33,10),(38,12),(32,17),(29,18)],n=(39,16,5))
    candle=p.l(wax,O,[(33,12),(36,22),(35,33),(34,82),(35,125),(34.6,161),(35.7,176),
             (33,180),(27,179),(21,174),(17,167),(10,164)]
            if p.hi else [(36,11),(35,178),(27,180),(10,164)],n=(52,29,8))
    candle.transform(lambda x,y,z:(x+1.31*sin(y*.062),y+max(0,y-127)*.074*(
                     sin(.163*x)+.77*cos(z*.191)),z+.61*sin(y*.15)))
    mottled(candle,lambda x,y,z:.67*max(0,1-abs(y-173)/36),(.68,.49,.29))
    p.d("Timber.Ebony",(0,174,0),1.75,31,n=(15,7,4))
    p.l("Light.Flame",O,[(2,183),(7,191),(9,199),(7,206),(4,213),(.33,227)]
              if p.hi else [(4,184),(9,199),(.37,227)],n=(26,11,5)).transform(
                lambda x,y,z:(x+4.51*sin(.082*y),y,z*.76))
    if p.hi:
        p.t("China.Ochre",(0,22,0),85,2.6,n=(49,20,5),m=(6,4,3))
        for j in range(p.q(11,6,3)):
            with p.group(O,Y,j*360/p.q(11,6,3)):
                h=131+26*sin(j*3.54)-j*3
                p.curve(wax,[(0,176,31),(4,159,42),(-4,h+7,35),(2,h,34)],
                          (6,2.55),n=(8,5,3),k=(11,6,3))
                if p.near:p.s(wax,(2,h,34),(4.37,7,4.4),n=9,m=5)
        p.s("Soap.Bloom",(-15,17,23),(33,6,27),n=(25,12,4),m=(8,4,2),warp=.065)
    for a in (1.06,-1.26,-.13):
        cx,cz=radial(a,TAU,57)
        p.s("Skin.Caramel",(cx,29,cz),(22,17,21),n=(13,8,5),m=(7,5,3),warp=.04)
        if p.hi:
            for j in range(p.q(16,7,3)):
                t=j*2.4
                r=16*(j/p.q(16,7,3))**.5
                p.s("Skin.Orange" if j%3 else "Organic.Gold",
                        (cx+r*sin(t),44-.038*r*r,cz+r*cos(t)),(6.3,7.6,6.76),
                        n=(7,5,3),m=(5,3,2),warp=.035)

def p_7e128253(p):  # Heron-fletched arrow, tied vanes and a chipped broadhead
    p.hero=(40,18)
    p.focus((0,641,0),209,-22,18)
    shaft="Timber.Handle"
    quill="Hide.RawSeam"
    arrow=p.d(shaft,(0,379,0),5.13,683,n=(30,19,7))
    long_grain(arrow,382,88)
    stone="Stone.Shale"
    head=p.hull(stone,[(0,3.43,2.1,.72),(12,11,5,1.4),(39,26,9,3),
                    (48,34,9,3),(52,19,11,3),(55,11,11,4),(65,9.2,9.2,3)]
                    if p.hi else [(0,4,2,.6),(48,34,10,2),(59,8,8,3)],steps=(3,1,0))
    mottled(head,lambda x,y,z:abs(x)/18,(1.74,1.65,1.48))
    if p.hi:
        p.d("Hide.Lining",(0,60,0),6.4,20,n=(21,8,5))
        for s in SIGNS:p.b("Timber.Salt",(s*3,722,0),(3,14,7),1.23)
    for i in range(3):
        with p.group(O,Y,120*i+4):
            rows=p.q(49,24,6)
            cols=p.q(7,4,2)
            def vane(u,v):
                k=int(round(v*(rows-1)))
                length=139+i*2
                tip=(1-(1-v)**4)**.76
                w=(28-i*2.7)*tip*(.047+.953*min(1,(1-v)*4.77)**1.05)
                if p.near and k in (17+3*i,32+i,43-3*i):w*=.79
                x=4.36+u*(w+.52)
                return (x,547+length*v+.39*w*u,u*u*(2.1+2.74*cos(6*v+i))*w/26+.63*sin(7*v))
            fin=p.skin("Plume.Heron",vane,rows,cols,.52,
                       edge="Cloth.Night")
            mottled(fin,lambda x,y,z:.17+.64*max(0,min(1,(x-9)/17))+.13*sin(.136*y),
                    (.19,.21,.27))
            if p.hi:
                p.wire(quill,[vane(0,j/16) for j in range(17)],1.31,n=(7,5,3))
                if p.near:
                    for j in range(12):
                        t=.19+.059*j
                        p.wire("Cloth.Fleece",[vane(q/6,t) for q in range(6)],.38,n=4)
    for y in [67,546,692]:
        p.d("Twine.Crimson",(0,y,0),6.7,16,n=(22,11,4))
        if p.near:
            pts=[(6.57*cos(t*TAU*6),y-7+14*t,6.57*sin(t*TAU*6))
                 for j in range(61) for t in [j/60]]
            p.wire(quill,pts,.69,n=5)
    if p.near:
        for s in SIGNS:
            for j in range(5):
                y=19+6*j
                x=(4.3+j*1.8)*s
                p.cut("Regolith.Casting",[(x,y-4),(x+s*2.05,y+1.3),(x-s*2.4,y+3)],3.1,2.56)

def p_79cb7266(p):  # Riveted open-bottom diving bell, pressure windows, air inlet and massive ballast skirt
    p.hero=(32,22)
    p.focus((38,1083,662),1591,-17,19)
    metal="Alloy.Boiler"
    rust="Oxide.Crust"
    trim="Alloy.Pitted"
    hull=[(705,0),(856,0),(882,23),(884,108),(851,133),(817,155),(775,272),
          (694,1260),(672,1457),(611,1638),(537,1752),(439,1851),(299,1923),(176,1956)]
    if p.mid:hull=hull[:2]+hull[2::2]+[hull[-1]]
    if p.far:hull=[(739,0),(915,0),(780,226),(677,1433),(479,1830),(178,1953)]
    return_wall=[(140,1865),(446,1749),(568,1491),(655,446),(721,6)] if p.hi else [(540,1485),(721,26)]
    shell=p.l(metal,O,hull+return_wall,n=(48,24,10),loop=True,bands={1:rust,3:trim,5:rust})
    mottled(shell,lambda x,y,z:max(0,1-y/1049)*(.64+.28*sin(x*.042+z*.015)),(.31,.22,.16))
    p.d("Alloy.Pitted",(0,1923,0),208,118,n=(29,15,6))
    p.t("Alloy.Foxed",(0,2113,0),173,51,Z,n=(35,16,7),m=(10,6,3))
    if p.hi:
        for r,y in [(797,224),(724,922),(686,1417)]:
            p.t(trim,(0,y,0),r,24,n=(41,21,6),m=(7,4,3))
        p.curve("Alloy.Pipe",[(90,1910,-7),(622,2061,2),(709,1768,0),(567,1642,0)],
             47,n=(9,6,3),k=(17,8,3))
        for s in SIGNS:
            p.d("Alloy.Zinc",(s*606,1657,0),72,109,X,n=(15,8,4))
    for j in range(3):
        with p.group(O,Y,120*j):
            p.d(trim,(0,1162,687),251,142,Z,n=(34,15,5))
            p.d("Glass.Tinted",(0,1162,759),188,54,Z,n=(32,16,5))
            if p.hi:
                p.r("Alloy.OldNickel",(0,1162,786),243,169,65,Z,n=(31,17,5))
                if p.near:
                    for i in range(10):
                        a,b=radial(i,10,207)
                        p.d("Alloy.Foxed",(a,1162+b,820),22,34,Z,n=6,bevel=0)
    if p.near:
        for i in range(24):
            with p.group(O,Y,15*i):
                p.d("Alloy.Pitted",(0,57,882),24,25,Z,n=8,bevel=0)
                p.d("Alloy.Foxed",(0,308,777),19,28,Z,n=8,bevel=0)


def p_dc98abf4(p):  # Banquet turntable, fluted glass rim, serving bowl and two pairs of wrapped chopsticks
    p.hero=(34,36)
    p.focus((34,121,205),712,-22,47)
    china="China.Bone"
    cloth="Cloth.Wine"
    p.l("Metal.Dull",O,[(145,0),(254,0),(259,8),(256,13),(209,19),(209,36),(212,43)]
        if p.hi else [(255,0),(219,44)],n=(45,19,7))
    p.d("Crystal.Optical",(0,57,0),472,29,n=(76,34,10))
    p.d(cloth,(0,66,0),442,15,n=(63,31,10))
    p.t("Metal.Grey",(0,61,0),469,9,n=(63,28,8),m=(6,4,3))
    p.l(china,O,[(69,74),(94,72),(97,82),(132,101),(159,142),(181,192),
               (181,203),(171,204),(151,167),(146,145),(108,112),(81,101)]
            if p.hi else [(91,71),(181,204),(155,198),(72,104)],n=(39,21,8),
             bands={3:"China.Coral",6:"China.Coral"})
    p.d("Organic.Broth",(0,152,0),149,26,n=(37,16,6))
    if p.hi:
        p.t("China.Coral",(0,194,0),180,4.4,n=(33,15,5),m=(6,4,3))
        p.t("Cloth.Binding",(0,72,0),441,4,n=(52,23,6),m=(5,4,3))
        for i,(a,b,r) in enumerate([(-74,-61,29),(-51,-22,17),(-6,-44,22),(65,64,32),(-92,42,18),(72,-21,25)]):
            p.s("Organic.Steamed" if i%3 else "Skin.Russet",(a,163,b),(r,r*.67,r*.92),n=(11,6,4),m=(6,4,3),warp=.042)
        if p.near:
            for i in range(8):
                a,b=radial(i,8,37+19*sin(i*3.95))
                p.slab("Organic.Green",(a+16,165,b+18),(6,7,34+11*cos(i)),2,roll=i*68,steps=(2,1,0))
            p.s("China.Bone",(-45,162,93),(49,16,32),n=19,m=10)
            p.curve("China.Bone",[(-54,162,99),(-82,163,155),(-96,214,173),(-173,234,219)],
                  (11,15),n=8,k=17)
    if not p.near:p.rod(china,(-54,155,99),(-173,235,219),15.1,n=(8,6,3))
    for j,ang in enumerate((19,-132)):
        with p.group(O,Y,ang):
            p.l(china,(-66,73,294),[(43,0),(52,3),(57,17),(68,84),(64,91),
                (60,89),(52,31),(46,15)] if p.hi else [(47,0),(64,86),(46,72)],
                 n=(24,12,6),bands={3:"China.Coral"})
            p.d("Liquid.Malt",(-66,133,294),59,18,n=(22,11,5))
            p.slab("Paper.Ruby",(79,77,324),(202,11,78),4,roll=6+j*8)
            for dz in (-8,8):
                p.l("Timber.Oiled",(93,86,323+dz),[(3.73,-118),(5,-2),(6,106),(5,115)]
                    if p.hi else [(4,-119),(6,113)],X,n=(11,6,4))
            if p.hi:
                p.slab("Paper.Tide",(121,87,323),(41,17,41),3)
                p.d("Paint.Garnet",(121,96,323),15,3,n=(18,9,4))
                if p.near:
                    p.t("Alloy.Leaf",(121,97.72,323),11,1.27,n=16,m=5)
                    p.t("China.Coral",(-66,102,294),59,2.81,n=21,m=6)

def p_a27ef7c6(p):  # Threadbare magician's topper with a crushed band, ivory lining and an ace in the ribbon
    p.hero=(32,24)
    p.focus((-32,58,91),197,-32,20)
    hat=FELT
    facing="Cloth.Plum"
    n=p.q(61,26,12)
    def edge(y,rx,rz,k=0):
        return [((rx+1.3*sin(a*5))*sin(a),y+k*(1-cos(2*a))*.5+.012*y*sin(3*a),
                  (rz+.8*cos(7*a))*cos(a)) for i in range(n) for a in [i*TAU/n]]
    shape=[edge(162,79,101),edge(148,88,108),edge(62,85,102),edge(6,85,105),
           edge(0,87,107),edge(0,98,118),edge(3,134,150,14),edge(7,139,155,15),
           edge(11,138,154,15),edge(15,129,147,14),edge(13,97,117),
           edge(26,96,116),edge(113,94,112),edge(169,102,125),edge(185,106,127),
           edge(192,104,124),edge(194,95,115),edge(193,59,69)]
    if p.far:shape=[shape[i] for i in (1,4,5,7,9,10,12,14,16)]
    body=p.loft(hat,shape,crease=53,bands={0:"Cloth.Satin",1:BOOT,2:BOOT,3:"Hide.Nap",
               6:"Hide.Porter",7:"Hide.Nap"} if p.hi else {0:BOOT,2:BOOT})
    star_caps(body)
    mottled(body,lambda x,y,z:.3+.53*max(0,(y-110)/91),(1.49,1.28,1.14))
    if p.hi:
        closed_loft(p,facing,[edge(22,96,115),edge(21,99,119),edge(41,97,118),
                    edge(58,98,117),edge(56,92,107)],crease=35)
        p.wire("Hide.Porter",edge(9,138,154,15),2.43,n=(8,5,3),closed=True)
        with p.group(O,Y,-32):
            p.b("Cloth.Wine",(1,41,112),(66,33,9),6)
            p.b("Cloth.Plum",(0,41,119),(18,37,9),4)
        with p.group(O,Y,13):
            with p.group((0,59,115),Z,-11):
                p.b("Paper.Tide",(0,91,115),(62,76,2.1),4,steps=(6,2,0))
                p.b("Paper.Ivory",(0,91,116),(56,70,1),2)
                p.cut("Paint.Carmine",[(-14,94),(0,72),(14,94),(0,116)],.54,116.66)
                imprint(p,(-18,116,116.53),"A",11,RED,Z,0)
        if p.near:
            p.wire("Wax.Thread",edge(188,104.8,126),1.25,n=6,closed=True)
            rubs(p,(4,193.19,18),(37,8),"Cloth.Fleece",Y,-15,6)


def p_5914c78c(p):  # A podcast microphone in a sprung spider cradle, desk pedestal and separate pop screen
    p.hero=(39,23)
    p.focus((23,249,29),235,-39,18)
    metal="Alloy.Blackened"
    body="Paint.Aubergine"
    p.l(metal,O,[(68,0),(83,0),(86,4),(84,11),(78,14),(35,20),(20,26),(15,34)]
              if p.hi else [(85,0),(82,16),(17,31)],n=(41,20,8))
    p.d("Alloy.OldNickel",(0,84,0),11,128,n=(21,12,5))
    p.d(GRIP,(0,91,0),16,42,n=(19,9,4))
    p.curve(metal,[(0,123,0),(-18,142,-11),(-67,116,-51),(-71,179,0)],
            9.21,n=(8,6,3),k=(17,9,3))
    p.d("Metal.Grey",(-67,178,0),17,39,X,n=(15,7,4))
    p.t(metal,(0,177,0),64,5,n=(43,19,7),m=(7,4,3))
    p.t("Alloy.File",(0,165,0),35,6,n=(33,13,6),m=(7,4,3))
    for i in range(p.q(8,6,3)):
        with p.group(O,Y,i*360/p.q(8,6,3)):
            p.rod(GRIP,(0,177,64),(15,164,31),2.86,n=(6,5,3),bevel=0)
            if p.hi:p.rod("Cloth.Night",(0,177,64),(-19,167,29),2.47,n=(6,4,3),bevel=0)
    p.l(body,O,[(23,133),(28,133),(31,139),(32,153),(32,237),(34,242),(34,246)]
              if p.hi else [(25,132),(33,247)],n=(33,15,7))
    p.l("Alloy.Woven",O,[(33,239),(34,249),(34,294),(32,306),(27,315),(21,319),(11,322),(0,323)]
             if p.hi else [(33,239),(33,309),(0,326)],n=(36,18,7))
    if p.hi:
        p.t("Alloy.Pitted",(0,244,0),33.6,3.61,n=(31,14,4),m=(6,4,3))
        p.t("Metal.Grey",(0,295,0),33.57,2.54,n=(31,14,4),m=(6,4,3))
        for s in SIGNS:
            p.rod(metal,(s*33,243,0),(s*33,300,0),3.66,n=(9,4,3))
            p.d("Paint.Fog",(0,217,s*32),9,4,Z,n=(13,7,3))
        p.d("Light.NeonRose",(0,217,34),3,3,Z,n=(12,7,3))
        p.d(GRIP,(0,200,0),33.1,7,n=(21,11,4))
        p.d("Resin.Polish",(0,129,0),12,26,n=(13,7,4))
        p.curve(GRIP,[(0,128,-5),(51,69,-120),(-56,98,-82),(0,56,-6)],
               4,n=(7,5,3),k=(25,11,4))
        rubs(p,(0,85,15.99),(9,3),"Dust.Seam",Z,0,4)
    p.curve(metal,[(-12,32,0),(-97,41,31),(-137,116,99),(-67,205,78)],
              4.4,n=(8,6,3),k=(29,13,5))
    with p.group((-43,252,89),Y,-15):
        p.d("Cloth.Grille",(-43,252,89),58,7,Z,n=(41,18,7))
        p.t("Resin.Polish",(-43,252,89),58,5.2,Z,n=(48,20,8),m=(8,4,3))
        if p.hi:p.b(GRIP,(-67,201,88),(22,14,22),4)

def p_fa4f8e06(p):  # Mineral-caked cave searchlight with pistol grip, deep reflector and belt battery
    p.hero=(31,23)
    p.focus((-23,174,66),261,-24,25)
    cast="Paint.Sienna"
    dark="Rubber.Soot"
    trim="Alloy.Pitted"
    p.slab("Resin.Smoke",(0,19,-7),(117,38,165),15)
    p.slab(cast,(0,38,-7),(122,26,174),13)
    p.hull(dark,[(36,64,91,15,0,-17),(59,53,69,20,0,-18),
             (121,46,73,16,0,-3),(155,65,88,21,0,8)] if p.hi else
             [(38,64,78,11,0,-16),(157,64,78,12,0,15)],steps=(5,2,0))
    p.b("Paint.Oxide",(0,106,34),(34,31,19),6,roll=9,axis=X)
    p.l(cast,(0,196,0),[(39,-116),(49,-111),(57,-93),(59,-72),(64,0),
           (89,59),(91,72),(83,82),(75,81)] if p.hi else [(48,-116),(67,14),(92,82)],
           Z,n=(43,19,8),bands={0:trim,2:dark,6:dark})
    p.r("Rubber.Fretted",(0,196,79),99,81,38,Z,n=(46,21,8))
    p.l("Glass.Silvered",(0,196,0),[(77,72),(84,88),(80,91),(65,85),(44,79),(27,77),(14,73)]
                if p.hi else [(78,78),(79,90)],Z,n=(42,21,7))
    p.d("Glass.Opal",(0,196,81),16,20,Z,n=(18,9,5))
    if p.hi:
        p.d("Crystal.Optical",(0,196,95),83,3,Z,n=(41,19,4))
        p.t("Alloy.File",(0,196,90),78,3,Z,n=(41,18,4),m=(7,4,3))
        p.t("Metal.Chrome",(0,196,79),29,2.8,Z,n=(38,17,4),m=(6,4,3))
        for j in range(5):
            p.d(dark,(0,196,-76+11*j),62+j*.46,5,Z,n=(19,11,5),bevel=.67)
        p.d("Metal.Dull",(0,196,-115),41,15,Z,n=(24,12,4))
        p.d(GRIP,(0,196,-125),21,19,Z,n=(17,9,3))
        p.d("Resin.Polish",(0,256,-41),14,18,n=(15,7,4))
        p.d("Paint.Fog",(0,267,-41),9,6,n=(15,7,4))
        for j in range(7):
            p.slab("Rubber.Case",(0,59+8*j,-14+j*2),(56,4,67),16,steps=(3,1,0))
        if p.near:
            for j in range(18):
                with p.group((0,196,0),Z,j*20):
                    p.b(GRIP,(0,294,78),(11,9,34),4,steps=(2,1,0))
            rubs(p,(3,29,80),(49,13),"Alloy.Zinc",Z,13,6)
    p.curve(dark,[(0,198,-113),(-11,179,-236),(3,65,-209),(0,29,-74)],
            6.43,n=(9,5,3),k=(29,14,5))

def p_564e62bf(p):  # A fistful of gas balloons tied to the latch of a battered roadside letterbox
    p.hero=(32,14)
    p.focus((18,1250,171),979,-31,23)
    case="Paint.Fog"
    rim="Alloy.Boiler"
    post=p.b("Timber.Salt",(0,519,-58),(122,1038,111),8)
    long_grain(post,711)
    p.slab("Timber.Plank",(0,1026,0),(239,62,517),13)
    p.beam("Timber.Oiled",(0,754,-37),(0,1016,209),71,77)
    def arch(w,y1,y2):
        n=p.q(33,14,5)
        return [(-w,y1),(w,y1)]+[(w*cos(pi*i/n),y2+w*sin(pi*i/n)) for i in range(n+1)]
    shell=p.cut(case,arch(123,1056,1206),481,0)
    mottled(shell,lambda x,y,z:.45+.38*sin(.01*z+.044*y),(.48,.46,.39))
    if p.hi:
        p.cut("Metal.Stained",arch(127,1054,1206),21,241)
        p.cut("Paint.Midnight",arch(117,1060,1206),16,254)
    p.b("Alloy.Foxed",(0,1302,255),(56,63,45),8)
    if p.hi:
        p.d(rim,(0,1062,251),13,247,X,n=(19,9,4))
        p.d("Alloy.File",(0,1317,276),19,41,Z,n=(18,7,4))
        p.d("Metal.Dull",(119,1137,29),36,26,X,n=(20,9,5))
        p.b("Paint.Carmine",(133,1253,29),(26,259,19),8,axis=X)
        p.b("Paint.Carmine",(132,1352,81),(118,61,18),6,axis=X)
        p.b("Paper.Tide",(0,1166,261),(158,72,8),6)
        imprint(p,(0,1166,265.2),"18",49,INK,Z,0)
        rubs(p,(12,1237,262),(102,26),"Alloy.Tin",Z,-16,6)
        p.t("Twine.Crimson",(0,1316,282),22,6.7,Z,n=(21,9,5),m=(7,4,3))
    balloons=[(-252,1741,224,141,"Claret"),(11,1896,-8,153,"Indigo"),
              (244,1847,155,141,"Pear"),(2,2094,273,126,"Sage"),
              (53,1751,442,143,"Haze"),(-256,2084,33,129,"Poppy")]
    for i,(x,y,z,r,paint) in enumerate(balloons):
        if p.far:r*=1.067
        origin=(7*sin(1.6*i),1314,267+6*cos(i))
        top=(x,y,z)
        end=(x,y-1.386*r,z)
        p.curve("Cloth.Flax",[origin,(x*.22,1440+i*11,262),
             (x*.75,y-1.89*r,z),end],p.q(2.61,3.21,5.6),n=(6,4,3),k=(14,7,2))
        balloon=p.s("Latex."+paint,top,(r,1.31*r,r*.96),n=(22,13,6),m=(15,9,3),
                    foot=.012,warp=.013)
        balloon.transform(lambda a,b,c:(x+(a-x)*(1+.216*(b-y)/r),b,
                           z+(c-z)*(1+.218*(b-y)/r)))
        mottled(balloon,lambda a,b,c:min(1,abs((b-y)/r)**4),(.68,.54,.42))
        if p.hi:
            p.l("Latex."+paint,end,[(16,-5),(6,8),(13,18),(8,28)],n=(11,6,3))
            p.d("Cloth.Binding",(x,y-1.35*r,z),15,9,n=(9,5,3),bevel=0)
        else:
            balloon.transform(lambda a,b,c:(a,y+(b-y)*1.081,c))

def p_1e24d9a5(p):  # Cemetery pail, stained zinc, rolled rim and a wet cloth thrown over one side
    p.hero=(35,28)
    p.focus((39,244,94),368,-19,27)
    metal="Alloy.Zinc"
    edge="Alloy.Pitted"
    outline=[(112,0),(122,0),(125,5),(125,15),(122,18),(126,68),(128,73),(127,79),
               (139,197),(142,201),(142,207),(141,212),(148,284),(149,296),(145,297),
               (141,243),(116,17),(109,13)] if p.near else [(122,0),(148,294),(143,296),(116,13)]
    wall=p.l(metal,O,outline,n=(57,32,10),bands={2:edge,6:"Oxide.Wash",9:edge,13:edge,15:"Metal.Stained"})
    wall.transform(lambda x,y,z:(x*(1+.014*sin(.027*y+z*.08)),y,z-.0001*x*x+.8*sin(.07*y)))
    mottled(wall,lambda x,y,z:.17+.69*max(0,1-y/107)*(.41+.44*cos(x*.091+z*.028)),(.28,.23,.16))
    p.t(edge,(0,296,0),147,5.7,n=(53,24,8),m=(8,5,3))
    p.l("Glass.Tinted",O,[(110,12),(116,26),(122,111),(118,112)] if p.hi else [(111,11),(119,111)],n=(39,20,7))
    for s in SIGNS:
        p.d("Alloy.Boiler",(s*143,241,0),26,25,X,n=(17,9,4))
        if p.hi:
            p.b("Oxide.Wash",(s*143,233,0),(48,80,8),8,axis=X)
            p.d("Alloy.OldNickel",(s*154,241,0),11,23,X,n=(12,7,4))
            p.screw((s*146.7,205,0),7,(s,0,0),"Alloy.Pitted")
    p.curve("Metal.Grey",[(-154,241,0),(-178,351,-27),(-132,440,-64),(0,441,-65),
             (131,442,-66),(171,349,-27),(154,241,0)],4.62,n=(8,5,3),k=(20,10,4))
    p.l("Timber.Handle",(0,440,-65),[(8,-62),(14,-57),(15,-52),(13,-42),
              (13,42),(16,47),(14,54),(9,58)] if p.hi else [(13,-56),(13,57)],X,n=(23,12,4))
    def rag(u,v):
        a=pi*v
        x=17+157*(u-.5)+11*cos(v*5)
        y=305-(142+18*sin(6*u+3*v))*abs(2*v-1)**2.26
        z=147+(-43 if v<.5 else -42)*cos(a)-x*x*.00356
        return (x,y+1.12*sin(11*u+6*v),z+6*sin(11*u)*cos(a))
    cloth=p.skin("Cloth.Warp",rag,(29,15,5),(19,9,4),4.83,edge="Cloth.Strap")
    mottled(cloth,lambda x,y,z:max(0,1-(y-140)/91),(.41,.45,.42))
    if p.hi:
        for t in (.03,.96):
            p.wire("Cloth.Khaki",[rag(t,j/p.q(28,14,4)) for j in range(p.q(28,14,4)+1)],
                  3.57,n=(7,4,3))
        p.rod("Timber.Birch",(-32,26,-22),(-128,364,-34),15,n=(17,9,5))
        p.d("Hide.Lining",(-127,357,-34),16,24,(-.29,.96,0),n=(14,7,4))
        if p.near:
            with surface_print(p,wall,0):
                for j in range(4):
                    def streak(u,v):
                        x=-65+j*4+1.9*sin(2.9*v)+(.66+.65*sin(v*3))*(2*u-1)
                        return (x,88+j*5+v*(54+17*cos(4*j)),.024)
                    p.skin("Oxide.Wash",streak,13,3,.38)

def p_2c97fb80(p):  # Palm-size automatic 35 mm camera with an inset flash, coupled finder and a fraying wrist loop
    p.hero=(34,22)
    p.focus((7,36,19),107,-19,22)
    case="Resin.Smoke"
    grip="Rubber.Case"
    p.b(case,(0,34,-1),(119,68,42),12,4,steps=(8,4,1))
    p.b("Resin.Moulded",(0,34,-19),(112,62,12),8,steps=(7,3,1))
    p.b(grip,(-44,33,18),(30,63,24),11,steps=(8,4,1))
    p.b("Paint.Midnight",(7,52,20),(94,20,7),4)
    lens(p,(9,29,20),21.58,17,Z,"Resin.Polish","Optics.Blue","Alloy.OldNickel")
    p.b("Glass.Opal",(40,54,24),(21,10,3),2)
    p.d("Alloy.Zinc",(-41,68,0),9.7,6,n=(23,11,5))
    if p.hi:
        p.b("Resin.Polish",(9,56,23),(17,12.2,5),3)
        p.b("Glass.Tinted",(9,56,26),(12.4,7.2,2),2)
        p.b("Resin.Polish",(8,55,-26),(23,13,5),3)
        p.b("Optics.Iris",(8,55,-28.5),(12,7,1.3),2)
        p.b("Rubber.Soot",(-34,31,-25),(20,31,2),2)
        p.b("Paper.Saffron",(-34,31,-26),(15,22,1.4),2)
        imprint(p,(-34,33,-26.72),"400",4.53,INK,BACK,0,.16)
        p.b("Print.Dial",(44,37,-25),(6,17,1.11),2)
        for i in range(6):
            p.b("Paper.Ivory",(31.7+i*3.31,54,25.46),(1.21,8,.48),.27,steps=(1,0,0))
        p.d("Light.Amber",(-13,56,24),2.56,3.31,Z,n=(16,7,4))
        p.d("Optics.Violet",(-26,56,24),4.71,3.1,Z,n=(16,7,4))
        p.d("Resin.Polish",(-41,70,0),7,4,n=(17,9,5))
        p.b("Resin.Polish",(44,25,20),(13,15,3),3)
        p.d("Resin.Moulded",(41,67,0),10.24,6,n=(19,9,4))
        for x in (-53,-47,-41,-35):
            p.b("Rubber.Fretted",(x,32,30),(2,39,1.67),.91,steps=(2,1,0))
        if p.near:
            p.bolts(2,31,-25,93,46,1.51,"Alloy.OldNickel",BACK)
            rubs(p,(43,12,20),(17,3),"Alloy.Pitted",Z,21,6)
            imprint(p,(44,39,20.11),"35",8.61,"Alloy.Zinc",Z,0)
    if p.far:p.b("Resin.Polish",(8,55,-26),(23,13,6),3)
    p.b("Alloy.OldNickel",(59,41,0),(7,17,14),2)
    p.curve("Cloth.Night",[(61,45,1),(84,41,0),(119,3,-42),(113,3,-5),
             (109,3,27),(72,6,3),(61,37,2)],2.61,n=(8,5,3),k=(18,9,4))
    if p.hi:
        p.b("Cloth.Binding",(68,38,.35),(14,10,7),2,roll=-14)
        p.d("Alloy.File",(1,.52,-4),5.55,1.65,n=(19,9,4))
        p.d(INK,(1,-.12,-4),3.11,1,n=(14,8,4))
