"""Round eight. Original mechanisms, fabrics, hand lettering and printed enamels."""
from metalwork import *


def p_8a432b1b(p):
    p.hero=(29,16)
    p.focus((1,819,326),880,7,23)
    wood="Veneer.Nut"
    lamp="Light.Room"
    trim=WARM
    n=p.q(35,18,8)
    def arch(mat,r,y,z0,z1,foot,bev=0):
        rings=[]
        for b,z in ([(bev,z0),(0,z0+bev),(0,z1-bev),(bev,z1)] if p.near and bev else [(0,z0),(0,z1)]):
            q=r-b
            rings.append([(-q,foot+b,z)]+[(q*sin(pi*(i/n-.5)),y+q*cos(pi*(i/n-.5)),z)
                     for i in range(n+1)]+[(q,foot+b,z)])
        return p.loft(mat,rings,crease=58,weighted=True)
    def band(mat,r,z,t,step):
        p.wire(mat,[(-r,144,z)]+[(r*sin(pi*(i/n-.5)),886+r*cos(pi*(i/n-.5)),z)
                 for i in range(n+1)]+[(r,144,z)],t,n=step)
    p.slab(OXIDE,O,(744,142,582),69,21)
    arch(wood,369,886,-269,232,55,23)
    arch(ANTHRACITE,362,886,210,267,87,15)
    band(lamp,315,269,40,(13,7,4))
    arch("Light.Parchment",244,886,253,287,744,7)
    p.b(CAST,(0,691,302),(585,133,181),34,16)
    p.b(ABS,(0,373,268),(468,489,55),66,19)
    if p.far:return
    band(trim,360,272,14,(8,5,3))
    band(COLD,270,278,14,(7,4,3))
    p.b(WARM,(0,95,272),(703,91,127),30,12,steps=2)
    p.b("Paper.Ivory",(0,699,390),(533,47,19),13,steps=2)
    p.b(ABS,(0,644,371),(515,31,73),12,steps=2)
    p.b(ANTHRACITE,(0,482,-273),(561,808,23),37,steps=2)
    for i in range(5):
        p.b(PIT,(0,303+47*i,-284),(404,18,14),4,steps=0)
    for i in range(9):
        p.b(trim,(38*(i-4),376,294),(17.7,472,20),4,roll=(4-i)*3.66,steps=0)
    p.d(ALU,(0,371,314),78,55,Z,n=(32,14,5))
    p.d(wood,(0,371,343),56,12,Z,n=(24,12,5))
    for s in SIGNS:
        p.b(WARM,(s*310,170,275),(112,145,118),17,steps=1)
        p.b(COLD,(s*313,843,273),(106,68,112),22,steps=1)
        p.b(CAST,(s*105,859,290),(193,136,33),14,steps=2)
        for i in range(4):
            p.b("Paper.Aged",(s*105,817+28*i,306),(168,22,7),3,steps=0)
    if p.near:
        for k in range(13):
            p.b("Resin.Cream",((k-6)*39,642,404),(31,31,26),4,3,steps=2)
            p.b(INK,((k-6)*39,644,417),(4.32,9,1.43),0,0,steps=0)
        for x in range(-199,202,25):
            p.b("Alloy.Blackened",(x,368,296),(4,433,3),steps=0)
        for j in range(16):
            p.b(CAST,(0,172+26*j,296),(397,3,6),steps=0)
        p.r(COLD,(0,372,350),49,43,12,Z,n=25,bevel=0)
        p.d(RED,(0,374,346),26,24,Z,n=19)
        p.b("Alloy.OldNickel",(0,1007,291),(163,67,18),14,steps=3)
        p.b(INK,(0,1009,301),(148,56,14),9,steps=3)
        imprint(p,(0,1011,308.2),"09",33,lamp,Z,0,.158)
        for s in SIGNS:
            for i in range(4):
                p.b("Timber.Incision",(105*s,817+28*i,309.49),(114+27*cos(i),3,.81),0,0,steps=0)
            p.b(COLD,(s*235,700,401),(32,63,18),5,steps=2)
            p.b(INK,(s*235,700,409),(7,44,7),2,steps=1)
            for j in range(3):
                p.b(trim,(s*314,260+j*26,271),(97,9,108),4,steps=1)
            p.screw((s*236,811,-285),12,BACK,COLD)
            rubs(p,(s*199,93,335.48),(135,31),PIT,Z,3,6)



def p_70eb945f(p):
    p.hero=(34,28)
    p.focus((0,42,-122),141,177,6)
    shell="Resin.Citron"
    rubber="Rubber.Reed"
    glass="Glass.Shield"
    # An undivided pane with the lower rim drawn up over the silicone nose pocket.
    outline=[(-65,32),(-26,39),(25,39),(70,31),(78,23),(75,-21),(64,-30),
             (28,-33),(19,-28),(8,-14),(0,-11),(-9,-15),(-23,-29),(-65,-30),
             (-77,-23),(-77,19)]
    spline=loft_spline(outline[-1:]+outline+outline[:2],p.q(5,2,1))
    k=p.q(5,2,1)
    def edge(x,y,z):return (x,43+y,z-.00166*x*x)
    def rim(u,v,z):return [edge(x*u,14+(y-14)*v,z) for x,y in spline[k:-k-1]]
    if p.far:
        outline=[(-67,34),(15,39),(77,31),(77,-26),(18,-32),(0,-8),(-23,-32),(-75,-28)]
        spline=loft_spline(outline[-1:]+outline+outline[:2],1)
    prof=[(1,1,31),(1.026,1.04,56),(1,1,61),(.94,.858,61),(.915,.836,58),(.918,.84,41),
          (.854,.85,23),(.91,.906,20)] if p.near else [(1,1,23),(1,1,61),(.914,.84,61),(.852,.86,21)]
    closed_loft(p,shell,[rim(*r) for r in prof],{0:rubber,5:TREAD,6:TREAD,7:TREAD},crease=57)
    pane=cutout(p,[(x*.93,14+(y-14)*.862) for x,y in outline],glass,54,4.7,.009,(4,2,1),Z,(0,43,0))
    pane.transform(lambda x,y,z:(x,y,z-.00166*x*x))
    p.hull(rubber,[(0,38,43,11,0,56),(5,46,44,13,0,56),(16,43,43,14,0,52),
           (33,22,29,9,0,45),(41,9,18,4,0,40)],steps=(6,2,0))
    back=p.b(shell,(0,43,-122),(111,52,6),17,1,axis=BACK,steps=(8,3,1))
    stamp(back,"Strap.Address",(0,43,-122),111,52,BACK)
    back.transform(lambda x,y,z:(x,y+.84*sin(x*.073),z+.0046*x*x))
    for s in SIGNS:
        if p.far:
            p.b(shell,(s*83,44,31),(19,29,23),steps=0)
            p.wire(TREAD,[(s*74,44,42),(s*82,43,-73),(s*48,43,-113)],6,4)
            continue
        p.b(TREAD,(s*80,44,32),(18,38,36),5,3,steps=2)
        p.b(shell,(s*87,44,34),(9,29,23),4,2,steps=2)
        p.d(ABS,(s*91,45,34),6.7,6,X,n=(16,8,4))
        p.skin(TREAD,lambda u,v:(s*(80+6*sin(3*v)-36*v**6),
               44+24*(u-.5)-2*sin(v*3.5),23-137*v+1.3*sin(5*v)),
               (24,10,3),(4,3,2),4.7)
        if p.near:
            p.screw((s*94,45,34),3.51,(s,0,0),WARM)
            for j in range(5):
                z=-4-j*8
                p.b(ABS,(s*(84+j*.5),42,z),(4.8,13,3),1.23,steps=1)
            p.b(ANTHRACITE,(s*78,44,9),(12,30,7),1.5,steps=1)
            p.b(ANTHRACITE,(s*48,43,-112),(7,41,9),3,steps=2)
    if not p.near:return
    p.wire(rubber,rim(.925,.852,59),1.23,5,closed=True)
    p.wire(TREAD,rim(.909,.903,20),1.5,5,closed=True)
    p.d("Rubber.Soot",(0,10,77),6,5,Z,n=17)
    for s in SIGNS:
        p.curve(shell,[(s*7,31,61),(s*10,25,67),(s*18,16,68),(s*18,7,73)],
                1.31,n=6,k=11)
    with surface_print(p,pane,0):
        for x,y in [(-53,61),(-28,31),(29,58),(48,24)]:
            rubs(p,(x,y,0),(9,2.5),"Glass.Halo",Z,-27,5)



