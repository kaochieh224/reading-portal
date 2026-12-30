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

