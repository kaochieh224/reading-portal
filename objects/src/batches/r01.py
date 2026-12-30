"""First review. Rebuild the silhouettes and isolate surface changes from untouched props."""
from retouch import *
from batches import b05,b07,b08,b09,b11,b12,b13,b14,b15


def wick(p,x,y,r,h,bend,drift):
    """Soot-free blue base, hot yellow mantle and translucent wind-bent tip."""
    p.parts[:]=[k for k in p.parts if k.mat not in ("Light.Flame","Light.NeonMilk")]
    samples=[(.24,0),(.55,.045),(.84,.116),(.97,.19),(1,.25),(.96,.33),
             (.81,.436),(.59,.56),(.4,.67),(.24,.79),(.12,.905),(.03,1)]
    if p.mid:samples=[samples[j] for j in [0,2,4,6,9,11]]
    if p.far:samples=[(.3,0),(1,.25),(.06,1)]
    f=p.l("Light.Wick",(x,y,0),[(a*r,b*h) for a,b in samples],n=(15,10,5),
          uv=[.993-b*.986 for a,b in samples],crease=78)
    def lean(u,v,w):
        t=(v-y)/h
        return (u+r*(t*t*bend+drift*sin(t*6)*t),v,w*(.86+.11*sin(t*8))+.25*r*t*t)
    f.transform(lean)
    if p.near:
        p.l("Flora.Bast",(x,y-.18*h,0),[(r*.12,0),(r*.1,h*.21),(r*.058,h*.275)],n=9).transform(
            lambda a,b,c:(a+.074*r*sin(8*(b-y)/h),b,c))


def p_08df3338(p):
    b08.p_08df3338(p)
    satin(p)
    p.stock.update({PIT:ANTHRACITE,INOX:EDGE})
    wick(p,-4.2,52.3,4.25,24.2,.74,-.19)
    if p.near:
        for s in SIGNS:
            p.d(EDGE,(-19.3,38,s*6.31),2.28,1.94,Z,16,bevel=.18)
        p.b(ANTHRACITE,(0,2.9,7.01),(26,.24,.11),.1,steps=1)
        rubs(p,(7,6.7,7),(10,2.8),EDGE,Z,-31,5)
    p.focus((-1,53,1),46,31,21)


def p_fbd4cae3(p):
    b11.p_fbd4cae3(p)
    wick(p,0,183.4,8.8,43,-.33,.37)


def p_1dcdd033(p):
    b11.p_1dcdd033(p)
    wick(p,0,81.8,13.6,69,.35,-.45)
    if p.near:
        p.r(ANTHRACITE,(0,83,0),10,4.9,3,n=19)
        p.d("Flora.Bast",(0,83,0),4.22,6,n=14)
    p.focus((0,123,5),171,-24,14)


def p_b74fa35e(p):
    b08.p_b74fa35e(p)
    satin(p)
    p.stock.update({"Resin.Polish":MEDICAL,"Resin.Moulded":"Resin.Graphite","Paint.Asphalt":MEDICAL,
                    "Rubber.Soot":ABS,"Rubber.Fretted":"Rubber.Charcoal",PIT:ANTHRACITE})
    if p.hi:
        p.slab(ABS,(-27.6,10.49,8),(6.22,.94,8.7),2.4)
    if p.near:
        # Recessed service pin, strain relief and graded moulding scuffs.
        p.d(ABS,(-24.9,10.44,19.6),1.32,.42,n=17)
        p.d("Glass.Signal",(-24.9,10.65,19.6),.79,.14,n=13)
        for j in range(3):
            p.d(ABS,(28,3.53,-10.58-j*1.06),1.94,.57,Z,n=16)
        rubs(p,(-28,10.72,1),(5,2),MEDICAL,Y,44,4)
    p.focus((-25,9,4),43,-39,56)


def p_eb21c183(p):
    b09.p_eb21c183(p)
    satin(p)
    p.stock.update({"Resin.Moulded":ABS,"Resin.Polish":ABS})
    lid=next(q for q in p.parts if q.mat=="Metal.Dull")
    remap(lid,"Metal.Dull","Aluminium.Touch")
    projection(lid,Y,-321,219,(0,26.3,0),top_only=True)
    if p.near:
        for i in range(12):
            scar(p,(p.rng.uniform(-134,-83),26.301,p.rng.uniform(43,97)),p.rng.uniform(8,45),
                 p.rng.uniform(.16,.54),EDGE,Y,38+p.rng.uniform(-19,16),thick=.045)
        for s in SIGNS:
            p.d(ANTHRACITE,(s*126,17,-105),7.09,8,X,n=29)
    p.focus((-86,26,62),162,-36,39)


def p_f0dc2543(p):
    b13.p_f0dc2543(p)
    satin(p)
    p.stock.update({"Resin.Moulded":ABS,"Paint.Aubergine":"Paint.Midnight","Alloy.File":EDGE})
    if p.near:
        for i in range(6):
            p.b("Rubber.Charcoal",(-39+2.12*i,32,15.79),(.71,19.1-.35*i,.55),.29,steps=2)
        p.screw((38,6.4,12.38),1.36,Z,EDGE)
        p.screw((-12,6.4,12.38),1.36,Z,EDGE)
        rubs(p,(27,50,12.454),(16,2),EDGE,Z,22,6)
    p.focus((19,35,12),69,34,23)


def p_b7279bd3(p):
    b14.p_b7279bd3(p)
    satin(p)
    p.stock.update({"Metal.Stained":ALU,"Alloy.Foxed":ALU,INOX:EDGE,"Resin.Moulded":INK,
                    "Alloy.Blackened":ANTHRACITE,"Alloy.Pitted":ALU})
    if p.near:
        lip=p.t(EDGE,(6.5,69.05,8),8.8,.42,n=33,m=6)
        lip.transform(lambda x,y,z:(6.5+(x-6.5)*(.91+.019*(z+2)),y+.174*(x-6.5),1.17*(z-8)+8))
        rubs(p,(4.2,1.89,6),(12,2.6),EDGE,(0,-1,0),-33,4)
    p.focus((6,71,0),67,16,57)


