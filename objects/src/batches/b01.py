"""Speculative technologies, domestic dreams and field instruments."""
from wear import *


def p_dc580713(p):  # Airlock wheel, dipped rim, six webs and a keyed bronze hub
    p.stock={RED:"Paint.Garnet",BRASS:"Alloy.Pitted",HIDE:"Alloy.Blackened"}
    p.hero=(26,43)
    p.focus((68,47,75),140,-32,35)
    p.d(GUN,(0,6,0),62,12,n=(60,24,8))
    p.d(BLACK,(0,14,0),52,6,n=(44,16,6))
    p.l(IRON,O,[(32,15),(33,21),(27,27),(25,56),(27,59),(22,64)] if p.hi
        else [(28,13),(25,71)],n=(44,20,6))
    rim=p.t(RED,(0,48,0),140,(13,14),n=(68,32,10),m=(10,8,4))
    if p.hi:
        for f in rim.faces:
            x,y,z=rim.vertices[f.ids[0]]
            a=atan2(z,x)
            grab=sin(6*a+.27)+.36*sin(19*a)-.14*cos(39*a)
            if y>52 and grab>.86:
                f.mat="Alloy.Tin" if grab>1.17 else "Paint.Primer"
            elif y<45 and sin(12*a+.6)>.77:f.mat=RUST
    for i in range(6):
        with p.group(angle=i*60,axis=Y):
            p.beam(RED,(0,38,20),(0,48,136),16,11)
            if p.near:
                p.rod(IRON,(0,46,115),(0,47.3,130),9)
                p.rod(RED,(0,45,100),(0,46.8,116),8.9)
                p.screw((0,12.6,56),3.9,Y)
                p.d(RUST,(0,12,56),5,1.5,n=12)
                p.screw((0,61.8,19),2.25,Y,BRASS)
    if p.hi:
        p.d(BRASS,(0,64,0),18,6,n=(36,16,5))
        p.d(BLACK,(0,68,0),11,5,n=6)
        p.d(SATIN,(0,71,0),6.5,2.7,n=(20,12,6))
    if p.near:
        p.d(IRON,(0,-.3,0),23,1.6,n=20)
        p.d(INK,(0,-1.02,0),12,1.1,n=6)
        for j in range(6):
            x,z=radial(j,6,47)
            p.d(RUBBER,(x,0,z),5,1.2,n=8,bevel=0)
        p.t(BRASS,(0,29,0),25,2)
        p.t(IRON,(0,17,0),47,1.8)
        for i in range(12):
            with p.group(axis=Y,angle=30*i+14):
                p.t(HIDE,(0,48,140),13.4,1.22,X,n=16,m=6)

def p_800b0110(p):  # Nursery blocks with routed edges, mismatched faces and raised letter strokes
    p.stock={TEAL:WINE,GREEN:GREEN,OCHRE:'Paint.Primer',BLUE:"Paint.Petrol",RED:"Timber.Red",ASH:"Timber.Drift"}
    p.focus((-22,60,23),65)
    p.hero=(25,18)
    for i,(x,y,tilt,paint) in enumerate([(-44,22,-1,BLUE),(0,22,0,WINE),(44,22,1,GREEN),
              (-22,65.8,-4,OCHRE),(22,65.8,-4,RED),(0,109.6,6,TEAL)]):
        with p.group((x,y,0),Y,tilt):
            p.b(ASH,(x,y,0),(43.2,44,43),4,2,steps=(4,2,0))
            for side in ([1,-1] if p.near else [1]):
                p.b(paint,(x,y,side*21.5),(37,37,1.22),3,steps=(3,1,0))
                if p.hi:
                    p.b(ASH,(x,y,side*22.04),(32,32,.7),2,steps=(3,0,0))
            if p.hi:
                lines=[(-10,-10,-10,10),(-10,10,0,0),(0,0,10,10),(10,10,10,-10)]
                if i%2: lines=[(-9,-10,0,10),(0,10,9,-10),(-6,-3,6,-3)]
                for x1,y1,x2,y2 in lines:
                    p.b(paint,(x+(x1+x2)/2,y+(y1+y2)/2,22.52),
                        (hypot(x2-x1,y2-y1)+1.2,3.85,.64),1.1,
                        roll=atan2(y2-y1,x2-x1)*180/pi,steps=(2,0,0))
            if p.near:
                rubs(p,(x-6,y+17.3,22.11),(13,1.7),"Timber.Scrape",count=4)
                rubs(p,(x+7,y-10.4,22.39),(8,4),WALNUT,angle=-25,count=2)
                for sign in SIGNS:
                    p.b(paint,(x+sign*21.45,y,0),(34,34,1.3),3,axis=X,steps=(3,1,0))
                    p.d(ASH,(x+sign*21.9,y,0),13,1.1,X,n=20)
                    p.d(paint,(x+sign*22.5,y,0),8,1,X,n=6)

def p_1bdf8f08(p):  # Cross-drilled motorcycle rotor. Each vent has a countersink and a through wall.
    p.focus((95,72,11),137)
    if p.far:
        rotor=p.r("Alloy.Tempered",(0,157,0),154,102,9,Z,n=12)
        for f in rotor.faces:
            vs=[rotor.vertices[j] for j in f.ids]
            if abs(vs[0][2]-vs[2][2])<.01:
                f.uv=tuple((.5+x/316,.5-(y-157)/316) for x,y,z in vs)
    else:
        n,q,bands=(18,3,2) if p.near else (14,2,1)
        disc=Part("cross-drilled rotor","Alloy.Tempered",47)
        nodes={}
        def at(i,j,s):
            key=i%(n*q),j,s
            if key not in nodes:
                x,y=radial(i,n*q,102+j*52/(q*bands))
                nodes[key]=disc.vertex((x,157+y,4.5*s))
            return nodes[key]
        def deck(ids):
            vs=[disc.vertices[k] for k in ids]
            disc.face(ids,uv=[(.5+x/316,.5-(y-157)/316) for x,y,z in vs])
        uv=[(i,0) for i in range(q)]+[(q,i) for i in range(q)]+[(q-i,q) for i in range(q)]+[(0,q-i) for i in range(q)]
        for row in range(bands):
            for sector in range(n):
                # The second row trails the first, as on a swept braking track.
                a=TAU*(sector+(.39 if row==0 else .65))/n
                r=102+(row+.5)*52/bands
                sx,sy=sin(a),cos(a)
                loops=[]
                for side in SIGNS:
                    path=[at(q*sector+i,q*row+j,side) for i,j in uv]
                    cut=[]
                    wall=[]
                    for i,j in uv:
                        u,v=i/q-.5,j/q-.5
                        dx,dy=u/hypot(u,v),v/hypot(u,v)
                        def pt(rad,z):
                            return disc.vertex((r*sx+rad*(dx*sy+dy*sx),157+r*sy+
                                    rad*(dy*sy-dx*sx),side*z))
                        cut.append(pt(4.7,4.5))
                        if p.near:wall.append(pt(3.85,3.69))
                    for i in range(len(path)):
                        j=(i+1)%len(path)
                        deck([path[i],path[j],cut[j],cut[i]])
                    if wall:stitch(disc,cut,wall,"Alloy.File")
                    loops.append(wall or cut)
                stitch(disc,*loops,"Alloy.Blackened")
        for j in (0,q*bands):
            stitch(disc,[at(i,j,-1) for i in range(q*n)],[at(i,j,1) for i in range(q*n)],GUN)
        p.put(disc)
    p.r("Alloy.Blackened",(0,157,-3),106,89,10,Z,n=(64,22,8))
    p.r(GUN,(0,157,-5),49,28,18,Z,n=(48,18,6))
    for i in range(6):
        with p.group((0,157,0),Z,i*60):
            p.b(GUN,(4,224,-5),(23,56,10),5,roll=-10)
            if p.hi:
                p.d("Alloy.OldNickel",(0,255,3),7.2,7,Z,n=(16,8,4))
                p.d(BLACK,(0,255,6.5),3.5,2,Z,n=6)
            if p.near:
                p.d(INK,(0,195,4),5.6,1,Z,n=12)
                p.d("Alloy.Bare",(0,255,-8),7,3,Z,n=12)
    p.slab("Resin.Moulded",(0,6,0),(141,12,79),10)
    for j in SIGNS:
        p.b("Paint.Garnet",(0,26,j*18),(122,43,26.5),13)
        if p.hi:
            for x in SIGNS:
                p.d("Paint.Garnet",(x*31,28,j*29),17,12,Z,n=(28,12,6))
                p.screw((x*31,28,j*35),6,(0,0,j))
                tarnish(p,(x*31,28,j*35),7,(0,0,j),steps=4)
    if p.near:
        p.bolts(0,0,0,118,54,5,axis=(0,-1,0))
        p.slab(GUN,(0,-.3,0),(71,1.7,32),5,steps=1)
        rubs(p,(1,40,31.24),(23,6),count=5)

def p_9a62074a(p):  # Vent grating with staggered folded louvres
    p.stock={BLACK:"Alloy.Blackened",IRON:"Alloy.Pitted",GREY:"Paint.Asphalt",SATIN:"Alloy.Tin"}
    p.focus((97,188,28),153)
    p.b(BLACK,(0,120,-21),(330,240,39),14)
    p.b(GUN,(0,121,0),(303,212,12),10)
    p.b(INK,(0,120,6),(272,184,10),8)
    if p.hi:
        p.border(SATIN,(0,120,9),285,195,12,5)
        p.bolts(0,120,6,286,196,4)
        p.bolts(0,120,-40.5,301,211,5,axis=BACK)
    for x in SIGNS:
        p.b(GREY,(x*133,120,18),(13,185,41),4)
        if p.near:
            p.b(GUN,(x*135,120,39),(5,162,2),2)
            for i in range(3):
                p.screw((x*135,43+i*77,40),3)
    for i in range(8):
        with p.group((0,43+i*22,23),X,-24):
            p.b(IRON,(0,43+i*22,23),(257,6,34),2)
            if p.near:
                p.b(SATIN,(0,41+i*22,39),(256,6,4),1)
                for x in ((-93,) if i%2 else (83,)): 
                    rubs(p,(x,41+i*22,41),(44,3.5),"Oxide.Crust" if i<4 else "Alloy.File",count=4)
                p.b(BLACK,(0,45+i*22,8),(255,5,4),1)
    if p.near:
        for j in range(12):
            p.b(RUBBER,(-110+j*20,120,-41),(9,180,2),2)
        for x in SIGNS:
            for y in (43,120,197):
                scar(p,(x*135,y-7,40),11,1.9,'Oxide.Crust',Z,88)
            for j in range(6):
                y=30+34*j
                p.b(RUST,(x*149,y,6),(4,15,3),1.7,steps=(2,0,0))
                p.b(GUN,(x*148,y,8),(6.5,9,3.2),1.2,steps=(2,0,0))
        for i in range(6):
            x=-110+i*36
            scar(p,(x,22,6),17+i*2,2.9,"Oxide.Wash",roll=4)
            p.screw((x,22,6),3,mat="Alloy.Pitted")

