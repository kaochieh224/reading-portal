"""Ordinary objects kept, shared or left behind."""
from tailoring import *



def p_aaeeface(p):  # Gusseted travel document envelope with a thread closure and a passport-sized enclosure
    p.hero=(21,53)
    p.focus((-9,22,-43),199,-20,56)
    board="Paper.Kraft"
    string="Twine.Crimson"
    grom="Alloy.Foxed"
    p.slab(board,(0,1,0),(264,2,348),6)
    p.slab("Paper.Cut",(0,8.5,-3),(246,14,317),3)
    p.slab("Paper.Teal",(-54,16,-80),(107,3.17,153),8)
    for s in SIGNS:
        p.slab("Paper.Return",(86*s,12,-1),(84,7,333),4)
        p.b(KRAFT,(s*127,11,0),(7.3,21,344),3)
    p.b(KRAFT,(0,10.3,171),(258,17.3,6),3.48)
    surface=p.skin(board,lambda u,v:((u-.5)*258,
                 20+1.57*sin(pi*u)+1.23*sin(v*8)*sin(u*4),-119+291*v),
                 (12,7,3),(19,9,4),2.44,edge="Paper.Cut")
    mottled(surface,lambda x,y,z:.42+.18*sin(x*.069-z*.037)+.29*max(0,z/185),(.71,.51,.28))
    p.skin("Paper.Tide",lambda u,v:((u-.5)*(262-76*v*v),
           21.55-19*(1-v)**11+3.41*sin(2.1*v)+1.4*sin(5*u)*v*v,
           -174+102*v+16.52*sin(pi*u)*v**3),(21,9,4),(21,9,5),2.64,edge="Paper.Cut")
    for y,z in ((26,-89),(23,-12)):
        p.d("Paper.Ruby",(0,y,z),17,4,n=(28,13,6))
        p.d(grom,(0,y+2,z),6.71,3.3,n=(23,11,4))
        if p.hi:
            p.d("Hide.Charred",(0,y+3.47,z),3.34,1.1,n=(15,7,4))
            p.t(string,(0,y+1.2,z),14.8,2.34,n=(27,12,5),m=(7,4,3))
    if p.hi:
        for s in SIGNS:
            p.rod(string,(s*14.8,27,-89),(-s*14.8,24,-12),1.63,n=(9,5,4))
        p.curve(string,[(-7,25,1),(-14,28,33),(-54,24,3),(-62,23,19)],
                   1.52,n=(8,4,3),k=(17,8,4))
        with top_print(p,surface):
            p.skin("Paper.Return",lambda u,v:(-104+196*u,.62,44+84*v),
                   (8,5,2),(15,7,3),1.65)
            for j in range(2):
                p.skin("Paint.Midnight",lambda u,v:(-88+151*u,1.36,95+17*j+v*1.37),2,(11,6,2),.83)
            if p.near:
                imprint(p,(-27,1.5,71),"VISA",19,INK)
                p.t("Paper.Ruby",(76,1.42,114),18,1.18,n=44,m=6)
                imprint(p,(73,1.44,114),"11",10,RED)
                for j in range(9):
                    p.skin("Paper.Carbon",lambda u,v:(-58+v*.76+3.1*j,.58,142+12*u),
                           5,2,1.65)
    if p.far:p.rod(string,(14,26,-89),(-14,23,-12),2.3,n=4)

def p_e2ab7212(p):  # Hidden sweet tin, enamel rosette, a pair of marbles and a tiny tinplate racing car
    p.hero=(27,37)
    p.focus((-13,38,13),144,-13,49)
    tin="Alloy.Foxed"
    paint="Paint.English"
    metal="Alloy.Tin"
    trim="Paint.Cream"
    red="Paint.Garnet"
    p.slab(tin,(0,2.2,0),(181,4.4,108),16)
    def wall(w,h,r,y):
        return [(x,y,z) for x,z in rounded_rect(w,h,r,p.q(7,3,1))]
    closed_loft(p,paint,[wall(182,109,15,1),wall(184,111,15,52),
                wall(179,106,13,52),wall(176,103,14,3)],bands={1:tin,2:metal})
    if p.hi:
        p.border(tin,(0,51.34,0),182,109,14,2.46,Y,n=(7,4,3),steps=(6,3,1))
        p.border("Oxide.Crust",(0,6,0),183,109,15,1.62,Y,n=(6,4,3),steps=(6,3,1))
        p.b(trim,(0,30,55),(98,24,2.4),6)
        imprint(p,(0,30,56.15),"BONBONS",10,red,Z,0)
    with p.group((0,52,-55),X,-107):
        p.slab(paint,(0,60,0),(189,7,115),16)
        p.slab("Alloy.Tin",(0,56,0),(175,3,102),13)
        if p.hi:
            p.border(tin,(0,56,0),186,113,14,3.86,Y,n=(6,4,3),steps=(6,3,1))
            p.slab("Paper.Tide",(-13,54.73,0),(99,1.8,64),6)
            if p.near:
                for i in range(7):
                    x,z=radial(i,7,17)
                    p.s(red,(-13+x,53.78,z),(6.6,1.21,6.6),n=9,m=4,warp=.045)
                p.d("Paint.Ochre",(-13,53.7,0),9.83,1.41,n=21)
    for s in SIGNS:
        p.d(tin,(s*54,52,-56),5.17,43,X,n=(17,8,4))
    for x,z in ((58,-19),(62,18)):
        p.s("Crystal.Optical",(x,20,z),(16.47,16.47,16.47),n=(21,11,4),m=(12,6,3))
        if p.near:
            p.curve("Light.Amber" if z>0 else "Pigment.Cobalt",[(x-13,10,z),
                    (x+6,26,z-5),(x-4,17,z+8),(x+13,31,z)],3.76,n=8,k=14)
    with p.group((-23,16,6),Y,19):
        p.b(red,(-23,20,6),(88,17,32),8)
        p.hull(red,[(24,66,28,7,-23,6),(29,49,25,11,-28,6),(37,29,21,9,-29,6)])
        p.b("Glass.Tinted",(-25,30,6),(37,8.5,25),3)
        for x,z in corners(28,16):
            p.d(GRIP,(-23+x,13,6+z),9.25,7,Z,n=(16,9,4))
            if p.near:p.d(metal,(-23+x,13,6+1.19*z),5.3,2.27,Z,n=11)
    if p.near:
        rubs(p,(-58,39,55.27),(29,3),tin,Z,-8,6)
        for i in range(4):
            p.d("Alloy.Tin",(-56+2.13*sin(i),5.55+2.31*i,-29+i*1.37),10.13,2.55,n=13)


def p_1d0e9702(p):  # Wheelchair with woven cane back, heel boards, push rims and crossed axles
    p.hero=(32,18)
    p.focus((136,634,-103),624,-24,16)
    metal="Alloy.OldNickel"
    frame_="Alloy.Pipe"
    worn="Hide.Tobacco"
    cane="Cloth.Jute"
    p.slab(BOOT,(0,444,11),(452,51,473),37,steps=(4,2,0))
    p.slab(worn,(0,470,32),(454,46,410),54)
    for s in SIGNS:
        x=s*218
        hub=(s*274,298,-143)
        n=p.q(33,18,8)
        rim=p.r(GRIP,hub,304,276,33,X,n=n,start=pi/n,bevel=5)
        rim.transform(lambda x,y,z:(x,0 if y<p.q(2,5,19) else y,z))
        p.d(frame_,(s*244,298,-143),33,137,X,n=(15,7,4))
        p.d(GRIP,(x,83,312),85,41,X,n=(17,10,4)).transform(
             lambda x,y,z:(x,max(1,y),z))
        p.rod(frame_,(x,87,315),(x,472,167),19,n=(9,6,3))
        p.rod(frame_,(x,238,-153),(x,917,-242),17,n=(10,6,3))
        p.d(frame_,(x,907,-289),19,132,Z,n=(10,5,4))
        p.b(worn,(x,649,6),(54,41,409),16,steps=(3,1,0))
        p.rod(metal,(x,406,161),(x,645,161),15,n=(9,5,3))
        p.rod(frame_,(x,396,199),(s*161,128,428),15,n=(9,5,3))
        p.slab("Alloy.Pitted",(s*139,124,447),(191,24,165),18)
        if p.hi:
            p.d("Alloy.Pitted",(x,83,312),55,51,X,n=(14,8,4))
            p.d(BOOT,(x,908,-324),24,114,Z,n=(13,6,4))
            p.t(metal,(s*310,298,-143),255,11,X,n=(33,17,6),m=(6,4,3))
            p.r(metal,hub,282,264,27,X,n=(29,16,6),bevel=0)
            for j in range(p.q(16,8,4)):
                y,z=radial(j,p.q(16,8,4),273)
                p.rod("Alloy.File",(s*267,298+y*.075,-143+z*.075),(s*275,298+y,-143+z),3.65,n=(5,3,3),bevel=0)
                if j%4==0:
                    p.rod("Alloy.Pitted",(s*273,298+y,-143+z),(s*311,298+.94*y,-143+.94*z),7.8,
                          n=(7,4,3),bevel=0)
            p.rod(frame_,(x,411,199),(s*-208,241,-155),13,n=(9,5,3))
            if p.near:
                for a in range(5):
                    p.b(GRIP,(s*139,136,395+24*a),(162,6,7),2,steps=0)
                p.d("Alloy.Pitted",(s*312,298,-143),26,18,X,n=6)
                rubs(p,(x,669.42,36),(23,100),"Hide.Nap",Y,3,5)
    with p.group((0,454,-187),X,-7):
        if p.hi:
            p.border("Timber.Handle",(0,689,-192),443,357,59,23,
                n=(8,5,3),steps=(6,3,1))
        if p.near:
            for i in range(11):
                for d in (0,1):
                    def strip(u,v):
                        x=38.4*(i-5)+(u-.5)*25
                        y=344*(v-.5)
                        z=-194+3*cos(y*pi/27.5+i*pi)*(1-2*d)-16*(1-(x/202)**2)
                        return (x,689+y,z) if not d else (y*1.25,689+x*.82,z-1.1)
                    p.skin(cane if d else "Cloth.Warp",strip,13,2,4)
        else:p.b("Cloth.Grille",(0,689,-192),(437,361,19),43)
    if p.far:
        p.b(frame_,(0,328,-138),(662,22,32),4)
        for s in SIGNS:
            p.b(IRON,(s*275,298,-143),(24,546,17),3)

