"""Objects left in kitchens, at counters and on desks during investigations."""
from tailoring import *



def p_f1052444(p):  # Open pocketknife with stained horn scales, scalloped shoulders and a worn release stud
    p.hero=(24,52)
    p.focus((-29,11,0),137,-23,58)
    spine="Alloy.OldNickel"
    horn="Timber.Husk"
    c=(-51,8.71,0)
    plate=[(-62,-6),(-58,-11),(-41,-12),(-17,-9),(6,-9),(33,-11),
         (50,-13),(62,-8),(64,2),(60,9),(49,12),(28,11),(6,9),(-12,10),(-32,14),(-56,13),(-62,8)]
    cutout(p,plate,spine,0,8.3,.021,axis=Y,c=c,steps=(5,3,1))
    grip=[(-42,-8),(-21,-6),(12,-6),(39,-9),(43,-6),(43,7),
          (26,8),(3,6),(-22,8),(-41,9),(-44,4)]
    for s in SIGNS:
        side=cutout(p,grip,horn,s*5.79,4.18,.057,(6,3,1),Y,c,"Timber.Salt")
        long_grain(side,75)
        for x in (-103,2):
            p.slab(spine,(x,8.7+s*5.6,0),(18,5.18,21),5.31)
        if p.hi:
            for x in (-102,-81,-29,1):
                p.d("Alloy.File",(x,8.7+s*7.87,0),2.27,1.63,n=(15,8,3))
    blade(p,1,9,.35,[(0,6,2.6,0),(7,10.2,2.6,0),(27,10.6,2.55,.11),(76,8.6,2.22,-1.37),
        (99,5,1.54,-2.42),(115,.45,.33,-1.64)],"Metal.Dull","Alloy.Bare")
    if p.hi:
        p.hull("Alloy.Pitted",[(-12,31,12,4,0,9),(-7,34,10,4,0,9),
                  (-3,41,7,3,0,9),(2,37,6,2,0,9)],X)
        for s in SIGNS:
            p.s("Alloy.File",(-4,9,17*s),(5.43,4.32,5.4),n=(17,8,4),m=(9,5,3))
        p.d("Alloy.Blackened",(-20,16.51,0),5.24,2.58,n=(24,12,5))
        p.d("Alloy.Tin",(-20,18.14,0),4.27,1.84,n=(21,10,4))
        p.b("Steel.Cast",(-67,17,0),(12,4,1.3),1.41,axis=Y)
        p.screw((1,17.27,0),2.81,Y,"Alloy.Zinc")
        rubs(p,(-51,16.576,3),(14,2.53),"Timber.Scrape",Y,-19,6)
        if p.near:
            p.t("Oxide.Crust",(-19.8,17.9,0),4.65,.32,n=24,m=5)
            for j in range(9):
                p.slab("Metal.Stained",(-73+1.42*j,17.78,0),(.58,.7,3.99),.13,steps=(1,0,0))
    else:
        p.d(spine,(-19,16.38,0),5,6.1,n=5)
        p.b("Alloy.Pitted",(-5,9,0),(10,9,43),2)

def p_eae590e6(p):  # Half-poured diner coffee carafe with a pinched spout and a stained fill line
    p.hero=(34,21)
    p.focus((-28,143,17),211,-33,32)
    glass="Crystal.Optical"
    rim="Resin.Polish"
    pot=p.vessel(glass,O,[(53,0),(68,2.5),(77,5),(88,14),(94,34),(96,69),
          (92,89),(81,106),(60,122),(49,138),(48,154),(53,168),(60,176)] if p.hi else
          [(66,0),(96,42),(91,91),(50,133),(60,175)],3.83,n=(54,23,9))
    def spout(x,y,z):
        u=max(0,min(1,(y-148)/28))*max(0,-x/60)**7
        return (x-29*u,y+9*u,z*(1-.28*u))
    pot.transform(spout)
    p.l("Liquid.Malt",O,[(62,3),(74,8),(89,30),(93,63),(89,84),(76,85),(64,84)] if p.hi
         else [(65,1),(92,32),(89,84)],n=(40,20,8))
    p.r(rim,(0,148,0),56,46,29,n=(48,23,8))
    p.curve(rim,[(47,152,0),(116,166,0),(161,155,0),(153,118,0),
           (147,91,0),(138,48,0),(115,34,0)],(18.41,14.79),
           n=(17,10,5),k=(20,10,4))
    if p.hi:
        p.t("Alloy.OldNickel",(0,137,0),54,5.44,n=(47,19,4),m=(7,4,3))
        p.t("Skin.Caramel",(0,83,0),88.44,2.34,n=(41,17,5),m=(6,4,3))
        p.b("Rubber.Soot",(62,147,0),(37,35,45),8)
        p.b("Metal.Grey",(58,146,22),(25,19,4),4)
        p.screw((58,146,24),5.6)
        p.screw((54,146,-22),5.6,BACK)
        if p.near:
            with surface_print(p,pot,0):
                for j in range(5):
                    p.b("Paper.Return",(-14,41+15*j,.03),(19 if j%2==0 else 11,2.2,1),.4,steps=(1,0,0))
                    if j%2==0:imprint(p,(9,41+j*15,.04),str(j+4),9.5,"Paper.Cut",Z,0,.151)
            rubs(p,(55,153,24.01),(13,2),"Alloy.Zinc",Z,12,5)

def p_65996132(p):  # Gathered white linen sack, knotted twice, a bulge pressing the bottom seam
    p.hero=(28,19)
    p.focus((17,646,59),546,-24,27)
    cloth="Cloth.Sacking"
    rope="Cloth.Strap"
    profile=[(0,0,0,181,128),(9,-10,4,236,151),(76,-18,13,272,202),
            (191,11,17,264,195),(302,33,0,208,178),(402,-16,4,171,151),
            (486,12,9,166,130),(583,17,3,124,109),(652,47,0,48,44),
            (689,58,0,31,27),(730,63,-7,57,48),(811,91,-4,132,88)]
    sack=garment(p,cloth,profile if p.hi else profile[::2]+[profile[-1]],
                n=(44,23,10),steps=(5,2,1),fold=.093,phase=.19,base=True)
    if p.far:
        sack.transform(lambda x,y,z:(x*1.105,0 if y<28 else y,z))
        x,_,z=sack.vertices[-2]
        sack.vertices[-2]=(x,0,z)
    mottled(sack,lambda x,y,z:.61*max(0,1-abs(y-57)/170)+.36*(.5+.5*sin(y*.029+x*.02)),
                (.32,.24,.16))
    if p.hi:
        p.wire("Cloth.Khaki",[sack.vertices[i] for i in range(-p.q(44,23,10)-2,-2)],5.14,
              n=(7,4,3),closed=True)
        n=p.q(44,23,10)
        path=sack.vertices[2*n+round(.775*n):len(sack.vertices)-n*3:n]
        p.wire("Cloth.Duck",[q for q in path if q[1]>30],3.61,n=(6,4,3))
    for i in range(p.q(4,3,1)):
        p.t(rope,(48+2*i,651+12*i,0),46-2.54*i,9.42,n=(25,14,6),m=(7,5,3))
    p.curve(rope,[(44,662,35),(65,715,59),(135,701,52),(141,655,51),
            (146,606,50),(108,566,122),(113,490,154)],8.6,n=(9,6,3),k=(23,9,3))
    if p.near:
        p.t("Cloth.Jute",(48,665,45),23,11,Z,n=22,m=8)
        p.curve(rope,[(32,667,48),(5,681,151),(54,562,173),(22,529,172)],
                7.81,n=9,k=26)

def p_e2760d17(p):  # Wobbly basement chair with missing finish at the feet and a rope caught on one stile
    p.hero=(29,20)
    p.focus((4,508,-22),810,-24,24)
    oak="Timber.Plank"
    legs="Timber.Handle"
    raw="Timber.Scrape"
    cord="Cloth.Jute"
    for s in SIGNS:
        for t in SIGNS:
            q=[(0,32,33,6,s*207,t*192),(7,38,37,5,s*207,t*192),
                    (44,38,38,6,s*205,t*191),(319,46,46,6,s*188,t*177),
                    (439,49,47,6,s*181,t*174)]
            if t<0:q+=[(661,46,38,5,s*178,-209),(924,44,41,6,s*183,-252),
                       (931,41,36,5,s*183,-251)]
            post=p.hull(legs,q if p.hi else q[::len(q)-1],steps=(4,2,0),bands={0:raw,1:raw})
            long_grain(post,601)
            mottled(post,lambda x,y,z:max(0,1-y/305),(.29,.22,.17))
        p.b(legs,(0,396,174*s),(357,76,28),6)
        p.b(legs,(178*s,398,0),(364,69,26),5,axis=X)
        p.rod(legs,(s*204,156,-188),(s*204,156,189),13,n=(16,7,4))
        p.rod(legs,(-193,188,s*184),(193,188,s*185),15,n=(16,7,4))
        p.screw((s*188,396,199),8.6,Z,"Alloy.Pitted")
    for i in range(4 if p.hi else 1):
        top=p.slab(oak,(0,446,(i-1.5)*97 if p.hi else 0),(438,34,95 if p.hi else 389),
                   12,steps=(4,2,0))
        mottled(top,lambda x,y,z:.31+.29*cos(x*.021-z*.03),(.56,.42,.33))
    for i in range(3):
        with p.group((0,764,-221),X,-9):
            p.b(oak,(0,660+i*94,-221),(366,78,25),8)
            if p.hi:
                for s in SIGNS:
                    p.d("Timber.Nut",(168*s,660+i*94,-208),7,7,Z,n=(11,7,3))
        with p.group((0,461,0),Y,7):
            if p.hi:
                p.wire(cord,ellipse((157,563+i*13,-168),(67,51),p.q(32,14,4),Y),
                       7.3,n=(8,5,3),closed=True)
    p.curve(cord,[(181,588,-197),(119,571,-157),(216,452,-162),(113,469,-94),
            (32,468,-45),(48,468,120),(194,468,199)],
            7.33,n=(9,6,3),k=(29,14,4))
    if p.near:
        chafe(p,(13,463.01,148),(112,24),Y,raw,-8)
        chafe(p,(-111,463.02,29),(87,21),Y,raw,39)
        for s in SIGNS:
            p.d("Timber.Nut",(s*187,442,179),6.4,42,n=10)
            rubs(p,(s*186,398,198.01),(31,6),"Timber.Scrape",Z,12,5)
        p.t("Cloth.Khaki",(176,575,-157),21,8,Z,n=24,m=8)


