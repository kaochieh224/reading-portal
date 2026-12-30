"""Documentary objects. Workshop tools, prototypes and design history."""
from tailoring import *


def p_02b87213(p):  # Tabletop tracing roll feeding an axonometric study under a worn tear bar
    p.hero=(-34,33)
    p.focus((-99,64,-43),410,26,38)
    walnut="Timber.Oak"
    steel="Alloy.Pitted"
    paper="Paper.Return"
    p.slab(walnut,(0,13,0),(542,26,417),14,3,steps=(5,2,1))
    p.slab("Timber.Ply",(0,24,1),(511,9,381),8)
    p.r("Paper.Aged",(0,102,-122),62,28,423,X,n=(64,29,10))
    p.r("Paper.Kraft",(0,102,-122),29,18,438,X,n=(41,17,7))
    p.d(steel,(0,102,-122),19,538,X,n=(24,11,5))
    for s in SIGNS:
        p.b("Paint.Forest",(238*s,85,-122),(126,131,23),37,axis=X,steps=(6,2,1))
        p.d("Alloy.Blackened",(s*250,102,-122),38,16,X,n=(23,11,5))
        p.slab(steel,(s*237,32,-112),(54,16,204),7)
        if p.hi:
            p.d("Alloy.Hot",(s*270,102,-122),23,15,X,n=6)
            for z in (-196,-27):
                p.screw((s*237,40,z),9,Y,"Alloy.File")
            if p.near:
                for r in (37,45,52):
                    p.t("Paper.Tide",(s*211.2,102,-122),r,.93,X,n=39,m=5)
    def loose(u,v):
        x=(u-.5)*416
        z=-114+311*v
        h=29+10.9*(1-min(v*3,1))**2
        lift=max(0,(v-.76)/.24)**2
        return (x,h+.34*sin(x*.042+v*9)+lift*(3.1+5*sin(x*.012)**2),z+u*4.6+lift*sin(x*.043)*2)
    sheet=p.skin(paper,loose,(19,10,4),(26,12,4),1.52,edge="Paper.Fuzz")
    p.b("Alloy.Hot",(0,36,129),(486,15,24),4)
    if p.hi:
        p.b("Alloy.File",(0,32,142),(457,5,9),2)
        for s in SIGNS:
            p.b("Alloy.Foxed",(s*235,41,131),(28,27,32),5)
            p.screw((s*234,54,131),8,Y,"Steel.Worn")
        if p.near:
            with top_print(p,sheet):
                def guide(x,z,u,v,mat="Pigment.Cobalt",width=1.46):
                    n=ceil(hypot(x-u,z-v)/39)
                    for i in range(n):
                        a=(i+.5)/n
                        p.slab(mat,(x+(u-x)*a,.22,z+(v-z)*a),
                              (hypot(u-x,v-z)/n+.54,1.04,width),0,0,roll=atan2(z-v,u-x)*180/pi)
                for a,b in ((0,0),(-48,35)):
                    vs=[(-82+a,3+b),(-31+a,-28+b),(67+a,9+b),(15+a,41+b)]
                    for (x,z),(u,v) in zip(vs,vs[1:]+vs[:1]):
                        guide(x,z,u,v)
                        guide(x,z+38,u,v+38)
                        guide(x,z,x,z+38,"Pigment.Print",1.13)
                for x in [-154,-143,121,132]:
                    guide(x,-26,x,102,"Pigment.Print",1.13)
                bent_stamp(p,(139,.17,95),"A3",23,"Pigment.Cobalt")
            rubs(p,(-80,43.5,128),(130,12),"Alloy.Bare",Y,3,6)


def p_e11d46ac(p):  # Spinning shop rail, a pleated dress, a draped scarf and two bare bentwood hangers
    p.hero=(-21,14)
    p.focus((41,1295,242),737,26,24)
    iron="Alloy.Blackened"
    polished="Alloy.OldNickel"
    p.l(iron,O,[(250,0),(275,14),(272,34),(242,45),(147,51),(85,83),(61,136)]
        if p.hi else [(265,0),(265,36),(63,127)],n=(40,20,6))
    p.d("Alloy.Pipe",(0,793,0),32,1359,n=(26,11,5))
    p.d(iron,(0,1450,0),63,113,n=(22,11,5))
    p.t(polished,(0,1457,0),307,17,n=(49,27,10),m=(10,6,4))
    for i in range(4):
        with p.group(O,Y,(0,93,179,268)[i]):
            p.rod(iron,(0,1457,41+i),(0,1457,309),14,n=(14,6,4))
            if i==1 and p.far:p.b("Cloth.Ranch",(0,1063,337),(135,785,109),8)
            if i==3 and p.far:
                p.b("Timber.Ash",(0,1402,328),(336,33,128),9)
                p.rod(polished,(0,1397,306),(0,1457,306),7,n=4)
            if i>=1 and p.far:continue
            with p.group((0,0,306),Y,10-7*i):
                hook=[(0,1348,306),(1,1420,327),(0,1398,360),(1,1465,350),
                     (0,1496,341),(0,1483,258),(1,1432,282)]
                if p.far:p.rod(polished,(0,1346,306),(0,1457,306),8,n=4)
                else:p.curve(polished,hook,7.8,n=(7,4,3),k=(10,5,2))
                p.curve("Timber.Ash",[(-207,1276,306),(-187,1281,306),(-61,1360,306),
                       (0,1362,306),(68,1364,306),(189,1286,306),(208,1272,306)],
                       16,n=(10,6,3),k=(11,5,2))
                if p.hi:p.rod("Timber.Handle",(-207,1278,306),(207,1274,306),9,n=(9,6,4))
                if i==0:
                    dress=garment(p,"Cloth.Plum",[(350,12,312,250,118),(384,13,314,244,126),
                             (546,0,309,206,105),(803,0,303,144,63),(893,2,305,124,59),
                             (994,6,313,148,77),(1167,7,310,181,81),(1241,3,307,189,67),
                             (1279,5,309,154,52)],n=(28,12,5),steps=(3,2,1),fold=.119)
                    mottled(dress,lambda x,y,z:max(0,(455-y)/155),(.49,.33,.34))
                    if p.far:
                        for s in SIGNS:p.b("Cloth.Wine",(s*122,1295,303),(30,113,23),4)
                    if p.hi:
                        for s in SIGNS:
                            ribbon(p,[(s*137,1198,255),(s*156,1426,239),(s*130,1378,403),
                                     (s*141,1191,366)],36,6,"Cloth.Wine",X,s*.15,edge="Cloth.Strap",
                                      k=(16,7,4),cols=(5,3,2))
                        garment(p,"Hide.Oxblood",[(858,3,307,136,67),(903,3,307,134,66)],
                                n=(30,13,5),fold=.04)
                        p.b("Alloy.Trumpet",(31,882,373),(62,44,9),8)
                if i==1:
                    ribbon(p,[(-71,721,345),(21,937,399),(-26,1259,395),(-16,1295,306),
                         (-6,1331,217),(47,1027,225),(24,919,260)],114,6,
                         "Cloth.Ranch",X,.09,bow=.018,k=(16,8,4),cols=(5,4,2),edge="Cloth.Khaki")
    if p.hi:
        p.s("Timber.Nut",(0,1521,0),(58,44,58),n=(21,11,6),m=(11,6,3))
        for y in (134,1034,1370):
            p.d("Alloy.Tempered",(0,y,0),44,54,n=(17,8,4))
        if p.near:p.t("Steel.Rust",(0,29,0),267,9,n=43,m=7)
    else:
        p.d("Timber.Nut",(0,1521,0),46,77,n=5)

