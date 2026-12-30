"""Machines, ceremonial objects, studio props and road vehicles."""
from metalwork import *


def p_f90e7384(p):
    """Four plated beams swivel around a single cross pin."""
    p.hero=(-33,11)
    p.focus((-123,1303,131),829,-17,10)
    body="Aluminium.Spar"
    dark="Aluminium.Ramp"
    yellow="Pigment.Signal"
    p.d(ANTHRACITE,(0,819,0),103,821,X,n=(31,15,6),bevel=6)
    for i in range(4):
        x=(i-1.5)*209
        angle=(-33,0,0,13)[i]
        outer=i in (0,3)
        with p.group((0,819,0),X,angle,(x,18 if i==3 else 0,0)):
            p.b(ANTHRACITE,(0,822,0),(198,1636,192),17,steps=(2,1,0))
            if p.far:
                p.b(body,(0,826,0),(197,1638,205),0,0,steps=0)
                continue
            intervals=[(16,399),(403,814),(819,1249),(1255,1616)]
            if not outer:intervals=[(17,298),(497,830),(834,1119),(1350,1619)]
            for k,(a,b) in enumerate(intervals):
                face=p.b(body if k%3 or outer else dark,(0,(a+b)*.5,0),(193,b-a,209),5,
                         2.6,steps=(2,0,0))
                mottled(face,lambda u,y,z:.24+.59*max(0,(262-y)/214)+.14*sin(u*.15),(.55,.49,.41))
                if p.near:
                    for xx,yy in ((-81,b-21),(81,b-21),(81,a+16),(-81,a+16)):
                        p.d(ANTHRACITE,(xx,yy,104.19),4.6,1.5,Z,n=6,bevel=0)
                    if k in (0,2):
                        rubs(p,(-54,b-68,104.49),(72,14),EDGE,Z,-21,3)
            for s in SIGNS:
                p.b(dark,(0,819+804*s,0),(202,39,213),6,steps=(2,0,0))
                if p.near:
                    for j in range(3):
                        p.b(ABS,(0,819+s*823,-55+55*j),(147,5,19),2,steps=1)
            if outer:
                s=1 if i==3 else -1
                p.d(PIT,(s*96,819,0),87,13,X,n=(29,13,5),bevel=0)
                p.d(dark,(s*104,819,0),72,11,X,n=(24,11,5),bevel=0)
                if p.near:
                    p.d(ANTHRACITE,(s*110,819,0),37,6,X,n=19,bevel=0)
                    for j in range(4):
                        p.b(dark,(s*98,243+j*373,0),(9,317,177),3,steps=1)
                    for j in range(7):
                        p.b(ABS,(s*103,931+j*23,0),(3,11,91),1.1,steps=1)
                    for xx in (-52,40):
                        p.wire(EDGE,[(xx,187,104.5),(xx+7,201,104.5),(xx+11,249,104.5)],
                                    [1.41,2.7,.54],n=4)
            if p.near and i==2:
                imprint(p,(2,1466,104.63),"Q7",66,yellow,Z,0,.116,1.13)
                for j in range(4):
                    p.b(yellow,(-53+j*19,1407,104.57),(10,21,1.21),0,0,roll=-26,steps=0)
    for y,h in ((395,196),(1236,229)):
        p.b(COAL,(0,y,0),(411,h,200),8,steps=(2,1,0))
    p.b(ABS,(0,1232,104),(273,165,19),12,steps=(2,1,0))
    p.b("Glass.Obsidian",(0,1231,114),(246,136,6),6,steps=(2,1,0))
    if p.hi:
        p.b(PIXEL,(-13,1269,117),(182,6,2.41),1,steps=1)
        for j in range(p.q(14,6,3)):
            h=20+36*(.5+.5*sin(j*7.89))
            p.b("Light.Celadon",(-97+j*(14 if p.near else 31),1191+h/2,117),(9,h,2.1),0,0,steps=0)
        p.b("Glass.Shield",(0,1231,119),(248,139,4.45),7,steps=1)
        if p.near:
            for j in range(9):
                p.b(ANTHRACITE,(-31,326+17*j,100),(247,8,8),1,steps=1)
            p.b(RED,(139,367,100),(51,22,9),3,steps=1)
            p.b(WARM,(-1,1211,-101),(349,162,16),7,steps=2)
            for x in (-98,4,105):
                p.b(ABS,(x,1210,-109),(77,121,6),5,steps=1)


