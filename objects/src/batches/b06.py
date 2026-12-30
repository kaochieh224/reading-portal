"""Power, work and privilege. Millimetres at the workbench."""
from tailoring import *



def p_ee077406(p):  # Adjustable eye speculum on a folded instrument cloth
    p.hero=(17,52)
    p.focus((22,9,1),42,24,47)
    mat="Alloy.OldNickel"
    p.slab("Cloth.Night",(0,1.6,0),(86,3.2,48),3.8)
    if p.hi:
        p.skin("Cloth.Indigo",lambda u,v: (85*u-42.4,3.26+.43*sin(v*11+.3)*cos(5*u),46.6*v-23),
               (17,7,3),(21,9,3),.7)
        for s in SIGNS:
            p.curve("Cloth.Binding",[(-42,3,21*s),(-19,3.6,22*s),(6,3.6,20*s),(41,3,21*s)],.59,n=(7,4,3),k=(14,6,3))
    # Twin sliding arms with two cupped, open blades.
    with p.group(O,Y,-9):
        p.d(GUN,(-27,4.6,0),5.2,3.5,n=(40,17,6))
        for s in SIGNS:
            profile=[(-30,5.1+s*.85,0),(-21,5.1+s*.85,2*s),(-13,5,8.8*s),
                     (2,4.9,10*s),(10,5,10*s),(16,8,10.5*s),(21,11,10*s)]
            p.wire(mat,round_bends(profile,2,p.q(4,2,1)),1.31,n=(12,6,3))
            def flap(u,v):
                a=v*3.16-.88
                return (17+14*u,10.4+2.9*sin(a)+1.1*(2*u-1)**2,s*(8.8+3.1*cos(a)-1.55*(u-.5)**2))
            p.skin("Alloy.File",flap,(17,9,4),(12,5,3),.62)
            if p.hi:
                for j in (0,1):
                    p.wire(mat,[flap(i/12,j) for i in range(13)],.49,n=(7,4,3))
                p.d("Alloy.Tin",(-7,5.2,9.25*s),2.14,4.2,Z,n=(18,9,4))
        p.d("Metal.Dull",(-7,5.2,0),.89,31,Z,n=(18,8,4))
        if p.hi:
            for z in (-14,14):
                p.d("Rubber.Charcoal",(-7,5.2,z),3.8,3.2,Z,n=(26,11,4))
                p.d(mat,(-7,5.2,z),3.43,3.69,Z,n=(26,11,4))
                if p.near:
                    for j in range(19):
                        x,y=radial(j,19,3.72)
                        p.d("Alloy.Pitted",(x-7,y+5.2,z),.32,2.85,Z,n=6,bevel=0)
            p.d(mat,(-27,6.48,0),3.25,2.45,n=(32,12,5))
            p.screw((-27,7.71,0),2.48,Y,"Alloy.Blackened")
            if p.near:
                p.wire("Alloy.Blackened",[(-7+cos(t*.73)*.91,5.2+sin(t*.73)*.91,-6+t*.083)
                    for t in range(146)],.143,n=5)



def p_0e6fd49d(p):  # Slipped razor between two layers of a torn linen handkerchief
    p.hero=(22,54)
    p.focus((12,3,1),44,-8,53)
    p.slab("Cloth.Duck",(-3,.8,0),(58,1.6,39),2.2)
    def under(u,v):
        return (-31+55*u+.88*sin(9*v),1.85+.44*sin(v*15+u*3)*(1-u)**1.4+.19*sin(7*u),
                -18.6+37*v+.5*cos(8*u+v))
    if p.hi:
        p.skin(LINEN,under,(21,9,4),(28,11,3),.87,edge="Cloth.Flax")
        for v in (.052,.943):
            p.wire("Cloth.Khaki",[under(i/27,v) for i in range(28)],.51,n=(6,4,3))
    with p.group((9,2,0),Y,-7):
        m="Alloy.File"
        if p.hi:
            def face(u,v):
                return (9+(u-.5)*(42-4.2*abs(sin(v*pi*3))**.6),2.377,21.5*(v-.5))
            if p.near:
                pierced(p,m,face,19,41,[(5,11,7,11),(14,26,6,12),(29,35,7,11)],.44,"Alloy.Bare")
            else:pierced(p,m,face,11,21,[(3,5,4,6),(7,13,3,7),(15,17,4,6)],.44)
            for s in SIGNS:
                p.hull("Metal.Chrome",[(10.51,41.92,.41,.08,9,2.38),(11.2,41.72,.31,.08,9,2.38),
                       (11.51,41.65,.12,.04,9,2.37)],Z,steps=(2,1,0)).transform(lambda x,y,z:(x,y,z*s))
            if p.near:
                imprint(p,(14,2.594,6.94),"INOX",3.47,INK)
                for i in range(5):
                    p.slab("Alloy.Blackened",(11+2*i,2.589,-7.16),(.81,.09,1.7),.14)
        else:p.slab(m,(9,1.86,0),(42,.61,23),2)
    def fold(u,v):
        return (-30.1+u*(33-9*v+4*sin(4.8*v)),(2.17 if p.hi else 1.68+.45*u)+1.1*u+.82*sin(12*u+3*v)**2+
                .53*cos(14*v+u)+1.72*u**6*sin(7*v)**2,-17.5+35*v-1.2*cos(8*u+v))
    p.skin("Cloth.Olive",fold,(25,12,5),(23,10,4),1.22,edge="Cloth.Duck")
    if p.hi:
        for u in (.1,.92):
            p.wire("Cloth.Binding",[fold(u,i/22) for i in range(23)],.69,n=(6,4,3))
        if p.near:
            for j in range(32):
                c=fold(1,j/32)
                p.curve(LINEN,[c,add(c,(.64,.13,.13)),add(c,(1.1,-.54,.42)),
                        add(c,(1.81+.36*sin(j),-.4,.43*sin(j*2)))],.118,n=5,k=4)

def p_eef992a8(p):  # Exposed hoop house at the edge of a field with a strip of split cover
    p.hero=(42,24)
    p.focus((1510,1670,1850),2980,48,16)
    galv="Alloy.Zinc"
    p.hull("Earth.Alluvium",[(0,4360,6200,390),(91,4490,6240,440),(182,4190,6020,409)],
           steps=(5,2,0))
    def rail(t,z,h=0):
        return ((1840+h)*cos(pi*t),1020+(1825+h)*sin(pi*t),z)
    for j in range(p.q(7,7,4)):
        z=-2700+(900 if p.hi else 1800)*j
        n=p.q(24,11,6)
        hoop=p.wire(galv,[(1840,136,z)]+[rail(i/n,z) for i in range(n+1)]+
                    [(-1840,136,z)],p.q(29,33,47),n=(9,5,3))
        mottled(hoop,lambda x,y,z:1-y/1700,(.42,.27,.19))
        if p.near:
            for s in SIGNS:
                p.d("Alloy.Pitted",(1840*s,362,z),44,394,n=9)
    for t in ([.049,.31,.5,.69,.951] if p.hi else [.5]):
        p.rod("Metal.Stained",rail(t,-2743),rail(t,2743),34,n=(11,5,3))
    for s in SIGNS:
        p.b("Timber.Salt",(s*1830,240,0),(112,154,5760),19,steps=(2,0,0))
        if p.hi:
            p.b("Metal.Grey",(s*569,1450,2700),(81,2627,74),8,steps=(2,0,0))
            p.beam("Timber.Drift",(s*1812,270,2701),(559*s,2252,2701),79,78)
            p.screw((s*591,2293,2737),21,Z)
            p.hull("Earth.Humus",[(165,1120,5320,380,874*s,0),(337,876,4930,344,874*s,0)],
                   steps=(6,1,0))
    if p.hi:
        p.b("Timber.Drift",(0,2263,2700),(1340,99,95),6)
        p.b("Timber.Salt",(0,2094,2721),(431,266,74),15)
        p.b("Alloy.Tin",(0,2216,2722),(73,151,37),7)
        imprint(p,(0,2106,2758),"17",152,"Pigment.Print",Z,0)
        if p.near:
            for s in SIGNS:
                for y in [2243,2701]:
                    p.b("Oxide.Crust",(s*569,y,2742),(109,138,19),8)
                    p.screw((s*569,y,2751),21,Z,"Alloy.Foxed")
            for k in range(7):
                p.curve("Rubber.Case",[(881,337,-2260+704*k),(780,358,-2064+704*k),
                    (971,357,-1830+704*k),(881,337,-1556+704*k)],20,n=6,k=6)
    def cover(u,v):
        q=.14+.85*u
        end=-809+440*sin(18*u)+302*sin(32*u)
        z=-2704+(2704+end)*v
        return rail(q,z,32+24*sin(u*51)*v-77*sin((z+2700)*pi/900)**2)
    sheet=p.skin("Cloth.Kapok",cover,(17,8,3),(27,13,6),12,edge="Cloth.Duck")
    mottled(sheet,lambda x,y,z:.7-y/5300+.29*cos(x*.005+z*.003),(.37,.32,.28))