def p_27e91c5c(p):  # Attic casement, partly opened on its pin hinges. A dirty snow shelf remains on the sill
    p.hero=(32,15)
    p.focus((-178,604,128),1017,33,17)
    outer="Timber.Salt"
    wood="Timber.Plank"
    latch_="Alloy.Pitted"
    for s in SIGNS:
        stile=p.b(outer,(s*562,748,0),(114,1454,159),12,7)
        long_grain(stile,1171)
        mottled(stile,lambda x,y,z:.62-y/1810+.19*sin(y*.009),(.42,.39,.27))
    p.slab("Timber.Beam",(0,54,11),(1367,108,304),19)
    p.b(outer,(0,1437,0),(1089,122,153),15)
    long_grain(p.b(wood,(0,747,-41),(91,1327,99),6),941)
    if p.hi:
        for x in (-505,504):p.b("Timber.Oak",(x,752,72),(35,1377,64),9)
    for s in SIGNS:
        with p.group((s*493,750,93),Y,-31 if s<0 else 0):
            x=253*s
            p.b("Crystal.Optical",(x,749,54),(427,1218,19),9)
            for t in SIGNS:
                long_grain(p.b(wood,(x+t*205,749,48),(65,1264,97),7),791)
                p.b(wood,(x,749+592*t,46),(419,83,98),9)
                if p.hi:
                    p.b("Timber.Birch",(x,749+191*t,62),(401,33,41),7)
                    p.b("Timber.Handle",(x+t*167,752,68),(16,1131,24),6)
            if p.far:p.b(latch_,(s*49,691,115),(42,146,61),5)
            if p.hi:
                p.b(latch_,(s*49,691,95),(48,146,21),8)
                p.d("Alloy.Foxed",(s*49,736,116),17,62,Z,n=(13,8,4))
                p.d("Alloy.Blackened",(s*49,688,141),14,117,Y,n=(16,7,4))
                p.bolts(s*49,691,105.5,25,121,6,"Alloy.Tin")
                if p.near:
                    p.border("Timber.Handle",(x,745,90),418,1204,18,7,n=6,steps=4)
                    rubs(p,(x,148,95),(218,23),"Timber.Scrape",Z,3,7)
        for y in (319,1180):
            p.d("Alloy.Foxed",(s*491,y,87),25,143,Y,n=(20,9,4))
            if p.hi:
                p.b(latch_,(s*503,y,77),(109,93,18),7)
                p.bolts(s*503,y,86,78,63,8,"Alloy.OldNickel")
    if p.hi:
        for j in range(6):
            x=-501+154*j
            p.s("Mineral.Frost",(x,104,-102),(91+41*sin(j*1.72),23.67,47),
                  n=(17,8,4),m=(8,4,3),warp=.05)

def p_4bd8f4b5(p):  # Club stool with a cracked vinyl pad, three bent legs and the host's wired microphone
    p.hero=(27,21)
    p.focus((41,798,43),419,-23,26)
    tube="Alloy.Blackened"
    trim="Alloy.Foxed"
    pad="Hide.Oxblood"
    for j in range(3):
        with p.group(O,Y,j*120+60):
            p.d(GRIP,(0,19,201),22,38,n=(17,9,4))
            p.curve(tube,[(0,34,201),(0,211,195),(0,481,99),(0,752,141)],
                      16,n=(13,7,4),k=(21,10,4))
            if p.hi:
                p.d(trim,(0,58,200),18,57,n=(17,8,4))
                p.b("Alloy.Pitted",(0,712,126),(79,65,58),9,steps=(3,1,0))
                p.bolts(0,716,155,54,34,6,trim)
                p.d("Alloy.Pipe",(0,306,161),19,48,n=(12,6,3))
    p.t("Alloy.OldNickel",(0,306,0),169,12.4,n=(43,21,9),m=(8,5,3))
    p.d("Timber.Ply",(0,734,0),169,42,n=(45,21,8))
    p.r(tube,(0,754,0),185,156,39,n=(45,18,7))
    profile=[(171,766),(183,771),(187,786),(185,801),(177,815),(161,822),
          (142,824),(114,821),(89,819),(43,820)]
    seat=p.l(pad,O,profile if p.hi else [(174,766),(187,799),(159,821)],n=(53,23,8))
    def vinyl(x,y,z):
        a=atan2(x,z)
        k=max(0,1-abs(y-803)/22)
        return x,y+k*(1.8*sin(22*a)+cos(37*a))+2*sin(.023*z+.04*x),z
    seat.transform(vinyl)
    mottled(seat,lambda x,y,z:.43+.36*cos(y*.1)+.22*sin(x*.042+z*.012),(.44,.42,.33))
    if p.hi:
        p.t("Hide.Charred",(0,797,0),185.6,3.2,n=(49,22,7),m=(7,4,3)).transform(vinyl)
        if p.near:
            with top_print(p,seat):
                for j in range(8):
                    p.skin("Hide.Nap",lambda u,v:(31+66*u+j*3, .23,92+23*u+v*(2+2*sin(u*3))
                            +j*2.55+4*cos(u*14+j)),3,11,.94)
    with p.group((0,848,0),Y,18):
        p.l("Metal.Grey",(0,841,0),[(13,-105),(16,-96),(19,26),(22,65)] if p.hi
              else [(14,-105),(22,65)],X,n=(21,9,4))
        p.s("Alloy.Woven",(79,848,0),(36,31,31),n=(24,12,5),m=(15,7,3))
        if p.hi:
            p.t(tube,(81,848,0),30,2,X,n=(27,13,5),m=(7,4,3))
            p.b("Resin.Polish",(4,858,0),(26,9,13),3,steps=2)
        p.curve("Rubber.Fretted",[(-99,841,0),(-294,847,2),(-185,747,12),(-229,611,83)],
                5.6,n=(8,5,3),k=(24,11,4))
        if p.hi:
            p.rod("Rubber.Soot",(-228,614,81),(-239,580,99),9,n=(14,7,4))
            p.rod("Alloy.File",(-238,582,98),(-246,553,113),4.2,n=(12,6,4))

def p_a6bb224f(p):  # Paris café table, cast pedestal with splayed feet, paired cups and one coffee ring
    p.hero=(27,25)
    p.focus((0,786,7),606,-22,35)
    stone="Stone.Tuff"
    legs="Alloy.Blackened"
    trim="Alloy.Foxed"
    for i in range(3):
        with p.group(O,Y,i*120+2):
            p.d(legs,(0,17,289),35,34,n=(15,7,4))
            p.curve(legs,[(0,28,288),(0,97,271),(0,37,108),(0,174,24)],
                  (22,32),n=(14,7,4),k=(20,9,4))
            if p.hi:
                p.s(trim,(0,44,277),(32,23,42),n=(11,6,4),m=(7,4,3))
    profile=[(32,82),(59,106),(62,134),(57,150),(49,192),(61,233),(51,271),
             (34,311),(28,436),(33,587),(48,624),(53,656),(91,693),(127,699),(125,731)]
    p.l(legs,O,profile if p.hi else [(55,96),(58,242),(32,316),(34,623),(125,731)],
          n=(31,15,7),bands={1:trim,5:trim,9:trim,11:"Alloy.Pitted"})
    p.d(stone,(0,744,0),347,43,n=(57,25,12))
    if p.hi:p.t("Alloy.OldNickel",(0,742,0),345,(7.65,21),n=(51,24,6),m=(7,4,3))
    for s in SIGNS:
        x,z=143*s,66*s
        glaze="China.Bone"
        p.d(glaze,(x,771,z),73,12,n=(24,13,6))
        p.l(glaze,(x,0,z),[(20,776),(26,782),(34,795),(40,831),(38,836),
                (35,836),(31,802),(21,786)] if p.hi else [(24,776),(40,835)],
                n=(29,14,6))
        if p.hi:
            p.t(glaze,(x+s*41,813,z),18,5.88,Z,n=(22,10,5),m=(8,4,3))
            p.d("Organic.Roast",(x,817 if s>0 else 808,z),34,9,n=(26,12,6))
            p.t(glaze,(x,778,z),68,4.5,n=(25,12,5),m=(6,4,3))
            if p.near:
                p.t("China.Cobalt",(x,827,z),39.3,1.94,n=26,m=5)
        if p.near and s>0:
            p.rod("Metal.Grey",(x-89,781.4,z+41),(x+27,782,z+52),3.36,n=9)
            p.s("Alloy.File",(x+37,782,z+55),(21,4,12),n=14,m=7)
    if p.near:
        for i in range(2):
            p.t("Oxide.Wash",(1+i,765.66,-97+i),52+i*3,(1.74,.69),n=46,m=5)
        rubs(p,(27,765.55,124),(126,9),"Stone.Chalk",Y,33,6)

def p_e67426fc(p):  # Painted door casing with hinge leaves, little pencil ticks and a sequence of birthdays
    p.hero=(23,13)
    p.focus((-481,1428,101),774,-18,10)
    coat="Paint.Cream"
    wood="Timber.Birch"
    ink="Paper.Carbon"
    for s in SIGNS:
        x=462*s
        upright=p.b(wood,(x,1031,-17),(81,2062,158),11,6)
        long_grain(upright,1341)
        p.b(coat,(x,1039,67),(129,2078,39),12,7)
        p.b("Paint.SageMilk",(x+57*s,1036,81),(24,2072,34),9)
        if p.hi:
            p.b("Timber.Maple",(s*425,1036,7),(34,2072,39),7)
            p.b("Paint.Cream",(x,108,87),(147,215,32),9)
            p.b("Paint.SageMilk",(x,203,103),(142,18,24),7)
            p.bolts(x,971,86.5,89,1368,5.3,"Alloy.Tin")
            for j in range(3):
                y=307+j*711
                if s<0:
                    p.b("Alloy.Foxed",(-414,y,20),(32,141,66),8)
                    p.d("Alloy.OldNickel",(-394,y,51),14,134,n=(18,8,4))
                    if p.near:
                        for dy in (-36,23):p.d("Oxide.Crust",(-394,y+dy,51),14.84,26,n=13)
                elif j==1:
                    p.b("Alloy.Pitted",(418,y,21),(15,113,69),5)
                    p.b("Hide.Charred",(409,y,24),(7,62,28),4)
        if p.near:
            for j in range(6):
                y=119+j*117
                rubs(p,(x+19*s,y,103 if j==0 else 86.5),(38,5),"Timber.Scrape",Z,9*j-11,4)
    p.b(wood,(0,2075,-17),(1052,116,157),14)
    p.b(coat,(0,2090,77),(1094,139,48),11)
    p.b("Paint.SageMilk",(0,2154,84),(1139,41,79),14)
    if p.hi:
        for j,h in enumerate((1124,1212,1271,1359,1424,1554,1631,1693,1731,1788)):
            mat=[ink,"Pigment.Print","Paint.Midnight",ink][j%4]
            a=2.71*sin(4*j+.21)
            p.b(mat,(-453,h,86.71),(78+9*sin(j*3.41),5.3,2.22),2,roll=a,steps=(1,0,0))
            if p.near:
                imprint(p,(-453,h+21,86.66),str([6,7,8,9,10,12,13,14,15,17][j]),24,mat,Z,a)
                p.b(ink,(-417,h-1,86.62),(5,21,2),1,roll=j*3-12,steps=1)
        if p.near:
            imprint(p,(-458,1871,86.51),"18",32,ink,Z,-3)
            p.b(ink,(-455,1844,86.76),(92,6,2),2,roll=-1,steps=1)


