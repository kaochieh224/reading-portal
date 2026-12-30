"""Second revision. Twelve signature film props."""
from metalwork import *


def p_dc580713(p):
    """Stacked optical unit, with the luminous core physically behind the fish-eye glass."""
    p.hero=(19,9)
    p.focus((0,147,41),147,-14,12)
    h=144
    p.b(ANTHRACITE,(0,171,-10),(120,342,37),4)
    p.b(COLD,(0,171,8),(118,340,6.1),2.6)
    p.b(INK,(0,206,11),(111,262,4.4),1.71)
    # Receiver, nameplate and speaker surround fit inside the same extrusion.
    p.b(ABS,(0,38,11.32),(111,67,3.8),1.45)
    p.b("Alloy.Woven",(0,38,13.32),(106,61,1.16),1)
    p.b(WARM,(0,313,13.52),(87,20,2),1.1)
    p.b(COAL,(0,313,14.38),(84,17,1.13),.77)
    if p.hi:
        p.b(ANTHRACITE,(-30,313,14.96),(23,16.75,.59),1.8)
        if p.near:
            # Independent service marks and a short, off-centre serial strip.
            for j in range(3):
                p.b(COLD,(-35+5*j,313,15.28),(2.3,6+j*2.4,.31),.38,roll=-14,steps=1)
            imprint(p,(10,313,14.974),"OC 17",9.74,COLD,Z,0,.119,.99)
            for j in range(32):
                p.b(ANTHRACITE,(-49.6+3.2*j,38,13.946),(.6,59,.41),0,0,steps=0)
            for j in range(18):
                for sign in SIGNS:
                    p.b(WARM,(sign*26.6,10.6+3.22*j,14.12),(49,.82,.51),.37,0,steps=1)
            p.b(ABS,(0,38,14.11),(3.72,59,.67),.71,steps=2)
    p.d(ABS,(0,h,16.3),53,12,Z,n=(66,34,10))
    prof=[(52.9,0),(54,1.1),(53.8,7.3),(50.8,10.8),(49.2,11.2),
          (48,10.34),(45,7.4),(43,4.13),(42.75,0)]
    p.l(COLD,(0,h,15),prof if p.hi else [prof[i] for i in (0,3,6,8)],Z,
        n=(64,28,13),loop=True,bands={0:ANTHRACITE,2:ALU,4:EDGE,5:COAL,6:INK,7:ABS})
    if p.hi:
        p.r(COAL,(0,h,22),47.7,42.44,5,Z,n=(52,23,7),bevel=0)
        p.t(WARM,(0,h,24.1),43.72,.84,Z,n=(52,22,8),m=(6,4,3))
    # A separate convex screen gives a soft red radial falloff even at glancing angles.
    emitter=p.l("Light.Retina",(0,h,0),[(43,19),(43,22),(35,26),(20,29),(0,30)]
                if p.hi else [(42,20),(42,24),(0,31)],Z,n=(56,24,9),crease=73)
    for f in emitter.faces:
        pts=[emitter.vertices[i] for i in f.ids]
        if min(q[2] for q in pts)<21:
            f.mat=INK
        else:f.uv=tuple((.5+x/87,.5-(y-h)/87) for x,y,z in pts)
    p.s("Light.Pilot",(0,h,29.7),(5.43,5.43,1.83),n=(32,16,5),m=(12,6,3))
    cover=[(0,34.5),(12,33.9),(21,32.6),(31,29.7),(40,25.7),(42.5,22.3),
           (43.6,23.9),(41,28.4),(32,33.1),(22,36.2),(13,37.6),(0,38.2)]
    if p.mid:cover=[cover[i] for i in (0,2,4,5,6,7,9,11)]
    if p.far:cover=[cover[i] for i in (0,5,6,9,11)]
    p.l("Glass.Cornea",(0,h,0),cover,Z,n=(68,31,10),crease=70)
    if p.far:p.b(ABS,(0,49,-31),(41,18,8),2)
    if p.hi:
        p.b(GRIP,(0,163,-29.1),(102,299,3.7),5.82)
        p.b(ANTHRACITE,(0,233,-31),(68,52,4),5)
        for j in range(4):
            p.b(INK,(0,218+10*j,-33),(52,4,1.7),1.3,steps=(2,0,0))
        for s in SIGNS:
            for y in (23,301):
                p.screw((43*s,y,-30.8),3.32,BACK,WARM)
            for y in (27,294):
                p.b(ABS,(s*60,y,-9),(11,17,2.72),2,axis=X)
        if p.near:
            for i in range(8):
                a=i*TAU/8
                p.d(ANTHRACITE,(50.4*sin(a),h+50.4*cos(a),25.9),1.04,.99,Z,n=9,bevel=0)
            for x,y in [(-53,83),(51,243),(-35,332)]:
                rubs(p,(x,y,13.19),(6.44,2.61),ANTHRACITE,Z,74,4)
            p.b(GRIP,(0,49,-31),(41,18,8),2)
            for j in range(6):
                p.d(WARM,(-15+6*j,49,-35),1.53,3,Z,n=9,bevel=0)




def p_c4488538(p):
    from gestures import palm
    p.hero=(12,27)
    p.focus((-88,111,-38),144,-14,29)
    # The dark fold of the coat is also the resting place for the rimless glasses.
    p.slab("Cloth.Night",(0,5.11,-13),(308,10.22,223),29,steps=(4,2,1))
    for s in SIGNS:
        base=len(p.parts)
        with p.group(O,X,-42,shift=(s*88,54,-17)):
            p.l("Hide.Charred",(0,0,0),[(41,-48),(45,-38),(42,-8),(38,-2),(31,-2),(30,-48)]
                  if p.hi else [(43,-48),(42,-4)],Y,n=(21,11,6),loop=p.hi).transform(
                lambda x,y,z:(x,max(y,-49),z*.69))
            if p.hi:
                p.r(INK,(0,-8,0),43,36,6,n=(18,10,4),bevel=0).transform(lambda x,y,z:(x,y,z*.684))
            hand=palm(p,-s,spread=.84)
            # With the choice sitting in the hollow of each palm, the seam is in front of the light.
            gel="Gel.Ruby" if s<0 else "Gel.Cobalt"
            light="Light.Carmine" if s<0 else "Light.Capsule"
            with p.group((0,58,22),Z,26*s+16):
                y=58
                prof=[(0,-13.5),(3.31,-12.31),(4.88,-10.15),(5.08,-8.2),(5.08,-.17),
                      (5.36,.13),(5.36,8.2),(4.71,10.33),(3.41,12.23),(0,13.5)]
                if p.mid:prof=[prof[i] for i in (0,2,4,5,6,8,9)]
                if p.far:prof=[prof[i] for i in (0,3,6,9)]
                p.l(gel if p.hi else light,(0,y,20.49 if p.mid else 21.38),prof,X,n=(17,9,4),crease=77)
                if p.hi:
                    p.l(light,(0,y,20.14 if p.mid else 20.87),[(0,-12),(4.45,-9),(4.61,8),(0,12)],X,n=(15,8,4))
        p.parts[base].transform(lambda x,y,z:(x,max(5.33,y),z))
        if p.hi:
            with p.group((0,29,73),X,-19):
                p.d("Glass.Obsidian",(s*29,29,73),22.7,3.7,Z,n=(33,14,5),bevel=.87)
                p.rod(ANTHRACITE,(s*8.4,34,74),(s*9,26,74),1.73,n=(9,5,3))
                if p.near:
                    p.d(WARM,(s*9,33.7,75.11),1.35,1.11,Z,n=9)
                    p.rod(ANTHRACITE,(s*7.74,32,73),(s*11,24,68),1.41,n=7)
                    p.s(ABS,(s*11,24,68),(2,5,3),n=8,m=4)
    if p.hi:
        p.curve(ANTHRACITE,[(-9,34,73),(-2,43,67),(3,43,67),(9,34,73)],1.58,
                n=(7,4,3),k=(13,7,3))



