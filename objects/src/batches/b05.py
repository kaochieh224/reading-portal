"""Sound and travel. Touring clothes, instruments and well-used domestic objects."""
from tailoring import *



def p_acb1a94b(p):  # A press pass with a waxed-cotton neck loop, spring clip and corner wear
    p.hero=(18,55)
    p.focus((0,4,-29),115,-19,57)
    p.slab("Paper.Carbon",(0,1.11,12),(89,2.22,129),5)
    p.slab("Paper.Return",(0,2.39,12),(84,.71,124),4)
    p.slab("Paper.Ruby",(0,2.83,-2),(82,.46,38),1)
    p.slab(STAIN,(0,2.87,42),(82,.52,48),1.4)
    if p.hi:
        imprint(p,(0,3.1,-2),"PRESS",14.8,"Paper.Cut",Y,180,thick=.146)
        mark(p,(0,3.15,36),"TOUR",12,INK,Y,180)
        mark(p,(0,3.18,55),"1973",9,"Pigment.Print",Y,180)
        imprint(p,(0,2.75,-31),"BACKSTAGE",5.4)
        p.border("Resin.Smoke",(0,2.21,12),86,126,4,.84,Y,7)
        if p.near:
            p.slab(KRAFT,(0,.06,21),(53,.21,23),2)
            p.text((0,-.065,21),"ALL AREAS",5,(0,-1,0),roll=180)
            for j in range(6):
                scar(p,(-28+sin(j)*4,3.06,-14+j),14+cos(j)*4,.86,"Paper.Cut",Y,21)
    p.slab("Alloy.Pitted",(0,3.98,-54),(19,4.77,24),4)
    p.d("Alloy.Tin",(0,6.53,-49),3.9,1,Y,n=(20,8,5))
    p.r("Alloy.Tin",(0,5,-70),10.5,7.18,5.1,Y,n=(28,12,6))
    p.slab("Cloth.Plum",(0,5,-81),(16,5,14),2)
    controls=[(-6,5,-80),(-53,10,-64),(-71,10,-17),(-78,11,15),
        (-85,11,55),(-130,11,42),(-123,11,-10),(-111,11,-96),(-74,11,-140),(3,11,-137),
        (72,10,-134),(54,10,-91),(6,5,-80)]
    def tape(u,v):
        a=min(3,int(v*4))
        seg=controls[3*a:3*a+4]
        t=v*4-a
        c=bezier(*seg,t)
        side=unit(cross(Y,sub(bezier(*seg,t+.01),bezier(*seg,t-.01))))
        return add(add(c,mul(side,12.4*(u-.5))),(0,.87*sin(8*v+u*3),0))
    p.skin("Cloth.Strap",tape,(87,37,16),(5,3,2),1.77,edge="Cloth.Plum")
    if p.hi:
        p.d("Alloy.Blackened",(0,5,-60),3,22,X,n=(14,8,4))
        p.slab("Alloy.Tin",(0,5.67,-61),(12,1.5,14),1.5)
        grommet(p,(0,7.49,-84),2.84,Y,"Metal.Dull")
        p.screw((0,7.08,-49),2.4,Y)
        if p.near:
            binding(p,lambda u:(-6+12*u,7.5,-78),"Wax.Thread",.33,7)
            rubs(p,(0,6.45,-58),(12,5),"Alloy.File",Y,-17,6)

def p_6430c285(p):  # Worn satin pointe shoe. A shaped shank, pleated platform, elastic and loose ribbons
    p.hero=(29,29)
    p.focus((63,31,1),145,53,39)
    satin="Cloth.Pointe"
    def outline(a):
        u=cos(a)
        z=sin(a)
        x=124*max(-.96,min(.947,u*1.053))
        w=(32+11*(u+.43)**2+12*max(0,-u-.14)**.5+9*sin(3.27*u)**2)
        return x,z*w*(1-.08*z)+3*cos(a+.3)
    def mouth(a):
        u=cos(a)
        return -36+79*u,41+14*u*u-4*u+3.3*sin(3*a),sin(a)*(30+6*sin(2*a)+4*u)
    n=p.q(61,33,12)
    def edge(a):
        x,z=outline(a)
        return x*.944,7,z*.84
    sole=p.loft("Hide.Lining",[[(x*f,y,z*f) for x,_,z in (edge(TAU*j/n) for j in range(n))]
                            for f,y in ((.92,0),(1,2),(1,6),(.98,9))],crease=64)
    star_caps(sole)
    def upper(a,t):
        x,z=outline(a)
        u=cos(a)
        base=edge(a)
        box=(x*1.043,19+3*u,z*1.015)
        top=(x*.78+mouth(a)[0]*.22,5+.645*mouth(a)[1],z*1.018)
        point=bezier(base,box,top,mouth(a),t)
        pleats=1.36*sin(43*a+1.41*t)*max(u,0)**3*(1-t)**2
        folds=1.47*sin(a*13-6*t)*sin(t*pi)*(.2+abs(sin(a)))
        return add(point,(pleats,folds*.61,(pleats+folds)*sin(a)))
    m=p.q(17,9,4)
    verts=[upper(TAU*j/n,i/(m-1)) for i in range(m) for j in range(n)]
    faces=[]
    for i in range(m-1):
        for j in range(n):
            a,b=i*n+j,i*n+(j+1)%n
            faces.extend([(a,b,b+n),(a,b+n,a+n)])
    skin=p.put(sheet("vamp",satin,verts,faces,2.4,back="Cloth.Binding",edge="Cloth.Satin",crease=72))
    mottled(skin,lambda x,y,z:max(0,(22-y)/17)+max(0,(x-84)/42),(.52,.42,.36))
    for f in skin.faces:
        if sum(skin.vertices[j][0] for j in f.ids)/len(f.ids)>116.27:f.mat="Cloth.Kapok"
    if p.hi:
        p.wire("Cloth.Satin",[mouth(i*TAU/n) for i in range(n)],2.29,n=(8,5,3),closed=True)
        p.wire("Cloth.Binding",[edge(i*TAU/n) for i in range(n)],1.73,n=(6,4,3),closed=True)
        ribbon(p,[(-57,40,-22),(-43,60,-4),(-7,55,18),(5,43,32)],14,1.7,
               "Cloth.Binding",X,twist=.26,k=(19,10,4))
        ribbon(p,[(-54,41,28),(-32,64,19),(-13,61,-21),(2,39,-22)],16,1.9,
               "Cloth.Satin",X,twist=-.31,k=(19,10,4))
        if p.near:
            binding(p,lambda t:add(mouth(t*TAU),(0,2.11,0)),"Wax.Thread",.87,68)
            for i in range(7):
                t=(i-3)*.063
                c=upper(t,.37)
                p.s("Cloth.Fleece",c,(2.21,6.22,3.91),n=9,m=5)
    ribbon(p,[(-67,45,24),(-84,41,57),(-104,19,80),(-69,13,75),
        (-44,11,72),(16,14,54),(37,12.9,73)],21,1.73,"Cloth.Satin",X,
           twist=.21,lay=True,edge="Cloth.Binding",k=(19,8,3))
    if p.hi:
        ribbon(p,[(-71,43,-18),(-88,72,-36),(-67,12,-71),(-35,13,-45),
                  (-15,13,-41),(1,13,-59),(22,13,-51)],18,1.42,
               satin,X,lay=True,twist=-.3,k=(18,8,3))
    else:
        ribbon(p,[mouth(4*pi/3),(-88,98,-36),(-62,13,-70),(22,13,-51)],18,1.42,satin,X,k=4)