def p_6f2e6fc3(p):
    p.hero=(-23,43)
    p.focus((1,38,13),102,21,54)
    steel="Steel.Lancet"
    p.slab(ABS,(0,11,0),(115,22,154),9,2.5)
    p.slab(ANTHRACITE,(0,22.5,0),(118,25,157),9,2.6)
    p.slab(steel,(0,34,0),(119,7.5,159),8,1.5)
    p.slab(OXIDE,(0,37,-11),(49,4,81),21,.94)
    p.slab(SATIN,(0,39,-11),(45,5,77),20,1)
    # Sunken arc of the finger rest, burnished in the middle.
    u=p.q(20,11,5)
    v=p.q(15,7,3)
    p.skin(COLD,lambda a,b:((a-.5)*41,41+5.1*(2*a-1)**2+1.4*(b-.55)**2,
                    (b-.5)*(57+9*sin(pi*a))-10),v,u,3.7)
    for s in SIGNS:
        x=32*s
        p.d(CAST,(x,37.6,53),9,4,n=(26,13,6))
        p.s("Light.Accept" if s==1 else "Enamel.Taillight",(x,39,53),(6.32,8.32,6.32),
            n=(20,10,6),m=(10,6,3))
    if p.far:return
    p.d(ANTHRACITE,(0,41.3,-14),5.52,2.04,n=(22,11,5))
    p.d(WARM,(0,42.2,-14),3.4,1,n=(18,10,5))
    p.d(INK,(0,42.7,-14),1.31,.43,n=(13,6,4),bevel=0)
    p.slab(ABS,(0,37.67,56),(28,.8,5),2,steps=2)
    for i in range(4):
        p.b(INK,(0,15.5+3.3*i,-78.59),(68,1.44,1.26),.45,steps=1)
    for s in SIGNS:
        p.r(ALU,(32*s,39.67,53),8,5.9,2,n=(23,12,5),bevel=.16)
        p.b(ABS,(56*s,21.51,0),(8,1.5,137),.35,steps=0)
        p.b(TREAD,(s*48,.77,0),(9,3,119),2,steps=1)
        for t in SIGNS:
            p.screw((s*48,37.74,t*69),3.18,Y,WARM)
            p.screw((s*34,.01,t*61),2.65,(0,-1,0),ALU)
    if p.near:
        p.border(PIT,(0,37.6,-11),53,85,24,.71,Y,n=5)
        for s in SIGNS:
            for j in range(7):
                p.slab(ANTHRACITE,(s*34,37.73,j*5-26),(7.8,.53,.81),.22,steps=1)
            rubs(p,(s*26,37.74,34),(13,4),COLD,Y,36*s,14)
            rubs(p,(s*45,37.76,-54),(11,6),WARM,Y,61*s,7)
        imprint(p,(0,37.79,-64),"08",6,OXIDE,Y,180,.121)
        p.curve("Paint.Garnet",[(1,41.5,-17),(.81,41.31,-22),(2.2,41.41,-27),(1,41.38,-31)],
                (.88,.281),k=12,n=6)



def p_bd1696fe(p):
    p.hero=(-29,30)
    p.focus((3,52,19),118,-13,37)
    white="China.Pearl"
    edge="China.Cobalt"
    art="China.Meadow"
    def print_on(profile,n,a,b,wrap,bands):
        marks=[None if i<a or i>b else abs((i-a)/(b-a)) for i in range(len(profile))]
        shell=p.l(white,O,profile,n=n,bands={**bands,**{j:art for j in range(a,b)}},uv=marks)
        for f in shell.faces:
            if f.mat==art:
                f.uv=tuple((u*wrap+.5,1-v if wrap==4 else v) for u,v in f.uv)
    if p.far:
        print_on([(33,0),(45,2),(73,13),(80,17),(80,20),(42,8),(25,6)],9,4,5,8,{})
        print_on([(21,5),(26,9),(35,21),(46,67),(42,67),(31,23),(23,13)],10,1,3,4,{})
    else:
        print_on([(27,2.8),(31,0),(38,0),(40,3.3),(53,4.2),(69,10),(76,14),(81,17),
                  (81,19),(79,20),(74,19.8),(69,17.1),(62,13.66),(55,11),
                  (45,8.7),(33,7),(27,6)],(67,26,9),9,14,8,{1:"Clay.Foot",7:edge})
        print_on([(16,7.7),(21,5.31),(24,5.31),(25,9),(24,12),(28,14),(31,17),
                  (35,24),(39,32),(41,43),(42.5,54),(44,62),(45.6,66.5),
                  (45,68),(43,68),(41,62),(39,55),(37,35),(32,24),(25,17),(15,15)],
                  (64,27,9),4,13,4,{1:"Clay.Foot",3:edge,13:edge,15:edge})
    p.curve(white,[(-40,57,0),(-77,75,0),(-77,40,0),(-55,32,0),(-49,30,0),
                   (-41,32,0),(-33,25,0)],(5.75,3.4),n=(13,7,3),k=(17,7,3))
    p.d("Glass.Amber",(0,41,0),38.8,11,n=(48,18,5))
    if p.near:
        p.t(edge,(0,55.36,0),39.5,.89,n=51,m=6)
        p.t("China.Ochre",(0,46.4,0),38,1.02,n=49,m=6)
        p.t("China.Ochre",(0,6.52,0),26.43,.63,n=46,m=6)
        p.curve(edge,[(-44,60,4.28),(-69,74,5.1),(-81,40,4.25),(-51,32,4.22)],
                (1.02,.83),k=26,n=6)
        for j in range(8):
            a,b=radial(j+3,18,29.4,1.42)
            p.s("China.Ochre",(a,6.51,b),(2.2,.87,.91+j*.143),n=8,m=4)
    with p.group((7,35,0),Z,-42.55):
        p.skin(COLD,lambda u,v:(7+11*(2*u-1)*(.13+.87*sin(pi*v)**.7),19+33*v,
                    -4.8*sin(pi*v)*(1-(2*u-1)**2)),(17,8,3),(12,5,3),1.33)
        p.hull(COLD,[(48,5,2,1,7,0),(58,4.6,2.9,1.4,7,1.7),(98,7,2,1,7,2.8),
           (130,12,2.4,1,7,2.2),(136,9,2.3,1,7,2.2),(138,3,1.5,.6,7,2.1)],
           steps=(4,1,0))
        if p.near:
            p.curve(WARM,[(7,59,3),(7,93,3.92),(7,111,4.24),(7,131,3.24)],
                   (.67,.91),k=16,n=7)



def note(p,path,width=.612,y=.994,color=INK):
    # A pen presses harder on its downstrokes. Each stroke just touches the paper.
    k=p.q(7,3,1)
    for i in range(0,len(path)-1,3):
        a,b,c,d=[(x,y,z) for x,z in path[i:i+4]]
        for j in range(k):
            x,_,z=bezier(a,b,c,d,j/k)
            u,_,v=bezier(a,b,c,d,(j+1)/k)
            length=hypot(u-x,v-z)
            if length<.02:continue
            w=width*(.91+.31*(v-z)/length+.071*cos(3*i+j))
            p.b(color,((x+u)*.5,y+.004*cos(i+j),(z+v)*.5),(length+w*.38,w,.049),0,0,
                  axis=Y,roll=atan2(z-v,u-x)*180/pi,steps=0)