def p_26c2d265(p):
    b05.p_26c2d265(p)
    ferric="Steel.Spalled"
    dark="Steel.Ferrous"
    p.stock.update({"Metal.Stained":ferric,PIT:dark,"Alloy.Foxed":ferric,
                    "Oxide.Wash":dark,RUST:dark,IRON:ANTHRACITE})
    if p.hi:
        for level in (6,85):
            p.border(dark,(0,level,0),266,174,8,2.37,Y,n=(7,4,3),steps=(5,2,1))
        p.border(ferric,(0,96,0),275,181,8,2.64,Y,n=(7,4,3),steps=(6,2,1))
        for s in SIGNS:
            p.b(dark,(s*70,31,87.49),(72,4,3.7),1.92)
            p.b(dark,(s*70,60,87.49),(72,4,3.7),1.92)
        if p.near:
            for s in SIGNS:
                for j in range(5):
                    u=s*(28+22*j)
                    scar(p,(u,129.49,-63),11+j*1.8,1.67,"Oxide.Crust",Y,9)
                    scar(p,(u,116,91.5),10,1.52,"Oxide.Crust",Z,-72)
            p.border(ferric,(0,129.5,0),220,122,14,2,Y,n=7)
            p.slab(dark,(0,129.23,0),(194,1.4,100),13)
    p.focus((31,74,88),138,12,20)


def p_71366e28(p):
    b05.p_71366e28(p)
    p.parts[:]=p.parts[:2 if p.near else 1]
    p.hero=(0,40)
    p.focus((6,78,5),136,11,59)
    skin="Skin.Russet"
    flesh="Organic.Flour"
    with p.group(O,Y,-19):
        rings=[]
        outer=p.q(28,16,6)
        inner=p.q(16,7,3)
        count=p.q(41,23,8)
        for j in range(count):
            u=j/(count-1)
            t=u*2-1
            x=t*71-2
            f=(1-(t*.994)**2)**.45
            h=39*f*(1+.062*cos(11*u)+.053*sin(22*u))
            w=45*f*(1+.105*sin(6*u)-.053*sin(14*u))
            centre=50+3.1*sin(6*u)+t*4.4
            z0=3*cos(9*u)
            spread=.082+.56*sin(pi*u)**1.03
            a1=spread+.19+sin(37*u)*.082+sin(125*u)*.035
            a2=spread-.047+.094*cos(25*u)+.051*sin(79*u)
            line=[]
            for i in range(outer+1):
                a=a1+(TAU-a1-a2)*i/outer
                d=1+.04*sin(a*5+u*9)+.032*cos(3*a+11*u)+.024*sin(7*a-6*u)
                line.append((x,centre+h*d*cos(a),z0+w*d*sin(a)))
            for j in range(1,inner):
                q=j/inner
                _,y,z=mix(line[outer],line[0],q)
                peak=sin(q*pi)**.66
                crevice=exp(-((q-.48+.068*sin(u*23))/.102)**2)
                y+=f*peak*(12+4.71*sin(pi*u)+p.rng.uniform(-1.82,2.16)-crevice*22)
                line.append((x,y,z))
            rings.append(line)
        potato=seal_ends(p.loft(skin,rings,crease=58))
        for i,face in enumerate(potato.faces[:(count-1)*(outer+inner)]):
            at=i%(outer+inner)
            if at>=outer:
                face.mat=flesh
                q=(at-outer+.5)/inner
                value=p.rng.uniform(.8,1.05)*(1-.55*exp(-((q-.49)/.085)**2))
                face.tint=(value,value*.98,value*.86)
            elif at in (0,outer-1) and p.rng.random()<.46:
                face.mat="Skin.RussetEye"
        facet(potato,lambda face:face.mat==flesh)
        mottled(potato,lambda x,y,z:.48+.19*sin(x*.47+z*.24)-.33*(y-62)/18,(.54,.31,.22))
        if p.hi:
            for j in range(p.q(11,5,0)):
                c=p.rng.choice(rings[4:-4])[p.rng.choice([1,2,outer-2,outer-1])]
                p.s("Skin.RussetEye",add(c,(j*.081,.022*j,.04*j)),(2.1,1.28,1.48),n=(7,5,4),m=(4,3,2),warp=.09)
        if p.near:
            for j in range(17):
                c=p.rng.choice(rings[5:-6])[p.rng.choice([outer+2,outer+3,outer+4,outer+12,outer+13])]
                p.s("Organic.Pale",add(c,(j*.046,.011*j,.025*j)),(p.rng.uniform(1.53,3.65),p.rng.uniform(1.27,2.52),
                        p.rng.uniform(1.2,2.76)),n=7,m=4,warp=.07)
            for s in SIGNS:
                path=[a[0 if s>0 else outer] for a in rings]
                path=path[14:34] if s>0 else path[9:29]
                def curl(u,v):
                    x,y,z=path[round(u*(len(path)-1))]
                    h=sin(u*pi)**.62+.045
                    return (x,y+(9.5*h+1.74*cos(26*u))*v,z+s*(1.89+9.42*h)*v**2)
                p.skin(skin,curl,6,len(path),1.22,back="Organic.Pale",edge="Skin.RussetEye")


