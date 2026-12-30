"""Art and design. Furniture, craft tools, film props and botanical specimens."""
from botany import *



def p_1ffcd760(p):  # Greenhouse orchid with arched raceme, dark notched lip and an aerial root
    p.hero=(24,16)
    p.focus((30,271,41),139,17,8)
    potter="Clay.Bisque"
    profile=[(38,0),(40,3),(40,8),(42,11),(52,69),(56,70),(58,72),(59,88),
             (58,90),(54,90),(53,85),(50,71),(46,38)]
    if not p.near:profile=[(38,0),(52,70),(58,71),(58,90),(53,90),(46,53)]
    jar=p.l(potter,O,profile,n=(39,20,6),bands={0:"Clay.Foot",1:"Clay.Foot"})
    if p.near:
        fret(jar,"Regolith.Chalk",.39,check=lambda x,y,z:y>=83 or y<12)
        p.t("Clay.Foot",(0,72,0),55.7,1.86,n=34,m=6)
    p.d(SOIL,(0,74,0),52,10,n=(28,15,5))
    base=(-7,75,0)
    stalk="Flora.Stalk"
    p.curve(stalk,[base,(-41,161,-9),(-43,339,-5),(37,278,23)],(4,2.3),
            n=(10,6,4),k=(26,15,4))
    for j,(a,h,r) in enumerate(((94,92,125),(-61,57,154),(181,120,97),(-14,34,121))):
        with p.group(base,Y,a):
            blade_leaf(p,[base,(-15,182,24),(12,123+h*.67,r*.71),(16,h,r)],52,
                       twist=.4-j*.18,tip=.58,grids=((16,7),(7,4),(3,2)))
    center=(37,278,26)
    p.s(stalk,center,(6,7,8),n=(13,7,4),m=(8,5,3))
    for j,(a,l,w) in enumerate(((-3,55,32),(128,49,28),(-123,50,27),(-69,58,53),(73,57,54),(181,34,34))):
        with p.group(center,Z,a):
            z=25 if j<3 else 28 if j<5 else 32
            petal="Flora.Throat" if j==5 else "Flora.Spotted"
            blade_leaf(p,[(37,278,z),(35,283,z+19),(41,278+l*.81,z+21),
                          (36,278+l,z+(6 if j!=5 else 27))],w,mat=petal,ripple=.81 if p.near else .38,
                       vein=False,cup=.15,twist=(.42 if p.near else .2)*sin(j),tip=.51,grids=((21,11),(7,4),(3,2)))
    if p.far:
        p.rod(stalk,(13,283,14),(55,341,13),2,n=4)
        p.s("Flora.Sepal",(55,341,13),(8,12,9),n=5,m=3)
    if p.hi:
        p.s("Flora.Throat",(37,278,41),(9,7,12),n=(20,10,4),m=(11,5,3),warp=.09)
        p.s("Organic.Gold",(37,275,51),(4.6,5,6),n=(14,7,5),m=(8,5,3))
        for i in range(2):
            p.curve(stalk,[(-8,283,6),(-3,328,8),(-12+44*i,329,12),(6+49*i,328+13*i,13)],
                    (2.1,1.7),n=(7,5,4),k=(10,5,3))
            p.s("Flora.Sepal",(6+49*i,328+13*i,13),(8,12,9),n=(14,8,4),m=(9,5,3),warp=.067)
        p.curve("Flora.Vein",[base,(-67,105,53),(13,144,97),(28,57,65)],(3,1.2),
                n=(8,5,3),k=(21,8,4))
        p.rod("Flora.Bast",(-19,75,-10),(-30,265,-5),2.3,n=(9,6,3))
        if p.near:
            p.t(KHAKI,(-30,197,-5),5,1.8,n=19,m=5)

def p_f97d5467(p):  # Screen printing squeegee with a belly grip and dried plum ink pushed up against the strip
    p.stock={"Timber.Birch":"Timber.Plank"}
    p.hero=(35,26)
    p.focus((76,47,10),134,28,17)
    p.hull("Timber.Birch",[(37,291,20,4),(42,296,25,6),(55,296,27,6),(62,296,22,7),
        (70,295,19,7),(79,295,24,8),(85,294,30,10),(95,292,32,13),
        (101,288,29,13),(106,282,20,9),(107,277,12,5)],steps=(8,2,0))
    p.hull("Pigment.Print",[(0,289,6,1),(3,291,8,2),(26,291,9,2),(47,289,9,2)],
           bands={0:"Rubber.Fretted",2:"Pigment.Dry"})
    for s in SIGNS:
        p.b(WALNUT,(0,38,8.83*s),(296,25,9),4)
        if p.hi:
            for x in range(-126,127,63):
                loc=(x,40,13.44*s)
                p.d("Alloy.Pitted",loc,5.6,.91,mul(Z,s),n=(20,8,4))
                p.screw(add(loc,(0,0,.41*s)),3.96,mul(Z,s))
                tarnish(p,(x,40,13.89*s),5,mul(Z,s),steps=4)
            if p.near:
                for j in range(12):
                    x=-139+j*24+p.rng.uniform(-4,5)
                    w=p.rng.uniform(3,13)
                    h=p.rng.uniform(1,9)
                    p.s("Pigment.Dry",(x,27+h*.7,s*13),(w,h,1.01),n=10,m=5,warp=.036)
                rubs(p,(70*s,33,13.32*s),(53,6),"Pigment.Print",mul(Z,s),5,18)
                rubs(p,(-36*s,41,13.32*s),(43,7),"Timber.Scrape",mul(Z,s),6,6)
    if p.near:
        for j in range(14):
            x=-124+19*j
            p.s("Pigment.Dry",(x,25,8.6),(13,2.8,5.1),n=10,m=5)
        for i in range(14):
            x=-127+19*i
            p.s("Pigment.Dry",(x,22+2*sin(i),4.4),(16,3.7,.83),n=11,m=5)
        p.text((76,38.4,13.4),"75",6.5,pale=True)