def p_3433b8cc(p):  # Bridesmaid fitting gown, pinned hem, pleated skirt, crossover bodice and a gathered waist sash
    p.hero=(17,15)
    p.focus((0,1092,82),663,-15,11)
    rose="Cloth.Rose"
    trim="Cloth.Plum"
    k=p.q(57,29,10)
    sections=[]
    rows=[(0,416,257,1),(35,409,251,.95),(117,386,232,.92),(297,323,187,.89),
       (560,274,146,.71),(803,218,113,.58),(926,166,88,.48),(965,155,79,.46)]
    for y,w,d,gather in loft_spline(rows,p.q(4,1,1)):
        ring=[]
        for i in range(k):
            a=i*TAU/k
            f=sin(a*11+y*.0013)+.48*cos(a*14-y*.0003)+.21*sin(24*a)
            z=d*cos(a)*(1+gather*.113*f)
            x=w*sin(a)*(1+gather*.093*f)
            ring.append((x*(1.09 if p.far else 1)-11*cos(y*.009),max(0,y+min(1,y/29)*(5*cos(7*a)+4*sin(9*a))),z*(1.047 if p.far else 1)))
        sections.append(ring)
    if p.far:
        skirt=star_caps(p.loft(rose,sections,crease=84,bands={0:trim}))
    else:
        lining=[[(x*.95,y,z*.934) for x,y,z in row]
                 for row in reversed(sections[::p.q(2,1,1)])]
        skirt=closed_loft(p,rose,sections+lining,bands={0:trim,len(sections)+len(lining)-1:trim},
                            crease=82)
    mottled(skirt,lambda x,y,z:.39+.17*cos(x*.043+y*.003)+.37*max(0,1-y/113),(.51,.35,.34))
    bodice=garment(p,rose,[(922,0,0,163,95),(991,1,0,159,92),(1073,0,2,183,101),
                (1152,0,6,216,113),(1204,0,2,211,106),(1251,0,0,199,93)],
                n=(31,16,6),fold=.046)
    garment(p,trim,[(905,0,0,180,109),(944,0,2,177,110),(985,0,0,174,108)],
        n=(30,13,5),steps=(2,1,1),fold=.028)
    for s in SIGNS:
        p.curve("Timber.Handle",[(0,1426,0),(s*68,1405,-3),(s*169,1375,1),(s*211,1360,0)],
                    (16,12),n=(9,6,3),k=(10,6,2))
        ribbon(p,[(s*157,1212,48),(s*158,1427 if p.hi else 1456,89),(s*156,1437 if p.hi else 1466,-76),(s*154,1199,-42)],
               41,9,rose,X,twist=s*.08,k=(20,9,3),cols=(4,3,2))
        if p.hi:
            with surface_print(p,bodice,0):
                p.skin("Cloth.Rose",lambda u,v:(s*(-115+239*v+46*u),1001+232*v-26*u,2.01 if s>0 else 1),
                     (17,8,3),(6,4,2),7,edge=trim)
    p.curve("Alloy.OldNickel",[(0,1421,0),(0,1489,0),(-38,1462,0),(-38,1503,0),
               (-38,1563,0),(38,1553,0),(38,1502,0)],6.64,n=(9,5,3),k=(14,8,3))
    if p.hi:
        p.s(trim,(-121,946,72),(45,42,41),n=(15,9,5),m=(9,5,3),warp=.04)
        ribbon(p,[(-128,938,99),(-173,812,164),(-101,774,146),(-166,606,185)],
            54,7,trim,X,twist=.29)
        if p.near:
            with surface_print(p,skirt,0):
                for j in range(7):
                    x=-178+51*j
                    y=62+8*sin(j*2.5)
                    p.b("Alloy.OldNickel",(x,y,2),(3.34,26,6),1.61,roll=7,steps=1)
                    p.s("China.Bone",(x,y+11,4.3),(5.82,5.91,5.91),n=7,m=4)

def p_644c8c5d(p):  # End-of-April pineapple tin with dated lid, scuffed lithograph and rolled seams
    p.hero=(21,35)
    p.focus((2,97,2),111,-27,46)
    tin="Alloy.OldNickel"
    bare="Alloy.Tin"
    green="Paint.English"
    pulp="Paint.Ochre"
    prof=[(32,3),(38,3),(41,0),(43,0),(44,1.3),(44,3.4),(42,6),(42,11),
          (42.7,12),(42.6,91),(42,93),(42,97),(43.7,98),(44,101),(42.5,103),
          (40.3,102.3),(39,99),(37,98.4)]
    if p.far:prof=[(33,2),(41,0),(44,0),(42,11),(42.6,92),(44,102),(36,99)]
    body=p.l(tin,O,prof,n=(59,23,11),bands={3:bare,8:"Paper.Tide",12:bare,15:"Alloy.Pitted"})
    mottled(body,lambda x,y,z:.76-y/123+.25*cos(x*.18+z*.16),(.51,.43,.29))
    if p.hi:
        for y in (13.3,90):
            p.t(green,(0,y,0),42.66,(.58,3.1),n=(43,19,5),m=(6,4,3))
        for y in (8,95,6.4):
            p.t("Alloy.Pitted",(0,y,0),42.2,.6,n=(46,19,6),m=(5,4,3))
        p.t("Alloy.File",(0,98.45,0),34,.58,n=(47,21,6),m=(6,4,3))
        p.t("Alloy.Foxed",(0,2.9,0),31.1,.79,n=(43,18,6),m=(6,4,3))
        p.d("Alloy.Tin",(0,99,-10),3.8,2.86,n=(19,8,4))
        p.b("Alloy.Tin",(0,99.67,-14),(8,13,2.3),3,axis=Y)
        p.t(bare,(0,100,-21),8.9,(2.73,1.48),n=(25,12,5),m=(8,4,3))
        with surface_print(p,body,0):
            p.skin(pulp,lambda u,v:((u-.5)*(24+11.8*sin(v*pi)),29+33*v,.55),11,10,1.41)
            for j in range(5):
                p.skin(green,lambda u,v:(j*3-6+v*(j-2)*5+(u-.5)*(6-4.8*v),
                      60+.25*j+(19-2.4*abs(j-2))*v,.94),6,3,2.29)
            if p.near:
                for s in SIGNS:
                    for i in range(3):
                        p.skin("Paint.Havana",lambda u,v:((u-.5)*25,
                              37+.29*s+7.13*i+v*1.09+(u-.5)*s*15,1.19),2,11,.63)
                imprint(p,(0,21,.018),"PINEAPPLE",5.81,green,Z,0)
        imprint(p,(0,98.49,12),"01 MAY",8.6,INK)
        if p.near:
            rubs(p,(18,98.4,-3),(17,2),bare,Y,21,5)
            for i in range(6):
                x,z=radial(i,63,42.85,1.12)
                p.s("Oxide.Crust",(x,4.9,z),(1.71,1.66,2.3),n=7,m=4)

def p_5af265ab(p):  # Memory treatment fabric cap with contact snaps and a gathered cascade of insulated leads
    p.hero=(29,26)
    p.focus((16,104,54),168,-18,33)
    shell="Cloth.Duck"
    trim="Cloth.Night"
    metal="Alloy.Tin"
    d=[(82,0),(93,0),(97,4),(99,18),(99,44),(96,65),(90,82),(81,97),
       (69,109),(54,118),(37,124),(21,128),(8,129),(7,122),(32,119),(55,110),
       (72,93),(86,69),(91,42),(90,17),(80,11)]
    if p.far:d=[(82,0),(98,0),(99,51),(80,97),(53,118),(11,128),(8,120),(71,84),(89,24)]
    cap=p.l(shell,O,d,n=(43,21,9),loop=True,bands={0:trim,1:trim,2:trim,18:trim,19:BOOT})
    cap.transform(lambda x,y,z:(x*.97,y,1.08*z+3*sin(y*.016)))
    mottled(cap,lambda x,y,z:.63-.44*y/129+.31*cos(z*.11+x*.028),(.56,.39,.27))
    p.b("Resin.Polish",(0,41,-102),(61,43,39),9)
    p.curve("Rubber.Soot",[(0,43,-113),(33,47,-251),(131,11,13),(184,11,52)],
                 7.8,k=(31,13,5),n=(11,7,4))
    p.b("Rubber.Case",(189,12,54),(38,24,27),5)
    if p.hi:
        for j in range(9):
            a=j*TAU/9+.056
            x,z=sin(a),cos(a)
            y=53+23*(j%2)
            r=97 if j%2==0 else 91
            c=(x*r*.97,y,z*r*1.08+2.6)
            axis=unit((x,.23+j%2*.21,z))
            p.d("Rubber.Soot",c,16,9,axis,n=(13,7,4))
            p.d(metal,add(c,mul(axis,6.2)),10.5,7,axis,n=(14,7,4))
            lead=[add(c,mul(axis,8.1)),(131*x,y+42,144*z),(47*x,164,31*z-13),
                  (x*11,138,-45),(x*4,123,-97),(x*25,68,-132),(x*21,47,-114)]
            p.curve(["Cloth.Melon","Cloth.Strap","Twine.Crimson","Rubber.Fretted"][j%4],lead,
                     2.51,n=(7,4,3),k=(13,6,3))
        p.b("Alloy.Pitted",(209,13,54),(13,18,25),3)
        p.b("Metal.Grey",(0,132,-41),(33,31,31),8)
        if p.near:
            p.t("Alloy.OldNickel",(0,23,0),98,2.43,n=43,m=6).transform(
                lambda x,y,z:(x*.97,y,z*1.08+1))
            for i in range(5):
                p.d("Alloy.File",(218,12,45+i*4.5),1.5,11,X,n=7)
            for s in SIGNS:
                p.b("Cloth.Warp",(s*93,21,13),(22,31,38),5)
                p.d("Alloy.Pitted",(s*106,21,14),9,7,X,n=9)
    else:
        p.d(metal,(-106,44,0),13,29,X,n=6)
        p.b(metal,(214,12,54),(17,14,21),2)
        p.b(trim,(0,122,0),(51,53,65),7)

