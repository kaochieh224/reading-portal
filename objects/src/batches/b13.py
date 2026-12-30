"""Childhood and coming of age. Drawer finds, hand-me-downs and borrowed tools."""
from tailoring import *



def p_f0dc2543(p):  # Sliding lens guard and a backlit frame counter on a dented digital compact
    p.hero=(25,24)
    p.focus((8,31,13),82,-24,17)
    case="Alloy.OldNickel"
    bronze="Alloy.Blackened"
    trim="Paint.Aubergine"
    p.b(bronze,(0,29,-.4),(98,58,23.4),10,3.9,steps=(9,4,1))
    p.b(case,(0,29,6.6),(97,56.6,11.7),9.1,3.6,steps=(9,4,1))
    p.b(trim,(-32,28.6,12.1),(30,52,7.4),7.1,2.31,steps=(6,3,1))
    p.d("Alloy.Zinc",(12,25,12.69),22,5.31,Z,n=(47,19,7))
    p.d(INK,(12,25,15.1),20.13,6.1,Z,n=(45,17,7))
    lens(p,(12,25,18),17.7,17,Z,"Alloy.Tin","Optics.Violet","Alloy.Blackened")
    p.b("Glass.Opal",(-1,50.6,12.5),(22,6.8,2.1),2)
    p.d("Alloy.Tin",(-31,57.8,0),7.42,4.1,n=(19,9,5))
    p.b("Resin.Moulded",(9,29,-12.2),(69,50,3),4)
    if p.hi:
        p.b("Optics.Blue",(9,29,-13.74),(63,43,1.19),2)
        p.b("Glass.Tinted",(9,29,-14.44),(59,36,1.13),1.76)
        p.d("Alloy.Tin",(-36,26,-12.43),8.42,3.4,BACK,n=(24,9,4))
        p.d(GRIP,(-36,26,-14),5.32,2.33,BACK,n=(15,8,4))
        for j in (-1,1):
            p.b("Alloy.Zinc",(-36,27+16*j,-12.92),(13,6,2.72),2.9)
        p.d("Alloy.File",(-31,59.5,.81),5.41,2.8,n=(17,9,5))
        p.d("Light.Amber",(20,50,12.56),2.2,2.14,Z,n=(17,9,4))
        p.b("Alloy.Tin",(45,36,-1),(11,17,11),2.1,axis=X)
        p.slab("Alloy.Pitted",(24,.17,-1),(30,1.3,14),2)
        if p.near:
            p.b("Resin.Polish",(-22,27,15.61),(2,31,1.52),.93)

            imprint(p,(-8,42,-15.03),"016",4.81,"Light.NeonMilk",BACK,0,.11)
            imprint(p,(-33,15,15.96),"6X",6.93,"Alloy.Tin",Z,0,.16)
            rubs(p,(41,26,12.45),(19,4.8),"Alloy.Bare",Z,73,8)
            rubs(p,(-35,39,15.81),(16,3),"Paint.Primer",Z,36,5)
            p.d("Alloy.Blackened",(-6,.09,0),4.83,2.06,n=21)
            for i in range(8):
                p.b("Paint.Linseed",(-9+2.26*i,50.5,13.58),(.97,4.43,.62),.34,steps=(1,0,0))
            p.screw((17,-.42,-1),1.44,(0,-1,0),"Alloy.File")
    p.t("Alloy.Foxed",(49,36,0),4.53,1.34,X,n=(22,11,6),m=(7,4,3))



def p_7ed6e168(p):  # Jewel-set music box with hinged mirror, worn velvet, cylinder and winding key
    p.hero=(26,31)
    p.focus((11,58,-4),133,29,38)
    metal="Alloy.Gilt"
    case="Paint.Garnet"
    mount="Alloy.Foxed"
    p.hull(case,[(0,151,97,32),(4,162,109,32),(11,166,111,35),
        (21,153,103,31),(45,163,109,31),(48,163,109,31)]
        if p.hi else [(0,156,99,31),(49,165,111,31)],steps=(8,3,1))
    p.slab(metal,(0,48,0),(167,6,111),31)
    p.slab("Cloth.Plum",(0,51,0),(151,7,99),29)
    p.d(mount,(0,49,-52),6.4,89,X,n=(23,11,6))
    with p.group((0,49,-52),X,-19):
        p.b(case,(0,103,-52),(167,109,16),32,6,steps=(9,4,1))
        p.b(metal,(0,104,-43),(153,97,4),28,steps=(7,3,1))
        p.b("Glass.Silvered",(0,104,-41),(139,84,5),24,steps=(7,3,1))
        p.d(mount,(0,104,-61),29,7,Z,n=(32,14,6))
        p.s("Mineral.Opal",(0,104,-65),(22,21,8),n=(21,11,5),m=(10,6,3))
        if p.hi:
            if p.near:
                p.border(mount,(0,104,-39),140,85,24,1.71,Z,n=7,steps=10)
                for x in (-67,67):
                    p.screw((x,104,-38.7),2.68,Z,"Alloy.Gilt")
            p.t(metal,(0,104,-65),22,2.8,Z,n=(32,13,4),m=(7,4,3))
            for i in range(6):
                x,y=radial(i,6,38)
                p.s("Alloy.Patina",(x,104+y,-59.7),(5,5,3.3),n=(8,5,4),m=(4,3,2))
    p.d("Alloy.Patina",(0,64,-11),15.64,75,X,n=(28,13,5))
    p.d(mount,(79,29,0),4.87,42,X,n=(15,7,4))
    for s in SIGNS:
        p.r(metal,(101,29+9*s,0),10.7,6.2,5.4,Z,n=(19,9,5))
        p.b(mount,(s*41.4,62,-11),(8,28,34),4)
    p.d(metal,(0,29,52),11.52,6.1,Z,n=(21,11,5))
    p.s("Mineral.Opal",(0,29,56),(8.56,8.72,5.2),n=(17,9,4),m=(8,4,3))
    if p.hi:
        p.slab("Alloy.Blackened",(0,55,22),(86,8,22),3)
        for i in range(18):
            x=-33.7+3.96*i
            with p.group((x,60,18),X,11):
                p.slab("Alloy.File",(x,59.4,17),(2.92,2.23,24+8*i/18),.58,steps=(0,0,0))
        if p.near:
            p.border(metal,(0,11,0),165,111,33,2.1,Y,n=7,steps=7)
            for i in range(27):
                with p.group((0,64,-11),X,-22+i%7*22):
                    p.d("Alloy.File",(-32+i*2.4,80,-11),1.08,3.2,Y,n=6,bevel=0)
            for s in SIGNS:p.screw((s*39,59,25),2,Y,metal)

def p_07b05eb5(p):  # Glass energy cell, two contact studs and a cage on a clamped collar
    p.hero=(36,26)
    p.focus((0,68,17),111,-20,26)
    case="Alloy.Blackened"
    zinc="Alloy.Zinc"
    p.l(case,O,[(37,0),(44,4),(47,11),(46,18),(42,22),(42,29),
        (36,33),(29,34)] if p.hi else [(48,0),(49,31)],n=(43,21,9))
    p.s("Crystal.Optical",(0,60,0),(38,39,38),n=(44,20,8),m=(22,10,5))
    p.s("Light.Ion",(0,54,0),(21,31,21),n=(28,14,6),m=(15,8,3))
    p.l("Metal.Stained",O,[(32,85),(38,92),(39,99),(33,105),(23,106)]
        if p.hi else [(38,88),(34,105)],n=(43,21,8))
    for s in SIGNS:
        p.d("China.Bone",(17*s,108,0),8,15,n=(19,9,4))
        p.d("Alloy.Patina",(17*s,119,0),6,12,n=(18,9,4))
    if p.hi:
        for i in range(4):
            with p.group(O,Y,i*90+45):
                formed(p,zinc,[(0,16,39),(0,29,43),(0,63,44),(0,81,42),(0,99,34)],
                    9,7,X,steps=(3,1,0))
                if p.near:p.screw((0,24,45),3.2,Z,"Alloy.Pitted")
        p.t("Metal.Copper",(0,16,0),46.5,2.7,n=(41,21,8),m=(7,4,3))
        p.t(zinc,(0,99,0),38.5,2,n=(39,17,8),m=(7,4,3))
        for y in (44,58,72):
            p.t("Optics.Cyan",(0,y,0),19.14,3.8,n=(32,14,4),m=(7,4,3))
        if p.near:
            p.r("Alloy.Pitted",(0,.3,0),32,25,1.74,n=37)
            p.d("Alloy.Blackened",(0,112,0),2.1,18,n=8)


