"""Eleventh revision. Sculpted surfaces and assemblies for the crocodile and the time machine."""
from metalwork import *


# The waterline is the reference plane for everything in the cistern.
def pool_edge(t):
    a=(t+pi)%TAU-pi
    if abs(a)<=pi/2:
        return (539*sin(a*68/90),281-539*cos(a*68/90))
    w=sin(a*7)*.032+sin(a*11)*.02+.017*cos(a*16)
    return (539*sin(radians(68))*sin(a),281-539*cos(radians(68))-157*cos(a)*(1+w))


def pool_depth(x,z):
    # A low bow wave and ripples falling away from the back and throat.
    u=z-.31*x+17
    d=hypot((x-202)*.46,u)
    a=hypot((x-11)*.34,u)
    return (103+.66*sin(x*.053+z*.033)+.56*sin(z*.156+x*.018)
            +1.78*cos(.35*d)*exp(-((d-62)/39)**2)
            +1.63*sin(.306*a)*exp(-((a-111)/64)**2))


def cistern(p):
    p.hero=(13,31)
    p.focus((286,128,65),271,30,21)
    wall,block,wet="Stone.Cistern","Stone.Cap","Stone.Moss"
    count=p.q(48,30,16)
    for water in (False,True):
        mat="Water.Cistern" if water else wall
        part=Part("water" if water else "lining",mat,61)
        cut="Water.Deep" if water else wall
        fn=pool_depth if water else lambda x,z:25
        first=part.vertex((0,22 if water else 0,0))
        head=[first]
        rings=p.q(8,4,1) if water else 1
        for i in range(rings+1):
            row=[]
            for j in range(count):
                x,z=pool_edge(TAU*j/count)
                k=(1 if water else 1.001)*(1-(max(1,i)-1)/rings)
                h=(22 if water else 0) if not i else fn(k*x,k*z)
                row.append(part.vertex((x*k,h,z*k)))
            stitch(part,head,row,cut if i<2 else mat)
            head=row
        stitch(part,head,[part.vertex((0,fn(0,0),0))],mat)
        p.put(part)
    # Mortared backing extends under every individual voussoir.
    def masonry(mat,angles,profile,n):
        a,b=angles
        sections=[]
        for j in range(n+1):
            t=radians(a+(b-a)*j/n)
            sections.append([(r*sin(t),y,281-r*cos(t)) for r,y in profile])
        return p.loft(mat,sections,crease=49)
    fm=[(509,2.3),(594,0),(594,137),(509,137)]
    if p.far:
        masonry(block,(-68,68),[(512,2.3),(605,0),(605,180),(512,180)],10)
        return
    masonry(wet,(-67.8,67.8),fm,p.q(18,13,8))
    for j in range(11):
        lo=68*(2*j/11-1)
        height=174+5*sin(j*4)-7*(j in (2,9))
        ht=height-9
        pc=[(500,102),(508,91),(598,91),(611,109),(610,ht+2),
            (601,height),(517,height-2),(502,ht-6)]
        if p.mid:pc=[(500,97),(608,97),(608,height),(504,height-3)]
        b=masonry(block,(lo+.18,lo+136/11-.21),pc,3 if p.near else 2)
        for k,(x,y,z) in enumerate(b.vertices):
            end=k//len(pc) in (0,3)
            wear=(4 if end else 2.3)*sin(j*52+k*37.58)
            b.vertices[k]=(x+wear*.36,y+wear-7*(k==6 and j in (0,4,8)),z-wear*.32)
            b.colors[k]=((.91-.14*cos(13*j)),(.92-.12*cos(13*j)),(.91-.14*cos(13*j))) if y>125 else (.39,.44,.36)
        if p.near:
            for f in b.faces:
                if max(b.vertices[k][1] for k in f.ids)<121:f.mat=wet