def p_35975861(p):  # Cast yard tap with limescale along the aerator and a seized cross handle
    p.hero=(42,19)
    p.focus((54,140,0),154,59,15)
    metal="Alloy.OldNickel"
    post=p.l("Alloy.Pitted",O,[(37,0),(41,4),(41,8),(38,12),(31,15),(26,16),(23,24),
         (21,83),(27,91),(30,99),(30,119),(26,129),(21,134),(20,149)],n=(41,21,8))
    if p.near:mottled(post,lambda x,y,z:(y-72)/71,(.59,.62,.57))
    spout=p.curve(metal,[(14,109,0),(103,105,0),(125,127,0),(124,65,0)],
                  (17.9,12.6),n=(24,12,5),k=(24,12,5))
    p.d("Alloy.Pitted",(124,62,0),16,18,n=(27,13,5))
    p.d(metal,(0,151,0),22,17,n=6)
    pivot=(0,179,0)
    p.d("Alloy.Tin",(0,167,0),9.3,26,n=(26,12,5))
    for i in range(4):
        x,z=radial(i,4,60 if p.far else 54,.31)
        c=(x,179,z)
        p.rod("Paint.Oxide",(-x*.105,179,-z*.105),c,7.7,n=(17,9,4))
        if p.hi:p.s(metal,c,(10,11,10),n=(15,7,4),m=(9,4,3))
    if p.hi:
        p.d("Alloy.Blackened",pivot,15,21,n=(22,10,4))
        p.d("China.Bone",(0,189,0),10.14,3,n=(18,9,5))
        mark(p,(0,190.52,0),"C",11,"China.Cobalt",Y,180)
        p.r(metal,(124,54,0),16.3,10.1,7,n=(28,14,5))
        p.d("Alloy.Woven",(124,52,0),11,4,n=(25,10,5))
        for y in [12,85,128]:
            p.t("Alloy.Foxed",(0,y,0),{12:37,85:23,128:25}[y],2.78,n=(24,12,5),m=(7,4,3))
        if p.near:
            for j in range(15):
                x,z=radial(j,15,14)
                p.s("Regolith.Chalk",(124+x,51.33,z),(2.1,1.29+1.02*sin(j)**2,2.26),n=8,m=4)
            for j in range(8):
                x,z=radial(j,8,37)
                p.s("Oxide.Verdigris",(x,12,z),(3,2.4,3),n=9,m=4)

def p_a25e670f(p):  # Senior paddle. Laminated maple blade, oiled grip and rough leather wrist thong
    p.hero=(15,49)
    p.focus((-159,16,0),258,-17,52)
    levels=[(-347,38,15,6),(-342,46,21,9),(-330,48,23,11),(-311,35,21,10),
            (-269,31,22,10),(-165,37,24,11),(-138,41,24,11),(-113,57,24,11),
            (-87,108,24,10),(-61,131,25,9),(239,131,25,8),(276,125,24,9),
            (289,109,22,9),(296,85,19,7),(297,73,13,4)]
    if p.far:levels=[levels[i] for i in (0,2,4,6,9,10,12,14)]
    board=p.hull("Timber.Maple",[(x,w,d,r,0,13.2) for x,w,d,r in levels],
                 X,steps=(6,3,0),crease=63)
    board.transform(lambda x,y,z:(x,max(y,.95),z))
    mottled(board,lambda x,y,z:max(0,(-x-100)/112)+max(0,x-231)/113,(.45,.4,.36))
    p.curve(LEATHER,[(-325,19,-7),(-417,21,-64),(-433,18,-5),(-427,17,14),
        (-416,14,56),(-378,12,24),(-325,13,6)],3.92,k=(27,12,5))
    if p.far:p.d(IRON,(-325,25.37,0),9,2,Y,n=6)
    if p.hi:
        grommet(p,(-325,24.32,0),8.6,Y,"Alloy.Pitted")
        for i in range(8):
            x=-284+16*i
            p.t("Timber.Incision",(x,13.2,0),16.43+.206*i,(1.24,1.42),X,n=(21,10,4),m=(7,4,3)).transform(
                lambda a,b,c:(a,13.2+(b-13.2)*.64,c))
        mark(p,(99,25.7,-5),"SENIORS",39,"Timber.Incision",Y,180,thick=.082,pitch=.91)
        if p.near:
            for j in range(4):
                chafe(p,(206-j*59,25.7,28+4*sin(j)),(64,18),Y,"Timber.Scrape",22-j*9)
            for i in range(6):
                p.rod("Timber.Incision",(35+12*i,25.69,-48),(43+i*12,25.69,-30),1.41,n=5)

def p_af4de348(p):  # Webbing lawn chair. Riveted X-frames, sagging seat and folded arm links
    p.hero=(36,17)
    p.focus((157,464,37),467,-22,28)
    tube="Metal.Dull"
    stripe="Cloth.Melon"
    for s in SIGNS:
        x=258*s
        p.wire(tube,[(x,14,236),(x,404,-153),(x,437,-179),(x,474,-194),
             (x,851,-287)],12,n=(14,8,4))
        p.rod(tube,(x-26*s,14,-236),(x-26*s,406,202),12,n=(14,7,4))
        p.slab("Timber.Handle",(s*259,588,1),(61,27,435),14)
        p.rod(tube,(s*257,397,111),(s*257,588,125),12,n=(12,6,4))
        for z in (-236,236):
            p.slab("Rubber.Fretted",(x if z>0 else x-26*s,9,z),(39,18,57),7,steps=(2,0,0))
        if p.hi:
            x=257*s
            for y,z in ((213,33),(397,110),(584,-218)):
                p.d("Alloy.Pitted",(s*243,y,z),19.9,56,X,n=(14,7,5))
                p.screw((s*271,y,z),8.9,mul(X,s))
            p.beam("Alloy.Pitted",(x,572,-164),(x,445,-178),22,9)
            p.beam("Alloy.Pitted",(x,570,121),(x,376,-98),17,6)
            chafe(p,(s*259,601.5,145),(72,25),Y,"Timber.Scrape",88)
    for y,z in ((399,198),(401,-151),(842,-284)):
        p.rod(tube,(-260,y,z),(260,y,z),13,n=(16,7,4))
    def seat(u,v):
        x=2*u-1
        return x*242,406-26*(1-x*x)*sin(pi*v),-154+358*v
    def back(u,v):
        x=2*u-1
        return 255*x,466+382*v,-187-93*v-28*(1-x*x)*sin(pi*v)
    for cloth in (seat,back):
        if p.far:
            p.skin(stripe,cloth,3,4,6)
            continue
        for j in range(7):
            color=["Cloth.Straw",stripe,"Cloth.Straw","Cloth.Olive",stripe,"Cloth.Straw",
                   "Cloth.Olive"][j]
            panel=p.skin(color,lambda u,v:cloth((j+.021+.958*u)/7,v),(13,6,3),(4,2,2),4.32)
            if p.near:mottled(panel,lambda x,y,z:.41*sin(x*.52)+.28*cos(y*.08)+.22,(.65,.58,.51))
        if p.near:
            for j in range(6):
                def warp(u,v):
                    a=cloth(u,(j+.032+.936*v)/6)
                    return add(a,mul(Y if cloth==seat else Z,4.1*sin(7*u*pi)))
                p.skin("Cloth.Straw" if j%3 else stripe,warp,4,19,3.91)
        else:
            p.skin("Cloth.Straw",lambda u,v:cloth(u,.45+.09*v),3,8,5)


def p_f9757e9d(p):  # Double enamel noodle carrier with a hooked strap, swing bail, chipped rim and foot
    p.hero=(32,16)
    p.focus((34,133,31),149,56,18)
    body="Paint.SageMilk"
    lining="Paint.Cream"
    for j in range(2):
        y=j*76
        profile=[(58,0),(62,1),(62,4),(65,7),(73,12),(76,19),(76,65),(78,68),
                 (78,74),(75,76),(72,76),(72,73)]
        if p.far:profile=[(62,0),(75,14),(76,72),(73,76)]
        tin=p.l(body if j==0 else lining,(0,y,0),profile,n=(47,22,8),
                bands={0:"Alloy.Pitted",7:"China.Ink",8:"China.Ink",9:"Alloy.Tin"})
        if p.near:
            mottled(tin,lambda x,h,z:(abs(h-37-y)-22)/16+.13*sin(x*.3),(.52,.43,.35))
            p.t("China.Ink",(0,y+73,0),76.97,2.56,n=45,m=7)
    p.l(body,O,[(77,151),(79,154),(77,158),(70,159),(54,164),(34,165)],
        n=(43,20,7),bands={0:"China.Ink"})
    p.slab("Alloy.Tin",(0,166,0),(173,5.2,23),2.5)
    for s in SIGNS:
        p.b("Alloy.OldNickel",(80*s,91,0),(7,151,23),3)
        p.d("Alloy.Pitted",(84*s,131,0),14,11,X,n=(17,9,4))
        p.screw((89*s,131,0),6.4,mul(X,s))
        if p.hi:
            p.slab("Alloy.Tin",(s*70,13,0),(26,6,23),3)
            p.b("Alloy.Blackened",(82*s,163,0),(11,14,27),3)
    p.wire("Alloy.Tin",[(-89,131,0),(-89,231,-6),(-84,247,-7),(-67,257,-8),
            (67,257,-8),(84,247,-7),(89,231,-6),(89,131,0)],3.9,n=(10,6,4))
    p.d("Resin.Polish",(0,257,-8),10.62,122,X,n=(23,11,5))
    if p.near:
        for s in SIGNS:
            p.t("Alloy.Pitted",(59*s,257,-8),9.98,1.74,X,n=19,m=6)
            p.screw((s*80,168.6,0),3.7,Y)
        for i in range(15):
            u,v=radial(i,15,75.85,.39)
            y=p.rng.choice([26,62,103,131])
            if i in (1,3,5,10):continue
            with p.group((u,y,v),Y,360*i/15+22):
                p.s("Metal.Stained",(u,y,v),(2.62,1.97,.52),n=10,m=5)