def p_64a653e2(p):  # Two-inch landscape brush, pale hog hair clumped at the oil-stained tips
    from parts import polygon_normal
    p.hero=(28,44)
    p.focus((67,12,1),127,29,42)
    hair="Fibre.Hog"
    wood="Timber.Maple"
    tin="Alloy.Tin"
    handle=[(-132,13,8,4),(-127,23,13,6),(-117,26,16,7),(-83,22,14,6),
            (-54,21,13,6),(-33,27,17,7),(-12,46,19,7),(-6,52,20,5),(17,51,17,3)]
    p.hull(wood,handle if p.hi else handle[::2],X,steps=(6,3,1)).transform(lambda x,y,z:(x,y+11,z))
    p.b(tin,(23,11,0),(54,22,50),5,1,axis=X,steps=(8,3,1))
    p.b("Alloy.Pitted",(1,11,0),(55,22,3),5,axis=X)
    p.b("Alloy.Foxed",(45,11,0),(55,22,4),4,axis=X)
    bunch=p.hull(hair,[(42,51,19,4,0,11),(57,54,20,5,0,11),(76,56,21,5,0,11),
               (96,58,19,5,-1,10.7),(108,56,19,4,-1,12),(113,53,13,4,-1,10)]
               if p.hi else [(41,49,22.6,4,0,11.5),(116,56,19,4,-1,12)],X,steps=(7,3,1))
    for f in bunch.faces:
        vs=bunch.vertices
        n=polygon_normal(vs,f.ids)
        i=max(range(3),key=lambda j:abs(n[j]))
        a,b=((2,1),(2,0),(1,0))[i]
        f.uv=tuple((vs[j][a]/58,vs[j][b]/72) for j in f.ids)
    mottled(bunch,lambda x,y,z:min(1,max(0,(x-77+7*sin(z*.43))/23)),(.19,.27,.19))
    if p.hi:
        p.b("Enamel.Vermilion",(-112,10,0),(24,14,9),5,axis=X)
        p.d("Timber.Incision",(-118,18.1,0),4.5,3,Y,n=(24,10,5))
        p.r("Alloy.Foxed",(-118,19.4,0),5,3,1.5,Y,n=(23,11,4))
        for z in (-18,0,18):
            p.d("Alloy.Blackened",(9,22,z),2.4,1.4,n=(12,7,4))
            p.d("Alloy.Bare",(9,22.7,z),1.73,.7,n=(12,7,4))
        for i in range(p.q(41,11,4)):
            z=(i/(p.q(41,11,4)-1)-.5)*52
            y=p.rng.uniform(4.1,17.9)
            x=p.rng.uniform(113.7,117.94)
            part=p.curve(p.rng.choice(["Paint.Sage","Pigment.Green","Paint.Moss",hair]),
                  [(88,y,z),(99,y+5,z),(107,y-1,z+.5),(x,y+.74,z+.28)],
                  (1.57,.19),n=(7,4,3),k=(8,4,3))
            mottled(part,lambda a,b,c:(a-89)/30,(.49,.46,.33))
        if p.near:
            for i in range(15):
                z=p.rng.uniform(-23,23)
                p.curve(hair if i%4 else "Pigment.Green",[(52,20,z),(65,23,z-.5),
                      (89,22,z+1),(101+abs(z)*.47,20,z-.7)],(.33,.18),n=4,k=9)
            for x in (17,23):
                p.b("Alloy.Pitted",(x,11,0),(54.63,22.41,2),5,axis=X)
            rubs(p,(33,22,-4),(16,23),"Oxide.Wash",Y,11,8)
            bent_stamp(p,(34,22,9),"50",10,"Pigment.Print",Y,90,.12)
            rubs(p,(-20,20,0),(11,7),"Timber.Scrape",Y,-21,5)
            p.d("Paint.Moss",(25,22.17,-14),3.6,.64,Y,n=17)

def p_86f772ed(p):  # Seven-ply concave skateboard with ground trucks, embedded axle nuts and feathered grip tape
    p.hero=(25,23)
    p.focus((-249,62,36),345,-28,14)
    skate="Rubber.Pebble"
    edge="Timber.Ply"
    def crown(u,v):
        x=408*sin((u-.5)*pi)
        z=(v-.5)*208*sqrt(max(.014,1-(max(0,abs(x)-298)/111)**2))
        y=93+51.2*(max(0,abs(x)-260)/148)**1.38+8.7*(z/104)**2
        return x,y,z
    plank=p.skin(skate,crown,(12,7,4),(41,24,11),13.5,edge=edge,back=skate)
    for j,f in enumerate(plank.faces[:2*p.q(11*40,6*23,3*10)]):
        if j%2==0:
            f.mat="Paint.Oxide" if j//2%p.q(40,23,10) in (12,13,22) else "Timber.Oiled"
    mottled(plank,lambda x,y,z:.18+.31*max(0,(abs(x)-219)/184)+.33*max(0,abs(z)/104-.45),
         (.49,.41,.33))
    for s in SIGNS:
        x=s*246
        p.slab("Rubber.Backing",(x,83,0),(73,9,108),9)
        p.slab("Alloy.Tempered",(x,76,0),(67,10,101),8)
        p.d("Alloy.Pitted",(x,29,0),12,175,Z,n=(17,9,4))
        p.b("Alloy.File",(x,55,0),(31,58,63),11,roll=13*s)
        for t in SIGNS:
            c=(x,29,84*t)
            tyre=p.l("Resin.Urethane",c,[(15,-17),(24,-17),(28,-15),(29,-11),(29,11),(27,15),
                 (25,17),(14,17),(10,12),(10,-14)] if p.hi else [(29,-16),(29,16)],
                 Z,n=(25,13,6),loop=p.hi,start=pi/6 if p.far else 0)
            tyre.transform(lambda i,j,k:(i,max(1.5,j),k))
            if p.hi:
                p.d("Alloy.Zinc",(x,29,94*t),13,13,Z,n=(16,7,4))
                p.d("Steel.Rust",(x,29,102*t),9,10,Z,n=6)
                p.rod("Steel.Worn",(x+18*s,58,0),(x,29,62*t),11,n=(12,7,4))
            if p.near:
                for j in (-1,1):
                    p.d("Alloy.Blackened",(x+j*23,100,t*37),5.7,9,n=13)
                    p.screw((x+j*23,103.5,t*37),4.6,Y,"Steel.Worn")
        if p.near:
            p.d("Rubber.Case",(x-s*13,51,0),23,14,n=18)
            p.d("Alloy.OldNickel",(x+s*19,60,0),14,28,n=6)
    if p.near:
        for face in plank.faces:
            x,y,z=plank.vertices[face.ids[0]]
            if abs(x)>334 and abs(z)>51 and p.rng.random()<.31:face.mat="Timber.Scrape"
        with top_print(p,plank):
            bent_stamp(p,(-68,.26,-37),"LA",45,"Paint.Oxide",Y,180,.18)

