"""Media, reporting, optics and the many surfaces of a screen."""
from joinery import *


def p_5b5942f8(p):  # Dagger with a fluted grip, floral metalwork and a fraying cord
    p.hero=(22,51)
    p.focus((-44,22,7),152,-19,51)
    blade(p,0,18,0,[(0,16,3.4,0),(29,16.3,3,0),(154,15.2,2.4,-3),
          (208,12.6,1.9,-7),(235,7,1.2,-12),(249,.47,.35,-19)],"Alloy.OldNickel",SATIN)
    p.hull("Alloy.Foxed",[(-5,70,35,15,0,17.5),(4,70,35,14,0,17.5)],axis=X,steps=(8,2,0))
    p.b("Alloy.Tin",(8,18,0),(15,12,35),3)
    p.l("Timber.Ebony",(-147,18,0),[(12,0),(16,9),(15,30),(14,68),(15,119),(13,147)],
        X,n=(34,16,6))
    p.d("Alloy.Foxed",(-143,18,0),17.8,18,X,n=(38,14,5))
    if p.hi:
        for x in (-127,-18):
            p.d("Alloy.Patina",(x,18,0),16.3,12,X,n=(20,9,4))
        for j in range(11):
            with p.group((-119+j*8.9,18,0),Y,8*(-1)**j):
                p.t("Cloth.Plum",(-119+j*8.9,18,0),14.74,(2.22,4.3),X,
                    n=(22,10,5),m=(7,4,3))
        p.curve(CLOTH,[(-143,16,6),(-215,10,8),(-160,6,62),(-110,7,43)],3.44,
                k=(26,11,4),n=(9,5,3))
        p.d("Alloy.Patina",(-110,7,43),5.7,11,X,n=(19,8,4))
        for j in (range(7) if p.near else [0,6]):
            p.curve("Cloth.Plum",[(-111,7,43),(-96,7,45),(-78,4,47+j),
                  (-66+3*sin(j),4,43+2.2*j)],(1.98,.91),n=(6,4,3),k=(10,4,3))
        if p.near:
            for s in SIGNS:
                for j in range(6):
                    y,z=radial(j,6,6.87)
                    p.s("Alloy.OldNickel",(-5,18+y,s*23+z),(1.4,2.62,2.62),n=10,m=6)
                p.d("Alloy.Pitted",(-5,18,s*23),4,3,X,n=14)
            p.screw((-152,18,0),6,(-1,0,0),"Alloy.Tin")
            rubs(p,(7,24,1),(11,22),"Alloy.File",Y,27)
    else:
        p.curve(CLOTH,[(-143,16,6),(-215,10,8),(-160,6,62),(-110,7,43)],3.44,k=5,n=4)
        p.rod(CLOTH,(-111,7,43),(-62,4,56),4,n=4)

def p_c6957c12(p):  # Teleprompter with a sloping beam splitter and a scroll monitor in a metal tray
    p.hero=(39,26)
    p.focus((121,131,72),312,37,31)
    shell="Paint.Petrol"
    p.slab("Alloy.Blackened",(0,16,0),(476,32,407),25)
    p.slab(shell,(0,45,33),(441,37,303),17)
    p.slab(LENS,(0,64,35),(377,12,236),8)
    p.b(FELT,(0,202,-146),(412,312,56),29)
    lens(p,(0,192,-121),82,48)
    for s in SIGNS:
        side=s*211
        p.cut(FELT,[(-151,49),(159,49),(165,343),(111,358),(-152,83)],
              13,c=(side,0,0),axis=X)
        p.beam(shell,(side,61,153),(side,352,-123),23,21)
        if p.hi:
            p.d("Alloy.Pitted",(side,68,143),21,28,X,n=(19,9,4))
            p.screw((s*225,68,143),10,(s,0,0))
    with p.group((0,208,14),X,-44):
        p.b("Crystal.Optical",(0,208,14),(429,384,8),8)
        if p.hi:
            mark(p,(0,232,18.04),"NEWS",23,IVORY)
            for i in range(3):
                p.b("Paper.Return",(-16+6*i,192-i*22,18),(124+i*29,4.1,.86),1,steps=1)
            p.border("Alloy.Tin",(0,208,14),424,385,11,7,n=(8,4,3))
    if p.hi:
        p.b(GUN,(0,215,-172),(327,234,14),11)
        p.bolts(0,215,-179,306,214,5,axis=BACK)
        grille(p,(0,213,-179),169,125,10,GRIP,BACK)
        for i,word in enumerate(("NEWS","ON AIR","04")):
            p.text((-60,70,83-53*i),word,31,Y,roll=180)
            p.slab("Paper.Return",(91,70,83-53*i),(61+19*i,2,6),2)
        p.bolts(0,0,0,408,331,6,axis=(0,-1,0))
        rubs(p,(145,32,193),(79,11),"Alloy.File",Y,15)
        if p.near:
            for x in (-96,93):
                p.screw((x,16,203.5),6,Z)
                tarnish(p,(x,16,203.5),8)
            p.text((0,17,203.55),"CAM 1",13)

def p_02fe4cea(p):  # Silver show cup with a blue prize rosette and a layered ebony base
    p.hero=(29,25)
    p.focus((57,218,14),179,28,24)
    mat="Alloy.OldNickel"
    p.slab(DARK,(0,13,0),(178,26,159),11)
    p.slab("Timber.Beam",(0,39,0),(159,35,145),8)
    p.d(mat,(0,59,0),64,12,n=(44,17,7))
    p.l(mat,O,[(55,63),(53,72),(32,81),(19,108),(19,135),(26,143),(34,151),
          (63,168),(82,196),(84,236),(92,273),(97,279),(96,285),(91,286),(89,279),
          (80,239),(77,197),(58,172),(32,156),(16,152)] if p.hi else
          [(57,57),(21,109),(24,146),(80,198),(96,285),(86,285),(74,202),(22,151)],
          n=(56,26,9),bands={1:BRASS,11:"Alloy.File",13:"Alloy.Pitted",14:IRON,15:IRON})
    for s in SIGNS:
        p.curve(mat,[(s*83,248,0),(s*151,295,0),(s*168,206,0),(s*74,190,0)],7.3,
                k=(28,12,5),n=(11,6,4))
        if p.near:
            for x,y in ((87,250),(74,190)): p.s(mat,(s*x,y,0),(11,13,9),n=17,m=10)
    if p.hi:
        p.b(BRASS,(0,37,73),(116,26,4),3)
        p.text((0,37,75.05),"BEST IN SHOW",10)
        p.t("Alloy.Pitted",(0,117,0),22,4,n=(32,16,5),m=(8,4,3))
        p.d(DENIM,(0,198,84),35,13,Z,n=(32,15,6))
        p.d(BRASS,(0,198,91),22,6,Z,n=(28,13,6))
        mark(p,(0,198,94),"1",22,DARK)
        for s in SIGNS:p.b(DENIM,(s*13,141,87),(24,85,4),3,roll=s*11)
        if p.near:
            for i in range(16):
                x,y=radial(i,16,30)
                p.b("Cloth.Indigo",(x,198+y,91),(8,20,5),3,roll=-22.5*i+17,steps=1)
            for x in SIGNS:p.screw((50*x,37,75),2,Z)
    else:
        p.d(DENIM,(0,198,87),34,18,Z,n=6)