def p_c51450c0(p):  # Wire shopping cart with a nesting gate, scuffed child seat and one misaligned caster
    p.hero=(32,26)
    p.focus((328,142,194),335,27,15)
    metal="Alloy.Zinc"
    for x,z in corners(343,184):
        with p.group((x,0,z),Y,56 if x>0 and z>0 else (-6 if x>0 else 0)):
            n=p.q(22,12,6)
            p.d(GRIP,(x,64,z),65,42,Z,n,start=pi/n)
            p.b("Metal.Stained",(x-14,126,z),(51,103,61),8,steps=(1,0,0))
            if p.hi:
                # The fork is relieved around the tyre, leaving only the cheeks and crown.
                p.parts.pop()
                p.b(metal,(x-16,154,z),(62,43,62),4,steps=1)
                for s in SIGNS:
                    p.d(metal,(x,64,z+s*21),38,7,Z,n=(16,8,4))
                    p.b("Alloy.Pitted",(x-11,102,z+27*s),(37,102,10),7,roll=14,steps=1)
                    p.d("Alloy.Tin",(x,64,z+s*31),11,13,Z,n=6)
    for s in SIGNS:
        z=s*184
        path=[(389,168,z),(-318,168,z),(-365,182,z),(-379,212,z),
              (-393,381,z),(-413,851,z*1.19),(-509,993,z*1.27)]
        if p.far:path=[path[0],path[2],path[4],path[5],path[6]]
        p.wire(metal,path,16,n=(11,7,4))
        p.rod("Metal.Dull",(-220,168,z),(259,431,z),13,n=(9,6,3))
    p.rod("Paint.Garnet",(-508,994,-259),(-508,994,259),22,n=(17,9,4))
    p.slab("Metal.Grey",(0,432,0),(798,22,383),52,steps=(5,2,0))
    if p.hi:
        for i in range(p.q(8,5,2)):
            t=i/(p.q(8,5,2)-1)
            p.border(metal,(16*t,434+t*429,0),795+85*t,374+93*t,39,10 if t==1 else 5,Y,
                     n=(6,4,3),steps=(3,1,1))
        for s in SIGNS:
            for j in range(p.q(22,11,2)):
                t=2*j/(p.q(22,11,2)-1)-1
                p.rod(metal,(358*t,434,s*187),(16+400*t,863,s*233.5),4.1,n=(5,3,3),bevel=0)
            for j in range(p.q(10,4,2)):
                t=2*j/(p.q(10,4,2)-1)-1
                p.rod(metal,(397*s,434,t*151),(16+439*s,863,t*190),4.42,n=(5,3,3),bevel=0)
            p.b("Paint.Garnet",(414,854,208*s),(82,31,74),12,steps=2)
        p.slab("Paint.Garnet",(-309,641,0),(201,21,358 if p.hi else 436),12)
        p.b("Metal.Grey",(-207,744,0),(21,204,317),5)
        if p.near:
            for i in range(9):
                p.rod(metal,(-327,175,-160+i*40),(332,175,-160+i*40),6.5,8,0)
            p.rod(metal,(-320,172,-190),(-320,172,190),9,n=8)
            p.rod(metal,(329,172,-190),(329,172,190),9,n=8)
            for z in (-230,230):
                p.d("Metal.Stained",(-508,994,z),24,22,Z,n=13)
    else:
        p.hull("Alloy.Woven",[(432,795,374,39),(863,880,467,39,16,0)])
        p.slab("Paint.Garnet",(-309,641,0),(201,21,358 if p.hi else 436),12)

def p_3c0ed546(p):  # Road musician's trumpet with drawn bell, tuning bow, three pistons and a pinky hook
    p.hero=(34,21)
    p.focus((-13,115,24),191,26,22)
    tube="Alloy.Trumpet"
    profile=[(13,0),(14,46),(15,80),(20,124),(25,149),(34,167),(47,181),(65,191),
             (65,193),(48,184),(32,171),(23,151),(18,124),(12,61),(11,0)]
    if p.far:profile=[(13,0),(17,111),(28,161),(65,192),(51,193),(21,160),(13,111),(8,0)]
    horn=p.l(tube,(59,108,-25),profile,X,n=(43,19,7),loop=True,crease=62)
    mottled(horn,lambda x,y,z:(212-x)/181+.21*sin(8*y),(.6,.54,.45))
    bow=[(67,108,-25),(-203,108,-25),(-245,101,-25),(-249,64,-24),(-224,31,-20),
         (-199,26,-18),(108,26,-18),(143,34,-9),(153,54,14),(143,75,25),(122,81,28),(-219,81,28)]
    if p.far:bow=[bow[i] for i in (0,1,3,5,6,8,10,11)]
    p.wire(tube,round_bends(bow,41,p.q(6,1,1)),9,n=(14,8,4))
    p.l("Metal.Dull",(-216,81,28),[(8,0),(9,-25),(14,-39),(16,-47),(8,-47),(5,-38)],
        X,n=(22,12,6))
    for j in range(3):
        x=-59+33*j
        p.d("Alloy.OldNickel",(x,79,2),15.5,135,n=(21,10,4))
        if p.hi:
            p.d("Metal.Stained",(x,145,2),17,12,n=(16,8,4))
            p.d("Alloy.Tin",(x,152,2),5,26,n=(14,7,4))
            p.d("Paper.Cut",(x,164,2),13,6,n=(19,9,4))
            p.d("Alloy.Pitted",(x,12,2),16,13,n=(15,8,4))
            p.rod(tube,(x,70,-28),(x,70,29),8,n=(10,6,4))
            p.rod("Alloy.Tin",(x,109,-28),(x,109,2),6.1,n=(9,5,4))
    p.slab("Hide.Lining",(-26,5,3),(132,10,91),25)
    if p.hi:
        p.t("Alloy.Gilt",(251,108,-25),64,2.6,X,n=(44,18,7),m=(7,4,3))
        p.r(tube,(-101,100,28),18,13,6,Z,n=(22,11,5))
        for x in [-143,82]:
            p.rod("Alloy.Patina",(x,26,-18),(x,110,-25),5.77,n=(10,6,4))
            p.rod(tube,(x,80,-25),(x,80,28),5.77,n=(10,6,4))
        if p.near:
            for x,y,z in [(-192,108,-25),(-193,81,28),(-203,26,-18),(119,81,28),(81,108,-25)]:
                p.d("Alloy.Foxed",(x,y,z),11,15,X,n=18)
                p.t("Alloy.OldNickel",(x+5,y,z),11,1.45,X,n=18,m=6)
    else:
        p.b("Metal.Dull",(-26,81,2),(83,164,37),4)
        p.rod(tube,(-26,81,-30),(-26,81,29),6,n=4)
        p.rod(tube,(81,28,-19),(81,108,-25),7,n=4)

def p_995c4de3(p):  # A nickel ribbon microphone on its heavy cast base, with slotted shell and cloth cable
    p.hero=(25,17)
    p.focus((15,264,28),149,46,18)
    metal="Metal.Dull"
    p.l("Alloy.Blackened",O,[(80,0),(88,3),(90,7),(89,14),(81,19),(39,22),
        (33,25),(27,33),(23,38)],n=(41,19,8))
    p.d(metal,(0,90,0),13.55,132,n=(24,12,5))
    p.d("Alloy.Pitted",(0,145,0),19.47,31,n=(20,10,5))
    path=[(-69,258,0),(-69,184,0),(-63,165,0),(-48,158,0),(48,158,0),
        (63,165,0),(69,184,0),(69,258,0)]
    formed(p,"Alloy.OldNickel",path,21,9)
    p.b("Alloy.Blackened",(0,253,0),(118,169,84),36,edge=26,steps=(9,3,1))
    p.b("Alloy.Woven",(0,253,0),(104,159,88),35,edge=17,steps=(8,3,1))
    for s in SIGNS:
        p.d("Metal.Stained",(61*s,249,0),16.67,38,X,n=(24,10,4))
        if p.hi:
            p.screw((80*s,249,0),10.3,mul(X,s),metal)
            p.b(metal,(0,253,45*s),(14,152,6),6)
            for j in range(-5,6):
                y=254+12.4*j
                w=53-max(0,abs(j)-2)**2*1.71
                if p.near:
                    formed(p,metal,[(w*t,y,s*(45-12*t**8)) for t in (-1,-.92,-.8,0,.8,.92,1)],
                           5.43,5.71,Y,steps=1)
                else:p.b(metal,(0,y,42*s),(w*1.72,6,10),0,0)
            p.b(metal,(s*53,252,0),(12,123,38),5)
    if p.hi:
        p.b("Paint.Garnet",(0,223,49),(37,29,4),4)
        p.text((0,223,51.01),"ON",13,pale=True)
        p.d("Alloy.Pitted",(0,29,0),32,17,n=(23,10,4))
        if p.near:
            p.t("Metal.Stained",(0,16,0),84.6,2.74,n=41,m=7)
            flutes(p,(0,145,0),19.88,20,18,Y,"Alloy.Tin",.053)
            p.bolts(0,223,51,24,12,2.37)
    p.curve("Cloth.Fuzz",[(0,10,-76),(99,10,-138),(139,7,-25),(102,7,11)],4.6,
            n=(9,5,3),k=(22,9,4))
    p.rod("Alloy.Tin",(103,7,9),(94,7,24),6.2,n=(13,6,4))