def p_d6445699(p):  # Sloped desktop calculator, worn dished keys, an eight-place display and battery door
    p.hero=(-23,49)
    p.focus((6,24,13),116,19,59)
    casing="Resin.Moulded"
    dark="Rubber.Case"
    number="Resin.Smoke"
    function="Paint.Slate"
    p.slab(dark,(0,4,0),(116,8,184),12,2,steps=(7,3,1))
    p.hull(casing,[(4,115,181,12),(7,119,187,13),(16,117,185,12),(19,112,180,10)]
        if p.hi else [(5,117,183,11),(19,115,181,10)],steps=(7,3,1))
    p.slab("Alloy.Blackened",(0,19,18),(104,3,134),6)
    with p.group((0,19,-39),X,12):
        p.slab(casing,(0,19,-65),(109,15,48),8)
        p.slab("Alloy.Pitted",(0,27,-65),(95,5,31),4)
        p.slab("Paint.Sage",(0,29,-65),(87,3,24),2)
        if p.hi:
            bent_stamp(p,(18,30.5,-65),"240.50",11,"Pigment.Print",Y,180,.14)
            p.slab("Crystal.Pressed",(0,31.4,-65),(86,2.3,23),2)
            if p.near:
                rubs(p,(-32,26.5,-47),(29,3),"Alloy.Hot",Y,-1,6)
    for j,line in enumerate((("C","MC","%","/"),"789X","456-","123+","0.=")):
        for i,label in enumerate(line):
            x,z=-37.5+25*i,-33+25.7*j
            wide=j==4 and i==2
            if wide:x+=12.5
            w=46 if wide else 21
            mat="Paint.Oxide" if wide or label=="C" else number if i<3 and j else function
            key=p.slab(mat,(x,23.3,z),(w,8.4,20),4,2,steps=(4,1,0))
            if p.near:
                imprint(p,(x,27.5,z),label,9.4,"Paper.Fuzz",Y,180,.146)
                if label in ("C","5","0","="):
                    rubs(p,(x+3,27.5,z+6.3),(9,1.4),"Alloy.Foxed",Y,-6,4)
                mottled(key,lambda a,b,c:.29+.27*sin(b*.63+a*.13),(.74,.66,.59))
    if p.far:p.slab(dark,(0,0,0),(95,4,165),6)
    if p.hi:
        p.slab("Resin.Polish",(0,.4,-54),(79,2.4,45),4)
        p.slab("Rubber.Soot",(0,-.5,-39),(23,1.86,8),2)
        for x,z in corners(46,78):
            p.d("Rubber.Backing",(x,0,z),7,4,n=(16,7,4))
        if p.near:
            for x,z in corners(46,61):p.screw((x,0,z),2.75,(0,-1,0),"Alloy.Blackened")
            p.slab("Paper.Tide",(0,-.13,18),(43,.64,27),1.1)
            rubs(p,(0,-.45,18),(29,11),"Pigment.Print",(0,-1,0),0,9)

def p_dc67bfb2(p):  # City blocks in cut card on a basswood plinth, crosswalks and a small public square
    p.hero=(-32,38)
    p.focus((22,34,44),246,28,36)
    stone="Stone.Gypsum"
    white="Paper.Fuzz"
    road="Paint.Slate"
    p.slab("Timber.Ply",(0,9,0),(438,18,366),7,2,steps=(5,2,1))
    p.slab(road,(0,20,0),(427,6,354),4)
    for s in SIGNS:
        for t in SIGNS:
            p.slab("Timber.Birch",(116*s,24,98*t),(183,6,146),8)
    groups=[(-164,-127,61,53,73),(-97,-130,48,54,108),(-58,-117,27,80,54),
            (-178,-70,24,53,64),(-139,-55,53,34,58),(-87,-58,36,35,34),
            (111,-143,123,27,39),(64,-99,30,52,48),(164,-86,38,66,89),(95,-59,80,28,23),
            (-158,117,67,65,39),(-151,63,93,26,32),(-79,108,42,86,58),
            (161,102,42,93,62),(118,70,31,34,43),(75,131,82,30,16)]
    for i,(x,z,w,d,h) in enumerate(groups):
        if p.far and i==1:h+=8
        p.slab((white,stone,"Timber.Ash",white)[i%4],(x,26+h/2,z),(w,h,d),1.7,.58,steps=(2,1,0))
        if p.hi:
            if i in (1,4,8,12):
                p.slab("Paper.Cut",(x+1,28+h,z-1),(w*.61,7,d*.76),1,steps=(2,1,0))
                p.slab("Alloy.Foxed",(x,33+h,z-1),(w*.41,4,d*.36),1,steps=(2,1,0))
            elif i in (3,6,7,11,13):
                p.slab("Timber.Salt",(x,27+h,z),(w+1,3,d+1),1,steps=(2,1,0))
    if p.hi:
        p.slab("Cloth.Olive",(72,28,71),(69,3,71),6)
        p.d("Stone.Lime",(67,31,71),17,6,n=(21,10,5))
        p.d("Glass.Silvered",(67,34,71),14,3,n=(18,8,4))
        for s in SIGNS:
            for t in SIGNS:
                p.b("Paper.Tide",(s*216,11,t*144),(33,7,9),2,axis=X)
        for i in range(p.q(9,4,0)):
            x,z=[(44,40),(76,42),(93,86),(47,96),(-32,50),(-33,91),(-35,-38),(42,-124),(131,-39)][i]
            h=15.8+5*sin(7.2*i)
            p.d("Timber.Handle",(x,33,z),1.3,15,n=(7,4,3),bevel=0)
            p.s("Glaze.Pine",(x,27+h,z),(7.5,h*.58,7.5),n=(11,6,4),m=(6,4,3),warp=.07)
        if p.near:
            for i in range(7):
                for s in SIGNS:
                    p.slab("Paper.Ivory",(-17+5.8*i,23.1,37*s),(3.5,.9,12),.6,steps=(1,1,0))
            for i in range(5):
                p.slab("Timber.Ebony",(119,36.85-2*i,51-4.3*i),(18+2*i,21-4*i,5),.3,steps=(1,1,0))
            for j in range(5):
                p.b("Timber.Incision",(-98,43+j*17,-102.9),(34,6,2),1,steps=(2,1,0))
            p.slab("Alloy.OldNickel",(0,25,-157),(42,5,23),3)
            bent_stamp(p,(0,27.5,-157),"1:500",7,"Enamel.Carbon")


def p_13c98275(p):  # Wide rubber grip and a pivoting stainless peeler with one curling strip of peel
    p.hero=(-21,47)
    p.focus((63,24,-1),107,33,43)
    grip="Rubber.Case"
    steel="Alloy.File"
    black="Resin.Polish"
    core=p.l(grip,(0,18,0),[(11,-94),(14,-93),(17,-89),(18,-75),
           (19,-47),(18,-22),(16,1),(15,16),(13,23),(9,26)] if p.hi else
            [(13,-94),(20,-57),(16,16),(11,26)],X,n=(46,21,8),crease=69)
    core.transform(lambda x,y,z:(x,max(.5,y),1.12*z))
    p.slab("Rubber.Case",(-49,2,0),(83,4,20),9)
    p.d(black,(22,18,0),14,16,X,n=(29,13,6))
    p.r(grip,(-98,18,0),14,7,10,Y,n=(29,14,6))
    for s in SIGNS:
        path=[(18,18,8*s),(39,18,9*s),(35,12,34*s),(76,13,33*s)]
        p.curve(black,path,(8,6),n=(13,7,4),k=(23,12,4))
        if p.hi:
            p.d(steel,(72,14,35*s),5,14,Z,n=(13,7,4))
            p.d("Alloy.Tin",(72,14,42*s),3,4,Z,n=6)
        if p.near:
            for i in range(8):
                x=-52+6*i
                r=19-abs(48+x)*.056
                p.rod("Rubber.Fretted",(x,26,r*.966*s),(x+1,13,r*1.03*s),1.71,n=9)
    def dip(u,v):
        return 65+14*u,14+2.71*sin(pi*u)-.82*sin(pi*v),64*(v-.5)
    if p.hi:pierced(p,steel,dip,23,10,[(3,6,2,20)],1.3,"Alloy.Blackened")
    else:p.skin(steel,dip,3,3,1.6)
    p.curve("Alloy.Hot",[(73,14,31),(73,14,47),(62,15,45),(61,14,32)],
            2.31,n=(11,6,3),k=(15,9,3))
    ribbon(p,[(69,15,6),(76,35,4),(108,28,-2),(112,9,-7),
           (122,2,-21),(95,21,-51),(84,11,-35),(73,1,-19),(88,11,-12),(92,10,-19)],
           (9.8,4.8),1.12,"Skin.Russet",Z,.15,edge="Organic.Pale",k=(20,10,4),cols=(6,3,2))
    if p.near:
        p.t("Alloy.Blackened",(21,18,0),13.8,1.4,X,n=35,m=7)
        p.t("Alloy.Tin",(-7,18,0),16,1,X,n=34,m=7)
        p.d("Alloy.Foxed",(-34,34,0),8.1,5,Y,n=21)
        p.d("Paint.Claret",(-34,36,0),6,3,Y,n=19)
        for x in (-88,-85):
            p.d("Rubber.Fretted",(x,18,0),17.6,4,X,n=26)