def p_ee6a022d(p):  # Field motion detector with a hooded radar screen
    p.stock={SAGE:"Paint.Moss",GREEN:"Paint.Asphalt",BRASS:"Alloy.OldNickel",BOOT:"Resin.Polish"}
    p.focus((-18,142,51),105,-24,13)
    p.b(GRIP,(0,50,0),(64,100,55),13)
    p.slab(GUN,(0,5.4,0),(74,13.2,64),7)
    p.b(SAGE,(0,146,0),(164,119,80),16,4)
    p.b(GUN,(0,146,39),(154,105,14),13)
    p.b(RUBBER,(-18,146,45),(109,84,11),12)
    p.b(LENS,(-18,146,50),(96,71,7),13)
    p.b(BLACK,(-17,190,55),(112,7,36),3)
    p.b(GREEN,(0,146,-41),(117,79,16),8)
    p.d(GUN,(60,176,47),14,17,Z)
    p.d(RED,(57,111,47),9,8,Z)
    if p.hi:
        p.b(IRON,(0,204,0),(137,6,53),2)
        for j in range(5):
            p.slab(BOOT,(0,16+j*13,0),(66,6,57),11)
        for j in range(4):
            p.b(BLACK,(56,132+j*7,46),(21,3,5),1)
        for rad in (15,28,41):
            pts=[(-18+sin(a)*rad,119+cos(a)*rad,53.52)
                 for a in [j*pi/24 for j in range(-11,12)]]
            p.wire(GLOW,pts,.52,(6,4,3))
        p.d(GLOW,(-33,139,53.6),2.4,.7,Z,n=12)
        p.bolts(0,146,45.9,139,91,2.8)
    if p.near:
        p.t(BRASS,(60,176,55),11,1.7,Z,n=28)
        p.b(IVORY,(59,181,55.6),(2,9,.8),.6)
        p.b(INK,(0,146,-49),(88,65,2),4)
        p.bolts(0,146,-50,79,56,2.5,axis=BACK)
        for i in range(7):
            p.b(GUN,(0,122+8*i,-51),(57,3.4,4),1)
        for i in range(11):
            p.b(BLACK,(-55+11*i,207,0),(6,1,43),.3)
        for a in range(0,360,20):
            x,y=radial(a,360,13.8)
            p.d(GRIP,(60+x,176+y,50),1.1,7,Z,n=6,bevel=0)
        p.rod(GLOW,(-18,119,53.6),(8,147,53.6),.63,n=5)
        p.bolts(0,-1.2,0,53,43,3,axis=(0,-1,0))
        p.text((56,195,46.05),"GAIN",6)
        p.text((57,99,46.05),"RST",5)
        for xx in (-75,75):
            rubs(p,(xx,159,40),(24,4),"Alloy.File",angle=90,count=6)
        for y in (119,160):
            p.rod("Dust.Seam",(-71,y,50.45),(-71,y+11,50.45),.75,6)
        p.ticks((60,176,46),16.1,13,210,mat=PAPER,length=.134,thick=.029)
        p.t("Resin.Polish",(57,111,51),6.8,1.3,Z,24,6)
        p.border("Alloy.Pitted",(0,146,-49),103,71,6,1.5,n=6,steps=4)
        rubs(p,(0,51,27.5),(25,9),"Dust.Seam",angle=-11,count=6)

def p_ab7fa529(p):  # Hand-cut optical prism, silver prongs, open back and retired cord
    p.focus((0,29,4),24)
    p.hero=(32,22)
    tri=[(-20.5,2),(20.5,2),(1.45,36),(-1.45,36)]
    levels=[]
    for z,s in ([(-5,.64),(-3.2,.98),(-2,1),(2.5,1),(4.5,.81),(5.3,.61)] if p.hi else
                [(-4.8,.76),(-3,1),(2,1),(5.3,.67)]):
        levels.append([(s*x,13+s*(y-13),z+.035*x*(1-s)) for x,y in tri])
    p.loft("Crystal.Optical",levels,crease=12,bands={0:"Crystal.Flint",4:"Crystal.Flint"} if p.hi else {})
    p.b("Alloy.OldNickel",(0,1.55,0),(43,3.1,7.9),1.15)
    for i in SIGNS:
        p.beam("Alloy.Tin",(i*20,2,0),(i*1.3,35,0),2.1,2.3)
        if p.hi:
            for z in SIGNS:
                p.rod("Alloy.OldNickel",(19*i,1,z*2.7),(i*15.9,6.7,3.7*z),1.17)
                p.s("Alloy.Bare",(i*15.9,6.7,3.7*z),(1.29,1.25,.99),n=(14,7,4),m=(8,4,3))
            p.screw((i*12.8,1.56,3.95),.98)
    p.d("Alloy.Blackened",(0,35.4,0),3.8,4.3,n=(38,16,6))
    p.t("Alloy.OldNickel",(0,41.65,0),5.4,1.19,Z,n=(46,18,7),m=(9,5,4))
    p.t(LEATHER,(0,49.45,0),3.6,1.24,X,n=(30,12,6),m=(8,4,3))
    if p.near:
        for i in range(4):
            p.t("Alloy.File",(0,33.9+i*.97,0),3.81,.26,n=25,m=6)
        rubs(p,(0,1.32,3.96),(16,1.55),GUN,angle=1)
        p.text((0,1.5,-3.97),"925",1.8,BACK,True)
        for i in SIGNS:
            p.rod("Alloy.Blackened",(i*13.8,2,-3.33),(i*2.7,32,-2.3),.73)
            p.rod("Alloy.OldNickel",(i*12,2,-3.4),(i*2.7,21,-2.38),.52)

def p_86701f98(p):  # Enamelled writing surface, ink dilution and feathered splatter in a shared UV chart
    p.hero=(31,14)
    p.focus((83,195,17),256)
    p.b("Alloy.Blackened",(0,196,0),(560,392,25),21)
    face=p.b(BONE,(0,196,12),(533,364,5),9)
    projection(face,Z,535,365,(0,196,12),"Print.Inkwash",True)
    p.b("Timber.Drift",(0,196,-12),(531,363,5),6)
    p.slab("Alloy.Tin",(0,22,32),(361,9,54 if p.far else 50),6)
    p.d("Resin.Moulded",(83,33,34),9,120,X,n=(32,12,5))
    p.d("Paint.Garnet",(147,33,34),10,36,X,n=(28,12,5))
    if p.hi:
        p.bolts(0,196,12.5,531,362,5.2)
        p.bolts(0,196,-14.5,498,327,5.2,axis=BACK)
        p.border(SATIN,(0,196,13),549,380,16,3.8)
        p.b(STAIN,(60,33,42),(45,10,2),1)
        p.slab(GUN,(0,23,55),(361,16,4),1.3)
        p.b("Alloy.Tin",(0,196,-15),(480,19,3),4)
        for s in SIGNS:
            p.b(GUN,(s*184,319,-15),(38,59,6),6)
            p.b(INK,(s*184,327,-18),(9,24,2),4)
            p.bolts(s*184,319,-18,25,39,3,axis=BACK)
            for t in SIGNS:
                p.b("Resin.Moulded",(263*s,196+t*180,7),(33,31,17),12)
                p.screw((263*s,196+t*180,15.5),5)
        p.b(FELT,(-91,33,34),(118,19,30),7)
        p.b(ASH,(-91,46,34),(122,12,31),5)
        p.b(GUN,(144,41,37),(27,3,6),1)
        if p.near:
            p.text((60,33,43.08),"DRY",7,pale=True)
            for i in range(6):
                p.d("Alloy.Blackened",(125+i*5,33,34),10.1,1.7,X,n=20)
            for j in range(6):
                p.b(DARK,(-117+j*11,47,49.5),(1,7,1),.25)
            rubs(p,(-135,26.56,48),(66,9),INK,Y,angle=2,count=11)
            for t in SIGNS:
                p.screw((165*t,28,28),4,Y)
                p.b(SATIN,(165*t,24,28),(18,10,21),2)
            p.bolts(0,196,-16.5,436,9,2.5,axis=BACK)

def p_72dd47d8(p):  # Rocking horse carved in sections, dowels and curved skids
    p.stock={BRASS:"Alloy.OldNickel",CHERRY:"Timber.Red",OAK:"Timber.Drift",LEATHER:"Hide.Pullup"}
    p.hero=(24,19)
    p.focus((32,67,9),62)
    for z in SIGNS:
        k=p.q(25,11,5)
        p.loft(CHERRY,[[(x,y+(x/65)**2*15,z*16+d) for y,d in ((0,-4),(0,4),(7,4),(7,-4))]
                       for x in [-65+130*i/k for i in range(k+1)]],weighted=True)
        for s in SIGNS:
            p.beam(OAK,(s*38,10,z*16),(s*22,44,z*11),8,11,roll=14)
            p.screw((s*37,12,z*20),2.1,(0,0,z),BRASS)
    p.s(OAK,(0,43,0),(38,16,19),n=(28,12,6),m=(14,7,4))
    p.hull(OAK,[(40,26,27,9,18,0),(53,24,23,8,26,0),(72,15,19,6,31,0)])
    with p.group((38,72,0),Z,-20):
        p.s(CHERRY,(38,72,0),(20,11,11),n=(28,12,6),m=(14,6,4))
        if p.hi:
            for side in SIGNS:
                p.d(DARK,(39,75,10.4*side),2.1,1.5,Z,n=(16,7,4))
                p.d(WALNUT,(52,73,6*side),1.5,2,Z,n=(16,6,3))
            p.t(BOOT,(48,72,0),9,1.2,X,n=(32,14,6),m=(6,4,3))
    for side in (SIGNS if p.hi else [1]):
        p.l(OAK,(28,80,side*5),[(4,-4),(3,6),(.72,10)],n=(16,8,4))
    p.curve(WALNUT,[(-31,46,1),(-52,57,0),(-41,32,0),(-62,28,-2)],(5,2),n=(10,6,3),k=(20,9,3))
    if p.far: p.d(WALNUT,(27,62,0),2.7,55,Z,n=4)
    if p.hi:
        p.s(LEATHER,(-5,56,0),(18,5,17),n=(24,10,5),m=(12,5,4))
        p.d(WALNUT,(27,62,0),2.7,55,Z,n=(20,8,5))
        for i in range(6):
            p.b(WALNUT,(12+i*1.7,55+i*4,0),(7,5,14),2,roll=12)
        for s in SIGNS:
            p.screw((27,62,s*27.5),1.9,(0,0,s),BRASS)
            p.b(BOOT,(-4,46,s*17),(6,24,3.8),1)
            p.t(BRASS,(-4,32,s*17),5,1.3,Z,n=(24,10,6),m=(6,4,3))
    if p.near:
        for i in range(4):
            p.curve(CHERRY,[(-31,45,2+i),(-50,56,3+i),(-39,32,i),(-60+i,27,i)],
                    (1.3,.4),k=14,n=6)
        for s in SIGNS:
            for i in (-1,1):
                scar(p,(i*32,7.4,20*s),13,1.75,"Timber.Scrape",(0,0,s),i*s*12)
            p.d("Timber.Scrape",(27,62,s*21),2.89,9,Z,n=20)
            p.d(DARK,(27,62,s*26),3.1,2,Z,n=16)
            p.curve(BOOT,[(50,71,s*8),(43,44,s*16),(21,52,s*22),(27,62,s*22)],
                    1.13,n=7,k=21)
            stitched_line=[(-4,38,s*18.9),(-4,42,s*18.9),(-4,50,s*18.9),(-4,55,s*18.9)]
            upholstery(p,stitched_line,.4,n=7)
        for a in (-2,2):
            p.curve(WALNUT,[(6,58,a),(11,67,a),(16,74,a),(25,78,a)],1.76,n=8,k=14)