def p_c7b3c1f3(p):  # Vacuum tube combo amplifier, woven baffle, exposed rear chassis and blistered control panel
    p.hero=(34,23)
    p.focus((113,393,104),357,25,41)
    skin="Rubber.Case"
    p.b(skin,(0,226,-10),(604,423,238),35,edge=15)
    p.b("Cloth.Grille",(0,220,111),(543,345,18),27)
    moulding(p,(0,220,121),592,391,28,31,"Resin.Moulded","Cloth.Wool",radius=31)
    p.slab("Alloy.Pitted",(0,437,47),(517,8,92),12)
    handle(p,(0,435,-62),217,63,13.2,"Hide.Charred","Metal.Stained")
    for s in SIGNS:p.slab(GRIP,(s*221,10,0),(76,21,221),13,steps=(2,1,0))
    if p.hi:
        p.b("Alloy.Blackened",(0,242,-133),(535,309,14),17)
        p.b("Metal.Dull",(0,349,-142),(512,75,18),11)
        for x in [-156,-52,52,156]:
            p.d("Alloy.Pitted",(x,303,-151),24,24,n=(17,9,4))
            p.l("Glass.Amber",(x,291,-154),[(17,-95),(24,-90),(25,-81),(25,-20),(21,2)],
                n=(17,10,4))
        p.b(skin,(0,146,-159),(555,144,29),12)
        p.bolts(0,146,-173,494,99,7,"Metal.Dull",BACK)
        for j in range(7):
            x=-172+56*j
            p.d("Resin.Polish",(x,450,43),18,24,n=(16,8,5))
            if p.near:
                p.slab("Paper.Cut",(x,462,51),(2.3,1.1,14),0,0,roll=15*j)
                p.ticks((x,441,43),23,11,255,IVORY,Y)
        p.d(VERMILION,(226,443,42),10,9,n=(16,9,4))
        p.r("Alloy.OldNickel",(-229,441,43),11,5,6,n=(17,8,5))
        if p.near:
            for x in (-244,244):
                p.screw((x,71,120),5.4)
                p.screw((x,331,120),5.4)
            p.b("Alloy.OldNickel",(168,342,121),(143,41,3.4),6)
            p.text((168,342,122.8),"TUBE 12",17)
            p.bolts(0,220,124.8,557,357,6.12)
            rubs(p,(171,441,75),(135,22),"Alloy.File",Y,-4)
    else:p.b(skin,(0,226,-142),(520,303,64),5)

def p_bf045115(p):  # Dogged brass porthole with salt streaks, rubber gasket, hinge and reflection in the pane
    p.hero=(33,23)
    p.focus((139,193,59),214,39,8)
    metal="Alloy.Foxed"
    y=203
    p.r("Alloy.Pitted",(0,y,-24),206,147,44,Z,n=(60,28,12),start=pi/p.q(60,28,12))
    p.r("Paint.Green",(0,y,6),184,139,33,Z,n=(54,23,11))
    p.d("Crystal.Optical",(0,y,16),146,27,Z,n=(54,24,11))
    if p.hi:
        p.t("Rubber.Fretted",(0,y,29),144.3,7,Z,n=(52,23,8),m=(8,4,3))
        p.r(metal,(0,y,35),170,142,21,Z,n=(54,24,9))
        for i in range(12):
            x,h=radial(i,12,191,pi/12)
            p.d("Alloy.OldNickel",(x,y+h,0),9,12,Z,n=6)
        for i in (0,3,6):
            x,h=radial(i,12,173)
            with p.group((x,y+h,0),Z,-30*i):
                p.b("Alloy.Pitted",(x,y+h,31),(32,63,23),7,steps=1)
                p.d(metal,(x,y+h,53),12.1,44,Z,n=(15,8,4))
                p.b("Metal.Dull",(x,y+h,72),(64,13,19),5,roll=17,steps=2)
        hinge(p,(-163,y,36),75,129,"Alloy.Pitted")
        if p.near:
            tarnish(p,(0,y,45.5),157,Z,"Oxide.Verdigris",.6,32)
            p.t("Alloy.Foxed",(0,y,-44),168,4.2,Z,n=46,m=6)
    else:
        p.r(metal,(0,y,37),168,143,30,Z,n=9)
        p.b("Metal.Dull",(172,y,38),(36,42,85),2)


def p_1ad3edda(p):  # A battered student electric guitar with an offset waist, six strings and staggered tuners
    p.hero=(19,48)
    p.focus((-73,44,-7),324,-18,49)
    outline=[(-436,6),(-425,-74),(-383,-134),(-297,-163),(-211,-147),(-116,-109),
        (-26,-132),(20,-128),(42,-92),(-4,-65),(-31,-36),(-25,10),(17,63),
        (108,91),(98,128),(28,149),(-92,122),(-167,139),(-293,177),
        (-391,134),(-431,73)]
    body=cutout(p,[(-x,z) for x,z in outline],"Paint.Garnet",23,46,.028,steps=(6,2,1),
                axis=Y,binding="Timber.Handle")
    mottled(body,lambda x,y,z:(x+350)/410+.13*sin(.31*z),(.73,.69,.61))
    p.hull("Timber.Handle",[(-57,68,39,17,0,30),(36,59,30,14,0,36),
           (381,44,26,12,0,38),(412,51,25,11,0,36)],X,steps=(5,2,0))
    p.hull("Timber.Fingerboard",[(-51,62,8,3,0,50),(392,44,8,3,0,50)],X)
    head=[(380,-18),(415,-30),(511,-39),(548,-27),(553,-3),(528,14),(472,11),(398,22)]
    cutout(p,[(-x,z) for x,z in head],"Timber.Birch",37,21,.039,(4,2,1),Y)
    p.slab("Alloy.Tin",(-237,52,0),(45,14,87),7)
    if not p.near:p.slab("Alloy.Pitted",(-71,-.92,0),(56,3.92,69),7)
    if p.hi:
        guard=[(-267,-29),(-135,-63),(-28,-71),(-24,-19),(-30,27),(27,101),(-45,99),
               (-136,77),(-236,107),(-293,77)]
        cutout(p,[(-x,z) for x,z in guard],"Resin.Moulded",46.55,3,.021,(3,2,1),Y)
        for x in (-175,-85):
            p.slab("Paint.Cream",(x,51,0),(29,11,78),8)
            if p.near:
                for i in range(6):p.d("Alloy.Pitted",(x,56.61,-27.5+i*11),3.41,1.43,n=10)
        for x,z in [(-232,84),(-179,65)]:
            p.d("Resin.Polish",(x,54,z),16,16,n=(19,9,4))
            p.d("Paint.Cream",(x,61,z),12,3,n=(15,7,4))
        for i in range(21):
            x=392-628*(1-2**(-i/12))
            w=22+.019*(392-x)
            p.rod("Alloy.File",(x,54,-w),(x,54,w),1.31,n=(7,4,3),bevel=0)
            if p.near and i in (3,5,7,9,12,15):
                p.d("Paper.Cut",(x+11,54,0),4,1,n=12)
        for j in range(6):
            x=413+22.3*j
            p.d("Metal.Dull",(x,45,-12),6.31,28,n=(13,7,4))
            p.rod("Metal.Dull",(x,34,-23),(x,34,-49),3.25,n=(9,5,3))
            p.b("Alloy.Tin",(x,34,-50),(16,16,9),5,steps=1)
            if p.near:
                z=-28.5+11.4*j
                p.wire("Alloy.File",[(-253,59,z),(-230,60,z),(392,57,z*.66),(x,54,-12)],
                       .53+j*.067,n=5)
        if p.near:
            p.slab("Paper.Cut",(390,55,0),(6,4,44),1)
            p.slab("Alloy.Pitted",(-71,-.81,0),(56,3.62,69),7)
            p.bolts(-71,-2.6,0,35,47,4,"Alloy.OldNickel",(0,-1,0))
            chafe(p,(-327,46,74),(93,38),Y,"Timber.Scrape",-21)
            rubs(p,(-149,48.05,46),(64,19),"Dust.Seam",Y,21,13)
    else:
        p.slab(INK,(-124,51,0),(127,25,76),8)
        p.slab("Alloy.Tin",(461,42,-28),(132,34,48),3)