def p_ea84d316(p):  # Shallow composing tray, reversed metal sorts and removable wooden furniture
    p.hero=(20,51)
    p.focus((-27,42,22),161,-17,59)
    wood="Timber.Nut"
    sorts="Alloy.Pitted"
    p.slab("Timber.Oak",(0,8,0),(321,16,193),5,1.9)
    p.slab("Hide.Raw",(0,15,0),(302,5,172),3)
    for s in SIGNS:
        p.b(wood,(0,24,s*89),(320,29,14),3)
        p.b("Timber.Oiled",(s*152,26,0),(16,28,173),3)
        p.b("Timber.Handle",(0,24,s*30),(291,21,9),2)
        if p.hi:
            p.b("Alloy.Foxed",(s*148,24,95),(25,28,4),1.5)
            p.screw((s*148,27,97),4.2,Z,"Alloy.Tin")
    for j,text in enumerate(("MNOPRSTUV","ACITEVLEH","3697AZ")):
        z=(j-1)*54
        for i,ch in enumerate(text):
            x=-121+30*i
            y=36.5+1.23*sin(j*3+i*4.9)
            if p.far:
                if i==0:p.slab(sorts,(x+15*(len(text)-1),30,z),(len(text)*30-3,30,41),1)
                continue
            with p.group((x,y,z),Y,angle=1.9*sin(i*4+j)):
                p.slab(sorts,(x,(y+15)/2,z),(28,y-15,41),2,1,steps=(2,1,0))
                p.slab("Alloy.Hot",(x,y+2,z),(26,6,39),1,steps=(1,1,0))
                if p.near:
                    with p.group((x,y+5,z),scale=(-1,1,1)):
                        imprint(p,(x,y+5.6,z),ch,26.5,"Alloy.File",Y,180,.21)
    p.slab("Timber.Handle",(98,27,56),(69,21,41),4)
    if p.hi:
        p.b("Alloy.Tempered",(0,24,96),(87,23,5),4)
        imprint(p,(0,24,98.5),"96 PT",13,"Paper.Tide",Z,0)
        p.bolts(0,24,98.5,74,12,2.6,"Alloy.Zinc")
        if p.near:
            rubs(p,(14,38.5,89),(99,7),"Timber.Scrape",Y,0,7)
            rubs(p,(91,37.5,53),(57,9),"Pigment.Print",Y,8,9)
            for j in range(3):
                p.slab("Alloy.Blackened",(132+j*3.4,30,54),(2.3,28,42),.7)

def p_a7858bf3(p):  # Workshop table lamp with spun metal collars, hand-pulled switch and opal dome
    p.hero=(24,18)
    p.focus((14,216,33),256,-29,10)
    nickel="Alloy.OldNickel"
    dome="Glass.Opal"
    p.l("Alloy.Blackened",O,[(76,0),(85,0),(89,4),(89,13),(86,17),(64,21),(46,23),(31,26)]
            if p.hi else [(85,0),(89,16),(31,26)],n=(52,24,9))
    p.d(nickel,(0,21,0),73,6,n=(51,21,8))
    p.l(nickel,O,[(36,22),(37,29),(31,33),(24,36),(22,47),(18,48)]
        if p.hi else [(37,21),(19,45)],n=(32,15,6))
    p.d("Glass.Silvered",(0,131,0),17,194,n=(34,13,6))
    p.l("Alloy.Tin",O,[(20,213),(28,219),(32,226),(35,261),(49,277),(57,279)]
         if p.hi else [(20,211),(54,279)],n=(35,16,7))
    p.d("Resin.Smoke",(0,253,0),48,17,n=(31,13,6))
    n=p.q(15,8,3)
    profile=[(127*sin(i*pi*.5/n),251+129*cos(i*pi*.5/n)) for i in range(n+1)]
    profile.extend([(126.5,248),(123.7,245),(120.7,248)] if p.hi else [(117,246)])
    profile.extend([(119*sin(i*pi*.5/n),251+121*cos(i*pi*.5/n)) for i in range(n,-1,-1)])
    shade=p.l(dome,O,profile,n=(59,30,10),crease=58)
    mottled(shade,lambda x,y,z:.075+.23*max(0,(313-y)/71)+.045*cos(x*.07),(.67,.51,.37))
    p.curve("Rubber.Backing",[(31,9,-59),(79,7,-107),(141,5,-81),(176,5,-28)],
           4.2,n=(11,6,3),k=(26,12,5))
    if p.far:p.b(nickel,(0,251,0),(249,9,12),3)
    with p.group((176,7,-28),Y,27):
        p.b("Resin.Smoke",(176,11,-15),(34,22,41),8)
        for s in SIGNS:p.d("Metal.Stained",(176+s*9.5,11,12),2.7,21,Z,n=(12,6,3))
    if p.hi:
        p.t(nickel,(0,250,0),126,3.6,n=(56,26,6),m=(8,4,3))
        p.t("Oxide.Wash",(0,16,0),85,2.5,n=(51,22,5),m=(7,4,3))
        for j in range(3):
            with p.group(O,Y,j*120+5):
                p.rod("Alloy.Pipe",(0,254,29),(0,249,123),5,n=(12,6,4))
                p.b("Alloy.Hot",(0,250,124),(21,17,16),6)
        p.d("Resin.Polish",(33,234,15),12,27,X,n=(17,9,5))
        p.rod("Cloth.Strap",(42,232,15),(44,145,17),1.54,n=(7,4,3))
        p.s(nickel,(44,142,17),(10,12,10),n=(16,9,5),m=(9,4,3))
        if p.near:
            p.s("Glass.Milk",(0,311,0),(42,48,42),n=21,m=12)
            p.d("Steel.Worn",(0,226,0),27,21,n=27)
            for i in range(9):
                x,z=radial(i,9,33.9)
                p.d("Alloy.Blackened",(x,237,z),3.2,9,unit((x,0,z)),n=7)
            p.t("Alloy.Patina",(0,49,0),18,2.1,n=30,m=6)
            p.d("Rubber.Charcoal",(173,11,-31),9,22,unit((.6,0,1)),n=11)
            rubs(p,(-21,24,46),(42,7),"Alloy.File",Y,6,5)

