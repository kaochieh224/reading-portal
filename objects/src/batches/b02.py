"""Cinema history, performance, and objects that set a story in motion."""
from fittings import *
from wear import *


def p_7734371a(p):  # Portable typewriter, rising banks, carriage lever and paper shield
    p.stock={GREEN:"Paint.Petrol",BONE:"Alloy.OldNickel",BLACK:"Resin.Moulded",BRASS:"Alloy.Pitted",PAPER:'Paper.Ivory'}
    p.hero=(31,34)
    p.focus((-52,83,43),225,-26,47)
    p.slab(BLACK,(0,17,0),(335,34,293),27)
    p.hull(GREEN,[(29,321,278,21),(41,333,283,28),(91,330,122,17,0,-77),
                   (105,308,90,17,0,-85)])
    p.d(GRIP,(0,121,-93),27,360,X,n=(28,12,6))
    p.b(DARK,(0,119,-67),(276,12,8),5)
    p.b(PAPER,(0,176,-112),(221,114,3),4)
    for s in SIGNS:
        p.b(GREEN,(147*s,107,-93),(22,63,66),10)
        p.d(BLACK,(180*s,121,-93),22,26,X,n=(20,8,4))
        p.b(GREEN,(151*s,57,44),(178,63,19),7,axis=X,steps=(2,0,0))
    p.b(COAL,(0,47,115),(181,18,22),5)
    p.b(GUN,(0,53,48),(275,17,108),7).transform(lambda x,y,z:(x,y+(42-z)*.36,z))
    if p.hi:
        for j,line in enumerate(["QWERTYUIOP","ASDFGHJKL","ZXCVBNM"]):
            for i,ch in enumerate(line):
                x,y,z=(i-(len(line)-1)*.5)*26,85-10*j,16+29*j
                p.d(BONE,(x,y,z),11,14,n=(10,6,3),bevel=0)
                p.d(BLACK,(x,y+7,z),9.3,2,n=(10,5,3),bevel=0)
                p.text((x,y+8.1,z),ch,11,Y,roll=180)
        p.rod(IRON,(-165,122,-91),(-177,137,21),5,n=(10,6,4))
        p.b(BOOT,(-177,137,21),(18,23,43),7)
        p.bolts(0,0,0,274,226,6,axis=(0,-1,0))
        for x in (-120,120):p.d(BRASS,(x,107,-64),14,7,n=(18,8,4))
        p.d(IRON,(0,136,-65),3.8,290,X,n=(16,7,4))
        for x in (-93,101):
            p.d("Resin.Polish",(x,136,-65),8,16,X,n=(16,8,4))
        p.b(IRON,(0,106,-38),(252,9,8),3)
        p.text((-49,165,-110.4),"PARIS",9,pale=True)
        if p.near:
            for i in range(37):
                p.b(IVORY,((i-18)*6,106,-34),(1,6 if i%4==0 else 3,.6),0,0)
            for j in range(19):
                x=(j-9)*10
                p.rod("Alloy.Tin",(x,85,-10),(x*.34,110,-55),1.36,n=6,bevel=0)
            for s in SIGNS:
                p.d(GUN,(s*108,95,-30),27,18,n=20)
                p.d("Resin.Polish",(s*108,105,-30),22,3,n=18)
                p.d("Alloy.File",(s*108,106,-30),8,7,n=12)
                p.screw((s*108,109.5,-30),4,Y)
                rubs(p,(s*150,88.5,27),(72,8),"Alloy.File",Y,angle=90,count=6)
            rubs(p,(10,56,114),(111,10),"Dust.Seam",Y,count=7)
            flutes(p,(-182,121,-93),22,16,14,X,"Resin.Polish",.058)

def p_595f53f3(p):  # Portable archive drive with a peculiar ribbed shock case
    p.stock={GRIP:"Resin.Smoke",BLACK:"Resin.Moulded",GUN:"Paint.Asphalt",IRON:"Alloy.Tin"}
    p.hero=(31,48)
    p.focus((-13,12,50),91,21,28)
    p.slab(GRIP,(0,11,0),(86,22,130),12)
    p.slab(GUN,(0,20,0),(74,7,110),7)
    p.slab(IRON,(0,23,0),(69,5 if p.far else 3,101),7)
    p.b(INK,(-13,11,65),(29,10,3),2)
    p.b(SATIN,(-13,11,66),(18,6,2),1)
    p.b(GLOW,(22,11,65),(7,3,1.5),1)
    p.curve(GRIP,[(-13,11,67),(-27,11,133),(102,7,105),(82,6,25)],3.1,
            n=(12,6,4),k=(29,14,7))
    p.b(GUN,(-13,11,76),(23,11,21),3)
    p.slab(BLACK,(82,6,17),(17,11,23),3)
    p.slab(SATIN,(82,6,0),(12,6,15),1)
    if p.hi:
        for s in SIGNS:
            for i in range(10):
                p.slab(RUBBER,(s*41,12,i*10-45),(7,19,6),2,steps=(2,0,0))
        p.bolts(0,24.5,0,57,89,2,SATIN,axis=Y)
        p.slab(STAIN,(0,24.6,-15),(54,1,46),2)
        p.text((0,25.1,-21),"2019",10,Y,True,roll=180)
        p.text((0,25.1,-9),"ARCHIVE",7,Y,True,roll=180)
        p.slab(BLACK,(0,.4,0),(53,2,77),4)
        p.bolts(0,-.5,0,40,62,2,axis=(0,-1,0))
        for u in SIGNS:p.slab(INK,(82+u*3,9,-2),(2,.3,3),0)
        if p.near:
            for j in range(4):
                p.b("Resin.Polish",(-14.4,11,86+j*2),(12.6-j*1.6,9.5-j,2.2),2,steps=(2,0,0))
                p.b(RUBBER,(82,6,27+j*2),(13-j*1.5,8.6-j,2.15),2,steps=(2,0,0))
            p.border("Alloy.Blackened",(0,23.5,0),69,103,7,1.2,Y,n=7,steps=5)
            rubs(p,(4,24.5,25),(34,5),"Alloy.Bare",Y,-17,6)
            rubs(p,(-10,25.1,-32),(22,7),"Dust.Seam",Y,15,5)
            scar(p,(21,25.1,-1),13,2,"Paper.Cut",Y,27)
            for s in SIGNS:
                p.d(BLACK,(s*27,0,48),5.16,1,n=20)
                p.d(BLACK,(s*27,0,-48),5.16,1,n=20)
                p.screw((s*27,24.5,14),1.7,Y)