def p_7f3ade04(p):  # Press flash with a spun aluminium bowl, spent flashbulb and a curled sync lead
    p.hero=(31,21)
    p.focus((0,261,19),204,-26,18)
    base="Resin.Moulded"
    silver="Alloy.OldNickel"
    grip="Rubber.Pebble"
    p.l(silver,O,[(18,0),(24,0),(26,3),(26,12),(23,17),(22,146),(28,153),(28,175),
                (21,183),(19,247)] if p.hi else [(24,0),(23,168),(20,239)],n=(34,16,6))
    p.d(grip,(0,81,0),24,123,n=(32,15,6))
    p.b("Resin.Polish",(0,241,-7),(68,92,59),18)
    reflector=p.l("Alloy.File",(0,249,0),[(19,18),(43,27),(59,36),(74,51),(89,74),
           (91,77),(90,80),(86,81),(83,76),(70,55),(57,41),(38,32),(21,27)]
          if p.hi else [(29,16),(89,75),(88,81),(41,36)],Z,n=(57,28,11),
          bands={j:"Glass.Silvered" for j in range(7,12)})
    mottled(reflector,lambda x,y,z:.4+.23*sin(.12*x+.07*y),(.53,.46,.42))
    p.d(base,(0,249,35),18,26,Z,n=(21,12,5))
    p.s("Glass.Opal",(0,249,65),(17,17,25),n=(27,13,5),m=(14,8,3))
    if p.hi:
        p.t("Alloy.Pitted",(0,249,79),89,2.26,Z,n=(51,21,5),m=(6,4,3))
        for j in range(4):
            p.d("Metal.Stained",(0,249,38+j*3),18,1.6,Z,n=(19,9,4),bevel=0)
        p.b("Alloy.Blackened",(0,214,0),(64,24,37),6,axis=X)
        p.d(silver,(0,239,-39),24,10,Z,n=(27,13,4))
        p.d(INK,(0,239,-45),19,4,Z,n=(21,9,4))
        p.ticks((0,239,-47),18,24,340,"Paper.Tide",BACK,.22,.044)
        p.d("Enamel.Vermilion",(0,168,27),10,8,Z,n=(21,11,4))
        p.d("Metal.Grey",(0,192,0),23,21,n=(21,9,4))
        p.d("Metal.Stained",(0,8,0),27,4,n=(21,9,4))
        p.d("Alloy.Tin",(-24,32,0),7,20,X,n=(13,7,4))
        if p.near:
            for i in range(11):
                p.d("Rubber.Fretted",(0,39+8.1*i,0),25,3.22,n=19,bevel=.58)
            for s in SIGNS:
                p.screw((s*23,214,-36),4.6,BACK)
            p.b("Resin.Polish",(0,239,-47),(3.31,31,3),1,roll=-36)
    p.curve("Rubber.Soot",[(-19,28,0),(-83,18,11),(-116,94,-41),(-70,143,-24),
           (-54,161,-17),(-6,139,-34),(-13,108,-51)],3.63,n=(8,5,3),k=(21,11,4))
    p.d("Rubber.Case",(-13,105,-52),7.24,28,n=(14,7,4))
    p.d("Alloy.Tin",(-13,88,-52),3.51,15,n=(16,8,4))


def p_55615f0f(p):  # Teller's wicket with a bank of bars, brass-lined document hatch and a numbered transom
    p.hero=(24,16)
    p.focus((17,392,0),782,-28,23)
    rail="Paint.Forest"
    trim="Alloy.OldNickel"
    p.slab("Timber.Oiled",(0,31,23),(997,62,409),21)
    p.slab("Timber.Walnut",(0,70,32),(1032,37,422),16)
    p.slab("Metal.Grey",(0,93,97),(429,12,249),36)
    p.slab("Alloy.File",(0,99,104),(372,7,208),24)
    for s in SIGNS:
        p.b(rail,(s*456,623,0),(61,1091,68),9)
        if p.hi:
            for y in [142,1123]:
                p.b("Alloy.Boiler",(s*456,y,0),(85,106,94),13)
                p.screw((s*456,y,47),12)
    p.b(rail,(0,1176,0),(995,89,68),9)
    p.b("Metal.Stained",(0,1138,0),(918,29,73),3)
    for j in range(-6,7):
        y=91 if abs(j)>2 else 431
        p.rod("Alloy.Blackened",(j*66,y-6,0),(j*66,1133,0),13.73,n=(17,9,3),bevel=0)
        if p.hi:
            p.d("Alloy.Patina",(j*66,y+11,0),21,29,n=(11,6,3),bevel=0)
            p.d(trim,(j*66,846,0),18,42,n=(11,6,3),bevel=0)
    p.b(rail,(0,433,0),(906,41,47),6)
    p.b(rail,(0,856,0),(903,33,39),6)
    p.b("Alloy.Foxed",(0,1151,34),(171,137,17),15)
    if p.hi:
        p.b(INK,(0,1149,43),(151,121,7),11)
        imprint(p,(0,1148,46.54),"05",79,"Paper.Tide",Z,0)
        p.bolts(0,1149,46.7,127,89,7)
        path=[(-195,91,0),(-196,317,0),(-185,370,0),(-123,420,0),
                (0,431,0),(123,420,0),(185,370,0),(196,317,0),(195,91,0)]
        p.wire(trim,round_bends(path,42,p.q(6,5,1)),17,n=(9,5,3))
        p.slab("Paper.Return",(-12,103,126),(164,4,94),4,roll=8)
        p.slab("Paper.Tide",(0,108,129),(161,7,89),4,roll=-8)
        if p.near:
            imprint(p,(8,111.71,125),"027",28,INK,Y,172)
            chafe(p,(-310,88.53,122),(90,38),Y,"Timber.Scrape",5)
            chafe(p,(334,88.51,145),(112,19),Y,"Timber.Ash",12)
            for s in SIGNS:
                for j in range(6):
                    p.b("Alloy.Pitted",(s*(95+j*60),432,23),
                        (13,19,7),5,steps=(2,0,0))

def p_bcdd5c16(p):  # Creased eclipse viewer with two punched windows, charcoal foil, folds and a solar diagram
    p.hero=(30,28)
    p.focus((23,21,30),119,-26,31)
    card="Paper.Saffron"
    c=44
    def frame_fn(u,v):
        a=2*u-1
        x=78*a
        y=43*v+12.9*(.5+.5*cos(min(pi,abs(a)*5.66*pi)))*(1-v)**2.3
        z=c-6*a*a+2.4*cos(v*pi)*a
        return (x,y,z)
    rows,cols=p.q(23,11,5),p.q(45,21,11)
    holes=[(5,17,5,17),(27,39,5,17)] if p.near else (
          [(2,8,2,8),(12,18,2,8)] if p.mid else [(1,4,1,3),(6,9,1,3)])
    paper=pierced(p,card,frame_fn,rows,cols,holes,1.19,edge="Paper.Cut")
    paper.transform(lambda x,y,z:(x,max(0,y) if y>.08 else 0,z))
    for s in SIGNS:
        film=p.d("Glass.Tinted",(s*38,21.5,43.21),23.41,1.18,Z,n=(37,18,7))
        film.transform(lambda x,y,z:(x,21.5+(y-21.5)*.664,z-6*(x/78)**2+1.9*s*(.5-y/43)))
        p.skin("Paper.Ruby",lambda u,v:(s*(77-18*u-8*u*u),3+36*v-1.51*u,
               38-129*u+3*s*(.5-v)),(6,4,2),(24,9,3),1.63,edge="Paper.Fuzz")
        if p.hi:
            with surface_print(p,paper,0):
                for j in range(3):
                    p.b("Paint.Claret",(s*69,15+j*6,.015),(5.8,1,.27),.24,roll=18)
    if p.hi:
        with surface_print(p,paper,0):
            p.t(INK,(0,31,.03),6.47,.49,Z,n=(31,13,4),m=(6,4,3))
            p.d("Enamel.Carbon",(1,31,.08),5.82,.36,Z,n=(26,13,5))
            p.ticks((0,31,.04),9.51,16,360,INK,Z,.19,.077)
            rubs(p,(-48,40,.01),(11,1.71),"Paper.Cut",Z,-8,5)