def p_9a62074a(p):
    """Rucked, wet rind. The four lips are separately backed and turn out at the crown."""
    p.hero=(27,28)
    p.focus((0,657,0),572,-27,42)
    shell="Membrane.Hide"
    mouth="Membrane.Mouth"
    bed="Membrane.Floor"
    sinew="Membrane.Fibre"
    p.s(bed,(0,32,0),(479,32,421),n=(33,18,8),m=(8,4,3),foot=.86,warp=.068)
    p.s("Membrane.Pool",(0,54,0),(387,15,333),n=(24,14,6),m=(4,3,2),foot=.31,warp=.072)
    if p.hi:
        for i in range(-3,4):
            z=86*i
            w=417-13*i*i
            for s in SIGNS:
                p.curve(bed,[(161*s,95,z),(246*s,103,z+16),(w*s,69,z+71),(w*s,32,z+48)],
                        (36,14),n=(8,5,3),k=(7,4,2))
    profile=[(102,55),(158,88),(192,147),(222,236),(231,304),(229,373),(212,467),
            (184,563),(171,603),(155,615),(127,568),(158,462),(105,386),(0,357)]
    if p.mid:profile=[profile[i] for i in [0,2,4,6,8,9,10,11,13]]
    if p.far:profile=[profile[i] for i in [0,2,4,6,8,10,13]]
    def ridged(k,i,a,r,h):
        if not k:return r,h
        t=max(0,(h-508)/108)
        ripple=6*sin(a*13+.019*h)+3*sin(a*27-h*.011)+6*cos(4*a-.97)
        return r+(r/222)*ripple-11*t*cos(4*a), h+(5-28*t)*cos(a*4)
    main=p.l(shell,O,profile,n=(42,22,9),shape=ridged,
        bands={i:mouth for i in range(p.q(9,5,4),len(profile))},crease=67)
    mottled(main,lambda x,y,z:.86-.00115*y+.26*sin(z*.06+.011*y),(.32,.34,.28))
    if p.hi:
        for i in range(p.q(15,9,0)):
            a=i*TAU/p.q(15,9,0)
            def joint(r,h,dt):return (r*sin(a+dt),h,r*cos(a+dt))
            pts=[joint(r,h,dt) for r,h,dt in ((306+27*sin(i*22),55,.21),(181,92,.08),
                      (207,174,0),(239,322,.071),(209,479,.028),(154,592,-.03))]
            p.wire(sinew if i%3==0 else bed,pts,[7,23,15,8,6,4],n=(7,5,3))
            if p.near and i%2:
                p.wire(mouth,[pts[2],joint(221,204,-.102),joint(233,268,-.166),joint(216,327,-.25)],
                    [7,5,4,2.3],n=5)
    for j in range(4):
        a0=j*pi/2+.11
        def lip(u,v):
            w=sin(pi*u)**.78
            a=a0+.764*(2*u-1)*(1-.034*v)
            h=537+v*(75+113*w+13*sin(j*15))+6*sin(8*u+3*j)
            r=179-38*v-62*w*sin(v*pi*.65)+54*v**3*w+14*(1-w)*v+8*sin(5*u+v*2)
            d=(22+17*w)*(1-.68*v)
            return ((r*sin(a),h,r*cos(a)),((r-d)*sin(a),h,(r-d)*cos(a)))
        part=relief(p,shell,lip,(9,6,3),(13,8,4),edge=mouth)
        mottled(part,lambda x,y,z:.19+.51*sin(y*.013),(.59,.37,.36))
        if p.hi:
            edge=[lip(i/14,1)[0] for i in range(15)]
            p.wire(mouth,edge,[6.3+2.4*sin(pi*i/14) for i in range(15)],n=(6,4,3),crease=32)
            if p.near:
                for u in (.22,.39,.6,.78):
                    p.wire(sinew,[lip(u,i/6)[0] for i in range(7)],[5,7,5,4,4,3,1.8],n=5)
                for u in (.16,.71):
                    x,y,z=lip(u,.97)[0]
                    p.s("Membrane.Pool",(x,y-12,z),(8,21,9),n=8,m=5,warp=.08)