def p_81e77b75(p):  # Riveted lunar shell, raised porthole and ladder steps
    p.stock={SATIN:"Alloy.Boiler",BRASS:"Alloy.Hot",GUN:"Alloy.Blackened",RUST:"Alloy.OldNickel"}
    p.scale=10
    p.focus((0,117,86),184,-35,20)
    p.l(SATIN,O,[(88,0),(94,4),(95,15),(88,23),(87,188),(83,222),(72,254),
           (56,282),(35,303),(14,317),(0,321)] if p.hi else
           [(94,0),(88,191),(70,258),(37,302),(0,321)],n=(68,28,10))
    p.d(BRASS,(0,145,84),41,21,Z)
    p.d("Optics.Blue",(0,145,95),32,7,Z)
    p.d(GUN,(0,24,0),91,11)
    if p.hi:
        p.t(GUN,(0,145,98),33,4,Z,n=(44,18,6),m=(7,4,3))
        for y,r in ((190,87),(229,81),(45,87)):
            p.t(BRASS,(0,y,0),r,2.6,n=(48,20,7),m=(6,4,3))
        p.d(INK,(0,0,0),65,3)
        for s in SIGNS:
            p.d(IRON,(s*21,66,87),3,89,n=(12,6,4))
        for j in range(4):p.d(BRASS,(0,40+17*j,88),3,45,X,n=(12,6,4))
        if p.near:
            for j in range(10):
                x,y=radial(j,10,37)
                p.screw((x,y+145,94.4),2.7,Z,IRON)
            for j in range(20):
                x,z=radial(j,20,88)
                p.d(RUST,(x,21,z),3.5,8,n=8)
            for i in range(18):
                x,z=radial(i,18,87)
                p.d("Alloy.OldNickel",(x,190,z),3.37,3.3,(x/87,0,z/87),n=9)
            p.r(GUN,(0,1,0),86,68,4,n=46)
            p.t("Alloy.OldNickel",(0,145,99),28.7,1.22,Z,40,6)
            for i in (-1,1):
                p.wire("Alloy.Pitted",[(i*r,y,0) for r,y in ((88.5,21),(87,188),(83,222),
                        (72,254),(56,282),(35,303),(14,317),(1.1,320.5))],1.86,n=8)
            p.d("Alloy.Blackened",(0,142,-86),35,7,Z,n=38)
            p.d(IRON,(0,142,-90),27,4,Z,n=29)
            p.screw((0,142,-92),9,BACK)
            tarnish(p,(0,142,-92),13,BACK,steps=14)

def p_2dba8aa6(p):  # Cut U-lock with one stump and exposed cable strands
    p.scale=.64
    p.stock={GRIP:"Alloy.Blackened",RED:"Paint.Garnet",BRASS:"Alloy.Foxed",GUN:"Alloy.Pitted"}
    p.b(GRIP,(0,18,0),(175,36,41),13)
    p.b(RED,(0,18,20),(103,24,5),6)
    p.d(BRASS,(43,18,23),9,5,Z,n=(28,12,5))
    p.b(INK,(43,18,26),(3,12,2),1)
    p.d(GUN,(58,61,0),9,65)
    p.d(IRON,(58,100,0),7,14)
    p.curve(GUN,[(-58,31,0),(-58,83,0),(-58,115,0),(-58,149,0),
        (-58,235,0),(58,229,0),(58,162,0)],10,n=(16,8,4),k=(17,9,4))
    p.d(SATIN,(58,158,0),7,14)
    if p.hi:
        p.text((-9,18,22.5),"LOCK",13)
        p.bolts(0,18,-20.5,143,16,3,axis=BACK)
        for i in SIGNS:
            p.d(BLACK,(i*58,36,0),14,15)
            p.d(GUN,(82*i,18,0),17,18,X,n=(16,10,5))
        for j in range(6):
            x,z=radial(j,6,4)
            p.rod(IRON,(58+x,105,z),(58+x*1.44,113+2*sin(j),z*1.44),1.3,n=(7,4,3))
    p.focus((51,127,0),98)
    if p.near:
        p.t("Alloy.File",(43,18,25),8.17,1.03,Z,n=34,m=7)
        rubs(p,(28,17,22.5),(10,12),'Alloy.Bare',angle=26,count=7)
        rubs(p,(9,18,22.5),(32,11),"Oxide.Crust",angle=-36,count=7)
        for s in SIGNS:
            p.t("Residue.Oil",(58*s,42,0),11.5,2.63,n=32,m=7)
            p.d("Alloy.Blackened",(58*s,48,0),11.3,9,n=29)
        for i in range(6):
            x,z=radial(i,6,3.93)
            p.curve("Alloy.File",[(58+x,154,z),(58+x,150,z),(59+x*1.3,148,z),
                    (59+x*1.26,142+3.5*cos(i),z*1.31)],1.41,n=7,k=6)
        for j in range(4):
            p.t("Alloy.OldNickel",(58,87+1.8*j,0),9.13,.67,n=30,m=6)
        p.t("Alloy.Tin",(58,163,0),9.13,1.37,n=32,m=6)
    p.d(IRON,(0,17,-21),12,5,Z,n=(28,14,5))
    if p.near:
        p.screw((0,17,-23.55),5.28,BACK)

def p_237481c8(p):  # Backstage dressing mirror and porcelain bulb holders
    p.stock={BRASS:"Alloy.OldNickel",MIRROR:"Glass.Silvered",MILK:"Glass.Opal",ASH:"Timber.Plank",OAK:"Timber.Red",WALNUT:"Timber.Ebony"}
    p.hero=(27,15)
    p.focus((-225,443,47),266,27,22)
    stand(p,643,220,48,WALNUT,OAK)
    p.b(WALNUT,(0,344,-22),(579,614,55),34)
    p.b(MIRROR,(0,350,9),(426,460,19),19)
    for i in SIGNS:
        p.b(ASH,(i*248,348,12),(67,580,22),18)
        p.b(ASH,(0,344+i*269,12),(437,64,22),13)
    for x,y in [(i*249,140+137*j) for i in SIGNS for j in range(4)]+[(i*157,611) for i in (-1,0,1)]:
        if p.hi: p.d(BRASS,(x,y,32),19,26,Z,n=(12,6,4),bevel=1)
        p.s(MILK,(x,y,57 if p.hi else 55),(26,26,36 if p.hi else 40),n=(14,8,4),m=(9,5,3))
    if p.hi:
        p.border(BRASS,(0,350,19),423,455,14,5)
        p.b(GUN,(0,344,-50),(425,457,9),5)
        p.bolts(0,344,-54.5,394,425,7,axis=BACK)
    if p.near:
        for i in SIGNS:
            for y in (83,614):
                p.screw((i*248,y,23),6,Z,"Alloy.Pitted")
                tarnish(p,(i*248,y,23),9,fill="Dust.Seam",steps=6)
            for j in range(4):
                p.d("Alloy.Pitted",(i*249,140+137*j,24),25,7,Z,n=18)
        for x in (-157,0,157):
            p.d("Alloy.Pitted",(x,611,24),25,7,Z,n=20)
        for i in (-1,1):
            rubs(p,(i*176,48,59),(88,43),"Timber.Scrape",Y,i*7,9)
            rubs(p,(i*248,354,23),(91,31),"Timber.Scrape",Z,70,5)
        p.b("Resin.Moulded",(0,83,24),(127,41,11),6)
        for j in range(3):
            p.b("Resin.Polish",(-39+39*j,83,31),(19,28,12),4)
        p.text((0,345,-54.6),"STAGE 2",29,axis=BACK)