def p_5e11410c(p):  # Timber incubator, fogged pane, rounded clutch of eggs and a ticking gauge
    p.hero=(28,24)
    p.focus((-41,176,189),391,-18,16)
    wood="Timber.Plank"
    pale="Paint.SageMilk"
    trim="Metal.Stained"
    p.slab("Timber.Beam",(0,19,0),(468,38,391),8)
    p.slab(wood,(0,328,0),(481,31,402),7)
    p.b(wood,(0,171,-174),(444,297,25),6)
    p.b("Paint.Havana",(0,182,29),(400,277,32),5)
    for s in SIGNS:
        long_grain(p.b(wood,(s*212,182,0),(30,301,382),4))
        p.b(pale,(0,176+100*s,172),(449,99,43),8)
        p.b(pale,(s*194,176,166),(65,139,53),6)
    p.b("Crystal.Optical",(0,176,181),(354,131,3.7),5)
    p.slab("Timber.Spruce",(0,129,0),(397,17,350),4)
    for i in range(5):
        egg=p.s("China.Bone" if i%2 else "Hide.Raw",(65*(i-2),165,143+6*sin(i*4)),
                 (24.3,31.6,23.4),n=(18,10,5),m=(10,6,3),foot=.013)
        egg.transform(lambda x,y,z,xc=(i-2)*65:(x-.0053*(x-xc)*(y-165),y,z))
    if p.hi:
        moulding(p,(0,176,191),352,129,15,18,wood,"Timber.Scrape",radius=19)
        p.d(trim,(-139,275,201),36,25,Z,n=(33,13,4))
        p.d("Paper.Tide",(-139,275,214),29,6,Z,n=(27,13,4))
        p.ticks((-139,275,217),26,15,238,INK,Z,.23,.048)
        p.b("Paint.Burgundy",(-133,281,217),(3.7,26,1.5),1,roll=-38)
        latch(p,(194,170,195),21,trim)
        hinge(p,(-204,170,191),54,81,trim)
        grille(p,(43,273,193),158,46,4,"Alloy.Blackened")
        p.d(trim,(0,350,-26),51,24,n=(23,12,4))
        p.d("Alloy.Blackened",(0,361,-26),42,6,n=(26,13,5))
        if p.near:
            p.t("Alloy.Pitted",(-139,275,216),31.5,2.9,Z,n=34,m=6)
            grille(p,(227,171,-51),161,81,5,"Timber.Incision",X)
            grille(p,(0,215,-186),213,119,6,INK,BACK)
            rubs(p,(45,75,193.53),(153,9),"Timber.Scrape",Z,-4,9)
            imprint(p,(-115,77,193.56),"06",31,"Oxide.Wash",Z,0)
    else:
        p.d(trim,(0,350,-26),51,24,n=7)

def p_a4e69a2e(p):  # Heavy bag, slack leather harness and a blistered repair at glove height
    p.hero=(28,13)
    p.focus((46,904,47),641,-27,17)
    hide="Hide.Oxblood"
    cuff="Hide.Charred"
    shell=[(114,0),(143,6),(159,26),(166,68),(165,155),(166,257),
           (160,408),(162,501),(157,563),(164,655),(169,807),(168,916),
           (163,947),(146,969),(85,982),(33,985)]
    if p.mid:shell=shell[::2]+shell[-1:]
    if p.far:shell=[(137,0),(173,37),(170,905),(151,964)]
    body=p.l(hide,O,shell,n=(54,28,10),crease=68)
    def dent(x,y,z):
        f=1+.012*sin(.041*y+.008*x)*cos(.025*z)+.011*sin(4*atan2(x,z)+.008*y)
        return (x*f,y,z*f-max(0,z/169)*27*max(0,1-hypot(x/132,(y-549)/202))**2)
    body.transform(dent)
    mottled(body,lambda x,y,z:.28+.48*max(0,1-abs(y-583)/242)+.16*cos(.043*x+.018*y),
            (.51,.54,.57))
    p.t("Alloy.Tin",(0,1322,0),44,9.72,Z,n=(34,16,8),m=(8,4,3))
    for i in range(4):
        with p.group(O,Y,45+90*i):
            strap=formed(p,cuff,[(0,809,154),(0,896,164),(0,959,162),(0,1007,146),
                            (0,1267,24),(0,1290,9)] if p.hi else
                           [(0,811,159),(0,955,165),(0,1286,14)],52,17,X,steps=(3,1,0))
            if p.hi:
                for y,z in ((863,169),(909,173)):
                    p.d("Alloy.Foxed",(0,y,z),8.7,7.6,Z,n=(13,7,5))
            if p.near:
                for s in SIGNS:
                    with surface_print(p,strap,0):
                        stitched(p,(18*s,1008,0),(18*s,1260,0),14,"Wax.Thread",1.66)
    if p.hi:
        p.d("Hide.Black",(0,72,0),168,64,n=(39,21,4))
        p.d("Hide.Black",(0,823,0),169,48,n=(39,21,4))
        p.t("Hide.Nap",(0,953,0),157,8,n=(42,19,5),m=(7,4,3))
        if p.near:
            with surface_print(p,body,0):
                p.skin("Hide.Pullup",lambda u,v:(-90+97*u+v*5,480+116*v-u*13,1.21),
                       7,8,6,edge="Hide.Lining")
            patch=p.parts[-1]
            with surface_print(p,patch,0):
                for x in (-79,1):
                    stitched(p,(x,488 if x<0 else 477,0),(x+3,582 if x<0 else 570,0),10,
                             "Wax.Thread",1.17)
            with surface_print(p,body,0):
                p.wire("Hide.Nap",[(53,y,0) for y in (73,110,168,267,370,431,531,609,679,741,834)],3.7,n=7)
            with surface_print(p,body,0):
                for i in range(4):
                    p.wire("Hide.Lining",[(33+i*2+17*t,652+24*t-10*i,0) for t in (0,.17,.59,1)],
                           [1.3,1.9,1.23,.67],n=6)

def p_055e86ae(p):  # Boat-shaped soup tureen with a rising prow, foot ring and a porcelain spoon
    p.hero=(31,33)
    p.focus((72,70,26),221,-18,37)
    glaze="Glaze.Spruce"
    cream="China.Bone"
    shape=[(0,9),(53,9),(82,13),(103,22),(131,41),(153,66),(159,77),
           (158,81),(155,82),(151,78),(145,66),(129,52),(108,35),(79,24),(33,21),(0,21)]
    if p.mid:shape=[shape[i] for i in (0,2,4,6,7,9,11,13,15)]
    if p.far:shape=[shape[i] for i in (0,2,4,6,7,9,11,13,15)]
    def vertex(a,r,h):
        t=sin(a)
        y=h+(r/158)**3*(35*t**6+8*t+3*cos(3*a))
        return (t*r,y,.54*r*cos(a)*(1-.46*abs(t)**3))
    n=p.q(71,38,17)
    rings=[[vertex(TAU*i/n,r,h) for i in range(n)] if r else [(0,h,0)] for r,h in shape]
    mid=len(shape)//2
    bands={i:cream for i in range(mid,len(shape))}
    bands[mid-1]="Alloy.Leaf"
    dish=p.loft(glaze,rings,crease=64,bands=bands)
    mottled(dish,lambda x,y,z:max(0,(39-y)/31),(.53,.48,.38))
    base=p.r("Clay.Foot",(0,6,0),69,58,12,n=(45,21,7))
    base.transform(lambda x,y,z:(x,y,z*.56))
    spoon=p.l(cream,(-52,4.3,14),[(8,20.14),(24,23),(35,32),(42,48),
              (40,51),(36,46),(29,35),(19,29),(9,27)] if p.hi else
              [(8,20),(42,48),(30,44),(10,27)],n=(33,16,7))
    spoon.transform(lambda x,y,z:(x,y,(z-14)*.615+14))
    p.curve(cream,[(-26,40,15),(42,69,-4),(89,139,-36),(145,155,-41)],
            (8,11),n=(14,7,4),k=(28,11,4))
    if p.hi:
        p.wire("Glaze.Pine",[vertex(TAU*i/n,148,61.76) for i in range(n)],2.66,n=(7,4,3),closed=True)
        p.wire("Alloy.Gilt",[vertex(TAU*i/n,154,68.7) for i in range(n)],1.52,n=(6,4,3),closed=True)
        p.s("Glaze.Pine",(145,155,-41),(14,10.7,12.2),n=(18,9,4),m=(9,4,3))

        if p.near:
            p.wire("Glaze.Pine",[vertex(TAU*i/n,157,80.8) for i in range(n)],1.76,n=7,closed=True)