def p_54763bf2(p):  # Instant camera with an open flash, textured bellows and a print just leaving the rollers
    p.hero=(-27,26)
    p.focus((-12,94,29),141,34,23)
    shell="Resin.Smoke"
    enamel="Paint.SageMilk"
    satin="Alloy.OldNickel"
    p.slab("Rubber.Case",(0,6,-2),(155,12,147),12)
    p.b(shell,(0,29,0),(163,46,151),13,4,steps=(6,3,1))
    p.b("Alloy.Blackened",(0,23,74),(125,13,8),5)
    p.b(satin,(0,33,77),(138,9,5),3)
    p.hull(enamel,[(42,158,139,13,0,0),(51,161,136,14,0,-3),(65,156,108,13,0,-16),
            (112,151,74,12,0,-33),(125,143,68,12,0,-33)] if p.hi else
            [(43,162,142,20),(125,146,67,12,0,-32)],steps=(6,3,1))
    p.b("Hide.Black",(0,91,6),(141,69,31),10)
    p.d("Alloy.Pitted",(-6,86,23),37,18,Z,n=(34,15,6))
    lens(p,(-6,86,31),32,37,Z,shell,"Optics.Violet","Alloy.Tin")
    p.b(shell,(0,130,-44),(133,24,41),8)
    p.b("Alloy.Blackened",(-39,146,-37),(50,48,45),5)
    p.b("Glass.Mirror",(-39,149,-14),(43,32,7),3)
    p.b(shell,(43,139,-35),(43,28,67),5)
    p.b("Optics.Blue",(43,141,-2),(31,19,6),4)
    p.d("Paint.Claret",(54,92,24),12,12,Z,n=(21,9,4))
    with p.group((0,21,74),X,8):
        p.slab("Paper.Ivory",(0,21,103),(100,2.3,79),3)
        p.slab("Glass.Smoke",(0,22.1,102),(89,.86,59),2.5)
    if p.hi:
        p.d("Alloy.Zinc",(-54,93,23),16,11,Z,n=(21,9,4))
        p.d("Optics.Iris",(-54,93,29),12,6,Z,n=(19,9,4))
        p.d("Alloy.Blackened",(52,62,22),8,13,Z,n=(14,6,4))
        p.b("Alloy.File",(6,129,5),(22,11,14),3)
        p.b("Hide.Porter",(0,87,-70),(122,61,9),8)
        p.b("Alloy.Hot",(0,42,-76),(107,8,5),4)
        p.b("Rubber.Soot",(43,141,-68),(39,26,8),6)
        p.b("Optics.Iris",(43,141,-73),(26,16,4),4)
        p.d("Alloy.File",(-61,46,-11),9,11,n=(16,7,4))
        if p.near:
            p.l("Crystal.Pressed",(-6,86,60),[(21,0),(24,1.2),(20,2.46),(12,3.54),(5,3.81)],Z,n=31)
            for i in range(9):
                p.b("Crystal.Pressed",(-39,135+i*3.4,-10),(39,3.1,3),1,steps=(2,1,0))
            p.bolts(0,87,-74,96,42,3.8,satin,BACK)
            for s in SIGNS:
                p.d("Alloy.Hot",(s*75,93,-31),8,14,X,n=13)
                p.t("Alloy.File",(s*82,92,-30),9,2,X,n=18,m=5)
            p.d("Alloy.Tempered",(0,1,-5),19,2.3,n=19)
            p.d("Alloy.Blackened",(0,.07,-5),7,.68,n=12)
            for x,z in corners(62,57):
                p.d("Rubber.Backing",(x,.2,z),6,3,n=11)
            rubs(p,(16,33,79.5),(56,6),"Oxide.Wash",Z,-2,7)

def p_4b3746cb(p):  # Bench plane, blued iron sole with an open mouth, chipped tote and curled shaving
    p.hero=(-32,23)
    p.focus((-14,58,18),175,31,26)
    iron="Alloy.Blackened"
    chrome="Alloy.File"
    rosewood="Timber.Violin"
    p.slab("Steel.Worn",(-79,8,0),(144,16,73),9,2,steps=(6,3,1))
    p.slab("Steel.Worn",(72,8,0),(144,16,73),9,2,steps=(6,3,1))
    for s in SIGNS:
        z=32*s
        outline=[(-139,9),(-125,23),(-69,27),(-37,42),(-18,57),(22,53),(51,39),
            (83,27),(131,21),(138,9),(106,8),(2,7),(-113,8)]
        if p.hi:cutout(p,outline,iron,z,8.1,.018,steps=(4,2,1),binding="Steel.Blue")
        else:p.b(iron,(0,17,z),(274,23,8),4)
    p.b("Alloy.Tempered",(34,41,0),(94,22,51),5,roll=42)
    p.b("Metal.Satin",(35,46,0),(118,8,42),2.8,roll=44)
    p.b("Steel.Worn",(18,52,0),(77,14,46),4,roll=44)
    knop=p.l(rosewood,(-105,14,0),[(23,0),(26,3),(25,8),(18,13),(12,25),(13,33),
           (23,41),(28,49),(28,56),(25,62),(18,68),(9,70)]
           if p.hi else [(24,0),(14,27),(28,50),(16,69)],n=(42,17,7),crease=72)
    p.slab("Timber.Nut",(98,24,0),(85,26,42),14)
    mottled(knop,lambda x,y,z:.15+.44*max(0,(y-48)/34),(.46,.29,.18))
    tote=cutout(p,[(64,26),(86,44),(83,77),(66,97),(81,113),(105,123),(137,127),
          (140,117),(118,96),(123,70),(133,38),(113,24)],rosewood,0,33,.12,
          steps=(6,3,1),binding="Timber.Handle")
    mottled(tote,lambda x,y,z:.22+.52*max(0,(y-27)/98)+.092*sin(y*.082),(.33,.25,.17))
    if p.far:
        ribbon(p,[(-13,14,-3),(-118,106,-4),(-9,106,29),(-26,69,55)],
             21,2.1,"Timber.Spruce",Z,.2,k=(6,5,6),cols=(6,3,2))
    if p.hi:
        p.rod("Alloy.OldNickel",(98,30,0),(111,113,0),6,n=(13,8,5))
        p.d(chrome,(-105,84,0),8,4,n=(14,7,4))
        p.t("Alloy.Tempered",(-105,24,0),19,3,n=(26,11,5),m=(6,4,3))
        with p.group((18,52,0),Z,44):
            p.d("Alloy.Gilt",(18,63,0),13,16,n=(19,8,5))
            p.b("Steel.Rust",(18,71,0),(15,1.1,3),.5,axis=Z)
        p.d("Alloy.Patina",(57,47,0),18,21,Z,n=(23,11,4))
        p.rod(chrome,(54,24,0),(54,43,0),9,n=(14,7,4))
        ribbon(p,[(-12,14,-3),(-61,34,-4),(-69,88,8),(-33,99,15),
             (3,110,22),(9,65,31),(-16,59,39),(-41,53,47),(-51,96,51),(-22,88,52)],
             (24,18),1.63,"Timber.Spruce",Z,.29,edge="Timber.Husk",k=(16,7,4),cols=(5,3,2))
        if p.near:
            p.screw((109,122,0),6,Y,chrome)
            for x in (-125,-81,45,109):
                p.screw((x,18,36),4.2,Z,"Alloy.OldNickel")
            p.r("Alloy.OldNickel",(-105,83,0),12,7,2.5,n=28)
            p.d("Steel.Blue",(103,41,0),7,37,Z,n=17)
            p.d("Alloy.Tin",(103,41,18),5.8,3,Z,n=15)
            p.screw((103,41,19.5),4.1,Z,"Alloy.Blackened")
            p.b("Alloy.Patina",(-97,21,36),(58,7,4),2)
            rubs(p,(-72,10,36.5),(97,7),"Alloy.Hot",Z,1,8)
            flutes(p,(57,47,0),18,17,17,Z,"Alloy.Tempered",.083)

