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
        if p.far:
            wing=[(x,y,z*1.1,b,d*1.125) for x,y,z,b,d in [wing[i] for i in (0,1,3,4,6)]]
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
    p.slab("Steel.Arena",(0,-3,26),(313,12,209),49,steps=(4,1,0))
    if p.hi:
        for s in SIGNS:
            p.d("Paint.Soot",(96*s,3,36*s+22),47,1.3,n=(24,13,5),bevel=0)
            p.d("Light.Brick",(96*s,3.81,36*s+22),16,1.3,n=(17,11,4),bevel=0)
    for s in SIGNS:
        with p.group(axis=Y,angle=14*s,shift=(98*s,0,s*39)):
            h=148+27*s
            with p.group(shift=(0,h,0)):
                levels=[(13,0,39,65,116),(26,0,40,69,125),(54,0,39,71,124),
                       (78,0,33,64,112),(95,0,23,59,97),(117,0,4,54,78),
                       (151,0,-9,53,65),(234,0,-12,57,67),(301,0,-12,63,71)]
                if p.far:levels=[levels[k] for k in (0,2,5,6,8)]
                boot=section(p,red,levels,n=(26,13,5),m=(2,1,1),power=.85)
                mottled(boot,lambda x,y,z:.16+.56*max(0,(72-y)/62)+.17*sin(.09*y),(.59,.43,.36))
                if p.hi:
                    p.hull(rim,[(9,119,209,59,0,37),(17,135,243,66,0,38),
                               (29,139,248,68,0,39)],steps=(4,2,0))
                    p.hull(ANTHRACITE,[(3,105,207,49,0,33),(15,128,234,59,0,39)],
                          steps=(4,1,0))
                else:
                    p.b(COAL,(0,7,35),(109,27,223),0,0,steps=0)
                p.l(rim,(0,0,-12),[(59,271),(73,280),(79,304),(76,324),(72,329),(63,330),
                      (58,320),(55,284)] if p.hi else [(63,273),(76,322),(55,326)],
                      n=(32,16,7),loop=p.hi,bands={5:GRIP,6:ABS},crease=59)
                p.d(TREAD,(0,299,-12),57,13,n=(25,14,6),bevel=0)
                p.d(hot,(0,-1,2),53,32 if p.far else 24,Y,n=(25,14,6))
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
                    p.r("Resin.Graphite",((i-1.5)*8,.03,(j-1)*8),2.91,2.29,.37,n=12,bevel=0)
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



def p_f01c93b6(p):
    """A child's toy boot laid on its outer seam, with a freely drawn reversed N."""
    p.hero=(33,26)
    p.focus((-17,2,42),102,-14,16)
    leather="Hide.Porter"
    sole="Timber.Unsealed"
    upper="Hide.Tobacco"
    ink="Paper.Carbon"
    welt="Hide.Charred"
    sketch=[(-73,0),(-67,-8),(-51,-16),(-27,-20),(-9,-19),(14,-15),
            (40,-18),(51,-15),(56,-6),(55,11),(50,16),(36,18),
            (14,15),(-12,18),(-34,19),(-52,15),(-68,8)]
    cutout(p,sketch,welt,27,7,.036,(3,1,1),binding=leather)
    tread=cutout(p,sketch,sole,31,4.1,.042,(3,1,1))
    mottled(tread,lambda x,y,z:.38+.31*cos(.055*x)+.28*sin(y*.3),(.38,.33,.28))
    cutout(p,[(18,-14),(31,-17),(48,-16),(54,-9),(54,9),(49,16),(30,17),(18,14)],
           leather,37,11,.042,(3,2,1))
    cutout(p,[(19,-13),(29,-16),(48,-15),(53,-9),(53,9),(47,15),(30,16),(19,14)],
           welt,43,3,.03,(3,1,1))
    # Rounded leather vamp, then the shaft, both shaped about the long foot axis.
    foot=section(p,leather,[(-70,0,22,4,5),(-60,0,19,12,9),
        (-37,0,14,17.7,15),(-16,0,9,17.4,17),(6,0,4,15.7,24),
        (28,0,1,15.7,27),(47,0,4,15,22),(53,0,12,10,15)],X,
        n=(20,11,6),m=(2,1,1),power=.83)
    shaft=section(p,upper,[(-111,26,1,29,20),(-95,26,1,28,19),(-60,25,2,26,16),
            (-29,23,0,23,15),(-11,23,0,22,15),(5,27,0,23,16)],Z,
            n=(24,12,7),m=(2,1,1),power=.91,caps=(welt,leather))
    mottled(shaft,lambda x,y,z:.35+.17*sin(z*.26)+.09*cos(x*.14),(.39,.28,.21))
    # The cuff and the side of the welt share a short flat contact.
    band=p.l(leather,(26,0,-102),[(25,-11),(29,-13),(32,-11),(31,7),(27,13),(24,-6)]
        if p.hi else [(29,-18),(31,7)],Z,n=(32,15,7),loop=p.hi)
    band.transform(lambda x,y,z:(x,y*.713,z))
    if p.hi:
        p.d(welt,(26,0,-113),24,3,Z,n=(26,13,7),bevel=0).transform(lambda x,y,z:(x,.66*y,z))
        for s in SIGNS:
            p.b(upper,(28,s*18,-107),(9,5,30),3,steps=(2,1,0))
            p.wire(welt,[(4,s*5,-101),(4,s*6,-68),(3,s*7,-43),(1,s*5,-18)],1.24,n=(6,4,3))
            if p.near:
                for j in (0,1):
                    p.curve("Cloth.Flax",[(44,s*13,-91+21*j),(32,s*27,-72+23*j),
                        (30,s*11,-83+17*j),(13,s*9,-51+22*j)],.87,n=5,k=13)
                p.s("Alloy.OldNickel",(28,s*15,-10),(6,2.3,6),n=11,m=6)
        # Individually spaced marker strokes. The middle diagonal runs backwards.
        strokes=[[(-52,-7),(-48,5),(-44,9),(-40,1),(-37,-9)],
                 [(-50,-2),(-40,0)],[(-34,9),(-33,-8),(-21,8),(-20,-8)],
                 [(-15,9),(-14,-8)],[(-17,9),(-9,9),(-5,6),(-3,1),(-4,-5),(-10,-9),(-17,-9)],
                 [(-1,8),(5,-.4),(12,8)],[(5,-.4),(7,-8)]]
        for i,path in enumerate(strokes):
            p.wire(ink,[(x,y,33.06+i*.0126) for x,y in path],
                   [.94+.22*sin(j*14+i) for j in range(len(path))],n=(7,4,3))
        if p.near:
            for j in range(16):
                x=-46+j*3.63
                for s in SIGNS:
                    y=s*(16.7-4.3*((x+24)/35)**2)
                    p.b(welt,(x,y,33.046),(2.25,.34,.4),.15,roll=-s*.36*(x+22),steps=0)
            for j in range(7):
                scar(p,(-59.2+.83*j,-2.6+j*.58,33.058),6.2,.65,welt,Z,21,.21)
    for node in p.parts:
        node.transform(lambda x,y,z:(x,max(-18.91,y),z))