def p_b6bd6df4(p):  # Low leather loafer with a metal glint behind the heel, worn welt and sagging penny strap
    p.hero=(32,28)
    p.focus((86,44,11),233,34,26)
    sole="Hide.Porter"
    shoe="Hide.Black"
    rim="Hide.Lining"
    n=p.q(54,27,12)
    def row(y,left,right,r,arch=0,wrinkle=0):
        def profile(a):
            u,v=cos(a),sin(a)
            x=(right+left)*.5+(right-left)*u*.5
            curve=(1+.47*u*u-.35*max(0,1-abs(x-47)/71)-.07*u)
            z=r*v*curve+wrinkle*sin(6*a+1.1)*v
            lift=arch*max(0,min(1,(x+18)/66))+max(0,-x-100)**2*.0053
            return (x,y+lift,z+3.1*sin(2*a))
        return [profile(i*TAU/n) for i in range(n)]
    tread=[row(0,-144,136,54,15),row(3,-146,139,56,15),row(12,-147,138,56,15),row(14,-144,136,54,15)]
    outsole=p.loft(sole,tread if p.hi else [tread[0],row(10,-147,139,59,15),tread[-1]],bands={1:"Hide.Nap",2:BOOT})
    star_caps(outsole)
    heel=p.hull("Rubber.Soot",[(0,79,71,21,88,0),(5,81,73,23,88,0),
        (12,89,79,22,87,0),(22,86,82,21,86,0)],steps=(6,2,0),bands={2:"Timber.Salt"})
    long_grain(heel,126)
    levels=[row(12,-141,135,53,15),row(24,-142,135,52,14),row(34,-139,134,50,14,1.24),
          row(42,-132,134,49,13,2.7),row(47,-116,133,48,14,1.22),
          row(53,-82,132,47,15,1.11),row(64,-58,132,43,15,1.84),row(72,-46,130,41,14),
          row(77,-36,130,40,12,1.12),row(83,9,129,39,11),row(84,14,123,32,11),
          row(63,21,116,31,8),row(35,18,111,30,4)]
    if p.far:levels=[levels[i] for i in (0,3,5,7,9)]
    leather=p.loft(shoe,levels,crease=64,bands={8:"Hide.Charred",9:rim,10:rim,11:BOOT})
    star_caps(leather)
    mottled(leather,lambda x,y,z:max(0,min(1,(-93-x)/51))*(.62+.27*sin(z*.21+y*.12)),
                 (2.73,2.08,1.64))
    blade(p,118,15,0,[(0,22,4,0),(21,22,4.3,0),(56,16,3,-2.41),(94,.52,.48,-4.6)],
           "Alloy.Tempered","Alloy.File")
    if p.hi:
        p.wire("Hide.Nap",tread[2],1.78,n=(7,4,3),closed=True)
        p.wire(rim,levels[9],2.42,n=(7,4,3),closed=True)
        p.wire("Hide.Charred",levels[4],1.45,n=(6,4,3),closed=True)
        p.d("Metal.Stained",(117,16,0),6,65,Z,n=(16,8,4))
        with top_print(p,leather):
            p.skin(sole,lambda u,v:(-36+19*(v-.5)+7*cos(pi*(u-.5)),.48,73*(u-.5)),
                 (9,5,2),(23,11,3),3.54,edge="Hide.Nap")
            for s in SIGNS:
                binding(p,lambda u:(-36+7.61*s+7*cos(pi*(u-.5)),2.2,70*(u-.5)),
                        "Wax.Thread",.56,13)
        if p.near:
            for j in range(0,n,1):
                a,b=tread[3][j],tread[3][(j+1)%n]
                p.rod("Wax.Thread",mix(a,b,.13),mix(a,b,.81),.69,n=5,bevel=0)
            with top_print(p,leather):
                rubs(p,(-86,.009,12),(12,4),"Hide.Nap",Y,13,4)
            p.d("Alloy.Pitted",(115,16,32.81),4,5,Z,n=13)

def p_c63e9d3f(p):  # Salt-stained clipboard with an annotated street plan, an elastic and a pencil stub
    p.hero=(19,59)
    p.focus((14,11,-19),236,-20,58)
    board="Timber.Ply"
    copper="Alloy.Foxed"
    p.slab(board,O,(242,9,333),13,steps=(7,3,0))
    p.slab("Paper.Tide",(-2,7,3),(215,6,297),3,roll=2)
    p.slab("Paper.Return",(5,11,4),(212,3,288),2,roll=-1.6)
    p.slab(copper,(0,16,-134),(124,15,42),7)
    p.d("Alloy.OldNickel",(0,23,-137),8.6,117,X,n=(25,13,5))
    p.slab("Alloy.Zinc",(0,22,-117),(112,6,16),3)
    p.rod("Paint.Ochre",(94,16,-57),(95,16,103),4.61,n=(6,6,4))
    if p.hi:
        p.border("Alloy.File",(0,24,-149),62,34,9,3.9,Y,n=(8,5,3))
        for s in SIGNS:
            p.screw((s*45,25.04,-117),5.13,Y)
            p.rod("Rubber.Fretted",(s*49,13,-112),(s*41,16,-123),5.71,n=(13,6,4))
        p.d("Hide.Pullup",(95,17,101),4.93,13,Z,n=(12,7,4))
        p.l("Timber.Birch",(94,16,-54),[(.5,-18),(1,-15),(4.51,-3),(4.31,0)],
               Z,n=(11,6,4),bands={0:"Timber.Ebony"})
        p.slab("Cloth.Night",(0,14,82),(239,3.55,14),3,roll=2.37)
        p.slab("Cloth.Night",(0,-4,82),(241,3.27,14),3,roll=2.37)
        for s in SIGNS:
            p.b("Cloth.Night",(120*s,4.7,82-4.9*s),(16,20,5),2,axis=X)
        if p.near:
            for i in range(7):
                p.slab("Paper.Kraft",(-4,12.55,-33+17*i),(161,.45,1.19),0,roll=-9)
                p.slab("Paper.Kraft",(-68+18.6*i,12.57,12),(1.46,.42,114),0,roll=-9)
            for j,(x,z) in enumerate([(-44,29),(23,5),(53,-29)]):
                p.t("Paint.Garnet",(x,12.78,z),13.92,1.02,n=24,m=5)
                imprint(p,(x,12.86,z),str(j+1),12,INK)
            p.wire("Paint.Garnet",[(-31,12.83,27),(-14,12.83,28),(13,12.83,11)],1,n=6)
            p.wire("Paint.Garnet",[(32,12.84,-1),(44,12.84,-4),(49,12.84,-16)],1,n=6)
            imprint(p,(-18,12.61,-83),"BEACH",17,INK,Y,176)
            for i in range(3):p.slab("Pigment.Dry",(-28,12.67,103+11*i),(116-8*i,.71,1.6),.5,roll=-2)
            chafe(p,(-111,4.56,41),(43,8),Y,"Timber.Scrape",87)


def p_7e47b232(p):  # Coin-vend newspaper box, folded front page behind a sprung window
    p.hero=(33,19)
    p.focus((39,779,183),741,-32,29)
    steel="Paint.Midnight"
    rail="Metal.Grey"
    base=p.b(steel,(0,249,0),(371,473,321),17)
    p.slab("Alloy.Boiler",(0,19,0),(461,38,379),14)
    p.b("Paint.Asphalt",(0,454,0),(399,69,364),13)
    cabinet=p.b(steel,(0,768,0),(531,615,444),27,steps=(7,3,0))
    p.slab("Paint.Navy",(0,1079,0),(552,43,471),21)
    mottled(base,lambda x,y,z:.92*max(0,1-abs(y-21)/231),(.56,.31,.12))
    mottled(cabinet,lambda x,y,z:.61+.24*cos(.009*x+.014*y),(1.23,1.13,1.06))
    p.b(rail,(0,711,226),(463,457,24),12)
    p.b("Paper.Tide",(0,711,241),(389,392,13),5)
    if p.hi:
        cover=p.b("Paper.Aged",(0,697,257.75),(374,333,1.24),4)
        f=cover.faces[-1]
        f.mat="Paper.Press"
        f.uv=tuple((.5+x/376,.5-(y-697)/337) for i in f.ids for x,y,_ in [cover.vertices[i]])
        p.b("Crystal.Optical",(0,709,253),(412,408,9),7)
        p.b("Paper.Tide",(0,874,257.55),(374,36,2),3)
        imprint(p,(0,875,258.76),"DAILY",24,INK,Z,0)
        p.b("Metal.Stained",(0,529,258),(389,8,6),2)
        p.border("Alloy.Blackened",(0,709,253),427,421,14,12,n=(9,5,3))
        p.d("Alloy.OldNickel",(0,496,250),15,418,X,n=(22,11,4))
        p.b("Metal.Stained",(154,990,227),(123,106,22),12)
        p.b(INK,(147,1012,238),(73,9,4),3)
        p.d("Alloy.File",(163,967,238),22,15,Z,n=(19,11,4))
        p.b(BLACK,(163,967,246),(6,31,4),1)
        p.b("Paper.Ruby",(-84,997,223),(254,97,9),4)
        imprint(p,(-84,998,227.61),"NEWS",53,"Paper.Return",Z,0)
        p.wire("Alloy.Foxed",round_bends([(-122,918,232),(-122,918,298),
                  (89,918,298),(89,918,232)],23,5),13.64,n=(9,5,3))
        p.b("Metal.Stained",(0,766,-221),(392,445,23),11)
        grille(p,(0,888,-233),293,64,5,"Alloy.Blackened",BACK)
        if p.near:
            p.bolts(0,709,238,443,418,8)
            rubs(p,(41,1079,235.5),(106,11),"Alloy.Bare",Z,3,7)
            chafe(p,(-129,157,160.53),(101,22),Z,"Oxide.Wash",31)
            chafe(p,(232,814,221.99),(115,23),Z,"Alloy.Tin",81)
    else:p.b(rail,(0,919,264),(221,39,101),6)