def p_a1e4e6cd(p):
    """Ceiling carriage, washable shell, screen bezel and curled memo slips."""
    p.hero=(27,11)
    p.focus((-86,339,182),614,-19,13)
    paint="Paint.Cloud"
    edge="Ceramic.Hatch"
    blue="Light.Pixel"
    p.b(ANTHRACITE,(0,887,0),(1168,88,194),13,steps=(3,1,0))
    for s in SIGNS:
        p.b(WARM,(0,853,85*s),(1183,53,44),11,steps=(2,1,0))
        if p.hi:
            p.b(ABS,(0,899,98*s),(1134,9,9),3,steps=1)
            for j in (-489,-304,357,513):
                raised(p,(j,862,107*s),12,(0,0,s),EDGE)
    p.b(edge,(-44,792,0),(352,127,288),24,steps=(3,1,0))
    p.d(WARM,(-37,706,0),107,145,n=(30,15,7))
    p.b(paint,(-55,655,0),(413,84,299),19,steps=(4,1,0))
    p.slab(PIT,(-9,26,0),(623,52,301),32,steps=(3,1,0))
    housing=p.hull(paint,[(36,688,361,37,-8,0),(67,789,392,43,-12,0),
             (513,799,396,36,-12,0),(631,681,381,33,21,0),(656,612,329,41,23,0)],steps=(3,1,0))
    mottled(housing,lambda x,y,z:.21+.56*max(0,1-y/231)+.19*sin(.023*x),(.58,.6,.53))
    p.b(edge,(-162,237,212),(443,308,122),23,steps=(4,1,0))
    p.b(ABS,(-162,239,275),(356,241,18),23,steps=(3,1,0))
    if p.far:p.b(ABS,(151,316,-201),(169,348,46),0,0,steps=0)
    p.b(blue,(-162,239,284),(331,215,12),19,steps=(3,1,0))
    p.d("Light.Chart",(-161,239,291),86,6,Z,n=(37,21,9),bevel=0)
    if p.hi:
        for s in SIGNS:p.s(ABS,(-161+s*31,258,295),(11,21,5.2),n=(11,7,4),m=(6,4,3))
        tracer(p,ABS,(-161,245,295),59,(117,243),8,n=(21,10,4))
        p.b("Glass.Halo",(-162,239,296),(344,227,19),21,steps=(3,1,0))
    p.b(edge,(15,490,200),(221,221,47),36,steps=(3,1,0))
    p.l(ANTHRACITE,(15,492,215),[(85,0),(87,19),(77,36),(62,39),(40,49)]
        if p.hi else [(81,0),(77,40)],Z,n=(31,15,7),bands={0:WARM,1:COLD,2:ABS,3:CAST})
    p.d("Glass.Obsidian",(15,492,261),54,15,Z,n=(21,11,6),bevel=0)
    if p.hi:
        p.d(blue,(15,492,269),22,8,Z,n=(18,9,5))
        p.s("Glass.Cornea",(15,492,269),(48,47,17),n=(20,10,5),m=(9,5,3))
        p.b(ANTHRACITE,(257,181,195),(149,161,26),13,steps=(3,1,0))
        p.b(WARM,(257,180,210),(121,114,19),11,steps=(3,1,0))
        p.b(COAL,(259,210,219),(82,14,9),5,steps=1)
        p.b(paint,(385,401,0),(106,331,231),19,steps=(3,1,0))
        p.b(ANTHRACITE,(-406,235,4),(53,152,261),12,steps=(2,1,0))
        p.b(WARM,(-132,391,-199),(406,319,31),22,steps=(3,1,0))
        p.b(edge,(171,307,-197),(221,446,48),26,steps=(2,1,0))
        p.curve(ABS,[(316,454,-164),(503,592,-241),(350,762,-189),(83,786,-111)],
                  13,n=(7,4,3),k=(13,7,3))
        for i,(x,y,hang,roll) in enumerate(((218,359,200,6),(121,311,201,-13),
                       (293,454,200,-7),(-208,486,197,4),(269,553,194,16))):
            with p.group((x,y,0),Z,roll):
                def note(u,v):
                    return (x+91*(u-.5),y+76*(v-.5),hang-3+16*(1-v)**3+3*(u-.3)**2)
                p.skin("Paper.Saffron" if i in (0,3) else "Paper.Ivory",note,(6,4,2),(4,3,2),3.8)
                if p.near:
                    for j in range(3):
                        v=.36+.171*j
                        p.wire("Paper.Carbon",[add(note(t,v+sin(j*t*11)*.026),(0,0,2))
                            for t in (.18,.34,.48,.58,.77-.063*j)],1.24,n=4)
        if p.near:
            for i in range(12):
                p.b(ABS,(-151,278+21*i,-215),(252,10,6),2,steps=0)
            for j in range(5):
                for i in range(4):
                    p.d(ABS,(438,409+j*22,(i-2)*27),6,6,X,n=7,bevel=0)
            p.b(WARM,(-249,56,201),(164,22,23),6,steps=1)
            for x in (-317,-111):
                for y in (773,821):
                    p.d(ANTHRACITE,(x*.59,y,144),9,13,Z,n=8,bevel=0)
            for x,y in ((-330,353),(13,131)):
                rubs(p,(x,y,272.98),(55,13),ANTHRACITE,Z,-16,5)
            for x in (-349,24):
                for y in (107,366):raised(p,(x,y,273),7,Z,CAST)


