"""Faith, solitude and identity. All bench dimensions in millimetres."""
from tailoring import *



def p_6549a5eb(p):  # A punched intercity ticket with a dog-eared stub and a hand-lettered destination
    p.hero=(19,53)
    p.focus((-4,3,0),135,-14,65)
    p.slab("Paper.Tide",(-11,.64,0),(137,1.28,73),2)
    def face(u,v):
        x,z=174*u-87,76*v-38
        return x,1.49+1.47*sin(6*u)**2*.19+.32*sin(9*v)*u+.11*sin(19*u+v)+(
            7.52*max(0,(x-56)/31)**1.43*(.91-.41*v)+4*(1-u)**12*v**6),z
    if p.near:
        holes=[(46,48,2+3*j,4+3*j) for j in range(8)]
        holes.extend([(6,8,17,20),(12,14,17,20)])
        paper=pierced(p,"Paper.Return",face,27,57,holes,.96,edge="Paper.Fuzz")
    else:paper=p.skin("Paper.Return",face,(11,6,4),(27,16,8),1.12)
    if p.hi:
        with top_print(p,paper):
            for z in (-26,21):
                p.skin("Paper.Ruby",lambda u,v:(-80+133*u,.04,z+2.3*v),2,24,.32)
            p.skin("Paper.Teal",lambda u,v:(-78+122*u,.07,-34+6*v),2,22,.28)
            imprint(p,(-19,.09,29),"B 2718",6.4,"Pigment.Print")
            imprint(p,(-60,.1,1),"TO",9,"Paper.Teal")
            if p.near:
                imprint(p,(70,.1,1),"18",9,"Paper.Carbon",Y,90)
                imprint(p,(35,.12,29),"06 30",5.4,INK)
                for i in range(8):
                    p.slab("Paper.Ruby",(49,0,-20+i*4.9),(.8,.36,2.6),0,0)
                # Custom ink strokes for 滿洲里, 16-unit square type bodies.
                water=["1133","0537","1e39"]
                glyphs=[water+["42f2","6065","c0c5","45e5","4f48e8efcf","959f","797c","5c8c",
                    "b9bc","accc"],water+["5148","616b4f","7789","a1af","c6d9","f0ff"],
                    ["2128","21d1d828","25d5","717e","1bdb","0efe"]]
                for k,paths in enumerate(glyphs):
                    for row in paths:
                        path=[(-34+23*k+int(a,16)*1.07,-10+int(b,16)*1.08)
                              for a,b in zip(row[::2],row[1::2])]
                        for (x,z),(u,v) in zip(path,path[1:]):
                            p.slab("Paper.Carbon",((x+u)/2,.06+p.rng.uniform(-.04,.04),(z+v)/2),
                                (hypot(u-x,v-z)+.49,.29,1.26),0,0,
                                roll=-atan2(v-z,u-x)*180/pi)
            else:
                for x in (-29,-6,17):p.slab("Paper.Carbon",(x,0,-2),(15,.41,5),1)



def p_94d2e802(p):  # VHF aerial with a folded dipole and sagging twin lead, pitched roof saddle
    p.hero=(39,26)
    p.focus((-209,1354,0),909,39,42)
    alloy="Alloy.Zinc"
    p.hull("Alloy.Pitted",[(0,621,356,51),(32,596,335,44),(56,498,279,34)])
    p.d("Alloy.Pipe",(0,693,0),31,1368,n=(25,11,4))
    for x in SIGNS:
        p.beam("Alloy.Pitted",(x*267,46,0),(0,462,0),44,43)
        if p.hi:
            for z in SIGNS:
                p.d("Alloy.Foxed",(x*203,54,101*z),22,38,n=8)
                p.screw((x*203,73,101*z),16,Y,IRON)
    p.b("Metal.Stained",(103,1326,0),(1673,49,57),11)
    for j in range(7):
        x=-666+239*j
        width=1650-113*j
        z=3*sin(j)
        if p.hi:
            p.b("Resin.Moulded",(x,1356,z),(105,47,98),12)
            p.screw((x,1378,z),13,Y)
            if j==1:
                p.border(alloy,(x,1371,z),117,width,54,14,Y,n=(11,6,4),steps=(8,3,1))
                continue
        with p.group((x,1361,z),Y,3.34 if j==0 else .78*sin(j)):
            tube=p.d(alloy,(x,1361,z),17.3,width,Z,n=(13,7,4))
            tube.transform(lambda a,b,c:(a,b-(64 if j==0 else 9)*(c/(width/2))**2,c))
            if p.near:
                for s in SIGNS:
                    p.d(GRIP,(x,1361-(64 if j==0 else 9),s*width/2),19,23,Z,n=12)
    if p.hi:
        p.b("Paint.Asphalt",(-401,1274,0),(153,79,129),17)
        for y in [165,467,1236]:
            p.d("Steel.Rust",(0,y,0),49,51,n=(22,9,4))
        p.b("Alloy.Pitted",(0,1301,0),(127,56,118),11)
        p.curve("Rubber.Soot",[(-423,1261,47),(-413,1022,107),(-293,1230,51),
                    (-32,1172,41),(19,1147,58),(32,806,18),(42,578,-13),
                    (82,311,-21),(-63,147,176),(87,32,161)],11.73,n=(9,5,3),k=(19,7,4))
        p.b(GRIP,(0,1171,31),(86,31,48),7)
        p.b("Alloy.OldNickel",(18,580,0),(81,41,85),8)

def p_ce0e4c3c(p):  # Old two-door wardrobe, recessed panels and a key forgotten in the left-hand lock
    p.hero=(24,16)
    p.focus((12,864,314),717,27,18)
    wood="Timber.Beam"
    edge="Timber.Fingerboard"
    bronze="Alloy.Foxed"
    for x,z in corners(496,225):
        p.hull(edge,[(0,126,134,19,x,z),(99,141,135,18,x,z),(127,135,133,21,x,z)],
               steps=(3,1,0))
    p.b(edge,(0,151,0),(1244,129,645),36)
    p.b(wood,(0,214,0),(1219,47,619),22)
    p.b(edge,(0,1734,0),(1248,153,649),24,steps=(2,1,0))
    p.b(wood,(0,1820,0),(1300,44,677),21)
    p.b("Timber.Ebony",(0,955,-273),(1106,1499,63),11)
    for s in SIGNS:
        long_grain(p.b(wood,(s*559,954,0),(87,1502,601),19))
        x=s*257
        with p.group((s*505,965,252),Y,-4.5 if s<0 else 0):
            long_grain(p.b(wood,(x,958,261),(508,1453,71),10,steps=(2,1,0)))
            if p.hi:
                for y in (586,1314):
                    long_grain(p.b("Timber.Fingerboard",(x,y,296),(393,593,17),24,steps=(2,1,0)))
                    long_grain(p.b(wood,(x,y,305),(337,539,27),24,steps=(2,1,0)))
                    p.border("Timber.Handle",(x,y,309),347,548,29,8,
                             n=(6,4,3),steps=(4,2,1))
                p.b(edge,(x,952,294),(491,71,27),6)
                for y in (349,1509):
                    hinge(p,(s*512,y,302),84,103,bronze)
                p.b(bronze,(s*60,950,312),(69,161,21),13)
                p.d("Alloy.OldNickel",(s*60,981,340),20,51,Z,n=(17,8,4))
                p.t("Alloy.Pitted",(s*60,948,369),39,9,Z,n=(19,11,4),m=(5,4,3))
                p.d(INK,(s*60,890,322),12,4,Z,n=(16,8,4))
                if p.near:
                    p.screw((s*60,1012,322),8,Z,IRON)
                    if s<0:
                        p.d("Alloy.Tin",(-60,891,347),7,61,Z,n=12)
                        p.r("Alloy.OldNickel",(-60,890,393),26,14,12,Y,n=19)
                        p.b(GUN,(-60,891,342),(9,22,13),2)
                    for j in range(5):
                        scar(p,(s*(69+8*j),894-7*j,296.5),65,4,"Timber.Scrape",Z,-62,2.9)
        if p.hi:
            p.b("Timber.Salt",(0,944+s*505,-308),(1114,65,23),6,steps=(2,1,0))
        else:
            p.b(bronze,(s*52,964,379 if s<0 else 337),(53,143,91),9)
    if p.hi:
        p.d(edge,(0,1498,0),31,1137,X,n=(20,10,6))
        p.slab(edge,(0,448,-8),(1099,51,529),12)

