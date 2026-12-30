"""Round nine. Solid fittings, sculpted surfaces and original decorative marks."""
from metalwork import *

TURNED="Steel.Vault"


def p_b168ceb6(p):
    p.hero=(39,23)
    p.focus((-46,571,128),351,21,23)
    cloth="Luggage.Midnight"
    # Deep body and shallow front lid, joined around the vertical gusset.
    p.b(cloth,(0,321,-54),(822,572,218),71,42,steps=(9,5,2))
    p.b(cloth,(0,322,106),(815,565,116),71,35,steps=(8,4,2))
    p.b(TREAD,(0,321,48),(827,577,29),74,7,steps=(7,4,1))
    p.b(cloth,(0,325,161),(713,469,53),67,19,steps=(8,4,1))
    for s in SIGNS:
        for z in (-92,105):
            p.b(ABS,(327*s,43,z),(97,38,63),13,5,steps=(3,1,0))
            p.d(TREAD,(327*s,29,z),29,41,Z,n=(21,11,5))
            if p.hi:p.d(ANTHRACITE,(327*s,29,z+18),17,12,Z,n=(15,8,4))
        p.slab(ABS,(94*s,610,-14),(53,26,68),9,6,steps=(3,1,0))
    pts=[(-94,611,-14),(-91,642,-14),(-81,653,-14),(-65,655,-14),
         (65,655,-14),(81,653,-14),(91,642,-14),(94,611,-14)]
    p.wire(GRIP,pts,14,n=(13,7,4))
    if p.far:
        p.b(GRIP,(0,324,-174),(321,462,25))
        return
    p.border(GRIP,(0,327,177),699,457,66,6.5,n=(8,5,3))
    p.border(TREAD,(0,321,56),823,573,70,5.3,n=(7,4,3))
    p.b(GRIP,(0,414,188),(689,26,7),8,steps=2)
    p.b(ABS,(0,416,191),(686,7,4),3,steps=1)
    p.b(GRIP,(0,606,-76),(279,15,62),6,steps=1)
    for s in SIGNS:
        p.b(ABS,(s*164,319,-161),(47,511,28),23,10,steps=(4,2,1))
        p.b(TREAD,(s*164,320,-175),(20,481,7),8,steps=2)
        p.b(GRIP,(410*s,313,-53),(32,214,54),14,8,steps=2)
        p.b(WARM,(94*s,616,19),(42,17,8),4,steps=2)
        p.b(OXIDE,(s*308,604,44),(95,33,72),9,5,steps=2)
        p.b(ANTHRACITE,(s*308,623,52),(62,14,41),6,steps=2)
        if p.near:
            p.screw((s*94,616,23),5,Z,WARM)
            for x in (-17,18):p.screw((s*308+x,630,49),3.7,Y,ALU)
            for y in (143,459):p.screw((s*164,y,-178),6,BACK,WARM)
            p.b("Dust.Seam",(s*304,148,188),(41,11,2),4,roll=-14*s,steps=1)
            rubs(p,(s*302,158,187.47),(66,47),"Wax.Thread",Z,27*s,5)
    if p.near:
        p.border(GRIP,(0,321,-163),754,505,72,5.1,n=6)
        p.border(GRIP,(0,319,136),776,529,64,6.1,n=7)
        for i in range(52):
            p.b(OXIDE,((i-25.5)*12.6,416,193.4),(6,5,2),0,0,steps=0)
        p.b(WARM,(-214,416,195),(36,14,8),5,steps=2)
        p.b(ANTHRACITE,(-222,394,198),(14,55,5),5,roll=21,steps=2)
        p.b(GRIP,(-226,382,201),(10,15,3),3,steps=2)
        p.b(GRIP,(0,506,189),(138,72,6),9)
        p.b("Paper.Aged",(0,506,192),(106,45,2.3),3)
        p.b("Timber.Incision",(0,496,193),(85,1.4,.9),0,0)
        imprint(p,(0,510,193.2),"308",20,INK,Z,0,.124)
        for y in (141,516):
            rubs(p,(-200,y,187.49),(147,21),"Dust.Seam",Z,-5,5)