def p_3722c162(p):
    p.hero=(10,61)
    p.focus((-2,1,-7),107,0,74)
    white="Paper.Ivory"
    rows=p.q(15,8,5)
    cols=p.q(26,14,7)
    # An enclosure between laminated stock, two pasted side seams, and a pointed flap.
    p.skin(white,lambda u,v:(174*(u-.5),.651,103*(.5-v)),rows,cols,.69,
           back="Paper.Return",edge="Paper.Fuzz")
    p.skin("Paper.Fold",lambda u,v:(172.9*(u-.5),.25,102.4*(.5-v)),rows,cols,.27,
           edge="Paper.Fuzz")
    p.skin("Paper.Fold",lambda u,v:((u-.5)*173,.132,51.1-(55-79*abs(u-.5))*v),
           p.q(6,4,2),cols,.23,edge="Paper.Cut")
    p.skin(white,lambda u,v:((u-.5)*173,.057,-50.92+(72-119*abs(u-.5)**1.25)*v),
           p.q(8,5,2),cols,.31,edge="Paper.Fuzz")
    if p.hi:
        # Clue
        note(p,[(-29,-9),(-21,-17),(-32,-20),(-40,-10),(-50,2),(-39,5),(-32,-1)],.66)
        note(p,[(-33,-1),(-29,-5),(-20,-19),(-24,-17),(-29,-15),(-34,5),(-26,-1)])
        note(p,[(-26,-1),(-21,-6),(-21,-9),(-22,-6),(-27,3),(-20,-1),(-18,-6),
                (-20,-1),(-19,1),(-15,-2)])
        note(p,[(-15,-2),(-5,-6),(-14,-11),(-15,-3),(-16,2),(-9,0),(-6,-3)])
        # One
        note(p,[(13,-13),(4,-7),(1,4),(11,0),(20,-5),(25,-19),(14,-15),
                (11,-15),(10,-11),(14,-10)],.64)
        note(p,[(17,-2),(24,-10),(22,-6),(20,0),(23,-5),(31,-11),(27,-4),
                (24,1),(29,0),(31,-2)])
        note(p,[(31,-2),(40,-7),(33,-11),(31,-3),(30,1),(36,1),(42,-3)],.51)
        if p.near:
            for s in SIGNS:
                rubs(p,(s*67,.994,-48.8),(5,1.04),"Paper.Fuzz",Y,2,7)
                rubs(p,(s*68,.994,32),(4.2,1.25),"Paper.Return",Y,86,11)
    def curl(x,y,z):
        w=1.44*(abs(x)/87)**3.71+.27*sin(.096*x+.027*z)+.18*cos(z*.153)
        w+=2.2*(max(0,(x-47)/40)*max(0,(z-33)/18))**2
        return x,y+max(0,w-.24),z
    for part in p.parts:part.transform(curl)



def p_c56d1976(p):
    p.hero=(27,16)
    p.focus((8,96,20),126,-37,14)
    gold="Tin.Malty"
    herb="Food.Crinkle"
    r=p.q(42,22,8)
    jar=[(26,1.5),(32,0),(41,0),(46,4),(47,10),(47.5,106),(46.5,111),
              (41,118),(40.6,130),(37.9,130),(37.6,119),(43,106),(43.3,10),(39,5),(26,4)]
    profile=jar if p.near else [jar[j] for j in (2,4,5,7,8,9,11,13)]
    p.l("Glass.Preserve",O,profile,n=r)
    p.l("Water.Brine",O,[(38,4.26),(43.55,9),(43.6,105),(41,108),(37,106.8)]
        if p.hi else [(40,4.4),(44,104),(39,108)],n=(37,18,8))
    # The skins have irregular longitudinal facets and a seam at the blossom end.
    for j in range(6 if p.hi else 4):
        a=TAU*j/(5 if p.hi else 4)
        d=27 if p.hi and j!=5 else 1 if j==5 else 22
        x,z=radial(j,5 if p.hi else 4,d)
        h=1+.062*cos(3*j)
        size=1+.087*sin(7*j)
        def crinkle(k,i,b,r,y):
            if k==0 or k==len(prof)-1:return r*size,y*h
            return (size*r*(1+.084*sin(3*b+j+y*.033)+.047*sin(7*b+y*.071)),y*h)
        with p.group(O,Y,57.3*a):
            sec=[(4,2),(9,4),(12,9),(13.35,19),(13.32,36),(12.3,61),
                 (13.47,83),(11.2,94),(9.82,100),(6,104),(2,105)]
            prof=sec if p.near else sec[::2] if p.mid else [(7,3),(13,21),(13,86),(7,102)]
            piece=p.l(herb if j%2 else "Food.Dill",(0,0,d),prof,n=(17,10,5),shape=crinkle)
            piece.transform(lambda x,y,z:(x+4*sin(y*.047+j*.6),y,z+2.15*cos(y*.059+j)))
            if p.near:
                for i in range(4):
                    tip=piece.vertices[17*(i+3)]
                    p.s("Food.Dill" if j%2 else herb,add(tip,(0,0,-.95)),
                        (1.41,2.18,1.87),n=7,m=4)
    p.d(gold,(0,132,0),43.6,12.8,n=(48,24,8))
    def label(u,v):
        a=(u-.5)*3.22
        r=47.17+.43*v+.65*u**14
        return (r*sin(a),37.2+43.1*v+.82*cos(a*1.66),r*cos(a))
    m,w=p.q(6,3,2),p.q(42,20,7)
    p.skin("Print.Dill",label,m,w,.73,back="Paper.Return",edge="Paper.Cut",
           uv=[(j/(w-1),1-i/(m-1)) for i in range(m) for j in range(w)])
    if p.far:return
    p.r("Glass.Preserve",(0,119,0),43,39,3,n=(37,17,7),bevel=0)
    p.t(gold,(0,126.6,0),43.5,1.72,n=(42,20,8),m=(7,4,3))
    p.t(gold,(0,138.4,0),35,1.3,n=(39,16,6),m=(6,3,3))
    if p.near:
        for j in range(38):
            with p.group(O,Y,360*j/38):
                p.b(gold,(0,131,43.61),(2.4,5.97,1.25),.48,.2,steps=1)
        rubs(p,(15,138.4,11),(28,4),TIN,Y,-42,8)
        rubs(p,(-13,138.4,4),(23,11),TIN,Y,9,13)
        p.r(TIN,(0,138.2,0),21.6,21.12,1.1,n=39,bevel=0)



def p_15ae470f(p):
    p.hero=(24,12)
    p.focus((-137,706,88),1630,-10,7)
    lining="Plaster.Rim"
    chalk="Stone.Chalk"
    p.b(lining,(0,763,-52),(2592,1526,107),12,3)
    p.b(ALU,(0,760,20),(2314,1301,60),14,6)
    face=p.b("Paint.Slate",(0,756,57),(2250,1230,24),7,3)
    stamp(face,"Slate.Seminar",(0,756,0),2250,1230)
    p.b(ALU,(0,113,121),(2326,39,191),8,4)
    if p.far:return
    for s in SIGNS:
        p.b(WARM,(s*1141,756,54),(37,1284,59),9,3,steps=2)
        p.b(COLD,(s*899,1415,38),(94,105,77),9,3,steps=2)
        p.b(ANTHRACITE,(s*898,1444,73),(53,21,18),7,steps=1)
        p.b(PIT,(s*1004,229,-102),(141,18,19),4,steps=1)
    p.b(ALU,(0,1392,57),(2302,42,54),11,steps=2)
    p.b(WARM,(0,134,206),(2321,49,19),6,steps=2)
    p.b("Felt.Soil",(464,156,131),(236,52,98),11,5,steps=2)
    p.b("Timber.Birch",(462,189,132),(249,31,117),7,4,steps=2)
    p.rod(chalk,(-817,148,104),(-663,147,127),16.5,n=(14,7,4))
    p.rod("Paper.Saffron",(-372,146,125),(-302,145,108),14,n=(14,7,4))
    if p.near:
        for s in SIGNS:
            for j in range(3):
                p.screw((s*1144,206+j*541,83),10,Z,COLD)
            p.screw((s*896,1444,82),7,Z,ALU)
            p.b(CAST,(s*1154,148,131),(27,49,167),6,2,steps=1)
            rubs(p,(s*977,1389,84),(112,19),PIT,Z,0,11)
        # Sand-coloured masonry courses appear beyond the metal returns.
        for j in range(12):
            for s in SIGNS:
                p.b("Stone.Plaster",(s*1224,53+128*j,1.66),(131,9,8),2,steps=1)
        for i in range(17):
            x=p.rng.uniform(-697,-311)
            z=p.rng.uniform(88,177)
            p.s(chalk,(x,132,z),(3+4*sin(i)**2,3,3.2),n=7,m=3,warp=.064)
        for j in range(6):
            p.b("Cloth.Felted",(373+35*j,153,178),(26,46,14),4,steps=2)
        rubs(p,(-593,133.12,215.53),(326,34),CAST,Z,3,14)
        rubs(p,(379,204.44,117),(93,37),"Timber.Ash",Y,-21,9)