def p_dc6151fb(p):  # Twin-lever corkscrew with toothed shoulders, true winding helix and bell mouth
    p.hero=(23,16)
    p.focus((0,117,14),119,-23,15)
    metal="Metal.Dull"
    p.r(metal,(0,9,0),24,19,18,Y,n=(35,16,7))
    for s in SIGNS:
        p.beam("Alloy.OldNickel",(21*s,14,0),(17*s,108,0),8,16)
        with p.group((23*s,107,0),Z,s*39):
            p.hull(metal,[(5,11,12,5,s*29,0),(9,18,19,7,s*29,0),(41,13,16,6,s*29,0),
                   (86,9,12,4,s*24,0),(103,15,17,6,s*23,0)],steps=(3,1,0))
            p.d("Alloy.Pitted",(s*23,107,0),16,20,Z,n=(26,11,5))
            if p.hi:
                p.d("Alloy.File",(s*23,107,0),7,24,Z,n=(19,8,4))
                p.screw((s*23,107,12),4.1,Z)
                if p.near:
                    for i in range(8):
                        a=(i-3.5)*.34
                        p.b(metal,(s*(23-16*cos(a)),107+16*sin(a),0),(4,4,13),.7,
                            roll=-s*a*180/pi,steps=1)
    p.d("Alloy.Tin",(0,98,0),14.3,54,n=(26,11,6))
    p.d("Alloy.Pitted",(0,126,0),9,77,n=(21,11,5))
    p.r("Alloy.OldNickel",(0,179,0),22,14,12,Z,n=(32,14,7))
    if p.hi:
        p.d("Alloy.Pitted",(0,74,0),20,13,n=(27,11,6))
        for i in range(5):
            p.t("Alloy.OldNickel",(0,127+6*i,0),9.15,1.64,n=(16,9,4),m=(6,4,3))
        k=p.q(135,53,11)
        coil=[(6.41*sin(10*pi*i/k),67-59*i/k,6.41*cos(10*pi*i/k)) for i in range(k+1)]
        p.wire("Alloy.Blackened",coil,[1.97*(1-.81*(i/k)**18) for i in range(k+1)],n=(9,5,3))
        p.rod("Alloy.Blackened",(0,77,0),coil[0],2.16,n=(13,8,3))
    else:p.rod(IRON,(0,73,0),(0,8,0),4.71,n=4)


def p_cede8870(p):  # Marine sextant with a graduated arc, tangent screw, sight tube and smoked filters
    p.hero=(25,47)
    p.focus((88,41,114),174,-12,42)
    metal="Alloy.Blackened"
    def arc(theta,r,y):
        a=radians(theta)
        return r*sin(a),y,r*cos(a)-107
    def limb(v,u):
        return arc(123*u-61.5,182+47*v,25)
    p.skin(metal,limb,3,(39,18,7),11)
    for a in (-58,0,58):
        p.beam(metal,(0,25,-107),arc(a,204,25),18,14)
        p.d("Alloy.Foxed",arc(a,201,13),9.7,26,n=(14,8,4))
    p.d("Alloy.Pitted",(0,26,-107),29,22,n=(26,12,6))
    with p.group((0,0,-107),Y,24):
        p.slab("Alloy.Patina",(0,38,4),(23,13,238),6)
        p.slab(metal,(0,46,100),(72,19,48),6)
        p.d("Alloy.OldNickel",(17,52,128),9,65,X,n=(17,9,5))
        if p.hi:
            p.d("Alloy.Foxed",(0,48,-107),17,23,n=(23,11,4))
            p.screw((0,60,-107),8,Y)
            p.border("Alloy.Tin",(0,55.6,98),56,31,5,1.55,Y,n=(6,4,3))
    p.b(metal,(-91,53,-49),(27,49,31),7)
    p.d("Alloy.Foxed",(-92,81,-46),18,161,Z,n=(23,12,5))
    if p.far:p.b(metal,(-91,72,-49),(37,73,31),3)
    if p.hi:
        lens(p,(-92,81,31),19,41,Z,metal,LENS,"Alloy.Patina")
        p.d(GRIP,(-92,81,-126),21,27,Z,n=(25,10,4))
        p.b(metal,(0,68,-107),(46,44,13),4,roll=0)
        p.b(MIRROR,(0,68,-100),(38,38,5),4)
        p.b(metal,(86,55,-54),(19,57,24),3)
        for i in range(3):
            p.r("Alloy.OldNickel",(87,85,-61+i*9),24,19,4,Z,n=(22,11,5))
            p.d([GLASS,BOTTLE,"Glass.Amber"][i],(87,85,-61+i*9),19.7,3.5,Z,n=(22,9,4))
        p.skin("Alloy.Tin",lambda u,v:arc(120*u-60,201+21*v,30.67),3,(52,23,6),1.46)
        if p.near:
            for i in range(0,121,2):
                a=i-60
                h=15 if i%10==0 else 10 if i%5==0 else 6
                p.b(INK,arc(a,220-h/2,31.4),(1.04,h,.69),0,0,axis=Y,roll=a)
                if i%10==0:p.text(arc(a,194,30.52),str(i),6.82,Y,pale=True,roll=180+a)

def p_4b86474d(p):  # Dental operating light with oval reflector, swivel fork and a pair of sterile grips
    p.hero=(30,17)
    p.focus((102,335,91),231,39,11)
    shell="Paint.Cream"
    p.l("Metal.Grey",O,[(79,0),(85,6),(85,13),(81,20),(58,25),(34,29),(28,45)],
        n=(39,17,8))
    p.rod("Metal.Dull",(0,32,-4),(0,205,-37),21,n=(27,13,5))
    p.d("Alloy.Pitted",(0,204,-37),37,63,X,n=(25,11,6))
    p.wire(shell,[(-195,348,0),(-195,248,-19),(-179,224,-24),
             (-142,215,-31),(142,215,-31),(179,224,-24),(195,248,-19),
             (195,348,0)],13,n=(13,7,4))
    with p.group((0,348,0),X,16):
        p.hull(shell,[(-102,137,106,50,0,348),(-93,236,149,68,0,348),
              (-62,317,191,88,0,348),(-27,354,207,96,0,348),(25,353,204,96,0,348),
              (48,341,192,93,0,348)],Z,steps=(10,4,1))
        p.b("Glass.Opal",(0,348,52),(322,170,21),69,edge=9,steps=(10,3,1))
        if p.hi:
            p.border("Alloy.Tin",(0,348,56),325,177,74,7,n=(8,5,3),steps=(9,3,1))
            p.s("Glass.Silvered",(0,348,62),(51,43,23),n=(28,13,6),m=(15,8,4))
            for s in SIGNS:
                p.rod("Alloy.Tin",(36*s,348,75),(154*s,348,56),4.24,n=(10,6,4))
                p.wire("Glass.Milk",[(s*132,387,45),(s*169,394,101),(s*188,387,122),
                        (s*192,307,122),(s*176,301,104),(s*137,309,36)],9.86,n=(14,7,4))
                p.screw((s*153,348,62),6,Z)
            grille(p,(0,348,-101.4),85,62,7,INK,BACK)
    for s in SIGNS:
        p.d("Metal.Stained",(s*190,348,0),27,49,X,n=(19,9,4))
        p.screw((s*214,348,0),10,mul(X,s))
        if p.far:p.rod("Glass.Milk",(s*139,344,37),(s*192,307,121),10,n=4)
    if p.far:p.rod(GRIP,(0,203,-51),(12,311,-133),8,n=4)
    else:
        p.curve("Rubber.Fretted",[(3,219,-47),(82,213,-153),(65,385,-135),(21,354,-85)],6.1)
        if p.near:p.t("Metal.Dull",(0,21,0),71,2.31,n=31,m=7)