def p_11392a42(p):
    cistern(p)
    dorsal="Reptile.Olive"
    dark="Reptile.Keel"
    light="Reptile.Jaw"
    # The tail bends away into deeper water. The raised crown stays nearly horizontal.
    body=[(-401,51,70,2.3,1.8),(-385,54,39,10,7),(-344,72,-19,16,10),
          (-274,85,-78,28,18),(-191,87,-105,37,30),(-115,85,-91,44,48),
          (-76,85,-64,46,61),(-32,82,-42,51,70),(31,82,-19,52,71),
          (98,83,7,47,58),(139,91,23,39,47),(167,99,34,33,42),(207,108,47,27,37)]
    if p.far:body=body[::2]
    trunk=section(p,dorsal,body,axis=X,n=(18,11,6),m=(3,1,1),power=.89,crease=69)
    for i,(x,y,z) in enumerate(trunk.vertices):
        v=min(1,max(0,(105-y)/39))
        band=.98-.53*max(0,cos(.109*x+.033*z+.055*y))**2
        trunk.colors[i]=(band,band,.96*band+.04)
        if v>.86:trunk.colors[i]=(.73,.72,.64)
    # Lower and upper jaws meet along a sinuous lip.
    top=[(168,114,33,11,31),(195,124,40,20,45),(222,126,48,19,48),
         (242,124,55,17,44),(262,121,62,12,36),(289,119,70,10,31),
         (312,117,78,11.5,28),(337,118,86,10,25),(358,120,92,10,23),
         (371,121,96,9,20),(379,122,98,5.8,12),(381,121,99,4.7,4)]
    if p.far:top=top[1::2]
    section(p,dorsal,top,axis=X,n=(18,11,6),m=(3,1,1),power=.69,crease=71)
    if p.far:return
    jaw=[(186,102,39,12,33),(219,99,47,16,42),(260,98,61,12,33),
         (289,100.4,70,9.15,29.86),(315,98,78,8.8,25),(344,102,88,7.7,22),
         (368,106,96,6.8,18),(376,109,97,4.4,8)]
    chin=section(p,light,jaw,axis=X,n=(12,8,4),m=(2,1,1),power=.75,crease=64)
    for i,(x,y,z) in enumerate(chin.vertices):
        pigment=.94-.57*max(0,sin(.27*x+.48*y))**2
        chin.colors[i]=(pigment,pigment,pigment)
    # Overlapping rows of osteoderms with a raised point towards the tail.
    def keel(x,y,z,l,w,h):
        strips=[]
        for t,height,f in [(0,-.26,1),(.21,.26,.84),(.22,.89,.225)]:
            strips.append([(x-l*t+u*l*f,y+h*(height+.21*(-u)),z+w*j*f)
                           for u,j in ((-1,.57),(.82,.93),(1,-.83),(-.8,-.76))])
        a=p.loft("Reptile.Scute",strips,crease=66)
        for k in range(8,12):a.colors[k]=(1,.97,.83)
    for x,y,z,h,w in loft_spline(body,3 if p.near else 2)[5:-2:2]:
        for d in ((-.57,-.19,.19,.57) if p.near and w>33 else (-.24,.24)):
            if p.near:
                keel(x,y+h*(1-d*d)**.44-2,z+w*d,16 if x<30 else 13.7,
                     max(3,w*.203),9.6 if x<0 else 6.8)
            elif w>20:
                p.s(dark,(x,y+h-1,z+w*d),(18,6,8),n=5,m=3,warp=.081)
    for s in SIGNS:
        # A webbed rear foot and a loosely folded foreleg beneath the surface.
        for x,y,z,m in ((-79,81,-65,-1),(115,91,12,1)):
            a=(x,y,z+39*s)
            b=(x+27*m,y+8,z+90*s)
            c=(x-32,y-24,z+108*s)
            p.wire(dorsal,[a,b,c],[22,16,9],n=(9,5,3))
            if p.near:
                p.s(light,c,(17,7,12),n=9,m=4)
                for j in (-1,0,1):
                    p.wire(dark,[c,add(c,(-18,1,j*9)),add(c,(-31+abs(j)*5,0,j*15))],[3.8,2.2,.49],n=5)
        # The nostril opens just above the water. A pale eye lies under a bony brow.
        p.s(dark,(361,128,93+11*s),(11,5.7,8),n=(13,7,3),m=(6,4,3))
        p.s(INK,(363,132.6,93+12*s),(4.6,1.41,2.55),n=(10,6,4),m=(4,3,2))
        p.s(dorsal,(230,139,51+28*s),(28,18,18),n=(16,9,5),m=(8,5,3),warp=.049)
        eye=(235,144,51+41*s)
        p.s("Glass.Obsidian",eye,(10,9.6,8),n=(13,8,3),m=(7,4,2))
        p.s("Reptile.Iris",add(eye,(2.6,1.8,5.9*s)),(7.1,7.3,3.1),n=(13,8,3),m=(6,5,2))
        p.s(INK,add(eye,(3.1,2.25,8.61*s)),(1.3,6.2,.77),n=(10,6,4),m=(6,3,3))
        if p.near:
            p.s("Glass.Milk",add(eye,(4.6,5.1,8.62*s)),(.92,.88,.57),n=7,m=4)
            p.curve(dark,[(211,138,53+39*s),(218,157,53+47*s),(239,165,54+39*s),
                          (259,130,60+34*s)],(5.8,3.2),n=7,k=10)
            p.curve(dark,[(223,139,51+41*s),(231,130,53+43*s),(239,134,54+42*s),
                          (249,141,55+38*s)],(2.8,2.2),n=6,k=8)
            p.curve(dorsal,[(243,136,54+22*s),(272,126,66+16*s),(314,124,78+13*s),
                            (342,126,86+11*s)],(6.2,1.6),n=7,k=9)
        rim=loft_spline(top,3)
        lip=[(x,y-h*.78,z+w*.83*s) for x,y,z,h,w in rim[4:-1]]
        p.wire("Reptile.Shade",lip[::p.q(2,3,4)],1.74,n=(5,4,3))
        if p.near:
            for j,(x,y,z,h,w) in enumerate(rim[11:-3]):
                if j%2:continue
                v=(x,y-h*.60,z+.892*w*s)
                p.wire("Reptile.Tooth",[v,add(v,(.44,-2,.29*s)),
                     add(v,(-1.2,-(8.8 if j in (2,8,16) else 5+j%3),-.83*s))],[1.93,1.63,.26],n=5)
            for i in range(8):
                k=6+(i*11)%24
                x,y,z,h,w=rim[k]
                p.s(dark,(x+2,y+.77*h,z+s*.74*w),(2+i%3,2.1,2.6),n=5,m=3)