def p_995c4de3(p):
    p.hero=(49,16)
    p.focus((0,6,74),209,24,22)
    # Fabric-covered transverse microphone, suspension studs and lead.
    p.l(COAL,O,[(70,-97),(78,-94),(81,-83),(81,82),(77,89)],Z,n=(60,30,8),crease=36)
    for s in SIGNS:
        p.d("Wire.Voile",(0,0,s*92),76,13,Z,n=(54,24,8),bevel=1)
        p.r(ABS,(0,0,s*91),84,73,21,Z,n=(45,25,8),bevel=2)
    p.b(COAL,(0,-81,0),(37,9,123),4,steps=(4,1,0))
    p.b(CAST,(0,81,0),(33,13,138),6,steps=(2,2,0))
    for s in SIGNS:
        z=s*55
        p.d(WARM,(0,92,z),11,15,n=(20,10,5))
        p.rod(OXIDE,(0,96,z),(0,253,s*21),2.47,n=(8,5,3))
        if not p.far:
            p.d(ALU,(0,105,z-.8*s),5.1,19,n=(14,9,5))
            p.r(ANTHRACITE,(0,0,s*61),82.2,78,9,Z,n=(50,26,8),bevel=1)
    p.b(OXIDE,(0,252,0),(54,21,21),6,axis=X,steps=(3,1,0))
    p.d(COAL,(0,286,0),10,56,n=(14,7,4))
    if p.far:return
    p.d(WARM,(0,81,-20),14,36,n=(20,11,5))
    p.curve(TREAD,[(0,92,-20),(43,118,-26),(-31,202,-39),(0,247,-4)],4.7,k=(23,10,4))
    p.d(WARM,(0,259,0),15,21,n=(22,10,5))
    for s in SIGNS:
        p.b(OXIDE,(s*80.6,0,0),(94,37,4),8,axis=X,steps=2)
        for i in range(5):
            p.b(ABS,(s*83,0,(i-2)*16),(5,25,3),2,axis=X,steps=1)
        if p.near:
            for j in range(6):
                a=j*pi/3
                p.screw((78*cos(a),78*sin(a),101.4*s),2,mul(Z,s),WARM)
            p.r(WARM,(0,0,s*99.7),74.3,72,3,Z,n=49,bevel=.52)
            for z in (-72,71):p.screw((s*80.7,0,z),4,mul(X,s),WARM)
            rubs(p,(83.8*s,3,21),(19,6),ALU,mul(X,s),31,4)
    if p.near:
        for i in range(-9,10):
            u=i*7.2
            line(p,"Wire.Voile",[(-sqrt(73**2-u*u),u,98.43),(sqrt(73**2-u*u),u,98.43)],.59,n=4)
        p.slab(ABS,(0,82,11),(28,15,21),4)
        for s in SIGNS:p.screw((0,87,43*s),3.1,Y,ALU)