def p_e013761b(p):  # Heavy flywheel with cast spokes, forged restraint and drooping chain
    p.hero=(-25,24)
    p.focus((38,133,119),307,23,13)
    mat="Steel.Cast"
    wheel=(0,255,0)
    n=(56,24,12)
    rim=p.l(mat,wheel,[(201,-28),(208,-33),(250,-33),(255,-25),(255,25),(250,33),
                    (213,33),(206,28)] if p.hi else [(207,-29),(255,-29),(255,29),(207,29)],
             Z,n,loop=True,bands={2:"Alloy.Pitted",3:"Alloy.Tempered",4:RUST})
    rim.transform(lambda x,y,z:(x,max(0,y-.01),z))
    mottled(rim,lambda x,y,z:.81-y/600+.16*sin(x*.1),(.6,.43,.35))
    for i in range(8):
        with p.group(wheel,Z,i*45+22.5):
            p.hull(mat,[(288,61,37,15),(315,45,29,11),(440,27,28,8),(469,37,35,11)]
                    if p.hi else [(284,53,28,7),(469,31,31,7)],steps=(3,1,0))
    p.d("Steel.Rust",wheel,57,113,Z,n=(36,14,6))
    p.d("Alloy.Pitted",(0,255,33),38,191,Z,n=(27,13,5))
    if p.hi:
        p.d("Alloy.Blackened",(0,255,98),45,34,Z,n=(28,12,5))
        p.r("Oxide.Crust",(0,255,119),35,21,13,Z,n=(27,13,5))
        for i in range(8):
            a=TAU*i/8
            x,y=230*sin(a),255+230*cos(a)
            p.d("Alloy.Pitted",(x,y,34),10,8,Z,n=(10,6,4))
        p.t("Alloy.Pitted",(0,255,126),23,7,Z,n=(21,10,4),m=(7,4,3))
        if p.near:
            p.t("Alloy.Pitted",(0,255,32),214,3,Z,n=54,m=6)
            p.d(IRON,(0,255,135),22,22,Z,n=6)
            p.screw((0,255,146),8,Z,mat="Metal.Stained")
        for j in range(7):
            plane=Z if j%2 else X
            pts=ellipse((0,236-34*j,145),(13,22),p.q(17,9,5),plane)
            p.wire("Alloy.Pitted" if j%2 else "Alloy.Foxed",pts,5.5,n=(7,4,3),closed=True)
        for j in range(5):
            plane=Z if j%2==0 else Y
            pts=ellipse((21+j*33,18.6,145),(22,12),p.q(17,9,5),plane)
            p.wire("Alloy.Foxed",pts,5.61,n=(7,4,3),closed=True)
    else:
        p.wire(IRON,[(0,255,119),(0,26,145),(38,19,145),(177,20,145)],15,n=4)
    p.r("Alloy.Blackened",(219,23,145),57,47,46,Y,n=(31,13,6))
    if p.hi:
        p.r("Hide.Charred",(219,22,145),48,43,41,n=(32,12,5))
        p.b("Steel.Blue",(178,26,177),(37,49,29),4)
        p.screw((178,29,191),9,Z)
        p.d("Alloy.Tin",(167,23,158),9,36,Z,n=(11,6,4))

def p_255ec9aa(p):  # Battery-powered cassette stereo, stained cloth grilles and a missing eject key
    p.hero=(25,19)
    p.focus((20,103,68),213,27,19)
    mat="Rubber.Case"
    grey="Metal.Grey"
    p.b(mat,(0,88,0),(439,168,142),46,13,steps=(9,3,0))
    p.b("Paint.Midnight",(0,85,64),(428,154,34),45,9,steps=(9,3,0))
    for x in SIGNS:
        p.slab(GRIP,(146*x,4,0),(77,8,89),12,steps=(3,1,0))
        c=(139*x,86,79)
        p.d("Alloy.Woven",c,58,19,Z,n=(46,19,7))
        if p.hi:
            p.t("Resin.Moulded",c,61,(6,12),Z,n=(47,20,7),m=(8,5,3))
            p.t("Alloy.Tin",(139*x,86,86),56.5,2.9,Z,n=(43,18,6),m=(6,4,3))
            for j in range(4):
                a,b=radial(j,4,65,pi*.25)
                p.screw((x*139+a,86+b,84),3.8,Z)
    handle(p,(0,166,0),303,66,10.4,mat,"Alloy.Blackened")
    p.d("Resin.Polish",(0,232,0),13,174,X,n=(20,8,4))
    p.b("Resin.Moulded",(0,72,82),(132,83,16),9)
    if p.hi:
        p.b(GLASS,(0,76,90),(103,36,3),8)
        for x in SIGNS:
            p.d("Alloy.OldNickel",(x*31,76,91),9,2.9,Z,n=(20,8,4))
            p.d(INK,(x*31,76,92),6,3,Z,n=6,bevel=0)
        p.b("Paper.Return",(-2,48,90),(69,11,1),1.9,roll=-3)
        imprint(p,(-4,47.9,90.53),"MIX",8.7,INK,Z,-3)
        p.b("Resin.Smoke",(0,137,81),(135,24,5),4)
        p.b("Light.Amber",(-24,137,83.5),(2,15,1),.49)
        for j in range(6):
            p.b([RED,BLACK,BLACK,"Alloy.Blackened",BLACK,BLACK][j],(-56+22*j,167,46),
                (18,25 if j!=3 else 13,23),3,steps=(2,1,0))
        p.b("Resin.Moulded",(0,63,-71),(210,69,6),8)
        p.bolts(0,63,-74,188,53,3.44,IRON,BACK)
        p.d("Metal.Stained",(0,175,-52),4,287,X,n=(13,6,4))
        p.d("Resin.Polish",(-144,175,-52),6,19,X,n=(14,6,4))
        for i in SIGNS:p.b(GUN,(121*i,172,-52),(16,19,18),4,steps=(2,0,0))
        if p.near:
            for i in range(29):
                p.b("Dust.Talc",(-58+i*4,136.6,83.5),(.8,9 if i%4 else 14,.28),0,0)
            rubs(p,(5,107,90),(75,6),"Alloy.Pitted",count=6)
            for i in range(9):p.b(RUBBER,(76-19*i,135,-71),(10,23,5),3,steps=(1,0,0))

def p_bd1696fe(p):  # Silver spoon against the lip of a bone china cup
    p.hero=(21,36)
    p.focus((9,73,19),104,-15,39)
    body="China.Bone"
    edge="China.Cobalt"
    saucer=[(31,2),(35,0),(41,0),(43,3),(53,4.2),(68,9),(76,14),
            (81,17),(81,19),(78,20),(72,18),(67,15),(49,9),(33,7),(27,6)]
    p.l(body,O,saucer if p.hi else [(33,0),(44,1),(79,15),(80,20),(49,10),(27,6)],
            n=(57,26,9),bands={0:"Clay.Foot",8:edge,10:edge})
    base=(0,6,0)
    cup=[(15,1.5),(20,0),(24,0),(25,3),(24,6),(28,9),(31,12),(36,19),(40,33),
        (42,54),(44,63),(46,67),(46,68),(45,69),(43,68),(41,62),(39,55),(37,34),
        (34,23),(29,17),(23,12),(13,10)]
    if p.far:cup=[(23,0),(24,6),(35,18),(42,54),(46,68),(41,68),(34,26),(23,12)]
    shell=p.l(body,base,cup,n=(62,28,10),bands={1:"Clay.Foot",3:edge,9:edge,
                   12:"Alloy.Leaf",15:"China.Ochre"})
    mottled(shell,lambda x,y,z: .44-y/156+.1*sin(z*.84),(.58,.45,.34))
    p.curve(body,[(-40,60,0),(-74,80,0),(-78,41,0),(-55,32,0),(-49,30,0),
                   (-42,30,0),(-34,27,0)],(5.76,3.5),n=(13,7,3),k=(16,7,3))
    p.d("Glass.Amber",(0,40,0),38,9,n=(46,16,5))
    if p.hi:
        p.t(edge,(0,57,0),41.9,.89,n=(52,23,6),m=(6,4,3))
        p.t("China.Ochre",(0,44,0),37,1.01,n=(48,20,6),m=(6,4,3))
        if p.near:
            for j in range(21):
                if j in (9,10):continue
                with p.group(O,Y,j*360/21):
                    p.skin(edge,lambda u,v:(u*6.8-3.4,55-v*(8.3-6*abs(2*u-1)),
                          41.415-v*(8.3-6*abs(2*u-1))*.097-.11*(u*2-1)**2),
                          4,6,.64)
            p.t("China.Ochre",(0,6.26,0),26.46,.66,n=46,m=6)
            for j in range(5):
                a,b=radial(j,14,30)
                p.s("China.Ochre",(a,7,b),(2.2,1.05,1.9),n=8,m=4)
    silver="Alloy.Tin"
    with p.group((7,35,0),Z,-42.55):
        p.skin(silver,lambda u,v:(7+11*(2*u-1)*(.13+.87*sin(pi*v)**.7),19+33*v,
                    -4.8*sin(pi*v)*(1-(2*u-1)**2)),(17,8,3),(12,5,3),1.33)
        p.hull(silver,[(48,5,2,1,7,0),(58,4.6,2.9,1.4,7,1.7),(98,7,2,1,7,2.8),
           (130,12,2.4,1,7,2.2),(136,9,2.3,1,7,2.2),(138,3,1.5,.6,7,2.1)],
           steps=(4,1,0))
        if p.near:
            p.curve("Metal.Dull",[(7,59,3),(7,93,3.92),(7,111,4.24),(7,131,3.24)],
                   (.67,.91),k=16,n=7)


def p_fbd4e9b7(p):  # Riveted arena buckler, beaten boss, dished plank backing and a worn hand brace
    p.hero=(34,13)
    p.focus((12,345,53),487,35,15)
    c=(0,341,0)
    n=p.q(68,32,12)
    ring=p.l("Alloy.Foxed",c,[(300,-17),(327,-24),(337,-23),(341,-16),(341,9),
             (336,15),(322,19),(305,19),(301,15)] if p.hi else [(301,-19),(341,-19),(341,16),(301,16)],
             Z,n,loop=True,start=pi/n,bands={2:"Alloy.Pitted",3:"Alloy.File",5:"Oxide.Crust"})
    mottled(ring,lambda x,y,z: .26+(1-y/680)*.67+.25*sin(.086*x+z),(.47,.34,.29))
    p.l("Timber.Beam",c,[(45,27),(149,22),(242,7),(311,-15),
                 (311,15),(241,39),(146,51),(52,56)] if p.hi else
                 [(75,19),(310,-14),(310,15),(78,55)],Z,n,
                 bands={4:"Hide.Oxblood",5:"Hide.Oxblood",6:"Hide.Oxblood"})
    boss=p.l("Alloy.Boiler",c,[(101,46),(129,48),(124,60),(101,63),(93,68),(88,91),
                 (72,122),(49,141),(24,148),(12,149)] if p.hi else
                 [(123,46),(99,69),(73,121),(26,148)],Z,n=(43,21,9))
    mottled(boss,lambda x,y,z:max(0,1-(z-50)/55),(.57,.42,.32))
    p.wire("Hide.Pullup",round_bends([(-98,342,26),(-90,342,-74),(90,342,-74),
                           (98,342,26)],25,p.q(7,3,1)),18,n=(13,7,4))
    if p.hi:
        for j in range(14):
            a,b=radial(j,14,321)
            p.d("Alloy.Pitted",(a,b+341,19),9,10,Z,n=(10,6,4))
            with p.group(c,Z,j*360/14+3):
                p.skin("Timber.Incision",lambda u,v: ((u-.5)*(36-33*v),462+173*v,
                      54.37-16.6*v-23*v*v), (11,5,2),3,2.4)
        if p.near:
            for i in range(10):
                x,y=radial(i,10,111)
                p.s("Alloy.Foxed",(x,y+341,61),(6.7,6.7,6.2),n=11,m=5)
            for s in SIGNS:
                p.d("Alloy.Pitted",(s*84,342,0),26,59,Z,n=17)
                p.b("Alloy.Pitted",(s*90,342,-66),(44,54,43),6)
            for i in range(-4,5):
                p.t("Hide.Oxblood",(i*14,342,-74),17.5,2.7,X,n=16,m=5)
            with surface_print(p,boss,0):
                for j in range(4):
                    p.skin("Alloy.File",lambda u,v:(-38+j*9+42*u,357+8*j+12*u+
                           (v-.5)*(1.6+3*sin(u*3.1)),.05),2,12,1.46)