def p_8d274df0(p):  # Offshore lighthouse, flaking bands, fogged lantern and salt-corroded guardrail
    p.hero=(26,12)
    p.focus((0,11500,790),6530,34,16)
    cast="Alloy.Pitted"
    stone="Stone.Chalk"
    cap="Paint.Burgundy"
    profile=[(2750,0),(2830,270),(2780,614),(2560,951),(2350,1183),
            (2250,1310),(2107,3310),(1971,5231),(1834,7108),(1710,9109),(1691,9467),
            (1737,9641),(1931,9891),(2181,9933),(2197,10111)]
    if p.far:profile=[(2831,0),(2831,714),(2210,1351),(1681,9564),(2183,10095)]
    tower=p.l(stone,O,profile,n=(49,24,12),bands={0:"Stone.Shale",1:"Stone.Tuff",
           2:"Stone.Ash",3:"Stone.Waterline",6:cap,9:cap,10:cast,11:cast,13:cast})
    mottled(tower,lambda x,y,z:.31+max(0,1-y/2460)+.27*sin(.008*x+.001*y),(.43,.42,.36))
    p.d("Glass.Smoke",(0,11230,0),1311,2411,n=(16,12,6))
    p.l(cap,O,[(1541,12417),(1629,12520),(1587,12703),(1422,12801),(1273,12961),
           (846,13451),(437,13732),(183,13797)] if p.hi else
           [(1601,12398),(1611,12623),(167,13761)],n=(46,18,8))
    p.d("Alloy.Blackened",(0,13966,0),116,731,n=(13,7,4))
    p.b("Timber.Salt",(0,1410,2302),(1051,2193,383),127)
    p.b("Paint.Asphalt",(0,1401,2481),(829,1999,141),93)
    if p.hi:
        p.d("Alloy.Pitted",(0,10357,0),1485,523,n=(27,15,6))
        p.d("Alloy.Blackened",(0,12412,0),1444,241,n=(24,13,6))
        p.t(cast,(0,11065,0),2052,53,n=(43,19,6),m=(7,5,3))
        p.t(cast,(0,10569,0),2052,39,n=(43,19,6),m=(6,4,3))
        for i in range(12):
            x,z=radial(i,12,2052)
            p.d(cast,(x,10573,z),49,1029,n=(9,5,3))
            if i%3==0:
                p.d("Oxide.Crust",(x,10182,z),88,186,n=(11,6,4))
        for i in range(8):
            a=45*i
            with p.group(O,Y,a):
                p.d("Alloy.Pipe",(0,11473,1307),81,2064,n=(10,6,3))
                with p.group(O,Y,22.5):
                    p.b("Light.NeonMilk",(0,11514,1289),(789,1391,99),55,steps=(2,1,0))
        for j in range(3):
            x,z=0,2058-134*j
            y=3676+j*1977
            p.b("Alloy.Pitted",(x,y,z),(651,932,329),108,steps=(3,1,0))
            p.b("Glass.Smoke",(x,y,z+159),(471,741,86),63,steps=(2,1,0))
            p.b("Metal.Grey",(x,y,z+199),(31,734,36),7,steps=(1,0,0))
        p.b("Stone.Ash",(0,181,2633),(1252,321,767),87)
        p.d("Alloy.Foxed",(254,1248,2586),87,145,Z,n=(15,8,4))
        if p.near:
            for i in range(15):
                a=(12,14,17,26,31,33,58,92,116,120,122,200,230,310,318)[i]
                with p.group(O,Y,a):
                    y=3383+1068*sin(i*.318)**2
                    p.skin("Stone.Ash",lambda u,v: ((45+77*cos(i*6.6)**2)*(u-.5)*(1-v*.74+.18*sin(v*13))+12*sin(v*8),
                            y+(103+268*sin(i)**2)*v,2107-.0708*(y+(103+268*sin(i)**2)*v-3310)),7,3,29)

def p_08df3338(p):  # Open petrol lighter, punched windscreen, flint spring, charred wick and bent flame
    p.hero=(29,18)
    p.focus((2,57,1),49,-34,15)
    chrome="Alloy.OldNickel"
    metal="Alloy.Pitted"
    p.hull(chrome,[(0,32,9,3),(.94,37,13,3),(2.6,39,14,3.8),(36.6,39,14,3),
              (38,38.8,13.9,3)],steps=(7,3,0))
    p.slab("Alloy.Blackened",(0,38.3,0),(36,2.6,11.8),3)
    with p.group((-19.7,38,0),Z,115):
        p.hull(chrome,[(38,39,14,3),(51,39,14,3),(55,37,13,4),(57,31,10,4)],steps=(6,3,0))
        if p.hi:
            p.slab("Alloy.Blackened",(0,38,0),(35,1.67,11),3)
            p.border("Alloy.Tin",(0,38.1,0),36.3,11.9,3.1,.59,Y,n=(8,4,3),steps=(5,2,1))
    p.d(metal,(-19.3,38,0),2.42,14.37,Z,n=(21,9,4))
    p.b("Alloy.Foxed",(-4,41,0),(20,7,10),3)
    if p.hi:
        for s in SIGNS:
            def screen(u,v):
                return -13+17*u,39+14*v,s*(5.11-.43*v-1.26*(2*u-1)**6)
            if p.near:
                holes=[(2+i*6,6+i*6,2+j*6,6+j*6) for j in range(2) for i in range(3)]
                pierced(p,"Alloy.File",screen,15,21,holes,.81,edge="Alloy.Blackened")
            else:pierced(p,"Alloy.File",screen,9,14,[(1+4*i,4+4*i,2,6)
                            for i in range(3)],.91)
            p.b(metal,(8.13,42.2,3.7*s),(7.1,9,2),1.4)
            p.d("Alloy.Tin",(-19.3,38,4.96*s),2.57,3.3,Z,n=(16,6,3))
        p.d("Metal.Dull",(9,45,0),5,7,Z,n=(25,11,5))
        p.d("Alloy.File",(9,45,0),2,11.4,Z,n=(17,8,4))
        p.d(GUN,(-4.2,46,0),3.6,7,n=(21,10,5))
        p.d("Flora.Bast",(-4.2,51,0),1.6,5.67,n=(13,8,4))
        if p.near:
            for i in range(21):
                x,y=radial(i,21,4.91)
                p.d(IRON,(9+x,45+y,0),.51,6.7,Z,n=6,bevel=0)
            rubs(p,(-5,14,7),(15,2.1),"Alloy.File",Z,28,4)
            rubs(p,(11,30,7),(9,1.4),"Alloy.Pitted",Z,-40,5)
            p.slab("Alloy.Pitted",(0,.13,0),(28,.59,8),3)
    else:
        p.b("Alloy.File",(-4,46,0),(17,15,10),2)
        p.d(IRON,(9,45,0),5,7,Z,n=6)
    outline=[(.91,52),(1.85,52.6),(2.72,53.4),(3.51,54.5),(4.01,55.68),(4.19,57.1),
             (4.02,58.45),(3.55,59.8),(2.63,62.5),(2,65),(1.1,69),(.18,74)]
    flame=p.l("Light.Flame",(-4,0,0),outline if p.near else outline[::2]+[outline[-1]],
              n=(34,13,5),bands={0:"Light.NeonMilk",1:"Light.NeonMilk"})
    if p.near:
        p.l("Light.NeonMilk",(-4,0,0),[(1.75,53.7),(2.39,55.49),(2.45,57.3),(2.1,59),
                (1.16,61.6),(.16,65)],n=24).transform(lambda x,y,z:(x+.009*(y-56)**2,y,z*1.36))
    flame.transform(lambda x,y,z:(x+.009*(y-56)**2,y,z*.8))
    mottled(flame,lambda x,y,z:1-(y-53)/20,(.85,.22,.062))

def p_10940689(p):  # Coin wash front loader, sagging socks in the drum and a scratched coin return
    p.hero=(25,17)
    p.focus((118,667,369),581,25,21)
    paint="Paint.SageMilk"
    trim="Metal.Grey"
    for x,z in corners(296,266):
        p.d("Rubber.Fretted",(x,23,z),42,46,n=(15,7,4))
    p.b("Paint.Asphalt",(0,79,0),(698,94,663),28)
    shell=p.b(paint,(0,536,-18),(754,891,631),41,14)
    mottled(shell,lambda x,y,z:.86-y/720+.09*cos(x*.13+z*.014),(.51,.41,.29))
    p.b("Metal.Dull",(0,450,302),(737,710,66),27)
    p.b("Paint.Asphalt",(0,891,303),(742,178,91),17)
    p.slab("Metal.Grey",(0,986,0),(776,46,715),24)
    c=(0,466,333)
    p.l("Alloy.Zinc",c,[(260,-11),(277,-5),(284,16),(276,49),(259,68),(228,67),
             (212,51),(204,33),(204,4)] if p.hi else
             [(272,-7),(281,34),(254,65),(212,65),(209,1)],Z,n=(53,24,9),loop=True,
             bands={2:"Alloy.File",4:trim,6:"Alloy.Pitted",7:GRIP})
    p.d("Alloy.Woven",(0,466,341),216,18,Z,n=(36,15,7))
    p.l("Crystal.Optical",c,[(97,67),(167,52),(203,31),(215,35),(219,46),(195,62),(139,72),
                    (97,75)] if p.hi else [(218,36),(207,61),(98,78)],
              Z,n=(39,17,7))
    if p.hi:
        for i in range(3):
            p.s(["Cloth.Indigo","Cloth.Wine","Cloth.Straw"][i],(-89+85*i,358-23*(i%2),350),
                (78,53,15),n=(13,7,4),m=(7,4,3),warp=.063)
        p.b("Metal.Grey",(-262,467,362),(116,129,91),16)
        p.d("Alloy.Pitted",(-282,467,377),23,164,Y,n=(20,9,5))
        p.b("Resin.Moulded",(256,465,397),(81,134,51),23)
        p.b("Alloy.Tin",(262,462,421),(42,105,18),9)
        p.d("Metal.Grey",(-256,893,350),61,7.38,Z,n=(33,12,5))
        pot(p,(-256,893,346),48,Z,trim,"Resin.Polish",22)
        p.b("Paint.Cream",(-66,890,347),(213,87,8),12)
        p.b("Metal.Grey",(223,894,361),(203,142,52),8)
        p.bolts(223,894,387,169,109,9,"Alloy.OldNickel")
        p.b("Alloy.Blackened",(223,916,389),(91,14,9),6)
        p.b("Alloy.Tin",(223,858,395),(103,47,22),5)
        p.b("Alloy.Pitted",(223,858,407),(79,19,6),4)
        p.b("Glass.Signal",(91,921,349),(22,21,17),7)
        imprint(p,(-68,891,351.1),"25 MIN",32,INK,Z,0)
        p.b(INK,(53,118,334),(495,6,5),2)
        p.b("Paint.Garnet",(-305,151,336),(53,38,5),5)
        p.b("Alloy.Pitted",(0,390,-332),(631,519,21),25)
        p.bolts(0,390,-343,569,462,11,IRON,BACK)
        p.curve(GRIP,[(-267,828,-329),(-412,544,-443),(-277,195,-456),
                (-177,228,-334)],18,n=(10,6,4),k=(21,10,4))
        if p.near:
            for j in range(8):
                x,y=radial(j,8,247,pi/8)
                p.screw((x,466+y,400),7,Z,"Alloy.Tin")
            rubs(p,(232,942,387),(67,33),"Alloy.Bare",Z,18,6)
            for i in range(6):
                p.b("Alloy.Blackened",(-14,234-18*i,-342),(232,8,5),3,steps=1)
    else:
        p.b("Metal.Grey",(216,891,350),(204,145,95),13)
        p.b(GRIP,(-198,490,-373),(51,600,117),9)