def p_1eae6b1a(p):
    """A compact gull wing. Variable camber, trailing flaps and a hollow duct."""
    p.hero=(33,29)
    p.focus((0,309,0),2404,16,28)
    white="Paint.Gull"
    dull="Ceramic.Hatch"
    joint="Aluminium.Spar"
    p.l(white,O,[(278,-776),(324,-690),(357,-301),(361,377),(325,681),(289,796),
       (241,843),(214,831),(196,773),(169,498),(162,-366),(219,-680),(238,-764)]
       if p.hi else [(283,-738),(348,0),(257,819),(175,789),(181,-726)],
       Z,n=(34,21,8),loop=True,crease=68,bands={0:joint,6:EDGE,8:CAST,9:ANTHRACITE,10:CAST,11:WARM} if p.hi else {3:CAST})
    if p.hi:
        p.r(ABS,(0,0,83),214,133,86,Z,n=(20,11,5),bevel=0)
        p.r(WARM,(0,0,138),156,128,53,Z,n=(20,11,5),bevel=0)
        if p.near:
            for i in range(11):
                with p.group(axis=Z,angle=i*360/11):
                    p.b(dull,(0,152,176),(27,56,76),7,roll=24,steps=1)
    for s in SIGNS:
        # Station data describes the changing incidence and planform, millimetres.
        wing=[(194,6,0,154,668),(509,62,34,158,836),(1191,189,21,125,746),
              (2077,215,-151,89,575),(2715,135,-403,61,376),
              (3018,90,-585,32,179),(3106,86,-611,16,37)]
        if p.far:wing=[wing[i] for i in (0,1,3,4,6)]
        rings=[]
        for x,h,z,b,d in loft_spline(wing,p.q(4,2,1)):
            ring=[]
            for i in range(p.q(26,13,5)):
                a=TAU*i/p.q(26,13,5)
                t=cos(a)
                ring.append((x*s,h+b*(sin(a)*(.81+.32*t)+.23*(1-t*t))+.041*d*t,z+d*t))
            rings.append(ring)
        sheet=p.loft(white,rings,crease=67)
        mottled(sheet,lambda x,y,z:.25-.00072*z+.11*sin(.009*x),(.62,.58,.54))
        p.b(dull,(407*s,-134,3),(118,215,554),47,roll=s*12,steps=(3,1,0))
        p.wire(joint,[(s*295,64,347),(s*293,415,278),(s*229,547,5),(s*205,565,-186)],
                31,n=(11,7,4))
        p.wire(white,[(s*421,-101,186),(s*512,-346,6),(s*508,-370,-201)],
              [54,46,29],n=(10,7,4))
        p.b(ABS,(s*514,-390,-113),(89,51,341),24,steps=(2,1,0))
        if p.hi:
            p.rod(GRIP,(s*219,552,-134),(s*218,552,42),43,n=(13,7,4),bevel=0)
            p.rod(dull,(s*291,189,327),(s*211,435,-411),24,n=(9,6,4),bevel=0)
            p.b(dull,(s*214,411,-387),(116,186,173),33,steps=(2,1,0))
            outline=[(611*s,-726),(1233*s,-675),(1780*s,-727),(2277*s,-809)]
            p.wire(joint,[(x,h,z) for (x,z),h in zip(outline,(85,173,187,154))],
                    [39,34,26,22],n=(7,4,3))
            if p.near:
                flap=section(p,dull,[(s*512,58,-730,46,138),(s*1122,143,-704,39,167),
                    (s*1836,187,-683,32,136),(s*2389,136,-818,19,65)],
                    X,n=11,m=3,power=.84)
                for j in range(3):
                    x=s*(692+621*j)
                    p.b(joint,(x,87+(j>0)*72,-704),(79,144,98),27,steps=2)
                for j in range(5):
                    raised(p,(s*467,-134,176-83*j),11,(s,0,0),CAST)
    p.rod(COLD,(-213,565,-181),(213,565,-181),24,n=(11,7,4),bevel=0)
    p.b(dull,(0,396,-387),(502,238 if p.far else 64,185),19,steps=(3,1,0))