def p_06961bc2(p):  # Dentist's enamel sample case with a wool insert and two distinct extracted teeth
    p.hero=(31,31)
    p.focus((-2,14,0),41,-28,42)
    patina="Alloy.Foxed"
    enamel="Paint.SageMilk"
    p.slab(patina,(0,4,0),(45,8,31),8,steps=(8,4,1))
    p.slab(enamel,(0,6,0),(46,10,31.3),7,steps=(7,3,1))
    lining=p.slab("Cloth.Fleece",(0,10.35,0),(40,3.71,26),5,steps=(6,3,1))
    mottled(lining,lambda x,y,z:.31+.3*cos(.5*x+.32*z),(.52,.4,.23))
    p.d("Alloy.Tin",(0,11,-15),1.94,27,X,n=(18,9,4))
    with p.group((0,11,-15),X,-16):
        p.b(enamel,(0,26,-15),(46,31,5),8,steps=(7,3,1))
        p.b("Alloy.Tin",(0,26,-12.5),(42,27.6,2.41),6)
        p.b("Paint.Cream",(0,26,-11.3),(39.2,25,1.27),4)
        if p.hi:
            p.b("Paper.Tide",(0,27,-10.48),(29.7,14,.66),1.11,roll=3)
            imprint(p,(0,27,-10.13),"04",7.8,"Resin.Moulded",Z,0,.124)
            p.b("Metal.Stained",(0,38,-17.5),(11,5,1.4),1)
            if p.near:
                p.border(patina,(0,26,-10.91),39.51,25.6,5.9,.52,n=6,steps=5)
                rubs(p,(10,27,-17.5),(16,2.2),"Alloy.File",BACK,5,5)
    latch(p,(0,7,15.63),2.92,"Alloy.OldNickel")
    for i,(x,z,angle) in enumerate(((-7,5,39),(6,-5,-145))):
        with p.group((x,15.8,z),Y,angle):
            crown=p.s("China.Bone",(x,15.8,z),(5.82,4.74,5.1),n=(23,12,6),m=(13,7,3),warp=.04)
            mottled(crown,lambda u,v,w:max(0,(z+2-w)/7),(.89,.68,.33))
            for s in SIGNS:
                p.curve("Hide.Raw",[(x+2*s,15.4,z-.41),(x+4*s,14,z-6),
                           (x+3.5*s,14.67,z-10),(x+s*(2.54+i*1.77),13.67,z-14+s*.94)],
                           (2.72,.56),n=(11,6,3),k=(13,6,3))
                if p.hi:
                    for u in SIGNS:
                        p.s("China.Bone",(x+s*2.31,15.62+u*1.93,z+2.39),
                            (2.93,2.59,3.25),n=(14,7,4),m=(8,4,3),warp=.023)
    if p.near:
        p.border("Alloy.File",(0,10.96,0),42.8,28.6,6.76,.81,Y,n=7,steps=6)
        rubs(p,(-8,6,15.65),(11,2),"Alloy.Pitted",Z,-6,6)

def p_0fa30027(p):  # Horizontal cider cask, hoop rust, cradle, oak tap and cellar stencil
    p.hero=(34,24)
    p.focus((0,195,285),412,-21,11)
    oak="Timber.Plank"
    old="Alloy.Pitted"
    center=(0,289,0)
    levels=[(205,-306),(213,-298),(221,-242),(235,-145),(244,-12),
            (242,74),(233,162),(213,272),(207,304),(191,304),(190,272)]
    if p.far:levels=[(212,-306),(247,0),(209,304)]
    barrel=p.l(oak,center,levels,Z,n=(54,25,10),crease=57)
    for f in barrel.faces:
        pts=[barrel.vertices[i] for i in f.ids]
        if len(pts)!=4 or min(q[2] for q in pts)==max(q[2] for q in pts):continue
        angles=[atan2(x,y-289) for x,y,z in pts]
        if max(angles)-min(angles)>pi:angles=[a%TAU for a in angles]
        f.uv=tuple((pt[2]/597,a*.47) for pt,a in zip(pts,angles))
    mottled(barrel,lambda x,y,z:max(0,1-y/267)*(.85+.1*sin(.09*x)),(.26,.31,.22))
    p.d("Timber.Spruce",(0,289,275),192,15,Z,n=(45,20,8))
    for s in SIGNS:
        p.b("Timber.Beam",(0,32,s*187),(445,64,97),8)
        for d in SIGNS:
            p.beam("Timber.Beam",(d*138,25,s*187),(d*188,147,s*187),78,78)
        for dz,r in ((283,218),(129,243)):
            p.r(old,(0,289,s*dz),r,r-12,29,Z,n=(44,21,6),bevel=0)
    p.d("Alloy.Patina",(0,186,306),25,61,Z,n=(21,10,4))
    p.d("Timber.Handle",(0,186,354),18,106,Z,n=(26,11,5))
    p.d(old,(0,165,390),16,62,n=(22,9,4))
    if p.hi:
        p.d("Timber.Turned",(0,210,375),10,62,n=(15,8,4))
        p.d("Timber.Nut",(0,239,375),11,102,X,n=(18,9,4))
        p.d(INK,(0,133,390),11,6,n=(16,7,4))
        p.t("Alloy.Foxed",(0,186,293),27,6,Z,n=(26,12,5),m=(7,4,3))
        for i in range(16):
            with p.group(center,Z,i*22.5):
                p.wire("Timber.Incision",[(0,289+r-.58,z) for r,z in levels[:9]],
                    1.82,n=(5,3,3))
                if p.near:
                    for z in (-283,283):p.d(old,(0,507,z),5.33,5.4,Y,n=7,bevel=0)
        if p.near:
            imprint(p,(0,353,282.63),"CIDER",58,"Paint.Garnet",Z,0,.114)
            imprint(p,(0,288,282.63),"08",32,"Oxide.Wash",Z,0)
            for j in range(-2,3):
                y=j*64+19
                p.b("Timber.Incision",(0,289+y,282.64),(2*sqrt(190**2-y*y),1.75,1.41),0,0)
            p.d("Timber.Nut",(0,532,23),23,18,n=24)
            for i in SIGNS:
                p.b(old,(i*124,31,235),(32,59,11),4)

def p_70eb945f(p):  # Scratched diver's mask, continuous rubber skirt, broken-in seals and salt on the strap
    p.hero=(27,23)
    p.focus((12,42,9),147,-21,18)
    black="Rubber.Soot"
    seal="Rubber.Case"
    edging="Paint.Midnight"
    def bezel(cx,side):
        curve=[(-33,-14),(-26,-26),(-4,-27),(24,-22),(32,-9),(33,15),
               (26,24),(7,27),(-25,25),(-33,16)]
        outline=[(side*x,y) for x,y in curve]
        k=p.q(6,3,1)
        contour=loft_spline([outline[-1]]+outline+outline[:2],k)[k:-k-1]
        def ring(scale,z):
            return [(cx+x*scale,39+y*scale,z-abs(x)*.035-x*side*.105) for x,y in contour]
        rings=[ring(a,z) for a,z in ([(1.28,-37),(1.21,-37),(1.11,-11),
               (.93,5),(.9,13),(1.1,13),(1.18,9),(1.17,2),(1.18,-22)] if p.hi else
               [(1.2,-37),(.91,-35),(.92,13),(1.17,12)])]
        closed_loft(p,black,rings,{4:edging,5:edging,7:seal},crease=62)
        if p.hi:
            p.wire(edging,ring(1,13),3.54,n=(9,5,4),closed=True)
            p.wire("Alloy.Tin",ring(.925,13.33),1.32,n=(6,4,3),closed=True)
        pane=p.loft("Crystal.Optical",[ring(.99,5),ring(.99,10)],crease=43)
        seal_ends(pane)
    for s in SIGNS:
        bezel(39*s,s)
        p.b("Alloy.Pitted",(78*s,39,-13),(13,36,27),4)
        p.b(seal,(s*41,6,-18),(56,12,39),5)
        if p.hi:
            p.d("Alloy.OldNickel",(83*s,39,-13),8.11,8.6,X,n=(19,9,4))
            p.b(black,(s*75,40,-37),(19,30,21),8)
    p.hull(black,[(0,32,43,12,0,8),(6,38,51,15,0,10),(17,35,52,14,0,9),
           (43,19,37,8,0,7),(62,12,23,5,0,-2)] if p.hi else
           [(0,38,56,5,0,8),(31,23,43,10,0,1),(66,11,33,4,0,-1)],steps=(5,2,1))
    p.b(edging,(0,62,9),(37,13,14),5)
    ribbon(p,[(-78,38,-16),(-102,47,-128),(-61,43,-156),(0,48,-161),
              (58,51,-166),(101,47,-148),(78,36,-22)],22,4.27,seal,Y,-.22,
              edge=black,k=(24,8,3),cols=(5,3,2))
    if p.hi:
        p.b("Alloy.Pitted",(0,63,16),(21,9,3),3)
        for s in SIGNS:
            p.screw((s*6,63,17.44),2,Z,"Alloy.File")
        if p.near:
            p.b("Paint.Navy",(0,49,-161),(68,27,8),7,roll=4)
            with p.group((0,49,-161),Z,4):
                imprint(p,(0,49,-165.05),"SYDNEY",8.21,"Paint.Linseed",BACK,0)
            rubs(p,(13,62,16.11),(7,2.11),"Paint.Primer",Z,-18,5)