def p_38c9ef3d(p):  # Hand-cut lye soap with wire drag marks and curled shavings on its wrapper
    p.hero=(27,34)
    p.focus((23,26,21),61,-19,31)
    p.slab(KRAFT,(0,.34,0),(111,.68,69),2)
    levels=[(.54,99,54,5),(1.1,103,57,5.7),(2.8,105,58,6.2),(5,105,58.5,6),
        (15,104,58.4,5.3),(23,104,58.2,4),(25,103,57,4),(26.5,100,54,3.5),(27.1,96,51,4)]
    if p.mid:levels=levels[::2]
    if p.far:levels=[levels[i] for i in [0,2,5,8]]
    block=p.hull("Soap.Rose",levels,steps=(14,6,2),bands={0:"Soap.Bloom",6:"Soap.Bloom"})
    def scuff(x,y,z):
        w=max(0,1-((x-48)**2+(z-24)**2+(y-27)**2)/133)
        return x+.41*sin(y*.34+z*.15)-w*1.9,y+min(1,(y-.54)/5)*(.41*sin(x*.1)+.31*sin(z*.4)-w*1.1),z+.32*sin(.16*x+.15*y)-w*1.1
    star_caps(block)
    block.transform(scuff)
    mottled(block,lambda x,y,z:.75-y/32+sin(x*.31+z*.17)*.14,(.65,.39,.33))
    for s in SIGNS:
        p.skin("Paper.Tide",lambda u,v:(s*(54+15*v+6*v*u+v*v*(1.6*sin(64*u)+1.1*sin(100*u))),
            .51+v*(3+7*(1-u)**4)+v*v*(1+cos(14*u+2*v)),(u-.5)*68+s*3*v),
            (15,6,5),(21,9,6),.46,edge="Paper.Fuzz")
    if p.hi:
        with top_print(p,block):
            for i in range(p.q(11,4,0)):
                x=-34+i*3.32
                p.skin("Soap.Bloom",lambda u,v:(x+.41*sin(v*3)+u*.31,
                           .053,(-22+33*v)*(1+.23*sin(i*2.6))), (9,4,3),3,.28)
            p.skin("Soap.Bloom",lambda u,v:(22+7*u+2*sin(3*v),.11,5+14*v),
                   (12,5,2),(5,3,2),.37)
        for j in range(p.q(5,2,1)):
            x=-23+j*12
            a=3.3+j*.73
            p.skin("Soap.Bloom",lambda u,v:(x+3*cos(a*v-1.57)+u,4.14+3.3*sin(a*v-1.57),
                      31+u*2.92+sin(v*3)),(21,7,2),4,.55)
        if p.near:
            for i in range(12):
                x=36+.51*i
                p.s("Soap.Bloom",(x,.99,32+1.34*cos(i*3.61)),(.78,.57,.51),
                     n=8,m=5,warp=.04)

def p_15ae470f(p):  # Campus blackboard, erased chalk smears, a tree enumeration exercise and battered wooden rail
    p.hero=(27,15)
    p.focus((313,499,68),948,-18,16)
    p.b("Timber.Ply",(0,587,-2),(1947,1128,53),16)
    face=p.b("Stone.Classroom",(0,578,33),(1864,1047,34),11)
    mottled(face,lambda x,y,z:.27+(y/1200)+.2*sin(x*.017),(.55,.66,.68))
    for x in (-959,959):
        long_grain(p.b(WALNUT,(x,586,20),(77,1172,91),14))
    for y in (38.5,1133):
        p.b(OAK,(0,y,19),(1852,77,85),7)
    if p.far:p.b(IRON,(0,1032,-34),(1384,94,18),9)
    p.slab("Timber.Handle",(0,66,97),(1754,29,156),9)
    if p.hi:
        p.b("Timber.Oiled",(0,86,166),(1745,38,27),6)
        p.bolts(0,589,65.5,1917,1088,11,"Alloy.Pitted")
        for s in SIGNS:
            p.b(IRON,(s*681,1063,-33),(136,79,23),9)
            p.r(IRON,(s*681,1118,-38),41,25,14,Z,n=(18,10,5))
        p.b("Cloth.Felted",(436,99,122),(176,39,72),8)
        p.b("Timber.Maple",(435,128,121),(186,26,76),13)
        p.d("Stone.Chalk",(-457,89,106),10,116,X,n=(15,8,4))
        p.d("Clay.Bisque",(-551,90.6,138),12,86,X,n=(13,7,4))
        white="Stone.Chalk"
        for j in range(3):
            x=-630+j*591
            y=457+16*cos(j*3)
            # The three unlabelled trees on five vertices.
            pts=[(x+u,y+v,50.7) for u,v in [
                [(-182,-95),(-88,96),(0,-94),(89,97),(188,-82)],
                [(-142,-124),(147,-119),(0,0),(-154,126),(143,118)],
                [(-179,88),(-37,4),(72,103),(163,101),(6,-112)]][j]]
            for q in pts:
                p.d(white,q,19,4,Z,n=(14,7,4),bevel=0)
            for a,b in [[(0,1),(1,2),(2,3),(3,4)],[(0,2),(1,2),(2,3),(2,4)],
                        [(0,1),(1,2),(2,3),(1,4)]][j]:
                v,w=pts[a],pts[b]
                p.rod(white,mix(v,w,.033),mix(w,v,.027),5.6,n=(7,4,3),bevel=0)
            if p.near:
                p.curve("Dust.Talc",[(x-160,239,50),(x-52,220,50),
                    (x+98,247,50),(x+160,237,50)],(5,2),n=5,k=7)
        imprint(p,(-379,862,50.4),"N = 5",116,white,Z,2,.073)
        imprint(p,(408,869,50.4),"T = 3",115,"Clay.Bisque",Z,-2,.084)
        if p.near:
            for j in range(14):
                x=-807+113*j
                y=724+13*sin(j*5)
                p.skin("Dust.Talc",lambda u,v:(x+u*(138+94*cos(j*4)),y+8*v+7*sin(u*4),50.16),3,8,1.4)
            rubs(p,(13,90,179.5),(130,12),"Timber.Scrape",Z,4,7)

def p_adda9760(p):  # Rosary with five decades of worn hardwood beads, a silver centre and an old inlaid cross
    p.hero=(19,61)
    p.focus((3,6,100),131,4,68)
    metal="Alloy.OldNickel"
    def loop(a):
        return ((96+12*cos(a*3+.57))*sin(a),4.73,-58+101*cos(a)+7*sin(2*a))
    pts=[loop((i+1)*TAU/55) for i in range(54)]
    cord=[loop(0)]+pts
    p.wire(BOOT,cord if p.hi else cord[::3],p.q(.96,1.5,4.15),n=(6,4,4),closed=True)
    if p.hi:
        for i,v in enumerate(pts):
            if i%11==10:
                p.d(metal,v,5.42,8.6,n=(11,6,3))
                if p.near:p.t("Alloy.Pitted",v,5.11,1.12,n=11,m=4)
            else:
                bead=p.s([DARK,WALNUT,DARK,"Timber.Fingerboard"][i%4],
                         v,(4.77,4.73,4.89),n=(10,6,4),m=(6,3,2),foot=.097,warp=.05)
                mottled(bead,lambda x,y,z:y/12,(.72,.63,.45))
    else:
        for j in range(4):
            p.d(metal,pts[j*11+10],6,9.35,n=5)
    p.d(metal,(0,4.39 if p.hi else 5.1,43),9,p.q(7,7,10.2),n=(24,10,6))
    p.rod(BOOT,(0,4,46),(0,4,133),p.q(.98,1.41,3.83),n=(8,5,4))
    if p.hi:
        p.d("Alloy.Blackened",(0,7.48,43),6.8,1.93,n=(24,10,5))
        p.s("Mineral.Opal",(0,8.3,43),(4.6,1.9,4.75),n=(14,7,4),m=(7,4,2))
        for i,z in enumerate((60,74,87,100,115)):
            p.s(metal if i in (0,4) else WALNUT,(0,4.75,z),(4.9,4.73,5.2),
                    n=(12,6,4),m=(6,3,2),warp=.035)
        p.t(metal,(0,4.04,127),5.13,1.24,n=(20,9,4),m=(7,4,3))
    p.slab("Alloy.Pitted",(0,3.4,158),(10,6.8,54),1.7)
    p.slab("Alloy.Pitted",(0,3.4,148),(34,6.71,10),1.2)
    if p.hi:
        p.slab(DARK,(0,7.3,158),(6.5,1.97,51),1)
        p.slab(DARK,(0,7.35,148),(31,2,6),1)
        for x,z in [(0,136),(0,180),(-13,148),(13,148)]:
            p.screw((x,8.29,z),1.36,Y,metal)