def p_8a432b1b(p):  # Coin jukebox, backlit selection window, dog-eared title cards and curved speaker grille
    p.hero=(26,17)
    p.focus((51,914,236),723,-19,21)
    wood="Timber.Walnut"
    trim="Alloy.OldNickel"
    light="Light.NeonMilk"
    band="Paint.Garnet"
    p.slab("Hide.Charred",(0,77,0),(677,154,532),74)
    profile=[(-223,657,1161,211,0,654),(-151,705,1207,241,0,666),
            (115,726,1221,237,0,683),(198,687,1187,220,0,667)]
    housing=p.hull(wood,profile,Z,steps=(8,4,1))
    long_grain(housing,934)
    p.b(band,(0,684,177),(685,1174,211),193,53,steps=(9,4,1))
    p.b("Metal.Grey",(0,677,254),(581,1052,139),153,34,steps=(8,3,1))
    p.b("Cloth.Grille",(0,447,315),(491,511,42),98,steps=(6,2,0))
    p.b("Glass.Smoke",(0,970,286),(515,446,117),116,27,steps=(7,3,1))
    p.b("Resin.Polish",(0,719,334),(612,151,97),27)
    if p.hi:
        p.border(trim,(0,687,284),616,1104,169,23,n=(8,5,3),steps=(8,4,1))
        p.border("Light.NeonRose",(0,676,292),653,1143,194,13,n=(7,4,3),steps=(9,3,1))
        p.border("Alloy.Blackened",(0,990,336),471,355,104,16,n=(7,4,3),steps=(7,3,1))
        for s in SIGNS:
            p.b(light,(s*259,455,331),(31,395,36),14,steps=(3,1,0))
            p.b("Alloy.Foxed",(s*181,1015,345),(66,111,21),15,steps=(3,1,0))
            p.b(INK,(s*181,1024,357),(9,68,7),4,steps=(1,0,0))
        p.b(light,(0,1094,346),(231,63,12),16)
        imprint(p,(0,1093,352.3),"A 09",33,"Pigment.Print",Z,0)
        for i in range(3):
            for j in range(3):
                p.b(["Paper.Tide","Paper.Aged","Paper.Return"][(i+j)%3],
                    (-131+131*i,836+44*j,345),(119,38,13),4,steps=(1,0,0))
                if p.near:
                    p.b("Paper.Carbon",(-131+131*i,836+44*j,351.9),(77,5,3),1,steps=0)
        for j in range(13):
            p.b("Paint.Cream" if j%4 else "Paint.Burgundy",(-246+41*j,718,390),
                      (33,77,45),6,steps=(2,1,0))
        p.b("Alloy.Blackened",(0,614,-234),(517,745,41),21)
        p.bolts(0,614,-254.5,453,691,13,IRON,BACK)
        for j in range(-2,3):
            p.b(trim,(71*j,448,339),(11,423-27*j*j,21),5,roll=6*j,steps=(2,1,0))
        p.d("Metal.Grey",(0,441,349),75,25,Z,n=(24,12,6))
        p.d("Alloy.Foxed",(0,441,361),59,13,Z,n=(18,10,6))
        if p.near:
            rubs(p,(56,663,382.5),(96,16),"Resin.Moulded",Z,9,6)
            for j in range(6):
                p.b("Alloy.Pipe",(0,379+41*j,-256),(368,17,12),6,steps=1)
    else:
        p.b("Paper.Tide",(0,912,351),(388,182,44),11)
        p.b(COAL,(0,605,-228),(441,616,41),14)
        p.b(BONE,(0,721,387),(519,71,42),9)

def p_3722c162(p):  # First paper anniversary clue, broken seal and a folded note sliding out
    p.hero=(21,52)
    p.focus((-19,6,-23),189,5,69)
    paper="Paper.Ivory"
    ink="Pigment.Print"
    p.slab("Paper.Tide",(0,.57,21),(197,1.14,111),4)
    def flap(u,v):
        return ((u-.5)*(195-186*v),.64+3.51*v+.41*sin(pi*u),-33-78*v)
    p.skin(KRAFT,flap,(8,4,2),(13,6,3),1.21,edge="Paper.Fuzz")
    with p.group((0,2,-26),Y,-5):
        p.slab("Paper.Tide",(0,2,-22),(172,1.84,105),3)
        p.slab(paper,(0,3.22,-22),(171,1.11,99),3)
        if p.hi:
            imprint(p,(-3,3.78,-51),"CLUE 1",15.7,INK)
            p.slab(ink,(0,3.86,-35),(137,.48,1.5),.52)
            if p.near:
                for j in range(4):
                    p.skin("Paint.Midnight",lambda u,v:(-64+104*u+4*sin(j),3.88,
                     -23+j*7+v*.81+1.56*sin(u*67+3*j)*cos(u*11)),2,39,.47)
    for s in SIGNS:
        p.skin(paper,lambda u,v:(s*(97-97*u),4.1+.37*u*s,-33+u*67+v*(109-105*u)),
               (7,3,2),(17,7,4),1.19)
    pocket=p.skin("Paper.Return",lambda u,v:((u-.5)*196,
            5.37+1.8*(1-v)*sin(pi*u),76-v*(8+69*sin(pi*u)**.74)),
            (10,5,3),(26,12,5),1.58,edge="Paper.Cut")
    # Attached red wax left on the lower half of the flap.
    p.d("Paint.Carmine",(0,7.77,19),16,4.33,n=(41,17,7))
    if p.hi:
        p.t("Paint.Wine",(0,9.83,19),14,(2.3,1.77),n=(31,13,5),m=(8,4,3))
        p.b("Paint.Burgundy",(0,10.1,19),(4,19,1.22),1.4,axis=Y)
        if p.near:
            with top_print(p,pocket):
                imprint(p,(0,.06,49),"PAPER",13,ink)
                p.skin(ink,lambda u,v:(-44+88*u,.057,60+v*.89),3,24,.49)
            p.s("Paint.Carmine",(-14,7.42,21),(5.4,1.71,4.91),n=14,m=7,warp=.044)
            p.s("Paint.Carmine",(7,7,37),(3.1,1.09,4.42),n=14,m=7,warp=.044)
    else:p.d(ink,(0,10.04,19),13,2.9,n=6)


def p_016f036c(p):  # Black bin bag strained around an old frame and a discarded cushion, knotted at one corner
    p.hero=(28,26)
    p.focus((93,482,64),477,-28,24)
    film="Film.Refuse"
    other="Rubber.Case"
    points=[(0,171,123,0),(27,237,155,-2),(85,256,191,7),(146,251,184,6),
         (208,229,180,-4),(277,240,167,-5),(337,191,146,-12),(388,153,109,-17),
         (430,142,91,-27),(465,116,73,-18)]
    m=p.q(61,29,9)
    layers=[]
    for y,w,d,cx in loft_spline(points,p.q(4,2,1)):
        ring=[]
        for i in range(m):
            a=i*TAU/m
            k=sin(a*10+.007*y)+.64*sin(a*17-.0093*y)+.47*cos(a*23+y*.012)
            f=sin(a*3+.002*y)+.32*cos(.033*y+a*5)
            def blunt(v):return (1 if v>0 else -1)*abs(v)**.83
            amp=.044+.065*(y/464)**3
            ring.append((cx+w*blunt(sin(a))*(1+amp*k+.1*f),
               y+min(y/65,1)*(sin(6*a+y*.01)*6+2*sin(18*a)+.08*y*sin(a)),
               d*blunt(cos(a))*(1+amp*k+.085*f)))
        layers.append(ring)
    layers.append([(x*.935,y-6,z*.92) for x,y,z in layers[-1]])
    layers.append([(x*.97,y*.89,z*.97) for x,y,z in layers[-1]])
    bag=star_caps(p.loft(film,layers,crease=63,caps=(film,BOOT)))
    if p.far:bag.transform(lambda x,y,z:(x*1.075,y,z*1.082))
    mottled(bag,lambda x,y,z:.31+.18*cos( .031*y+x*.029)+.34*sin(.057*x+z*.014)+.19*cos(.079*z+.046*y),(.39,.3,.24))
    with p.group((-45,447,0),Z,-14):
        p.b("Timber.Salt",(-45,442,-17),(156,161,27),9)
        p.b("Paper.Tide",(-45,453,-3),(137,112,8),6)
        if p.hi:
            p.border("Timber.Oiled",(-45,451,1),143,119,17,8,n=(7,4,3))
            p.b("Paper.Teal",(-54,456,1),(67,74,5),9)
    p.s("Cloth.Plum",(12,411,51),(78,84,52),n=(24,12,6),m=(13,7,3),warp=.054)
    p.s(film,(92,470,0),(47,44,51),n=(23,10,5),m=(11,6,3),warp=.06)
    for s in SIGNS:
        if p.far:
            p.t(film,(123,461,49*s),47,17,Z,n=6,m=3)
            continue
        ribbon(p,[(69,454,s*11),(172,575,s*92),(191,394,s*159),(91,461,s*24)],
               (46,24),4.55,film,(0,.6,.8*s),twist=p.q(1.07,.81,.11)*s,bow=.08,
               k=(27,13,5),cols=(7,4,2),edge=other)
    if p.near:
        for i in range(6):
            a=i*TAU/6
            p.curve(film,[(84,451,32*cos(a)),(127,515,12),(166,417,65*cos(a)),
                (94,438,21*sin(a))],2.7,k=11,n=6)