def plume(p,c,axis,width,length,bias):
    """Sculpted emissive flame tip using the common blue and ochre ramp."""
    a=[(.71,0),(.83,.09),(.76,.16),(.81,.24),(.69,.35),(.61,.44),
        (.63,.51),(.42,.63),(.37,.72),(.13,.89),(.05,1)]
    if p.mid:a=[a[k] for k in (0,1,3,5,7,9,10)]
    if p.far:a=[a[k] for k in (0,3,7,10)]
    beam=p.l("Light.Wick",c,[(r*width,t*length) for r,t in a],axis,n=(20,11,6),
             uv=[.992-.981*t for r,t in a],crease=76)
    lateral=Z if abs(axis[2])<.8 else X
    def flow(x,y,z):
        q=(x,y,z)
        t=dot(sub(q,c),axis)/length
        return add(q,mul(lateral,width*(bias*t*t+.084*t*sin(18*t))))
    beam.transform(flow)


def p_07b05eb5(p):
    """Two small enameled shells with scuffed toe caps and luminous exhaust."""
    p.hero=(32,9)
    p.focus((76,187,48),294,58,-17)
    red="Enamel.Jet"
    rim="Enamel.Taillight"
    hot="Alloy.Tempered"
    for s in SIGNS:
        with p.group(axis=Y,angle=14*s,shift=(98*s,0,s*39)):
            h=148+27*s
            with p.group(shift=(0,h,0)):
                levels=[(13,0,39,65,116),(26,0,40,69,125),(54,0,39,71,124),
                       (78,0,33,64,112),(95,0,23,59,97),(117,0,4,54,78),
                       (151,0,-9,53,65),(234,0,-12,57,67),(301,0,-12,63,71)]
                if p.far:levels=[levels[k] for k in (0,2,5,6,8)]
                boot=section(p,red,levels,n=(26,13,6),m=(2,1,1),power=.85)
                mottled(boot,lambda x,y,z:.16+.56*max(0,(72-y)/62)+.17*sin(.09*y),(.59,.43,.36))
                if p.hi:
                    p.hull(rim,[(9,119,209,59,0,37),(17,135,243,66,0,38),
                               (29,139,248,68,0,39)],steps=(4,2,0))
                    p.hull(ANTHRACITE,[(3,105,207,49,0,33),(15,128,234,59,0,39)],
                          steps=(4,1,0))
                else:
                    p.b(COAL,(0,7,35),(109,27,196),0,0,steps=0)
                p.l(rim,(0,0,-12),[(59,271),(73,280),(79,304),(76,324),(72,329),(63,330),
                      (58,320),(55,284)] if p.hi else [(63,273),(76,322),(55,326)],
                      n=(32,16,7),loop=p.hi,bands={5:GRIP,6:ABS},crease=59)
                p.d(TREAD,(0,299,-12),57,13,n=(25,14,6),bevel=0)
                p.d(hot,(0,-1,2),53,24,Y,n=(25,14,6))
                if p.hi:
                    p.r(COLD,(0,-13,2),52,43,14,n=(21,12,5),bevel=0)
                    p.d(ABS,(0,-15,2),42,8,n=(19,11,5),bevel=0)
                    p.d("Light.Ion",(0,-19,2),33,6,n=(19,10,5),bevel=0)
                    p.t(WARM,(0,148,-8),56,4.1,Y,n=(28,14,6),m=(6,4,3)).transform(
                        lambda x,y,z:(x,y,(z+8)*1.185-8))
                    if p.near:
                        for j in range(6):
                            p.b(WARM,(0,1,71+j*12),(64,12,5),1,steps=1)
                        with surface_print(p,boot,0):
                            for x,y in ((-16,74),(37,53),(-25,217)):
                                for j in range(5):
                                    p.wire(EDGE,[(x+j*1.57+q*3,y+2.3*j-q*1.66,0) for q in range(5)],
                                           [.24,.55,.76,.57,.32],n=5)
                        for j in range(3):
                            raised(p,(s*55,193+27*j,-12),6,(s,0,0),ALU)
                with p.group(shift=(0,-15,2)):
                    plume(p,O,(0,-1,0),41,h-15,.52+s*.24)