def p_6c08bca8(p):
    """A cast hand broken off at the wrist, with the recessed half of its mould."""
    p.hero=(8,16)
    p.focus((-42,127,18),153,23,25)
    chalk=LIME
    rough="Stone.Plaster"
    p.slab("Cloth.Wool",(0,2.38,0),(259,4.76,126),8,steps=(6,2,0))
    with p.group(shift=(-51,4,16),axis=Y,angle=13):
        wrist=[(0,3,-2,30,24),(8,3,-1,32,25),(26,3,-1,28,22),
               (46,2,-2,25,19),(61,2,-1,32,21),(83,0,0,39,23),
               (110,0,-1,39,17),(122,-1,-1,34,15),(126,-1,-1,22,10)]
        base=section(p,chalk,wrist if p.hi else wrist[::2],n=(32,14,6),power=.86)
        for f in base.faces:
            if max(base.vertices[i][1] for i in f.ids)<12:f.mat=rough
        if p.hi:
            p.s(chalk,(-21,81,11),(16,26,12),n=(18,10,4),m=(10,6,2),warp=.026)
        for i,(x,h,lean,curve,w) in enumerate([(-29,73,-9,24,10.1),(-9.4,83,-1,21,10.5),
                         (10,73,5,30,9.3),(27,56,10,33,8.52)]):
            levels=[]
            for t,k in ([(0,1.1),(.2,1),(.39,.86),(.5,.91),(.6,.79),(.73,.75),(.81,.8),
                         (.94,.65),(.987,.4),(1,.12)] if p.hi else [(0,1.02),(.56,.93),(.9,.81),(1,.39)]):
                levels.append((112+h*t-(6 if i==3 else 0),x+lean*t+.83*sin(6*t+i),
                        -1+curve*t*t*t-3*sin(4*t),k*w,k*w*1.1))
            item=section(p,chalk,levels,n=(13,9,5),m=(2,1,1),power=.92,crease=69)
            if p.near:
                # Transverse compression lines and the narrow plaster joint left by the mould.
                for f in item.faces:
                    x0,y0,z0=item.vertices[f.ids[0]]
                    if z0>5 and abs(y0-112-h*.46)<1.85:f.tint=(.78,.74,.69)
                pts=[(cx-w0,y,z) for y,cx,z,w0,d in levels[:8]]
                p.wire(rough,pts,.56,n=5)
        thumb=[(63,-23,5,12,14),(77,-32,9,15,16),(92,-46,17,12,13),
               (106,-55,23,10,12),(120,-58,32,9,11),(129,-56,39,7,8),(132,-54,41,3,3)]
        section(p,chalk,thumb if p.hi else [thumb[q] for q in (0,2,4,6)],
                n=(18,9,5),m=(3,1,1),power=.94)
        if p.near:
            for j in range(12):
                a=j*2.4
                p.s(rough,(29.5*sin(a)+3,4+j%4,22.1*cos(a)-2),(4.8,3.1,4.79),n=7,m=4,warp=.1)
            for x in (-19,0,18):p.s(chalk,(x,114,4),(10.3,11,7.4),n=13,m=7)
    # The impression narrows around each finger. Keys register the mating half.
    with p.group(shift=(65,4.4,-24),axis=X,angle=-13):
        def relief_shape(u,v):
            y=212*v
            width=58+3*sin(v*21)+1.75*cos(39*v)+7*sin(pi*v)
            x=(2*u-1)*width
            def cavity(cx,cy,w,h):
                return exp(-((cx-x)/w)**2-((cy-y)/h)**4)
            d=max(cavity(-3,92,33,42),cavity(0,36,22,37),
                  cavity(36,97,12,27),*[cavity(-30+19*j,145,8.7,h)
                  for j,h in enumerate((33,45,47,37))])
            z=26-20*d+.52*cos(x*.34)*sin(y*.37)
            return (x,y,z),(x*.94,y,-2)
        mould=relief(p,rough,relief_shape,(39,17,4),(22,11,3),edge=chalk)
        mottled(mould,lambda x,y,z:(26-z)*.041 if z>0 else .2,(.63,.61,.55))
        if p.hi:
            for x in (-49,49):
                for y in (24,172):
                    p.d(chalk,(x,y,26),5.3,5,Z,n=(16,8,4))
            p.slab(rough,(0,1,9),(107,3,24),3)
    if p.hi:
        for x in (32,102):p.b(rough,(x,15,-41),(19,25,22),4)


def p_b4d4dec9(p):
    b08.p_b4d4dec9(p)
    skin="Skin.Cetacean"
    p.parts[:]=[k for k in p.parts if k.mat!="Cloth.Jute" and not (
              k.mat==skin and min(v[2] for v in k.vertices)<-1100)]
    tail=[(-1116,0,650,389,327),(-932,0,644,378,323),(-790,-3,608,329,293),
          (-561,-2,547,270,239),(-330,0,512,241,200),(-163,2,503,258,175),(135,0,521,365,126)]
    stem=section(p,skin,tail if p.hi else tail[::2],Z,n=(18,17,7),m=(2,1,1),power=.96)
    mottled(stem,lambda x,y,z:.39+.28*cos(z*.016+x*.022),(.43,.43,.41))
    # Fold a thimble-shaped canvas cover back over the widening peduncle.
    levels=[(-1288,658,79,59),(-1267,664,256,213),(-1226,668,381,310),
            (-1150,670,436,358),(-990,658,428,352),(-784,607,377,321),
            (-710,595,340,296),(-648,586,352,292)]
    cols=p.q(26,18,7)
    rings=[]
    for z,h,w,d in loft_spline(levels if p.hi else [levels[i] for i in (0,3,5,7)],p.q(2,1,1)):
        ring=[]
        for j in range(cols):
            a=TAU*j/cols
            wave=.027*sin(9*a+z*.009)+.046*sin(6*a-z*.005)+.022*cos(14*a+z*.006)
            r=1+wave
            ring.append((w*supercos(cos(a),.87)*r,
                        max(305,h+d*supercos(sin(a),.91)*r),z+17*cos(3*a)+9*sin(7*a)))
        rings.append(ring)
    cover=star_caps(p.loft("Cloth.Olive",rings,crease=66))
    mottled(cover,lambda x,y,z:.41+.22*sin(.026*z+.043*x)+(500-y)/573,(.42,.33,.21))
    if p.hi:
        # Keep the hem tucked into the fabric. A worn lashing follows the gathered folds.
        p.wire("Cloth.Jute",rings[-1],9,n=(7,4,3),closed=True)
        p.wire("Cloth.Strap",rings[-1-p.q(2,1,1)],19,n=(6,4,3),closed=True)
        if p.near:
            for i in (7,20):
                p.wire("Wax.Thread",[k[i] for k in rings],4.77,n=6)
            p.wire("Cloth.Jute",rings[3],7.3,n=4,closed=True)
        for s in SIGNS:
            p.curve("Cloth.Jute",[(s*315,661,-711),(s*556,595,-749),(s*799,449,-793),(s*1157,366,-776)],
                    15,n=(8,4,3),k=(14,6,3))
    p.focus((-47,669,-713),1422,138,29)
    p.hero=(37,34)