def p_eb77f025(p):
    p.hero=(24,20)
    p.focus((15,96,24),434,-23,24)
    case="Hide.Charred"
    nickel=WARM
    p.slab(case,(0,31,0),(527,62,319),37,9)
    p.slab("Hide.Oxblood",(0,17,0),(530,26,322),35,6)
    p.slab("Cloth.Plum",(0,63,-10),(496,19,281),26,5)
    with p.group((0,63,-129),X,-6.5):
        p.b(case,(0,239,-134),(526,388,48),35,11)
        p.b("Hide.Oxblood",(0,241,-110),(510,369,16),33,4)
        p.b("Glass.Silvered",(0,241,-99),(377,243,14),18,3)
        if p.hi:
            p.border(nickel,(0,241,-93),382,250,23,6,steps=(6,3,1))
            p.bolts(0,243,-158,445,308,6,axis=BACK)
            lamps=[(s*220,105+j*67) for s in SIGNS for j in range(5)]
            lamps+=[(67*j,398) for j in range(-3,4)]
            lamps+=[(70*j,95) for j in range(-2,3)]
            for i,(x,y) in enumerate(lamps):
                if i in (4,9):continue
                p.d(ANTHRACITE,(x,y,-97),21.9,14,Z,n=(12,7,4),bevel=0)
                p.l("Light.NeonMilk" if i in (2,11) else "Light.Room",
                    (x,y,-91),[(11,-4),(12,1),(19,9),(21,15),(19,23),(13,32),(6,35),(0,36)]
                    if p.near else [(12,-1),(21,14),(17,27),(4,36)],Z,n=(13,7,4))
            if p.near:
                for j in range(3):
                    rubs(p,(-160+124*j,150+81*j,-92.01),(81,21),"Glass.Halo",Z,36,6)
        else:
            for j in range(-2,3):
                p.d("Light.Room",(86*j,401,-94),22,24,Z,n=5,bevel=0)
    for s in SIGNS:
        p.b(nickel,(171*s,41,156),(48,37,19),4,steps=2)
        if p.hi:
            p.b(ANTHRACITE,(s*171,45,166),(23,21,12),3,steps=1)
            p.d(COLD,(s*173,63,-146),13,94,X,n=(12,7,3),bevel=0)
    if p.far:return
    p.d(ABS,(-139,83,38),59,23,n=(27,13,5),bevel=0)
    p.d("Organic.Blush",(-139,96,38),49,11,n=(25,12,5),bevel=1)
    p.r(nickel,(-139,95,38),56,48.4,8,n=(30,12,6),bevel=0)
    for j in range(3):
        x=71+46*j
        p.d(ABS,(x,101,-32),18,62,n=(19,9,6),bevel=0)
        p.d(COLD,(x,136,-32),15,23,n=(16,9,4),bevel=1)
        p.l((WINE,RED,"Paint.Aubergine")[j],(x,142,-32),[(11,-2),(11,14),(8,32),(4,36)],
            n=(16,8,5),shape=lambda k,i,a,r,h:(r,h+sin(a)*r*.6*(k>1)))
    p.d("Timber.Ebony",(34,82,79),10,167,X,n=(16,8,4))
    p.d(ALU,(111,82,79),12,45,X,n=(14,8,4),bevel=0)
    p.l("Fur.Coffee",(126,82,79),[(11,-3),(13,8),(19,33),(22,51),(17,62),(4,67)],X,n=(21,10,5))
    if p.near:
        p.border("Hide.Piping",(0,62,-4),507,291,34,5.5,Y,n=6,steps=5)
        p.d("Resin.Cream",(-37,99,-43),37,57,n=24)
        p.d(COLD,(-37,131,-43),39,14,n=24)
        for i in range(21):
            p.s("Organic.Blush",(-82+16*sin(i*1.366),72.33,6+i*2.85),
                (1+.6*sin(i),1,.85+.51*sin(3*i)),n=6,m=3)
        rubs(p,(58,38,159.44),(106,24),"Hide.Pullup",Z,-11,13)



def p_5fc89261(p):
    p.hero=(21,14)
    p.focus((0,16,5),34,5,28)
    steel="Steel.Spun"
    # One turning from tip to spindle. Tiny tool tracks catch the rim light.
    profile=[(.46,0),(.77,.18),(.97,.62),(1.37,1.66),(2.24,3.52),(3.46,5.52),
             (4.91,7.17),(7.1,8.95),(9.71,10.15),(13.83,11.24),(16.36,11.69),
             (17.46,11.95),(17.94,12.14),(18.22,12.47),(18.18,12.65),(18.03,12.81),
             (17.6,12.96),(16.94,13.09),(15.28,13.28),(11.16,14.09),(8,15.13),
             (6.11,16.25),(4.73,17.59),(3.87,19.22),(3.09,21.75),(2.54,24.58),
             (2.19,28.7),(1.88,34.61),(1.63,39.9),(1.58,40.41),(1.3,40.71),(.81,40.81)]
    if p.mid:
        profile=[profile[i] for i in (0,2,4,5,6,7,9,12,14,16,18,19,20,21,22,24,26,28,30,31)]
    if p.far:
        profile=[profile[i] for i in (0,4,6,8,12,15,19,22,25,29,31)]
    top=p.l(steel,O,profile,n=(92,39,16),crease=62)
    mottled(top,lambda x,y,z:(.081+.08*sin(x*2+z)*cos(y*1.81)+.52*(y<2.25)+
            .32*exp(-((y-12.7)/.23)**2)*abs(sin(x*.59))+.17*exp(-((y-30)/4)**2)),
            (.49,.46,.41))
    if p.near:
        for i in (1,3,13,15,20,27):
            for f in top.faces[i*92:(i+1)*92]:f.tint=(.94,.946,.95)



def p_3f45e201(p):
    p.hero=(-19,19)
    p.focus((5,44,23),79,11,13)
    # The fumed core meets the clear outer marble at the flat pontil.
    p.s("Glass.Marble",(0,42,0),(42,42,42),n=(62,33,12),m=(36,18,7),foot=.013)
    k=p.q(32,16,7)
    profile=[(3.71,-.017)]
    for i in range(1,k):
        a=-pi/2+pi*i/k
        if i==1:continue
        profile.append((38.86*cos(a),42+38.86*sin(a)-3.29*max(0,-sin(a))**9))
    profile.append((0,80.86))
    glow=p.l("Glass.Veil",O,profile,n=(61,30,11),start=pi,uv=True,crease=69)
    for f in glow.faces:
        if len(f.ids)>4:f.uv=tuple((.5+.004*x/5,.984+.003*z/5) for x,y,z in (glow.vertices[i] for i in f.ids))
    if p.near:
        for j in range(16):
            a=j*.922
            h=42+23*sin(j*1.25)
            r=sqrt(38.86**2-(h-42)**2)
            d=.501+.43*sin(j*3.31)**2
            p.s("Light.Ivory",(r*sin(a),h,r*cos(a)),(d,d,d),n=7,m=4)



def p_4305bb2f(p):
    p.hero=(27,21)
    p.focus((18,55,20),211,-14,37)
    mat="Gauze.Fuchsia"
    binding="Gauze.Binding"
    cloth="Paper.Fuzz"
    n,m=p.q(45,22,16),p.q(31,16,7)
    def cast(t,a,d):
        r=53.2-19.7*t+6.8*exp(-((t-.97)/.084)**2)
        wave=(.86*cos(10*pi*t+a)+.46*cos(24*pi*t-3*a)) if p.hi else 0
        rollover=(.84+sin(a*3+.53))*1.52*(abs(t-.47)*2)**3.1
        h=r+d+.82*sin(3*a+5*t)+wave
        x=290*(t-.5)+6.13*t**7*cos(a+.7)+1.91*rollover
        return (x,max(0,r+h*cos(a)-1.2),.931*h*sin(a)+4*sin(3.6*t))
    # Five diagonal turns and soft rolled cotton at either end, around an open lumen.
    outside=[(0,-2),(.008,0)]+[(.021+.958*i/m,0) for i in range(m+1)]+[(.992,0),(1,-2)]
    inside=[(1.007,-4),(.992,-8)]+[(1-j/p.q(9,5,2),-8.5)
            for j in range(1,p.q(9,5,2))]+[(.009,-8),(-.009,-5)]
    if p.far:outside=[(i/m,0) for i in range(m+1)];inside=[(1,-8),(.5,-8),(0,-9)]
    rings=[[cast(t,j*TAU/n,d) for j in range(n)] for t,d in outside+inside]
    outer=len(outside)
    wrap=closed_loft(p,cloth,rings,crease=46,bands={j:mat for j in range(outer-1)})
    for k in range(outer-1):
        for j in range(n):
            f=wrap.faces[k*n+j]
            f.uv=((outside[k][0],j/n),(outside[k][0],(j+1)/n),
                  (outside[k+1][0],(j+1)/n),(outside[k+1][0],j/n))
    floor=p.q(1.6,1.7,3.7)
    wrap.transform(lambda x,y,z:(x,max(y,floor) if abs(x)<121 else y+.53*max(0,2*floor-y),z))
    if p.far:return
    for t in (.011,.986):
        p.wire(binding,[cast(t,j*TAU/n,-1.1) for j in range(n)],1.59,n=(7,4,3),closed=True)
        p.wire("Cloth.Linen",[cast(t,j*TAU/n,-5.2) for j in range(n)],3.88,n=(7,4,3),closed=True)
    if p.near:
        for i in range(5):
            p.wire(binding,[cast((i+.94-j/71)/5.04,j*TAU/72,.11)
                    for j in range(69)],.89,n=5)
        for j in range(13):
            a=.38+j*.1
            p.wire("Paper.Fuzz",[cast(t,a+t,.66) for t in (.005,.019+.004*cos(j),.028+.006*sin(j))],
                   .48,n=4)
    for part in p.parts[1:]:part.transform(lambda x,y,z:(x,max(y,floor+.34*y+1.08),z))