def p_09edc24f(p):  # Cantilever desk in cold-bent steel tubing and walnut veneer, with a shallow pencil drawer
    p.hero=(31,21)
    p.focus((-367,654,-121),688,-44,7)
    chrome="Metal.Satin"
    timber="Timber.Nut"
    lacquer="Paint.Midnight"
    p.slab(timber,(0,734,0),(1294,37,634),29,5.1,steps=(10,4,1))
    p.slab("Timber.Ply",(0,715,0),(1276,13,621),24)
    for s in SIGNS:
        x=s*548
        path=[(x,27,245),(x,27,105),(x,27,-89),(x,27,-158),
             (x,27,-219),(x,62,-259),(x,131,-259),
             (x,276,-259),(x,438,-259),(x,596,-259),
             (x,664,-259),(x,691,-220),(x,691,-135),
             (x,691,31),(x,691,94),(x,691,252)]
        p.curve(chrome,path,22,n=(18,10,4),k=(11,7,2))
        p.d("Rubber.Case",(x,27,244),24,34,Z,n=(19,9,4))
        for z in (-134,173):
            p.slab("Rubber.Backing",(x,8,z),(62,16,93),14,steps=(3,1,0))
            if p.hi:
                p.slab("Alloy.Hot",(x,707,z),(87,17,67),9)
                p.bolts(x,698,z,65,41,5,"Alloy.Tin",(0,-1,0))
    p.d(chrome,(0,569,-259),17,1109,X,n=(20,9,5))
    p.b(lacquer,(-268,661,69),(458,99,412),12,4,steps=(7,3,1))
    p.b("Timber.Oiled",(-268,663,282),(446,82,26),7,2)
    p.b("Alloy.Pipe",(-268,663,311),(147,17,19),7)
    for s in SIGNS:
        p.d("Alloy.OldNickel",(-268+s*56,663,297),11,39,Z,n=(16,8,4))
        if p.hi:
            p.d("Steel.Blue",(s*549,569,-259),25,66,n=(19,9,5))
            p.screw((s*548,569,-235),8,Z,"Alloy.Tin")
    if p.hi:
        p.t("Oxide.Wash",(452,752.3,-98),48,1.36,n=(48,22,5),m=(7,4,3))
        p.b("Timber.Ash",(0,710,-298),(1030,35,18),6)
        if p.near:
            rubs(p,(-183,752.5,209),(244,31),"Timber.Scrape",Y,7,9)
            rubs(p,(-298,646,295),(174,18),"Timber.Plank",Z,-2,6)
            p.t("Timber.Incision",(447,752.2,-104),47,.88,n=51,m=7)
            p.d("Alloy.File",(-421,662,297),15,9,Z,n=18)
            p.b("Resin.Smoke",(-421,662,302),(3,16,2),1)


def p_3fc4982a(p):  # Full-size chair mock-up folded from kraft board, exposed fluting on the seat lip
    p.hero=(31,23)
    p.focus((132,424,184),371,18,7)
    kraft="Paper.Kraft"
    ribs="Timber.Husk"
    fold="Paper.Tide"
    # Die-cut cheek panels carry the seat, each return laps onto a separate stretcher.
    shape=[(-207,0),(186,0),(212,26),(193,391),(165,423),(-155,423),
           (-204,398),(-229,81)]
    for s in SIGNS:
        foot=p.cut(kraft,[(-z,y) for z,y in shape],34,192*s,axis=X)
        mottled(foot,lambda x,y,z:.53*max(0,(91-y)/91)+.21*max(0,(z-97)/180),(.37,.29,.22))
        if p.hi:
            p.b(ribs,(175*s,215,162),(39,398,44),6,roll=s*3)
            p.b("Paper.Cut",(205*s,72,0),(234,29,14),3,axis=X,roll=7*s)
            p.b("Paper.Cut",(205*s,339,0),(235,28,14),3,axis=X,roll=-7*s)
    p.b("Paper.Aged",(0,218,-188),(389,393,27),5)
    p.b(kraft,(0,361,172),(382,106,22),6)
    with p.group((0,410,-181),X,-12):
        if p.hi:
            pierced(p,kraft,lambda u,v:(432*(u-.5),383+432*v,-181),
                21,15,[(5,9,15,17)],30,ribs)
        else:
            p.b(kraft,(0,599,-181),(432,432,29),29,4,steps=(7,3,1))
        if p.hi:
            p.b("Paper.Cut",(0,791,-166),(411,18,4),5)
            for s in SIGNS:
                p.b("Paper.Tide",(187*s,477,-184),(43,117,35),3,roll=4*s)
    p.slab("Paper.Aged",(0,413,11),(446,6,438),9)
    p.slab(kraft,(0,424,0),(439,19,393),8)
    p.slab("Paper.Aged",(0,434,11),(447,7,438),9)
    if p.hi:
        def flute(u,v):
            return (431*(u-.5),423.1+7.83*sin(TAU*21*u),183+45*v)
        p.skin(ribs,flute,(4,2,2),(154,85,5),1.91,edge="Timber.Scrape")
        for s in SIGNS:
            p.slab(fold,(s*182,437.7,-7),(33,2.1,349),2)
            if p.near:
                p.b("Paper.Cut",(s*149,357,183),(55,91,2),4,roll=s*6)
        if p.near:
            bent_stamp(p,(-119,437.6,135),"04",44,"Pigment.Print",Y,180,.073)
            rubs(p,(-51,437.5,39),(177,55),"Pigment.Dry",Y,-16,6)
            p.b("Paper.Tide",(25,345,184),(135,50,6),2.6,roll=-1)
            imprint(p,(25,345,187),"FOLD",22,"Pigment.Print",Z,0)
            rubs(p,(-91,348,-201.5),(132,31),"Timber.Scrape",BACK,8,6)


def p_24f0e796(p):  # Open-pit mine study. A road descends across seven benches into the sump
    p.hero=(-28,43)
    p.focus((35,107,147),352,31,41)
    base="Stone.Shale"
    clay="Earth.Alluvium"
    haul="Stone.Waterline"
    n=p.q(84,43,12)
    rings=[]
    bands={}
    def relief(a):
        return 1+.078*sin(3*a+.4)+.093*cos(5*a+1.41)+.033*sin(9*a+.56)
    def sample(a,r,h,grade=0):
        f=relief(a)+.014*sin(19*a+.03*r)
        dy=.033*h*(sin(7*a+.21*r)+sin(15*a))
        if grade:
            start=grade*.73-1.81
            dy+=max(0,cos(a-start))**28*10.3*sin(2.43*a-2.43*start+1.62)
        return (r*f*sin(a)+.086*(r-51),h+dy,.865*r*f*cos(a))
    def shelf(r,h,mat,grade=0):
        rings.append([sample(TAU*i/n,r,h,grade) for i in range(n)])
        bands[len(rings)-2]=mat
    shelf(264,0,base)
    if p.hi:
        for r,h,m in [(277,6,base),(283,21,base),(282,28,"Stone.Ash"),(281,56,base),
             (285,61,clay),(283,97,"Stone.Tuff"),(282,108,clay),(279,128,"Stone.Tuff"),
             (278,135,"Earth.Humus")]:
            if p.mid and h in (6,28,61,108):continue
            shelf(r,h,m)
        shelf(245,138,clay)
        for i in range(7):
            r,h=245-i*28,138-i*15
            if p.near:shelf(r-3,h-3,"Stone.Chalk" if i in (1,4) else "Stone.Tuff",i+1)
            shelf(r-9,h-14,base if i in (1,2,6) else clay,i+1)
            if p.near:shelf(r-11,h-16,"Stone.Tuff",i+1)
            shelf(r-28,h-15,haul if i%3 else "Stone.Ash",i+1)
        shelf(40,26,base)
    else:
        shelf(282,86,base)
        shelf(276,139,clay)
        for i in range(4):
            shelf(232-i*53,137-i*26,haul)
            shelf(215-i*53,111-i*26,base)
    pit=star_caps(p.loft(base,rings,bands=bands,crease=41))
    mottled(pit,lambda x,y,z:.27+.15*sin(x*.037+z*.015)+.16*cos(.08*y-.042*z),(.51,.37,.29))
    with p.group(scale=(1.15,1,.88)):
        p.d("Glass.Tinted",(0,27,0),48,9,n=(47,19,9))
    if p.near:
        for _ in range(18):
            i=p.rng.randrange(n)
            x,y,z=mix(rings[9][i],rings[10][i],p.rng.uniform(.19,.84))
            r=p.rng.uniform(3,9)
            p.s("Earth.Humus",(x,y,z),(r,r*.78,r*.93),n=8,m=4,warp=.05)
        x,y,z=sample(.24,199,108)
        with p.group((x,y,z),Y,.24*180/pi):
            p.b("Paint.Ochre",(x,y+6,z),(23,9,12),2)
            p.b("Paint.Oxide",(x+8,y+9,z),(8,10,13),1)
            p.b("Glass.Smoke",(x+8,y+10,z),(9,4,13.8),1)
            p.b("Alloy.Tempered",(x-5,y+11,z),(17,5,14),1)
            for s in SIGNS:
                p.d("Rubber.Soot",(x+7*s,y+3,z),4.31,15,Z,n=9)