def p_de57d467(p):  # Iris scanner with articulated column and bellows eyecup
    p.stock={GREEN:"Paint.Aubergine",BRASS:"Alloy.OldNickel",BLACK:"Resin.Smoke"}
    p.focus((-33,148,86),113,27,19)
    p.slab(GUN,(0,10,0),(170,20,156),14)
    p.slab(IRON,(0,2,0),(147,6,134),12)
    if p.hi:
        p.pads((0,-1,0),(120,106),9,5)
        p.slab(GUN,(0,-1,0),(90,2,61),4)
        p.bolts(0,-2,0,75,48,3,axis=(0,-1,0))
        p.text((0,-2,0),'V 24',11,axis=(0,-1,0))
    p.d(IRON,(0,31,0),31,25)
    p.d(BLACK,(0,74,0),20,72)
    p.b(GREEN,(0,149,0),(162,105,103),22)
    p.b(BLACK,(0,149,-52),(139,78,12),9)
    p.d(GUN,(-26,153,63),44,31,Z)
    p.l(GRIP,(-26,153,74),[(42,0),(36,12),(39,20),(47,29),(45,34),(35,34),(28,15)]
         if p.hi else [(40,0),(46,32),(31,32)],Z,n=(50,24,8))
    p.d(LENS,(-26,153,88),28,7 if p.hi else 30,Z)
    p.d(BRASS,(52,162,55),16,14,Z)
    if p.hi:
        p.t(SATIN,(-26,153,72),44,2.1,Z,n=(48,18,8),m=(6,4,3))
        p.t("Optics.Cyan",(-26,153,93),21,2.5,Z,n=(40,16,8),m=(8,4,3))
        p.d("Optics.Violet",(-26,153,93),15,5,Z)
        p.d(LENS,(-26,153,96),9,2.7,Z)
        p.b(RUBBER,(52,117,52),(39,16,6),4)
        p.d(GLOW,(51,117,55),4.5,2,Z,n=(16,8,4))
        p.d(GUN,(0,90,0),25,21)
        p.bolts(0,149,-58,119,60,4,axis=BACK)
        p.bolts(0,149,51.5,139,84,3.5)
    if p.near:
        for i in range(9): p.b(GUN,((i-4)*12,149,-58),(6,37,3),1)
        p.ticks((52,162,51.6),23,24)
        p.b(INK,(56,167,62),(3,12,1.2),1,roll=-36)
        for y in (44,49,85): p.t(BRASS,(0,y,0),20,1.35,n=28,m=6)
        for i,j in corners(66,60): p.screw((i,20,j),4,Y)
        p.t("Resin.Polish",(-26,153,107),40,2.15,Z,n=44,m=6)
        p.text((52,136,51.56),"IRIS",6.5)
        for i,j in corners(66,60):tarnish(p,(i,20,j),5,Y,steps=4)
        rubs(p,(5,111,51.5),(25,6),"Alloy.File",angle=7,count=5)

def p_a221a1cb(p):  # Empty pram on four wheels, crossed frame and folding hood
    p.stock={HIDE:"Hide.Lining",DENIM:"Cloth.Violet",CANVAS:"Cloth.Rose",BRASS:"Alloy.Tin",GREY:"Paint.Petrol"}
    p.hero=(31,18)
    p.focus((-205,647,173),495,-27,24)
    for x,z in corners(255,204):
        p.r(GRIP,(x,112,z),112,79,38,Z,n=(44,18,6),start=pi/p.q(44,18,6))
        if p.hi:
            p.d(GREY,(x,112,z),83,21,Z,n=(28,12,6))
            p.d(SATIN,(x,112,z),32,51,Z,n=(20,10,5))
            p.screw((x,112,z+(25 if z>0 else -25)),11,Z if z>0 else BACK,BRASS)
        else:
            p.b(IRON,(x,112,z),(166,22,28),0)
    for x in SIGNS:
        for z in SIGNS:
            p.beam(IRON,(x*255,112,z*192),(-x*234,418,z*149),22,28)
        if p.hi:p.d(SATIN,(x*255,112,0),13,402,Z,n=(16,8,5))
    p.hull(DENIM,[(390,522,310,85),(434,621,352,115),(604,711,401,120),
                  (605,665,354,103),(448,560,294,86)],steps=(6,2,0),bands={2:HIDE,3:CANVAS})
    if p.hi:
        p.border(HIDE,(0,605,0),691,379,110,14,Y,n=(8,4,3))
        p.slab(LINEN,(15,451,0),(523,47,282),78)
    p.skin(DENIM,lambda u,v:(-80-265*cos(v*pi*.5),602+252*sin(v*pi*.5)+22*sin(pi*u),
                              (u-.5)*(352-28*v)),(17,8,3),(8,4,2),14,back=CANVAS)
    for z in SIGNS:
        p.rod(IRON,(-285,555,158*z),(-513,828,197*z),14,n=(16,7,4))
        if p.hi:
            p.d(IRON,(-83,567,z*194),32,20,Z,n=(24,10,6))
            p.wire(HIDE,[(-80-265*cos(v*pi/20),602+252*sin(v*pi/20),z*(176-14*v/10))
                         for v in range(11)],11,n=(8,4,3))
            for i in (1,4,7,10):
                p.rod(SATIN,(-83,567,z*191),(-80-265*cos(i*pi/20),604+252*sin(i*pi/20),
                       z*(176-14*i/10)),6,n=(9,4,3))
    p.d(BOOT,(-513,828,0),22,421,Z,n=(22,8,4))
    if p.near:
        for z in SIGNS:
            p.screw((-83,567,z*204),14,(0,0,z*1.),"Alloy.OldNickel")
            p.d("Resin.Polish",(-513,828,121*z),23,109,Z,n=22)
            upholstery(p,[(-215,619,190*z),(-78,619,190*z),(78,619,190*z),
                          (215,619,190*z)],2.26,n=19)
        for v in (.22,.49,.73):
            pts=[(-80-265*cos(v*pi*.5),602+252*sin(v*pi*.5)+22*sin(pi*u/14),
                  (u/14-.5)*(352-28*v)) for u in range(15)]
            p.wire("Cloth.Coal",pts,8.1,6)

def p_944d93f4(p):  # Paired bell alarm clock with both hands at twelve
    p.focus((20,121,25),108,22,19)
    p.stock={TEAL:"Paint.Moss", BRASS:"Alloy.Pitted", BOOT:"Rubber.Soot"}
    p.d(TEAL,(0,81,0),70,55,Z,n=(68,28,12))
    face=p.d(BONE,(0,81,28),63,5,Z,n=(68,24,9))
    projection(face,Z,127,127,(0,81,28),"Print.Dial",True)
    p.d(GUN,(0,81,-28),56,6,Z,n=(36,17,6))
    for i in SIGNS:
        p.beam(BRASS,(i*28,28,0),(i*46,7,0),10,14)
        p.slab(BOOT,(i*46,4,0),(22,8,31),8)
        p.rod(BRASS,(i*26,135,0),(i*43,163,0),4,n=(16,8,4))
        with p.group((i*41,153,0),Z,-i*27):
            p.l(TEAL,(i*41,153,0),[(30,-5),(30,1),(27,9),(20,16),(10,20),(5,20)]
                if p.hi else [(30,-5),(19,19)],n=(32,14,6))
            p.d(BRASS,(i*41,174,0),6,6,n=(16,7,4))
    p.b(INK,(0,103,31),(4,57,2),1)
    if p.near:
        p.t("Alloy.Foxed",(0,81,26.7),68,2.18,Z,n=64,m=6)
        p.t("Dust.Seam",(0,81,30),60.7,.84,Z,n=64,m=6)
        p.t("Alloy.Blackened",(0,81,-24.9),66.5,1.63,Z,n=44,m=5)
        p.d("Alloy.Blackened",(0,95,-31.4),13,4,Z,n=20)
        p.d("Alloy.OldNickel",(0,95,-36),7,6.7,Z,n=14)
        p.screw((0,95,-39.35),4,BACK)
        for s in SIGNS:
            with p.group((s*41,153,0),Z,-s*27):
                p.t("Alloy.Blackened",(s*41,149.5,0),29.3,1.51,n=30,m=6)
                p.t("Oxide.Crust",(s*41,172.8,0),7.8,.97,n=24,m=5)
                for j in range(7):
                    a=p.rng.uniform(-.89,.89)
                    x,z=29.95*sin(a),29.95*cos(a)
                    p.rod("Alloy.Bare",(s*41+x,148.7,z),(s*41+x*.98,153.5,z*.98),.49,n=5,bevel=0)
        tarnish(p,(0,81,30.5),57.5,fill="Oxide.Wash",steps=8)
    if p.far: p.b(BRASS,(0,72,-36),(42,9,16),0)
    if p.hi:
        p.t("Alloy.Foxed",(0,81,28),64,4,Z,n=(64,24,8),m=(7,4,3))
        p.d(GUN,(0,81,33),5.5,6,Z,n=(20,8,5))
        p.d(BRASS,(0,158,0),6,19)
        p.d(BLACK,(0,167,0),8,18,X,n=(20,8,4))
        for j in range(12):
            x,y=radial(j,12,55)
            p.b(GUN,(x,y+81,30.6),(3.6,9,1),0,0,roll=-30*j)
        for i in SIGNS:
            p.d(BRASS,(i*21,72,-35),9,12,Z,n=(18,8,4))
            p.b(IRON,(i*21,72,-41),(23,7,4),2,roll=i*25)
    if p.near:
        p.ticks((0,81,30.6),61,60,360,GUN,length=.066)
        p.b(RED,(0,97,32.1),(1.5,55,1),.45)
        for j in range(3):
            x,y=radial(j,3,45)
            p.screw((x,y+81,-31),3.3,BACK)