def p_94ea8190(p):
    b15.p_94ea8190(p)
    p.parts[:]=[a for a in p.parts if a.mat not in (IRON,"Oxide.Crust")]
    # Long thick spine, one slim bevel. A single shear runs across the blade.
    rows=[(0,196),(.105,190),(.21,183),(.253,174),(.292,177),(.31,178),
          (.38,172),(.55,159),(.67,149),(.75,144),(.783,138),(.83,137),(.91,132),(1,126)]
    if p.mid:rows=rows[::2]+[rows[-1]]
    if p.far:rows=[rows[i] for i in (0,2,7,13)]
    rings=[]
    steps=p.q(26,11,5)
    for i in range(steps):
        u=i/(steps-1)
        pts=[]
        for v,stop in rows:
            x=-44+u*189+max(0,(u-.67)/.33)*(stop-145)
            z=(.5-v)*(64+19*u)-.00096*(x+10)**2+2*u
            half=.54+min(1,v*3.94)*4.12
            pts.append((x,half,z))
        rings.append([(x,25+d,z) for x,d,z in pts]+[(x,25-d,z) for x,d,z in reversed(pts)])
    blade=p.loft("Aluminium.Dark",rings,crease=47,weighted=True,caps=(OXIDE,EDGE))
    m=len(rows)
    for i,f in enumerate(blade.faces[:-2]):
        a=i%(m*2)
        t=min(a,2*m-2-a)
        if t<0 or rows[t][0]<.21:
            f.mat=EDGE if t<=0 else ALU
        elif rows[t][0]>.84:f.mat="Steel.Blue"
    # The broken face is oblique, so stitch the bevel to the opposite side across its thickness.
    del blade.faces[-2:]
    for offset in (0,(steps-1)*2*m):
        for i in range(m-1):
            blade.face(tuple(offset+j for j in (i,i+1,2*m-2-i,2*m-1-i)),INOX if i%3 else ALU)
    if p.near:
        with top_print(p,blade):
            for x,z in ((4,4),(72,-18),(89,-6),(103,-32)):
                rubs(p,(x,.003,z),(34,8),INOX,Y,8,5)
            rubs(p,(5,.004,-8),(48,15),"Oxide.Crust",Y,15,8)
    p.hero=(21,61)
    p.focus((107,26,-19),214,17,65)


def p_6430c285(p):
    p.hero=(48,28)
    p.focus((111,23,5),110,63,16)
    satin="Satin.Ballet"
    tape="Satin.Binding"
    raw="Cloth.Kapok"
    # The shank is waisted. At the platform the pleats have been folded back and lasted flat.
    plan=[(-122,0),(-109,-22),(-86,-28),(-43,-24),(-12,-24),(39,-36),
          (76,-39),(110,-32),(126,-24),(126,-13),(126,0),(126,11),(126,23),
          (106,32),(73,38),(37,33),(-11,22),(-58,25),(-86,28),(-109,22)]
    n=p.q(4,2,1)
    ring=loft_spline([plan[-1]]+plan+plan[:2],n)[n:-n-1]
    k=len(ring)
    def last(i,t):
        x,z=ring[i]
        a=TAU*i/k
        w=max(0,min(1,(x-91)/30))
        y=7+min(t,.78)*(37+6*cos(a*2)*(1-w))
        top=(-42-75*cos(a),(49 if p.hi else 51.7)+8*cos(2*a)+1.8*cos(a)+1.32*sin(3*a),
             -17.5*sin(a)*(1+.057*cos(4*a)))
        c=min(1,max(0,(t-.78)/.22))
        pleat=1.13*sin(a*31)*w*max(0,1-t*3)
        q=.88+.128*sin(min(1,t*3.1)*pi/2)
        fold=sin(pi*t)*sin(a*11-t*4.31)*1.36
        point=(min(126,x*(.963+.038*min(t*4,1)))+pleat,y+fold*(1-w),z*q+fold*(1-w)+pleat*.64)
        return mix(point,top,c)
    pivots=[0,.12,.25,.48,.69,.76,.8,.84,.9,.95,1] if p.near else ([0,.28,.76,.88,1] if p.hi else [0,.74,1])
    rows=[[last(i,t) for i in range(k)] for t in pivots]
    lip=len(rows)-1
    for t in ([.98,.73,.46,.1] if p.hi else [.18]):
        inner=[]
        for i in range(k):
            x,y,z=last(i,1)
            inner.append((.965*x-1,11+(y-11)*t,z*.81))
        rows.append(inner)
    shoe=star_caps(p.loft(satin,rows,crease=56,bands={i:("Cloth.Binding" if i==lip else "Hide.Lining")
                     for i in range(lip,len(rows)-1)}))
    facet(shoe)
    mottled(shoe,lambda x,y,z:.74*max(0,1-(y-7)/14)+.37*max(0,1-abs(x-121)/22),(.58,.5,.48))
    sole=star_caps(p.loft("Hide.Lining",[[(x*.976*s,y,z*.87*s) for x,z in ring]
                      for y,s in ([(0,.96),(1.6,1),(6,1),(8,.985)] if p.hi else [(0,.97),(8,1)])]))
    if p.hi:
        p.wire(tape,rows[lip],2.14,n=(8,5,3),closed=True)
        p.wire("Cloth.Binding",rows[0],1.37,n=(6,4,3),closed=True)
        p.slab("Cloth.Binding",(-43,13,.1),(139,7,37),17)
        for sign in SIGNS:
            ribbon(p,[(-77,43,-sign*14),(-58,69,sign*3),(-17,53,sign*13),(-5,43,sign*14)],
                    15,1.43,tape,X,twist=.33*sign,k=(14,7,3))
        # A patch of exposed canvas surrounded by hanging weft threads.
        patch=[(-23,-8),(-18,-15),(-6,-12),(6,-15),(19,-12),(24,-3),(20,7),
               (10,8),(4,13),(-5,9),(-14,11),(-20,5)]
        cutout(p,patch,raw,0,2.7,.08,(3,1,1),axis=X,c=(126,21,0),binding="Hide.RawSeam")
        if p.near:
            for i in range(21):
                z=-19+1.94*i
                y=22+10.4*cos(z*.34)*.17
                p.b("Cloth.Fleece" if i%4 else "Hide.Nap",(127.34,y,z),
                    (.41,16+cos(i*1.9)*3.4,.55),.2,.09,axis=X,steps=1,roll=4)
            for i in range(9):
                y=16+1.78*i
                p.wire(STITCH,[(127.38,y,9),(128.19,y-.39,17.4),(129.6,y+.76*cos(i),22)],.34,n=5)
            binding(p,lambda t:add(last(round(t*(k-1)),1),(0,1.68,0)),STITCH,.78,48)
    ribbon(p,[(-65,43,18),(-51,55,42),(-115,11,75),(-67,9,73),
            (-29,8,68),(-3,9,44),(37,13,58)],22,1.7,tape,X,
            twist=.16,lay=True,edge="Cloth.Binding",k=(17,8,3))
    ribbon(p,[(-63,40,-18),(-82,59,-47),(-99,13,-71),(-40,10,-56),
            (-21,6,-51),(2,15,-69),(33,10,-58)],18,1.46,satin,X,
            twist=-.27,lay=True,edge="Cloth.Binding",k=(15,7,3))