def p_ce4c4dba(p):  # Lowball glass, ground foot, cut flutes, one melting ice cube and a shallow pour
    p.hero=(25,27)
    p.focus((3,54,5),115,-18,41)
    crystal="Crystal.Flint"
    whiskey="Liquid.Malt"
    # Keep a thick transparent floor with a raised punt and thin polished rim.
    profile=[(15,2),(29,1.9),(32,.53),(33.3,0),(36.2,0),(38,1.44),(38.7,3.6),
             (39,17),(39.3,29),(40,42),(41.4,63),(42,77),(42.3,86),
             (42,89.4),(41.2,90.1),(40.1,90.1),(39.4,89.4),(39.3,86),
             (37,52),(35.9,25),(35.5,18),(34,15),(30,14.5),(19,14)]
    if p.far:profile=[profile[j] for j in [0,3,4,7,11,14,16,19,21,23]]
    glass=p.l(crystal,O,profile,n=(121,39,12))
    if p.near:
        def flute(x,y,z):
            a=atan2(x,z)
            r=hypot(x,z)
            factor=1-min(1,max(0,(63-y)/26))*min(1,max(0,(r-36.1)/2))
            k=1-.044*max(0,cos(a*15+.09))**1.6*(1-factor)
            return x*k,y,z*k
        glass.transform(flute)
    contents=p.l(whiskey,O,[(24,14.3),(33,15.1),(35.68,18.3),(36.1,29),
                  (36.73,45),(35.9,45.46),(33.76,44.29),(19,44.18)]
                  if p.hi else [(34,14),(36.5,45)],n=(59,22,7))
    mottled(contents,lambda x,y,z:.72-y/71,(.62,.29,.14))
    with p.group((1,47,0),Y,19):
        with p.group((1,47,0),X,14):
            ice=p.b("Ice.Clear",(1,47,0),(42,44,42),8,5,steps=(7,3,1))
            star_caps(ice)
            ice.transform(lambda x,y,z:(x+.68*sin(y*.27+z*.17),y+.79*sin(x*.22+z*.041),
                      z+.52*cos(y*.23+x*.13)))
            if p.near:
                for j in range(12):
                    p.s("Glass.Opal",(6*cos(j),41+1.27*j,21+.28*sin(j)),(.83,.92,.96),n=7,m=4)
    if p.near:
        with surface_print(p,glass,0):
            for i in range(16):
                p.s("Crystal.Optical",(-9+19*sin(i*.72),35+1.66*i,.14),
                  (1.12,1.47+1.12*sin(i*2.31),.86),n=9,m=5)


def p_d0319107(p):  # Direct-drive night club deck with a record cued, pitch control, spindle and articulated tone arm
    p.hero=(28,37)
    p.focus((109,95,21),264,14,32)
    trim="Alloy.OldNickel"
    black="Alloy.Blackened"
    mat="Resin.Polish"
    platter=(-49,0,2)
    p.pads((0,11,0),(361,267),32,22)
    p.slab("Rubber.Case",(0,39,0),(447,52,349),25)
    plinth=p.slab("Metal.Grey",(0,71,0),(456,31,357),21)
    mottled(plinth,lambda x,y,z:.47+.22*sin(.034*x+.026*z),(.46,.44,.39))
    p.l(black,platter,[(135,85),(154,86),(157,91),(157,98),(155,101),(152,104)] if p.hi
            else [(151,86),(156,104)],n=(55,26,11),bands={2:trim})
    grooves=[(142,104),(150,105),(150,107),(146,107.5)]
    if p.near:
        for r in (139,117,94,73,59):
            grooves.extend([(r+1.37,107.6),(r,107.84),(r-1.16,107.62)])
    p.l("Vinyl.Groove",platter,grooves+[(50,107.74)],n=(58,28,10),
            bands={4:mat,7:mat,10:mat,13:mat,16:mat})
    p.d("Paper.Ruby",(-49,108,2),51,1.16,n=(35,15,6))
    p.d(trim,(-49,111,2),5,13,n=(14,7,4))
    p.d("Alloy.Pitted",(157,98,-89),43,36,n=(25,11,5))
    p.d(black,(157,132,-89),29,48,n=(23,11,5))
    p.curve(trim,[(157,151,-89),(160,159,-15),(35,144,34),(52,131,97)],
            6,n=(13,7,4),k=(25,12,4))
    p.b(black,(51,129,105),(21,21,39),4)
    p.d("Resin.Moulded",(153,152,-126),19,61,Z,n=(18,9,4))
    if p.hi:
        p.b("Paint.Cream",(52,116,113),(13,12,21),2)
        p.d(IRON,(52,112,116),2.78,9,Y,n=(9,5,3))
        p.d("Alloy.Tin",(157,142,-89),23,67,X,n=(16,7,4))
        p.t("Paper.Kraft",(-49,108.47,2),45,1.7,n=(33,14,5),m=(6,4,3))
        p.b(INK,(180,87,61),(29,5,157),6,axis=Z,steps=(3,1,0))
        p.b(trim,(180,97,73),(38,19,17),4)
        p.d("Light.NeonRose",(180,88,152),5.42,6,n=(11,7,4))
        p.b("Alloy.File",(-180,91,133),(58,16,48),4)
        p.d(black,(-176,94,-127),23,23,n=(20,10,4))
        if p.near:
            imprint(p,(-49,108.6,-19),"B 02",13,"Paper.Cut")
            for i in range(10):
                p.slab("Paint.Cream",(154,86.71,-12+16*i),(9 if i%2 else 16,1.42,1.87),.64,steps=1)
            rubs(p,(-182,99,136),(34,4),"Alloy.Pitted",Y,33,4)

def p_7e99b4e9(p):  # Rooftop cabaret windmill, four lattice sails and a pressed conical roof
    p.hero=(24,14)
    p.focus((506,4585,1472),4112,26,18)
    paint="Paint.Carmine"
    trim="Paint.Garnet"
    roof="Alloy.Pitted"
    p.d("Stone.Shale",(0,157,0),1650,314,n=(36,18,8))
    body=p.l(trim,O,[(1428,241),(1451,412),(1395,512),(1028,3962),(1012,4261),
            (1109,4332)] if p.hi else [(1451,238),(1056,4332)],n=(39,19,9))
    mottled(body,lambda x,y,z:.41+.23*sin(.006*x+.004*z)+.36*cos(.002*y+.01*x),(.42,.33,.32))
    p.l(roof,O,[(1243,4271),(1298,4396),(1173,4471),(219,5524),(75,5556)]
             if p.hi else [(1288,4280),(115,5588)],n=(35,15,7))
    p.d("Alloy.Pipe",(0,3906,973),329,1249,Z,n=(22,11,5))
    p.d(trim,(0,3906,1627),398,391,Z,n=(23,11,5))
    for j in range(4):
        with p.group((0,3906,1631),Z,90*j+27):
            p.b(paint,(0,5546,1631),(231,3439,134),46,steps=(2,1,0))
            p.b(trim,(681,5892,1631),(116,2636,166),19,steps=(2,1,0))
            if p.hi:
                for i in range(11):
                    p.b(paint,(351,4621+253*i,1651),(722,94,122),16,steps=(1 if i in (0,5,10) else 0,0,0))
                p.b("Paint.Burgundy",(361,5897,1651),(63,2573,127),15,steps=(2,1,0))
                if p.near:
                    for i in (0,3,6,9):
                        p.d("Light.NeonMilk",(6,4664+253*i,1713),58,57,Z,n=8,bevel=0)
                    rubs(p,(9,5784,1698),(124,21),"Timber.Scrape",Z,71,6)
            else:
                p.b(paint,(351,5910,1651),(722,221,122),16)
    if p.hi:
        p.t("Alloy.Blackened",(0,2216,0),1194,62,n=(37,17,6),m=(6,4,3))
        p.d("Alloy.Foxed",(0,3906,1846),204,133,Z,n=(22,10,6))
        for i in range(8):
            with p.group(O,Y,45*i):
                p.b("Alloy.Blackened",(0,1581,1284),(479,838,144),114,steps=(3,1,0))
                p.b("Light.Amber",(0,1581,1350),(343,694,56),85,steps=(3,1,0))
        if p.near:
            for i in range(19):
                with p.group(O,Y,i*360/19):
                    p.rod("Paint.Burgundy",(0,489,1395),(0,3928,1032),16,n=6,bevel=0)
                    p.rod("Alloy.Foxed",(0,4467,1161),(0,5512,216),19,n=5,bevel=0)
            p.t("Alloy.Pitted",(0,599,0),1392,44,n=37,m=5)
            for j in range(8):
                x,y=radial(j,8,305)
                p.d("Alloy.Pipe",(x,3906+y,1822),47,87,Z,n=6)

def p_6632ec30(p):  # Video call camera on a hinged monitor clip, status diode, twin mics and kinked rubber cord
    p.hero=(24,19)
    p.focus((3,46,23),81,-15,19)
    black="Rubber.Case"
    rim="Resin.Moulded"
    plate="Metal.Grey"
    p.slab(black,(0,4.45,-13),(72,8.9,76),8)
    p.slab("Rubber.Fretted",(0,8.8,-34),(68,3.81,22),4)
    p.b(rim,(0,16,16),(61,23,21),5)
    p.d("Alloy.Pitted",(0,22,8),9.3,76,X,n=(28,11,5))
    p.b("Resin.Smoke",(0,26,7),(45,21,19),5)
    body=p.hull(rim,[(-16,64,22,9,0,46),(-12,86,31,13,0,45),
          (-4,103,35,16,0,45),(12,105,36,17,0,45),(17,98,32,15,0,45)],
          Z,steps=(7,3,1))
    mottled(body,lambda x,y,z:.54+.2*sin(y*.29+x*.035),(.57,.59,.61))
    p.b(plate,(0,45,16),(96,30,6),14)
    lens(p,(0,45,18),14,13,Z,"Metal.BlackOxide","Optics.Iris","Alloy.OldNickel")
    p.curve(GRIP,[(17,44,-12),(12,35,-71),(74,20,-29),(66,4,-2)],
           2.57,k=(27,13,5),n=(12,7,4))
    p.b(black,(65,5,-2),(11,9,19),3)
    p.b("Alloy.File",(65,5,12),(10,4,11),1.42)
    if p.hi:
        for s in SIGNS:
            p.b("Alloy.Woven",(s*36,45,19.63),(14,19,3.36),6)
            p.d("Resin.Polish",(s*38,22,8),6.5,4.12,X,n=(17,8,4))
            if p.near:
                for j in range(4):
                    p.b(black,(s*36,39.7+j*3.3,21.27),(14,1.13,.87),.41,steps=1)
                p.screw((s*24,45,-16),1.86,BACK,"Alloy.Tin")
        p.d("Light.Phosphor",(22,45,19),1.94,2.16,Z,n=(13,6,4))
        p.b(black,(16,44,-19),(10,10,16),3.6)
        if p.near:
            for i in range(3):
                p.b(black,(64.5,6.53,8+i*3),(7,1.6,1.5),.49,steps=1)
            rubs(p,(-11,8.89,-7),(32,3),"Alloy.Pitted",Y,8,6)