def p_b1c54378(p):
    p.hero=(-26,17)
    p.focus((48,346,32),419,-21,26)
    coat="Wool.Chestnut"
    binding="Hide.Lining"
    # Open the heavy coat to show canvas webbing riveted to the lining.
    shell=garment(p,coat,[(0,0,4,297,46),(148,4,3,303,54),(328,-3,6,253,47),
        (566,0,9,265,55),(632,1,7,210,43),(669,0,0,89,38)],
        n=(30,16,6),steps=(3,2,1),fold=.053,base=True)
    p.b(binding,(0,313,53),(421,456,21),24,5)
    for s in SIGNS:
        section(p,coat,[(25,s*386,-72,57,45),(286,s*318,-69,65,48),
                (491,s*268,-19,72,58),(592,s*224,-6,63,60),(622,s*183,2,42,40)],
                n=(19,12,5),m=(3,2,1),power=.72)
        section(p,"Hide.Porter",[(0,s*279,49,69,17),(139,s*271,53,83,22),
                (330,s*249,47,73,27),(530,s*239,52,65,33),
                (605,s*174,39,64,27),(642,s*91,23,62,31)],
                n=(19,12,5),m=(2,1,1),power=.69)
    for part in p.parts:part.transform(lambda x,y,z:(x,0 if y<9 else y,z))
    if p.far:
        p.b(ALU,(0,318,84),(327,418,62),9,steps=0)
        return
    p.b("Cloth.Vest",(0,319,68),(353,439,17),14,steps=2)
    for s in SIGNS:
        p.curve("Hide.Piping",[(s*203,555,69),(s*148,545,87),(s*108,608,83),
                (s*93,642,51)],(23,19),n=(10,6,4),k=(13,8,3))
        with p.group((s*379,57,-67),Z,s*11):
            p.b(binding,(s*379,57,-67),(127,75,102),13,6,steps=2)
            p.d("Resin.Horn",(s*395,64,-16),12,6,Z,n=(12,7,4),bevel=0)
        if p.near and s>0:
            for i in range(4):
                p.d("Resin.Horn",(242,111+108*i,77),14,29,Z,n=11,bevel=1)
                p.d(WARM,(242,111+108*i,91),6,5,Z,n=8,bevel=0)
    for j in range(3):
        y=178+j*141
        for i in range(4):
            x=81*(i-1.5)
            p.b("Steel.Spun",(x,y,84),(73.6,132,29),8,5,
                roll=.51*sin(3*i+j),steps=(2,1,0))
            if p.near:
                if (i+2*j)%3==0:
                    imprint(p,(x,y+34,98.52),"999",12,ANTHRACITE,Z,0,.102,.82)
                rubs(p,(x+3,y-42,98.51),(45,19),ALU,Z,21,3)
        p.b("Hide.Piping",(0,y-5,99),(382,31,7),3,2,steps=(2,1,0))
        for s in SIGNS:
            p.b("Hide.Charred",(s*179,y-5,83),(31,41,42),4,steps=1)
            p.d(WARM,(s*179,y-5,104),9,7,Z,n=(10,6,4),bevel=0)
        if p.near:
            for i in range(9):
                p.b(STITCH,(-143+36*i,y+4,102.49),(24,1.46,.93),.24,steps=0)



def p_96074e19(p):
    p.hero=(33,11)
    p.focus((66,1503,44),766,39,26)
    nut="Veneer.Nut"
    rail="Timber.Handle"
    # A wooden tripod with paired sliding cheeks and an integral winding box.
    for j in range(3):
        with p.group(O,Y,120*j+180):
            def leg(y,x=0):return (x,y,617-.413*y)
            p.d(ANTHRACITE,(0,16,605),39,32,n=(16,8,4))
            if p.far:
                p.beam(rail,leg(15),leg(1286),79,52)
                continue
            long_grain(p.beam(rail,leg(12),leg(988),45,43),721,124)
            for s in SIGNS:
                long_grain(p.beam(rail,leg(477,38*s),leg(1276,38*s),31,48),812,144)
            with p.group(leg(556),X,-22):
                p.b(CAST,leg(556),(122,74,68),6,steps=1)
                p.d(WARM,add(leg(556),(0,0,34)),14,37,Z,n=(12,7,4),bevel=0)
            p.d(CAST,leg(1248),33,156,X,n=(13,7,4),bevel=0)
            p.b(ANTHRACITE,leg(1228),(129,119,81),11,steps=1)
            if p.near:
                p.b(PIT,leg(91),(54,121,54),4,roll=0,steps=1).transform(
                    lambda x,y,z:(x,y,z-.413*(y-91)))
                p.rod(PIT,leg(502,-64),leg(502,64),7,n=8,bevel=0)
                p.d(ALU,leg(495),19,109,X,n=11,bevel=0)
                for s in SIGNS:
                    p.d(WARM,add(leg(1248),(s*77,0,0)),21,13,X,n=6)
    p.d(CAST,(0,1286,0),165,72,n=(27,16,7))
    p.slab(PIT,(0,1338,0),(334,61,324),29,7)
    p.b(nut,(0,1529,0),(327,354,331),16,9)
    for y in (1372,1693):
        p.slab(ANTHRACITE,(0,y,0),(341,34,341),17,4)
    p.b(COAL,(0,1538,166),(218,209,22),25,5)
    p.l(OXIDE,(0,1538,0),[(89,164),(88,191),(67,200),(58,222),(57,262),
            (73,277),(79,323),(75,328),(56,328),(55,306)] if p.hi else
           [(78,163),(57,242),(72,325)],Z,n=(32,14,7),bands={1:WARM,3:PIT,6:WARM,8:CAST})
    p.d(WARM,(202,1517,-39),39,102,X,n=(22,11,6))
    p.beam(COLD,(242,1528,-46),(242,1401,53),29,19)
    p.d(nut,(309,1410,49),23,142,X,n=(22,11,6))
    if p.far:return
    p.s("Glass.Obsidian",(0,1538,304),(56,56,15),n=(24,12,6),m=(10,6,3))
    p.b("Timber.Walnut",(0,1527,-162),(289,241,27),16,4,steps=2)
    p.d(WARM,(0,1577,-180),51,37,Z,n=(19,9,5))
    p.d(COAL,(0,1577,-209),32,53,Z,n=(18,9,4))
    p.d("Glass.Mirror",(0,1577,-235),23,4,Z,n=(15,8,4))
    p.d(ANTHRACITE,(164,1517,-39),59,29,X,n=(19,8,4))
    for s in SIGNS:
        p.b(PIT,(146*s,1528,159),(34,314,24),3,steps=1)
        p.b(PIT,(147*s,1528,-160),(35,315,24),3,steps=1)
        p.b(OXIDE,(s*163,1528,-133),(13,323,17),2,steps=1)
    if p.near:
        p.r(ALU,(0,1538,327),69,65,6,Z,n=33,bevel=0)
        p.b("Timber.Willow",(0,1641,177),(102,31,6),2,steps=1)
        imprint(p,(0,1641,180.14),"35",18,COAL,Z,0,.133,1)
        p.bolts(0,1528,171,293,251,8,axis=Z)
        p.bolts(0,1528,-172,293,260,7,axis=BACK)
        for y in (1444,1614):
            hinge(p,(163,y,-96),63,49,WARM,X)
        latch(p,(164,1597,104),21,metal=WARM,axis=X)
        p.d(WARM,(372,1410,49),26,14,X,n=14)
        p.d(ALU,(242,1518,-42),19,41,X,n=7)
        rubs(p,(-53,1690,170.49),(109,19),PIT,Z,2,8)