def p_e74c67cf(p):
    p.hero=(28,11)
    p.focus((472,247,247),1305,32,19)
    # A polished bearing ring surrounds the inset plug, supported by two shoes.
    p.slab(ANTHRACITE,(0,-1137,-13),(1291,138,593),28,9,steps=(2,1,0))
    p.r(TURNED,(0,0,-25),1193,978,495,Z,n=(72,40,14),bevel=21)
    p.d(ANTHRACITE,(0,0,-57),1015,355,Z,n=(56,34,13))
    p.d(TURNED,(0,0,85),929,153,Z,n=(60,35,10),bevel=28)
    p.b(ALU,(0,0,191),(161,1804,84),48,16,steps=2)
    p.d(TURNED,(0,0,272),191,p.q(105,105,165),Z,n=(28,16,8))
    for i in range(p.q(12,12,6)):
        with p.group(angle=(i+.5)*360/p.q(12,12,6)):
            p.b(ANTHRACITE,(0,741,190),(134,289,91),0,6,steps=0)
            p.rod(TURNED,(0,683,214),(0,1034,214),49,n=(9,6,3))
            if p.near:
                p.b(COLD,(0,763,229),(196,85,99),0,8,steps=0)
                p.d(OXIDE,(0,657,237),29,36,Z,n=7,bevel=0)
                raised(p,(0,656,254),18,Z,COLD,n=6)
    if p.far:return
    p.r(COLD,(0,0,146),951,917,94,Z,n=(57,28,13),bevel=0)
    p.r(ANTHRACITE,(0,0,211),1154,1142,34,Z,n=(64,28,13),bevel=0)
    p.r(EDGE,(0,0,162),571,540,15,Z,n=(58,25,12),bevel=0)
    p.d(WARM,(0,0,324),148,23,Z,n=(36,19,8))
    p.d(ANTHRACITE,(0,0,338),107,21,Z,n=(27,13,8))
    p.d(TURNED,(0,0,352),83,21,Z,n=(27,13,8))
    p.d(COLD,(0,0,-231),779,90,Z,n=(47,23,9))
    p.b(ANTHRACITE,(0,0,-271),(236,1466,68),32,8,steps=2)
    for s in SIGNS:
        p.b(COLD,(-891,469*s,246),(428,157,116),31,14,steps=2)
        p.d(TURNED,(-1072,469*s,259),82,301,Y,n=(19,9,6))
        p.b(CAST,(59*s,5,232),(11,1734,6),4,steps=0)
        if p.near:
            p.d(ANTHRACITE,(-1072,469*s,259),84,18,Y,n=22,bevel=0)
            p.d(WARM,(-1072,625*s,259),53,35,Y,n=20)
            rubs(p,(s*374,201,161.49),(299,36),WARM,Z,19*s,6)
            rubs(p,(s*243,-306,161.49),(222,53),ALU,Z,41*s,8)
    if p.near:
        for i in range(16):
            a=i*pi/8
            raised(p,(1092*cos(a),1092*sin(a),223),22,Z,ANTHRACITE,n=6)
        for i in range(8):
            a=i*pi/4
            raised(p,(127*cos(a),127*sin(a),333),9,Z,EDGE,n=6)


def p_45cae577(p):
    p.hero=(31,20)
    p.focus((-24,99,54),218,5,17)
    # A single rock, folded strata chipping off near the base and along the crest.
    wood="Veneer.Nut"
    p.slab(wood,(0,7,0),(285,14,146),43,4,steps=(9,5,2))
    p.hull(wood,[(9,273,128,33),(16,293,152,44),(23,296,154,46),
                 (28,288,147,45)],steps=(9,5,2))
    if p.hi:
        p.border("Timber.Oiled",(0,18,0),294,153,44,2.1,Y,n=(7,4,3))
        p.slab("Timber.Oiled",(0,27,0),(271,5,131),38,1)
    crest=[(-1,18),(-.945,60),(-.85,91),(-.71,105),(-.59,107),(-.5,123),(-.39,126),
           (-.29,118),(-.13,130),(-.015,133),(.07,130),(.17,143),(.25,147),(.29,144),
           (.38,131),(.48,132),(.56,123),(.615,107),(.74,106),(.87,84),(.97,37),(1,20)]
    def level(x):
        for (a,y),(b,q) in zip(crest,crest[1:]):
            if x<=b:return y+(q-y)*(x-a)/(b-a)
        return 20
    nc,nz=p.q(81,43,14),p.q(43,25,9)
    rings=[]
    hues=[]
    for i in range(nc):
        u=2*i/(nc-1)-1
        crag=level(u)+sin(u*43)*3+2.7*sin(u*92)+(3 if p.far else 0)
        f=(1.045-u*u)**.34
        # An oblique mineral seam follows the same angle as the scored face.
        scale=1+.032*sin(29*u)+.037*sin(81*u+1)+.058*cos(11*u-2)
        tint0=1.22+.12*cos(110*u)+.17*sin(16*u)
        row=[]
        for j in range(nz):
            a=TAU*j/nz
            s=supercos(sin(a),.51)
            v=(1+supercos(cos(a),.55))*.5
            y=23.7+v*crag
            chip=1.6*sin(104*u+13*a)+1.3*cos(4*a-35*u)+3.3*sin(a*7.1+u*17)
            fold=.47*sin(19*u+2*v)+.5*cos(44*u+3.5*v)+.55*cos(7*u-9*v)
            z=2.5*cos(u*5)+s*scale*f*(60-8*v+chip*.55+fold*5)+3*v
            y+=chip*v*.006*crag
            x=u*133-(y-36)*.138+3.9*sin(y*.05)
            row.append((x,y,z))
            c=tint0*(.86+.14*v+.087*sin(16*a+u*59))
            if .53<sin(91*u+.4*sin(a*5))<.87:c*=1.23
            hues.append((c,c*1.055,c*1.16))
        rings.append(row)
    rock=p.loft("Stone.Quartz",rings,crease=48)
    rock.colors[:]=hues
    facet(star_caps(rock))