def rule(p, c, span, divisions, h, ink=INK, labels=True):
    if not p.near:return
    x,y,z=c
    unit=span/divisions
    for k in range(divisions+1):
        a=x-span/2+unit*k
        b=h*(1 if k%10==0 else .72 if k%5==0 else .37)
        p.slab(ink,(a,y,z-b*.5),(min(unit*.26,h*.069),h*.022,b),0,0)
        if labels and k%10==0:
            p.text((a,y,z-h*1.43),str(k//10),h*.66,Y,pale=(ink==IVORY),roll=180)


def p_d3f4db15(p):  # Heavy straightedge with anti-slip cork, blade guard, pica scale and a marked cutting zone
    p.hero=(19,57)
    p.focus((114,5,0),132,-16,39)
    metal="Alloy.Zinc"
    p.slab("Skin.RussetEye",(0,.8,0),(336,1.6,43),4)
    p.slab(metal,(0,3,0),(346,3.1,51),5)
    p.slab("Alloy.OldNickel",(0,3.47,25),(346,2.74,4),1.4)
    p.slab(GUN,(0,4.68,-9),(341,1.18,20),3)
    p.hull(metal,[(4,342,7,2,0,3),(7,342,6,2,0,3),(21,337,3,1,0,.4),
           (23,336,4,1,0,.45),(24,332,3,1,0,.6)])
    if p.hi:
        p.rod("Alloy.File",(-166,23,1),(166,23,1),1.83,n=(19,8,4))
        p.slab(GRIP,(0,5.9,-11),(310,1.94,10),4)
        if p.near:
            for k in range(3):
                p.rod("Resin.Polish",(-147,6.7,-14+k*3),(147,6.7,-14+k*3),.63,n=9)
            rule(p,(0,4.55,23),300,300,6,IVORY,False)
            for j in range(7):mark(p,(-150+50*j,4.55,13),str(j*5),4.6,IVORY,Y,180)
            for x in (-161,161):
                p.screw((x,5.28,-10),3.4,Y)
                tarnish(p,(x,5.27,-10),3.49,Y)
            mark(p,(-80,4.55,9),"300 MM",4,IVORY,Y,180)
            rubs(p,(42,4.85,25),(13,1.31),"Alloy.File",Y,0,11)
            for x in (97,107,124,155):
                scar(p,(x,4.548,17),9,.39,"Residue.Oil",Y,75)
                scar(p,(x-2,4.548,17),8,.29,"Alloy.File",Y,70)

def p_18d52334(p):  # Cantilever armchair. Bent tubes, rolled leather saddles and riveted return straps
    p.hero=(35,19)
    p.focus((254,516,6),438,55,33)
    tube="Alloy.Pipe"
    hide="Hide.Charred"
    for s in SIGNS:
        x=268*s
        path=[(x,14,-210),(x,14,161),(x,20,188),(x,36,211),(x,61,218),
              (x,345,218),(x,380,207),(x,398,185),(x,405,148),
              (x,405,-138),(x,411,-172),(x,436,-194),(x,466,-201),
              (x,771,-254),(x,790,-256)]
        if p.far:path=[path[i] for i in (0,1,3,5,7,9,11,14)]
        p.wire(tube,path,13.5,n=(15,8,4))
        if p.hi:
            for z in (-172,126):
                p.slab(GRIP,(x,3.6,z),(31,11,74),10)
                p.d("Alloy.Pitted",(x,14,z),15,42,Z,n=(15,8,4))
            if p.near:
                for z in (-92,51,131):
                    p.d(tube,(x,405,z),15.7,21,Z,n=20)
                p.d("Alloy.Tin",(x,786,-255),14.2,18,n=14)
            with p.group((x,572,0),Y,0,shift=(s*32,0,0)):
                tube_path=[(x,399,134),(x,543,134),(x,580,125),(x,592,94),(x,592,-201),(x,587,-221)]
                p.wire(tube,tube_path,11,n=(13,7,4))
                p.b(LEATHER,(x,596,-31),(61,32,254),14,edge=5)
                if p.near:
                    p.border("Wax.Thread",(x,611.98,-32),48,241,19,.77,Y,6,5)
            for y,z in [(405,134),(587,-221)]:
                p.d("Alloy.Tin",(x+s*16,y,z),15.6,57,X,n=(14,7,5))
                p.screw((x+s*44,y,z),8,mul(X,s))
        if p.far:
            p.slab(GRIP,(x,3,0),(29,10,376),6)
            p.b(LEATHER,(x+s*32,596,-31),(61,32,254),14)
            p.wire(tube,[(x,405,134),(x+s*32,592,133),(x+s*32,592,-210),(x,589,-221)],12,n=4)
    p.rod(tube,(-269,14,-209),(269,14,-209),13.5)
    for y,z in [(404,-164),(782,-254)]:
        if p.hi:p.rod(tube,(-269,y,z),(269,y,z),11.3)
    def sling(u,v):
        a=2*u-1
        return a*269,416-(1-a*a)*(34-15*cos(v*2*pi))+1.6*sin(7*v+u*8),-151+335*v
    def back(u,v):
        a=2*u-1
        return a*268,514+259*v,-198-46*v-(1-a*a)*(44+4*sin(6*v))
    for func in (sling,back):
        p.skin(hide,func,(11,7,3),(24,12,5),8,edge=LEATHER)
        if p.hi:
            for i in (0,1):
                p.wire(LEATHER,[func(j/22,i) for j in range(23)],5.3,n=(7,4,3))
                if p.near:
                    for j in range(4):
                        t=.097+.26*j
                        c=func(i,t)
                        p.s("Alloy.OldNickel",add(c,(0,4,0) if func==sling else (0,0,4)),(6,6,6),n=9,m=5)

def p_3090e6a7(p):  # Pressed belladonna specimen with a ripe black berry, calyx and a hanging purple corolla
    p.hero=(11,60)
    p.focus((12,17,21),128,-11,54)
    p.slab("Paper.Return",(0,1,0),(169,2,237),4)
    p.slab(STAIN,(0,2.28,0),(164,.71,232),3)
    stem="Flora.Thorn"
    p.curve(stem,[(-63,3.3,98),(-40,3.2,12),(23,6,-30),(24,4,-93)],(2.2,.89),k=(24,10,4))
    a=bezier((-63,3.3,98),(-40,3.2,12),(23,6,-30),(24,4,-93),.45)
    b=bezier((-63,3.3,98),(-40,3.2,12),(23,6,-30),(24,4,-93),.71)
    for j,(root,x,z) in enumerate(((a,-73,-41),(b,-43,-97),(b,72,-84),(a,11,85))):
        side=unit(cross(sub((x,4,z),root),Y))
        blade_leaf(p,[root,add(mix(root,(x,4,z),.39),(-4,12,0)),(x*.84,14,z*.89),(x,5,z)],
                   46-j*2,side,"Flora.Wilt",tip=.78,twist=.08,cup=.064,
                   grids=((18,9),(8,4),(4,2)))
    c=(21,16,12)
    p.curve(stem,[a,(-4,15,-11),(20,17,-19),c],(1.6,1.24),k=(16,8,3))
    p.s("Flora.Fruit",(21,14,24),(12,11.6,12.6),n=(35,16,7),m=(21,10,4),warp=.023)
    if p.far:
        p.rod(stem,b,(50,16,-26),1.35,n=4)
        p.l("Flora.Throat",(50,16,-26),[(5,0),(11,9),(14,36)],Z,n=6)
    if p.hi:
        for i in range(5):
            with p.group(c,Z,72*i):
                blade_leaf(p,[c,(24,16,9),(32,16,10),(37,15,17)],8,Y,"Flora.Sepal",
                           vein=False,grids=((9,4),(5,3),(3,2)))
        p.curve(stem,[b,(19,8,-53),(51,12,-46),(50,16,-26)],1.26,k=(15,6,4))
        p.vessel("Flora.Throat",O,[(5,0),(8,4),(10,16),(10,29),(13,36)],.71,n=(24,10,5)).transform(
            lambda x,y,z:(x+50,16+z,y-26+2.2*(y/36)**5*sin(atan2(x,z)*5)))
        p.s("Flora.Sepal",(50,16,-25),(7,7,7),n=(16,7,5),m=(7,4,3))
        p.slab(PAPER,(43,3,85),(64,1.03,34),1)
        p.text((43,3.52,80),"ATROPA",6,Y,roll=180)
        p.text((43,3.52,91),"BELLADONNA",5,Y,roll=180)
        if p.near:
            for i in (0,1):
                x,z=((-54,71),(21,-79))[i]
                p.skin("Paper.Ivory",lambda u,v:(x+38*u-19,2.6+4.8*sin(pi*u)**2,z+6*v+6*u),4,12,.39)
            for x,z in ((21,34),(24,33),(20,33)):
                p.s("Dust.Seam",(x,13,z+2),(1.42,1.63,1.95),n=10,m=6)

def p_591f6063(p):  # Hinged classroom writing desk with a storage cavity, iron shoe plates and a pen trough
    p.hero=(32,23)
    p.focus((175,730,-127),356,-11,53)
    wood="Timber.Plank"
    rail="Timber.Beam"
    p.slab(wood,(0,599,0),(596,18,421),7)
    p.b(rail,(0,644,-200),(596,105,24),6)
    p.b(rail,(0,629,199),(596,73,24),5)
    for s in SIGNS:
        p.b(wood,(286*s,646,0),(26,102,421),6)
        for z in (-167,167):
            x=251*s
            p.hull(rail,[(4,42,47,6,s*261,z*1.12),(124,48,50,6,s*259,z*1.09),
                 (536,59,59,7,x,z),(602,61,61,6,x,z)],steps=(3,1,0))
            if p.hi:
                p.slab("Alloy.Pitted",(s*261,9,z*1.12),(44,18,51),7)
                p.screw((s*283,11,z*1.12),5,mul(X,s))
                p.screw((s*299,648,z),7,mul(X,s))
        p.b(rail,(258*s,138,0),(33,59,353),6)
    p.b(rail,(0,144,-155),(505,68,29),8)
    p.slab(wood,(0,706,-173),(658,30,117),7)
    p.slab("Timber.Plank",(0,706,60),(657,30,352),12)
    if p.hi:
        for s in SIGNS:hinge(p,(s*234,721,-115),64,50,"Alloy.Pitted",Y)
        p.slab("Timber.Incision",(-52,721.4,-175),(326,2.5,22),10)
        p.r("Alloy.Pitted",(174,722,-171),36,28,9,Y)
        p.d(INK,(174,722,-171),28.8,4,Y)
        p.rod("Paint.Primer",(-150,728,-173),(22,728,-173),6.78,n=6)
        p.l("Timber.Birch",(22,728,-173),[(6.7,0),(1.89,19),(.1,23)],X,n=(12,6,4),bands={1:INK})
        if p.near:
            p.border(rail,(-52,721.66,-175),336,25,11,1.86,Y,7,6)
            tarnish(p,(174,721,-171),39,Y,"Timber.Incision")
            for x,z,a in [(-188,148,18),(116,194,2),(-245,12,-14)]:
                chafe(p,(x,721,z),(128,44),Y,"Timber.Incision",a)
            for j in range(4):
                scar(p,(221+9*j,721,136),30,2.44,"Timber.Incision",Y,79)
            scar(p,(236,721.11,136),54,2,"Timber.Incision",Y,22)
            p.b("Alloy.Pitted",(0,659,213),(59,24,5),3)
            p.text((0,659,215.55),"12",14,pale=True)
            for i in range(11):
                x,y,z=p.rng.uniform(-237,-117),721,p.rng.uniform(102,137)
                scar(p,(x,y,z),p.rng.uniform(24,71),2.71,"Timber.Scrape",Y,p.rng.uniform(-16,16))

def p_11340729(p):  # Clear grid ruler half over a registration sheet with baseline groups
    p.hero=(27,53)
    p.focus((-33,4,-13),145,24,57)
    p.slab(PAPER,(-39,1,-8),(279,2,203),3)
    p.slab("Paper.Ivory",(-39,2.28,-8),(276,.6,201),1.3)
    if p.hi:
        for j in range(4):
            x=-140+61*j
            p.slab("Paper.Carbon",(x,2.55,-63),(48,.18,53 if j!=3 else 33),.2,0,steps=0)
            for i in range(14):
                width=31 if i in (7,13) else 48
                p.slab("Paper.Carbon",(x+.5*(48-width),2.55,-18+i*6),(width,.19,1.74),0,0)
        p.text((32,2.6,79),"04",9,Y)
    with p.group(O,Y,-14):
        p.slab("Crystal.Optical",(0,4.48,7),(324,3.83,101),3)
        if p.hi:
            for j in range(31):
                x=-150+10*j
                p.slab("Pigment.Print" if j%5==0 else INK,(x,6.382,7),
                       (1.01 if j%5==0 else .52,.12,80),0,0)
            for j in range(9):
                p.slab("Pigment.Print" if j%4==0 else INK,(0,6.39,-33+10*j),
                       (301,.13,.98 if j%4==0 else .48),0,0)
            rule(p,(0,6.39,55),300,300,4.8,INK,True)
            rule(p,(0,6.39,-34),300,150,5,INK,False)
            if p.near:
                p.r("Alloy.Tin",(-156,6.33,4),4.37,2.35,.64,Y,n=25)
                rubs(p,(105,6.41,13),(36,9),"Dust.Talc",Y,-44)


def p_09f48ce4(p):  # Moulded birch leg splint, flared calf, relief apertures and an upturned heel
    p.hero=(24,39)
    p.focus((348,68,22),437,42,41)
    def form(u,v):
        t=2*v-1
        w=90+21*cos(u*7)-21*u+14*sin(12*u)+18*u**9
        x=-505+982*u+(28-53*u)*t*t-122*u**14
        y=8+8*sin(u*5.4+.23)**2+236*u**15+t*t*(58+21*sin(u*3.8)-33*u**10)
        return x,y,t*w
    slots=[(7,14,3,6),(7,14,18,21),(22,28,3,6),(22,28,18,21),
           (39,45,3,6),(39,45,18,21),(50,56,4,7),(50,56,17,20),
           (53,59,10,14),(29,33,10,14)]
    if p.mid:slots=[(3,6,1,3),(3,6,9,11),(11,15,1,3),(11,15,9,11),
                    (20,23,1,3),(20,23,9,11),(26,29,5,7)]
    skin=pierced(p,"Timber.Birch",form,(25,13,5),(65,33,16),slots if p.hi else [],
                 8.4,"Timber.Ply")
    skin.transform(lambda x,y,z:(x,max(4.5,y),z))
    if p.hi:
        for v in (0,1):
            p.wire("Timber.Scrape",[form(i/49,v) for i in range(50)],1.82,n=(7,4,3))
        if p.near:
            for v in (0,1):
                p.wire("Timber.Incision",[add(form(i/49,v),(0,-2 if i<43 else 0,0))
                       for i in range(50)],.93,n=5)
    for u in (.062,.538):
        x,_,_=form(u,.5)
        p.slab("Cloth.Duck",(x,5,0),(37,10,86),7)
        if p.hi:
            p.skin("Cloth.Duck",lambda a,b:add(form(u+(a-.5)*.034,b),(.1,-3.28,0)),(15,8,4),3,3.7)
            p.slab("Hide.Lining",(x,8.56,7),(48,4,59),6)
    if p.near:
        for i in range(5):
            x,y,z=form(.09+.018*i,.48)
            p.s("Timber.Incision",(x,y+4.11,z),(3.1,.41,5.7),n=8,m=4)


def p_329ff177(p):  # Polarised stereo spectacles with inset filters, riveted hinges and bent earpieces
    p.hero=(31,31)
    p.focus((55,29,-5),75,36,26)
    mat="Resin.Smoke"
    for s in SIGNS:
        x=37*s
        rings=[]
        section=[(0,-3),(0,1),(.54,2.41),(1.5,3.2),(4.4,3.26),(5.3,2.6),(5.7,1.4),
                 (5.7,-2),(4.8,-3),(1,-3.14)] if p.near else [(0,-3),(0,3),(5.7,3),(5.7,-3)]
        for r,z in section:
            rect=rounded_rect(67-2*r,49-2*r,13-r,p.q(11,4,1))
            rings.append([(x+a*(.94+.00246*b)+s*1.1*b/23,24.5+b,z) for a,b in rect])
        framepart=closed_loft(p,mat,rings)
        if p.near:fret(framepart,"Resin.Polish",.38,Z,(x,24,0))
        glass=p.b(GLASS,(x,24.5,-.48),(56,38.79,2.1),7.6,steps=(8,3,1))
        glass.transform(lambda a,b,c:(x+(a-x)*(.94+.00246*(b-24.5))+s*1.1*(b-24.5)/23,b,c))
        p.b(mat,(s*67,41,-4),(12,13,11),3)
        pts=[(s*67,41,-5),(s*69,40,-35),(s*69,38,-87),(s*67,34,-108),
             (s*62,27,-126),(s*59,12,-143),(s*58,9,-151)]
        formed(p,mat,loft_spline(pts,p.q(4,2,1)),5.2,9,across=X,edge=2)
        if p.hi:
            p.d("Alloy.Tin",(s*68,41,-10),2.6,13,n=(15,8,4))
            p.screw((s*68,47.5,-10),2.3,Y)
            for j in (0,1):
                p.d("Alloy.File",(s*(62+4*j),44,3.28),1.16,.62,Z,n=(14,6,4))
            p.b(GRIP,(s*11,21,-4),(5,15,6),2.1,roll=21*s)
            rubs(p,(s*51,35,.57),(8,3),"Dust.Seam",Z,18,3)
    p.curve(mat,[(-9,29,0),(-6,37,1),(5,38,1),(10,29,0)],3.72,k=(21,8,4))
    p.b(mat,(0,42,0),(29,6,6),2.36)


def p_abfcdfbb(p):  # Birch besom laid on its side. Split fibres escape the two rope lashings
    p.hero=(19,37)
    p.focus((-359,74,44),546,-28,26)
    wood="Timber.Beam"
    straw="Flora.Bast"
    rod=p.l(wood,O,[(16,-410),(22,-359),(20,-312),(18,-281),(16,377),
        (19,584),(19,647),(16,659),(10,663)],X,n=(22,12,6))
    rod.transform(lambda x,y,z:(x,y+67-.067*x+4*sin(x/132),z+6*sin(x/126)))
    if p.near:fret(rod,"Timber.Plank",.34,X,check=lambda x,y,z:x>408)
    knots=[(-713,126,133,57,0,66),(-683,149,148,68,0,75),(-553,131,145,59,0,77),
           (-400,109,106,49,0,84),(-338,88,80,34,0,88),(-276,62,62,28,0,85),
           (-254,46,51,20,0,85)]
    if p.far:knots[0]=(-763,212,131,39,0,65)
    broom=p.hull(straw,knots,X,steps=(7,3,1),bands={0:"Timber.Plank",5:wood})
    if p.near:
        fret(broom,"Skin.Bark",.21,X)
        broom.transform(lambda x,y,z:(x+(11*sin(y*.4+z*.27) if x<-709 else 0),
                                      74+(y-74)*.982,z*.87))
    for x,r in [(-344,44),(-294,37)]:
        p.d("Cloth.Wool",(x,86,0),r+4,33,X,n=(22,12,5))
        if p.hi:
            for i in range(4):
                p.t(CANVAS,(x+i*9-13,86,0),r+4,5.2,X,n=(22,10,5),m=(6,4,3))
            p.s(KHAKI,(x,98,r+2),(15,12,11),n=(13,7,4),m=(7,5,3))
    if p.hi:
        count=p.q(49,19,5)
        for j in range(count):
            a=TAU*j/count
            dx=p.rng.uniform(-54,39)
            u,v=cos(a+.16*sin(j)),sin(a+.16*sin(j))
            d=p.rng.uniform(79,104)
            path=[(-351,86+u*33,v*42),(-485+dx,83+u*72,v*76),
                 (-649,78+u*71,v*89),(-741+dx,max(6.32,71+u*d*.74),(106 if j==count//4 else -106 if j==3*count//4 else v*d*1.02))]
            p.curve([straw,"Timber.Salt","Skin.Bark",OAK][j%4],path,(p.rng.uniform(3.7,7.3),p.rng.uniform(.91,2.02)),
                    n=(5,4,3),k=(8,5,2))
        p.curve(CANVAS,[(-323,95,37),(-280,144,79),(-258,88,86),(-213,51,83)],
                (5.44,3.36),n=(8,5,3),k=(17,8,3))
    if p.near:
        for j in range(6):
            p.curve("Wax.Thread",[(-216,53,82),(-184,41,79),(-195,29,77+j),(-177-j,28,70+j*4)],
                    (1.7,.51),n=5,k=8)
    # Compress the supporting bundle and the butt of the shaft against the floor.
    for part in p.parts[:2]:part.transform(lambda x,y,z:(x,max(y,2.62),z))

def p_a4f6de4d(p):  # Linotype matrices sitting in the assembler rail. Staggered ears and distribution notches
    p.hero=(33,31)
    p.focus((13,25,2),34,23,25)
    p.slab("Alloy.Blackened",(0,2.3,0),(73,4.6,21),1.42)
    p.b("Alloy.Pitted",(0,6,-6),(72,7,3),.7)
    p.b("Alloy.Tin",(0,4.75,5),(70,3,2.5),.9)
    p.b("Alloy.Patina",(0,5,0),(62,2.4,9),.4)
    for i,letter in enumerate("LINOTYPE"):
        x=-26.42+i*7.55
        metal="Alloy.Patina" if i not in (1,4,6) else "Alloy.Foxed"
        lift=.99 if i==5 else .1*(i%2)
        with p.group(shift=(x,lift,0)):
            p.b(metal,(0,19,0),(7.41,28.4,7.9),.69,.26,steps=(2,1,0))
            if p.hi:
                for j in (-1,1):
                    p.b(metal,(0,31.1,4.4*j),(7.3,3.6,2.8),.46,.23,steps=(1,0,0))
                    p.b(metal,(0,8.3,3.9*j),(7.3,2.5,1.76),.36,.19,steps=(1,0,0))
                p.b("Alloy.Pitted",(0,15,3.93),(6,8,.35),.49,.07,steps=(1,0,0))
                mark(p,(0,15,4.109),letter,5.4,"Alloy.Patina")
                if p.near:
                    mark(p,(0,23,3.95),letter,5.63,"Timber.Incision")
                    for k in (0,1,2,3):
                        if (i+3)>>k&1:
                            p.b(metal,(0,33.63,k*2-3),(7.2,1.33,1.22),.23,.11,steps=1)
                    scar(p,(1,26.6,3.95),3.55,.42,"Alloy.File",roll=11)
    if p.hi:
        for s in SIGNS:
            p.b("Alloy.Zinc",(s*32.15,8,0),(3.8,10,12),.96)
            p.screw((s*32,9,6),1.31)

def p_2ee69345(p):  # Hog-bristle brush. Combed tips, crimped ferrule, dried impasto and oil-polished handle
    p.hero=(24,48)
    p.focus((84,11,0),97,-28,39)
    grip=p.l("Timber.Oiled",O,[(1.2,-162),(3.2,-160),(5,-123),(7,12),(8.64,31),
              (8.71,49),(7,53)],X,n=(31,15,7))
    if p.near:fret(grip,"Timber.Scrape",.35,X,check=lambda x,y,z:x>0)
    p.hull("Alloy.Tin",[(36,18,18,8),(37,19,19,9),(51,19,18,8),(58,24,14,6),
            (71,34,12,5),(82,35,12,4)],X,steps=(6,2,0))
    for x in [39,43]:
        if p.hi:p.t("Alloy.Pitted",(x,0,0),9.36,.83,X,n=(29,13,6),m=(6,4,3))
    head=p.hull("Organic.Pale",[(79,31,11,4),(94,35,12,5),(104,34,11,4),
             (116,31,10,4),(124,29,7,3),(127,21,4,1.8)],X,
             bands={1:"Organic.Gold",2:"China.Ochre",3:"China.Cobalt",4:"China.Cobalt"})
    head.transform(lambda x,y,z:(x+(.93*sin(z*1.1)+2.3*sin(z*.31))*max(0,(x-105)/24),y,z))
    if p.hi:
        p.s("China.Cobalt",(115,4.38,4),(14,5.21,8),n=(20,10,5),m=(12,5,4),warp=.044)
        for j in range(p.q(41,12,3)):
            a=TAU*j/p.q(41,12,3)
            z=15.7*cos(a)
            y=5.6*sin(a)
            p.curve("Organic.Pale" if j%6==0 else "Organic.Gold" if j%5==0 else
                    "China.Cobalt" if j%3 else "China.Ochre",
                    [(81,0,0),(91,1.45*y,1.19*z),(119,1.15*y,z),
                     (p.rng.uniform(122,130),y*.81,z+2.6*sin(7*j))],(1.61,.38),
                    n=(6,4,3),k=(11,5,3))
        if p.near:
            for i in range(14):
                a=TAU*i/14
                p.s("China.Cobalt" if i%3 else "China.Ochre",(15+5*i,8.3*sin(a),8.5*cos(a)),
                    (4.3,1.86,2.87),n=10,m=6,warp=.063)
        if p.near:
            for i in range(9):
                p.s("China.Ochre" if i>5 else "China.Cobalt",(124+sin(i*2)*1.4,.17,-10+i*2.61),
                    (6.41,.8+2.6*abs(sin(i)),1.9),n=10,m=5,warp=.041)
    p.slab("Alloy.OldNickel",(42,-8.89,0),(5,2.81,9),1.4)

def lobes(t, r, frequency=.78, phase=.31):
    a=sin(2*t+phase)*frequency
    return r*cos(t)*cos(a),r*sin(t)*cos(a),r*sin(a)



def p_05b64b13(p):  # Hollowed tennis ball with a hand-trimmed opening and a continuous curved welt
    p.hero=(37,29)
    p.focus((12,11,22),45,51,16)
    mat="Cloth.Felted"
    n=p.q(24,13,6)
    angles=[-pi/2+.071+(pi/2+.883-.071)*i/(n-1) for i in range(n)]
    if p.far:angles=[-1.48,-.79,-.084,.084,.54,.883]
    curve=[(33.51*cos(t),33.51*sin(t)) for t in angles]
    curve.extend([(28.9*cos(t),28.9*sin(t)) for t in angles[::-1]])
    ball=p.l(mat,O,curve,Z,n=(54,28,12),start=pi/12 if p.far else 0,bands={j:("Cloth.FeltWorn" if j==n-1 else GRIP)
                                                  for j in range(n-1,2*n)})
    if p.near:
        mottled(ball,lambda x,y,z:(-y-5)/29+.17*sin(.42*x)*cos(z*.7),(.62,.45,.38))
    pts=[lobes(TAU*i/p.q(111,57,16),32.68,.742,.915) for i in range(p.q(111,57,16))]
    p.wire("Cloth.Fleece",pts,1.62,n=(8,5,3),closed=True)
    if p.hi:
        p.t("Cloth.FeltWorn",(0,0,25.14),20.93,.63,Z,n=(57,25,9),m=(6,4,3))
        if p.near:
            for j in range(29):
                x,y=radial(j,29,20.71)
                p.rod("Cloth.Wool",(x,y,24.85),(x*.96,y*.96,26.1+1.1*sin(6*j)),.28,5,0)
    for q in p.parts:
        q.transform(lambda x,y,z:(x,max(-32.17,y),z))

def p_e35612b9(p):  # Brass motor horn with a dark squeeze bulb, a valve union and mounting strap
    p.hero=(42,20)
    p.focus((106,101,16),174,58,22)
    old="Alloy.Trumpet"
    bell=[(15,-6),(17,18),(19,41),(23,66),(31,89),(44,110),(58,122),(79,132),
          (86,134),(86,136),(78,135),(56,125),(41,112),(28,91),(20,67),(16,41),(13,16),(12,-6)]
    if p.far:bell=[(17,-6),(23,66),(44,110),(86,134),(82,137),(39,112),(19,66),(12,-6)]
    bellpart=p.l(old,(0,103,0),bell,X,n=(55,26,12),loop=True,crease=53)
    if p.near:fret(bellpart,BRASS,.33,X,check=lambda x,y,z:x<29 or x>121)
    p.d("Alloy.Foxed",(-12,103,0),19,36,X,n=(29,15,6))
    bulb=p.l(GRIP,(-15,103,0),[(9,-150),(22,-148),(35,-140),(46,-127),(52,-108),
       (54,-87),(51,-67),(43,-49),(26,-30),(18,-19),(17,-9)],X,n=(38,16,6))
    if p.near:mottled(bulb,lambda x,y,z:abs(x+105)*.019+.19*sin(.14*z),(.54,.46,.41))
    p.slab("Alloy.Pitted",(-5,7,0),(111,14,66),9)
    p.hull("Alloy.Tin",[(9,70,49,9,-6,0),(21,42,37,8,-7,0),(84,21,26,7,-8,0),
             (93,23,28,11,-8,0)],steps=(3,1,0))
    if p.hi:
        p.t(old,(134,103,0),85.51,3.22,X,n=(55,26,7),m=(9,5,3))
        p.d(INK,(11,103,0),14.8,5,X,n=(22,11,6))
        for i,x in enumerate([-30,-19,6,29]):
            p.d([BRASS,"Alloy.Pitted",old,"Alloy.Foxed"][i],(x,103,0),
                [21,20,19,20][i],7,X,n=(23,13,6))
        p.bolts(-5,14,0,87,41,5.63,"Alloy.Tin",Y)
        for x in (-48,38):tarnish(p,(x,14,20.5),7.5,Y,steps=5)
        if p.near:
            p.r("Alloy.Foxed",(10,103,0),16,9,9,X,n=24)
            for j in range(4):
                p.t("Rubber.Soot",(-44-j*3,103,0),25+j*2.8,1.3,X,n=27,m=5)

def p_323608fb(p):  # Two pieces of scuffed rawhide joined with individually crossed red stitches
    p.hero=(24,18)
    p.focus((11,9,32),44,11,26)
    n=p.q(28,18,8)
    body=p.l("Hide.Raw",O,[(36.7*cos(a),36.7*sin(a)) for a in
               [-pi/2+.053+(pi-.106)*j/n for j in range(n+1)]],Y,n=(46,24,13))
    def seam(t,r):
        x,y,z=lobes(t,r,.98,-.65)
        return rotate((z,y,x),Y,-.09)
    count=p.q(112,72,23)
    p.wire("Hide.RawSeam" if p.hi else "Twine.Crimson",[seam(TAU*i/count,36.42)
            for i in range(count)],.82 if p.near else 1.27,n=(7,5,3),closed=True)
    if p.hi:
        for j in range(p.q(108,48,12)):
            t=TAU*j/p.q(108,48,12)
            c=seam(t,36.76)
            normal=unit(c)
            tangent=unit(sub(seam(t+.001,1),seam(t-.001,1)))
            lateral=unit(cross(tangent,normal))
            halves=[]
            for s in SIGNS:
                a=point(add(c,mul(normal,-.58)),lateral,3.21*s,tangent,-1.02)
                b=point(c,lateral,1.12*s,tangent,.23)
                e=point(c,lateral,.14*s,tangent,.95)
                halves.append([a,b] if p.near else [a])
            p.wire("Twine.Crimson",halves[0]+[add(c,mul(tangent,.93))]+halves[1][::-1],.52,n=(4,3,3))
    for q in p.parts:
        q.transform(lambda x,y,z:(x,max(y,-36.26),z))


def p_cf8d9f8c(p):  # An unwrapped leaf parcel. Three acorns with shingled cups, a folded edge and bast knot
    p.hero=(16,40)
    p.focus((9,15,4),61,-18,47)
    def parcel(u,v):
        a=2*u-1
        b=v*2-1
        x=45*a*(1-.17*b*b)
        y=1.5+14*a**4+7*b**6+1.3*sin(5*a+7*b)*a*a+6*max(0,-b)**7
        return x,y,b*39+2*cos(8*a)*b*b
    m,n=p.q(22,11,5),p.q(25,11,5)
    blade=p.skin("Flora.Wilt",parcel,m,n,1.8,edge="Flora.Margin",
                uv=[(i/(n-1),1-j/(m-1)) for j in range(m) for i in range(n)])
    if p.far:
        blade.transform(lambda x,y,z:(x,max(.52,y),z) if abs(x)>27 or abs(z)>26 else (x,1.66 if y>1.57 else .2,z))
    else:blade.transform(lambda x,y,z:(x,max(.86,y),z))
    for j,(x,z,a) in enumerate([(-15,11,31),(14,9,-23),(0,-15,72)]):
        with p.group((0,11.9,0),Y,a,(x,p.q(1.98,1.42,.36),z)):
            with p.group((0,11.9,0),X,5+j):
                seed=[(4,-11),(8,-10),(10,-8),(11,-4),(10.1,5),(8.82,10),(4,14),(.8,16)]
                if p.far:seed=[(7,-11),(11,-5),(9,9),(1,16)]
                fruit=p.l("Skin.Chestnut",(0,11.9,0),seed,Z,n=(33,15,6))
                mottled(fruit,lambda x,y,z:(z+6)*.038,(.6,.46,.48))
                cup=[(2,-16),(5,-15),(9,-13),(11,-10),(11.8,-6),(11.6,-3),(10.6,-2.5)]
                if p.far:cup=[(5,-16),(11.5,-11),(11.5,-3)]
                p.l("Timber.Husk",(0,11.9,0),cup,Z,n=(33,15,6))
                if p.hi:
                    p.t("Skin.Bark",(0,11.9,-3.51),11.16,.77,Z,n=(27,12,5),m=(6,4,3))
                    p.rod("Flora.Thorn",(0,11.9,-14),(1+j*.8,13,-22),1.73,n=(10,6,4))
                    if p.near:
                        for k in range(18):
                            u,v=radial(k,18,11.35)
                            p.s("Timber.Husk",(u,11.9+v,-6.9),(1.32,1.32,2.48),n=7,m=4)
    if p.far:
        p.wire("Flora.Bast",[parcel(.25,.75),(-42,19,24),(-54,6,34)],1.3,4)
    if p.hi:
        p.wire("Flora.Vein",[add(parcel(.5,i/15),(0,.69,0)) for i in range(16)],.71,n=(6,4,3))
        p.curve("Flora.Bast",[(0,3,-22),(-28,16,-45),(-37,19,-29),(-34,14,18)],1.13)
        p.curve("Flora.Bast",[(-34,14,18),(-52,30,31),(-2,34,26),(-29,6,30)],.87)
        p.curve("Flora.Bast",[(-31,10,24),(-42,23,23),(-51,11,30),(-54,6,34)],.84)

def p_4844a62c(p):  # Hand pump duster with a drawn metal tank, piston and a knurled filling collar
    p.hero=(35,19)
    p.focus((83,134,19),174,34,16)
    paint="Paint.Moss"
    can=p.l(paint,(71,0,0),[(49,0),(55,3),(55,9),(53,12),(53,103),(55,105),
            (54,111),(49,115),(29,120),(28,129)],n=(48,24,8))
    if p.near:fret(can,"Alloy.Pitted",.39,check=lambda x,y,z:y<12 or y>103)
    p.d("Alloy.Tin",(71,130,0),32,19,n=(33,12,6))
    p.d("Paint.Primer",(-32,154,0),30,291,X,n=(36,16,7))
    p.d("Alloy.Foxed",(127,154,0),11,44,X,n=(22,9,5))
    p.d("Alloy.Tin",(-215,154,0),7.1,87,X,n=(17,8,4))
    p.l(WALNUT,(-251,154,0),[(9,-35),(21,-32),(23,-26),(22,-23),(14,-16),(13,-3),(9,1)],
        X,n=(28,13,5))
    if p.hi:
        for x in [-171,39,102]:
            p.d("Alloy.Pitted",(x,154,0),32,12,X,n=(28,12,5))
            if p.near:
                p.t("Alloy.Tin",(x+4,154,0),31.83,1.88,X,n=30,m=6)
        p.d("Alloy.Blackened",(148,154,0),6.22,7,X,n=(14,7,5))
        p.r("Alloy.OldNickel",(151,154,0),7.2,2.11,5,X,n=(21,10,6))
        p.d("Alloy.Pitted",(71,7,0),56,7,n=(37,18,7))
        label=len(p.parts)
        p.skin("Paper.Return",lambda u,v:(50+41*u,33+62*v,53),4,24,1.29)
        p.skin("Paper.Carbon",lambda u,v:(54+33*u,42+48*v,53.86),4,23,1.21)
        p.text((70,75,54.43),"DUST",7.3,pale=True)
        p.text((70,55,54.43),"04",12,pale=True)
        for part in p.parts[label:]:
            part.transform(lambda x,y,z:(x,y,z-sqrt(53**2)+(53**2-(x-71)**2)**.5))
        if p.near:
            flutes(p,(71,129,0),32,14,29,Y,"Alloy.Pitted",.042)
            p.b("Alloy.Foxed",(-162,153,0),(12,40,68),4)
            p.screw((-162,155,34),4.3)
            for j in range(9):
                x=-114+13*j
                a=.25+sin(j*7)*.22
                p.s("Alloy.Bare",(x,154+30*sin(a),30*cos(a)),(9,1.19,.61),n=11,m=5)

def p_d954f140(p):  # A hand-labelled compact cassette with a brown leader, open hubs and a worn pressure pad
    p.hero=(21,48)
    p.focus((-17,11,2),68,-23,47)
    cover="Resin.Smoke"
    p.slab(cover,(0,2.64,0),(100.4,5.28,63.4),3.85)
    p.slab(GRIP,(0,5.53,0),(99.9,.73,63.1),3.74)
    p.slab(cover,(0,8.07,0),(100.4,4.72,63.4),3.87)
    p.slab("Paper.Return",(0,10.43,-5.2),(90,.67,39),3.1)
    if p.hi:
        p.slab("Paper.Ruby",(0,10.77,-13),(88,.11,1.32),.19)
        p.slab(INK,(0,10.84,.1),(65,.38,19),7.2)
        p.slab("Glass.Smoke",(0,11.06,.1),(22,.31,11),2)
        p.slab("Paper.Carbon",(-39,10.78,-18),(8,.48,8),1)
        p.text((-39,11.04,-18),"A",6.5,Y,pale=True,roll=180)
        mark(p,(3,10.765,-18),"MONDAY",5.8,INK,Y,179)
        p.text((38,10.8,7),"60",6,Y,roll=180)
        for x in (-21.3,21.3):
            p.d("Organic.Brown",(x,11.27,0),9.89,.66,Y,n=(32,14,5))
            p.r("Paper.Cut",(x,11.64,0),7.2,5.14,.93,n=(34,12,5))
            p.d(INK,(x,11.74,0),5.37,.6,Y,n=(22,10,5))
            if p.near:
                for j in range(6):
                    u,v=radial(j,6,5.01)
                    p.slab("Paper.Cut",(x+u,12.01,v),(1.62,.47,1.99),.33,roll=60*j,steps=1)
            p.d(INK,(x,.02,0),6.1,.23,n=(24,11,5))
            p.r("Paper.Cut",(x,.04,0),7.1,5.01,.57,n=(23,10,4))
        if p.near:
            for x,z in corners(45,26):p.screw((x,10.43,z),1.76,Y)
            for j in range(-4,5):
                p.slab(IVORY,(j*2.2,11.21,1),(.23,.091,2.1+1.7*(j==0)),0,0)
            scar(p,(29,10.77,-14),17.2,.63,KRAFT,Y,11)
            rubs(p,(-23,10.77,-17),(15,5),KRAFT,Y,5)
    else:
        for x in (-21.3,21.3):
            p.d(INK,(x,11.08,0),7.91,2.21,n=7)
            p.d("Paper.Cut",(x,0,0),6,.52,n=7)
    p.hull(cover,[(10.1,73,17,3,0,23.3),(12.4,66,15.7,2,0,23.5)])
    if p.hi:
        p.b("Organic.Brown",(0,6,31.69),(58,3.81,.6),.4)
        for x in (-22,-9,9,22):
            p.d(GRIP,(x,12.36,25),2.26,.37,n=(16,7,4))
        for s in SIGNS:
            p.b(cover,(s*14,6,32.1),(2.76,8.69,1.13),.48)
        p.b("Cloth.Wool",(0,5.9,32),(5.6,4.1,1.21),.48)


def p_d5a4cc01(p):  # Detached shop door pull, two clamped glass fragments still caught under the washers
    p.hero=(32,28)
    p.focus((99,29,9),139,-18,26)
    trim="Alloy.Pipe"
    for s in SIGNS:
        x=s*115
        p.d(trim,(x,6,0),30,12,n=(39,16,6))
        p.d(GRIP,(x,12,0),28.6,3.8,n=(28,13,6))
        contour=[(-48,-3),(-31,-34),(12,-46),(42,-14),(39,28),(8,54),(-31,34)]
        if s>0:contour=[(-48,-25),(3,-40),(38,-22),(59,41),(13,47),(-41,29)]
        p.cut("Crystal.Optical",contour,12,19,c=(x,0,0),axis=Y)
        p.d("Rubber.Fretted",(x,25,0),27.8,3,n=(29,13,5))
        p.l(trim,(x,26,0),[(30,0),(31,2),(31,8),(30,10),(18,11),(16,14),(16,27)],
            n=(38,14,5))
        if p.near:
            p.t("Alloy.Tin",(x,34.8,0),29.7,1.31,n=33,m=6)
            for side in SIGNS:
                p.screw((x+23*side,36.47,0),3.71,Y)
                for j in range(5):
                    u,v=radial(j,5,4.6)
                    r=hypot(23*side+u,v)
                    scar(p,(x+23*side+u,36+(30-r)/12,v),1.8,.64,"Oxide.Wash",Y,22*j,thick=.19)
            p.d("Alloy.Foxed",(x,.49,0),14,1.26,n=20)
            for j in range(5):
                a=(.62+j*1.36)*s
                r=26
                u,v=cos(a),sin(a)
                p.rod("Glass.Milk",(x+r*u,24.95,r*v),(x+34*u,25,34*v),.32,n=5,bevel=0)
    path=[(-115,43,0),(-115,64,0),(-111,75,0),(-102,83,0),(-91,86,0),
          (91,86,0),(102,83,0),(111,75,0),(115,64,0),(115,43,0)]
    p.wire(trim,path,14.23,n=(24,12,5))
    if p.hi:
        h=p.l("Alloy.OldNickel",(0,86,0),[(14,-81),(15,-78),(15,-69),(14.3,-59),
              (14.5,-21),(14.4,49),(15,64),(15,78),(14,81)],X,n=(31,12,6))
        if p.near:mottled(h,lambda x,y,z:abs(x)/71+.24*sin(7*z),(.62,.54,.47))

def p_b1243102(p):  # Transistor table set, perforated enamel grille, twin thumb wheels and printed linear scale
    p.hero=(25,22)
    p.focus((90,88,45),167,24,26)
    ivory="Paint.Linseed"
    p.b("Timber.Birch",(0,87,-4),(337,163,87),17,edge=5)
    p.b("Alloy.Blackened",(0,87,35),(332,158,19),16)
    p.b(ivory,(0,87,45),(330,156,15),15,3)
    p.b("Alloy.Woven",(-68,88,52.5),(166,125,2),8)
    p.b(GRIP,(86,125,52.75),(119,42,3.2),5)
    for x in (59,117):
        if p.hi:
            p.d("Resin.Polish",(x,61,60),18,19,Z,n=(26,13,5))
            p.d("Paint.Linseed",(x,61,69.3),17,3.1,Z,n=(27,14,5))
            p.ticks((x,61,52.5),23,17,275,INK)
            if p.near:
                flutes(p,(x,61,61),18,11,21,Z,"Resin.Smoke",.041)
                p.b(INK,(x-6,69,70.88),(1.76,9,.3),0,0,roll=36)
                tarnish(p,(x,61,52.48),21,Z,"Dust.Seam")
        else:p.d(GRIP,(x,61,61),19,20,Z,n=8)
    if p.hi:
        p.b("Glass.Smoke",(86,125,54.77),(116,38,1.3),4)
        p.b("Alloy.Blackened",(0,87,-48),(312,138,7),13)
        grille(p,(0,103,-51.49),260,69,7,INK,BACK)
        p.bolts(0,87,-51.5,282,112,4,"Alloy.OldNickel",BACK)
        for j in range(4):
            p.b(RED if j==0 else BONE,(55+21*j,170,17),(17,8,24),2)
        for s in SIGNS:p.slab(GRIP,(s*99,4,0),(94,8,54),6)
        if p.near:
            for j in range(51):
                x=35+2.04*j
                p.b(IVORY,(x,129,55.44),(.51,8 if j%5==0 else 4,.16),0,0)
                if j%10==0:p.text((x,116,55.45),str(88+j*2//5),6.11,pale=True)
            p.b(VERMILION,(76,125,55.63),(1.1,31,.51),0,0)
            p.border("Alloy.Tin",(-68,88,53.51),166,125,8,1.46,n=7,steps=5)
            chafe(p,(48,19,52.5),(41,6),Z,"Alloy.Bare",7)
            p.text((-126,18,52.59),"FM AM",6.51)
            p.b("Organic.Green",(141,86,52.87),(5,5,1.35),2.2)
    else:
        p.slab(GRIP,(0,4,0),(270,8,57),4)
        p.b(GRIP,(97,170,13),(85,8,22),1)


def p_cb8b6fb4(p):  # Oval stoneware gratin dish with concentric fans of baked squash, tomato and aubergine
    p.hero=(22,43)
    p.focus((39,52,10),169,-15,52)
    enamel="China.Cobalt"
    def oval(x,y,z):
        return 1.52*x,y,z
    profile=[(76,0),(79,1),(81,4),(84,8),(94,19),(104,42),(106,44),
             (107,47),(106,49),(103,50),(99,47),(96,37),(84,18),(75,10)]
    if p.far:profile=[(76,0),(84,8),(105,46),(98,46),(75,10)]
    dish=p.l(enamel,O,profile,n=(52,25,12),bands={0:"Clay.Unglazed",
                **{k:PORCELAIN for k in range(8,14)}})
    dish.transform(oval)
    if p.near:fret(dish,"Clay.Iron",.5,check=lambda x,y,z:44<y<48)
    p.l("Organic.Broth",O,[(75,9),(91,34),(93,38)],n=(42,19,9)).transform(oval)
    for s in SIGNS:
        p.slab(enamel,(s*157,41,0),(55,13,68),21)
        if p.hi:p.slab(PORCELAIN,(s*165,47,0),(36,4,58),16)
    for j,(rx,rz,n) in enumerate([(105,59,p.q(30,21,9)),(53,19,p.q(14,10,4))]):
        for i in range(n):
            theta=TAU*i/n+.36*j
            x,z=rx*cos(theta),rz*sin(theta)
            axis=unit((-.71*sin(theta),.77,.71*cos(theta)))
            a,b=[("Organic.Aubergine","Organic.Flesh"),("Skin.Tomato","Skin.Tomato"),
                 ("Organic.Courgette","Organic.Flesh"),("Skin.Golden","Skin.Golden")][i%4]
            r=p.rng.uniform(21.89,26.14)
            c=(x,42+3*sin(i*5)+3*j,z)
            if p.far:p.d(a,c,r,12,axis,n=5)
            else:
                disc=p.l(a,c,[(r*.9,-4),(r,-2),(r,2),(r*.85,3.8)] if p.near else
                      [(r,-4),(r,4)],axis,n=(16,8,5),bands={2:a},crease=64)
                disc.faces[-1].mat=b
                if p.near:
                    mottled(disc,lambda x,y,z:(y-42)/15,(.74,.62,.52))
    if p.near:
        for j in range(6):
            a=TAU*j/6
            x,z=64*cos(a),40*sin(a)
            p.s("Pigment.Green",(x,39,z),(5.61,8.84,3.4),n=9,m=5,warp=.052)

def p_577a4384(p):  # A tear-off calendar with a creased dog-ear, red pencilled date and scraps under the clamp
    p.hero=(28,22)
    p.focus((21,104,10),146,-21,28)
    p.b("Timber.Beam",(0,116,-6),(167,232,13),7)
    p.b("Paper.Return",(0,99,10),(151,192,21),4)
    p.b(STAIN,(0,99,20.57),(150,191,1.47),3)
    p.b("Paint.Garnet",(0,204,14),(159,25,32),4)
    p.b("Alloy.Pitted",(0,193,26),(157,13,11),2)
    if p.hi:
        for s in SIGNS:
            p.screw((s*64,193,31.6),5.3)
            tarnish(p,(s*64,193,31.5),3.84)
        for i in range(9):
            x=-67+16.51*i
            p.b(PAPER,(x,187+2*sin(i),25.9),(15.62,11+3*sin(i),1),1,roll=5*sin(i*4),steps=1)
        p.r("Alloy.Tin",(0,224,0),10.7,6.59,6.1,Z,n=(28,14,6))
        p.b(RED,(0,154,21.53),(129,2,1),.36)
        mark(p,(0,169,21.32),"DEC",13,"Pigment.Print")
        p.r("Pigment.Print",(-24,95,21.49),21,15,.68,Z,n=(46,20,6),bevel=.12).transform(
            lambda x,y,z:(x,95+(y-95)*1.65,z))
        p.b("Pigment.Print",(22,126.2,21.47),(40,6.81,.71),1.3)
        p.b("Pigment.Print",(25,94,21.54),(7.3,70.2,.83),1.6,roll=-23)
        mark(p,(0,31,21.33),"BIRTHDAY",10,INK)
        n=p.q(67,27,11)
        p.wire(VERMILION,[(57*cos(t)+1.16*sin(7*t),95+53*sin(t)+3*sin(t*2),21.68)
                         for t in (TAU*i/n for i in range(n))],1.08,n=(7,4,3),closed=True)
        p.skin("Paper.Ivory",lambda u,v:(73-36*u*(1-.95*v),5+40*v,21.48+u*v*6.4),
               (14,6,3),(12,5,2),.63,edge="Paper.Cut")
        if p.near:
            for i in range(9):
                p.b("Paper.Cut",(0,5.21,1.8+i*2.18),(146,5.4,1.39),.53,steps=1)
            p.b("Alloy.Foxed",(0,184,-12.52),(64,17,4),2)
            p.bolts(0,184,-14.5,48,6,2.33,IRON,BACK)
            for j in range(4):scar(p,(61-j*8,65+j*4,21.38),17,.74,RED,Z,11)
    else:
        p.b("Paper.Ruby",(0,94,21.5),(81,67,1),1)
    # Folded cardboard easel and its bottom stop.
    p.b("Paper.Carbon",(0,82,-43),(87,164,6),3,roll=0,axis=Z).transform(
        lambda x,y,z:(x,y,z+.36*(y-80)))
    p.slab("Timber.Walnut",(0,-1,-29),(160,9,104),6)

def p_668c4318(p):  # Rice offered in a rough wheel-thrown bowl. Exposed foot, uneven glaze and separated grains
    p.hero=(25,38)
    p.focus((19,61,24),93,36,35)
    profile=[(21,3),(22,0),(31,0),(32,3),(32,9),(34,11),(44,14),(57,23),(68,35),
             (74,48),(77,62),(76,66),(74,67),(71,65),(71,56),(67,41),(57,29),
             (47,21),(34,16),(17,15)]
    if p.far:profile=[(21,0),(31,0),(32,10),(54,22),(70,43),(76,66),(70,66),(54,29),(30,15)]
    clay=p.l("Clay.Iron",O,profile,n=(63,28,11),bands={0:"Clay.Unglazed",1:"Clay.Unglazed",
        2:"Clay.Unglazed",**{i:"Glaze.Spruce" for i in range(8,19)}})
    clay.transform(lambda x,y,z:(x,y+min(y/43,1)*(.78*sin(atan2(z,x)*4)+.42*cos(atan2(z,x)*7))+(2.4*sin(x*.25)+2.1*sin(z*.56) if abs(y-35)<.1 else 0),z))
    if p.near:
        mottled(clay,lambda x,y,z:1-abs(y-34)/9+.19*sin(x*.27),(.62,.57,.51))
        p.t("Clay.Unglazed",(0,12,0),36,.82,n=53,m=6)
    p.l("Organic.Steamed",O,[(32,15),(52,28),(64,39),(65,44)],n=(31,17,7))
    p.s("Organic.Steamed",(0,51,0),(68,26,68),n=(44,21,8),m=(17,9,5),warp=.018)
    if p.hi:
        for j in range(p.q(113,26,0)):
            r=64*sqrt((j+.4)/p.q(113,26,1))
            a=j*2.39996
            c=(r*cos(a),51+25.9*sqrt(1-(r/68)**2),r*sin(a))
            with p.group(c,Y,p.rng.uniform(-87,93)):
                p.s("Organic.Rice" if j%7 else "Paper.Cut",c,
                    (p.rng.uniform(2.98,4.04),1.94,1.81),n=(6,5,4),m=(4,3,2),warp=.09)

def p_154353ac(p):  # Hot-spring voucher carved from a plank, punched through for a dark cotton cord
    p.hero=(31,19)
    p.focus((0,131,9),104,26,9)
    def outline(u,v):
        x=2*u-1
        return x*(39-9*max(0,(v-.899)*10)),v*171,0
    holes=p.q([(9,15,32,36)],[(4,8,15,17)],[(2,4,6,8)])
    tag=pierced(p,"Timber.Oiled",outline,(41,20,10),(25,13,7),holes,13,"Timber.Plank")
    if p.near:
        mottled(tag,lambda x,y,z:.6*abs(x/39)**5+.65*(1-y/171)**8,(.28,.19,.27))
        for s in SIGNS:
            for i in range(3):
                scar(p,(s*35,31+i*43,6.5),19,1.16,"Timber.Scrape",Z,88)
            p.b("Timber.Incision",(s*31,77,6.57),(1.41,122,.46),.25)
        for y in (16,136):p.b("Timber.Incision",(0,y,6.57),(62,1.61,.46),.37)
        mark(p,(0,30,6.52),"07",14,"Pigment.Print")
        p.text((0,26,-6.61),"12",13,BACK)
        rubs(p,(18,121,6.51),(12,17),"Timber.Scrape",Z,83)
        # Three columns of steam over a shallow bath, drawn in plum lacquer.
    if p.hi:
        for i in range(3):
            x=14*(i-1)
            p.curve("Pigment.Print",[(x,82,6.56),(x-13,96,6.56),(x+11,103,6.56),
                    (x,119-abs(i-1)*6,6.56)],(2.81,1.13),k=(19,8,4),n=(8,4,3))
        p.curve("Pigment.Print",[(-23,73,6.55),(-18,52,6.55),(18,52,6.55),(23,73,6.55)],
                2.3,k=(27,10,4))
        p.b("Pigment.Print",(0,74,6.61),(48,2.64,.56),1.1)
    n=p.q(53,24,10)
    p.wire("Cloth.Plum",[(3*sin(2*t),181.4-30*cos(t),(19.4 if p.far else 17.8)*sin(t))
           for t in (i*TAU/n for i in range(n))],3.46,n=(10,6,3),closed=True)
    if p.hi:
        p.s("Cloth.Plum",(3,165,16),(6.2,7.1,6),n=(15,9,5),m=(8,5,3),warp=.062)
        p.curve("Cloth.Plum",[(4,163,16),(17,165,15),(16,151,21),(34,151,17)],
                (2.6,1.76),k=(19,9,4))

def p_a67c147e(p):  # Two irregular corn fritters and a broken corner, with browned kernels on celadon
    p.hero=(18,49)
    p.focus((24,36,16),91,23,45)
    p.l("China.Bone",O,[(46,4),(46,0),(52,0),(53,5),(71,9),(87,17),(95,20),
          (96,22),(94,24),(78,19),(66,12),(51,9)],n=(46,24,8),
          bands={1:"Clay.Unglazed",7:"China.Ink"})
    for j,(cx,y,cz,w,h,d) in enumerate([(-31,21,-13,36,12.7,39),(32,24,3,38,17.81 if p.far else 15.1,39),
                                         (-12,18.4,41,20,11.4,13)]):
        f=p.s("Organic.Corn",(cx,y,cz),(w,h,d),n=(22,13,6),m=(12,7,4),warp=.061)
        if p.near:
            f.transform(lambda x,a,z:(x,a+.88*sin(x*.31)*cos(z*.24)*max(0,min(1,(a-y+h)*.21)),z))
            mottled(f,lambda x,y,z:.54+.36*sin(x*.36)*cos(.27*z),(.51,.35,.21))
        if p.hi:
            n=p.q(46,17,4) if j<2 else p.q(11,5,3)
            for i in range(n):
                t=i*2.39996
                r=.952*sqrt((i+.48)/n)
                x,z=w*r*sin(t),d*r*cos(t)
                c=(x+cx,y+h*sqrt(1-r*r)-1.29,z+cz)
                with p.group(c,Y,i*37):
                    p.s(["Organic.Corn","Organic.Fried","Skin.Golden","Organic.Seed",
                        "Organic.Corn"][i%5],c,(p.rng.uniform(3.8,6.92),p.rng.uniform(3.09,4.8),p.rng.uniform(4.9,7.32)),
                        n=(7,5,4),m=(4,3,2),warp=.079).transform(
                            lambda a,b,e:(a+.36*(b-c[1]),min(b,c[1]+3.22),e))
    if p.near:
        p.t("Clay.Unglazed",(0,4,0),51.9,1.68,n=45,m=6)
        for i in range(12):
            u,v=radial(i,12,p.rng.uniform(58,64),.31)
            p.s("Organic.Crust",(u,11.4,v),(2.77,2.36,1.97),n=8,m=4,warp=.081)

def p_6f3a8b6e(p):  # A pointed asymmetric shoe last. Split instep, an iron thimble and scored tack holes
    p.hero=(26,28)
    p.focus((-65,77,0),127,-29,43)
    # Cross sections from heel to toe, measured upward from the sole.
    profile=[(-126,7,23,75,-2),(-122,18,16,91,-3),(-110,26,12,102,-4),
         (-96,29,10,104,-4),(-58,32,11,104,-3),(-35,32,17,98,-1),
         (-8,35,16,75,2),(23,41,6,55,4),(49,46,1,42,5),(70,44,0,37,5),
         (91,39,2,31,4),(114,28,6,26,2),(134,12,12,22,0),(137,4,15,19,0)]
    if p.far:profile=[profile[j] for j in (0,2,3,5,6,7,8,9,10,12,13)]
    n=p.q(42,20,12)
    stations=loft_spline(profile,p.q(4,2,1))
    rings=[]
    for x,r,lo,hi,z in stations:
        ring=[]
        for i in range(n):
            a=TAU*i/n
            b=max(0,min(1,.53+.55*sin(a)))
            y=max(3.82 if p.far else 1.36,lo+(hi-lo)*b)
            if -100<x<-55 and b>.97:y=104.16
            ring.append((x,y,z+r*cos(a)*(1.036-.37*b)*(1+.076*cos(a))))
        rings.append(ring)
    last=p.loft("Timber.Birch",rings,crease=67)
    if p.near:
        mottled(last,lambda x,y,z:(14-y)*.04+((x-91)/78 if x>91 else 0),(.39,.36,.35))
        for f in last.faces:
            vs=[last.vertices[j] for j in f.ids]
            if min(q[0] for q in vs)<=-33 and max(q[0] for q in vs)>-33:f.mat=WALNUT
    p.d("Alloy.Pitted",(-78,103.4,-3),13.6,5,n=(35,14,7))
    if p.hi:
        p.d(INK,(-78,105.83,-3),8,1.44,n=(25,12,6))
        p.r("Alloy.OldNickel",(-78,106,-3),12.8,8,2,n=(33,15,6))
        for s in SIGNS:
            p.d("Alloy.Pitted",(-42,56,s*23-1),10,14,mul(Z,s),n=(27,10,5))
            p.screw((-42,56,s*30-1),6,mul(Z,s))
        if p.near:
            with surface_print(p,last,0):
                mark(p,(-83,76,0),"24",15,"Timber.Incision",thick=.129)
            for j in range(10):
                x=55+3*(j%5)
                p.d("Timber.Incision",(x,4.71,(-12 if j<5 else 20)+2*sin(3*j)),1.21,6.92,Y,n=9)

def p_c7b8e117(p):  # Crystal stem glass with the last mouthful of red wine and an oxidised foil charm
    p.hero=(27,15)
    p.focus((11,157,10),111,21,32)
    glass="Crystal.Optical"
    if p.far:
        p.l(glass,O,[(36,0),(38,3),(5,10),(4,113),(35,131),(46,161),(38,217),
            (35,217),(42,161),(31,134),(10,121)],n=11)
        p.d("Pigment.Print",(0,138,0),37,12,n=9)
        return
    p.l(glass,O,[(31,0),(38,1),(39,2),(38,3),(23,4),(12,6),(7,10),(4,16),
             (3.14,26),(3.35,105),(4,111),(7,115),(13,118),(24,122),(35,131),
             (43,145),(46,161),(45,178),(42,199),(38,217),(36,217),(40,199),
             (43,178),(44,161),(41,145),(33,133),(23,125),(12,121)],
             n=(67,31,11),crease=69)
    p.l("Pigment.Print",(0,0,0),[(12,120),(23,124.5),(32.5,132),(39.6,143),
                (40.5,145),(38.5,144)],n=(57,22,7))
    if p.hi:
        p.t("Crystal.Flint",(0,217,0),37,1.04,n=(62,24,6),m=(8,5,4))
        p.t("Alloy.Foxed",(0,20,0),5.2,1.21,n=(29,13,6),m=(7,5,3))
        p.r("Alloy.Foxed",(6,16,2),5.44,3.94,1.43,Z,n=(23,10,4))
        p.d("Alloy.Gilt",(9,10,3),5.4,1.4,Z,n=(19,8,5))
        if p.near:
            p.t("Pigment.Print",(0,144,0),40.27,.72,n=53,m=5)
            for i in range(16):
                u,v=radial(i,16,44.6)
                p.s("Crystal.Optical",(u,176+7*sin(i*5),v),(1,2.1,1.01),n=8,m=4)


def p_5e29a38d(p):  # Pier beacon with salt-green seams, stepped Fresnel glass and bolted protective cage
    p.hero=(29,19)
    p.focus((32,181,31),184,39,17)
    metal="Alloy.Pitted"
    shell="Paint.Moss"
    p.l(metal,O,[(95,0),(101,4),(101,16),(96,20),(78,23),(72,45),(64,48)],
        n=(41,21,8))
    p.d(shell,(0,49,0),78,31,n=(41,16,6))
    glass="Glass.Signal"
    prof=[(54,59),(63,68)]
    if p.hi:
        for i in range(9):
            y=75+15*i
            prof+=([(63,y-4),(68,y-1),(68,y+2),(61,y+8)] if p.near else [(68,y),(62,y+8)])
    prof+=[(63,213),(58,218)]
    fresnel=p.l(glass,O,prof,n=(47,21,7),crease=43)
    p.l(shell,O,[(78,208),(81,212),(81,223),(78,227),(73,228),(68,240),
         (51,252),(28,262),(19,264),(16,277)],n=(45,19,7))
    if p.hi:
        for i in range(5):
            x,z=radial(i,5,72.3,.58)
            p.d("Alloy.OldNickel",(x,137,z),4.13,177,n=(13,7,3))
            p.d("Alloy.Foxed",(x,229,z),6.17,8,n=6)
            p.d(metal,(x*1.19,22,z*1.19),7,10,n=6)
            if p.near:
                p.screw((x,233,z),4,Y)
                p.d("Oxide.Verdigris",(x*1.19,21.1,z*1.19),8.41,1.66,n=12)
        p.r(metal,(0,289,0),20,12,11,Z,n=(29,13,5))
        for h in (63,212):
            p.t("Alloy.Foxed",(0,h,0),76,3,n=(36,16,6),m=(7,4,3))
        if p.near:
            mottled(fresnel,lambda x,y,z:.57*abs(y-134)/73,(.57,.74,.58))
            p.t("Oxide.Verdigris",(0,21,0),88,1.5,n=36,m=6)
    else:
        for s in SIGNS:p.rod(metal,(71*s,62,19),(71*s,215,19),5,n=4)
        p.d(metal,(0,288,0),20,11,Z,n=5)

def p_59f375b1(p):  # Asymmetrical cut quill in a fluted ink pot. The vexillum has split barbs and an exposed shaft
    p.hero=(32,18)
    p.focus((2,70,7),119,-29,25)
    p.l("Alloy.Pitted",O,[(48,0),(52,3),(52,8),(49,11),(33,14)],n=(36,18,7))
    p.l("Glass.Bottle",O,[(30,11),(35,14),(39,22),(38,36),(32,48),
        (23,55),(21,59),(23,64),(21,68),(16,68),(16,37)],n=(42,19,7))
    p.d(INK,(0,56,0),18,8,n=(28,12,5))
    if p.hi:
        p.r("Alloy.Gilt",(0,63,0),24,17,7,n=(33,16,5))
        flutes(p,(0,28,0),38.4,18,29,Y,"Glass.Bottle",.063)
        p.d("Pigment.Print",(0,60,0),17.3,3,n=(22,13,7))
    def stem(t):
        return -2+47*t+42*t*t,53+229*t,-1-21*t+12*t*t
    n=p.q(34,17,6)
    p.wire("Paper.Cut",[stem(i/(n-1)) for i in range(n)],
           [2.81-2.43*i/(n-1) for i in range(n)],n=(13,7,3))
    for s in SIGNS:
        def vane(u,v):
            t=.204+v*.793
            x,y,z=stem(t)
            width=(27+6*s)*(.04+.96*sin(pi*v**.82)**.71)
            for a in (.16+.08*s,.21+.06*s,.56,.71+.11*s,.77+.1*s):
                width*=1-.34*max(0,1-abs(v-a)/.014)
            return x+s*u*width,y+u*width*(.59-.49*s)+sin(13*v)*u,z+u*(4+5*sin(5*t+s))
        mat="Paper.Ivory" if s>0 else "Paper.Return"
        if p.far:
            pierced(p,mat,vane,5,2,[],1.45,"Flora.Bast")
            continue
        wing=p.skin(mat,vane,(66,19,5),(7,4,2),.63,edge="Flora.Bast")
        if p.near:
            mottled(wing,lambda x,y,z:(y-187)/133+.11*sin(y*.65),(.52,.44,.38))
            for i in range(18):
                t=(i+.4)/19
                p.rod("Paper.Cut",vane(.01,t),vane(.91,t),.37,n=5,bevel=0)
    if p.near:
        p.rod(INK,stem(.004),stem(.11),2.74,n=15)
        for j in range(4):
            x,z=radial(j,4,21)
            p.s("Residue.Oil",(x,66,z),(2.3,1.1,3.31),n=9,m=5)

def p_c7bc7cf7(p):  # A compressed lump of sugar. Rounded mould shoulders, a chipped corner and coarse crystals
    p.hero=(37,29)
    p.focus((4.2,12,4),15,47,31)
    sugar="Mineral.Sugar"
    n=p.q(56,28,12)
    m=p.q(32,15,6)
    rings=[]
    def edge(a):
        return min(1,abs(a)**.23)*(-1 if a<0 else 1)
    for i in range(m):
        v=i/(m-1)
        level=-1+2*v
        w=(7.64 if p.near else 7.87)*(.98+.02*cos(v*pi)-.14*abs(level)**15)
        ring=[]
        for j in range(n):
            a=TAU*j/n
            x,z=w*edge(cos(a)),w*edge(sin(a))
            y=7.39+7.39*level
            if i not in (0,m-1):
                e=p.rng.uniform(-.147,.147)
                x+=e*cos(a)
                z+=e*sin(a)
                y+=p.rng.uniform(-.094,.094)
                missing=max(0,x+z+y-23.9)
                x-=.35*missing
                y-=.31*missing
                z-=.36*missing
            if i==m-1:
                x-=max(0,x+z-9.5)*.65
                z-=max(0,x+z-9.6)*.6
            ring.append((x,y,z))
        rings.append(ring)
    block=p.loft(sugar,rings,crease=44)
    if p.hi:
        for j in range(p.q(143,37,0)):
            x,z=p.rng.uniform(-6.1,6.1),p.rng.uniform(-6.1,6.1)
            if x+z>9.1:continue
            w=p.rng.uniform(.23,.6)
            p.b("Mineral.Sugar" if j%4 else "Paper.Fuzz",(x,14.74,z),(w,w*.72,w*.86),0,0,roll=17*j,axis=Y)
        if p.near:
            for j in range(79):
                a=p.rng.randrange(n)
                k=p.rng.randrange(3,m-2)
                x,y,z=rings[k][a]
                p.b("Mineral.Sugar" if j%2 else "Paper.Fuzz",(x,y,z),(.32,.34,.37),0,0,roll=53*j)

def p_a3bcf810(p):  # Room key on a russet bakelite fob. Punched eye, split ring, milled ward and cut teeth
    p.hero=(23,57)
    p.focus((-11,8,0),81,19,37)
    label="Paint.Garnet"
    # The key lies at an angle to the tag resting on the same table.
    profile=[(-138,4,6,1),(-133,16,8,3),(-87,58,8,3),(-75,60,8,3),(-25,27,8,3),(-20,15,8,3)]
    p.hull(label,[(x,w,h,r,0,4) for x,w,h,r in profile],X,steps=(5,2,0))
    p.r("Alloy.Patina",(-17,4,0),9.6,5.63,6,n=(32,14,6))
    p.t("Alloy.Tin",(-5,10.78,0),9.34,1.39,Z,n=(44,20,8),m=(9,5,3))
    with p.group(O,Y,-19):
        p.r("Alloy.OldNickel",(14,1.71,0),13.41,7.24,3.37,n=(34,15,6))
        p.slab("Alloy.Tin",(44,1.71,0),(46,2.91,12),1.21)
        if p.hi:
            p.slab("Alloy.Pitted",(29,2,0),(7,4,15.6),1)
            p.slab("Alloy.File",(47,3.11,2),(41,.73,2.36),.44)
            for j,h in enumerate([4,2,4,6,2,4]):
                p.slab("Alloy.OldNickel",(36+5.6*j,1.73,-6-h*.38),(5.72,2.82,h),.89)
            p.slab("Alloy.OldNickel",(67,1.71,0),(7,2.8,8),3.24)
            if p.near:
                p.t("Alloy.Tin",(14,3.24,0),11.8,.66,n=36,m=6)
                rubs(p,(56,3.17,3),(18,2),"Alloy.Pitted",Y,7,9)
    if p.hi:
        mark(p,(-81,8.02,-2),"237",23,"Paper.Cut",Y,180,thick=.117)
        p.text((-81,8.04,15),"ROOM",6,Y,pale=True,roll=180)
        if p.near:
            p.wire("Alloy.Patina",[(x,8.02,z) for x,z in [(-127,0),(-86,-24),(-76,-24),
                (-27,-8),(-26,8),(-76,24),(-86,24)]],.74,n=6,closed=True)
            p.text((-83,.136,2),"RETURN",9,(0,-1,0),pale=True)
            rubs(p,(-44,8,2),(17,8),"Alloy.Bare",Y,26)
            p.t("Alloy.Tin",(-5,10.78,.98),9.64,.93,Z,n=31,m=6)

def p_7fab0b7a(p):  # Double-walled tea spout, foot ring and bent cane handle in paired ears
    p.hero=(31,22)
    p.focus((33,114,14),152,45,22)
    glaze="Glaze.Pine"
    profile=[(34,2.5),(35,0),(42,0),(43,6),(54,10),(66,20),(75,39),(79,55),
        (75,74),(67,88),(54,97),(43,101),(43,106),(38,106),(38,97),(51,93),(68,67),(55,24)]
    if p.far:profile=[(38,0),(42,8),(68,23),(78,51),(68,87),(42,105),(32,102)]
    body=p.l(glaze,O,profile,n=(47,21,8),bands={1:"Clay.Unglazed",2:"Clay.Iron"})
    if p.near:mottled(body,lambda x,y,z:(21-y)/22+.14*sin(x*.1),(.41,.52,.37))
    p.l("Glaze.Spruce",O,[(36,101),(47,105),(44,109),(34,112),(16,115),(7,116),
            (7,120),(12,124),(11,128),(5,130)],n=(34,15,6))
    spout=[(19,52),(22,71),(19,88),(13,102),(10,116),(11,133),(12,141),
            (8,141),(7,132),(6,114),(9,102),(16,81),(15,52)]
    if p.far:spout=[(20,52),(19,87),(11,141),(6,141),(12,86),(12,52)]
    def bend(x,y,z):
        a=.98*min(1,max(0,(x-59)/65))
        return x-y*sin(a),37+.89*(x-58)+y*cos(a),z
    p.l(glaze,O,spout,X,n=(34,16,6),loop=True,crease=58).transform(bend)
    if p.hi:
        p.d("Clay.Foot",(114,0,0),7.71,5,X,n=(19,8,4)).transform(bend)
        p.t("Clay.Iron",(0,104,0),44,1.54,n=(38,15,6),m=(6,4,3))
        p.d(INK,(-22,113.9,0),2.4,2,n=(12,6,4))
    for s in SIGNS:
        if p.far:p.d(glaze,(s*62,92,0),14,12,Z,n=6)
        if p.hi:p.r(glaze,(s*62,95,0),14,7.3,14,Z,n=(24,12,6))
    def arch(t):
        return 71*cos(t),90+114*sin(t),3*sin(t)
    n=p.q(36,17,7)
    p.wire("Flora.Bast",[arch(pi*i/(n-1)) for i in range(n)],6.43,n=(11,7,4))
    if p.hi:
        for s in SIGNS:
            p.rod("Flora.Bast",(s*70,91,0),(s*59,98,0),5.2,n=(13,6,4))
        for j in range(12):
            t=1.14+j*.078
            axis=unit(sub(arch(t+.001),arch(t-.001)))
            p.d("Cloth.Wool" if j in (0,11) else "Flora.Bast",arch(t),7.87,6.12,
                axis,n=(13,6,4))
        if p.near:
            for s in SIGNS:
                for k in range(5):
                    p.t("Cloth.Wool",(s*70.1,103+k*3.2,0),6.4,1.67,n=15,m=5)

def p_0911408c(p):  # Hooded pedestrian light with separate countdown and green walking display
    p.hero=(36,16)
    p.focus((4,217,180),366,29,11)
    outer="Paint.Asphalt"
    p.b(outer,(0,338,0),(382,676,178),39,9)
    p.b("Paint.Petrol",(0,339,91),(374,666,36),32)
    for y in (177,499):
        p.d("Alloy.Blackened",(0,y,111),153,31,Z,n=(48,20,7))
        p.d(INK,(0,y,126),137,9,Z,n=(41,19,7))
        def hood(u,v):
            a=(u-.5)*3.81
            r=153-v*2
            return r*sin(a),y+r*cos(a),117+v*(137+72*cos(a))
        p.skin(outer,hood,(6,4,2),(34,14,6),7,edge="Alloy.Zinc")
        if p.hi:
            p.t("Alloy.Pitted",(0,y,124),143,4,Z,n=(37,16,8),m=(6,4,3))
            p.bolts(0,y,109,324,275,7)
            if p.near:
                p.wire("Alloy.Zinc",[hood(i/34,1) for i in range(35)],4.1,n=6)
                for x in (-125,125):
                    rubs(p,(x,y-126,109),(48,22),"Alloy.Bare",Z,14)
    if p.hi:
        p.slab("Alloy.Pitted",(0,338,-88),(376,61,36),7)
        p.b("Alloy.Blackened",(0,340,-103),(217,335,25),22)
        grille(p,(0,343,-115.5),165,233,13,INK,BACK)
        p.bolts(0,340,-115.52,194,300,9,IRON,BACK)
        p.d(GLOW,(22,257,131),19,8,Z,n=(28,12,5))
        for i,(x,y,w,h,a) in enumerate([(-4,211,30,57,-19),(-44,208,14,62,-45),
              (31,192,15,51,54),(-34,145,21,96,-27),(19,153,22,67,42),(42,103,19,52,-13)]):
            p.b(GLOW,(x,y,131.25+i*.19),(w,h,6),w*.42,roll=a,steps=(3,1,0))
        for x,y,w,h in [(-49,576,62,14),(-49,499,62,14),(-49,423,62,14),
                       (-85,538,14,63),(-85,462,14,60),(-13,461,14,63),
                       (47,576,56,14),(77,538,14,63),(77,460,14,61)]:
            p.b(AMBER,(x,y,132),(w,h,7),5,steps=(1,0,0))
    else:
        p.b("Alloy.Blackened",(0,340,-103),(217,335,34),12)
        p.b(GLOW,(0,177,131),(42,149,7),3,roll=-17)
        p.b(AMBER,(0,500,131),(122,141,7),6)


def p_903c3092(p):  # Lending slip with a checked-out stack of dates and the same flourish on several lines
    p.hero=(19,55)
    p.focus((3,4,-27),99,17,61)
    p.slab("Paper.Return",(0,1.01,0),(113,2.02,177),4)
    with p.group(O,Y,-4):
        p.slab(STAIN,(0,2.33,-42),(93,1.16,149),3)
        if p.hi:
            for i in range(10):
                p.slab("Paper.Teal",(0,2.91,-85+i*11),(84,.073,.38),0,0)
            p.slab("Paper.Teal",(-10,2.923,-39),(.41,.081,114),0,0)
            if p.near:
                mark(p,(0,2.91,-103),"LIBRARY",8,INK,Y,180)
                for i in range(7):
                    z=-79+11*i
                    code=["04 06","04 20","05 11","06 21","08 08","10 02","12 14"][i]
                    mark(p,(-26,2.914,z),code,5.5,"Pigment.Print",Y,178+i%4)
                    # Free pen strokes, no real borrower names or numbers.
                    for j in range(3+(i%2)):
                        x=-3+8*j+.57*i
                        p.curve("Pigment.Print",[(x,2.95,z+.71),(x+.5+(i%2)*2,2.95,z-5.23+j%3),
                                (x+2,2.95,z+3.52),(x+7,2.95,z-.63)],.21,n=5,k=9)
                    if i%2==0:
                        p.rod("Pigment.Print",(-3,2.96,z+1.91),(26,2.96,z+1.3),.17,n=5)
    p.slab(KRAFT,(0,3.34,51),(111,1.04,74),2)
    if p.hi:
        p.slab("Paper.Cut",(0,3.82,16),(108,.61,5),2)
        p.slab("Paper.Ivory",(0,4.04 if p.mid else 3.95,49),(72,.86 if p.mid else .61,36),1)
        mark(p,(0,4.27,47),"DUE",11,"Pigment.Print",Y,180)
        if p.near:
            p.border("Pigment.Print",(0,4.26,49),64,27,4,.39,Y,6)
            for s in SIGNS:
                p.slab("Paper.Return",(s*52,3.63,52),(5,.61,68),1.4)
                rubs(p,(s*52,3.94,65),(7,2.6),PAPER,Y,88)
            scar(p,(3,4.23,59),40,.59,"Pigment.Print",Y,6)
    else:p.slab(PAPER,(0,3.89,49),(71,1.5,36),1)