def p_9ce49aee(p):  # Conductor's baton, hand-turned cork grip and an open velvet-lined travelling sleeve
    p.hero=(13,48)
    p.focus((-119,21,0),169,-28,31)
    p.slab("Hide.Charred",(0,8,0),(464,16,61),18)
    p.slab("Cloth.Fuzz",(0,17,0),(457,8,54),16)
    p.slab("Cloth.Plum",(1,21,0),(451,3,48),15)
    p.border("Hide.Lining",(0,18,0),456,53,16,3.6,Y,n=(9,5,3),steps=(8,3,1))
    p.l("Timber.Birch",(-135,31,0),[(4.11,0),(3.41,103),(2.2,251),(1.33,344),(.42,349)],
        X,n=(23,10,5))
    cork=p.l("Skin.Russet",(-211,31,0),[(4,0),(8,4),(10.1,11),(11.1,29),
             (9.42,46),(6.37,61),(7.42,68),(6.52,78)],X,n=(32,13,5))
    mottled(cork,lambda x,y,z:.5+.34*sin(x*.11+.51*y),(.63,.48,.37))
    if p.hi:
        p.d("Metal.Dull",(-134,31,0),7,8,X,n=(31,14,4))
        for x in [87,185]:
            p.slab("Cloth.Fuzz",(x,23.61,0),(12,10.4,44),4)
        for s in SIGNS:
            p.slab("Cloth.Wool",(s*84,27,0),(14,11,43),4)
            p.slab("Cloth.Plum",(s*84,34,0),(12,5,29),2)
            binding(p,lambda t:(-211+t*422,21.44,s*25.73),"Wax.Thread",.67,47)
        if p.near:
            p.t("Alloy.OldNickel",(-142,31,0),6.97,1.27,X,n=23,m=6)
            for j in range(4):
                p.t("Skin.RussetEye",(-187+j*8,31,0),10.47-j*.35,.67,X,n=23,m=5)
    else:p.slab("Cloth.Fuzz",(104,25,0),(21,11,36),4)

def p_6cf50bf0(p):  # Roof light cast in a sloped housing, with rubber mounts and a pair of feed wires
    p.hero=(28,18)
    p.focus((114,79,51),198,43,26)
    shell="Paint.Ochre"
    p.slab("Rubber.Fretted",(0,12,0),(392,24,146),39)
    p.slab("Paint.Asphalt",(0,29,0),(407,24,159),36)
    p.hull(shell,[(34,399,152,33),(53,392,143,29),(129,344,95,26),(147,315,77,27),
                  (153,284,62,22)],steps=(7,3,0))
    for s in SIGNS:
        with p.group((0,93,53*s),X,-17*s):
            p.b("Glass.Opal",(0,93,62*s),(292,95,15),15)
            if p.hi:
                p.border("Rubber.Soot",(0,93,69.53*s),291,94,15,4.27,n=(7,4,3),steps=(5,2,1))
                imprint(p,(0,93,69.58*s),"TAXI",58,INK,mul(Z,s),0,.155,1.02)
                p.bolts(0,93,69.5*s,262,61,4.5,"Alloy.Pitted",mul(Z,s))
    if p.hi:
        p.curve(GRIP,[(-159,23,-53),(-241,7,-70),(-239,12,-102),(-162,9,-94)],4.23)
        p.b("Resin.Moulded",(-164,9,-94),(31,14,18),3)
        for s in SIGNS:
            p.d("Alloy.OldNickel",(s*181,63,0),13,38,X,n=(20,9,4))
            p.screw((s*200,63,0),7,mul(X,s))
            if p.near:
                p.slab("Metal.Stained",(s*153,1.7,0),(43,3.8,96),9)
                p.t("Alloy.Blackened",(s*198,63,0),12.3,2.1,X,n=20,m=6)
        if p.near:rubs(p,(-84,153,11),(94,23),"Alloy.Bare",Y,-12,15)
    else:p.wire(GRIP,[(-159,23,-53),(-220,7,-94),(-162,9,-94)],5,n=4)

def p_ac21d09c(p):  # Hotel counter bell. A polished plunger and bell skirt over an oxblood plinth
    p.hero=(28,19)
    p.focus((0,74,13),95,25,31)
    p.l("Paint.Garnet",O,[(52,0),(58,2),(61,5),(61,11),(58,14),(54,15),(52,21),(46,23)],
        n=(52,24,8))
    p.d("Alloy.Pitted",(0,34,0),13,36,n=(23,11,4))
    prof=[(55,25),(56,26),(56,29),(54,32),(53,40),(51,48),(46,58),(40,64),(31,70),
          (21,74),(10,76),(8,76),(8,71),(25,68),(38,61),(48,47),(51,27)]
    if p.far:prof=[(55,25),(51,47),(39,65),(9,76),(8,70),(45,47),(50,26)]
    cap=p.l("Alloy.Patina",O,prof,n=(67,27,9),loop=True,crease=62)
    mottled(cap,lambda x,y,z:.44+.45*cos(atan2(z,x)*3)+.12*sin(x),(.55,.42,.29))
    p.d("Metal.Stained",(0,62,0),7.14,64,n=(26,11,4))
    p.l("Alloy.Trumpet",O,[(9,88),(13,90),(14,93),(13,96),(10,98)],n=(36,16,6))
    if p.far:p.d("Alloy.Pitted",(0,74,0),13,9,n=6)
    if p.hi:
        p.t("Alloy.Trumpet",(0,27,0),55,1.87,n=(52,24,6),m=(8,5,3))
        p.t("Alloy.Foxed",(0,14,0),56,1.53,n=(47,17,6),m=(7,5,3))
        p.r("Alloy.Pitted",(0,76,0),12,6.8,6,n=(27,13,5))
        p.d("Rubber.Fretted",(0,.05,0),49,1.3,n=(37,16,6))
        if p.near:
            for i in range(6):
                u,v=radial(i,6,38)
                p.screw((u,-.63,v),3.13,(0,-1,0))
            p.d("Alloy.File",(0,97.81,0),8.4,1,n=24)
            rubs(p,(3,98.31,1),(6,4),"Alloy.Bare",Y,29)


def p_537b72b3(p):  # Dented preserve tin with a rolled double seam, scored lid and torn sugar-paper band
    p.hero=(28,32)
    p.focus((6,99,26),93,-17,48)
    steel="Alloy.OldNickel"
    profile=[(35,1),(40,0),(43,0),(44,3),(43,6),(41.8,9),(42,104),(44,107),
             (44,110),(43,112),(40,112),(39,110),(38,108)]
    if p.hi:profile[6:6]=[(42,12+88*i/10) for i in range(11)]
    can=p.l(steel,O,profile if p.hi else [(41,0),(44,3),(42,11),(42,105),(44,111),(38,109)],
            n=(56,20,11))
    def dent(x,y,z):
        d=1-.102*max(0,1-((y-65)/32)**2-((x+29)/17)**2)**2*max(0,z/39)
        return x*d,y,z*d
    can.transform(dent)
    if p.hi:
        for i in range(3):
            p.t("Alloy.Pitted",(0,108,0),13+10*i,.91,n=(41,18,6),m=(7,4,3))
        for h in [4,109]:
            p.t("Alloy.Foxed",(0,h,0),43.5,1.41,n=(47,19,6),m=(7,4,3))
        start=len(p.parts)
        def strip(u,v):
            q=6.17*(u-.5)
            r=42.28+12*max(0,(u-.94)/.06)**2*v
            return (r*sin(q),12+88*v+(1.16+2.1*u)*sin(63*u+v)*v**6,r*cos(q))
        wrapper=p.skin("Paper.Return",strip,(11,9,3),(68,24,8),.6,edge="Paper.Cut")
        for y in (28,85):
            p.skin("Paper.Ruby",lambda u,v:(42.77*sin((u-.5)*5.1),y+5*v,
                    42.77*cos((u-.5)*5.1)),2,(49,22,5),.64)
        if p.near:
            for part in p.parts[start:]:part.transform(dent)
            with surface_print(p,wrapper,0):
                imprint(p,(3,65,.08),"FRUIT",11.8,"Pigment.Print",Z,0,.157)
                imprint(p,(4,47,.046),"400 G",7.5,INK,Z,0)
            for j in range(3):
                a=(-8+j*6,108,27-j)
                scar(p,a,14,2.48,"Alloy.File",Y,63)
            tarnish(p,(0,108,0),36,Y,"Oxide.Crust",.73,13)
        else:
            for part in p.parts[start:]:part.transform(dent)
    else:
        p.d(KRAFT,(0,55,0),43,88,n=12)
        p.b("Paper.Return",(6,70,-48),(15,51,14),3)