def p_0d54331c(p):  # Three by two raft module, corner locking pins and a saffron textile pulled over the floats
    p.hero=(27,20)
    p.focus((-397,303,316),828,-33,23)
    polyethylene="Resin.Float"
    dark="Rubber.Case"
    for j in range(6):
        x,z=(j%3-1)*500,250*(-1 if j<3 else 1)
        p.hull(polyethylene,[(0,427,424,64,x,z),(26,469,472,52,x,z),(63,477,477,44,x,z),
            (308,477,477,43,x,z),(351,458,457,48,x,z),(377,427,425,63,x,z)]
            if p.near else [(0,444,444,51,x,z),(297,477,477,45,x,z),(374,433,433,41,x,z)]
            if p.mid else [(0,467,468,0,x,z),(374,467,468,0,x,z)],steps=(4,2,0))
        if p.hi:
            p.slab("Resin.Urethane",(x,197,z),(481,14,481),52,steps=(2,1,0))
            p.d("Alloy.Pitted",(x,3,z),81,26,n=(13,9,4))
            p.d("Resin.Smoke",(x,-6,z),61,15,n=(11,7,4))
            if p.near:
                p.slab(polyethylene,(x,91,z),(483,46,485),49,steps=(2,1,0))
                p.b("Alloy.Zinc",(x,229,z*1.94),(54,34,18),6)
    for x in (-250,250):
        p.d(dark,(x,192,0),101,141,n=(19,10,5))
        if p.hi:
            for s in SIGNS:
                p.d("Alloy.Hot",(x,191,s*448),77,82,n=(18,8,4))
                p.d("Resin.Polish",(x,228,s*448),51,35,n=(16,7,4))
                p.d("Alloy.Foxed",(x,251,s*448),29,21,n=6)
    if p.far:
        for s in SIGNS:p.d("Alloy.Hot",(250*s,189,s*450),77,83,n=6)
    profile=[(-748,212),(-758,276),(-745,343),(-713,372),(-681,383),(-513,386),(-273,378),
             (-249,375),(-161,380),(33,384),(217,381),(252,374),(397,383),(561,386),
             (666,379),(721,372),(746,342),(756,308),(753,212),(768,146)]
    if p.far:profile=profile[::3]+[profile[-1]]
    def cloth(u,v):
        x,h=profile[round(u*(len(profile)-1))]
        z=(v-.5)*955+11*cos(.01*x)
        fall=min(1,max(0,(abs(x)-650)/91))
        fold=11*sin(.026*z+.004*x)+8*cos(.05*z+.001*h)+10*sin(.017*z-.004*x)
        bend=fold*fall*.15
        y=h+11+.19*fold+fall*fold*.53+3.1*sin(.019*x+.04*z)
        if abs(x)<730:y=max(383.2,y)
        return x+bend,y,z+6.6*sin(h*.017)
    rows=p.q(30,14,5)
    clothpanel=p.skin("Cloth.Saffron",cloth,rows,len(profile),10,edge="Cloth.Straw")
    mottled(clothpanel,lambda x,y,z:.16+.44*max(0,(397-y)/220)+.18*cos(z*.017+x*.003),
            (.61,.33,.13))
    if p.hi:
        for s in SIGNS:
            p.wire("Cloth.Saffron",[cloth(i/(len(profile)-1),(s+1)/2) for i in range(len(profile))],
                   8,n=(8,4,3))
            if p.near:
                for x in (-466,466):
                    p.curve("Cloth.Jute",[(x,380,468*s),(x,308,531*s),
                            (x*.74,285,533*s),(252*(1 if x>0 else -1),216,456*s)],12,n=8,k=15)

def p_5a3bfbbc(p):  # Workshop maquette at 1 to 50, open teaching bay and roof slid back over the store
    p.hero=(31,35)
    p.focus((50,65,23),259,-24,40)
    board="Paper.Fuzz"
    grey="Timber.Incision"
    window="Glass.Tinted"
    orange="Paint.Oxide"
    p.slab("Timber.Ash",(0,8,0),(464,16,319),5,2)
    p.slab("Timber.Ply",(0,18,0),(449,6,310),3)
    p.slab("Stone.Lime",(0,24,-8),(394,10,240),3)
    def card(c,d,mat=board):
        return p.b(mat,c,d,.8,.25,steps=(1,0,0))
    card((0,82,-124),(390,110,8))
    card((-191,82,-11),(8,110,227))
    card((-92,82,104),(201,110,9))
    card((-48,82,-67),(7,110,109))
    card((-48,82,76),(7,110,58))
    card((107,40,103),(171,25,7))
    card((191,41,-6),(8,27,225))
    card((191,129,-6),(8,15,225))
    card((98,129,103),(193,15.8,7.5))
    card((-98,141,-17),(211,11,249),"Stone.Gypsum")
    card((-102,150,-18),(184,8,225),grey)
    card((-137,73,109),(37,91,6),orange)
    card((190,87,-5),(2,73,226),window)
    card((107,86,104),(170,71,2),window)
    card((-9,83,-37),(8,108,13))
    if p.hi:
        for i in range(6):card((191,86,103-i*44),(6,77,5.1),grey)
        for i in range(4):card((22+i*46,86,105),(5.1,77,6),grey)
        for h in (45,122):
            card((191,h,-8),(11,3,227),grey)
            card((106,h,104),(174,3,9),grey)
        for i in range(5):
            card((-130,21.5+.87*i,134-5*i),(63,2.4+1.9*i,8),"Timber.Maple")
        card((-62,102,110),(72,39,3),grey)
        for i in range(3):card((-81+21*i,102,112),(17.3,31,2),window)
        for x in (33,116):
            card((x,58,-24),(53,6,116),"Timber.Oiled")
            for dx in (-19,19):card((x+dx,43,-24),(6,31,105),grey)
            for z in (-54,16):
                card((x-25,40,z),(20,24,19),orange)
                card((x+26,40,z),(17,24,20),"Timber.Nut")
        for j in range(5):card((-48,97,-98+j*17),(10,55,6),grey)
        if p.near:
            for i in range(4):
                card((36+i*41,71,-110),(36,86,19),"Timber.Oak")
                for h in (48,66,84,102):card((36+i*41,h,-99),(29,11,6),grey)
            for j in range(3):card((30+j*4,61.5,-62+j*36),(20,1.63,28),"Paper.Tide")
            p.d("Alloy.Zinc",(-126,78,114),3.2,4,Z,n=10)
            p.slab("Paper.Cut",(122,22,134),(146,3,33),1)
            bent_stamp(p,(123,23.5,133),"1:50",18,"Pigment.Print")
            rubs(p,(11,21,121),(77,6),"Pigment.Dry",Y,7,6)