def p_3c2b10c8(p):  # Pine cone, spiralling woody scales and a fan of fresh needles
    p.hero=(34,22)
    p.focus((5,53,3),85,-28,19)
    spine=[(11,0),(17,4),(20,11),(21,23),(20,39),(17,55),(13,69),(6,77),(2,79)]
    if p.far:spine=[(14,0),(28,9),(30,29),(26,50),(15,72),(4,78)]
    cone=p.l("Timber.Husk",O,spine,n=(27,16,8),crease=68)
    mottled(cone,lambda x,y,z:.32+.27*sin(.3*y+.22*x),(.49,.3,.14))
    if p.hi:
        for j in range(56 if p.near else 30):
            t=j/(56 if p.near else 30)
            h=3+67*t
            w=9.8+2.38*sin(pi*t)-6.2*t**4
            r=13+5*sin(t*4)-2.3*t
            with p.group(O,Y,137.51*j):
                h1=h+11-3*cos(pi*t)
                wood=("Bark.Twig","Timber.Nut","Timber.Beam","Timber.Plank")[j%4]
                pts=[(r-4,h,3.7,2.7),(r+3,h+2,w*.66,3.7),(r+7.6,h1-5,w,3.74),
                     (r+9.6,h1-2,w*.91,2.7),(r+11.23,h1+.7,w*.62,1.67),(r+11.84,h1+1.73,2.7,1)]
                if p.mid:pts=pts[::2]+pts[-1:]
                m=p.q(9,6,4)
                scale=p.loft(wood,[[(x*sin(TAU*i/m),y+v*cos(TAU*i/m)-1.42*sin(TAU*i/m)**2,
                                      z+v*.32*cos(TAU*i/m)) for i in range(m)] for z,y,x,v in pts],
                           bands={len(pts)-2:"Timber.Scrape"},crease=58)
                mottled(scale,lambda x,y,z:max(0,.9-(z-r)*.075),(.42,.33,.16))
    branch=[(5,39,-6),(21,83,-11),(35,102,5),(13,122,0)]
    p.curve("Flora.Stalk",branch,(2.2,.82),n=(12,6,4),k=(21,11,5))
    for i in range(p.q(10,8,5)):
        a=TAU*i/p.q(10,8,5)
        tip=(13+25*sin(a),125+12*cos(3*a+.65),28*cos(a))
        blade_leaf(p,[(13,121.6,0),(13+6*sin(a),130,7*cos(a)),
                   (tip[0],142,tip[2]),tip],3.9,(cos(a),0,-sin(a)),
                   "Flora.Wilt" if i%4==1 else LEAF,.12,False,
                   ((11,4),(6,3),(3,2)),.13,.29)
    if p.near:
        for j in range(3):
            with p.group((13,121,0),Y,j*120):
                p.s("Flora.Sepal",(13,121.6,1.2),(1.09,4.51,.87),n=8,m=5)



def p_7ec9cf80(p):  # Parlour grand with both lids shut, shaped rim, pedal lyre and small casters
    p.hero=(39,22)
    p.focus((-77,783,672),1411,-31,21)
    lacquer="Timber.Ebony"
    edge="Resin.Polish"
    metal="Alloy.Patina"
    foot=[(-685,836),(-729,784),(-729,389),(-729,-26),(-729,-455),(-682,-697),(-560,-806),(-265,-859),
          (-13,-788),(172,-583),(279,-259),(470,4),(685,161),(729,382),(729,774),(686,836),(253,836),(-266,836)]
    for i,(x,z) in enumerate(((-614,622),(614,622),(-348,-680))):
        p.hull(lacquer,[(39,55,66,9,x,z),(131,63,78,10,x,z),
              (531,113,124,14,x,z),(565,150,155,14,x,z),(642,155,159,14,x,z)]
              if p.hi else [(34,61,79,9,x,z),(625,146,159,13,x,z)],steps=(4,2,0))
        p.d(metal,(x,26,z),32,52,n=(28,13,6))
        if p.hi:
            p.slab(edge,(x,521,z),(141,35,142),7)
            p.slab(metal,(x,81,z),(73,51,86),14)
    def body(mat,h,t,scale):
        return cutout(p,[(-x*scale,z*scale) for x,z in foot],mat,h,t,.01,
                      (8,3,1),Y,binding=edge)
    body(lacquer,727,277,1.)
    body(edge,880,37,1.023)
    p.b("Timber.Fingerboard",(0,675,837),(1429,98,178),21)
    p.b("Resin.Moulded",(0,766,866),(1233,106,101),29)
    for s in SIGNS:
        p.b(lacquer,(s*670,741,842),(148,183,174),27)
        if p.hi:
            p.b(metal,(s*510,813,918),(99,19,9),6)
            p.rod(edge,(s*87,136,397),(s*87,648,397),21.7,n=15)
    p.b(lacquer,(0,144,399),(253,61,113),19)
    p.b(lacquer,(0,379,396),(77,492,67),19)
    if p.hi:
        for i in (-1,0,1):
            p.beam(metal,(i*60,152,445),(i*64,114,607),28,18)
            p.slab("Alloy.Gilt",(i*64,111,599),(46,19,73),19)
        p.b("Alloy.Foxed",(0,717,925),(1323,8,7),3)
        imprint(p,(0,770,916.61),"1885",33,"Alloy.Gilt",Z,0,.13)
        p.b("Timber.Beam",(0,587,367),(1234,48,139),11)
        p.d("Alloy.Tin",(-723,892,-19),10,693,Z,n=(14,7,4))
        if p.near:
            rubs(p,(457,674,926),(234,27),"Timber.Scrape",Z,3,7)
            rubs(p,(-361,898.5,494),(282,47),"Hide.Lining",Y,11,6)
            for i in (-1,0,1):
                p.b("Alloy.Patina",(i*345,895,586),(68,91,12),6,axis=Y)
                p.d("Alloy.Foxed",(i*345,899,586),9.62,90,X,n=15)

def p_6ca3c209(p):  # Flight saddle, hand-stitched flaps, padded cantle, scuffed irons and buckles
    p.hero=(38,23)
    p.focus((173,271,22),462,46,19)
    leather="Hide.Pullup"
    flap="Hide.Porter"
    metal="Alloy.OldNickel"
    def tree(u,v):
        t=2*u-1
        x=(196-35*sin(v*pi))*t
        y=291-233*t**2+67*(2*v-1)**2+13*sin(v*pi*2)
        return (x,y,281*(2*v-1)*(1-.18*t**4))
    pad=p.skin("Cloth.Wool",tree,(19,10,4),(29,15,7),36,edge="Cloth.Binding")
    mottled(pad,lambda x,y,z:.24+.34*cos(.021*z),(.72,.56,.44))
    p.skin(leather,lambda u,v:add(tree(.16+.68*u,.021+.956*v),(0,26,0)),
           (16,8,3),(15,9,4),33,edge="Hide.Nap")
    for z,h,w in ((-227,395,147),(199,363,119)):
        p.s(flap,(0,h,z),(w,46,51),n=(25,13,6),m=(14,7,3),warp=.018)
        if p.hi:
            p.curve("Hide.Blonde",[(-w*.9,h-2,z),(-w*.65,h+57,z+7),(w*.65,h+57,z+7),(w*.91,h,z)],
                    7.21,n=(7,4,3),k=(19,10,3))
    for s in SIGNS:
        x=s*192
        p.b(metal,(x,9,17),(28,18,144),7)
        p.curve(metal,[(x,9,-49),(x,129,-65),(x,129,97),(x,9,85)],
                9.84,n=(9,6,4),k=(23,11,5))
        p.beam(flap,(x,87,18),(s*103,221,18),53,19,roll=90)
        if p.hi:
            p.b("Hide.Lining",(x,16,16),(53,9,132),3)
            p.b(flap,(s*149,201,-16),(269,207,26),75,axis=X,roll=6,steps=(8,4,1))
            p.border("Hide.Blonde",(s*162,201,-16),246,182,67,2.6,X,n=(6,4,3),steps=(6,3,1))
            p.b("Hide.Black",(s*173,169,16),(43,166,22),7,axis=X)
            p.border("Alloy.Patina",(s*186,178,16),56,63,12,5,X,n=(7,4,3))
            p.d(metal,(s*188,197,16),7.15,14,X,n=(12,7,4))
            if p.near:
                for z in (-121,93):p.d("Alloy.Foxed",(s*162,230,z),10.2,8,X,n=14)