BRONZE="Bronze.Dial"
LIP="Bronze.Lip"
RIB="Bronze.Rib"
PATINA="Bronze.Patina"


def rotor_lenses(p,radius,count,pitch,phase):
    """Clockwise, twisted lens sectors captured between two brass races."""
    r=radius
    ri=r*.48
    g=r/838
    if p.far:
        p.r("Glass.Bullion",O,r,ri,72,Z,n=13)
        return
    p.r(BRONZE,O,r,r-24,59,Z,n=(32,24,12),bevel=0)
    p.r(PATINA,O,ri+39,ri,84,Z,n=(24,18,11),bevel=0)
    if p.near:
        p.r(LIP,(0,0,36),ri+22,ri-7,23,Z,n=22,bevel=0)
        p.r(LIP,(0,0,-28),r-9,r-35,19,Z,n=30,bevel=0)
    for j in range(count):
        c0=(j+phase)*TAU/count
        ring=[]
        rib=[]
        for i in range(p.q(5,3,2)):
            u=i/p.q(4,2,1)
            d=ri+26+(r-ri-41)*u
            c=c0+pitch*(.5-cos(u*pi)*.5)
            arc=(.47-.17*u)*TAU/count
            dz=73*g*sin(pi*u)
            def place(a,h):
                q=d*cos(arc) if a==0 and u==1 else d
                return (sin(c+arc*a)*q,cos(c+arc*a)*q,dz-22*g*a+h*g)
            ring.append([place(a,h) for a,h in ((-1,-11),(-1,11),(0,26),(1,12),(1,-12),(0,-18))]
                        if p.near else [place(a,h) for a,h in ((-1,-15),(-1,15),(1,15),(1,-15))])
            rib.append(place(-1.01,4))
        crystal="Glass.Bullion" if j%3==1 else "Glass.Swept"
        part=p.loft(crystal,ring,crease=62,caps=(RIB,RIB))
        if p.near:
            for i,f in enumerate(part.faces[:-2]):
                if i%6==3:f.mat="Glass.Selvedge"
            p.wire(LIP,rib,[15,10,8,9,13],n=4)
            axis=(sin(c),cos(c),0)
            p.d(RIB,mul(axis,r-12),25,83,Z,n=6,bevel=0)
            p.l(LIP,add(mul(axis,r-12),(0,0,41.5)),[(15,-4),(9,8)],Z,n=6)
        else:
            for i,f in enumerate(part.faces[:-2]):
                if not i%4:f.mat=LIP
    # Three broad spokes transmit the load to the central bearing.
    for j in range(3):
        with p.group(O,Z,j*120+22):
            p.b(BRONZE,(0,ri*.52,-22),(46,ri*.99,33),0,0,steps=0)
            if p.near:
                p.b(RIB,(0,ri*.55,-2),(17,ri*.86,13),0,0,steps=0)
    p.l(PATINA,O,[(r*.095,-88),(r*.14,-44),(r*.14,35),(r*.093,58)],Z,
        n=(16,9,6),bands={1:LIP})
    if p.near:raised(p,(0,0,56),r*.074,Z,LIP,n=16,d=.54)