def p_6ca3c209(p):
    """Hand-sewn auxiliary sail, deployed opposite a ribbed dark fin."""
    p.hero=(26,18)
    p.focus((241,491,46),598,17,18)
    cloth="Canvas.Patch"
    joint="Canvas.Rib"
    black="Hide.Bat"
    horn="Spar.Horn"
    bone="Pigment.Bone"
    leather="Hide.Saddle"
    tail=section(p,horn,[(0,0,0,84,86),(54,0,0,87,89),(231,5,0,68,70),(460,-9,2,46,52),
            (675,-33,7,27,33),(873,-74,3,9,12)],n=(20,10,7),m=(3,1,1),power=.95)
    p.r(ANTHRACITE,(0,17,0),100 if p.far else 93,78,33,n=(22,11,7),bevel=0)
    for s in SIGNS:
        # Fan of unequal spars with a shallow catenary between each pair.
        tips=([(79,133),(381,245),(482,418),(562,641),(617,839),(291,857),(7,882)] if s>0 else
              [(71,130),(312,236),(445,401),(533,558),(576,808),(278,864),(128,889)])
        def sail(u,v):
            a=v*(len(tips)-1)
            i=min(len(tips)-2,int(a));t=a-i
            x,y=tips[i];b,c=tips[i+1]
            scallop=sin(pi*t)*(38 if i not in (0,5) else 13)
            tx=((x+(b-x)*t)-scallop)*s
            ty=y+(c-y)*t-scallop*.37
            bx=17*s-74*v**2
            by=141+733*v
            return (bx+(tx-bx)*u,by+(ty-by)*u,
                     -7+55*sin(u*pi*.82)+14*sin(3*v+.9*s)-17*sin(pi*t)*u**.74-36*v*u)
        sheet=facet(p.skin(cloth if s>0 else black,sail,(31,13,7),(10,5,4),
                          6.4 if s>0 else 11,edge=joint if s>0 else horn))
        mottled(sheet,lambda x,y,z:.19+.34*sin(.023*x+.012*y)+.26*max(0,(512-y)/380),(.53,.44,.37))
        if p.hi:
            for j in range(1,6):
                v=j/6
                pole=[add(sail(i/9,v),(0,0,-5 if s>0 else 1)) for i in range(10)]
                p.wire(WARM if s>0 else horn,pole,[13-i*.92 for i in range(10)],n=(7,4,3))
            edge=[sail(1,i/30) for i in range(31)]
            p.wire(joint if s>0 else horn,edge,6.1,n=(6,3,3))
            if s==1:
                # Skull pennant painted from a new silhouette with a chipped tooth.
                with surface_print(p,sheet,0):
                    p.s(bone,(248,551,2),(102,91,6),n=(19,12,6),m=(9,6,4))
                    p.b(bone,(250,476,4.1),(113,59,9),13,steps=(2,1,0))
                    for d in SIGNS:
                        p.s(ABS,(248+d*41,543,7),(26,29,4.14),n=(11,7,4),m=(6,4,3))
                    p.s(ABS,(249,510,7),(10,12,4.9),n=(9,6,4),m=(5,4,3))
                    for i in (-1,0,1):
                        p.b(ABS,(250+25*i,464,7),(7,29,12),.8,steps=0)
                    if p.near:
                        for d in SIGNS:
                            p.wire(bone,[(248+d*(111+13*i),553+14*i,2) for i in range(5)],
                                   [9,9,8,8,8],n=6).transform(lambda x,y,z:(x,y,z*.36+1.8))
                if p.near:
                    for i in range(27):
                        p.wire(STITCH,[add(sail(.967,v),(0,0,3.4)) for v in ((i+.07)/27,(i+.68)/27)],
                               2.37,n=4)
        if p.near and s<0:
            for j in range(9):
                p.d(horn,(-59,136+j*42,5),23,31,X,n=8,bevel=0)
    if p.hi:
        for j,(h,r) in enumerate(((89,91),(190,79),(351,68),(542,54))):
            x=[0,4,0,-17][j]
            p.r(leather,(x,h,0),r,r-18,47,n=(22,11,6),bevel=0)
            p.b(WARM,(x,h,r-1),(47,56,17),9,steps=(2,1,0))
            p.b(GRIP,(x,h,r+6),(32,37,7),6,steps=(2,1,0))
            raised(p,(x,h,r+9),6,Z,COLD)
        p.wire(COLD,[(58,44,31),(74,137,34),(54,321,47),(30,488,32),
                   (9,556,41),(-21,736,27)],11,n=(8,5,3))


def p_cfc642ab(p):
    """Thick rolled brim and a lumpy hand-knit crown with wire stalks."""
    p.hero=(29,19)
    p.focus((-64,178,2),256,-30,23)
    yarn="Wool.Chestnut"
    edge="Wool.Bark"
    bead="Ceramic.Orbital"
    def fibre(i,k,a,r,h):
        wave=1.26*sin(12*a+.22*h)+2.1*sin(5*a+h*.073)+1.36*cos(3*a)
        return r+wave*(.08 if r<18 else .43),h+(1.9*sin(a*7+h*.02)+.8*cos(a*19))*(h>5)
    profile=[(81,0),(98,0),(111,6),(116,13),(117,19),(113,28),(99,32),(98,38),
             (87,65),(85,77),(72,91),(60,99),(54,112),(36,123),(16,135),(5,136),
             (5,123),(28,113),(45,103),(63,83),(75,59),(82,31)]
    if p.mid:profile=[profile[i] for i in (0,1,3,5,6,8,10,11,13,15,16,19,21)]
    if p.far:profile=[profile[i] for i in (0,1,3,6,10,15,19,21)]
    crown=p.l(yarn,O,profile,n=(54,29,10),shape=fibre,loop=True,uv=[4-h/73-.075*j for j,(r,h) in enumerate(profile)],
              bands={i:edge for i in range(6 if p.near else 3)},crease=76)
    for f in crown.faces:
        if f.uv:f.uv=[(u*7,v) for u,v in f.uv]
    crown.transform(lambda x,y,z:(x-y*.066,y,z*1.036))
    if p.hi:
        for j,(r,h) in enumerate(((100,36),(84,74),(61,98),(37,121))):
            band=p.t(yarn if not j else edge,(-h*.06,h,0),r,6.3,
             (.034*sin(j),1,.056*cos(j)),n=(33,16,6),m=(6,4,3))
            band.transform(lambda x,y,z:(x,y+1.8*sin(atan2(x,z)*7+.02*y),z*1.036))
        if p.near:
            for i in range(54):
                t=TAU*i/54
                p.wire(edge if i%4 else yarn,[(r*sin(t+a),h+1.5*cos(7*t),r*cos(t+a)*1.036)
                    for h,r,a in ((4,105,-.043),(10,114,-.027),(24,115,.02),(31,101,.061))],
                    2.31,n=5)
    for s in SIGNS:
        y=161+s*6
        c=(s*164,y,36)
        p.wire(CAST,loft_spline([(s*56,88,21),(s*73,126,21),(s*86,156,32),
                       (s*121,182,29),(s*148,181,36),c],p.q(4,2,1)),3.46,n=(9,6,3))
        p.s(bead,c,(23,22,23),n=(19,13,7),m=(12,7,4),warp=.048)
        if p.hi:
            p.s(ABS,(s*161,y-5,56),(7,8,4),n=(12,7,4),m=(6,4,3))
            if p.near:
                p.s("China.Bone",(s*161+3,y-3,59),(2.1,2.5,1.8),n=7,m=4)
                p.s(edge,(s*60,96,20),(9,8,11),n=11,m=6,warp=.06)



