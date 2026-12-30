"""Conflict and wilderness. Cold rolled shells, field gear and domestic traces."""
from tailoring import *


def p_854980e4(p):  # Hinged electronic collar, recessed inspection light and captive fasteners
    p.hero=(-28,27)
    p.focus((2,24,77),123,32,20)
    metal="Alloy.Tempered"
    with p.group(scale=(1.12,1,1)):
        p.l(metal,O,[(68,1),(72,0),(76,0),(77,1.5),(77,40.5),(75,43),(69,43),(68,41)]
           if p.hi else [(68,0),(77,0),(77,43),(68,43)],loop=True,
           n=(64,32,13),bands={2:"Alloy.File",4:"Alloy.Bare",6:"Oxide.Wash"})
        p.r("Rubber.Case",(0,22,0),70,63,38,n=(52,23,10))
        if p.hi:
            for h in (7,35):
                p.r("Alloy.Blackened",(0,h,0),77.8,76,2.7,n=(52,17,6))
            for s in SIGNS:
                p.b("Alloy.Zinc",(s*76,21,0),(22,39,6),4,axis=X)
                p.b("Alloy.Pitted",(s*79,21,0),(14,33,4),2,axis=X)
                if p.near:
                    for h in (9,33):
                        p.screw((s*81,h,0),3.4,(s,0,0),"Alloy.Blackened")
        else:
            for s in SIGNS:p.b("Alloy.Zinc",(s*78,21,0),(25,39,9),4,axis=X)
    p.b("Alloy.Pitted",(0,22,-76),(42,41,13),4)
    p.d("Alloy.Foxed",(0,22,-83),8.1,43,n=(24,12,6))
    p.b("Rubber.Soot",(0,22,74),(78,43,23),7)
    p.b("Paint.Slate",(0,22,84),(74,42,19),6,1.8,steps=(6,3,1))
    p.b("Alloy.Blackened",(-8,22,93),(42,22,6),4)
    p.d("Light.NeonRose",(19,23,94),5,6,Z,n=(20,9,5))
    if p.hi:
        p.r(metal,(19,23,95),7,4.5,4.2,Z,n=(22,10,6))
        grille(p,(-16,22,96),17,15,5,"Alloy.Pitted",vertical=True)
        p.b("Alloy.Tin",(3,22,96),(13,16,1),1.4)
        p.d("Metal.BlackOxide",(3,22,96.8),5.5,1.5,Z,n=6)
        p.bolts(0,22,93.5,60,29,2.2,"Alloy.File")
        if p.near:
            p.d("Alloy.Hot",(0,21,-83),8.66,8,n=21)
            rubs(p,(-9,38,93.5),(36,4),"Alloy.Bare",Z,-3,6)
            p.b("Paint.Oxide",(3,22,97.5),(2,8,1.21),.75,roll=-18)
            for i in (-2,-1,1,2):
                with p.group(scale=(1.12,1,1)),p.group(O,Y,38*i):
                    p.d("Alloy.Blackened",(0,21,76),3.6,5,Z,n=15)
                    p.screw((0,21,78.5),2.5,Z,"Alloy.Tin")


def p_b30d3b9f(p):  # Salvaged four-blade anti-torque hub, torn spar and abraded leading edges
    p.hero=(14,46)
    p.focus((397,225,67),1132,-32,38)
    p.l("Alloy.Blackened",O,[(184,0),(201,19),(192,63),(129,85),(143,148),(158,178),(134,213)]
         if p.hi else [(192,0),(159,202)],n=(44,19,8))
    p.d("Alloy.Pitted",(0,209,0),203,94,n=(38,18,8))
    p.d("Steel.Cast",(0,259,0),114,109,n=(32,15,7))
    p.r("Alloy.File",(0,323,0),83,54,32,n=(32,13,6))
    for j,angle in enumerate((-11,79,169,259)):
        with p.group(O,Y,angle):
            y=191+47*(j%2)
            p.d("Alloy.Foxed",(217,y,0),59,192,X,n=(18,10,5))
            p.b("Steel.Worn",(330,y,0),(152,85,164),24)
            end=(656,1473,1112,1445)[j]
            rows=[]
            stations=[(352,72,25,0),(413,129,29,0),(475,154,32,7),
                      (end-108,146,23,22),(end-67,145,22,26),(end,139,18,26)]
            if p.far:stations=stations[::2]+[stations[-1]]
            for x,w,h,z in stations:
                t=(x-352)/1120
                verts=[]
                profile=[(-1,0),(-.94,-.47),(-.64,-.96),(-.28,-1),(.65,-.45),(1,-.1),
                         (1,.16),(.65,.49),(-.32,1),(-.75,.88),(-.96,.4)]
                if not p.near:profile=[(-1,0),(-.44,-1),(1,-.16),(1,.1),(-.36,1)] if p.hi else [(-1,0),(-.3,-1),(1,0),(-.4,1)]
                for k,(u,v) in enumerate(profile):
                    bent=t*t*84 if j==2 else -21*t
                    tear=(21*cos(k*4.7+j)-18+18*sin(k*9)) if j%2==0 and x==end else 0
                    verts.append((x+tear,y+bent+h*v+u*(29-22*t),z+w*u))
                rows.append(verts)
            foil=star_caps(p.loft("Paint.Coal",rows,crease=45))
            n=len(profile)
            for k,face in enumerate(foil.faces[:(len(rows)-1)*n]):
                if k%n in (0,n-1):face.mat="Alloy.Hot"
                if k//n==len(rows)-2 and j%2:face.mat="Paint.Ochre"
            if not j%2:
                for face in foil.faces[-n:]:face.mat="Alloy.File"
            if p.hi:
                p.d("Alloy.Zinc",(324,y,0),36,107,n=(19,8,4))
                p.d("Alloy.Blackened",(324,y+57,0),29,24,n=6)
                p.d("Alloy.Tempered",(178,y,0),72,49,X,n=(21,9,4))
                p.rod("Alloy.Pipe",(87,271,-51),(284,y+4,-78),13,n=(13,6,4))
                if p.near:
                    for s in SIGNS:
                        p.d("Alloy.Tin",(369,y+43,48*s),13,16,n=6)
                    p.d("Alloy.Pitted",(147,257,0),25,24,n=6)
                    tarnish(p,(147,256,0),33,Y,"Oxide.Crust",steps=5)
                    if j==0:
                        for a in range(5):
                            p.rod("Alloy.Leaf",(533,193,18*a),(671+13*a,167+14*a,55+19*a),5,n=8)
    if p.near:
        p.t("Oxide.Wash",(0,302,0),107,9,n=31,m=6)
        p.d("Alloy.Tempered",(0,14,0),213,21,n=37)