def p_2b28f513(p):  # Lonely playground swing, oxidised A frames, pivot clamps and scuffed slatted seat
    p.hero=(26,13)
    p.focus((111,514,19),1020,-21,17)
    coat="Paint.English"
    pipe="Alloy.Pipe"
    for s in SIGNS:
        for t in SIGNS:
            x,z=962*s,766*t
            p.d("Stone.Tuff",(x,62,z),123,124,n=(17,9,4))
            p.rod(coat,(x,53,z),(s*923,2341,t*8),47,n=(18,9,4))
            if p.hi:
                p.rod("Oxide.Crust",(x,117,z),(x-s*3,256,700*t),51,n=(11,6,4))
        p.rod(pipe,(950*s,774,-535),(950*s,774,535),32,n=(12,6,4))
        p.d(pipe,(s*923,2320,0),97,206,X,n=(19,10,5))
        if p.hi:
            p.d("Alloy.Foxed",(s*941,775,0),48,1121,Z,n=(14,7,4))
            p.d("Alloy.Pitted",(s*306,2317,0),81,112,X,n=(15,8,4))
            p.b(IRON,(s*306,2238,0),(67,156,65),20)
            p.d(pipe,(s*306,2183,0),35,104,X,n=(12,7,4))
        if p.near:
            for t in SIGNS:
                p.d("Oxide.Wash",(s*972,776,t*527),62,112,X,n=10)
                p.d("Alloy.Pitted",(s*1029,776,t*527),29,42,X,n=6)
            p.d("Alloy.Blackened",(s*1031,2320,0),47,32,X,n=6)
        if not p.near:p.rod("Alloy.File",(s*306,442,0),(s*306,2276,0),p.q(6,12,19),n=(7,5,4))
        if p.near:
            for i in range(30):
                y=495+i*56.9
                center=(306*s,y,0)
                p.t("Alloy.Foxed" if i%11 else "Oxide.Crust",center,17.75,5.4,
                    axis=Z if i%2 else X,n=10,m=4).transform(
                        lambda x,v,z:(x,y+(v-y)*1.85,z))
        p.b("Alloy.Pitted",(s*306,451,0),(51,139,97),17)
        p.b("Alloy.Pipe",(s*267,388,0),(112,37,281),9)
    p.d(coat,(0,2320,0),58,2021,X,n=(22,10,5))
    if p.hi:
        for i in (-1,0,1):
            p.slab("Timber.Salt" if i==1 else OAK,(0,429,93*i),(573,57,87),14)
            for s in SIGNS:p.screw((s*247,457.3,i*93),12,Y,"Alloy.Pitted")
        p.bolts(0,478,49,611,31,11,"Alloy.Zinc")
        if p.near:rubs(p,(75,457.52,95),(157,22),"Timber.Scrape",Y,-3,6)
    else:p.slab(OAK,(0,429,0),(575,57,276),18)


def p_5fc89261(p):  # Small turned metal top with polished spinning tip, worn shoulder, and three fine finger grooves
    p.hero=(29,17)
    p.focus((0,21,3),31,-32,21)
    steel="Alloy.Tempered"
    lip="Alloy.OldNickel"
    core="Metal.Grey"
    prof=[(.45,0),(.88,.32),(1.2,.88),(1.42,1.63),(1.82,2.5),
          (2.4,3),(4.4,4.5),(8.5,7.1),(14.3,10.1),(17.5,11.4),
          (18.65,11.95),(19.1,12.48),(19.26,12.92),(19.26,13.74),(19,14.1),
          (18.7,14.41),(17.82,14.66),(15.32,15.1),(12.21,15.38),(10.5,15.51),
          (9.3,15.72),(8.02,16.12),(7.63,16.78),(7.56,18.32),(7.18,18.63),
          (5.37,18.83),(4.14,19.29),(3.57,20.08),(3.38,20.9),(3.22,28.8),
          (3.19,30.1),(2.91,30.61),(2.2,30.91),(1.34,31.07),(.71,31.09)]
    idx=p.q(list(range(len(prof))),[0,2,4,6,8,10,12,13,15,17,20,22,23,24,26,28,29,30,32,34],
          [0,5,10,12,14,20,22,24,27,29,33])
    obj=p.l(core,O,[prof[i] for i in idx],n=(78,34,14),
         bands={j:lip if i in (0,1,2,11,12,14,23,25,30,31,32) else steel if i in
                   (4,10,13,15,22,24,26,27,28) else core for j,i in enumerate(idx)})
    mottled(obj,lambda x,y,z:.24+.19*sin(x*.66+z*.23)+.32*cos(y*.71),(.38,.31,.22))
    if p.hi:
        for i in range(3):
            p.t("Alloy.File",(0,23.17+1.89*i,0),3.32-.04*i,(.16,.29),
                    n=(36,16,4),m=(7,4,3))
        p.t("Alloy.Pitted",(0,15.28,0),12.8,(.15,.09),n=(68,26,8),m=(6,4,3))
        if p.near:
            p.t("Alloy.Tin",(0,12.96,0),19.22,(.12,.13),n=74,m=6)
            with top_print(p,obj):
                for j in range(4):
                    p.skin("Alloy.File",lambda u,v:(8+5*u,.012,6+v*.067+j*.39+u),
                             3,13,.076)

def p_0c8959f4(p):  # Acoustic hard case, crushed wine velvet, split neck rests and an open lid
    p.hero=(24,34)
    p.focus((-69,121,104),658,-28,43)
    shell="Hide.Black"
    velvet="Cloth.Plum"
    edge="Hide.Porter"
    outline=[(-560,0),(-519,-131),(-419,-204),(-289,-212),(-177,-163),
         (-80,-172),(17,-184),(107,-111),(179,-82),(350,-84),(476,-82),(538,-65),(559,0)]
    outline+=[(x,-z) for x,z in reversed(outline[1:-1])]
    pivot=(0,153,-217)
    for lid in (False,True):
        d=(1 if lid else -1)
        h=62 if lid else 153
        with p.group(pivot,X,-108 if lid else 0):
            levels=[(153+d*h,9),(153+d*(h-11),0),(153+d*2,0),
                    (153+d*2,16),(153+d*(h-19),18)]
            if p.far:levels=[levels[0],levels[2],levels[4]]
            case,row=channel(p,outline,levels,shell,velvet,edge,steps=(5,2,1),fillet=(2 if p.hi else 1))
            mottled(case,lambda x,y,z:.32+.27*sin(x*.021+z*.011)+.04*cos(x*y),(.51,.33,.28))
            if p.hi:
                p.wire("Hide.Pullup",row(153+d*4,1.33),4.3,n=(5,4,3),closed=True)
                
            if lid and p.hi:
                p.slab("Cloth.Wine",(296,186,0),(283,32,104),30)
            if not lid:
                p.b("Cloth.Wine",(266,58,0),(159,87,139),15)
                for side in SIGNS:
                    p.b("Cloth.Plum",(266,105,47*side),(146,69,41),19)
                if p.hi:
                    for x in (-328,-33):
                        z=213 if x==-328 else 184
                        p.b("Alloy.Pitted",(x,127,z),(67,58,13),9)
                        p.b("Alloy.Zinc",(x,141,z+5),(37,49,13),6)
                        p.d("Alloy.Foxed",(x,121,z+12),9,56,X,n=(12,6,3))
                        p.bolts(x,128,z+6.5,52,31,4.4,"Alloy.Tin")
                    p.b("Alloy.Pitted",(251,119,80),(51,63,22),9)
                    for x,z in ((-117,163),(74,138)):
                        p.b("Alloy.Foxed",(x,76,z),(53,56,45),13)
                    p.curve("Hide.Tobacco",[(-117,76,168),(-137,71,267),
                            (84,74,248),(74,75,151)],17,n=(13,7,4),k=(26,12,4))
    if p.far:p.rod(LEATHER,(-116,77,161),(45,77,218),26,n=4)
    p.d("Alloy.OldNickel",(-338,153,-214),19,154,X,n=(22,10,4))
    if p.hi:
        p.b("Alloy.Foxed",(-330,135,-206),(95,41,32),6)
        p.slab("Cloth.Plum",(-327,24,0),(284,24,289),85)
        p.b("Alloy.Foxed",(-22,139,-199),(75,38,63),6)
        p.d("Alloy.OldNickel",(-22,154,-213),15,84,X,n=(21,8,5))

def p_8acc3dc0(p):  # Homemade sighting hoop, paired wires wound into a handle with a replaced tape grip
    p.hero=(32,54)
    p.focus((0,6,125),147,18,46)
    steel="Alloy.OldNickel"
    wire="Alloy.Pipe"
    hoop=p.t(steel,(0,3.5,0),99,3.5,Y,n=(130,59,20),m=(12,8,6))
    hoop.transform(lambda x,y,z:(x*.978+2.2*sin(.041*z),max(0,y-p.q(.53,1.05,.61)),z+.81*cos(.065*x)))
    for s in SIGNS:
        if p.far:
            p.rod(wire,(s*11,4.15,97),(s*4,7,265),4,n=4)
            continue
        p.curve(steel,[(s*26,3.42,95),(s*6,3.5,100),(s*4,6,110),(s*4.07,7,119)],
               3.27,k=(14,7,4),n=(11,6,4))
        count=p.q(98,32,6)
        pts=[]
        for j in range(count+1):
            a=j/count*8*pi
            pts.append((s*3.22*cos(a),7+s*3.22*sin(a),119+102*j/count))
        p.wire(wire,pts,3.24,n=(10,6,4))
    p.l("Hide.Nap",(0,7.54,0),[(5.8,180),(6.57,181),(6.98,184),(7.16,214),
            (6.95,262),(6.71,273),(5.33,277)] if p.hi else [(7.41,178),(7.49,276)],
            Z,n=(23,10,5))
    if p.hi:
        for z in (180.3,274):
            p.d("Alloy.Foxed",(0,7.56,z),7.32,7,Z,n=(25,10,5))
        if p.near:
            p.skin("Cloth.Strap",lambda u,v:((7.03+.11*sin(86*v))*sin(v*TAU*7.65),
                   7.56+(7.03+.11*sin(86*v))*cos(v*TAU*7.65),186+76*v+9*u),
                   131,4,.64,edge="Hide.RawSeam")
            rubs(p,(0,14.85,272),(6,3),"Alloy.Bare",Y,12,5)