def p_e32ce12d(p):  # Bamboo short sword, pegged tang, silk crossover bindings and a splinter coming away
    p.hero=(9,52)
    p.focus((-51,26,-2),247,7,48)
    p.slab("Cloth.Night",(0,7,0),(605,14,128),12)
    if p.hi:
        for j in SIGNS:
            p.slab("Cloth.Plum",(0,14,j*52),(592,1,3.5),1)
            p.slab("Cloth.Olive",(0,14,j*57),(576,1.1,1.6),.73)
    for x in [-209,155]:
        p.slab("Cloth.Khaki",(x,25,0),(48,24,72),6)
        p.slab("Cloth.Wool",(x,39,0),(45,9,67),5)
    with p.group((0,38,0),X,90,shift=(0,9,0)):
        center=(0,38,0)
        p.hull("Hide.Nap",[(x,25,h,10,0,39) for x,h in
               [(-272,32),(-260,36),(-195,32),(-131,34),(-100,37)]],X,steps=(6,2,0))
        p.d("Alloy.Pitted",(-106,38,0),32,8,X,n=(51,24,8))
        p.d("Timber.Ebony",(-271,39,0),17,11,X,n=(24,12,5))
        p.hull("Alloy.Foxed",[(-103,23,35,5,0,38),(-85,17,30,4,0,38)],X)
        if p.hi:
            for i in range(9):
                x=-254+16*i
                for s in SIGNS:
                    with p.group((x,39,0),Z,s*23):
                        p.r("Cloth.Coal" if s<0 else "Hide.Black",(x,39,0),19.15,13.75,
                            7.39,X,n=(19,8,4),bevel=0).transform(
                                lambda x,y,z:(x,y,.874*z))
            p.d("Timber.Scrape",(-164,39,.5),4.7,31.3,Z)
            p.t("Alloy.Boiler",(-102,38,0),28,2.43,X,n=(31,13,5),m=(7,4,3))
        rings=[]
        for x,w,h in [(-90,31,38),(-75,31,38),(-13,32,36),(55,31,35.8),
                     (121,30,37),(211,27,40),(247,25,42),(264,19,46),(280,4,53)]:
            a=w/2
            d=4.34 if x<267 else 1.07
            rings.append([(x,h+b,z) for b,z in [(-a,.53),(-a*.19,d),(a*.68,d*.81),
                          (a,d*.58),(a,-d*.58),(a*.68,-d*.81),(-a*.19,-d),(-a,-.53)]])
        p.loft("Timber.Birch",rings,crease=41,bands={6:"Timber.Scrape"})
        if p.hi:
            for x,y in [(36,36),(174,39)]:
                p.hull("Timber.Handle",[(x-2.3,8.63,29,3,0,y),(x,10.7,30,4,0,y),
                       (x+1.9,8.56,29,3,0,y)],X,steps=(2,1,0))
            for s in SIGNS:
                p.curve("Timber.Scrape",[(122,31,3.6*s),(166,32,6*s),(184,29,8*s),
                        (217,31,6.6*s)],(1.3,.47),k=(18,7,4),n=(7,4,3))

def p_3570f1f3(p):  # Hand operated credit imprinter halfway along its rails
    p.hero=(22,44)
    p.focus((-16,54,26),194,-23,41)
    shell="Paint.Havana"
    dark="Resin.Moulded"
    p.slab(GRIP,(0,5,0),(269,10,127),13)
    p.hull(shell,[(6,289,139,13),(10,295,144,12),(19,292,139,9),(29,281,134,8)],
            steps=(5,2,0))
    p.slab("Alloy.Tin",(0,29,0),(258,3.8,111),5)
    for z in (-58,58):
        p.d("Alloy.Pitted",(0,32,z),5.52,278,X,n=(17,8,4))
        if p.hi:
            for s in SIGNS:
                p.slab(dark,(133*s,35,z),(11,19,16),3)
                p.screw((133*s,44.5,z),4,Y)
    if p.hi:
        p.slab("Paint.Garnet",(-24,31.47,2),(86,1.9,54),4)
        p.slab("Paper.Saffron",(-13,32.9,2),(182,1.9,81),2)
    def slip(u,v):
        return (-102+187*u+v*1.8,34.4+9*max(0,u-.63)**2*7.4+.72*sin(12*u+v),82*v-39)
    paper=p.skin("Paper.Return",slip,(7,4,2),(23,10,5),2 if p.hi else 7,edge="Paper.Cut")
    if p.hi:
        with top_print(p,paper,0):
            for k in range(6):
                p.skin("Paper.Teal",lambda u,v:(90*u-21,.12,-26+11*k+.96*v),2,(15,7,4),.51)
            for x in (22,56,68):p.slab("Paper.Teal",(x,.1,2),(1,.5,58),0,0)
            imprint(p,(2,.14,-10),"SALE",10,"Pigment.Print")
            imprint(p,(3,.14,18),"1840",8,"Pigment.Print")
        with top_print(p,paper,0):
            p.skin("Paper.Ruby",lambda u,v:(-100+172*u,.12,-38+v*3.8),2,22,.48)
    x=-53
    p.hull("Paint.Moss",[(30,63,145,11,x,0),(38,64,152,11,x,0),(56,59,152 if p.hi else 160,12,x,0),
           (71,47,146,9,x,0),(74,41,135,7,x,0)],steps=(5,2,0))
    p.slab(dark,(x,74,0),(37,13,107),8)
    if p.hi:
        p.slab("Metal.Dull",(x,81,0),(27,2.5,57),5)
        p.d("Alloy.OldNickel",(x,45,0),10.46,158,Z,n=(26,10,4))
        p.screw((x,45,79),5.9,Z)
        p.screw((x,45,-79),5.9,BACK)
        p.text((x,82.31,0),"PUSH",8,Y,False,roll=90)
        p.bolts(86,31,0,76,82,3.8,"Alloy.Foxed",Y)
        if p.near:
            for z in SIGNS:
                for i in range(5):
                    p.slab("Resin.Polish",(x,80.4,(32+4.3*i)*z),(29,2,2.38),1)
            rubs(p,(117,30.886,8),(10,66),"Alloy.File",Y,count=5)

def p_ecd9b823(p):  # Valve preamp, three glass envelopes and split transformer covers
    p.hero=(26,25)
    p.focus((39,96,61),211,21,18)
    body="Alloy.Blackened"
    satin="Metal.Dull"
    for x in SIGNS:
        p.slab("Rubber.Soot",(x*122,6,0),(39,12,159),9)
        p.b("Timber.Fingerboard",(x*172,44,0),(20,73,227),6)
        p.b("Paint.Asphalt",(x*62,115,-46),(113,86,96),14,6)
    p.b(body,(0,44,0),(328,69,214),12)
    p.b(satin,(0,45,106),(332,67,14),5)
    if p.hi:
        p.slab("Alloy.OldNickel",(0,79,0),(332,4,218),5)
        for x in SIGNS:
            p.slab("Metal.Grey",(x*62,87,-46),(121,10,103),6)
            p.bolts(x*62,158,-46,73,59,3.9,satin,Y)
        for j in range(6):
            x=-127+j*32
            p.r("Alloy.Tin",(x,43,-110),9,5,13,BACK,n=(13,7,4))
            p.d(RED if j%2 else INK,(x,43,-109),5.5,10,Z,n=(12,6,4))
        p.b(GRIP,(102,45,-107),(52,35,11),6)
        p.bolts(0,44,113,303,43,3,"Alloy.Pitted")
        p.b("Light.Amber",(-25,47,113),(7,6,6),2)
        p.text((36,46,113),"PHONO",7,pale=True)
    for s in SIGNS:
        x=s*114
        p.d("Alloy.Tin",(x,44,124),22,28,Z,n=(35,15,6))
        if p.hi:
            p.d(body,(x,44,139),18,3,Z,n=(26,12,4))
            p.ticks((x,44,113),29,21,250,INK,length=.18,thick=.031)
            p.b("Paint.Cream",(x+8*s,54,140.5),(2.1,8.4,.97),.9,roll=-s*35)
    for x in [-80,0,80]:
        c=(x,79,47)
        if p.hi:
            p.d(INK,(x,86,47),28,13,n=(22,11,5))
            p.d("Alloy.Foxed",(x,93,47),22.6,6,n=(20,10,5))
            p.d("Alloy.Pitted",(x,116,47),12.1,47,n=(16,8,5))
            p.d("Light.Amber",(x,140,47),9.5,7,n=(15,8,4))
            if p.near:
                for s in SIGNS:
                    p.d("Alloy.File",(x+s*12,120,52),1.36,55,n=7)
                p.d("Alloy.Tin",(x,145,47),14.32,2.44,n=19)
        glass=[(18,-2),(21,15),(22,23),(22,62),(20,69),(14,73),(6.1,75),
          (2,80),(1.1,77),(3.2,73),(14,70),(18,67),(19,59),(19,23),(15,14)]
        if p.mid:glass=[(18,9),(21,19),(21,65),(15,72),(3,78),(6,73),(17,67),(17,20)]
        if p.far:glass=[(20,-2),(22,59),(18,71),(4,80)]
        p.l("Crystal.Flint",c,glass,n=(24,10,6))