def p_b8eb293d(p):  # Sand-stiffened water bladder, webbing harness and bite valve on a draped hose
    p.hero=(-29,21)
    p.focus((4,228,22),235,22,24)
    mat="Cloth.Sacking"
    seam="Hide.RawSeam"
    p.slab("Hide.Porter",(0,10,0),(178,20,94),31)
    stations=[(9,0,0,76,39),(31,4,0,99,52),(89,7,-4,109,59),
              (131,1,1,96,55),(169,-9,1,102,48),(236,-4,0,89,41),
              (261,4,0,78,29),(278,5,-4,81,21)]
    col=p.q(40,20,8)
    bag=garment(p,mat,stations if p.hi else stations[::2]+[stations[-1]],(40,20,8),fold=.084)
    mottled(bag,lambda x,y,z:max(.0,(115-y-.13*x)/126),(.29,.21,.19))
    p.b("Hide.Tobacco",(5,276,-3),(174,33,47),11)
    p.d("Alloy.Pitted",(-23,236,34),39,35,Z,n=(30,14,6))
    p.d("Rubber.Case",(-23,236,54),32,18,Z,n=(30,14,6))
    p.d("Rubber.Soot",(59,79,45),18,19,Z,n=(18,9,5))
    path=[(59,79,48),(83,61,137),(172,57,73),(169,175,23),
          (166,290,-17),(134,339,26),(84,324,49),
          (21,305,78),(60,240,88),(63,195,77)]
    p.curve("Rubber.Charcoal",path,8.7,k=(26,12,5),n=(13,6,4))
    p.rod("Alloy.Blackened",(63,203,79),(65,173,72),13,n=(17,8,5))
    p.rod("Rubber.Fretted",(65,177,73),(70,149,65),10,n=(19,9,4))
    if p.hi:
        p.d("Alloy.Blackened",(-23,236,63),25,6,Z,n=(23,9,5))
        p.b("Alloy.File",(-23,236,67),(43,9,8),3,roll=31)
        p.r("Alloy.Zinc",(59,79,54),16,8,9,Z,n=(20,9,6))
        for m in (1,3):
            pts=bag.vertices[m*col//4:-2:col]
            p.wire(seam,pts,3.7,n=(8,5,4))
            if p.near:
                for j in range(1,len(pts)-1):
                    p.rod("Wax.Thread",add(pts[j],(0,0,3.6)),add(mix(pts[j],pts[j+1],.68),(0,0,3.6)),1,n=5,bevel=0)
        for s in SIGNS:
            p.b("Cloth.Strap",(5+s*57,275,0),(28,39,55),4)
            p.b("Alloy.Foxed",(5+s*57,278,28),(21,24,8),3)
            p.screw((5+s*57,278,32),5.6,Z,"Alloy.Tin")
        if p.near:
            flutes(p,(-23,236,55),32,14,18,Z,"Rubber.Backing",.076)
            with surface_print(p,bag,0):
                bent_stamp(p,(-31,127,.26),"2L",32,"Pigment.Print",Z,0,.14)
                for j in range(5):
                    p.b("Pigment.Dry",(-37,106-j*12,.03),(23 if j%2==0 else 12,1.6,1),.5)
            p.curve("Hide.Pullup",[(-53,282,-11),(-56,341,-38),(62,332,-35),(61,283,-6)],
                    8,n=9,k=18)

def p_f06a8507(p):  # Cork lifebuoy in sewn canvas with a slack, salt-stiffened grabbing line
    p.hero=(-22,44)
    p.focus((12,96,289),457,22,34)
    ivory="Cloth.Straw"
    red="Paint.Carmine"
    n,m=p.q(80,44,16),p.q(22,12,8)
    def buoy(a,b):
        r=284+89*cos(b)+4*sin(5*a)+1.3*cos(b*3+11*a)
        y=73+75*sin(b)+1.8*cos(4*a-2*b)
        return r*sin(a),max(9,y),r*cos(a)
    rings=[[buoy(TAU*i/n,TAU*(j+(.5 if p.far else 0))/m) for i in range(n)] for j in range(m)]
    core=closed_loft(p,ivory,rings,crease=63,weighted=False)
    for i,f in enumerate(core.faces):
        if (i%n+n//16)*8//n%2:f.mat=red
    mottled(core,lambda x,y,z:max(0,.55-.006*y+.21*sin(x*.021+z*.003)),(.39,.28,.23))
    def grab(a):
        r=394+21*sin(4*a)**2+4.2*sin(5*a)
        return (r*sin(a),69+18*sin(3*a)-29*sin(2*a)**2,r*cos(a))
    n2=p.q(86,44,12)
    p.wire("Cloth.Jute",[grab(TAU*i/n2) for i in range(n2)],12.1,n=(10,6,3),closed=True)
    for i in range(4):
        with p.group(O,Y,i*90):
            p.b("Hide.Raw",(0,70,371),(57,57,69),9)
            if p.hi:
                p.b("Cloth.Khaki",(0,73,384),(49,52,56),6)
                p.d("Alloy.Patina",(0,76,412),9,8,Z,n=(13,7,4))
                pts=[buoy(i*pi/2,TAU*j/m) for j in range(m)]
                pts=[rotate(t,Y,-i*pi/2) for t in pts]
                band=p.wire("Cloth.Binding",pts,4.4,n=(7,4,3),closed=True)
                band.transform(lambda x,y,z:(x,max(9.35,y),z))
    if p.near:
        for a in range(2):
            pts=[buoy(TAU*i/n,pi*a) for i in range(n)]
            p.wire("Hide.RawSeam",pts,3.1,n=6,closed=True)
        with top_print(p,core):
            bent_stamp(p,(-10,.29,289),"DOVER",36,"Pigment.Print",Y,180,.126)

def p_1601a326(p):  # Field tripod with three telescoping legs, locking collars and a pan head
    p.hero=(27,14)
    p.focus((37,1177,68),482,-33,19)
    grey="Alloy.Blackened"
    polished="Alloy.Tin"
    p.d("Alloy.Pipe",(0,790,0),21,623,n=(23,11,5))
    p.d(grey,(0,1008,0),71,91,n=(31,12,6))
    p.d("Rubber.Case",(0,1126,0),62,72,n=(31,12,6))
    p.b(grey,(0,1186,0),(145,86,117),19)
    p.slab("Alloy.Hot",(0,1232,4),(174,31,144),14)
    p.rod("Alloy.Pitted",(49,1197,-9),(456,923,-101),11,n=(18,8,4))
    p.rod("Rubber.Fretted",(339,1002,-76),(495,897,-111),24,n=(22,10,4))
    for angle in (48,168,288):
        with p.group(O,Y,angle):
            p.l("Rubber.Backing",(0,0,441),[(34,0),(37,8),(29,38),(23,44)] if p.hi else
                [(35,0),(27,37)],n=(18,9,5))
            start=(0,29,441)
            end=(0,1000,69)
            for j,(t0,t1,r,f) in enumerate(((0,.42,15,polished),(.39,.72,21,grey),(.69,1,25,"Paint.Slate"))):
                p.rod(f,mix(start,end,t0),mix(start,end,t1),r,n=(18,9,5))
                if p.hi and j:
                    pt=mix(start,end,t0)
                    p.d("Alloy.Tempered",pt,r+9,38,unit(sub(end,start)),n=(17,8,4))
                    p.b("Resin.Smoke",add(pt,(27,13,0)),(25,71,32),9,roll=9)
                    if p.near:
                        p.d("Alloy.Zinc",add(pt,(40,5,0)),9,10,X,n=11)
            p.d("Alloy.Blackened",end,41,82,X,n=(21,10,5))
            if p.hi:
                p.rod("Alloy.Pitted",(0,586,16),mix(start,end,.51),9,n=(12,6,4))
                p.d("Alloy.Bare",end,17,97,X,n=(13,6,4))
                p.d("Cloth.Strap",mix(start,end,.83),29,139,unit(sub(end,start)),n=(17,8,4))
                if p.near:
                    p.d("Alloy.Tin",mix(start,end,.51),14,72,X,n=12)
                    p.t("Earth.Pumice",(0,13,441),32.5,6.8,n=20,m=7)
    if p.hi:
        p.d("Rubber.Fretted",(75,1188,6),34,41,X,n=(26,11,4))
        p.d("Alloy.Hot",(0,582,0),42,43,n=(23,9,4))
        p.slab("Rubber.Pebble",(0,1252,1),(135,13,107),8)
        p.b("Paint.Carmine",(-74,1227,40),(25,27,53),7)
        p.d("Alloy.File",(0,1260,0),8,21,n=(12,7,4))
        if p.near:
            p.d("Alloy.Zinc",(0,1156,0),69,12,n=28)
            p.bolts(0,1184,58.5,95,48,8)
            p.b("Alloy.File",(-6,1179,59),(56,28,3),4)
            rubs(p,(-8,1181,60.5),(42,9),"Alloy.Blackened",Z,8,6)
            flutes(p,(73,1188,6),34,33,16,X,GRIP,.083)

def p_e4ad94fb(p):  # Half-drunk milk in a pressed tumbler with a thick foot and rings of foam
    p.hero=(21,28)
    p.focus((4,83,19),83,-27,31)
    crystal="Crystal.Pressed"
    milk="Organic.Milk"
    p.d("Timber.Drift",(0,3.5,0),48,7,n=(62,29,11))
    p.l(crystal,(0,7,0),[(24,0),(29.5,.2),(31,3),(31,8),(32,9),(35,101),
      (35.4,105),(35.2,106.5),(34.5,107),(33.5,106.5),(33,105),(33,102),
      (29.8,12.4),(27,9),(22,8.3)] if p.hi else [(30,0),(35,106),(32,106),(29,9)],
      n=(80,37,11),crease=69)
    p.l(milk,(0,7,0),[(26,8),(29.9,12.1),(32,73),(32.1,75.2),(31.5,75.8),(30,74.5),(27,74.3)]
         if p.hi else [(30,8),(32,75)],n=(66,29,10),crease=68)
    if p.hi:
        p.t("Timber.Incision",(0,6.3,0),43,1.1,n=(53,23,7),m=(7,4,3))
        p.t("Residue.Dust",(0,6.8,0),32,.62,n=(47,19,7),m=(6,4,3))
        if p.near:
            for i in range(21):
                a=(.3+i/19)*pi*.65+(.6 if i>15 else 0)
                r=p.rng.uniform(.32,1.34)
                x,z=radial(a,TAU,29.7-r*.97)
                p.s("China.Bone",(x,81.42,z),(r,.58*r,r),n=8,m=4)
            for i in range(11):
                x,z=radial(i,11,31.6)
                p.rod(crystal,(x*.976,16,z*.976),(1.06*x,61,1.06*z),1.48,n=9)
            rubs(p,(0,0,17),(36,11),"Timber.Husk",(0,-1,0),-5,5)

def p_08f32b06(p):  # Stray dog bowl, kicked-in sidewall with exposed iron and scraps of a fish skeleton
    p.hero=(25,41)
    p.focus((-32,42,11),184,15,56)
    profile=[(119,0),(129,1),(134,4),(134,10),(118,12),(107,59),(105,63),
             (101,65),(95,63),(94,59),(90,24),(84,17),(76,13),(51,12)]
    def dent(k,i,a,r,h):
        d=4.1*sin(3*a+.5)+2.7*sin(9*a-.4)
        w=.115+.023*sin(4*a)
        fault=max(0,cos(a+.88))**38*(1+.19*sin(18*a))
        return r+min(1,h/33)*(d-17*fault),h+min(1,h/47)*(w*d-12*fault+1.4*cos(5*a+.24))
    shell=p.l("Enamel.Ivory",O,profile if p.hi else [profile[i] for i in [0,2,5,7,8,10,12]],
          n=(80,39,13),bands={1:"Steel.Rust",3:"Alloy.Blackened",6:"Alloy.Foxed",7:"Steel.Worn",
                 10:"Alloy.Pitted",11:"Alloy.Hot",12:"Metal.Stained"} if p.hi else {},shape=dent)
    shell.faces[-1].mat="Metal.Stained"
    star_caps(shell)
    mottled(shell,lambda x,y,z:.26+min(1,y/17)*.12*sin(atan2(x,z)*12)+.45*max(0,(29-y)/29),(.32,.18,.095))
    if p.hi:
        p.t("Rubber.Backing",(0,5,0),131,4.5,n=(53,26,7),m=(7,5,3))
        p.curve("Organic.Seed",[(-57,18,-12),(-17,17,19),(23,15,-16),(66,15,5)],
              (5.5,2.5),n=(10,6,4),k=(22,10,4))
        for s in SIGNS:
            p.cut("Skin.Russet",[(-50,-4*s+1),(-45,11*s),(-67,25*s),(-73,11*s)],5,16,axis=Y)
        for i in range(7):
            t=.12+i*.108
            x,y,z=bezier((-57,18,-12),(-17,17,19),(23,15,-16),(66,15,5),t)
            for s in SIGNS:
                p.curve("Organic.Seed",[(x,y,z),(x-3,y,s*17),(x+10,y-1,s*27),(x+13,14,s*(38-i*2.1))],
                        (2.4,.73),n=(7,4,3),k=(8,4,3))
        if p.near:
            p.s("Skin.Russet",(-56,19,-9),(21,10,16),n=17,m=8,warp=.07)
            p.s("Organic.Seed",(-63,27,-11),(4,3,5),n=11,m=6)
            p.s("Organic.Roast",(-63,29,-11),(2.1,1.5,2.1),n=11,m=6)
            for i in range(8):
                x,z=radial(i,8,66,.8)
                p.s("Organic.Crust",(x,13,z),(6+i*.51,4.3,3.81),n=9,m=5,warp=.05)
            with surface_print(p,shell,0):
                bent_stamp(p,(19,36,.1),"DOG",26,"Pigment.Cobalt",Z,0,.08)
            for f in shell.faces:
                x,y,z=shell.vertices[f.ids[0]]
                if 33<y<64 and z>0 and -96<x<-56 and p.rng.random()<.63:f.mat="Oxide.Crust"

def p_d9d3001a(p):  # Two torn halves of a chocolate-covered sponge pie on its peeled-back wrapper
    p.hero=(37,42)
    p.focus((-3,11,3),64,19,39)
    cocoa="Organic.Cocoa"
    crumb="Organic.Sponge"
    cream="Organic.Milk"
    def wrap(u,v):
        x=(u-.5)*124
        z=(v-.5)*86
        lift=(max(0,abs(x)-46)/16)**2*(7+3.8*sin(v*25+u*.21))+(max(0,abs(z)-35)/8)**2*(4.7+2.6*cos(29*u))
        return (x+.54*sin(v*31),1.20+lift,z)
    foil=p.skin("Paper.Ruby",wrap,(18,10,5),(22,11,6),.62,back="Alloy.Tin",edge="Film.Refuse")
    foil.transform(lambda x,y,z:(x,max(1.02,y),z))
    for s in SIGNS:
        with p.group(O,Y,11*s,shift=(s*9,0,0)):
            sections=[]
            rings=[(1.45,31),(1.9,34.5),(2.75,36),(4.1,36.6),(8.3,36.3),(9.7,35.57),
                   (10.9,35.62),(13.1,35.45),(14.7,36.6),(18.1,36.28),(20.8,35.58),
                   (22.6,33.51),(23.3,30),(23.6,26)] if p.hi else [(1.45,34),(11,36),(23.6,33)]
            n=p.q(39,21,7)
            b=p.q(23,11,4)
            for h,r in rings:
                pts=[]
                for i in range(n+1):
                    a=pi*i/n
                    rad=r+.46*cos(6*a+.013*h)+.22*sin(11*a-.27*h)
                    pts.append((s*rad*sin(a),h+.08*sin(13*a),rad*cos(a)))
                for i in range(1,b):
                    t=i/b
                    fade=min(1,max(0,(h-1.4)*.39),max(0,(23.5-h)*.52))
                    tear=.56*sin(36*t+h*.33)+1.31*sin(20*t+.36)+.58*cos(64*t)
                    pts.append((fade*tear+(.72*s if h>20 else 0),h+fade*.21*cos(t*42),r*(2*t-1)))
                sections.append(pts)
            cake=star_caps(p.loft(cocoa,sections,crease=51))
            for i,f in enumerate(cake.faces[:(len(sections)-1)*(b+n)]):
                k,j=divmod(i,b+n)
                if j>=n:
                    f.mat=cream if k in (5,6,7) else crumb if 1<k<11 else cocoa
            if p.near:
                for i in range(9):
                    z=-27+i*6.56
                    p.s(cream if i%4==2 else crumb,(.1,11 if i%4==2 else p.rng.choice([6,17]),z),
                        (1.95,1.32,1.8),n=9,m=4,warp=.041)
    if p.near:
        for i in range(9):
            x,z=p.rng.uniform(-6,6),p.rng.uniform(-28,33)
            p.s(cocoa if i%3==0 else crumb,(x,2.45,z),(1.5,1.1,1.2),n=8,m=4,warp=.062)

def p_6018c751(p):  # Tanker steering wheel, drilled spokes, leather whipping and a cracked enamel horn cap
    p.hero=(-26,48)
    p.focus((-29,66,44),348,14,42)
    steel="Steel.Worn"
    hide="Hide.Charred"
    p.l("Alloy.Blackened",O,[(43,0),(53,4),(48,33),(65,51),(64,62),(43,64)]
       if p.hi else [(49,0),(62,64)],n=(36,15,8))
    p.t(hide,(0,106,0),229,20,n=(96,48,20),m=(14,7,4))
    p.d("Alloy.Pitted",(0,70,0),70,26,n=(40,17,8))
    p.d("Enamel.Carbon",(0,85,0),42,18,n=(36,17,8))
    for i,angle in enumerate((8,84,276)):
        with p.group(O,Y,angle):
            def bar(u,v):
                return (u-.5)*(81-35*v+7*sin(2*pi*v)),63+44*v,45+184*v
            if p.near:
                pierced(p,steel,bar,20,9,[(2,6,4,8),(2,6,11,15)],13,"Alloy.File")
            else:
                p.skin(steel,bar,(7,6,3),(5,4,2),14)
            if p.hi:
                p.d("Alloy.Hot",(0,106,229),23,56,X,n=(17,8,5))
                p.d("Alloy.Foxed",(0,102,206),11,20,n=(13,6,4))
            if p.near:
                for s in SIGNS:
                    p.d("Alloy.Tin",(18*s,72,62),9,8,n=6)
    if p.hi:
        p.r("Alloy.Tempered",(0,83,0),49,41,11,n=(39,18,5))
        for i in range(6):
            x,z=radial(i,6,56,.47)
            p.d("Steel.Rust",(x,85,z),8,9,n=6)
        for j in (0,1):
            chord=[]
            n=p.q(14,8,4)
            for i in range(n):
                a=-1.22+j*1.77+.49*i/(n-1)
                chord.append((229*sin(a),106,229*cos(a)))
            p.wire("Hide.Pullup",chord,22.55,n=(12,7,3))
            if p.near:
                for i in range(8):
                    a=-1.168+j*1.77+.053*i
                    c=(229*sin(a),106,229*cos(a))
                    p.t("Hide.RawSeam",c,22.31,2.06,(cos(a),0,-sin(a)),n=14,m=5)
        if p.near:
            rubs(p,(-11,94,11),(50,15),"Metal.Stained",Y,34,7)
            p.d("Alloy.Hot",(0,.3,0),29,3,n=9)


def p_1eae6b1a(p):  # Reusable rubber half-mask with twin replaceable particulate filters
    p.hero=(24,26)
    p.focus((0,76,68),165,-32,24)
    rubber="Rubber.Charcoal"
    body="Resin.Smoke"
    can="Paint.Sage"
    if p.hi:
        rings=[]
        m=p.q(26,12,4)
        for y,w,z,d in [(1,43,-23,56),(9,54,-31,69),(41,74,-34,89),(77,78,-35,92),
                        (96,66,-31,84),(109,52,-29,75),(134,28,-24,67),
                        (153,19,-13,48),(157,13,-7,38)]:
            row=[]
            for j in (0,1):
                for i in range(m+1):
                    a=(.5-i/m)*pi*(-1 if j else 1)
                    row.append(((w-j*9.5)*sin(a),y,z+2*j+(d-19*j)*cos(a)))
            rings.append(row)
        seal_ends(p.loft(rubber,rings,crease=50))
    else:
        p.hull(rubber,[(1,83,66,17),(68,162,96,36),(157,38,56,15)],steps=(7,3,1))
    p.slab("Rubber.Case",(0,5,0),(91,10,73),21)
    p.d("Alloy.Blackened",(0,67,57),28,37,Z,n=(26,13,6))
    p.d("Resin.Polish",(0,67,78),31,17,Z,n=(34,13,6))
    if p.hi:
        p.r(body,(0,67,85),29,23,7,Z,n=(27,12,4))
        grille(p,(0,67,87),39,26,5,"Alloy.Pitted")
        p.b("Paint.Slate",(0,119,43),(39,48,7),14)
        p.b("Alloy.Tin",(0,128,47),(25,12,4),4)
        p.bolts(0,119,46.5,23,32,2)
    for s in SIGNS:
        with p.group((s*56,56,22),Y,s*38):
            c=(s*56,56,22)
            p.d("Alloy.Blackened",c,34,55,Z,n=(24,12,6))
            p.d(can,(s*56,56,57),45,53,Z,n=(34,13,7))
            p.d("Alloy.Woven",(s*56,56,84),37,6,Z,n=(26,12,6))
            if p.hi:
                p.r("Alloy.Zinc",(s*56,56,84),44,36,8,Z,n=(34,14,6))
                p.t("Paint.Fog",(s*56,56,43),44,2.5,Z,n=(34,14,6),m=(6,4,3))
                if p.near:
                    p.r("Paint.Slate",(s*56,56,87),29,24,4,Z,n=28)
                    p.d("Alloy.Pitted",(s*56,56,87),9,5,Z,n=14)
                    for j in range(4):
                        a=j*pi/2+.26
                        p.rod("Alloy.Pitted",(s*56+8*sin(a),56+8*cos(a),87),
                              (s*56+38*sin(a),56+38*cos(a),87),2.6,n=7)
        if p.hi:
            p.b("Alloy.Blackened",(s*63,89,-16),(29,32,12),4)
            p.d("Steel.Rust",(s*65,91,-23),5,7,Z,n=(13,6,4))
    ribbon(p,[(-63,96,-13),(-126,108,-88),(-53,39,-162),(12,42,-158),
             (81,44,-154),(104,84,-57),(63,89,-10)],23,4.1,"Cloth.Binding",Y,-.22,
           edge="Cloth.FeltWorn",k=(16,7,4),cols=(5,3,2))
    if p.near:
        ribbon(p,[(-68,45,-14),(-91,16,-56),(-47,18,-98),(5,20,-105),
             (74,23,-114),(82,28,-55),(68,43,-13)],14,3.8,"Cloth.Strap",Y,.37,
              edge="Cloth.Coal",k=(13,6,3),cols=(4,3,2))

def p_863af089(p):  # Abandoned lamellar cuirass in a clutch of reeds, laced iron scales and shoulder straps
    p.hero=(31,25)
    p.focus((6,304,148),394,-27,16)
    black="Steel.Blue"
    cord="Twine.Crimson"
    ground=p.s("Earth.Humus",(0,27,0),(273,34,227),n=(24,14,8),m=(9,5,4),warp=.014,foot=.39)
    def roughen(x,y,z):
        a=atan2(x,z)
        f=1+.022*cos(5*a)+.038*sin(3*a+.36)
        return x*f,y+min(1,hypot(x,z)/172,max(0,(y-1)/25))*(5*sin(3*a)+3*sin(8*a)),z*f
    ground.transform(roughen)
    floor=ground.faces.pop()
    ctr=ground.vertex((0,-7,0))
    for a,b in zip(floor.ids,floor.ids[1:]+floor.ids[:1]):ground.face((ctr,a,b))
    if p.far:
        with p.group(scale=(1.26,1,1)):
            p.l(black,O,[(165,36),(139,164),(163,334),(150,377),(132,378),(116,180),(146,39)],loop=True,n=11)
    else:
        for j in range(6):
            r=[170,155,148,149,159,165][j]
            h=32+j*55
            n=p.q(34,16,8)
            profile=[(r+4,h),(r+8,h+7),(r-1,h+59),(r-3,h+68),
                 (r-18,h+66),(r-11,h+1)] if p.near else [(r+4,h),(r,h+68),(r-18,h+68),(r-12,h)]
            with p.group(scale=(1.25,1,1)):
                piece=p.l(black,O,profile,n=n,loop=True,crease=58,
                             bands={0:"Oxide.Crust",2:"Alloy.Blackened",3:"Hide.Lining"} if p.near else {})
                mottled(piece,lambda x,y,z:.31+.24*sin(x*.04)+.25*cos(z*.055+y*.027),(.47,.26,.19))
        for i in range(p.q(12,8,4)):
            a=TAU*i/p.q(12,8,4)+.25
            path=[(1.25*r*sin(a),h,r*cos(a)) for r,h in [(174,47),(156,125),(151,178),
                    (157,250),(165,305),(168,359)]]
            p.wire(cord,path,6.1,n=(7,4,3))
            if p.near:
                for j in range(4):
                    x,y,z=path[j+1]
                    p.rod("Cloth.Khaki",(x-9*cos(a),y+8,z+9*sin(a)),(x+9*cos(a),y-8,z-9*sin(a)),4.2,n=6,bevel=0)
    for s in SIGNS:
        ribbon(p,[(116*s,328,129),(119*s,529,158),(144*s,511,-147),(109*s,326,-133)],
           62,19,"Hide.Porter",X,.23*s,edge="Hide.RawSeam",k=(20,10,4),cols=(6,4,2))
        p.b("Alloy.Blackened",(s*112,375,132),(81,98,18),14,roll=-s*7)
        if p.hi:
            p.d("Alloy.Foxed",(s*112,383,143),22,14,Z,n=(19,8,4))
            p.b("Hide.Oxblood",(s*217,305,17),(39,136,225),13)
            p.d("Alloy.Hot",(s*238,325,32),18,9,X,n=(17,9,5))
    for i in range(p.q(15,8,3)):
        a=(.23,3.19,1.57)[i] if p.far else (.49,2.71,4.02,5.67,1.69)[i%5]+.119*(i//5)
        x,z=radial(a,TAU,211)
        h=128+167*sin(.7*i)**2+99*cos(a)**2
        blade_leaf(p,[(x*.87,18,z*.87),(1.16*x,103,1.13*z),(x*1.13,h*.93,z*1.13),
             (1.39*x+51*sin(i*.62),h,z*(1.31 if p.far else 1.39)+23*cos(2.91*i))],30,side=(cos(a),0,-sin(a)),mat="Flora.Wilt" if i%3 else "Flora.Stalk",
             grids=((9,4),(6,3),(3,2)),vein=False,cup=.06,twist=.36)

def p_9da84ace(p):  # Heavy tinted test goggles, dust bellows, side vents and a sliding elastic strap
    p.hero=(-23,22)
    p.focus((-32,38,18),117,28,19)
    band="Cloth.Olive"
    lensmat="Optics.Iris"
    for s in SIGNS:
        x=43*s
        with p.group((x,36,0),Y,s*9):
            cup=p.l("Rubber.Soot",(x,36,0),[(29,-31),(36,-32),(37,-25),(32,-21),(33,-11),
                    (36,3),(35,9),(31,13),(27,10),(25,-21),(26,-28)]
                    if p.hi else [(36,-31),(34,11),(25,11),(26,-30)],
                    Z,loop=True,n=(42,19,7))
            cup.transform(lambda a,b,c:(a,max(4.3,b),c))
            p.d(lensmat,(x,36,14),31,9,Z,n=(39,19,7))
            p.r("Alloy.Blackened",(x,36,15),34,28,13,Z,n=(34,16,6))
            p.slab("Rubber.Backing",(x,3.9,-18),(26,7.8,31),6)
            p.b("Hide.Porter",(s*77,37,-16),(18,37,23),7)
            if p.hi:
                p.r("Alloy.Tin",(x,36,21),29,26,3,Z,n=(34,13,5))
                p.d("Alloy.Woven",(74*s,45,-3),9,11,X,n=(18,8,5))
                p.r("Alloy.Zinc",(80*s,45,-3),11,8,4,X,n=(16,7,5))
                if p.near:
                    p.d("Alloy.Tempered",(s*83,27,-15),4,9,X,n=12)
                    for i in range(7):
                        x1,y1=radial(i,19,33.3,-1.1)
                        p.d("Oxide.Wash",(x+x1,36+y1,20.4),1.49,3,Z,n=9)
                    tarnish(p,(x+12,23,18.5),4.3,Z,fill="Residue.Dust",steps=5)
    p.curve("Hide.Black",[(-17,43,-5),(-10,59,-3),(9,57,-2),(18,42,-6)],6.5,
        n=(10,6,4),k=(14,8,4))
    ribbon(p,[(-79,37,-16),(-101,47,-94),(-54,13,-132),(-3,21,-134),
             (63,31,-136),(85,30,-74),(79,37,-17)],27,3.3,band,Y,.12,
             edge="Cloth.Binding",k=(20,8,3),cols=(6,3,2))
    if p.hi:
        p.b("Alloy.Pitted",(-5,22,-135),(32,32,5),3,roll=7)
        p.b("Cloth.Strap",(-6,22,-138),(14,22,4),2,roll=7)
        for s in SIGNS:
            p.d("Alloy.Patina",(16*s,46,-6),9,12,Z,n=(15,8,5))
            p.screw((s*16,46,0),4.2,Z,"Alloy.Tin")


def p_bb5c11ba(p):  # Riveted aircraft float with a stepped keel, inspection hatches and deck fittings
    p.hero=(-27,29)
    p.focus((-133,353,115),1329,35,21)
    paint="Paint.Fog"
    red="Paint.Oxide"
    bare="Alloy.Hot"
    def section(x,w,h,b):
        shape=[(0,b),(.62,b+29),(1,b+72),(.991,h-69),(.93,h-28),(.63,h-6),(0,h),
               (-.63,h-6),(-.93,h-28),(-.991,h-69),(-1,b+72),(-.62,b+29)]
        if p.far:shape=[(0,b),(1,b+79),(.87,h),(-.87,h),(-1,b+79)]
        return [(x,y,z*w*(1.044 if p.far else 1)) for z,y in shape]
    stations=[(-1780,21,458,272),(-1710,98,469,197),(-1501,192,467,99),(-1185,251,458,31),
        (-800,279,452,0),(-391,286,451,0),(102,284,449,2),(163,281,447,2),
        (179,280,447,88),(689,239,427,129),(1326,171,395,167),(1677,111,371,184),
        (1762,72,358,197)]
    if p.far:stations=[stations[i] for i in (0,2,4,7,8,10,12)]
    rings=[section(*v) for v in stations]
    body=p.loft(paint,rings,crease=35)
    for k,f in enumerate(body.faces[:-2]):
        j=k%len(rings[0])
        if j in ((0,4) if p.far else (0,1,10,11)):f.mat=bare
        if j in ((1,3) if p.far else (3,8)):f.mat=red
    mottled(body,lambda x,y,z:.44*(1+sin(.0026*x+.005*y))*max(0,1-y/418),(.43,.35,.21))
    p.slab("Alloy.Pitted",(-488,14,0),(1067,35,95),26)
    for x,h in ((-752,446),(605,424)):
        p.slab("Alloy.Blackened",(x,h,0),(247,28,214),25)
        p.b(red,(x,h+65,0),(133,117,87),32)
        p.d("Steel.Worn",(x,h+89,0),31,126,Z,n=(21,8,4))
        if p.hi:
            p.bolts(x,h+14,0,171,149,16,"Alloy.Zinc",Y)
            p.d("Alloy.Pipe",(x,h+89,0),17,149,Z,n=(17,8,5))
    if p.hi:
        for x,h in [(-1217,455),(-92,449),(1154,399)]:
            p.d("Alloy.Zinc",(x,h,0),109,20,n=(31,14,6))
            p.d("Paint.Coal",(x,h+12,0),84,12,n=(26,12,6))
            p.b("Alloy.File",(x,h+24,0),(89,15,17),5,roll=6)
        for s in SIGNS:
            line=[(x,h-72,s*w) for x,w,h,b in stations]
            p.wire(red,line,14,n=(8,5,3))
            path=[(x,b+77,s*w) for x,w,h,b in stations]
            p.wire("Alloy.File",path,9.1,n=(7,4,3))
            if p.near:
                for j in (3,5,9,10):
                    x,w,h,b=stations[j]
                    p.rod("Oxide.Wash",(x,b+76,w*s),(x,h-72,w*.99*s),5,n=6)
                    for i in range(4):
                        y=b+91+i*(h-b-173)/3
                        p.d("Alloy.OldNickel",(x,y,w*s),9,13,Z,n=8,bevel=0)
        if p.near:
            p.t(bare,(-1640,474,0),62,13,Z,n=32,m=7)
            with surface_print(p,body,0):
                bent_stamp(p,(-483,247,.63),"03",143,"Paint.Navy",Z,0,.106)
                rubs(p,(354,233,.1),(118,23),bare,Z,7,6)


def p_38026b9d(p):  # Rolled blue rim on white enamel, with a scald line and a chip by the handle
    p.hero=(34,32)
    p.focus((10,73,13),106,25,36)
    coat="Enamel.Ivory"
    rim="Paint.Navy"
    rust="Steel.Rust"
    profile=[(26,2),(32,1.6),(34,0),(37,0),(39,2.1),(39.5,7),(41,68),(42,77),
         (42,80),(44.4,81),(44.9,83.1),(44.02,85),(42.5,85.4),(40.9,84.9),
         (39.9,82.5),(39.4,72),(37.35,8),(34.3,4.7),(27,4)]
    def nick(k,i,a,r,h):
        mark=max(0,cos(a-.74))**111
        if 8<=k<=14:
            r-=.48*mark
            h-=mark*1.31*min(1,(h-79)*.33)
        return (r+.16*sin(a*5+h*.018),h)
    obj=p.l(coat,O,profile if p.hi else [(36,0),(39,3),(43,80),(44,85),(40,85),(37,6)],
         n=(86,40,14),bands={k:rim for k in range(8,14)} if p.hi else {3:rim},shape=nick)
    for j,f in enumerate(obj.faces):
        v=obj.vertices[f.ids[0]]
        a=atan2(v[0],v[2])
        if v[1]>80 and abs(a-.74)<(.11 if v[1]<83 else .145):
            f.mat=rust if j%5 else "Alloy.Blackened"
    def mineral(x,y,z):
        a=atan2(x,z)
        return min(1,max(0,(hypot(x,z)-30)/8))*min(1,max(0,(11+4*sin(a*4)+2*cos(a*11)-y)*.099)*(.52+.31*sin(5*a+.15)+.17*cos(14*a)))
    mottled(obj,mineral,(.31,.22,.16))
    handle=[(40,70,0),(83,87,0),(81,23,0),(39,17,0)]
    strap=formed(p,coat,[bezier(*handle,i/p.q(36,15,7)) for i in range(p.q(36,15,7)+1)],
                 16,4,steps=(3,1,0))
    mottled(strap,lambda x,y,z:max(0,1-(x-36)/18),(.49,.36,.29))
    if p.hi:
        p.t("Oxide.Wash",(0,4.86,0),31.7,1.01,n=(49,22,5),m=(7,4,3))
        p.t("Residue.Dust",(0,48,0),38.46,.68,n=(53,21,5),m=(6,4,3))
        for h in (17,69):
            p.b("Metal.Stained",(40,h,0),(22,14,5),4,axis=X)
            p.b(coat,(42,h,0),(18,12,4),3,axis=X)
        if p.near:
            with surface_print(p,obj,0):
                tarnish(p,(-7,31,0),6.3,Z,fill="Alloy.Blackened",steps=5)
                bent_stamp(p,(-6,55,.015),"0.4L",8.1,"Pigment.Cobalt",Z,0,.125)
            p.r("Alloy.Blackened",(0,1.5,0),34.2,32,1,n=39)
            rubs(p,(6,2,6),(24,4),"Steel.Rust",(0,-1,0),0,5)

def p_4656d6ef(p):  # A folded shroud, returned selvedges and a corner lifting over the last fold
    p.hero=(25,27)
    p.focus((-39,71,166),378,-21,23)
    linen="Cloth.Muslin"
    sections=[(-294,14),(-280,8),(-240,7),(-100,6),(40,5),(199,8),(276,10),(302,15),
           (308,23),(291,28),(199,29),(59,28),(-82,27),(-246,30),(-278,36),(-287,46),
           (-271,52),(-234,54),(-111,53),(70,52),(191,53),(269,55),(281,61),
           (278,69),(251,74),(158,75),(0,77),(-106,78),(-226,76),(-263,78),(-277,84),
           (-274,91),(-255,96),(-191,97),(-71,97),(26,98),(115,97),(172,101)]
    if p.far:sections=sections[::2]+[sections[-1]]
    def crease(a,b):
        t=b*(len(sections)-1)
        i=min(int(t),len(sections)-2)
        x,h=(a0+(b0-a0)*(t-i) for a0,b0 in zip(sections[i],sections[i+1]))
        z=(a-.5)*433
        d=.55*sin(.023*z+.0051*x)+.38*cos(.034*x+.011*z)+.22*sin(.083*z-.01*x)
        x+=8*sin(z*.023)+7*cos(z*.011+.43)+max(0,b-.88)*z*1.76
        z+=11*sin(x*.012)+9*cos(x*.017+.029*h)+4.6*sin(h*.061)
        y=h+.67*d*min(11,h*.11)+1.4*cos(.043*z+.05*x)
        y+=max(0,b-.9)*max(0,a-.61)*548
        return x,1.1+y*.72,z
    cloth=p.skin(linen,crease,len(sections),(31,11,4),5.08,edge="Cloth.Muslin")
    mottled(cloth,lambda x,y,z:.23+.19*sin(x*.007+z*.014)+.23*max(0,(30-y)/30),
            (.63,.55,.42))
    cloth.transform(lambda x,y,z:(x,max(1.4,y),z))
    half=len(cloth.vertices)//2
    for i in range(half):
        k=min((i,i+half),key=lambda j:cloth.vertices[j][1])
        x,y,z=cloth.vertices[k]
        if abs(x)<250 and y<8:cloth.vertices[k]=(x,0,z)
    if p.hi:
        path=[crease(i/p.q(30,10,4),1) for i in range(p.q(30,10,4)+1)]
        p.wire("Cloth.Muslin",path,4.1,n=(9,5,3))
        if p.near:
            binding(p,lambda a:add(crease(a,1),(-.56,3.34,0)),"Wax.Thread",.85,41)

def p_cbffc5f0(p):  # Marionette controller with a rocking arm, twine guides and slack strings on the table
    p.hero=(34,53)
    p.focus((11,38,6),322,17,51)
    wood="Timber.Oiled"
    p.slab("Timber.Oak",(0,16,0),(44,32,403),15,3,steps=(6,2,1))
    p.slab(wood,(0,37,17),(376,22,39),17,2,steps=(7,2,1))
    p.slab("Timber.Nut",(0,43,-132),(197,28,38),12,2)
    p.d("Alloy.Blackened",(0,49,17),21,9,n=(24,12,5))
    p.d("Alloy.Zinc",(0,57,17),12,12,n=6)
    p.b("Hide.Porter",(0,74,-45),(39,29,128),10)
    for z in (-91,-2):
        p.b(wood,(0,50,z),(29,54,28),8)
        if p.hi:
            p.d("Steel.Rust",(0,73,z),9,48,X,n=(12,7,4))
            p.screw((0,88.5,z),5.6,Y,"Alloy.Blackened")
    for i,(x,y,z) in enumerate([(-162,46,17),(162,46,17),(-72,54,-132),
                                  (72,54,-132),(0,28,178),(0,28,-181)]):
        p.d("Alloy.File",(x,y-9,z),6,34,n=(13,7,4))
        if p.hi:
            p.t("Alloy.OldNickel",(x,y+16,z),10,2.77,Z,n=(23,10,5),m=(7,4,3))
            s=-1 if i%2==0 else 1
            path=[(x,y+10,z),(x+14*s,y+14,z+37),(x+71*s,6,z+54),(x+61*s,5,z+84),
                  (x+51*s,4,z+114),(x+10*s,4,z+95),(x+24*s,4,z+67),
                  (x+43*s,4,z+29),(x+79*s,13,z-18),(x+32*s,1.54,z-19)]
            if i>3:
                path=[(u+17*(-1 if i==4 else 1),v,w) if j>1 else (u,v,w)
                      for j,(u,v,w) in enumerate(path)]
            p.curve("Wax.Thread" if i%3 else "Twine.Crimson",path,1.48,n=(6,4,3),k=(16,7,4))
            if p.near:
                p.d("Hide.RawSeam",(x,y,z),9.3,8,n=16)
                p.t("Cloth.Jute",(x,y+8,z),4.5,2.2,X,n=12,m=5)
        elif i<2:
            p.curve("Wax.Thread",[(x,y,z),(x+78*(-1 if i==0 else 1),34,z),
                    (x+71*(-1 if i==0 else 1),6,z+77),(x,5,z+90)],1.84,n=3,k=6)
    if p.far:
        p.curve("Twine.Crimson",[(0,32,178),(-31,26,227),(-87,9,283),(-46,3,277)],1.93,n=3,k=6)
    if p.near:
        rubs(p,(-108,48,15),(68,9),"Timber.Scrape",Y,-4,5)
        p.d("Alloy.Hot",(0,60,-134),11,8,n=11)


def p_ae5fad8b(p):  # Narrow double-edged dagger with a lacquer scabbard, woven suspension and a cloud-shaped guard
    p.hero=(-24,52)
    p.focus((-68,20,13),203,31,49)
    fittings="Alloy.Patina"
    grip="Timber.Ebony"
    lacquer="Paint.Claret"
    p.hull(lacquer,[(-125,26,16,7,-32,14),(-115,49,26,9,-32,14),
            (-44,51,27,10,-32,14),(87,49,26,11,-32,14),(114,43,23,9,-32,14)],
           X,steps=(6,3,1))
    p.b("Hide.Charred",(0,4,-32),(202,8,34),4)
    for x in (-99,86):
        p.b(fittings,(x,15,-32),(54,30,13),10,axis=X)
        if p.hi:
            p.b("Alloy.Blackened",(x,16,-32),(57,32,6),12,axis=X)
            p.d("Alloy.Leaf",(x,32,-32),5,3,n=(15,8,4))
    y,z=19,38
    p.l(grip,(0,y,z),[(13,-193),(17,-181),(14,-155),(15,-129),(13,-97),(16,-81)]
          if p.hi else [(15,-193),(15,-81)],X,n=(30,13,6))
    p.d("Alloy.Foxed",(-194,y,z),18,17,X,n=(23,11,5))
    p.b(fittings,(-77,y,z),(79,35,10),16,axis=X)
    p.slab("Cloth.Plum",(-73,4.5,3),(51,9,146),10)
    p.slab("Cloth.Wine",(-173,3,39),(54,6,39),9)
    p.b("Alloy.Gilt",(-64,y,z),(40,15,19),6,axis=X)
    rows=[]
    for x,w,h in [(-66,16,5),(-49,17,5.8),(29,16,5),(87,14,4.2),(117,9,3),
                   (139,3.8,2),(146,.92,.6)]:
        rows.append([(x,y+t*h,z+u*w) for u,t in ([(-1,0),(-.78,-.26),(0,-1),
            (.78,-.26),(1,0),(.78,.26),(0,1),(-.78,.26)] if p.hi else [(-1,0),(0,-1),(1,0),(0,1)])])
    edge=p.loft("Steel.Blue",rows,crease=19)
    if p.hi:
        for i,f in enumerate(edge.faces[:-2]):
            if i%8 in (0,3,4,7):f.mat="Alloy.File"
        for x in (-185,-174,-104,-92):
            p.t(fittings,(x,y,z),14.47,2.46,X,n=(27,13,5),m=(7,4,3))
        p.t("Metal.BlackOxide",(-209,y,z),15,3.6,Y,n=(26,11,4),m=(7,4,3))
        for s in SIGNS:
            p.d("Alloy.OldNickel",(-77,y,z+32*s),10,12,X,n=(17,9,5))
            p.d("China.Jade",(-77,33,z+24*s),5.7,6,n=(14,7,4))
        if p.near:
            spiral=[(-170+60*i/129,19+14.5*sin(i*.42),38+14.5*cos(i*.42)) for i in range(130)]
            p.wire("Hide.RawSeam",spiral,1.81,n=7)
            for i in range(4):
                p.t("Alloy.Trumpet",(-34+i*11,27,-32),7.3,1.61,Y,n=19,m=6)
            rubs(p,(34,27.21,-32),(56,11),"Timber.Ash",Y,4,6)
    else:
        p.d(fittings,(-209,y,z),14,8,n=5)
    tie=ribbon(p,[(-98,30,-29),(-114,42,-61),(-88,9,-101),(-34,5,-89),
             (23,3,-76),(68,4,-61),(121,4,-77)],12,1.9,"Twine.Crimson",X,.76,edge="Cloth.Wine",
           k=(16,8,4),cols=(5,3,2))
    tie.transform(lambda x,y,z:(x,max(.22,y),z))


def p_94ea8190(p):  # Snapped single-edged dao with a jagged break, wrapped grip and ring pommel
    p.hero=(23,49)
    p.focus((100,23,4),258,19,54)
    metal="Alloy.Tempered"
    edge="Alloy.File"
    p.d("Alloy.Foxed",(-62,26,0),32,18,X,n=(37,16,7)).transform(
            lambda x,y,z:(x,max(0,y*.93),z*1.52))
    p.l("Timber.Handle",(0,23,0),[(23,-271),(21,-249),(19,-208),(17,-165),(19,-97),(21,-68)]
       if p.hi else [(23,-264),(20,-68)],X,n=(28,15,6))
    p.d("Alloy.Blackened",(-266,23,0),23,31,X,n=(26,12,6))
    p.t("Alloy.Pitted",(-305,22,0),33,8,Y,n=(36,17,7),m=(9,5,3))
    p.slab("Hide.Lining",(-274,7,0),(74,14,49),11)
    p.b("Alloy.Hot",(-43,24,0),(69,19,33),6,axis=X)
    m,n=p.q(29,15,6),p.q(20,10,5)
    def plane(u,v):
        split=165+43*v+11*sin(v*27)+7.1*cos(v*46)+5.4*sin(v*68)
        x=-41+(split+41)*u
        z=(.5-v)*(68+13*u)-.00058*x*x+3
        return (x,24+3.8*u*u,z)
    thickness=[.87+min(1,3.31*i/(m-1))*8.5 for i in range(m) for _ in range(n)]
    sheetmetal=p.skin("Steel.Worn",plane,m,n,thickness,edge=edge)
    for i,f in enumerate(sheetmetal.faces[:2*(n-1)*(m-1)]):
        k=i//(2*(n-1))
        if k<(m-1)*.13:f.mat=edge
        if (m-1)*.70<k<(m-1)*.84:f.mat="Alloy.Hot"
    mottled(sheetmetal,lambda x,y,z:.61+.26*cos(x*.076+z*.062)+.11*sin(z*.23),(.39,.24,.16))
    if p.hi:
        for x in (-233,-98):
            p.d(metal,(x,23,0),23,18,X,n=(22,10,5))
            p.t("Alloy.File",(x,23,0),21.43,1.57,X,n=(24,10,5),m=(6,4,3))
        turns=p.q(221,91,27)
        path=[(-237+151*i/turns,23+20.1*sin(18*pi*i/turns),20.1*cos(18*pi*i/turns))
              for i in range(turns+1)]
        wrap=p.wire("Hide.Porter",path,6.9,n=(9,4,3))
        wrap.transform(lambda x,y,z:(x,max(.11,y),z))
        p.b("Alloy.Blackened",(-37,24,3),(65,16,8),6,axis=X)
        if p.near:
            for s in SIGNS:
                p.d("Alloy.Blackened",(-60,24,38*s),6,22,X,n=15)
                p.d("Alloy.OldNickel",(-266,23,23*s),6.1,6,Z,n=12)
            with top_print(p,sheetmetal):
                for x,z in ((9,4),(102,-26),(138,-8)):
                    rubs(p,(x,.07,z),(48,13),"Oxide.Crust",Y,9,7)
            p.t("Hide.RawSeam",(-315,21,0),28,4,Y,n=25,m=7)

def p_f2980701(p):  # Padded blast helmet with a wraparound face shield and pivoting ear plates
    p.hero=(34,21)
    p.focus((67,217,97),294,42,33)
    shell="Paint.Moss"
    rim="Rubber.Case"
    fabric="Cloth.Olive"
    def gather(k,i,a,r,h):
        return r*(1+.027*sin(9*a+.015*h)),h+min(1,h/19)*2.6*sin(7*a)
    with p.group(scale=(1.18,1,1)):
        p.l(fabric,O,[(122,0),(139,3),(165,21),(171,41),(159,56),(124,71),(104,107),
          (88,91),(79,17),(85,0)] if p.hi else [(143,0),(166,37),(116,86),(83,78),(87,0)],
          n=(52,24,8),loop=True,shape=gather)
    if p.far:p.b("Rubber.Soot",(0,123,-145),(128,105,64),17)
    p.l(shell,O,[(88,41),(113,53),(131,98),(150,196),(144,247),(122,286),(93,314),
           (57,332),(26,337)] if p.hi else [(114,52),(150,196),(126,269),(64,324),(25,337)],
           n=(50,26,9))
    def visor(u,v):
        a=(u-.5)*2.76
        r=149+31*sin(pi*v*.92)
        return (r*sin(a),76+181*v+11*cos(2*a)*(v-.5),14+(r+12)*cos(a))
    p.skin("Crystal.Pressed",visor,(12,7,4),(25,13,6),9.5,edge="Glass.Smoke")
    for v in (0,1):
        n=p.q(34,15,6)
        p.wire(rim,[visor(i/(n-1),v) for i in range(n)],12,n=(10,5,3))
    for s in SIGNS:
        c=(s*155,218,42)
        p.d("Alloy.Blackened",c,45,64,X,n=(24,13,5))
        p.d(shell,(s*189,218,42),39,15,X,n=(23,11,5))
        if p.hi:
            p.d("Alloy.Tin",(s*197,218,42),16,11,X,n=(15,8,4))
            p.d("Metal.BlackOxide",(s*203,218,42),10,7,X,n=6)
            p.b(shell,(s*125,139,-42),(71,117,99),27)
            p.b("Alloy.Woven",(s*158,136,-36),(54,78,12),17,axis=X)
            p.wire(rim,[visor((s+1)/2,j/12) for j in range(13)],9,n=(8,4,3))
            if p.near:
                p.d("Alloy.Pipe",(s*144,95,-56),16,29,Y,n=17)
                p.curve("Rubber.Charcoal",[(s*144,88,-56),(s*166,55,-142),
                     (s*50,44,-171),(s*61,28,-86)],7,n=8,k=19)
                p.b("Cloth.Strap",(s*111,39,127),(62,32,12),9,roll=14*s)
    if p.hi:
        p.b("Cloth.Coal",(0,158,138),(171,133,42),35)
        p.b("Alloy.Woven",(0,111,154),(109,48,21),13)
        p.b("Resin.Smoke",(0,255,157),(125,39,46),11)
        p.d("Alloy.Zinc",(0,255,178),21,11,Z,n=(20,10,5))
        p.d("Glass.Signal",(0,255,184),16,5,Z,n=(17,8,4))
        p.b("Rubber.Soot",(0,123,-132),(127,119,43),16)
        p.b("Alloy.Foxed",(0,126,-154),(103,66,6),8)
        if p.near:
            p.bolts(0,255,180,93,23,6)
            grille(p,(0,124,-157),77,47,6,BLACK,BACK)
            with p.group(scale=(1.18,1,1)):
                p.t("Cloth.Khaki",(0,39,0),169,5,n=53,m=8)

def p_27e8c015(p):  # Plain gold band on a fine chain, alternating oval links pass through the opening
    p.hero=(22,32)
    p.focus((-2,10,2),37,-23,27)
    gold="Alloy.Wedding"
    silver="Alloy.OldNickel"
    profile=[(10.2,-2.15),(10.55,-2.75),(11.15,-2.92),(11.79,-2.65),
         (12.26,-1.71),(12.41,-.55),(12.44,.37),(12.27,1.52),(11.95,2.34),
         (11.43,2.84),(10.73,2.92),(10.35,2.69),(10.16,2.19),(10.12,.1)]
    if p.mid:profile=profile[::2]
    if p.far:profile=[(10.12,-2.73),(12.4,-2.72),(12.4,2.62),(10.12,2.83)]
    ring=p.l(gold,(0,11.84,0),profile,Z,n=(60,30,18),loop=True,start=pi/18 if p.far else 0,crease=69)
    ring.transform(lambda x,y,z:(x,max(0,y),z))
    mottled(ring,lambda x,y,z:.20+.093*sin(x*2.3)+.24*max(0,1-y/7),(.82,.71,.59))
    radius=21
    count=40
    def link_center(t):
        return (radius*(cos(t)-1),1.72+(1.02 if p.far else 1.40)*max(0,cos(t))**9,radius*sin(t))
    if p.far:
        p.wire(silver,[link_center(TAU*i/23) for i in range(23)],1.29,n=4,closed=True)
    else:
        for i in range(count):
            a=TAU*i/count
            c=link_center(a)
            along=unit(sub(link_center(a+.01),link_center(a-.01)))
            crosswise=(cos(a),0,sin(a)) if i%2 else unit(cross(along,(cos(a),0,sin(a))))
            face=unit(cross(along,crosswise))
            n,m=p.q(14,8,4),p.q(6,4,3)
            rings=[]
            for j in range(n):
                t=TAU*j/n
                out=unit(add(mul(along,1.19*cos(t)),mul(crosswise,1.98*sin(t))))
                o=point(c,along,1.98*cos(t),crosswise,1.19*sin(t))
                rings.append([point(o,out,.38*cos(k*TAU/m),face,.38*sin(k*TAU/m)) for k in range(m)])
            closed_loft(p,silver,rings,crease=76,weighted=False)

def p_a8ec4f22(p):  # An empty swaddling blanket, folded across its fleece lining on a patch of snow
    p.hero=(29,48)
    p.focus((4,218,-111),434,12,52)
    muslin="Cloth.Muslin"
    wrap="Cloth.Night"
    snow=p.s("Mineral.Frost",(0,26,0),(223,32,387 if p.far else 367),n=(38,17,8),m=(10,6,4),foot=.41,warp=.042)
    snow.transform(lambda x,y,z:(x*(1+.056*cos(z*.025)),y,z*(1+.071*sin(x*.033))))
    base=snow.faces.pop()
    centre=snow.vertex((0,-6,0))
    for a,b in zip(base.ids,base.ids[1:]+base.ids[:1]):snow.face((centre,a,b))
    with p.group(O,X,-90,shift=(0,125,269)):
        garment(p,wrap,[(1,0,0,49,45),(21,0,0,88,68),(91,4,0,101,83),(186,-5,3,111,89),
                (297,-3,7,122,91),(350,1,3,139,89),(431,4,-5,115,69),
                (506,6,-21,82,51),(533,8,-25,46,32)],n=(32,16,7),fold=.076)
        p.s("Cloth.Fleece",(6,423,51),(103,103,36),n=(25,12,6),m=(11,6,4),warp=.044)
        with p.group((6,428,75),Z,-10,scale=(1.06,1.19,1)):
            p.t(muslin,(6,428,75),91,24,Z,n=(39,20,7),m=(11,6,4))
        for s in SIGNS:
            y=245+41*s
            path=[(128*s,y+69,13),(118*s,y+51,126),(-72*s,y-11,133),(-112*s,y-68,21)]
            flap=ribbon(p,path,137,13.7,"Cloth.Indigo" if s<0 else "Cloth.Wool",Y,.13*s,
                  edge=muslin,k=(25,13,4),cols=(11,6,2),bow=.074)
            if p.hi:
                cols=p.q(11,6,2)
                pts=flap.vertices[:len(flap.vertices)//2:cols]
                p.wire("Cloth.Muslin",pts,3.8,n=(8,4,3))
        if p.hi:
            p.s("Timber.Ash",(31,278,105),(18,18,14),n=(18,9,4),m=(7,4,3))
            for s in SIGNS:
                p.d("Wax.Thread",(31+s*6,278,118),3.1,5,Z,n=(9,5,4))
            if p.near:
                for x,y,r in [(142,332,49),(-145,139,32),(-129,148,53),(99,419,31),(-83,54,40)]:
                    p.s("Mineral.Frost",(x,y,-83),(r,r*1.3,r*.64),n=16,m=7,warp=.052)

def p_676a0f14(p):  # White satin tied and pinned to a child's worn Sunday cuff
    p.hero=(24,25)
    p.focus((2,91,55),142,-29,22)
    wool="Cloth.Night"
    tape="Cloth.Muslin"
    def cloth(k,i,a,r,h):
        fit=min(1,abs(h-76)/53)
        q=cos(7*a+.036*h)+.65*sin(11*a+.4)
        return (r+q*(.86+fit*1.68),h+min(1,h/16)*(1.2+fit*1.3)*sin(3*a-.21))
    with p.group(scale=(1.28 if p.far else 1.19,1,1.107 if p.far else 1)):
        surface=p.l(wool,O,[(51,0),(55,1),(57,6),(56,31),(51,66),(50,80),(53,106),
                (57,123),(57,142),(55,145),(49,144),(48,125),(44,75),(46,4),(47,0)]
                 if p.hi else [(54,0),(51,81),(56,143),(47,143),(43,81),(47,0)],
                 n=(59,28,12),shape=cloth,loop=True,bands={10:"Cloth.Coal",11:"Cloth.Coal",
                       12:"Cloth.Coal",13:"Cloth.Coal"} if p.hi else {})
        mottled(surface,lambda x,y,z:.45*max(0,(33-y)/33),(.48,.29,.22))
        p.l(tape,O,[(52,61),(54,61),(53,76),(54,93),(50,93),(49,64)]
               if p.hi else [(53,61),(53,93),(49,93),(49,61)],loop=True,
               n=(51,24,9),shape=cloth)
        if p.hi:
            p.l("Cloth.Binding",O,[(55,137),(58,137),(58,140),(55,140)],
               loop=True,n=(47,21,6),shape=cloth)
            p.l("Cloth.Coal",O,[(55,19),(57,19),(57,24),(55,24)],
               loop=True,n=(44,21,6),shape=cloth)
    for s in SIGNS:
        ribbon(p,[(s*3,83,55),(s*23,113,56),(s*54,119,45),(s*51,98,46),
             (s*48,77,47),(s*32,77,54),(s*3,74,56)],24,2.6,tape,Z,s*.31,
             edge="Cloth.Soft",k=(17,7,3),cols=(5,3,2))
        ribbon(p,[(s*1,76,59),(s*18,62,67),(s*27,29,66),(s*41,25-9*s,53)],
                (21,27),2,tape,X,s*.49,edge="Cloth.Fleece",k=(21,8,3),cols=(6,3,2))
    p.b("Cloth.Muslin",(1,78,58),(22,27,31),8,4,roll=-13)
    if p.hi:
        p.d("Alloy.Tin",(2,79,73),5.3,3,Z,n=(18,9,4))
        p.s("China.Bone",(2,79,75),(4.1,4.1,3.2),n=(14,7,4),m=(7,4,3))
        p.rod("Alloy.File",(0,73,71),(-11,50,48),1.4,n=(9,5,3))
        p.d("Timber.Ebony",(9,30,-55),10,5,Z,n=(21,10,4))
        if p.near:
            for s in SIGNS:p.d("Wax.Thread",(9+s*3.4,30,-58),1.45,2,Z,n=9)
            def stitches(t):
                i=int(t*59)
                line=surface.vertices[3*59:4*59]
                return mix(line[i],line[(i+1)%59],t*59-i)
            binding(p,stitches,"Cloth.Khaki",.63,59)

def p_bcc2eaa8(p):  # A gardener's galvanised watering can, rolled seams and a perforated brass rose
    p.hero=(-24,28)
    p.focus((-233,232,9),383,-29,34)
    paint="Paint.English"
    tin="Alloy.Zinc"
    oxidized="Oxide.Verdigris"
    p.vessel(paint,O,[(92,0),(123,4),(135,10),(135,27),(129,201),(126,221),(121,226),
                  (107,229)] if p.hi else [(133,0),(131,126),(122,226)],6,
                    n=(52,25,10),inside="Alloy.Pitted",rim=tin)
    p.t("Alloy.Foxed",(0,12,0),134,6.5,n=(43,22,9),m=(7,4,3))
    path=[(-105,51,0),(-214,59,0),(-294,204,0),(-404,285,0)]
    p.curve(paint,path,(40,18),n=(20,11,6),k=(25,11,5))
    axis=unit((-112,79,0))
    origin=(-391,276,0)
    p.l(tin,origin,[(19,0),(24,3),(25,21),(48,44),(52,57),(48,64)] if p.hi else
            [(18,0),(54,63)],axis,n=(35,17,6))
    rose=add(origin,mul(axis,64))
    if p.near:
        perforated_wheel(p,rose,18,52,8,12,5,"Alloy.Patina","Alloy.Blackened",axis)
        p.d("Alloy.Zinc",rose,19,9,axis,n=14)
    else:
        p.d("Alloy.Patina",rose,51,8,axis,n=(31,13,6))
    p.curve("Alloy.Pipe",[(-81,184,56),(-99,446,53),(119,444,42),(104,194,33)],
             13,n=(14,7,4),k=(32,14,5))
    p.curve(paint,[(114,209,0),(289,264,0),(268,11,-10),(120,39,0)],
             16,n=(14,7,4),k=(29,13,5))
    if p.hi:
        p.t("Alloy.Tin",(0,222,0),122,6.1,n=(43,21,6),m=(8,4,3))
        p.t("Metal.Stained",(0,47,0),134.1,4,n=(43,21,6),m=(7,4,3))
        p.rod("Steel.Worn",(-91,169,0),(-272,150,0),7.5,n=(13,7,4))
        p.curve("Timber.Handle",[(-47,371,49),(-11,390,47),(32,392,45),(68,369,41)],
           (19,18),n=(15,8,4),k=(14,8,4))
        for s in SIGNS:
            p.d("Alloy.Hot",(s*108,203,60),26,37,Z,n=(19,9,4))
            p.screw((s*108,203,78),9,Z,"Alloy.Tin")
        if p.near:
            for x,y,z in [(-103,82,0),(135,61,1)]:
                p.d(oxidized,(x,y,z),24,58,X,n=17)
            with surface_print(p,p.parts[0],0):
                bent_stamp(p,(0,143,.28),"8L",38,"Paint.SageMilk",Z,0,.12)
            mottled(p.parts[0],lambda x,y,z:min(1,max(0,(hypot(x,z)-91)/33))*max(0,.41+.37*cos(17*atan2(x,z))+.15*sin(39*atan2(x,z))-.004*y),
                    (.37,.23,.14))

def p_e85872ac(p):  # Night monocular with a threaded objective, rubber eyecup and an angled battery compartment
    p.hero=(38,22)
    p.focus((13,50,29),99,-31,27)
    shell="Alloy.Blackened"
    body="Paint.Coal"
    grip="Rubber.Pebble"
    p.d(body,(0,44,0),31,97,Z,n=(38,17,8))
    p.b("Rubber.Soot",(1,10,-1),(48,20,65),8)
    p.b("Alloy.Hot",(0,17,-1),(54,14,68),5)
    p.d(shell,(0,44,-48),29,32,Z,n=(36,17,7))
    p.l("Rubber.Fretted",(0,44,-61),[(25,0),(26,5),(24,12),(29,19),(36,23),(37,27),
            (33,30),(24,22),(19,12),(20,0)] if p.hi else [(24,0),(36,29),(22,29),(20,0)],
            BACK,n=(44,20,9),loop=True)
    p.d("Optics.Iris",(0,44,-65),20,4,BACK,n=(24,11,6))
    lens(p,(0,44,37),35,47,Z,shell,"Optics.Blue","Alloy.Tempered")
    p.d(body,(31,31,3),18,95,Z,n=(28,11,6))
    p.d("Rubber.Case",(31,31,53),20,17,Z,n=(26,11,5))
    p.b(shell,(4,77,-6),(44,19,56),6)
    p.d("Alloy.Pipe",(28,76,-5),13,23,X,n=(19,8,4))
    p.d("Resin.Polish",(41,76,-5),17,16,X,n=(24,10,5))
    if p.far:p.d("Rubber.Charcoal",(-28,51,12),14,23,X,n=5)
    if p.hi:
        p.b("Alloy.File",(0,87,-4),(35,7,46),3)
        p.b("Rubber.Backing",(0,91,-4),(23,5,39),2)
        p.b("Paint.Sage",(44,31,0),(28,69,7),4,axis=X,roll=90)
        p.d("Alloy.Blackened",(31,31,60),14,6,Z,n=(19,11,5))
        p.b("Steel.Worn",(31,31,63),(21,4,2),2,roll=17)
        p.d("Rubber.Charcoal",(-28,51,12),14,23,X,n=(21,8,5))
        p.d("Light.Phosphor",(-29,51,23),4,7,Z,n=(14,7,4))
        p.t("Alloy.Patina",(0,44,-49),29,1.51,Z,n=(23,13,6),m=(7,4,3))
        p.t("Rubber.Charcoal",(0,44,31),31,2.3,Z,n=(26,12,6),m=(7,4,3))
        if p.near:
            p.l("Crystal.Pressed",(0,44,76),[(23,0),(25,1),(22,2.1),(14,3.4),(5,4)],Z,n=28)
            flutes(p,(41,76,-5),17,13,15,X,grip,.083)
            flutes(p,(31,31,52),20,13,16,Z,grip,.055)
            p.b("Alloy.Pitted",(48,31,1),(58,16,4),2,axis=X)
            bent_stamp(p,(50,31,1),"N-14",9,"Paper.Tide",X,0,.16)
            rubs(p,(50,35,-17),(14,5),"Oxide.Crust",X,8,4)
            for s in SIGNS:p.screw((50,31,24*s),2.3,X,"Steel.Worn")
            p.t("Residue.Oil",(0,44,69),33,1.3,Z,n=26,m=6)