def p_c44df672(p):
    """Oenanthe. Hollow grooved stalks, pinnae in opposed pairs and toothed leaflets."""
    p.hero=(23,22)
    p.focus((6,178,12),221,-32,34)
    mud="Earth.Humus"
    stalk="Flora.Stalk"
    silt="Water.Silt"
    cress="Leaf.Cress"
    def bank(k,i,a,r,h):
        return r*(1+.059*sin(3*a)+.071*sin(5*a-.4)),h
    star_caps(p.l(mud,O,[(86,0),(101,6),(112,17),(113,24),(104,27),(85,18),(56,14)] if p.hi else
         [(84,0),(113,15),(104,26),(71,14)],n=(32,14,8),shape=bank)).transform(lambda x,y,z:(x,y,.72*z))
    p.d(silt,(0,18,0),101,7,n=(41,17,7)).transform(lambda x,y,z:(x,y,z*.73))
    for x,z,w in [(-37,-5,36),(24,-6,38),(0,9,25)]:
        p.s(mud,(x,21,z),(w,12,.61*w),n=(12,7,4),m=(6,4,2),warp=.077)
    if p.hi:
        for x,z,r in [(-63,26,12),(42,37,9),(57,26,6),(60,-11,18),(-85,-7,9)]:
            p.s("Stone.Waterline",(x,21,z),(r,.6*r,.73*r),n=(12,6,4),m=(6,3,2),warp=.08)
        for x,z in [(34,17),(-29,-18)]:
            p.t("Glass.Smoke",(x,21.53,z),21,.61,n=(26,12,5),m=(4,3,3)).transform(
                lambda u,v,w:(u,v,z+(w-z)*.59))

    def leaflet(origin,vec,width,phase):
        length0=length(vec)
        side=unit(cross(vec,Y))
        row=p.q(11,4,3)
        col=p.q(3,2,2)
        pts=[]; tex=[]
        for j in range(row):
            v=j/(row-1)
            centre=add(mix(origin,add(origin,vec),v),(0,length0*.18*sin(v*pi),0))
            for k in range(col):
                u=k/(col-1)
                tooth=(.81 if j%2 else 1.13) if p.near else 1.
                half=width*(.039+sin(pi*v)**.78)*(.52+.23*(.5-v))*tooth
                t=2*u-1
                h=width*(t*t*.127+sin(phase+v*2)*t*.19)*sin(pi*v)
                q=add(centre,add(mul(side,t*half),(0,h,0)))
                pts.append(add(q,mul(vec,(-.043 if j%2 else .004)*t*t*sin(pi*v))))
                tex.append((.05+u*.9,.98-.96*v))
        panels=[tri for a,b,c,d in grid(row,col) for tri in ((a,b,c),(a,c,d))]
        leaf=p.put(sheet("pinna",cress,pts,panels,.39,edge="Flora.Vein",
                       uv=tex,crease=65,underside=(.68,.79,.57)))
        tint(leaf,(.71+.15*cos(phase),.91+.07*sin(phase),.62+.19*sin(phase*2)))
        if p.near and phase<3.3:
            p.wire("Flora.Vein",[pts[k*col+1] for k in range(9)],.27,n=4)

    plants=[(-42,4,-101,-8,242),(-14,-10,-37,-55,305),(8,3,32,14,276),
            (34,-6,111,-15,215),(7,13,-8,71,153)]
    for ix,(x,z,dx,dz,h) in enumerate(plants):
        steps=p.q(12,6,2)
        def axis(t):
            return (x+(dx-x)*(.24*t+.76*t*t)+6.41*sin(pi*t+ix)*t,
                    22+(h-22)*t,z+(dz-z)*t*t+4.32*sin(4*t+ix))
        if p.hi:
            p.wire(stalk,[axis(t/steps) for t in range(steps+1)],[3.42-2.1*t/steps for t in range(steps+1)],n=(7,4,3))
        else:p.wire(stalk,[axis(t*(.305 if ix==4 else .5)) for t in range(3)],2.91,n=3)
        for j in range(2 if p.hi else 1):
            if p.far and ix==4:j=1
            t=1.0 if j==0 else .61
            root=axis(t)
            a=ix*2.37+.41+j*2.24
            if ix==0 and j==0:a=-1.27
            if ix==3 and j==0:a=1.02
            direction=(sin(a),0,cos(a))
            crosswise=(cos(a),0,-sin(a))
            tip=add(root,add(mul(direction,49),(0,30,0)))
            if p.hi:
                p.d("Flora.Vein",root,2.54 if j else 1.81,5,unit(sub(axis(t),axis(t-.031))),n=(8,4,3),bevel=0)
                p.wire(stalk,[root,tip],[1.53,.81],n=(6,4,3))
                for m in range(2):
                    for s in SIGNS:
                        b=mix(root,tip,.16+.41*m+s*.025)
                        v=add(mul(crosswise,s*(34-4*m)),add(mul(direction,14+6*m),(0,3+7*m,0)))
                        leaflet(b,v,21-m*2,a+s*1.7+m)
                leaflet(tip,add(mul(direction,41),(0,8,0)),22,a)
            else:
                p.wire(stalk,[root,tip],1.5,n=3)
                p.s(cress,mix(root,tip,.73),(32,12,31),n=4,m=2)
                p.wire(cress,[tip,add(tip,add(mul(direction,38),(0,6,0)))],[15,1],n=4)
    if p.hi:
        for x,z,h in [(-24,24,81),(19,17,61)]:
            p.l(stalk,(x,16,z),[(4.11,0),(3.37,h), (2.15,h),(2.46,0)],
                 n=(14,7,3),loop=True,bands={1:"Flora.Vein",2:"Earth.Alluvium"}).transform(
                     lambda u,v,w:(u-.094*v,v+(u-x)*.64,w+.15*v))