def p_20d4f7ec(p):  # Split fence post on a storm-tossed shingle bank
    p.hero=(29,14)
    p.focus((3,683,34),380,24,18)
    paint="Timber.Salt"
    p.hull("Earth.Alluvium",[(0,409,292,115,-20,0),(49,419,299,128,-20,0),
           (88,353,236,112,-20,0),(121,226,189,75,-14,-3)],steps=(6,2,0))
    with p.group((0,32,0),Z,-4):
        board=p.hull(paint,[(52,145,116,11),(125,152,118,9),(252,147,114,7),
                       (451,154,119,8),(606,149,118,7)],steps=(5,2,0))
        mottled(board,lambda x,y,z:1.58-y/223,(.41,.32,.22))
        board.transform(lambda x,y,z:(x,y+(y/606)**6*(x*.14+18*sin(z*.054+x*.031)),z))
        long_grain(board,560,353)
        # Individual wood fibres end at different heights on both fracture faces.
        k=p.q(12,8,5)
        for i in range(k):
            w=146/k
            x=-73+w*(i+.5)
            y=813 if i==0 else 650+113*(1-i/k)**2+31*sin(i*2.32)
            a=4*sin(i+2)
            p.hull("Timber.Drift" if i%3 else "Timber.Scrape",
                  [(557,w*1.18,113,3,x,0),(y-17,w*1.05,108,2,x+a*.21,2),
                   (y+9,w*.85,68,1,x+a,18*cos(i)),
                   (y+21+(i%4)*9,w*.31,9,.4,x+a,31*cos(i))],steps=(2,1,0))
            long_grain(p.parts[-1],456,312)
        with p.group((0,416,-87),Z,12):
            p.b(paint,(-47,416,-89),(446,103,68),6,steps=(5,1,0))
            if p.hi:
                for x in (-235,139):
                    for y in (397,441):
                        p.d("Oxide.Crust",(x,y,-56),9,6,Z,n=(12,7,4))
                        p.wire("Alloy.Pitted",[(x,y,-55),(x,y,-21),(x-6,y-4,-13),
                                   (x-17,y-12,-9)],3.68,n=(9,5,3))
                        p.d("Alloy.Pitted",(x,y,-124),9,6,Z,n=(12,5,4))
        if p.hi:
            for x,y in [(-31,399),(35,434)]:
                p.d("Alloy.Pitted",(x,y,0),7,136,Z,n=(13,6,4))
                p.d("Oxide.Crust",(x,y,60),13,4,Z,n=(18,7,4))
                p.d("Alloy.Foxed",(x,y,68),11,7,Z,n=(12,6,4))
                p.skin("Oxide.Wash",lambda u,v:(x+11*(u-.5)*(1.1-v)+1.9*sin(7*v),
                        y-106*v,58+1.3*cos(v*1.9)),(10,5,3),3,2.77)
            if p.near:
                for j in range(10):
                    x,y=p.rng.uniform(-53,55),p.rng.uniform(183,591)
                    scar(p,(x,y,58.4),p.rng.uniform(22,72),2.91,"Timber.Scrape",Z,89,3.11)
    if p.hi:
        for j in range(p.q(15,4,2)):
            a,b=radial(j,15,127+j%4*6)
            c=(a-11,78,b*.63)
            p.s(["Stone.Ash","Stone.Shale","Stone.Waterline"][j%3],c,
                (20+(j%4)*7,23+j%5*6,34),n=(13,7,4),m=(7,4,3),warp=.06)
        p.curve("Flora.Bast",[(-229,337,-68),(-211,264,-28),(-181,251,36),
                 (-117,308,84)],4.5,n=(7,4,3),k=(24,9,4))

def p_04a0b2c6(p):  # Balcony telescope on an ash tripod with a slow-motion lever and focus wheel
    p.hero=(26,13)
    p.focus((91,1260,51),702,48,19)
    barrel="Paint.SageMilk"
    for j in range(3):
        with p.group(O,Y,120*j-24):
            foot=(0,21,382)
            top=(0,1065,53)
            p.beam("Timber.Handle",foot,top,39,39)
            long_grain(p.parts[-1],503,273)
            p.d(GRIP,(0,18,384),30,36,n=(18,9,4))
            if p.hi:
                for s in SIGNS:
                    p.beam("Timber.Salt",(26*s,454,245),(26*s,1068,54),22,49)
                    long_grain(p.parts[-1],641,310)
                p.b("Alloy.OldNickel",(0,490,233),(86,55,64),5)
                p.b("Alloy.Pitted",(0,1043,59),(88,95,61),8)
                p.rod(IRON,(0,601,207),(0,585,-10),6,n=(13,6,4))
                p.d("Alloy.Tin",(0,1048,54),13,109,X,n=(16,8,4))
                p.screw((0,491,264),11,Z)
    p.d("Alloy.Blackened",(0,1072,0),88,54,n=(36,16,6))
    p.d("Alloy.Pitted",(0,1148,0),43,116,n=(32,14,5))
    c=(0,1247,0)
    with p.group(c,Y,-18):
        p.d(GUN,(0,1187,0),36.7,206,Z,n=(20,10,5))
        with p.group(c,Z,-8):
            p.d(barrel,c,67,651,X,n=(43,17,7))
            p.d("Rubber.Case",(325,1247,0),82,117,X,n=(36,15,6))
            p.d("Alloy.Blackened",(-382,1247,0),36,138,X,n=(27,12,5))
            if p.hi:
                p.d("Optics.Violet",(381,1247,0),66,15,X,n=(39,15,6))
                p.r("Alloy.Tin",(391,1247,0),80,67,19,X,n=(37,16,6))
                p.d(LENS,(-451,1247,0),19,7,X,n=(24,10,5))
                p.t("Rubber.Soot",(-451,1247,0),25,9,X,n=(21,10,5),m=(7,4,3))
                p.d("Alloy.Pitted",(-375,1211,0),19,123,Z,n=(19,9,5))
                for s in SIGNS:
                    p.r("Alloy.Pitted",(s*65,1247,0),76,65,33,X,n=(31,15,6))
                    p.b("Alloy.Pitted",(s*65,1178,0),(29,37,66),7)
                    p.d(GRIP,(-375,1211,62*s),25,19,Z,n=(21,10,5))
                p.b("Alloy.Blackened",(-133,1327,0),(50,44,33),7)
                p.d("Alloy.Tin",(-146,1357,0),22,236,X,n=(19,11,5))
                p.d("Optics.Cyan",(-28,1357,0),17,7,X,n=(16,8,4))
        if p.hi:
            p.d("Alloy.Tin",(0,1187,107),23,16,Z,n=(23,10,5))
            p.screw((0,1187,115),16,Z,GUN)
            p.rod("Alloy.File",(0,1185,82),(-387,1031,82),10,n=(16,8,4))
            p.rod("Timber.Fingerboard",(-380,1035,82),(-464,1001,82),23,n=(20,9,4))

def p_53838d81(p):  # Swollen case file, cloth spine, die-cut index tab and two seals
    p.hero=(-17,52)
    p.focus((51,38,-61),207,24,48)
    p.slab("Paper.Kraft",(0,2,0),(243,4,329),7)
    p.slab("Paper.Cut",(2,18,0),(229,31,314),3)
    if p.hi:
        for k in range(6):
            p.slab([STAIN,PAPER,"Paper.Return"][k%3],(3+k%3,6+k*5.1,1.8*sin(k)),
                   (231,2.31,314+4*sin(3*k)),3,roll=.81*sin(k*9))
        p.slab("Paper.Saffron",(101,18,-91),(71,2.76,51),6)
        p.slab("Paper.Ruby",(121,19,-90),(23,2.14,38),4)
        p.text((128,20.1,-91),"C",9,Y,True,roll=-90)
    else:p.slab(KRAFT,(117,18,-87),(34,3,54),4)
    def cover(u,v):
        return (-119+239*u,34.3+.42*sin(10*u+v)*max(0,v-.5)+7*u**17*(1-v)**12,
                -165+330*v)
    page=p.skin(KRAFT,cover,(19,9,4),(21,9,4),2.7,
                edge="Paper.Fuzz")
    p.slab("Cloth.Olive",(-113,19,0),(21,38,329),5)
    p.slab("Paper.Ruby",(0,35,39),(247,2.1,39),2)
    if p.hi:
        with top_print(p,page):
            p.slab("Paper.Return",(10,.27,-76),(145,1.4,106),3,roll=-1)
            p.slab("Paper.Ruby",(10,1.25,-92),(145,1.11,25),1,roll=-1)
            imprint(p,(8,1.75,-92),"SEALED",17.4,"Paper.Ivory",Y,179)
            imprint(p,(-39,1,-57),"A 407",11.2,INK)
            for k in range(4):
                p.slab("Paper.Carbon",(34,.94,-66+9*k),(58,.39,.95),0,0)
            p.slab("Paper.Carbon",(10,.89,-126),(145,.46,2.8),1)
        p.slab("Cloth.Wine",(0,36.5,39),(244,2,36),1)
        p.slab("Cloth.Wine",(0,.4,39),(243,1.4,36),2)
        for x in SIGNS:
            p.b("Cloth.Wine",(123*x,19,39),(4,38,36),1)
        p.d("Paint.Garnet",(66,38.11,39),23,4,n=(37,15,6))
        p.t("Paint.Wine",(66,40,39),19,2.35,n=(29,14,6),m=(7,4,3))
        p.d("Paint.Carmine",(66,40,39),16,1.5,n=(31,12,6))
        imprint(p,(65,40.85,39),"07",13,"Paper.Ruby")
        if p.near:
            for z in (-108,125):
                p.d("Alloy.Pitted",(-112,38,z),6,3.2,n=18)
                p.d(GUN,(-112,39.5,z),3.75,1,n=12)
            for j in range(13):
                p.slab("Wax.Thread",(-106,38,-153+j*25),(1.37,.66,15.6),.31)