def p_edd26142(p):
    p.hero=(-39,43)
    p.focus((40,33,0),117,-17,52)
    # A single extrusion around a through-bore, tapering from 38 to 17 mm.
    n=p.q(36,16,7)
    rings=[]
    for outer,z,e in ([(0,-21,0),(0,-23,1.2),(1,-23,1.2),(1,-21,0),
                        (1,21,0),(1,23,1.2),(0,23,1.2),(0,21,0)] if p.near else
                       [(0,-23,0),(1,-23,0),(1,23,0),(0,23,0)]):
        r=19-e
        path=[(r*cos(a),19+r*sin(a)) for j in range(n+1) for a in [pi*(j/n+.5)]]
        for x,y in [(17,0),(111,0),(171,0),(175,2),(175,15),(172,17.36),(111,24.68),(17,35.96)]:
            path.append((x-e if x>170 else x,y+e*(1 if y<10 else -1)))
        if outer:rings.append([(x,y,z) for x,y in path])
        else:
            rings.append([((13.45+e)*cos(a),19+(13.45+e)*sin(a),z) for k in range(len(path))
                          for a in [pi*(.5+k/n if k<=n else 1.5+(k-n)/9)]])
    closed_loft(p,TURNED,rings,crease=46)
    with p.group((0,38,0),Z,-atan(.12)*180/pi):
        for s in SIGNS:
            x=43
            z=10*s
            p.d(RED,(x,40.88,z),6.35,7.3,n=(29,13,5),bevel=1)
            if p.hi:
                p.r(ANTHRACITE,(x,38,z),8.5,5.7,2.7,n=(25,11,5),bevel=.4)
                p.d(EDGE,(x,39,z),6.97,1.7,n=(23,10,4))
        p.d("Light.Pilot",(15,39.36,0),4.5,4.7,n=(24,12,4))
        for j in range(3):
            x=73+34*j
            p.slab(ANTHRACITE,(x,38,0),(24,2.8,33),3,.63,steps=(3,2,0))
            if p.hi:
                for s in SIGNS:
                    p.slab("Resin.Graphite",(x+s*5.6,39,0),(10,2.7,28),1,.6,steps=(2,1,0))
                if p.near:
                    imprint(p,(x,40.35,0),["I","II","III"][j],6,ALU,Y,90,.078)
        if p.hi:
            p.r(WARM,(15,38,0),5.9,4,2.47,n=(22,10,5),bevel=.3)
            for j in range(3):
                with p.group((15,38,0),Y,j*60):
                    seg=p.q(41,22,10)
                    line(p,ANTHRACITE,[(15+16.7*cos(i*TAU/seg),38+.07*j,6.5*sin(i*TAU/seg))
                              for i in range(seg)],.71,n=(5,3,3),closed=True)
                    if p.near:p.s(RED,(26.7,38,-4.61),(1.31,.68,1.31),n=12,m=6)
            if p.near:
                imprint(p,(57,38.08,0),"TUNE",4.36,INK,Y,90,.105)
                rubs(p,(32,38.01,9),(8,3),ALU,Y,66,6)
    if p.hi:
        p.b(ABS,(175,8.5,0),(20,10,2.1),3,axis=X,steps=2)
        p.slab(ALU,(99,.61,0),(99,2.7,38),4,steps=2)
        for x in (27,155):
            for s in SIGNS:
                p.d(ABS,(x,-.4,s*16),3.8,2.6,n=(17,9,3))
                p.screw((x,7,22.94*s),1.83,mul(Z,s),WARM)
        if p.near:
            for s in SIGNS:
                rubs(p,(27,15,22.98*s),(25,7),WARM,mul(Z,s),17,5)
                p.b(ANTHRACITE,(79,6,22.94*s),(158,1.01,.53),.32,steps=1)
            for j in range(5):
                p.slab(ANTHRACITE,(127+3*j,-.79,0),(1,1,22),.31,steps=1)
    else:p.slab(ANTHRACITE,(98,0,0),(102,3,24),1)

