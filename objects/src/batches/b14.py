"""Childhood and coming of age. Camping, play, handmade traditions and heirlooms."""
from tailoring import *



def p_c19044e4(p):  # Oval street basket with split willow handle, folded paper and four camellias
    p.hero=(29,27)
    p.focus((0,139,52),287,-22,37)
    straw="Cloth.Warp"
    twig="Bark.Twig"
    bowl=p.l(straw,O,[(83,0),(98,4),(110,18),(125,64),(142,122),(143,128),(135,132),
            (128,126),(113,68),(92,21),(78,14)] if p.hi else
            [(93,0),(143,123),(126,126),(79,21)],n=(38,22,10),crease=62)
    bowl.transform(lambda x,y,z:(x*1.35,y,z*.829))
    mottled(bowl,lambda x,y,z:.7*max(0,1-y/100)+.19*sin(.031*z+.12*x),(.44,.31,.21))
    def loop(v,a):
        r=104+v*37.8
        return 1.35*r*sin(a),12+115*v+v*3.7*sin(3*a),.829*r*cos(a)
    p.wire(twig,[loop(1,i*TAU/p.q(48,26,12)) for i in range(p.q(48,26,12))],
          8.62,n=(8,4,3),closed=True)
    p.curve("Flora.Bast",[(-175,95,0),(-214,406,17),(201,422,11),(174,92,1)],11,
            n=(9,5,3),k=(36,17,6))
    if p.hi:
        for j in range(p.q(5,3,1)):
            k=p.q(32,20,6)
            v=(j+.58)/p.q(5,3,1)
            p.wire("Cloth.Straw",[loop(v,TAU*i/k) for i in range(k)],5.67,n=(5,3,3),closed=True)
        if p.near:
            for i in range(14):
                path=[]
                for j in range(9):
                    v=j/8
                    pt=loop(v,TAU*i/14)
                    d=1+.042*cos(TAU*2.5*v+pi*i)
                    path.append((d*pt[0],pt[1],d*pt[2]))
                p.wire(straw,path,4.4,n=4)
        p.skin("Paper.Tide",lambda u,v:((u-.5)*286*(1-.89*(v-.5)**2),
            94+18*sin(7*u-8*v)+8*cos(19*v)+(u-.5)**2*117,(v-.5)*159*(1-.85*(u-.5)**2)),7,13,3.49)
    p.s("Cloth.Olive",(0,64,0),(145,51,81),n=(17,9,6),m=(8,4,3),warp=.02)
    for i,(x,y,z,s) in enumerate(((-93,168,34,39),(-15,146,66,36),(84,182,21,43),(9,204,-42,41))):
        p.rod("Flora.Stalk",(x*.67,74,z*.46),(x,y,z),4,n=(7,4,3),bevel=0)
        c=(x,y,z)
        colour="Flora.Carmine" if i in (0,2) else "Flora.Cream"
        with p.group(c,X,35+12*sin(i*3.3)):
            rings=[(.16,-.69),(.58,-.41),(.81,-.25),(1,.34),(.93,.36),
                   (.65,-.11),(.56,.43),(.43,.07),(.16,.04)]
            if p.mid:rings=[rings[j] for j in (0,2,3,5,6,8)]
            if p.far:rings=[(.28,-.69),(.94,.42)]
            def ruffle(k,j,a,r,h):
                return r*(1+.084*cos(5*a+.23*k)),h+s*.141*cos(a*5+.22*k)*max(0,.6+h/s)
            star_caps(p.l(colour,c,[(r*s,h*s) for r,h in rings],n=(29,17,5),crease=73,shape=ruffle))
            if p.hi:p.s("Cloth.Flax",(x,y+.135*s,z),(.25*s,.24*s,.24*s),n=(9,6,4),m=(5,3,2))
        if p.near:
            for d in SIGNS:
                blade_leaf(p,[(x*.94,y-31,z*.85),(x+23*d,y-11,z+31),
                    (x+61*d,y+11,z+36),(x+76*d,y-7,z+29)],33,Z,
                    "Flora.Wilt" if d==1 else LEAF,.21,False,((8,4),(5,3),(3,2)))

def p_74e3c273(p):  # Scout ridge tent, creased cotton drill, half-open front and four tensioned stays
    p.hero=(29,17)
    p.focus((-175,744,976),1741,-28,21)
    canvas="Cloth.Warp"
    trim="Cloth.Binding"
    border="Cloth.Olive"
    p.slab(border,(0,19,0),(1882,38,2166),47)
    p.d("Timber.Handle",(0,1448,0),32,2448,Z,n=(21,10,4))
    for s in SIGNS:
        p.d("Timber.Beam",(0,738,s*1064),31,1476,n=(17,9,4))
        def fly(u,v):
            z=2325*u-1162.5
            w=sin(v*pi)*sin(u*pi)
            y=1457-1405*v-56*w+14*sin(24*u+4*v)*w
            x=s*(946*v-67*w+9*sin(7*pi*v+pi*u)*sin(pi*u))
            return x,y,z
        roof=p.skin(canvas,fly,(14,7,3),(23,12,4),18,edge=border,crease=62)
        mottled(roof,lambda x,y,z:.68*max(0,(621-y)/619)+.13*sin(.011*z+.02*y),
            (.55,.4,.23))
        p.b(border,(926*s,65,0),(43,107,2325),8)
        def door(u,v):
            h=36+1370*v
            gap=.5*(1-v)**2 if s==1 else .05*(1-v)
            x=s*(906-888*v)*(gap+(1-gap)*u)
            return x+s*11,h,1086+41*sin(4*pi*u+v)*sin(pi*v)**2+7*sin(17*u)*(1-v)
        flap=p.skin("Cloth.Straw",lambda u,v:door(u,.968*v),
                (11,6,3),(11,6,3),10,edge=trim)
        mottled(flap,lambda x,y,z:.46+.34*sin(.011*x+.003*y),(.61,.56,.46))
        if p.hi:
            p.wire(trim,[door(.02,.968*j/22) for j in range(23)],13,n=(7,4,3))
            p.wire(border,[fly(.5,i/17) for i in range(18)],11,n=(6,4,3))
        for t in SIGNS:
            x,z=1287*s,t*1386
            p.d("Metal.Stained",(x,74,z),18.41,137,n=(11,6,4))
            p.rod("Cloth.Duck",(s*721,357,t*1153),(x,114,z),6.9,n=(7,4,3),bevel=0)
            if p.hi:
                p.t("Alloy.Tin",(s*729,365,t*1161),25,7,Z,n=(14,8,4),m=(6,4,3))
                p.t("Cloth.Binding",(x,115,z),19.6,7,n=(15,7,4),m=(5,4,3))
    p.cut(canvas,[(-937,32),(937,32),(0,1463)],27,-1071)
    if p.hi:
        p.b("Cloth.Olive",(0,763,-1082),(43,1418,26),6)
        p.b("Cloth.Olive",(0,1456,0),(64,41,2347),17)
        p.d("Cloth.Plum",(297,109,639),93,535,X,n=(21,9,4))
        for x in (131,468):
            p.t("Hide.Porter",(x,109,639),93,12,X,n=(24,11,6),m=(8,4,3))
        if p.near:
            for y in (382,712,974,1205):
                p.b("Hide.Porter",(-74,y,1098),(147,36,29),7,roll=-4)
                p.d("Alloy.Foxed",(-31,y,1117),18,17,Z,n=13)