def p_45cae577(p):  # Scholar stone, steep crags and water-worn veins fitted into a carved wooden cradle
    p.hero=(21,16)
    p.focus((-24,127,21),209,31,17)
    wood="Timber.Fingerboard"
    p.hull(wood,[(0,293,119,47),(5,298,124,52),(11,289,111,44),(17,304,123,53),
                (24,303,124,48),(27,295,115,50)] if p.hi else [(0,295,122,44),(26,304,121,54)],
                steps=(9,4,1))
    if p.hi:
        p.border("Timber.Beam",(0,20,0),296,116,50,4.8,Y,n=(8,5,3),steps=(10,4,1))
        p.slab("Timber.Incision",(0,26,0),(284,5,111),52)
    def peak(x,c,w):
        return 1/(1+((x-c)/w)**2)
    m,n=p.q(87,43,19),p.q(40,23,9)
    sections=[]
    for i in range(m):
        f=i/(m-1)
        x=278*f-139
        taper=.31+.69*sin(pi*f)**.44
        height=(51+126*peak(x,-34,24)+81*peak(x,23,18)+41*peak(x,73,18)
                    +33*peak(x,-97,17)+7*cos(x*.24)+3.8*sin(x*.51))*taper
        width=(50+5*cos(x*.132)+9*sin(x*.053))*taper
        loop=[]
        for j in range(n):
            a=TAU*j/n
            jitter=1+.055*sin(a*5+.042*x)+.041*cos(7*a-.059*x)
            jitter+=.035*sin(x*.34+sin(a*3))+.024*cos(x*.82-a*2)
            y=27+height*(.5+.5*sin(a)*jitter)
            z=4*cos(x*.127)+width*cos(a)*jitter*(1-.26*sin(a))
            loop.append((x,y,z))
        sections.append(loop)
    rock=star_caps(p.loft("Stone.Ash",sections,crease=56))
    if p.far:
        rock.transform(lambda x,y,z:(x,y,z*1.046))
    for i,(x,y,z) in enumerate(rock.vertices):
        band=y+.19*x+.1*z+6*cos(.067*x+.088*y)+3*sin(.11*z+.13*x)
        vein=1/(1+(sin(band*.104)*6)**4)
        wind=.11*cos(7.2*band)+.09*cos(.12*x+.07*z)+.06*sin(.22*band)
        value=(.49+wind+.43*vein)*(.67+.33*min(1,max(0,(y-22)/21)))
        rock.colors[i]=(value*.91,value,.88*value+.053)
    if p.near:
        with surface_print(p,rock,0):
            for j in range(3):
                def calcite(u,v):
                    x=-95+j*17+(160-25*j)*u
                    return x,47+11.4*j-x*.082+3.2*sin(x*.176+j)+1.6*sin(.49*x+j)+(
                       .65+.9*cos(15*u)**2)*(v-.5),0
                p.skin("Stone.Chalk",calcite,2,72,.9)

def p_14ca8722(p):  # Long yard scrubber, compressed tufts and a worn patch on the wooden stave
    p.hero=(28,14)
    p.focus((25,61,-5),373,34,6)
    stock="Timber.Drift"
    p.slab(stock,(0,64,0),(328,34,129),31,6,steps=(7,3,0))
    p.slab("Timber.Salt",(0,50,0),(319,12,123),29,steps=(6,2,0))
    if p.hi:
        m=p.q(15,11,6)
        for j in range(p.q(5,4,2)):
            z=-43+86*j/(p.q(5,4,2)-1)
            for i in range(m):
                x=-140+280*i/(m-1)+3*sin(j)
                off=p.rng.uniform(-4,5)
                rad=10.13+p.rng.uniform(-.75,1.07)
                length=0 if (i+j*3)%4==0 else p.rng.uniform(.47,4.6)
                hair="Flora.CoarseFibre"
                tuft=p.l(hair,O,[(rad*1.13,length),(rad*1.12,8),(rad,32),(rad*.75,47)]
                            if p.near else [(14,length),(13,47)],n=(7,6,4))
                tuft.transform(lambda a,b,c:(x+a+((x/11+off)*(1-b/47)**2),b,
                                            z+c+z*.24*(1-b/47)))
                mottled(tuft,lambda x,y,z:1-y/36,(.31,.27,.19))
                if p.near and j in (0,4):
                    for k in (0,3):
                        p.wire("Flora.Bast",[(x-6+k*4,45,z+z*.1),(x+2+k*1.6,17,z+z*.4),
                                (x+off+4.5*k-4,2+3*sin(i+k)**2,z+z*(.5+.12*sin(k+i*6)))],[1.6,1.3,.91],n=4)
    else:
        for i in range(7):
            p.hull("Flora.Bast",[(0,47,119,5,(i-3)*46,0),(47,42,102,5,(i-3)*43,0)],steps=0)
    with p.group((0,71,0),X,-6 if p.hi else -6.55):
        p.l("Alloy.Zinc",O,[(40,64),(47,77),(47,83),(33,87),(24,119),(22,154)],n=(29,13,6))
        stave=p.l("Timber.Handle",O,[(16,117),(17,128),(17,217),(16,504),(17,946),(16,1130),
                (15,1231),(15.6,1314),(14,1350),(11,1356)] if p.hi else
                [(17,132),(16,1355)],n=(21,13,6))
        mottled(stave,lambda x,y,z: .78*sin(.011*y)**2+.11,(.68,.54,.42))
        long_grain(stave)
        if p.hi:
            p.d("Alloy.Pitted",(0,137,0),24,9,n=(23,9,4))
            p.screw((0,133,22),6,Z)
            p.d("Hide.Charred",(0,1321,0),6,32,Z,n=(16,7,3))
            p.curve("Flora.Bast",[(0,1321,14),(23,1392,59),(-19,1397,-55),(0,1321,-15)],
                          2.86,n=(7,5,3),k=(23,11,4))
    if p.near:
        for x in SIGNS:
            p.d("Oxide.Wash",(x*119,81,0),13,1.77,n=14)
            p.screw((x*119,82,0),8.5,Y,"Alloy.Foxed")
        rubs(p,(81,81,21),(54,22),"Timber.Scrape",Y,8,7)

def p_3fdc6e7d(p):  # Wire market basket and a heat-sealed noodle packet
    p.hero=(29,33)
    p.focus((-33,121,20),318,25,55)
    metal="Alloy.Zinc"
    frame="Alloy.Pitted"
    p.slab(frame,(0,4,0),(369,8,225),28,steps=(6,2,0))
    p.border(frame,(0,189,0),437,297,43,7,Y,n=(9,5,3),steps=(8,3,1))
    if p.hi:
        for j in range(2):
            h=71+89*j
            p.border(metal,(0,h,0),368+69*h/189,225+72*h/189,39,3.58,Y,
                     n=(6,4,3),steps=(6,2,0))
        for j in range(13):
            x=-157+j*26
            p.wire(metal,[(x*1.153,189,-148),(x,5,-111),(x,5,111),(x*1.153,189,148)],
                    3.4,n=(7,4,3))
        for z in range(-87,88,29):
            p.wire(metal,[(-218,189,z*1.21),(-183,5,z),(183,5,z),(218,189,z*1.21)],
                   3.47,n=(7,4,3))
    else:
        for x,z in corners(169,104):p.rod(metal,(x,6,z),(x*1.21,186,z*1.26),6,n=4)
    for s in SIGNS:
        p.wire("Alloy.Tin",round_bends([(-212,187,s*18),(-188,339,30*s),
               (-133,369,29*s),(141,369,29*s),(190,336,29*s),(211,187,18*s)],
               26,p.q(6,2,1)),5.5,n=(10,6,3))
        p.d("Resin.Moulded",(0,369,s*29),13,184,X,n=(23,10,4))
        if p.hi:
            for x in SIGNS:
                p.d("Rubber.Fretted",(x*91,369,s*29),16,9,X,n=(16,8,4))
                p.d("Alloy.Foxed",(x*216,189,s*18),14,29,X,n=(14,6,4))
    p.hull("Paper.Kraft",[(7,216,154,11,-44,4),(19,224,166,23,-44,4),
            (59,211,155,19,-44,4),(67,199,144,14,-44,4)],steps=(5,1,0))
    with p.group((-33,84,12),Y,-13):
        bag=p.hull("Paper.Saffron",[(x,w,h,r,0,y) for x,w,h,r,y in [
               (-168,155,6,2,96),(-151,156,9,3,94),(-126,141,51,18,89),(-97,129,64,28,87),
               (27,132,67,24,91),(58,140,61,20,91),(86,160,9,4,96),(102,161,6,2,94)]],
               X,steps=(6,2,0))
        bag.transform(lambda x,y,z:(x,y+1.1*sin(z*.077+x*.02),z+1.76*cos(x*.18)))
        if p.hi:
            with top_print(p,bag):
                p.skin("Paper.Ruby",lambda u,v:(-112+159*u,.31,-43+51*v),6,16,2.2)
                p.skin("Paper.Teal",lambda u,v:(-104+152*u,.2,40+8*v),3,13,1.6)
                if p.near:
                    imprint(p,(-30,1.81,-17),"RAMEN",24,"Paper.Ivory",Y,180,.183)
                    imprint(p,(-9,.08,21),"90 G",11,INK,Y,180,.179)
            for j in range(4 if p.near else 1):
                for x in [-161+j*3.4,98-j*3.3]:
                    p.wire("Paper.Kraft",[(x,99.1+1.1*sin(z*.077+x*.02),z)
                           for z in range(-76,78,9)],1.44,n=(5,4,3))