def p_e3dca744(p):  # Field reporter's dynamic microphone with dented mesh grille and blank mic flag
    p.focus((0,202,0),90,-24,16)
    p.l("Alloy.Blackened",O,[(12,0),(13,2),(13,22),(14,24),(17.7,165),(18,183),
           (20,189),(19,198)] if p.hi else [(13,0),(19,198)],n=(46,21,8))
    p.b("Paint.Fog",(0,151,0),(71,55,70),7,2.9,steps=(7,2,0))
    grille_cap=p.s("Alloy.Woven",(0,216,0),(28,33,28),n=(46,20,8),m=(25,10,5),warp=.028)
    n,m=p.q(46,20,8),p.q(25,10,5)
    for j,f in enumerate(grille_cap.faces[:n*m]):
        row,col=divmod(j,n)
        u,v=3*col/n,1.8*(1-row/(m+1))
        du,dv=3/n,1.8/(m+1)
        f.uv=((u,v),(u+du,v),(u+du,v-dv),(u,v-dv))[:len(f.ids)]
    p.d("Resin.Moulded",(0,191,0),22,12,n=(43,17,6))
    if p.hi:
        for y in (8,28,107,118,184,198,216):
            r=13 if y<35 else 17 if y<130 else 19 if y==184 else 22.9 if y<200 else 27.8
            p.t("Alloy.Tin" if y in (8,184,216) else GRIP,(0,y,0),r,1.31,
                n=(32,14,6),m=(6,4,3))
        p.d(INK,(0,0,0),10,1.6,n=(23,9,6))
        p.b("Resin.Polish",(0,74,15),(12,37,5),4)
        p.b(GRIP,(0,81,18),(9,13,4),2)
        p.text((0,61,17.55),"ON",3.7)
        if p.near:
            for i in range(4):
                a=i*TAU/4
                pts=[]
                for j in range(19):
                    t=-.71+.116*j
                    r=28*cos(t)
                    pts.append((r*sin(a+t*.38),216+33*sin(t),r*cos(a+t*.38)))
                p.wire("Alloy.Blackened",pts,.52,5)
            for x in (-4,0,4):
                p.d("Alloy.File",(x,-.75,3 if x else -2),1.3,1.4,n=10)
            rubs(p,(-13,131,35),(25,6),"Alloy.Tin",angle=8)
            p.bolts(0,151,-35,53,41,2.37,axis=BACK)
            p.text((0,151,-35),"PRESS",8,BACK)

def p_d52082fa(p):  # An unmarked VHS cassette half-slid out of a string-tied kraft wrapper
    p.hero=(31,47)
    p.focus((23,25,0),120,22,58)
    p.slab(KRAFT,(-43,14,0),(149,34,116),8)
    p.slab("Paper.Return",(-43,15,0),(151,26,110),5)
    p.slab("Resin.Moulded",(17,15,0),(189,24,104),5)
    p.slab("Resin.Polish",(30,23,-44),(161,13,16),3)
    p.slab(KRAFT,(-43,29,0),(153,8,115),6)
    p.slab("Resin.Smoke",(76,27,4),(49,3,64),7)
    p.d(BLACK,(76,29,4),21,3,n=(45,16,7))
    p.d(BONE,(76,30,4),12,3,n=(27,12,5))
    p.d(INK,(76,32,4),6,2,n=6)
    if p.hi:
        for x in (-68,-65):
            p.border(CANVAS,(x,16,0),116,34,6,1.66,X,n=(8,5,3),steps=(7,2,1))
        p.border(CANVAS,(-43,16,3),154,34,6,1.64,Z,n=(8,4,3),steps=(6,2,1))
        p.cut("Paper.Kraft",[(-32,-45),(112,-45),(112,46),(-32,8)],1.21,c=(0,33.21,0),axis=Y)
        p.cut("Paper.Tide",[(85,-46),(116,-46),(116,43)],1.34,c=(0,33.8,0),axis=Y)
        for j in range(8):
            x,z=radial(j,8,8.5)
            p.d("Resin.Moulded",(76+x,31.58,4+z),1.24,.54,n=(10,5,4),bevel=0)
        p.border(GRIP,(76,28.43,4),49,63,6,1.58,Y,n=(8,4,3))
        for s in SIGNS:
            p.screw((104,27,s*36),2.2,Y,"Alloy.Tin")
            p.curve("Wax.Thread",[(-64,35,3),(-32,47,20*s),(-94,46,49*s),(-71,34,4)],
                    1.24,k=(20,8,4),n=(8,4,3))
        if p.near:
            for z in (-8,12):p.t("Wax.Thread",(-66,35,z),3.6,1.2,Z,n=20,m=6)
            p.slab(STAIN,(-19,33.99,-8),(49,1,31),1.5,roll=-7)
            mark(p,(-18,34.51,-9),"00:00",6,"Dust.Seam",Y,173)
            for j in range(9):
                p.b(GUN,(45+j*7.5,13,52),(2.1,14,1.46),.6,steps=2)
            rubs(p,(81,29.5,-44),(38,6),"Dust.Seam",Y,-15)
            chafe(p,(-56,-3,19),(31,6),(0,-1,0),raw='Paper.Cut',angle=-19)
    else:
        p.curve("Wax.Thread",[(-64,33,3),(-32,47,20),(-94,46,49),(-71,33,4)],1.93,n=4,k=6)

def p_6c08bca8(p):  # Plaster socle with a fluted shaft, parting seam and broken locating dowels
    p.hero=(31,29)
    p.focus((54,163,48),168,33,34)
    plaster="Stone.Gypsum"
    p.slab(plaster,(0,12,0),(251,24,214),7,3)
    p.slab("Paint.Linseed",(0,32,0),(232,21,199),6,3)
    p.l(plaster,O,[(99,42),(96,57),(85,64),(78,83),(77,152),(83,166),
        (92,172),(95,188)] if p.hi else [(97,41),(75,83),(73,158),(95,186)],
        n=(144,42,10),shape=lambda k,i,a,r,h:(r+(
            3.5*cos(18*a) if p.hi and 2<=k<=5 else .48*sin(5*a)),h))
    p.slab(plaster,(0,196,0),(218,28,192),11,4,steps=(6,2,0))
    p.hull(plaster,[(207,169,124,39,3,-8),(217,164,124,38,5,-9),
         (232,135,112,37,14,-14)],steps=(6,2,0))
    for x in (-31,46):
        p.d("Alloy.Pitted",(x,241,-14),8,29,n=(21,10,5))
        p.d("Clay.Bisque",(x,232,-14),14,6,n=(24,11,5))
    if p.hi:
        p.t(plaster,(0,64,0),86,6,n=(66,24,7),m=(9,5,3))
        p.t(plaster,(0,168,0),85,5,n=(60,20,6),m=(8,5,3))
        p.b("Paper.Return",(0,13,107),(84,15,2),2)
        mark(p,(0,13,108),"CAST 07",8,GUN)
        if p.near:
            for s in SIGNS:
                p.wire("Stone.Lime",[(0,45,97*s),(0,56,97*s),(0,65,88*s),(0,83,81.4*s),
                        (0,152,80.8*s),(0,168,87*s),(0,184,94*s)],1.1,n=6)
                chafe(p,(s*72,210,78),(32,8),Y,raw="Paper.Cut")
            for j in range(12):
                x,z=radial(j,12,1)
                p.s("Stone.Lime",(8+x*65,232,-13+53*z),(6,3+1.2*sin(j*3),5),
                    n=9,m=5,warp=.14)
            p.b("Cloth.Duck",(0,0,0),(178,3,139),1)
            rubs(p,(0,32,99.5),(175,5),"Paper.Cut",count=7)