def p_7744f71c(p):  # Coin on its own, dented reeded rim with year, a raised value and two sprays of grain
    p.hero=(28,53)
    p.focus((.4,1.6,.3),21,-7,64)
    mat="Alloy.OldNickel"
    wall="Alloy.Pitted"
    die="Alloy.Bare"
    r=12.13
    profile=[(10.73,.28),(11,.22),(11.23,.06),(11.54,0),(11.91,0),(r,.14),(r,1.59),
           (11.96,1.78),(11.44,1.78),(11.24,1.68),(11.13,1.46),(10.86,1.37)]
    if p.far:profile=[(11.1,.2),(11.4,0),(12.06,0),(12.06,1.7),(11.4,1.78),(11,1.4)]
    coin=p.l(mat,O,profile,n=(84,43,22),bands={2:wall,5:wall,7:die,9:wall})
    mottled(coin,lambda x,y,z:.42+.21*sin(x*2.31+z*2.5)+.19*cos(z*.91),(.59,.41,.27))
    if p.hi:
        p.t("Metal.Grey",(0,1.388,0),10.41,.15,n=(76,32,12),m=(6,4,3))
        for sign in SIGNS:
            def shoot(t):
                return sign*(3+5.39*sin(2.43*t)),1.406,8.08-13.18*t
            p.wire(wall,[shoot(i/20) for i in range(21)],.152,n=(7,4,3))
            for i in range(p.q(9,5,2)):
                t=(i+.7)/p.q(10,5.6,3)
                x,y,z=shoot(t)
                with p.group((x,y,z),Y,sign*((1 if i%2 else -1)*33-42*cos(t*2.43))):
                    p.s("Alloy.File",(x,y,z-.73),(.41,.16,1.27),n=(9,6,4),m=(5,3,2),warp=.04)
        imprint(p,(0,1.39,-.98),"25",6.23,die,Y,180,.114,.84)
        imprint(p,(0,1.39,4.17),"1958",1.97,"Alloy.File",Y,180,.14,.87)
        imprint(p,(0,.265,0),"1/4",5.24,wall,(0,-1,0),0,.12)
        if p.near:
            for i in range(91):
                x,z=radial(i,91,r-.013)
                p.d("Alloy.Tin" if i%7 else "Alloy.Foxed",(x,.87,z),.126,1.23,n=6,bevel=0)
            for i in range(13):
                x,z=radial(i,26,8.6,pi/2)
                p.d("Alloy.File",(x,1.421,z),.23,.14,n=8,bevel=0)
            rubs(p,(-1,1.38,-5.89),(7,1.1),wall,Y,3,5)

def p_6e434324(p):  # Roadside spring cut from a weathered limestone block with a corroded elbow and mineral tide
    p.hero=(36,27)
    p.focus((152,685,15),791,34,22)
    stone="Stone.Tuff"
    face="Stone.Chalk"
    dark="Stone.Waterline"
    metal="Alloy.Pipe"
    p.slab("Stone.Shale",(0,56,41),(1680,112,1051),117)
    walls=[(104,1591,913,124),(144,1598,955,111),(362,1613,963,89),
           (439,1622,973,94),(479,1608,961,83),(488,1573,917,78),
           (486,1338,684,102),(469,1308,658,116),(385,1303,647,124),
           (353,1297,644,122),(218,1284,639,129)]
    if p.far:walls=[walls[i] for i in [0,4,6,10]]
    basin=p.hull(stone,walls,steps=(10,5,1),bands={0:dark,3:face,5:face,8:dark,9:dark},
                caps=(stone,dark))
    basin.transform(lambda x,y,z:(x+6*sin(.011*z+.015*y),y+3*cos(.019*x+.021*z),z+6*sin(.022*x-.018*y)))
    mottled(basin,lambda x,y,z:.93-y/463+.18*cos(x*.026)+.32*(1-abs(x)/981),(.33,.42,.26))
    p.slab("Glass.Bottle",(0,298,0),(1320,151,667),113)
    tower=p.hull("Stone.Ash",[(88,687,342,62),(560,664,345,52),(913,642,331,53),
            (1012,614,312,55),(1132,358,291,42),(1167,152,277,33)] if p.hi else
            [(85,677,338,34),(989,621,342,42),(1167,176,288,39)],steps=(6,3,0))
    tower.transform(lambda x,y,z:(x,y,z-451))
    mottled(tower,lambda x,y,z:.71-y/1082+.9*max(0,1-abs(x)/182),(.27,.37,.21))
    p.d("Alloy.Foxed",(0,764,-286),129,63,Z,n=(34,14,6))
    p.curve(metal,[(0,764,-280),(0,761,18),(0,792,71),(0,626,77)],48,
                     n=(19,10,5),k=(25,10,5))
    p.r("Oxide.Crust",(0,623,77),59,39,72,n=(25,11,5))
    if p.hi:
        p.curve("Crystal.Optical",[(0,609,77),(0,493,82),(3,441,84),(3,358,83)],(24,15),
                n=(15,7,4),k=(17,8,5))
        for i in range(3):
            p.t("Glass.Smoke",(2,372,81),48+i*53,(6+i,4.43-i),
                n=(46,19,6),m=(6,4,3))
        for i in range(5):
            x,y=radial(i,5,94)
            p.d("Alloy.Pitted",(x,764+y,-255),18,28,Z,n=6)
        if p.near:
            for i in range(11):
                x=43+47*i
                p.skin(dark,lambda u,v:(x+(u-.5)*(27+sin(v*7)*11)*(1-v*.73),
                    398-(138+73*sin(i*2.6))*v,483+5*sin(.022*x-.018*(398-145*v))),9,4,14)
            for i in range(8):
                x=134*sin(i*.17)
                p.s("Oxide.Verdigris",(x-61,487,-311+13*sin(i*4)),
                      (31,16+7*sin(i),27),n=11,m=6,warp=.06)

def p_b74fa35e(p):  # Behind-ear sound processor with replaceable battery, twin microphone vents and coil lead
    p.hero=(-22,53)
    p.focus((-17,6,-2),46,-17,62)
    resin="Resin.Polish"
    band="Alloy.OldNickel"
    boot="Rubber.Soot"
    path=[(-32,17),(-34,9),(-35,-1),(-33,-11),(-29,-16),(-21,-20),(-14,-20),
           (-9,-16),(-12,-10),(-19,-7),(-22,0),(-22,9),(-21,16),(-26,19)]
    cutout(p,[(-x,z) for x,z in path],resin,5.36,10.72,.017,(7,3,1),Y,binding="Resin.Moulded")
    p.hull("Paint.Asphalt",[(11,11,9.5,3,-27,5.3),(17,12,10.4,3,-26.7,5.3),
            (29,11.44,10.5,4,-24,5.33),(33,9.5,8.6,3,-23,5.37)],Z,steps=(5,2,0))
    p.curve("Glass.Opal",[(-13,5,-16),(2,5,-21),(3,5,-6),(-3,5,1)],(2.67,1.26),
            k=(26,11,5),n=(14,7,4))
    c=(27,0,9)
    p.l(boot,c,[(13,0),(15,.71),(16,2.24),(16,4.4),(15,6.1),(13,6.8),(7.6,6.95)]
               if p.hi else [(15,0),(16,4.2),(14,6.8)],n=(45,21,8))
    p.d(resin,(27,7.09,9),8.88,2.1,n=(36,15,6))
    p.curve("Rubber.Fretted",[(-27,4,-13),(-23,2,-41),(35,1.12,-42),(28,3.6,-6)],
               1.55,n=(12,7,4),k=(42,18,8))
    if p.far:p.b(resin,(-29,10.71,-2),(4,1.77,10),1)
    if p.hi:
        p.t(band,(27,6.34,9),12.57,.55,n=(36,15,5),m=(7,4,3))
        p.t("Rubber.Case",(27,8.11,9),6.88,.31,n=(27,13,6),m=(6,4,3))
        p.b(resin,(28,3.84,-8),(6.8,5.49,7),1.94)
        p.d(band,(-26.77,4,-16),3.4,6.77,Z,n=(16,8,4))
        for i in range(2):
            p.d("Alloy.Pitted",(-30+i*.41,10.63,-5.8+i*6.1),2.16,1.2,n=(18,10,4))
            p.d("Alloy.Woven",(-30+i*.41,11.09,-5.8+i*6.1),1.69,.71,n=(17,9,4))
        p.slab("Metal.Grey",(-27,10.42,8),(5,1.42,7.54),2.2)
        p.b("Rubber.Case",(-24.7,5.27,26),(12.11,10.88,2.15),4)
        p.d("Alloy.File",(-23,5.4,31),1.15,10.51,X,n=(16,7,4))
        if p.near:
            for j in range(4):
                p.slab(INK,(-27,11.104,5.49+1.58*j),(3.12,.36,.47),.23)
            rubs(p,(27,8.14,9),(7,2),band,Y,42,6)
            imprint(p,(-24.62,10.62,21),"R",3.46,"Paint.Cream")