def p_b7279bd3(p):  # Crushed lager can with a skewed shoulder, buckled printed stripes and raised pull ring
    p.hero=(29,36)
    p.focus((5,52,3),87,-16,47)
    bare="Alloy.Tin"
    enamel="Paint.Moss"
    rings=[(20,2.4),(23,0),(25,0),(27,2.4),(30,6),(32,9)]
    k=p.q(32,15,6)
    if p.far:rings=[(24,0),(32,8)]
    bands={}
    for j in range(k+1):
        t=j/k
        tone=enamel
        if .11<t<.28 or .74<t<.88:tone="Paint.Linseed"
        if .04<t<.08 or .9<t<.95:tone="Paint.Carmine"
        bands[len(rings)]=tone
        rings.append((32.88,10+t*48))
    rings.extend([(31,61),(27,65),(26,68),(27,69),(27,71),(25.3,71.5),(24.2,68.7)]
                 if p.hi else [(26,66),(26,71)])
    can=p.l(bare,O,rings,n=(67,27,11),bands=bands,crease=59)
    def fold(x,y,z):
        a=atan2(x,z)
        t=min(1,max(0,(y-9)/50))
        s=sin(t*pi)
        q=t*5.4*pi+.77*cos(a*3+.17)+.35*sin(4*a+8*t)
        buckle=1-s*(.136+.138*sin(q)+.146*max(0,cos(2*a-.4))**2+.079*cos(a*3-5*t))
        return (x*buckle*(1-.37*s)+6.5*t,
                y+s*(.84*sin(q-.6)+2*sin(2*a+.21))+t*.174*x,
                z*buckle*(1+.087*s)-2*t)
    can.transform(fold)
    mottled(can,lambda x,y,z:.13+.58*max(0,1-hypot(x-2,y-36)/21),(.6,.44,.39))
    if p.hi:
        p.t(bare,(0,2,0),25.7,1.17,n=(55,21,5),m=(7,4,3))
        first=len(p.parts)
        p.t("Metal.Satin",(0,70.6,0),26.3,1.04,n=(57,23,5),m=(7,4,3))
        p.t("Alloy.Foxed",(0,68.8,0),21.23,.64,n=(47,21,5),m=(6,4,3))
        mouth=p.d("Resin.Moulded",(0,68.82,10),8.61,.68,n=(29,13,4))
        mouth.transform(lambda x,y,z:(x*(.91+.019*z),y,(z-10)*1.17+10))
        p.d("Alloy.Blackened",(0,69.3,-1),3.1,2.8,n=(17,8,4))
        p.slab(bare,(0,70.4,-1),(10.94,2.3,9),2)
        tab=p.r("Alloy.File",(1,72,-10),8.53,5.63,2.41,n=(29,13,4))
        tab.transform(lambda x,y,z:(x*.86,y-.19*(z+6),z))
        for component in p.parts[first:]:component.transform(fold)
        if p.near:
            p.t("Alloy.Pitted",(0,2,0),19.71,.83,n=46,m=6)
            p.d("Metal.Stained",(0,2.19,0),16.8,.61,n=44)
            rubs(p,(2,1.89,-6),(17,4),"Alloy.File",(0,-1,0),-6,6)

def p_49462a83(p):  # Beech mooncake paddle. A fluted recess surrounds hand-carved lotus leaves
    p.hero=(24,55)
    p.focus((52,29,0),181,-24,63)
    wood="Timber.Maple"
    worn="Timber.Beam"
    trim="Timber.Scrape"
    n=p.q(112,48,16)
    def loop(r,h,shape):
        pts=[]
        for i in range(n):
            a=TAU*i/n
            u,v=sin(a),cos(a)
            if shape=="square":k=1/(abs(u)**9+abs(v)**9)**(1/9)
            else:k=1+.041*cos(14*a)*shape
            pts.append((51+r*k*u,h,r*k*v))
        return pts
    pro=[(72,0,"square"),(77,4,"square"),(78,32,"square"),(76,39,"square"),
         (72,41,"square"),(65,41,1),(62,37,1),(59,16,1),(56,13,1),(51,12,.55),(46,12,0)]
    if p.mid:pro=pro[::2]+[(41,12,0)]
    if p.far:pro=[(76,0,"square"),(78,41,"square"),(64,41,0),(57,12,0)]
    body=star_caps(p.loft(wood,[loop(*k) for k in pro],crease=54,
            bands={5:trim,6:worn,7:worn,8:trim}))
    mottled(body,lambda x,y,z:.21+.39*max(0,1-hypot(x-51,z)/63),(.67,.44,.21))
    handle=p.hull(wood,[(-189,41,24,9,0,18),(-181,47,29,9,0,18),
        (-155,41,25,8,0,19),(-84,37,28,9,0,21),(-41,58,31,10,0,21),(-17,95,34,9,0,21)]
          if p.hi else [(-188,44,26,5,0,18),(-65,40,27,8,0,19),(-16,83,34,8,0,21)],
          X,steps=(5,2,0))
    mottled(handle,lambda x,y,z:.4+.43*sin(x*.041),(.65,.48,.31))
    if p.hi:
        p.r("Timber.Nut",(51,15,0),47,43,7,n=(55,24,6))
        p.d(worn,(51,15,0),12,7,n=(27,12,5))
        p.d("Timber.Handle",(51,18,0),8.51,4,n=(18,8,4))
        for j in range(8):
            with p.group((51,0,0),Y,j*45):
                p.curve("Timber.Beam",[(51,13,10),(74,18,21),(54,16,35),(51,14,41)],
                      2.7,n=(7,4,3),k=(14,7,4))
                p.curve("Timber.Handle",[(51,13,10),(34,18,20),(48,16,31),(51,14,41)],
                      2.6,n=(7,4,3),k=(14,7,4))
                if p.near:
                    p.rod("Timber.Scrape",(51,12,15),(51,13.8,33),1.9,n=7)
        p.d("Timber.Incision",(-165,28,0),8,12,n=(21,9,4))
        p.t("Timber.Scrape",(-165,32,0),8.1,1.6,n=(25,12,5),m=(7,4,3))
        p.curve("Cloth.Strap",[(-165,31,0),(-168,55,12),(-216,22,21),(-225,10,1),
            (-231,4,-19),(-181,7,-37),(-166,29,-4)],3.5,n=(7,4,3),k=(21,9,4))
        if p.near:
            rubs(p,(-15,41,42),(22,6),"Timber.Scrape",Y,-22,7)
            rubs(p,(117,41,-39),(29,7),"Timber.Beam",Y,81,5)
    else:
        p.curve("Cloth.Strap",[(-164,31,0),(-241,58,14),(-240,1,-23),(-167,22,0)],3.1,n=4,k=7)


def p_cbebcc45(p):  # A chalk opening in damp plaster, door partly ajar, broken chalk caught on the sill
    p.hero=(-30,21)
    p.focus((213,478,172),705,-37,22)
    stone="Stone.Waterline"
    old="Stone.Tuff"
    white="Stone.Chalk"
    p.b(old,(0,53,26),(913,106,293),13)
    p.b(stone,(0,1130,0),(919,197,214),16)
    for s in SIGNS:
        side=p.b(stone,(s*359,566,0),(197,961,216),17)
        mottled(side,lambda x,y,z:.17+.62*max(0,1-y/567)+.18*sin(.022*y+.016*x),
                (.38,.46,.4))
    p.b("Stone.Shale",(0,577,-93),(571,973,44),8)
    with p.group((-254,564,75),Y,-24):
        p.b("Stone.Shale",(0,566,71),(512,919,63),14)
        p.b(stone,(0,566,104),(504,911,14),16)
        if p.hi:
            p.d("Alloy.Pitted",(169,508,117),38,19,Z,n=(29,12,4))
            p.d("Alloy.Blackened",(169,508,139),15,48,Z,n=(18,9,4))
            p.s("Alloy.Foxed",(169,508,168),(38,34,22),n=(21,10,5),m=(13,6,3),warp=.021)
            p.wire(white,[(156,583,113),(232,589,112),(229,436,112),(155,432,112)],
                   7,n=(8,4,3))
        else:p.d("Alloy.Foxed",(169,508,147),38,79,Z,n=6)
    if p.hi:
        for s in SIGNS:
            pts=[(s*286+5.8*sin(i*1.13+s),107+52*i,109) for i in range(20)]
            p.wire(white,pts,[11.2+2.9*sin(i*2.2) for i in range(20)],n=(9,5,4))
            p.wire("Cloth.Kapok",[(s*302+4*cos(i),98+49*i,108) for i in range(21)],4.7,n=(7,4,3))
            if p.near:
                for y in (219,657,912):
                    rubs(p,(s*308,y,108),(141,29),"Stone.Chalk",Z,88,13)
                p.b("Stone.Ash",(s*384,92,-114),(136,72,27),5)
        p.curve(white,[(-297,1082,104),(-19,1072,113),(105,1082,111),(307,1077,106)],
                13,n=(9,5,4),k=(23,9,4))
        p.curve("Cloth.Kapok",[(-311,1062,106),(-213,1048,110),(207,1063,110),(291,1063,109)],
                5,n=(8,4,3),k=(18,9,4))
        p.d(white,(338,119,143),15,119,X,n=(18,8,4))
        p.d(white,(226,117,132),14,44,X,n=(18,8,4))
        if p.near:
            for i in range(9):
                x=208+35*sin(4.2*i)
                p.s("Stone.Gypsum",(x,107,141+21*sin(6*i)),(5+i%5,5,4+i%4),n=8,m=4)
            for u in (-1,1):
                p.b("Alloy.Blackened",(-247,554+u*338,106),(64,133,33),11)
                p.d("Alloy.Pitted",(-248,554+u*338,117),21,142,Y,n=15)