def p_3f45e201(p):  # A bicolour glass marble on a pair of tarnished curving rails
    p.hero=(32,29)
    p.focus((14,57,1),111,30,22)
    metal="Alloy.Zinc"
    bed="Metal.Stained"
    for x in (-82,16,87):
        p.slab(bed,(x,6,.0016*x*x),(26,12,77),5)
        for s in SIGNS:
            p.b("Resin.Polish",(x,16,s*24+.0016*x*x),(19,16,22),4)
            if p.near:
                p.d("Alloy.Pitted",(x,11,s*32+.0016*x*x),4.1,5,n=9)
    for s in SIGNS:
        p.wire(metal,[(x,26,.0016*x*x+s*23) for x in
               [-113+226*j/p.q(26,13,5) for j in range(1+p.q(26,13,5))]],6.7,
                n=(13,7,4))
        p.b("Paint.Aubergine",(91,37,13+s*23),(14,29,16),5)
    c=(16,58,.41)
    body=p.s("Crystal.Flint",c,(34,34,34),n=(57,26,8),m=(32,13,5),foot=.009)
    if p.hi:
        orb=p.s("Glass.Opal",(16,56.2,.41),(28.2,32.71,28.4),n=(39,21,6),m=(19,9,3),foot=.009)
        for i,(x,y,z) in enumerate(orb.vertices):
            d=y-58-.46*(x-16)-.28*z-5.78*sin(z*.19+.27)
            t=max(0,min(1,.48+d*.026))
            orb.colors[i]=mix((.049,.17,.84),(1,.76,.115),t*t*(3-2*t))
        if p.near:
            for j in range(2):
                def trace(i):
                    a=TAU*i/57
                    y=2.5+9*sin(2*a+.61*j)+9.6*sin(a)-j*5
                    r=sqrt((29.6-j*1.2)**2-y*y)
                    return add(c,(r*sin(a),y,r*cos(a)))
                p.wire("Optics.Blue" if j else "Light.NeonMilk",[trace(i) for i in range(57)],
                       1.71 if j else 1.04,n=6,closed=True)
    else:
        for i,f in enumerate(body.faces):f.mat="Optics.Cyan" if i<17 else "Light.Amber"

def p_c51ab9a3(p):  # Shallow punt with blunt stern, wet waterline, a hide-covered thwart and a boat hook
    p.hero=(34,32)
    p.focus((663,316,33),1920,-18,41)
    wood="Timber.Salt"
    tar="Paint.Asphalt"
    green="Paint.Moss"
    steps=p.q(5,3,1)
    edge=[(-1623,-382),(-1516,-441),(-813,-483),(323,-468),(1145,-329),(1661,-88),
          (1674,49),(1247,315),(398,472),(-796,491),(-1474,449),(-1624,382),(-1626,1)]
    def row(w,d,y,extra=0):
        outline=loft_spline([edge[-1]]+edge+edge[:2],steps)[steps:-steps-1]
        return [(x*w,y+extra*(x/1674)**4,z*d) for x,z in outline]
    profile=[(.838,.62,0),(.85,.63,32),(.91,.81,94),(.966,.917,224),
             (1,1,p.q(366,366,387)),(.981,.935,p.q(367,367,389)),(.94,.86,226),(.89,.76,132),(.82,.59,39)]
    if p.far:profile=[profile[i] for i in (0,2,4,5,7,8)]
    boat=seal_ends(p.loft(green,[row(w,d,h,96*h/366 if h>39 else 0) for w,d,h in profile],
          bands={0:tar,1:tar,2:green,3:green,4:wood,5:"Timber.Beam",6:wood,7:wood},crease=42))
    mottled(boat,lambda x,y,z:max(0,1-y/203+.19*sin(.009*x+.02*z)),(.39,.4,.36))
    if p.hi:
        closed_loft(p,"Timber.Plank",[row(w,d,h,96) for w,d,h in
                    [(1.006,1.018,346),(1.009,1.026,375),(1.003,1.006,389),
                     (.975,.918,389),(.97,.904,376),(.977,.913,353)]])
        p.wire("Timber.Beam",row(.966,.916,225,59),12,n=(7,4,3),closed=True)
    p.slab("Timber.Plank",(-1527,332,0),(183,124,757),11)
    for x,d in ((-757,914),(434,869)):
        p.slab("Timber.Plank",(x,264,0),(233,49,d),16)
        if p.hi:
            for s in SIGNS:
                p.beam("Timber.Beam",(x,46,s*231),(x,255,s*366),44,58)
    p.b("Cloth.Olive",(-753,315,-84),(245,66,457),28,steps=(6,3,1))
    p.d("Timber.Handle",(13,303,238),22.6,2360,X,n=(19,10,4))
    p.d("Metal.Stained",(1141,303,238),28,147,X,n=(17,9,5))
    if p.hi:
        p.curve("Metal.Stained",[(1176,303,238),(1311,318,201),(1270,331,116),(1166,326,146)],
              (19,7),n=(9,5,4),k=(19,8,3))
        for z in (-224,69):
            p.b("Cloth.Wool",(-757,333,z),(257,34,46),13)
        p.b("Hide.Porter",(848,122,-47),(379,103,324),31,steps=(7,3,1))
        for s in SIGNS:
            p.b("Cloth.Olive",(849+87*s,131,-45),(38,104,333),11)
        if p.near:
            for x in (-960,202,644):
                p.slab("Timber.Plank",(x,83,-6),(147,89,574),9)
            p.d("Alloy.Blackened",(-1517,399,-171),34,88,n=16)
            for j in range(4):
                p.t("Cloth.Warp",(-1517,404+12*j,-171),42+j,8.51,n=23,m=6)
            p.curve("Cloth.Warp",[(-1518,413,-129),(-1486,411,106),
                       (-1362,321,295),(-1081,67,206)],9.2,n=8,k=23)

def p_944aac31(p):  # Overstuffed mailbag with a sheaf of letters and a slung canvas shoulder strap
    p.hero=(33,29)
    p.focus((-51,275,42),343,-31,24)
    ox="Hide.Porter"
    old="Hide.Oxblood"
    lip="Hide.Lining"
    metal="Alloy.Foxed"
    p.hull(ox,[(0,327,116,31),(13,348,142,37),(43,372,156,38),
        (104,375,141,32),(167,392,167,28),(212,380,157,23)] if p.hi else
         [(0,343,129,21),(213,385,158,23)],steps=(7,3,1))
    p.slab("Cloth.Plum",(0,212,0),(352,14,133),19)
    p.b(old,(0,152,70),(361,159,38),36,12,steps=(8,4,1))
    p.b(lip,(0,97,89),(295,12,6),4)
    p.b(ox,(0,83,92),(42,112,13),12)
    latch(p,(0,87,102),22,metal)
    p.b(ox,(0,211,-68),(337,144,22),31,steps=(6,2,1))
    stack=[(-71,244,-43,174,173,-11),(57,249,-24,206,139,8),(68,230,-5,176,141,-23),
           (-68,223,14,186,143,11),(71,218,35,176,114,-6),(8,221,56,178,97,4)]
    for i,(x,y,z,w,h,a) in enumerate(stack):
        with p.group((x,y,z),Z,a):
            card=("Paper.Aged","Paper.Return","Paper.Tide")[i%3]
            p.b(card,(x,y,z),(w,h,10.2),4,steps=(3,1,0))
            if p.hi:
                z+=5.26
                if i in (0,2,4):
                    p.b("Paint.Garnet",(x+w*.34,y+h*.29,z),(28,33,1.4),2,steps=(2,0,0))
                    p.b("Paper.Kraft",(x+w*.34,y+h*.29,z+.67),(21,25,1.1),2,steps=(2,0,0))
                    if p.near:
                        p.t("Paper.Carbon",(x+w*.26,y+h*.25,z+1.04),16,1.11,Z,n=23,m=5)
                else:
                    p.cut("Paper.Ivory",[(x-w*.48,y+h*.48),(x+w*.48,y+h*.48),(x,y)],1.56,z)
                    p.d("Paint.Oxide",(x,y+6,z+.81),12,2,Z,n=(18,8,4))
    for s in SIGNS:
        p.b(ox,(s*186,173,0),(28,88,51),11)
        p.t(metal,(s*191,222,0),27,6.42,X,n=(27,12,5),m=(7,4,3))
    ribbon(p,[(-193,230,-15),(-254,437,-174),(-142,364,-191),(-15,339,-179),
              (177,306,-181),(244,387,-103),(193,235,-16)],47,8.7,"Cloth.Olive",
              Z,.41,edge=ox,k=(21,11,5),cols=(5,3,2))
    if p.near:
        for s in SIGNS:
            stitched(p,(s*27,113,89),(s*143,113,89),14,"Wax.Thread",1.47)
            p.d("Alloy.Gilt",(s*189,172,24),8,11,Z,n=13)
        imprint(p,(92,157,89.11),"POST",26,"Paper.Tide",Z,0,.135)
        rubs(p,(-104,139,89),(86,13),"Hide.Blonde",Z,-27,6)