def p_e74c67cf(p):  # Round casino strong-room door with a raised spider wheel and a worn steel threshold
    p.hero=(32,15)
    p.focus((111,1125,177),1542,-24,23)
    metal="Metal.Stained"
    bevel="Alloy.OldNickel"
    wheel="Metal.Grey"
    slab=p.b("Paint.Asphalt",(0,1130,-149),(2250,2260,384),114,steps=(6,3,0))
    long_grain(slab,1921,2161)
    p.b("Alloy.Boiler",(0,1120,-339),(1716,1930,41),55)
    if p.hi:
        p.bolts(0,1120,-359.6,1592,1803,29,"Alloy.File",BACK)
        for y in (439,1794):
            p.b("Metal.Grey",(0,y,-359),(1644,91,32),18,steps=(2,1,0))
        p.d("Alloy.Blackened",(0,1120,-365),429,49,Z,n=(27,13,5))
        p.d("Alloy.File",(0,1120,-393),197,21,Z,n=(19,8,4))
    else:p.b("Metal.Grey",(0,1120,-380),(718,746,66),41)
    p.b("Alloy.Boiler",(0,1110,34),(2120,2140,114),78)
    p.d("Alloy.Blackened",(0,1130,95),993,177,Z,n=(47,22,10))
    face=p.l(metal,(0,1130,153),[(817,-29),(947,-24),(967,0),(965,58),(929,72),
             (876,72),(851,54),(822,45),(760,46)] if p.hi else [(928,-45),(944,66)],
             Z,n=(54,25,10),bands={2:bevel,4:"Alloy.File",6:"Alloy.Pitted"})
    mottled(face,lambda x,y,z:.37+.36*sin(.006*x+.002*y),(.59,.59,.54))
    p.d(wheel,(0,1130,242),259,103,Z,n=(35,15,6))
    p.d(bevel,(0,1130,329),128,185,Z,n=(30,14,6))
    p.t("Alloy.File",(0,1130,412),397,38.2,Z,n=(53,23,10),m=(10,6,4))
    count=p.q(6,6,4)
    for i in range(count):
        with p.group((0,1130,0),Z,360*i/count+10):
            p.rod(wheel,(0,1224,391),(0,1521,411),29,n=(11,7,3))
            if p.hi:
                p.b("Alloy.Pitted",(0,1882,227),(161,314,81),22,steps=(3,1,0))
                p.b("Metal.Dull",(0,1829,270),(82,321,51),12,steps=(3,1,0))
                p.d("Alloy.Blackened",(0,1884,301),46,44,Z,n=(9,6,4))
    for s in SIGNS:
        y=1130+565*s
        p.b("Metal.Grey",(-861,y,175),(431,249,216),42)
        p.d("Alloy.Zinc",(-1034,y,216),124,417,n=(19,10,4))
        if p.hi:
            p.d("Alloy.Blackened",(-1034,y,216),139,57,n=(16,9,5))
            p.d("Alloy.Foxed",(-1034,y+209,216),101,36,n=(14,8,4))
    if p.hi:
        p.d("Resin.Polish",(558,1167,232),112,97,Z,n=(29,13,6))
        p.d("Alloy.Tin",(558,1167,292),87,61,Z,n=(26,13,6))
        p.ticks((558,1167,322.64),79,36,360,INK,Z,.24,.05)
        if p.near:
            p.d("Alloy.Tin",(0,1130,417),92,19,Z,n=24)
            for j in range(25):
                x,y=radial(j,25,887)
                p.d("Alloy.Pitted",(x,1130+y,224),24,22,Z,n=7,bevel=0)
            rubs(p,(57,98,90.97),(276,18),"Alloy.File",Z,0,5)

def p_5fdc5897(p):  # Claw hammer with the steel split at the curved end, worn poll and sanded hickory
    p.hero=(36,23)
    p.focus((12,301,0),198,-26,23)
    steel="Metal.Grey"
    bright="Alloy.File"
    grain="Timber.Handle"
    handle=p.hull(grain,[(0,32,23,10,-3,0),(5,37,27,12,-3,0),(17,39,29,14,-2,0),
           (32,34,25,12,0,0),(66,32,24,11,2,0),(135,27,22,10,4,0),
           (215,25,19,9,1,0),(259,29,20,10,0,0),(278,34,24,11,0,0),
           (307,29,21,10,0,0),(330,28,20,9,0,0)] if p.hi else
           [(0,35,25,11),(130,31,22,9),(212,26,20,9),(327,31,22,9)],steps=(9,4,1))
    long_grain(handle,334,193)
    mottled(handle,lambda x,y,z:.38+.53*max(0,1-abs(y-85)/95),(.49,.38,.27))
    p.hull(steel,[(284,29,23,8),(286,39,27,9),(293,42,30,10),(307,50,32,11),
           (323,43,32,8),(328,32,28,9)],steps=(7,3,0))
    p.l(steel,(0,307,0),[(13,-81),(15,-80),(16.8,-78),(17,-66),(16,-63),(10,-58),
           (9.1,-53),(11,-43),(17,-29),(19,-18),(17,-12)]
           if p.hi else [(16,-81),(17,-61),(10,-51),(21,-19)],X,n=(34,16,6),
           bands={0:bright,1:bright,5:"Oxide.Wash"})
    for s in SIGNS:
        levels=[(9,16,29,5,s*6,310),(27,17,26,5,s*6.5,311),
              (44,16,21,5,s*7.56,310),(56,14,15,5,s*8.29,303),
              (68,11,9,3,s*9.17,294),(77,8,5.9,2,s*11,282),(83,7,2.2,1,s*12.7,272)]
        claw=p.hull(steel,levels if p.hi else levels[::2],X,steps=(5,3,0),
             bands={4:"Alloy.Tempered",5:bright})
        mottled(claw,lambda x,y,z:.5+.43*cos(x*.151),(.61,.54,.45))
    if p.hi:
        p.d(bright,(-80.59,307,0),15.1,2.41,X,n=(29,12,5))
        p.slab("Alloy.Pitted",(0,330,0),(20,2,3.73),1,roll=9)
        p.slab("Timber.Scrape",(0,328.3,0),(27,1.7,17),6)
        p.d("Alloy.File",(0,299,0),6.3,32.6,Z,n=(18,8,4))
        if p.near:
            p.t("Oxide.Crust",(-65,307,0),16.98,.87,X,n=30,m=6)
            with surface_print(p,handle,0):
                for j in range(5):
                    p.skin("Timber.Scrape",lambda u,v:(1.2*j+2*v+.55*u,133+34*v+6*sin(j),.006),8,2,.26)
                    p.skin("Hide.Raw",lambda u,v:(7-j+1.4*v+.37*u,19+15*v+3*cos(j),.006),6,2,.27)
                imprint(p,(0,248,.023),"16",9.1,"Timber.Incision",Z,0,.138)
            for y in (67,73,81,87):
                p.wire("Hide.Nap",ellipse((2,y,0),(16.11,12.3),29,Y),.97,n=6,closed=True)
            rubs(p,(-81.795,307,0),(18,6),"Alloy.Pitted",(-1,0,0),31,6)

def p_dc3259a6(p):  # Pressed roof ventilator with deep louvres, saddle feet and rain lip
    p.hero=(28,21)
    p.focus((-4,171,153),569,-17,16)
    alloy="Alloy.Zinc"
    metal="Metal.Dull"
    feet="Steel.Rust"
    p.slab("Alloy.Boiler",(0,19,0),(781,38,481),27)
    p.slab(metal,(0,39,0),(727,32,438),15)
    p.hull("Alloy.Blackened",[(43,664,388,23),(235,649,332,17),(269,606,286,23)],
                  steps=(6,2,1))
    roof=p.hull(alloy,[(248,732,411,28),(263,748,417,27),(279,737,398,24),
             (323,629,287,45),(332,589,230,44),(334,508,182,46)]
                   if p.hi else [(249,746,415,25),(333,571,207,36)],steps=(8,3,0))
    mottled(roof,lambda x,y,z:.4+.3*sin(.034*x-.005*z),(.55,.51,.43))
    for s in SIGNS:
        p.b("Metal.Stained",(s*321,156,0),(441,223,41),14,axis=X)
        for j in range(p.q(6,6,3)):
            y=83+159*j/(p.q(6,6,3)-1)
            with p.group((0,y,s*199),X,s*34):
                p.slab(metal,(0,y,s*199),(613,10,73),6,steps=(3,1,0))
                if p.near:
                    p.rod("Oxide.Wash",(-293,y,s*234),(293,y,s*234),4.3,n=7,bevel=0)
        if p.hi:
            for x in range(-3,4):
                p.d("Alloy.Foxed",(116*x,39,224*s),12,19,n=(8,6,3),bevel=0)
            for z in (-142,137):
                p.b(feet,(s*342,155,z),(19,206,12),4,axis=X)
            for j in range(3):
                p.b("Metal.Grey",(s*341,118+39*j,0),(213,16,14),5,axis=X)
            if p.near:
                with top_print(p,roof,0):
                    rubs(p,(s*208,.014,34),(33,7),"Alloy.Boiler",Y,-17,4)
    if p.near:
        for s in SIGNS:
            for z in (-204,204):
                p.b("Alloy.Foxed",(s*341,156,z),(27,241,12),5,axis=X)
                for y in [82,219]:p.d("Alloy.Zinc",(s*348,y,z),11,9,X,n=8)
        with top_print(p,roof,0):
            for x in range(-2,3):
                p.b("Metal.Dull",(x*109,.1,0),(22,221,6.7),7,axis=Y)

def p_9aa5adc0(p):  # Sagging shipping carton sealed across the seam with three overlapping tape strips
    p.hero=(30,32)
    p.focus((11,326,104),501,-13,48)
    card="Paper.Kraft"
    tape="Paper.Saffron"
    flap="Paper.Tide"
    face=p.b(card,(0,168,0),(508,334,409),7,5,steps=(6,3,0))
    mottled(face,lambda x,y,z:max(0,(131-y)/141)*(.77+.26*sin(.024*x+.028*z)),
                (.46,.29,.16))
    for s in SIGNS:
        p.slab(card,(0,337,103*s),(505,9,201),5)
        p.slab("Paper.Kraft",(0,3,103*s),(506,6,202),3)
        p.slab(tape,(s*184,341,0),(56,4.1,411),2,roll=s*.45)
        p.b(tape,(s*184,277,205*s),(57,135,4),2,roll=s*1.33)
        p.b(tape,(s*254,287,0),(68,112,3.91),2,axis=X)
    p.slab("Paper.Kraft",(0,342,0),(511,2.93,62),3)
    if p.hi:
        p.slab("Paper.Saffron",(0,343,4),(509,2.76,54),2,roll=.48)
        p.b(flap,(12,206,204.81),(179,111,2),4,roll=5)
        with p.group((12,206,205),Z,5):
            p.b("Paper.Return",(12,215,205.67),(165,78,1.33),3)
            imprint(p,(-19,230,206.41),"07",31,INK,Z,0)
            for i in range(p.q(33,14,4)):
                p.b(INK,(-57+i*136/p.q(33,14,4),195,206.41),
                      (1.2+i%3,24,1.11),0,0)
        for s in SIGNS:
            p.b("Paper.Saffron",(-184*s,291,205*s),(57,102,4.71),1,roll=.6)
        p.slab(tape,(0,.13,3),(503,2,53),1.6)
    if p.near:
        p.slab("Paper.Return",(-40,341.66,-106),(171,1.55,102),2,roll=7.83)
        with p.group((-40,341,-106),Y,7.83):
            for i in range(5):
                p.slab("Paper.Carbon",(-61+4*i,342.46,-126+11*i),(105+5*i,.63,2.11),.9)
            p.t("Paint.Garnet",(15,342.44,-86),14,1.66,n=24,m=6)
        for x in (-146,-130,-107):
            p.slab("Paper.Kraft",(x,344.36,9),(3.6,1,44.2),.8,roll=-11)
        chafe(p,(-92,92,204.56),(84,19),Z,"Paper.Return",17)
        chafe(p,(163,63,204.56),(52,18),Z,"Paper.Tide",39)
        for j in range(61):
            p.rod("Paper.Cut",(-209+6.76*j,336,201),(-207+6.76*j,337,205.1),
                  1.83,n=5,bevel=0)