def p_6542771d(p):  # Gimballed cabin alarm clock under a single gong, in a salt-bitten wooden yoke
    p.hero=(30,17)
    p.focus((16,129,25),178,-24,21)
    dial="Alloy.Patina"
    case="Alloy.Foxed"
    walnut="Timber.Beam"
    p.slab(walnut,(0,12,0),(223,24,113),23)
    p.slab("Timber.Maple",(0,24,0),(207,9,104),19)
    center=(0,133,0)
    p.l(case,center,[(62,-37),(72,-35),(76,-27),(77,14),(81,26),(82,37),
            (75,42),(68,42),(65,36)] if p.hi else [(72,-36),(78,39)],Z,(58,25,10))
    face=p.d(BONE,(0,133,37.7),69,4.51,Z,n=(56,24,10))
    from wear import projection
    projection(face,Z,139,139,(0,133,37.7),"Print.Dial",True)
    for s in SIGNS:
        long_grain(p.hull(walnut,[(21,42,74,13,92*s,0),(31,41,65,11,92*s,0),
                (103,23,39,7,93*s,0),(141,26,44,9,92*s,0),(156,15,23,6,92*s,0)]
                  if p.hi else [(17,35,54,11,92*s,0),(155,21,31,7,92*s,0)],steps=(4,2,0)))
        p.d(dial,(s*86,133,0),13,47,X,n=(17,9,4))
        if p.hi:p.screw((s*108,133,0),9,(s,0,0),"Alloy.File")
    p.d("Alloy.Blackened",(0,214,0),7,36,n=(16,9,4))
    p.l("Alloy.Gilt",(0,217,0),[(43,0),(43,5),(36,16),(22,25),(11,26)] if p.hi
        else [(42,0),(19,25)],n=(43,18,6))
    p.d(case,(0,245,0),9,12,n=(17,8,4))
    p.d("Metal.Stained",(0,133,-39),48,12,Z,n=(34,14,6))
    p.d("Resin.Moulded",(0,133,-48),12,17,Z,n=(17,9,4))
    p.d(INK,(0,133,44),7,11,Z,n=(13,7,4))
    for a,h in ((34,41),(-65,54)):
        with p.group((0,133,43),Z,a):p.b(INK,(0,133+h*.37,42.6+a*.014),(5,h,2),2)
    if p.hi:
        p.t(dial,(0,133,39),74,5.8,Z,n=(57,24,5),m=(8,4,3))
        p.t("Alloy.Blackened",(0,133,40),67,2.71,Z,n=(57,24,5),m=(7,4,3))
        p.t("Metal.Stained",(0,133,-29),74,3.81,Z,n=(46,21,4),m=(7,4,3))
        for h in (-1,1):
            p.d(case,(h*24,128,-47),8,13,Z,n=(15,8,4))
            p.b(dial,(h*24,128,-54),(28,7,8),3,roll=24*h)
        p.ticks((0,133,40),65,60,360,INK,Z,.082,.019)
        for i in range(12):
            x,y=radial(i,12,58)
            p.b("Paint.Havana",(x,133+y,40.2),(3.2,9,1.1),0,0,roll=-30*i)
        if p.near:
            tarnish(p,(0,133,39.955),55,Z,"Oxide.Wash",.6,7)
            p.rod(case,(-39,194,0),(-54,224,0),4.11,n=13)
            p.d("Alloy.File",(-53,223,0),7.11,20,Z,n=15)
            p.t("Oxide.Verdigris",(0,219,0),42.1,2.61,Y,n=32,m=6)
            rubs(p,(69,12,56.5),(37,6),"Timber.Scrape",Z,2,5)