def p_a3bcf810(p):
    """Raised-panel bathroom door split along the grain, including the broken return faces."""
    p.hero=(20,9)
    p.focus((68,1447,21),878,-21,12)
    cream="Timber.Bath"
    shade="Timber.Rebate"
    raw="Timber.Pine"
    for s in SIGNS:
        p.b(cream,(s*397,1015,0),(109,2030,58),5,edge=4,steps=(2,1,0))
    for y,d in ((81,162),(867,152),(1964,132)):
        p.b(cream,(0,y,0),(692,d,57.7),4,steps=(2,1,0))
    p.b(cream,(0,476,0),(91,638,54),4,steps=(2,1,0))
    for s in SIGNS:
        p.b(shade,(s*194,477,0),(304,642,34),4,steps=(1,1,0))
        if p.hi:
            p.b(cream,(s*194,476,0),(249,576,47),7,edge=4,steps=(2,1,0))
            for z in (1,-1):
                p.border(cream,(194*s,476,z*21),279,604,9,7.34,n=(5,4,3),steps=(1,1,0))
    # The gap between the two splintered jambs passes right through the upper panel.
    route=[(927,-6,9),(987,-4,14),(1074,-13,19),(1102,-49,31),(1215,-67,62),
           (1232,-119,71),(1279,-112,111),(1394,-135,134),(1468,-114,151),
           (1511,-135,149),(1559,-112,159),(1611,-108,108),(1654,-69,120),
           (1685,-73,91),(1744,-49,51),(1756,-18,49),(1822,-11,24),(1901,-7,12)]
    core=route if p.hi else [route[i] for i in (0,5,9,13,17)]
    for s in SIGNS:
        strips=[]
        for i,(h,a,b) in enumerate(core):
            x=a if s<0 else b
            outer=s*346
            if p.far:strips.append([(outer,h,-17),(outer,h,17),(x,h,17),(x,h,-17)])
            else:
                spl=sin(i*3.91+s)*14
                strips.append([(outer,h,-18),(outer,h,18),(x+12*s,h,18),(x,h,16),
                        (x+spl-6*s,h,6),(x+spl,h,-17),(x+spl+13*s,h,-18)])
        facet(p.loft(cream,strips,bands={j:cream for j in range(len(core)-1)},crease=43))
        for f in p.parts[-1].faces:
            if max(abs(p.parts[-1].vertices[j][0]) for j in f.ids)<210:f.mat=raw
        if p.hi:
            for z in SIGNS:
                p.b(shade,(313*s,1416,20*z),(34,944,15),5,steps=(1,0,0))
                p.b(cream,(330*s,1416,24*z),(16,944,17),4,steps=(1,0,0))
                p.b(cream,(s*208,970,z*20),(238,26,14),4,steps=(1,0,0))
                p.b(cream,(s*197,1864,z*20),(237,28,15),3,steps=(1,0,0))
            # Broken portions of the central rail, with loose grain still anchored to the edges.
            for h,x,y in ((1045,49*s,232),(1811,57*s,181)):
                p.b(cream,(x,h,14),(65,y,22),4.1,steps=(1,1,0))
            if p.near:
                for i in range(2,len(core)-1):
                    h,a,b=core[i]
                    x=a if s<0 else b
                    for j in range(2 if i%2 else 1):
                        u=x+s*(9+23*j)
                        d=1 if h<1400 else -1
                        z=14 if not j else -13
                        top=add((u,h,z),(-s*(15+25*sin(i*2.2+s)),d*(49+117*abs(sin(1.89*i+j))),
                                        s*(31+21*j+23*sin(i*4.93))))
                        p.wire(raw if j==0 else "Timber.Birch",[(u,h,z),
                            mix((u,h,z),top,.39),top],[8+2.3*cos(i),5.3,.69],n=5)
                for i in range(4):
                    x=s*(159+16*i)
                    rubs(p,(x,1268+i*71,17.98),(72,8),raw,Z,86+2.8*sin(i),3)
    # Original door hardware survives on both faces.
    for s in SIGNS:
        p.d(WARM,(-397,925,s*32),42,13,Z,n=(19,11,5),bevel=0)
        p.d(ANTHRACITE,(-397,925,s*55),18,41,Z,n=(12,7,4),bevel=0)
        p.s(WARM,(-397,925,s*81),(32,32,26),n=(15,9,4),m=(8,5,2))
        if p.near:
            p.t(COLD,(-397,925,s*35),33,3.6,Z,n=19,m=4)
            for t in SIGNS:
                p.d(ANTHRACITE,(-397,925+29*t,s*38.44),4.59,2,Z,n=8,bevel=0)
            rubs(p,(-398,840,s*28.99),(31,13),raw,(0,0,s),36,5)
    if p.hi:
        for y in (263,1031,1776):
            p.d(ANTHRACITE,(452,y,-23),11,113,n=(15,8,4))
            p.b(WARM,(426,y,-29),(47,107,4),2,steps=1)
            if p.near:
                for v in (-35,35):
                    p.d(ANTHRACITE,(422,y+v,-31),4,2,Z,n=6,bevel=0)
    # Bent hickory haft; the flared, honed edge sinks into the remaining timber.
    head=[(-98,1567,130,47,28),(-59,1555,111,48,34),(11,1528,80,46,32),
          (68,1504,49,58,25),(154,1464,-2,94,8),(195,1445,-23,102,2.7)]
    steel=section(p,"Steel.Cast",head if p.hi else head[::2]+[head[-1]],X,
            n=(16,10,4),m=1,power=.36,crease=39,bands={0:OXIDE,4:ALU})
    handle=[(-39,1624,107),(-81,1461,153),(-211,1340,249),(-264,1231,293),
            (-295,1166,329),(-354,1105,368),(-447,1011,426)]
    shaft=p.curve("Timber.Handle",handle,(27,23),k=(12,7,3),n=(12,7,4))
    long_grain(shaft,381)
    if p.hi:
        p.rod("Timber.Oiled",(-410,1049,404),(-449,1008,427),27,n=(16,7,3),bevel=4)
        p.rod("Timber.Oak",(-54,1572,122),(-36,1628,105),29,n=(13,7,3))
        if p.near:
            for j in range(5):
                u=j/5
                p.rod("Hide.Charred",mix(handle[-1],handle[-2],u),mix(handle[-1],handle[-2],u+.072),
                     25.1,n=8)