def p_a914f015(p):  # Taxi rear-view mirror with manual dimmer tab, corroded silvering and swivel shoe
    p.hero=(26,18)
    p.focus((-36,29,24),161,-19,13)
    shell="Rubber.Case"
    edge="Resin.Polish"
    metal="Alloy.OldNickel"
    body=p.hull(shell,[(-19,183,39,17,0,51),(-14,222,54,22,0,49),
        (-6,246,68,19,0,48),(2,251,72,17,0,47),(13,249,69,14,0,47),
        (16,245,66,14,0,47)],Z,steps=(12,4,1),bands={3:edge,4:edge})
    mottled(body,lambda x,y,z:.52+.35*cos(x*.056+z*.023),(.39,.37,.34))
    p.b("Glass.Silvered",(0,47,15.92),(233,56.3,5.7),11,1.42,steps=(14,5,1))
    p.slab("Resin.Moulded",(0,3.76,12),(37,7.52,36),7)
    p.b(edge,(0,12,5),(28,17,21),4)
    p.s("Alloy.Blackened",(0,54,-19),(17,17,17),n=(23,10,6),m=(12,7,4))
    p.rod("Metal.Grey",(0,54,-23),(0,85,-90),8.74,n=(26,11,5))
    with p.group((0,85,-90),X,-30):
        p.b("Alloy.Pitted",(0,85,-90),(52,42,19),7)
        p.b("Rubber.Soot",(0,85,-102),(54,46,7),8)
        p.bolts(0,85,-80.5,37,28,3.2,"Alloy.Tin")
    if p.hi:
        p.border("Resin.Polish",(0,47,16.82),237,60.6,12.8,2.98,
                 n=(10,5,4),steps=(13,4,1))
        p.d("Metal.Grey",(0,54,-20),22,6,Z,n=(34,13,6))
        if p.near:
            for j in range(6):
                p.b("Resin.Polish",(-12.5+5*j,4,30),(2.3,5,1.37),.63,steps=2)
            for j in range(17):
                x=-99+j*3.13
                p.s("Alloy.Foxed",(x,20.4+.77*cos(j*3),18.81),(2.16,.82+1.1*cos(j*.52)**2,.32),
                  n=10,m=5,warp=.053)
            rubs(p,(73,68,18.766),(54,2),metal,Z,4,6)
            for x in (-76,76):
                p.b("Metal.Dull",(x,49,-17),(37,17,8),5)
                p.screw((x,49,-21),4,BACK,"Alloy.Tin")


def p_29be2081(p):  # Water pail, tapered individual staves, riveted hoops and hand-forged bail
    p.hero=(27,24)
    p.focus((124,314,47),305,-33,27)
    wood="Timber.Salt"
    metal="Alloy.Pitted"
    band="Alloy.Blackened"
    p.d("Timber.Beam",(0,14,0),143,28,n=(46,20,8))
    if p.hi:
        for j in range(16):
            height=342+4.6*sin(2.65*j)
            k=p.q(4,1,1)
            def ring(y,r,t):
                def pt(i,rad):
                    a=TAU*(j+(i/k-.5)*.987)/16
                    return rad*sin(a),y,rad*cos(a)
                return [pt(i,r) for i in range(k+1)]+[pt(i,r-t) for i in reversed(range(k+1))]
            stave=seal_ends(p.loft(["Timber.Plank",OAK,"Timber.Handle",wood][j%4],
                  [ring(5,147,18),ring(31,150,20),ring(height-6,182,23),
                  ring(height,179,18)] if p.near else [ring(7,147,20),ring(height,183,22)],crease=38))
            long_grain(stave)
            mottled(stave,lambda x,y,z:.78-y/443+.21*sin(x*.28+z*.17),(.32,.37,.26))
        p.l("Glass.Bottle",O,[(130,22),(135,69),(148,210)],n=(52,22,6))
    else:
        p.l(wood,O,[(147,4),(183,343),(159,343),(145,23)],n=12,loop=True)
    for h,r in ((54,155),(287,180)):
        p.l(band,O,[(r-4,h-16),(r+1,h-16),(r+4,h+16),(r,h+16)],n=(47,19,7),
            loop=True,bands={1:metal})
        if p.near:
            for i in range(10):
                x,z=radial(i,10,r+2,.13)
                p.d("Alloy.Foxed",(x,h,z),6.45,9,unit((x,0,z)),n=9)
    for s in SIGNS:
        p.d(metal,(s*177,290,0),27,54,X,n=(23,11,5))
        if p.hi:
            p.d("Oxide.Crust",(s*199,290,0),17,32,X,n=(14,7,5))
            p.b(metal,(s*178,308,0),(19,91,48),9)
    span=p.q(48,21,9)
    p.wire(band,[(-197,290,0)]+
           [(-197*cos(i*pi/span),392+169*sin(i*pi/span),0) for i in range(span+1)]
           +[(197,290,0)],9,n=(13,7,4))
    p.d("Timber.Handle",(0,557,0),18,148,X,n=(22,11,4))
    if p.near:
        for s in SIGNS:
            p.d("Alloy.Foxed",(s*66,557,0),19,9,X,n=13)
        for i in range(4):
            p.t("Wax.Thread",(-26+i*9,557,0),18,1.7,X,n=16,m=5)

def p_f157028c(p):  # Dressmaker's shears, asymmetric japanned grips, burnished hollow-ground edges and slotted pivot
    p.hero=(-14,50)
    p.focus((-7,11,0),136,10,42)
    steel="Alloy.OldNickel"
    black="Alloy.Blackened"
    for s in SIGNS:
        y=7.4+s*2.39
        with p.group((0,y,0),Y,s*8.8):
            with p.group((0,y,0),X,180 if s>0 else 0):
                stations=[(-28,6.62,2.38,-1.5),(-11,9.4,2.4,-1.4),(1,11.5,2.51,.87),
                      (13,11.28,2.43,3.3),(34,10.23,2.31,4.17),(92,7.18,2.04,6.36),
                      (139,4.17,1.61,7.27),(156,2.5,1.22,7.11),(167,.61,.51,6.52)]
                if p.far:stations=stations[::2]
                blade(p,0,y,0,stations,steel,"Metal.Chrome")
            x,z=(-77,16) if s>0 else (-63,-15)
            w,r=(39,18) if s>0 else (20,17)
            p.curve(black,[(-19,y,0),(-33,y,.13*z),(-34,y,.84*z), (x+w-7,y,z)],
                    (4.93,4.74),n=(14,7,4),k=(19,8,4))
            hoop=p.t(black,(x,y,z),r,(5.3,4.94),n=(52,23,11),m=(12,7,4))
            hoop.transform(lambda a,b,c:(x+(a-x)*(w/r-.19*(c-z)/r),b,c))
            mottled(hoop,lambda a,b,c:.6+.4*sin(.1*a+.3*c),(.32,.39,.39))
            if p.hi:
                p.d("Alloy.Foxed",(-21,y,0),6.54,6.16,n=(17,9,4))
                if p.near:
                    with top_print(p,hoop):
                        for i in range(4):
                            p.skin("Alloy.File",lambda a,b:(x-9+10*a,.015,z+(14+i*.72+1.1*a+.25*b)*s),
                                   3,7,.14)
            if p.near and s>0:
                p.d("Metal.Grey",(0,y,0),9.36,5.22,n=36)
    p.d("Alloy.Pitted",(0,7.58,0),6.86,15.16,n=(32,14,6))
    if p.far:p.d(steel,(0,15.39,0),7.93,2.12,n=5)
    if p.hi:
        p.d("Alloy.Tin",(0,14.32,0),8.34,3.52,n=(37,13,6))
        p.t("Steel.Blue",(0,16.07,0),6.59,.47,n=(38,14,6),m=(6,4,3))
        p.slab("Metal.BlackOxide",(0,16.16,0),(11.35,.63,1.55),.47,roll=21)
        if p.near:
            for j in range(4):
                p.d("Oxide.Crust",(-4+2*j,16.19,3.9),.53,.46,n=7,bevel=0)