def p_68447d39(p):
    """A little warm, glowing cap on an unbranded staggered masonry of blocks."""
    p.hero=(26,22)
    p.focus((1,16,1),26,-22,17)
    scarlet="Light.Brick"
    grey="Resin.Block"
    slate="Ceramic.Hatch"
    if p.far:
        p.slab(grey,(0,1.6,0),(31.7,3.2,31.7),0,0,steps=0)
        p.b(slate,(0,7.5,0),(16,9,16),0,0,steps=0)
    else:
        for i in range(2):
            p.slab(grey if i else slate,((i-.5)*16,1.59,0),(15.94,3.18,31.89),.35,.12,steps=(2,1,0))
        for i in range(4):
            for j in range(4):
                if i in (0,3) or j in (0,3):
                    x,z=(i-1.5)*8,(j-1.5)*8
                    p.d(grey if i>1 else slate,(x,3.99,z),2.37,1.88,n=(16,8,5),bevel=.12)
        for s in SIGNS:
            p.slab(grey,(0,5.02,4*s),(15.73,3.88,7.81),.31,.09,steps=(2,1,0))
        p.hull(slate,[(6.82,15.85,15.85,.35),(9.67,13.71,13.71,.37),
                       (11.87,8.04,8.04,.54)],steps=(3,1,0))
        if p.near:
            for i in range(4):
                for j in range(3):
                    p.r("Resin.Block",((i-1.5)*8,.03,(j-1)*8),2.91,2.29,.37,n=12,bevel=0)
    p.d(RED,(0,11.89,0),3.75,1.82,n=(22,14,6))
    cap=p.hull(scarlet,[(12.21,8.11,8.11,.62),(12.75,8.44,8.44,.65),(15.13,8.44,8.44,.65),
                      (15.61,7.71,7.71,.61),(23.52,7.38,7.38,.65),(25.31,7.21,7.21,.71),
                      (25.66,6.41,6.41,.76)],steps=(5,2,0))
    mottled(cap,lambda x,y,z:.31+.22*cos(4*x+y),(.48,.33,.21))
    p.d(scarlet,(0,26.39,0),2.42,1.79,n=(25,13,7),bevel=.13)
    if p.hi:
        for j in range(4):
            with p.group(axis=Y,angle=j*90):
                p.b(RED,(0,19.61,3.735),(5.81,7.4,.32),.33,steps=(2,1,0))
                p.b(scarlet,(0,19.47,3.846),(5.16,6.84,.29),.27,steps=(2,1,0))
                if p.near:
                    for i in range(3):
                        scar(p,(1.8-.24*i,22.14-.36*i,3.99),1.09,.069,
                            "Paint.Cream",Z,29,.034)