def p_c68c7d9c(p):  # Home video cassette with unequal hubs and window slots
    p.stock={GRIP:"Resin.Moulded",BLACK:"Resin.Polish",BONE:"Paint.Fog",COAL:"Resin.Smoke",PAPER:STAIN,RED:"Paint.Garnet"}
    p.hero=(31,40)
    p.focus((-48,52,14),103)
    p.b(GRIP,(0,52,0),(187,104,24),4)
    p.b(COAL,(0,94,10),(186,17,8),3)
    p.b(PAPER,(0,45,12),(69,56,1.5),2)
    for s in SIGNS:
        x=s*52
        p.b(LENS,(s*62,47,12),(46,62,2),6)
        p.d(GUN,(x+s*7,47,13),22 if s<0 else 16,1,Z)
        p.d(BONE,(x+s*7,47,13.4),11,1,Z,n=(24,10,4))
        p.d(BLACK,(x+s*7,47,14),5,1,Z,n=6)
        p.d(GUN,(x,48,-12),21,3,Z)
        p.d(BONE,(x,48,-13),14,2,Z,n=(24,10,4))
        p.d(INK,(x,48,-14),7,2,Z,n=6)
    if p.hi:
        p.b(RED,(0,67,12.7),(65,7,.53),.4)
        p.text((-4,47,12.79),"SP 120",9,pale=True)
        p.bolts(0,52,-12,172,86,2.4,axis=BACK)
        for j in range(3):p.b(GREY,(0,21+j*6,12.8),(59,1,.32),.3)
        grille(p,(0,51,-12),38,74,11)
        p.b(BLACK,(0,83,12),(180,1.2,.8),.3)
        if p.near:
            for s in SIGNS:
                p.border("Resin.Smoke",(s*62,47,13),46,62,6,1.14,n=7,steps=6)
                p.t("Resin.Polish",(s*52,48,-13.6),17.6,1.32,Z,n=36,m=6)
                for j in range(8):
                    x,y=radial(j,8,10)
                    p.d(INK,(s*52+x,48+y,-14),1.71,1.08,Z,n=9,bevel=0)
                p.d(GRIP,(s*87,95,13.85),5,1.6,Z,n=14)
                rubs(p,(s*62,93,14),(37,3.2),"Dust.Seam",angle=12,count=5)
            for j in range(13):
                p.b("Resin.Polish",((j-6)*8,6,11.9),(2.15,8,1.4),.69,steps=(2,0,0))
            p.b(GUN,(0,101.2,-9),(33,3.3,6),.72)
            p.text((0,95,14.09),"V 03",7)
            rubs(p,(10,60,12.75),(33,7),"Paper.Cut",angle=7,count=6)

from joinery import formed, loft_spline, closed_loft, moulding, hinge, chafe