def p_f962dfac(p):  # Long-necked three-string lute, rubbed skin, low bridge and three dark pegs
    p.hero=(26,17)
    p.focus((-8,172,31),363,29,26)
    maple="Timber.Maple"
    neck="Timber.Fingerboard"
    skin="Hide.Raw"
    p.b("Timber.Beam",(0,135,0),(223,242,103),59,15,steps=(10,5,1))
    belly=p.b(skin,(0,136,48),(228,236,16),61,7,steps=(10,4,1))
    p.b("Hide.RawSeam",(0,135,-49),(225,236,16),59,6,steps=(8,3,1))
    mottled(belly,lambda x,y,z:.23+.47*max(0,1-hypot(x+29,y-146)/62)+.21*sin(.03*y),
            (.61,.39,.22))
    p.b(neck,(0,14,4),(65,28,53),9)
    finger=p.hull(neck,[(196,71,54,15,0,21),(252,46,51,11,0,22),(313,37,43,11,0,26),
                   (808,28,37,9,0,30),(852,39,38,7,0,31)],
                   steps=(6,3,0))
    long_grain(finger,543)
    long_grain(p.b("Timber.Ebony",(0,543,49),(32,617,8),3),567)
    cap=p.hull(maple,[(835,33,37,6,0,31),(879,56,51,10,0,18),
                     (963,67,47,8,0,-6),(987,74,42,9,0,-23),(1006,83,36,9,0,-46)],
               steps=(5,2,0))
    long_grain(cap,231)
    for i in range(3):
        s=-1 if i%2 else 1
        h=879+37*i
        z=23-11*i
        with p.group((0,h,z),Z,7*s):
            p.d(neck,(s*17,h,z),9,118,X,n=(19,9,4))
            p.l("Resin.Polish",(s*54,h,z),[(10,1),(12,7),(15,21),(19,35),(19,58),(14,63)],
                    (s,0,0),n=(10,6,4),crease=39)
            if p.hi:
                p.d("Alloy.Gilt",(s*39,h,z),13,12,X,n=(18,9,4))
                p.d("Alloy.Tin",(s*114,h,z),11,8,X,n=(17,8,4))
    p.b("Cloth.Strap",(0,35,42),(76,43,49),17,steps=(6,3,1))
    p.b("China.Bone",(0,97,62),(84,7,19),2)
    p.b("China.Bone",(0,842,53),(47,12,11),4)
    if p.hi:
        for i,x in enumerate((-11,0,11)):
            p.wire("Wax.Thread" if i!=2 else "Cloth.Flax",
                  [(x,38,60),(x,97,71.81),(x,842,59),(x,879+37*i,23-11*i)],
                  1.12+i*.46,n=(7,4,3))
            p.d("Alloy.Tin",(x,39,64),4.83,8.14,Z,n=(13,7,3))
        if p.near:
            p.border("Hide.Lining",(0,134,54),211,222,56,3.84,n=7,steps=9)
            p.border("Hide.Porter",(0,135,-56),210,222,56,3.67,n=6,steps=7)
            for i in (-1,1):
                p.b("Cloth.Plum",(i*19,274,-2),(18,94,35),8)
            rubs(p,(-44,133,56),(56,5),"Hide.Lining",Z,31,12)
            rubs(p,(9,413,53),(191,4),"Timber.Beam",Z,89,7)

def p_4305bb2f(p):  # Plaster cast in a stitched indigo sling, padded rim and dried marker
    p.hero=(27,21)
    p.focus((93,123,23),319,-16,34)
    linen="Cloth.Sacking"
    blue="Cloth.Indigo"
    stations=[(-148,66),(-121,71),(-42,61),(44,54),(109,48),(143,47),(186,61)]
    curves=[(r,x) for x,r in stations]+[(r-12,x) for x,r in reversed(stations)]
    cast=p.l("Stone.Gypsum",(0,103,0),curves if p.hi else
          [(66,-148),(50,93),(60,186),(47,186),(37,90),(54,-148)],X,n=(43,23,10),loop=True,
          crease=57,bands={i:linen for i in range(6,len(curves))})
    cast.transform(lambda x,y,z:(x,y+.066*(x+34)+.98*sin(.136*x+.27*z),z*.81))
    mottled(cast,lambda x,y,z:.29+.31*max(0,(x-132)/52)+.22*cos(.027*x+.09*y),
                 (.74,.61,.41))
    def pouch(u,v):
        x=-176+289*u
        a=(v-.5)*pi*1.16
        s=sin(a)
        return (x,max(6,72-62*cos(a)+5*sin(7*u+.2)+.00093*(x+35)**2),
                s*(68-17*u+2.35*sin(14*u+.42*a)))
    sling=p.skin(blue,pouch,(21,10,4),(24,12,5),6.41,edge="Cloth.Binding")
    sling.transform(lambda x,y,z:(x,max(.76,y),z))
    p.slab("Cloth.Night",(-43,p.q(6,6,11),0),(203,p.q(12,12,22),55),16)
    for s in SIGNS:
        path=[(-159,71,s*63),(-118,96,s*67),(-51,334,s*17),(8,334,s*17),
              (64,334,s*17),(77,173,s*45),(97,67,s*48)]
        ribbon(p,path,34,5.2,blue,Z,.1,edge="Cloth.Binding",k=(15,8,3),cols=(4,3,2))
        if p.hi:
            p.wire("Cloth.Binding",[pouch(i/20,(s+1)*.5) for i in range(21)],3.52,n=(7,4,3))
    p.b("Cloth.Wool",(7,327,0),(61,29,56),10)
    if p.hi:
        p.t("Cloth.Kapok",(185,117,0),52,7,X,n=(38,18,4),m=(7,4,3)).transform(
            lambda x,y,z:(x,y,z*.81))
        with surface_print(p,cast,0):
            for path in (((142,124),(148,129),(148,121),(148,113),(148,106)),
                         ((155,130),(162,130),(171,130),(167,124),(164,118),(161,112),(159,106))):
                p.wire("Pigment.Dry",[(x,y,.48) for x,y in path],1.58,n=(7,4,3))
        p.b("Alloy.OldNickel",(7,337,19),(45,18,23),5)
        if p.near:
            p.b("Cloth.Night",(7,335,31),(31,12,5),3)
            with surface_print(p,cast,0):
                pts=[(111,90,0),(105,95,0),(101,95,0),(99,88,0),(102,84,0),(116,79,0),
                     (120,90,0),(118,99,0),(113,98,0),(111,95,0)]
                p.wire("Pigment.Print",[(x+13,y+29,z) for x,y,z in pts],1.57,n=6)