def p_bd482392(p):
    from batches.b13 import p_bd482392 as last
    # Keep the shaped insole, heel opening and bow. Fit a mesh toe and bonded overlays.
    last(p)
    p.hero=(-32,24)
    p.focus((-52,64,39),196,-24,30)
    upper=p.parts[1]
    sole=p.parts[0]
    p.parts[:]=[part for i,part in enumerate(p.parts)
                if (not p.hi or i not in (5,6,7,8,9,10,11,12)) and part.mat!="Alloy.Foxed"]
    p.stock.update({"Hide.Raw":"Sport.EVA","Rubber.Case":TREAD,"Cloth.Jersey":"Sport.Mesh",
        "Hide.Porter":"Sport.Silver","Cloth.Ranch":"Sport.Mesh","Cloth.Night":"Sport.Mesh",
        "Cloth.Binding":"Sport.Blue","Cloth.Strap":"Sport.Blue","Cloth.Duck":"Cloth.Muslin",
        "Cloth.Wool":"Sport.EVA","Rubber.Fretted":TREAD})
    for part in (sole,upper):
        for j,rgb in enumerate(part.colors):
            part.colors[j]=tuple(.4+.6*u for u in rgb)
    if p.hi:
        for s in SIGNS:
            p.curve("Sport.Silver",[(-87,48,s*34),(-42,65,s*32),(3,89,s*26),(32,100,s*22)],
                    7.55,n=(8,5,4),k=(17,7,4))
            with p.group(scale=(1,1,s)):
                with surface_print(p,upper,0):
                    p.skin("Sport.Blue",lambda u,v:(-104+170*v,
                         39+19*v+26*v**4+6*sin(v*TAU+.8)+(u-.5)*(4+13*v+6*sin(pi*v)),.12),
                         (27,11,5),2,3.47)
                    p.skin("Sport.Silver",lambda u,v:(-51+144*v,
                         33+35*v**2+8*sin(v*TAU+.56)+(u-.5)*(6+6*v),.27),
                         (22,9,3),2,3.38)
                    p.skin("Sport.Blue",lambda u,v:(74+43*v-6*(u-.5),
                         59+9*v-7*sin(pi*v)+(u-.42)*(2+36*sin(pi*v)**.72),.26),(12,5,3),2,4.7)
                    if p.near:
                        p.skin("Sport.Silver",lambda u,v:(42+42*v-19*u,
                             36+26*u+47*v,.61),(10,5,3),2,3.2)
        if p.near:
            for i in range(5):
                x=-70+i*18.2
                y=59.1+i*8.8
                for s in SIGNS:
                    w=unit((0,.8,.6*s))
                    pt=(x,y+3.54,s*(33-2*i))
                    p.d("Sport.Blue",pt,4.31,4.2,w,n=9,bevel=0)
                    p.r("Sport.Silver",add(pt,mul(w,2.17)),4.39,2.34,1.47,w,n=9,bevel=0)
    for part in p.parts:
        part.transform(lambda x,y,z:(x,y*(.91+.057*(x+151)/303)+
                       9*max(0,(-123-x)/28)**2, z*(.949+.021*cos(x*.019))))



def p_243414ee(p):
    p.hero=(24,14)
    p.focus((-46,62,57),268,-33,26)
    felt="Felt.Oat"
    binding="Cloth.Linen"
    n=p.q(64,32,12)
    # Cattleman's crown with longitudinal trough and pinched shoulders.
    def crown(a,r,y):
        x,z=r*sin(a),r*1.158*cos(a)
        t=max(0,min((y-65)/60,1))
        y-=t*t*(23*exp(-(x/24)**2)+6.1*cos(2*a)*min(1,r/59))
        x*=1-.114*t*max(0,cos(a))-.08*t*exp(-((cos(a)-.61)/.22)**2)
        return x+1.6*sin(.04*z)*t,y,z-7*t
    def brim(a,r,y):
        t=max(0,(r-89)/84)
        x,z=r*sin(a),r*1.141*cos(a)
        bend=69*abs(sin(a))**4.2-36*max(cos(a),0)**2.1-26*max(-cos(a),0)**3
        h=max(0,21+(bend+2.91*sin(3*a+.7)+2.3*sin(5*a-.08))*t**1.59)+(-3 if r>155 and y<-2 else y)
        return (x*(1-.089*t*t),h,z)
    inner=[(6,134),(46,135),(63,132),(71,125),(74,107),(80,66),(84,38),(85,20)]
    body=[(92,32),(91,42),(88,63),(83,97),(78,121),(75,132),
          (69,138),(61,141),(49,142),(26,142),(11,141),(6,140)]
    rim=[(88,-2.4),(99,-3),(116,-3.5),(141,-3),(161,-2.5),(171,-2.2),
         (174,-.65),(174,1.3),(171,3.1),(160,3.1),(141,2.86),(116,2.15),(99,2.6),(94,7)]
    if p.mid:
        inner=[(r,h-4 if h>80 else h) for r,h in inner[::2]]+inner[-1:]
        body=body[::2]+body[-1:]
        rim=[(r,-3) for r in (97,124,147,160,172)]+[(r,3) for r in (172,160,147,124,97)]
    if p.far:
        inner=[(7,122),(62,115),(82,22)]
        body=[(94,32),(68,142),(9,141)]
        rim=[(108,-3),(159,-3),(173,-3),(173,3),(159,3),(108,3)]
    rings=[[fn(j*TAU/n,r,h) for j in range(n)]
           for fn,prof in ((crown,inner),(brim,rim),(crown,body)) for r,h in prof]
    hat=p.loft(felt,rings,crease=51)
    mottled(hat,lambda x,y,z:.31*exp(-((y-40)/13)**2)*exp(-((hypot(x,z*.86)-91)/8)**2)
               +.11+.15*sin(x*.11)*cos(z*.031),(.56,.431,.36))
    def loop(r,y):
        return [crown(TAU*j/n,r,y) for j in range(n)]
    closed_loft(p,"Hide.Porter",[loop(87,34),loop(94,35),loop(91,56),loop(86,54)])
    if p.far:return
    p.wire(binding,[brim(j*TAU/n,173,1) for j in range(n)],2.57,n=(7,4,3),closed=True)
    p.wire("Hide.Lining",loop(84,31),4.1,n=(7,4,3),closed=True)
    p.b("Hide.Porter",(-61,46,81),(42,23,7),3,axis=(-.75,0,.661),steps=2)
    p.b(WARM,(-65,46,85),(25,22,8),3,axis=(-.75,0,.661),steps=2)
    if p.near:
        p.b("Hide.Tobacco",(-68,46,88),(18,15,6),1,axis=(-.75,0,.661),steps=2)
        for i in range(43):
            a=i*TAU/43
            p.rod("Cloth.Binding",crown(a,92,50),crown(a+.077,92,50),.86,n=5,bevel=0)
        for s in SIGNS:
            for j in range(3):
                a=s*(1.44+.101*j)
                t=crown(a,84,91+(j%2)*8)
                p.d("Timber.Incision",t,3.42,6.8,unit((s,0,cos(a))),n=9,bevel=0)