def p_26c2d265(p):  # A waterlogged steel box with folded corners, soil trapped in the hinge and a locked hasp
    p.hero=(33,24)
    p.focus((14,81,84),151,21,26)
    case="Metal.Stained"
    p.b(case,(0,46,0),(267,92,175),8,edge=4)
    p.b("Alloy.Blackened",(0,91,0),(268,6,176),6)
    p.b("Alloy.Pitted",(0,108,0),(276,33,183),7)
    p.slab("Metal.Stained",(0,125,0),(262,9,166),9)
    if p.hi:
        p.border("Alloy.Foxed",(0,129,0),246,147,12,3,Y,7)
        p.b("Oxide.Wash",(0,84,89),(41,47,9),7)
        p.b("Alloy.Foxed",(0,75,96),(26,56,6),5)
        p.d("Alloy.Pitted",(0,96,98),6,39,X,n=(16,9,4))
        p.r("Metal.Dull",(0,63,102),8.45,4.7,7,X,n=(21,12,4))
        p.bolts(0,75,99,17,43,2.94,IRON)
        for s in SIGNS:
            with p.group((s*83,91,-90),Z,90):
                hinge(p,(s*83,91,-90),41,44,RUST,BACK)
            p.b(case,(s*129,43,86),(13,86,8),3)
            p.b(case,(s*132,43,65),(8,86,48),3)
            if p.near:
                for j in range(3):
                    p.screw((s*129,15+27*j,90),4.2,Z,"Alloy.Pitted")
                    tarnish(p,(s*129,15+27*j,90),4.76,Z,"Oxide.Crust",.93,4)
                for j in range(18):
                    x=s*(120-j*4.81)
                    p.s("Earth.Humus",(x,4.51+3.45*cos(j),87.41),(5,2.3,1.31),
                        n=8,m=4,warp=.043)
        chafe(p,(29,129.5,-36),(111,26),Y,"Alloy.File",-19)
    else:
        p.b(RUST,(0,84,93),(42,56,26),4)


def p_61020293(p):  # Yard swing, twisted sisal rope tied through a worn tyre and around a forked limb
    p.hero=(18,14)
    p.focus((223,976,26),961,29,7)
    bark="Bark.Oak"
    p.hull("Earth.Humus",[(0,1280,830,276,-328,0),(68,1340,813,233,-328,0),
           (132,1152,713,315,-328,0)],steps=(7,3,0))
    trunk=[(-683,88,0),(-727,551,23),(-711,1143,37),(-668,1762,30),
           (-595,2182,7),(-651,2783,8)]
    timber=p.wire("Bark.Oak",trunk,[232,172,156,149,121,107],n=(27,13,6))
    limb=p.curve("Bark.Sapling",[(-662,1898,10),(-403,2200,-23),(243,2161,0),
                (803,2360,0)],(149,61),n=(24,12,5),k=(24,11,4))
    timber.transform(lambda x,y,z:(x+3*sin(z*.033+1.3),y,z+3*cos(x*.041+.8)))
    if p.near:
        for i in range(8):
            u,v=radial(i,9,141)
            p.curve(bark,[(-670+u*.91,1660,37+v*.91),(-672+u,1120,25+v),
                   (-712+u,227,17+v),(-713+u*1.6,104,v*1.55)],(16,44),n=6,k=9)
    if p.hi:
        p.curve(bark,[(-477,2114,17),(-492,2315,17),(-383,2488,32),(-304,2602,-36)],
                (76,23),n=(12,7,4),k=(13,7,3))
    if p.near:
        for j in range(4):
            x,z=-377+23*j,147+42*sin(j*4)
            p.leaf((x,104,z),(x+77*sin(j),194+63*sin(j*3)**2,z+27),27,16,vein=False)
    wheel=(248,681,0)
    section=[(221,-79),(243,-96),(284,-89),(318,-73),(330,-43),(330,49),(311,79),
             (276,94),(234,91),(207,72),(194,59),(194,40),(219,18),(222,-41),
             (195,-54),(195,-71)]
    if p.far:section=[(208,-75),(320,-75),(320,75),(208,75)]
    p.l("Rubber.Fretted",wheel,section,Z,n=(46,23,11),loop=True)
    # Sling passes through the upper opening, with both ends knotted above the branch.
    path=[(245,2066,-82),(240,1273,-74),(243,933,-103),(246,870,-61),
          (249,866,66),(250,924,111),(250,1130,65),(253,2193,98),
          (251,2315,59),(250,2329,-39),(245,2215,-105)]
    p.wire("Flora.Bast",round_bends(path,74,p.q(5,1,1)),17,n=(10,5,3),closed=True)
    if p.hi:
        for z in (-85,85):
            p.t("Rubber.Soot",add(wheel,(0,0,z)),256,10,Z,n=(33,17,6),m=(5,4,3))
        for i in range(p.q(34,18,6)):
            a=i*TAU/p.q(34,18,6)
            x,y=328*sin(a)+248,681+328*cos(a)
            p.b(GRIP,(x,y,0),(33,16,98),4,roll=-a*180/pi,steps=(1,0,0))
        for j in range(5):
            p.t("Cloth.Straw",(250,1105+26*j,0),69,17,n=(14,8,4),m=(5,4,3))
        p.s(bark,(-553,144,79),(137,88,142),n=(14,8,5),m=(7,4,3),warp=.08)

def p_c23fc366(p):  # A second-hand canister vacuum with a hooked hose and resonant metal wand
    p.hero=(31,23)
    p.focus((127,149,56),281,51,34)
    body="Paint.Sienna"
    p.l(body,(0,128,0),[(51,-221),(86,-214),(105,-188),(110,-166),(110,133),
           (107,155),(89,182),(57,194),(46,195)],X,n=(38,19,7))
    for s in SIGNS:
        p.slab("Alloy.Blackened",(0,19,s*71),(348,38,34),9)
        p.d("Alloy.Tin",(s*149,128,0),113,16,X,n=(31,16,6))
    p.d("Rubber.Fretted",(203,128,0),41,41,X,n=(26,11,5))
    hose=[(219,128,0),(416,124,0),(367,365,111),(153,316,93),
          (73,295,87),(-136,96,204),(-217,165,195)]
    p.curve("Cloth.Fuzz",hose,20,n=(14,8,4),k=(34,17,5))
    p.rod("Metal.Dull",(-212,162,195),(-329,33,195),17,n=(19,10,5))
    p.slab(GRIP,(-337,21,198),(83,42,198),12)
    if p.hi:
        p.b("Alloy.Blackened",(-223,127,0),(147,121,16),29,axis=X)
        grille(p,(-231,127,0),113,83,6,GRIP,(-1,0,0))
        handle(p,(0,234,0),197,46,11,BOOT,"Metal.Stained")
        p.b("Paint.Cream",(-6,126,110),(106,39,11),15)
        p.text((-6,126,115.6),"220 V",17)
        p.bolts(-6,126,115.5,81,12,3)
        p.d("Paint.Garnet",(113,237,0),21,19,n=(17,8,4))
        if p.near:
            for i in range(36):
                seg=0 if i<18 else 3
                t=(i%18+.61)/18
                pts=hose[seg:seg+4]
                a=bezier(*pts,t)
                axis=unit(sub(bezier(*pts,t+.007),bezier(*pts,t-.007)))
                p.d("Rubber.Fretted",a,21.3,7,axis,n=11,bevel=0)
            p.slab("Metal.Stained",(-336,4,198),(65,9,181),8)
            p.bolts(-337,42,198,45,172,4.5,"Alloy.Tin",Y)
    else:p.b(GRIP,(-225,128,0),(31,122,131),8)


def p_71366e28(p):  # Boiled potato with a split skin in a turned bowl, rim darkened by repeated washing
    p.hero=(21,41)
    p.focus((1,77,5),144,-31,39)
    wood="Timber.Beam"
    profile=[(39,3),(45,0),(53,0),(57,3),(61,7),(76,13),(96,33),(107,52),
           (108,59),(107,62),(104,63),(99,61),(97,51),(90,38),(78,27),(57,16),(41,13)]
    if p.far:profile=[(48,0),(57,1),(82,18),(106,49),(106,61),(98,61),(85,32),(43,14)]
    bowl=p.l(wood,O,profile,n=(61,29,13),bands={1:"Timber.Incision",8:"Timber.Handle",
              9:"Timber.Scrape",10:"Timber.Handle"})
    mottled(bowl,lambda x,y,z:y/78+.18*sin((x+z)*.22),(.58,.49,.39))
    if p.near:
        p.t("Timber.Scrape",(0,7,0),60,1.04,n=52,m=6)
    with p.group((0,40,0),Y,-19):
        spud=p.s("Skin.Russet",(-12,46,-1),(68,38,41),n=(41,20,9),m=(24,13,5),
                 foot=.07,warp=.061)
        def distort(x,y,z):
            return x+4.5*sin(y*.076),y+2.8*sin(x*.062+z*.014),z+5.44*cos((x+y*.6)*.051)
        spud.transform(distort)
        if p.hi:
            for j in range(6):
                x=-49+14*j
                c=(x,77.93+5*sin((j-1)*.78),.09*x+5*cos(j*2))
                p.s("Organic.Seed",c,(13.81,8.44,13.36),n=(15,8,5),m=(9,5,3),warp=.052)
            with top_print(p,spud):
                for s in SIGNS:
                    def split(u,v):
                        q=.18+.82*sin(pi*u)
                        return (-55+85*u, -1.2+q*(7.6+1.52*cos(u*27+s))*v,
                                s*(10+8.1*q+2.36*sin(17*u+s)-7.2*v*q)-1.4)
                    p.skin("Skin.Russet",split,(6,3,2),(23,10,4),1.12,edge="Skin.RussetEye")
            if p.near:
                for j in range(9):
                    c=spud.vertices[283+j*40]
                    p.s("Skin.RussetEye",c,(2.7,1.78,2.21),n=8,m=5)
        else:p.s("Organic.Seed",(-10,78,4),(44,14,15),n=7,m=4)