def p_027b775c(p):  # Torn wallpaper over lath and plaster, worn horizontal strip scored with dots and dashes
    p.hero=(27,18)
    p.focus((-14,262,37),407,-24,24)
    plaster="Stone.Gypsum"
    paint="Paint.Linseed"
    old="Timber.Plank"
    p.b(old,(0,295,-12),(629,590,46),5)
    for x in (-261,248):
        long_grain(p.b("Timber.Beam",(x,295,-52),(67,583,46),4))
    if p.hi:
        p.b(plaster,(0,293,8),(629,566,16),4)
        p.b(plaster,(0,446,19),(634,286,14),2)
        p.b(plaster,(0,95,19),(634,179,14),2)
    else:p.b(plaster,(0,294,14),(634,581,24),6)
    def wall(u,v):
        x=619*(u-.5)
        a=max(0,1-(1-u)*4.6-v*4.2)
        return (x,325+249*v+7*sin(13*u)*cos(v*pi)+(16*sin(42*u)+12*cos(23*u)+7*cos(8*u))*(1-v)**7+27*a,
                26+.17*cos(x*.25)+27*a*a)
    paper=p.skin("Paper.Wallpaper",wall,(24,10,4),(37,17,6),2.26,back="Paper.Aged",
                 edge="Paper.Cut")
    mottled(paper,lambda x,y,z:.36+.21*sin(x*.053)+.27*max(0,(385-y)/108),
            (.72,.56,.45))
    p.b("Paper.Wallpaper",(0,120,26),(623,119,2.7),2)
    p.b(paint,(0,52,29),(643,99,39),6)
    p.b("Timber.Spruce",(0,104,35),(646,13,34),4)
    if p.hi:
        p.b("Timber.Scrape",(0,19,49),(644,26,13),5)
        p.b("Paint.Havana",(0,92,49),(643,8,6),2)
        for x in (-279,-104,169,285):
            p.d("Alloy.Foxed",(x,61,48),5.7,4.41,Z,n=(11,6,4))
        # All the bevels cut into a single, backed strip of plaster.
        block=Part("indents",plaster,51)
        cache={}
        sides={}
        def corner(x,y,z):
            pt=round(x,5),round(y,5),z
            if pt not in cache:cache[pt]=block.vertex(pt)
            return cache[pt]
        k=p.q(4,2,1)
        grid0=[(-1+2*i/k,-1) for i in range(k)]+[(1,-1+2*i/k) for i in range(k)]
        grid0+=[(-u,-v) for u,v in grid0]
        for row,sequence in enumerate((".-...-..-","-..--...-")):
            for i,symbol in enumerate(sequence):
                x,y=(i-4)*634/9,275-61*row
                front=[corner(x+u*317/9,y+30.5*v,26) for u,v in grid0]
                back=[corner(x+u*317/9,y+30.5*v,14) for u,v in grid0]
                stitch(block,back,[block.vertex((x,y,14))])
                for j,(a,b) in enumerate(zip(front,front[1:]+front[:1])):
                    if (b,a) in sides:del sides[b,a]
                    else:sides[a,b]=back[j],back[(j+1)%len(back)]
                last=front
                for width,z,mat in ((1.,26,plaster),(.82,23.7,"Stone.Lime"),(.61,19,"Clay.Unglazed")):
                    hole=[]
                    for u,v in grid0:
                        r=width*(1+.026*sin(9*u+5*v+.37*i))/hypot(u,v)
                        dx=(24 if symbol=="-" else 9.77)*u*r
                        dy=9.3*v*r+dx*.074+sin(1.16*i+.41*row)*3.8
                        hole.append(block.vertex((x+dx,y+dy,z)))
                    stitch(block,last,hole,mat)
                    last=hole
                block.face(last,"Timber.Incision")
        for (a,b),(c,d) in sides.items():block.face((a,b,d,c))
        p.put(block)
        if p.near:
            for i in range(7):
                p.b("Timber.Salt",(0,45+82*i,-34),(617,27,13),4)
            rubs(p,(100,62,48.5),(113,32),"Timber.Scrape",Z,-6,11)
            rubs(p,(-169,242,26),(88,8),"Stone.Chalk",Z,-16,11)
            for x in (-126,189):
                p.screw((x,99,52),5,Z,"Alloy.Zinc")

def p_83bcd077(p):  # Clutch disc, worn linings, sprung hub, rivets through the friction ring
    p.hero=(31,44)
    p.focus((11,32,12),179,-17,51)
    iron="Alloy.Pitted"
    zinc="Alloy.Zinc"
    black="Alloy.Blackened"
    p.r(black,(0,13,0),69,14,9,n=(41,24,10),bevel=0)
    p.r("Alloy.File",(0,14,0),91,65,5,n=(47,25,9),bevel=0)
    perforated_wheel(p,(0,13.5,0),72,108,14,12,4.03,"Rubber.Case","Alloy.File")
    p.r("Steel.Worn",(0,18,0),59,14.5,12,n=(35,20,8),bevel=0)
    p.r("Alloy.Foxed",(0,18,0),25,12.8,36,n=(36,15,7))
    if p.hi:
        p.r("Alloy.File",(0,35,0),21,13.46,4,n=(33,16,6),bevel=0)
        for i in range(6):
            with p.group(O,Y,i*60+15):
                p.b("Alloy.Blackened",(0,23,41),(36,8.6,19.3),4,steps=(1,0,0))
                p.d(black,(0,26,41),6.11,33,X,n=(10,6,4),bevel=0)
                k=p.q(33,18,4)
                p.wire("Paint.Primer" if i%2 else "Paint.Ochre",
                     [(-14+28*t/k,26+7.44*cos(4*TAU*t/k),41+7.44*sin(4*TAU*t/k)) for t in range(k+1)],
                     2.16,n=(5,4,3))
            with p.group(O,Y,i*60+45):
                p.d(zinc,(0,24,43),5.32,6.77,n=(10,6,4),bevel=0)
                p.d(iron,(0,25,43),3.1,6.83,n=(6,6,3),bevel=0)
        for i in range(12):
            with p.group(O,Y,i*30):
                p.b("Oxide.Wash",(0,20.5,90),(2.21,35.11,1.13),0,0,roll=6,axis=Y)
        if p.near:
            for i in range(15):
                with p.group(O,Y,24*i):
                    p.b(zinc,(0,17,12.89),(2.56,31,2.71),0,0,steps=(0,0,0))
            for r in (76,98,104):
                p.r(iron,(0,20.61,0),r+.65,r-.43,.44,n=43,bevel=0)

def p_e60e12ee(p):  # Four panel manuscript, curling at the lower corner, nib, keeper and spare pages
    p.hero=(16,57)
    p.focus((13,11,58),292,-11,60)
    p.slab("Paper.Kraft",(0,2.8,0),(291,5.6,379),5)
    for i in range(3):
        p.slab("Paper.Aged" if i%2 else "Paper.Return",(1.6*i,6.08+i*1.21,0),
               (254,1.42,361),3.32,roll=1.84*sin(i*2+1.2))
    rows=p.q(22,12,4)
    cols=p.q(16,9,3)
    coords=[]
    def top(u,v):
        x=(u-.5)*254
        z=(v-.5)*361
        y=9.48+.38*sin(x*.042+z*.016)+17.3*max(0,1-(1-u)*4.82-(1-v)*4.5)**2
        return (x,y,z)
    for j in range(rows):
        for i in range(cols):
            coords.append((i/(cols-1),j/(rows-1)))
    front=p.put(sheet("original","Paper.InkStrip",[top(u,v) for u,v in coords],
           [tuple(reversed(f)) for f in grid(rows,cols)],.75,uv=coords,
           back="Paper.Ivory",edge="Paper.Fuzz"))
    p.b("Alloy.Blackened",(-55,10,-179),(58,13,29),3)
    if p.hi:
        p.b("Alloy.OldNickel",(-55,16,-185),(54,7,7),3)
        p.wire("Alloy.Tin",round_bends([(-75,17,-182),(-72,22,-204),(-69,20,-213),
               (-40,20,-213),(-37,19,-206),(-36,17,-182)],3.4,3),1.42,n=(8,4,3))
    else:p.b("Alloy.Tin",(-55,17,-195),(34,9,38),4)
    with p.group((96,16,29),Y,14):
        p.l("Timber.Fingerboard",(96,14.73,28),[(4.5,-98),(6,-95),(6.6,-66),(4.9,-17),
             (6,24),(7.1,37),(7.2,44),(5.7,48)] if p.hi else [(5,-98),(6.8,48)],
             Z,n=(26,12,5),crease=67)
        p.d("Alloy.Foxed",(96,15.2,75),6.84,17,Z,n=(19,10,4))
        p.hull("Alloy.OldNickel",[(80,9,6,2,96,15),(92,15,5,2,96,14),
              (98,13,5,2,96,13),(119,1.5,1, .39,96,10)],Z,steps=(4,1,0))
        if p.hi:
            p.d(INK,(96,16,96),2.1,4,Y,n=(11,7,4))
            p.rod("Metal.Grey",(96,16.31,98),(96,10.46,118),.63,n=(7,4,3))
            for i in range(3):
                p.t("Alloy.File",(96,15.2,70+i*4.7),6.71,.94,Z,n=(21,9,4),m=(7,4,3))
    if p.near:
        with top_print(p,front):
            for j in range(7):
                x,z=-100+5*j,-144-6*sin(j*2.74)
                p.s("Paper.Carbon",(x,0,z),(.48+j*.21,.26,.69+j*.24),n=8,m=4)
        p.slab("Rubber.Backing",(-108,16,112),(33,15,56),4,roll=12)
        p.slab("Paper.Kraft",(-109,16,106),(35,16,37),3,roll=12)
        with p.group((-109,16,106),Y,12):
            imprint(p,(-109,24.04,106),"B",17,INK)
    else:
        p.slab("Rubber.Backing",(-108,16,112),(34,16,56),4,roll=12)