def p_53c84e40(p):  # Pinned dressmaker's form, marked centre, princess seams, belted waist and turned wooden foot
    p.hero=(23,15)
    p.focus((42,1214,122),496,-26,18)
    wood="Timber.Fingerboard"
    metal="Alloy.OldNickel"
    fabric="Cloth.Jute"
    p.l(wood,O,[(241,0),(257,6),(264,23),(261,39),(214,52),(181,61),(103,67),
             (91,91),(59,125),(58,192),(39,219),(38,398),(56,447),(36,491)]
             if p.hi else [(251,0),(261,42),(84,78),(44,132),(34,479)],
             n=(38,19,8),bands={1:"Timber.Handle",6:"Timber.Walnut",9:"Alloy.Foxed"})
    p.d(metal,(0,617,0),23,342,n=(19,11,4))
    p.d("Alloy.Pitted",(0,735,0),62,69,n=(22,12,4))
    stations=[(752,176,123,0),(784,191,142,2),(882,206,148,-3),(972,190,129,-6),
           (1067,155,106,-11),(1115,142,102,-7),(1193,150,113,-1),
           (1249,165,128,12),(1321,191,146,24),(1372,184,119,7),(1433,189,98,-2),
           (1485,208,87,-6),(1518,146,78,-5),(1538,72,69,1),(1612,63,66,2)]
    if p.far:stations=[stations[j] for j in [0,2,5,8,10,11,13,14]]
    rings=[]
    n=p.q(39,19,8)
    for y,w,d,c in loft_spline(stations,p.q(4,2,1)):
        def shape(a):
            x=w*sin(a)
            ease=max(0,1-((y-1316)/119)**2)*max(0,cos(a))
            z=c+d*cos(a)+ease*(20*cos((abs(x)-82)*.024)-6)
            return (x+.71*sin(a*7+y*.013),y,z+1.23*sin(a*8+.019*y))
        rings.append([shape(i*TAU/n) for i in range(n)])
    stock=p.loft(fabric,rings,crease=63)
    mottled(stock,lambda x,y,z:.51+.26*cos(.033*x+.013*y)+.17*sin(y*.041),(.62,.47,.31))
    p.d(wood,(0,765,0),179,33,n=(37,16,6)).transform(lambda x,y,z:(x,y,z*.78))
    p.d("Timber.Oiled",(0,1612,2),73,27,n=(25,12,5))
    p.l(wood,O,[(47,1621),(33,1631),(24,1656),(41,1674),(37,1706),(17,1726)]
                  if p.hi else [(41,1612),(28,1722)],n=(22,10,4))
    if p.hi:
        p.r("Cloth.Strap",(0,1105,-8),148,139,25,n=(42,17,5)).transform(
            lambda x,y,z:(x,y,z*.753))
        with surface_print(p,stock,0):
            for j in (-1,0,1):
                def seam(u,v):
                    return j*(75+14*sin(6*v))+(u-.5)*4,795+684*v,1.1
                p.skin("Cloth.Warp",seam,(40,13,5),2,3.7)
            if p.near:
                for i in range(7):
                    x,y=66+17*sin(i*1.31),1189+26*i
                    p.rod(metal,(x,y,-3),(x+17,y+21,22),1.84,n=7,bevel=0)
                    p.s("Paint.Garnet" if i%3 else "China.Bone",(x+16,y+21,21),
                             (5.5,6,5.71),n=8,m=4)
                imprint(p,(-23,1329,1.3),"8",31,INK)
        p.d("Alloy.Foxed",(61,721,0),19,39,X,n=(12,8,4))
        p.d("Alloy.Tin",(79,721,0),9,78,Y,n=(12,6,3))


def p_75c98051(p):  # A small pyramid of pudding cups, aluminium tabs and a mileage coupon still attached
    p.hero=(29,24)
    p.focus((5,142,24),186,-22,37)
    body="Paint.Cream"
    base="Paint.Havana"
    coating="Paper.Saffron"
    for i in range(3):
        for j in range(3-i):
            x=(j-(2-i)*.5)*82
            z=3*sin(i*6.35+j*7.87)
            y=57*i
            c=(x,y,z)
            profile=[(27,0),(31,0),(32,2),(32.4,13),(33,16),(38.1,49),
                  (38,52),(42,53.5),(42,57),(37,57)]
            if p.far:profile=[(31,0),(41.74,56),(37,57.9)]
            tub=p.l(body,c,profile,n=(24,12,8),bands={1:base,2:base,6:"Alloy.Tin",7:coating})
            mottled(tub,lambda a,b,q:.27+.29*sin(.11*a+q*.04),(.62,.54,.4))
            if p.hi:
                p.d(coating,(x,y+57.06,z),41.38,1.5,n=(23,11,5),bevel=0)
                p.t("Alloy.Tin",(x,y+56.84,z),40.8,1.12,n=(24,12,5),m=(5,4,3))
                with p.group(c,Y,-41+31*j+23*i):
                    p.slab("Paper.Cut",(x,y+56.85,z+42),(15,1.8,16),5,steps=(2,1,0))
                if p.near:
                    with surface_print(p,tub,z):
                        p.skin("Paper.Ruby",lambda u,v:(x+37*(u-.5),y+23+17*v,z+.21),
                               3,9,.78)
                    if i==2:
                        p.d("Paper.Tide",(x,y+57.83,z),32,.62,n=28,bevel=0)
                        imprint(p,(x,y+58.16,z-2),"100",14,INK)
                        imprint(p,(x,y+58.13,z+11),"MILES",6.54,INK)
    if p.far:p.slab("Paper.Cut",(0,170,44),(14,2,20),4)

def p_5d5bcb3d(p):  # Bedside IV pole with five casters, stainless hooks, a creased fluid bag and drip set
    p.hero=(24,17)
    p.focus((39,1601,20),898,-28,17)
    pole="Alloy.OldNickel"
    collar="Resin.Polish"
    p.l("Metal.Grey",O,[(84,109),(69,139),(53,212),(44,233),(31,245)]
                if p.hi else [(87,104),(31,251)],n=(26,11,5))
    for i in range(5):
        with p.group(O,Y,i*72+15):
            p.rod("Metal.Stained",(0,136,22),(0,95,261),23,n=(12,7,4))
            p.d(GRIP,(0,42,277),46,57,X,n=(17,9,4),start=pi/4 if p.far else 0).transform(
                 lambda x,y,z:(x,0 if y<(15 if p.far else 5) else y,z))
            if p.hi:
                p.b("Alloy.Zinc",(0,79,266),(72,41,63),6,steps=(3,1,0))
                p.d("Resin.Moulded",(0,44,277),19,68,X,n=(10,6,4))
    p.d(pole,(0,596,0),22,733,n=(32,13,5))
    p.d("Alloy.File",(0,1405,0),14,947,n=(24,12,5))
    p.d(collar,(0,934,0),36,96,n=(21,10,4))
    p.d("Alloy.Tin",(0,1875,0),24,81,n=(16,8,4))
    for s in SIGNS:
        p.curve("Metal.Dull",[(s*5,1882,0),(s*54,1914,0),(s*213,1950,0),(s*204,1857,0),
            (s*199,1815,0),(s*156,1808,0),(s*149,1861,0)],8.5,n=(10,6,3),k=(15,7,3))
    bag=p.hull("Crystal.Optical",[(1441,93,25,10,179,0),(1461,146,53,18,179,0),
                   (1511,168,69,28,180,0),(1716,166,53,21,181,0),
                   (1755,159,31,13,179,0),(1789,114,17,7,179,0),(1842,42,13,6,179,0)]
                   if p.hi else [(1441,127,41,12,179,0),(1674,169,63,14,179,0),
                   (1846,61,21,7,179,0)],steps=(6,3,0))
    star_caps(bag)
    bag.transform(lambda x,y,z:(x+4*sin(y*.033),y,z+3.72*sin(x*.097+.013*y)*max(0,1-((y-1630)/194)**4)))
    p.b("Paper.Return",(179,1611,27),(133,172,12),7)
    p.d("Resin.Smoke",(175,1411,0),17,83,n=(13,7,4))
    p.curve("Glass.Opal",[(175,1406,0),(257,919,37),(142,277,93),(20,1065,7)],
              4.7,k=(46,19,6),n=(9,5,3))
    if p.hi:
        p.b("Paint.Midnight",(19,1067,7),(57,74,28),11)
        p.d("Glass.Opal",(175,1347,0),19,75,n=(14,8,5))
        p.d("Paint.Sea",(175,1341,0),20,13,n=(17,9,5))
        p.d("Resin.Moulded",(41,932,0),17,67,X,n=(13,7,5))
        p.d("Rubber.Fretted",(76,932,0),39,23,X,n=(19,9,5))
        for i in range(5):
            p.b("Paint.Forest",(165,1586+i*11,33),(79,3,3),1.2,steps=(1,0,0))
        imprint(p,(174,1664,33.11),"500",22,INK,Z,0)
        p.d("Alloy.Zinc",(179,1821,7),16,9,Z,n=(13,7,4))
        if p.near:
            for j in range(11):
                p.d("Alloy.Pitted",(0,902+j*6,0),37,2,n=13,bevel=0)
            rubs(p,(185,1681,33),(66,11),"Paper.Tide",Z,-18,6)