def p_db397b0e(p):  # A twin-channel dream viewer with padded goggles, elastic webbing and a tethered recorder
    p.hero=(33,32)
    p.focus((55,59,35),146,43,16)
    shell="Resin.Smoke"
    p.b("Hide.Charred",(0,48,-7),(207,94,51),34,14)
    p.b(shell,(0,47,23),(194,87,56),33,13)
    p.slab(GRIP,(0,5,0),(129,10,41),13)
    for s in SIGNS:
        x=45*s
        p.d("Alloy.Blackened",(x,52,53),34,21,Z,n=(31,16,6))
        p.d("Optics.Violet",(x,52,62),29,9,Z,n=(34,14,5))
        p.d("Metal.Stained",(s*99,48,-7),23,16,X,n=(21,10,4))
        if p.hi:
            p.r("Cloth.Fuzz",(x,49,-36),37,26,32,Z,n=(26,14,5))
            p.d(LENS,(x,49,-36),26,11,Z,n=(27,10,5))
            p.t("Alloy.Tin",(x,52,66),29,2.22,Z,n=(30,15,5),m=(7,4,3))
            p.screw((s*106,48,-7),6,mul(X,s))
            p.b("Alloy.Pitted",(s*91,48,-34),(15,41,15),6)
    path=[(-94,46,-29),(-105,48,-89),(-78,36,-174),(-33,32,-183),
          (49,30,-183),(98,39,-146),(101,44,-69),(95,48,-28)]
    formed(p,"Cloth.Night",round_bends(path,43,p.q(5,2,1)),37,4,Y)
    p.b("Paint.Petrol",(31,32,-185),(79,49,39),9)
    if p.hi:
        p.curve("Rubber.Soot",[(98,56,4),(173,62,-94),(102,9,-207),(45,33,-178)],
              4.37,k=(27,12,4))
        p.b("Alloy.Tin",(31,32,-204),(59,34,2),4)
        p.text((31,32,-205),"PLAY",8.51,BACK)
        for j in range(4):
            p.b(VERMILION if j==0 else GLOW,(0,35+j*10,51),(8,4,4),1.23,steps=1)
        if p.near:
            p.bolts(31,32,-205,52,27,2,IRON,BACK)
            rubs(p,(4,53,51),(23,16),"Metal.Dull",Z,37)
    else:p.wire(GRIP,[(101,48,0),(131,41,-124),(36,31,-181)],5,n=4)


def p_3abae05b(p):  # Steel snare with eight paired lugs, snare wires and a rubbed drumhead marked by dry blood
    p.hero=(29,37)
    p.focus((49,160,62),212,31,52)
    steel="Metal.Dull"
    p.d("Alloy.Blackened",(0,83,0),172,136,Y,n=(46,21,9))
    for s in SIGNS:
        p.r(steel,(0,83+s*71,0),188 if p.far else 181,169,24,Y,n=(50,21,12))
        if p.hi:p.t("Alloy.File",(0,83+s*79.7,0),176,3,Y,n=(44,16,6),m=(6,4,3))
    head=p.l("Stone.Gypsum",(0,157,0),[(171,-9),(171,0),(163,1),(133,1),
             (84,1),(57,1),(26,1),(11,1)] if p.near else [(171,-9),(171,1)],n=(52,19,8))
    mottled(head,lambda x,y,z:1.1-hypot(x-14,z+23)/118+.11*sin(x*.63),(.6,.58,.56))
    p.d("Cloth.Soft",(0,12,0),171,9,n=(39,14,8))
    if p.hi:
        for i in range(8):
            a=TAU*i/8+.13
            x,z=176.5*sin(a),176.5*cos(a)
            with p.group((x,83,z),Y,a*180/pi):
                p.b(steel,(x,83,z),(28,54,24),7,steps=(2,0,0))
                p.d("Alloy.OldNickel",(x,83,z+6),4.6,146,n=(10,5,4))
                for h in (15,152):
                    p.d("Metal.Grey",(x,h,z+5),8,17,n=(9,5,4))
                    if p.near:p.d("Alloy.File",(x,h+8,z+5),5.79,9,n=6)
        for s in SIGNS:
            p.b("Alloy.Pitted",(0,29,173*s),(66,58,29),7,steps=(2,1,0))
            p.bolts(0,30,187.5*s,42,29,5,SATIN,mul(Z,s))
        if p.near:
            for i in range(-8,9):
                p.rod("Alloy.Tin",(3*i,5,-167),(3*i,5,167),1.21,n=5,bevel=0)
            for j in range(22):
                x=67+41*sin(5*j)*p.rng.random()
                z=71+47*cos(7*j)*p.rng.random()
                w=1.37 if j>6 else 4.87
                p.s("Pigment.Print" if j%3 else "Paint.Garnet",(x,158.09,z),
                    (w*1.36,.25,w),n=9,m=4,warp=.061)
            rubs(p,(12,158,-14),(82,43),"Dust.Talc",Y,53,16)

def p_9b58cba6(p):  # Strap-down roof rack. The folded road map is caught under the load strap by the buckle
    p.hero=(24,39)
    p.focus((92,209,11),631,23,57)
    metal="Metal.Grey"
    for x,z in corners(462,313):
        p.slab(GRIP,(x,14,z),(145,28,123),19)
        p.hull("Alloy.Pitted",[(23,128,98,15,x,z),(42,113,88,13,x,z),
               (102,64,68,10,x,z),(127,69,74,10,x,z)],steps=(2,0,0))
        if p.hi:
            p.screw((x,50,z+(42 if z>0 else -42)),11,Z if z>0 else BACK)
            p.b(metal,(x,114,z),(121,51,71),11,steps=(2,0,0))
    for s in SIGNS:
        p.b("Metal.Dull",(0,122,s*313),(1188,32,53),14)
        p.b(metal,(s*549,161,0),(44,51,806),14)
        if p.hi:
            for z in (-313,313):p.screw((534*s,186.5,z),8,Y)
    for j in range(5 if p.hi else 3):
        x=(j-(2 if p.hi else 1))*(193 if p.hi else 322)
        p.b("Alloy.Zinc",(x,154,0),(49,38,789),12,steps=(3,1,0))
    p.border(metal,(0,226,0),1147,819,94,17,Y,n=(10,5,3),steps=(8,3,1))
    for x,z in corners(557,295):p.rod(metal,(x,159,z),(x,225,z),15,n=(13,6,3))
    with p.group(O,Y,-8):
        p.slab("Paper.Return",(0,180,0),(528,17,402),8)
        p.slab(STAIN,(0,190,0),(516,8,390),4)
        if p.hi:
            for k in range(6):
                p.rod(KRAFT,(-214+k*82,194,-190),(-214+k*82,194,190),1.4,n=(6,4,3))
            for j in range(6):
                controls=[(-241,194,-151+41*j),(-172,194,97-23*j),
                         (154,194,-181+51*j),(243,194,-74+47*j)]
                p.curve(["Paper.Teal","Paper.Ruby","Wax.Thread"][j%3],controls,
                       2.93 if j==0 else 1.86,n=(6,4,3),k=(18,9,4))
            imprint(p,(87,194,142),"SUR",32,INK,Y)
            p.r("Pigment.Print",(-119,194,-78),31,26,2.42,Y,n=(32,13,6))
            p.d(RED,(-116,195,-81),6,4,n=(12,6,4))
    path=[(-396,152,18),(-391,183,18),(-293,196,18),(311,196,18),
          (390,184,18),(399,153,18)]
    formed(p,"Cloth.Olive",path,45,7,across=Z)
    if p.hi:
        p.border("Alloy.Pitted",(46,203,17),61,60,9,6,Y,n=(7,4,3),steps=(4,1,0))
        p.slab(GUN,(41,202,17),(37,12,53),6)
        p.bolts(41,208,17,22,36,4.5,"Alloy.Tin",Y)