def p_a4668884(p):  # Sea air has lifted the paint on this small keyboard. One chipped key and oxidised grille
    p.hero=(26,39)
    p.focus((61,61,3),503,-19,39)
    red="Paint.Claret"
    black="Resin.Moulded"
    keymat="Paint.Linseed"
    p.slab(black,(0,17,0),(643,34,249),23)
    p.slab(red,(0,38,-61),(636,41,125),16)
    p.slab(black,(0,32,54),(535,17,123),6)
    for s in SIGNS:
        p.slab(red,(s*292,34,48),(56,43,148),14)
        p.slab("Alloy.Blackened",(s*223,58,-64),(136,9,88),18)
        p.slab("Alloy.Woven",(s*223,62,-64),(121,7,75),15)
    if p.hi:
        for i in range(22):
            x=23.71*(i-10.5)
            m="Paint.Cream" if i in (3,14,21) else keymat
            p.slab(m,(x,43.94+.49*sin(i*3.31),56),(22.74,16,111),2.79,steps=(1,0,0))
            if i%7 not in (2,6) and i!=21:
                p.slab("Resin.Polish",(x+11.8,58.24,31),(13.94,21,72),2.79,steps=(1,0,0))
        p.slab(black,(-18,58,-67),(93,8,47),6)
        p.slab("Paint.SageMilk",(-18,62,-67),(78,4.3,39),4)
        imprint(p,(-17,64.21,-67),"120",17,INK)
        for i in range(4):
            p.slab("Paint.Fog" if i else "Paint.Carmine",(44+i*22,60,-55),(16,9,23),4,steps=(2,0,0))
        p.d("Alloy.Zinc",(-110,61,-67),19,14,n=(24,10,4))
        p.d(GRIP,(-110,68,-67),15,14,n=(22,9,5))
        if p.near:
            p.ticks((-110,58.53,-67),29,11,236,"Paper.Cut",Y,.24,.065)
            p.b(INK,(66,14,-123),(169,20,8),5)
            for i in (-1,0,1):
                p.d("Alloy.OldNickel",(55+i*38,14,-126),7.9,9,Z,n=13)
                p.d("Rubber.Fretted",(55+i*38,14,-131),4.2,4,Z,n=13)
            p.slab("Rubber.Case",(-33,1,-12),(246,4,136),11)
            p.b("Paint.Fog",(0,29,124),(207,5,1.54),1)
            for s in SIGNS:
                rubs(p,(s*284,55.5,63),(94,11),"Alloy.Bare",Y,88,8)
                for u in SIGNS:
                    p.screw((s*288,58,-64+31*u),4,Y,"Alloy.Pitted")
            rubs(p,(-130.405,51.94+.49*sin(16.55),96),(12,4),"Paint.Havana",Y,54,4)
    else:
        p.slab(keymat,(0,45,58),(521,22,114),6)
        p.slab("Resin.Polish",(0,59,31),(484,19,57),4)
        p.d(GRIP,(-110,66,-67),18,18,n=6)


def p_bd482392(p):  # Marathon trainer, grit in the flex grooves, loosened lacing and overbuilt heel counter
    from math import exp
    p.hero=(27,26)
    p.focus((-4,85,13),203,-18,39)
    mesh="Cloth.Jersey"
    foam="Hide.Raw"
    soft="Cloth.Night"
    rubber="Rubber.Case"
    heel="Hide.Porter"
    def ring(n,left,right,r,h,lift=1):
        row=[]
        for j in range(n):
            a=TAU*j/n
            x=.5*(left+right-(right-left)*cos(a))
            t=(x+151)/303
            z=r*sin(a)*(1+.46*cos(a)**2+.178*cos(a)-.163*exp(-((t-.62)/.154)**2))
            z+=2.7*sin(a*2)*max(0,(62-h)/47)
            y=h+lift*(18.4*max(0,(-79-x)/75)**1.97+4.8*max(0,(x-97)/53)**2+
                      7.6*exp(-((x-49)/33)**2))
            if h<7 and ((-121<x<-13) or (77<x<113)):y=h
            if h>=80:y+=4.47*sin(a*3+.37)-6.27*cos(2*a)
            row.append((x,y,z))
        return row
    n=p.q(54,30,12)
    base=[(-148,143,50,3),(-151,151,53,10),(-148,152,54,15),(-146,148,52,24),
          (-140,143,49,30)]
    if p.far:base=base[::2]
    sole=star_caps(p.loft(foam,[ring(n,*q) for q in base],bands={0:rubber,2:"Cloth.Wool"},crease=56))
    mottled(sole,lambda x,y,z:.28+.24*sin(x*.099)+.38*max(0,(20-y)/17),(.51,.42,.3))
    spec=[(-141,141,48,25,.9),(-137,140,48,41,.72),(-125,137,48,51,.55),
          (-98,136,47,59,.38),(-56,134,46,68,.26),(-18,133,45,83,.13),(3,132,44,99,.08),
          (21,125,41,111,0),(33,113,31,112,0),(32,108,28,94,0),(28,102,24,51,0)]
    if p.far:spec=[spec[i] for i in (0,2,4,6,7,9,10)]
    upper=star_caps(p.loft(mesh,[ring(n,*q) for q in spec],crease=67,
                  bands={0:heel,1:"Cloth.Ranch",5:soft,6:soft,7:soft,8:"Cloth.Wool",9:rubber}))
    mottled(upper,lambda x,y,z:.37+.29*sin(.16*x+.13*y)+.31*max(0,(-76-x)/51),
            (.65,.56,.4))
    p.beam(soft,(-61,63,0),(34,115,0),63,13)
    if p.hi:
        p.wire("Cloth.Binding",ring(n,27,118,35,111,0),3.42,closed=True,n=(7,4,3))
        p.wire("Cloth.Strap",ring(n,-148,149,52.54,18),2.3,closed=True,n=(6,4,3))
        for s in SIGNS:
            p.curve("Hide.Charred",[(-87,48,s*34),(-42,65,s*32),(3,89,s*26),(32,100,s*22)],
                    9.33,n=(9,5,4),k=(17,8,4))
            p.beam("Cloth.Binding",(s*8-29,39,s*43),(41,85,s*36),16,7,roll=19)
            p.beam("Cloth.Binding",(14,39,s*42),(41,85,s*36),16,7,roll=17)
            p.b(soft,(119,60,s*25),(35,53,11),15,roll=-19,steps=(3,1,0))
        for i in range(5):
            x=-70+i*18.2
            y=59.1+i*8.8
            w=31-2*i
            for s in SIGNS:
                p.curve("Cloth.Duck",[(x,y,s*w),(x+4,y+13,s*16),
                       (x+12,y+20,-s*11),(x+18,y+9,-s*(w-2))],2.31,
                        n=(7,4,3),k=(10,6,3))
                if p.near:p.t("Alloy.Foxed",(x,y,s*w),4.01,1.04,Y,n=10,m=5)
        p.curve("Cloth.Duck",[(16,103,21),(-4,119,83),(-69,105,37),(6,103,19)],
                2.91,n=(7,4,3),k=(27,13,4))
        if p.near:
            p.b("Cloth.Strap",(18,113,0),(29,8,41),3,roll=29)
            p.curve("Cloth.Duck",[(17,107,-8),(18,124,-74),(-42,106,-76),(12,104,-13)],
                    2.7,n=7,k=24)
            p.curve("Cloth.Duck",[(16,106,13),(6,114,45),(23,77,48),(39,65,52)],
                    (2.52,2.09),n=7,k=14)
            for x in (-104,-75,-45,-15,87,107):
                for s in SIGNS:
                    p.slab("Rubber.Fretted",(x,7 if x==-104 else 4,s*17),(16.3,14 if x==-104 else 8,36 if x<0 else 26),4,
                           roll=s*18,steps=(1,0,0))
            with top_print(p,upper):
                p.wire("Cloth.Binding",[(-110+5*k,-.02,23*cos(k*.48)) for k in range(6)],1.86,n=5)
    if not p.near:
        p.slab(rubber,(-54,3,0),(126,6,61),4)
        p.b("Cloth.Strap",(18,113,0),(29,8,41),3,roll=29)