def p_e52e8673(p):  # Bookbinder's shears with asymmetric bows, a serviceable pivot and paper caught in the cut
    p.hero=(21,49)
    p.focus((-21,11,-2),164,24,48)
    metal="Alloy.Tempered"
    japan="Enamel.Carbon"
    for s in SIGNS:
        large=s>0
        x=-79 if large else -68
        z=24*s
        c=(x,9,z)
        with p.group(c,Y,-10*s,scale=(1.81 if large else 1.15,1,1)):
            bow=p.l(japan,c,[(20,-7.9),(23.4,-7.1),(25,-4),(25.8,0),(25,3.6),
                  (23,6.7),(19,7.2),(16,6.1),(15.7,3),(15.61,-4),(17,-7)] if p.hi else
                  [(24,-7),(25,6),(15,6),(15,-7)],loop=True,n=(45,22,8),crease=68)
            mottled(bow,lambda a,b,d:.27*max(0,1-b/17)+.18*cos(.18*a+.08*d),(.52,.39,.32))
            if p.near:
                p.t("Metal.Stained",(x,14,z),17.9,1.92,Y,n=36,m=7)
                p.r("Resin.Smoke",(x,9,z),16.3,14.21,9.7,n=41)
        h=10.21+2.83*s
        p.curve(japan,[(x+17,9,z+3*s),(-25,8,z+13*s),(-35,10,z-17*s),(-3,h,0)],
               (6.83,5.64),n=(14,7,4),k=(21,9,4))
        points=[(-19,6,2.7,s*4),(-11,9,2.5,s*2),(3,11,2.36,0),
             (18,10.4,2.26,-1*s),(66,6.1,1.86,-11*s),(105,3.7,1.36,-18*s),
             (126,1.7,.93,-22*s),(131,.59,.6,-23*s)]
        with p.group((0,h,0),X,180 if s>0 else 0):
            blade(p,0,h,0,[(u,w,b,d*(-1 if s>0 else 1)) for u,w,b,d in points],
                  metal,"Alloy.File",.49)
    p.d("Alloy.OldNickel",(0,9,0),10,15,n=(27,14,6))
    p.d("Alloy.Foxed",(0,16,0),8.5,6,n=(23,12,5))
    p.b("Steel.Blue",(0,19,0),(12,1.1,2.1),.8,roll=7)
    p.slab("Paper.Return",(63,1.66,10),(113,3.32,71),3)
    with p.group((46,3,11),Y,9):
        p.slab("Paper.Tide",(56,3.75,12),(95,1.7,63),2)
        if p.hi:
            p.slab("Paper.Aged",(61,5.1,14),(86,1.4,58),2)
            p.slab("Paper.Fuzz",(93,6,34),(22,1,21),1)
    if p.hi:
        p.r("Alloy.Hot",(0,17,0),9.65,7.3,2.4,n=(25,12,5))
        p.d("Metal.Stained",(0,1.4,0),7,1.9,n=(16,7,4))
        if p.near:
            p.b("Resin.Smoke",(-57,8,3),(7,6,9),2)
            p.d("Alloy.Pitted",(-41,11,20),4.4,8,n=11)
            rubs(p,(59,3.31,42),(48,5),"Pigment.Print",Y,3,4)
            ribbon(p,[(31,5.36,-4),(47,26,-1),(73,8,11),(103,14,8)],
                  (7,4),.78,"Paper.Fuzz",Z,.58,k=(21,8,4))


def p_c4665e79(p):  # Reused spray stencil. Original umbrella and rainfall, cut through stained stock
    p.hero=(18,53)
    p.focus((10,7,-42),235,-21,56)
    paper="Paper.Kraft"
    ink="Pigment.Print"
    points=[]
    pigment=[]
    cells=[]
    seen={}
    def node(x,z):
        key=(x,z)
        if key in seen:return seen[key]
        edge=max(0,(abs(x)-105)/31)
        lift=max(0,(-z-127)/56)
        y=2.3+.31*sin(.079*x+.057*z)+edge**2*(6.4+4*sin(.047*z))+lift**2*(2+7*cos(x*.017)**2)
        seen[key]=len(points)
        points.append((x,y,z))
        pigment.append((1,1,1))
        return seen[key]
    outlines=[]
    def band(z0,z1,fn):
        column=[]
        for x in xs:
            a,b=fn(x)
            if a!=b:outlines.extend(((x,a),(x,b)))
            if p.near and z0 in (-109,12):
                column.append((node(x,z0),node(x,a-min(17,(a-z0)*.57)),node(x,a),
                               node(x,b),node(x,b+min(18,(z1-b)*.54)),node(x,z1)))
            else:
                column.append((node(x,z0),node(x,a),node(x,b),node(x,z1)))
        for left,right in zip(column,column[1:]):
            for k in ((0,1,3,4) if len(left)==6 else (0,2)):
                a,b,c,d=left[k],right[k],right[k+1],left[k+1]
                cells.extend([(a,b,c),(a,c,d)])
    def canopy(x):
        if abs(x)>=108:return 3,3
        t=(x+108)/216
        h=97*sqrt(1-(x/108)**2)
        bottom=3-13.5*abs(sin(4*pi*t))**.94
        return 3-h,bottom
    def rain(x):
        d=min((x-a for a in (-99,-57,-15,27,69,111)),key=abs)
        z=-138+6*sin((x-d)*.068)
        f=sqrt(max(0,1-(d/10)**2))
        return z-29*f**2.1,z+13*f
    def stem(x):
        d=min(1,max(0,(8-abs(x))*.55))
        return 55-38*d,55+38*d
    def crook(x):
        t=(x+24)/32
        h=sqrt(max(0,1-t*t))
        return 99+19*h,99+35*h
    if p.far:
        xs=[-136,-108,-72,-31,-8,0,8,32,72,108,136]
        band(-185,12,canopy)
        band(12,185,stem)
    else:
        xs=sorted(set(range(-136,137,p.q(3,8,14)))|{-136,136,-108,108,-81,-54,-27,0,27,54,81,-8,8,-6,6,-56})
        band(-185,-109,rain)
        band(-109,12,canopy)
        band(12,96,stem)
        band(96,185,crook)
    for i,(x,y,z) in enumerate(points):
        d2=min((x-x0)**2+(z-z0)**2 for x0,z0 in outlines)
        density=1/(1+d2/117)
        k=1-.93*density+.031*cos(x*.59+z)*sin(z*.23)+.015*p.rng.random()
        pigment[i]=(k*.91,k*.93,k)
    card=p.put(sheet("stencil",paper,points,cells,2.3,colors=pigment,edge=ink,back="Paper.Tide"))
    card.transform(lambda x,y,z:(x,max(1.3,y),z))
    if p.hi:
        with top_print(p,card):
            for i in range(p.q(43,12,0)):
                x=p.rng.choice((-1,1))*p.rng.uniform(91,119)
                z=p.rng.uniform(17,148)
                r=p.rng.uniform(.91,4.7)
                p.d("Paint.Coal" if i%5 else "Paint.Garnet",(x,.03,z),r,.51,Y,n=(8,5,4),bevel=0)
            if p.near:
                bent_stamp(p,(-79,.11,153),"07",31,"Pigment.Dry",Y,180,.16)
        for s in SIGNS:
            c=(s*109,4,171)
            p.slab("Paper.Aged",c,(41,2,16),1.8,roll=s*11)
        p.d("Paint.Garnet",(97,18,84),18,31,n=(28,12,6))
        p.t("Alloy.Blackened",(97,32,84),16.2,2.3,n=(23,11,5),m=(7,4,3))
        if p.near:
            p.d("Paint.Claret",(97,34,84),14.2,1.6,n=24)
            flutes(p,(97,18,84),18,25,17,Y,"Paint.Claret",.061)
    else:
        p.d("Paint.Garnet",(97,18,84),18,33,n=6)
