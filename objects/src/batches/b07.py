"""Crossing borders. Hand tools, travel gear, transport and cultivation."""
from tailoring import *



def p_70f3a42d(p):  # Fiddle with graduated bouts, purfling, a fitted bridge and a polished ebony chinrest
    p.hero=(16,51)
    p.focus((-103,53,14),255,-21,47)
    varnish="Timber.Violin"
    ebony="Timber.Fingerboard"
    edge="Timber.Incision"
    curve=[(-263,3),(-261,37),(-247,73),(-208,99),(-169,102),
           (-141,95),(-126,83),(-114,82),(-110,72),(-92,59),
           (-64,56),(-39,62),(-27,77),(-17,72),(2,79),(31,83),
           (62,76),(88,48),(94,22),(95,2)]
    k=p.q(4,2,1)
    arc=loft_spline([curve[0]]+curve+[curve[-1]],k)[k:-k]
    arc=[(curve[min(j//k,len(curve)-1)][0]+(curve[min(j//k+1,len(curve)-1)][0]-
          curve[min(j//k,len(curve)-1)][0])*(j%k)/k,w) for j,(_,w) in enumerate(arc)]
    loop=arc+[(x,-w) for x,w in arc[::-1]]
    def outline(y,s):
        return [(-84+(x+84)*s,y,z*s) for x,z in loop]
    belly=p.loft(varnish,[outline(y,s) for y,s in ([(0,.85),(4,.995),(6,1),
                (8,.976),(36,.976),(38,1),(40,1),(42,.99)] if p.hi
                else [(0,.98),(40,1)])],bands={1:edge,3:"Timber.Beam",5:edge},crease=54)
    caps=belly.faces[-2:]
    del belly.faces[-2:]
    for cap in caps:
        first=min(cap.ids)
        end=first+len(loop)-1
        for j in range(len(arc)-1):
            belly.face((first+j,first+j+1,end-j-1,end-j))
    if p.hi:
        def vault(u,v):
            x,w=arc[round((len(arc)-1)*v)]
            t=u*2-1
            return x,42.37+10.7*sin(v*pi)**1.43*(1-t*t),t*w*.976
        top=p.skin(varnish,vault,(len(arc),len(arc),3),(10,5,2),1.87,edge="Timber.Handle")
        mottled(top,lambda x,y,z:.21+.36*sin(x*.043)+.42*(abs(z)/98)**2,(.62,.38,.26))
        if p.near:
            with top_print(p,top):
                for s in SIGNS:
                    p.curve(edge,[(-132,0,s*62),(-153,0,s*61),(-128,0,s*82),
                         (-121,0,s*57),(-115,0,s*31),(-45,0,s*22),(-55,0,s*42),
                         (-57,0,s*48),(-64,0,s*47),(-65,0,s*44)],
                         1.46,n=7,k=9)
                    for x,z in [(-131,s*63),(-64,s*45)]:p.d("Hide.Charred",(x,0,z),4,2.8,n=15)
                    p.wire(ebony,[(x,0,z*.893*s) for x,z in arc[8:-8]],
                           .92,n=5)
    p.hull("Timber.Handle",[(67,42,36,13,0,34),(113,33,26,10,0,44),
            (219,25,21,8,0,45),(271,33,35,8,0,33),(297,31,38,9,0,30)],X)
    p.hull(ebony,[(-43,45,9,4,0,60),(223,26,7,3,0,57)],X)
    p.hull(ebony,[(-258,9,7,2,0,42),(-220,23,13,4,0,49),(-158,53,11,5,0,61)],X)
    p.hull("Timber.Birch",[(-112,52,47 if p.far else 34,3,0,60 if p.far else 67),(-106,49,32,3,0,68)],X)
    p.d(varnish,(302,37,0),22,36,Z,n=(28,13,6))
    p.s(ebony,(-222,47,43),(36,9,52),n=(19,9,5),m=(9,5,3),foot=.14)
    if p.hi:
        for s in SIGNS:
            p.t("Timber.Handle",(302,37,s*17),14,4.6,Z,n=(20,11,5),m=(6,4,3))
        for i in range(4):
            x,z=232+16*i,-16.5+11*i
            s=(-1)**i
            p.d(ebony,(x,45,6*s),4.2,52,Z,n=(11,6,3))
            p.s(ebony,(x,45,33*s),(8,11,6),n=(11,6,4),m=(6,4,3))
            p.wire("Alloy.Bare",[(-168,65,z),(-109,84,z),(221,61,z*.48),(x,48,2*s)],
                   .73+.075*i,n=(6,4,3))
    else:
        p.b(ebony,(259,46,0),(51,12,77),4)

def p_d94529fd(p):  # Borrowed studio torch with a fluted barrel, sliding contact and a fraying wrist strap
    p.hero=(47,24)
    p.focus((72,43,8),142,55,31)
    nickel="Alloy.OldNickel"
    mat="Paint.Asphalt"
    p.l(nickel,(0,33,0),[(15,-121),(20,-120),(24,-116),(25.7,-106),(23,-102),(22,28),
              (24,38),(31,46),(34,59),(34,84),(32,91),(27,91),(26,86),(12,62),
              (8,60)] if p.hi else [(21,-122),(25.71,-108),(24,-98),(23,38),(34,54),(34,91),(27,91)],
              X,n=(53,24,10),bands={4:mat,7:"Alloy.Pitted",8:mat,10:"Alloy.Bare",12:"Glass.Silvered"})
    if p.hi:
        for j in range(14):
            a,b=radial(j,14,21.3)
            p.rod("Metal.Dull",(-93,33+a,b),(17,33+a,b),1.82,n=(8,5,3))
        p.d("Alloy.Blackened",(-107,33,0),25,11,X,n=(33,13,5))
        p.t("Alloy.Pitted",(90,33,0),30.45,3.6,X,n=(38,17,5),m=(8,4,3))
        p.d("Crystal.Optical",(86,33,0),28.6,3.42,X,n=(39,17,6))
        p.s("Glass.Opal",(69,33,0),(9.67,7.61,7.61),n=(18,10,6),m=(8,6,3))
        p.d("Alloy.Patina",(62,33,0),10,9,X,n=(20,10,4))
        p.b("Alloy.Tin",(-11,33,22),(57,26,5),9)
        p.b("Alloy.Blackened",(-11,33,25),(29,13,4),5)
        p.b("Hide.Black",(-6,33,28),(18,17,5),3)
        if p.near:
            for j in range(5):p.b("Metal.Grey",(-12+j*3,33,31),(1.66,14,1.81),.6)
            for x in (-33,11):p.screw((x,33,24.41),3,Z,"Alloy.Pitted")
            for j in range(4):
                p.t("Alloy.Foxed",(64+j*6,33,0),33.8,1.34,X,n=33,m=6)
            for s in SIGNS:
                p.d("Alloy.Pitted",(-107,33,s*24),5,4,Z,n=15)
    p.t("Alloy.Pitted",(-122,31,0),10,2.5,Z,n=(26,11,6),m=(7,5,3))
    ribbon(p,[(-130,31,1.8),(-158,8,31),(-196,5,48),(-213,9,31),(-246,12,-4),
             (-176,11,-48),(-126,31,-1.91)],9,2.9,"Hide.Pullup",side=Y,twist=.48,
             k=(17,8,3),cols=(4,3,2),edge="Hide.RawSeam")
    for part in p.parts[:-1]:
        part.transform(lambda x,y,z:(x,y-.43+.0615*x,z))
    strap=p.parts[-1]
    low=min(y for x,y,z in strap.vertices)
    strap.transform(lambda x,y,z:(x,y-low+.23+(low-9.67)*max(0,min(1,(y-low)/(31-low))),z))
    for x in (-108,71):p.slab(GRIP,(x,2.41,0),(13,4.82,12),3.3,steps=(2,1,0))

def p_b0868636(p):  # Dogleg truck shifter with dust bellows, split-range tab and an inset H pattern
    p.hero=(19,23)
    p.focus((94,496,15),202,28,48)
    metal="Alloy.OldNickel"
    p.slab("Alloy.Pitted",(0,6,0),(193,12,172),32)
    p.slab("Rubber.Case",(0,15,0),(175,11,152),28)
    if p.hi:p.bolts(0,20.5,0,140,116,9,"Alloy.Foxed",Y)
    folds=[(66,16),(71,19),(70,27)]
    for j in range(5):
        r,h=62-8*j,28+19*j
        folds+=[(r-5,h),(r-5,h+4),(r+4,h+12),(r+3,h+16)]
    folds.extend([(20,125),(19,144),(15,149)])
    boot=p.l("Rubber.Fretted",O,folds if p.hi else [(68,17),(64,39),(15,146)],
             n=(42,18,8))
    mottled(boot,lambda x,y,z:.38+.41*cos((y-29)*TAU/19),(.32,.29,.28))
    path=[(0,131,0),(0,212,0),(93,377,0),(96,464,3)]
    p.wire("Alloy.Pitted",round_bends(path,61,p.q(10,4,1)),13.4,n=(23,10,5))
    c=(96,478,3)
    knob=p.l("Resin.Polish",c,[(16,-34),(21,-33),(24,-28),(28,-20),(37,-9),
            (42,3),(44,23),(42,35),(37,43),(31,47),(23,48)] if p.hi else
            [(17,-33),(40,1),(43,34),(29,48)],n=(48,21,8))
    mottled(knob,lambda x,y,z:.33+.31*sin(y*.09),(.58,.5,.44))
    if p.hi:
        p.d(metal,(96,444,3),21,17,n=(33,14,5))
        p.d("Alloy.Blackened",(96,526,3),28,3,n=(35,19,6))
        p.t("Alloy.Tin",(96,525,3),28,2.6,n=(39,16,6),m=(7,4,3))
        p.b("Rubber.Pebble",(96,458,28),(31,59,22),9)
        p.b("Paint.Oxide",(96,446,41),(36,23,14),5)
        p.b(INK,(96,447,48),(24,3,2),1)
        p.t("Alloy.Foxed",(0,134,0),19,3.7,n=(31,11,5),m=(6,4,3))
        if p.near:
            p.slab("Paper.Ivory",(96,527.63,3),(31,.8,1.7),.5)
            for i in range(3):
                x=81+15*i
                p.slab("Paper.Ivory",(x,527.63,3),(1.54,.89,19),.5)
                for k in range(2):
                    imprint(p,(x,527.62,-11+28*k),"R" if i+k==0 else str(i*2+k),
                            6.4,"Paper.Ivory")
            for j in range(4):
                p.d("Alloy.Foxed",(96,433-j*3.2,3),15,1.06,n=22,bevel=0)


def p_c83e3706(p):  # Sealed geological specimen, cut crystal inclusions and a numbered crimp
    p.hero=(32,21)
    p.focus((10,79,14),90,15,13)
    rim="Alloy.Tempered"
    p.l("Alloy.Blackened",O,[(26,0),(32,1),(34,4),(34,11),(31,13),(31,24),
          (29,27),(25,29)] if p.hi else [(30,0),(34,3),(31,28)],n=(44,23,8),
          bands={2:"Rubber.Soot",5:rim})
    if p.hi:
        p.d("Regolith.Soot",(0,31,0),24,7,n=(29,13,5))
        p.t("Metal.Dull",(0,23,0),31,1.94,n=(36,16,6),m=(7,4,3))
        p.r("Rubber.Backing",(0,27,0),29,23,8,n=(35,14,5))
    p.r("Crystal.Optical",(0,82,0),27.1,24.8,116,n=(48,23,8))
    for j in range(p.q(9,6,3)):
        a=j*2.4
        r=13.4 if j else 0
        x,z=r*cos(a),r*sin(a)
        h=95-7*j
        crystal=p.l(["Alloy.Tempered","Optics.Iris","Glass.Mirror"][j%3],(x,0,z),
                    [(6,28),(7.9,38),(7.53,h),(3.49,h+11),(1,h+15)] if p.hi else
                    [(7,25),(8,h),(1,h+13)],n=(6,5,4),start=a,crease=32)
        crystal.transform(lambda x,y,z:(x+(y-27)*.056*cos(a),y,z+(y-27)*.037*sin(a)))
        mottled(crystal,lambda x,y,z:.97-y/121,(.27,.38,.56))
        if p.near:
            for k in range(3):
                p.s("Stone.Shale",(x+2.74*sin(2*k),34,z+3.85*k-3),(6,6.8,5),n=8,m=4)
    p.l("Paint.Midnight",O,[(28,133),(31,134),(32,137),(32,145),(30,148),
             (30,165),(28,169),(23,171)] if p.hi else [(31,132),(32,156),(25,171)],
             n=(46,21,8),bands={2:rim,6:"Alloy.Pitted"})
    if p.hi:
        p.d("Rubber.Fretted",(0,156,0),30.4,13,n=(37,17,5))
        p.d("Alloy.Tin",(0,171,0),17,2.2,n=(31,14,4))
        p.d(INK,(0,172,0),10,2.2,n=(19,9,4))
        p.b("Alloy.Pitted",(7,134,31),(20,37,5),2.6)
        p.screw((7,145,33.5),4,Z)
        p.b("Paper.Return",(7,127,34),(18,13,1.6),2)
        imprint(p,(7,127,34.85),"27",7.4,"Pigment.Print",Z,0)
        if p.near:
            for j in range(27):
                x,z=radial(j,27,30)
                p.d("Alloy.Pitted",(x,156,z),1.61,11,n=7,bevel=0)
            p.ticks((0,173.09,0),9,11,260,"Alloy.Bare",Y,.23,.06)


def p_b40ed798(p):  # Steamship case, leather corners, sprung locks and a battered cabin luggage label
    p.hero=(26,19)
    p.focus((-140,376,86),417,-22,25)
    leather="Hide.Tobacco"
    for x,z in corners(221,65):
        p.d("Alloy.Pitted",(x,8,z),21,16,n=(17,8,4))
    shell=p.b("Hide.Porter",(0,205,-20),(651,386,177),49,19,steps=(7,3,0))
    mottled(shell,lambda x,y,z:.42+cos(y*.018+x*.006)*.17+max(0,.7-y/100),
            (.45,.42,.37))
    p.b("Hide.Lining",(0,206,76),(652,388,46),49,13,steps=(7,3,0))
    p.b("Hide.Oxblood",(0,205,58),(656,389,21),47,6,steps=(7,3,0))
    for s in SIGNS:
        p.b("Hide.Black",(184*s,206,-4),(39,396,215 if p.hi else 232),8,4)
        if p.hi:
            p.b("Alloy.OldNickel",(s*184,345,104),(57,72,9),5,steps=2)
            p.b(BOOT,(s*184,345,110),(41,56,11),4,steps=2)
            p.border("Alloy.Patina",(s*184,345,117),42,53,9,4,
                     n=(6,4,3),steps=(3,1,0))
            p.d("Alloy.Patina",(s*184,348,118),3.8,50,X,n=(11,6,4))
            for h in range(3):p.d("Alloy.Pitted",(s*184,292-18*h,104),5,3,Z,n=(11,6,4))
            latch(p,(113*s,399,55),24,"Alloy.Foxed",Y)
            for y in [58,352]:
                with p.group((276*s,y,0),Z,0):
                    p.b(leather,(276*s,y,87),(94,86,31),26,9,steps=(2,1,0))
                    p.b(leather,(276*s,y,-93),(94,86,35),26,9,steps=(2,1,0))
                    if p.near:
                        p.bolts(276*s,y,102.5,53,46,5,"Alloy.Foxed")
                        p.screw((276*s,y,-110.5),6,BACK,IRON)
            if p.near:
                binding(p,lambda t:(s*172,30+211*t,103.47),"Hide.Blonde",.89,10)
                p.b("Alloy.Pitted",(s*215,24,10),(85,42,113),10,steps=2)
    handle(p,(0,398,-14),168,69,13.8,BOOT,"Alloy.Patina")
    p.d("Hide.Black",(0,467,-14),17,90,X,n=(18,9,4))
    if p.hi:
        with p.group((-67,164,100),Z,-14):
            p.b("Paper.Teal",(-67,164,99),(154,106,4),15)
            p.b("Paper.Return",(-67,164,101),(144,96,3),14)
            p.b("Paper.Ruby",(-67,142,102),(137,26,2.3),2)
            imprint(p,(-67,180,102.54),"NY",32,INK,Z,0)
            imprint(p,(-67,141,103.16),"CABIN",15,"Paper.Ivory",Z,0)
            if p.near:rubs(p,(-99,181,102.58),(45,43),KRAFT,Z,27,5)

def p_9f402d88(p):  # Mobile air stairs, aluminium treads, rubber buffers, white side skirts and tow bar
    p.hero=(33,22)
    p.focus((1765,3320,675),3342,31,19)
    ivory="Paint.Fog"
    frame="Metal.Stained"
    for s in SIGNS:
        z=s*762
        p.b(frame,(0,417,z),(5112,192,146),23,steps=(2,0,0))
        p.beam(ivory,(-2590,407,z),(1381,3198,z),242,122)
        p.b(ivory,(1949,3104,z),(1283,319,117),15)
        p.b(frame,(2183,1781,z),(137,2684,157),17,steps=(2,0,0))
        p.beam(frame,(-486,467,z),(2163,2922,z),127,106)
        p.wire("Alloy.Tin",round_bends([(-2461,518,z),(-2461,1451,z),(1340,4198,z),
                    (2554,4198,z),(2554,3197,z)],127,p.q(5,2,1)),39,n=(8,5,3))
        if p.hi:
            p.beam("Paint.Midnight",(-2461,944,z),(1340,3684,z),359,53)
            p.b("Paint.Midnight",(1944,3684,z),(1214,351,53),39)
            for j in range(5):
                x=-1945+810*j
                h=774+585*j
                p.rod("Alloy.Pipe",(x,h,z),(x,h+1057,z),37,n=(9,6,3))
            p.b("Rubber.Case",(2575,3304,z),(135,411,214),40)
            p.beam(frame,(-786,453,z),(1304,2986,z),91,94)
            if p.near:
                for j in range(4):
                    x=1510+160*j
                    p.b("Paint.Cream",(x,3684,z+s*28),(77,328,8),1,roll=27,steps=1)
        for x in (-1840,1855):
            c=(x,302,z)
            p.d("Rubber.Fretted",c,302,271 if p.hi else 362,Z,n=(23,13,5),start=0)
            if p.hi:
                p.d("Alloy.Pitted",add(c,(0,0,127*s)),151,68,Z,n=(14,9,4))
                p.d("Alloy.Foxed",add(c,(0,0,167*s)),84,41,Z,n=(13,7,3))
                if p.near:
                    for i in range(5):
                        u,v=radial(i,5,114)
                        p.d(IRON,(x+u,302+v,z+162*s),21,33,Z,n=6,bevel=0)
    p.b(ivory,(1952,3212,0),(1268,112,1533),35)
    if p.hi:
        for j in range(15):
            x,y=-2430+257*j,600+182*j
            p.b("Alloy.Zinc",(x,y,0),(283,66,1492),12,steps=(2,0,0))
            if p.near:
                p.b(GRIP,(x-99,y+32,0),(56,12,1438),5,steps=1)
        for x in (-1831,1863):p.d(frame,(x,318,0),88,1533,Z,n=(11,6,4))
        p.b(frame,(-2662,385,0),(293,116,1653),17)
        p.beam("Alloy.OldNickel",(-2523,406,0),(-3344,217,0),94,93)
        p.r("Alloy.Pitted",(-3373,207,0),114,55,97,Y,n=(18,9,4))
    else:
        p.cut(ivory,[(-2600,407),(-2533,628),(1346,3276),(1392,3116)],1514)
        p.b(frame,(-2972,353,0),(943,107,122),7)
        p.b(frame,(-2588,377,0),(186,114,1671),7)

def p_24e575c4(p):  # A plain straight jian on two wooden rests, bound grip and trailing green tassel
    p.hero=(14,32)
    p.focus((-288,101,23),403,25,27)
    silk="Pigment.Green"
    metal="Alloy.Patina"
    p.slab("Timber.Ebony",(44,11,0),(757,22,163),31)
    for s in SIGNS:
        x=41+303*s
        p.hull("Timber.Fingerboard",[(19,62,111,15,x,0),(41,44,92,11,x,0),
           (87,35,45,9,x,0),(105,43,51,7,x,0)],steps=(4,2,0))
        for z in SIGNS:p.b("Hide.Charred",(x,106,29*z),(47,43,17),7,steps=(3,1,0))
    stations=[(-201,22,5),(-174,23,6.1),(-137,22,6.2),(133,19,6.1),
              (346,16.4,5.4),(442,13,4.7),(499,8.4,3.8),(534,1.1,.7)]
    sections=[]
    for x,w,t in stations:
        sections.append([(x,123+y,z) for y,z in [(0,-w),(-t*.74,-w*.71),(-t,0),
            (-t*.74,w*.71),(0,w),(t*.74,w*.71),(t,0),(t*.74,-w*.71)]])
    if p.far:
        sections=[r[::2] for r in sections[::3]+[sections[-1]]]
    steel=p.loft("Alloy.Tempered",sections,crease=23)
    for j,f in enumerate(steel.faces[:-2]):
        if j%8 in (0,3,4,7):f.mat="Alloy.File"
    # The right cradle is taller to catch the much thinner steel.
    p.slab("Hide.Oxblood",(344,110,0),(34,16,41),5)
    p.l("Hide.Charred",(0,123,0),[(18,-411),(21,-393),(18,-367),(16,-298),(18,-239),
          (20,-218),(19,-188)] if p.hi else [(20,-411),(20,-188)],X,n=(29,13,6))
    p.hull(metal,[(-225,49,47,13,0,123),(-209,105,54,19,0,123),
                   (-198,122,43,18,0,123),(-193,52,33,15,0,123)],X,steps=(6,2,0))
    p.l("Alloy.Blackened",(0,123,0),[(22,-443),(28,-434),(27,-421),(16,-403)],
       X,n=(27,11,5))
    p.r(silk,(-432,124,0),34,26,7,X,n=(26,11,6))
    if p.hi:
        for i in range(p.q(15,9,5)):
            x=-387+i*(152/(p.q(15,9,5)-1))
            a=17+.00046*(x+305)**2
            with p.group((x,123,0),Z,14):
                p.r("Cloth.Olive",(x,123,0),a+1.87,a-2.47,6.77,X,n=(18,8,4),bevel=0)
        p.t("Alloy.Foxed",(-429,123,0),27,3.12,X,n=(25,11,4),m=(7,4,3))
        p.d("Alloy.Pitted",(-202,123,0),16,61,Z,n=(21,8,4))
        for x in (-402,-224):p.d("Alloy.OldNickel",(x,123,0),21,9,X,n=(19,9,4))
        if p.near:
            for j in range(5):
                p.b("Alloy.Bare",(-147+9*j,129,0),(3.1,1.3,3.1),.7,axis=Y,roll=45)
    p.curve(silk,[(-432,93,3),(-477,85,57),(-484,34,68),(-401,17,97)],
           5.3,k=(23,10,4))
    p.s(silk,(-401,17,97),(18,12,13),n=(22,11,5),m=(11,6,3))
    for j in range(p.q(14,7,3)):
        a=TAU*j/p.q(14,7,3)
        p.curve("Cloth.Olive" if j%3 else silk,[(-401,15+5*cos(a),97+6*sin(a)),
            (-362,10,112+18*sin(a)),(-279,11,88+16*sin(a)),(-246+12*cos(a),8+4*sin(a),123+22*sin(a))],
            (3.31 if p.hi else 7.3,1.71),n=(6,4,3),k=(13,7,2))

def p_58475dc0(p):  # Folded corrugated delivery box left open with the first slice gone
    p.hero=(24,35)
    p.focus((42,38,105),244,31,43)
    kraft="Paper.Kraft"
    inside="Paper.Return"
    p.slab(kraft,(0,3,0),(415,6,406),8)
    p.slab(inside,(0,6,0),(408,4,398),4)
    for s in SIGNS:
        p.b(kraft,(s*204,27,0),(7,47,403),3)
        p.b(kraft,(0,27,s*200),(407,49,7),4)
        if p.hi:
            for z in SIGNS:
                p.b("Paper.Tide",(s*199,27,171*z),(6,42,53),2.6)
            p.r("Paper.Cut",(s*131,28,204),8,5,2.42,Z,n=(16,7,4))
            p.d("Pigment.Print",(s*131,28,204),5,2,Z,n=(11,6,4))
    with p.group((0,47,-201),X,-103):
        p.slab(kraft,(0,48,0),(414,6,404),11)
        p.slab(inside,(0,44.5,0),(407,2.4,398),9)
        if p.hi:
            for s in SIGNS:
                p.b(kraft,(s*203,32,0),(6,32,391),3)
            p.b(kraft,(0,34,197),(376,30,5),3)
            p.b("Paper.Ruby",(0,45,-161),(382,1.8,11),1)
            if p.near:
                for x,z,r in [(-43,-49,51),(39,95,24)]:
                    drop=p.d("Paper.Kraft",(x,43,z),r,1.26,n=31,bevel=0)
                    star_caps(drop)
                    drop.transform(lambda a,b,c:(a+r*.13*cos(.091*c),b,c*.76+3*cos(a*.14)))
                for j in range(11):
                    p.d(KRAFT,(-58+71*sin(j*4),43,75*cos(j*2)),5+j%6,.96,n=8)
                imprint(p,(0,51.1,-9),"PIZZA",58,"Paper.Ruby",Y,180,.067)
    # Spiral of melted cheese dips down just inside the raised crust.
    m=p.q(49,27,11)
    profile=[(2,8),(155,7),(173,8),(183,12),(189,21),(186,31),(177,37),
             (169,35),(162,27),(154,24),(122,23),(65,22),(2,20)]
    if p.far:profile=[(4,6),(183,8),(188,31),(167,32),(150,23),(4,19)]
    rings=[]
    for i in range(m):
        a=.51+5.52*i/(m-1)
        row=[]
        for r,h in profile:
            d=r*(1+.013*sin(7*a+.9)+.014*cos(13*a)+.007*cos(.39*h+9*a))
            row.append((d*sin(a),h+(1.26*sin(32*a+r*.06)+1.5*sin(8*a))*r/187,d*cos(a)))
        rings.append(row)
    crust=seal_ends(p.loft("Organic.Crust",rings,crease=43))
    for j,f in enumerate(crust.faces[:(m-1)*len(profile)]):
        if j%len(profile) in (9,10,11):f.mat="Organic.Seed"
        if j%len(profile)==8:f.mat="Skin.Tomato"
    mottled(crust,lambda x,y,z:.31+.25*sin(x*.088+z*.32)+.23*sin(x*.2-z*.045),(.67,.48,.34))
    if p.hi:
        for j in range(16):
            if j==0:spots=[]
            for attempt in range(200):
                a=p.rng.uniform(.73,5.79)
                r=p.rng.uniform(43,142)
                x,z=r*sin(a),r*cos(a)
                if (abs(x)>19 or z<0) and all(hypot(x-u,z-v)>42 for u,v in spots):break
            spots.append((x,z))
            disc=p.d("Skin.Caramel",(x,22.1,z),18+3*sin(j*5),7.19,n=(14,8,4))
            star_caps(disc)
            disc.transform(lambda a,b,c:(a+.57*cos(c*.33),b+.62*sin(a*.21),c+.74*sin(a*.32)))
            if p.near:
                p.r("Skin.Tomato",(x,25,z),15,13,2.3,n=13,bevel=0)
        if p.near:
            for j in range(13):
                a=.59+j*.421
                x,z=173*sin(a),173*cos(a)
                p.s("Skin.Chestnut",(x,34,z),(8.5,3,7),n=8,m=5)

def p_cd788045(p):  # Patched day sailer with scarfed planking, stays, thwarts and a broad tiller
    p.hero=(27,18)
    p.focus((-379,1050,291),2530,23,27)
    wood="Timber.Salt"
    p.b("Timber.Beam",(-104,87,0),(2770,174,191),23)
    stations=[(-2193,550,260,983),(-1991,694,141,898),(-1520,796,91,806),
          (-850,868,71,752),(0,893,81,741),(742,827,93,779),(1400,645,174,859),
          (1830,376,361,1017),(2210,128,576,1163),(2358,38,795,1215)]
    fine=loft_spline(stations,p.q(3,2,1))
    def pt(data,t,inside=0):
        x,w,lo,hi=data
        z=(.109+.89*abs(t)**.78)*w*(1 if t>=0 else -1)
        return x,lo+(hi-lo)*abs(t)**1.64+inside*.6*(1-abs(t)),z*(1-inside/820)
    sections=[]
    for a in fine:
        if p.far:
            outline=[pt(a,t) for t in (-1,-.09,.09,1)]+[pt(a,t,141) for t in (1,.09,-.09,-1)]
        else:
            t=[-1,-.77,-.51,-.29,-.11,-.01,.01,.11,.29,.51,.77,1]
            outline=[pt(a,q) for q in t]+[pt(a,q,73) for q in reversed(t)]
        sections.append(outline)
    hull=p.loft("Timber.Beam",sections,crease=53)
    caps=hull.faces[-2:]
    del hull.faces[-2:]
    for cap in caps:
        a,b=min(cap.ids),max(cap.ids)
        for i in range(len(cap.ids)//2-1):hull.face((a+i,a+i+1,b-i-1,b-i))
    mottled(hull,lambda x,y,z:.89-y/956+.13*cos(x*.013),(.38,.32,.27))
    if p.hi:
        for s in SIGNS:
            for a in ([1,.77,.51,.29] if p.near else [1,.77]):
                p.wire(wood if a==1 else "Timber.Incision",[pt(row,s*a) for row in fine],
                    37 if a==1 else 14.8,n=(7,4,3))
        p.b("Timber.Drift",(-2180,663,0),(62,677,1039),44)
        p.b("Timber.Handle",(-2241,420,0),(162,787,86),27)
        p.rod("Timber.Beam",(-2233,795,0),(-1541,869,0),44)
        for x,w in [(-1490,1504),(-429,1629),(891,1461)]:
            p.slab("Timber.Drift",(x,591,0),(311,69,w),19)
        p.b("Timber.Fingerboard",(159,328,0),(277,591,251),26)
    p.d("Timber.Handle",(157,2451,0),61,4726,n=(21,11,5))
    p.rod("Timber.Beam",(145,1177,0),(-2023,1267,0),43,n=(16,8,4))
    def cloth(u,v):
        a=(1-v)
        return (150-2082*u*(a*.931+.069),1181+3416*v+93*u*(1-v),
                32+358*sin(pi*u)**.74*(.21+.79*a)*sin(v*2.37+.35)+13*cos(u*18+v*.92)*v)
    sail=p.skin("Cloth.Kapok",cloth,(23,13,5),(20,10,5),11.1,edge=KHAKI)
    mottled(sail,lambda x,y,z:.33+.38*cos(x*.007+y*.0071)+.43*(y-2500)/3000,(.71,.61,.49))
    if p.hi:
        for u in (.01,.33,.66,.994):
            p.wire("Flora.Bast",[cloth(u,i/19) for i in range(20)],9.1,n=(6,4,3))
        for end in [(2349,1121,3),(-2052,889,-608)]:
            p.rod("Flora.Bast",(157,4664,0),end,13,n=(8,4,3))
        if p.near:
            p.skin("Cloth.Flax",lambda u,v:add(cloth(.53+u*.15,.22+v*.103),(0,0,8)),8,7,11)
            for j in range(4):
                p.t("Flora.Bast",(-1432,626+j*28,211),173+j*3,19,n=21,m=6)

def p_c56d1976(p):  # Refilled pickle jar, finger marks in the lid and a wrinkled paper band
    p.hero=(21,18)
    p.focus((0,89,31),114,-19,16)
    glass="Crystal.Flint"
    p.l(glass,O,[(29,2),(36,0),(41,0),(44,4),(45,11),(45,111),(43,118),
            (37,125),(36,135),(38,139),(37,142),(33,142),(32,128),(38,118),
            (41,109),(41,12),(38,7),(32,6)] if p.hi else
            [(38,0),(46,6),(46,117),(36,139),(31,139),(40,115),(40,9),(36,6)],
            n=(52,23,12))
    k=p.q(6,6,4)
    for j in range(k):
        a,b=radial(j,k,24.44)
        c=(a,4,b)
        fruit=p.l("Organic.Courgette" if j%2 else "Skin.Green",c,
             [(6,1),(10,4),(11,12),(12,38),(11,76),(10,94-2*j),(6,99-2*j),
              (3,102-2*j)] if p.hi else [(7,1),(13,46),(10,95)],n=(15,9,4))
        fruit.transform(lambda x,y,z:(x+4*sin(j*.48+y*.047),y,z+3.2*sin(j*.78+y*.043)))
        mottled(fruit,lambda x,y,z:.31+.36*sin(x*.73+z*.14)+.26*cos(y*.23),(.53,.48,.14))
        if p.near:
            for t in p.rng.sample(range(21,91),6):
                q=fruit.vertices[t]
                p.s("Organic.Courgette",q,(1.74,2.71,1.67),n=6,m=4)
    if p.hi:
        p.t(glass,(0,110,0),41,(1.1,1.64),n=(43,17,6),m=(7,4,3))
        p.t("Glass.Amber",(0,132,0),36,1.69,n=(32,13,5),m=(6,4,3))
        def label(u,v):
            a=(u-.5)*3.1
            r=45.31+2.76*u**16*(1-v)**7
            return r*sin(a),25+46*v+1.51*cos(9*u+v),r*cos(a)
        sheet=p.skin("Paper.Return",label,(7,4,2),(28,15,6),.97,edge=KRAFT)
        with surface_print(p,sheet,0):
            for y in [31,64]:
                p.skin("Pigment.Green",lambda u,v:(u*69-34.5,y+2*v,0),2,19,1.44)
            imprint(p,(0,51,.076),"GURKEN",11,"Pigment.Green",Z,0,.18,.85)
            imprint(p,(0,39,.08),"500 G",5.5,INK,Z,0,.16)
    p.d("Paint.Moss",(0,144,0),41.3,14,n=(43,20,8))
    if p.hi:
        p.t("Alloy.Pitted",(0,138,0),40.8,1.79,n=(42,17,5),m=(6,4,3))
        p.r("Alloy.OldNickel",(0,151,0),36,34,1.9,n=(42,17,5),bevel=0)
        p.d("Paint.Moss",(0,151,0),30,1.85,n=(38,12,5))
        if p.near:
            rubs(p,(5,151.91,6),(29,19),"Alloy.Bare",Y,-19,6)
            for i in range(28):
                x,z=radial(i,28,41.33)
                p.d("Paint.Asphalt",(x,145,z),.96,7.9,n=6,bevel=0)

def p_21cf504f(p):  # Oversized locking tether snap with a safety dog and a sewn return on the webbing
    p.hero=(23,54)
    p.focus((34,15,-13),105,17,56)
    satin="Alloy.Tin"
    path=[(36,12,24),(49,12,39),(74,12,42),(90,12,19),(87,12,-21),
          (69,12,-37),(-29,12,-27),(-58,12,-15),(-61,12,8),(-47,12,19),(-23,12,21)]
    hook=p.wire(satin,round_bends(path,14,p.q(6,6,1)),9.63 if p.hi else 8.36,n=(15,15,5))
    mottled(hook,lambda x,y,z:.48+.43*cos(x*.062+z*.054),(.57,.46,.39))
    p.rod("Alloy.Pitted",(-32,12,20),(44,12,27),7.41,n=(23,9,5))
    p.d(INK,(-31,12,20),12,24,n=(27,13,5))
    with p.group((9,12,24),Y,-5):
        p.d("Paint.Garnet",(8,13.08,24),12,42,X,n=(23,11,6),start=pi/6)
        if p.hi:
            for x in (-12,27):p.d("Metal.Grey",(x,12,24),11.67,6,X,n=(22,10,5))
            if p.near:
                for j in range(24):
                    y,z=radial(j,24,11.62)
                    p.d("Alloy.Foxed",(8,13.08+y,24+z),.84,26,X,n=6,bevel=0)
    if p.hi:
        for x,z in [(47,33),(-31,20)]:
            p.d("Alloy.Pitted",(x,12,z),8.5,26,n=(17,8,4))
            p.screw((x,25,z),5.5,Y,"Alloy.Bare")
        p.wire("Alloy.Pitted",round_bends([(-40,13,-24),(-28,13,-14),
                (31,13,-16),(51,13,-32)],10,p.q(6,2,1)),3.98,n=(12,6,3))
        p.slab("Metal.Dull",(-35,13,-4),(8,14,47),3)
    p.slab("Cloth.Duck",(-131,3,0),(151,6,41),6)
    ribbon(p,[(-204,5,0),(-140,5,0),(-82,4.9,0),(-56,5,0),(-34,5.1,0),(-33,25,0),
             (-57,25,0),(-79,26,0),(-105,12,0),(-152,11,0)],37,3.3,"Cloth.Kapok",
             side=Z,k=(13,7,3),cols=(5,3,2),bow=.018,edge=KHAKI)
    if p.hi:
        for x in (-171,-192):
            p.slab("Cloth.Melon",(x,6.9,0),(7,2.9,40),1)
        p.slab("Cloth.Olive",(-124,11,0),(39,5,42),3)
        if p.near:
            for s in SIGNS:
                binding(p,lambda t:(-140+33*t,13.5,s*(16-32*t)),KHAKI,.7,9)
            p.slab("Alloy.File",(41,21,-34),(56,3,12),3)
            imprint(p,(41,22.57,-34),"LOCK",7,INK)
    for part in p.parts:
        if min(q[1] for q in part.vertices)<-.01:part.transform(lambda x,y,z:(x,y*.94+1.8,z))

def p_c7926310(p):  # Roadside motel sign, an unlit tube and a bolted roadside pylon
    p.hero=(22,10)
    p.focus((421,2177,65),1487,24,9)
    metal="Alloy.Zinc"
    post="Paint.Asphalt"
    red="Light.NeonRose"
    p.hull("Stone.Ash",[(0,801,712,95),(149,791,683,73),(244,669,586,54)])
    p.slab("Alloy.Pitted",(0,256,0),(564,51,489),42)
    p.d(post,(0,1567,0),121,2601,n=(28,13,6))
    if p.hi:
        for x,z in corners(208,163):
            p.d("Alloy.Foxed",(x,287,z),37,51,n=6)
            p.d("Alloy.Tin",(x,315,z),21,34,n=(12,7,4))
        p.r("Alloy.Pitted",(0,394,0),142,118,214,n=(27,11,5))
    with p.group((0,2313,0),Z,5):
        p.b("Paint.Burgundy",(0,2313,0),(2720,961,324),142,41,steps=(7,3,0))
        p.b("Paint.Petrol",(0,2313,156),(2634,877,55),129,steps=(7,3,0))
        if p.hi:
            p.border("Light.NeonMilk",(0,2313,193),2512,772,116,15.9,n=(9,5,3))
            p.bolts(0,2313,-162,2336,704,27,metal,BACK)
            letters=[[[(-1,-1),(-1,1)],[(-.96,.89),(0,.15),(.96,.89)],[(1,1),(1,-1)]],
              [[(-.88,-.93),(-1,-.61),(-1,.71),(-.67,1),(.71,1),(1,.74),
                (1,-.75),(.71,-1),(-.47,-1)]],
              [[(-1,1),(1,1)],[(0,1),(0,-1)]],
              [[(1,1),(-1,1),(-1,-1),(1,-1)],[(-1,0),(.7,0)]],
              [[(-1,1),(-1,-1),(1,-1)]]]
            for j,glyph in enumerate(letters):
                for line in glyph:
                    pts=[((j-2)*463+142*x,2315+237*y,215) for x,y in line]
                    pts=round_bends(pts,120,p.q(7,5,1))
                    p.wire(red if j!=3 else "Glass.Opal",pts,21,n=(10,6,4))
                    for point in (pts[0],pts[-1]):
                        p.d("Alloy.Blackened",(point[0],point[1],194),32,38,Z,n=(12,7,3))
                if p.near:p.screw(((j-2)*462,1985,183.5),12,Z)
            p.wire("Rubber.Soot",[(776,2156,-160),(361,1905,-247),(26,1842,-189),
                   (0,1711,-109)],22,n=(9,6,4))
    outline=[(-974,1230),(-721,1537),(-708,1446),(936,1446),(956,1022),
             (-701,1018),(-708,912)]
    cutout(p,[(x,y-1220) for x,y in outline],"Paint.Cream",0,284,.021,steps=1,c=(0,1220,0))
    if p.hi:
        imprint(p,(71,1236,142.5),"VACANCY",202,"Paint.Burgundy",Z,0,.166,.9)
        p.wire(red,round_bends([(-749,1352,147),(-877,1234,147),(-749,1096,147)],32,4),
               15,n=(9,5,3))
        if p.near:
            rubs(p,(517,1127,142),(512,61),"Oxide.Wash",Z,0,11)

def p_fafaa5e0(p):  # Worn municipal bench with cast shoes, a shared backrest and peeling green slats
    p.hero=(28,20)
    p.focus((-622,477,137),806,-41,15)
    timber="Paint.Green"
    iron="Alloy.Blackened"
    for x in (-702,702):
        for s in SIGNS:
            p.slab(iron,(x,16,298*s),(133,32,157),19,steps=(3,0,0))
            p.beam(iron,(x,23,305*s),(x,409,116*s),64,96)
            if p.hi:
                p.d("Alloy.Foxed",(x,36,348*s),15,18,n=(12,6,4))
                p.curve(iron,[(x,43,311*s),(x,277,269*s),(x,313,296*s),
                            (x,394,379*s)],20,n=(10,5,3),k=(13,6,3))
        p.b(iron,(x,396,0),(87,69,898),23)
        p.b(iron,(x,592,0),(76,427,65),15)
        if p.hi:
            for s in SIGNS:
                p.curve(iron,[(x,442,321*s),(x,459,137*s),(x,584,42*s),
                         (x,746,0)],19,n=(11,6,4),k=(14,8,3))
            p.s(iron,(x,798,0),(38,46,51),n=(15,7,4),m=(7,5,3))
    for s in SIGNS:
        for j in range(3):
            z=s*(116+j*137)
            plank=p.slab(timber,(0,456,z),(1921-11*j,57,125),13,7)
            plank.transform(lambda x,y,z:(x,y-3.28*cos(x*.00222),z))
            mottled(plank,lambda x,y,z:.53+.51*sin(x*.0069+.4*j)*cos(z*.053),(.57,.54,.48))
            if p.near:
                with top_print(p,plank):
                    for i in range(5):
                        scar(p,(p.rng.uniform(-841,826),0,z+p.rng.uniform(-42,42)),
                             p.rng.uniform(34,147),p.rng.uniform(3,12),"Timber.Scrape",Y,
                             p.rng.uniform(-7,7),1.57)
            for x in (-702,702):p.screw((x,484.4,z),12,Y,mat="Alloy.Foxed")
        for j in range(2):
            p.b("Paint.Moss",(0,623+126*j,54*s),(1914,113,46),14)
            if p.near:
                for x in (-702,702):p.screw((x,623+126*j,77*s),11,(0,0,s),"Alloy.OldNickel")
    if p.near:
        rubs(p,(-318,759,77),(241,54),"Timber.Scrape",Z,6,13)
        rubs(p,(752,601,77),(133,29),"Timber.Drift",Z,14,9)
        for j in range(5):
            x=-558+19*j
            scar(p,(x,641,77),65,5,"Timber.Scrape",Z,83,1.51)
        scar(p,(-526,638,77),118,4,"Timber.Scrape",Z,-24,1.21)

def p_c44df672(p):  # Water dropwort rooted in a patch of wet alluvium
    p.hero=(-17,21)
    p.focus((14,238,-5),236,31,37)
    p.hull("Earth.Humus",[(0,222,168,73),(14,241,174,79),(31,218,144,66),
             (44,172,109,53)],steps=(8,3,0))
    for j,(x,h,z) in enumerate([(19,318,3),(-119,217,46),(121,183,-17),(-49,137,-88 if p.far else -81),
                               (79,115,98 if p.far else 88),(-46,241,-32),(64,244,32)]):
        if p.far and j>4:break
        a=(x*.21,27,z*.27)
        b=(x*.14+12*sin(j*3),h*.46,z*.56+4)
        c=(x*.66,h*.94,z*.83+13*cos(j))
        d=(x,h,z)
        p.curve("Flora.Stalk",[a,b,c,d],(4.26,2.06),n=(9,5,3),k=(15,8,3))
        n=p.q(5,5,3)
        for i in range(n):
            t=1 if i==n-1 else [.55,.59,.78,.81][i]
            pos=bezier(a,b,c,d,t)
            sign=(-1)**(i+j)
            if i==n-1:
                path=[pos,add(pos,(.1*x,23,3)),add(pos,(.19*x,41,-9)),
                       add(pos,(x*.24-9,50-6*(j%3),-18))]
            else:
                path=[pos,add(pos,(sign*13,12,3)),add(pos,(sign*32,25,sign*13)),
                      add(pos,(sign*(46+6*cos(j+i)),20+11*sin(i+j),26*sign-14))]
            if p.far:
                if i==1 and j in (0,1):continue
                dpath=sub(path[-1],path[0])
                side=unit(cross(dpath,Z if abs(dpath[1])>30 else Y))
                p.skin(LEAF,lambda u,v:add(mix(path[0],path[-1],v),
                       mul(side,(u-.5)*(3.5+27*sin(v*pi)))),3,2,1.2)
                continue
            blade_leaf(p,path,27-4*cos(j+i),side=X if i==n-1 else Z,
                       ripple=.39,vein=i==n-1,grids=((8,5),(4,3),(3,2)),cup=.179,twist=sign*.37)
    if p.hi:
        for j in range(p.q(12,6,3)):
            x,z=radial(j,12,96)
            p.s(["Stone.Tuff","Stone.Waterline","Stone.Ash"][j%3],(x,27,z*.64),
               (14+j%4*5,12+3*(j%5),19),n=(12,7,4),m=(7,4,3),warp=.058)
        if p.near:
            for j in range(5):
                x,z=radial(j,5,18)
                p.curve("Flora.Bast",[(x,39,z),(x+21,49,z+17),(x+22,45,z+54),
                   (x+34,24,z+69)],(2.96,.87),n=6,k=12)

def p_f385d2c5(p):  # Hair scissors with hollow ground blades, removable ring liner and a little finger rest
    p.hero=(13,57)
    p.focus((-26,9,-11),104,-37,52)
    p.slab("Cloth.Plum",(5,2.17,-3),(214,4.34,107),11)
    if p.hi:
        for s in SIGNS:
            p.slab("Cloth.Binding",(4,4.41,s*46-3),(193,1.2,3),1)
    for s in SIGNS:
        mat="Alloy.Tin" if s<0 else "Alloy.OldNickel"
        with p.group(O,Y,s*12):
            h=8.56+1.41*s
            blade(p,0,h,0,[(-18,5,1.51,.4),(0,6.31,1.51,0),(13,6.8,1.54,.67*s),
                  (36,5.9,1.33,.41*s),(75,3.66,1.21,-.87*s),(101,1.84,.89,-1.38*s),
                  (104,.64,.44,-1.61*s)],mat,"Alloy.Bare")
            p.curve(mat,[(-11,h,0),(-33,h,1.18*s),(-47,8,9*s),(-56,8,9.7*s)],
                    (3.13,4.2),k=(16,8,3),n=(11,7,4))
            x=-70 if s>0 else -67
            z=s*13
            p.t(mat,(x,8,z),16.5,(4.3,4.01),Y,n=(41,19,7),m=(12,6,4)).transform(
                    lambda a,b,c:(x+(a-x)*1.069,b,z+(c-z)*.929))
            if p.hi:
                p.t("Rubber.Case",(x,8,z),12.2,(2.21,3.18),Y,n=(35,14,6),m=(9,5,3)).transform(
                    lambda a,b,c:(x+(a-x)*1.069,b,z+(c-z)*.929))
                p.d("Alloy.Pitted",(-57,8,s*25),3,8,n=(13,7,4))
            if s>0:
                p.curve(mat,[(-71,8,31),(-84,8,36),(-93,7,32),(-99,7,29)],
                        (2.64,3.47),n=(13,7,3),k=(17,9,3))
    p.d("Alloy.Blackened",(0,8.75,0),6.6,9.18,n=(32,11,5))
    if not p.near:p.d("Alloy.OldNickel",(0,14.41,0),4.41,3.15,n=7)
    if p.hi:
        p.d("Alloy.Patina",(0,13.6,0),5,2,n=(19,9,4))
        p.screw((0,14.61,0),4.42,Y,"Alloy.Tin")
        if p.near:
            for k in range(6):
                x=-10+k*8
                p.curve("Hide.Charred",[(x,4.41,-16),(x+12,4.52,-27-k),
                    (x+18,4.54,-17-3*k),(x+31,4.39,-30-k)],.26,n=4,k=13)

def p_68447d39(p):  # Accordion fold assembly drawing, exploded roof truss, dimension ticks and a pocket rule
    p.hero=(15,59)
    p.focus((79,18,-22),328,23,61)
    paper="Paper.Teal"
    pale="Paper.Ivory"
    def fold(u,v):
        x=611*(u-.5)
        y=2.8+max(0,-105-x)*.243+max(0,x-106)*.183+.13*sin(17*u+2*v)
        y+=1.4*sin(v*17+u)*abs(2*u-1)**8+4.1*max(0,x/305)**14*(v**4)
        return x,y,(v-.5)*315+1.9*cos(u*8)
    p.slab(paper,(0,1.24,0),(191,2.48,309),4)
    sheet=p.skin(paper,fold,(11,6,3),(41,19,8),3.09,edge="Paper.Fuzz")
    if p.hi:
        with top_print(p,sheet):
            for x in [-201,0,201]:
                p.border(pale,(x,0,0),168,273,5,.91,Y,n=(5,3,3),steps=(2,0,0))
                p.slab(pale,(x,0,86),(162,.92,1.4),0,0)
                if p.near:
                    k=(x+201)//201
                    imprint(p,(x-51,.01,110),"0"+str(k+1),24,pale,Y)
                    for j in range(4):
                        p.slab(pale,(x+19,0,97+9*j),(99,.87,1.3),0,0)
            for j in range(3):
                x=-201+201*j
                for y in (-52,9,61):
                    p.slab(pale,(x,0,y),(132,.91,2),0,0)
                for a in (-57,57):
                    p.slab(pale,(x+a,0,4),(2.2,.96,111),0,0)
                for s in SIGNS:
                    p.rod(pale,(x+s*.31,.12*s,-99-9*j),(x+68*s,0,-53),1.19,n=(6,4,3),bevel=0)
                    p.rod(pale,(x-s*.11,.11*s,7),(x+s*52,0,57),1.21,n=(5,4,3),bevel=0)
                if p.near:
                    for i in range(j*3+1):
                        p.slab(pale,(x-46+i*14,0,-20),(2.5,.82,46),0,0)
                    p.slab(pale,(x,0,-116),(151,.95,1.5),0,0)
                    for s in SIGNS:
                        p.slab(pale,(x+74*s,.03,-116),(2,1,14),0,0,roll=34)
            for x in [-105,106]:
                p.skin("Paper.Fuzz",lambda u,v:(x+3*u,0,-154+v*309),12,2,1)
    with p.group((52,6,0),Y,-8):
        p.slab("Timber.Handle",(52,6.4,0),(29,6.4,303),4)
        p.slab("Alloy.Zinc",(52,6,149),(31,7.2,13),3)
        if p.near:
            for i in range(62):
                p.slab(INK,(43,9.6,-143+4.53*i),(11 if i%5==0 else 7,.43,.94),0,0)
            imprint(p,(56,9.63,67),"MM",8,INK,Y,90)

def p_d4989c29(p):  # Improvised growing bed with foil lining, seed potato halves and bent drip tube
    p.hero=(33,32)
    p.focus((-149,177,92),465,24,34)
    rail="Alloy.Zinc"
    p.slab("Rubber.Case",(0,19,0),(1029,38,632),63)
    p.hull(rail,[(29,1034,631,61),(39,1052,655,64),(156,1121,711,71),
                (167,1126,716,72)],steps=(5,2,0))
    p.slab("Earth.Humus",(0,166,0),(1063,25,663),75)
    p.border("Alloy.OldNickel",(0,167,0),1121,709,76,17,Y,n=(11,5,3),steps=(6,3,1))
    if p.hi:
        for s in SIGNS:
            for j in range(9):
                p.b("Metal.Stained",(-437+108*j,93,344*s),(41,127,27),9,axis=Z,
                   roll=3.1*sin(j),steps=(2,0,0))
            p.d(GRIP,(0,187,114*s),12,959,X,n=(14,7,4))
            p.wire("Rubber.Case",round_bends([(-435,188,115*s),(-495,188,115*s),
                  (-505,209,70*s),(-505,210,0)],32,p.q(6,5,1)),11,n=(8,7,3))
        p.d("Paint.Slate",(-505,216,0),36,82,n=(22,9,4))
        p.slab("Paint.Carmine",(-505,254,0),(48,16,108),13,roll=21)
    for j,(x,z,h) in enumerate([(-258,181,193),(13,-181,117),(297,172,92),
                                       (-306,-178,79),(284,-177,62),(8,175,78)]):
        if p.far and j>2:break
        potato=p.s("Skin.Russet",(x,171,z),(71,38,53),n=(14,9,5),m=(8,5,3),warp=.067)
        if p.hi:
            potato.transform(lambda a,b,c:(a,min(b,187+(a-x)*.136),c))
            with p.group((x,187,z),Z,7.7):
                p.slab("Organic.Seed",(x,187,z),(111,6.6,82),41,steps=(4,2,0))
        c=(x,183,z)
        d=(x+26*cos(j),190+h,z-19)
        p.curve("Flora.Stalk",[c,(x+21,220,z),(x-19,181+.88*h,z-27),d],
               (7.41,3.49),n=(8,5,3),k=(15,8,3))
        for s in SIGNS:
            path=[add(d,(.32*s,-3.1-.65*s,.4*s)),add(d,(21*s,31,9)),add(d,(61*s,31,-4)),
                  add(d,(84*s,8+21*sin(j),19))]
            blade_leaf(p,path,47,side=Z,vein=j==0,grids=((8,5),(5,3),(3,2)))
    if p.near:
        for j in range(16):
            x,z=p.rng.uniform(-465,466),p.rng.uniform(-295,294)
            p.s("Earth.Alluvium",(x,178,z),(13+j%6,11,19),n=7,m=4,warp=.041)

def p_8b077aba(p):  # Admiralty anchor with a squared oak stock, forged flukes and a hemp cable
    p.hero=(-19,43)
    p.focus((-411,332,42),933,28,36)
    iron="Alloy.Pitted"
    c=(-419,406,0)
    p.hull("Timber.Salt",[(0,126,129,19,-421,0),(51,132,139,17,-421,0),
            (314,176,168,21,-418,0),(476,176,177,21,-418,0),
            (747,130,126,18,-425,0),(813,119,112,14,-425,0)],steps=(5,2,0))
    long_grain(p.parts[-1],680,342)
    if p.hi:
        for i,y in enumerate((68,272,511,730)):
            w=145 if i in (0,3) else 184
            p.slab("Steel.Cast",(-421,y,0),(w,46,w),12)
            p.screw((-421,y,w/2),16,Z,iron)
    with p.group((0,280,0),Z,-17):
        p.hull(iron,[(-608,87,94,19,0,280),(-358,109,124,18,0,280),
                   (357,86,88,11,0,280),(621,122,109,13,0,280)],X,
                   steps=(5,1,0))
        p.r("Alloy.Blackened",(-635,280,0),112,71,74,Z,n=(41,17,6))
        p.t("Alloy.Pitted",(-746 if p.hi else -723,281,0),118,26 if p.hi else 36,Y,n=(31,14,5),m=(9,5,3))
        for s in SIGNS:
            arm=p.curve(iron,[(576,280,0),(696,279,s*156),(534,275,s*406),
                           (243,320,s*501)],(71,39),n=(16,7,4),k=(19,10,4))
            mottled(arm,lambda x,y,z:.48+.36*sin(z*.019+x*.026),(.59,.46,.29))
            p.hull("Alloy.Foxed",[(124,28,16,5,s*538,341),(332,146,211,23,s*468,314),
                       (401,79,152,21,s*428,302),(477,73,86,12,s*386,291)],
                   X,steps=(4,1,0))
            if p.hi:
                p.d("Alloy.Foxed",(569,282,s*52),34,45,Z,n=(13,7,4))
                p.d(iron,(388,282,48*s),16,14,Z,n=(13,7,4))
        p.d("Steel.Cast",(587,280,0),103,149,Z,n=(34,11,5))
    cable=[(-805,526,71),(-975,460,199),(-1009,206,284),(-776,84,280),
           (-616,15,264),(-395,42,178),(-242,46,261)]
    if p.far:cable[0]=(-794,504,58)
    p.curve("Flora.Bast",cable,28,k=(26,10,3),n=(12,6,3))
    if p.near:
        for a in (0,2.094,4.18):
            points=[]
            for j in range(79):
                seg,t=divmod(j*2/79,1)
                i=int(seg)*3
                o=bezier(*cable[i:i+4],t)
                tang=unit(sub(bezier(*cable[i:i+4],t+.001),bezier(*cable[i:i+4],t-.001)))
                cross_1=unit(cross(tang,Z))
                points.append(add(o,mul(rotate(cross_1,tang,.69*j+a),21.7)))
            p.wire("Cloth.Straw",points,10.2,n=5)

def p_d1b41cd7(p):  # Reed cradle with over-under stakes, a lashed rim and a crumpled linen bundle
    p.hero=(-27,34)
    p.focus((-208,227,61),510,-22,28)
    straw="Flora.Bast"
    def basket(a,r,h):
        return r*sin(a)*1.63,h,r*cos(a)
    def reed(u,v):
        a=TAU*u
        return basket(a,166+79*v**.65+4*cos(7*a+v),14+220*v+6*sin(3*a)*v)
    shell=p.l("Cloth.Straw",O,[(121,0),(163,0),(179,29),(205,87),(234,179),
            (245,227),(243,242),(231,239),(218,173),(189,84),(161,33),(129,21)]
             if p.hi else [(160,0),(243,236),(218,225),(149,26)],n=(42,23,10))
    shell.transform(lambda x,y,z:(1.63*x,y+5*sin(.018*x)*min(1,y/165),z))
    mottled(shell,lambda x,y,z:.91-y/295+.24*sin(.16*x+.041*z),(.38,.3,.2))
    p.wire("Cloth.Khaki",[reed(i/42,1) for i in range(42)] if p.hi else
               [reed(i/10,1) for i in range(10)],14,n=(8,5,3),closed=True)
    if p.hi:
        for j in range(p.q(7,4,2)):
            v=.12+j*.132
            pts=[reed(i/35,v) for i in range(35)]
            p.wire(straw,pts,8.74,n=(6,4,3),closed=True)
        if p.near:
            for i in range(21):
                def upright(u,v):
                    a=TAU*(i/21+.0061*(u-.5)+.0014*sin(7*v+i))
                    r=166+79*v**.65+4*cos(7*a+v)+5.41*cos(23.7*(v-.12)+pi*i)
                    return basket(a,r,14+219*v+6*sin(3*a)*v)
                p.skin("Cloth.Khaki",upright,14,2,6.11,edge=straw)
        for j in SIGNS:
            p.curve("Flora.Bast",[(341*j,226,-131),(473*j,359,-92),
                          (473*j,367,83),(341*j,226,132)],14,k=(21,10,5),n=(9,5,3))
    else:
        for j in SIGNS:
            p.wire(straw,[(339*j,222,-117),(445*j,328,0),(339*j,222,117)],17,n=4)
    p.s("Cloth.Duck",(0,89,0),(302,84,172),n=(19,12,6),m=(8,5,3),warp=.05)
    def drape(u,v):
        x=(u-.5)*513
        z=(v-.5)*298
        y=188-.00072*x*x-.00114*z*z+20*cos(u*17+v*8)+11*cos(v*21-u*6)
        return x,y,z
    quilt=p.skin("Cloth.Kapok",drape,(15,8,4),(20,10,4),23,edge=LINEN)
    if p.hi:
        columns=p.q(19,9,3)
        for i,face in enumerate(quilt.faces[:2*(p.q(15,8,4)-1)*columns]):
            if i//2%columns==columns//4:face.mat="Cloth.Olive"


def p_02f465a7(p):  # Small rock pick, checkered hickory grip, dressed striking face and gypsum in the eye
    p.hero=(37,48)
    p.focus((72,21,-8),133,28,52)
    iron="Alloy.Pitted"
    head=[(-76,2.2,3,1,39,16),(-63,9,7,3,51,16),(-46,13,11,4,66,16),
          (-18,19,17,4,78,16),(-3,27,26,5,80,16),(9,28,28,6,80,16),
          (19,27,25,4,80,16),(31,23,20,5,80,16),(42,26,26,3,80,16),
          (47,27,27,3,80,16),(51,24,24,3,80,16)]
    block=p.hull(iron,head if p.hi else [head[i] for i in (0,2,4,5,9,10)],Z,steps=(6,2,0),
                 bands={0:"Alloy.Tin",1:"Alloy.Tempered",8:"Alloy.File",9:"Alloy.File"})
    mottled(block,lambda x,y,z:.71+.32*cos(z*.25),(.61,.46,.38))
    p.hull("Timber.Handle",[(x,w,h,5,b,15.55) for x,w,h,b in [
           (-133,32,27,5),(-124,30,26,4),(-82,29,26,4),(-26,28,24,1),(12,23,21,0),
           (62,18,15,0),(96,22,17,0)]],X,steps=(6,2,0))
    p.slab("Hide.Charred",(-102,3,5),(41,6,22),10)
    if p.far:p.slab("Timber.Scrape",(79,30,5),(17,4,19),4)
    if p.hi:
        for j in range(9):
            x=-119+j*8
            with p.group((x,15,4),Z,-6):
                p.r("Hide.Black",(x,15,4),17.9,12.7,7.11,X,n=(19,9,4),bevel=0).transform(
                   lambda x,y,z:(x,15.46+(y-15)*.79,z))
        p.d("Metal.Dull",(49,15,0),11.91,25,X,n=(22,12,5))
        p.b("Alloy.Pitted",(80,15,0),(54,17,39),3)
        p.slab("Timber.Scrape",(79,29,5),(17,4,19),5)
        p.slab("Steel.Cast",(79,31.1,5),(3,1.7,17),1)
        p.d("Alloy.File",(80,16,51),12,4,Z,n=(18,7,4))
        if p.near:
            for i in range(11):
                q=block.vertices[p.rng.randrange(222,283)]
                p.s("Stone.Gypsum",q,(1.86,.97,1.28),n=8,m=4)
            for j in range(8):
                p.r("Hide.Lining",(-121+j*8.1,15,4),18,16,1.73,X,n=15,bevel=0).transform(
                      lambda x,y,z:(x,15.45+(y-15)*.805,z))
            p.r("Alloy.Foxed",(-119,29.48,6),4.9,2.7,1.74,n=14)
            p.d(INK,(-119,29.48,6),3,1.42,n=13)

def p_a192ae30(p):  # Quadrant lever with a slotted brass arc and a rubbed palm knob
    p.hero=(27,23)
    p.focus((7,105,19),217,16,21)
    brass="Alloy.Patina"
    p.hull("Timber.Beam",[(0,267,126,26),(9,274,130,23),(16,266,121,24),
        (26,251,113,19),(48,247,111,18),(53,239,108,13)],steps=(6,2,0))
    p.slab("Alloy.Blackened",(0,54,0),(221,12,99),13)
    p.bolts(0,60,0,193,69,5,brass,Y)
    for z in (-26,26):
        p.hull(brass,[(58,169,18,6,0,z),(69,149,17,5,0,z),(91,98,14,5,0,z),
               (116,49,15,5,0,z)],steps=(4,1,0))
        def fan(u,v):
            a=-1.06+2.12*v
            return (sin(a)*(90+19*u),77+cos(a)*(90+19*u),z)
        arc=p.skin(brass,fan,(37,17,6),2,13,edge="Alloy.Foxed")
        for x in SIGNS:
            p.beam(brass,(48*x,62,z),(86*x,131,z),17,14)
        if p.near:
            for i in range(27):
                a=-1+i/13
                p.b(BLACK,(99*sin(a),77+99*cos(a),z+6.6),(1.43,12 if i%5==3 else 7,.92),
                    0,0,roll=-a*180/pi)
    axle=(0,84,0)
    p.d("Alloy.Pitted",axle,18,96,Z,n=(26,13,5))
    if p.hi:
        for s in SIGNS:
            p.d("Alloy.OldNickel",(0,84,s*41),24,17,Z,n=(23,10,4))
            p.d(brass,(0,84,51*s),12,11,Z,n=6)
        p.screw((0,84,56.5),7,Z)
        p.b("Alloy.Gilt",(0,33,56),(128,27,3),4)
        imprint(p,(0,34,57.51),"YEAR",16,"Alloy.Blackened",Z,0)
    with p.group(axle,Z,-27):
        p.l("Alloy.Trumpet",axle,[(17,-6),(17,24),(14,31),(8.8,122),(14,132),(14,149)],
             n=(29,14,6))
        p.d("Alloy.Blackened",(0,175,0),5.77,76,Z,n=(16,7,4))
        p.s("Hide.Oxblood",(0,244,0),(30,32,28),n=(29,13,6),m=(16,8,3),foot=.16)
        if p.hi:
            p.t(brass,(0,219,0),19,4.51,n=(26,13,5),m=(8,4,3))
            p.d("Alloy.Leaf",(0,273,0),14,5,n=(22,10,5))
            p.b("Paint.Cream",(0,176,37),(5,16,3),1)
            if p.near:
                for j in range(5):
                    p.d("Alloy.Foxed",(0,135+j*6,0),13.7-j*.33,1.67,n=15,bevel=0)



def p_a06d6c4e(p):  # Bare village goal with a slack, partly unlaced net
    p.hero=(26,16)
    p.focus((2280,1770,-260),2480,39,19)
    post="Paint.Fog"
    cord="Cloth.Kapok"
    for s in SIGNS:
        x=2840*s
        p.d("Stone.Waterline",(x,57,0),201,114,n=(25,11,5))
        leg=p.d(post,(x,1100,0),78,2198,n=(22,12,5))
        mottled(leg,lambda x,y,z:.13+.74*max(0,1-y/560),(.41,.28,.18))
        p.rod("Alloy.Pipe",(x,76,0),(x,76,-1742),55,n=(13,7,4))
        p.wire("Alloy.Pipe",round_bends([(x,2071,0),(x,1904,-633),(x,67,-1711)],
                 134,p.q(4,1,1)),49,n=(13,7,4))
        if p.hi:
            p.d("Alloy.Zinc",(x,2095,0),87,137,n=(20,12,5))
            p.d("Oxide.Crust",(x,210,0),84,166,n=(18,9,4))
            p.d("Alloy.Pitted",(x,2063,78),34,49,Z,n=(12,6,4))
            p.screw((x,2067,104),27,Z)
            for j in range(8):
                k=(j+1)/9
                p.rod(cord,(x,k*2040,0),(x,k*1851+63,-1708+1086*k),9,n=(5,3,3),bevel=0)
    p.d(post,(0,2188,0),87,5820,X,n=(22,12,5))
    p.d("Alloy.Zinc",(0,66,-1707),58,5760,X,n=(13,7,4))
    def knot(u,v):
        drop=sin(pi*u)
        z=-1701+1071*v-196*drop*sin(v*pi)
        y=65+1831*v-156*drop*sin(v*pi)-95*drop*v
        return (5680*u-2840,y,z)
    if p.hi:
        m=p.q(24,13,5)
        for j in range(11):
            v=j/10
            p.wire(cord,[knot(i/m,v) for i in range(m+1)],9,n=(5,3,3))
        for j in range(1,m):
            u=j/m
            start=3 if .23<u<.32 else 0
            pts=[knot(u,i/10) for i in range(start,11)]+[(5680*u-2840,2184,0)]
            p.wire(cord,pts,9.51,n=(5,3,3))
        if p.near:
            for j in range(3):
                a=knot((6+j)/24,.30)
                p.curve("Cloth.Duck",[a,add(a,(9,-201,77)),add(a,(17,-311,-86)),
                       add(a,(-50,-460+81*j,-127))],9,n=5,k=11)
            ribbon(p,[(2841,2098,69),(2820,2036,133),(2754,1871,144),
                   (2766,1731,81)],73,11,"Cloth.Wine",side=X,twist=1.04)

def p_9b5c353c(p):  # Coffee beans in a slumped jute sample sack with a turned cuff and two torn stitches
    p.hero=(29,35)
    p.focus((11,223,44),203,17,53)
    burlap="Cloth.Warp"
    brown="Timber.Fingerboard"
    outer=[(63,0),(85,0),(95,4),(107,16),(114,43),(112,83),(108,142),
        (101,173),(98,195),(105,190),(111,192),(112,209),(106,231),(96,241),
        (86,236),(85,222),(88,182),(81,164)]
    if p.far:outer=[(71,0),(106,9),(110,68),(98,186),(112,211),(101,235),(86,226),(87,181)]
    item=p.l(burlap,O,outer,n=(49,25,11),bands={1:"Cloth.Duck",9:"Flora.Bast",
              10:"Cloth.Jute",11:"Cloth.Jute",12:"Cloth.Jute",14:"Cloth.Duck"})
    def warp(x,y,z):
        a=atan2(x,z)
        v=y/235
        r=1+(.047*cos(a*7+.039*y)+.046*sin(a*4+y*.016)+.024*sin(12*a))*(.27+.73*min(1,abs(y-105)/92))
        return x*r+15*v,y+v*v*(9*cos(3*a)+3.8*sin(7*a)),z*r*.82+6*sin(.029*y)
    star_caps(item).transform(warp)
    mottled(item,lambda x,y,z:.63*max(0,1-y/124)+.17*sin(.08*x+.03*y),(.33,.28,.22))
    p.s("Organic.Roast",(14,190,0),(78,42,60),n=(30,15,6),m=(12,6,3),foot=.21,warp=.036)
    if p.hi:
        p.t("Flora.Bast",(0,198,0),110,3.74,n=(44,21,6),m=(7,4,3)).transform(warp)
        with surface_print(p,item,0):
            imprint(p,(4,123,.43),"CAFE",31,"Paper.Carbon",Z,0,.14)
            imprint(p,(4,82,.19),"LOT 6",14,INK,Z,0,.16)
            for y in (61,152):
                p.skin("Paper.Ruby",lambda u,v:(143*u-65,y+4*v,0),2,(25,10,3),2.6)
        for j in range(p.q(59,14,2)):
            a=j*2.399
            r=66*((j+.37)/p.q(59,14,2))**.5
            x,z=14+r*cos(a),r*.83*sin(a)
            c=(x,189+42*(1-(r/79)**2)**.5,z)
            with p.group(c,Y,(j*57)%181):
                p.s("Timber.Husk" if j%4 else brown,c,(9.61,4.9,6.11),
                   n=(8,6,4),m=(4,3,3),foot=.25,warp=.02)
                if p.near and j%3:
                    p.wire("Timber.Incision",[(x-7,c[1]+2.74,z-.47),(x,c[1]+4.6,z+.61),
                           (x+7,c[1]+2.74,z-.31)],.87,n=4)
        if p.near:
            with surface_print(p,item,0):
                for j in range(13):
                    h=32+11*j
                    p.wire("Wax.Thread",[(67,h,0),(74,h+5.2,0)],1.76,n=6)
    if p.far:
        for part in p.parts:part.transform(lambda x,y,z:(x*1.097,y*1.031,z*1.08))