def p_6b35b65c(p):  # Wind-worn striped parasol with scalloped valance, eight ribs and a locking runner
    p.hero=(29,16)
    p.focus((69,1845,421),1632,-27,-11)
    timber="Timber.Handle"
    frame="Alloy.Zinc"
    pole=p.d(timber,(0,1054,0),19,2108,n=(25,13,6))
    long_grain(pole)
    p.l("Metal.Stained",O,[(29,2026),(42,2071),(38,2099),(23,2121),(15,2134)]
        if p.hi else [(37,2040),(40,2099),(14,2137)],n=(24,11,6))
    if p.hi:
        for y in (839,1602):
            p.l(frame,O,[(22,y),(25,y+8),(25,y+79),(29,y+81),(29,y+92),(21,y+92)],n=(23,12,6))
        p.d(GRIP,(0,1659,0),32,17,n=(25,10,4))
        p.d("Alloy.Pitted",(0,901,21),8,21,Z,n=(15,7,4))
        p.d("Alloy.Pitted",(0,0.3,0),21,.6,n=(18,8,4),bevel=0)
    for i in range(8):
        with p.group(O,Y,i*45-11):
            def panel(u,v):
                a=(.002+.996*u)*pi/4
                d=sin(pi*u)
                rad=23+(952-57*d)*v
                y=2092-159*v-233*v*v-39*d*v+5*v*v*sin(4*pi*u+v*6+i)
                return (rad*sin(a),y,rad*cos(a))
            colour=["Cloth.Duck","Cloth.Rose",LINEN,"Cloth.Wine"][i%4]
            canopy=p.skin(colour,panel,(10,6,3),(12,6,3),4.8)
            mottled(canopy,lambda a,b,c:max(0,1-abs(b-1722)/135),(.64,.52,.41))
            if p.hi:
                path=[panel(0,j/p.q(16,7,2)) for j in range(p.q(16,7,2)+1)]
                p.wire("Alloy.File",path,6.1,n=(7,4,3))
                p.rod(frame,(0,1676,14),path[len(path)//2],5.5,n=(7,4,3),bevel=0)
                m=p.q(15,7,4)
                def lip(u,v):
                    x,y,z=panel(u,1)
                    return (x+v*8,y-v*(40+75*sin(u*pi)**.73),z+v*(12+16*sin(u*pi*3)))
                p.skin(colour,lip,(4,2,2),m,4.4)
                if p.near:
                    p.wire("Cloth.Binding",[lip(j/(m-1),1) for j in range(m)],4.5,n=6)
                    p.d("Resin.Polish",path[-1],10,34,unit(sub(path[-1],path[-2])),n=10)
    if p.near:
        for y in (871,1693):
            p.t("Oxide.Wash",(0,y,0),24,2.1,n=21,m=6)


def p_1e0fa5bd(p):  # Laminated oval racquet with woven string bed, leather spiral and split throat
    p.hero=(30,18)
    p.focus((14,311,1),332,-27,19)
    cy=486
    outer,inner="Timber.Violin","Timber.Maple"
    p.l(LEATHER,O,[(16,1),(21,4),(20,16),(16,20),(15.7,176),(16,184),(13,192)]
        if p.hi else [(19,0),(15,194)],n=(9,8,5),start=pi/8)
    p.d(GRIP,(0,5,0),20.6,10,n=(18,10,6))
    p.d("Paint.Claret",(0,178,0),17,21,n=(14,7,4))
    if p.hi:
        for s in SIGNS:
            p.curve(outer,[(s*6,175,0),(s*7,274,0),(s*86,305,0),(s*112,386,0)],
                     (11,9),k=(23,9,4),n=(9,6,4))
        p.hull(inner,[(184,25,20,6),(242,41,19,6),(271,68,16,5),
                 (304,113,16,6),(312,104,17,5)])
        p.b("Paint.English",(0,266,7),(27,46,4),5)
    else:p.hull(outer,[(182,28,20,5),(317,119,20,6)],steps=0)
    c=(0,cy,0)
    p.wire(outer,ellipse(c,(130,181),p.q(71,38,15)),10.6,n=(12,7,4),closed=True)
    if p.near:
        p.wire(inner,ellipse((0,cy,8),(128,179),69),3.8,n=7,closed=True)
        p.wire("Timber.Scrape",ellipse((0,cy,-7),(129,180),64),4,n=6,closed=True)
        p.wire("Hide.Pullup",[(15.7*cos(a),21+148*j/153,15.7*sin(a))
                           for j in range(154) for a in [TAU*j/14]],1.27,n=6)
        for j in [162,170,185]:
            p.d("Wax.Thread",(0,j,0),17.4,2.6,n=13,bevel=0)
    nx,ny=p.q(7,5,2),p.q(9,6,3)
    for vert in (True,False):
        count=nx if vert else ny
        across,along=(125,177) if vert else (177,125)
        for i in range(-count,count+1):
            u=i*across/(count+1)
            span=along*sqrt(1-(u/across)**2)
            def pt(t):
                a,b=(u,t) if vert else (t,u)
                dz=.63*cos(pi*(a*(nx+1)/125+b*(ny+1)/177)) if p.near else .71
                return (a,cy+b,dz if vert else -dz)
            ticks=[j*along/((ny if vert else nx)+1) for j in range(-10,11)]
            nodes=[-span]+([t for t in ticks if abs(t)<span-3] if p.near else [])+[span]
            p.wire("Wax.Thread" if vert else "Cloth.Flax",[pt(t) for t in nodes],
                   p.q(.8,.99,1.9),n=(4,5,3))


def p_91ce8f54(p):  # Spring kitchen timer with an eggshell dome, worn grip ribs and engraved minute scale
    p.hero=(29,21)
    p.focus((2,31,19),56,-12,19)
    lower="Paint.English"
    upper="Paint.Cream"
    base=p.l(lower,O,[(20,.4),(25,.4),(26,1.4),(29,5),(32,12),(33,19),(33,27.7),
           (32.4,28.5),(30,28.8)] if p.hi else [(24,0),(33,14),(33,28)],n=(61,26,10))
    egg=p.l(upper,O,[(30,28.3),(32,29.1),(33.15,30.2),(33,38),(32.1,44),
            (30.7,50),(28.4,56),(24,63),(21,67),(17,71),(12,74.1),(7,76),(3,76.6),(0,76.9)]
            if p.near else [(32,28),(33,39),(30,50),(23,64),(13,73),(0,77)],n=(64,29,11))
    mottled(egg,lambda x,y,z:max(0,1-abs(y-33)/11)*(.56+.35*sin(x*.42+z*.57)),(.32,.24,.18))
    if p.hi:
        p.d("Rubber.Fretted",(0,.95,0),24,1.9,n=(37,15,5))
        p.t("Oxide.Wash",(0,28.65,0),31.76,1.01,n=(53,25,6),m=(7,4,3))
        p.t("Alloy.Tin",(0,27.44,0),32.83,.42,n=(51,21,6),m=(5,4,3))
        with surface_print(p,base,0):
            p.cut("Enamel.Ivory",[(-2.7,20.1),(2.7,20.1),(0,26)],.72,.12)
        for j in range(p.q(60,12,3)):
            with p.group(O,Y,(j*p.q(6,30,120)-18)):
                major=(j%5==0 or p.mid)
                p.b(RED if not j else INK,(0,32.81 if major else 31.83,33 if p.near else 32.14),
                    (.97 if major else .45,4.5 if major else 2.51,.5 if p.near else 1.9),0,0)
                if p.near and major:
                    with surface_print(p,egg,0):
                        imprint(p,(0,40.83,.055),str(j),4.81,INK,Z,0,.152)
        for j in range(p.q(18,9,3)):
            with p.group(O,Y,360*j/p.q(18,9,3)):
                p.curve(upper,[(0,46,31.1),(0,56,29.7),(0,65,23),(0,68,18.6)],
                           (1.3,.61),n=(7,5,3),k=(9,4,2))
        if p.near:
            with surface_print(p,base,0):
                rubs(p,(-8,20,.02),(6,1.81),"Alloy.Foxed",Z,24,6)
            for x,z in corners(11,11):p.screw((x,.21,z),1.33,(0,-1,0),"Alloy.Pitted")

def p_5444d57c(p):  # Lockable camera card, clipped corner, scraped contact comb and hand-numbered label
    p.hero=(32,22)
    p.focus((0,22,-.4),26,150,28)
    core="Resin.Smoke"
    case="Resin.Moulded"
    outline=[(-11.5,0),(11.5,0),(12,.5),(12,28.62),(8.65,32),(-11.5,32),(-12,31.5),(-12,.5)]
    p.cut(case,outline,1.54,.23,edge="Resin.Smoke")
    p.cut(core,[(a*.997,b*.999) for a,b in outline],.58,-.72,edge="Resin.Polish")
    p.b("Paper.Tide",(-.1,15.73,.993),(20.05,25,.123),1.15,steps=(7,3,0))
    p.b("Paper.Teal",(-.12,23.42,1.05),(19.79,8.97,.056),1,steps=(6,2,0))
    p.b("Paint.Sienna",(-.1,17.5,1.059),(19.37,.91,.048),.17)
    p.b("Resin.Polish",(-11.39,19.12,.47),(1.63,9.64,1.15),.39)
    p.b("Paint.Cream",(-11.66,21.47,.63),(1.45,4.01,1.26),.34)
    p.b("Resin.Polish",(0,1.52,-1.03),(22,.93,.49),.36)
    if p.hi:
        for j in range(9):
            x=-9.91+j*2.2
            cy=26.58+(.31 if j in (0,3,6) else 0)-(.7 if j==8 else 0)
            p.b("Alloy.Gilt",(x,cy,-1.012),(1.79,6.3,.15),.18,steps=(4,2,0))
            if p.near:
                p.b(case,(x+1.1,26.3,-1.075),(.31,7.33,.29),.12,steps=(3,1,0))
                for i in range(3):
                    p.b("Alloy.Leaf" if i<2 else "Alloy.File",
                        (x+.19*i-.13,26.67+i*.51,-1.085),(.073,3.3-i*.39,.022),.028,
                         edge=.003,roll=.52+i,steps=(2,1,0))
        p.b(case,(0,22,-1.06),(21,.46,.27),.19)
        p.cut(INK,[(-2,29.07),(2,29.07),(0,31.11)],.087,1.011)
        imprint(p,(-1.3,23.36,1.081),"32",5.66,"Paper.Cut",Z,0,.071)
        imprint(p,(5.84,22.12,1.08),"GB",2.85,"Paper.Ivory",Z,0,.081)
        with p.group((0,11,1.05),Z,7):
            imprint(p,(-1.6,11.22,1.055),"B 04",4.1,INK,Z,0,.083)
        for y in (6,14.96):
            p.b("Paper.Kraft",(0,y,1.052),(16.7,.17,.032),.04)
        rubs(p,(7.88,26.38,1.076),(3.16,1.29),"Paper.Fuzz",Z,-26,8)
        if p.near:
            for j in range(3):
                p.b("Paint.Fog",(-11.78,20.44+j*.61,1.215),(1.1,.31,.18),.14)
            imprint(p,(0,9,-1.016),"04 16 22",1.76,"Alloy.Pitted",BACK,0)

def p_70f78da6(p):  # Ill-fitting bucktooth plate with a scalloped acrylic gum and mismatched incisor caps
    p.hero=(30,35)
    p.focus((-1,10,15),52,-17,28)
    gum="Soap.Rose"
    enamel="China.Bone"
    def arch(a,h,offset=0):
        return ((27+offset)*sin(a),h,(32+offset)*cos(a)-6)
    n=p.q(49,23,11)
    archpath=[arch(a*p.q(1,1,1.052),17.6+2.4*cos(a)+.42*cos(a*14)) for i in range(n)
              for a in [(2*i/(n-1)-1)*1.89]]
    part=p.wire(gum,archpath,[p.q(5.94,5.94,6.78)+.71*cos(j*TAU/(n-1)) for j in range(n)],n=(18,9,6))
    part.transform(lambda x,y,z:(x,y*1.08,z))
    mottled(part,lambda x,y,z:.35+.29*sin(x*1.35+z*.29),(.52,.18,.16))
    if p.hi:
        p.wire("Skin.Peach",[add(pt,(0,-2.4,0)) for pt in archpath],4.51,n=(9,5,3))
    for j in range(14 if p.hi else 10):
        a=(j-(6.5 if p.hi else 4.5))*p.q(.273,.273,.381)
        x,y,z=arch(a,0)
        front=abs(a)<.28
        w=(8.92 if front else (6.14+.98*abs(a))) if p.hi else 10.46
        height=20 if front else 17-1.61*abs(a)+.6*sin(j)
        start=0 if front else 19.7-height
        d=6.43+3.14*abs(a)
        with p.group((x,y,z),Y,a*50+2.2*sin(a*11)):
            levels=[(start,w*.76,d*.73,1.9,x,z+2.17),(start+.91,w*.95,d*.84,2.41,x,z+2.13),
                 (start+3,w,d,2.71,x,z+1.66),(start+height*.64,w*.96,d,2.84,x,z+.75),
                 (start+height-1,w*.79,d*.88,2.61,x,z),(start+height,w*.52,d*.68,2.15,x,z)]
            tooth=p.hull("Alloy.OldNickel" if j==2 and p.hi else enamel,
                   levels if p.hi else [levels[0],levels[-2]],steps=(7,2,0))
            mottled(tooth,lambda x,y,z:max(0,(y-10)/11),(.37,.21,.096))
    if p.near:
        for s in SIGNS:
            p.curve("Alloy.OldNickel",[(s*25,16,-8),(s*38,8,-21),(s*14,8,-22),(s*21,16,-9)],
                        .87,k=19,n=8)


def p_727995c0(p):  # Open lensatic compass with vertical sight wire, thumb bail and four painted bearings
    p.hero=(26,48)
    p.focus((0,17,2),81,-20,54)
    shell="Paint.Moss"
    brass="Alloy.Patina"
    p.l(shell,O,[(26,0),(30,0),(33,3),(33,13),(32,16),(29,17),(28,16),(27.4,12),(23,11.8)]
            if p.hi else [(30,0),(33,2),(33,16)],n=(52,27,10))
    p.d("Paper.Return",(0,12 if p.hi else 16,0),27.6,1.3,n=(49,25,7))
    p.d("Alloy.Pitted",(0,11,-32),4,31,X,n=(17,8,4))
    p.d(brass,(0,9,32),4,20,X,n=(17,8,4))
    with p.group((0,11,-32),X,16):
        p.b(shell,(0,44,-32),(61,67,5),12,steps=(7,4,1))
        p.b("Resin.Smoke",(0,47,-29.7),(45,49,2.1),8)
        p.b("Glass.Silvered",(0,47,-28.61),(38,43,1.1),6)
        if p.hi:
            p.b(INK,(0,48,-28.04),(.88,42,.52),.2)
            p.b("Dust.Talc",(0,66,-27.83),(11,1.3,.42),.24)
            p.border("Alloy.OldNickel",(0,47,-28.6),41,46,7,1.35,n=(6,4,3))
            p.b(shell,(0,76,-31.3),(14,5,8),1.5)
            rubs(p,(19,73,-29.48),(11,2.5),"Alloy.Foxed",Z,23,5)
            for s in SIGNS:p.screw((s*24,21,-29.5),1.48)
    bail=ellipse((0,9,47),(17,14),p.q(36,18,8),Y)
    p.wire("Alloy.Tempered",bail,1.89,n=(8,5,3),closed=True)
    if p.hi:
        p.r("Alloy.Blackened",(0,16.5,0),31,26.25,3.1,n=(49,24,9),bevel=.4)
        p.r("Crystal.Optical",(0,16.3,0),26.6,24.8,1.5,n=(45,21,7))
        p.ticks((0,12.65,0),25.66,72,360,INK,Y,.14,.021)
        for j,word in enumerate("NWSE"):
            with p.group(O,Y,j*90):
                imprint(p,(0,12.66,-18.95),word,4,"Enamel.Vermilion" if not j else INK)
                p.cut("Pigment.Dry",[(-1,15.6),(0,6),(1,15.6)],.3,12.7,axis=Y)
        with p.group(O,Y,-31):
            for s in SIGNS:
                p.cut("Enamel.Vermilion" if s<0 else "Alloy.Blackened",
                      [(-3.29,0),(0,s*22.6),(3.29,0)],1.22,14+s*.048,axis=Y)
        p.d(brass,(0,14.81,0),3.44,4.93,n=(19,9,4))
        p.screw((0,17.26,0),1.67,Y)
        if p.near:
            for i in range(36):
                with p.group(O,Y,10*i+2):
                    p.b("Metal.Stained",(0,16.43,30.86),(1.06,2.9,.6),0,0)
            for s in SIGNS:
                p.d("Alloy.Foxed",(s*12,11,-32),4.81,7.2,X,n=13)
            rubs(p,(-13.9,18.04,24.69),(7,1.4),"Alloy.Bare",Y,31,6)

def p_4ed3ec33(p):  # School gym backboard with a faded target, sprung rim and hand-knotted net
    p.hero=(33,17)
    p.focus((22,418,331),898,32,21)
    board="Paint.Linseed"
    rim="Paint.Carmine"
    rope="Cloth.Flax"
    surface=p.b(board,(0,830,0),(1660,1010,52),38,steps=(7,3,0))
    long_grain(surface,1380,1710)
    mottled(surface,lambda x,y,z:max(0,1-(y-320)/350)*(.9+.16*sin(x*.005)),(.61,.52,.33))
    p.b("Timber.Ply",(0,830,-27),(1638,995,25),28)
    p.b("Paint.Asphalt",(0,425,42),(206,164,47),12)
    p.beam("Metal.Stained",(0,452,48),(0,461,194),136,28)
    p.t(rim,(0,461,408),230,13,n=(54,31,12),m=(9,6,4))
    if p.hi:
        for x in [-512,512]:
            p.b("Metal.Grey",(x,824,-52),(57,926,45),6)
            p.b("Alloy.Zinc",(x,881,-80),(96,153,35),13)
        for w,h,cy,mat in [(1560,912,830,"Paint.Claret"),(595,459,691,"Paint.Oxide")]:
            for s in SIGNS:
                p.b(mat,(s*w*.5,cy,26.4),(36,h+36,2.74),4,steps=(2,1,0))
                p.b(mat,(0,cy+s*h*.5,26.53),(w-35,36,2.55),3,steps=(2,1,0))
        for s in SIGNS:
            p.rod(rim,(s*72,400,58),(s*132,455,221),12,n=(12,7,3))
            p.d("Metal.Grey",(s*61,432,96),30,31,X,n=(19,8,5))
        p.bolts(0,417,65.63,163,99,12,"Alloy.Boiler")
        rubs(p,(239,919,27.71),(109,21),"Timber.Birch",Z,-4,5)
        rubs(p,(-742,373,27.76),(116,18),"Timber.Ply",Z,23,4)
        rubs(p,(-113,724,26.01),(183,9),"Dust.Seam",Z,38,6)
        chafe(p,(234,621,26.01),(88,16),Z,"Timber.Ply",-14)
        chafe(p,(112,712,26.01),(67,15),Z,"Timber.Scrape",73)
    else:
        p.b(GREY,(0,827,-54),(1053,124,83),3)
    count=p.q(12,10,5)
    steps=p.q(7,5,2)
    for j in range(count):
        for s in SIGNS:
            cord=[]
            for k in range(steps+1):
                t=k/steps
                a=(j+s*(k*.5+.006))*TAU/count
                r=228-105*sin(t*pi*.68)+5*t*sin(3*a+.24)
                cord.append((r*sin(a)+22*t*t,461-445*t+5*sin(a*2)*sin(t*pi),408+r*cos(a)))
            p.wire(rope,cord,p.q(4.51,5.5,8),n=(5,5,3))
            if s>0 and p.near:
                p.t("Alloy.Pitted",cord[0],13.5,3.6,(cos(j*TAU/count),0,-sin(j*TAU/count)),n=9,m=4)
                for k in (2,6):
                    p.d("Cloth.Khaki",cord[k],8.8,12,n=7,bevel=0)
    p.t("Cloth.Binding",(22,13,408),139,9,n=(39,20,8),m=(7,5,4)).transform(
             lambda x,y,z:(x,0 if y<(10 if p.hi else 13.1) else y,z))