def p_6f85521f(p):  # Open news morgue file with torn clippings and a grease-pencil circle
    p.hero=(-13,56)
    p.focus((105,22,-17),264,5,69)
    p.slab("Cloth.Olive",(0,2.5,0),(506,5,327),8)
    p.slab("Hide.Nap",(0,6,0),(41,12,324),4)
    for s in SIGNS:
        x=125*s
        p.slab("Paper.Cut",(x,10,0),(216,12,312),4)
        if p.hi:
            for i in range(5):
                p.slab([PAPER,STAIN,"Paper.Return"][i%3],(x+sin(i),8+i*2,1.9*sin(i+2)),
                       (218,2.3,313),2,roll=sin(i*5+s)*1.07)
        p.slab("Paper.Aged",(x,16.8,0),(222,2.2,314),4)
        with p.group((x,18,0),Y,4*s):
            def clip(u,v):
                return (x-95+190*u+1.16*sin(24*v),18.32+.44*cos(v*7+u*3)+
                       7*(1-v)**10*u**5+8*v**10*(1-u)**5,-99+217*v+1.37*cos(39*u))
            page=p.skin("Paper.Press",clip,(15,9,4),(15,11,4),1.47,edge="Paper.Fuzz")
            for f in page.faces:
                xyz=[page.vertices[j] for j in f.ids]
                f.uv=tuple((.5+(a-x)/190,(c+99)/217) if s<0 else
                           (.66+(a-x)/294,(c+99)/228) for a,b,c in xyz)
            if p.hi:
                p.slab("Paper.Kraft",(x,18,-122),(185,1.8,40),1.7)
                imprint(p,(x,18.91,-122),"ARCHIVE" if s<0 else "1993",17,INK)
                with top_print(p,page):
                    if s>0:
                        p.wire("Paper.Ruby",[(x+18+46*cos(a),.24,16+22*sin(a)-4*cos(a))
                               for a in [j*.162 for j in range(38)]],1.43,n=(6,4,3))
                        p.skin("Paper.Ruby",lambda u,v:(x-26+88*u,.13,23+2*sin(u*8)+2.4*v),2,16,.7)
                    else:
                        p.skin("Paper.Saffron",lambda u,v:(x-86+54*u,.13,53+7*v),2,13,1)
                p.slab("Paper.Kraft",(x+62,19.33,117),(43,1.7,19),2,roll=6)
                p.slab("Paper.Kraft",(x-78,19.3,-91),(26,1.7,31),1,roll=-11)
    for z in (-105,0,105):
        p.t("Alloy.OldNickel",(0,27.84,z),24.3,2.81,Z,n=(27,14,7),m=(7,5,3))
        if p.hi:
            for x in SIGNS:
                p.r("Paper.Ivory",(23*x,18,z),6.2,3.1,2.4,n=(17,9,4))
    if p.near:
        p.wire("Alloy.Blackened",round_bends([(171,18.71,-152),(168,18.71,-105),(151,18.71,-105),
                    (152,18.71,-159),(169,18.71,-159),(164,18.71,-121)],6,5),1.1,n=7)

def p_9857e3f0(p):  # Travel compact, six actual mirror fragments seated in a hinged bezel
    p.hero=(26,31)
    p.focus((-8,46,-43),81,-19,17)
    rim="Alloy.OldNickel"
    case="Hide.Oxblood"
    p.l(case,O,[(35,0),(42,.5),(46,2),(48,6),(48,11),(46,13),(39,13),(39,10)],
            n=(54,23,9),bands={3:rim,4:rim,5:"Alloy.Foxed"})
    p.d("Organic.Pale",(0,10.7,0),39,3.6,n=(49,18,7))
    if p.hi:
        p.t("Alloy.Foxed",(0,13,0),40,1.57,n=(48,18,7),m=(7,4,3))
        p.b(rim,(0,10,47),(21,8,5),3)
        p.d("Alloy.Pitted",(0,12,-46),4.37,49,X,n=(21,9,4))
        for x in SIGNS:
            p.d(rim,(x*15,12,-46),5.22,13,X,n=(19,9,4))
        p.r("Cloth.Pointe",(-5,13,2),28.7,11,3.4,n=(38,14,6))
        p.d("Cloth.Kapok",(-5,13,2),26,3.8,n=(34,13,6))
        ribbon(p,[(-29,14,-5),(-19,19,8),(-2,20,18),(16,14,16)],
               9,1,"Cloth.Satin",side=Z,k=(14,8,3))
    with p.group((0,12,-46),X,-14):
        c=(0,56,-46)
        p.l("Paint.Wine",c,[(29,-7),(39,-6),(46,-4),(48,-1),(48,4),
               (46,6),(42,6),(41,3),(40,1)] if p.hi else
               [(38,-6),(48,-2),(48,5),(41,5),(39,1)],Z,n=(54,23,9),
               bands={3:rim,5:"Alloy.Patina",6:rim})
        p.d("Alloy.Blackened",(0,56,-44.4),41,1.58,Z,n=(43,17,7))
        if p.hi:
            p.t(rim,(0,56,-40.4),44,1.05,Z,n=(45,21,6),m=(7,4,3))
            for x in SIGNS:
                p.b(rim,(19*x,15,-46),(9,12,8),2)
            center=(-9,48)
            angles=[.05,1.34,2.68,3.09,4.16,5.5,TAU+.05]
            def branch(a):
                u,v=41.18*cos(a),56+41.18*sin(a)
                curve=[]
                for i in range(7):
                    t=i/6
                    d=1.51*sin(2.16*i+a)*sin(t*pi)
                    curve.append((-9+(9+u)*t-d*sin(a),48+(v-48)*t+d*cos(a)))
                return curve
            for j,(a,b) in enumerate(zip(angles,angles[1:])):
                arc=[(41.18*cos(a+(b-a)*i/12),56+41.18*sin(a+(b-a)*i/12))
                       for i in range(1,12)]
                path=branch(a)+arc+branch(b)[1:][::-1]
                face=cutout(p,path,"Glass.Silvered",-42.98,1.78,bevel=.0025,
                           steps=(1,1,1),binding="Crystal.Flint")
                dx,dy=24*cos((a+b)*.5),24*sin((a+b)*.5)+56
                face.transform(lambda x,y,z:(dx+(x-dx)*.989,dy+(y-dy)*.989,z+.021*(x-dx)*cos(j*4)))
        else:p.d(MIRROR,(0,56,-42),41,4,Z,n=8)


def p_feb20e89(p):  # Double-faced token, hot scale spalling on one side, bright reeded rim on the other
    p.hero=(27,15)
    p.focus((-3,17,1),27,161,21)
    c=(0,16,0)
    silver="Alloy.Tin"
    charred="Regolith.Soot"
    n=p.q(72,32,12)
    rim=p.l("Alloy.OldNickel",c,[(13.4,-1.14),(15.4,-1.29),(15.88,-1.2),(16,-.93),
              (16,.95),(15.81,1.19),(15.42,1.31),(14.92,1.28),(14.41,1.06)]
              if p.hi else [(15,-1.53),(16,-.92),(16,.91),(14.5,1.41)],Z,n,start=pi/n,
              bands={0:charred,1:"Alloy.Hot",2:"Alloy.Blackened",3:"Alloy.File",6:silver})
    if p.hi:
        scale=p.d(charred,(0,16,-1.16),14.63,.32 if p.near else .58,Z,n=(57,24,8))
        mottled(scale,lambda x,y,z:.81+.19*cos(x*1.23)+.13*sin(y*2.8),(.23,.22,.21))
        p.d(silver,(0,16,1.064),14.55,.24,Z,n=(58,24,8))
        p.t("Alloy.OldNickel",(0,16,1.22),13.84,.23,Z,n=(56,23,7),m=(7,4,3))
        for s in SIGNS:
            with p.group(c,Y,180 if s<0 else 0):
                mat="Alloy.Blackened" if s<0 else "Alloy.Bare"
                imprint(p,(0,18,1.167),"50",9.3,mat,Z,0,.118,.94)
                imprint(p,(0,8.5,1.164),"1932",2.3,mat,Z,0,.153,.9)
                if p.near:
                    for side in SIGNS:
                        pts=[(side*11.34*cos(i*.086-.77),16+11.4*sin(i*.086-.77),1.211)
                             for i in range(21)]
                        p.wire(mat,pts,.201,n=6)
                        for i in range(2,20,3):
                            x,y,z=pts[i]
                            p.b(mat,(x-.54*side,y+.4,z),(.74,2.26,.27),.35,
                                roll=side*(34+4*i),steps=(1,0,0))
                    p.d(mat,(0,27,1.185),1.13,.34,Z,n=15)
        if p.near:
            for j in range(91):
                if 43<=j<=48:continue
                a=TAU*j/91
                p.b("Alloy.Pitted",(15.992*sin(a),16+15.992*cos(a),.12),
                   (.17,.115,1.6),0,0,roll=-a*180/pi)
            for i in range(24):
                a=p.rng.uniform(.12,6.2)
                r=p.rng.uniform(1,14.5)
                x,y=r*sin(a),16+r*cos(a)
                p.s("Alloy.Hot" if i%5==0 else "Regolith.Soot",(x,y,-1.307),
                    (p.rng.uniform(.84,1.97),p.rng.uniform(.31,.91),.17),n=7,m=4)
    for part in p.parts:
        part.transform(lambda x,y,z:(x,max(y,.098),z))

def p_eff55161(p):  # Sun-bleached motel door plaque, a loose six and oxidation under the mounting screws
    p.hero=(25,21)
    p.focus((48,65,12),156,-34,16)
    # The frost-coloured field sits in a cast frame with stepped wings.
    outline=[(-143,37),(-140,14),(-107,11),(-92,3),(-54,3),(0,3),
             (54,3),(92,3),(107,11),(140,14),(143,37),(141,88),(104,91),(89,103),
             (51,108),(0,122),(-51,108),(-89,103),(-104,91),(-141,88)]
    p.b("Timber.Salt",(0,49,-9),(249,98,12),14)
    if p.hi:
        for i in range(3):
            s=1-i*.055
            cutout(p,[(x*s,(y-54)*s+54) for x,y in outline],
                   ["Paint.Aubergine","Alloy.Zinc","Paint.Aubergine"][i],
                   i*4,6,bevel=.012,steps=(5,2,1))
        p.b("Paint.SageMilk",(0,52,11),(197,83,6),34,2,steps=(8,3,0))
    else:
        p.b("Paint.Aubergine",(0,61,1),(285,121,18),28)
        p.b("Paint.SageMilk",(0,52,11),(199,81,6),29)
    for x in SIGNS:
        if p.hi:
            p.d("Oxide.Wash",(x*116,50,11),11,3,Z,n=(18,9,4))
            p.d("Alloy.Foxed",(x*116,50,13),8,5,Z,n=(18,9,4))
            p.screw((x*116,50,15.52),6,Z,"Alloy.Pitted")
            p.b("Oxide.Wash",(x*116-1.6,38,11),(4.2,23,1.84),1.8,roll=-6)
        z=15.8
        with p.group((x*33,52,z),Z,-7 if x>0 else 0):
            if x<0:
                p.b("Alloy.Pitted",(-34,51,z),(11,56,7),3.4)
                p.b("Alloy.Pitted",(-41,73,z),(11,24,7),3.4,roll=-43)
                p.b("Alloy.Pitted",(-34,27,z),(31,9,7),3.4)
            else:
                p.r("Alloy.Pitted",(33,43,z),20,10.3,7,Z,n=(37,16,9))
                p.curve("Alloy.Pitted",[(18,39,z),(13,60,z),(28,89,z),(45,77,z)],
                      5.29,n=(12,6,4),k=(17,8,3))
            if p.near:
                p.screw((x*33,27,19.22),2.61,Z)
                p.screw((x*33,76,19.1),2.73,Z)
    if p.near:
        p.d("Paint.Peach",(0,104,11),6.3,2,Z,n=22)
        rubs(p,(-62,53,14),(32,43),"Paint.Primer",Z,-27,8)
        rubs(p,(56,21,14),(41,11),"Paint.Primer",Z,8,6)
        p.bolts(0,44,-15,195,56,5.2,"Alloy.OldNickel",BACK)