def p_20458d79(p):  # Twelve-position television channel selector on a cut-out piece of the walnut cabinet
    p.hero=(27,24)
    p.focus((0,57,37),104,23,21)
    p.b(WALNUT,(0,64,-7),(133,128,31),9,3,steps=(7,2,0))
    p.b("Alloy.Blackened",(0,64,8),(118,119,8),12)
    p.d("Resin.Moulded",(0,64,13),55,11,Z,n=(58,24,9))
    p.d("Alloy.OldNickel",(0,64,20),36,11,Z,n=(56,22,8))
    p.d("Resin.Polish",(0,64,29),32,22,Z,n=(56,20,8))
    p.b("Resin.Moulded",(0,64,44),(14,60,15),5,roll=-31)
    if p.hi:
        p.t("Alloy.Patina",(0,64,18),51.6,1.76,Z,n=(58,24,7),m=(8,5,3))
        p.t("Alloy.Pitted",(0,64,39),29.7,1.81,Z,n=(48,18,6),m=(7,5,3))
        p.b(BONE,(10,81,51.4),(3,13,1),.6,roll=-31)
        p.bolts(0,64,12,104,105,2.71)
        p.d("Alloy.Blackened",(0,64,-24),28,9,Z,n=(32,16,5))
        p.d(GUN,(0,64,-29),9,7,Z,n=6)
        for i in range(12):
            x,y=radial(i,12,43.5)
            mark(p,(x,64+y,18.5),str(i+1),6.5,IVORY)
        if p.near:
            flutes(p,(0,64,32),32,9,40,Z,"Resin.Moulded",.035)
            p.bolts(0,64,-22.5,105,101,4,axis=BACK)
            for j in range(3):
                p.b(IRON,(-5+j*5,64,-33),(2.4,7,5),.9)
            tarnish(p,(0,64,18.5),39,fill="Dust.Seam",scale=.73)
    else:
        p.d(GUN,(0,64,-27.5),26,15,Z,n=6)


def p_3ba273ff(p):  # Powder compact, worn mirror and a strap sewn across the puff
    p.hero=(37,32)
    p.focus((0,14,5),83,21,52)
    p.l("Hide.Oxblood",O,[(30,0),(39,2),(44,7),(45,14),(41,17),(38,15)]
        if p.hi else [(37,0),(45,14),(38,15)],n=(56,26,9))
    p.d("Alloy.Leaf",(0,15,0),42,4,n=(50,22,8))
    p.d("Organic.Blush",(0,17,0),37.5,3,n=(51,22,7))
    p.d("Alloy.Pitted",(0,16,-40),5,41,X,n=(23,10,5))
    with p.group((0,16,-41),X,-17):
        p.d("Hide.Oxblood",(0,56,-41),44,10,Z,n=(51,23,8))
        p.d("Alloy.Leaf",(0,56,-36),41.5,4,Z,n=(49,21,8))
        p.d("Glass.Silvered",(0,56,-34),36.55,2,Z,n=(51,23,8))
        if p.hi:
            p.t("Alloy.Foxed",(0,56,-33.6),37,1.63,Z,n=(48,20,6),m=(7,4,3))
            tarnish(p,(0,56,-33),33,fill="Dust.Seam",steps=12)
    p.s("Cloth.Rose",(8,23,6),(33,9,31),n=(40,16,8),m=(17,8,4),warp=.027)
    if p.hi:
        p.t("Cloth.Linen",(8,23,6),31,(1.87,1.94),n=(43,18,6),m=(7,4,3))
        p.skin("Cloth.Plum",lambda u,v:(-24+64*v,23+15*sin(pi*v)**.63,14*u-1),
               (21,10,3),(7,4,2),1.23,edge="Cloth.Rose")
        p.b("Alloy.Leaf",(0,14,44),(16,8,6),2)
        p.b(BOOT,(0,15,47),(9,3,2),1)
        p.t("Alloy.Patina",(0,8,0),43,1.7,n=(44,20,7),m=(7,4,3))
        if p.near:
            for s in SIGNS:
                p.screw((s*15,19,-37),1.6,Z)
                rubs(p,(27*s,18.5,2),(12,11),"Paper.Cut",Y,-13,5)
            p.d("Paper.Tide",(0,0,0),22,1,n=32)
            mark(p,(0,-.5,0),"03",8,WALNUT,(0,-1,0))


def p_96074e19(p):  # Hand-cranked silent camera with twin film magazines and folding crank
    p.hero=(36,22)
    p.focus((42,179,128),203,24,29)
    black="Alloy.Blackened"
    p.slab(black,(0,15,0),(212,30,201),13)
    p.b("Timber.Beam",(0,146,-4),(208,239,208),12)
    p.b(GRIP,(0,145,100),(213,226,14),11)
    p.b(black,(0,145,-108),(204,215,16),13)
    for s in SIGNS:
        x=s*78
        p.d(black,(x,311,-12),76,130,Z,n=(44,22,8))
        if p.hi:
            p.d("Alloy.Tin",(x,311,53),73,7,Z,n=(36,16,5))
            p.d("Paint.Petrol",(x,311,56),64,9,Z,n=(34,14,5))
            p.d("Alloy.Pitted",(x,311,62),19,11,Z,n=(18,8,4))
            p.screw((x,311,67.5),7,Z)
            p.t("Alloy.OldNickel",(x,311,-73),72,4.4,Z,n=(32,14,5),m=(6,4,3))
    lens(p,(-13,147,103),61,125,barrel="Alloy.Pitted",trim="Alloy.OldNickel")
    p.d(IRON,(126,170,0),22,52,X,n=(18,9,5))
    p.beam("Alloy.Tin",(150,170,0),(151,85,46),18,12)
    p.d(WALNUT,(182,85,46),16,72,X,n=(22,10,5))
    if p.far:
        p.d(black,(0,147,-123),43,26,Z,n=6)
    if p.hi:
        p.bolts(0,146,107,188,200,5)
        p.bolts(0,146,-116,174,190,5,axis=BACK)
        p.d(black,(0,147,-122),43,24,Z,n=(28,12,6))
        p.d(LENS,(0,147,-134),27,5,Z,n=(25,11,5))
        for s in SIGNS:
            p.slab(black,(s*101,37,0),(17,32,209),6)
            p.slab(black,(s*101,251,0),(17,32,209),6)
        p.text((0,230,107),"35 MM",19)
        p.d("Alloy.OldNickel",(0,0,0),48,4,n=(26,13,5))
        rubs(p,(22,44,107),(103,11),"Dust.Seam",angle=2,count=7)