def p_92a3bc17(p):  # A split broad bean, coiled shoot and two unfurling pairs of leaves
    p.hero=(23,20)
    p.focus((7,141,0),184,-22,21)
    dirt="Earth.Loam"
    mound=p.s(dirt,(0,13,0),(78,13,59),n=(38,17,8),m=(12,7,3),warp=.046,foot=.36)
    def scatter(x,y,z):
        t=atan2(z,x)
        f=1+.142*sin(5*t+.17)+.069*cos(8*t-.91)
        return (x*f,y*(1+.098*sin(x*.36+z*.09)*cos(.26*z)),z*f)
    foot=mound.faces.pop()
    stitch(mound,foot.ids,[mound.vertex((0,0,0))])
    mound.transform(scatter)
    for x,z,angle in ((-14,5,31),(11,4,-21)):
        with p.group((x,30,z),Z,angle):
            bean=p.s("Skin.Chestnut",(x,31,z),(13.4,25,20),n=(22,12,5),m=(12,6,3),warp=.034)
            mottled(bean,lambda i,j,k:.21+.42*cos(i*.36+j*.17),(.49,.32,.21))
            if p.hi:
                p.s("Timber.Spruce",(x+(.86 if x<0 else -.86)*13,32,z),
                    (3.6,19.7,16.4),n=(17,8,4),m=(9,5,3))
    path=[(0,12,1),(-18,64,-9),(49,65,-9),(26,111,3),
          (3,157,17),(-41,145,-13),(-16,196,-22),
          (9,247,-31),(60,222,-21),(43,275,0)]
    p.curve("Flora.Stalk",path,(7.41,2.63),n=(13,7,4),k=(23,11,4))
    def along(t):
        i=min(int(t),2)*3
        return bezier(*path[i:i+4],t-i//3)
    if p.hi:
        def coil(t):
            v=along(t+.005)
            d=unit(sub(v,along(t)))
            return add(v,mul(rotate(unit(cross(Z,d)),d,t*11),8.4-1.6*t))
        p.wire("Flora.Sepal",[coil(.24+2.54*i/p.q(94,43,5)) for i in range(p.q(95,44,6))],
                 2.53,n=(7,4,3))
        p.curve("Flora.Vein",[(44,272,0),(34,301,23),(-11,277,21),(8,263,19),
                  (27,249,17),(38,272,17),(22,274,16)],(2.44,.79),
                   n=(8,4,3),k=(17,8,4))
        if p.near:
            for i in range(18):
                x,z=radial(i,18,41+8*sin(11*i))
                p.s("Earth.Humus",(x,18,.7*z),(9+3*sin(i),8,9),n=8,m=4,warp=.041)
    for i,(t,end,span) in enumerate(((1.1,(133,88,34),75),(1.86,(-113,136,-13),65),
                 (2.03,(4,169,103),54),(2.59,(121,193,-33),52),(2.81,(-39,215,42),43))):
        pt=along(t)
        side=unit(cross(Y,sub(end,pt)))
        a=add(mix(pt,end,.28),(0,31,0))
        b=add(mix(pt,end,.72),(0,44,0))
        blade_leaf(p,[pt,a,b,end],span,side,"Flora.Wilt" if i==1 else LEAF,.21,True,
                   ((14,7),(7,4),(3,2)),.14,-.47,.69)
    if p.far:
        p.curve("Flora.Vein",[(43,272,0),(39,299,13),(24,280,14),(11,265,12)],1.8,n=3,k=4)

def p_0c71555f(p):  # Pocket tally with nine sliding glazed beads, eight gathered to the left
    p.hero=(28,22)
    p.focus((61,73,4),183,-28,25)
    wood="Timber.Violin"
    trim="Timber.Beam"
    rod="Alloy.Foxed"
    p.slab(trim,(0,10,0),(319,20,84),13)
    p.b(wood,(0,29,0),(302,31,54),8)
    p.b(wood,(0,128,0),(312,30,47),8)
    p.d("Alloy.Tin",(0,83,0),4.81,291,X,n=(21,10,4))
    for s in SIGNS:
        long_grain(p.b(trim,(s*142,79,0),(24,122,43),7))
        p.d("Alloy.Patina",(s*154,83,0),11,9,X,n=(17,8,4))
    for j in range(9):
        x=-117+j*23.06 if j<8 else 112.6
        r=18.4 if j<8 else 21.7
        mat=("Timber.Fingerboard","Timber.Beam")[j%2] if j<8 else "Paint.Garnet"
        bead=p.l(mat,(x,83,0),[(7,-10.5),(14,-10),(r-1,-7),(r,-3),(r,3),
              (r-1,6.2),(14,10),(7,10.8),(4.62,8.8),(4.55,-9)] if p.hi else
              [(r,-10.1),(r,10)],X,n=(21,10,5),loop=p.hi,crease=53)
        mottled(bead,lambda a,b,c:max(0,1-abs(c)/22)*.41,(.55,.37,.21))
        if p.near:
            p.t("Timber.Scrape",(x,83,0),r-.23,1.26,
                X,n=21,m=5)
    if p.hi:
        p.b("Alloy.Blackened",(112,32,27),(43,27,5),4)
        imprint(p,(112,32,29.6),"1",19,"Paper.Cut",Z,0,.16)
        for i in range(9):
            x=-112+i*28
            p.b("Timber.Incision",(x,131,23.56),(3.6,11,2.41),0,0,roll=-9)
        if p.near:
            for d in SIGNS:
                for y,z in ((28,27),(128,23.48)):
                    p.screw((d*137,y,z),4.66,Z,rod)
            rubs(p,(36,32,27),(71,12),"Timber.Scrape",Z,14,8)
            rubs(p,(-67,129,23.5),(48,9),"Timber.Beam",Z,6,7)

def p_b0a3ea2a(p):  # Little turned keepsake box nestled against a rumpled pillow. A milk tooth inside
    p.hero=(27,36)
    p.focus((5,26,63),102,-28,47)
    cotton="Cloth.Ranch"
    def pillow(u,v):
        x=2*u-1
        z=2*v-1
        k=((1-.92*abs(x)**2.7)*(1-.88*abs(z)**2.4))**.7
        crease=2.8*sin(v*17+u*11)+1.56*cos(u*21-v*22)
        return 127*x*(1+.092*z*z),26+34*k+5.2*x+crease,-57+82*z*(1+.17*x*x)
    n,m=p.q(17,9,5),p.q(21,11,7)
    pillowcase=p.skin(cotton,pillow,n,m,8,edge="Cloth.Binding")
    for j in range(n):
        for i in range(m):
            u,v=i/(m-1),j/(n-1)
            x,y,z=pillow(u,v)
            idx=j*m+i
            f=(1-(2*u-1)**4)*(1-(2*v-1)**4)
            pillowcase.vertices[idx]=(x,y+3+9*f,z)
            pillowcase.vertices[idx+n*m]=(x,max(0,(y-5)*(1-1.49*f**.47)),z)
    mottled(pillowcase,lambda x,y,z:.38+.29*sin(.043*x+.035*z),(.69,.59,.42))
    c=(0,0,57)
    wood="Timber.Handle"
    p.l(wood,c,[(32,0),(38,3),(38,6),(35,9),(34,24),(37,27),(37,31),(30,31),
               (29,28),(28,15),(24,9)] if p.hi else
            [(36,0),(37,30),(29,30),(27,9)],n=(51,23,9),crease=61)
    p.d("Cloth.Plum",(0,13,57),29,14,n=(36,16,6))
    with p.group((0,21,57),Y,23):
        p.s("China.Bone",(0,23,57),(5.8,5.7,5.2),n=(28,13,6),m=(17,8,3),warp=.028)
        p.curve("Hide.Raw",[(0,23,60),(0,22,68),(1,21,69),(2,21,71)],
                (3.7,1.8),n=(14,7,4),k=(17,8,4))
    p.d("Timber.Violin",(p.q(72,72,68),7,69),38,14,n=(43,20,8))
    p.d("Timber.Nut",(p.q(72,72,68),16,69),33,6,n=(36,16,6))
    if p.hi:
        p.t("Alloy.Foxed",(0,26,57),35.2,2.1,n=(41,21,4),m=(7,4,3))
        p.t("Alloy.Gilt",(72,19,69),27,1.32,n=(39,18,6),m=(7,4,3))
        p.s("Glass.Milk",(72,21,69),(10.6,3.44,10.6),n=(18,9,4),m=(7,4,3))
        if p.near:
            for x in SIGNS:
                for z in SIGNS:
                    p.d("Alloy.Gilt",(72+x*13,19,69+z*13),2.6,1.6,n=13)
            p.wire("Cloth.Binding",[pillow(i/40,1) for i in range(41)],2.53,n=8)
            p.wire("Cloth.Binding",[pillow(i/40,0) for i in range(41)],2.53,n=8)

def p_5ace6fed(p):  # Willow cricket bat, proud spine, spliced cane handle and a stained toe
    p.hero=(33,19)
    p.focus((-14,151,21),294,-19,23)
    willow="Timber.Spruce"
    grip="Rubber.Fretted"
    def outline(y,w,d):
        section=[(-.88,15.43),(-.97,14),(-1,10.7),(-1,4),(-.918,-1),
                 (-.7,-d*.43),(-.39,-d*.78),(-.12,-d*.96),(0,-d),(.12,-d*.96),
                 (.39,-d*.78),(.7,-d*.43),(.918,-1),(1,4),(1,10.7),(.97,14),(.88,15.43)]
        if p.far:section=[section[i] for i in (0,3,6,8,10,13,16)]
        return [(w*u,y,v) for u,v in section]
    stations=[(0,47,13),(5,52,16),(13,54,18),(57,55,26),(114,55,32),
              (179,55,37),(253,55,41),(376,53,37),(497,51,28),(545,49,21),
              (563,44,18),(586,26,16),(592,17,15)]
    if p.far:stations=stations[::2]
    blade=long_grain(p.loft(willow,[outline(*k) for k in stations],crease=52,bands={0:"Hide.Lining"}),803)
    mottled(blade,lambda x,y,z:.64*max(0,1-y/203)+.11*cos(y*.094+x*.11),(.41,.24,.18))
    p.d("Timber.Turned",(0,590,0),16.5,109,n=(35,17,6))
    p.l(grip,O,[(17,627),(19,635),(18,761),(19,826),(22,843),(21,853),(17,856)]
          if p.hi else [(18,627),(21,855)],n=(36,16,7))
    if p.hi:
        p.cut("Timber.Handle",[(-17,594),(-15,556),(0,413),(15,556),(17,594)],5,14)
        p.d("Cloth.Binding",(0,624,0),18.41,40,n=(31,13,6))
        p.t("Hide.Charred",(0,828,0),19.4,2.34,n=(34,16,4),m=(7,4,3))
        for i in range(p.q(13,5,0)):
            x=-19+6.1*sin(i*.71)+18.6*cos(i*1.53)
            y=58+64*sin(i*4.13)*.49+i*8
            k=1.15+.6*sin(i*1.21)
            def wick(j,t,a,r,h):
                return r*(.9+.13*sin(5*a+i)+.16*cos(3*a+i)+.055*sin(8*a)),h
            spot=p.l("Pigment.Print",(x,y,15.43),[(0,-.09),(6.34*k,-.08),
                    (7.14*k,.04),(5.92*k,.14),(0,.22)],Z,n=(19,9,4),shape=wick)
            spot.transform(lambda u,v,w:(u+.121*(v-y),y+(v-y)*(1.4+.45*cos(i)),w))
            mottled(spot,lambda x,y,z:.41+.38*sin(.385*y+.71*x),(.33,.37,.22))
        if p.near:
            path=[(18.22*sin(i*.42),644+i*.7,18.22*cos(i*.42)) for i in range(258)]
            p.wire("Rubber.Soot",path,1.46,n=6)
            for i in range(35):
                x=-7+33.3*cos(i*1.68)
                y=61+i*6+17*sin(i*3.4)
                p.d("Pigment.Print",(x,y,15.48),1.03+i%5*.42,.26,Z,n=8,bevel=0)
            rubs(p,(7,326,15.43),(43,13),"Timber.Scrape",Z,-31,9)
            rubs(p,(-9,38,15.43),(38,13),"Timber.Beam",Z,-12,8)
            for s in SIGNS:
                p.b("Paper.Tide",(s*29,533,15.54),(14,39,1.1),3,roll=s*9)
                p.b("Paint.Garnet",(s*29,536,16.02),(9,20,.91),3,roll=s*9)

def p_49fe40ad(p):  # Bass drum with tension lugs, spurs, footboard and a compressed felt beater
    p.hero=(32,18)
    p.focus((66,172,244),493,-18,18)
    black="Alloy.Blackened"
    silver="Alloy.Tin"
    head="Hide.RawSeam"
    p.d("Paint.Claret",(0,289,0),263,389,Z,n=(48,24,10))
    for s in SIGNS:
        face=p.d(head if s==1 else "Resin.Smoke",(0,289,192*s),256,13,Z,n=(51,23,8))
        mottled(face,lambda x,y,z:.26+.47*max(0,1-hypot(x,y-262)/139)+.24*sin(.033*x+.019*y),
                (.47,.39,.31))
        p.r(black,(0,289,s*197),275,248,44,Z,n=(54,24,9),bevel=0)
        p.rod(silver,(s*216,168,-119),(s*314,17,-186),14,n=(13,7,4))
        p.d("Rubber.Case",(s*315,14,-186),21,28,n=(14,7,4))
        if p.hi:
            p.t("Alloy.Pitted",(0,289,211*s),270,7,Z,n=(48,21,5),m=(6,4,3))
            for j in range(8):
                with p.group((0,289,0),Z,45*j+22.5):
                    p.b(silver,(0,557,111*s),(26,28,72),6,steps=(2,0,0))
                    p.d("Alloy.File",(0,561,182*s),6.5,101,Z,n=(9,6,4),bevel=0)
                    if p.near:p.d("Alloy.Foxed",(0,561,234*s),11,16,Z,n=6)
    p.slab("Alloy.Pitted",(0,12,364),(128,24,362),23)
    p.beam(black,(0,26,516),(0,72,272),90,22)
    p.b(black,(0,52,242),(142,91,62),9)
    p.d(silver,(0,94,256),16,153,X,n=(17,9,4))
    p.rod("Metal.Satin",(0,91,262),(0,269,221),6.5,n=(11,6,4))
    p.s("Cloth.Kapok",(0,269,226),(36,38,29),n=(21,11,5),m=(11,5,3))
    if p.hi:
        p.d("Rubber.Fretted",(0,93,256),24,46,X,n=(16,9,4))
        p.d(black,(0,280,199),51,3,Z,n=(32,13,5))
        p.d("Alloy.Pitted",(0,93,256),14,167,X,n=(10,6,4))
        if p.near:
            p.b("Cloth.Plum",(0,72,264),(25,86,26),6)
            for z in (374,400,426,452):
                p.b("Rubber.Soot",(0,83-(z-272)*.19,z),(78,7,7),3)
            rubs(p,(-127,337,198.53),(94,9),"Hide.Raw",Z,14,9)



def p_85e03756(p):  # Aerosol paint with a run below the nozzle and a cap inverted on the pavement
    p.hero=(26,23)
    p.focus((0,169,8),131,-22,23)
    tin="Alloy.Tin"
    colour="Paint.Midnight"
    chalk="Paint.SageMilk"
    profile=[(23,3),(28,0),(32,0),(33,4),(32,6),(32,154),
             (33,157),(32,161),(30,166),(26,171),(20,174),(15,175),(15,181),(12,181)]
    if p.far:profile=[(32,0),(32,157),(13,178)]
    body=p.l(tin,O,profile,n=(58,27,10),bands={4:colour} if p.hi else {0:colour})
    mottled(body,lambda x,y,z:.23+.37*max(0,(63-y)/51)+.12*sin(x*.53),(.59,.48,.44))
    p.d("Alloy.OldNickel",(0,180,0),9,9,n=(23,10,4))
    p.d("Paint.Carmine",(0,188,0),10.7,13,n=(29,12,6))
    p.d("Rubber.Soot",(0,189,10.3),3.91,4,Z,n=(13,7,4))
    p.l("Paint.Carmine",(58.5,0,23),[(27,0),(32,2),(33,5),(34,41),(32,43),(30,39),
         (29,9),(26,5),(12,4)] if p.hi else [(31,0),(34,42),(30,42),(28,5)],n=(46,21,8))
    if p.hi:
        p.t("Alloy.Foxed",(0,156,0),32.81,1.1,n=(48,21,6),m=(7,4,3))
        p.t("Metal.Stained",(0,3.1,0),32.3,1.22,n=(47,21,6),m=(7,4,3))
        p.t("Alloy.Foxed",(0,177,0),15.3,1.67,n=(32,15,6),m=(6,4,3))
        shell=p.l(chalk,O,[(32.17,42),(32.17,114),(31.77,113),(31.77,42)],
                  n=(57,24,5),loop=True,crease=54)
        for y in (31,124):
            p.r("Paint.Carmine",(0,y,0),32.41,31.53,5,n=(49,19,5),bevel=0)
        if p.near:
            with surface_print(p,shell,0):
                imprint(p,(0,88,0),"SPRAY",9.33,"Paint.Midnight",Z,0,.17)
                imprint(p,(0,69,0),"03",16,"Paint.Garnet",Z,0,.155)
            for j in range(5):
                a=j*.28-.39
                with p.group(O,Y,a*180/pi):
                    def drip(u,v):
                        y=128+j*5+(45-j*5)*v
                        x=(u-.5)*(2.38+2*v+.51*cos(v*24+j))
                        return (x+.68*sin(y*.177+j),y,0)
                    with surface_print(p,body,0):
                        p.skin("Pigment.Dry",drip,23,3,.49)
                        p.s("Paint.Carmine",(0,128+j*5,.21),(1.77,2.8,.48),n=9,m=5)
            p.r("Alloy.File",(58.5,5,23),24,19,4,n=28)
            p.d("Enamel.Ivory",(0,189,12.2),1.6,.68,Z,n=15)

def p_4b40c795(p):  # Small desktop laminator, warmed casing, plain registration scrap in the rollers
    p.hero=(26,28)
    p.focus((0,44,71),291,-20,32)
    shell="Paint.Fog"
    trim="Resin.Smoke"
    p.slab(trim,(0,13,0),(346,26,133),16)
    p.slab(shell,(0,24,3),(342,15,137),16)
    cap=p.hull(shell,[(33,340,124,12,0,-1),(51,337,126,14,0,-3),
            (62,328,121,17,0,-4),(69,314,101,19,0,-6),(71,302,78,17,0,-9)]
            if p.hi else [(33,337,126,21),(69,324,112,27)],steps=(7,3,1))
    mottled(cap,lambda x,y,z:.36+.45*max(0,(y-42)/32)+.16*sin(x*.024),(.79,.63,.37))
    for s in SIGNS:
        p.b("Paint.Midnight",(153*s,36,-1),(43,63,136),12)
    p.d("Rubber.Soot",(0,32,45),7,282,X,n=(21,9,4))
    p.d("Metal.Stained",(0,32,-58),5.75,279,X,n=(18,8,4))
    p.slab("Crystal.Optical",(6,32.4,86),(104,1.47,83),5,roll=-2)
    p.slab("Paper.Tide",(6,32.4,86),(93,1.1,67),3,roll=-2)
    p.curve("Rubber.Soot",[(-145,18,-46),(-161,3,-155),(-211,4,-94),(-221,8,11),
             (-230,11,91),(-187,8,82),(-187,9,43)],4.38,n=(9,5,3),k=(24,11,4))
    p.b("Resin.Moulded",(-187,11,37),(22,21,34),7)
    if p.hi:
        for d in SIGNS:
            p.b("Alloy.Tin",(-187+d*6,11,12),(2.8,7,22),1.21)
        p.slab("Resin.Moulded",(105,71,4),(51,4,32),7)
        for s in SIGNS:
            p.d("Glass.Signal" if s==1 else "Light.Amber",(105+s*11,73,4),6,4,n=(14,8,4))
            p.slab("Paint.Petrol",(s*103,30,68),(33,6,13),3)
        p.b(INK,(165,33,67),(14,21,5),4)
        p.b("Paint.Carmine",(165,33,70),(8,15,5),3)
        grille(p,(0,70.89,-21),117,38,6,"Metal.Stained",Y)
        p.slab("Paint.Midnight",(-83,71,16),(82,1.7,16),5)
        if p.near:
            imprint(p,(-84,71.93,16),"A4",10,"Paper.Cut")
            rubs(p,(-89,53,59.35),(67,6),"Paint.Primer",Z,4,7)
            p.slab("Pigment.Print",(-21,33,94),(19,.5,24),3,roll=-2)
            for i in range(4):
                p.slab("Paper.Carbon",(18,33,83+i*6),(34+i%2*6,.53,1.4),.44,roll=-2)
            p.bolts(0,0,0,292,79,4,"Alloy.Tin",(0,-1,0))
    else:p.slab("Resin.Moulded",(105,71,4),(51,5,32),7)



def p_3570e7c6(p):  # Folded New York slice on a grease-spotted paper plate
    p.hero=(19,40)
    p.focus((23,31,-21),208,-26,48)
    baked="Organic.Crust"
    crust="Organic.Fried"
    plate=p.l("Paper.Return",O,[(81,0),(97,1),(112,9),(119,17),(118,20),(110,16),
              (96,4),(81,3)] if p.hi else [(89,0),(119,16),(112,18),(85,4)],n=(65,31,12))
    mottled(plate,lambda x,y,z:.22+.56*max(0,1-hypot(x-39,z)/69)+.19*cos(.106*x+.061*z),
            (.81,.57,.33))
    if p.hi:
        p.t("Paper.Ruby",(0,19,0),116,1.41,n=(62,26,6),m=(7,4,3))
    def base(u,v):
        s=2*u-1
        x=(3+97*v)*s
        y=10+11.6*(1-v)**4+15*s*s*v+6.5*v**4+1.24*sin(12*v+3*u)
        return x,y,124-225*v+23*s*s*v
    body=p.skin(baked,base,(19,11,4),(19,9,5),13,edge="Organic.Fried")
    mottled(body,lambda x,y,z:.26+.44*cos(.073*x+.052*z),(.51,.26,.17))
    cheese=p.skin("Organic.Seed",lambda u,v:add(base(.026+.951*u,.061+.857*v),
         (0,7.46+v*(.86*cos(22*u+15*v)+.91*sin(18*u+21*v)),0)),
         (19,10,3),(21,9,4),4.51,edge="Skin.Tomato")
    mottled(cheese,lambda x,y,z:.35+.32*sin(x*.16+z*.058)+.24*cos(x*.18-z*.116),
            (.93,.49,.13))
    path=[add(base(i/p.q(37,18,6),.973),(0,8.7,0)) for i in range(1+p.q(37,18,6))]
    fold=p.wire(crust,path,[13.8+1.51*sin(.76*i) for i in range(len(path))],n=(14,8,5))
    mottled(fold,lambda x,y,z:.8*max(0,(y-29)/27)+.25*sin(.15*x+.21*z),(.51,.31,.32))
    if p.hi:
        for i,(x,z,r) in enumerate(((-41,-46,18),(5,-54,16),(50,-37,16),
                        (-19,-7,17),(20,3,17),(-5,44,15))):
            with top_print(p,cheese):
                def bubble(j,t,a,r,h):
                    return r*(.994+.023*cos(4*a+.6*i)+.027*sin(7*a)),h+max(0,r/21)**2*1.21*sin(3*a+i)
                salami=p.l("Organic.Salami",(x,0,z),[(0,-1.9),(r*.89,-1.19),(r,2.6),
                          (r*.97,4.2),(r*.69,3.02),(0,2.58)] if p.near else
                          [(0,-1.3),(r,.55),(r*.97,3.84),(0,2.61)],n=(23,11,5),
                          shape=bubble,crease=61,bands={2:"Skin.Caramel"})
            mottled(salami,lambda a,b,c:.48+.29*sin(a*.53+c*.33),(.95,.83,.74))
        if p.near:
            for i in range(13):
                x,z=p.rng.uniform(-36,36),p.rng.uniform(-66,-17)
                with top_print(p,cheese):
                    p.s("Organic.Crust",(x,.31,z),(4,1.67,3.31),n=8,m=4)
            for x in (-67,-22,28,73):
                with top_print(p,fold):
                    p.s("Skin.Caramel",(x,.1,-93+.002*x*x),(6.5,2,4.1),n=11,m=5)
    else:
        for x in (-30,26):p.d("Organic.Salami",(x,23,-41),16,8,n=6)

def p_24c33842(p):  # Theremin, vertical pitch rod, horizontal volume loop and two knurled dials
    p.hero=(31,23)
    p.focus((-21,103,39),562,-26,22)
    wood="Timber.Violin"
    screen="Alloy.File"
    metal="Alloy.Zinc"
    p.slab("Timber.Fingerboard",(0,16,0),(489,32,177),14)
    p.b(wood,(0,79,0),(464,119,154),13)
    p.slab(wood,(0,143,0),(491,23,174),12)
    for s in SIGNS:
        p.b("Timber.Beam",(s*227,78,0),(14,117,156),6)
        p.b("Alloy.Blackened",(51*s,79,79),(91,92,11),16)
        p.d(metal,(-242,91,s*46),14,41,X,n=(19,9,4))
        pot(p,(s*51,81,85),26,Z,screen,"Resin.Polish",s*53)
    path=[(-232,91,46),(-369,91,54),(-423,91,53),(-428,91,6),
          (-432,91,-64),(-343,91,-46),(-232,91,-46)]
    p.curve(screen,path,6.93,n=(11,6,4),k=(22,11,5))
    p.d(metal,(197,166,-30),22,37,n=(27,11,5))
    p.d(screen,(197,411,-30),6.4,472,n=(16,8,4))
    p.s("Alloy.Tin",(197,648,-30),(8.66,9,8.66),n=(17,9,4),m=(8,4,3))
    if p.hi:
        p.d("Resin.Polish",(197,183,-30),15,26,n=(19,9,4))
        p.t("Alloy.Tin",(197,165,-30),22,2.31,n=(27,13,5),m=(8,4,3))
        p.d("Alloy.Pitted",(152,91,79),13,13,Z,n=(16,9,4))
        p.d("Light.Flame",(152,91,86),7,7,Z,n=(15,7,4))
        p.d("Alloy.Blackened",(-163,81,79),18,17,Z,n=(17,8,4))
        p.d("Rubber.Soot",(-163,81,87),9,8,Z,n=(16,8,4))
        p.b("Metal.Stained",(0,86,-79),(389,73,10),11)
        grille(p,(0,89,-84),264,43,5,INK,BACK)
        if p.near:
            p.bolts(0,84,-84,338,49,5.33,"Alloy.Tin",BACK)
            for s in SIGNS:
                p.ticks((s*51,81,84.56),39,17,272,"Paper.Aged",Z,.17,.041)
            rubs(p,(146,51,77),(93,11),"Timber.Scrape",Z,-5,7)
            p.slab("Alloy.Foxed",(-125,154,0),(127,2,61),7)
            imprint(p,(-125,155,0),"1930",21,"Paper.Aged")


def p_e3706523(p):  # Softened hound collar with a cast bell on a loose split ring
    p.hero=(27,34)
    p.focus((15,19,86),153,-19,29)
    leather="Hide.Oxblood"
    raw="Hide.Lining"
    brass="Alloy.Patina"
    def neck(a,r,y):
        d=r+3.2*cos(3*a+.2)+1.67*sin(2*a+1.1)
        return 1.18*d*sin(a),y*(1+.032*sin(3*a)),.94*d*cos(a)
    n=p.q(63,29,11)
    levels=[(84,0),(86,1.5),(86,31.7),(85,33),(81,33),(79.5,31),(79.5,2),(81,0)]
    if p.far:levels=[(86,0),(86,33),(80,33),(80,0)]
    band=closed_loft(p,leather,[[neck(TAU*i/n,r,y) for i in range(n)] for r,y in levels],
              {0:raw,3:raw,4:raw,5:raw,6:raw},crease=54)
    mottled(band,lambda x,y,z:.18+.38*max(0,1-y/16)+.21*sin(.068*x-.04*z),(.49,.43,.33))
    p.b("Hide.Charred",(-38,17,80),(66,32,9),4,roll=0)
    p.b(brass,(-43,17,85),(9,34,13),3)
    p.t("Alloy.Foxed",(14,22,91),14,3.26,X,n=(31,13,6),m=(7,4,3))
    p.l(brass,(14,19,0),[(6,99),(11,101),(14,108),(13,115),(16,122),
            (18,125),(18,129),(15.7,129),(14,124),(9,117),(9,109)] if p.hi
            else [(9,99),(18,128),(15,128),(9,115)],Z,n=(41,19,7),crease=61)
    p.d("Alloy.Blackened",(14,19,121),2.22,26,Z,n=(13,7,3))
    p.s("Alloy.Pitted",(14,19,131),(5,5,5),n=(17,8,5),m=(8,4,3))
    if p.hi:
        p.t("Alloy.Foxed",(14,19,125.5),17.3,1.67,Z,n=(25,13,4),m=(7,4,3))
        p.border("Alloy.OldNickel",(-31,20,90),39,31,8,3.35,Z,n=(8,4,3))
        p.rod(brass,(-45,18,93),(-8,18,89),2.62,n=(12,6,4))
        p.t("Alloy.Pitted",(14,19,99),6,1.83,X,n=(17,8,4),m=(7,4,3))
        p.b(raw,(14,17,82),(17,32,12),4)
        for i in range(6):
            a=.37+i*.145
            u,v,w=neck(a,86,17)
            p.d("Hide.Charred",(u,v,w),3.46,4,(sin(a),0,cos(a)),n=(13,8,4))
        if p.near:
            for h in (5,27):
                binding(p,lambda t:neck(t*TAU,85.92,h),rad=.77,stitches=54)
            for a in (1.4,2.6,3.91,4.23):
                u,v,w=neck(a,85.3,17)
                p.d("Alloy.Foxed",(u,v,w),5.26,4.44,(sin(a),0,cos(a)),n=14)

def p_e069856a(p):  # Bullhead rail on two short sleepers, tooth scallops cut into the web and head
    p.hero=(32,26)
    p.focus((216,209,22),554,-21,33)
    iron="Alloy.Hot"
    rust="Metal.Stained"
    for s in SIGNS:
        p.slab("Timber.Beam",(s*393,49,0),(186,98,521),19)
        p.slab(rust,(s*393,107,0),(198,24,242),12)
        if p.hi:
            for t in SIGNS:
                p.b(iron,(393*s,128,88*t),(101,31,56),6)
                p.d("Alloy.Blackened",(393*s,144,92*t),22,33,n=(6,6,3))
                p.d("Alloy.File",(393*s,158,92*t),11,11,n=(12,6,4))
    shape=[(-567,118),(-568,287),(-345,287),(-187,284),(-87,285),
           (-56,247),(-24,225),(4,234),(26,207),(48,218),(79,182),
           (100,171),(125,198),(159,181),(178,209),(203,191),
           (227,223),(257,220),(272,248),(311,276),(341,286),(565,287),(566,119),(431,118),(241,118),(5,118),(-211,118),(-432,118)]
    web=cutout(p,shape,rust,0,34,.007,steps=(6,3,1),binding="Alloy.Foxed")
    for f in web.faces:
        pts=[web.vertices[i] for i in f.ids]
        if len(pts)==4 and all(-101<x<320 and y>156 for x,y,z in pts):
            f.mat="Alloy.Boiler" if min(q[2] for q in pts)<0 else "Alloy.Tin"
    p.hull(iron,[(113,1134,151,9),(127,1135,149,7),(142,1133,82,7),(158,1132,41,7)]
            if p.hi else [(114,1134,148,7),(145,1133,89,7)],steps=(4,2,0))
    for x0,x1 in ((-568,-86),(314,566)):
        path=[(x0,64,41,13,0,270),(x0+14,73,48,15,0,270),
              (x1-14,73,48,15,0,270),(x1,59,41,13,0,270)]
        p.hull(iron,path,X,steps=(7,3,0))
        p.slab("Alloy.Boiler",((x0+x1)/2,292,0),(x1-x0-12,13,51),11)
    if p.hi:
        for x0,x1 in ((-560,-97),(317,563)):
            for s in SIGNS:
                p.rod("Oxide.Crust",(x0,243,21*s),(x1,243,21*s),6.83,n=(8,4,3),bevel=0)
        for x in (-466,-376,-281):
            p.d("Alloy.Foxed",(x,203,0),23,53,Z,n=(19,9,4))
            p.d("Alloy.Blackened",(x,203,29),16,18,Z,n=6)
            p.d("Alloy.Zinc",(x,203,-28),15,11,Z,n=6)
        if p.near:
            imprint(p,(-187,195,17.13),"60",32,"Alloy.Hot",Z,0,.119)
            for x,y in shape[5:-9]:
                p.b("Alloy.Bare",(x,y-15,16.96),(19,4,2),1.2,roll=32*sin(x))
            rubs(p,(-265,298.5,3),(277,17),"Alloy.File",Y,2,7)

def p_ec2bfcc9(p):  # Laminated walnut airscrew, varying blade pitch, metal leading edge and a bored hub
    p.hero=(32,52)
    p.focus((112,91,5),727,-16,54)
    wood="Timber.Violin"
    brass="Alloy.Foxed"
    profile=[(101,55,63,0,31),(172,62,47,3,36),(308,96,39,9,33),
             (438,119,28,23,29),(607,125,22,34,25),(796,111,16,37,18),
             (925,94,13,26,16),(997,73,10,23,14),(1036,46,9,17,13),
             (1054,21,6,11,12),(1059,5,4,7,12)]
    for s in SIGNS:
        with p.group(O,Y,90-90*s):
            n=p.q(23,14,6)
            sections=[]
            for x,w,h,d,angle in loft_spline(profile,p.q(3,2,1)):
                curve=[]
                for i in range(n):
                    a=i*TAU/n
                    z=w*cos(a)
                    y=h*(sin(a)*(1-.27*cos(a))+.21*sin(a)**2)
                    curve.append(add((x,96,d),rotate((0,y,z),X,radians(angle))))
                sections.append(curve)
            if p.far:sections=sections[::2]
            blade=p.loft(wood,sections,crease=68)
            for i,f in enumerate(blade.faces[:-2]):
                t=(i%n)/n
                if .4<t<.57:f.mat="Alloy.Patina"
                elif .17<t<.25 or .7<t<.8:f.mat="Timber.Maple"
                if all(blade.vertices[k][0]>918 for k in f.ids):
                    f.mat="Paint.Garnet" if max(blade.vertices[k][0] for k in f.ids)>982 else "Paint.Cream"
            mottled(blade,lambda x,y,z:.23+.45*max(0,(x-741)/316)+.08*sin(.016*x+.044*z),
                  (.56,.48,.42))
    p.r("Timber.Beam",(0,96,0),147,39,153,n=(51,23,7))
    p.r(brass,(0,18,0),126,43,36,n=(43,19,7))
    p.r("Alloy.Pitted",(0,176,0),131,39,29,n=(48,22,7))
    if p.hi:
        p.r("Alloy.Tin",(0,190,0),64,37,14,n=(43,19,5))
        for i in range(8):
            x,z=radial(i,8,98,.2)
            p.d("Alloy.Blackened",(x,193,z),15,21,n=6)
            p.d("Alloy.File",(x,203,z),8,11,n=(13,6,4))
        if p.near:
            p.t("Oxide.Crust",(0,189,0),122,3.41,n=57,m=7)
    else:p.r("Alloy.Tin",(0,197,0),63,38,22,n=6)


def p_ab59ace9(p):  # Consumer camcorder, swing-out LCD, suction foot and a frayed cinch strap
    p.hero=(-31,22)
    p.focus((5,111,31),156,29,27)
    trim="Alloy.Zinc"
    case="Resin.Smoke"
    p.l("Rubber.Case",O,[(49,0),(54,2),(52,7),(46,10),(31,24),(24,24)] if p.hi
         else [(54,0),(31,24)],n=(39,17,7))
    p.d("Alloy.Blackened",(0,28,0),27,19,n=(23,11,5))
    p.b(case,(0,48,0),(36,41,34),6)
    p.d(trim,(0,53,0),11,65,X,n=(21,9,4))
    p.slab("Rubber.Soot",(0,71,2),(72,17,127),15)
    p.b("Alloy.Tin",(0,113,0),(81,77,146),19,6,steps=(7,3,1))
    p.b(case,(0,112,-64),(72,66,47),12)
    p.d("Alloy.Blackened",(-6,116,66),34,44,Z,n=(28,13,6))
    lens(p,(-6,116,86),31,27,Z,"Resin.Polish","Optics.Blue","Metal.Stained")
    p.b("Resin.Polish",(8,151,-18),(61,21,51),9)
    p.b("Alloy.Woven",(7,161,-23),(44,7,32),3)
    p.d("Alloy.Pitted",(-41,114,43),7,59,n=(18,8,4))
    with p.group((-41,114,43),Y,18):
        p.b("Resin.Moulded",(-84,114,43),(94,62,11),7)
        p.b("Optics.Iris",(-85,114,38),(81,52,4),4)
        if p.hi:
            p.b("Alloy.Blackened",(-86,114,48),(76,51,3),5)
            p.d("Light.NeonRose",(-111,129,36),2.84,1,BACK,n=(13,7,4))
            imprint(p,(-96,127,36),"REC",6.3,"Paper.Tide",BACK,0)
            p.b("Alloy.Foxed",(-122,94,49),(9,7,3),1)
    ribbon(p,[(5,69,58),(46,72,62),(49,79,47),(47,113,45),
             (46,169,43),(38,158,45),(-2,158,44),
             (-51,157,38),(-40,150,27),(-41,98,26),(-41,75,21),(-29,66,31),(6,69,28)],
             21,4,"Cloth.Strap",Z,.09,edge="Cloth.Binding",k=(13,7,3),cols=(5,3,2))
    if p.hi:
        p.b("Alloy.Blackened",(25,112,-85),(17,61,11),6)
        p.d("Paint.Carmine",(25,123,-92),7,6,BACK,n=(18,9,4))
        p.b("Rubber.Soot",(1,111,-86),(34,44,11),6)
        p.d("Alloy.Pitted",(28,53,0),15,16,X,n=(17,8,4))
        p.d("Alloy.File",(37,53,0),11,4,X,n=6)
        p.b(trim,(46,127,47),(24,29,6),3,axis=X)
        p.b("Cloth.Strap",(49,127,47),(16,15,3),3,axis=X)
        if p.near:
            p.b("Rubber.Soot",(0,6,-48),(41,6,33),3)
            rubs(p,(40.5,128,-5),(35,9),"Alloy.Bare",X,22,5)
            p.d("Optics.Violet",(-8,154,-51),10,33,Z,n=19)
            p.d("Rubber.Soot",(-8,154,-67),12.6,10,Z,n=24)

def p_04821daf(p):  # Fluted blown pumpkin bauble with a ribbed tin cap and a faded bow
    p.hero=(27,29)
    p.focus((0,73,6),87,31,29)
    copper="Alloy.Gilt"
    glass="Glass.Foiled"
    def profile(a,h,r):
        x=sin(a)
        z=cos(a)
        f=1-.115*(.5+.5*cos(9*a+.47))**3+.028*cos(a*3-.65)+.016*z
        return (r*x*f,h+min(1,h/14)*1.74*sin(a*3-.7)*r/44,r*z*f)
    rings=[(0,9),(0,16),(3,26),(9,36),(17,43),(29,46),(43,44),(53,39),(62,29),
           (66,21),(65,15),(62,9),(60,3)]
    col=p.q(96,46,17)
    if p.far:rings=rings[1::2]
    rows=[[profile(TAU*i/col,h,r) for i in range(col)] for h,r in rings]
    orb=star_caps(p.loft(glass,rows,crease=77))
    mottled(orb,lambda x,y,z:.16+.51*max(0,1-y/39)+.23*cos(atan2(x,z)*9+.47),
             (.68,.26,.12))
    p.l("Alloy.Foxed",O,[(10,59),(13,63),(12,71),(11,74),(5,76)]
            if p.hi else [(12,60),(12,75)],n=(35,15,6))
    p.t(copper,(0,81,0),8,1.74,Z,n=(32,14,6),m=(7,4,3))
    for s in SIGNS:
        ribbon(p,[(0,79,5),(s*12,85,5),(s*26,93,7),(s*26,83,7),
                  (s*26,72,7),(s*15,70,5),(0,74,5)],8,1.04,"Cloth.Plum",
                  Z,-.37*s,edge="Twine.Crimson",k=(16,7,3),cols=(4,3,2))
    p.s("Cloth.Strap",(0,77,5),(6.7,6.3,7.1),n=(18,9,4),m=(9,4,3),warp=.018)
    if p.hi:
        for i in range(9):
            a=(TAU*i-.47)/9
            path=[profile(a,h,r+.37) for h,r in rings[2:-2]]
            p.wire("Alloy.Patina",path,.69,n=(6,4,3))
        p.t(copper,(0,72,0),11.81,1.07,n=(28,13,4),m=(6,4,3))
        if p.near:
            for i in range(15):
                x,z=radial(i,15,12.4)
                p.d("Alloy.Leaf",(x,66.81,z),.98,8,n=7,bevel=0)
            p.t("Alloy.Foxed",(0,2,0),19.51,1.4,n=42,m=7)
            ribbon(p,[(0,78,4),(-14,68,25),(-21,65,31),(-32,47,39)],
                  9.4,1.4,"Cloth.Plum",X,.26,edge="Cloth.Strap",k=(19,7,3))

def p_f01c93b6(p):  # Rolling toy chest, worn wooden wheels, alphabet bricks and a sail peeking out
    p.hero=(32,26)
    p.focus((-31,386,76),584,-26,24)
    planks="Timber.Salt"
    colour="Paint.Midnight"
    faded="Paint.Green"
    p.slab(planks,(0,95,0),(748,47,429),26)
    for s in SIGNS:
        p.b(colour if s==1 else faded,(0,244,195*s),(724,276,38),19)
        p.b(planks,(348*s,252,0),(36,293,403),11)
        p.b("Timber.Beam",(0,392,197*s),(747,32,43),12)
        p.b("Timber.Spruce",(s*352,392,0),(42,34,397),11)
        p.d("Alloy.Pitted",(s*249,62,0),16,478,Z,n=(14,8,4))
        for u in SIGNS:
            wheel=p.d("Timber.Nut",(s*249,61,243*u),61,54,Z,n=(32,16,8),start=pi/8 if p.far else 0)
            wheel.transform(lambda x,y,z:(x,max(5.1,y),z))
            if p.hi:
                p.d("Paint.Carmine",(s*249,61,266*u),47,14,Z,n=(17,9,4))
                p.d("Alloy.Zinc",(s*249,61,275*u),16,10,Z,n=(13,7,4))
                long_grain(p.b("Timber.Spruce",(s*321,249,u*214),(55,278,28),7))
    p.s("Cloth.Plum",(0,201,0),(297,106,181),n=(16,11,6),m=(9,6,3),warp=.043)
    for i,(x,h,z,mat) in enumerate(((-219,328,69,"Paint.Ochre"),(-114,338,-93,"Paint.Carmine"))):
        with p.group((x,h,z),Z,16-24*i):
            p.b(mat,(x,h,z),(171,173,148),17,steps=(6,2,0))
            if p.hi:imprint(p,(x,h+86.6,z),"A" if i else "B",89,"Paper.Cut")
    p.hull("Paint.Carmine",[(265,161,86,21,139,51),(350,271,106,26,139,51),
              (396,311,119,27,139,51)],steps=(5,2,0))
    p.d("Timber.Handle",(153,469,42),11,247,n=(13,7,4))
    p.cut("Cloth.Duck",[(146,395),(146,579),(27,404)],9,42)
    p.cut("Cloth.Straw",[(161,394),(287,396),(162,571)],11,48)
    if p.hi:
        p.b("Timber.Maple",(0,268,216),(330,109,19),15)
        imprint(p,(0,268,225.61),"TOYS",61,"Paint.Garnet",Z,0)
        for s in SIGNS:
            p.b("Alloy.Pitted",(s*367,298,0),(17,48,154),11)
            p.b("Timber.Incision",(s*375,298,0),(9,23,112),4)
            if p.near:
                p.screw((138*s,267,225.5),10,Z,"Alloy.Pitted")
                rubs(p,(184*s,163,214),(149,22),"Timber.Scrape",Z,9*s,9)
                rubs(p,(s*216,208,-214),(102,11),"Timber.Plank",BACK,-18*s,5)
        p.s("Organic.Seed",(153,592,42),(14,13,14),n=(13,7,4),m=(7,4,3))

def p_7c6b7c0c(p):  # Cordless hedge trimmer with a resin-stained guard and worn grip
    p.hero=(35,31)
    p.focus((-128,114,-7),431,-20,29)
    case="Paint.Moss"
    dark="Rubber.Soot"
    trim="Alloy.Pitted"
    p.b("Resin.Moulded",(-303,48,0),(124,96,116),16,9,steps=(6,3,1))
    p.slab("Rubber.Case",(-304,11,0),(131,22,121),12)
    p.hull(case,[(-282,94,81,26,0,85),(-232,77,66,17,0,89),(-194,114,101,25,0,91),
               (-127,137,127,31,0,87),(-53,121,108,27,0,79),(-18,88,77,23,0,52)]
               if p.hi else [(-299,86,81,35,0,84),(-147,135,132,26,0,87),(-18,99,84,31,0,59)],
               X,steps=(7,3,1))
    p.curve(dark,[(-323,64,0),(-346,184,-6),(-219,154,1),(-177,118,0)],
            (18,22),n=(14,7,4),k=(23,10,5))
    p.curve(dark,[(-103,95,-52),(-130,162,-132),(-128,218,-92),(-126,219,0),
            (-124,220,91),(-124,164,132),(-103,91,51)],16,n=(13,7,4),k=(21,11,5))
    p.b("Resin.Smoke",(-31,111,0),(38,117,186),14,roll=17)
    p.slab("Alloy.Blackened",(202,51,0),(494,22,37),13)
    p.slab("Alloy.File",(211,44,0),(515,9,29),11)
    p.slab("Rubber.Backing",(-126,10.5,0),(108,21,100),16)
    p.slab("Alloy.Pitted",(-126,24,0),(128,25,112),16)
    if p.hi:
        p.b("Paint.SageMilk",(-303,54,57.3),(86,36,4),4)
        imprint(p,(-302,55,59.35),"18V",22,"Paint.Coal",Z,0)
        p.b("Paint.Ochre",(-137,91,67.5),(100,64,2),10)
        p.b("Alloy.Blackened",(-134,91,69),(91,54,3),7)
        for i in range(14):
            x=11+31*i
            for s in SIGNS:
                p.cut("Alloy.Hot",[(-x+11,10*s),(-x-9,10*s),(-x-11,42*s),
                    (-x-7,49*s),(-x+1,48*s)],9,42,axis=Y)
            if i%3==0:
                p.d("Alloy.Zinc",(x,62,0),7,8,Y,n=6)
        p.d("Paint.Garnet",(-317,94,39),12.33,14,n=(13,8,5))
        p.b("Paint.Claret",(-290,122,0),(59,21,23),6,roll=6)
        p.b("Alloy.Blackened",(-134,91,63),(102,66,9),13)
        grille(p,(-134,91,70.5),85,49,5,"Alloy.Pitted")
        p.d("Alloy.Foxed",(-103,100,-65),31,11,Z,n=(18,9,4))
        if p.near:
            p.bolts(-132,91,70.5,80,44,5,"Alloy.Zinc")
            rubs(p,(-307,41,59.3),(76,7),"Alloy.Bare",Z,-4,7)
            for x in (35,236,321):
                rubs(p,(x,62,8),(42,8),"Oxide.Crust",Y,13,5)
            p.slab("Alloy.Zinc",(-300,2.5,0),(51,5,83),4)
            for i in range(10):
                t=.18+.07*i
                pos=bezier((-103,95,-52),(-130,162,-132),(-128,218,-92),(-126,219,0),t)
                fwd=bezier((-103,95,-52),(-130,162,-132),(-128,218,-92),(-126,219,0),t+.015)
                p.d("Rubber.Fretted",pos,17.5,5.7,unit(sub(fwd,pos)),n=15)
            for s in SIGNS:
                p.b("Paint.Carmine",(-327,95,46*s),(39,15,26),5)
            p.b("Paint.Primer",(-331,48,-58),(24,57,2),3)
            rubs(p,(-332,63,-59),(19,9),"Alloy.Blackened",BACK,8,6)
    else:
        for i in range(8):p.slab("Alloy.Hot",(27+56*i,43,0),(28,7,94),6)