def p_b19d706e(p):  # River stall snack. Butterflied squid, grill ridges, curled arms and singed fins
    p.hero=(22,49)
    p.focus((23,20,14),224,-22,52)
    flesh="Skin.Grilled"
    tip="Skin.Caramel"
    p.slab("Paper.Kraft",(0,2.4,0),(384,4.8,191),9)
    def wrapper(u,v):
        return (379*u-189+3.1*sin(v*5),5.2+8.4*(2*u-1)**12+12*(2*v-1)**8*(.75+
                .21*cos(19*u+2*v))+.86*sin(v*11+u*5),184*v-92+2*cos(11*u))
    p.skin("Paper.Return",wrapper,(12,7,4),(18,10,4),1.81,edge=KRAFT)
    def mantle(u,v):
        t=u*2-1
        w=(17+51*(sin(2.25*v))**.69)*(1-.11*v)
        slit=max(0,cos(47*v+.3+.91*t+1.47*sin(14*v)))**14 if v>.3 else 0
        y=13+.64*sin(24*v+u)+2.7*(t**2)+4.8*(1-v)**9+1.73*cos(10*u+9*v)
        return -164+207*v,y,t*w*(1-.218*slit*abs(t)**2)+5*cos(7*v)
    skin=p.skin(flesh,mantle,(58,23,5),(17,10,4),7.72,edge="Organic.Crust")
    mottled(skin,lambda x,y,z:.13+.81*max(0,sin(.255*x+.053*z+.33*sin(z*.18)))**6+.68*(abs(z)/61)**3+.24*cos(z*.16+x*.22),
             (.37,.2,.14))
    for s in SIGNS:
        def fin(u,v):
            return (-157+93*v+5*u,12+3*u*u+5*sin(v*4+u)**2,
                   s*(15+28*v+u*(12+34*sin(pi*v)**1.63))+3)
        wing=p.skin(tip,fin,(20,10,3),(7,5,2),5.34)
        mottled(wing,lambda x,y,z: (abs(z)-41)/36,(.41,.22,.14))
    p.s(flesh,(48,16,0),(26,12,38),n=(21,12,6),m=(11,6,3),warp=.04)
    k=p.q(10,9,5)
    for j in range(k):
        a=j/(k-1)*2-1
        end=156-35*abs(a)**1.5+18*sin(j*4)
        curl=sin(1.7*j+.74)
        z=70*a
        arm=p.curve(tip if j%3 else flesh,[(48,15,a*31),(74,13,49*a),
                   (83+5*cos(j),9,z+8*curl),(end-17,14,z),
                   (end+13,18,z-4*curl),(end,17+9*abs(curl),z-14),(end-8,24,z-11)] if p.hi else
                   [(48,15,a*31),(88,12,49*a),(end+4,13,z),(end,24,z-8)],
                   (6.82,1.41),n=(8,5,3),k=(11,6,4))
        mottled(arm,lambda x,y,z:(x-96)/71+.24*sin(x*.4),(.28,.16,.11))
        if p.near and j%2==1:
            for t in range(4):
                b=arm.vertices[8*(2+t)]
                p.d("Organic.Fried",b,1.84,2.58,n=7,bevel=0)

def p_27810c93(p):  # Monitoring cans, sprung metal rails, hand-stitched leather and a braided lead
    p.hero=(-32,19)
    p.focus((-76,65,22),144,-52,16)
    old="Alloy.Pitted"
    for s in SIGNS:
        c=(s*78,48,0)
        case=p.l("Paint.Asphalt",c,[(41,-9),(46,-7),(48,-3),(48,4),(45,13),(34,17),
              (28,20),(26,24)] if p.hi else [(46,-8),(48,6),(26,24)],X,n=(44,20,6),
              bands={3:old,6:INK},start=pi/p.q(44,20,6))
        if s<0:case.transform(lambda x,y,z:(-156-x,y,z))
        cushion=p.t("Hide.Lining",(s*59,48,0),34,(12,16),X,n=(36,17,6),m=(10,7,4))
        cushion.transform(lambda x,y,z:(x+.94*sin(y*.28+z*.33),y,z*.89))
        if p.hi:
            p.d("Alloy.Woven",(s*68,48,0),31,6,X,n=(23,11,4))
            p.t("Wax.Thread",(s*48,48,0),42,.98,X,n=(37,15,4),m=(5,4,3)).transform(
                        lambda x,y,z:(x+.94*sin(y*.28+z*.33),y,z*.89))
            p.b("Metal.Dull",(s*76,104,0),(13,39,37),4.3)
            p.d(GUN,(s*102,48,0),17,6,X,n=(23,10,4))
            p.d("Alloy.Foxed",(s*104,48,0),9,6,X,n=(17,9,4))
            for z in (-13,13):
                p.screw((s*82.5,105,z),3.72,(s,0,0))
            if p.near:
                for j in range(4):
                    a,b=radial(j,4,33,pi/4)
                    p.d("Alloy.Blackened",(s*94,48+a,b),3.91,5,X,n=9)
        else:
            p.b(GUN,(s*76,92,0),(16,48,36),4)
    for z in ((-13,13) if p.hi else (0,)):
        num=p.q(39,15,7)
        p.wire("Alloy.OldNickel",[(76,95,z)]+[(76*cos(pi*i/num),124+85*sin(pi*i/num),z)
               for i in range(num+1)]+[(-76,95,z)],2.94 if p.hi else 6,n=(8,5,3))
    def pad(u,v):
        a=.4+v*2.34
        return (76*cos(a),124+85*sin(a)-1.61*cos(2*u*pi),47*(u-.5))
    p.skin("Hide.Black",pad,(23,12,5),(9,5,3),9,edge="Hide.Pullup")
    if p.near:
        for u in (.08,.92):
            p.wire("Hide.Tobacco",[add(pad(u,i/30),
               (4.5*cos(.4+2.34*i/30),4.5*sin(.4+2.34*i/30),0)) for i in range(31)],.9,n=6)
    path=[(-79,28,40),(-83,5,84),(-130,4,92),(-132,4,37),(-133,4,-55),
           (29,4,-53),(52,4,33),(66,4,99),(-88,4,118),(-72,4,63)]
    p.curve("Cloth.Coal",path,3.74,k=(24,10,4),n=(8,5,3))
    p.d(GRIP,(-52,4,63),5.5,49,X,n=(18,8,5),start=pi/8 if p.mid else 0).transform(
                lambda x,y,z:(x,max(-.1,y),z))
    p.d("Alloy.Tin",(-12,5,63),3.2,35,X,n=(15,7,4))
    if p.hi:
        p.d(RUBBER,(-3,5,63),3.41,2,X,n=(10,6,4))
        p.d("Resin.Moulded",(-80,27,45),7.61,25,Z,n=(21,9,4))

def p_7a51b59b(p):  # Salesman's fountain pen laid across a soft sleeve, split nib, breather hole and ink stain
    p.hero=(-20,41)
    p.focus((49,9,0),68,23,58)
    p.slab("Hide.Charred",(0,2,0),(167,4,49),7,1.1)
    p.slab("Hide.Pullup",(-8,4.3,0),(149,2.3,45),6)
    if p.hi:
        p.border("Hide.Lining",(-8,5.1,0),145,41,6,.77,Y,n=(7,4,3),steps=(7,2,1))
        p.slab("Hide.Black",(-65,5.7,0),(24,1.4,41),3)
        if p.near:
            for z in SIGNS:
                binding(p,lambda t:(-70+132*t,5.43,z*17),"Wax.Thread",.23,26)
    c=(0,11 if p.hi else 10.56,3)
    with p.group(c,Y,5):
        body="Resin.Polish"
        mat="Alloy.Gilt"
        p.l(body,c,[(2.4,-71),(4.8,-69),(5.6,-64),(6.25,-31),(6.24,14),
             (6.1,22),(5.2,25),(4.45,32),(4.61,41),(5.3,43),(4.7,44)] if p.hi else
             [(4,-70),(6,-33),(6,23),(4,44)],X,n=(36,17,7),bands={4:"Alloy.Patina",8:mat})
        p.rod("Alloy.Blackened",(42,10,3),(61,10,3),2.87,n=(17,8,4))
        def nib(u,v):
            x=41+26*v
            a=(u-.5)*2.19
            r=4.41+2.3*sin(pi*v)**2-(4.12 if p.near else 3.52)*v**3
            return (x,10.3+r*.72*cos(a),3+r*sin(a))
        if p.near:
            nibpiece=pierced(p,mat,nib,34,19,[(7,11,15,19)],.48,"Alloy.Bare")
            with top_print(p,nibpiece,0):
                p.skin("Alloy.Blackened",lambda u,v:(56.2+10.17*u,0,2.816+v*.368),2,19,.18)
            for x in (19,21,42,-66):
                r=6.3 if 0<x<29 else 5.36
                p.t("Alloy.Patina",(x,11,3),r,.48,X,n=24,m=6)
            for j in range(5):
                p.d("Alloy.Blackened",(46+2*j,9.4,3),3.21,.85,X,n=14,bevel=0)
        else:p.skin(mat,nib,(15,8,4),(9,7,3),.5)
        p.l(body,(-25,12,-11),[(5,-26),(6.4,-24),(7.2,-18),(7.5,22),(7.1,26),(6.2,26),
                 (6.1,-18)] if p.hi else [(6,-26),(7,26)],X,n=(31,13,6),bands={3:mat})
        if p.far:
            p.b("Alloy.Tin",(-25,19.6,-11),(36,5.2,5),1)
        if p.hi:
            p.d("Alloy.Patina",(-42,12,-11),7.36,3.44,X,n=(24,12,4))
            p.r("Alloy.Gilt",(-3,12,-11),7.73,7.31,4.92,X,n=(27,10,5))
            formed(p,"Alloy.OldNickel",[(-43,18,-11),(-41,21,-11),(-37,21.7,-11),
                (-11,21,-11),(-8,19,-11)],3.42,1.16,across=Z)
            p.s(mat,(-9,19,-11),(2.1,1.66,1.5),n=(12,8,5),m=(7,4,3))
    if p.near:
        for j in range(8):
            r=p.rng.uniform(.25,1.97)
            p.d("Paper.Carbon",(53+11*sin(j*3),5.5,11+6*sin(2.6*j)),r,.33,n=10)