def p_853f1e20(p):
    p.hero=(14,63)
    p.focus((2,2,1),104,-5,72)
    rows,cols=p.q(23,12,5),p.q(19,10,5)
    p.skin("Paper.Ivory",lambda u,v:((u-.5)*88,.45,(.5-v)*107),
           rows,cols,.87,edge="Paper.Fuzz",back="Paper.Return")
    p.skin("Paper.Carbon",lambda u,v:((u-.5)*83,.017,37-87*v),
           rows,cols,.28,edge="Paper.Fuzz")
    p.skin("Paper.Tide",lambda u,v:((u-.5)*84,.024,50-11*v),
           p.q(5,3,2),cols,.49,edge="Paper.Fuzz")
    for mat,z0,z1,h in [("Film.Vacancy",-48,11.27,p.q(16,8,4)),
                         ("Film.Instant",11.26,32,p.q(7,4,2))]:
        photo=p.skin(mat,lambda u,v:((u-.5)*79.5,.939,z1-(z1-z0)*v),h,cols,.267,
              back="Paper.Carbon",edge="Paper.Fuzz",
              uv=[(j/(cols-1),1-i/(h-1)) for i in range(h) for j in range(cols)])
        mottled(photo,lambda x,y,z:.28+.17*sin(.043*x+.07*z),(.71,.86,.77))
    if p.hi:
        # Felt-tip reminder on the wide margin.
        def pen(path,w=.56):note(p,path,w,.889)
        pen([(-24,39),(-21,34),(-30,36),(-30,39),(-32,42),(-23,42),(-25,45),
             (-26,49),(-32,47),(-32,45)],.71)
        pen([(-17,36),(-21,41),(-25,51),(-17,45)])
        pen([(-23,41),(-20,41),(-18,40),(-15,40)])
        pen([(-13,43),(-17,40),(-22,50),(-16,46),(-13,44),(-11,38),(-14,45),
             (-15,48),(-12,46),(-10,44)])
        pen([(-9,41),(-12,47),(-8,48),(-5,42),(-6,46),(-10,52),(-12,50),
             (-14,48),(-7,47),(-3,44)])
        pen([(2,46),(8,34),(11,36),(4,42),(9,39),(11,41),(9,44),(7,47),(11,45),(13,43)])
        pen([(13,43),(20,40),(14,39),(13,43),(12,47),(17,46),(19,42)])
        pen([(18,45),(20,41),(21,39),(24,41)])
        pen([(23,44),(31,40),(26,39),(24,42),(22,47),(31,44),(34,41)])
    if p.near:
        for i in range(7):
            p.slab("Alloy.File",(-31+3*i,-.12,31),(.94,.1,3.28),.06,steps=1)
        rubs(p,(18,1.074,-33),(8,1.8),"Paper.Tide",Y,-48,6)
        rubs(p,(-29,.885,49),(7,1.31),"Paper.Fuzz",Y,-12,9)
        start=len(p.parts)
        for j,c in enumerate("MOTEL"):
            imprint(p,(-18+j*8.46,-.078,-8+sin(j*.44)),c,8.3+.34*sin(j),
                    "Paper.Aged",(0,-1,0),6.5*sin(j*2.44),.082)
        for stroke in p.parts[start:]:
            stroke.transform(lambda x,y,z:(x,-.139+(y+.08)*.34,z))
    def curl(x,y,z):
        h=2.11*(x/44)**4*(1+.28*sin(z*.096))+1.63*((z-11)/65)**6
        return (x,.29+y+max(0,h-.31),z)
    for part in p.parts:part.transform(curl)



def p_04a0b2c6(p):
    p.hero=(37,17)
    p.focus((83,269,18),328,45,25)
    metal=OXIDE
    enamel=COAL
    p.d(CAST,(0,13,0),109,26,n=(44,20,8))
    p.l(ALU,O,[(81,23),(78,31),(51,36),(33,51),(30,78),(27,91),(25,188),(36,193)]
          if p.hi else [(74,21),(35,56),(29,191)],n=(29,15,6))
    p.d(CAST,(0,201,0),48,53,n=(32,13,7))
    for s in SIGNS:
        p.b(metal,(0,242,s*57),(63,94,18),9,3,steps=(3,1,0))
    c=(0,279,0)
    with p.group(c,Z,-7.7):
        # Short, expanding barrel seen from the balcony.
        prof=[(22,-186),(22,-161),(29,-159),(31,-143),(34,-128),
              (44,-116),(49,-62),(50,31),(57,111),(64,153),(66,198),(64,218),
              (61,221),(54,221),(53,198),(49,186)]
        p.l(enamel,c,prof if p.hi else [(23,-184),(46,-94),(51,22),(65,178),(63,221)],
            X,n=(48,22,8),bands={2:PIT,4:WARM,9:ABS,12:ANTHRACITE,14:OXIDE})
        p.d(ABS,(-186,279,0),27,38,X,n=(24,13,5))
        p.r(CAST,c,56,44,49,X,n=(29,14,6),bevel=3)
        if p.hi:
            p.s("Glass.Obsidian",(193,279,0),(11,53,53),n=(29,15,5),m=(14,7,3))
            p.d("Glass.Scout",(-205,279,0),15,4,X,n=(24,13,5))
            p.r(WARM,(147,279,0),66,59,9,X,n=(38,15,6),bevel=1)
            p.r(GUN,(-84,279,0),51,45,29,X,n=(29,14,6),bevel=2)
            p.r(CAST,(-123,279,0),43,36,11,X,n=(29,14,6),bevel=2)
            if p.near:
                for i in range(33):
                    with p.group(c,X,360*i/33):
                        p.b(ANTHRACITE,(-84,329,0),(22,4,4),.51,steps=0)
                p.r(WARM,(215,279,0),57,51.6,6,X,n=44,bevel=0)
                p.r(EDGE,(221,279,0),59,55,1.4,X,n=42,bevel=0)
                p.s("Glass.Cornea",(202,279,0),(4.3,47,47),n=23,m=9)
                for i in range(19):
                    with p.group(c,X,7*i+12):
                        p.b("Paint.Dove",(-61,327.9,0),(13 if i%3 else 8,1.59,.95),steps=0)
    if p.far:return
    for s in SIGNS:
        p.d(PIT,(0,279,s*58),29,39,Z,n=(21,12,4))
        p.d(WARM,(0,279,s*77),16,8,Z,n=(16,9,4))
        p.d(COLD,(0,279,s*82),11,7,Z,n=6)
    p.rod(WARM,(-6,208,31),(-106,173,41),6.3,n=(12,7,4))
    p.d(CAST,(-112,173,41),21,16,Y,n=(21,9,5))
    p.d(TREAD,(-112,173,41),19,25,Y,n=(22,10,5))
    if p.near:
        p.r(CAST,(0,61,0),36,27,24,n=28)
        for j in range(6):
            x,z=radial(j,6,87)
            p.d(PIT,(x,26,z),11,7,n=10)
            p.d(WARM,(x,33,z),8,9,n=6)
        p.b(TREAD,(-112,177,41),(46,5,18),2,steps=1)



def p_27a809f5(p):
    p.hero=(28,14)
    p.focus((533,399,201),1096,-15,16)
    adobe="Earth.Adobe"
    base="Earth.Toe"
    pad=p.slab(base,(0,51,0),(3100,102,731),207,31,steps=(10,4,1))
    pad.transform(lambda x,y,z:(x,y,z+9*cos(.004*x)+4.92*sin(.003*x+z*.01)))
    for side in SIGNS:
        x=side*1023
        levels=[(76,723,586,88,x,-59),(231,661,531,56,x+7,-55),
                (722,636,497,39,x+12,-58),(1276,595,462,51,x+21,-54),
                (1537+side*19,557,423,61,x+31,-47),(1586+side*21,482,367,62,x+27,-51)]
        levels=[(y,w+311,d,r,px,pz) for y,w,d,r,px,pz in levels]
        if p.far:levels=levels[::2]+levels[-1:]
        wall=star_caps(p.hull(adobe,levels,steps=(6,3,0),bands={0:base},crease=55))
        wall.transform(lambda x,y,z:(x+7.8*sin(.017*z+.005*y),y+17*cos(.018*x-.014*z),z+9.71*sin(x*.017+.007*y)))
        mottled(wall,lambda x,y,z:.18+.43*exp(-((y-247)/219)**2)+.18*sin(.011*y+.035*x),
                (.68,.56,.45))
        for j in range(3 if p.hi else 1):
            y=370+310*j+side*13
            p.rod("Timber.Drift",(side*743,y,133),(side*756,y+12,298-j*17),23-j*2,n=(14,8,4))
        if p.hi:
            for i,mat in enumerate(("Cloth.Strap","Cloth.Flax","Sport.Blue")):
                p.t(mat,(side*751,380+13*side,243+12*i),26,7,Z,n=(14,10,4),m=(6,4,3))
                p.curve(mat,[(side*751,380+13*side,244+12*i),(side*(729-33*i),365,274),
                  (side*(756-16*i),268,235+19*i),(side*(703+11*i),192+19*i,277)],(7,4.11),n=(6,3,3),k=(12,5,3))
        if p.near:
            for i in range(11):
                a=p.rng.random()
                p.s(base if i%3 else adobe,(x-386+731*a,98,193+p.rng.randrange(94)),
                    (23+32*a,10+p.rng.randrange(25),19+8*cos(i)),n=9,m=4,warp=.07)
            for i in range(3):
                p.d("Timber.Ash",(side*756,382+side*13+i*310,297-i*17),18-2*i,5,Z,n=11,bevel=1)
    for j,mat in enumerate(("Canvas.Patch","Cloth.Flax","Sport.Blue") if p.hi else ("Canvas.Patch",)):
        path=[]
        for i in range(p.q(115,47,9)+1):
            t=i/p.q(115,47,9)
            a=t*TAU*12+TAU*j/3
            path.append(((2*t-1)*751,389-83*4*t*(1-t)+28*t-14+6*sin(a),258+5.8*cos(a)-23*sin(t*pi)))
        p.wire(mat,path,p.q(6.33,7.42,11.1),n=(6,4,4))