def p_4844a62c(p):
    """A narrow type basket nesting between two raised, veined elytra."""
    p.hero=(27,33)
    p.focus((0,132,87),346,-17,39)
    shell="Shell.Elytron"
    plate="Shell.Pronotum"
    olive="Shell.Olive"
    old="Metal.Pewter"
    cream="Paper.Aged"
    p.s(olive,(0,96,-41),(141,82,164),n=(20,13,6),m=(9,7,3),warp=.042)
    p.hull(plate,[(81,278,66,24,0,85),(167,316,77,29,0,72),(231,289,55,16,0,60)],
           Z,steps=(3,1,0))
    for s in SIGNS:
        for i in range(3):
            x=(243+56*(i%2))*s
            z=138-178*i
            c=(x,7,z)
            if p.far and i==0:continue
            p.wire(plate,[(62*s,83,53-i*84),(s*166,108-i*6,101-i*136),
                (x*.89,128-9*i,z*.91),(x,39,z),c],
                [22,17,11.2,7,4.6],n=(8,5,3))
            p.slab(plate,c,(22,14,37),9,steps=(2,1,0))
            if p.hi:
                p.s(shell,(x*.89,128-9*i,z*.91),(14,16,14),n=(9,6,4),m=(5,3,2))
        # Hinged covers part behind, leaving enough room for the paper carriage.
        with p.group((s*102,121,-58),Z,41*s,(8*s,0,0)):
            half=section(p,shell,[(-226,134*s,140,10,12),(-171,125*s,151,43,42),
                    (-29,126*s,171,68,58),(73,124*s,152,59,43),(110,125*s,139,16,16)],
                    Z,n=(14,11,4),m=(3,1,1),power=.85)
            mottled(half,lambda x,y,z:.2+.37*cos(x*.21+z*.031),(.51,.43,.35))
            if p.near:
                for j in range(-1,2):
                    p.curve(plate,[(s*(120+j*15),160,-175),(s*(122+36*j),215,-119),
                        (s*(119+35*j),252,32),(s*(123+j*8),152,109)],2.45,n=5,k=9)
        if p.hi:p.s(olive,(s*145,94,141),(29,33,72),n=(13,9,4),m=(7,5,3))
        if p.hi:
            p.s("Glass.Scout",(s*154,110,175),(21,24,30),n=(13,9,5),m=(8,5,3))
            p.curve(plate,[(s*131,61,211),(s*170,46,236),(s*102,31,269),
                   (s*78,45,244)],(10,1.4),n=(7,5,3),k=(11,6,3))
    # Type rows slope toward the user. Space bar has a polished thumb well.
    with p.group((0,98,160),X,13):
        p.slab(COAL,(0,98,160),(259,15,124),13,steps=(2,1,0))
        p.b(GRIP,(0,112,222 if p.far else 209),(164,15,35 if p.far else 15),4,steps=(3,1,0))
        if p.hi:
            for j in range(4):
                for i in range(10-j%2):
                    x=(i-(9-j%2)*.5)*24
                    z=121+j*23
                    keytop=p.l(old,(x,112,z),[(9,-9),(10,8),(8,10)] if p.near else [(9,-9),(10,10)],
                        Y,n=(7,5,4))
                    keytop.faces[-1].mat=COAL
            if p.near:
                for i in range(5):
                    imprint(p,((i-2)*24,122.08,144),"DFGHJ"[i],7,"Paper.Ivory",Y,180,.15)
    p.d(TREAD,(0,169,26),38,298,X,n=(20,11,5))
    for s in SIGNS if p.hi else ():
        p.d(WARM,(s*159,170,27),38,48,X,n=(15,8,4),bevel=0)
        if p.near:p.d(COAL,(s*183,170,27),18,11,X,n=11,bevel=0)
    def vellum(u,v):
        x=(u-.5)*236
        return (x,172+125*v+3*u-4*u*v,5-21*v+5.3*cos(x*.026)+37*(1-v)**4-26*v**5)
    paper=p.skin(cream,vellum,(9,7,2),(10,7,3),1.95,edge="Paper.Ivory")
    mottled(paper,lambda x,y,z:.21+.41*sin(x*.036+.043*y),(.52,.48,.42))
    if p.near:
        p.rod(COLD,(-134,185,54),(136,185,54),4.1,n=7,bevel=0)
        for j in range(6):
            for k in range(3 if j!=5 else 1):
                a=.132+k*.227
                path=[add(vellum(a+q*.042,.77-.046*j),(0,0,1.1)) for q in range(5)]
                p.wire("Paper.Carbon",path,.61,n=4)