def chairback(p):
    hide="Hide.Tufted"
    p.hull(RIB,[(518,538,147,33,0,-333),(1051,526,145,39,0,-401),
                (1277,468,140,36,0,-436)],steps=(3,1,0))
    if p.far:
        p.b(hide,(0,934,-310),(550,690,198),0,steps=0)
        return
    with p.group((0,919,-312),X,-8):
        # Leather drawn in at the tacks. The perimeter follows a stuffed roll.
        def tuft(u,v):
            x=(u-.5)*512
            y=566+733*v
            j=round((y-654)/126)
            dx=x-120*(round(x/120+(j%2)*.5)-(j%2)*.5)
            dy=y-(654+j*126)
            dip=24*exp(-((dx/34)**2+(dy/32)**2))
            seam=3.1*exp(-((abs(dx)-abs(dy))*.13)**2)
            z=-246+25*sin(pi*u)*sin(pi*v)-dip-seam
            z-=34*(abs(2*u-1)**7+abs(2*v-1)**9)
            return x*(1-.112*v**4),y-46*v**4*(2*u-1)**4,z
        seat=p.skin(hide,tuft,(15,8,2),(11,6,2),69,edge="Hide.Saddle")
        if p.near:
            for j in range(5):
                for i in range(-1,2+j%2):
                    x,y,z=tuft(.5+120*(i-.5*(j%2))/512,(88+j*126)/733)
                    p.l(LIP,(x,y,z),[(13,10),(8,57)],Z,n=6)
        for s in SIGNS:
            rim=[tuft(.035 if s<0 else .965,j/9) for j in range(10)]
            p.wire("Hide.Saddle",rim,29,n=(7,5,3))
            if p.near:
                for j,pt in enumerate(rim[1:-1]):
                    p.l(LIP,add(pt,(10*s,0,22)),[(8,-3),(4,9)],Z,n=6)
    p.hull(hide,[(505,545,521,57,0,-74),(552,606,580,72,0,-74),
                   (628,590,571,71,0,-74),(649,509,492,61,0,-86)],steps=(5,2,0))
    if p.near:
        p.border(LEATHER,(0,576,-74),604,578,71,6,Y,n=5,steps=3)


