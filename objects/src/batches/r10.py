"""Round ten. Exterior props, hand-finished materials and the three second-round follow-ups."""
from metalwork import *


def p_b125de17(p):
    p.hero=(27,14)
    p.focus((-572,889,192),1028,-24,17)
    # Static theatre prop. Three banks of colourful drums and loose external leads.
    p.slab(CAST,(0,61,0),(2230,122,621),44,14,steps=(3,2,0))
    p.b(COAL,(0,914,-64),(2045,1614,399),29,17,steps=(3,2,0))
    p.slab(OXIDE,(0,1729,-34),(2150,68,483),19,5,steps=1)
    palette=("Paint.Carmine","Paint.Midnight","Paint.English","Paint.Ochre","Enamel.Turquoise")
    for j in range(3):
        y=384+j*531
        p.b(ANTHRACITE,(0,y,128),(1724,445,63),0,0,steps=0)
        p.b(CAST,(0,y-236,172),(2100,45,85),0,0,steps=0)
        if p.far:
            for i in range(2):
                p.b(palette[j+i],(0,y+i*183-88,191),(1623,141,102),14,steps=0)
            continue
        for i in range(18):
            x=178*(i%9-4)
            Y0=y-95+190*(i//9)
            paint=palette[(i//9+j*2+int(i%3==0))%len(palette)]
            profile=[(68,152),(74,213),(68,226)] if p.near else [(68,151),(71,222)]
            wheel=p.l(paint,(x,Y0,0),profile,Z,n=(12,6,4),start=i*.097,
                      bands={1:WARM},crease=53)
            idx=palette.index(paint)
            stamp(wheel,"Print.Rotor",(x,Y0,0),146,146,area=((idx%3)/3,(idx//3)*.5,(idx%3+1)/3,(idx//3+1)*.5))
    for s in SIGNS:
        p.b(CAST,(s*1017,915,-53),(112,1629,431),18,6,steps=(2,0,0))
        p.b(ABS,(s*917,907,156),(104,1482,75),0,0,steps=0)
        if p.hi:
            for j in range(6):
                p.b(ANTHRACITE,(s*920,316+j*226,178),(89,123,78),0,0,steps=0)
                p.d(WARM,(s*922,316+j*226,221),24,39,Z,n=(7,5,3),bevel=0)
                if p.near:
                    p.b(PIT,(s*1022,340+j*226,163),(54,123,45),0,0,steps=0)
                    raised(p,(s*1021,361+j*226,187),13,Z,ALU,n=6)
            p.b(ANTHRACITE,(s*496,937,-266),(915,1358,28),17,steps=1)
            p.b(CAST,(s*493,863,-275),(63,1322,49),0,0,steps=0)
        for j in range(p.q(3,2,1)):
            pt=[(s*(665+j*63),1737,157),(s*1180,1930-j*13,235),
                 (s*(1184+38*j),1522,-121+j*52),(s*(1176-15*j),1172+j*34,64),
                 (s*(1140+19*j),743,198+j*23),(s*1309,394+134*j,374),(s*928,325+223*j,226)]
            p.curve("Enamel.Vermilion" if j!=2 else "Paint.Garnet",pt,16.6-j,
                    n=(6,4,3),k=(10,7,4))
    if p.near:
        for j in range(9):
            p.b(PIT,(0,431+j*121,-276),(1558,54,33),0,0,steps=0)
        rubs(p,(232,73,310.47),(251,41),WARM,Z,-2,8)


def p_d4989c29(p):
    p.hero=(31,22)
    p.focus((-192,226,117),563,-8,19)
    red="Earth.Regolith"
    ridge="Earth.Furrow"
    p.slab(OXIDE,(0,13,0),(1003,26,667),43,5,steps=(4,2,0))
    p.hull(ANTHRACITE,[(16,997,657,44),(108,1084,711,51),(127,1085,715,53)],steps=(5,2,0))
    p.slab(red,(0,118,0),(1043,42,678),51,5,steps=(6,3,0))
    if p.hi:
        p.border(WARM,(0,125,0),1085,714,54,12,Y,n=(7,4,3))
        for s in SIGNS:
            p.s(ridge,(0,134,149*s),(489,34,153),n=(21,10,4),m=(6,4,3),warp=.053)
        for j in range(6):
            x=-400+j*158
            z=[229,61,201,-173,96,186][j]
            y=148+8*sin(j*.75)
            spud=p.s("Skin.Russet",(x,y,z),(57+7*cos(2*j),41,49+5*sin(j)),warp=.077,
                      n=(13,7,5),m=(7,4,3))
            mottled(spud,lambda u,v,w:min(1,(y+33-v)/42),(.45,.22,.17))
        if p.near:
            for j in range(20):
                x=p.rng.uniform(-434,460)
                p.s(red if j%3 else ridge,(x,138,287-82*(j%2)),(21,17+j%8,16+j%12),
                    n=7,m=4,warp=.076)
    crops=[(-284,107,224),(-105,-142,302),(79,164,186),(294,-138,231),(-352,-163,138),(347,156,133)]
    for i,(x,z,h) in enumerate(crops[:p.q(6,6,4)]):
        foot=(x,132,z)
        head=(x+33*cos(2*i),153+h+(30 if p.far else 0),z+21*sin(i))
        main=[foot,(x-12,221,z+11),(x+8,127+h*.83,z-22),head]
        p.curve("Flora.Stalk",main,(10,4.3),n=(7,5,3),k=(9,5,2))
        for j in range(p.q(5,3,2)):
            a=2.4*j+1.77*i
            t=p.q(.31+.157*j,.51+.214*j,.5+.5*j)
            c=bezier(*main,t)
            v=(cos(a),.0,sin(a))
            side=(-sin(a),0,cos(a))
            reach=89-7*j+14*cos(3*i+j)
            tip=add(add(c,mul(v,reach)),(0,39,0))
            leaf="Leaf.Cress" if (i+j)%2==0 else "Flora.Leaf"
            if p.hi:
                p.rod("Flora.Stalk",c,tip,3.44,n=(5,4,3),bevel=0)
                root=tip
            else:root=c
            far=add(add(root,mul(v,116 if p.hi else 183)),(0,-13+4*j,0))
            blade_leaf(p,[root,add(add(root,mul(v,33)),(0,54,0)),add(far,(0,34,0)),far],
                 95+11*sin(a) if p.hi else 143,side=side,mat=leaf,vein=False,
                 grids=((6,3),(4,3),(3,2)),cup=.09)
            if p.near:
                for s in SIGNS:
                    start=mix(c,root,.56+.075*s)
                    l=add(mul(side,83*s),mul(v,52))
                    d=add(start,l)
                    blade_leaf(p,[start,add(start,(0,21,0)),add(d,(0,26,0)),d],
                       66,side=v,mat=leaf,vein=False,grids=((4,3),(3,3),(3,2)),cup=.073)


def p_537b72b3(p):
    p.hero=(22,24)
    p.focus((3,92,24),103,-19,31)
    metal="Nickel.Smoked"
    rust="Oxide.Crust"
    n=p.q(82,36,12)
    # The same oblique dents continue into the can wall, rolled seam and top.
    def dent(a):
        return sum(h*exp(-q*(1-cos(a-b))) for h,q,b in
                   [(6.71,79,-.49),(3.43,191,-.83),(4.17,96,.69),(1.94,90,.41),(3.23,67,2.3)])
    def hammered(k,i,a,r,y):
        d=dent(a)*max(0,(y-80)/31)**1.6 if r>24 else 0.
        return r-d*.66*min(1,r/37),y-d*min(1,(r/42)**4)
    profile=[(19,2.3),(37,2.2),(39,0),(43,0),(45,1.5),(45,4.3),(43.3,6),(43,13),
        (43,77),(43,93),(43.1,103),(45,105),(45.4,108),(44.1,110),(41,110),(39,107.3),
        (37,106.4),(34,106),(30,105.6),(21,105.6),(13,105.6)]
    if p.far:profile=[profile[j] for j in (2,3,6,8,10,12,14,17,20)]
    can=p.l(metal,O,profile,n=n,shape=hammered,bands={5:PIT,10:PIT,13:WARM,14:ANTHRACITE} if p.hi else None)
    star_caps(can)
    mottled(can,lambda x,y,z:.64*exp(-y/6)+.83*exp(-((y-103)/4)**2),(.66,.39,.19))
    wrap=p.l("Paper.Tide",O,[(42.55,8),(43.41,8),(43.41,79),(43.51,89),
             (43.64,99),(42.29,99)],n=n,start=-pi/2,loop=True,shape=hammered)
    for l,(u,v) in enumerate(((.999,.22),(.22,.11),(.11,.001)),1):
        for j,f in enumerate(wrap.faces[l*n:(l+1)*n]):
            a=j%(n//2)/(n//2)
            f.mat="Tin.Kiszone"
            f.uv=((a,u),(a+2/n,u),(a+2/n,v),(a,v))
    if p.hi:
        p.t(PIT,(0,105.69,0),22.5,.85,n=(51,20,6),m=(7,4,3))
        p.t(ALU,(0,105.77,0),16.1,.61,n=(44,20,6),m=(7,4,3))
        p.t(PIT,(0,2.2,0),34,.83,n=(48,18,7),m=(6,4,3))
        p.r("Oxide.Wash",(0,4.76,0),44.4,42.2,.82,n=(49,19,8),bevel=0)
        for i in range(n):
            a=TAU*i/n
            if dent(a)>2.2:
                can.faces[12*n+i].mat=EDGE if i%2 else rust
                can.faces[15*n+i].mat=PIT
        if p.near:
            rubs(p,(7,105.59,6),(17,2.03),PIT,Y,31,9)
            for j in range(8):
                a=j*.035+.4
                p.s(rust,(44.64*sin(a),3.4+.9*sin(j),44.64*cos(a)),(1.22,.73,1.19),n=7,m=4)
            for i in range(4):
                p.b("Paper.Fuzz",(43.5,36+13*i,0),(.51,9.9,.93),.18,roll=1,steps=1)


def p_d1b41cd7(p):
    p.hero=(32,32)
    p.focus((-87,287,149),522,-11,28)
    dark="Reed.Pitch"
    rust="Reed.Tar"
    warm="Reed.Shine"
    n=p.q(48,28,11)
    # A deep, tar-lined basket. The crown and heel roll out over the reeds.
    levels=[(0,308,158),(0,322,164),(18,347,178),(67,377,204),(145,399,223),
            (236,416,239),(298,414,237),(345,406,226),(368,388,216),
            (358,369,194),(306,379,202),(181,364,199),(46,315,149),(28,262,118)]
    if p.far:levels=[levels[k] for k in (0,3,6,8,9,12,13)]
    if p.far:
        levels[2]=(298,445,264)
        levels[3]=(382,428,249)
    def shell(a,y,w,d,e=0):
        return ((w+e)*cos(a),y+(y/360)**2*(12*cos(2*a)+4*sin(7*a)),(d+e)*sin(a))
    def ring(y,w,d,m):
        return [shell(TAU*i/m,y,w,d) for i in range(m)]
    p.loft(dark,[ring(y,w,d,n) for y,w,d in levels],crease=59)
    def rim(y):
        for (a,b,c),(d,e,f) in zip(levels,levels[1:]):
            if a<=y<d:return (b+(e-b)*(y-a)/(d-a),c+(f-c)*(y-a)/(d-a))
    if p.hi:
        for j in range(p.q(11,7,4)):
            y=24+(j+.4)*p.q(29,45,60)
            w,d=rim(y)
            k=p.q(40,25,12)
            nodes=[shell(i*TAU/k,y+3*sin(i+.63*j),w,d,6+5*cos(8*i*TAU/k+pi*j))
                   for i in range(k)]
            p.wire(warm if j in (2,6,9) else rust,nodes,16.56,
                   n=(5,3,3),closed=True)
        p.wire(rust,ring(359,392,215,n),21.38,n=(8,5,3),closed=True)
        if p.near:
            for i in range(16):
                a=TAU*i/16
                pts=[]
                for j in range(12):
                    y=22+j*29
                    w,d=rim(y)
                    pts.append(shell(a+.008*sin(2*j),y,w,d,14-7*cos(i*pi+j*pi)))
                p.wire(dark if i%3 else warm,pts,8.77,n=5)
    # Folded fabric sits inside the basket with one edge turned over.
    p.s("Cloth.Kapok",(0,135,0),(354,102,174),n=(21,14,6),m=(7,5,3),warp=.05)
    def cloth(u,v):
        return (598*(u-.5)+13*sin(8*v),277-172*(u-.5)**2+56*exp(-((u-.22)/.18)**2)+
              15*sin(19*u+3*v)+23*cos(10*v-3*u),255*(v-.5)+9*sin(4*u+9*v))
    p.skin("Cloth.Muslin",cloth,(9,6,3),(15,10,5),7.3,edge="Cloth.Flax")
    if p.hi:
        p.wire("Cloth.Flax",[cloth(i/22,1) for i in range(23)],4.45,n=(6,4,3))
        p.s("Cloth.Kapok",(287,249,-6),(72,66,143),n=(19,11,5),m=(9,6,3),warp=.074)


def p_02f465a7(p):
    p.hero=(21,15)
    p.focus((8,235,0),149,-13,32)
    iron="Alloy.Tempered"
    # The timber grip swells at its butt and is held in the oval eye by a recessed wedge.
    levels=[(0,0,0,16.1,11.3),(4,0,0,16.7,11.8),(18,-.7,0,15.8,11.6),
            (55,1,0,14.8,11.1),(111,1.1,0,13.73,10.8),(162,0,0,11.86,9.66),
            (192,-.5,0,10.8,8.3),(218,0,0,11.8,8.5),(246,0,0,10,8)]
    handle=section(p,"Timber.Oiled",levels if p.hi else levels[::2],
             n=(27,13,6),m=(4,1,1),power=.8)
    mottled(handle,lambda x,y,z:.77-.56*exp(-((y-61)/36)**2),(.28,.26,.22))
    eye=[(-51,26,25,5),(-49,28,27,4),(-41,28,26,5),(-26,20,20,4),
         (-18,21,23,5),(-11,24,27,6),(10,25,26,6),(17,22,23,5)]
    p.hull(iron,[(x,w,h,r,0,233) for x,h,w,r in (eye if p.hi else eye[::2]+eye[-1:])],
           axis=X,steps=(4,2,0))
    p.b("Steel.Lancet",(-50,233,0),(23.4,22.7,3),2,axis=X,steps=(5,2,0))
    pts=[(13,233,0,11.1,10.6),(24,232,0,10.4,8.8),(47,227,0,8.4,6.34),
         (69,219,0,6.37,5),(90,206,0,3.75,3.12),(111,184,0,.73,1.1)]
    steel=section(p,iron,pts,axis=X,n=(19,11,5),m=(5,2,1),power=.51,crease=43)
    for f in steel.faces:
        x,y,z=steel.vertices[f.ids[0]]
        if x>85:f.mat="Steel.Lancet"
        elif z>1 and y>218 and (x-34)/4+y>236:f.mat=ALU
    if p.far:
        p.d(PIT,(0,233,0),5,29.1,Z,n=6)
        return
    with p.group(scale=(1.32,1,1)):
        p.r(WARM,(0,219,0),11.4,7.44,12,n=(27,14,6))
        p.r(PIT,(0,213,0),10.8,8.21,4,n=(25,11,6))
    p.slab("Timber.Oiled",(0,246,0),(21,3,16),6,steps=3)
    p.slab(ANTHRACITE,(0,247,0),(3,2,14),1,roll=3.4,steps=2)
    for s in SIGNS:
        p.d(PIT,(0,233,s*13.5),5,2,Z,n=(16,7,3))
        if p.near:
            if s>0:
                k=len(p.parts)
                rubs(p,(-45,230.34,13.501),(4.88,1.66),EDGE,Z,19,3)
                for mark in p.parts[k:]:mark.transform(lambda x,y,z:(x,y,z-(x+49)/16))
            rubs(p,(-51.48,233,2),(15,10),WARM,mul(X,-1),43,7)
            p.s(WARM,(s*3,21,11.32),(2.32,2.33,1.11),n=11,m=6)
    if p.near:
        for j in range(6):
            with p.group(O,Y,22+j*54):
                p.s("Hide.Charred",(0,176+j*4,9.61),(.84,2.53,2.16),n=9,m=5)
        p.b("Timber.Incision",(0,230,14.23),(15,1.4,1.24),.62,roll=-11,steps=2)


def p_a6d3e680(p):
    p.hero=(29,14)
    p.focus((0,32,7),32,3,22)
    glass="Glass.Vial"
    drug="Liquid.Neon"
    rubber="Rubber.Case"
    profile=[(6,1),(8.8,0),(10,0),(11.1,.86),(11.6,2.1),(11.6,29.8),
        (11.4,31.33),(10.81,32.4),(8.4,34.5),(7.87,35.72),(7.85,38.6),
        (9.26,38.7),(9.33,40.8),(8.83,41.4),(6.61,41.4),(6.51,35),(10.29,31),
        (10.67,29.74),(10.67,3.2),(9.74,2.27),(6,2.21)]
    if p.mid:profile=[profile[k] for k in (1,2,4,5,7,9,10,12,14,15,17,18,19)]
    if p.far:profile=[profile[k] for k in (1,2,4,5,9,12,14,15,17,18)]
    p.l(glass,O,profile,n=(55,27,12),crease=47)
    p.l(drug,O,[(6,2.08),(9.94,2.23),(10.694,3.42),(10.63,27.14),
               (10.52,27.68),(10.13,27.22),(7,27.15)] if p.hi else
               [(9.99,2.14),(10.7,3.28),(10.7,27)],n=(51,22,8),crease=38)
    p.l(rubber,O,[(6.71,36.5),(6.87,40),(8.8,40.66),(8.7,43.37),(5.46,43.85)],
        n=(37,17,6),crease=38)
    p.l(ALU,O,[(8.5,38),(9.61,38.4),(9.71,39.11),(9.66,43.13),(9.22,43.89),
                (5.88,43.89),(5.85,43.13),(8.67,42.91),(8.87,39.7)] if p.hi else
                [(9.6,38.5),(9.6,44),(5,44),(5,39)],n=(42,21,7),loop=True)
    if p.far:return
    p.d("Rubber.Soot",(0,43.83,0),5.76,.51,n=(27,14,5))
    p.r(COLD,(0,39.09,0),9.84,9.49,.39,n=(39,20,6),bevel=0)
    p.r(ANTHRACITE,(0,41.84,0),9.77,9.53,.26,n=(39,18,6),bevel=0)
    with p.group(O,Y,36):
        for j in range(8):
            p.b(ABS,(0,5.56+j*2.58,11.59),(2.41 if j%2 else 3.54,.26,.36),.024,0,steps=0).transform(
                lambda x,y,z:(z*sin(x/11.6),y,z*cos(x/11.6)))
    if p.near:
        # In-house stock mark, no product lettering.
        for j,letter in enumerate("V07"):
            imprint(p,(0,19.11-4.32*j,11.56),letter,2.98,ANTHRACITE,Z,0,.138)
        for j in range(24):
            a=j*TAU/24
            with p.group(O,Y,j*15):
                p.b(COLD,(0,39.51,9.62),(.61,.95,.36),.132,steps=1)
        for j in range(7):
            x=7*sin(j*1.32)
            p.s("Glass.Cornea",(x,27.16,6*cos(j)),(.46,.24,.43),n=9,m=4)


def nib(p,lines,mat,width,place):
    for path in lines:
        p.wire(mat,[place(x,y) for x,y in path],
               [width*(.89+.16*sin(3.9*i)) for i in range(len(path))],n=6)


def p_62739521(p):
    p.hero=(-23,41)
    p.focus((0,10,40),76,3,15)
    # A used specimen envelope under the shallow dish and the loose scalpel.
    p.slab("Paper.Kraft",(0,-.31,-10),(143,.72,123),1.13,.063,steps=2)
    glass="Glass.Vial"
    prof=[(39,0),(42,.17),(44,1.6),(44.6,3.2),(45,14.2),(44.72,15.1),(44.12,15.37),
          (43.4,15.11),(43,14.5),(42.8,4.1),(41.8,2.83),(38,2.4)]
    if p.mid:prof=[(40,0),(44.7,2),(45,15.24),(43,15.24),(42.6,3),(41,2.4)]
    if p.far:prof=[(44,0),(45,15.24),(42,15.24),(41.5,2.4)]
    p.l(glass,O,prof,n=(91,42,15),crease=59)
    wine="Liquid.Clot"
    blood=p.l(wine,O,[(38,2.27),(42.13,2.72),(42.92,4.63),(42.93,10.54),
                 (42.43,10.71),(41.72,10.15),(40.88,10.03),(19,10.02)]
                 if p.hi else [(42,2.31),(43,10)],n=(74,32,13),crease=55)
    if p.hi:
        mottled(blood,lambda x,y,z:max(0,(x*x+z*z-1090)/700),(.53,.37,.42))
        p.t("Crystal.Optical",(0,14.77,0),44.13,.766,Y,n=(76,32,7),m=(7,3,3))
        p.t(glass,(0,.98,0),42.64,.95,Y,n=(74,31,7),m=(7,4,3))
    def cylinder(x,y,z):
        return (z*sin(x/44.81),y,z*cos(x/44.81))
    def tag(u,v):
        x=(u-.5)*69+.48*sin(v*13)
        return cylinder(x,8.31+(v-.5)*9.56+x*.023+.16*sin(x*.57),44.92+.037*(v-.5)*9)
    p.skin("Paper.Fold",tag,(7,3,2),(35,18,6),.41,edge="Paper.Tide")
    if p.near:
        # Hand-lettered fictional surname in oil pencil.
        paths=[[(-14,3.3),(-14.3,.4),(-14.8,-3.01),(-13,-2.53),(-10.2,-2.4)],
            [(-9,-2.7),(-7,-.52),(-4.71,3.09)],[(-4.71,3.09),(-3.38,-2.94)],
            [(-8.17,-1.17),(-3.45,-.67)],[(-1.4,-2.4),(-.29,3.09)],[(-.29,3.09),(3.4,-2.42)],[(3.4,-2.42),(4.62,2.88)],
            [(11.8,3),(7.44,2.67),(6.24,-2.97),(11,-2.33)],[(6.6,.03),(10.55,.51)],
            [(-20,-3.29),(-19.62,-.35),(-18.7,2.52)],[(-22,2.3),(-18.25,2.65),(-16.8,2.26)],[(-17.22,-2.75),(-16.88,-2.59)],
            [(14,-3.44),(15,-3.18)],[(-11.3,-3.71),(1,-3.82),(15,-3.75)]]
        nib(p,paths,INK,.39,lambda x,y:cylinder(x*1.46,8.5+y*.93+x*.032,45.114))
        for i in range(6):
            p.s(wine,(23+sin(i*2)*5,10.07,-22+cos(i*1.86)*4),
                (.45+.72*(i%2),.29,.67),n=9,m=5)
        for j in range(2):
            p.slab("Paper.Ivory",(0,.067,47+j*2),(123,.17,.44),0,0,steps=0)
    with p.group(O,Y,-3.5,shift=(0,0,-56)):
        handle=[(-64,2.83),(-62,4.8),(-24,4.48),(12,4.67),(21,4.15),(31,2.21),
                (42,2),(42,-1.56),(30,-1.9),(12,-4.3),(-58,-4.43),(-64,-2.26)]
        cutout(p,[(-x,z) for x,z in handle],"Steel.Lancet",1.65,3.28,steps=(4,2,1),axis=Y)
        blade=[(33,-1.65),(50,-1.52),(66,-2),(59,1.63),(50,4.06),(38,4.37),(34,2.15)]
        cutout(p,[(-x,z) for x,z in blade],COLD,1.64,.82,steps=(6,2,1),axis=Y,binding=EDGE)
        if p.hi:
            p.slab(ANTHRACITE,(39,2.095,0),(14,.25,1.51),.64,steps=2)
            p.slab(WARM,(-40,3.31,0),(36,.44,4.6),2.2,steps=(5,1,0))
            p.slab(PIT,(-41,3.51,0),(29,.38,2.65),1.3,steps=(4,1,0))
            for i in range(p.q(20,9,1)):
                p.slab(ANTHRACITE,(-15+i*p.q(1.67,3.4,6),3.27,0),(.67,.44,7.11),.24,.086,steps=(1,0,0))
            if p.near:
                p.wire(EDGE,[(37,1.99,4.03),(44,2,4.21),(50,2,3.88),
                             (58,2,1.85),(65,2,-1.51)],.22,n=6)
                imprint(p,(-42,3.675,0),"12",1.79,EDGE)


def p_efb875b7(p):
    p.hero=(27,22)
    p.focus((8,211,98),239,8,15)
    blue="Paint.Studio"
    # Rolled and punched skirt, depressed on one side where it hit the pavement.
    def dent(a,y):
        return 17*exp((cos(a-.66-.0017*y)-1)*26-((y-108)/35)**2)
    core=p.l(ANTHRACITE,O,[(94,28),(96,91),(96,157),(94,182)] if p.hi else [(106,24),(105,235)],n=(21,13,9),
                shape=lambda k,i,a,r,y:(r-dent(a,y),y))
    for top in (False,True):
        levels=[(87,12),(96,0),(114,0),(120,6),(120,24),(117,33),(105,37)]
        if p.mid:levels=[levels[j] for j in (0,1,2,4,6)]
        if p.far:levels=[(118,0),(118,35)]
        ring=p.l(blue,O,[(r,(334-y) if top else y) for r,y in levels],
                 n=(38,24,10),crease=42)
        if not top and p.hi:
            p.d("Glass.Opal",(0,10,0),93,6,n=(26,13,7))
            if p.near:
                for r in (39,72):p.r("Glass.Milk",(0,7,0),r,r-2.7,2,n=28,bevel=0)
        if p.hi:
            p.r(ALU,(0,301 if top else 33,0),115,103,6,n=(30,19,8),bevel=0)
    shell=p.l(ALU,O,[(103,154),(112,158),(112,164),(107,166),
               (107,212),(105,224),(104,300),(96,314)] if p.hi else
              [(107,157),(107,309)],n=(45,25,9))
    p.d(WARM,(0,216,0),110,6,n=(34,17,8),bevel=0)
    if p.near:
        k=24
        m=3
        verts=[]; faces=[]; points={}
        def index(j,i):
            key=(j,i%(2*k))
            if key not in points:
                points[key]=len(verts)
                a=key[1]*pi/k
                y=34+124*j/(m*2)
                r=106-dent(a,y)
                verts.append((r*sin(a),y,r*cos(a)))
            return points[key]
        dirs=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
        for j in range(m):
            for i in range(k):
                outer=[index(2*j+1+v,2*i+1+u) for u,v in dirs]
                inner=[index(2*j+1+.57*sin(a*pi/4),2*i+1+.72*cos(a*pi/4)) for a in range(8)]
                for h in range(8):
                    faces.append((outer[h-1],outer[h],inner[h],inner[h-1]))
        part=p.put(sheet("vent",ALU,verts,faces,2.8,edge=WARM,back=ANTHRACITE))
        mottled(part,lambda x,y,z:.06*dent(atan2(x,z),y),(.33,.29,.23))
    elif p.mid:
        p.r(ALU,(0,94,0),107,102,126,n=24,bevel=0)
        for j in range(3):
            p.r(ANTHRACITE,(0,62+31*j,0),108,102,12,n=22,bevel=0)
    for s in SIGNS:
        p.b(blue,(s*139,291,0),(10,211,39),4,2,steps=(2,1,0))
        p.d(ANTHRACITE,(s*127,196,0),16,58,X,n=(13,8,5),bevel=1.6)
        p.d(GRIP,(s*160,196,0),25,19,X,n=(17,11,5))
        if p.hi:
            p.d(ALU,(s*170,196,0),11,4,X,n=(10,7,3))
            p.d(COLD,(s*138,375,0),8.4,14,X,n=7)
    p.b(blue,(0,394,0),(283,11,39),4,steps=(2,1,0))
    p.d(PIT,(0,401,0),19,14,n=(14,9,5))
    p.d(ALU,(0,425,0),10,60,n=(14,9,5))
    # Masking tape curls around the upper can. Custom hand-laid grease pencil lettering.
    def onwall(x,y,z):
        return (z*sin(x/104.5),y+.026*x,z*cos(x/104.5))
    p.skin("Paper.Ivory",lambda u,v:onwall(178*(u-.5)+1.4*cos(v*18),
           258+(v-.5)*48+.51*sin(17*u),104.92-.59*(v-.5)),
           (4,3,2),(21,12,4),2.15,edge="Paper.Tide")
    if p.near:
        base=len(p.parts)
        for j,ch in enumerate("SIRIUS"):
            imprint(p,((j-2.5)*23.9,259+1.43*sin(2*j),106.153),ch,
                    24+1.36*sin(j),INK,Z,6*cos(1.45*j),.128)
        for part in p.parts[base:]:
            part.transform(lambda x,y,z:onwall(x+.13*(y-261),y,z-.011*(y-260)))
        p.r(WARM,(0,327,0),120.64,116,2.44,n=36,bevel=0)
        for j in range(6):
            with p.group(O,Y,j*60):
                p.d(COLD,(0,16,119),5.4,5,Z,n=5,bevel=0)
                p.d(COLD,(0,316,119),5.4,5,Z,n=6,bevel=0)
        for i in range(5):
            with p.group(O,Y,41+i*4):
                p.s("Steel.Lancet",(0,6+i%4*2,119.17),
                    (4+2*cos(i),2+sin(i),2.1),n=7,m=4)


def p_676a0f14(p):
    p.hero=(-25,21)
    p.focus((-18,325,60),179,-17,12)
    wool="Cloth.Coal"
    tape="Cloth.Muslin"
    # A narrow wrist, the elbow seam pushed back and a rounded, high sleeve cap.
    def lay(x,y,z):
        a=atan2(x,z)
        return (x+37*max(0,1-y/209)**1.67-13*y/447,y,
                z*1.11-11*sin(pi*y/398)+13*max(0,1-y/200))
    def shape(k,i,a,r,h):
        roll=1-.59*exp(-((h-317)/37)**2)
        q=1.79*cos(6*a+.031*h)+1.28*sin(9*a-.009*h+1.7)
        elbow=exp(-((h-195)/60)**2)
        ripple=sin((h-195)/5+2.46*cos(a))*3.7*elbow
        shoulder=max(0,(h-352)/98)
        return (r+roll*q+ripple,h+min(1,h/21)*(3.2*sin(3*a-.23)+
            2.3*cos(2*a)+5.3*sin(4*a+.44)*elbow+35*shoulder**1.5*sin(a)))
    levels=[(46,0),(48,1),(49,5),(49,42),(51,82),(51,131),(53,160),
            (56,173),(54,184),(59,197),(54,210),(59,221),(58,238),(62,266),
            (63,281),(61,295),(62,316),(62,337),(64,355),(67,383),(67,419),
            (66,443),(64,447),(58,444),(59,408),(55,359),(50,280),(39,186),
            (39,107),(42,24),(41,3),(42,0)]
    if p.mid:levels=[levels[k] for k in (0,2,4,7,8,9,11,13,15,17,19,21,23,25,27,29,31)]
    if p.far:levels=[levels[k] for k in (0,4,9,15,17,20,22,23,26,28,31)]
    first=len(p.parts)
    sleeve=p.l(wool,O,levels,n=(51,27,10),loop=True,shape=shape,crease=62)
    mottled(sleeve,lambda x,y,z:.67*max(0,1-y/64)+.5*exp(-((y-197)/55)**2),
            (1.63,1.36,1.12))
    # Double turn at cuff, three worn horn buttons on a vent.
    if p.hi:
        p.l("Cloth.Night",O,[(48,8),(50,9),(50,14),(47,14)],
            loop=True,n=(49,23,7),shape=shape)
        for j in range(3):
            y=25+17*j
            p.d("Timber.Ebony",(0,y,48.5),7.22,6,Z,n=(23,13,5))
            p.d("Hide.Charred",(0,y,51.46),5.25,1.16,Z,n=(21,10,5),bevel=0)
            if p.near:
                for s in SIGNS:p.d("Wax.Thread",(s*1.94,y,52.13),1.18,.91,Z,n=7,bevel=0)
        seam_id=p.q(14,8,3)
        run=[sleeve.vertices[j*p.q(51,27,10)+seam_id] for j,(r,h) in enumerate(levels)
             if j>1 and j<p.q(22,12,7)]
        p.wire("Cloth.Night",run,1.65,n=(6,5,3))
        if p.near:
            line=sleeve.vertices[7*51:8*51]
            def seam(t):
                j=int(t*51)
                return mix(line[j],line[(j+1)%51],t*51-j)
            binding(p,seam,"Cloth.Night",.83,44)
    arm=p.l(tape,O,[(61,291),(65,291),(64,294),(65,301),(64,314),(66,328),
            (65,334),(61,334),(59,317),(59,296)] if p.hi else
            [(61,291),(67,291),(68,334),(61,334)],n=(47,23,9),loop=True,shape=shape)
    mottled(arm,lambda x,y,z:.17+.39*sin(x*.06)+.27*sin(y*.41),(.71,.63,.48))
    if p.hi:
        # The ends are simply reef-knotted, the tails hang flat along the coat.
        p.s(tape,(-15,311,63),(16,13,10),n=(21,12,6),m=(9,5,3),warp=.068)
        ribbon(p,[(-14,313,66),(-27,303,71),(-32,272,60),(-49,249,50)],
           (12,23),2.15,tape,X,-.57,"Cloth.Soft",k=(16,7,3),cols=(6,3,2))
        ribbon(p,[(-13,314,67),(-11,295,78),(11,271,69),(7,235,69)],
           (11,21),2.7,tape,X,.82,"Cloth.Soft",k=(18,6,3),cols=(6,3,2))
        if p.near:
            p.wire("Cloth.Soft",[(-20,323,66),(-12,316,72),(-6,309,72),(-2,302,66)],1.8,n=7)
            line=arm.vertices[47:94]
            p.wire("Cloth.Soft",line,.96,n=5,closed=True)
    for part in p.parts[first:]:part.transform(lay)


def scantling(p,mat,a,b,w,d,soft=0):
    return p.b(mat,mix(a,b,.5),(w,d,length(sub(a,b))),soft,soft*.36,
            axis=unit(sub(b,a)),steps=1 if soft and p.near else 0)


def p_71f9efac(p):
    p.hero=(26,14)
    p.focus((0,16580,1000),6350,-32,28)
    rail="Timber.Rail"
    oak="Timber.Gate"
    board="Timber.Plank"
    oiled="Timber.Soak"
    half=lambda y:3470-y*.108
    y0=653
    top=24653
    earth=p.slab("Earth.Bluff",(0,192,0),(8332,384,8330),1255,91,steps=(4,3,0))
    mottled(earth,lambda x,y,z:1,(1.66,1.29,1.01))
    p.slab(oiled,(0,498,0),(7543,251,7540),83,steps=1)
    p.slab(oak,(0,top,0),(2298,272,2294),0,0,steps=0)
    if p.hi:
        for s in SIGNS:
            p.slab(rail,(s*1875,16629,0),(1572,161,5323),0,0,steps=0)
            p.slab(rail,(0,16634,s*1876),(2185,158,1571),0,0,steps=0)
    else:p.slab(rail,(0,16629,0),(5322,161,5323),27,steps=0)
    for s in SIGNS:
        for t in SIGNS:
            a=(s*half(520),520,t*half(520))
            b=(s*half(top),top,t*half(top))
            leg=scantling(p,rail,a,b,388,388,26)
            mottled(leg,lambda x,y,z:(1-y/top)**2,(.52,.36,.24))
            if p.hi:
                p.b(PIT,(a[0],665,a[2]),(513,337,510),37,steps=1,edge=0)
                p.b(oak,(b[0],25020,b[2]),(308,730,309),0,0,steps=0)
        if p.hi:
            p.b(rail,(0,25241,s*817),(2170,237,221),0,0,steps=0)
            p.b(rail,(s*856,25239,0),(221,221,2023),0,0,steps=0)
    for i in range(4):
        with p.group(O,Y,90*i):
            count=p.q(8,7,3)
            for j in range(count):
                low=y0+24000*j/count
                high=y0+24000*(j+1)/count
                a=half(low)
                b=half(high)
                if p.hi or j<2:
                    p.b(oak,(0,high-56,b+121),(2*b+470,213,168),0,0,steps=0)
                s=(-1)**j
                if p.hi or j>0:
                    scantling(p,rail,(-s*a,low,a+105),(s*b,high,b+107),138,222)
                if p.hi and (j or i!=0):
                    scantling(p,board,(s*a,low,a-120),(-s*b,high,b-115),123,144)
                if p.near and (i<2 or j%2==0):
                    for t in SIGNS:
                        p.d(PIT,(t*b,high-41,b+206),45,43,Z,n=6,bevel=0)
            if p.hi:
                p.b(oak,(0,17630,2531),(5224,142,114),0,0,steps=0)
                p.b(rail,(0,17114,2544),(5142,113,103),0,0,steps=0)
                for s in SIGNS:p.b(rail,(s*2356,17090,2512),(122,1123,123),0,0,steps=0)
                if p.near:
                    p.b(oak,(0,17054,2516),(104,1095,103),0,0,steps=0)
                    for s in SIGNS:
                        scantling(p,rail,(s*1583,15325,1847),(s*1712,16609,2483),129,146)
    if p.far:
        p.d(CAST,(0,24968,0),487,509,Z,n=6)
        p.d(PIT,(0,12386,0),163,24288,n=5)
        return
    # Crown block, suspended travelling block and a cable running to the drawworks.
    p.d(CAST,(0,25145,0),527,601,Z,n=(25,14,5))
    p.d(PIT,(0,25145,0),117,1821,Z,n=(11,8,4))
    p.d(oiled,(0,1060,0),781,1014,n=(21,14,6))
    p.d(CAST,(0,5504,0),173,9659,n=(13,9,4))
    p.b(CAST,(0,9910,0),(719,1220,678),201,steps=2)
    for s in SIGNS:
        p.rod(OXIDE,(s*262,10048,12),(s*470,25146,10),38,n=(8,4,3),bevel=0)
    p.rod(PIT,(-326,25153,-134),(-2013,1569,-1247),43,n=(8,4,3),bevel=0)
    p.d(CAST,(-2050,1287,-1225),683,1718,X,n=(19,11,5))
    if p.near:
        for i in range(9):
            x=-2050+155*(i-4)
            p.d(WARM,(x,1287,-1225),717,74,X,n=10,bevel=0)
        for s in SIGNS:
            p.b(rail,(s*1210,908,1550),(392,608,398),0,0,steps=0)
            p.b(oak,(s*1210,908,2890),(392,608,398),0,0,steps=0)
            p.b(oiled,(s*1210,1129,2214),(281,136,1883),0,0,steps=0)
        for j in range(7):
            p.slab(board,(0,1234,1460+258*j),(3210,144,251),0,0,steps=0)
        for x in (-327,-854):
            p.b(oiled,(x,8770,-1111),(104,16552,127),0,0,steps=0)
        for j in range(45):
            p.b(rail,(-594,792+j*367,-1056),(648,72,88),0,0,steps=0)
        for i in range(4):
            with p.group(O,Y,i*90):
                for j in range(7):
                    p.slab(rail,(0,16701,1885+112*j),(4970-224*j,79,105),0,0,steps=0)


def p_db397b0e(p):
    p.hero=(28,25)
    p.focus((63,43,14),104,39,22)
    case="Steel.Blue"
    p.b(ABS,(0,39,-6),(171,78 if p.hi else 81,48),14,4,steps=(7,4,1))
    p.b(case,(0,39,16),(163,74,15),12,2,steps=(8,3,1))
    p.b(GRIP,(0,39,-32),(162,71,14),16,5,steps=(7,3,1))
    p.b(ANTHRACITE,(0,39,-39),(142,55,6),9,steps=(5,2,0))
    p.b("Phosphor.Teal",(0,39,23),(148,61,4),9,.81,steps=(11,5,1))
    # A slight cylindrical bow across the single front pane. Two return flanges hold the glass.
    if p.hi:
        pane=p.b("Glass.Cyan",(0,39,27),(148.3,61.1,4.85),9,1.8,steps=(8,4,1))
        pane.transform(lambda x,y,z:(x,y,z+.94*(1-(x/75)**2)))
        p.border(TREAD,(0,39,25),150.4,63.4,10,3.15,steps=(7,4,1),n=(8,5,3))
        p.border(WARM,(0,39,24.66),157.1,69.2,11,1.61,steps=(5,2,1))
        p.border(GRIP,(0,39,-40),146,58.6,11,5.33,steps=(6,3,1),n=(8,5,3))
        p.border(WARM,(0,39,-21),168,73,12,1.93,steps=(4,3,1))
        for s in SIGNS:
            p.b(TREAD,(s*36,39,-42),(59,44,2),9,steps=4)
            p.b("Glass.Tinted",(s*36,39,-43),(50,36,2.11),7,steps=4)
        if p.near:
            p.bolts(0,39,18,164,43,2.1)
            for i in range(14):
                p.slab(PIT,((i-6.5)*7,77.83,-11),(2.38,1.01,16),1.11,steps=2)

    # Metal arms are jointed at the temple and turn into flat, dark spring stays.
    for s in SIGNS:
        p.b(PIT,(s*86,44,-8),(12,48,41),5,2,steps=(5,2,0))
        p.b(WARM,(s*97,44,-68),(12,19,119),4,steps=(3,1,0))
        p.d(COLD,(s*95,45,-15),15,16,X,n=(26,13,5))
        p.d(GRIP,(s*104,45,-15),10,6,X,n=(19,9,5))
        tip=[(s*97,44,-111),(s*97,44,-136),(s*98,37,-153),(s*80,24,-171)]
        p.curve(GRIP,tip,7.88,n=(10,7,4),k=(13,8,3))
        if p.hi:
            p.b(ANTHRACITE,(s*102,44,-69),(3,10,91),1.2,steps=2)
            p.b(EDGE,(s*103,46,-71),(2,2,81),.58,steps=1)
            p.d(WARM,(s*108,45,-15),5,4,X,n=(16,7,4))
            if p.mid:p.slab(WARM,(s*65,79,-6),(19,5,23),2,steps=1)
            if p.near:
                for j in range(8):
                    p.b(COLD,(s*100,46,-33-2.43*j),(6.5,19,.93),1,steps=1)
                for z in (-69,-109):
                    p.screw((s*103.57,42,z),2.25,(s,0,0),COLD)
                p.screw((s*110,45,-15),3.03,(s,0,0),OXIDE)
                p.b(WARM,(s*65,77,-6),(19,5,23),2,steps=2)
                p.d(ABS,(s*65,80,-6),7,4,n=19)
                p.d("Resin.Moulded",(s*65,82,-6),4.6,.66,n=17)


def p_1f77c355(p):
    p.hero=(29,66)
    p.focus((0,13530,0),4550,14,86)
    beam="Timber.Gate"
    wall="Timber.Soak"
    rail="Timber.Rail"
    oak="Timber.Beam"
    tread="Timber.Plank"
    # Two sides of the bell tower cut away. A full-width landing turns each flight 90 degrees.
    top=15390
    p.slab(wall,(0,111,0),(5318,222,5318),0,0,steps=0)
    for s in SIGNS:
        for t in SIGNS:
            p.b(beam,(s*2481,top/2+64,t*2481),(279,top-128,278),22,0,steps=(1,0,0))
    for i in (2,3):
        with p.group(O,Y,90*i):
            if p.near:
                for j in range(12):
                    part=p.b(wall if j%5 else beam,((j-5.5)*409,7706,2578),
                             (405,15230,99),0,0,steps=0)
                    mottled(part,lambda x,y,z:.67*(1-y/top),(.52,.55,.63))
            else:p.b(wall,(0,7706,2578),(4920,15230,103),0,0,steps=0)
            if p.hi:
                for j in range(4):
                    p.b(beam,(0,j*3700+721,2460),(4930,164,189),0,0,steps=0)
    for i in range(9):
        base=309+i*1760
        with p.group(O,Y,90*i):
            p.slab(beam,(-2050,base-52,2050),(1012,152,1011),0,0,steps=0)
            if p.hi:
                p.b(oak,(-1568,base+346,1568),(115,1290,115),0,0,steps=0)
                if p.near:
                    for j in range(4):
                        p.slab(tread,(-2051,base+36,1675+j*244),(986,42,239),0,0,steps=0)
                    p.b(rail,(-1568,base+995,1568),(141,69,141),0,0,steps=0)
                    if i:scantling(p,oak,(-2420,base-850,2420),(-1604,base-85,1604),140,149)
            if i==8:continue
            if p.far:
                scantling(p,tread,(-1640,base-63,2050),(1640,base+1697,2050),986,187)
                continue
            for z in (1587,2424):
                scantling(p,beam,(-1630,base-118,z),(1630,base+1742,z),135,241)
            k=p.q(10,6,2)
            for j in range(k):
                x=-1550+(j+.5)*3100/k
                y=base+(j+1)*1760/k
                step=p.slab(tread if (j+i*3)%5 else oak,
                    (x,y-30,2025),(3120/k+23,109 if p.near else 197,990),0,0,steps=0)
                mottled(step,lambda x,y,z:.24+.17*sin(.53*j+.74*i),(1.29,1.24,1.11))
                if p.near and i>2:
                    p.b(oak,(x+135,y-121,2026),(64,153,977),0,0,steps=0)
                    if i>5:
                        p.b(rail,(x-143,y+2,2030),(61,50,988),0,0,steps=0)
            # Inline handrail and balusters sit directly on the inner stringer.
            scantling(p,rail,(-1569,base+925,1568),(1569,base+2685,1568),86,131)
            for j in range(1,k,2 if i<4 and p.near else 1):
                if p.mid and j not in (2,4):continue
                x=-1552+3104*j/k
                y=base+j*1760/k
                p.b(beam,(x,y+402,1568),(61,1061,65),0,0,steps=0)
    if p.hi:
        for i in (0,1,2,3):
            with p.group(O,Y,90*i):
                p.b(beam,(0,top-154,2509),(5180,176,179),0,0,steps=0)
                if p.near:
                    for j in range(3):
                        y=3508+4524*j
                        p.b(beam,(0,y,2519),(5117,208,170),0,0,steps=0)
                        for s in SIGNS:
                            p.d(PIT,(s*2394,y,2600),51,47,Z,n=7,bevel=0)
        p.b(oak,(-1987,14872,1557),(975,107,113),0,0,steps=0)
        p.b(beam,(-2401,14532,1557),(117,1113,117),0,0,steps=0)


def p_2c97fb80(p):
    # Keep the existing optical assembly and its frame counter, refinish this housing only.
    from .b11 import p_2c97fb80 as compact
    compact(p)
    p.hero=(-27,21)
    p.focus((3,41,33),106,-25,18)
    p.stock.update({"Resin.Smoke":ALU,"Resin.Moulded":"Aluminium.Touch",
        "Rubber.Case":ALU,"Paint.Midnight":COLD,
        "Alloy.OldNickel":"Steel.Vault","Rubber.Fretted":"Steel.Lancet"})
    if p.hi:
        p.d("Glass.Obsidian",(9,29,34),7.74,1.13,Z,n=(37,15,6))
        p.r("Optics.Violet",(9,29,34.4),7.7,6.31,1.05,Z,n=(31,13,5),bevel=0)
        if p.near:
            rubs(p,(-44,57.3,29.99),(14,4.2),WARM,Z,-14,4)
            p.s("Glass.Milk",(6.8,32.43,34.53),(1.56,.76,.31),n=10,m=5)


def p_d79e9c7c(p):
    p.hero=(27,23)
    p.focus((331,247,294),556,1,14)
    pine="Timber.Pine"
    plain="Timber.Spruce"
    wood="Timber.Saw"
    old="Timber.Beam"
    p.slab(old,(0,21,0),(1792,42,537),8,steps=(3,1,0))
    # Butt joints. Rough-sawn boards held to the end cleats by flush wooden plugs.
    for s in SIGNS:
        if p.hi:
            for j,y in enumerate((96,228,360)):
                board=p.b([wood,pine,wood][j],(0,y,s*257),(1818-5*j,129,34),5,2,steps=(2,1,0))
                mottled(board,lambda x,y,z:max(0,.53*(abs(x)/900)**7+.31*(1-y/370)),
                        (.37,.32,.29))
                p.b([pine,wood,pine][j],(s*890,y,0),(485,129,39),4,1.8,
                    axis=X,steps=(2,1,0))
            for t in SIGNS:
                long_grain(p.b(old,(s*845,225,t*219),(62,404,58),3,steps=1),618)
        else:
            p.b(pine,(0,230,s*257),(1821,401,36),0,0,steps=0)
            p.b(wood,(s*891,230,0),(42,401,495),0,0,steps=0)
    p.slab(old,(0,425,0),(1799,18,539),3,steps=2)
    for i in (-1,0,1):
        cap=p.slab((wood,pine,wood)[i+1],(i*2,448,i*187),(1839-11*i,42,184),6,2,
                 steps=(4,1,0))
        mottled(cap,lambda x,y,z:.17+.51*(abs(x)/939)**6,(.48,.36,.31))
    if p.hi:
        for s in SIGNS:
            long_grain(p.slab(wood,(s*607,484,0),(91,38,555),6,2,steps=2),684)
            for t in SIGNS:
                for j in range(3):
                    p.d("Timber.Oiled",(s*845,97+131*j,t*272),11.6,7,Z,n=(12,7,4))
                if p.near:
                    p.d(old,(s*607,502,t*213),9,6,Y,n=11)
                    rubs(p,(s*824,365,t*274),(107,17),"Timber.Incision",(0,0,t),4,3)
                    rubs(p,(s*691,469,t*211),(114,16),"Timber.Scrape",Y,3,5)
        for j in range(3):
            rubs(p,(-357,111+131*j,274),(630,22),"Timber.Scrape",Z,2,4)
    if p.far:
        for s in SIGNS:p.slab(wood,(s*607,484,0),(91,38,555),0,0,steps=0)
    # Weathered price slat. The calligraphy is a shopkeeper's imaginary price.
    with p.group((343,276,278),Z,-6):
        tag=long_grain(p.b(plain,(350,245,287),(152,342,29),7,1.6),307,206)
        if p.hi:
            p.d(old,(353,386,300),12.7,23,Z,n=(17,8,4))
            p.d("Timber.Oiled",(353,386,312),6.01,3,Z,n=(13,6,4))
        if p.near:
            brush=[[(-32,100),(-24,98),(20,102),(35,104)],
                   [(-25,78),(-17,77),(18,79),(28,79)],
                   [(-47,53),(-36,51),(20,55),(50,53)],
                   [(-44,30),(-31,29),(21,34),(45,35)],
                   [(6,32),(-5,17),(-9,12)],
                   [(-29,14),(-26,3),(-26,-34)],
                   [(-27,9),(25,13)],[(26,13),(29,6),(27,-31)],
                   [(-26,-11),(21,-8)],[(-28,-32),(26,-29)],
                   [(-6,-49),(5,-57),(6,-64)],
                   [(-47,-72),(-30,-72),(28,-68),(43,-68)],
                   [(-22,-75),(-11,-91),(9,-109),(39,-127),(46,-127)],
                   [(25,-73),(17,-90),(-14,-116),(-46,-133)]]
            nib(p,brush,"Timber.Incision",4.22,lambda x,y:(350+x,242+y,301.64+.31*sin(x)))
            rubs(p,(363,363,301.48),(53,14),"Timber.Scrape",Z,-76,3)


def p_feb20e89(p):
    p.hero=(21,12)
    p.focus((4,20,1.7),28,-23,11)
    c=(0,19,0)
    silver="Steel.Spun"
    dark="Regolith.Soot"
    n=p.q(74,36,16)
    rim=p.l(TIN,c,[(14,-1.21),(17.55,-1.29),(18.18,-1.48),(18.84,-1.45),
             (19,-1.08),(19,.92),(18.91,1.26),(18.58,1.43),(18.01,1.44),
             (17.57,1.12),(16.34,1.13)] if p.hi else
              [(17.3,-1.69),(19,-1.14),(19,1.29),(17,1.59)],Z,n,start=pi/n,
              bands={0:OXIDE,1:OXIDE,2:"Alloy.Hot",3:OXIDE,5:COLD,6:silver,7:COLD,8:WARM})
    p.d(silver,(0,19,1.15),17.49,.165,Z,n=(63,29,10),bevel=0)
    scale=p.d(dark,(0,19,-1.23),17.99,.32,Z,n=(63,27,9))
    mottled(scale,lambda x,y,z:.95+.054*cos(x*1.23)+.07*sin(y*2.8),(.103,.087,.085))
    # Original allegorical portrait. No real inscription, currency or person's likeness.
    contour=[(-9,-9),(-5,-6),(-4.6,-3.9),(-5.7,-1.92),(-8.39,-.88),
        (-9.6,2),(-8.16,4),(-6.74,7.66),(-4,9.87),(.32,10.72),(4.17,9.29),
        (6.32,6.39),(7.04,4.68),(6.74,3.46),(8.74,.62),(7.42,.1),
        (7.24,-.82),(7.56,-1.25),(7.12,-1.57),(7.36,-2.04),
        (6.82,-2.41),(6.52,-3.77),(5.3,-4.1),(2.77,-3.73),(3.12,-6.66),
        (6.62,-8.67),(7.91,-10.36),(2.86,-9.74),(-1.54,-10.72)]
    if p.far:contour=[contour[j] for j in (0,2,6,9,12,14,15,21,23,26,28)]
    cutout(p,contour,COLD,1.367 if p.hi else 1.58,.336 if p.hi else .69,c=c,binding=OXIDE,steps=(4,1,1))
    if p.hi:
        p.t(COLD,(0,19,1.218),16.96,.276,Z,n=(58,26,7),m=(6,4,3))
        def trace(q,rad=.27,mat=ALU):
            p.wire(mat,[(x,19+y,1.229 if hypot(x,y)>12.1 else 1.54) for x,y in q],rad,n=(7,4,3))
        trace([(-7,4.38),(-5.3,3.73),(-2.41,3.84),(.17,5.31),
               (2.44,7.43),(4.14,8.16),(5.17,7.55)],.54)
        trace([(1.22,3.72),(3.57,4.73),(4.7,4.5),(6.4,3.77)],.304,silver)
        trace([(5.53,2.71),(3.55,2.62),(2.37,3.04)],.19,ANTHRACITE)
        trace([(2.6,-3.51),(1,-2.94),(-.33,-1.98)],.246,ANTHRACITE)
        trace([(-6.8,-8.91),(-4,-7),(-2,-6),(.22,-6.34),(3.71,-8.83)],.41)
        p.s(COLD,(-1.28,20.47,1.53),(1.18,1.94,.162),n=(18,9,4),m=(9,6,3))
        p.s(silver,(-7,21,1.54),(2.38,2.39,.38),n=(20,9,5),m=(8,5,3))
        if p.near:
            trace([(5.33,-1.31),(6.06,-1.17),(7.22,-1.35)],.118,ANTHRACITE)
            trace([(6.45,.35),(7.36,.1),(8.19,.51)],.146)
            p.wire(WARM,[(-1.54,19.71,1.648),(-1.91,20.57,1.663),(-1.76,21.4,1.668),
                          (-1.13,21.68,1.637),(-.72,21.36,1.655),(-.87,20.82,1.674)],.142,n=6)
            for j in (-1,0,1):
                p.wire(TIN,[(-7.42+j*.83+.38*sin(.81*i),19.45+i*.52,1.86-.054*(i-3)**2)
                            for i in range(7)],.134,n=6)
            for j in range(6):
                trace([(-5.75+.62*j,4.1),(-4.89+.99*j,5.12+.24*j),
                       (-4.25+.92*j,7.44+.23*j),(-3.69+.85*j,9.16+.09*j)],.247,silver)
            for s in SIGNS:
                pts=[(s*13.34*cos(a),13.34*sin(a)) for a in [i*.094-.85 for i in range(19)]]
                trace(pts,.216)
                for i in range(0,17,3):
                    x,y=pts[i]
                    trace([(x,y),(x+s*1.2,y+.39),(x+s*1.68,y+1.27)],.31)
            for j in range(33):
                a=TAU*j/33
                p.d(TIN,(15.9*sin(a),19+15.9*cos(a),1.258),.33,.216,Z,n=7,bevel=0)
            for j in range(55):
                if 24<=j<=31:continue
                a=TAU*j/55
                p.b(ANTHRACITE,(18.966*sin(a),19+18.966*cos(a),.04),
                   (.18,.17,1.66),0,0,roll=-a*180/pi)
            for i in range(19):
                a=p.rng.uniform(.11,6.2)
                r=p.rng.uniform(1,16.24)
                x,y=r*sin(a),19+r*cos(a)
                chip=p.s("Alloy.Hot" if i%6==0 else dark,(x,y,-1.371),
                    (p.rng.uniform(.68,1.88),p.rng.uniform(.41,.99),.174),n=8,m=4,warp=.074)
                mottled(chip,lambda x,y,z:.84,(.11,.1,.08))
            for j in range(5):
                with p.group(c,Z,31+j*72):
                    p.wire("Alloy.Hot",[(.64*sin(i*3.43+j),19+3.6+i*1.87,-1.389)
                              for i in range(8)],.136,n=5)
            rubs(p,(2,21,1.54),(2.7,1.53),WARM,Z,-47,4)
    for part in p.parts:
        part.transform(lambda x,y,z:(x,max(y,.129),z))


def p_c83e3706(p):
    p.hero=(26,17)
    p.focus((0,131,9),83,-14,16)
    metal="Steel.Lancet"
    rock="Light.Geode"
    glass="Glass.Assay"
    # A narrow twin-rail sample carrier. The light belongs to the vein inside the glass.
    p.r(glass,(0,98,0),14.28,13.21,144,n=(51,24,9),bevel=.31)
    for t in SIGNS:
        with p.group((0,98,0),X,0 if t<0 else 180):
            p.l(metal,O,[(10,0),(14.84,0),(15.74,1.31),(15.73,6.66),
                (14.93,7.13),(14.93,25),(15.58,26),(15.58,30),(11.41,30)]
                if p.hi else [(15.77,0),(15.77,30)],n=(37,20,8))
            if p.hi:
                p.d(WARM,(0,21,0),15.19,2,n=(33,16,5),bevel=0)
                p.d(TREAD,(0,29,0),14.88,5,n=(32,18,4),bevel=0)
                p.d(OXIDE,(0,4,0),15.88,1.22,n=(33,19,4),bevel=0)
                p.r(COLD,(0,30.01,0),15.61,14.08,1.7,n=(35,20,4),bevel=0)
                if t<0:p.b(ANTHRACITE,(0,95,-14.1),(4.41,136,2.04),1,steps=2)
                if p.near:
                    for i in range(18):
                        with p.group(O,Y,20*i):
                            p.b(WARM,(0,13.6,14.86),(1.1,9.7,.66),.46,.12,steps=1)
    for s in SIGNS:
        p.b(COLD,(s*14.21,98,0),(2.71,141,5.11),1.13,steps=(3,1,0))
        if p.hi:
            for y in (33,163):
                p.b(ANTHRACITE,(s*14.1,y,0),(3.48,12.1,9.17),1.42,steps=2)
                p.d(ALU,(s*15.7,y,0),3.52,1.32,X,n=(10,6,3),bevel=0)
    n=p.q(18,12,6)
    rings=[]
    k=p.q(22,11,5)
    for j in range(k):
        row=[]
        for i in range(n):
            a=TAU*(i+.53*cos(3*j)+.18*sin(i*4.5+j*2.6))/n
            r=9.2+1.13*sin(2*a+.84*j)+1.43*cos(5*a+2*j)+.52*cos(3.68*j)
            row.append((r*sin(a),28.1+139.8*j/(k-1)+p.q(2.41,3.8,0)*sin(3.4*i+1.28*j),r*cos(a)))
        rings.append(row)
    core=p.loft(rock,rings,crease=24)
    star_caps(core)
    for j,f in enumerate(core.faces):
        if (3*j+j//n)%13==0:f.mat="Light.Ion"
        elif (j+j//n)%11==3:f.mat=AZURE
    if p.near:
        for i in range(17):
            a=2.376*i
            p.s(rock if i%3 else "Optics.Blue",(9.1*cos(a),33+i*7.71,9.1*sin(a)),
                (2.5,3.4,2.42),n=6,m=4,warp=.075)
        p.r(WARM,(0,195.88,0),12.81,10.35,.55,n=35,bevel=0)
        p.d(ABS,(0,195.92,0),8.9,.85,n=30,bevel=0)
        imprint(p,(0,196.34,0),"27",6.11,ALU,Y,180,.134)


def p_49fe40ad(p):
    p.hero=(32,21)
    p.focus((-43,614,51),642,-20,27)
    silver="Steel.Vault"
    brass="Alloy.Cymbal"
    skin="Resin.Vellum"
    blue="Paint.Bebop"
    def shell(r,h,top):
        p.d(blue,O,r,2*h,Z,n=(44,21,7),bevel=3)
        for s in SIGNS:
            head=skin if top or s==1 else ABS
            disk=p.d(head,(0,0,s*h),r-3,11,Z,n=(38,19,7),bevel=0)
            mottled(disk,lambda x,y,z:.38*max(0,1-hypot(x,y)/r)+.14*sin(x*.05+y*.031),
                (.53,.43,.3))
            if p.far:continue
            p.r(silver,(0,0,s*(h+3)),r+9,r-12,28,Z,n=(39,19,6),bevel=0)
            count=p.q(8 if not top else 6,5,2)
            for j in range(count):
                with p.group(O,Z,360*(j+.5)/count):
                    p.b(ANTHRACITE,(0,r+3,s*h*.59),(19,24,h*.42),4,
                        steps=(0,0,0),edge=0)
                    if p.near:
                        p.d(silver,(0,r+8,s*h*.87),5.91,h*.49,Z,n=8,bevel=0)
                        p.d(COLD,(0,r+9,s*(h+17)),9,16,Z,n=6,bevel=0)
    with p.group(shift=(0,287,0)):
        shell(267,187,False)
    with p.group(O,X,70,shift=(-142,744,18)):
        shell(157,111,True)
    # Adjustable tom holder and a separate boom arm clamped to the shell.
    p.rod(silver,(-39,539,0),(-39,694,0),19,n=(15,8,4))
    p.rod(silver,(-39,649,0),(-156,649,0),17,n=(12,7,4))
    for s in SIGNS:
        p.rod(silver,(s*207,162,-119),(s*312,16,-181),13,n=(10,6,4),bevel=0)
        p.d("Rubber.Case",(s*314,15,-181),21,30,n=(11,6,4),bevel=0)
    # Pedal beater on the playing side, with its felt pad touching the head.
    p.slab(OXIDE,(0,12,358),(117,24,363),17,steps=(2,1,0))
    p.b(PIT,(0,62,212),(125,87,51),5,steps=1)
    scantling(p,ALU,(0,26,516),(0,78,217),88,18)
    p.rod(silver,(0,79,217),(0,261,218),6,n=(11,6,4))
    p.s("Cloth.Kapok",(0,257,216),(29,33,29),n=(15,8,5),m=(7,5,3))
    p.rod(silver,(185,437,-38),(366,489,-38),19,n=(13,7,4))
    p.rod(silver,(352,483,-38),(352,972,-38),13,n=(15,8,4))
    with p.group(O,Z,-9,shift=(352,949,-38)):
        prof=[(9,20),(36,19),(59,9),(78,-12),(131,-24),(196,-33),(219,-35),
              (219,-40),(165,-35),(76,-18),(52,7),(35,13),(9,13)]
        if p.mid:prof=[prof[i] for i in (0,2,3,6,7,9,11,12)]
        if p.far:prof=[(6,20),(218,-32),(218,-46),(6,10)]
        p.l(brass,O,prof,n=(43,22,8),loop=True,crease=49)
        if p.hi:
            p.d(TREAD,(0,19,0),22,14,n=(17,9,4))
            p.d(COLD,(0,29,0),14,14,n=(9,6,3),bevel=0)
            p.b(silver,(0,36,0),(49,12,13),3,steps=1)
            if p.near:
                for rad in (96,126,186):
                    y=-12-(rad-78)*.2264 if rad<131 else -24-(rad-131)*.1384
                    p.r(GILT,(0,y,0),rad,rad-1.98,1.68,n=34,bevel=0)
    if p.hi:
        p.d(TREAD,(0,257,193),56,6,Z,n=(29,14,5),bevel=0)
        p.d(WARM,(0,87,222),13,143,X,n=(15,7,4))
        p.d(TREAD,(0,87,222),23,51,X,n=(16,7,4))
        for x,y in ((-39,573),(352,651),(352,479)):
            p.d(WARM,(x,y,0 if x<0 else -38),23,47,n=(14,8,4))
        if p.near:
            for z in (348,380,412,444):
                p.b(TREAD,(0,109-(z-90)*.174,z),(79,11,7),3,steps=1)


def p_3aa77ba6(p):
    p.hero=(31,17)
    p.focus((-27,74,31),107,-21,21)
    wall=p.b("Stone.Ash",(0,76,-6.1),(178,152,13),3,1.1,steps=(4,2,0))
    p.b("Stone.Plaster",(0,76,.46),(176,151,2.51),2,.71,steps=(4,1,0))
    p.b(ABS,(-32,76,8),(80,119,15),4,1.4,steps=(4,2,0))
    p.b(ANTHRACITE,(-32,76,16),(77,118,12),4,2,steps=(5,2,0))
    p.b("Steel.Lancet",(-32,76,22.4),(74,114,3.53),3,1,steps=(6,2,0))
    p.b(GRIP,(-32,76,24.34),(52,64,4.14),6,steps=(5,2,0))
    p.b(AZURE,(-32,76,26.5),(45,57,3.83 if p.hi else 7.52),4,steps=(6,3,1))
    # A plain white card retained by a clip, with no numbers, stripe or identity details.
    p.b(WARM,(44,104,3.14),(24,29,6),2,steps=2)
    p.b("Resin.Badge",(45,72,6.54),(54,85.6,.97),3.18,.16,roll=4,steps=(8,4,1))
    p.b(COLD,(44,116,6.78),(19,8,5),2,steps=1)
    p.b(ALU,(44,107,8.56),(18,19,2.87),2,steps=2)
    if p.hi:
        p.b("Glass.Assay",(-32,76,28.6),(46,58,2.14),4,steps=(8,3,1))
        p.border(WARM,(-32,76,27),50,61.91,5,1.44,n=(7,5,3),steps=(7,3,1))
        p.border("Light.Ion",(-32,76,28.33),39.4,50.8,4,1.01,n=(7,4,3),steps=(6,2,1))
        p.border("Light.Arc",(-32,76,28.26),22,31,3,.77,n=(6,4,3),steps=(4,2,1))
        for j in range(3):
            p.b("Light.Arc",(-32,71+j*5,28.24),(13-j*2,1.62,1.03),.63,steps=1)
        for y in (26,126):
            p.d(WARM,(-32,y,24.13),3.42,1.54,Z,n=(18,11,5))
            p.screw((-32,y,24.83),2.69,Z,COLD)
        p.d(ANTHRACITE,(44,110,10),4,1.07,Z,n=(21,9,6))
        p.d(COLD,(44,110,10.68),2.44,1.17,Z,n=(21,8,4))
        p.b(PIT,(44,99,9),(15,2.1,3),.8,steps=2)
        p.b(ANTHRACITE,(-32,76,-12.74),(73,95,2.86),4,steps=4)
        if p.near:
            for s in SIGNS:
                p.b(WARM,(-32+s*38.3,75,15),(2.8,97,4),.71,steps=1)
                for j in range(2):
                    p.screw((-32+s*39.59,46+j*60,15),1.76,(s,0,0))
            p.bolts(-32,76,-14,58,71,2.48,axis=BACK)
            for i in range(6):
                p.b(ABS,(-32,56+i*8,-14),(39,3,1.12),1.3,steps=2)
            for j in range(5):
                x=-62.66+.33*j
                scar(p,(x,42+j*6,24.16),8+1.3*j,.59,WARM,roll=82+j)
            rubs(p,(-21.4,45,24.13),(17,8),EDGE,Z,11,5)


def p_f1a02fa9(p):
    p.hero=(25,16)
    p.focus((5,392,18),198,13,14)
    bright="Steel.Vault"
    shell="Steel.Lancet"
    pin=ANTHRACITE
    # Heavy turned base, exposed elbow pivot and an open, tapered metal forearm.
    p.l(CAST,O,[(75,0),(94,0),(96,4),(96,12),(92,16),(78,44),(72,47),(48,47)]
            if p.hi else [(94,0),(94,12),(74,47)],n=(43,24,12),
            bands={2:COLD,4:shell,6:OXIDE})
    p.d(pin,(0,50,0),44,31,n=(23,14,5))
    p.d(bright,(0,84,0),31,91,X,n=(26,13,6))
    if p.hi:
        for s in SIGNS:
            p.d(CAST,(s*46,84,0),22,6,X,n=(18,9,4))
            p.d(COLD,(s*49.1,84,0),11,5,X,n=7,bevel=0)
        p.r(COLD,(0,17.1,0),92.4,88,3.41,n=(43,23,9),bevel=0)
    p.l(ANTHRACITE,O,[(39,94),(47,101),(47,120),(42,137),(33,142)] if p.hi else
        [(39,91),(46,139)],n=(27,14,6),bands={2:shell})
    p.d(CAST,(0,219,0),14,191,n=(16,10,5),bevel=0)
    for i in range(p.q(6,5,3)):
        with p.group(O,Y,360*(i+.33)/p.q(6,5,3)):
            a=(0,127,36.1); b=(0,303,22.9)
            p.rod(bright,a,b,6.21,n=(13,8,4),bevel=0)
            if p.hi:
                m=mix(a,b,.61+.1*cos(3*i))
                p.rod(shell,a,m,11.78,n=(16,8,4))
                p.rod(pin,mix(a,m,.886),m,12.42,n=(11,7,5),bevel=0)
                if p.near:
                    p.rod(OXIDE,mix(a,m,.29),mix(a,m,.33),12.17,n=12,bevel=0)
                    p.wire(TREAD,[(6,139,34),(13,174,33),(14,209,28),
                           (12,259,24),(7,298,16)],2.51,n=6)
    p.d(bright,(0,303,0),32,21,n=(29,13,5))
    p.d(OXIDE,(0,321,0),17,65,X,n=(21,11,4))
    section(p,shell,[(325,0,0,31,15),(349,1,-3,34,19),(376,-1,-4,44,16),
         (395,0,-3,41,12)] if p.hi else [(322,0,0,27,16),(395,0,0,44,12)],
         n=(19,9,6),m=(2,1,1),power=.48)
    if p.hi:
        p.b(pin,(-2,364,11),(59,47,9),8,steps=2)
        p.d(WARM,(0,357,16),13.22,7,Z,n=(18,8,5))
        p.d(COLD,(0,357,20),7.4,6,Z,n=7,bevel=0)
        p.d(ABS,(0,357,23),3,.94,Z,n=6,bevel=0)
    # Individual hinge barrels on all five digits. The fingers flex at unequal angles.
    for i,(x,y,reach,dx) in enumerate(((-34,386,71,-17),(-13,395,88,-8),
                            (10,396,93,6),(32,393,84,15),(32,348,64,48))):
        if i<4:
            pts=[(x+dx*t,y+reach*t,-1+z) for t,z in [(0,0),(.43,2),(.77,8),(1,17+4*sin(i))]]
        else:pts=[(33,349,4),(61,362,12),(79,383,19),(84,404,26)]
        if p.far:
            p.rod(bright,pts[0],pts[-1],8,n=4,bevel=0)
            continue
        if i<4:
            a=(x*.63,338,11)
            b=(x,390 if i else 385,6)
            p.rod(bright,a,b,5.1,n=(10,5,4),bevel=0)
            p.rod(WARM,(x*.58,333,-16),(x,386,-8),4.57,n=(9,5,4),bevel=0)
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            r=9-j*.91
            p.rod(bright,a,b,r-1,n=(11,6,4),bevel=0)
            p.d(pin,a,r+1.21,r*2.26,X,n=(13,6,4),bevel=0)
            if p.near:
                p.d(COLD,a,4.12,r*2.64,X,n=7,bevel=0)
                p.rod(shell,mix(a,b,.3),mix(a,b,.59),r,n=9,bevel=0)
        if p.near:
            p.s(bright,pts[-1],(6.9,7.42,6.9),n=11,m=5)
    if p.near:
        for j in range(8):
            x,z=radial(j,8,59)
            p.d(ANTHRACITE,(x,47,z),4,3,n=6,bevel=0)
        p.t(WARM,(0,115,0),46,2.04,n=25,m=5)


def p_ab7fa529(p):
    # Retain the approved hood, clasp and stand. Replace the seven former satin panels.
    from .r02 import p_ab7fa529 as stand
    stand(p)
    p.parts[:]=[a for a in p.parts if not a.mat.startswith("Satin.") and a.mat!="Cloth.Flax"]
    p.focus((75,360,370),588,24,14)
    for j,dye in enumerate(("Violet","Iris","Marine","Jade","Lemon","Orange","Red")):
        k=j-3
        mat="Gauze."+dye
        n,m=p.q(23,9,4),p.q(10,5,2)
        nodes=[]; coords=[]; yarn=[]; thickness=[]
        for i in range(n):
            v=i/(n-1)
            for h in range(m):
                u=h/(m-1)
                q=u*2-1
                length=1110-17*abs(k)-72*sin(j*2.17)-41*q*cos(k*3.46)
                drop=v*length+v*v*8*sin(q*3.04+k*.68)+v**12*10.5*sin(18*u+j)
                t=drop/1170
                spread=66+117*t**1.14
                x=k*spread+14*sin(10.81*t+k*.57)+117*t*t+53*t*sin(5.57*t+k*.79)
                x+=q*(46+56*t+9*sin(15*t+j))+2.1*sin(7*q+9*t+k)
                y=1237-drop
                # The odd strips lap over their neighbours. All share a slow wind lift.
                z=41+87*(1-exp(-t*14))+276*t*t+84*sin(8*t+1.1)*t-3.74*k*k
                z+=(j%2-.5)*(62+119*t)+59*t*cos(6.7*t+.89*k)
                z+=(17+9*t)*sin(3.7*q+6.8*t+k)+9.41*sin(7.5*q-14*t)+6.6*cos(29*t+3.1*u+k)
                nodes.append((x,y,z))
                coords.append((u,.37*j+drop/229))
                bleach=.11+.21*abs(q)**4+.14*v+.12*sin(3*q+.6*j+v*16)
                stain=(.36+.25*sin(j+17*u))*v**8+.124*cos(t*21+j)*abs(q)**3
                yarn.append(tuple(max(.09,min(1,1-stain*tint-bleach*b)) for tint,b in
                     zip((.84,.98,1.23),(.21,.16,.09))))
                thickness.append((1.37+abs(q)**9*1.21+.22*sin(t*20+k)) if p.hi else 2.9)
        silk=p.put(sheet("voile",mat,nodes,grid(n,m),thickness,colors=yarn,uv=coords,
                    underside=(.93,.88,.85),crease=78))
        facet(silk)
        if not p.near:continue
        for h in range(m):
            # Ends tease out from the actual cut edge, each with its own length and taper.
            first=nodes[(n-1)*m+h]
            x,y,z=first
            pull=p.rng.uniform(8,34)
            a=p.rng.uniform(-9,9)
            p.wire(mat,[first,(x+a*.4,y-pull*.48,z+1.2),(x+a,y-pull,z+3*sin(k+h))],
                   [2.66,1.84,.78],n=3)
        for s in (0,m-1):
            for h in (n-5-s%2,):
                x,y,z=nodes[h*m+s]
                sign=-1 if not s else 1
                p.wire(mat,[(x,y,z),(x+sign*4.5,y-7,z+1.7),(x+sign*7,y-19,z+.4)],
                     [1.83,1.13,.56],n=3)


def p_cf8d9f8c(p):
    from .r02 import p_cf8d9f8c as stop
    stop(p)
    def keep(part):
        if part.mat=="Paper.Umbrella":return False
        if part.mat=="Paper.Aged":
            stamp(part,"Print.CoachStop",(316,1311,50.5),422,474)
        if part.name.endswith(".panel") and all(1080<y<1550 and 45<z<66
                for x,y,z in part.vertices):return False
        return True
    p.parts[:]=[a for a in p.parts if keep(a)]
    p.focus((-94,793,591),744,16,27)
    # The existing ribs are radial in the frame of the tilted stave.
    with p.group(O,X,28,shift=(-240,139,-148)):
        paper="Paper.Oiled"
        levels=[(18,982),(111,968),(217,927),(301,885),(386,835),
                (432,789),(476,742),(514,695),(544,659)]
        if p.mid:levels=[levels[i] for i in (0,2,4,6,8)]
        if p.far:levels=[levels[i] for i in (0,4,8)]
        n=p.q(80,40,12)
        nodes=[];uv=[];thick=[];poly=[]
        for k,(r,y) in enumerate(levels):
            for j in range(n):
                a=j*TAU/n
                tuck=.5-.5*cos(20*a)
                u=r/544
                d=r-(6*tuck+4.6*sin(11*a))*u**4
                h=y-tuck*u*(13+2.5*cos(6*a)+3.6*sin(9*a+r*.054))
                edge=1 if k==len(levels)-1 else 0
                nodes.append((d*cos(a),h,d*sin(a)))
                uv.append((.5+.467*d*cos(a)/544,.5+.467*d*sin(a)/544))
                thick.append((3.97+edge*1.91+1.4*(1-tuck)) if p.hi else 9)
                if k:
                    t=(k-1)*n+j
                    q=(k-1)*n+(j+1)%n
                    poly.append((t,t+n,q+n,q))
        skin=p.put(sheet("parasol",paper,nodes,poly,thick,edge="Paper.Splice",
            underside=(.74,.6,.49),uv=uv,crease=67))
        facet(skin)
        if not p.near:return
        # Splices follow the fitted surface. The underside of each patch grips the old sheet.
        for j,i,w,h in ((12,3,4,3),(28,5,4,3),(60,3,3,3)):
            pts=[]
            for row in range(i,i+h):
                for col in range(j,j+w):
                    u=row*n+col
                    inner=skin.vertices[u]
                    outer=skin.vertices[u+len(nodes)]
                    pts.append(add(outer,mul(unit(sub(outer,inner)),.85)))
            patch=p.put(sheet("patch","Paper.Splice",pts,grid(h,w),2.88,edge="Timber.Scrape"))
            facet(patch)
            mottled(patch,lambda x,y,z:.27+.22*cos(y*.31),(.61,.39,.31))
        for j in (4,12,16,20,24,28,40):
            for i in (j%3+4,):
                tip=nodes[i*n+j]
                p.s("Glass.Vial",add(tip,(0,3.31,0)),(8.5,5.51,6.82),n=6,m=3)
        for j in (22,31,47):
            t=nodes[-n+j]
            p.wire("Paper.Splice",[t,add(t,(3,-6,2)),add(t,(3,-13,4))],
                   [2.51,2,1],n=4)


def p_154353ac(p):
    from .r02 import p_154353ac as station
    station(p)
    p.hero=(24,31)
    p.focus((983,476,852),3840,18,43)
    # Keep the concrete stop, lamp and rail chairs. Rebuild the entire tidal section.
    def keep(part):
        if part.mat in ("Water.Lagoon","Water.Shingle","Water.Crest","Light.Wave"):return False
        if max(y for x,y,z in part.vertices)<400:return False
        return True
    p.parts[:]=[a for a in p.parts if keep(a)]
    for z in (330,1570):
        p.b(PIT,(0,291,z),(7515,163,79),0,0,steps=0)
        if p.hi:
            p.b(COLD,(0,355,z),(7516,58,112),17,5,steps=(2,1,0))
            p.b(CAST,(0,228,z),(7516,24,196),0,0,steps=0)
    for j in range(-5,6) if p.hi else (-3,3):
        x=666*j
        p.slab("Timber.Salt" if j%3==1 else "Timber.Drift",(x,166,940),
               (218,139,2182),0,0,steps=0,roll=1.4*cos(j))
        if p.near and j%2==0:
            for z in (330,1570):
                p.slab(CAST,(x,239,z),(201,49,267),0,0,steps=0)
                if j==0:
                    for t in SIGNS:p.d(PIT,(x,270,z+t*105),28,35,n=5,bevel=0)
    m=p.q(45,25,12)
    def contour(i):
        a=i*TAU/m
        r=1+.049*cos(a*7+.74)+.075*sin(3*a+.37)+.021*cos(13*a)
        return (4610*supercos(cos(a),.68)*r,2723*supercos(sin(a),.68)*r)
    outline=[contour(i) for i in range(m)]
    def wave(x,z):
        return 422+9*sin(z*.0076+1.13*sin(.0026*x))+8.4*sin(.0049*x+.0068*z)+4.2*sin(.015*z+.002*x)
    def point_at(i,t,y):
        u,v=outline[i]
        x,z=u*t,v*t
        h=wave(x,z) if y is None else y
        return (x,h,z)
    def rings(levels):
        return [[point_at(i,w,h) for i in range(m)] for w,h in levels]
    bed=p.loft("Earth.Littoral",rings([(.94,0),(.985,33),(1,124)] if p.hi else
            [(.948,0),(1,131)]),crease=51)
    star_caps(bed)
    mottled(bed,lambda x,y,z:.72*max(0,1-y/129),(.41,.34,.28))
    levels=[(.997,112),(1,353),(.999,None),(.85,None),(.71,None),(.57,None),
            (.43,None),(.29,None),(.14,None)]
    if p.mid:levels=[levels[i] for i in (0,2,4,6,8)]
    if p.far:levels=[levels[i] for i in (0,2,6)]
    water=p.loft("Water.Shallows",rings(levels),crease=52,
          bands={i:"Water.Slice" for i in range(2 if p.near else 1)})
    star_caps(water)
    facet(water)
    for f in water.faces:
        if f.mat!="Water.Shallows":continue
        if max(water.vertices[i][1] for i in f.ids)<160:f.mat="Water.Slice"
        else:f.uv=[(.5+water.vertices[i][0]/11000,.5+water.vertices[i][2]/6800) for i in f.ids]
    if p.far:return
    pebble=("Stone.Basalt","Stone.Lime","Stone.Shale","Stone.Tuff")
    for j in range(p.q(24,7,0)):
        x=p.rng.uniform(-3370,3370)
        z=p.rng.choice((p.rng.uniform(1925,2240),p.rng.uniform(488,1380),
                      p.rng.uniform(-147,153)))
        r=p.rng.uniform(42,142)
        h=p.rng.uniform(31,73)
        p.s(pebble[j%4],(x,125,z),(r,h,r*.68),n=(6,5,3),m=3,warp=.073)


def p_591f6063(p):
    p.hero=(38,24)
    p.focus((0,715,36),654,13,57)
    iron="Iron.School"
    wood="Timber.Desk"
    dark="Timber.Mortise"
    scuff="Timber.Scrape"
    nick="Timber.Incision"
    # One casting on each side. The flared saddle bolts to the desk box, and the
    # narrow web divides into two curved, splayed legs with a hollow arch between them.
    half=[(175,9),(177,22),(163,29),(143,50),(106,98),(68,153),(42,212),
          (32,276),(30,378),(43,441),(71,482),(116,509),(166,521),(177,529),
          (165,539)]
    if p.far:half=[half[i] for i in (0,4,6,8,10,14)]
    arch=[(-134,10),(-109,47),(-62,98),(-23,121),(1,125),(31,117),(72,88),(113,39),(134,10)]
    if p.far:arch=[arch[i] for i in (0,2,4,6,8)]
    shape=half+[(-u,v) for u,v in half[::-1]]+arch
    for s in SIGNS:
        x=s*262
        bracket=cutout(p,shape,iron,x,24,.013,steps=(3,1,1),axis=X,binding=OXIDE)
        mottled(bracket,lambda x,y,z:.83*exp(-y/86)+.28*exp(-((y-184)/41)**2),
                (1.83,1.17,.82))
        p.slab(iron,(x,542,0),(63,18,391),9,2,steps=(3,1,0))
        for t in SIGNS:
            z=164*t
            p.slab(iron,(x,8,z),(68,16,103),18,3,steps=(3,1,0))
            if p.hi:
                p.d(WARM,(x,17,t*196),10,4,n=(12,7,4),bevel=0)
                p.d(CAST,(x,21,t*196),6.7,9,n=6,bevel=0)
                p.d(OXIDE,(x,531,t*172),11,9,n=(9,7,3),bevel=0)
                if p.near:
                    # The bead is integral with the casting and flattens at the foot.
                    line=[(x+s*11,y,t*z) for z,y in ((159,16),(144,34),(100,90),
                            (66,138),(34,192),(22,251),(18,364),(23,416),
                            (43,467),(78,500),(119,519),(155,531))]
                    p.wire(iron,line,5.26,n=5)
                    p.screw((x,527,t*172),6,(0,-1,0),PIT)
        if p.hi:
            p.d(iron,(x,184,0),41,37,X,n=(17,11,5))
            p.d(CAST,(x+19*s,184,0),22,7,X,n=(15,9,4),bevel=0)
            p.d(WARM,(x+24*s,184,0),14,13,X,n=6,bevel=0)
            if p.near:
                p.b(iron,(x+12*s,347,0),(18,209,7),8,axis=X,steps=2,edge=0)
                p.d(WARM,(x+30*s,184,0),8,4,X,n=8,bevel=0)
                for y in (235,471):
                    p.d(OXIDE,(x+12*s,y,0),13,7,X,n=12,bevel=0)
                    p.screw((x+15*s,y,0),6,(s,0,0),CAST)
    p.d(OXIDE,(0,184,0),14,539,X,n=(14,9,5))
    if p.hi:
        p.d(CAST,(0,184,0),14.83,263,X,n=(18,9,4),bevel=0)
        for s in SIGNS:p.d(iron,(s*234,184,0),21,36,X,n=(11,7,5),bevel=0)
    # Wooden case with a finger notch and a fixed rear hinge rail.
    p.slab(dark,(0,558,-2),(611,24,413),6,3,steps=(2,1,0))
    for s in SIGNS:
        flank=p.b(wood,(297*s,625,0),(409,153,25),6,axis=X,steps=(3,1,0))
        flank.transform(lambda x,y,z:(x,y-z*.0558*max(0,(y-550)/151.5),z))
        if p.hi:
            for t in SIGNS:
                for y in (585,661):
                    p.d(dark,(s*309.6,y-8*t,t*176),6.2,3.36,X,n=(8,6,4),bevel=0)
    p.b(dark,(0,631,-194),(582,160,21),4,0,steps=(2,1,0))
    if p.hi:
        cutout(p,[(-291,553),(-291,678),(-282,685),(-92,685),(-71,684),
           (-56,676),(-43,665),(0,663),(43,665),(56,676),(71,684),
           (92,685),(281,685),(291,678),(291,553)],wood,193,23,.005,steps=1)
        p.b(nick,(0,674,172),(145,39,25),11,0,steps=(1,0,0))
    else:p.b(wood,(0,615,196),(576,132,22),0,0,steps=0)
    with p.group((0,704,0),X,3.2):
        p.slab(wood,(0,713,-185.5),(654,36,77),11,3,steps=(3,1,0))
        for s in SIGNS:p.slab(dark,(s*274,701,21),(54,15,349),0,0,steps=0)
        # The nib channel is carved into the top plank. Inner rings descend into the groove.
        def rect(y,w,h,r,z):
            return [(x,y,z+q) for x,q in rounded_rect(w,h,r,p.q(5,2,0))]
        profile=[(702,642,354,11,40),(704,653,365,14,40),(708,658,370,17,40),
            (724,658,370,17,40),(729,653,365,14,40),(731,645,357,12,40),
            (731,386,28,13,177),(730,382,24,11,177),(726,377,19,9,177),
            (723,369,10,4.8,177),(722.4,363,4,1.8,177)]
        if p.mid:profile=[profile[j] for j in (0,2,3,5,6,8,10)]
        if p.far:profile=[profile[j] for j in (2,5,6,10)]
        lid=p.loft(wood,[rect(*q) for q in profile],crease=43,weighted=True,
            caps=(wood,dark))
        for f in lid.faces:
            vs=[lid.vertices[j] for j in f.ids]
            if min(v[1] for v in vs)>730.99:
                f.mat="Timber.Classroom"
                f.uv=tuple((.5+x/658,(z+145)/370) for x,y,z in vs)
            elif all(abs(x)<194 and z>162 for x,y,z in vs):f.mat=dark
        if p.hi:
            for x in (-211,211):
                with p.group((x,731,-146),Y,90):hinge(p,(x,731,-146),42,59,OXIDE,Y)
            if p.near:
                for j in range(6):
                    scar(p,(-216+11*j,731,105+p.rng.uniform(-21,21)),p.rng.randrange(14,48),
                         p.rng.uniform(.94,2.16),scuff if j%4 else nick,Y,43+j)
                for j in range(4):
                    scar(p,(230+11*j,731,87),32,2.58,nick,Y,87-2*j)
                scar(p,(246,731,87),51,2.14,nick,Y,12)
                rubs(p,(-252,731,-57),(96,23),scuff,Y,6,3)
                for x in (-284,281):
                    rubs(p,(x,731,203),(49,11),scuff,Y,-6,2)
                for s in SIGNS:p.d(dark,(s*291,731,-190),6.33,2.05,n=11,bevel=0)