def p_24e575c4(p):
    """Straight jian on an unfolded sword cloth. An openwork web bridges two bevels at the forte."""
    p.hero=(27,63)
    p.focus((-195,27,9),337,14,53)
    web="Enamel.Verdant"
    thread="Silk.Pine"
    metal=ANTHRACITE
    bed="Cloth.Wine"
    p.slab(bed,(10,3,0),(1055,6,190),13,edge=1.3,steps=(5,2,1))
    if p.near:
        for z in (-89,89):
            p.rod("Cloth.Plum",(-499,5.69,z),(515,5.69,z),1.05,n=6)
    # A folded return of the cloth supports the thinning tip of the blade.
    p.slab(bed,(373,14.8,0),(131,18.5,165),7,edge=4.8,steps=(3,1,0))
    if p.near:
        p.slab("Cloth.Plum",(374,13.45,0),(134,1.7,165.8),7,edge=.42,steps=2)
    h=28
    # The edge sections narrow into one double-edged foible. The central ridge catches light.
    for s in SIGNS:
        levels=[(-221,29,11,5.5),(-174,28,11,5.3),(-115,26,11,5.2),(-50,25,11,5)]
        if p.far:levels=levels[::3]
        rails=p.loft(ALU,[[(x,h+t*k,s*q) for q,k in [(d,-1),(w-7,-.7),(w,-.05),
                    (w,.05),(w-7,.7),(d,1)]] for x,w,d,t in levels],crease=18)
        for j,f in enumerate(rails.faces[:-2]):
            f.mat=(ALU,EDGE,EDGE,EDGE,ALU,metal)[j%6]
    stages=[(-51,25,5.15),(151,22,4.9),(335,20,4.2),(447,17,3.3),(493,11,2.4),(531,.76,.32)]
    if p.far:stages=[stages[j] for j in (0,2,4,5)]
    blade=p.loft(ALU,[[(x,h+t*u,w*v) for v,u in [(0,1.21),(.74,.65),(1,.056),(1,-.056),
            (.74,-.65),(0,-1.21),(-.74,-.65),(-1,-.056),(-1,.056),(-.74,.65)]]
           for x,w,t in stages],crease=15)
    for i,f in enumerate(blade.faces[:-2]):
        if i%10 in (1,2,3,6,7,8):f.mat=EDGE
    if p.hi:
        for j in range(5):
            x=-203+34*j
            fret=p.r(web,(x,h,0),12.14,7.68,8.7,n=(17,10,5),bevel=0)
            fret.transform(lambda u,v,w:(x+(u-x)*1.56,v,w))
            if p.near:
                for s in SIGNS:
                    p.wire(metal,[(x-14,h+4.18,s*7),(x-6,h+4.31,s*10.8),
                                 (x+5,h+4.17,s*10.9),(x+17,h+4.14,s*4.4)],1.04,n=5)
                    p.wire(web,[(x-11,h,s*5.6),(x+.23,h,-s*3.06),(x+11,h,s*5.6)],2.31,n=6)
        # A tapering engraved border follows each face of the blade.
        for s in SIGNS:
            for t in SIGNS:
                p.wire(metal,[(x,h+t*r*.91,s*w*.42) for x,w,r in stages[:-1]],
                       [.59,.57,.47,.41,.29],n=(6,3,3))
    else:p.slab(web,(-134,h,0),(173,7,22),1)
    # Scalloped ruyi quillons, with paired spiral lobes.
    cloud=[(37,0),(32,19),(21,30),(24,47),(16,63),(5,68),(-9,67),
           (-21,59),(-23,48),(-15,43),(-12,49),(-4,50),(-2,41),(-10,33),
           (-26,31),(-34,19),(-41,0)]
    outline=cloud+[(u,-v) for u,v in cloud[-2:0:-1]]
    cutout(p,outline if p.hi else outline[::2],metal,h,41 if p.hi else 47,.056,(3,2,1),axis=Y,
           c=(-220,0,0),binding=ALU)
    if p.hi:
        for s in SIGNS:
            for t in SIGNS:
                z=s*52
                p.wire(ALU,[(-220-u,h+t*20.1,v*s) for u,v in
                         [(26,3),(21,18),(14,29),(16,47),(10,57),(0,60),(-9,58),(-14,52)]],
                        2.37,n=(8,4,3))
                p.wire(web,[(-220-u,h+t*20.1,v*s) for u,v in
                         [(-19,26),(-9,26),(5,32),(9,43),(5,51),(-1,54)]],2.72,n=(8,4,3))
                if p.near:
                    p.r(EDGE,(-222,h+t*20.4,s*16),10.7,8.93,2.17,n=19,bevel=0)
        p.t(ALU,(-222,h,0),16.2,2.19,Y,n=(19,11,4),m=(6,3,3)).transform(
             lambda x,y,z:(x,y+19.83,z))
        for s in SIGNS:
            p.s(web,(-222,h+s*20.26,0),(13.4,4.4,13.4),n=(15,8,4),m=(7,4,2))
    handle=p.l("Timber.Ebony",(0,h,0),[(17,-435),(19,-414),(16,-383),(15,-330),
             (17,-280),(19,-258),(17,-242)] if p.hi else [(18,-435),(18,-242)],X,n=(22,11,5))
    long_grain(handle,168)
    p.l(metal,(0,h,0),[(17,-474),(21,-469),(22,-458),(19,-451),(22,-443),(17,-429)],
        X,n=(22,12,5),bands={1:ALU,3:ALU})
    if p.hi:
        for x in [-422,-398,-293,-267]:
            p.l(metal,(x,h,0),[(16.6,-5),(20,-3.5),(20.5,0),(20,3.5),(16.5,5)],
                X,n=(14,8,4),bands={1:ALU,2:ALU})
        if p.near:
            for i in range(10):
                a=i*TAU/10
                p.wire("Hide.Charred",[(x,h+q*cos(a),q*sin(a)) for x,q in
                      [(-402,17.9),(-380,16),(-333,15.1),(-290,16.7)]],1.07,n=5)
    p.curve(thread,[(-467,28,1),(-552,23,24),(-480,16,62),(-416,15,59)],
            4.43,k=(23,11,4),n=(8,5,3))
    p.s(thread,(-418,16,59),(17,10.27,11.61),n=(18,9,4),m=(9,5,2))
    if p.hi:p.d(metal,(-402,15,59),9.42,11,X,n=(18,7,4))
    for i in range(p.q(14,7,3)):
        a=TAU*i/p.q(14,7,3)
        p.curve(thread if i%4 else "Cloth.Olive",[(-413,14+5*sin(a),59+6*cos(a)),
                (-342,14,63+12*cos(a)),(-339,11,43+11*cos(a)),(-262+11*sin(5*a),10+1.7*sin(a),59+19*cos(a))],
                (3.14 if p.hi else 7.4,1.94 if p.hi else 4.33),n=(5,4,3),k=(9,6,2))