def p_ea7fc5f6(p):
    """Store the sled upright on its two runner tails to show the painted seat from the front."""
    p.hero=(27,16)
    p.focus((0,609,73),555,11,13)
    red="Lacquer.Rose"
    ash="Timber.Pine"
    hw="Timber.Oiled"
    levels=[(0,-35,57),(29,-34,61),(173,-32,47),(330,-31,59),(559,-32,49),
            (781,-30,54),(923,-13,49),(1021,34,41),(1090,76,33),(1119,102,14)]
    for s in SIGNS:
        r=levels if p.hi else [levels[i] for i in (0,3,5,7,9)]
        x=s*189
        pts=loft_spline(r,p.q(3,1,1))
        rings=[]
        for h,z,d in pts:
            rings.append([(x+u,h,v+z) for u,v in rounded_rect(34,d*2,5,p.q(2,1,0))])
        runner=p.loft(ash,rings,crease=48)
        long_grain(runner,522)
        mottled(runner,lambda u,h,z:.38+.46*max(0,1-h/271)+.2*cos(z*.077+h*.025),(.41,.3,.18))
        if p.hi:
            p.loft("Alloy.Pitted",[[(x+u,h,z-d+v) for u,v in ((-12,-5),(12,-5),(12,3),(-12,3))]
                    for h,z,d in pts])
            for y in (137,458,789):
                p.b(hw,(x,y,23),(43,61,106),7,steps=(2,1,0))
                p.d(WARM,(x+s*22,y,6),12,11,X,n=(13,7,3))
                if p.near:
                    p.d(PIT,(x+s*19,y,-41),7.61,8,X,n=8)
                    p.screw((x+s*21,y,36),6.13,(s,0,0),ANTHRACITE)
                    p.b("Timber.Oak",(x,y+21,59),(44,38,36),3,steps=1)
            p.d(ANTHRACITE,(x,1007,27),12,42,X,n=(14,6,3))
        if p.far:p.b(hw,(x,463,24),(33,560,98),4)
    for y in (137,458,789):
        rail=p.b(hw,(0,y,64),(432,53,26),5.62,steps=(3,1,0))
        long_grain(rail,485)
    # The centre panel narrows between the two bridges and flares around the front rail.
    stations=[(74,188),(89,194),(124,193),(198,181),(368,162),(537,161),
              (694,164),(742,180),(788,197),(842,196),(856,176)]
    if p.far:stations=[stations[i] for i in (0,4,5,8,10)]
    rings=[]
    for y,w in loft_spline(stations,p.q(3,1,1)):
        if p.hi:
            rings.append([(x,y,z) for x,z in ((-w,79),(-w+5,74),(w-5,74),(w,79),
                         (w,94),(w-5,99),(-w+5,99),(-w,94))])
        else:rings.append([(-w,y,74),(w,y,74),(w,y,99),(-w,y,99)])
    seat=p.loft(red,rings,crease=54)
    for f in seat.faces:
        vs=[seat.vertices[j] for j in f.ids]
        if min(z for x,y,z in vs)>98:
            f.mat="Print.Sled"
            def v(y):
                t=.5+(559-y)/494
                return .016+.018*t if t<.016 else .984+.013*(t-.984) if t>.984 else t
            f.uv=tuple((.5+x/424,v(y)) for x,y,z in vs)
        elif p.near and max(abs(x) for x,y,z in vs)>156 and p.rng.random()<.18:
            f.mat=ash
    if p.far:
        p.wire("Cloth.Jute",[(-189,1003,31),(-81,889,141),(58,912,118),(189,1008,29)],7,n=3)
    if p.hi:
        for y in (137,458,789):
            for s in SIGNS:
                p.d(ANTHRACITE,(s*141,y,98.54),6,3,Z,n=(10,5,3),bevel=0)
                if p.near:
                    p.screw((s*141,y,100.13),4,Z,WARM)
                    rubs(p,(s*140,y-15,98.99),(29,6),ash,Z,77,6)
        rope=p.curve("Cloth.Jute",[(-196,1002,29),(-184,840,182),(-21,972,124),(53,909,111),
                      (141,833,89),(205,957,61),(190,1009,26)],6.81,n=(10,5,3),k=(26,10,3))
        if p.near:
            for s in SIGNS:
                p.t("Cloth.Jute",(s*193,1005,27),15,5.1,X,n=16,m=6)
            for x,y in [(11,244),(-86,514),(-73,650),(81,702),(86,363),(-22,301),(-44,145)]:
                rubs(p,(x,y,98.974),(65,9),ash,Z,83+14*sin(x),4)