def p_eb2c8093(p):  # Maple bowling pin, maple foot socket and ball-struck lower belly
    p.hero=(29,12)
    p.focus((4,192,33),204,-22,14)
    ivory="Paint.Cream"
    stripe="Paint.Garnet"
    nodes=[(26,0),(28.4,2.3),(29,6.2),(32,14),(39,28.3),(47,45),(54,67),(58.3,90),
           (60.5,113),(59.5,132),(56,151),(51,171),(42,193),(34,212),(28,232),
           (25.3,247),(24.45,264),(25.2,278),(28,293),(31.02,305),(32.15,319),
           (31.94,332),(30,345),(26,357),(21,365),(15,370),(8,373),(2,374.5)]
    path=loft_spline(nodes,2) if p.near else nodes if p.mid else nodes[::2]+[nodes[-1]]
    def band(y):
        if y<7:return "Timber.Maple"
        if 213<y<231 or 238<y<256:return stripe
        return ivory
    pin=p.l(ivory,O,path,n=(67,31,12),bands={i:band((a[1]+b[1])*.5)
            for i,(a,b) in enumerate(zip(path,path[1:]))})
    mottled(pin,lambda x,y,z:.55*max(0,1-y/114)+max(0,1-abs(y-111)/45)*(.46+.27*sin(.11*x+.037*z)),
                    (.57,.49,.39))
    if p.hi:
        if p.near:
            p.r("Alloy.Pitted",(0,.37,0),23,16,.96,n=33)
            p.d("Timber.Turned",(0,.27,0),13,.89,n=24)
            def r(y):
                for (a,b),(c,d) in zip(path,path[1:]):
                    if b<=y<=d:return a+(c-a)*(y-b)/(d-b)
            for j in range(31):
                y=[71,117,135,161,218,248][j%6]+7*cos(j*5.4)
                a=.91*(j//3)+.09*sin(j*5.81)
                def scuff(u,v):
                    h=y+(v-.5)*(.7+(1.4+1.42*sin(j)+.75*cos(j*17))*sin(pi*u)**2)+u*7*cos(j*.65)
                    angle=a+(.26+.18*cos(1.31*j))*u
                    return (r(h)*sin(angle),h,r(h)*cos(angle))
                p.skin(["Timber.Scrape","Oxide.Wash","Alloy.Pitted","Stone.Ash"][j%4],
                      scuff,4,7,.62)

def p_ea5055a0(p):  # Canvas railway trunk lying on its side, two creased leather belts, buckles and a claim tag
    p.hero=(25,28)
    p.focus((172,169,144),368,-22,31)
    leather="Hide.Oxblood"
    strap="Hide.Tobacco"
    shell="Cloth.Warp"
    metal="Alloy.Foxed"
    p.pads((0,7.95,0),(517,318),28,11,"Hide.Black")
    for y,h in ((87,154),(200.78,74)):
        body=p.slab(shell,(0,y,0),(698,h,439),58,15,steps=(6,3,1))
        mottled(body,lambda x,y,z:.24+.58*(abs(x)/351)**5+.23*sin(x*.09+z*.16),(.41,.32,.26))
    p.slab(leather,(0,163,0),(702,24,443),54)
    for s in SIGNS:
        x=203*s
        path=[]
        for u,t in [(0,-1),(1,-1),(1,1),(0,1)]:
            path.append([(x+(u-.5)*48,124+v*(1+t*.018),w*(1+t*.014))
                    for v,w in rounded_rect(225,441,19,p.q(8,3,0))])
        closed_loft(p,strap,path,crease=45)
        if p.hi:
            p.border("Alloy.Pitted",(x,239,116),61,54,10,5,Y,
                     n=(8,4,3),steps=(4,2,1))
            p.slab(strap,(x,242,58),(44,8,176),16)
            p.d(metal,(x,246,113),5.5,65,X,n=(13,7,4))
            p.d(metal,(x,246,126),3.31,31,Z,n=(12,6,3))
            p.b(leather,(x,103,222),(54,26,13),6)
            for t in SIGNS:
                with p.group((291*s,129,162*t),Y,s*t*16):
                    p.b(leather,(305*s,124,169*t),(86,212,98),25,21,steps=(3,1,0))
            p.b(metal,(s*118,158,221),(61,76,17),11)
            p.b("Alloy.OldNickel",(s*118,165,232),(39,52,9),9)
            p.bolts(s*118,158,229.5,43,53,4.8,IRON)
            p.b(INK,(s*118,163,237),(9,16,3),4)
            p.b("Metal.Grey",(s*68,98,221),(58,47,24),7)
            if p.near:
                for i in range(5):
                    p.d("Hide.Charred",(x,246.2,-8+22*i),5,1.3,n=11)
                for dx in (-17,17):
                    binding(p,lambda t:(x+dx,246,140-156*t),"Wax.Thread",1.02,7)
    if p.far:p.slab(strap,(203,243,64),(45,21,161),6)
    p.curve(LEATHER,[(-76,99,219),(-119,95,321),(102,95,316),(76,99,219)],
            16,k=(28,12,5),n=(14,7,4))
    if p.hi:
        p.border("Hide.Lining",(0,228,0),679,426,57,7,Y,n=(6,4,3),steps=(4,3,1))
        with p.group((6,238,-7),Y,14):
            p.slab("Paper.Tide",(6,238,-7),(151,3.3,93),8)
            p.slab("Paper.Ruby",(6,239.7,-36),(148,1.4,13),1)
            imprint(p,(7,239.68,1),"B 035",21,INK)
            grommet(p,(-57,240,0),8,Y)
        if p.near:
            p.curve("Wax.Thread",[(-54,241,17),(-156,245,104),(-112,240,47),(-194,240,78)],
                     2.44,n=7,k=22)
            p.d("Hide.Nap",(-4.7,95.9,292),17.7,61,X,n=18)

def p_a8b528d2(p):  # Two-spool portable sound recorder with unequal tape packs, capstan path and analogue level meter
    p.hero=(26,22)
    p.focus((-81,174,86),273,18,21)
    case="Hide.Porter"
    reel="Alloy.OldNickel"
    for s in SIGNS:
        p.b(BOOT,(s*122,12,-9),(76,24,108),9)
    p.b(case,(0,169,-15),(432,312,146),27,11)
    p.b("Metal.Dull",(0,170,58),(411,295,29),18)
    p.b("Paint.Havana",(0,65,73),(407,83,25),13)
    for s in SIGNS:
        x,y=s*106,208
        radius=68 if s<0 else 40
        p.d("Hide.Charred",(x,y,89),radius,29,Z,n=(32,15,5),bevel=0)
        p.d("Alloy.Pitted",(x,y,76),88,9,Z,n=(32,15,5),bevel=0)
        p.r(reel,(x,y,104),91,76,6,Z,n=(38,18,7),bevel=0)
        p.d("Metal.Stained",(x,y,104),31,11,Z,n=(22,11,4))
        for i in range(3):
            with p.group((x,y,104),Z,120*i+s*21):
                p.b(reel,(x,y+52,104),(31,61,5.91),9,steps=(2,1,0))
        if p.hi:
            p.d("Alloy.Blackened",(x,y,112),17,12,Z,n=(21,10,4))
            p.b("Alloy.OldNickel",(x,y,118),(10,26,7),3,roll=-28)
            p.d("Alloy.Pitted",(s*136,124,91),12,37,Z,n=(18,8,4))
            p.d("Alloy.File",(s*119,143,91),8,37,Z,n=(16,7,4))
            if p.near:
                for r in [28,53]:
                    if r<radius:p.t(BOOT,(x,y,103.4),r,.62,Z,n=26,m=4)
            p.b("Alloy.Pitted",(s*81,335,-13),(32,42,36),6)
    p.b("Resin.Moulded",(0,123,88),(143,45,38),9)
    p.b("Alloy.Foxed",(0,332,-11),(183,36,24),9)
    p.b("Hide.Tobacco",(0,350,-13),(158,25,34),11)
    if p.far:
        p.b("Metal.Grey",(0,132,-85),(251,112,17),6)
        p.d("Alloy.Blackened",(106,208,113),18,19,Z,n=4)
    if p.hi:
        for i in range(6):
            p.b("Paint.Cream" if i!=1 else "Paint.Garnet",(-97+i*31,64,95),
                      (23,37 if i!=3 else 25,31 if i!=3 else 22),5,steps=(2,1,0))
        for s in SIGNS:
            p.d("Alloy.Pitted",(s*158,64,94),29,22,Z,n=(21,9,4))
            p.d("Resin.Moulded",(s*158,64,109),22,15,Z,n=(23,9,4))
            p.b("Alloy.Tin",(s*158,69,116),(6,24,3),2,roll=23)
        p.b("Paper.Tide",(97,63,88),(43,34,11),7)
        p.b(INK,(97,62,93.6),(2,24,2),.6,roll=33)
        p.b("Alloy.Pitted",(0,124,106),(113,24,9),6)
        p.b("Rubber.Case",(0,132,-89),(279,128,13),12)
        p.bolts(0,132,-95.5,253,108,6,IRON,BACK)
        if p.near:
            imprint(p,(0,124,110.64),"STEREO",14,INK,Z,0)
            p.bolts(0,213,72.5,383,171,6.4,IRON)
            p.wire("Hide.Black",round_bends([(-172,208,92),(-151,108,92),(-87,104,92),
                        (73,107,92),(145,114,92),(145,213,92)],13,4),2.31,n=7)

def p_cc061d61(p):  # Hand-forged nail with a crooked shank, upset square head and a rasped point
    p.hero=(17,38)
    p.focus((23,14,25),118,-18,32)
    rust="Oxide.Crust"
    steel="Alloy.Blackened"
    head=p.hull(steel,[(-101,24,26,9,0,17),(-100,32,33,8,0,17),
           (-98,36,34,6,0,17),(-94,34,33,7,0,17),(-91,27,27,6,0,18),
           (-88,18,18,5,1,18)],X,steps=(8,3,1),bands={0:"Alloy.Pitted",2:rust,4:rust})
    head.transform(lambda x,y,z:(x+.62*sin(z*.33+y*.11),max(0,y+.64*sin(z*.51+x*.32)-1),z+1.3*cos(x*.7+y*.23)))
    path=[(-93,17,17,4,0,17),(-81,14,14,2,0,17),(-55,13.45,13,1.6,-1,13),
          (-26,12.5,12,1.4,-.3,9.7),(-8,11,11,1.6,2,8.5),(3,11,10,1.6,6,7.5),
          (11,10.7,9,1.5,12,7),(19,9.7,8.2,1.3,21,6.5),(33,9.42,7.8,1.5,43,6.2),
          (53,7.7,6,1.1,67,6.1),(64,4.3,4,.64,79,6.2),(73,.73,.85,.2,88,6.4)]
    path=loft_spline(path,4) if p.near else path if p.mid else path[::2]+[path[-1]]
    shaft=p.hull("Alloy.Pitted",path,X,steps=(7,3,0),bands={i:("Alloy.File" if i>len(path)-7
          else "Alloy.Pitted" if i<len(path)*.71 else steel) for i in range(len(path)-1)})
    shaft.transform(lambda x,y,z:(x,y+.14*cos(x*.4+z*.53),z+.32*cos(.17*x+.11*y)))
    mottled(shaft,lambda x,y,z:.42+.21*sin(x*.32+.161*z)+.28*cos(.07*x-.45*y),(.49,.26,.11))
    if p.near:
        with top_print(p,shaft):
            for i in range(9):
                x=-66+5*i
                p.skin("Oxide.Crust",lambda u,v:(x+(5+2*sin(i))*u+v,.044,-3+i*.26+sin(i*3.85)+v*(2+sin(u*5)*.6)),4,6,.18)
        for i in range(6):
            p.s("Oxide.Wash",(-88+i*.39,19+2*sin(i),7.9),(.81,1.6,1.44),
                   n=11,m=5,warp=.061)

def p_55615a49(p):  # Film loupe on a perforated, partly exposed strip with an empty frame
    p.hero=(31,33)
    p.focus((-4,38,0),71,-27,36)
    metal="Alloy.Blackened"
    case="Rubber.Case"
    if p.hi:
        def stock(u,v):
            x=155*u-78
            if p.near:v=[0,.053,.08,.122,.36,.67,.878,.92,.947,1][round(v*9)]
            return x,.52+4*max(0,(abs(x)-44)/34)**2+.42*(v-.5)**2,35*(v-.5)
        h=p.q(31,13,6)
        holes=[(i*3+1,i*3+3,a,a+2) for i in range(h) for a in (1,6)]
        if p.near:
            pierced(p,"Hide.Charred",stock,10,3*h+2,holes,.78,edge="Paper.Cut")
        else:
            p.skin("Hide.Charred",stock,5,19,.8)
        for x in (-56,52):
            p.skin("Glass.Smoke",lambda u,v:(x+31*(u-.5),.97+4*max(0,(abs(x+31*(u-.5))-44)/34)**2,
                    23*(v-.5)),(5,3,2),(13,7,2),.37)
        if p.near:
            p.b("Alloy.Pitted",(-2,1,0),(14,.76,24),.25)
    else:p.slab("Hide.Charred",(0,.52,0),(155,1.04,35),2)
    p.l("Crystal.Optical",O,[(25,0),(27,0),(27,3.4),(24.1,27),(20.3,28),(20.1,25),
           (23,3.1)] if p.hi else [(26,0),(27,3.5),(24,28),(20,28),(22,0)],n=(46,23,9),loop=True)
    p.r(metal,(0,28,0),25,17,8,n=(39,16,7),bevel=0)
    p.r(case,(0,39,0),24,18,16,n=(39,16,7),bevel=0)
    p.r("Alloy.OldNickel",(0,47,0),23,17,3,n=(39,16,7),bevel=0)
    p.l("Crystal.Flint",O,[(6,36),(15,37),(18.7,39),(18.9,41),(16,43),(11,44.6),(4,45.1)]
                  if p.hi else [(18,38),(19,42),(6,45)],n=(47,20,7))
    if p.hi:
        p.t("Alloy.File",(0,34.5,0),24,.91,n=(41,19,6),m=(7,4,3))
        p.r("Resin.Moulded",(0,46,0),23,16.53,2.7,n=(32,14,5),bevel=0)
        if p.near:
            for i in range(46):
                x,z=radial(i,46,24)
                p.d(metal,(x,39.6,z),.69,8.1,n=7,bevel=0)
            with p.group(O,Y,-8):
                p.b("Rubber.Soot",(0,28,24.3),(19,8.6,2.3),1)
                imprint(p,(0,28,25.44),"8X",5.39,"Paint.Cream",Z,0)

def p_bb1cb7ed(p):  # Loaded bar with stepped cast plates, split collars, worn knurling and stamped outer weights
    p.hero=(39,19)
    p.focus((789,267,43),692,61,23)
    steel="Alloy.OldNickel"
    cast="Steel.Cast"
    p.d(steel,(0,222,0),16,2110,X,n=(29,12,5))
    for s in SIGNS:
        axis=(s,0,0)
        p.d("Alloy.File",(s*886,222,0),27,391,X,n=(21,9,4))
        p.d("Alloy.Pitted",(s*683,222,0),62,62,X,n=(23,11,4))
        for i,r in enumerate((225,225,186)):
            if p.far and i==1:continue
            x=(748+i*68)*s
            depth=65
            if p.far and not i:
                x=782*s
                depth=134
            if p.near:
                profile=[(39,-31),(r-8,-31),(r-2,-29),(r,-25),(r,27),(r-4,32),
                      (r-17,32),(r-21,26),(r-24,19),(79,19),(73,24),(72,32),(31,32),(26,26),(26,-25)]
            elif p.mid:profile=[(26,-31),(r,-31),(r,31),(r-21,31),(r-21,21),(68,21),(68,31),(26,31)]
            else:profile=[(26,-depth/2),(r,-depth/2),(r,depth/2),(26,depth/2)]
            plate=p.l("Alloy.Blackened" if i==2 else cast,(x,222,0),profile,axis,
                    n=(35,16,8),loop=True,start=p.q(0,pi/16,pi/8),
                    bands={2:"Alloy.Pitted",5:"Alloy.Pitted",12:"Alloy.Bare"})
            plate.transform(lambda x,y,z:(x,max(0,y) if p.near else (0 if y<15 else 447 if y>426 else y),z*p.q(1,1.017,1.079)))
            mottled(plate,lambda a,y,z:.44+.39*cos(.046*z+.3*i)+.12*sin(y*.22),(.38,.34,.26))
        p.d("Alloy.Foxed",(949*s,222,0),54,63,X,n=(21,10,4))
        if p.hi:
            p.d("Alloy.File",(362*s,222,0),17.4,388,X,n=(19,9,4))
            with p.group((950*s,222,0),X,54):
                p.d("Alloy.Zinc",(950*s,298,0),14,66,Y,n=(15,7,4))
                p.d("Alloy.Pitted",(950*s,321,0),13,113,Z,n=(13,7,4))
            if p.near:
                for i in range(3):
                    p.d("Alloy.Blackened",(s*(420+54*i),222,0),17.64,6,X,n=15,bevel=0)
                imprint(p,(s*903.1,331,0),"10 KG",34,"Alloy.File",axis,0,.17)
                imprint(p,(s*903.1,115,0),"10",48,"Metal.Stained",axis,180,.16)
                p.d(IRON,(s*1079,222,0),22,7,X,n=6)

def p_b4d4dec9(p):  # Whale flukes over the end of a travelling exhibit's timber truck bed
    p.hero=(22,38)
    p.focus((312,589,78),1693,31,37)
    skin="Skin.Cetacean"
    ventral="Skin.Fleck"
    for x in (-761,761):
        p.b("Alloy.Pitted",(x,113,-146),(207,226,2116),27)
    p.b("Alloy.Blackened",(0,195,-119),(2368,149,2117),38)
    for i in range(p.q(9,9,2)):
        w=2293/p.q(9,9,2)
        p.slab(["Timber.Plank","Timber.Salt","Timber.Beam"][i%3],
               (-1146.5+w*(i+.5),293,-120),(w-4,74,2101),9,steps=(2,0,0))
    # Each transverse station is an asymmetric hydrofoil. The central notch
    # separates two broad swept lobes with curled tips and a fine trailing edge.
    stations=[(0,33,459,555,157),(89,94,538,549,155),
       (236,131,602,533,151),(438,231,562,507,144),(702,392,479,466,132),
       (935,553,419,443,115),(1184,701,339,445,92),(1392,838,241,522,66),
       (1561,962,141,638,36),(1658,1049,56,733,20),(1693,1108,7,759,7)]
    if p.far:stations=stations[::2]
    rows=[(-x,z+19*sin(x*.01),chord,y+x*.043,t) for x,z,chord,y,t in reversed(stations[1:])]+stations
    rings=[]
    m=p.q(27,16,6)
    for x,z,chord,y,t in loft_spline(rows,p.q(4,2,1)):
        def pt(a):
            k=cos(a)
            taper=1-.42*k
            v=sin(a)
            return (x,y+v*t*taper+.13*t*k+4*cos(x*.014+v)*min(1,t/57),z+chord*k+13*sin(x*.026)*max(0,k)*min(1,t/57))
        rings.append([pt(i*TAU/m) for i in range(m)])
    fluke=p.loft(skin,rings,crease=72)
    for i,f in enumerate(fluke.faces[:-2]):
        if i%m>=m*.53:f.mat=ventral
    mottled(fluke,lambda x,y,z:.39+.31*sin(x*.013+z*.017)+.18*sin(x*.041+z*.003)+.33*sin(x*.023+z*.036),(.26,.31,.35))
    stem=p.hull(skin,[(-1199,701,675,318,0,649),(-935,673,638,305,1,643),
              (-641,562,494,238,3,562),(-389,493,421,199,0,534),(-93,616,314,146,0,514),
              (217,813,214,104,0,504)] if p.hi else
              [(-1193,692,674,304,0,649),(-448,501,412,166,0,534),(179,722,201,85,0,515)],
              Z,steps=(10,4,1))
    mottled(stem,lambda x,y,z:.27+.28*cos(z*.016+x*.022),(.43,.43,.41))
    if p.hi:
        for s in SIGNS:
            p.b("Alloy.Pipe",(s*1187,304,-126),(78,161,2189),17)
            p.b("Paint.Garnet",(s*994,176,948),(211,86,48),23)
            p.b("Alloy.Foxed",(s*1156,296,-771),(129,234,153),21)
        ribbon(p,[(-1162,372,-760),(-503,712,-799),(-346,946,-739),(0,887,-734),
                  (331,929,-707),(681,661,-763),(1162,354,-775)],
             117,19,"Cloth.Jute",k=(25,13,4))
        if p.near:
            with top_print(p,fluke):
                for i in range(15):
                    x=515+81*sin(i*2.62)+i*24
                    p.skin(ventral,lambda u,v:(x+u*(28+17*sin(i)),.62,177+21*i+
                            (v-.5)*(.86+13*sin(pi*u)**.52)+11*u),3,7,2.84)
            for x in (-1076,-849,-445,445,849,1076):
                p.screw((x,206,939),31,Z,"Alloy.Pitted")