def p_9a68d92e(p):  # Folding director's chair with crossing rails, canvas sling and pivot plates
    p.hero=(33,21)
    p.focus((-11,542,21),754,-27,21)
    wood="Timber.Maple"
    iron="Alloy.Pitted"
    canvas="Cloth.Coal"
    for s in SIGNS:
        for t in SIGNS:
            z=t*(187+21*s)
            p.beam(wood,(-231*s,24,z),(218*s,449,z),42,57)
            p.slab("Rubber.Fretted",(-232*s,18,z),(66,36,46),7)
            if p.hi and s>0:
                p.d(iron,(0,242,188*t),22,103,Z,n=(21,10,4))
                p.screw((0,242,239*t),13,(0,0,t))
        p.b(wood,(s*227,41,0),(461,38,38),6,axis=X)
        for y in (451,666):
            p.b(wood,(s*232,y,0),(482,49,54),8,axis=X)
        for z in (-198,181):
            stile=p.b(wood,(s*228,552,z),(46,244,45),8)
            long_grain(stile)
            if p.hi:
                p.d("Alloy.Foxed",(s*228,646,z),12.7,63,X,n=(15,7,3))
                p.screw((s*259,646,z),9,(s,0,0))
        p.rod(wood,(s*228,617,-192),(s*228,897,-244),21,n=(17,9,4))
        if p.hi:
            p.b(iron,(s*228,456,230),(56,64,11),9)
            p.screw((s*228,458,235.5),11)
    def seat(u,v):
        return ((u-.5)*482,459-38*sin(pi*u)**.87+2.91*sin(v*21+4*u),-197+388*v)
    def back(u,v):
        return ((u-.5)*478,706+169*v+3*sin(14*u),-205-33*v-37*sin(pi*u)+2.2*sin(18*u+3*v))
    for fn in [seat,back]:
        panel=p.skin(canvas,fn,(11,7,3),(26,14,6),9.7,edge="Cloth.Olive")
        mottled(panel,lambda x,y,z:.25+.63*max(0,(abs(x)-157)/92),(1.73,1.62,1.35))
        if p.hi:
            for v in (.033,.966):
                p.wire("Cloth.Night",[fn(j/23,v) for j in range(24)],6.7,n=(6,4,3))
                if p.near:
                    binding(p,lambda u:add(fn(u,v),mul(Y if fn==seat else Z,6.3)),
                            "Cloth.Duck",1.11,15)
    if p.near:
        for s in SIGNS:
            chafe(p,(s*232,690.51,9),(119,26),Y,"Timber.Scrape",82)

def p_a4ca7eff(p):  # Feather duster with a turned handle, binding twine and splayed brown plumes
    p.hero=(32,21)
    p.focus((0,418,0),354,-19,19)
    handle="Timber.Handle"
    stock="Cloth.Strap"
    wood=p.l(handle,O,[(8,0),(13,2),(16,11),(16,17),(12,31),(10,72),
           (12,97),(15,107),(13,115),(11,126),(9,275),(14,290),(15,307),(10,326)]
           if p.hi else [(14,0),(12,112),(10,279),(15,317)],n=(27,13,5))
    long_grain(wood,226)
    p.d("Hide.Porter",(0,312,0),19,53,n=(21,11,5))
    p.rod("Timber.Birch",(0,322,0),(1,466,3),10,n=(19,8,4))
    if p.hi:
        for y in range(288,340,7):
            p.t(stock,(0,y,0),18.9,3.87,n=(17,9,4),m=(6,4,3))
    for i in [*range(p.q(17,12,7)),17]:
        a=i*137.5
        with p.group(O,Y,a):
            end=450+11*i+16*sin(i*12)
            r=92-2.74*i+13*sin(i*4.17)
            path=[(0,328+i*4.7,1),(14,393+i*3.12,17),(.73*r,end-41,30),(r,end,26)]
            mat=("Hide.Nap","Cloth.Duck","Cloth.Wool","Cloth.Night","Plume.Heron")[i%5]
            blade_leaf(p,path,58-6*sin(i*3.2),Z,mat,ripple=.16,
                       grids=((15,6),(9,4),(4,2)),cup=.18,twist=.42,tip=.51)
            if p.near and i%2==0:
                part=p.parts[-2]
                mottled(part,lambda x,y,z:max(0,(y-383)/181),(.35,.22,.13))


def p_52e6bbd0(p):  # Cast eye-shaped knocker with green glass insert and a worn lower strike
    p.hero=(31,22)
    p.focus((0,156,16),171,-16,15)
    iron="Alloy.Blackened"
    trim="Alloy.Foxed"
    oval=[(-22,2),(-30,8),(-28,26),(-16,49),(-12,72),(-13,105),
            (-37,131),(-73,165),(-69,174),(-32,198),(0,207),(32,198),
            (69,174),(73,165),(37,131),(13,105),(12,72),(16,49),
            (28,26),(30,8),(22,2)]
    cutout(p,oval,iron,1,13,.03,steps=(5,2,1),binding="Alloy.Pitted")
    p.b(iron,(0,2,1),(45,4,12),1.83)
    p.d("Alloy.Pitted",(0,22,16),21,22,Z,n=(32,17,6))
    p.t(iron,(0,71,p.q(34,37.6,37)),55,8.43,Z,n=(53,23,8),m=(11,6,4))
    p.d(trim,(0,125,25),12,81,X,n=(22,10,4))
    p.b(iron,(0,126,16),(41,26,31),8)
    eye=[(-62,-1),(-39,13),(-17,23),(0,26),(21,22),(42,14),
         (62,0),(43,-15),(12,-23),(-5,-24),(-37,-15)]
    cutout(p,eye,"Alloy.Patina",10,11,.051,c=(0,167,0))
    p.s("Glaze.Pine",(0,167,18),(26,24,10),n=(35,19,6),m=(19,8,3))
    p.s("Enamel.Carbon",(0,167,24),(6,23,5),n=(24,14,5),m=(15,6,3))
    if p.hi:
        for s in SIGNS:
            p.curve("Alloy.Tempered",[(-65,167,15),(-13,167+s*36,17),
                     (16,167+s*36,17),(66,167,15)],4.5,n=(9,5,4),k=(23,11,6))
            p.d("Alloy.OldNickel",(s*34,125,25),14.3,14,X,n=(17,8,5))
            p.screw((s*57,170,17.6),4.4,Z,"Alloy.Zinc")
        p.t("Alloy.Patina",(0,167,19),24.6,3.24,Z,n=(39,17,4),m=(8,5,3))
        p.d(trim,(0,166,29),2.52,2,Z,n=(13,7,3))
        p.d("Metal.Grey",(0,22,28),12.7,7,Z,n=(18,8,4))
        p.d("Oxide.Wash",(0,196,6),5.71,6,Z,n=(13,7,3))
        if p.near:
            for i in range(5):
                with p.group((0,71,34),Z,i*5-10):
                    p.t("Alloy.Foxed",(0,16,34),9.2,1.8,X,n=16,m=5)
            p.d("Alloy.File",(0,125,24),12,25,X,n=17)