def p_8a6ac7c5(p):
    """A cracked work boot on a bale of flattened scrap."""
    from batches.b01 import p_8a6ac7c5 as cobble

    class Boot:
        # Share the worn last, leave room for the broken pressed metal below.
        def __getattr__(self,k):return getattr(p,k)
        def q(self,a,b,c):
            return {(52,28,10):p.q(28,19,8),(48,28,12):p.q(36,19,9),
                    (9,5,3):p.q(8,4,3)}.get((a,b,c),p.q(a,b,c))
    with p.group(axis=Y,angle=17,shift=(-3,208,0)):
        cobble(Boot())
    p.hero=(24,16)
    p.focus((57,416,-20),243,15,24)
    p.stock.update({"Alloy.OldNickel":WARM,"Flora.Leaf":"Leaf.Shoot"})
    # Boot leather has split above the foxing. Show the buff backing in short islands.
    if p.near:
        keep=[]
        for index,item in enumerate(p.parts):
            if item.mat==STITCH and (index>=158 or 80<index<132 or index==152):
                continue
            keep.append(item)
        p.parts[:]=keep
        for side in (1,-1):
            with p.group(axis=Y,angle=17,shift=(-3,208,0)):
                for j in (1,):
                    p.wire("Hide.Lining",[(41+4*j,97+j*6,side*(38+j)),
                       (60+3*j,100+j*6,side*(47+j)),(74-j,99+j*6,side*(46+j))],
                       (1.7,1.8,.82),n=4)
    steel="Steel.Spalled"
    if p.far:
        p.b(steel,(0,104,0),(251,209,236),0,0,steps=0)
        return
    slab="Steel.Ferrous"
    case=p.hull(steel,[(0,223,194,7),(9,239,205,11),(61,237,204,6,3,1),
         (143,239,212,8,-2,0),(202,236,207,5,2,2),(209,221,202,9)],steps=(2,1,0))
    mottled(case,lambda x,y,z:.37+.43*cos(y*.061)+.26*cos(x*.18+z*.07),(.28,.235,.18))
    if p.near:
        case.transform(lambda x,y,z:(x+3.3*sin(.041*z+y*.029),y,z+3.2*sin(x*.05-y*.04)))
        facet(case)
        for angle in (0,-90,90,180):
            with p.group(axis=Y,angle=angle):
                w,d=(112,101) if angle%180==0 else (102,116)
                for j in range(3):
                    u=p.rng.uniform(-.4,.4)*w
                    r=p.rng.uniform(.57,.94)*w
                    y=46+j*55
                    mat=p.rng.choice([ALU,"Enamel.Taillight",slab,"Steel.Rust",ANTHRACITE,CAST])
                    def crumple(u1,v1):
                        x=(2*u1-1)*r+u*.71
                        return (x,y+26*(v1-.5)+8*cos(.035*x+2*j)+3*sin(x*.083+4*v1),
                            d+1+7.84*sin(.084*x+6*j)+3.63*cos(x*.121+v1*3)+3*sin(v1*3.61))
                    part=p.skin(mat,crumple,3,6,6.4,crease=37,edge=slab)
                    facet(part)
                for k in (angle//90%2,):
                    y=(38,152)[k]
                    path=[(-w+16,y,d-12),(-w*.52,y+26,d+7),(-w*.37,y+28,d+11),
                          (8,y-4,d+13),(w*.35,y-17,d+10),(w*.75,y-9,d-13)]
                    p.wire(PIT if k==0 else slab,path,4.1,n=5)
                if angle in (180,-90):continue
                p.r(ALU,(w*.47,86,d-1),24,16,16,Z,n=12,bevel=0)
                p.d(ANTHRACITE,(w*.47,86,d+1),15,7,Z,n=9,bevel=0)
        for k in (0,2):
            p.wire(PIT,[(-115,195,47*k-50),(-103,214,47*k-40),(-41,206,47*k-52),
                   (32,206,47*k-52),(91,215,47*k-41),(117,193,47*k-35)],5,n=5)
    else:
        for j in range(4):
            p.b(slab if j%2 else PIT,(0,30+j*45,106),(247,29,23),2,roll=4*(-1)**j,steps=0)
        p.b(slab,(7,90,-109),(229,69,27),4,roll=6,steps=0)


def p_154353ac(p):
    """A tidal stop. Two exposed running heads over submerged timber and a little jetty."""
    p.hero=(24,26)
    p.focus((-814,1631,-1108),3420,-18,16)
    pier,wet="Stone.Ash","Stone.Waterline"
    post="Timber.Drift"
    lamp="Light.Shade"
    enamel="Enamel.Verdant"
    sea="Water.Lagoon"
    p.slab("Water.Shingle",(0,55,0),(8280,110,4520),257,steps=(3,2,0))
    p.slab(sea,(0,198,0),(8250,191,4490),247,steps=(3,2,0))
    # Two rail sections with feet immersed and shiny running surfaces exposed.
    for z in (330,1570):
        p.b(PIT,(0,288,z),(8260,157,73),5,steps=0)
        if p.hi:
            p.b(COLD,(0,355,z),(8263,58,106),16,steps=(3,1,0))
            p.b(CAST,(0,228,z),(8263,24,187),7,steps=0)
    if p.hi:
        for j in range(13):
            x=-3783+628*j
            p.slab("Timber.Salt" if j%3==1 else post,(x,165,946),(235,138,2296),19,
                   steps=0,roll=1.1*cos(j))
            if p.near:
                for z in (330,1570):
                    p.slab(CAST,(x,245,z),(216,68,293),13,steps=0)
                    for a in SIGNS:
                        p.d(PIT,(x,284,z+109*a),33,72,n=5,bevel=0)
    for s in SIGNS:
        p.slab(wet,(s*1710,389,-1182),(661,564,1190),46,steps=(3,1,0))
    p.slab(wet,(0,638,-1182),(5220,211,1721),61,steps=(3,1,0))
    p.slab(pier,(0,795,-1170),(5280,194,1772),29,steps=(3,1,0))
    if p.hi:
        # Drip grooves and the damp joint below the coping.
        for j in range(8):
            p.slab("Paper.Saffron",(-2304+j*658,893,-438),(621,10,97),4,steps=0)
        for j in range(3):
            p.slab(wet,(-1319+1319*j,891,-1223),(11,6,1581),3,steps=0)
        for s in SIGNS:
            p.slab("Stone.Tuff",(s*1710,338,-1182),(693,125,1218),74,steps=(3,1,0))
    x=-755
    for s in SIGNS:
        h=x+s*803
        p.b(post,(h,1645,-1535),(141,1630,137),14,steps=(2,0,0))
        if p.hi:
            p.slab(CAST,(h,939,-1535),(227,151,234),15,steps=0)
    p.b("Timber.Oiled",(x,1958,-1386),(2218,697,188),38,steps=(3,1,0))
    p.b("Timber.Salt",(x,1958,-1295),(2111,585,53),19,steps=(3,1,0))
    if p.hi:
        p.b(enamel,(x,1779,-1260),(2083,132,39),9,steps=0)
        if p.near:
            imprint(p,(x,2037,-1267.9),"MIOHAMA",212,COAL,Z,0,.148,1.06)
            imprint(p,(x,1779,-1240.4),"06",87,"Paper.Ivory",Z,0,.128,1.1)
            for s in SIGNS:
                p.b("Paper.Ivory",(x+s*559,1779,-1239),(774,8,9),3,steps=0)
                for y in (1710,2200):
                    raised(p,(x+s*982,y,-1270),22,Z,CAST)
                rubs(p,(x+572*s,2195,-1268),(553,66),post,Z,4,6)
    h=1568
    p.l(enamel,(h,0,-1535),[(144,859),(162,972),(138,1120),(87,1210),(64,1602),
        (55,3512),(79,3631)] if p.hi else [(118,835),(87,1293),(57,3631)],n=(20,9,5))
    p.curve(CAST,[(h,3324,-1535),(h,4030,-1535),(h,4055,-862),(h,3520,-862)],
            47,n=(10,6,3),k=(14,8,4))
    p.l(enamel,(h,0,-862),[(383,3261),(388,3284),(342,3318),(142,3444),(77,3597)]
        if p.hi else [(387,3260),(123,3581)],n=(26,14,6),bands={0:PIT})
    p.l(lamp,(h,0,-862),[(0,2879),(95,2901),(161,2984),(184,3157),(161,3289)]
        if p.hi else [(41,2879),(190,3081),(161,3292)],n=(28,13,6),crease=72)
    if p.hi:
        p.t(CAST,(h,3235,-862),173,23,n=(20,12,4),m=(6,4,3))
        p.d(OXIDE,(h,957,-1535),226,151,n=(18,10,5))
        for j in range(3):
            p.d(PIT,(h,1121+1077*j,-1535),135 if j==0 else 86,54,n=(16,8,4))
        for i in range(11):
            z=-122+i*218
            if abs(z-330)<80 or abs(z-1570)<89:continue
            p.s("Light.Wave",(h+103*cos(i*7.6),293,z),(241-i*11,8,19+7*cos(i)),
                n=(10,5,3),m=(4,3,3))
        if p.near:
            for j in range(9):
                x=p.rng.uniform(-3842,3800)
                z=p.rng.uniform(-2090,2022)
                if z<-310 and abs(x)<2674:continue
                p.s("Water.Crest",(x,293,z),(p.rng.uniform(63,290),7,11.5),n=8,m=3)
            for s in SIGNS:
                for j in range(3):
                    p.b("Timber.Salt",(s*2569,678,-763-433*j),(113,247,43),8,steps=0)


def p_cf8d9f8c(p):
    """Unattended paper umbrella, hand-lettered roundel and a wet roadside verge."""
    p.hero=(20,14)
    p.focus((131,1037,181),1452,-11,21)
    red="Paper.Umbrella"
    ink="Pigment.Cobalt"
    wood="Timber.Salt"
    plank="Timber.Oiled"
    rim="Enamel.Ivory"
    pool="Water.Pool"
    def ground(k,i,a,r,h):return r*(1+.074*cos(4*a)+.049*sin(7*a+.47)),h
    bed=star_caps(p.l("Earth.Humus",O,[(706,0),(784,31),(739,79),(602,103)] if p.hi
        else [(738,0),(811,65),(599,106)],n=(32,19,8),shape=ground))
    bed.transform(lambda x,y,z:(x-62,y,z*.74))
    p.slab(pool,(-74,99,47),(1008,16,581),265,steps=(4,2,0))
    x=316
    p.slab("Stone.Tuff",(x,140,-91),(293,189,311),45,steps=(4,1,0))
    post="Timber.Drift"
    p.b(post,(x,1191,-94),(116,2032,112),12,steps=(2,1,0))
    p.d(ink,(x,2016,-13),274,83,Z,n=(36,22,9))
    p.d(rim,(x,2016,32),250,28,Z,n=(36,22,9),bevel=0)
    p.b(plank,(x,1307,-4),(481,545,91),18,steps=(2,1,0))
    p.b("Paper.Aged",(x,1311,44),(424,476,13),9,steps=1)
    if p.hi:
        p.b(ink,(x,1914,49),(376,102,11),12,steps=(2,1,0))
        p.b(ink,(x,1511,54),(384,54,9),3,steps=0)
        for j in range(7):
            p.b(ink,(x,1106+j*51,52),(369,4,6),2,steps=0)
        if p.near:
            imprint(p,(x,2080,46.25),"BUS",112,ink,Z,0,.137,1.04)
            imprint(p,(x,1914,54.64),"27",61,rim,Z,0,.135,1.03)
            imprint(p,(x,1511,58.55),"KUMO",32,rim,Z,0,.128,1.09)
            for j in range(6):
                for a in range(4):
                    length=p.rng.uniform(22,64)
                    p.b(post,(x-151+93*a,1132+j*51,52),(length,12,6),1,0,steps=0)
            for s in SIGNS:
                raised(p,(x+s*158,2011,45),12,Z,CAST)
            for y in (924,1618,1760):
                p.slab(PIT,(x,y,-94),(127,27,124),16,steps=0)
            rubs(p,(x+22,1810,45.97),(211,40),PIT,Z,3,6)
    # Tilt the stave into the weather. One ferrule grazes the post, handle rests on a stone.
    cx=-240
    p.s("Stone.Tuff",(cx,117,-149),(113,61,87),n=(14,9,5),m=(7,5,3),warp=.039)
    with p.group(center=(0,0,0),axis=X,angle=28,shift=(cx,139,-148)):
        p.d("Timber.Handle",(0,517,0),23,1037,n=(18,10,4))
        p.d(ANTHRACITE,(0,96,0),36,166,n=(18,8,4))
        p.d(COAL,(0,1049,0),31,95,n=(18,8,4))
        centre=(0,987,0)
        profile=[(18,-13),(111,-23),(220,-61),(386,-146),(476,-235),(535,-315),
                 (543,-309),(484,-221),(397,-129),(218,-40),(98,-6),(18,6)]
        if p.mid:profile=[profile[j] for j in (0,2,3,5,6,8,9,11)]
        if p.far:profile=[(17,-23),(330,-133),(540,-321),(546,-304),(354,-104),(17,6)]
        def pleat(k,i,a,r,h):
            return r,h-19*(r/540)**1.7*(.5+.5*cos(20*a))
        canopy=p.l(red,centre,profile,n=(60,40,12),loop=True,shape=pleat,crease=47)
        mottled(canopy,lambda x,y,z:.6*max(0,(789-y)/83)+.34*cos(20*atan2(z,x)),(.6,.35,.34))
        if p.hi:
            p.d(plank,(0,598,0),42,76,n=(16,8,4))
            for j in range(p.q(20,10,5)):
                a=TAU*j/p.q(20,10,5)
                def at(r,y):return r*cos(a),y,r*sin(a)
                pts=[at(17,977),at(111,963),at(217,922),at(386,830),
                     at(476,737),at(544,654)]
                if p.mid:pts=pts[::2]+[pts[-1]]
                p.wire(plank,pts,6.8,n=(4,3,3))
                if not j%2:p.rod(wood,at(9,594),at(219,924),7,n=(4,3,3),bevel=0)
                if p.near:
                    p.d(plank,at(540,659),10,34,(cos(a),-.84,sin(a)),n=5,bevel=0)
                    if j in (0,1,4,7,9):
                        p.s("Glass.Cornea",at(545,638),(8,17,8),n=7,m=4)
    if p.hi:
        for x,z,r in ((127,188,57),(-227,273,84),(67,-62,36)):
            p.t("Water.Crest",(x,107,z),r,3.1,n=(15,10,4),m=(4,3,3))
            if p.near:p.t(pool,(x,107,z),r*.54,2.1,n=12,m=4)
        # Three acorns resting on a curling leaf shelter.
        def leaf(u,v):
            return 384+(u-.5)*182,103+34*(u*2-1)**4+18*(v*2-1)**4,232+145*(v-.5)
        p.skin("Flora.Wilt",leaf,(7,4,2),(9,5,3),8,edge="Flora.Margin")
        for j in range(3):
            c=(347+j*35,126,222+22*cos(j*3.4))
            with p.group(c,Y,-39+42*j):
                p.s("Skin.Chestnut",c,(17,21,27),n=(10,7,4),m=(5,4,3))
                p.s("Timber.Husk",add(c,(0,3,-16)),(18,21,16),n=(9,6,4),m=(5,3,3))


def dress_stand(p,neck=1591,base=177):
    """A turned tailor's stand. The skirt is kept clear of the stand's foot."""
    baseprof=[(base*.81,0),(base,11),(base*.968,27),(base*.72,43),(base*.41,56),
              (base*.25,74),(base*.21,110),(base*.125,125)]
    p.l("Timber.Ebony",O,baseprof if p.hi else [baseprof[i] for i in (0,1,5)],
        n=(28,17,6),bands={1:WARM,5:ANTHRACITE})
    p.rod("Timber.Walnut",(0,61,0),(0,neck,0),21,n=(14,9,4),bevel=0)
    if p.hi:
        p.d(WARM,(0,132,0),27,41,n=(16,9,4))
        p.l("Timber.Oiled",(0,neck,0),[(56,-141),(63,-19),(69,-8),(64,0),
                 (32,7),(26,17),(39,38),(31,56),(11,66)],n=(28,13,6),crease=53)


def p_f9757e9d(p):
    """Tailor's display in a two-ink camellia repeat with a right-hand fastening."""
    p.hero=(26,10)
    p.focus((15,1425,84),553,-15,18)
    main="Silk.Camellia"
    welt="Silk.Piping"
    knot="Silk.Knot"
    dress_stand(p,1616)
    stations=[(412,0,0,184,126),(433,0,0,183,124),(552,-1,1,181,117),
        (725,4,0,174,110),(861,3,0,178,125),(999,0,-12,185,143),
        (1089,0,-6,165,123),(1192,0,0,137,102),(1248,0,0,141,103),
        (1347,0,21,160,126),(1403,0,22,164,127),(1461,0,11,167,113),
        (1503,0,1,181,94),(1535,0,1,148,79),(1551,0,0,72,70)]
    if p.mid:stations=[stations[i] for i in (0,2,4,5,7,8,10,11,12,13,14)]
    if p.far:stations=[stations[i] for i in (0,3,5,7,10,12,14)]
    nv=p.q(40,24,9)
    dress=garment(p,main,stations,n=nv,steps=(3,2,1),fold=.031)
    # Warp at the waist and the hip. Keep the print on grain across the centre.
    rows=(len(dress.vertices)-2)//nv
    for i,(x,y,z) in enumerate(dress.vertices):
        if i>=rows*nv:continue
        a=TAU*(i%nv)/nv
        x+=.023*x*cos(7*a+1.6)*max(0,(912-y)/555)
        y+=max(0,(654-y)/242)*11*sin(5*a+.32)
        dress.vertices[i]=(x,y,z)
    for f in dress.faces:
        uv=[]
        for j in f.ids:
            uv.append((((j%nv)/nv+.5)%1,1.3-dress.vertices[j][1]/434))
        if max(a for a,b in uv)-min(a for a,b in uv)>.6:
            uv=[(a+(1 if a<.25 else 0),b) for a,b in uv]
        f.uv=tuple((2.31*x,y) for x,y in uv)
    facet(dress)
    collar=p.l(main,(0,0,0),[(82,1527),(77,1544),(74,1597),(78,1608)] if p.hi
        else [(93,1528),(73,1676)],n=(32,16,7))
    for s in SIGNS:
        # Hollow cuffs with navy piping and a separate lining.
        c=(s*183,1434,0)
        axis=(s*.44,-.898,.017*s)
        profile=[(39,-104),(67,-68),(79,-21),(78,16),(71,94),(65,96),(62,46)]
        if p.mid:profile=profile[::2]
        if p.far:profile=[(44,-99),(86,-13),(78,108)]
        p.l(main,c,profile,axis,n=(28,13,6),crease=57,bands={4:welt,5:welt})
        if p.hi:
            p.t(welt,add(c,mul(axis,93)),69,6,axis,n=(24,12,5),m=(6,4,3))
    if p.hi:
        p.t(welt,(0,1606,0),77,4.5,n=(27,14,4),m=(6,4,3))
        p.t(welt,(0,1544,0),78,4.4,n=(27,14,4),m=(6,4,3))
        p.wire(welt,dress.vertices[:nv],5.1,n=(6,4,3),closed=True)
        with surface_print(p,dress,0):
            p.curve(welt,[(1,1542,.5),(19,1491,.6),(95,1487,.6),(135,1412,.6)],4.22,
                    n=(7,4,3),k=(21,11,4))
            if p.near:
                for x,y in ((14,1525),(59,1487),(103,1457)):
                    p.wire(knot,[(x-19,y-10,1),(x+19,y+10,1)],3.4,n=6)
                    for sign in SIGNS:
                        with p.group((x,y,0),Z,30):
                            loop=p.t(welt,(x+sign*14,y,.73),7.6,2.3,Z,n=16,m=6)
                            loop.transform(lambda a,b,c:(x+sign*14+(a-x-sign*14)*1.51,b,c))
                    p.s(knot,(x,y,1),(8,7,5),n=11,m=6)
                p.curve(welt,[(123,1430,1),(136,1408,.8),(157,1371,.6),(125,1282,.8)],3.8,
                        n=5,k=21)
        if p.near:
            for j in (nv//4,3*nv//4):
                pts=[dress.vertices[k*nv+j] for k in range(12)]
                p.wire(welt,pts,[5.2-i*.19 for i in range(12)],n=6)


def p_800b0110(p):
    """An original, re-stuffed jointed toy. A darn runs across the left foot."""
    p.hero=(20,14)
    p.focus((2,268,71),211,14,9)
    fur="Nap.Caramel"
    light="Nap.Dense"
    wheat="Nap.Muzzle"
    bare="Nap.Ear"
    sole="Nap.Toe"
    glass="Glass.Obsidian"
    thread="Hide.Charred"
    def stuffing(c,r,mat=fur,n=(17,11,5),m=(9,6,3),fluff=0,seat=.054):
        obj=p.s(mat,c,r,n,m,foot=seat,warp=.053)
        mottled(obj,lambda x,y,z:.3+.49*sin(y*.13+x*.063)+.33*cos(z*.084-x*.14),(.58,.48,.32))
        if p.near and fluff:
            for j in range(2*fluff//3):
                q=p.rng.choice(obj.vertices[p.count(n):-2])
                normal=unit(tuple((x-y)/h**2 for x,y,h in zip(q,c,r)))
                if q[1]<13 or normal[1]<-.78:continue
                tip=add(q,add(mul(normal,p.rng.uniform(3.6,6.8)),(1.9,-1.3,1.47)))
                p.wire(light if j%3==1 else fur,[sub(q,mul(normal,1.12)),tip],[1.8,.28],n=3)
        return obj
    body=stuffing((0,107,-21 if p.far else -16),(82,107,73),n=(28,14,7),m=(15,8,3),fluff=21,seat=.265)
    if p.hi:
        # Unevenly brushed, pale corduroy belly and an overstitched seam.
        chest=p.s(light,(1,111,29),(64,84,34),n=(21,11,5),m=(12,6,3),warp=.058)
        if p.near:
            with surface_print(p,chest,0):
                for y in range(71,145,9):
                    p.wire(bare,[(-2,y,.05),(2,y+4,.05)],1.1,n=4)
    for s in SIGNS:
        with p.group((s*83,137,12),Z,s*17):
            stuffing((s*83,137,12),(33,75,37),fluff=10)
            if p.hi:
                p.s(sole,(s*84,86,31),(26,26,23),n=(12,8,4),m=(7,4,3))
                p.d(bare,(s*101,167,7),17,9,(s,0,0),n=(12,8,4),bevel=0)
        with p.group((s*69,49,61),Y,17*s):
            stuffing((s*69,49,61),(42,41,72),fluff=12,seat=.145)
            stuffing((s*68,58,116 if p.far else 111),(41,58,38),n=(17,11,6),m=(11,6,3),fluff=9,seat=.21)
            if p.hi:
                p.s(sole,(s*68,53,134),(32,42,17),n=(15,9,5),m=(10,5,3))
                if p.near:
                    for j in range(3):
                        x=s*68+14*(j-1)
                        p.s(bare,(x,84-4*(j-1)**2,144),(5,8,3.4),n=8,m=4)
                    if s<0:
                        for i in range(5):
                            x=s*68-14+i*6
                            p.wire(STITCH,[(x,43+i,146),(x+1,51+i,151),
                                    (x+4,56+i,148)],1.22,n=4)
    with p.group((0,219,-4),Z,-6):
        with p.group((0,219,-4),Y,-8):
            stuffing((0,257,0),(91,84,73),n=(29,15,8),m=(17,8,4),fluff=54)
            for s in SIGNS:
                c=(s*69,316-4*s,-2)
                stuffing(c,(32,36,22),n=(14,10,5),m=(10,5,3),fluff=17)
                if p.hi:
                    p.s(bare,add(c,(0,2,9)),(24,26,16),n=(13,8,5),m=(9,5,3),warp=.064)
                    q=(s*36,273,66)
                    p.s(bare,add(q,(0,2,-5)),(17,16,9),n=(13,8,5),m=(8,4,3))
                    p.s(glass,q,(9.67,10.41,8.5),n=(15,9,5),m=(9,5,3))
                    if p.near:
                        p.r(WARM,add(q,(0,0,7)),5.7,4.73,1.4,Z,n=18,bevel=0)
                        p.s("Paper.Ivory",add(q,(-3,3,7.27)),(1.85,1.71,.83),n=8,m=5)
                        for j in (1,3):
                            k=69*s+(j-2)*5
                            p.wire(light,[(k,331-4*s,17),(k+2,335-4*s,19)],1.82,n=5)
            stuffing((0,232,61),(48,42,40),wheat,(21,12,6),(12,6,3),9)
            nose=p.s("Hide.Charred",(0,245,95),(17,12,12),n=(17,10,4),m=(10,5,3),warp=.029)
            nose.transform(lambda x,y,z:(x*(1.01+.029*(y-245)),y,z))
            if p.hi:
                p.wire(thread,[(0,242,101),(0,234,102),(0,220,99)],1.68,n=(6,4,3))
                for s in SIGNS:
                    p.curve(thread,[(0,222,99),(5*s,219,99),(14*s,218,97),(19*s,223,96)],
                            1.42,n=(6,4,3),k=(6,4,3))


def p_5e11410c(p):
    """Crank-driven flier with raising spars, staggered ribs and two salvaged cart wheels."""
    p.hero=(31,22)
    p.focus((0,573,709),1874,43,17)
    box="Timber.Plank"
    stave="Timber.Birch"
    strip="Timber.Oiled"
    canvas="Cloth.Canvas"
    shade="Cloth.Saffron"
    # Wide coop, stepped nose and open cockpit.
    p.hull(box,[(-614,502,348,100,0,607),(-413,652,497,87,0,582),
                (453,689,513,94,0,589),(719,497,387,79,0,622)],Z,steps=(3,1,0))
    p.hull(strip,[(-1620,115,109,32,0,809),(-1292,129,127,26,0,770),
            (-410,385,232,48,0,624)],Z,steps=(3,1,0))
    p.slab(stave,(0,824,-1381),(1288,44,376),81,steps=(4,1,0))
    fin=[(1103,844),(1241,1020),(1403,1272),(1561,1320),(1634,1250),(1533,852)]
    cutout(p,[(a-1390,b-1030) for a,b in fin],"Timber.Red",0,47,axis=X,
           bevel=.023,steps=(4,2,1),c=(0,1030,-1390))
    p.rod(CAST,(0,182,301),(0,372,301),46,n=(12,7,4),bevel=0)
    p.rod(ANTHRACITE,(-526,172,301),(526,172,301),23,n=(12,6,4),bevel=0)
    for s in SIGNS:
        # Compression arch above the sail, droop and scallop behind each trailing strut.
        def sail(u,v):
            w=1-.127*v-.54*v**6
            edge=65*(.5-.5*cos(12*pi*v))*u**4
            return (s*(287+1981*v+22*sin(pi*u)*v),788+664*v-226*v*v+
                    157*sin(pi*v)+77*sin(pi*u)+33*sin(12*pi*v)*u-81*u,
                    373-562*v**2-920*w*u+edge)
        piece=p.skin(canvas,sail,(25,13,4),(6,4,2),14,edge=shade,crease=59)
        facet(piece)
        mottled(piece,lambda x,y,z:.31+.35*sin(z*.016+x*.007),(.68,.58,.37))
        wheel=(s*474,172,301)
        if p.far:
            p.d(TREAD,wheel,176,112,X,n=10,bevel=0).transform(lambda x,y,z:(x,max(37,y),z))
        else:
            p.d(strip,wheel,147,65,X,n=(19,10,6),bevel=0)
            p.r(TREAD,wheel,172,132,97,X,n=(22,14,6),bevel=0).transform(
                lambda x,y,z:(x,max(p.q(9,20,21),y),z))
            p.d(PIT,wheel,58,139,X,n=(12,8,6),bevel=0)
            p.rod(box,(s*474,173,301),(s*228,427,28),31,n=(10,5,4),bevel=0)
            p.rod(strip,(s*474,173,301),(s*229,448,559),28,n=(10,5,4),bevel=0)
            p.b(stave,(s*317,811,3),(57,155,966),14,steps=(2,0,0))
            for j in range(4):
                p.b(box if j%2 else strip,(s*337,450+99*j,13),(43,93,860),12,
                    steps=(1,0,0))
            for j in range(p.q(7,4,2)):
                v=j/p.q(6,3,1)
                path=[sail(i/p.q(5,3,1),v) for i in range(p.q(6,4,2))]
                p.wire(strip,path,13.4,n=(5,3,3))
            p.wire(box,[sail(0,i/12) for i in range(13)],21.6,n=(6,4,3))
            p.rod(strip,(s*294,545,-53),sail(.46,.52),26,n=(9,5,3),bevel=0)
            p.wire(CAST,[(s*149,803,373),(s*167,1155,277),sail(.16,.72)],8,n=(5,3,3))
            p.rod(stave,(s*158,799,-319),(s*167,1155,277),21,n=(8,4,3),bevel=0)
            if s==1:p.slab(INK,(0,846,16),(475,17,596),73,steps=(3,1,0))
            if p.near:
                for i in range(8):
                    a=TAU*i/8
                    p.rod(stave,(s*506,172+37*sin(a),301+37*cos(a)),
                          (s*506,172+138*sin(a),301+138*cos(a)),12,n=5,bevel=0)
                for z in (-328,303):
                    p.b(stave,(s*354,614,z),(29,476,60),8,steps=1)
                    for y in (408,513,710,819):
                        raised(p,(s*369,y,z),11,(s,0,0),CAST)
                # A bicycle crank with a scuffed wooden foot board.
                p.r(PIT,(s*382,631,-69),153,127,30,X,n=25,bevel=0)
                p.d(ANTHRACITE,(s*379,631,-69),44,98,X,n=13)
                for k in range(6):
                    a=k*TAU/6
                    p.rod(PIT,(s*382,631+15*sin(a),-69+15*cos(a)),(s*382,631+138*sin(a),-69+138*cos(a)),
                          10,n=5,bevel=0)
                p.rod(WARM,(s*416,631,-69),(s*416,631+157*s,-69+62*s),17,n=7,bevel=0)
                p.b(strip,(s*459,631+157*s,-69+62*s),(122,32,108),7,steps=2)
                p.wire(OXIDE,[(s*382,779,-69),(s*357,767,297),(s*356,739,438)],9,n=6)
                for z in (-1502,-1304):
                    p.rod(PIT,(s*203,828,z),(0,1125,-1441),7,n=5,bevel=0)
    # The tail is held level by a bent timber shoe under the rear spar.
    p.rod(strip,(0,593,-479),(0,70,-785),35,n=(7,5,4),bevel=0)
    ground=p.q(9,20,37)
    p.slab(CAST,(0,ground+35,-817),(126,70,307),42,steps=(2,1,0))
    # Two blades cut from a laminated timber blank.
    p.d(ANTHRACITE,(0,626,794),83,221,Z,n=(21,9,4))
    with p.group((0,626,833),Z,-34):
        for s in SIGNS:
            blade=section(p,stave,[(29,0,0,27,22),(173,26,0,66,21),
                  (403,39,3,78,22),(532,14,9,49,13),(549,7,9,16,8)],
                  n=(13,8,4),m=(2,1,1))
            blade.transform(lambda x,y,z:(x*s,626+y*s,843+z+x*.22))
            if p.near:
                for f in blade.faces:
                    if min(abs(blade.vertices[j][1]-626) for j in f.ids)>456:f.mat="Timber.Red"
    p.d(WARM,(0,626,908),67,68,Z,n=(15,8,5))
    if p.hi:
        p.b(stave,(0,881,-174),(403,138,58),21,steps=(3,1,0))
        p.b(strip,(0,869,222),(409,106,42),8,steps=(2,1,0))
        p.rod(stave,(0,45,-784),(0,653,-1041),25,n=(8,5,4),bevel=0)
        p.rod(stave,(0,532,-489),(0,824,-1442),35,n=(9,5,3),bevel=0)


def p_ab7fa529(p):
    """A fan of bias-cut silk ribbons suspended from a simple ash rack."""
    p.hero=(24,12)
    p.focus((0,1356,79),679,-13,19)
    trims=["Satin."+k for k in ("Violet","Iris","Marine","Jade","Lemon","Orange","Red")]
    cloth="Cloth.Muslin"
    strap="Cloth.Indigo"
    foot="Timber.Walnut"
    p.l(foot,(0,0,-150),[(198,0),(221,12),(212,43),(125,52),(63,59),(48,88)]
        if p.hi else [(211,0),(207,44),(44,83)],n=(29,15,6),bands={1:WARM})
    p.rod(foot,(0,29,-150),(0,1290,-150),25,n=(16,10,4),bevel=0)
    p.b(foot,(0,1231,-101),(461,57,91),24,steps=(4,2,0))
    p.s(cloth,(0,1234,-23),(289,71,143),n=(25,14,7),m=(11,6,3),warp=.044)
    for j,mat in enumerate(trims):
        k=j-3
        def panel(u,v):
            q=u*2-1
            a=.057*k
            # Unequal hems and eccentric wind lift keep the folds from becoming stripes.
            y=1239-((1142-28*abs(k)-47*sin(j*1.96))*(1-.033*q))*v
            spread=74+111*v**1.14
            x=k*spread+q*(43+33*v)+17*sin(v*9.7+.8*k)+73*v*v
            z=117-56*exp(-v*12)-4*k*k+29*sin(q*2.61+v*5+k)+v*(82*sin(k*2.71-v*7.46)+
                        52*sin(v*14.8+k)-13*k)+235*v**2
            return x,y,z
        silk=p.skin(mat,panel,(20,12,4),(7,5,2),7.2,crease=66)
        facet(silk)
        mottled(silk,lambda x,y,z:.18+.57*max(0,(315-y)/168)+.19*cos(.029*y),(.78,.63,.56))
        if p.near:
            p.wire(mat,[panel(i/11,.993) for i in range(12)],4.83,n=5)
            for u in (0,.997):
                for i in (0,2):
                    v=.89+i*.026
                    p.wire("Cloth.Flax",[panel(u,v),panel(u,v+.018)],1.71,n=4)
    # A folded unbleached cowl, seen empty from either side.
    prof=[(27,-197),(124,-149),(176,-55),(184,33),(174,103),(158,157),
          (145,167),(133,155),(142,84),(139,38),(104,-20),(64,-49)]
    if p.mid:prof=[prof[j] for j in (0,1,3,5,6,7,9,11)]
    if p.far:prof=[prof[j] for j in (0,3,5,7,11)]
    def drape(k,i,a,r,h):
        return r*(1+.038*cos(6*a+h*.007)+.017*cos(11*a)),h
    hood=p.l(cloth,(0,0,0),prof,Z,n=(30,18,7),shape=drape,crease=63,
             bands={i:strap for i in range(p.q(6,4,3),len(prof))})
    hood.faces[-1].mat=strap
    star_caps(hood)
    hood.transform(lambda x,y,z:(x*(.85+.00055*y),1396+1.077*y+.24*z,z-17))
    if p.hi:
        p.curve(foot,[(-212,1237,-86),(-183,1296,-49),(183,1296,-49),(212,1237,-86)],
                18,n=(9,5,4),k=(16,7,3))
        p.curve(foot,[(0,1288,-146),(0,1336,-139),(0,1369,-134),(0,1390,-88)],
                13,n=(8,5,3),k=(10,6,3))
        p.d(ANTHRACITE,(0,1234,123),58,49,Z,n=(24,11,5))
        p.r(WARM,(0,1234,144),55,38,14,Z,n=(28,12,5),bevel=0)
        p.s("Glass.Opal",(0,1234,146),(42,42,19),n=(21,11,5),m=(10,5,3))


def p_86701f98(p):
    """A graphite husk, convex on one face, hollowed on the other, in a bank of fog."""
    p.hero=(41,16)
    p.focus((2194,65137,11539),149637,-58,16)
    stone="Rock.Shell"
    edge="Rock.Lip"
    turf="Sward.Hill"
    hill="Earth.Bluff"
    mist="Air.Mist"
    # A gently sheared seed profile rather than a revolved sphere.
    n,m=p.q(68,37,14),p.q(37,19,6)
    rings=[]
    for i in range(m+1):
        u=-1.532+3.064*i/m
        y=116300+91100*sin(u)
        s=cos(u)**.89
        span=36817*s*(1-.102*sin(u)+.069*sin(2*u-.1))
        row=[]
        for j in range(n):
            v=TAU*j/n
            streak=sin(6*v+3*u)+.31*sin(27*v-15*u)+.42*sin(42*u+3*v)
            x=span*(1+.009*streak*cos(v)**2)*sin(v)+3937*sin(u)
            z=11291+2411*sin(2*u)+s*(span*.39+2151*streak*.039*cos(v)**2)
            if cos(v)>=0:z+=span*(.41 if i in (0,m) else -.181)*cos(v)**1.15
            else:z+=span*.948*cos(v)
            row.append((x,y,z-15932))
        rings.append(row)
    hull=star_caps(p.loft(stone,rings,crease=74))
    for f in hull.faces:
        if all(abs(i%n-n*.5)>n*.28 for i in f.ids):f.mat=edge
    facet(hull)
    mottled(hull,lambda x,y,z:.35+.28*cos(y*.00006+x*.00009)+.15*sin(x*.00074-y*.00017)
           +.14*cos(.00031*z+y*.00096),(.46,.51,.56))
    hull.transform(lambda x,y,z:rotate((x,y,z),Y,radians(13)))
    # A cut-out of long turf. Tiny service sheds and scrub give distance cues.
    def land(k,i,a,r,h):
        return r*(1+.065*cos(6*a-.8)+.097*sin(3*a-.14)),h
    ground=star_caps(p.l(hill,O,[(47324,0),(53280,936),(54811,2693),(52343,4450),
                  (40417,6104),(20442,6141)] if p.hi else [(49221,0),(56563,2684),(34877,6076)],
                  shape=land,n=(45,32,12),bands={3:turf,4:turf} if p.hi else {1:turf}))
    ground.transform(lambda x,y,z:(x,y+max(y-2600,0)*.316*sin(z*.00016+x*.000043),z*.693))
    facet(ground)
    for f in ground.faces:
        if all(ground.vertices[k][1]>3866 for k in f.ids):f.mat=turf
    # Loose, individually tinted fog banks just brush the lower lip.
    fog=p.s(mist,(-2316,17631,-6182),(37666,14426,18470),
            n=(24,13,6),m=(11,6,3),warp=.065)
    fog.transform(lambda x,y,z:(x+6660*sin(.00017*z+.00013*y),y+1912*cos(.00021*x),z))
    if p.hi:
        for j in range(p.q(5,2,1)):
            c=(17718*cos(j*2.1),8972+j*1830,-8900+5413*j)
            p.s(mist,c,(30927,4086+1125*cos(j),11281),n=(17,9,5),m=(8,4,3),warp=.058)
        p.slab("Stone.Tuff",(-12420,6012,18155),(18210,3241,8331),490,steps=(2,0,0))
        for j in range(3):
            x=-19311+5653*j
            p.b("Cloth.Olive",(x,8603,18538),(4293,2381,5373),442,steps=(2,0,0))
            p.slab("Cloth.Canvas",(x,9751,18538),(4513,377,5600),170,steps=(2,0,0))
            p.b(ABS,(x,8374,21218),(1260,1854,267),27,steps=(1,0,0))
        p.rod(ANTHRACITE,(-4810,7151,17850),(-4810,17271,17850),132,n=(9,5,4),bevel=0)
        if p.near:
            p.s("Light.Carmine",(-4810,17322,17850),(192,255,192),n=12,m=6)
            p.rod(COLD,(-6450,14573,17850),(-3400,14573,17850),117,n=7,bevel=0)
            for i in range(51):
                a=TAU*i/51
                r=37361+4791*sin(a*9)
                x,z=r*cos(a),r*.686*sin(a)
                y=6064+644*sin(z*.00016+x*.000043)
                if z>9711 and -24155<x<5480:continue
                p.s(turf,(x,y,z),(2111,1975+p.rng.random()*1008,1369),n=7,m=4,warp=.067)