def p_e79096d6(p):  # Rain-streaked drainage culvert through an earthen bank
    p.hero=(27,21)
    p.focus((-389,397,388),683,35,19)
    concrete="Stone.Ash"
    p.slab("Earth.Humus",(0,69,0),(1280,138,931),112)
    p.hull("Earth.Alluvium",[(67,1299,889,111),(177,1223,865,86),(308,1034,812,62)],
           steps=(7,2,0))
    p.l(concrete,(0,562,0),[(442,-465),(461,-449),(466,-367),(444,-345),
           (438,308),(459,313),(456,448),(445,463),(343,463),(333,448),
           (339,318),(328,-336),(337,-462)] if p.hi else
           [(456,-465),(455,463),(337,463),(333,-465)],Z,n=(73,32,10),loop=True,
           bands={6:"Paint.Asphalt",8:"Stone.Waterline",9:"Stone.Waterline",11:"Paint.Asphalt"})
    if p.hi:
        p.slab("Stone.Waterline",(0,266,12),(427,42,897),76)
        p.t("Stone.Waterline",(0,562,314),444,18,Z,n=(61,26,5),m=(7,4,3))
        for i in range(8):
            x,z=radial(i,8,1)
            p.s("Stone.Tuff",(x*556,201,z*268),(53+28*(i%3),67,79),
                n=(13,8,4),m=(8,5,3),warp=.066)
        if p.near:
            for j in range(2):
                for i in range(11):
                    x=(-1)**j*(485+46*sin(i*15))
                    z=220+111*cos(i*5)
                    p.curve("Cloth.Olive" if i%3 else KHAKI,[(x,253,z),(x+18,360,z+6),
                      (x-27,399+i*7,z-11),(x+105*sin(i*5),387+i*17,z-38)],
                      (9,.86),n=5,k=11)
            for j in range(15):
                a=(j-7)*.149
                x,y=391*sin(a),562+391*cos(a)
                rubs(p,(x,y,463),(76,27),"Stone.Tuff",Z,87+6*sin(a*3),3)
            for i in (-1,1):
                p.s("Earth.Humus",(i*525,245,-263),(69,96,105),n=17,m=8,warp=.082)
            for j in range(9):
                x=-195+j*49
                p.s("Earth.Humus",(x,291+8*cos(j*3),409+11*sin(j)),(39,20,47),n=12,m=6,warp=.067)

def p_2f8d0626(p):  # Desk CRT monitor, bowed glass, rear ventilation slots and a page of diary entries
    p.focus((136,118,211),251,27,26)
    case="Paint.Linseed"
    p.slab("Resin.Moulded",(0,17,0),(315,34,292),49)
    p.d("Paint.Asphalt",(0,48,0),112,45,n=(44,19,7))
    p.hull(case,[(-227,266,230,28,0,235),(-193,282,250,26,0,243),
         (49,383,316,33,0,225),(126,402,348,29,0,218)],axis=Z,steps=(6,2,0))
    p.b(case,(0,218,146),(407,356,95),32,7,steps=(8,3,0))
    p.b("Paint.Asphalt",(0,235,193),(359,272,18),27)
    p.hull("Glass.Smoke",[(199,342,261,31,0,235),(205,337,253,39,0,235),
            (212,296,219,45,0,235)],axis=Z,steps=(9,3,0))
    if p.hi:
        p.b("Paper.Return",(-4,239,212),(261,184,3),5)
        p.b("Paint.Midnight",(-4,318,213.7),(261,26,3),3)
        p.text((-89,317,215.25),"DIARY",15)
        for j in range(9):
            p.b("Paint.Asphalt",(-36+8*(j%4),282-j*14,213.5),(150+16*(j%4),4,2),1,steps=(1,0,0))
        p.d("Resin.Polish",(155,70,194),12,9,Z,n=(23,11,5))
        p.d(GLOW,(129,70,194),4.22,6,Z,n=(17,8,4))
        p.b(GUN,(0,211,-227),(217,136,12),8)
        grille(p,(0,225,-234),166,84,12,RUBBER,BACK)
        p.bolts(0,235,-227,226,193,7,axis=BACK)
        if p.near:
            for i in range(5):
                p.b("Paint.Asphalt",(-145+26*i,69,194),(17,9,6),3)
            rubs(p,(157,88,193.5),(46,9),"Dust.Seam",angle=9,count=7)
            p.bolts(0,17,145.97,182,16,3)
            p.b(IRON,(-56,166,-233),(41,18,8),4)
            for s in SIGNS:
                p.d("Alloy.Tin",(-56+s*23,166,-236),4,7,Z,n=6)
            for j in range(17):
                p.slab("Paint.Asphalt",(-121+j*15,396,144),(7,1.27,48),2.9,steps=2)
            p.text((0,66,193.62),"15",10)
            scar(p,(64,381,193.5),121,2.14,"Alloy.Bare",roll=1)
    else:
        p.b("Paper.Kraft",(0,235,212),(272,188,7),5)