def p_ea7fc5f6(p):  # Flexible sled, turned-up steel runners and two worn steering grips
    p.hero=(34,32)
    p.focus((-310,138,130),460,26,38)
    for s in SIGNS:
        z=s*152
        m=p.q(19,9,3)
        curve=[bezier((-296,171,z),(-637,200,z),(-495,9,z),(-302,9,z),j/m)
               for j in range(m+1)]
        rail=formed(p,"Paint.Carmine",curve+[(361,9,z),(415,17,z)],24,18)
        p.slab("Alloy.Boiler",(37,-.67,z),(626,6,25),7,steps=(3,0,0))
        if p.hi:
            formed(p,"Alloy.Boiler",[(x,y-8,v) for x,y,v in curve[-(m//2):]]+
                   [(361,1,z),(417,9,z)],26,4,steps=(1,0,0))
            for i in (0,1):
                p.beam("Paint.Carmine",(-258+i*446,13,z),(-175+i*446,142,z),16,27)
        for x in (-235,55,272):
            p.b("Paint.Carmine",(x,76,z),(28,130,21),6,roll=9*s,steps=(3,0,0))
            if p.near:
                p.screw((x+9*s,21,z+10.45*s),6,(0,0,s),"Alloy.Tin")
                p.screw((x-8*s,127,z+10.45*s),6,(0,0,s),"Alloy.Tin")
    for x in (-238,56,272):
        p.slab("Timber.Beam",(x,139,0),(54,25,353),6,steps=(3,0,0))
    for i in range(-2,3):
        w=710-abs(i)*30
        p.slab("Timber.Plank" if i else "Timber.Beam",(42,161,i*69),(w,23,65),26)
        if p.near:
            for x in (-238,56,272):
                p.screw((x,172.6,i*69),6,Y,"Alloy.Pitted")
            chafe(p,(159,172.5,i*69),(131,16),angle=2)
    p.slab("Timber.Beam",(-311,173,0),(72,28,468),30)
    if p.hi:
        p.text((3,172.7,0),"ROSEBUD",38,Y,roll=180)
        for s in SIGNS:
            p.d("Alloy.Tin",(-301,185,150*s),14,9,n=(20,8,5))
            p.screw((-301,189.5,150*s),8,Y,"Alloy.Blackened")
            rubs(p,(-309,187,193*s),(66,33),"Timber.Scrape",Y,90,count=6)
        p.curve(CANVAS,[(-331,178,-163),(-525,180,-157),(-561,144,152),(-331,178,163)],
                6.3,n=(8,5,4),k=(32,12,5))
        if p.near:
            for s in SIGNS:
                p.d("Hide.Charred",(-343,178,163*s),10.7,27,X,n=21)
                p.screw((-311,173,234*s),8,(0,0,s),"Alloy.Tin")

def p_cf616d3f(p):  # Fairground knockdowns. The third disc has fallen away from the firing line.
    p.hero=(27,31)
    p.focus((8,116,17),213,-33,39)
    p.slab("Timber.Beam",(0,15,0),(519,30,235),12)
    p.slab("Paint.Green",(0,33,0),(513,14,228),8)
    p.d("Alloy.Boiler",(0,57,42),9,488,X,n=(26,12,5))
    for j in (-1,0,1):
        x=j*153
        for s in SIGNS:
            p.b("Alloy.Pitted",(x+s*27,49,42),(14,32,32),4,steps=(2,0,0))
        with p.group((x,57,42),X,-83 if j==1 else -4.5+j):
            p.b("Alloy.Pitted",(x,93,42),(27,83,11),5,steps=(2,0,0))
            p.d("Alloy.Tin",(x,161,46),63,13,Z,n=(48,18,7))
            if p.hi:
                p.d("Paint.Linseed",(x,161,52),59,4,Z,n=(44,18,7),bevel=0)
                rim=p.r("Paint.Carmine",(x,161,54),48,35,1.5,Z,n=(38,14,6),bevel=0)
                p.d("Paint.Carmine",(x,161,54.2),20.3,1.8,Z,n=(36,14,6),bevel=0)
                p.d("Alloy.Blackened",(x,57,42),14,34,X,n=(20,8,5))
                if p.near:
                    fret(rim,"Alloy.Tin",.48,Z,(x,161,54),phase=j*.8)
                    for k in range(7):
                        a,b=radial(k,7,13 if k%2 else 5,phase=j*.34)
                        p.d("Alloy.Pitted",(x+a,161+b,55.23),2.6+.5*(k%3),.79,Z,n=9,bevel=0)
                        scar(p,(x+a,161+b+2,55.1),7,2.3,"Alloy.File",roll=39*k)
                    p.bolts(x,116,39.5,13,22,3.3,axis=BACK)
    if p.near:
        for s in SIGNS:
            p.d("Alloy.Pitted",(s*245,57,42),15,8,X,n=6)
            p.screw((s*249,57,42),8,(s,0,0))
        for x in (-209,-74,72,208):
            chafe(p,(x,40,87),(78,14),raw="Timber.Plank")
            p.screw((x,40,-96),6,Y)
        p.text((0,17,117.55),"03",20)


def p_eb77f025(p):  # Open leather make-up case, two colour wells, grease sticks and a brush
    p.hero=(28,34)
    p.focus((-27,143,44),229,27,36)
    hide="Hide.Oxblood"
    p.slab(hide,(0,47,0),(344,94,224),32)
    p.slab("Hide.Charred",(0,9,0),(349,26,230),31)
    p.slab("Alloy.Pitted",(0,92,0),(347,12,227),28)
    p.slab("Cloth.Plum",(0,99,0),(327,9,207),27)
    with p.group((0,93,-101),X,-9):
        p.b(hide,(0,207,-107),(343,229,37),28)
        p.b("Alloy.Blackened",(0,207,-88),(326,217,12),23)
        p.b("Glass.Silvered",(0,206,-80),(277,159,7),16)
        if p.hi:
            p.border("Alloy.OldNickel",(0,206,-76),286,167,16,6,n=(8,4,3))
            p.bolts(0,206,-125.5,294,179,4,axis=BACK)
            p.text((0,300,-82),"LOGE 7",13)
    for s in SIGNS:
        latch(p,(s*109,65,112),14,metal="Alloy.Tin")
        if p.hi:
            p.d("Alloy.Pitted",(s*103,96,-106),10,56,X,n=(20,7,4))
            p.d("Alloy.Tin",(-94,111,43*s),37,19,n=(32,14,6))
            p.d("Organic.Blush" if s>0 else "Paint.Fog",(-94,121,43*s),31,4,n=(33,16,6))
            p.t("Alloy.Tin",(-94,122,43*s),33,2,n=(30,14,6),m=(6,4,3))
    if p.hi:
        for j in range(4):
            p.d("Resin.Moulded",(2+36*j,128-3*j,-51),13,54-j*6,n=(20,9,5))
            p.d("Alloy.OldNickel",(2+36*j,151-j*3,-51),14,12,n=(18,9,5))
            p.l((WINE,RED,"Paint.Peach","Paint.Aubergine")[j],(2+36*j,156-j*3,-51),
                [(10,-3),(10,15),(6,22)],n=(24,10,5))
        p.d(BOOT,(24,111,35),8,126,X,n=(20,8,4))
        p.d("Alloy.Tin",(87,111,35),9,32,X,n=(16,8,4))
        p.l(CANVAS,(101,111,35),[(8,0),(13,24),(12,33),(4,37)],X,n=(24,9,4))
        p.border("Hide.Lining",(0,92,0),343,222,24,4.51,Y,n=(7,4,3))
        for z in SIGNS:
            stitched(p,(-129,34,z*112),(129,34,z*112),28,rad=.86)
        rubs(p,(36,52,112),(48,12),"Hide.Pullup",angle=-29,count=7)
        p.slab("Hide.Lining",(0,-4,0),(314,3.2,195),22)
        p.bolts(0,-5.6,0,282,163,5,axis=(0,-1,0))

def p_7ed332a4(p):  # Spruce flat-top. The bass E string is broken just beyond the bridge.
    from math import exp
    p.hero=(29,16)
    p.focus((0,260,53),396,16,21)
    n=p.q(88,36,16)
    def body(k,z):
        ring=[]
        for j in range(n):
            a=TAU*(j+.5)/n
            y=255-255*cos(a)
            w=229-111*exp(-((y-291)/85)**2)+32*cos(a)-12*exp(-((y-430)/68)**2)
            ring.append((k*w*sin(a),255+(y-255)*k,z))
        return ring
    def sound(r,z):
        return [(r*sin((i+.5)*TAU/n),314-r*cos((i+.5)*TAU/n),z) for i in range(n)]
    front="Timber.Spruce"
    if p.hi:
        soundbox=closed_loft(p,"Timber.Beam",[body(.972,-52),body(.999,-49),body(1,46),
            body(.998,51),body(.983,54),sound(51,54),sound(48,52),sound(48,44),sound(53,-50)],
            {0:"Timber.Red",2:"Timber.Ebony",3:"Timber.Salt",4:front,5:DARK,6:OAK,7:WALNUT})
        for f in soundbox.faces:
            if f.mat==front or all(soundbox.vertices[j][2]<-48 for j in f.ids):
                f.uv=tuple((soundbox.vertices[j][1]/605,soundbox.vertices[j][0]/301) for j in f.ids)
        p.d(DARK,(0,314,-40),59,24,Z,n=(44,16,6))
        cap=p.d("Timber.Beam",(0,314,-52.44),56,2,Z,n=(46,16,6))
        for f in cap.faces:
            f.uv=tuple((cap.vertices[j][1]/605,cap.vertices[j][0]/301)
                       for j in f.ids) if len(f.ids)>5 else ()
    else:
        closed_loft(p,WALNUT,[body(1,-52),body(1,54),sound(49,54),sound(49,-52)],{1:front})
        p.d(DARK,(0,314,-36),57,22,Z,n=7)
    p.hull("Timber.Beam",[(425,83,62,17,0,16),(508,61,49,21,0,34),(861,46,31,13,0,44)])
    p.b(DARK,(0,613,57),(55,478,10),4)
    p.hull("Timber.Red",[(837,46,27,9,0,42),(871,81,27,7,0,38),
               (960,86,26,10,0,25),(983,72,23,9,0,22)])
    p.slab("Hide.Charred",(0,3,0),(67,11,94),12)
    if p.far:
        p.rod("Alloy.File",(-25,153,64),(-40,185,86),1.8,n=4)
    p.b(DARK,(0,151,59),(167,34,13),12)
    if p.hi:
        p.b(IVORY,(0,155,66),(89,6,8),1,roll=-3)
        p.b(IVORY,(0,841,63),(52,9,11),1)
        for j in range(19):
            y=839-686*(1-2**(-(j+1)/12))
            p.b("Alloy.File",(0,y,62),(54,2.1,2.3),.9,steps=(1,0,0))
        for j in range(6):
            x=j*12-30
            s=1 if j>2 else -1
            y=891+32*(j%3)
            p.d("Alloy.Tin",(s*28,y,40-(j%3)*4),6.3,43,Z,n=(13,6,4))
            p.rod("Alloy.Pitted",(s*34,y,37-(j%3)*5),(s*56,y,37-(j%3)*5),
                  4.28,n=(8,4,3))
            p.b(BONE,(56*s,y,37-(j%3)*5),(12,21,9),5,steps=(2,0,0))
            if j:
                p.wire("Alloy.File",[(x,147,65),(x,156,69.4),(x*.58,841,68),
                        (s*28,y,57-(j%3)*4)],1.02 if j<3 else .81,n=(6,4,3))
            else:
                p.curve("Alloy.File",[(x,147,65),(x-8,177,89),(-6,201,85),(-74,226,74)],
                        1.04,n=(7,4,3),k=(15,6,3))
        p.t("Timber.Red",(0,314,54),61,3.1,Z,n=(52,22,5),m=(7,4,3))
        if p.near:
            p.wire("Timber.Ebony",body(.987,53),2.13,n=6,closed=True)
            for r in (55,67):p.t("Timber.Ebony",(0,314,54),r,1.31,Z,n=50,m=6)
            chafe(p,(72,228,54),(74,18),Z,raw="Timber.Plank",angle=-46)
            for j in (3,5,7,9,12,15):
                y=839-686*(1-2**(-(j-.5)/12))
                p.d(IVORY,(0,y,62),3.42,1.24,Z,n=11,bevel=0)

def p_6796d14e(p):  # Curved lacquer scabbard with reinforced mouth, chape and an oblique cord binding
    p.hero=(17,37)
    p.focus((-260,49,22),310,-17,46)
    def spine(t):
        return (-395+790*t,29+74*(t-.56)**2,0)
    n=p.q(44,21,6)
    def segment(a,b,k,r,h):
        return [(spine(t)[0],r,h, min(r,h)*.42,0,spine(t)[1]) for t in
                [a+(b-a)*j/k for j in range(k+1)]]
    p.hull("Paint.Petrol",segment(0,1,n,35,53),axis=X,steps=(5,2,0),weighted=True)
    p.hull("Alloy.Pitted",segment(.971,1.009,2,38,56),axis=X)
    p.hull("Alloy.Blackened",segment(-.004,.04,2,41,60),axis=X)
    p.b("Hide.Lining",(-398,52,0),(27,42,3),12,axis=X)
    for j in (.41,.72):
        x,y,z=spine(j)
        p.slab("Hide.Charred",(x,6,0),(61,12,42),7)
    if p.hi:
        for j in range(13):
            t=.068+.0114*j
            x,y,z=spine(t)
            with p.group((x,y,z),Z,(-1)**j*8-4):
                p.border(CLOTH if j%4==0 else "Cloth.Plum",(x,y,z),38,56,15,4.91,
                         X,n=(7,4,3),steps=(3,1,0))
    p.b("Alloy.OldNickel",(-276,51,20),(43,24,13),9)
    if p.hi:
        p.bolts(-276,51,26.5,29,12,3)
        p.curve(CLOTH,[(-271,50,24),(-203,47,38),(-219,7,27),(-92,6,21)],4.31,
                k=(22,9,4),n=(8,4,3))
    p.curve("Cloth.Plum",[(-287,51,25),(-230,74,57),(-201,6,34),(-120,5,41)],
            4.34,k=(22,10,6),n=(7,5,4))
    if p.near:
            p.border("Alloy.File",(-391,52,0),40,59,14,1.88,X,n=7)
            for j in range(8):
                t=.44+.061*j
                x,y,z=spine(t)
                scar(p,(x,y,17.5),32+j*4,1.73,"Timber.Beam",roll=4*sin(j),thick=.61)
            for side in SIGNS:p.screw((387,41,19*side),4,(0,0,side))
            p.b("Alloy.Tin",(402,43,0),(29,45,3),12,axis=X)
            p.screw((403.5,42,0),5,X,"Alloy.Blackened")

def p_4493404e(p):  # Dark blue steel lockbox, a three-sided keyway in the lid
    p.hero=(32,36)
    p.focus((0,103,0),99,26,59)
    mat="Paint.Navy"
    p.slab(mat,(0,42,0),(113,84,113),8,2.6,steps=(8,3,0))
    p.slab("Alloy.Blackened",(0,84,0),(110,4,110),6)
    p.slab("Paint.Midnight",(0,93,0),(114,17,114),7,2,steps=(7,2,0))
    p.slab("Alloy.Blackened",(0,101,0),(83,2,83),24)
    p.d(INK,(0,102.4,0),23,3,n=3)
    if p.hi:
        # Three nested returns form the keyway bevel and the dark bore lining.
        shell=[(25,-1.4),(24,0),(22,-.2),(20,-1.2),(19,-2.3),(19,-5.1),(25,-5.1)]
        p.l("Alloy.Tin",(0,106,0),shell,Y,n=3,loop=True,bands={2:"Alloy.File",3:GUN,4:BLACK})
        p.d(INK,(0,103.1,0),18.75,2.1,n=3)
        for s in SIGNS:
            p.d("Alloy.Blackened",(s*31,85,-56.5),4,23,X,n=(26,10,4))
            p.b("Paint.Petrol",(s*31,84,-56),(22,27,3),3)
            p.screw((s*31,75,-57.55),2.6,BACK)
            p.screw((s*31,93,-57.55),2.6,BACK)
        p.border("Alloy.Tin",(0,101.5,0),104,104,5,1.22,Y,n=(8,4,3))
        p.bolts(0,0,0,86,86,3.94,axis=(0,-1,0))
        if p.near:
            for x,z in corners(31,31):
                p.screw((x,102,z),2.36,Y,"Alloy.Blackened")
            for j in range(11):
                x,z=radial(j,11,28)
                scar(p,(x,102,z),6+.63*j,.18+.043*j,"Alloy.File",Y,36*j+12)
            for s in SIGNS:
                rubs(p,(s*39,6,56.5),(25,5.4),"Alloy.Tin",count=9)
                rubs(p,(s*48,60,56.5),(37,4.6),"Alloy.Tin",angle=87,count=5)
            p.slab("Paint.Petrol",(0,1,0),(97,4,97),6)
            p.bolts(0,-1,0,74,74,3,axis=(0,-1,0))
            p.border("Alloy.Blackened",(0,101.7,0),73,73,17,1.32,Y,n=7,steps=8)
            for x,z in corners(43,43):
                p.d("Resin.Polish",(x,-1,z),4.19,2.7,n=20)
            for i in range(3):
                x,z=radial(i,3,25.9)
                p.screw((x,102,z),1.82,Y)
                tarnish(p,(x,102,z),2.18,Y,steps=5)

def p_f0cdd795(p):  # Hand-stitched stunt pad, split elastic webbing and skinned impact cap
    p.hero=(35,38)
    p.focus((0,71,9),136,-12,53)
    hide="Hide.Pullup"
    for x in SIGNS:
        p.slab("Cloth.Wool",(x*66,5,0),(39,10,151),9)
        for s in SIGNS:
            p.b("Cloth.Wool",(x*66,20,69*s),(39,35,13),4)
    p.hull("Hide.Charred",[(9,157,107,38),(19,209,144,52),(27,204,147,60),
        (33,157,128,56)],steps=(9,3,0))
    cap=p.s(hide,(0,48,0),(81,38,68),n=(52,20,9),m=(25,9,4),foot=.35,warp=.036)
    if p.hi:
        p.border(LEATHER,(0,26,0),199,142,50,5.23,Y,n=(9,5,3),steps=(11,4,1))
        for x in SIGNS:
            p.slab("Hide.Lining",(x*66,10,0),(42,6,91),8)
            p.b("Alloy.Blackened",(x*66,14,74),(44,18,7),4)
            p.screw((x*66,14,77.5),5,Z)
        if p.near:
            for j in range(53):
                a=j*TAU/53
                def seam(v):
                    return (83*sin(v),32.5,65*cos(v))
                p.wire("Wax.Thread",[seam(a),seam(a+.075)],1.54,5)
            for i,(x,y,z) in enumerate(cap.vertices):
                k=min(1,max(0,(y-62)/22+.15*sin(.11*x-z*.13)))
                cap.colors[i]=mix((.27,.23,.23),(1,.94,.86),k)
            for s in SIGNS:
                p.screw((s*90,28,0),5,Y,"Alloy.Pitted")
                for j in SIGNS:
                    stitched(p,(s*54,0,-50*j),(s*54,0,-19*j),6,KHAKI,rad=.89)

def p_84448f02(p):  # Combination locks, twin gussets and reinforced corners on a calfskin attaché
    p.hero=(29,23)
    p.focus((88,319,27),221,19,38)
    hide="Hide.Charred"
    metal="Alloy.Patina"
    p.b("Hide.Lining",(0,160,0),(441,316,97),33,6,steps=(8,3,0))
    for s in SIGNS:
        p.b(hide,(0,160,s*29),(451,320,51),29,7,steps=(7,3,0))
        if p.hi:
            p.border(LEATHER,(0,160,s*54),428,297,25,3.69,Z,n=(7,4,3),steps=(7,2,0))
            p.b(BOOT,(s*128,287,55),(70,61,8),8)
        latch(p,(s*128,289,59 if p.hi else 57),21,metal)
        if p.far:
            p.b(metal,(s*128,303,65),(52,24,19),3)
            p.d("Alloy.Pitted",(s*121,7,-50),10,73,X,n=5)
    handle(p,(0,318,0),137,43,12,LEATHER,metal)
    if p.hi:
        for s in SIGNS:
            for a in SIGNS:
                p.d("Alloy.Pitted",(s*172,1,a*31),12,8,n=(18,8,4))
            p.slab(metal,(s*129,320,0),(63,6,81),6)
            p.b(metal,(s*128,303,64),(52,24,5),3)
            for j in range(3):
                x=s*128+13*(j-1)
                p.d("Resin.Polish",(x,303,67),9,11,X,n=(16,7,4))
                p.text((x,303,76),"6",9)
            p.d("Alloy.Pitted",(s*121,7,-50),9.5,73,X,n=(18,8,4))
        if p.near:
            for y in (19,301):
                for side in SIGNS:
                    stitched(p,(-181,y,54.5*side),(181,y,54.5*side),34,
                             "Dust.Seam",rad=.88)
            for s in SIGNS:
                chafe(p,(s*192,32,54.5),(44,10),Z,"Hide.Pullup",angle=s*34)
                p.screw((s*67,319,23),5,Y,metal)
            p.d("Hide.Pullup",(0,361,0),12.8,83,X,n=22)

def p_bf4f84f6(p):  # Picture-frame section with rolled fillets, gilt corner palmettes and hanging wire
    p.hero=(24,18)
    p.focus((-262,626,47),227,-28,23)
    gilt="Alloy.Leaf"
    p.b("Timber.Beam",(0,362,-17),(563,720,30),6)
    moulding(p,(0,362,3),584,724,84,79,"Alloy.Gilt",gilt)
    p.b("Timber.Beam",(0,3,-17),(570,10,37),3)
    if not p.near:
        for x,y in corners(246,315):
            p.d("Alloy.Leaf",(x,y+362,33),31,36,Z,n=(16,9,5))
        if p.far:
            p.b("Alloy.Pitted",(0,472,-39),(442,18,22),5)
    p.b("Cloth.Duck",(0,362,7),(449,574,18),8)
    if p.hi:
        moulding(p,(0,362,18),439,579,23,26,"Timber.Ebony",gilt)
        p.b("Timber.Plank",(0,362,-32),(435,556,17),4)
        p.bolts(0,362,-40.5,392,516,6,axis=BACK)
        for s in SIGNS:
            p.d("Alloy.Pitted",(s*225,473,-33),15,9,Z,n=(20,8,4))
        p.curve(IRON,[(-225,473,-37),(0,395,-51),(23,435,-49),(225,473,-37)],2.82,
                n=(8,5,3),k=(26,11,5))
        p.b("Alloy.Patina",(0,42,25),(131,39,14),5)
        p.text((0,42,32),"XVIII",17)
    if p.near:
        for x,y in corners(246,315):
            p.s("Alloy.Foxed",(x,y+362,29),(28,28,16),n=18,m=9)
            for j in range(8):
                u,v=radial(j,8,19)
                with p.group((x+u,y+362+v,43),Z,-j*45):
                    p.s(gilt,(x+u,y+362+v,43),(6,16,6),n=9,m=5)
            p.s(gilt,(x,y+362,45),(9.6,9.6,7),n=14,m=7)
        for s in SIGNS:
            for j in range(14):
                y=98+40*j
                p.s(gilt,(s*271,y,28),(6,13,7),n=9,m=5)

def p_7a6bb545(p):  # Twelve turned oak spokes mortised into the felloe. Iron tyre and square linchpin.
    p.hero=(25,47)
    p.focus((40,146,0),629,24,52)
    wood="Timber.Beam"
    p.l(wood,O,[(91,0),(103,9),(96,73),(123,95),(120,162),(92,184),(74,244)]
        if p.hi else [(96,-3),(115,134),(79,256)],n=(52,20,8))
    p.r("Alloy.Hot",(0,122,0),610,590,83,n=(96,40,12),bevel=5)
    p.r("Timber.Plank",(0,122,0),592,517,77,n=(92,32,12),bevel=7)
    n=p.q(12,12,8)
    for j in range(n):
        x,z=radial(j,n,1)
        c=(x*88,121,z*88)
        profile=[(27,0),(32,24),(35,45),(31,61),(23,105),(21,281),(28,392),
                 (31,425),(28,451)] if p.near else [(30,0),(21,220),(31,451)] if p.mid else [(29,0),(24,451)]
        p.l(wood,c,profile,(x,0,z),n=(11,6,4),bands={2:"Timber.Salt"})
        if p.near:
            p.d("Alloy.Pitted",(x*552,162,z*552),15.5,10,n=9)
            tarnish(p,(x*552,160.5,z*552),19,Y,fill="Oxide.Wash",steps=5)
            with p.group(axis=Y,angle=360*(j+.53)/n):
                p.slab(DARK,(0,160.5,555),(3,2,56),.7,steps=0)
    if p.hi:
        for y,r in ((18,101),(81,112),(178,101),(220,85)):
            p.d("Alloy.Pitted",(0,y,0),r+3,17,n=(31,16,6))
        p.r("Alloy.Tin",(0,245,0),60,35,20,n=(40,16,6))
        p.d("Alloy.Blackened",(0,245,0),38,9,n=(32,14,6))
        p.b(IRON,(0,255,0),(38,9,66),4)
        p.d("Alloy.Pitted",(0,0,0),66,8,n=(30,12,6))


def p_7b06f74c(p):  # Clinker-built double-ended lake boat on a flat keel, oars shipped
    p.hero=(28,38)
    p.focus((183,261,140),1324,27,44)
    n=p.q(58,27,14)
    def section(l,b,h):
        return [(l*cos(a),h+114*cos(a)**4,b*sin(a)*(.96-.15*cos(a)))
                for a in (TAU*i/n for i in range(n))]
    levels=[(1350,139,30),(1650,348,81),(1830,470,176),(1940,553,279),(2020,608,415),
            (2026,614,461),(1993,581,463),(1930,523,311),(1803,446,203),(1571,297,114),
            (1301,114,69)]
    # End sheer rises progressively toward the stem. Cap the narrow keel flat.
    rings=[section(l,b,h) for l,b,h in levels]
    for i in (0,-1):rings[i]=[(x,levels[i][2],z) for x,y,z in rings[i]]
    p.loft("Timber.Plank",rings,bands={1:"Paint.Green",2:"Paint.Green",3:"Timber.Salt",
           4:"Paint.Carmine",5:"Timber.Beam",6:"Timber.Beam",7:"Timber.Salt"},crease=43)
    p.slab("Timber.Beam",(0,20,0),(2720,40,115),39)
    for x in (-975,0,975):
        span=(956 if x==0 else 889 if x<0 else 769)
        p.slab("Timber.Plank",(x,326,0),(238,42,span if p.hi else span+89),20)
        if p.hi:
            for s in SIGNS:
                p.beam("Timber.Beam",(x,81,144*s),(x,314,span*.386*s),47,55)
    if p.hi:
        for l,b,h in ((1848,473,180),(1947,558,284),(2025,607,455)):
            p.wire("Timber.Beam",section(l,b,h),15,n=(7,4,3),closed=True)
        for j in SIGNS:
            p.d("Timber.Salt",(112,371,174*j),23,2084,X,n=(20,9,4))
            p.d("Hide.Lining",(1031,371,174*j),29,218,X,n=(16,8,4))
            p.hull("Timber.Beam",[(-1541,163,19,7,j*174,365),(-1524,185,23,8,j*174,365),
                  (-1204,136,39,16,j*174,368),(-895,42,42,17,j*174,371)],axis=X)
        if p.near:
            for x in (-971,0,971):
                for s in SIGNS:
                    p.screw((x,347,345*s),18,Y,"Alloy.Pitted")
                chafe(p,(x,347,30),(318,73),angle=90)
            for r,mat in ((420,"Timber.Beam"),(780,"Timber.Plank")):
                for s in SIGNS:
                    p.slab(mat,(s*r,154,0),(83,36,667),16)
            p.b("Alloy.Pitted",(1988,481,0),(73,91,62),13)
            p.t("Alloy.Tin",(2030,509,0),43,12,Z,n=27,m=7)

def p_9525e6ab(p):  # A working maquette. Each proscenium reveals a smaller stage and its own wings.
    p.hero=(26,26)
    p.focus((-67,132,15),253,-18,22)
    p.slab("Timber.Beam",(0,11,0),(511,22,401),11)
    p.slab("Timber.Plank",(0,26,0),(499,12,391),7)
    p.b(DARK,(0,166,-186),(484,293,15),6)
    for i in range(3):
        a=.65**i
        z=113-112*i
        bottom=31+i*19
        w,h=449*a,298*a
        mat=("Timber.Red","Timber.Plank","Timber.Salt")[i]
        p.slab(mat,(0,bottom+9,z-18),(w+16,22,123 if i else 156),6)
        p.b(mat,(0,bottom+h,z),(w,37*a,35*a),5)
        for s in SIGNS:
            p.b(mat,(s*w*.462,bottom+h*.5,z),(w*.081,h,32*a),6)
            if p.hi:
                p.b("Timber.Ebony",(s*w*.46,bottom+21,z),(w*.131,48*a,51*a),5)
                p.b("Timber.Ebony",(s*w*.46,bottom+h-25*a,z),(w*.129,22*a,45*a),3)
                p.skin("Cloth.Plum",lambda u,v:(s*(w*.413-u*w*.107*(1-.37*sin(pi*v))),
                        bottom+h*(.06+.87*v),z-18*a+a*6*cos(TAU*2*u)),(7,4,3),(19,10,3),
                        .86*a,edge="Cloth.Wool")
        if i:
            p.slab("Timber.Beam",(0,bottom*.5+13,z-13),(w-17,bottom-17,99),6)
        if p.hi:
            p.b("Alloy.Leaf",(0,bottom+h+2,z+17*a),(w*.81,5*a,5*a),2)
            p.text((0,bottom+h-9*a,z+17.55*a),str(i+1),11*a)
    if p.near:
        for i in range(11):
            p.slab(DARK,(-200+i*40,32,173),(1.1,.7,27),0)
        for x in (-202,202):
            p.b("Timber.Beam",(x,170,-194),(17,273,16),3)
            p.beam("Timber.Beam",(x,32,80),(x,218,-183),14,11)
            p.screw((x,299,-202),5,BACK)
        p.bolts(0,0,0,443,371,5,axis=(0,-1,0))
        p.text((0,14,200.48),"STAGE 03",16)

def p_78dd8f93(p):  # A carbon microphone suspended in a ring above a telescoping stand
    p.focus((0,318,20),187,27,20)
    p.d("Alloy.Blackened",(0,11,0),96,22,n=(55,24,8))
    p.l("Alloy.Pitted",O,[(91,14),(86,25),(65,30),(35,35),(25,54)] if p.hi
          else [(89,18),(23,54)],n=(51,20,7))
    p.d("Alloy.Tin",(0,138,0),12,183,n=(35,12,6))
    p.d("Alloy.Pitted",(0,210,0),19,36,n=(30,12,6))
    p.r("Alloy.Tin",(0,312,0),99,89,22,Z,n=(62,34,10))
    p.d("Resin.Moulded",(0,312,0),62,49,Z,n=(55,24,8))
    for i in range(8 if p.hi else 4):
        x,y=radial(i,8 if p.hi else 4,1)
        if p.near:
            pts=[]
            for j in range(43):
                a=TAU*j/7
                r=60+.75*j
                pts.append((x*r+y*3.8*cos(a),312+y*r-x*3.8*cos(a),3.8*sin(a)))
            p.wire("Alloy.OldNickel",pts,1.06,n=5,crease=102)
        else:
            p.rod("Alloy.OldNickel",(x*58,312+y*58,0),(x*94,312+y*94,0),3.23,n=(8,6,4))
    if p.hi:
        p.d(FELT,(0,312,24),55,4,Z,n=(40,18,6))
        p.r("Alloy.OldNickel",(0,312,26),56,45,6,Z,n=(40,18,6),bevel=0)
        for j in range(-5,6):
            w=2*sqrt(46**2-(j*8)**2)
            p.b("Alloy.Tin",(0,312+j*8,26.8),(w,4.8,4),2,steps=(1,0,0))
        p.b("Alloy.Blackened",(0,312,28.7),(16,96,4),4)
        p.d("Alloy.Tin",(0,312,-24),46,8,Z,n=(32,14,6))
        p.d("Resin.Polish",(0,312,-29),28,7,Z,n=(24,12,6))
        p.text((0,312,30.72),"MIC",6.5)
        p.text((0,312,-32.6),"A1",11,BACK)
        if p.near:
            for y in (67,77,192,228):p.t("Alloy.Blackened",(0,y,0),12.13,2,n=23,m=6)
            p.d("Alloy.Tin",(16,211,0),9,22,X,n=16)
            for x,z in corners(48,48):p.screw((x,0,z),5,(0,-1,0))
            tarnish(p,(0,0,0),55,(0,-1,0),steps=11,scale=.43)

def p_a623b910(p):  # Raked stage cabinet with an angled cornice, sloping door planks and iron hinges
    p.hero=(23,14)
    p.focus((162,926,239),790,-24,28)
    wood="Timber.Beam"
    p.slab(DARK,(0,62,0),(910,124,527),35)
    p.slab("Alloy.Hot",(0,124,0),(862,44,493),22)
    p.hull(wood,[(103,820,453,17),(489,727,449,21,54,0),
           (1712,839,482,26,-91,0),(2011,692,452,19,-161,0)])
    p.b(DARK,(-152,1993,0),(884,156,516),14,roll=-9)
    p.b("Timber.Plank",(-153,2062,0),(950,76,545),22,roll=-9)
    for s in SIGNS:
        p.beam(DARK,(s*342,120,214),(s*396-120,1920,221),66,89)
    for i in range(5):
        x=(i-2)*126
        plank=p.hull("Timber.Salt" if i==1 else "Timber.Plank",
               [(188,122,44,6,x+16,229),(519,120,41,6,x+56,231),
                (1399,120,45,6,x-54,238),(1910-x*.154,122,42,6,x-128,229)],
               steps=(3,0,0))
        for f in plank.faces:
            if all(plank.vertices[q][2]>238 for q in f.ids):
                f.uv=tuple((plank.vertices[q][1]/1800,(plank.vertices[q][0]+i*60)/573) for q in f.ids)
    if p.far:
        p.d("Alloy.Foxed",(217,989,272),59,114,Z,n=6)
    if p.hi:
        for x,y,a in ((20,295,4),(-104,1770,-8)):
            p.b(DARK,(x,y,258),(723,93,38),13,roll=a)
            for s in SIGNS:p.screw((x+s*263,y+sin(radians(a))*s*263,277),16,Z,IRON)
        p.b("Alloy.Pitted",(216,992,265),(125,301,35),24,roll=7)
        p.d("Alloy.Foxed",(216,1033,297),48,45,Z,n=(29,14,6))
        p.t("Alloy.Pitted",(216,969,321),73,12,Z,n=(44,19,8),m=(9,5,4))
        p.d(DARK,(217,886,282),22,9,Z,n=(20,9,4))
        p.beam(DARK,(-312,391,-216),(227,1664,-234),64,57)
        if p.near:
            for x,y in ((-255,648),(-362,1490)):
                hinge(p,(x,y,261),212,172,"Alloy.Hot")
            for i in range(5):
                chafe(p,(52+(i-2)*126,456,251.5),(79,14),Z,angle=85)
            for s in SIGNS:
                p.screw((s*41+216,1114,282.5),14,Z)
                p.screw((s*41+216,876,282.5),14,Z)
            for x,z in corners(359,187):
                p.screw((x,0,z),21,(0,-1,0))

def p_5cd66b6e(p):  # Locomotive spark arrestor, crimped wrought sections, rivet strips and soot
    p.hero=(35,28)
    p.focus((110,1041,276),774,27,36)
    cast="Alloy.Blackened"
    p.r("Alloy.Hot",(0,51,0),346,175,102,n=(67,26,8))
    if p.hi:
        hood=[(241,71),(244,138),(214,175),(204,525),(224,579),(416,908),(417,938),
              (361,977),(287,1097),(296,1132),(298,1188),(281,1201),
              (254,1198),(248,1104),(374,921),(181,581),(160,159),(178,71)]
    else:
        hood=[(248,81),(202,558),(436,917),(297,1113),(277,1198),(248,1198),
              (375,910),(172,551),(174,81)]
    pipe=p.l(cast,O,hood,n=(69,28,8),loop=True,bands={i:"Resin.Moulded" for i in range(12,17)})
    if p.hi:
        for y,r in ((165,223),(537,214),(929,417),(1161,296)):
            p.t("Alloy.Hot",(0,y,0),r,17,n=(54,23,6),m=(8,4,3))
        for j in range(8):
            x,z=radial(j,8,302)
            p.d("Alloy.Pitted",(x,104,z),25,30,n=6)
            tarnish(p,(x,102,z),28,Y,steps=5)
        if p.near:
            fret(pipe,"Alloy.Hot",.6,check=lambda x,y,z:531<y<595 or y>1131)
            for j in range(18):
                x,z=radial(j,18,418)
                p.d("Alloy.Pitted",(x,927,z),12,42,(x/418,0,z/418),n=9,bevel=0)
            for i in range(-4,5):
                l=sqrt(254**2-(i*52)**2)
                p.rod("Alloy.Hot",(-l,1167,i*52),(l,1167,i*52),7,n=7,bevel=0)
                p.rod("Alloy.Hot",(i*52,1160,-l),(i*52,1160,l),7,n=7,bevel=0)

def p_0a73cf7d(p):  # Dinner plate with an overcooked lace-up shoe, collapsed heel and a fork
    p.hero=(32,33)
    p.focus((-23,86,23),187,-25,36)
    p.l("China.Bone",O,[(99,0),(102,5),(125,7),(164,29),(165,33),(161,35),(154,32),
        (128,19),(109,13),(85,12)] if p.hi else [(95,0),(126,8),(164,31),(157,35),(93,12)],
        n=(68,28,12),bands={4:"China.Cobalt"})
    def last(a,height,r,x,w,warp=0):
        k=sin(a)
        return (x+r*cos(a)+warp*2*sin(a*3),height+warp*(sin(a*3+1.3)*3-5*cos(a)),
                -14+w*k*(1.09-.29*cos(a)+.07*sin(5*a))+.08*height+warp*2.33*sin(3*a))
    rings=[]
    n=p.q(44,21,10)
    for h,r,x,w,d in [(13,92,-11,37,0),(21,117,-9,46,0),(28,128,-9,48,0),
            (42,122,-8,48,.2),(58,106,3,44,.2),(69,72,35,41,.5),(91,50,54,39,.65),
            (108,57,54,35,1),(107,51,54,31,1),(91,43,54,32,.65),(74,30,51,24,.25)]:
        rings.append([last(i*TAU/n,h,r,x,w,d) for i in range(n)])
    upper=p.loft("Hide.Charred",rings,bands={0:BOOT,1:LEATHER,2:"Hide.Lining",7:HIDE,8:LEATHER,
                                        9:"Hide.Lining"})
    if p.hi:
        p.wire(LEATHER,rings[2],2.8,n=(7,4,3),closed=True)
        p.wire("Hide.Lining",rings[7],3.23,n=(7,4,3),closed=True)
        p.curve(LEATHER,[(102,87,-10),(137,105,-12),(124,139,-7),(89,101,-12)],
                3.1,n=(7,4,3),k=(18,9,4))
        from parts import surface_y
        for j in range(4):
            for s in SIGNS:
                x=-59+13*j
                z=s*22-11
                y=surface_y(upper,x,z)
                if p.near:
                    p.d("Alloy.OldNickel",(x,y,z),4.25,3.12,n=11)
                    p.d("Hide.Lining",(x,y+1.5,z),2.8,2,n=9)
                if j<3:
                    pts=[]
                    for i in range(7):
                        v=i/6
                        xx=x+13*v
                        zz=s*22*(1-2*v)-11
                        pts.append((xx,surface_y(upper,xx,zz)+1.4+(1.42+s)*sin(pi*v),zz))
                    p.wire("Hide.Pullup",pts,1.91,n=(7,4,3))
        p.curve("Hide.Lining",[(10,82,14),(-13,93,60),(78,31,102),(-14,21,75)],
                2.3,n=(9,5,3),k=(23,10,5))
        p.beam("Alloy.Tin",(-42,19,76),(123,36,72),9,14)
        p.slab("Alloy.Tin",(-39,20,76),(31,5,28),8)
        for j in range(4):
            p.rod("Alloy.OldNickel",(-49,20,66+6.5*j),(-91,23,64+7.8*j),1.76,n=(8,4,3))
        if p.near:
            for j in range(35):
                a=j*TAU/35
                p.wire("Wax.Thread",[last(a,28,128,-9,48),last(a+.107,28,128,-9,48)],
                       3.04,n=4)
            pts=[(-36+21*cos(a*.18),25+a*.2,76+17*sin(a*.18)) for a in range(84)]
            p.wire("Hide.Tobacco",pts,1.84,n=6)
            p.t("China.Cobalt",(0,31,0),151,1.48,n=59,m=6)
    else:
        p.b(LEATHER,(109,101,-11),(16,33,12),0)

def p_8e5016a8(p):  # Cast drain cover, paired lifting slots, lattice and cast city name
    p.hero=(24,50)
    p.focus((8,59,68),331,17,53)
    metal="Alloy.Pitted"
    p.r("Alloy.Hot",(0,23,0),348,295,46,n=(83,34,10))
    p.r("Alloy.Blackened",(0,30,0),299,261,42,n=(78,32,10))
    for i in range(-4,5):
        x=i*55
        w=2*sqrt(277**2-x*x)
        p.slab(metal,(x,31,0),(29 if abs(i)<4 else 41,39,w),8,steps=(3,0,0))
    if p.hi:
        for i in range(-3,4):
            z=63*i
            w=2*sqrt(266**2-z*z)
            p.slab("Alloy.Blackened",(0,23,z),(w,21,19),7,steps=(2,0,0))
        p.slab("Alloy.Hot",(0,46,0),(408,17,104),33)
        p.text((0,54.5,0),"WIEN",52,Y,roll=180)
        p.t(metal,(0,46,0),317,6.5,n=(74,28,8),m=(7,4,3))
        for i in range(8):
            x,z=radial(i,8,319)
            p.d("Alloy.Tin",(x,49,z),13.7,11,n=(10,6,4))
            p.screw((x,54.5,z),8.6,Y,BLACK)
            tarnish(p,(x,46,z),21,Y,steps=4)
        if p.near:
            for j in range(32):
                x,z=radial(j+.5,32,278)
                p.slab("Alloy.Tin" if j in (3,6,7,8) else metal,(x,51,z),(17,7,27),
                       5,roll=j*11.25+21,steps=1)
            for i in (-1,1):
                chafe(p,(i*162,54.5,0),(52,28),Y,"Alloy.Tin",angle=i*21)
                p.screw((i*183,54.5,0),9,Y)
    else:
        p.slab(metal,(0,48,0),(397,16,103),10)