def p_a192ae30(p):
    p.hero=(52,20)
    p.focus((298,833,22),844,37,22)
    # Two tilted rotor bearings rise from a low riveted steel bed.
    p.hull(CAST,[(0,861,1438,164,0,-71),(55,931,1485,177,0,-71),
                 (136,819,1389,124,0,-65)],steps=(5,2,0),bands={1:PATINA})
    p.slab(BRONZE,(0,138,-69),(724,68,1339),149,13,steps=(3,1,0))
    with p.group(O,X,-17,shift=(0,860,-729)):
        rotor_lenses(p,838,12,.297,.18)
    with p.group(O,X,44,shift=(0,485,804)):
        rotor_lenses(p,548,9,-.29,.47)
    p.l(PATINA,(0,0,-78),[(261,155),(229,256),(164,327),(244,467),(287,476)],
        n=(16,11,5),bands={0:RIB,2:CAST,3:LIP})
    p.slab("Hide.Saddle",(0,485,-77),(638,66,597),88,steps=(3,1,0))
    chairback(p)
    if p.far:
        for s in SIGNS:p.b(BRONZE,(s*334,672,16),(129,360,398),0,steps=0)
        return
    for s in SIGNS:
        p.d(PATINA,(s*310,149,-81),43,1247,Z,n=(10,5,4),bevel=0)
        # Cradles at the foot of both rings, oil lines and steam-bent handrails.
        p.beam(BRONZE,(s*313,154,-426),(s*553,303,-546),56,50,edge=0)
        p.beam(BRONZE,(s*323,161,277),(s*381,202,487),61,61,edge=0)
        p.curve(BRONZE,[(s*346,149,-371),(s*376,189,-369),(s*346,520,-366),
                    (s*346,732,-284),(s*346,819,-224),(s*346,790,137),
                    (s*348,749,183),(s*360,666,276),(s*384,318,204),(s*335,150,179)],
                    26,n=(7,5,4),k=(4,3,2))
        p.b("Hide.Saddle",(s*342,776,-77),(92,66,349),27,7,steps=(3,1,0))
        p.d(PATINA,(s*354,814,148),91,93,Z,n=(18,9,4),bevel=0)
        if p.near:
            p.r(LIP,(s*354,814,194),93,77,22,Z,n=17,bevel=0)
            d=p.d("Light.Parchment",(s*354,814,199),77.3,7,Z,n=17,bevel=0)
            stamp(d,"Print.Escapement",(s*354,814,201),158,158)
            p.d("Glass.Swept",(s*354,814,208),81,7,Z,n=15,bevel=0)
            p.curve(PATINA,[(s*356,805,87),(s*533,1004,121),(s*512,174,194),
                    (s*390,122,-212)],16,n=5,k=9)
            p.curve(LIP,[(s*366,835,93),(s*522,941,91),(s*522,227,160),
                    (s*392,103,-180)],9,n=5,k=8)
            p.curve(LIP,[(s*381,178,-252),(s*397,188,-461),(s*570,374,-577),
                    (s*693,483,-606)],16,n=6,k=9)
            for j in range(5):
                p.d(RIB,(s*313,152,j*218-492),48,18,Z,n=7,bevel=0)
    if p.near:
        p.d(RIB,(358,748,-232),64,165,X,n=16,bevel=0)
        p.rod(LIP,(407,748,-238),(411,998,-100),13,n=10,bevel=0)
        p.s("Timber.Walnut",(411,1002,-98),(34,42,34),n=10,m=6)
        p.r(BRONZE,(438,748,-232),64,42,28,X,n=19,bevel=0)
        p.rod(BRONZE,(-343,804,142),(-231,935,161),11,n=7,bevel=0)
        p.s("Glass.Bullion",(-231,936,161),(32,39,32),n=9,m=6)