def p_a4ca7eff(p):
    """Cock feathers tied into a spiral on a turned hardwood wand."""
    p.hero=(34,21)
    p.focus((9,451,41),264,13,19)
    handle="Timber.Handle"
    wood=p.l(handle,O,[(8,0),(13,2),(16,11),(16,17),(12,31),(10,72),
           (12,97),(15,107),(13,115),(11,126),(9,275),(14,290),(15,307),(10,326)]
           if p.hi else [(14,0),(12,112),(10,279),(15,317)],n=(22,11,5))
    long_grain(wood,226)
    p.d("Hide.Porter",(0,312,0),19,53,n=(17,9,5))
    p.rod("Timber.Birch",(0,322,0),(1,469,3),10,n=(14,7,4))
    if p.hi:
        for j in range(6):
            p.t("Cloth.Strap" if j not in (1,2) else "Cloth.Wine",(0,295+j*7,0),
                 18.6,4.33,n=(12,8,4),m=(4,3,3))
    pick=list(range(0,40,p.q(1,2,5)))+[40]
    start=len(p.parts)
    for i in pick:
        a=i*2.399963
        t=i/40
        end=452+206*t+19*sin(a*.713)
        root=313+142*t
        bend=97*(1-.66*t)+15*sin(i*5.17)
        breadth=13.37+1.7*sin(i*31)
        lean=sin(1.2*a)*28
        phase=sin(3*i)*.9
        if p.far:
            breadth*=2.1
        mat=("Feather.Russet","Feather.Umber","Feather.Russet",
             "Feather.Umber","Feather.Russet","Feather.Russet","Feather.Umber")[i%7]
        steps=p.q(17,9,3)
        sections=[]
        with p.group(O,Y,a*180/pi):
            for j in range(steps+1):
                u=j/steps
                y=root+(end-root)*u
                x=bend*(u*u*.49+u*.51+sin(pi*u)*.189)+sin(5*u+phase)*6*u
                z=lean*u+4*sin(6*u+phase)
                ang=phase+(.38*u if p.hi else 0)
                def edge(s):
                    r=breadth*((.13 if p.hi else .26)+sin(pi*u)**.53*(1.1-u*.37))
                    if p.near and j>3:
                        r*=.16 if ((7*j+i+int(2*s))%11 in (4,10)) else 1+.091*cos(i+j*1.2)
                    return (x+s*r*sin(ang),y,z+s*r*cos(ang))
                b=1.67*(1-.84*u) if p.hi else 6
                sections.append([edge(-1),(x+b*cos(ang),y,z-b*sin(ang)),
                                 edge(1),(x-b*cos(ang),y,z+b*sin(ang))])
            plume=facet(p.loft(mat,sections,crease=78),lambda f:max(f.ids)//4!=min(f.ids)//4)
            for face in plume.faces[:-2]:
                face.uv=tuple(((.005,.5,.995,.5)[k%4],.995-.99*(k//4)/steps) for k in face.ids)
            mottled(plume,lambda x,y,z:.12+.26*sin(i)+.55*max(0,1-(y-root)/106),(.41,.29,.16))
            if p.near:
                if i%3==0:
                    p.wire("Cloth.Binding" if i%4 else "Flora.Bast",
                           [k[1] for k in sections[:-1:2]],[1.18-.084*j for j in range(9)],n=4)
                for j,s in ([(9,-1),(13,1)] if i%7==0 else [(12,1)]):
                    b1=sections[j][1]
                    b2=sections[j+1][1+s]
                    v0=sections[j+3][1+s]
                    b3=add(v0,(6.7,5,s*6.4))
                    p.wire(mat,[b1,b2,b3],[1.58,1.26,.21],n=3)
                for q in (-1,1):
                    src=sections[7 if q==1 else 10][1]
                    tip=add(sections[13 if q==1 else 15][1+q],(17*cos(i)+9,6*sin(i),q*(12+8*sin(i))))
                    p.wire(mat,[src,tip],[1.14,.13],n=3)

    if not p.near:
        for piece in p.parts[start:]:
            piece.transform(lambda x,y,z:(x*p.q(1,1.08,1.25),y,z*p.q(1,1.20,1.32)))


def p_a8ec4f22(p):
    """Empty winter bunt. A gathered hood, lapped diagonal swathes and an unknotted end."""
    p.hero=(26,61)
    p.focus((4,193,-84),406,-20,47)
    outer="Cloth.Wool"
    inside="Cloth.Muslin"
    seam="Cloth.Linen"
    sash="Cloth.Wine"
    snow=star_caps(p.loft("Mineral.Frost",[
        [(w*sin(a)*(1+.06*cos(3*a)+.043*sin(6*a)),h,d*cos(a)*(1+.034*sin(7*a)))
            for a in [TAU*j/p.q(33,16,8) for j in range(p.q(33,16,8))]]
        for w,d,h in ([(192,366,0),(224,379,12),(219,369,29),(183,346,46),(145,282,52)]
                      if p.hi else [(201,361,0),(226,378,23),(155,306,51)])]))
    mottled(snow,lambda x,y,z:.3+.34*sin(z*.016+x*.021),(.67,.79,.88))
    shell=[(-310,4,94,44,31),(-277,0,89,105,54),(-203,-5,85,132,62),
            (-123,-4,92,135,68),(-67,0,119,131,77),(5,2,124,122,78),
            (99,0,124,112,81),(182,3,112,105,78),(248,2,101,81,64),
            (284,-2,99,55,44),(301,-5,109,26,19)]
    section(p,outer,shell if p.hi else [shell[q] for q in (0,2,4,6,8,10)],Z,
            n=(27,14,7),m=(2,1,1),power=.89)
    # Hollow the hood by following its lining back to a recessed fleecy floor.
    prof=[(0,72),(105,65),(129,98),(137,149),(125,199),(108,218),
          (93,226),(78,217),(74,193),(72,155),(51,135),(0,128)]
    if p.mid:prof=[prof[j] for j in (0,1,3,5,6,7,9,10,11)]
    if p.far:prof=[prof[j] for j in (0,3,5,7,11)]
    def gather(k,i,a,r,y):
        f=sin(11*a+.26*k)+.35*cos(15*a-.47*k)
        return (r*(1+.047*f+.024*cos(a*3)),y+(.21*y*-cos(a)+3.2*f if r else 0))
    lip=p.q(4,2,1)
    hood=p.l(outer,(0,0,-189),prof,n=(51,24,9),shape=gather,crease=77,
          bands={k:(seam if k==lip+1 else inside) for k in range(lip,len(prof)-1)})
    hood.transform(lambda x,y,z:(x-.036*(y-75),y,z))
    facet(hood)
    if p.hi:
        pts=hood.vertices[1+lip*p.q(51,24,9):1+(lip+1)*p.q(51,24,9)]
        p.wire(seam,pts,5.43,n=(6,4,3),closed=True)
    def wing(x0,y0,z0,w,d,rise,span,phase):
        def point(u,v):
            a=(u-.5)*3.94
            fold=2.71*sin(12*v+3*u+phase)+2.1*cos(5*u+v*4)
            x=x0+(w+.78*fold)*sin(a)
            y=y0+(d+fold)*cos(a)
            z=z0+rise*sin(a*.77)+span*(v-.5)+5.1*cos(a+v*2)
            return (x,y,z)
        return point
    for j,(z,w,d,dy,rise,span) in enumerate([(157,104,75,118,26,163),(-9,132,86,125,78,158),
                                                  (23,130,97,124,-81,159)]):
        fn=wing(0,dy,z,w,d,rise,span,j*1.5)
        if p.hi:
            r,cols=p.q(8,4,2),p.q(24,13,5)
            vs=[fn(k/(cols-1),i/(r-1)) for i in range(r) for k in range(cols)]
            tris=[f for a,b,c,e in grid(r,cols) for f in ((a,b,c),(a,c,e))]
            p.put(sheet("flap",("Cloth.Binding",inside,"Cloth.Linen")[j],vs,tris,10,
                        edge=seam,crease=72))
            p.wire(seam,vs[:cols],6.24,n=(7,4,3))
            if p.near:
                p.wire(outer,[add(fn(i/23,.056),(0,4.61,0)) for i in range(24)],1.74,n=5)
    if p.hi:
        section(p,"Cloth.Binding",[(196,3,114,101,78),(225,0,111,98,80),(263,-1,107,89,72),
             (287,-2,108,58,49),(299,-4,110,34,32),(305,-6,110,18,14)],Z,n=(21,11,6),m=(2,1,1))
    for z,cy,w,d in [(69,121,139,113),(182,112,116,99)]:
        part=p.l(sash,(0,cy,z),[(.86,-12),(1,-12),(1,12),(.86,12)],Z,
                 n=(32,16,6),loop=True)
        part.transform(lambda x,y,t:(w*x,cy+d*(y-cy),t+cos(x*4)*2+4*x))
    p.s(sash,(4,230,68),(22,11,19),n=(14,8,4),m=(7,5,2))
    if p.hi:
        for s in SIGNS:
            p.t(sash,(43*s,228,68),25,5.3,n=(25,12,5),m=(6,4,3)).transform(
                   lambda x,y,z:(43*s+(x-43*s)*1.37,y-.075*(z-68)+.077*(s*x-24),
                                 68+(z-68)*.68+.13*(x-43*s)))
            ribbon(p,[(8,228,64),(47*s,235,92),(29*s,201,125),(54*s,194,157+s*11)],
                   17,3.5,sash,X,twist=.36*s,k=(13,6,3),cols=(4,2,2))
        if p.near:
            for x,z,r in [(128,-232,41),(-126,-129,37),(-101,205,49),(89,190,36),(58,271,32)]:
                p.s("Mineral.Frost",(x,42,z),(r,.61*r,r*1.39),n=14,m=6,warp=.063)