def p_995cb44b(p):  # Hinged medical panel with a monochrome vital-sign display
    p.stock={BONE:"Paint.Fog",SAGE:"Paint.Petrol",BRASS:"Alloy.Blackened",GREY:"Alloy.Tin"}
    p.focus((-41,141,40),164)
    p.slab(GUN,(0,11,0),(265,22,161),15)
    p.slab(BONE,(0,32,0),(272,29,168),16)
    p.b(GREY,(0,82,-33),(87,94,58),13)
    with p.group((0,133,0),X,-14):
        p.b(BONE,(0,147,0),(315,179,52),23,6)
        p.b(GUN,(-30,147,26),(220,143,12),17)
        p.b(LENS,(-30,147,32),(202,126,5),13)
        p.b(SAGE,(117,151,27),(55,139,8),10)
        p.d(RED,(116,109,32),18,11,Z)
        if p.hi:
            p.bolts(0,147,26,288,148,4.1)
            p.b(GUN,(0,146,-26),(207,101,9),12)
            p.bolts(0,146,-30.5,187,88,4,axis=BACK)
            for i in range(3):
                p.b(GRIP,(116,146+24*i,31),(30,14,6),3)
            for j in range(2):
                pts=[(x,123+j*44+dy,34.45) for x,dy in [(-115,0),(-87,0),(-79,7),
                     (-72,-10),(-63,27),(-54,-5),(-45,0),(4,0),(16,4),(23,0),(48,0)]]
                for a,b in zip(pts,pts[1:]):
                    p.rod(GLOW if j else 'Optics.Cyan',mix(a,b,-.025),mix(a,b,1.015),1.22,n=(7,4,3),bevel=.3)
            p.text((30,193,34.6),"72 BPM",14)
            p.text((116,201,34.1),"02",10)
            for i in range(6):
                p.b(BLACK,(12*i-40,119,-31),(7,18,3),2)
        if p.near:
            p.border("Dust.Seam",(-30,147,32.2),209,133,14,1.56,steps=7)
            p.t("Resin.Polish",(116,109,36.8),15,1.95,Z,n=36,m=7)
            p.text((-83,72,26),"SYS 03",7.2)
            for j in range(3):
                rubs(p,(105+j*8,91,31),(12,7),"Alloy.File",angle=31,count=4)
                p.d("Resin.Polish",(104,146+j*24,34),2,1,Z,n=10)
            rubs(p,(-77,219,26),(71,7),"Oxide.Wash",angle=2,count=6)
            for x in (-79,79):
                p.d(IRON,(x,144,-33),17,8,Z,n=30)
                p.t("Alloy.Pitted",(x,144,-37),12.4,2.53,Z,n=26,m=7)
                p.screw((x,144,-37.1),6,BACK)
    if p.near:
        harness(p,[(-25,108,-43),(-46,95,-106),(-13,52,-89),(-10,44,-57)],5.2)
        for x in (-96,93):
            p.slab(GRIP,(x,46,11),(53,4,58),6)
        p.d(BRASS,(0,91,-65),18,16,Z,n=20)
        for s in SIGNS:
            rubs(p,(s*96,48,11),(36,29),"Dust.Seam",Y,angle=-25,count=5)
            p.bolts(s*96,48,11,41,46,2.1,axis=Y)