def p_4493404e(p):
    p.hero=(34,32)
    p.focus((25,44,41),114,8,18)
    blue="Resin.Azurite"
    dark="Resin.Ultramarine"
    key="Alloy.Lapis"
    p.b(blue,(0,42,-4),(84,84,77.2),3.2,1.76,steps=(10,4,1))
    p.b(dark,(0,42,34.54),(83,82.8,1.4),3,.44)
    # Radial correspondence from the rectangular lid to a real recessed triangular socket.
    cx,cy=12,59
    def angles(x,y):return atan2(y-cy,x-cx)
    def outline(poly):
        return [(angles(a,b),a,b) for a,b in poly]
    border=outline([(x,42+y) for x,y in rounded_rect(83.8,83.8,2.8,p.q(9,3,1))])
    inside=outline([(cx,cy+10.6),(cx-9.18,cy-5.3),(cx+9.18,cy-5.3)])
    theta=sorted([a for a,x,y in border+inside])
    def ring(poly,z,t=1):
        pts=[]
        for a in theta:
            u,v=cos(a),sin(a)
            hits=[]
            for i,(_,x,y) in enumerate(poly):
                _,b,c=poly[i-1]
                dx,dy=b-x,c-y
                if abs(dx*v-dy*u)<1e-8:continue
                l=((cx-x)*v-(cy-y)*u)/(dx*v-dy*u)
                if -.00001<l<1.00001:
                    d=(x+dx*l-cx)*u+(y+dy*l-cy)*v
                    if d>0:hits.append(d)
            r=min(hits)*t
            pts.append((cx+r*u,cy+r*v,z))
        return pts
    shell=[ring(border,35.06),ring(border,41.47),ring(border,42.58,.981),
           ring(inside,42.58,1.044),ring(inside,41.97),ring(inside,35.06)]
    if p.far:shell=[shell[i] for i in (0,2,3,5)]
    closed_loft(p,blue,shell,bands={3:dark,4:dark},crease=39)
    p.d("Glass.Obsidian",(cx,cy,35.11),10.4,1.12,Z,n=(24,12,5),bevel=0)
    # Matching octagonal key with a holed bow, milled shoulder and bevelled cuts.
    with p.group((64,0,0),Y,-10,(-6.79,0,0)):
        p.r(key,(64,3,-17),19,5,5.82,n=8,bevel=1.2,start=pi/8)
        cutout(p,[(-6,-7),(-5,-18),(6,-18),(6,-6),(4,1),(4,25),(1,29),
               (-3,29),(-5,27),(-4,20),(-5,18),(-5,2)],key,
               3.03,5.6,.039,(3,2,1),Y,(64,0,18))
        if p.hi:
            p.r(blue,(64,5.6,-17),15.5,6.01,1.62,n=8,bevel=.24,start=pi/8)
            p.d(dark,(64,3,3),10,6.42,Y,n=(16,8,4),bevel=.78)
            p.b(dark,(64,5.84,27),(2.3,.54,36),.43,steps=1)
            for s in SIGNS:
                p.rod(key,(64+s*3.25,5.7,8),(64+s*3.25,5.7,41),.87,n=(9,5,3))
        else:
            p.b(key,(64,3,3),(12,6,18),steps=0)
        if p.near:
            for j in range(6):
                p.b(key,(64,6.4,-3.8-j*1.26),(12-.64*j,.62,.7),.24,steps=1)
            p.r(dark,(64,6.13,-17),6.72,4.91,1.2,n=19,bevel=.23)
            rubs(p,(64,5.83,31),(4.6,2.21),COLD,Y,8,4)
    if p.near:
        rubs(p,(-26,8,42.588),(13,6),dark,Z,21,12)
        rubs(p,(3,51,42.585),(7,6),dark,Z,-64,6)
        rubs(p,(31,83.994,23),(12,3),dark,Y,88,12)
        for j in range(3):
            p.b(dark,(42,49+7*j,30),(1.36,2.54,5),.81,steps=2)



def p_c01ab4fb(p):
    p.hero=(-18,26)
    p.focus((-129,138,0),581,18,33)
    steel="Steel.Lancet"
    fuller=ANTHRACITE
    h=137
    # Deep hollow grind with a flat central field for punched lozenges.
    profile=[(-1,-.18),(-.74,-.89),(-.556,-1),(-.4,-.79),(.4,-.79),(.556,-1),
             (.74,-.89),(1,-.18),(1,.18),(.74,.89),(.556,1),(.4,.79),
             (-.4,.79),(-.556,1),(-.74,.89),(-1,.18)]
    stations=[(-279,63,13),(-243,63,13),(-211,58,11),(325,58,11),
              (369,57,11),(418,42,9),(558,1.23,.83)]
    if p.far:
        profile=[(-1,0),(-.57,-1),(.57,-1),(1,0),(.57,1),(-.57,1)]
        stations=stations[::3]
    panel=p.loft(steel,[[(x,h+y*r,z*d) for y,z in profile] for x,r,d in stations],crease=22)
    if not p.far:
        for i,f in enumerate(panel.faces[:-2]):
            f.mat={0:COLD,1:WARM,2:EDGE,3:fuller,4:ALU,5:WARM,6:COLD,
                   8:COLD,9:WARM,10:EDGE,11:fuller,12:EDGE,13:WARM,14:COLD}.get(i%16,steel)
    star_caps(panel)
    p.b(PIT,(-283,h,0),(49,274,68),6,4)
    p.b(ANTHRACITE,(-285,h,0),(84,105,83),9,5)
    p.l(CAST,(-278,h,0),[(30,-288),(39,-278),(39,-251),(29,-241),(22,-226),
           (20,-94),(28,-66),(28,-45),(36,-39),(37,3)] if p.hi else
            [(38,-287),(35,-243),(24,-226),(23,-63),(34,0)],X,n=(25,13,6))
    # The squared guard and low leather rest take the weight off the lower edge.
    p.b("Hide.Lounge",(276,32,0),(73,64,111),9,4)
    p.b("Hide.Piping",(276,66,0),(66,29,68),6,4)
    if p.far:return
    for side in SIGNS:
        for j in range(12):
            x=-190+44*j
            shape=[(x+21,h,side*8.9),(x,h+16,side*8.9),(x-21,h,side*8.9),(x,h-16,side*8.9)]
            if p.near:
                p.wire(CAST,shape,2.78,n=6,closed=True)
            elif side>0:p.wire(CAST,shape,2.78,n=4,closed=True)
        p.b(ALU,(-282,h+side*92,0),(64,26,71),3,steps=1)
        p.b(ANTHRACITE,(-285,h+side*120,0),(75,30,76),4,steps=2)
        p.d(WARM,(-287,h,side*43),35,13,Z,n=(8,8,4),bevel=4)
        p.d(ANTHRACITE,(-287,h,side*51),22,9,Z,n=4,bevel=0)
        if p.near:
            p.b(WARM,(-287,h,side*55),(14,14,4),2,roll=45,steps=2)
            for k in range(7):
                x=-164+68*k
                p.b(PIT,(x,h,side*8.68),(7.3,7.3,1.24),.5,roll=45,steps=1)
    p.d(WARM,(-547,h,0),42,17,X,n=(12,8,4))
    p.d(ALU,(-563,h,0),27,17,X,n=(12,8,4))
    if p.near:
        for i in range(13):
            p.r(GRIP,(-503+10.8*i,h,0),25,18,9,X,n=17,bevel=1.5)
        for x,r in ((-510,27),(-358,29),(-521,35),(-333,31)):
            p.r(WARM,(x,h,0),r,18,9,X,n=24,bevel=1.9)
        for s in SIGNS:
            for j in range(6):
                x=-143+79*j
                with surface_print(p,panel,0):
                    rubs(p,(x,h+38*s,0),(21,3),PIT,Z,2*s,3)
        p.b("Hide.Charred",(276,14,0),(77,21,101),6,steps=2)