def p_edd26142(p):  # Worn television handset with one surviving red key, cell cover and a chipped rim
    p.hero=(28,54)
    p.focus((0,30,11),114,-24,60)
    p.hull("Resin.Smoke",[(0,55,182,15),(5,66,195,19),(17,65,197,18),
               (24,59,189,16)],steps=(7,2,0))
    p.slab("Alloy.Tin",(0,18,0),(65,3,196),17)
    p.slab("Resin.Moulded",(0,24,0),(56,6,179),14)
    p.b("Glass.Amber",(0,16,-97),(32,11,8),4)
    p.d(RED,(-14,28,-72),8.2,7,n=(30,14,6))
    if p.hi:
        for j,k in enumerate("1234567890"):
            x=(j%3-1)*16 if j<9 else 0
            z=-43+(j//3)*17
            p.slab("Resin.Polish" if k in "1370" else GRIP,(x,28,z),(13,7,10),4,steps=(3,1,0))
            p.text((x,31.55,z),k,6,Y,roll=180)
        for s in SIGNS:
            p.slab("Paint.Fog",(s*14,29,42),(18,8,37),7)
            for j in SIGNS:mark(p,(s*14,33,42+j*10),"-" if j>0 else "+",6,INK,Y)
            p.d("Alloy.OldNickel",(s*12,28,73),7,6,n=(19,10,5))
        p.slab("Resin.Polish",(0,.5,34),(48,3,95),7)
        p.bolts(0,0,-51,37,52,3,axis=(0,-1,0))
        p.d("Resin.Polish",(15,28,-71),7,6,n=(22,10,5))
        if p.near:
            p.t(IVORY,(-14,31.4,-72),4.5,.47,n=26,m=5)
            p.b(IVORY,(-14,31.75,-75),(1,1,5),.3)
            for i in range(6):p.slab(GRIP,(0,-1,56+i*3),(29,1.1,1.44),.64,steps=2)
            for z in (-66,-26,25,68):
                rubs(p,(-26,27,z),(14,3.4),"Alloy.Bare",Y,86,4)
            p.slab("Alloy.Tin",(0,0,-17),(29,2,6),1)
    else:
        p.slab("Paint.Fog",(0,29,43),(47,9,42),5)


def p_f359b4af(p):  # A kidney-shaped wooden palette with a thumb hole, loaded bristles and scraped paint
    p.hero=(29,51)
    p.focus((36,12,-31),210,-27,44)
    n=p.q(89,40,11)
    def outer(k,y):
        return [(k*(166*cos(a)-9*cos(2*a)),y,k*(113*sin(a)-26*sin(2*a)+11*cos(3*a)))
                for a in (i*TAU/n for i in range(n))]
    def thumb(k,y):
        return [(-106+k*22*cos(a),y,23+k*29*sin(a)) for a in (i*TAU/n for i in range(n))]
    closed_loft(p,"Timber.Plank",([outer(.985,0),outer(1,1.4),outer(1,7.3),outer(.987,9),
                thumb(1.09,9),thumb(1,7),thumb(1,1.8),thumb(1.09,0)] if p.hi else
               [outer(1,0),outer(1,9),thumb(1,9),thumb(1,0)]),{2:ASH,4:"Timber.Scrape",5:WALNUT})
    if p.hi:
        for j,mat in enumerate((BONE,OCHRE,RED,WINE,BLUE,"Paint.Moss","Paint.Petrol")):
            a=2.83-j*.418
            x,z=125*cos(a)-3,-85*sin(a)+18*sin(2*a)
            p.s(mat,(x,11,z),(16+5*sin(j),6+1.2*sin(j),14+3*cos(j)),n=(18,10,5),m=(9,5,3),warp=.053)
            if p.near:
                for i in range(3):
                    p.s(mat,(x*.85+6*sin(3*i),9.32,z*.85+8*cos(3*i)),(8,1.5,6),n=10,m=4,warp=.052)
                def daub(u,v):
                    w=(u-.5)*13*(1-.7*v+.11*cos(v*9+j))
                    f=.91-.46*v+.023*sin(9*u+2*j)
                    return (x*f+w*sin(a),9.25+.36*sin(pi*u)+.29*sin(v*pi),z*f+w*cos(a))
                p.skin(mat,daub,8,4,1.86)
        rubs(p,(7,9,8),(87,9),'Timber.Scrape',Y,26,8)
    with p.group((21,15,44),Y,-14):
        p.l("Timber.Red",O,[(3,-96),(6,-84),(7,53),(6,99)] if p.hi else [(5,-96),(7,99)],
            X,n=(24,12,5)).transform(lambda x,y,z:(x,y+13.6,z+44))
        p.d("Alloy.OldNickel",(110,15,44),7.4,37,X,n=(24,10,5))
        p.l("Cloth.Wool",(124,15,44),[(6,0),(7,6),(6,19),(.7,40)],X,n=(23,10,5),bands={2:RED})
        if p.near:
            for x in (96,99,124):p.t(GUN,(x,15,44),7.2,.73,X,n=24,m=6)
            for j in range(8):
                y,z=radial(j,8,6.2)
                p.curve("Paint.Carmine",[(133,15+y,44+z),(141,15+y,44+z),(148,14+y,44+z),
                    (160+2*sin(j),15+y*.36,45+z*.33)],(.6,.23),n=5,k=7)

def p_d306f5eb(p):  # Bus speedometer, red band at fifty and a mechanical odometer
    p.hero=(29,23)
    p.focus((4,77,32),125,21,13)
    p.b("Resin.Moulded",(0,86,0),(217,172,58),35,7,steps=(9,3,0))
    p.d("Alloy.Blackened",(0,90,27),81,19,Z,n=(61,25,8))
    p.d(INK,(0,90,36),75,8,Z,n=(65,26,8))
    p.r("Alloy.OldNickel",(0,90,39),80,71,9,Z,n=(72,27,8))
    p.b(RED,(25,100,43),(89,3.4,3),1.6,roll=22)
    p.d("Alloy.Tin",(0,90,44),9,9,Z,n=(27,11,5))
    if p.hi:
        p.ticks((0,90,40),68,51,252,IVORY,length=.148,thick=.018)
        p.text((0,74,40),"MPH",7.6)
        p.b("Resin.Smoke",(0,53,40),(55,17,2),3)
        p.text((0,53,41.06),"136029",9)
        p.bolts(0,86,29,182,136,5)
        p.d("Alloy.Pitted",(0,89,-29),57,13,Z,n=(34,14,6))
        p.d(BOOT,(0,89,-40),22,17,Z,n=(26,12,6))
        p.d(IRON,(0,89,-48),13,16,Z,n=6)
        if p.near:
            for j in range(11):
                a=-126+25.2*j
                x,y=radial(a,360,52)
                mark(p,(x,90+y,40),str(j*10),7.8,VERMILION if j==5 else IVORY)
            for i in range(8):
                a=-.155+i*.023
                p.b(RED,(63*sin(a),90+63*cos(a),40.21),(1.48,7,1),0,0,roll=-a*180/pi)
            p.t(GUN,(0,89,-35),51,2.31,Z,n=39,m=6)
            for x,y in corners(79,56):p.screw((x,86+y,-29),5,BACK)
            tarnish(p,(0,90,43.5),77,fill="Oxide.Wash",scale=.49)
    else:
        p.d(GUN,(0,89,-42),24,26,Z,n=7)


def p_aec325d7(p):  # Fluted stem in the shape of a palm. A single straw leans against the glass rim.
    p.hero=(36,21)
    p.focus((0,164,0),143,25,31)
    p.l("Glass.Bottle",O,[(47,0),(51,3),(49,6),(21,9),(12,18)] if p.hi
        else [(49,0),(11,17)],n=(49,22,8))
    p.l("Glass.Amber",O,[(13,11),(16,27),(12,47),(11,86),(16,113),(29,127)]
        if p.hi else [(14,10),(14,102),(29,127)],n=(38,18,7))
    p.vessel("Crystal.Flint",O,[(21,114),(31,122),(42,145),(54,187),(57,216),(57,222)]
             if p.hi else [(19,109),(57,222)],2.74,n=(59,23,9))
    p.l("Glass.Amber",O,[(18,119),(29,124),(39,145),(52,194)] if p.hi else
          [(18,117),(52,194)],n=(43,17,7))
    for j in range(6 if p.hi else 4):
        a=TAU*j/(6 if p.hi else 4)
        p.leaf((9*sin(a),108,9*cos(a)),((65 if p.hi else 61)*sin(a),95+9*sin(j),65*cos(a)),36,21,
               "Glaze.Spruce",axis=(cos(a),0,-sin(a)),vein=False)
    p.rod("Cloth.Rose",(-13,180,8),(64,279,13),3.12,n=(15,8,4))
    if p.hi:
        for y in (23,40,57,74,91):
            p.t("Alloy.Foxed",(0,y,0),14 if y<50 else 11.98,2.61,n=(24,10,5),m=(6,4,3))
        p.t("Glass.Milk",(0,221,0),55.72,1.61,n=(48,20,6),m=(7,4,3))
        p.s("Organic.Rouge",(-22,199,23),(13,13,14),n=(26,12,6),m=(15,6,4),warp=.044)
        p.curve("Flora.Stalk",[(-22,210,23),(-31,224,22),(-20,227,22),(-31,240,24)],
                1.28,n=(7,4,3),k=(15,6,3))
        if p.near:
            p.r("China.Coral",(62.8,277.4,13),3.62,2.5,5,unit((77,99,5)),n=22)
            p.t("Glass.Milk",(0,4,0),49,1.92,n=36,m=6)

def p_30ce4180(p):  # Family cassette recorder, clear window, uneven transport keys and a carrying handle
    p.hero=(29,32)
    p.focus((57,91,41),155,33,24)
    shell="Paint.Asphalt"
    p.b("Resin.Moulded",(0,84,0),(307,168,78),16,4)
    p.b(shell,(0,86,37),(302,154,16),13)
    p.b("Alloy.Tin",(-78,90,45),(124,122,6),13)
    p.d("Alloy.Woven",(-78,90,48),58,3,Z,n=(46,16,6))
    p.b("Resin.Polish",(65,93,47),(137,111,9),9)
    p.b("Glass.Smoke",(65,105,51),(115,58,4),7)
    handle(p,(0,164,0),242,43,9,GRIP,"Alloy.Tin")
    if p.hi:
        p.t("Alloy.Blackened",(-78,90,51),54,3,Z,n=(44,19,5),m=(6,4,3))
        for i in SIGNS:
            p.d("Alloy.Tin",(65+i*29,106,54),17,3,Z,n=(26,10,4))
            p.d(INK,(65+i*29,106,56),8,2,Z,n=7)
        for j in range(6):
            p.b(RED if j==0 else "Resin.Smoke",(7+j*23,32,51-j%2*3),(21,26,21),4,roll=-1)
        p.text((67,63,51.52),"TAPE",10)
        p.bolts(0,86,45,281,133,3.7)
        p.b(GUN,(0,73,-39),(228,73,7),6)
        p.bolts(0,73,-42.5,207,58,3,axis=BACK)
        if p.near:
            for j in range(9):
                y=(j-4)*11
                p.b("Alloy.Blackened",(-78,90+y,50),(2*sqrt(55**2-y*y),3.5,4),1.33,steps=2)
            p.text((6,31,61.5),"R",9)
            rubs(p,(-92,23,45),(61,7),"Alloy.Tin",angle=5,count=7)
            p.d("Alloy.Tin",(152,108,7),12,9,X,n=21)
            p.d(INK,(157,108,7),6,4,X,n=20)
            for s in SIGNS:
                p.t("Alloy.OldNickel",(65+s*29,106,55.4),14.6,1.25,Z,n=27,m=6)
                for j in range(6):
                    x,y=radial(j,6,10.56)
                    p.d("Resin.Polish",(65+s*29+x,106+y,55.56),1.94,.85,Z,n=8,bevel=0)
            for i in range(6):
                p.slab("Alloy.Tin",(7+23*i,45,53-i%2*3),(16,1,1.31),.43)
            p.b("Alloy.Blackened",(-6,168,5),(148,3,29),7)
            for i in range(11):
                p.slab("Resin.Polish",(-64+i*11,170,5),(5.6,2.26,23),2,steps=2)
            mark(p,(-76,22,45),"REC",8.4,IVORY)
    else:
        p.b("Resin.Smoke",(63,32,50),(143,21,22),3)

def p_4755efce(p):  # One heart-shaped gleaning potato. The two sides grew to different sizes.
    from math import exp
    p.hero=(24,20)
    p.focus((6,59,22),72,-24,30)
    n,m=p.q(84,39,14),p.q(47,21,10)
    def shape(a,v):
        r=cos(v)
        x=r*46*sin(a)*(1+.41*cos(a))+.65*sin(3*v)
        z=29*sin(v)
        fold=exp(-((x+1)/13)**2)*exp(-((r*cos(a)-.97)/.48)**2)
        y=42+42*r*cos(a)-19*fold+2*sin(a)*r+1.27*r*sin(5*a+v)
        bump=.72*sin(11*a+v)*sin(8*v+.3)*r+.57*sin(6*a)*sin(11*v)*r
        return x*(1+.036*cos(4*a)+.035*sin(a))+bump,max(0,y-2.41),z+.076*x+bump
    rows=[[(0,40,-29)]]
    rows.extend([[shape(TAU*j/n,pi*(i/m-.5)) for j in range(n)] for i in range(1,m)])
    rows.append([(0,40,29)])
    root=p.loft("Skin.Russet",rows,crease=77)
    if p.far:root.transform(lambda x,y,z:(x,max(0,y-5)*1.09,z))
    for i,(x,y,z) in enumerate(root.vertices):
        soil=min(1,max(0,(24-y+8*cos(.13*x+.1*z))/24))
        dry=.16*sin(.21*x-.17*z)*cos(.16*y)
        root.colors[i]=tuple(min(1,t+dry) for t in mix((1,.96,.89),(.23,.18,.14),soil))
    if p.near:
        # Carve shallow eyes in the skin along the two ends of the tuber.
        for a,b in ((.81,.52),(1.08,.74),(1.6,.17),(4.99,.41),(3.9,1.1),
                    (4.19,.73),(1.4,-.47),(5.11,-1.12),(.27,.71),(3.86,-.61)):
            c=shape(a,b)
            for i,pt in enumerate(root.vertices):
                r=length(sub(pt,c))
                if r<5:
                    value=exp(-.19*r*r)
                    root.vertices[i]=mix(pt,(0,43,0),.037*value)
                    root.colors[i]=mul(root.colors[i],1-.71*value)
            q=min(root.vertices,key=lambda loc:length(sub(loc,c)))
            p.s("Skin.RussetEye",q,(1.68,1.24,1.64),n=10,m=6,warp=.052)
        for i in range(7):
            x,y,z=shape(4.52+.12*i,.27+.08*i)
            p.s("Earth.Humus",(x,y,z),(1.84,1.74,1.22),n=8,m=4,warp=.08)

def p_7118ada4(p):  # Hinged cigarette carton, torn inner foil and one stick pulled up
    p.hero=(29,27)
    p.focus((0,76,4),64,28,36)
    p.b("Paper.Return",(0,33,0),(56,66,24),2.2,.69)
    p.b("Paper.Ruby",(0,13.6,0),(56.5,28.8,24.5),2,.46)
    p.b("Alloy.Tin",(0,63,0),(53,23,22),2.21)
    with p.group((0,65,-12),X,-43):
        p.b("Paper.Ruby",(0,75,-11),(56,23,3.4),1)
        p.slab("Paper.Ruby",(0,87,0),(56,2,25),1)
        for s in SIGNS:p.b("Paper.Return",(s*27,78,0),(2,18,24),.88)
        if p.hi:
            p.b("Paper.Aged",(0,80,11),(55,15,2.8),1)
            p.b("Paper.Cut",(0,80,12.5),(51,3,.8),.33)
    for j in range(6 if p.hi else 3):
        for i in range(2 if p.hi else 1):
            x=(j-2.5)*8.3
            h=96 if j==2 and i==0 else 78+(j*13+i*7)%5*.57
            z=4.3-8.35*i
            p.d(KRAFT,(x,(h+69)/2,z),3.91,h-69,n=(19,8,4))
            if p.near:p.d("Paper.Cut",(x,h,z),3.29,.35,n=15,bevel=0)
    if p.hi:
        p.b("Alloy.Leaf",(0,29,12),(55,1.6,.94),.48)
        mark(p,(0,19,12.25),"20",6.6,IVORY)
        p.b("Paper.Ivory",(0,17,-12.24),(42,17,.76),.52)
        p.text((0,11,-12.67),"FILTRE",4,BACK,True)
        p.skin("Alloy.Tin",lambda u,v:((u-.5)*49,64+v*(7+2.3*sin(9*u)+.67*sin(47*u)),
              12.35+3*v+.78*sin(28*u)*v),(7,3,2),(32,14,3),.74)
        if p.near:
            for x in (-23,23):
                rubs(p,(x,21,12.25),(12,2.5),"Paper.Cut",angle=91,count=4)
            p.slab("Paper.Return",(0,-.81,1),(52,.76,17),1)
            for i in range(7):
                p.b(INK,(14-i*4,19,-12.64),(1,7.4,.22),0,0)
    else:
        p.b("Paper.Aged",(0,80,-26),(55,12,8),1)

def p_55bfb838(p):  # Compact keyboard on a wedge with rubbed letter legends and a braided lead
    p.hero=(28,53)
    p.focus((-63,23,-9),197,19,52)
    p.hull("Resin.Moulded",[(0,344,126,11),(5,357,137,12),(16,354,134,12)],
           steps=(6,2,0))
    p.slab("Alloy.Blackened",(0,16,0),(346,8,126),9)
    p.curve(GRIP,[(111,9,-64),(94,9,-123),(-75,9,-92),(-152,6,-98)],2.6,
            n=(10,6,4),k=(24,12,5))
    p.b("Resin.Polish",(-155,7,-98),(32,12,19),4)
    p.b("Alloy.Tin",(-177,7,-98),(16,6,12),1)
    if p.hi:
        for j,keys in enumerate(("1234567890-=","QWERTYUIOP","ASDFGHJKL","ZXCVBNM")):
            for i,k in enumerate(keys):
                x=(i-5)*22+8*j-19
                z=-44+j*22
                stock="Resin.Polish" if k in "ASEN" else "Resin.Smoke"
                p.hull(stock,[(18,20,20,3,x,z),(24,19,19,3,x,z),
                    (31,16.6,16.6,2,x,z)],steps=(1,0,0))
                p.text((x,31.01,z),k,8,Y,roll=180)
            for s in SIGNS:
                x=-153+j*4 if s<0 else 145-j*3
                p.slab("Paint.Garnet" if j==0 and s<0 else "Paint.Petrol",
                       (x,25,-44+j*22),(22+j*4,13,19),3,steps=(2,0,0))
        p.slab("Resin.Polish",(-12,25,45),(168,13,18),4)
        for s in SIGNS:
            p.slab("Resin.Smoke",(s*128,25,45),(60,13,18),4)
            p.slab("Rubber.Fretted",(s*137,0,-37),(37,3,16),4)
        p.bolts(0,0,0,305,90,3.31,axis=(0,-1,0))
        rubs(p,(-45,31.5,45),(52,6),"Dust.Seam",Y,7,count=5)
        if p.near:
            p.slab("Paint.Asphalt",(0,.3,0),(83,2,48),4)
            mark(p,(0,-.7,0),"PC",11,BONE,(0,-1,0))
    else:
        for j in range(5):
            p.slab(GRIP,(0,25,-44+j*22),(316,15,19),1)


def p_a6d3e680(p):  # Blown ampoule filled just below the shoulder, scored break neck and fused tip
    p.hero=(32,21)
    p.focus((0,46,0),37,25,13)
    glass="Crystal.Optical"
    prof=[(7.72,0),(8.29,.3),(8.57,1.27),(8.64,3.18),(8.65,34),(8.52,38.16),
         (8.11,39.86),(6.23,41.94),(4.56,43.64),(3.47,45.61),(3.4,47.2),
         (3.92,49.77),(4.52,52.13),(4.46,55.42),(3.4,60.52),(2.13,64.51),
         (1.61,65.49),(.93,66.02),(.45,65.75),(.71,64.2),(2.3,60.2),
         (3.62,55.3),(3.66,52.11),(2.55,47.12),(2.67,45.71),(3.87,43.42),
         (7.15,39.68),(7.74,37.2),(7.84,3.4),(7.42,1.82),(6.76,1.54)]
    if p.far:prof=[(8.5,0),(8.74,39),(3.42,46.5),(4.44,56),(.9,66),(.4,64),(2.22,47),(7.73,39),(7.74,1.6)]
    if p.mid:prof=prof[::2]
    shell=p.l(glass,O,prof,n=(68,27,12),crease=65)
    p.l("Skin.Green",O,[(7.1,1.21),(7.86,1.99),(7.873,33.92),(7.7,35.6),
           (7.14,35.12),(5.7,34.95)] if p.hi else [(7.93,1),(7.93,35)],n=(55,23,8))
    for y,r in ((45.7,3.56),(49.94,4.08)):
        p.d(BLUE if y<48 else RED,(0,y,0),r,.99,n=(44,18,6))
    if p.hi:
        p.t("Glass.Milk",(0,1,0),8.19,.452,n=(50,22,8),m=(8,4,3))
        p.t("Glass.Bottle",(0,35,0),7.67,.29,n=(54,18,8),m=(7,4,3))
        for i in range(9):
            y=10+i*2.52
            p.b("Paper.Cut",(0,y,8.625),(4.1 if i%4==0 else 2.6,.31,.25),.07,steps=(1,0,0))
        if p.near:
            for x,y,z,r in ((-2,34.67,5,.89),(4,34.86,3,.61),(-4,34.86,2,.46),(3,34.9,5,.37)):
                p.s(glass,(x,y,z),(r,r*.72,r),n=13,m=7)
            p.d(BONE,(0,53,4.48),.92,.27,Z,n=16)
            p.t("Paint.Fog",(0,4,0),8.6,.21,n=41,m=6)

def p_efb875b7(p):  # A studio Fresnel in its skewed yoke, dents in the snoot and a severed lead
    p.hero=(31,21)
    p.focus((64,183,174),282,31,26)
    shell="Paint.Petrol"
    p.slab("Alloy.Blackened",(0,12,-9),(346,24,210),21)
    for s in SIGNS:
        p.b(shell,(s*163,109,-8),(21,209,72),9)
        p.d("Alloy.Tin",(s*153,190,0),27,57,X,n=(20,9,5))
        p.d("Resin.Polish",(s*186,190,0),36,23,X,n=(27,11,6))
    with p.group((0,193,0),X,-12):
        p.l(shell,(0,193,0),[(104,-182),(124,-168),(130,-147),(133,120),
              (143,134),(143,172),(124,184)] if p.hi else [(126,-179),(136,182)],Z,n=(48,24,9))
        p.d("Glass.Opal",(0,193,184),114,11,Z,n=(48,20,8))
        p.r("Alloy.Pitted",(0,193,188),141,111,19,Z,n=(51,22,8))
        p.b("Alloy.Blackened",(0,193,-183),(166,151,34),19)
        if p.hi:
            for z in (-143,76,147):
                p.t("Alloy.Blackened",(0,193,z),133 if z<90 else 143,6,Z,
                    n=(39,16,5),m=(6,4,3))
            for i in range(4):
                p.t("Glass.Milk",(0,193,189.4),34+21*i,3.4,Z,n=(32,17,6),m=(6,4,3))
            grille(p,(0,193,-201),129,116,9,GRIP,BACK)
            p.bolts(0,193,-200,145,131,4,axis=BACK)
            if p.near:
                for j in range(-3,4):
                    x=j*31
                    h=sqrt(122**2-x*x)
                    p.rod("Alloy.Tin",(x,193-h,196),(x,193+h,196),2.45,n=8)
                for j in range(9):
                    x,y=radial(j,9,131)
                    p.screw((x,193+y,197.5),5.4,Z)
                    tarnish(p,(x,193+y,197.5),7.2,steps=4)
    p.curve(GRIP,[(32,140,-177),(38,89,-248),(157,50,-210),(189,27,-176)],10,
            n=(10,6,4),k=(24,13,6))
    if p.hi:
        p.d("Alloy.Tin",(190,27,-175),11,10,unit((34,-22,34)),n=(18,8,4))
        p.text((0,13,96),"SIRIUS",13)

def p_1f77c355(p):  # Clock-tower stair around a grooved central post, continuous bent handrail
    p.hero=(36,21)
    p.focus((234,1250,193),1330,-31,33)
    iron="Alloy.Hot"
    n=13
    a=TAU/n
    p.d("Stone.Tuff",(0,52,0),297,104,n=(49,20,7))
    p.d(iron,(0,1193,0),80,2295,n=(42,18,7))
    p.d("Alloy.Blackened",(0,2340,0),117,57,n=(36,16,7))
    for i in range(n):
        y=174*i+136
        with p.group(axis=Y,angle=(i+2)*360/n):
            p.cut("Timber.Beam",[(-14,42),(14,42),(179,737),(-179,737)],74,axis=Y,c=(0,y,0))
            if p.near:
                p.b("Alloy.Pitted",(0,y-41,376),(29,21,637),7,steps=2)
                p.d("Alloy.Blackened",(0,y+40,0),97,47,n=13,bevel=0)
                p.screw((115 if i%2 else -115,y+37,645),12,Y)
                rubs(p,(45,y+37,513),(152,18),"Timber.Scrape",Y,19,2)
            if p.hi or i%2==0:
                p.d(iron,(0,y+433,697),19.5,882,n=(9,6,3),bevel=0)
                if p.hi:p.d("Alloy.Pitted",(0,y+57,697),41,76,n=(11,6,3),bevel=0)
    k=p.q(79,39,12)
    p.wire("Timber.Red",[(697*sin(v*a),1002+174*(v-2),697*cos(v*a))
                         for v in [2+12*j/k for j in range(k+1)]],37,n=(9,6,3))
    if p.hi:
        for y in (113,2303):p.t("Alloy.Pitted",(0,y,0),84,16,n=(27,14,6),m=(6,4,3))
        for j in range(6):
            x,z=radial(j,6,227)
            p.d("Alloy.Pitted",(x,101,z),24,26,n=6)
            tarnish(p,(x,104,z),34,Y,steps=5)

def p_59eeb839(p):  # Creased envelope. A made-up grid of pen signs on the half-exposed enclosure.
    p.hero=(29,52)
    p.focus((19,6,-56),144,27,63)
    p.slab("Paper.Return",(0,1,6),(211,2,104),4)
    p.cut(STAIN,[(-105,-46),(-8,-103),(12,-103),(105,-46),(101,-43),(-101,-43)],
          .81,c=(0,1.65,0),axis=Y)
    with p.group((0,3,-36),Y,-5):
        p.slab("Paper.Ivory",(0,2.41,-34),(181,1.54,114),2)
        if p.hi:
            for i,line in enumerate(("X/TO+-G<>4","O%7/H-#1=W","A8:+/M+=7Y")):
                for j,k in enumerate(line):
                    mark(p,(-64+14.32*j,3.18,-79+i*13.4),k,7.97,INK,Y,
                        angle=180+p.rng.uniform(-6,6),thick=.088)
            for j in range(11):
                p.slab("Dust.Seam",(-71+j*14.32,3.18,-65),(.31,.11,39),0,0)
            for j in range(4):
                p.slab("Dust.Seam",(-.1,3.185,-85.54+j*13.4),(144,.12,.34),0,0)
    p.slab(STAIN,(0,3.82,10),(211,1.56,98),3)
    p.cut("Paper.Aged",[(-104,57),(-104,49),(-6,-13),(6,-13),(104,49),(104,57)],
          .78,c=(0,4.65,0),axis=Y)
    if p.hi:
        p.slab("Paper.Ruby",(79,4.91,-13),(27,1,31),1)
        p.slab("Paper.Return",(79,5.58,-13),(22,.67,26),.9)
        p.text((-8,5.09,31),"PRESS",11,Y,True,roll=180)
        if p.near:
            mark(p,(79,5.917,-13),"6",14,WINE,Y,180)
            for i in range(3):
                p.slab("Paper.Kraft",(-45,5.04,34+i*5),(29+7*i,.33,.69),0,0)
            rubs(p,(33,5.04,44),(54,9),"Paper.Cut",Y,-11,6)
    else:
        p.slab("Paper.Ruby",(79,5.14,-13),(28,1.65,31),1)