def p_3aa77ba6(p):  # Swipe reader with a recessed keypad and access light
    p.stock={GUN:"Paint.Petrol",COAL:"Resin.Smoke",BLACK:"Resin.Moulded",SATIN:"Alloy.OldNickel"}
    p.b(GUN,(0,80,0),(90,160,34 if p.far else 29),9)
    p.b(GRIP,(0,80,15),(84,151,9),7)
    p.b(COAL,(-7,111,21),(57,67,8),8)
    p.b(SATIN,(33,80,20),(13,150,16),5)
    p.b(INK,(24,80,19),(5,144,5),1)
    p.b(RED,(-7,137,25),(34,5,2),2)
    p.b(GUN,(-7,43,20),(54,62,5),4)
    if p.hi:
        for i,k in enumerate("123456789*0#"):
            x,y=-23+16*(i%3),64-14*(i//3)
            p.b(RED if i==9 else GREEN if i==11 else 'Resin.Polish' if i in (2,4,6,10) else BLACK,(x,y,23),(14,12,5),2.5,
                steps=(2,0,0))
            p.text((x,y,25.54),k,8)
        p.bolts(0,80,-14.5,69,138,3,axis=BACK)
        p.b(GUN,(0,80,-15),(38,68,4),6)
        p.border(IRON,(-7,104,25),36,26,4,.88,n=(6,4,3))
        for j in range(4):p.b(GREY,(-8,98+j*4,25),(24,1.7,1.2),.5)
        p.bolts(-8,80,19.5,51,141,1.9)
        p.text((-7,126,25),"ACCESS",6)
    p.focus((-7,45,26),83,-27,32)
    if p.near:
        for y in (13,147):
            p.screw((33,y,28),3,Z)
            tarnish(p,(33,y,28),3.6,steps=6)
        for i in range(7):
            y=23+i*18
            scar(p,(29.4+1.3*sin(i),y,28),23+i*1.5,.68,"Alloy.File",roll=88)
            scar(p,(32.1,y+4,28),13,.44,"Dust.Seam",roll=92)
        for i in (2,4,6,10):
            rubs(p,(-27+16*(i%3),66-14*(i//3),25.5),(3,5),"Dust.Seam",angle=29,count=4)
        p.border("Alloy.Pitted",(-7,43,22.5),52,59,4,1.37,n=8,steps=5)
        for x in (-32,18):
            for y in (84,138):p.screw((x,y,25),1.64,Z)
        p.bolts(0,80,-17,27,57,2.14,axis=BACK)
        for j in range(9):
            p.b(GRIP,(0,60+j*4,-17),(21,1.42,.94),.64,steps=(2,0,0))
        p.text((0,107,-17),"DC",5,axis=BACK)

def p_6f2e6fc3(p):  # Retractable lancet, spring collar, shallow grip flutes
    p.stock={BONE:"Paint.Fog",TEAL:"Alloy.Tin",BRASS:"Alloy.Pitted",RED:"Paint.Garnet",GREY:"Resin.Polish"}
    p.hero=(37,13)
    p.focus((0,88,3),53,22,24)
    barrel=p.l(BONE,O,[(10,0),(11,1),(11,14),(10,16),(10,65),(12,67),(12,78),
          (11.4,79)] if p.hi else [(11,0),(11,79)],n=(48,18,8))
    p.d(TEAL,(0,81,0),12.1,7)
    p.l(IRON,O,[(10,84),(10,88),(5.5,97),(5.3,101),(4.7,102)] if p.hi else
        [(10,83),(5,102)],n=(40,18,7))
    p.d(BLACK,(0,102,0),3,2,n=(32,14,5))
    p.b(RED,(0,50,10),(9,18,4),4)
    if p.hi:
        for y in (12,17,64,88):p.d(GUN,(0,y,0),11.15 if y<16 else 10.22,1.4,n=(32,12,5))
        p.text((0,27,10),"05",4)
        p.t(BRASS,(0,101,0),5.22,.44,n=(35,16,6),m=(6,4,3))
    if p.near:
        for j in range(25):
            x,z=radial(j,25,11.9)
            p.d(GRIP,(x,73,z),.57,8,n=8,bevel=.16)
        for j in range(6):p.b(GREY,(0,45+j*2,11.99),(6,.56,.28),.12)
        p.d(SATIN,(0,0,0),7,.7,n=24)
        p.screw((0,-.35,0),1.4,(0,-1,0))
        fret(barrel,"Alloy.OldNickel",.49,check=lambda x,y,z:y<17 or y>65)
        flutes(p,(0,7,0),11,9,32,mat="Alloy.OldNickel",w=.039)
        p.r("Alloy.Tin",(0,102.4,0),4.12,2.12,1.9,n=36)
        p.d("Alloy.Pitted",(0,103,0),1.84,.54,n=24)
        p.d("Residue.Oil",(0,103.3,0),.69,.47,n=16)
        p.t("Alloy.Blackened",(0,90,0),9.16,.56,n=40,m=7)
        for i in range(4):
            y=33+1.9*i
            p.b(GUN,(0,y,10),(3.5 if i==0 else 1.8,.4,.26),.17)
        for y in (21,60):
            p.t("Alloy.Pitted",(0,y,0),9.94,.28,n=40,m=6)
        rubs(p,(0,57,12),(5,2),"Alloy.File",count=4)

def p_30a16e09(p):  # Neural interface plug with two rows of contacts, crimp and curved cable
    p.stock={BRASS:"Alloy.OldNickel",BLACK:"Resin.Polish",COAL:"Paint.Petrol",RED:"Paint.Garnet"}
    p.hero=(28,28)
    p.focus((0,18,36),57,30,28)
    p.b(GRIP,(0,16,0),(57,34 if p.far else 32,52),8)
    p.b(GUN,(0,16,24),(60,31,14),7)
    p.b(BRASS,(0,16,35),(47,22,13),7)
    p.b(BLACK,(0,16,41),(42,17,4),6)
    p.d(BLACK,(0,16,-36),13,25,Z)
    p.curve(GRIP,[(0,16,-46),(0,9,-130),(118,5.4,-76),(92,8.1,8)],6.2,
            n=(16,8,4),k=(36,15,9))
    p.d(GUN,(92,8.1,8),8,15,(0,0,1))
    if p.hi:
        p.bolts(0,16,31,51,19,2.3)
        for i in range(7):
            for j in SIGNS:
                p.d(BRASS,((i-3)*5,16+j*3.6,43.4),1.48,2,Z,n=(12,6,4))
        for z in range(5):p.d(GUN,(0,16,-28-4*z),14.4-.25*z,2,Z,n=(24,10,4))
        p.b(IRON,(0,16,-23),(59,31,6),6)
        p.b(COAL,(0,32,1),(31,3,23),3)
        p.b(RED,(0,33,9),(23,2,3),1)
        p.text((0,33.5,0),"IN",7,Y,roll=180)
    if p.near:
        p.border("Alloy.File",(0,16,41.55),44,19.7,6,1.03,n=7)
        p.border("Resin.Moulded",(0,16.55,-21),56,29.4,5,1.3,n=7)
        for s in SIGNS:
            for i in range(6):
                p.b("Resin.Polish",(s*28.35,15,-13+5.3*i),(2.7,15,2.25),.94,axis=X,
                    steps=(2,0,0))
        p.r(IRON,(92,8.1,15.1),7.22,4,3,Z,n=29)
        p.d(COPPER,(92,8.1,15.9),2.54,2.1,Z,n=18)
        for z in (-49,-52,-55,-58):
            p.d("Resin.Moulded",(.16,15.5,z),8.9+(z+50)*.21,2.1,Z,n=20)
        rubs(p,(9,33.5,-7),(7,4),"Alloy.Bare",Y,angle=15,count=6)

def p_de44c1c9(p):  # Sectioned wrist coupling, bundled tendons and hinge ears
    p.stock={BONE:"Paint.Asphalt",BRASS:"Alloy.Blackened",COPPER:"Alloy.Foxed",IRON:"Alloy.Tin"}
    p.focus((0,93,13),91,-32,41)
    housing=p.l(BONE,O,[(50,0),(51,4),(42,40),(38,43),(38,54)] if p.hi else [(50,0),(38,54)])
    p.d(GUN,(0,55,0),39,11)
    p.d(BRASS,(0,61,0),33,6)
    p.d(BLACK,(0,76,0),21,27)
    p.d(IRON,(0,92,0),31,10)
    p.r(GUN,(0,100,0),30,18,11)
    for side in SIGNS:
        p.b(IRON,(side*23,108,0),(11,29,23),3)
        p.d(IRON,(side*23,122,0),12,12,X,n=(24,10,5))
        p.d(BRASS,(side*29,122,0),7,4,X,n=(16,8,4))
        p.screw((side*31,122,0),4,(side,0,0),BLACK)
    if p.hi:
        for i in range(10):
            x,z=radial(i,10,26)
            p.rod(COPPER if i%2 else GRIP,(x,63,z),(x*.93,89,z*.93),3,n=(12,6,4))
            p.screw((x*.91,105.5,z*.91),2.3,Y)
        p.d(GRIP,(0,97,0),15,5)
        for i in range(3):
            p.t(GUN,(0,13+8*i,0),49-2*i,1.76,n=(36,16,6),m=(6,4,3))
        p.d(GUN,(0,0,0),35,2)
        p.d(BRASS,(0,-1,0),21,1.8)
    if p.near:
        fret(housing,"Alloy.Tin",.49,check=lambda x,y,z:y<4.1 or y>40.1)
        p.t("Residue.Oil",(0,98,0),17,1.89,n=36,m=7)
        for j in range(6):
            x,z=radial(j,6,9)
            p.d("Alloy.OldNickel",(x,103,z),2.44,11,n=16)
            p.d(GRIP,(x,101,z),3.04,4,n=14)
        for i in range(3):
            a=i*2*pi/3+.28
            pts=[((26.5+4*sin(pi*t/17))*sin(a+t*.018),62+t*1.61,
                  (26.5+4*sin(pi*t/17))*cos(a+t*.018)) for t in range(18)]
            p.wire(WINE if i==1 else BLACK,pts,1.55,n=7)
        p.t(IRON,(0,5,0),50.4,1.71,n=43,m=7)
        for i in range(4):
            x,z=radial(i,4,28)
            p.screw((x,-1,z),3.1,(0,-1,0))
        for s in SIGNS:
            tarnish(p,(31*s,122,0),5,(s,0,0),fill="Residue.Oil")

def p_741fab95(p):  # Single asymmetrical listening piece with silicone bud and mic ports
    p.stock={BONE:"Paint.Peach",BRASS:"Alloy.OldNickel",RUBBER:"Hide.Charred",BLACK:"Resin.Polish"}
    p.focus((3,21,3),23,26,23)
    p.hero=(46,22)
    p.hull(BONE,[(0,8,9,3,0,0),(1,9,10,3.8,0,0),(18,10,12,4,1,0),
                 (25,12,15,5,1,0),(29,10,12,4,1,0)])
    cap=p.s(BONE,(1,26,0),(8.5,9,9.2),n=(54,16,8),m=(28,8,4))
    p.d(BRASS,(8,26,0),6.4,6,X)
    p.l(RUBBER,(10,26,0),[(4,0),(6.8,1),(7,2),(6.5,4),(5,6),(3.5,6),(3.4,4)]
        if p.hi else [(6.7,0),(4,6)],X)
    if p.hi:
        p.d(GUN,(14,26,0),3.44,1,X)
        p.d(GUN,(-6.9,27,0),4.9,1.6,X)
        p.d(BRASS,(-7.5,27,0),3.7,.84,X)
        p.d(INK,(-8,27,0),2.9,.63,X)
        p.b(BLACK,(.6,6,5),(3.9,6.5,1.2),1.5)
        p.slab(BRASS,(0,1,0),(9.3,1.3,10.3),3.95)
        p.d(RED,(1,13,5.8),.97,.49,Z,n=(18,8,4))
        for i in range(4):
            p.d(INK,(.5,4+i*1.3,5.63),.51,.28,Z,n=(12,6,4))
        if p.near:
            for j in range(8):
                y,z=radial(j,8,2.12)
                p.d(INK,(14.54,26+y,z),.44,.22,X,n=8,bevel=0)
            fret(cap,"Paint.Fog",.69,X,(1,26,0),check=lambda x,y,z:abs(x+4.8)<.57)
            p.t("Alloy.Tin",(8.5,26,0),6.3,.35,X,40,7)
            p.t("Dust.Seam",(-7.8,27,0),3.29,.226,X,34,7)
            for j in range(5):
                y,z=radial(j,5,1.07)
                p.d(INK,(14.56,26+y,z),.27,.21,X,n=7,bevel=0)
            p.d(INK,(14.5,26,0),.31,.29,X,n=12)
            p.d("Alloy.Blackened",(-8.27,27,0),1.86,.45,X,n=28)
            p.d("Alloy.File",(-8.52,27,0),.86,.18,X,n=24)
            for s in SIGNS:
                p.d("Alloy.File",(s*1.97,.02,0),.88,.21,n=18)
            p.border("Oxide.Wash",(.6,6,5.53),3.7,6.3,1.5,.22,n=7,steps=6)
            rubs(p,(.56,6,5.6),(2.9,4),"Dust.Seam",angle=-63,count=4)

def p_f90e7384(p):  # Mechanical wristwatch laid with the straps extended
    p.stock={BRASS:"Alloy.OldNickel",LEATHER:"Hide.Charred",HIDE:"Hide.Pullup",IRON:"Alloy.Pitted"}
    p.hero=(22,52)
    p.focus((0,14,0),52,20,58)
    p.d(IRON,(0,5,0),20,10)
    p.d(BRASS,(0,10,0),20.4,3.2)
    p.d(LENS,(0,12,0),17.7,1.6)
    for sign in SIGNS:
        p.slab(LEATHER,(sign*59,5,0),(84,5.5,21),5)
        p.slab(GUN,(sign*20,5,0),(10,7,25),3)
        if p.hi:
            p.d(IRON,(sign*21,5,0),1.4,27,Z,n=(16,8,4))
            for side in SIGNS:
                p.rod(HIDE,(sign*26,7.71,side*8),(sign*96,7.71,side*8),.43,n=(6,4,3))
            if p.near:
                for i in range(8):
                    for side in SIGNS:
                        p.slab(CANVAS,(sign*(31+i*8),8.07,side*8),(4.2,.34,.5),0,0)
    p.b(BRASS,(-106,5,0),(15,3.6,25),1)
    p.d(BRASS,(0,6,21),4,6,Z,n=(28,10,5))
    if p.near:
        flutes(p,(0,6,21),4,4.1,18,Z,"Alloy.File",w=.088)
        for x in (51,58,65,72,79,86):
            p.t("Hide.Lining",(x,7.76,0),1.37,.28,n=16,m=5)
        for x in (-66,44):
            rubs(p,(x,7.75,3),(11,8),"Dust.Seam",Y,angle=19,count=5)
        p.text((0,6,24.005),"M",3.5)
    if p.hi:
        p.slab(BOOT,(-106,6,0),(10,2.2,19),1)
        p.b(BRASS,(-106,7.1,0),(16,1.1,1.45),.4)
        p.slab(HIDE,(-80,8,0),(6,2,23),1)
        p.t(SATIN,(0,12,0),18.5,1,n=(52,20,6),m=(8,4,3))
        for i in range(12):
            x,z=radial(i,12,15)
            p.slab(BONE,(x,12.87,z),(1,.3,2.6),.3,roll=i*30,steps=(1,0,0))
        for a,h,mat,y in [(35,13,BRASS,13.09),(-53,10,IVORY,13.4),(168,16,RED,13.62)]:
            p.slab(mat,(sin(radians(a))*h*.39,y,cos(radians(a))*h*.39),
                   (.54 if mat==RED else 1.2,.42,h),.11,roll=a)
        p.d(BRASS,(0,13.5,0),1.6,1.55,n=(16,6,4))
        for i in range(6):
            p.d(INK,(51+7*i,7.76,0),1.28,.39,n=(12,6,4))
        p.d(GUN,(0,0,0),16,1)
        p.text((0,12.83,-8),"AUTO",2.2,Y,roll=180)
        p.ticks((0,12.88,0),17,60,360,IVORY,Y,.069)
    else:
        p.d(BRASS,(0,13,0),3,3,n=5)

def p_b1c54378(p):  # Silver bars in individual leather loops on a weight belt
    p.stock={BRASS:"Alloy.Blackened",LEATHER:"Hide.Lining",HIDE:"Hide.Charred"}
    p.hero=(25,30)
    p.focus((29,54,15),123)
    p.b(LEATHER,(0,46,0),(333,84,12),13)
    for i in range(4):
        x=-116+i*63
        bar=p.hull(SATIN,[(0,56,39,5,x,23),(6,59,41,5,x,23),(88,55,40,5,x,23),(94,49,34,5,x,23)])
        p.b(HIDE,(x,37,43),(61,28,4),2)
        p.text((x,68,43.26),"999",11)
        if p.near:
            fret(bar,"Alloy.OldNickel",.45,phase=i*7.5,check=lambda x,y,z:y>80 or y<8)
            for y in (25.6,48.4):
                upholstery(p,[(x-25,y,45),(x-8,y,45),(x+8,y,45),(x+25,y,45)],
                            .72,n=10)
            rubs(p,(x,39,45),(42,13),"Dust.Seam",angle=i*23-45,count=5)
        for j in SIGNS:
            p.b(HIDE,(x+j*29,37,23),(4,28,41),1)
            p.screw((x+j*24,37,45),3,Z,BRASS)
    p.b(BRASS,(134,44,8),(59,72,8),7)
    p.b(BOOT,(135,44,12),(47,61,6),5)
    if p.hi:
        p.b(BRASS,(121,45,16),(39,6,6),2)
        for i in range(6):p.d(GUN,(31-i*29,46,-6),6,2,Z,n=(16,8,4))
        p.bolts(0,46,-6,288,58,4,axis=BACK)
    if p.near:
        p.border("Alloy.Tin",(134,44,12),53,66,5,2.03,n=8,steps=5)
        p.d("Alloy.OldNickel",(101,45,17),3.17,11,Y,n=20)
        for y in (11,81):
            upholstery(p,[(-143,y,-6),(-53,y,-6),(82,y,-6),(143,y,-6)],.82,n=43)
        for i in range(4):
            x=-115+i*63
            for y in (22,68):
                p.d("Alloy.Pitted",(x,y,-6),4.68,2.4,Z,n=14)

def p_7991345f(p):  # Solid turned pearwood with a v-groove cut into the spherical surface
    from lettering import GLYPHS,PATHS
    p.hero=(31,26)
    p.focus((0,44,29),46,-22,24)
    p.l("Alloy.Blackened",O,[(25,0),(27,1.3),(27,4),(25,5),(22,7),(22.3,11),
        (25,16),(24,18),(20.5,18.6),(18,14),(13,11)] if p.hi else
        [(26,0),(23,16.8),(20,18),(12,10)],n=(56,22,8))
    if p.hi:
        p.t(BOOT,(0,17.3,0),22.6,1.8,n=(48,20,8),m=(7,4,3))
        p.d("Timber.Ebony",(0,.5,0),21,2,n=(44,12,4))
    cuts=[]
    for j,g in enumerate("A.ROE"):
        for segment in PATHS[GLYPHS.index(g)].split():
            points=[((j-2)*5.55+(int(x)-2)*.99,(3-int(y))*1.16)
                     for x,y in zip(segment[::2],segment[1::2])]
            for (x,y),(u,v) in zip(points,points[1:]):
                if u!=x or v!=y:cuts.append((x,y,u-x,v-y))
    def recess(u,v):
        if abs(u)>14 or abs(v)>5:return 0.
        dist=2
        for x,y,dx,dy in cuts:
            t=max(0,min(1,((u-x)*dx+(v-y)*dy)/(dx*dx+dy*dy)))
            dist=min(dist,hypot(u-x-t*dx,v-y-t*dy))
        return max(0,min(1,(.72-dist)*1.81))
    ball=Part("engraved ball","Timber.Turned",74)
    def samples(interval,num):
        return [interval[0]+(interval[1]-interval[0])*i/num for i in range(num)]
    if p.near:
        az=samples((-pi,-.451),22)+samples((-.451,.451),79)+samples((.451,pi),22)
        el=samples((-pi/2,-.154),13)+samples((-.154,.154),24)+samples((.154,pi/2),13)+[pi/2]
    else:
        az=samples((-pi,pi),p.q(0,32,12))
        el=samples((-pi/2,pi/2),p.q(0,17,9))+[pi/2]
    bands=[]
    for j,e in enumerate(el):
        row=[]
        for a in az if j and j<len(el)-1 else [0]:
            f=recess(a*33,e*33) if p.near else 0
            rad=33-.62*f+.09*sin(7*a+3*e)*cos(e)**2
            t=.94-.83*f
            row.append(ball.vertex((rad*cos(e)*sin(a),43+rad*sin(e),rad*cos(e)*cos(a)),
                       (t,t*(1-.12*f),t*(1-.23*f))))
        bands.append(row)
    for j,(b,c) in enumerate(zip(bands,bands[1:])):
        for i,a in enumerate(az):
            k=(i+1)%len(az)
            left,right=(a+pi)/TAU,(az[k]+pi)/TAU if k else 1.
            v,w=.5-el[j]/pi,.5-el[j+1]/pi
            if len(b)==1:
                ball.face((b[0],c[i],c[k]),uv=(((left+right)/2,v),(left,w),(right,w)))
            elif len(c)==1:
                ball.face((b[i],b[k],c[0]),uv=((left,v),(right,v),((left+right)/2,w)))
            else:
                ball.face((b[i],b[k],c[k],c[i]),uv=((left,v),(right,v),(right,w),(left,w)))
    p.put(ball)

def p_a1e4e6cd(p):  # Dust-filled flexible carcass with two staggered banks of cast tread blocks
    p.hero=(34,41)
    p.focus((128,169,67),285,-24,43)
    rubber="Regolith.Soot"
    p.l(rubber,O,[(204,0),(226,5),(244,19),(253,43),(255,81),(255,120),
        (251,137),(244,157),(225,171),(201,177),(164,166),(143,146),(141,24),(183,0)]
        if p.hi else [(253,0),(266,94),(250,166),(144,173),(144,0)],
        loop=True,n=(64,24,12),bands={0:"Regolith.Chalk",7:"Regolith.Chalk",8:"Regolith.Casting"})
    p.d("Alloy.Blackened",(0,97,0),149,104,n=(36,14,6))
    p.r("Regolith.Casting",(0,146,0),158,125,28,n=(40,16,7))
    p.d("Alloy.Tin",(0,145,0),82,46,n=(24,12,6))
    p.d("Alloy.Blackened",(0,167,0),55,38,n=(12,8,6))
    if p.hi:
        count=p.q(25,18,10)
        for i in range(count):
            for side in SIGNS:
                with p.group(axis=Y,angle=(i+.21*side)*360/count):
                    sections=[]
                    for rad,scale in ([(238,1.0),(260,.94),(269,.80)] if p.near
                                      else [(238,1),(268,.83)]):
                        section=[]
                        for x,y in rounded_rect(34*scale,74*scale,6,1 if p.near else 0):
                            xx=x+y*.46*side
                            section.append((xx,88+side*40+y,rad-.0018*xx**2-.003*y*y))
                        sections.append(section)
                    tread=p.loft(rubber,sections,weighted=True,crease=56,
                                caps=(rubber,"Regolith.Chalk"))
                    if p.near:
                        for j in range(8):
                            if j in (1,2,3,4):tread.faces[j].mat="Regolith.Casting"
        for j in range(8):
            x,z=radial(j,8,105)
            p.d(BLACK,(x,149,z),16,6,n=(12,6,4),bevel=0)
            x,z=radial(j,8,65)
            p.d(IRON,(x,169,z),10,12,n=6,bevel=1)
        p.d(IRON,(0,47,0),103,19,n=(28,12,6))
        p.d(BLACK,(0,37,0),53,14,n=(24,10,4))
        p.t("Regolith.Casting",(0,175,0),196,5,n=(48,20,6),m=(6,4,3))
        if p.near:
            p.t("Regolith.Chalk",(0,164,0),154,5.7,n=48,m=6)
            p.d("Regolith.Casting",(0,186,0),41,4,n=12)
            p.bolts(0,188,0,48,48,5,axis=Y)
            p.text((0,188,0),"06",16,Y,True,roll=180)

def p_246b3595(p):  # Adjustable dream research band with staggered electrodes
    p.hero=(35,37)
    p.focus((0,34,97),120,23,23)
    p.stock={BONE:"Paint.Asphalt",GREY:"Alloy.OldNickel",TEAL:"Resin.Smoke",
             HIDE:"Hide.Tobacco", BRASS:"Alloy.Tin", GLOW:"Glass.Amber",COPPER:"Alloy.Patina"}
    p.r(BOOT,(0,23,0),102,91,44,n=(68,28,10))
    p.b(BONE,(0,31,100),(87,62,32),16)
    p.b(GREY,(0,31,116),(70,46,8),9)
    p.d(TEAL,(0,31,120),17,10,Z)
    p.d(GLOW,(0,31,125),7,3,Z)
    for s in SIGNS:
        p.d(IRON,(101*s,24,0),24,18,X,n=(28,12,6))
        p.d(BRASS,(112*s,24,0),15,10,X,n=(24,10,5))
        p.screw((117*s,24,0),6,(s,0,0))
    if p.hi:
        for i in range(8):
            with p.group(axis=Y,angle=i*45+22.5):
                p.b(HIDE,(0,22,91),(28,31,13),5)
                p.d(COPPER,(0,22,85),11,5,Z,n=(16,7,4))
        p.bolts(0,31,120,57,34,2.7)
        p.b(GUN,(0,23,-102),(59,41,9),7)
        p.t(FELT,(0,44,0),97,5,n=(44,22,8),m=(7,4,3))
        p.t(GRIP,(0,4,0),97,4,n=(48,22,8),m=(8,4,3))
        if p.near:
            for i in range(5):
                p.b(INK,((i-2)*8,23,-107),(4,23,3),1)
            p.text((0,58,116),"REM",5)
            for j in range(78):
                a,b=TAU*j/78,TAU*(j+.68)/78
                def seat(t):
                    return (102*sin(t),39.6+.33*sin(t*12),102*cos(t))
                p.rod("Wax.Thread",seat(a),seat(b),.72,n=5,bevel=0)
            for s in SIGNS:
                for j in range(2):
                    pts=[(s*(37+11*i),29+6*j-9*sin(pi*i/5),117-1.43*i*i-4.8*i)
                         for i in range(6)]
                    pts[-1]=(s*102,24+j*4,13)
                    p.wire(BOOT if j else "Alloy.Pitted",pts,2.23,7)
                    p.d(GUN,(39*s,30+6*j,115),3.5,8,X,n=10)
                p.d("Resin.Polish",(117*s,24,0),10,3,X,n=20)
                p.screw((118.5*s,24,0),3.8,(s,0,0))
                rubs(p,(s*25,50,120),(11,3.1),"Oxide.Crust",angle=27*s)
            tarnish(p,(0,31,120),19,fill="Oxide.Wash",steps=12)
            p.t("Alloy.Bare",(0,31,125),15.5,1.22,Z,n=28,m=5)
            p.d("Optics.Iris",(0,31,125.5),5.5,3,Z,n=16)
            p.slab(LEATHER,(0,13,-107),(37,12,7),2)


def p_021fc6d0(p):  # Cortical recording cap, sprung ribs and stacked induction coils
    p.hero=(32,28)
    p.focus((-52,99,28),144)
    p.stock={COPPER:"Alloy.Patina",GUN:"Alloy.Tin",BLACK:"Alloy.Blackened",
             GRIP:"Hide.Lining",RED:"Resin.Polish",IRON:"Alloy.OldNickel",BOOT:"Paint.Garnet"}
    p.r(GUN,(0,13,0),108,89,26,n=(44,24,9),bevel=0)
    p.r(GRIP,(0,27,0),106,91,11,n=(44,22,8),bevel=0)
    k=p.q(20,10,4)
    for i in range(4 if p.hi else 2):
        with p.group(axis=Y,angle=(45 if p.hi else 90)*i):
            path=[(98*cos(pi*j/k),25+112*sin(pi*j/k),0) for j in range(k+1)]
            p.wire(BLACK,path,7,(7,5,3))
            if p.near:
                p.wire(COPPER,[(x,y,6.6) for x,y,z in path],2.8,6)
                for s in SIGNS:
                    p.screw((108*s,16,0),4.3,(s,0,0))
    p.d(GRIP,(0,136,0),30,17,n=(30,16,6))
    p.d(IRON,(0,146,0),20,9,n=(28,12,6))
    if p.hi:
        for y,r in ((55,94),(80,83),(103,66)):
            p.t(COPPER,(0,y,0),r,3,n=(40,24,8),m=(7,4,3))
        for j in SIGNS:
            p.b(BOOT,(78*j,20,63),(28,32,24),4,roll=8*j)
            p.d(RED,(78*j,20,77),9,8,Z,n=(18,8,4))
        p.t(BRASS,(0,145,0),21,2.5,n=(25,14,6),m=(6,4,3))
        p.d(RED,(0,151,0),12,5,n=(16,8,4),bevel=0)
        if p.near:
            for side in SIGNS:
                p.curve(BOOT,[(19*side,140,13),(92*side,137,51),
                    (116*side,72,81),(78*side,26,68)],3.4,k=18,n=8)
                p.d("Alloy.Bare",(78*side,22,76),6,8,Z,n=12)
                p.screw((78*side,22,80),3,Z,IRON)
                for j in range(3):
                    a=side*(.11+j*.14)
                    p.b(LEATHER,(sin(a)*106,17,cos(a)*106),(8,29,9),2,steps=(2,0,0))
            for j in range(58):
                a=TAU*j/58
                def point_on_rim(t):
                    return (106*sin(t),29+1.55*sin(t*58),106*cos(t))
                p.rod("Wax.Thread",point_on_rim(a),point_on_rim(a+.069),.66,5,bevel=0)
            for i in range(8):
                with p.group(axis=Y,angle=i*45):
                    p.b("Resin.Moulded",(0,36,98),(24,16,18),4,steps=(1,0,0))
                    p.screw((0,36,107),3,Z,IRON)
            p.t("Oxide.Crust",(0,150,0),17,.91,n=24,m=5)


def p_c4488538(p):  # Moulded Bakelite payphone receiver with captive lead
    p.stock={GRIP:"Resin.Moulded",COAL:"Resin.Polish",BOOT:"Rubber.Fretted",GUN:"Alloy.Blackened"}
    p.focus((-92,43,7),109,-25,54)
    p.hero=(24,34)
    for i in SIGNS:
        shell=p.l(GRIP,(i*93,0,0),[(30,0),(36,2),(37,7),(35,11),(33,13),(32,28),
            (27,38),(19,42)] if p.hi else [(35,0),(32,28),(21,41)],n=(44,18,8))
        if p.near:
            fret(shell,"Dust.Seam",.56,phase=i*2.41,check=lambda x,y,z:1<y<8)
        if p.hi:
            p.t(GUN,(i*93,12,0),33,2.35,n=(36,18,8),m=(6,4,3))
            p.d(BLACK,(i*93,0,0),27,2,n=(36,16,6))
            for j in range(7):
                x,z=radial(j,7,15)
                p.d(INK,(i*93+x,-1,z),3.1,1,n=(10,5,4),bevel=0)
            p.d(INK,(i*93,-1,0),5,1,n=(12,6,4))
    steps=p.q(24,9,5)
    profiles=[]
    for i in range(steps+1):
        t=i/steps
        x=212*t-106
        u=abs(2*t-1)
        profiles.append((x,34+10*u**3-14*u**22,26+10*u**4-11*u**22,10,
                         0,36+19*sin(pi*t)-4*u**12))
    p.hull(COAL,profiles,axis=X,steps=(4,1,0),weighted=True)
    p.d(GUN,(127,19,0),9,22,X,n=(20,9,4))
    p.curve(BOOT,[(133,19,0),(187,20,-2),(164,6,79),(100,6,72)],5,n=(12,7,4),k=(25,10,5))
    if p.near:
        for i in range(5):p.d(IRON,(128+2.5*i,19,0),9.7-i*.71,1.9,X,n=24)
        p.text((0,68,0),"01",12,Y,roll=180)
        for s in SIGNS:
            p.t(GUN,(s*93,6,0),36.5,1.3,n=36,m=6)
            p.t(COAL,(s*93,24,0),32.8,1.24,n=36,m=6)
        p.rod(GUN,(102,6,72),(92,6,71),6,n=16)
        for z in SIGNS:
            p.wire("Resin.Moulded",[(212*t/24-106,36+19*sin(pi*t/24)-4*(t/12-1)**12,
                 z*(17+5*(t/12-1)**4-7*(t/12-1)**22)) for t in range(25)],.74,n=6)
        # Flexible metal armour hugs the captive lead from the crimp to the jack.
        a,b,c,d=(133,19,0),(187,20,-2),(164,6,79),(100,6,72)
        for i in range(26):
            t=.07+i/28
            direct=unit(sub(bezier(a,b,c,d,t+.012),bezier(a,b,c,d,t-.012)))
            p.d("Alloy.OldNickel" if i%3 else "Alloy.Pitted",bezier(a,b,c,d,t),
                5.44,2.8,direct,n=10,bevel=0)
        for s in SIGNS:
            p.t("Dust.Seam",(s*93,.12,0),28.8,1.12,n=44,m=6)
            tarnish(p,(s*93,-1,0),20,(0,-1,0),fill="Dust.Seam",steps=9)

def p_f1a02fa9(p):  # Hydraulic ram with banjo fitting and forked clevis
    p.stock={BRASS:"Alloy.Pitted",COPPER:"Alloy.Blackened",GUN:"Alloy.Tin",RUST:"Paint.Garnet"}
    p.focus((0,231,12),155,-35,20)
    p.slab(GUN,(0,9,0),(96,18,82),9)
    barrel=p.d(RUST,(0,82,0),37,135)
    p.d(BLACK,(0,28,0),41,19)
    p.d(GUN,(0,145,0),41,22)
    p.d(SATIN,(0,205,0),22,112)
    p.d(BRASS,(0,256,0),28,17,n=(12,12,6))
    for s in SIGNS:
        p.b(GUN,(0,277,s*18),(46,47,14),7)
        p.d(GUN,(0,299,s*18),23,15,Z,n=(32,14,5))
    p.d(BRASS,(0,299,0),12,68,Z,n=(28,12,6))
    p.curve(COPPER,[(35,33,0),(65,33,0),(65,143,0),(35,143,0)],5.5,n=(10,6,3),k=(21,10,4))
    if p.hi:
        for y in (33,143):
            p.d(BRASS,(40,y,0),10,15,X,n=6)
        for x,z in corners(29,29):p.d(IRON,(x,87,z),4,150,n=(12,6,4))
        p.t(BRASS,(0,155,0),31,4.3,n=(44,15,6),m=(8,4,3))
        p.bolts(0,0,0,72,58,5,axis=(0,-1,0))
        p.d(IRON,(0,299,35),15,4,Z,n=(20,9,4))
        p.screw((0,299,37),7,Z)
        for j in range(4):p.d(GUN,(0,78+j*7,0),38,3,n=(32,12,6))
    if p.near:
        fret(barrel,"Alloy.Pitted",.48,phase=1.7)
        for x,z in corners(29,29):
            p.d("Alloy.Blackened",(x,159,z),7,7,n=6)
            p.d("Alloy.File",(x,162.4,z),4,1.7,n=12)
            p.d("Alloy.Pitted",(x,19,z),6.9,4,n=6)
        for y in (38,131,162,165):
            p.t("Residue.Oil",(0,y,0),37 if y<145 else 22,.98,n=41,m=7)
        for j in range(3):
            p.t("Alloy.Tin",(0,240+j*2.6,0),22.35,.84,n=38,m=7)
        for s in SIGNS:
            p.t("Residue.Oil",(0,299,s*25.36),17,.89,Z,n=34,m=6)
            p.t("Alloy.Blackened",(0,299,s*25.36),21,1.16,Z,n=34,m=6)
        p.d("Alloy.Blackened",(0,299,-34.3),14,2,Z,n=24)
        p.screw((0,299,-35.32),7,BACK)
        p.screw((0,299,37),2.1,Z,BLACK)

def p_1ef006f9(p):  # Station supply regulator with return tube and dial
    p.stock={BRASS:"Alloy.Foxed",RUST:"Alloy.Pitted",GUN:"Paint.Petrol",BONE:"Paper.Tide"}
    p.focus((0,137,24),113,29,22)
    p.d(GUN,(0,7,0),52,14)
    p.d(BRASS,(0,23,0),36,25,n=(12,12,6))
    p.d(RUST,(0,58,0),27,52)
    p.d(BRASS,(0,65,0),21,129,X,n=(32,14,5))
    p.d(GUN,(0,96,0),16,42)
    p.d(GUN,(0,156,0),51,28,Z,n=(52,20,8))
    p.d(BONE,(0,156,15),45,7,Z,n=(48,20,8))
    p.b(RED,(8,166,19),(3,55,2),1,roll=-32)
    for i in SIGNS:
        p.d(IRON,(62*i,65,0),25,29 if p.far else 23,X,n=6)
    tap=p.d(RED,(-78,65,0),30,25 if p.far else 19,X,n=(32,16,6))
    if p.hi:
        p.t(BRASS,(0,156,16),45,4,Z,n=(60,20,6),m=(9,4,3))
        p.ticks((0,156,18.6),41,41,270,GUN,length=.18)
        p.d(GUN,(0,156,20),5,5,Z,n=(20,9,4))
        p.text((0,135,18.6),"O2",10,pale=True)
        p.text((0,177,18.6),"120",7,pale=True)
        p.d(SATIN,(0,156,-14),35,6,Z)
        p.screw((0,156,-17),9,BACK)
        p.r(SATIN,(76,65,0),17,11,13,X,n=(24,12,4))
        p.d(INK,(74,65,0),12,4,X,n=(24,10,4))
        for j in range(8):
            y,z=radial(j,8,29)
            tap=p.d(RED,(-78,65+y,z),3.2,15,X,n=(10,5,3))
    if p.near:
        fret(tap,"Alloy.File",.49,X,(-78,65,0))
        p.d("Alloy.OldNickel",(-87.4,65,0),13,5,X,n=24)
        p.screw((-90,65,0),6,(-1,0,0))
        p.t("Alloy.Blackened",(0,156,-11.5),50.5,1.87,Z,n=40,m=6)
        for j in range(6):
            x,y=radial(j,6,29)
            p.screw((x,156+y,-17),2.22,BACK)
            tarnish(p,(x,156+y,-17),2.61,BACK,steps=4)
        for y in (41,80):
            p.t("Alloy.Blackened",(0,y,0),27.21,1.54,n=40,m=6)
        for x in (43,48):
            p.t("Alloy.Tin",(x,65,0),21.12,1.36,X,n=34,m=6)
        for j in range(6):
            x,z=radial(j,6,44)
            p.d("Alloy.Pitted",(x,14,z),4.35,5,n=6)
            tarnish(p,(x,14,z),5,Y,steps=5)
        p.d("Alloy.Tin",(0,0,0),33,1.5,n=32)
        p.t("Dust.Seam",(0,156,18.25),40.57,.53,Z,n=45,m=6)

def p_8a6ac7c5(p):  # A left work boot. The eye stays and separate tongue follow the same bent last.
    from math import exp
    p.hero=(29,20)
    p.focus((51,230,2),167,28,33)
    # Horizontal sections: elevation, toe, rear, girth. Widen the ball of the
    # foot, draw in the arch and shear the shaft towards the outside of the ankle.
    source=[(0,-143,139,53),(10,-147,143,56),(18,-144,141,55),
            (23,-140,138,53),(29,-139,137,53),(39,-135,136,52),
            (49,-126,135,51),(56,-110,134,49),(60,-84,134,48),
            (66,-52,133,47),(74,-26,132,45),(82,-11,130,45),
            (91,2,129,45),(100,8,128,46),(110,12,130,48),
            (121,11,132,49),(135,15,133,50),(155,15,135,51),
            (180,13,138,52),(201,11,139,54)]
    def last(a,h,inset=0):
        co,si=cos(a),sin(a)
        for (lo,u,v,w),(hi,i,j,k) in zip(source,source[1:]):
            if lo<=h<=hi:break
        f=(h-lo)/(hi-lo)
        toe,rear,r=u+(i-u)*f,v+(j-v)*f,w+(k-w)*f
        x=(toe+rear)*.5-(rear-toe)*.5*co
        arch=exp(-((x-49)/43)**2)
        shaft=max(0,min(1,(h-73)/54))
        shaped=1+(.29*co**2+.035*co-.18*arch*(1.19+.42*si))*(1-shaft)
        wave=sin(3*a+.23)+.48*sin(5*a+1.42)+.24*sin(7*a)
        crease=exp(-((h-111)/29)**2)
        bends=2.8*sin(h*.291+2.76*si+1.04*co)+1.3*sin(h*.49+4.13*si+.21)
        rim=shaft*max(0,(h-124)/68)
        press=crease*bends*(.67+.23*co)+rim*3.4*wave-inset
        z=r*si*shaped+si*press+5.7*rim+3.8*sin(2*a)*(1-shaft)
        x-=co*press
        y=h+rim*(4.7*sin(a-.57)-4.2*co+1.46*sin(3*a)) if h>122 else h
        return x,y,z
    def envelope(name,mat,seq,n,bands):
        item=Part(name,mat,57)
        rows=[]
        for h,inset in seq:
            ring=[]
            for j in range(n):
                a=TAU*j/n
                x,y,z=last(a,h,inset)
                # The leather is scuffed pale at the toe, polished at the heel,
                # dark inside the ankle creases and stained at the welt.
                worn=max(0,min(1,(-84-x)/51+.14*sin(13*a+h*.12)+.082*cos(h*.4+7*a)))
                k=.86+.092*sin(4*a+h*.09)+.057*cos(15*a+h*.32)
                if h<29:k*=.64
                if 82<h<137:k*=.84+.125*sin(h*.291+2.76*sin(a)+1.04*cos(a))
                if inset>4:k*=.71
                rgb=(min(1,k+.29*worn),min(1,k+.37*worn),min(1,k+.5*worn))
                if mat=="Hide.Nap":
                    worn*=min(1,max(0,(h-26)/9))
                    rgb=mix((.33*k,.231*k,.18*k),(.91,.895,.846),.89*worn)
                ring.append(item.vertex((x,y,z),rgb))
            rows.append(ring)
        for j,(r,s) in enumerate(zip(rows,rows[1:])):
            stitch(item,r,s,bands.get(j))
        for j,row in ((0,rows[0]),(-1,rows[-1])):
            vs=[item.vertices[i] for i in row]
            pt=tuple(sum(q)/len(q) for q in zip(*vs))
            stitch(item,row,[item.vertex(pt)],mat)
        return p.put(item)
    sole=[(4,2),(6,0),(15,0),(20,1),(23,2)] if p.hi else [(3,0),(23,2)]
    envelope("double welt",GRIP,sole,p.q(48,28,12),{2:"Hide.Charred",3:"Hide.Lining"})
    heights=([21,26,31,37,44,49,54,58,61,64,67,70,74,78,82,86,90,94,98,102,
              106,110,114,118,122,126,130,134,139,146,155,165,176,184,190,193]
             if p.near else [21,34,49,58,64,72,81,96,114,138,163,192]
             if p.mid else [20,46,59,77,103,191])
    seq=[(y,0) for y in heights]+[(194,3.7),(191,8),(166,10)]
    upper=envelope("vamp and quarters","Hide.Nap",seq,p.q(52,28,10),
                   {len(heights)-1:BOOT,len(heights):LEATHER,len(heights)+1:"Hide.Lining"})
    # A separate heel lift carries weight. The ball flexes ahead of the arch.
    p.slab("Rubber.Soot",(85,4,0),(91,8,63),23,steps=(5,2,0))
    if p.hi:
        for j in range(6):
            p.slab(RUBBER,(-111+21*j,3.55,0),(15,7.1,60+18*sin(j*.51)),5,
                   roll=5-2*j,steps=(2,0,0))
    else:
        p.slab(RUBBER,(-58,4,0),(118,8,69),5)
    soil=p.s(SOIL,(76,178,5),(57,17,45),n=(18,12,6),m=(8,6,4),warp=.068)
    p.curve("Flora.Stalk",[(77,191,0),(52,222,0),(89,260,-1),(63,294,0)],
            (3.6,1.5),n=(9,6,3),k=(18,9,4))
    p.leaf((69,232,0),(-6,263,8),44,16,axis=(.14,.53,1))
    p.leaf((71,257,0),(124,289,14),42,13,axis=(.14,-.56,1))
    p.leaf((67,285,0),(36,321,-8),25,7,axis=(.34,0,1))
    if p.far:return
    p.skin("Hide.Tobacco",lambda u,v:last((u-.5)*1.22,82+116*v,-2.1-1.8*sin(5*u)),
           (14,6,3),(7,4,2),3.7,edge="Hide.Lining")
    p.wire(BOOT,[last(TAU*i/p.q(48,24,10),191.6,3) for i in range(p.q(48,24,10))],
           3.65,(7,4,3),closed=True)
    for side in SIGNS:
        facing=p.skin("Hide.Charred",lambda u,v:last(side*(.46+.42*u),83+104*v,-1.34),
            (14,6,3),(5,3,2),3.6,edge=LEATHER)
        for j in range(5):
            a=.61*side
            c=last(a,94+j*20,-3.06)
            axis=(-cos(a),0,sin(a))
            p.d("Alloy.OldNickel",c,5.06,3.4,axis,n=(9,5,4),bevel=0)
            p.d(INK,add(c,mul(axis,1.64)),2.97,1.03,axis,n=(7,4,4),bevel=0)
        if p.near:
            for j in range(13):
                a,b=facing.vertices[j*5+3],facing.vertices[(j+1)*5+3]
                if side<0:a,b=facing.vertices[70+j*5+3],facing.vertices[70+(j+1)*5+3]
                p.wire('Wax.Thread',[a,mix(a,b,.76)],.84,n=4,crease=103)
    for j in range(4):
        for side in SIGNS:
            count=p.q(9,5,3)
            pts=[]
            for t in range(count+1):
                u=t/count
                a=(1-2*u)*.61*side
                v=94+20*(j+u)
                pull=4.61+(1.7+side*1.23)*sin(pi*u)
                pts.append(last(a,v,-pull))
            p.wire('Wax.Thread',pts,2.37,n=(6,4,3),crease=98)
    if p.near:
        for j in range(52):
            a=j*TAU/52
            p.wire('Wax.Thread',[last(a,20,.31),last(a+.079,20,.31)],1.23,n=4,crease=102)
        p.curve(LEATHER,[(132,159,5),(155,183,6),(135,224,5),(120,182,5)],5.4,k=14,n=7)
        for side in SIGNS:
            def welt(t):
                return last(side*(.75+1.31*t),83-54*t**.59,-.37)
            for j in range(16):
                p.wire('Wax.Thread',[welt(j/16),welt((j+.71)/16)],.83,n=4,crease=104)
        for j in range(9):
            c=last(-.29+.075*j,39+6*sin(2*j),-.08)
            scar(p,c,6.3,.86,"Wax.Thread",axis=(-1,0,0),roll=17+3*j,thick=.83)