def pushkeys(p,c,pitch,size,mat,ink,roundness=.39):
    """Four rows of three domed telephone buttons on the local vertical plane."""
    x,y,z=c
    for i,symbol in enumerate("123456789*0#"):
        a,b=x+(i%3-1)*pitch[0],y+(1.5-i//3)*pitch[1]
        p.b(mat,(a,b,z),size,size[1]*roundness,steps=(3,1,0))
        imprint(p,(a,b,z+size[2]*.5+.01),symbol,size[1]*.66,ink,Z,0,.115)



def p_9b64e2e7(p):  # Sun-yellowed cordless handset, speaker slots, whip antenna and a deep charging cradle
    p.hero=(31,21)
    p.focus((6,116,16),148,-27,20)
    shell="Paint.Linseed"
    soft="Resin.Smoke"
    button="Paint.Fog"
    base=p.hull(shell,[(0,111,151,19,0,-26),(6,118,159,19,0,-26),(17,120,156,21,0,-25),
               (42,109,147,22,0,-31),(53,105,111,21,0,-48)]
               if p.hi else [(0,119,155,18,0,-26),(49,109,143,21,0,-29)],steps=(7,3,1))
    mottled(base,lambda x,y,z:.29+.49*max(0,1-abs(y-10)/19),(.62,.47,.24))
    p.b("Paint.Moss",(0,46,12),(89,38,42),13)
    p.b(shell,(0,41,35),(106,51,19),9)
    with p.group((0,37,0),X,-11):
        p.hull(button,[(32,49,39,13),(48,62,48,15),(100,57,40,14),
                (156,62,46,15),(202,68,55,17),(220,59,51,13),(224,47,41,12)]
                 if p.hi else [(32,59,43,13),(137,57,44,15),(224,65,52,13)],steps=(7,3,1))
        face=p.b(shell,(0,140,19),(58,150,17),13,steps=(6,2,0))
        mottled(face,lambda x,y,z:.5+.44*sin(.07*y),(.77,.67,.44))
        p.b("Resin.Moulded",(0,162,28),(44,24,3.81),4)
        p.d(soft,(-21,221,-9),8,24,n=(18,8,4))
        p.d(GRIP,(-21,258,-9),5.9,72,n=(17,9,4))
        if p.hi:
            p.b("Paint.SageMilk",(0,162,30),(38,18,1.2),2.4)
            p.d("Rubber.Fretted",(-21,294,-9),6.31,7,n=(13,7,4))
            p.b("Paint.Cream",(0,195,25),(48,29,8),8)
            grille(p,(0,196,29),31,17,5,"Metal.Stained")
            pushkeys(p,(0,109,28),(15.73,12.4),(13,9.33,4),button,INK)
            p.b("Paint.Forest",(-16,140,28),(16,7,4.6),3)
            p.b("Paint.Claret",(16,140,28),(16,7,4.6),3)
            p.b(soft,(0,73,27.33),(21,4,2.81),1.9)
            p.b(button,(0,119,-21),(42,91,5),8)
            p.b("Oxide.Wash",(0,81,-23.34),(27,2,1),.82)
            if p.near:
                imprint(p,(0,162,30.63),"20:00",6.8,"Resin.Moulded",Z,0)
                rubs(p,(2,122,-23.5),(16,2),"Paint.Cream",BACK,9,5)
    p.d("Glass.Signal",(35,43,44),3.46,3.16,Z,n=(17,7,4))


def p_57589297(p):  # Flip phone resting ajar, brushed edges, metal hinge and a second incoming call
    p.hero=(29,34)
    p.focus((0,38,-12),137,-28,27)
    case="Alloy.Tin"
    edge="Resin.Polish"
    screen="Optics.Iris"
    p.slab(edge,(0,6,0),(53,12,93),9)
    p.slab(case,(0,13,0),(54,8,94),9)
    p.d("Alloy.Blackened",(0,18,-41),7.3,56,X,n=(26,12,6))
    p.slab("Resin.Smoke",(0,17,6),(44,3,73),7)
    if p.hi:
        with p.group((0,18,16),X,-90):
            pushkeys(p,(0,18,16),(13.11,9.4),(12,7.41,3.61),"Metal.Grey","Paper.Tide",.31)
        p.d("Alloy.File",(0,19,-16),11,4,n=(19,9,4))
        p.d(INK,(0,21,-16),7.6,2,n=(17,9,4))
        for s in SIGNS:
            p.slab("Paint.Carmine" if s>0 else "Paint.Forest",(s*15.5,19,-16),
                     (7,5,13),2.1)
            p.d(case,(s*18,18,-41),8.1,14,X,n=(19,8,4))
    with p.group((0,18,-41),X,-29):
        p.b(edge,(0,60,-41),(52,87,12),9,steps=(6,3,1))
        p.b(case,(0,61,-38),(51,82,10),9)
        p.b(INK,(0,59,-33),(43,62,4),5)
        p.b(screen,(0,59,-31),(38,49,2.7),3)
        if p.hi:
            p.b("Resin.Moulded",(0,94,-32),(21,4,4),1.7)
            p.b("Alloy.File",(0,63,-47),(44,68,5),8)
            p.b("Resin.Smoke",(0,73,-49),(31,19,4),4)
            p.d(LENS,(0,49,-49),7,4,Z,n=(15,9,5))
            p.t("Alloy.Pitted",(0,49,-51),7.3,1.34,Z,n=(23,11,5),m=(7,4,3))
            p.d("Light.Phosphor",(-16,57,-49),2.75,3,Z,n=(12,6,4))
            imprint(p,(0,68,-29.6),"CALL",7.42,"Light.NeonMilk",Z,0)
            for j in range(5):
                p.b("Light.Phosphor",(-13+4*j,43+j,-29.6),(2.41,3+j*2,.62),.46,steps=(2,0,0))
    p.curve("Cloth.Strap",[(21,9,25),(69,5,43),(47,3,64),(21,8,34)],
            p.q(1.73,1.64,1.13),n=(7,4,4),k=(24,12,9))
    if p.hi:
        p.t("Alloy.Foxed",(26,8,31),6,1.3,Y,n=(19,9,4),m=(7,4,3))
        p.slab("Rubber.Case",(0,.79,-9),(41,3,55),7)
        rubs(p,(22,16.99,3),(21,3),"Alloy.Bare",Y,85,6)

def p_3c6a80ca(p):  # Motel key on a chipped elongated diamond fob
    p.hero=(24,57)
    p.focus((-12,5,4),147,-26,55)
    tag="Paint.Petrol"
    key="Alloy.Patina"
    outline=[(-53,0),(-48,-6),(-7,-27),(5,-27),(49,-6),(53,0),(49,6),
             (4,28),(-5,27),(-46,7)]
    cutout(p,outline,tag,3.31,6.62,.053,(8,4,2),Y,(35,0,0),"Alloy.Tin")
    if p.hi:
        border=loft_spline([outline[-1]]+outline+outline[:2],p.q(4,2,1))
        p.wire("Alloy.Tin",[(35-x*.886,6.61,z*.858) for x,z in border[p.q(4,2,1):-p.q(4,2,1)-1]],
              .46,n=(7,4,3),closed=True)
        imprint(p,(39,6.64,-11),"MOTEL",7.27,"Paper.Tide")
        imprint(p,(36,6.7,6),"12",15.41,"Paper.Aged")
        p.d("Alloy.Tin",(-6,6.29,0),4.41,1.83,n=(17,8,4))
        p.screw((-6,7.2,0),2.21,Y,"Alloy.Foxed")
        rubs(p,(48,6.627,14),(11,2.4),"Alloy.Bare",Y,32,5)
    p.t("Alloy.File",(-15,8,0),14.4,1.53,Y,n=(39,17,7),m=(8,5,4))
    for x in (-.6,-29.4):
        p.r("Alloy.OldNickel",(x,8,0),4.77,2.32,4.14,Z,n=(21,9,4))
    with p.group((-29,0,0),Y,23):
        p.r(key,(-37,3,0),14,6.21,5.9,n=(39,18,7))
        shape=[(3,-5),(48,-5),(51,-3),(51,1),(46,5),(42,3),(39,6),(36,2),
               (32,3),(28,6),(25,4),(22,6),(17,4),(11,6),(2,5)]
        cutout(p,shape,key,3.4,4.91,.027,(6,2,1),Y,(-42,0,0),"Alloy.File")
        if p.hi:
            p.slab("Alloy.Foxed",(-69,5.85,-2.36),(43,1.32,1.82),.71)
            p.slab("Alloy.Foxed",(-53,5.8,0),(4,1.45,15.3),.87)
            p.t("Alloy.Gilt",(-37,5.88,0),10.7,.91,n=(24,13,5),m=(6,4,3))

def p_a432ce75(p):  # Street orange, pocked rind pressed flat at the navel with a bruised shoulder
    p.hero=(27,28)
    p.focus((7,68,6),69,-26,38)
    k=p.q(39,19,8)
    rings=[(5.7,0)]
    for i in range(1,k+1):
        a=-1.416+2.892*i/k
        r=40.5*cos(a)
        h=39+39*sin(a)-max(0,1-r/14)**2*4.8
        rings.append((r,h))
    rings.append((0,74.1))
    rind=p.l("Skin.Orange",O,rings,n=(72,34,13),crease=73)
    def grow(x,y,z):
        a=atan2(x,z)
        f=1+.009*sin(8*a+.6)+.011*cos(3*a-.31)+.0031*sin(13*a+.34*y)
        return (x*f+.031*y, y*(1+.002*sin(.28*x+.14*z)), z*f*1.014)
    rind.transform(grow)
    mottled(rind,lambda x,y,z:.25+.58*max(0,1-hypot(x-23.4,y-25)/10)*max(0,z/30)
            +.1*sin(.2*z+.11*y)+.14*cos(.106*x-.07*y),(.56,.23,.16))
    mottled(rind,lambda x,y,z:max(0,(y-66)/13)*(.8+.21*sin(x*.57)),(.46,.94,.41))
    p.curve("Bark.Twig",[(2,73,0),(3,81,-.8),(2,84,-.82),(-2.7,86,-1.7)],
            (2.24,1.38),n=(12,7,4),k=(12,7,4))
    blade_leaf(p,[(2.6,81,0),(18,91,2),(39,81.6,16),(56,57,17)],24.7,Z,
               "Flora.Wilt",.24,True,((22,10),(11,5),(4,3)),.16,.63)
    if p.hi:
        p.s("Flora.Stalk",(2.16,76.3,0),(5.6,1.74,5.28),n=(21,10,5),m=(8,5,3),warp=.04)
        for i in range(5):
            with p.group((2,76,0),Y,i*72):
                p.s("Flora.Sepal",(6.3,77.1,0),(4.74,1.03,1.91),n=(12,6,4),m=(7,4,3))
        if p.near:
            p.d("Timber.Spruce",(-2.65,86,-1.67),1.35,.38,unit((-.81,.48,-.27)),n=12)
            p.t("Flora.Margin",(1.96,76.1,0),3.95,.63,Y,n=21,m=7)

def p_ac07921f(p):  # Import crate, exposed packing battens, crossed slats and an olive oil stencil
    p.hero=(30,25)
    p.focus((31,193,242),488,28,23)
    wood="Timber.Plank"
    light="Timber.Salt"
    dark="Timber.Beam"
    iron="Metal.Stained"
    for s in SIGNS:
        p.slab(dark,(s*244,18,0),(76,36,469),4)
        p.slab(wood,(0,46.4,s*112),(634,22,227),4)
        for u in SIGNS:
            long_grain(p.b(dark,(s*285,237,u*189),(57,368,55),5,steps=(2,1,0)))
        for j in range(p.q(4,4,2)):
            y=103+j*92.3 if p.hi else 148+j*185
            p.b((wood,"Timber.Spruce",wood,light)[j],(0,y,s*227),(654,p.q(90,90,183),23),6,steps=(2,1,0))
            p.b(wood,(s*322,y,0),(23,p.q(90,90,183),434),4,steps=(2,1,0))
        for u in SIGNS:
            long_grain(p.b(wood,(u*279,237,s*249),(79,383,23),5,steps=(2,1,0)))
            if p.hi:
                for h in (102,194,287,379):
                    p.d(iron,(u*280+3.5*sin(.2*h),h,s*260.3),5.44,3.7,Z,n=(11,6,4))
        p.b("Timber.Scrape",(s*344,242,0),(481,61,25),4,axis=X,roll=s*39,steps=(2,1,0))
        p.b(dark,(s*345,401,0),(430,49,33),5,axis=X,steps=(2,1,0))
    for j in range(5):
        p.slab(wood if j%2==0 else light,(0,436,-191+95*j),(665,24,93.2),4,steps=(2,1,0))
    if p.hi:
        for u in SIGNS:
            p.slab(iron,(u*275,449,0),(28,4,482),4)
            for s in SIGNS:
                p.b(iron,(u*275,405,s*254),(28,89,16),2,steps=(2,1,0))
            if p.near:
                for z in (-187,189):
                    p.d("Alloy.Pitted",(u*275,452,z),6,3.41,Y,n=11)
        for i,h in enumerate((113,267,376)):
            rubs(p,(-115+90*i,h,238.51),(116,9),"Timber.Scrape",Z,4-5*i,5)
        imprint(p,(0,288,238.56),"OLIO",61.5,"Paint.Moss",Z,0,.128)
        imprint(p,(0,196,238.56),"D OLIVA",43.4,"Paint.Moss",Z,0,.114)
        p.b("Paint.Moss",(-78,212,238.58),(4.5,11,1.18),.82,roll=-14,steps=(1,0,0))
        imprint(p,(132,101,238.56),"36",27,"Paint.Garnet",Z,0,.16)
        if p.near:
            imprint(p,(0,448.08,-46),"PALERMO",40,"Paint.Asphalt")
            p.b("Paper.Tide",(-93,106,238.93),(139,52,1.4),4,roll=-7)
            for j in range(4):
                p.b("Oxide.Wash",(-93,97+j*6.5,239.55),(89-j*7,2,1.2),.78,roll=-7,steps=(1,1,0))

def p_b125de17(p):  # Wartime panel prop, nine faded indicator drums with porcelain hubs
    p.hero=(29,17)
    p.focus((74,295,92),337,-19,16)
    case="Paint.Moss"
    p.b(case,(0,290,-2),(564,544,144),16,steps=(7,3,1))
    p.b("Alloy.Hot",(0,282,68),(526,473,19),11)
    p.b("Alloy.Blackened",(0,281,-76),(506,485,13),8)
    p.b("Paint.Asphalt",(0,24,0),(582,48,172),9)
    for i in range(9):
        x,y=162*(i%3-1),126+154*(i//3)
        mat=("Paint.Garnet","Paint.Midnight","Paint.English")[i//3]
        prof=[(50,73),(62,77),(66,82),(64,86),(59,89),(59,133),(56,139),(52,142)] if p.near else [
              (62,74),(61,141)]
        p.l(mat,(x,y,0),prof,Z,(24,13,6),crease=53)
        p.d("Resin.Polish",(x,y,144),28,20,Z,n=(13,9,4))
        if p.hi:
            p.d("Alloy.Zinc",(x,y,153),16,9,Z,n=(10,7,4))
            if p.near:
                p.ticks((x,y,142.09),50,10,360,"Paper.Tide",Z,.204,.054,i*9)
                p.b("Alloy.Blackened",(x,y,157.5),(22,5,1.6),0,edge=0,roll=i*29+10)
    if p.hi:
        for s in SIGNS:
            p.b("Alloy.Pitted",(s*267,285,61),(18,471,32),6,steps=(2,1,0))
            p.b("Alloy.Pitted",(s*228,282,-85),(32,475,14),5,steps=(2,1,0))
            p.b("Alloy.Pitted",(s*143,538,74),(151,23,17),6,steps=(2,1,0))
            p.b("Metal.Stained",(s*225,26,86),(94,27,12),3,steps=(2,1,0))
            if p.near:
                for y in (89,470):p.screw((s*267,y,77),5.4)
        if p.near:
            grille(p,(0,278,-82),308,237,9,INK)
            rubs(p,(-205,544,70),(96,12),"Alloy.Bare",Z,5,7)
            p.b("Paper.Tide",(0,538,71),(94,33,3),2)
            imprint(p,(0,538,72.6),"B 4",17,"Paint.Asphalt",Z,0)

def p_1a6e1286(p):  # Sun-cracked folding stadium seat with a bolted number tab and ribbed return
    p.hero=(33,22)
    p.focus((62,618,-105),386,-23,24)
    paint="Paint.Carmine"
    frame="Alloy.Hot"
    p.d("Alloy.Pitted",(0,386,-95),23,481,X,n=(32,12,6))
    for s in SIGNS:
        x=s*231
        p.slab(frame,(x,12,-49),(89,24,267),17)
        p.beam("Paint.Asphalt",(x,16,-44),(x,421,-103),61,41)
        p.beam(frame,(x,368,-94),(x,655,-194),35,26)
        p.d("Metal.Stained",(x,393,-97),39,54,X,n=(29,12,5))
        if p.hi:
            p.d("Alloy.File",(s*258,393,-97),19,13,X,n=(6,6,4))
            p.beam(frame,(x,402,-96),(x,396,102),35,19)
            for z in (-136,35):
                p.d("Metal.Stained",(x,25,z),13,14,n=(6,6,4))
    n=p.q(8,4,2)
    def shell(y,z,top):
        def f(u,v):
            w=2*u-1
            lift=39*w*w+12*(v-.42)**2
            x=w*(224-16*v-26*v**6*w**4)
            if top:return (x,y+274*v-29*w**4*v**6,z-103*v+lift)
            return (x,y+lift*.78-34*v**8,z+393*v-32*w**4*v**6)
        return f
    f=shell(443,-152,True)
    back=p.skin(paint,f,n+1,p.q(21,11,4),34,crease=53)
    seat=p.skin(paint,shell(417,-161,False),n+1,p.q(21,11,4),41,crease=59)
    mottled(back,lambda x,y,z:.6*max(0,(y-512)/196), (1.61,1.66,1.54))
    mottled(seat,lambda x,y,z:.4+.27*sin(x*.018+z*.014),(1.31,1.17,1.18))
    if p.hi:
        for s in SIGNS:
            p.b(frame,(s*202,494,-180),(37,144,45),8)
            p.beam("Alloy.Pitted",(s*164,390,-102),(s*164,396,175),27,38)
            for h in (486,537):
                with surface_print(p,back,0):
                    p.screw((s*193,h,0),8,Z,"Alloy.Zinc")
        with p.group((0,665,-213),X,-20):
            p.b("Alloy.Foxed",(0,665,-213),(128,62,15),9)
            p.b("Paint.Cream",(0,665,-204),(113,54,8),8)
            imprint(p,(0,665,-200),"27",38,INK,Z,0)
            if p.near:
                for s in SIGNS:p.screw((s*48,665,-200),4.8,Z,"Alloy.File")
        for i in range(-3,4):
            x=i*41
            p.beam("Paint.Garnet",(x,466,-174+34*(x/224)**2),(x,672,-251+36*(x/224)**2),18,14)
        if p.near:
            with top_print(p,seat):
                rubs(p,(117,0,117),(117,13),"Paint.Primer",Y,11,11)
                rubs(p,(-115,0,175),(69,9),"Paint.Fog",Y,-15,6)
            with surface_print(p,back,0):
                rubs(p,(-86,599,0),(39,10),"Paint.Linseed",Z,-19,7)

def p_62739521(p):  # Shallow optical glass dish with a wax pencil number and a single spreading stain
    p.hero=(21,47)
    p.focus((2,6,5),79,-19,43)
    glass="Crystal.Optical"
    prof=[(38.6,0),(42,.17),(44,1.6),(44.6,3.2),(45,14.2),(44.72,15.1),(44.12,15.37),
          (43.4,15.11),(43,14.5),(42.8,4.1),(41.8,2.83),(38,2.4)]
    if p.mid:prof=[(42,0),(44.7,2),(45,15.24),(43,15.24),(42.6,3),(41,2.4)]
    if p.far:prof=[(44,0),(45,15.24),(42,15.24),(41.5,2.4)]
    p.l(glass,O,prof,n=(93,45,16),crease=66)
    wine="Liquid.Clot"
    blood=p.l(wine,(4,0,3),[(16,2.31),(20,2.63),(20.5,2.96),(18.6,3.67),(11,4.24),(3,4.54)]
              if p.hi else [(19,2.27),(16,4.33)],n=(68,37,13),crease=70)
    def pool(x,y,z):
        a=atan2(x-4,z-3)
        f=1+.084*sin(a*4+.1)+.061*sin(a*6+1.8)+.041*sin(a*11)+.44*max(0,cos(a+1.91))**18
        return (4+(x-4)*f,y,3+(z-3)*f*.77)
    star_caps(blood)
    blood.transform(pool)
    if p.hi:
        for i,(x,z,r) in enumerate(((-25,-6,3),(-28,-10,1.5),(-20,-14,1.1),
                    (23,17,2.83),(19,19,1.36),(31,22,.93),(27,18,.67))):
            p.s(wine,(x,2.56,z),(r,.35+r*.176,r*.87),n=(17,9,4),m=(8,4,3),warp=.02)
        p.t(glass,(0,.94,0),42.64,.92,Y,n=(75,37,7),m=(8,4,3))
        p.slab("Paper.Tide",(0,2.47,-30),(35,.31,9.87),.94)
        imprint(p,(2,2.65,-30),"04",6.44,INK)
        if p.near:
            for i in range(-2,3):
                with p.group(O,Y,i*7):
                    p.b("Glass.Milk",(0,11.27,44.98),(.59,3.42 if i else 5.2,.31),.14)
            for j in range(3):
                p.s("Crystal.Flint",(-9+j*3,4.03,.33-j*.87),(.93,.86,.85),n=12,m=7)


def p_cbc8a377(p):  # Hourglass drum, two rubbed hide heads on a laced oxblood waist
    p.hero=(49,19)
    p.focus((179,181,81),352,56,27)
    center=(0,188,0)
    rings=([(151,-228),(152,-221),(138,-185),(121,-157),(88,-124),
        (55,-106),(48,-97),(47,-77),(39,-72),(35,-43),(35,58),
        (41,83),(50,88),(53,101),(72,117),(117,149),(151,190),(161,222)]
        if p.near else [(150,-226),(120,-154),(41,-81),(39,84),(122,160),(160,223)])
    p.l("Paint.Garnet",center,rings,X,(53,26,10),crease=53)
    for s in SIGNS:
        r=170 if s<0 else 175
        face=p.d("Hide.Raw",(s*226,188,0),r+(0 if p.hi else 6.8),25,X,n=(61,28,12))
        mottled(face,lambda x,y,z:.34+.46*max(0,1-hypot(y-186,z+33)/113)
                   +.11*sin(y*.1+.09*z),(.52,.28,.17))
        p.b("Timber.Beam",(s*225,12,0),(49,24,176),7)
        if p.hi:
            p.t("Hide.RawSeam",(s*229,188,0),r-4.2,8.71,X,n=(52,23,6),m=(9,5,4))
            p.t("Twine.Crimson",(s*215,188,0),r-.7,6.83,X,n=(53,23,5),m=(7,4,3))
            p.r("Timber.Maple",(s*72,188,0),48,34,12,X,n=(27,11,5))
    if p.hi:
        def point_on(s,i):
            x,y=radial(i,16,(169 if s<0 else 174),pi/16)
            return (s*215,188+y,x)
        for i in range(16):
            s=1 if i%2 else -1
            a,b=point_on(s,i),point_on(-s,i+1)
            p.rod("Cloth.Binding",a,b,4.8,n=(8,5,4),bevel=0)
            if i%2:
                d=point_on(-s,i-1)
                u=mix(a,b,.193)
                v=mix(a,d,.193)
                p.rod("Hide.Oxblood",u,v,13.8,n=(14,7,3))
                if p.near:
                    p.rod("Twine.Crimson",mix(u,v,.45),mix(u,v,.56),15.8,n=12)
        if p.near:
            p.t("Paint.Ochre",(-85,188,0),46.3,3.81,X,n=34,m=7)
            p.t("Paint.Ochre",(95,188,0),51.21,3.81,X,n=34,m=7)
            p.r("Hide.RawSeam",(238,188,0),161,155,3,X,n=43,bevel=0)

def p_b9e71235(p):  # Railway brake controller, scored quadrant and cracked red handgrip at the stop
    p.hero=(29,28)
    p.focus((42,171,92),252,-15,25)
    iron="Alloy.Pitted"
    case="Paint.Asphalt"
    p.slab(iron,(0,9,0),(226,18,196),16)
    p.hull(case,[(13,191,159,33),(34,182,157,29),(126,138,129,23),
                 (158,138,124,27),(173,118,117,31)] if p.hi else
               [(14,188,158,21),(161,136,133,27)],steps=(6,3,1))
    p.d("Alloy.Blackened",(0,142,29),81,87,Z,n=(49,22,8))
    p.d("Metal.Stained",(0,142,73),64,35,Z,n=(48,21,7))
    p.d("Resin.Moulded",(0,142,91),36,21,Z,n=(28,14,6))
    with p.group((0,142,101),Z,-51):
        p.hull("Alloy.Hot",[(124,43,22,8,0,106),(167,34,21,8,0,106),
                 (268,29,18,8,0,106),(290,37,29,8,0,106)],steps=(5,2,0))
        p.d("Alloy.OldNickel",(0,292,106),22,24,n=(29,11,6))
        hand=p.l("Paint.Oxide",(0,286,106),[(16,10),(22,17),(24,24),(21,32),
            (19,54),(22,95),(25,116),(23,126),(19,133),(9,136)] if p.hi else
            [(20,11),(24,123),(16,136)],n=(37,16,8),crease=71)
        mottled(hand,lambda x,y,z:.6*max(0,1-abs(y-370)/51),(.49,.48,.46))
        if p.hi:
            p.d("Alloy.File",(0,142,119),18,15,Z,n=(6,6,4))
            p.t("Alloy.Blackened",(0,311,106),23,3,n=(27,13,4),m=(7,4,3))
            p.t("Alloy.Foxed",(0,404,106),23.9,2.6,n=(27,13,4),m=(7,4,3))
            if p.near:
                rubs(p,(0,237,115.67),(39,7),"Oxide.Crust",Z,87,6)
                with surface_print(p,hand,0):
                    rubs(p,(-8,386,0),(8,5),"Alloy.Bare",Z,68,6)
    if p.hi:
        p.r("Alloy.Zinc",(0,142,90),60,43,4,Z,n=(48,22,6))
        p.ticks((0,142,92.02),58,27,192,INK,Z,.183,.034)
        p.d("Alloy.File",(0,108,-63),43,19,Z,n=(30,14,6))
        p.d("Alloy.Blackened",(0,108,-73),24,26,Z,n=(22,9,6))
        for u,v in corners(93,78):
            p.d("Alloy.Foxed",(u,20,v),10.66,11,n=(6,6,4))
        for a in (-72,72):
            with p.group((0,142,0),Z,a):
                p.b(iron,(0,216,87),(19,27,36),6)
        p.b("Alloy.OldNickel",(0,43,81),(101,27,14),6)
        imprint(p,(0,43,88.12),"BRAKE",15,INK,Z,0)


def p_af5041af(p):  # Private eye fedora, dented pinched crown and a roll to the brim
    p.hero=(32,27)
    p.focus((38,59,63),203,42,36)
    felt="Cloth.Fuzz"
    inner="Hide.Porter"
    satin="Cloth.Night"
    def outline(r,h,a):
        w=sin(a)
        v=cos(a)
        l=max(0,min(1,(h-56)/49))*min(1,r/56)
        f=1-l*(.169*max(0,cos(2.2*(abs(atan2(w,v))-.624)))**8-.016*sin(a*3+.6))
        edge=max(0,(r-89)/59)
        y=h+max(-5,edge*(23*w*w+5*w-14*v+2*sin(3*a+.38)))
        if h>78:
            y+=l*(9*v-14*(1-w*w)**6*(.97-.45*v)+3*sin(a*3+.22))
        return (r*w*f,max(0,y),r*v*1.188*f)
    n=p.q(64,32,16)
    def ring(r,h):
        return [outline(r,h,TAU*i/n) for i in range(n)] if r else [(0,h,0)]
    profile=[(0,81),(28,82),(53,94),(67,109),(72,108),(76,99),(81,64),(85,19),
             (86,9),(90,5),(99,5),(123,5),(147,5),(149,7),(148,10),(139,11),
             (121,11),(103,11),(94,12),(90,18),(89,32),(87,57),(83,89),(81,104),
             (78,114),(71,118),(62,115),(48,105),(26,97),(0,95)]
    if p.mid:
        profile=[profile[i] for i in (0,2,3,5,7,9,11,12,14,16,18,20,22,24,25,27,29)]
    if p.far:
        profile=[profile[i] for i in (0,3,7,9,11,12,14,19,24,25,29)]
    crown=p.loft(felt,[ring(*q) for q in profile],crease=67)
    mottled(crown,lambda x,y,z:.29+.39*max(0,(y-70)/40)+.28*cos(.049*x+.023*z),
            (1.65,1.53,1.43))
    if p.hi:
        closed_loft(p,satin,[ring(*q) for q in [(88,18),(92,18),(89,50),(85,50)]])
        closed_loft(p,inner,[ring(*q) for q in [(83,11),(86,11),(84,39),(79,39)]])
        with p.group((90,36,0),Y,-11):
            for s in SIGNS:
                p.b("Cloth.Plum",(92,34,s*21),(45,27,7),6,axis=X,roll=6*s)
            p.b(satin,(95,34,0),(18,32,9),5,axis=X)
        if p.near:
            p.wire("Cloth.Wool",ring(147.6,8),2.43,closed=True,n=8)
            p.wire("Cloth.Strap",ring(91.4,23),1.53,closed=True,n=6)
            p.wire("Cloth.Strap",ring(89,45),1.38,closed=True,n=6)

def p_d79e9c7c(p):  # Plain nailed burial box with a cut paper price tag and rope grips
    p.hero=(29,29)
    p.focus((361,302,257),792,-18,25)
    dark="Timber.Beam"
    worn="Timber.Plank"
    plain="Timber.Spruce"
    strap="Timber.Salt"
    p.slab(dark,(0,23,0),(1850,46,555),17)
    for s in SIGNS:
        if p.hi:
            for j in range(3):
                p.b((worn,plain,worn)[j],(0,106+j*130,s*266),(1846,128,37),5)
                p.b((plain,worn,plain)[j],(s*921,106+j*130,0),(556,128,43),7,axis=X)
        else:
            p.b(worn,(0,233,s*266),(1846,390,37))
            p.b(plain,(s*921,233,0),(556,390,43),axis=X)
        for u in SIGNS:
            long_grain(p.b(dark,(u*816,238,s*294),(87,419,37),6))
        p.slab(strap,(s*654,499,0),(106,58,589),5)
    p.slab(dark,(0,433,0),(1888,18,572),6)
    for i in (-1,0,1):
        p.slab(plain if i else worn,(0,460,i*198),(1911,43,196),8)
    for u,v in corners(535,1):
        p.curve("Cloth.Warp",[(u-103,268,v*277),(u-119,127,v*378),
                     (u+117,129,v*367),(u+103,268,v*274)],14.1,n=(9,5,3),k=(18,9,4))
        if p.hi:
            for dx in SIGNS:
                p.d("Alloy.Pitted",(u+103*dx,268,v*287),27,15,Z,n=(12,6,4))
    if p.hi:
        if p.near:
            for u,v in corners(816,302):
                for y in (74,241,390):
                    p.d("Metal.Stained",(u,y,v*1.035),12,7,Z,n=10)
            for i in SIGNS:
                for z in (202,-181):
                    p.d("Alloy.Pitted",(i*654,528,z),14,7,Y,n=9)
        with p.group((157,290,286),Z,-8):
            p.b("Paper.Tide",(157,290,286),(244,173,6),9)
            p.d("Metal.Stained",(157,353,290),10.53,8,Z,n=(15,7,4))
            imprint(p,(157,284,289),"300",77,"Timber.Incision",Z,0,.133)
            p.b("Timber.Incision",(157,231,289),(196,5,2),2)
        if p.near:
            rubs(p,(-293,356,284.51),(221,16),"Timber.Scrape",Z,2,6)
            rubs(p,(81,481.52,174),(251,32),"Timber.Scrape",Y,3,9)