def p_6e9888ed(p):  # Shoe-shine box with an angled foot rest, open polish tin and short brush
    p.hero=(-29,28)
    p.focus((-87,203,39),281,-23,41)
    wood="Timber.Handle"
    trim="Timber.Fingerboard"
    p.slab(trim,(0,10,0),(397,20,229),10)
    box=p.b("Timber.Drift",(0,84,0),(371,138,214),10)
    mottled(box,lambda x,y,z:.42+cos(x*.012)*.21-y/250,(.33,.21,.17))
    p.slab(trim,(0,155,0),(395,16,227),6)
    p.slab(wood,(0,170,0),(397,17,229),7)
    for s in SIGNS:
        p.b("Timber.Beam",(s*180,83,0),(24,143,222),6)
        if p.hi:
            long_grain(p.parts[-1])
            p.b("Alloy.Foxed",(s*164,152,-114),(43,52,6),4)
            p.d("Alloy.Pitted",(s*164,153,-118),6,48,X,n=(13,6,4))
            p.bolts(s*164,152,-117,28,34,4,IRON,BACK)
            p.bolts(s*177,88,111,11,90,4,"Steel.Cast")
    if p.far:
        p.b("Alloy.Foxed",(0,149,121),(27,45,18),1)
    latch(p,(0,149,113),22,metal="Alloy.Foxed")
    p.hull(wood,[(175,83,111,6),(195,76,96,8),(221,58,79,7),(256,62,82,6)])
    long_grain(p.parts[-1])
    with p.group((0,255,0),Z,9):
        for h,th,mat in ((257,22,trim),(269,6,GRIP)):
            path=[(-126,-27),(-100,-33),(-44,-29),(7,-39),(56,-46),(101,-39),
                   (125,-15),(122,22),(95,44),(41,43),(-33,28),(-93,36),(-126,28)]
            cutout(p,path,mat,h,th,.024,steps=(4,2,1),axis=Y)
        if p.hi:
            for x in range(-96,100,15):
                p.d("Rubber.Fretted",(x,272,0),2.31,49,Z,n=(9,5,4),bevel=0)
            p.screw((108,272,0),6,Y)
            p.screw((-107,272,0),6,Y)
    c=(-124,190,37)
    p.d("Alloy.Blackened",c,48,27,n=(32,14,6))
    if p.hi:
        p.t("Alloy.OldNickel",(-124,203,37),46.4,3.36,n=(31,14,5),m=(7,4,3))
        p.d("Resin.Polish",(-124,203,37),44,3.6,n=(35,12,5))
        if p.near:
            for i in range(6):
                scar(p,(-124,204.81,27+i*4),39-3*i,1.57,BOOT,Y,-19)
            for j in range(7):
                p.d("Hide.Charred",(-61+7*sin(j*6),178.5,7+j*11),2+j%4,1,n=7)
    with p.group((129,180,0),Y,-14):
        p.slab("Flora.CoarseFibre",(129,191,0),(68,29,141),23)
        p.slab("Timber.Beam",(129,215,0),(73,28,149),26)
        if p.near:
            for j in range(7):
                p.slab("Hide.Pullup",(129,229,-40+j*12),(57,1.7,3),1)

def p_71f9efac(p):  # Beam pump with a suspended polished rod, paired cranks, counterweights and drive belt
    p.hero=(28,17)
    p.focus((-1751,2053,516),3768,29,13)
    metal="Steel.Cast"
    paint="Paint.English"
    body="Paint.Asphalt"
    p.slab("Stone.Tuff",(0,101,0),(7230,202,2250),108,31,steps=(4,1,0))
    for s in SIGNS:
        p.b(metal,(-330,293,701*s),(6340,193,186),33,steps=(2,0,0))
        for x in (-501,1555):
            p.beam(body,(x,351,698*s),(514,4043,313*s),223,188)
        if p.hi:
            p.beam(metal,(-434,580,689*s),(1265,1376,619*s),89,76)
            p.beam(metal,(1469,610,688*s),(-214,1408,607*s),89,76)
            p.b("Alloy.Pitted",(509,3973,s*342),(523,364,146),36)
    p.d(metal,(510,3997,0),153,1051,Z,n=(26,13,5))
    p.b(body,(514,4184,0),(626,319,522),48)
    with p.group((514,4217,0),Z,-7):
        p.b(body,(486,4251,0),(5240,349,266),53,steps=(3,1,0))
        if p.hi:
            for y in (4090,4412):
                p.b(metal,(486,y,0),(5246,78,507),22)
            for x in range(-1819,2770,449):
                p.b("Alloy.Pitted",(x,4247,0),(46,318,349),9,steps=(1,0,0))
        outline=[(2715,4107),(2631,3826),(2826,3418),(3121,3031),(3270,3089),
               (3351,3707),(3376,4414),(3331,4877),(3112,4915),(2794,4633)]
        head=cutout(p,outline,paint,0,636,.014,steps=(6,3,1))
        mottled(head,lambda x,y,z:.38+.29*cos(x*.012+y*.004)+.2*sin(y*.034),(.45,.35,.29))
        if p.hi:
            for x,y in [(3024,4431),(3024,4031),(3121,3771),(3173,4613)]:
                p.d("Alloy.Foxed",(x,y,0),80,721,Z,n=(14,7,5))
            p.d("Alloy.Pitted",(3157,4729,0),82,846,Z,n=(16,7,5))
            for s in SIGNS:
                p.wire(IRON,[(3155,4729,407*s),(3381,4671,403*s),(3378,4022,404*s),
                           (3289,3238,391*s),(2965,1990,92*s)],33,n=(9,5,3))
        p.d("Alloy.Pitted",(-1925,4247,0),128,1618,Z,n=(21,10,4))
    p.d("Alloy.File",(2662,1164,0),57,1917,n=(17,9,4))
    p.d("Alloy.Blackened",(2662,1746,0),178,191,n=(20,8,4))
    p.d("Alloy.Pitted",(2662,445,0),209,547,n=(20,9,4))
    if p.hi:
        for y in (337,614):
            p.d("Alloy.Foxed",(2662,y,0),271,78,n=(22,9,4))
        p.wire("Alloy.Pipe",round_bends([(2667,502,0),(3013,502,0),(3089,409,0),
                        (3089,188,0)],97,p.q(5,5,1)),52,n=(12,7,4))
    p.b(body,(-1670,917,0),(1181,1304,1312),251,steps=(7,3,0))
    p.d("Steel.Blue",(-1670,1204,0),429,1523,Z,n=(27,11,4))
    for s in SIGNS:
        p.beam(paint,(-1670,1204,733*s),(-2201,1704,733*s),289,184)
        p.rod("Alloy.Pitted",(-2201,1704,750*s),(-1904,4544,750*s),85,n=(15,7,3))
        if p.hi:
            p.d(IRON,(-1670,1204,782*s),168,291,Z,n=(17,9,4))
            p.d("Alloy.Pitted",(-2201,1704,771*s),171,259,Z,n=(14,8,4))
            p.beam(paint,(-1631,1166,754*s),(-1123,681,754*s),241,201)
            p.b("Alloy.Pitted",(-1137,694,764*s),(814,374,275),108,roll=42)
            p.d(metal,(-3011,693,321*s),316,612,Z,n=(19,10,6))
            p.b("Steel.Cast",(-3011,366,342*s),(710,239,786),25)
            p.d(IRON,(-3011,693,642*s),195,122,Z,n=(15,9,4))
            p.wire("Rubber.Soot",[(-3082,863,631*s),(-1781,1583,631*s),
                           (-1532,877,631*s),(-2975,512,631*s)],42,n=(7,4,3),closed=True)


def p_f7409944(p):  # Boulder opal, truncated by a single oblique saw cut polished through the ironstone
    p.hero=(24,29)
    p.focus((-5,37,18),93,-14,24)
    n,k=p.q(81,43,16),p.q(33,15,8)
    rings=[]
    for i in range(k):
        v=i/(k-1)
        z=-39+64*v
        scale=.43+.47*sin(1.96*v)**.57+.13*sin(3.3*v)
        ring=[]
        for j in range(n):
            a=TAU*j/n
            r=scale*(1+.091*cos(3*a-1.4*v)+.052*cos(5*a+.39)+.034*sin(9*a-4*v))
            r+=.019*cos(17*a+3*v)+.013*sin(a*23-24*v)+.02*cos(a*11+17*v)
            x=73*r*cos(a)+5*sin(6*v)
            y=32.7+38*r*sin(a)+.063*x
            ring.append((x,max(0,y),z-.39*(max(0,y)-35)))
        rings.append(ring)
    stone=star_caps(p.loft("Stone.Waterline",rings,crease=51))
    for face in stone.faces[-n:]:
        face.mat="Mineral.Opal"
        face.uv=tuple((.5+stone.vertices[i][0]/163,.5-(stone.vertices[i][1]-35)/83)
                      for i in face.ids)
    for j,(x,y,z) in enumerate(stone.vertices):
        if z+.39*(y-35)<24:
            v=.64+.19*sin(.42*x+.61*y)+.17*cos(z*.95+x*.29)
            stone.colors[j]=(v*1.26,v,.91*v)
    if p.near:
        for i in range(21):
            j=p.rng.randrange(6,k-4)
            h=p.rng.randrange(4,n//2)
            c=rings[j][h]
            r=p.rng.uniform(1.3,3.6)
            grain=p.s("Stone.Tuff" if i%5 else "Stone.Waterline",c,(r*1.47,r*.78,r*1.2),
                n=9,m=5,warp=.05)
            grain.crease=32
            grain.transform(lambda x,y,z:(x+(y-c[1])*.59,y,z+(y-c[1])*.33))
