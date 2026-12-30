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
    metal="Alloy.Tin"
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
        p.t(WARM,(0,105.69,0),22.5,.85,n=(51,20,6),m=(7,4,3))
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
    p.s("Cloth.Kapok",(0,155,0),(354,129,174),n=(21,14,6),m=(7,5,3),warp=.05)
    def cloth(u,v):
        return (598*(u-.5)+13*sin(8*v),255-74*(u-.5)**2+56*exp(-((u-.22)/.18)**2)+
              17*sin(19*u+3*v)+27*cos(10*v-3*u),255*(v-.5)+9*sin(4*u+9*v))
    p.skin("Cloth.Muslin",cloth,(9,6,3),(15,10,5),7.3,edge="Cloth.Flax")
    if p.hi:
        p.wire("Cloth.Flax",[cloth(i/22,1) for i in range(23)],4.45,n=(6,4,3))
        p.s("Cloth.Kapok",(201,259,-6),(126,66,159),n=(19,11,5),m=(9,6,3),warp=.074)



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
    if p.far:return
    with p.group(scale=(1.32,1,1)):
        p.r(WARM,(0,219,0),11.4,7.44,12,n=(27,14,6))
        p.r(PIT,(0,213,0),10.8,8.21,4,n=(25,11,6))
    p.slab("Timber.Oiled",(0,246,0),(21,3,16),6,steps=3)
    p.slab(ANTHRACITE,(0,247,0),(3,2,14),1,roll=3.4,steps=2)
    for s in SIGNS:
        p.d(PIT,(0,233,s*13.5),5,2,Z,n=(16,7,3))
        if p.near:
            rubs(p,(0,239,13.48),(14,2.83),EDGE,Z,19,4)
            rubs(p,(-51.48,233,2),(15,10),WARM,mul(X,-1),43,7)
            p.s(WARM,(s*3,21,11.32),(2.32,2.33,1.11),n=11,m=6)
    if p.near:
        for j in range(6):
            with p.group(O,Y,22+j*54):
                p.s("Hide.Charred",(0,176+j*4,9.1),(.76,2.53,.83),n=9,m=5)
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
    if p.far:profile=[profile[k] for k in (1,2,4,5,9,12,14,17,18)]
    p.l(glass,O,profile,n=(55,27,9),crease=47)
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
    with p.group(O,Y,22):
        for j in range(8):
            p.b(ABS,(-1.91,5.56+j*2.58,11.39),(2.7 if j%2 else 4.11,.26,.64),.024,0,steps=0)
    if p.near:
        # In-house stock mark, no product lettering.
        for j,letter in enumerate("V07"):
            imprint(p,(0,17.11-3.93*j,11.53),letter,2.98,ANTHRACITE,Z,0,.138)
        for j in range(24):
            a=j*TAU/24
            with p.group(O,Y,j*15):
                p.b(COLD,(0,39.51,9.62),(.61,.95,.36),.132,steps=1)
        for j in range(7):
            x=7*sin(j*1.32)
            p.s("Glass.Cornea",(x,27.16,6*cos(j)),(.46,.24,.43),n=9,m=4)