def p_863af089(p):
    """A carved folk Hannya. Horns and fangs are pinned into the weathered gesso."""
    p.hero=(21,15)
    p.focus((-7,156,53),229,11,13)
    pale="Mask.Gesso"
    red="Mask.Undercoat"
    bone="Pigment.Bone"
    dark="Timber.Ebony"
    eye="Metal.Pewter"
    reed="Cloth.Straw"
    p.s("Earth.Humus",(0,10,-11),(156,10,104),n=(29,14,7),m=(6,4,3),foot=.86,warp=.063)
    p.b("Timber.Drift",(0,65,-11),(62,107,82),9,steps=(2,1,0))
    for s in SIGNS:
        for j in range(p.q(7,4,1)):
            x=(44+8.7*j)*s
            a=101+164*(.5+.5*cos(8*j+s))
            tip=(s*(134+33*sin(j)),a,-44+35*sin(2*j))
            if p.hi:
                blade_leaf(p,[(x,10,-36),(x+45*s,a*.6,-37),(tip[0]-26*s,a*.91,tip[2]),tip],
                    18,mat="Flora.Leaf" if j%3 else reed,grids=((10,3),(6,2),(3,2)),
                    vein=False)
            else:p.rod(reed,(x,9,-47),(155*s,263,-35),8,n=3,bevel=0)
            if p.near and j%3==1:
                p.wire(reed,[(x,12,-38),(x,116,-41),tip],[2.1,1.7,1.3],n=5)
                p.s("Cloth.Flax",tip,(6,31,7),n=7,m=6,warp=.069)
    levels=[(23,0,24,25,17),(37,0,26,53,27),(82,0,22,72,35),
            (126,0,10,92,45),(178,0,5,100,49),(217,0,-1,92,49),
            (250,0,-1,71,38),(267,0,-3,31,18)]
    if p.far:levels=[levels[i] for i in (0,2,4,6,7)]
    wood=section(p,pale,levels,n=(24,14,6),m=(3,2,1),power=.87)
    def hollow(x,y,z):
        v=exp(-((abs(x)-43)/23)**2-((y-144)/17)**2)
        return x,y,z-(13*v if z>0 else .00012*y*(243-y))
    # Scoop away the wood behind the cheeks, retaining a solid lip all around.
    m=p.q(24,14,6)
    for i,(_,_,centre,_,r) in enumerate(loft_spline(levels,p.q(3,2,1))):
        for j in range(m):
            x,y,z=wood.vertices[i*m+j]
            if z<centre:
                t=(centre-z)/r
                wood.vertices[i*m+j]=(x,y,centre+r*(.56*t*t-.29*t))
        for f in wood.faces[i*m+m//2:(i+1)*m]:
            if len(f.ids)==4:f.mat="Timber.Oiled"
    wood.transform(hollow)
    seal_ends(wood)
    mottled(wood,lambda x,y,z:.21+.41*sin(.094*x+.012*y)*sin(.13*y)+.31*max(0,(70-y)/50),(.49,.31,.24))
    if p.hi:p.s(red,(0,76,54),(64,39,19),n=(21,13,6),m=(9,6,3),warp=.043)
    p.s(ABS,(0,75,65),(61,34,16),n=(20,12,6),m=(9,5,3))
    section(p,pale,[(93,0,74,14,12),(105,0,81,24,24),(127,0,72,17,21),
                     (165,0,58,11,15),(185,0,43,18,15)],n=(15,10,4),m=(2,1,1))
    for s in SIGNS:
        p.curve(bone,[(s*57,219,19),(s*74,249,27),(s*87,284,37),
            (s*99,332,62)],(18,.95),n=(11,7,3),k=(11,6,3))
        if p.hi:p.s(dark,(s*46,146,41),(34,28,16),n=(16,11,5),m=(8,6,3))
        p.s(eye,(s*46,143,51),(22,22,16),n=(15,10,4),m=(9,5,3))
        p.d(ABS,(s*43,145,67),9,5,Z,n=(15,8,3),bevel=0)
        p.wire(pale,[(0,166,56),(s*22,167,67),(s*55,180,49),(s*81,205,27)],
              [10,16,15,5],n=(10,6,3))
        if p.hi:p.wire(pale,[(s*30,101,66),(s*55,102,64),(s*77,123,42),(s*82,154,22)],
              [14,17,12,5],n=(10,6,3))
        p.wire(bone,[(s*41,96,70),(s*37,76,86),(s*28,55,89)],[10,6,1.3],n=(10,6,3))
        if p.hi:
            p.s(pale,(s*22,104,76),(17,11,16),n=(11,7,5),m=(6,4,3))
            p.s(dark,(s*20,102,91),(8,4,4),n=(9,7,4),m=(4,3,2))
            p.curve(dark,[(s*5,182,59),(s*23,203,62),(s*51,180,53),
                 (s*71,221,24)],(4.2,1.3),n=(7,5,4),k=(12,6,3))
            p.wire(bone,[(s*46,56,67),(s*52,64,73),(s*53,87,78)],
                [8,5,1.6],n=(8,5,3))
            for j in range(3):
                p.b(bone,(s*(5+10*j),90,78-j),(9,16-j,7),2,roll=-s*4,steps=(2,1,0))
                p.b(bone,(s*(5+11*j),52+j,74-j),(10,11,9),2,roll=s*7,steps=(2,1,0))
            if p.near:
                p.wire("Timber.Incision",[(s*33,114,73),(s*57,115,69),(s*65,124,55)],
                      [1.3,2.5,.64],n=5)
                p.curve("Cloth.Night",[(s*84,154,0),(s*123,117,-55),(s*86,71,-87),
                      (s*16,81,-19)],3.9,n=7,k=12)
                with surface_print(p,wood,0):
                    for j in range(4):
                        x=s*(14+j*3+2*sin(j*s))
                        p.wire(red,[(x,243-j*2,0),(x+5,237-j*1.7,0),(x+3+1.62*j,228-j*2,0)],
                            [1.37,.93,.51],n=4)


def p_f0cdd795(p):
    """A static cinema prop. Solid cans, looped dummy hose and sculpted light."""
    p.hero=(25,19)
    p.focus((254,382,209),684,25,16)
    green="Paint.Field"
    trim="Alloy.Primer"
    canvas="Cloth.Strap"
    p.b(ANTHRACITE,(-164,299,-57),(451,565,90),69,steps=(4,1,0))
    p.slab(CAST,(-145,20,-8),(532,40,323),44,steps=(3,1,0))
    for s in SIGNS:
        x=-169+s*109
        p.l(green,(x,0,32),[(62,31),(86,39),(99,71),(99,103),(98,501),(94,545),
            (80,571),(56,586),(25,590)] if p.hi else [(79,29),(101,87),(100,529),(45,588)],
            n=(26,15,7),crease=59)
        p.d(trim,(x,596,32),38,42,n=(21,10,5))
        if p.far:
            p.wire(canvas,[(x,106,-68),(x,316,-236),(x,565,-66)],18,n=3)
        if p.hi:
            for y in (85,467):
                p.r(trim,(x,y,32),105,94,45,n=(24,13,5),bevel=0)
            p.b(GRIP,(x,161,129),(65,81,14),9,steps=(3,1,0))
            p.b(canvas,(x,573,34),(42,61,68),11,steps=1)
            def web(u,v):
                return (x+(u-.5)*68+s*41*sin(4.3*v),106+459*v,-74-171*sin(pi*v))
            p.skin(canvas,web,(16,11,3),(5,3,2),12,edge=GRIP)
            p.b(GRIP,(x+23*s,165,-153),(91,81,53),14,steps=(3,1,0))
            if p.near:
                for j in range(3):
                    p.b("Paint.Primer",(x-17,182-j*12,136),(26,3,2),0,0,steps=0)
                for j in range(2):
                    p.b(ABS,(x,88+376*j,132),(47,49,11),3,steps=1)
                for j in range(8):
                    p.wire(STITCH,[web(.004,j/8),web(.004,(j+.63)/8)],2.51,n=5)
                p.b(trim,(x+26*s,167,-177),(59,48,17),9,steps=2)
    p.wire(TREAD,loft_spline([(-308,116,95),(-408,84,148),(-467,141,141),
             (-485,233,131),(-442,271,180),(-379,274,227),(-294,263,233)],p.q(5,2,1)),
             23,n=(10,7,4))
    with p.group((-144,311,197),Z,9):
        p.b(OXIDE,(-121,312,176),(499,78,83),28,steps=(4,2,0))
        p.b(GRIP,(-266,225,193),(68,152,73),18,roll=-17,steps=(3,1,0))
        p.d(trim,(153,321,181),32,518,X,n=(19,11,5))
        p.d("Alloy.Tempered",(423,321,181),49,113,X,n=(23,11,6))
        if p.hi:
            p.d(CAST,(477,321,181),56,27,X,n=(22,13,6))
            p.d("Light.Ion",(493,321,181),34,14,X,n=(15,9,5),bevel=0)
            p.b(ANTHRACITE,(137,344,179),(481,27,39),9,steps=(3,1,0))
            for x in (-252,-58):
                p.b(trim,(x,313,146),(32,112,145),9,steps=(3,1,0))
            p.d(GRIP,(193,316,181),46,151,X,n=(19,11,6))
            if p.near:
                for i in range(9):
                    p.t(COAL,(134+i*14,316,181),46,4,X,n=14,m=5)
                rubs(p,(-183,311,217.5),(87,19),COLD,Z,9,7)
                for j in range(4):
                    p.b(RED,(-40+j*11,312,216),(6,32,12),1,roll=-30,steps=1)
        plume(p,(473,321,181),X,44,287,-.31)



def p_9da84ace(p):
    """Exterior of a film set mock-up. The solid sphere carries decorative draped loops."""
    p.hero=(29,17)
    p.focus((-128,1137,586),1302,-27,27)
    steel="Alloy.Primer"
    timber="Timber.Beam"
    shell="Steel.Scale"
    lead=TREAD
    c=(0,1162,0)
    p.slab(timber,(0,94,0),(2381,118,1918),51,steps=(2,1,0))
    if p.hi:
        for i in range(12):
            p.b("Timber.Salt" if i%4 else timber,((i-5.5)*197,157,0),(192,35,1905),
                4,steps=0)
    for s in SIGNS:
        p.b(CAST,(s*838,56,0),(167,112,1909),15,steps=(2,1,0))
        p.b(CAST,(s*716,631,0),(117,1011,1201),16,steps=(2,1,0))
        p.b(ANTHRACITE,(s*714,1138,0),(183,108,1542),18,steps=(2,1,0))
        for q in SIGNS:
            if p.hi:
                p.b(shell,(s*793,642,q*548),(94,1080,117),17,steps=(2,1,0))
                p.rod(PIT,(s*787,168,615*q),(s*802,1104,-604*q),48,n=(6,4,3),bevel=0)
                p.b(steel,(s*794,200,q*548),(208,79,281),17,steps=(2,1,0))
                if p.near:
                    for k in SIGNS:
                        raised(p,(s*855,231,q*548+k*88),26,Y,WARM,n=7)
        if p.hi:
            p.d(ANTHRACITE,(s*675,1148,0),348,172,X,n=(23,12,6))
            p.d(steel,(s*799,1148,0),299,117,X,n=(22,12,6))
    orb=p.s(steel,c,(802,792,813),n=(33,20,10),m=(19,12,6),foot=.027)
    mottled(orb,lambda x,y,z:.32+.24*sin(x*.051)+.34*cos(y*.017),(.49,.41,.38))
    if p.hi:
        for j in (-1,1):
            p.t(steel,(j*294,1162,0),750,34,X,n=(38,19,6),m=(6,4,3))
        for i in range(p.q(17,9,3)):
            a=TAU*i/p.q(17,9,3)
            x=385*sin(i*15.15)
            b=sqrt(806**2-x*x)
            v=(x/817,b*sin(a)/817,b*cos(a)/817)
            loc=add(c,mul(v,800))
            p.b(steel if i%3 else OXIDE,loc,(222,158,128),24,axis=unit(v),
                  roll=17*sin(i*7),steps=(1,0,0))
            if p.near:
                p.b(ANTHRACITE,add(loc,mul(v,65)),(121,81,29),8,axis=unit(v),steps=1)
                raised(p,add(loc,mul(v,78)),34,unit(v),COLD,n=8)
        # Surface dressing only. No working connections or internal geometry.
        for i in range(p.q(21,11,0)):
            x=p.rng.uniform(-486,481)
            y=TAU*i/p.q(23,11,1)
            def drape(t):
                d=x+157*sin(t*pi*1.63+i*4)
                r=sqrt(806**2-d*d)+151*sin(pi*t)-34+29*cos(t*8+i)
                x0,y0,z0=rotate((d,r*sin(y+1.92*t),r*cos(y+1.92*t)),Z,.74*sin(i*60))
                return x0,1162+y0-72*sin(pi*t),z0
            n=p.q(11,6,4)
            p.wire(lead if i%5 else "Hide.Tobacco",[drape(q/n) for q in range(n+1)],
                   p.rng.uniform(11,21),n=(6,4,3))
    else:
        for s in SIGNS:
            p.b(lead,(0,1179,806*s),(301,216,166),0,0,steps=0)
        p.b(lead,(0,1980,0),(299,214,138),0,0,steps=0)


def p_6542771d(p):
    """A polished hook on an old spun ferrule and a ruffle gathered in the round."""
    p.hero=(28,13)
    p.focus((5,253,9),279,11,13)
    steel="Aluminium.Ramp"
    red="Cloth.Wine"
    white="Cloth.Muslin"
    gold="Metal.Pewter"
    def flutes(k,i,a,r,h):
        w=(1+cos(11*a+.04*h))*.5
        return r+(2.9+1.71*sin(a*5))*w, h+3*w*(h>0)
    sleeve=p.l(red,O,[(87,0),(93,8),(93,21),(84,43),(91,68),(88,84),(94,102),
              (76,109),(77,71),(74,47),(76,0)] if p.hi else [(86,0),(88,74),(97,109),(78,107),(74,0)],
              n=(48,26,9),loop=True,shape=flutes,crease=60)
    mottled(sleeve,lambda x,y,z:.64*max(0,(66-y)/63)+.21*sin(.11*z)*cos(.046*y),(.49,.28,.23))
    if p.hi:
        p.t("Canvas.Rib",(0,74,0),91,6,n=(43,19,7),m=(7,4,3))
        for s in SIGNS:
            for j in range(3):raised(p,(s*35,34+j*15,82),6,Z,GILT)
        for j in range(2):
            def pleat(k,i,a,r,h):
                return r+7.23*sin(16*a+.75*j)+2.51*cos(a*7),h+(3+3.8*k/6)*cos(16*a+.42*j)
            p.l(white,(0,12*j,0),[(74,85),(96+j*6,96),(110-j*6,123),(103-j*6,127),
                    (91,109),(68,97)],n=(68,40,8),shape=pleat,loop=True,crease=74)
    if p.far:
        p.r(white,(0,113,0),119,70,41,n=9,bevel=0)
    p.l(gold,O,[(86,90),(92,114),(80,137),(62,159),(38,167),(27,176),
             (22,181),(18,159),(42,146),(73,121),(78,98)] if p.hi else
             [(84,91),(92,123),(34,171),(19,174),(36,141),(76,94)],
             n=(36,19,8),loop=True,bands={0:WARM,2:ALU,4:GILT},crease=69)
    if p.hi:
        p.t(EDGE,(0,143,0),74,4,n=(37,17,6),m=(6,4,3))
        p.d(PIT,(0,173,0),27,23,n=(25,13,6))
        if p.near:
            for i in range(14):
                a=TAU*i/14
                raised(p,(66*sin(a),154,66*cos(a)),5.17,unit((sin(a),.71,cos(a))),GILT,n=8)
    # The long widening back turns into a polished, tapering point.
    sweep_pts=[(0,156,0),(-3,213,0),(-51,244,0),(-64,305,0),
        (-74,378,0),(-5,403,0),(44,375,0),(68,360,0),(88,328,0),(72,284,0)]
    m=p.q(16,8,4)
    pts=[bezier(*sweep_pts[i:i+4],j/m) for i in (0,3,6) for j in range(m)]+[sweep_pts[-1]]
    hook=p.wire(steel,pts,[17.51*(1-(i/(m*3))**3.12)+.62 for i in range(len(pts))],n=(17,9,4))
    mottled(hook,lambda x,y,z:.31+.39*cos(y*.122)*cos(x*.113),(.63,.57,.52))
    if p.near:
        p.wire(EDGE,[(x,y,(17.51*(1-(i/(m*3))**3.12))) for i,(x,y,z) in
            enumerate(pts[:-5])],1.21,n=5)



def p_92a3bc17(p):
    """A travelling swordsman's belongings, left at the door."""
    felt="Felt.Traveller"
    shoe="Hide.Calf"
    gold="Feather.Saffron"
    p.hero=(32,17)
    p.focus((-32,211,3),280,-26,16)
    p.slab("Timber.Oiled",(0,6,0),(342,12,243),49,steps=(4,2,0))
    for s in SIGNS:
        with p.group(axis=Y,angle=s*14,shift=(51*s,11,-s*16)):
            p.slab("Hide.Charred",(0,10,24),(82,21,152),29,steps=(5,2,0))
            p.b(GRIP,(0,6,-28),(69,12,59),9,steps=(2,1,0))
            levels=[(18,0,25,41,75),(29,0,24,42,76),(41,0,16,40,66),(56,0,-1,38,48),
                    (71,0,-15,33,36),(89,0,-19,35,36),(125,0,-17,39,40),
                    (166,0,-15,46,44),(179,0,-15,46,46)]
            if p.far:levels=[levels[i] for i in (0,2,4,8)]
            boot=section(p,shoe,levels,n=(17,11,5),m=(2,1,1),power=.76)
            mottled(boot,lambda x,y,z:.28+.27*cos(.21*y)+.49*max(0,(z-60)/33),(.53,.44,.37))
            p.l("Hide.Porter",(0,0,-15),[(49,135),(52,139),(49,168),(49,183),
                 (44,187),(38,186),(36,172),(38,149)] if p.hi else [(49,134),(50,182)],
                 n=(23,13,6),loop=p.hi,crease=63)
            p.d("Hide.Charred",(0,181,-15),42,6,n=(18,9,4),bevel=0)
            if p.hi:
                for j in range(2):
                    p.t(shoe,(0,73+j*8,-19),35+j*1.11,3.37,n=(21,12,6),m=(5,4,3))
                p.r("Hide.Charred",(0,99,-19),40,32,16,n=(21,13,5),bevel=0)
                p.b(WARM,(s*21,99,16),(19,18,8),3,steps=1)
                if p.near:
                    for j in range(11):
                        a=(j-5)*.21
                        p.wire(STITCH,[(51*sin(t),150,-15+51*cos(t)) for t in (a,a+.15)],2.3,n=5)
    with p.group(axis=Z,angle=-6,shift=(-14,199,-28)):
        # Wavy felt brim rising toward one side and around the feather socket.
        def curl(k,i,a,r,h):
            return r,h+((r/152)**3)*(14*cos(2*a)+12*sin(a)+24*sin(a)**4)
        prof=[(62,-14),(91,-12),(121,-12),(144,-18),(157,-11),(158,-5),
            (147,-8),(121,-5),(92,-5),(79,1),(73,3)]
        if p.mid:prof=[prof[i] for i in (0,1,3,4,5,7,9)]
        if p.far:prof=[prof[i] for i in (0,4,7,10)]
        brim=p.l(felt,O,prof,n=(39,22,9),shape=curl,bands={4:"Hide.Charred"},crease=72)
        p.l(felt,O,[(83,-8),(86,13),(76,73),(66,87),(56,92),(41,87),(15,83)]
            if p.hi else [(81,-7),(82,19),(61,90)],n=(29,14,7),crease=69)
        if p.hi:
            p.r("Canvas.Rib",(0,22,0),87,78,23,n=(31,14,7),bevel=0)
            p.b(GILT,(-43,23,75),(37,24,11),4,steps=(2,1,0))
        path=[(-63,22,56),(-124,121,62),(-177,131,7),(-197,173,-6)]
        if p.hi:
            blade_leaf(p,path,48,mat=gold,vein=False,grids=((26,7),(12,5),(4,2)),
                       ripple=.31,tip=.73,twist=.54)
        p.curve(gold,path,(5.1,1.2),n=(6,4,3),k=(21,10,4))
        if p.near:
            for j in range(18):
                t=(j+2)/23
                p.wire(gold,[bezier(*path,t),add(bezier(*path,t+.06),((-1)**j*19,7,1))],
                        [2.31,.45],n=4)
    p.b("Timber.Oiled",(126,22,94),(34,27,35),5,steps=(2,1,0))
    if p.hi:
        p.wire("Hide.Porter",[(-82,119,2),(-102,123,82),(-112,126,104),
                 (-101,149,112),(-85,137,84),(-58,122,31)],9,n=(7,4,3))
    with p.group(axis=Z,angle=-26,shift=(-72,113,94)):
        p.d(GRIP,(-84,0,0),11,92,X,n=(15,9,4))
        p.d(GILT,(-42,0,0),32,11,X,n=(21,11,4))
        p.d(GILT,(-127,0,0),14,16,X,n=(13,7,4))
        p.l(COLD,O,[(7,-38),(6,104),(1,233)],X,n=(9,7,4))
        if p.hi:p.curve(GILT,[(-126,4,0),(-94,45,0),(-54,39,0),(-44,26,0)],3.3,n=(6,4,3))


def p_0c71555f(p):
    """Two engraved crescent blades, their wrapped handles crossed on a rack."""
    p.hero=(28,17)
    p.focus((87,288,8),373,-14,8)
    blade="Aluminium.Ramp"
    hilt="Hide.Charred"
    plinth="Timber.Ebony"
    p.slab(plinth,(0,12,0),(407,24,169),25,steps=(3,1,0))
    for s in SIGNS:
        p.b(plinth,(113*s,43,0),(57,64,86),9,steps=(3,1,0))
        with p.group(shift=(0,148,s*17)):
            a=47.7*s
            with p.group(axis=Z,angle=a):
                p.d(hilt,O,15.7,302,Y,n=(17,11,5))
                p.d(WARM,(0,-151,0),22,24,Y,n=(17,10,4))
                p.d(COLD,(0,137,0),19,27,n=(18,9,4))
                if p.hi:
                    for j in range(p.q(13,7,4)):
                        p.t(GRIP,(0,-131+j*(20 if p.near else 37),0),15.7,3.63,
                            (.25*s,1,0),n=(15,9,4),m=(5,3,3))
            k=p.q(53,27,10)
            rings=[]
            def polar(t,d,z):
                b=radians(11+213*t)
                return (-s*(86+(99+d)*sin(b)),211-(114+d)*cos(b),z)
            for j in range(k+1):
                t=j/k
                w=14*(1-t**3)+13*sin(pi*t)+1.51
                verts=[(-w,0),(-w*.5,4.63),(w*.82,6),(w,2),(w,-2),
                        (w*.82,-6),(-w*.5,-4.63)] if p.hi else [(-w,0),(w,5),(w,-5)]
                rings.append([polar(t,u,z*(1-.8*t**6)) for u,z in verts])
            sickle=p.loft(blade,rings,crease=44)
            for j,f in enumerate(sickle.faces[:-2]):
                f.mat={0:EDGE,2:COLD,3:ANTHRACITE,len(verts)-1:EDGE}.get(j%len(verts),blade)
            p.b(ANTHRACITE,(-s*113,102,0),(47,31,24),6,roll=-14*s,steps=(2,1,0))
            if p.hi:
                p.d(EDGE,(-s*113,101,0),9,27,Z,n=(15,7,4),bevel=0)
                if p.near:
                    for i in range(9):
                        t=.13+i*.073
                        p.wire(OXIDE,[polar(t+j,dx,4.62) for j,dx in
                            ((-.023,4),(-.009,9),(.008,1),(.023,5))],1.22,n=5)



def p_cede8870(p):
    """A half-open fantasy prop with a newly drawn brass star finder."""
    p.hero=(31,14)
    p.focus((44,245,113),325,29,17)
    binding="Binding.Night"
    gold=GILT
    paper="Paper.Aged"
    light="Light.BlueLeaf"
    p.b(binding,(0,209,-56),(304,418,18),17,steps=(4,1,0))
    p.b(binding,(-144,209,0),(39,418,126),13,steps=(3,1,0))
    p.b(paper,(-4,210,-5),(291,394,104),11,steps=(3,1,0))
    p.b(light,(3,210,49),(282,389,13),7,steps=(3,1,0))
    if p.hi:
        for j in range(5):
            p.b(gold,(-149,39+j*86,0),(42,21,133),9,steps=(2,1,0))
        for i in range(p.q(14,5,2)):
            z=-45+90*i/(13 if p.near else 4)
            p.b("Paper.Tide",(140,212,z),(4,377,1.81),1,steps=0)
        with p.group((-139,211,54),Y,-7):
            def foil(u,v):
                return (-138+281*u,17+381*v,54+8*sin(5*u+v)*u+3*cos(7*v)*u)
            p.skin(light,foil,(11,6,2),(12,6,2),2.9,edge="Glass.Sky")
    with p.group((-144,210,61),Y,-14):
        cover=p.b(binding,(0,209,62),(304,418,20),17,steps=(4,1,0))
        mottled(cover,lambda x,y,z:.28+.41*sin(y*.04+x*.017),(.52,.44,.39))
        for s in SIGNS:
            for t in SIGNS:
                x=s*123
                y=209+t*180
                p.b(gold,(x,y,70),(59,56,18),8,steps=(2,1,0))
                if p.hi:
                    p.b(WARM,(x,y,79),(35,34,6),6,roll=45,steps=(2,1,0))
                    raised(p,(x,y,83),9,Z,gold)
            if p.hi:
                p.b(gold,(s*127,209,72),(5,325,5),2,steps=1)
                p.b(gold,(0,209+170*s,72),(236,5,5),1.8,steps=1)
        p.d("Glass.Scout",(0,209,74),97,9,Z,n=(41,21,9))
        p.r(gold,(0,209,78),101,89,11,Z,n=(43,21,8),bevel=0)
        if p.hi:
            for r in (28,66):
                p.t(gold,(0,209,79),r,2.6,Z,n=(33,16,5),m=(6,4,3))
            for j in range(8):
                with p.group((0,209,0),Z,45*j):
                    p.cut(gold,[(-12,16),(0,77 if j%2 else 117),(12,16),(0,4)],
                         6,c=(0,209,81),axis=Z)
            p.s(light,(0,209,88),(24,24,13),n=(24,12,6),m=(12,6,4))
        if p.near:
            for j in range(25):
                a=TAU*j/25
                p.b("Pigment.Bone",(95*sin(a),209+95*cos(a),83),(2,8,2),
                        .63,roll=-360*j/25,steps=1)
            for s in SIGNS:
                line=[]
                for i in range(7):
                    x=(i-3)*32
                    y=209+s*(132+12*cos(i*7.84))
                    raised(p,(x,y,73),7 if i%2 else 5,Z,light)
                    line.append((x,y,72))
                p.wire(gold,line,1.84,n=5)
                for j in range(6):
                    p.d(WARM,(108*s,104+41*j,72),3.2,4,Z,n=7,bevel=0)


def p_aec325d7(p):
    """An empty winter hood hung on a flat millinery form. Real bound openings."""
    p.hero=(-24,14)
    p.focus((5,212,39),208,22,12)
    wool="Wool.Rose"
    hem="Wool.Berry"
    lining="Cloth.Plum"
    p.slab("Timber.Oiled",(0,7,-15),(223,14,154),24,steps=(3,1,0))
    p.b("Timber.Unsealed",(0,56,-6),(66,98,29),12,steps=(2,1,0))
    levels=[(42,0,0,107,46),(88,-4,1,101,44),(152,1,1,89,45),
            (213,2,1,92,45),(268,4,1,94,42),(314,2,0,82,39),(352,-6,0,58,29),(367,-12,0,20,14)]
    if p.far:levels=[levels[i] for i in (0,2,4,6,7)]
    back=section(p,wool,levels,n=(24,14,7),m=(2,1,1),power=.81)
    mottled(back,lambda x,y,z:.27+.26*sin(y*.069-x*.043),(.66,.45,.53))
    p.l(wool,(0,0,0),[(104,36),(110,39),(114,51),(109,83),(101,87),(96,75),(97,44)]
        if p.hi else [(108,36),(110,84)],n=(37,17,6),loop=p.hi,bands={2:hem}).transform(
            lambda x,y,z:(x,y+3.2*sin(x*.041),z*.493))
    if p.far:
        p.b(lining,(0,223,41),(119,35,23),2,steps=0)
        return
    # The form is covered in dark stockinette, visible through the three holes.
    for f in back.faces:
        cx,cy,cz=[sum(v)/len(f.ids) for v in zip(*(back.vertices[i] for i in f.ids))]
        if 108<cy<250 and abs(cx)<62 and cz>20:f.mat="Cloth.Plum"
    stations=loft_spline(levels,p.q(2,1,1))
    m,n=(25,25) if p.near else (13,13)
    def front(u,v):
        y=74+256*v
        a,b=next((a,b) for a,b in zip(stations,stations[1:]) if a[0]<=y<=b[0])
        _,x,z,r,h=[l+(k-l)*(y-a[0])/(b[0]-a[0]) for l,k in zip(a,b)]
        t=(u-.5)*1.76
        w=sin(pi*u)*sin(pi*v)
        x+=t*r
        z+=h*max(.01,1-abs(t)**(2/.81))**(.81/2)
        return x,y,z+.7+w*(5+1.84*cos(23*v+.044*x)+1.36*sin(27*v+.126*x))
    ellipses=[(.25,7/12,.151,.063),(.75,7/12,.151,.063),(.5,3/12,.133,.082)]
    pts=[front(i/(n-1),j/(m-1)) for j in range(m) for i in range(n)]
    polys=[]
    for poly in grid(m,n):
        u=(poly[0]%n+.5)/(n-1)
        v=(poly[0]//n+.5)/(m-1)
        if not any(((u-a)/r)**2+((v-b)/h)**2<1 for a,b,r,h in ellipses):
            polys.append(poly)
    ids=sorted(set(i for poly in polys for i in poly))
    index={i:j for j,i in enumerate(ids)}
    cloth=p.put(sheet("knit",wool,[pts[i] for i in ids],[[index[i] for i in poly] for poly in polys],
                 6,uv=[(pts[i][0]/47,-pts[i][1]/46) for i in ids],edge=hem))
    mottled(cloth,lambda x,y,z:.24+.26*sin(x*.066+y*.042),(.62,.49,.61))
    for a,b,r,h in ellipses:
        count=p.q(26,14,7)
        p.wire(hem,[add(front(a+r*cos(TAU*j/count),b+h*sin(TAU*j/count)),(0,0,1.2))
                    for j in range(count)],6.1,n=(7,5,3),closed=True)
    if p.near:
        with surface_print(p,cloth,0):
            # Tiny original satin-stitched unicorn appliqué.
            p.s("Cloth.Violet",(0,286,2),(22,24,6),n=15,m=7)
            cutout(p,[(-16,-14),(-16,6),(-11,13),(-10,21),(-4,15),(3,13),(7,8),
                      (17,1),(15,-5),(10,-6),(3,-3),(2,-12),(-7,-18)],
                      "Cloth.Muslin",7,5,.05,(2,1,1),c=(0,285,0))
            p.wire(GILT,[(1,294,7),(9,312,7)],[3.6,.41],n=7)
            p.s(ABS,(4,291,10),(2.3,2.8,2.9),n=7,m=5)
        for i in range(32):
            a=TAU*i/32
            p.wire(wool,[(108*sin(a),46,54*cos(a)),(111*sin(a),74,54*cos(a))],2.5,n=6)



def p_7a6bb545(p):
    """An oval-bodied road coach suspended between unequal timber wheels."""
    p.hero=(33,17)
    p.focus((-222,1350,621),2582,32,15)
    red="Timber.Coach"
    yellow="Timber.Wheel"
    bag="Hide.Porter"
    strap="Hide.Charred"
    seat="Hide.Calf"
    roof="Cloth.Night"
    cabin=p.hull(red,[(790,1128,1062,148,-232,0),(849,1670,1226,181,-214,0),
        (1157,1938,1360,174,-206,0),(1528,2166,1341,201,-217,0),
        (1698,2198,1343,168,-211,0)],steps=(2,1,0))
    mottled(cabin,lambda x,y,z:.16+.53*max(0,(1271-y)/400)+.19*sin(.017*x),(.61,.54,.37))
    p.b("Glass.Scout",(-216,1931,0),(2087,540,1187),115,steps=(2,1,0))
    p.hull(roof,[(2115,2174,1363,149,-213,0),(2226,2234,1415,167,-199,0),
            (2287,2033,1221,187,-207,0)],steps=(2,1,0))
    p.b(bag,(-513,2422,141),(952,321,670),67,roll=-4,steps=(2,1,0))
    p.b("Cloth.Khaki",(358,2400,-126),(787,282,706),49,roll=3,steps=(2,1,0))
    p.b(yellow,(1,689,0),(3441,228,1020),33,steps=(2,1,0))
    p.b(seat,(1096,1403,0),(582,207,1131),68,steps=(2,1,0))
    p.b(strap,(814,1631,0),(159,508,1129),52,roll=11,steps=(2,1,0))
    p.b(red,(1143,994,0),(507,611,1029),51,steps=(2,1,0))
    for x,r in ((-1184,732),(1306,533)):
        n=p.q(32,16,8)
        h=r*cos(pi/n)
        p.b(ANTHRACITE,(x,(662+h)/2,0),(253,162+abs(662-h),1161),22,steps=(1,0,0))
        p.d(CAST,(x,h,0),66,1995 if p.far else 1869,Z,n=(13,7,4),bevel=0)
        for s in SIGNS:
            c=(x,h,839*s)
            if p.far:
                p.l(yellow,c,[(r,-57),(r,57)],Z,n=8,start=pi/8)
                continue
            p.l(yellow,c,[(r-22,-54),(r,-45),(r,45),(r-24,54),(r-92,46),(r-92,-46)],
                Z,n=n,loop=True,start=pi/n,bands={0:CAST,1:ANTHRACITE,2:CAST},crease=52)
            p.d(yellow,c,127,202,Z,n=(18,8,4),bevel=0)
            p.d(WARM,(x,h,s*951),79,71,Z,n=(13,7,4),bevel=0)
            for j in range(p.q(12,9,4)):
                a=TAU*j/p.q(12,9,4)
                p.wire(yellow,[(x+u*cos(a),h+u*sin(a),s*839) for u in (91,r-61)],
                    [24,18],n=(6,4,3))
    for s in SIGNS:
        if p.hi:
            p.b(red,(-201,1462,659*s),(587,666,104),27,steps=(2,1,0))
            p.b(yellow,(-190,1104,709*s),(588,53,65),11,steps=1)
            p.b(GILT,(5,1554,s*731),(146,54,49),13,steps=(2,0,0))
            p.b(yellow,(-161,657,796*s),(663,48,441),21,steps=(2,0,0))
            for x in (-1163,-531,116,748):
                p.b(red,(x,1897,s*613),(99,571,139),18,steps=(2,0,0))
            p.b("Cloth.Flax",(-221,2054,s*613),(1999,159,94),36,steps=(2,0,0))
            p.wire(strap,[(-1497,681,s*446),(-819,792,s*549),(-413,827,s*537),
                    (583,802,s*508),(1425,691,s*428)],78,n=(8,5,3))
            p.b(roof,(-1377,1208,s*283),(449,479,549),34,roll=16,steps=(2,0,0))
            if p.near:
                for x in (-729,-337,271,525):
                    p.b(strap,(x,2423,s*216),(68,352,566),16,steps=1)
                for x in (-460,68):
                    p.rod(CAST,(x,661,s*819),(x,1093,s*628),31,n=7,bevel=0)
                for x in (-413,-281,-158,-47):
                    p.b(yellow,(x,1648,s*712),(94,28,11),3,steps=1)
                p.b(COAL,(726,1747,s*716),(138,241,159),23,steps=2)
                p.b("Light.Shade",(728,1763,s*786),(117,143,48),19,steps=2)
                p.b(roof,(-191,2381,s*596),(1922,212,72),17,steps=1)
    if p.hi:
        p.b(yellow,(1367,1134,0),(89,51,1448),11,steps=1)
        p.b(ANTHRACITE,(1403,771,0),(328,181,474),24,steps=1)


def p_a914f015(p):
    """A rain-streaked 1970s long-wheelbase city cab with checker enamel trim."""
    from coachwork import WINDOW,CAB,pillar,tyre,nose_lamp
    from taxitrim import checkband
    p.hero=(36,17)
    p.focus((597,1017,853),2664,47,20)
    frame=p.hull(CAB,[(-2527,1451,351,89,0,595),(-2433,1847,514,160,0,626),
        (-2110,1988,586,119,0,623),(-1474,1966,608,127,0,647),
        (-721,1966,675,132,0,656),(803,1971,641,121,0,649),(1606,1976,589,127,0,637),
        (2217,1887,562,108,0,621),(2407,1803,471,96,0,628)],X,steps=(4,2,0))
    mottled(frame,lambda x,y,z:.87*min(1,max(0,(662-y)/284))+.16*cos(.078*x+.01*y),(.31,.34,.3))
    p.hull(WINDOW,[(871,3035,1781,189,-203,0),(1094,2750,1772,205,-253,0),
        (1373,2287,1641,213,-296,0),(1468,2078,1532,234,-288,0)],steps=(4,1,0))
    p.hull(CAB,[(1392,2511,1703,256,-301,0),(1477,2399,1612,254,-295,0),
               (1540,1994,1338,241,-304,0),(1554,1320,872,201,-304,0)],steps=(4,2,0))
    p.b(COAL,(0,1560,0),(493,77,829),22,steps=(2,1,0))
    p.b("Light.Shade",(0,1651,0),(276,192,712),56,steps=(3,1,0))
    for s in SIGNS:
        for x in (-1492,1516):
            tyre(p,(x,342,956*s),361,251,s,"cab")
            if p.hi:
                sweep(p,CAB,(x,342,961*s),[(383,-44),(412,-41),(412,55),(374,61)],(-91,91),
                    n=(16,9,4))
        p.b(COLD,(s*2468,479,0),(218,162,1941),51,steps=(2,1,0))
        if not p.near:
            p.b(COLD,(821,997,994*s),(113,131,322),33,steps=(1,0,0))
        if p.hi:
            checkband(p,(24,819,s*984),4134,91,s)
            p.b(EDGE,(9,877,s*965),(3918,21,55),4,steps=1)
            p.b(COLD,(-16,373,975*s),(2087,64,81),11,steps=1)
            p.b(RED,(-2451,741,772*s),(107,233,141),27,steps=(3,1,0))
            for x in (-1128,144):
                p.b(COLD,(x,750,s*991),(164,31,51),9,steps=(2,0,0))
            pillar(p,(-1712,963,s*731),(-1295,1448,s*665),183,CAB)
            pillar(p,(-443,947,s*878),(-489,1431,s*820),92,CAB)
            pillar(p,(1211,932,s*791),(728,1432,s*666),95,CAB)
            p.wire(COLD,[(-1611,957,s*822),(-302,962,s*887),(1165,949,s*814)],
                   27,n=(6,4,3))
            for z in (517,769):
                nose_lamp(p,(2402,752,s*z),123,False)
            if p.near:
                for x in (-1258,-284,929):
                    p.wire(ANTHRACITE,[(x,949,893*s),(x,869,984*s),(x,488,983*s),
                        (x+52,377,961*s)],5,n=4)
                p.rod(WARM,(813,983,s*834),(804,1100,s*1054),32,n=6,bevel=0)
                p.b(COLD,(818,1120,s*1052),(105,138,223),45,steps=2)
                for j in range(11):
                    x=(-1802,-1692,-1213,-1183,-520,-331,466,518,904,1311,1619)[j]
                    y=721+65*sin(j*4.6)
                    p.wire("Metal.Dust",[(x,y,982*s),(x+11,y-60,985*s),(x+21+7*sin(j),y-141-47*sin(j*8),981*s)],
                          [4,6.8,2],n=4)
    if p.hi:
        p.b(GRIP,(2404,734,0),(66,277,834),41,steps=(3,1,0))
        for j in range(p.q(13,6,3)):
            p.b(WARM,(2441,734,(-6+j)*58 if p.near else (-2.5+j)*128),(27,246,18),4,steps=0)
        p.b(ABS,(-2515,653,0),(52,209,494),36,steps=(2,1,0))
        p.b(COLD,(-2546,651,0),(45,132,392),22,steps=1)
        p.slab(CAST,(0,312,0),(3896,117,1512),132,steps=(3,1,0))
        if p.near:
            imprint(p,(139,1652,0),"TAXI",125,ABS,X,0,.15,.9)
            for x in (-1492,1516):
                p.d(ANTHRACITE,(x,341,0),67,1850,Z,n=9,bevel=0)
            p.wire(CAST,[(1674,271,411),(-231,211,494),(-1476,251,303),
                         (-2347,241,526),(-2593,269,672)],49,n=8)



def p_40b6725d(p):
    """Two needle-felt keepsakes on velvet, a wire cage behind the cushion."""
    p.hero=(-24,19)
    p.focus((-37,208,126),424,-19,14)
    red="Felt.Velvet"
    dark="Timber.Walnut"
    brass="Alloy.Wedding"
    p.slab(dark,(0,16,0),(724,32,446),86,steps=(4,1,0))
    pillow=section(p,red,[(29,-71,41,212,143),(45,-71,41,263,168),(81,-71,41,278,179),
              (112,-71,41,266,160),(126,-71,41,213,139)],n=(30,14,7),m=(2,1,1),power=.59)
    mottled(pillow,lambda x,y,z:.37+.3*sin(x*.043+z*.05),(.59,.44,.61))
    if p.hi:
        n=p.q(38,18,8)
        p.wire("Cloth.Wine",[(-71+278*supercos(cos(TAU*i/n),.59),79,41+179*supercos(sin(TAU*i/n),.59))
                   for i in range(n)],5.4,n=(6,4,3),closed=True)
    # The openwork dome and the rim are a small cage, deliberately empty.
    with p.group(shift=(191,0,-84)):
        p.d(dark,(0,46,0),142,36,n=(26,13,6))
        p.d(brass,(0,368,0),43,23,n=(17,9,4))
        count=p.q(17,10,4)
        for j in range(count):
            a=TAU*j/count
            p.wire(brass,[(r*sin(a),y,r*cos(a)) for y,r in
                  ([(58,136),(253,136),(311,119),(353,75),(371,30)] if p.hi else
                   [(58,128),(284,133),(365,18)])],3.8 if p.hi else 6,n=(5,4,3))
        if p.hi:
            for y in (79,237):
                p.t(brass,(0,y,0),136,7,n=(27,12,6),m=(5,4,3))
            p.t(brass,(0,395,0),25,6,Z,n=(16,9,5),m=(5,4,3))
    for s in SIGNS:
        white=s<0
        coat="Nap.White" if white else "Nap.Caramel"
        ear="Nap.Muzzle" if white else "Nap.Toe"
        c=(-199,0,27) if white else (19,0,86)
        with p.group(shift=c,axis=Y,angle=-s*(16 if white else 27),
                     scale=(1,1,1) if white else (.93,.77,1.02)):
            p.s(coat,(0,202,-24),(92,102,116),n=(18,10,5),m=(12,6,3),warp=.056)
            p.s(coat,(0,255,50),(73,74,76),n=(19,10,5),m=(12,6,3),warp=.041)
            p.s(ear,(0,230,105),(45,32,32),n=(13,8,4),m=(7,4,2),warp=.033)
            if p.hi:
                p.s("Nap.White",(0,167,-133),(39,41,38),n=(12,8,4),m=(7,4,3),warp=.064)
                p.s("Hide.RawSeam",(0,240,136),(10,7,6),n=(10,7,4),m=(5,4,3))
            for d in SIGNS:
                if p.hi:
                    p.s(coat,(d*49,144,69),(36,28,61),n=(12,7,4),m=(7,4,3),warp=.033)
                    p.s("Glass.Obsidian",(d*47,264,106),(8.2,10,8.6),n=(10,7,4),m=(6,4,3))
                    p.s(coat,(d*70,171,-56),(48,59,69),n=(11,7,4),m=(7,4,3),warp=.037)
                with p.group((d*26,300,41),Z,-d*(16+9*d if white else 28+41*(d==1))):
                    h=142 if white else 116
                    p.s(coat,(d*26,300+h*.4,41),(24,h*.59,23),
                        n=(12,7,4),m=(9,5,3),warp=.043)
                    if p.hi:
                        p.s(ear,(d*26,300+h*.43,57),(14,h*.46,9),n=(10,7,4),m=(8,4,3))
                if p.near:
                    for j in range(3):
                        p.wire("Cloth.Flax",[(d*22,229+5*j,129),(d*51,224+j*9,137),
                            (d*(80+4*j),214+j*15,130)],.96,n=4)
                    for j in range(4):
                        a=j*.23-.33
                        p.wire("Cloth.Flax",[(d*71*cos(a),255+71*sin(a),51),
                                (d*76*cos(a+.12),255+76*sin(a+.12),51)],1.33,n=4)

