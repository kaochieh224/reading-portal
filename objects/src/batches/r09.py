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



def p_84448f02(p):
    p.hero=(33,27)
    p.focus((-94,70,128),277,12,26)
    hide="Hide.Bat"
    gold="Alloy.Gilt"
    def shell(y,h):
        p.slab(hide,(0,y,0),(465,h,334),27,9,steps=(6,2,1))
        if p.hi:
            p.border(ABS,(0,y+h*.29,0),458,326,29,6,Y,n=(8,4,3))
            p.border(WARM,(0,y-h*.32,0),465,333,26,4,Y,n=(7,4,3))
    shell(45,73)
    p.slab(ANTHRACITE,(0,81,0),(453,7,322),18,steps=(4,2,0))
    p.slab(GRIP,(0,85,0),(439,6,304),16,steps=2)
    stamp(p.slab("Light.Lining",(0,87,0),(413,5,283),17,1,steps=(4,2,0)),
          "Light.Lining",O,414,285,Y)
    p.d(WARM,(0,82,-160),9,398,X,n=(15,9,4))
    with p.group((0,83,-160),X,-61):
        shell(116,51)
        p.slab(ABS,(0,91,0),(457,13,327),26,steps=(4,2,1))
        stamp(p.slab(hide,(0,83,0),(418,8,278),15,2,steps=(5,2,0)),
              "Light.Satin",(8,0,-39),513,333,(0,-1,0))
        if p.hi:
            p.border("Hide.Piping",(0,84,0),428,299,13,7,Y,n=(7,4,3))
            p.border(gold,(0,89,0),451,320,19,3,Y,n=(6,4,3))
            for s in SIGNS:
                p.b(gold,(141*s,104,166),(58,27,12),7,steps=2)
                p.b(gold,(141*s,88,170),(35,21,7),3,steps=1)
                p.b(ABS,(141*s,83,174),(21,5,1.4),2,steps=1)
                if p.near:
                    rubs(p,(s*160,141.43,-50),(82,20),"Hide.Smoke",Y,24,6)
    p.wire(hide,[(-76,48,163),(-76,48,198),(-69,48,209),(-52,48,214),
                 (52,48,214),(69,48,209),(76,48,198),(76,48,163)],11.5,n=(12,7,4))
    if p.hi:
        p.slab("Glass.Honey",(0,90,0),(404,3.3,273),13,1,steps=3)
        p.border(gold,(0,82,0),453,319,17,4.4,Y,n=(6,4,3))
        p.rod(GRIP,(-52,48,214),(52,48,214),14,n=(15,9,4))
    for s in SIGNS:
        p.b(gold,(s*141,58,168),(61,44,13),8,2,steps=(3,1,0))
        if p.hi:
            p.d(gold,(76*s,48,170),17,19,Z,n=(20,9,5))
            p.b(CAST,(s*141,63,176),(49,23,9),4,steps=2)
            for j in range(3):
                x=141*s+14*(j-1)
                p.d(ABS,(x,62,179),10,11.7,X,n=(16,8,3),bevel=.66)
                if p.near:imprint(p,(x,62,188.87),"6",6,STITCH,Z,0,.117)
            for t in SIGNS:p.d(TREAD,(s*185,8,127*t),14,15,Y,n=(14,7,3))
            p.d(gold,(155*s,82,-161),11,43,X,n=(17,9,4))
            p.wire("Hide.Piping",[(205*s,48,-42),(223*s,91,-49),(211*s,125,-63),
                                   (209*s,180,-106)],6.4,n=(7,4,3))
            if p.near:
                p.screw((s*141,45,174.5),4,Z,WARM)
                p.screw((s*104,51,-167),3.6,BACK,ALU)
                rubs(p,(165*s,22,166.95),(67,11),"Hide.Smoke",Z,-12*s,4)
    if p.far:p.slab(TREAD,(0,8,0),(290,15,233),8)


def p_cb8b6fb4(p):
    p.hero=(27,24)
    p.focus((0,38,9),124,-16,29)
    # Pressed porcelain with a turned, unglazed foot ring.
    ivory="China.Pearl"
    sauce="Skin.Caramel"
    p.l(ivory,O,[(0,5),(46,5),(49,0),(53,0),(57,5),(80,9),(102,17),(129,21),
        (132,23),(130,25),(112,24),(84,18),(64,12),(42,11),(0,11)]
        if p.near else [(0,0),(51,0),(100,15),(131,21),(130,25),(84,18),(64,12),(0,11)],
        n=(66,29,12),bands={2:"Clay.Bisque"} if p.near else None)
    p.s(sauce,(0,11.5,0),(48,3.5,47),n=(34,17,7),m=(7,4,3),warp=.074)
    rings=[("Skin.Violet","Skin.Grilled"),("Skin.Tomato","Skin.Tomato"),
           ("Skin.Green","Skin.Pale"),("Skin.Orange","Skin.Golden")]
    # Vegetable rounds spiral up and draw inward. Each has a roasted skin and a softer core.
    total=p.q(22,17,6)
    for i in range(total):
        t=i/(total-1)
        peel,meat=rings[i%4]
        r=(32-9*t+sin(i*2.8)*1.4)*(1 if p.hi else 1.22)
        u=12-6*t*t
        a=3.83*pi*t+.27
        y=13.8+(48 if p.hi else 61)*t
        c=(u*sin(a),y,u*cos(a))
        h=p.q(1.29,1.71,6.61)
        first=len(p.parts)
        with p.group(c,Y,180*a/pi):
            def cut(k,i,a,r,h):
                return r*(1+.032*sin(4*a+.41*i)+.018*cos(7*a)),h+.073*cos(a*3)
            item=p.l(peel,c,[(r-.9,-h),(r,h-.5),(r-1.9,h),(r*.71,h+.13)]
                    if p.near else [(r,-h),(r,h)],
                    n=(23,12,5),shape=cut if p.near else None,bands={2:meat})
            for f in item.faces[-2:]:f.mat=meat
            if p.near:star_caps(item)
            if p.near and i==total-1:
                for j in range(7):
                    b=j*TAU/7
                    with p.group(c,Y,j*360/7):
                        p.s("Skin.Golden",add(c,(.7,h+.03,9)),(1.38,.59,2.75),n=7,m=4)
        for layer in p.parts[first:]:
            layer.transform(lambda x,y,z:(x,y+t*(.118*x-.105*z-.0019*(x*x+z*z)),z))
    if p.hi:
        # Broken, spoon-drawn ring of pepper sauce follows the slope of the plate.
        for i in range(p.q(23,15,5)):
            a=i*TAU/p.q(23,15,5)-.35
            r=72+1.7*sin(5*a)
            with p.group(O,Y,a*180/pi):
                c=(0,15+.31*(r-72),r)
                with p.group(c,X,-16):
                    p.s(sauce,c,(4+4*(1+cos(a*5)),1.43,3.6+sin(7*a)),
                        n=(11,6,4),m=(5,3,2),warp=.057)
        p.curve("Flora.Leaf",[(0,59,7),(6,73,1),(-11,77,-11),(-24,87,0)],
                (.91,.46),n=(6,4,3),k=(17,8,4))
        for j in range(5):
            c=bezier((0,59,7),(6,73,1),(-11,77,-11),(-24,87,0),.38+j*.134)
            with p.group(c,Y,70*j-28):
                p.s("Leaf.Cress",c,(9,1.67,4.67),n=(11,7,4),m=(6,3,2),warp=.035)



def p_b0a3ea2a(p):
    p.hero=(39,24)
    p.focus((48,0,5),74,56,13)
    blue="Pigment.Cobalt"
    pearl="China.Bone"
    gold="Gold.Ring"
    p.l(gold,O,[(17,-65),(20,-64),(22,-61),(22,40),(21.4,42),(22,43),
                (22,60),(21,62),(18,64)] if p.hi else [(20,-64),(22,-59),(22,60),(18,64)],
        X,n=(46,24,7),crease=47)
    p.d(blue,(63,0,0),17,4,X,n=(41,17,8))
    for x in (-56,50):
        p.r(gold,(x,0,0),23.8,20,5,X,n=(38,20,10),bevel=.62,start=p.q(0,pi/20,pi/10))
    if p.hi:
        p.r(WARM,(42,0,0),22.4,21.1,1.84,X,n=(42,21,9),bevel=0)
        p.r(gold,(64,0,0),18.5,16,4.5,X,n=(36,16,8),bevel=.44)
        p.r(gold,(-64,0,0),18,13.7,4,X,n=(36,14,8),bevel=.56)
        # Molar in relief. Two separate curved roots above the dark blue enamel.
        tooth=[(-10,7),(-6,10),(.1,9),(5,10),(9,8),(10,4),(7,-3),(5,-10),(3,-10),
               (1,-3),(-1,-2),(-4,-9),(-6,-10),(-7,-6),(-8,-2),(-10,2)]
        cutout(p,tooth,pearl,65.9,2.29,.036,steps=(4,2,1),axis=X)
    else:
        p.d(pearl,(65,0,0),8,3,X,n=6,bevel=0)
    # Bent enamel insets with diamonds of two colours separated by a fine gold stud.
    for i in range(p.q(6,6,2)):
        with p.group(O,X,360*i/p.q(6,6,2)):
            def jewel(x,w,h,mat,z):
                m=4 if p.near and w>6 else 2
                levels=[]
                for k in range(m+1):
                    a=(2*k/m-1)*(h/22)
                    b=max(.146,w*(1-abs(2*k/m-1)))
                    levels.append([(x+s*b,(z+e)*sin(a),(z+e)*cos(a)) for s,e in
                                  ((-1,-1.3),(1,-1.3),(1,0),(-1,0))])
                p.loft(mat,levels,crease=41)
            for j in range(3):
                x=-36+j*30
                jewel(x,14,10.5,pearl,22.21)
                if p.hi:jewel(x,10.4,8.2,blue if (i+j)%2==0 else "Enamel.Turquoise",22.65)
                if p.near:
                    jewel(x,3.93,3.08,pearl,22.98)
                    raised(p,(x+12,0,22),1.1,Z,WARM,n=7)
    if p.near:
        for j in range(14):
            a=TAU*j/14
            raised(p,(65.22,13.8*sin(a),13.8*cos(a)),1.01,X,gold,n=8)
        for x in (-60,-51,46,54):
            p.r(WARM,(x,0,0),22.21,21.84,.51,X,n=38,bevel=0)
    # A small flattened chord keeps both collars in contact.
    for item in p.parts:item.transform(lambda x,y,z:(x,max(y,-22.6),z))


def p_9aa5adc0(p):
    p.hero=(32,28)
    p.focus((73,371,134),376,26,41)
    board="Board.Flute"
    gum="Paper.Gum"
    cut="Paper.Cut"
    p.slab(board,(0,5,0),(433,10,390),6,2,steps=(4,2,0))
    for s in SIGNS:
        wall=p.b(board,(0,207,s*191),(433,410,9),4,1.81,steps=(5,2,0))
        side=p.b(board,(212*s,205,0),(378,407,10),4,2,axis=X,steps=(4,2,0))
        for part in (wall,side):
            mottled(part,lambda x,y,z:.5*max(0,1-y/115)+.17*sin(.07*x+z*.138),(.44,.32,.22))
        p.slab(board,(0,404,139*s),(418,7,101),4,1,steps=(3,1,0))
        p.b(gum,(0,365,196*s),(64,96,1.43),2.12,roll=1.2,steps=(2,1,0))
        with p.group((212*s,411,0),Z,(-17 if s>0 else 4)):
            p.slab(board,(109*s,413,0),(209,9,383),3,1.41,steps=(5,2,0))
            p.slab(gum,(18*s,417.5,0),(28,1.42,381),1.9,steps=(2,1,0))
            if p.hi:
                p.b(cut,(s*4.52,413,0),(379,6.4,1.23),1.12,axis=X,steps=1)
                for i in range(32):
                    p.b("Hide.Porter",(s*3.91,413,-177+11.4*i),(3,4,.76),0,0,
                        axis=X,roll=11*s,steps=0)
                if p.near:
                    for i in range(16):
                        z=12*i-23
                        p.slab(gum,(3.9*s,418,z),(p.rng.uniform(3,6),1.38,8),.7,roll=7*i,steps=1)
                    def curl(u,v):
                        return ((5+24*u)*s,418+v**2*(21+1.6*cos(u*11)),127+52*v)
                    p.skin(gum,curl,11,6,.72)
                    rubs(p,(138*s,417.48,116),(104,26),"Paper.Tide",Y,-31,6)
        if p.hi:
            p.b("Paper.Cut",(213*s,144,184),(11,275,7),1,steps=1)
            rubs(p,(s*141,66+s*27,195.48),(49+13*s,18),"Paper.Cut",Z,s*24,5)
            rubs(p,(s*179,294-s*34,195.45),(26,9),"Paper.Tide",Z,s*-23,4)
    # Slit the dried tape at the top, leaving shadows inside the open carton.
    p.slab("Paper.Carbon",(0,273,0),(419,7,379),3,1,steps=(4,2,0))
    label="Print.Delicate"
    for axis,pt in ((Z,(17,230,195.88)),(X,(217.56,226,-22))):
        with p.group(pt,axis,-2.5 if axis==Z else 2):
            tag=p.b("Paper.Fold",pt,(181,92,1.34),2,.32,axis=axis,steps=(3,1,0))
            stamp(tag,label,pt,181,92,axis)
    if p.near:
        for j in range(31):
            p.b("Paper.Cut",(-196+j*13,411.9,190),(3,1.7,7),0,0,steps=0)
        for s in SIGNS:
            for i in range(4-s):
                p.b(cut,(212*s,21+i*11,195.5),(9+5*sin(i),2.54,2.05),1,roll=-13+7*i,steps=2)
            rubs(p,(216.94*s,52,106),(61,23),"Paper.Cut",mul(X,s),31,7)



def p_8859f97c(p):
    p.hero=(26,23)
    p.focus((9,-7,16),91,-9,16)
    ivory="China.Bone"
    brown="Hide.Porter"
    n,m,b=p.q(88,44,14),p.q(19,10,5),p.q(6,4,3)
    # Sculpt the two faces of the whorl around polar stations. Four inset wells
    # replace patches of the outer skin, leaving a rounded ivory rim on each.
    def wall(r,t,back=False):
        a=TAU*t
        x=45.5*r*cos(a)
        y=46.8*r*sin(a)
        step=.40
        seam=((r-step*t-.178+step*.5)%step)-step*.5
        g=exp(-((seam/.044)**2))*min(1,r*12)
        z=24*sqrt(max(0,1-r*r))*(1-.123*g)+.83*cos(4*a)*r*(1-r)
        return (x+2.9*r*r,y,(-z if back else z))
    part=Part("whelk",ivory,66)
    rows=[]
    for j in range(m+b+1):
        r=j/m if j<=m else 1-((j-m)/b)**1.58
        rows.append([part.vertex(wall(r,i/n,j>m)) for i in range(n if 0<j<m+b else 1)])
    centres=[round(n*t) for t in (.693,.767,.845,.927)] if p.hi else []
    level=round(.762*m)
    for j,(a,c) in enumerate(zip(rows,rows[1:])):
        begin=len(part.faces)
        stitch(part,a,c)
        if j in (level-1,level):
            for i in sorted(centres,reverse=True):del part.faces[begin+i-1:begin+i+1]
    for i in centres:
        edge=[rows[level+y][i+x] for x,y in
              ((1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1))]
        for k,(radius,dip) in enumerate(((2.18,.14),(1.94,-.42),(1.86,-6.32))):
            if p.mid and k==1:continue
            neck=[]
            for j in range(8):
                a=j*pi/4
                x,y,z=wall((level+sin(a)*radius*m/46)/m,i/n+cos(a)*radius/(TAU*35))
                neck.append(part.vertex((x,y,z+dip)))
            stitch(part,edge,neck,(ivory,"Shell.Lip","Hide.Charred")[k])
            edge=neck
        part.face(edge,ABS)
    p.put(facet(part))
    if p.hi:
        path=[wall(.021+.705*j/122,((.021+.705*j/122)-.178)/.40) for j in range(123)]
        path=[(x,y,z+.53) for x,y,z in path]
        p.wire("Wax.Thread",path[::p.q(1,3,4)],.695,n=(6,4,3))
    if p.near:
        for offset in (0,.031):
            trail=[wall(.73+offset+.038*cos(i*.417),.139+.49*i/68) for i in range(69)]
            p.wire("Wax.Thread",trail,.48,n=5)
    # Flared mouth, the surviving nacre bands on its inner lip and a plaited lanyard.
    bore=[(20,20,19,15),(31,21,17,14),(40,24,12,10),(51,28,7,7.25),
          (55,29,7,7),(56,29,6,6.72),(56,29,4,4.54),(52,28,4,4.2),(45,25,6,6)]
    if p.far:bore=[bore[k] for k in (0,2,4,6,8)]
    rings=[]
    for x,y,h,d in bore:
        rings.append([(x,y+h*cos(a),d*sin(a)) for i in range(p.q(27,14,6)) for a in [TAU*i/p.q(27,14,6)]])
    horn=p.loft(ivory,rings,bands={6:"Shell.Banded",7:"Shell.Lip"} if p.hi else None,caps=(ivory,"Hide.Charred"))
    for idx,f in enumerate(horn.faces):
        if f.mat=="Shell.Banded":
            seg=len(rings[0])
            t=(idx%seg)/seg
            f.uv=((t,0),(t+1/seg,0),(t+1/seg,1),(t,1))
    if p.hi:
        p.t(brown,(46,26,0),10,1.51,X,n=(24,13,5),m=(7,4,3))
        p.d("Cloth.Jute",(48,24,-10),3.4,6,Z,n=(13,7,4))
    string=[(48,25,-8),(63,14,-22),(91,-18,-34),(88,-39.7,-47),
            (85,-43.21,-55),(17,-39,-76),(39,-13,-31),(44,2,-12),(43,10,-8),(43,26,-7)]
    p.curve("Hide.Piping",string,1.54,k=(23,11,5),n=(8,5,3))
    part.transform(lambda x,y,z:(x,max(y,-43.9),z))
    if not p.near:p.slab(ivory,(2,-42.82,0),(21,3.11,10),3)


def p_d306f5eb(p):
    from .b03 import p_d306f5eb as bus_meter
    bus_meter(p)
    p.hero=(22,15)
    p.focus((3,123,44),120,9,8)
    # Keep the original bezel, odometer and type. The 100 mph arc spans 252 degrees.
    needle=p.parts[4]
    a=radians(90-(53.15-50)*2.52)
    def point_to(x,y,z):
        u,v,_=rotate((x-25,y-100,0),Z,-radians(22))
        return add((25*cos(a),90+25*sin(a),z),rotate((u,v*(.75-.006*u),0),Z,a))
    needle.transform(point_to)
    remap(needle,needle.mat,"Enamel.Taillight")



def p_30ce4180(p):
    p.hero=(23,13)
    p.focus((-57,243,8),243,-28,22)
    # The boom and page clip share a clamp on the stand.
    p.d(OXIDE,(-70,8,0),91,16,Y,n=(50,25,9))
    p.d(COLD,(-70,17,0),58,11,n=(37,17,6))
    p.d(ANTHRACITE,(-70,68,0),11.3,108,n=(19,10,5))
    p.rod(WARM,(-70,103,0),(-70,103,-75),8.6,n=(15,8,4))
    p.rod(ALU,(-70,102,-74),(-70,211,-74),7.21,n=(16,8,4))
    p.rod(ALU,(-70,206,-76),(-70,206,-39),8,n=(16,8,4))
    p.rod(CAST,(-73,134,-73),(95,159,-28),6.6,n=(14,7,4))
    p.l(TURNED,(-70,0,0),[(16,98),(19,111),(20,119),(21,126),(24,132),(25,221),
            (24,236),(21,242)] if p.hi else [(16,99),(24,126),(25,241)],n=(42,19,6))
    p.l("Wire.Speech",(-70,0,0),[(26,234),(26,249),(25,292),(24,308),(20,315),(13,319),(4,320)]
        if p.hi else [(26,234),(23,305),(12,319)],n=(42,18,7))
    p.d(COLD,(-70,237,0),28,12,n=(37,16,6))
    if p.hi:
        for s in SIGNS:
            p.b(EDGE,(-70+s*25,273,0),(6,77,3),1.7,axis=X,steps=1)
            p.rod(COLD,(-70+48*s,148,0),(-70+48*s,211,0),3,n=(10,6,4))
            p.r(TURNED,(-70,179+33*s,0),51.6,45,7,n=(37,17,8),bevel=.9)
            p.r(ANTHRACITE,(-70,176+26*s,0),30,21,14,n=(31,15,7),bevel=1.3)
        for j in range(8):
            with p.group((-70,0,0),Y,j*45):
                p.wire(TREAD,[(-86,146,44),(-70,203,28),(-54,146,44)],1.52,n=(7,4,3))
                p.wire(ABS,[(-86,212,45),(-70,149,28),(-54,212,45)],1.39,n=(7,4,3))
        p.curve(TREAD,[(-70,110,0),(-68,25,0),(-31,96,-100),(-69,100,-72)],4.28,
                n=(9,5,4),k=(17,8,3))
        p.d(ABS,(-70,109,0),16.71,35,n=(21,10,4))
    else:
        p.r(COLD,(-70,206,0),51,20,15,n=7)
    sheet="Paper.Fold"
    with p.group((95,160,-26),X,-14):
        p.b(ANTHRACITE,(97,161,-32),(148,223,9),9,steps=(4,2,0))
        p.b("Paper.Tide",(97,161,-25),(155,224,6),4,roll=-2.3,steps=(3,1,0))
        page=p.b(sheet,(97,161,-21),(156,221,2.37),3,steps=(3,2,0))
        stamp(page,"Paper.Diction",(97,161,0),156,221)
        p.b(COLD,(97,269,-21),(69,23,20),6,steps=(3,2,0))
        if p.hi:
            p.d(ANTHRACITE,(97,263,-9),5.23,62,X,n=(15,8,4))
            p.b(ABS,(97,257,-15),(53,8,14),2,steps=2)
            p.border(WARM,(97,276,-18),33,28,6,2.6,n=(7,4,3))
    if p.near:
        p.b(ANTHRACITE,(-70,224,24),(17,12,3),3)
        p.d(COLD,(-70,224,26),3.31,2,Z,n=14)
        p.d(COLD,(-70,116,-74),11,22,X,n=14)
        p.screw((-58.99,116,-74),6,X,TURNED)
        p.b(EDGE,(-70,316,0),(32,4.5,8),1.7)
        p.curve(TURNED,[(-95,300,0),(-97,326,0),(-43,326,0),(-45,300,0)],2.01,n=7,k=22)
        p.r(COLD,(-70,291,0),25.9,24.1,2.35,n=32,bevel=0)


def p_021fc6d0(p):
    p.hero=(34,19)
    p.focus((8,52,73),118,19,16)
    # An oval crown with sprung, individually curved contacts. No mannequin.
    hub=section(p,ABS,[(78,0,5,18,26),(81,0,4,24,32),(88,0,3,26,33),
                      (94,0,2,23,29),(98,0,1,16,23)],n=(28,13,6))
    p.b(ANTHRACITE,(0,94,6),(29,43,9),8,axis=Y,steps=(4,2,0))
    p.l(COAL,O,[(8,90),(10,96),(9,102)],n=(22,12,4))
    for s in SIGNS:
        end=[(21,11,108),(58,6,89),(80,4,49),(87,4,-16),(65,6,-79),(27,4,-101)]
        for i,(x,y,z) in enumerate(end):
            if p.far and i in (1,4):continue
            start=(s*(11+6*sin(.65*i)),86,24-i*8)
            b=(s*x,y,z)
            c=(s*x*1.04,53,z*1.04)
            path=[start,(s*(x*.81+7),93-i*.71,z*.43),c,b]
            p.curve(COAL,path,(3.46,1.68),n=(7,5,3),k=(16,10,4))
            p.b(TREAD,b,(8,8,14),3,roll=0,steps=(1,0,0))
            if p.hi:
                if p.near and i%2==0:p.curve(ABS,[(u+s*2,v+1.32,w-1.11) for u,v,w in path],1,n=(5,4,3),k=(13,8,3))
                p.b(ANTHRACITE,(x*s,y+5,z),(6,15,9),0,steps=0)
                p.d(WARM,(x*s,y,z+7.04),2.09,1.66,Z,n=(8,6,3),bevel=.23)
                if p.near:
                    p.d(ABS,(s*(14+6*sin(.65*i)),87.2,23.72-i*8),4.48,9,X,n=9,bevel=0)
                    raised(p,(x*s,y+8,z+4.44),1.49,Z,ALU,n=6)
        if p.hi:
            p.b(ABS,(s*19,84,21),(9,14,25),3,steps=2)
            # Front branch splits toward the temples, ending in two broad leaf pads.
            p.curve(ABS,[(s*11,87,22),(s*7,80,102),(s*9,53,113),(s*34,34,111)],2.71,
                    n=(9,6,3),k=(17,9,4))
            p.b(COAL,(s*34,29,111),(24,13,6),6,roll=14*s,steps=(3,2,0))
            p.b(TREAD,(s*34,29,108),(22,11,7),4,roll=14*s,steps=(4,2,0))
    if p.near:
        p.d(ANTHRACITE,(0,102,0),5.17,1.7,n=19)
        for x in (-8,-4,0,4,8):
            p.b(PIT,(x,98.5,-12),(1.7,2,8),.4,steps=1)
        p.b(ABS,(0,87,-28),(23,10,13),3)
        for i in range(7):p.b(COLD,(i*2.3-6.9,86,-34),(1,4,2),.3,steps=1)



def p_9857e3f0(p):
    p.hero=(-24,25)
    p.focus((2,42,-15),73,13,-2)
    case=ANTHRACITE
    frame_mat="Metal.Chrome"
    glass="Glass.Compact"
    # Slim rectangular travel case with a folding cover, latch and knuckle hinge.
    p.slab(case,(0,3.4,5),(88,6.8,79),5,1.14,steps=(7,3,0))
    p.slab(WARM,(0,6.32,5),(87,2.18,78),5,.47,steps=(6,2,0))
    p.slab("Hide.Slate",(0,7.2,5),(82,1.79,73),3,.41,steps=(6,2,0))
    p.d(WARM,(0,7,-32),3.4,82,X,n=(27,12,5))
    p.b(ALU,(0,5,44),(19,6,4.2),2,steps=2)
    if p.hi:
        p.border(frame_mat,(0,7.38,5),83,73,4,.69,Y,n=(7,4,3))
        for i in range(5):
            p.d(frame_mat if i%2 else case,((i-2)*15,8.41,-32.33),3.31,14.38,X,n=(16,9,4))
        if p.near:
            rubs(p,(-19,8.08,11),(24,4),"Hide.Smoke",Y,-32,7)
            p.border(WARM,(0,7.16,5),85.6,76,4.4,.74,Y,n=6)
    with p.group((0,7,-32),X,-7):
        p.b(case,(0,45,-32),(89,78,7),6,1.14,steps=(9,4,0))
        p.b(WARM,(0,45,-28.47),(88,76,2.61),5,steps=(8,3,0))
        p.b(ABS,(0,45,-27.78),(83,73,1.6),5,steps=(6,3,0))
        if p.hi:
            p.border(EDGE,(0,45,-26.43),83,72,3,1.22,n=(8,4,3))
            p.border(WARM,(0,45,-35.2),78,68,3,1.13,n=(8,4,3))
            p.b(GRIP,(0,45,-35.6),(76,65,1.32),4,steps=3)
        p.b(ALU,(0,83,-29),(16,4,8),1,steps=2)
        # Opposite tilts and different silvering make the reflected light break at the crack.
        split=[(9.4,-2.8),(12,-2.37),(18,-2.72),(25,-.16),(29,.08),(32,-.61),
               (34,.14),(43,1.39),(47,1.17),(57,3.27),(58,2.65),(67,4.47),(78,4.95),(80.5,6.45)]
        for s in SIGNS:
            sections=[]
            for y,x in (split if p.hi else split[::6]+[split[-1]]):
                fx=x+s*(.47+.09*sin(.27*y))
                outer=s*(40.94-1.91*max(0,1-min(y-9.4,80.5-y)/2.53))
                sections.append([(fx,y,-27.36),(outer,y,-27.36),(outer,y,-25.28),
                                 (fx+.29*s,y,-25.29-s*.38),(fx,y,-25.77-s*.38)] if p.hi else
                                [(fx,y,-27.36),(outer,y,-27.36),(outer,y,-25.4),(fx,y,-25.48)])
            piece=p.loft(glass if s<0 else "Glass.Mirror",sections,crease=25)
            if p.hi:
                for i,f in enumerate(piece.faces[:-2]):
                    if i%5==3:f.mat=EDGE
                    if i%5==4:f.mat=CAST
            if p.near:
                for j in range(5):
                    p.b(ANTHRACITE,(s*(2.1+j*1.15),81.8,-25.02),(.68,2.04,.78),.24,steps=1)
                rubs(p,(27*s,25,-36.23),(14,4),"Dust.Seam",BACK,14*s,4)


def p_ae5fad8b(p):
    p.hero=(24,28)
    p.focus((-20,78,0),166,18,19)
    steel="Steel.Lancet"
    # A short hooked silhouette with the cutting edge on the inside of the curve.
    center=[(-19,71,18,5),(0,71,17,5.1),(19,70,16,4.03),(46,65,15.72,3.8),
            (71,54,14,3.3),(92,37,11,2.46),(108,18,6.49,1.33),(118,5,.52,.31)]
    profile=[(-1,-.06),(-.38,-.9),(.47,-1),(.91,-.68),(1,.02),(.91,.68),
             (.47,1),(-.38,.9),(-1,.06)]
    rings=[]
    pts=loft_spline(center,p.q(6,3,1))
    for i,(x,y,r,d) in enumerate(pts):
        dx,dy,*_=sub(pts[min(i+1,len(pts)-1)][:3],pts[max(i-1,0)][:3])
        t=atan2(dy,dx)
        rings.append([(x-r*u*sin(t),y+r*u*cos(t),d*v) for u,v in profile])
    blade=p.loft(steel,rings,crease=21)
    for idx,f in enumerate(blade.faces[:-2]):
        f.mat=[EDGE,steel,ALU,CAST,WARM,ALU,steel,EDGE,WARM][idx%9]
    p.l("Timber.Ebony",(0,71,0),[(15,-151),(18,-145),(16,-135),(13,-126),(13,-45),
           (16,-40),(17,-35),(16,-22),(11,-14)] if p.hi else [(15,-151),(13,-130),(13,-39),(16,-14)],
           X,n=(33,17,7))
    p.b(CAST,(-19,71,0),(14,57,35),6,3,steps=(5,2,0))
    p.d(WARM,(-10,71,0),18.43,11,X,n=(25,13,6))
    p.d(WARM,(-149,71,0),17.9,11,X,n=(23,10,5))
    p.b("Hide.Bat",(-24,24,0),(59,48,67),7,4,steps=(4,2,0))
    p.b("Hide.Piping",(-24,43,0),(44,15,58),5,steps=2)
    if not p.near:
        p.r(CAST,(-165,71,0),12.8,7.01,6,Z,n=(17,13,6),bevel=0)
    if p.far:return
    for j in range(15):
        x=-129+6.19*j
        with p.group((x,71,0),Z,(-12 if j%2 else 7)):
            p.r("Cloth.Jute" if j%2 else "Hide.Porter",(x,71,0),
                15.61+sin(1.2*j)*.42,10.91,6.31,X,n=(20,9,5),bevel=1.19)
    for s in SIGNS:
        p.d(ANTHRACITE,(-19,71,17*s),8.88,5,Z,n=(21,10,4))
        p.d(WARM,(-19,71,19*s),6,3.52,Z,n=6)
        p.d(CAST,(-146,71,s*14),4.7,9,Z,n=(12,7,4))
    p.d(ANTHRACITE,(-156,71,0),9,9,X,n=(15,7,4))
    if p.near:
        p.t(CAST,(-168,71,0),9.88,2.7,Z,n=26,m=8)
        for x in (-136,-34):
            p.r(WARM,(x,71,0),17.61,14.1,6.1,X,n=24,bevel=1.08)
        with surface_print(p,blade,0):
            rubs(p,(31,70,0),(18,3),WARM,Z,-18,4)
            rubs(p,(63,58,0),(15,4),PIT,Z,-23,4)



def p_ea5055a0(p):
    p.hero=(32,32)
    p.focus((-138,155,151),313,-22,36)
    shell="Hide.Ochre"
    edge="Hide.Calf"
    metal="Gold.Ring"
    ink="Hide.Itinerary"
    for y,h in ((78,149),(189,79)):
        leather=p.slab(shell,(0,y,0),(654,h,403),31,14,steps=(8,4,1))
        stamp(leather,ink,O,251,231,Y,turn=True,both=True)
        for direction in (X,Z):stamp(leather,ink,(4,150,9),230,201,direction,both=True)
        if p.hi:
            p.border(edge,(0,y+(h/2-13)*(1 if y>112 else -1),0),644,394,31,7,
                     Y,n=(7,4,3),steps=(6,3,1))
    p.slab(edge,(0,150,0),(661,23,406),31,4,steps=(7,3,1))
    if p.hi:
        p.border(WARM,(0,151,0),659,404,33,3.57,Y,n=(7,4,3))
        p.slab("Hide.Tobacco",(0,14,0),(652,11,403),27,2,steps=(6,3,1))
    for s in SIGNS:
        for t in SIGNS:
            p.d(edge,(s*278,6,152*t),23,12,n=(13,7,3))
            for y in (25,206):
                # Rolled corner cap with two flanges on the adjacent faces.
                c=(s*297,y,171*t)
                p.slab(metal,c,(64,41,64),17,8,steps=(2,1,0))
                if p.hi:
                    p.b(metal,(s*279,y,201*t),(64,27,8),0,1,steps=0)
                    p.b(metal,(s*326,y,151*t),(71,26,8),0,1,axis=X,steps=0)
                    if p.near:
                        raised(p,(s*256,y,205*t),5.9,mul(Z,t),WARM,n=8)
                        raised(p,(s*330,y,127*t),5.8,mul(X,s),WARM,n=8)
        p.b(metal,(s*222,148,204),(44,61,9),5,2,steps=(4,2,0))
        p.b(WARM,(s*222,143,211),(33,36,13),5,1.8,steps=(3,1,0))
        p.b(edge,(s*82,96,203),(46,51,10),15,3,steps=(3,2,0))
        if p.hi:
            p.b(metal,(s*82,98,210),(28,34,16),7,steps=2)
            p.d(metal,(s*222,164,216),7,39,X,n=(15,8,3))
            p.b(metal,(s*217,152,-203),(70,38,9),7,steps=1)
            p.d(WARM,(s*217,150,-207),8,79,X,n=(11,7,4),bevel=0)
            if p.near:
                p.b(ANTHRACITE,(s*222,143,217),(6,17,2),2.81,steps=1)
                p.screw((s*222,132,217.62),3.5,Z,CAST)
                p.screw((s*82,101,218),4.1,Z,WARM)
                rubs(p,(175*s,228.47,-97),(76,19),"Hide.Nap",Y,-11,4)
                rubs(p,(119*s,73,201.47),(76,33),"Hide.Scuffed",Z,23*s,5)
    p.curve(edge,[(-82,93,211),(-91,51,283),(88,51,283),(82,93,211)],13,
            k=(23,11,4),n=(11,7,4))
    p.b(metal,(0,150,202),(96,71,17),13,4,steps=(4,2,0))
    if p.hi:
        p.b(WARM,(0,151,212),(57,47,12),11,steps=3)
        p.b(metal,(0,151,217),(48,39,6),9,steps=3)
        p.d(ABS,(0,151,220),6,3,Z,n=(16,8,3))
        p.b(ABS,(0,143,220),(5.34,11,1.56),2,steps=1)
    if p.near:
        p.border("Hide.Porter",(0,228,0),583,335,13,2,Y,n=5,steps=4)
        for j in range(15):
            p.b("Wax.Thread",((j-7)*17,143,202.97),(9,1.71,.91),0,0,steps=0)
        for s in SIGNS:
            for t in SIGNS:raised(p,(s*36,150+t*23,210.4),4,Z,WARM,n=7)



def p_79cb7266(p):
    p.hero=(31,18)
    p.focus((41,207,152),284,25,23)
    copper="Copper.Diver"
    green="Scale.Verdigris"
    gold="Alloy.Patina"
    metal="Alloy.Foxed"
    # Oval breastplate, drawn copper bonnet and a cast threaded locking ring.
    with p.group(scale=(1.28,1,.95)):
        p.l(copper,O,[(119,65),(128,26),(162,0),(186,0),(189,12),(180,23),(150,34),(108,104)]
                 if p.hi else [(186,0),(186,19),(111,93)],n=(33,18,9),bands={4:metal})
    dome=p.l(copper,O,[(107,66),(115,83),(116,99),(118,119),(137,153),(149,193),
        (152,235),(148,282),(130,325),(102,355),(74,372),(39,387),(0,390)] if p.hi else
        [(110,72),(151,183),(148,289),(101,354),(0,389)],n=(41,20,9),crease=63)
    p.r(metal,(0,101,0),138,103,31,n=(32,16,6),bevel=0)
    # Three separate plate glasses. The front screw-in faceplate has a captured hinge.
    for j in (0,-1,1):
        with p.group(O,Y,j*78):
            r=71 if j else 106
            z=144 if j else 153
            p.d(metal,(0,228,z-18),r,56,Z,n=(26,14,6),bevel=0)
            p.d("Glass.Smoke",(0,228,z+18),r*.801,22,Z,n=(25,13,6),bevel=0)
            if p.hi:
                p.r(gold,(0,228,z+24),r*.977,r*.737,31,Z,n=(26,15,6),bevel=4)
                p.r(green,(0,228,z+12),r*.999,r*.932,9,Z,n=(25,13,6),bevel=0)
                for l in (-1,0,1):
                    h=r*.398*l
                    w=sqrt((r*.79)**2-h*h)
                    p.rod(WARM,(h,228-w,z+32),(h,228+w,z+32),4.2,n=(6,4,4))
                for t in SIGNS:p.rod(metal,(-r*.78,228+t*19,z+34),(r*.78,228+t*19,z+34),4,n=(6,4,3))
                if p.near:
                    for k in range(6):
                        a=TAU*(k+.5)/6
                        raised(p,(r*.853*sin(a),228+r*.853*cos(a),z+39),5.3,Z,WARM,n=6)
                    tarnish(p,(0,228,z+39.52),r*.849,fill="Mineral.Salt",scale=1.18,steps=5)
    p.d(gold,(0,348,-111),32,64,Z,n=(17,12,5))
    hose=[(0,348,-147),(0,371,-285),(299,395,-205),(301,180,-89),
          (307,91,-61),(304,28,-28),(281,24,101),(253,18,233),(175,22,248),(23,23,261)]
    p.curve(TREAD,hose,19,n=(10,7,4),k=(13,8,3))
    if p.far:
        p.b(metal,(0,398,0),(42,49,24),4)
        return
    p.d(green,(0,348,-144),26.5,28,Z,n=(15,10,4),bevel=0)
    p.r(gold,(0,98,0),142,118,12,Y,n=(33,16,6),bevel=0)
    p.b(gold,(-94,228,172),(35,64,52),8,steps=2)
    p.d(metal,(-99,227,186),16,89,Y,n=(14,9,5))
    p.d(metal,(94,229,182),13,54,Z,n=(14,8,5))
    p.d(WARM,(94,229,208),7,62,Y,n=(13,7,4))
    p.d(metal,(32,23,260),23,31,X,n=(15,9,5))
    p.d(ABS,(17,23,260),12,5,X,n=(13,6,4))
    p.d(WARM,(0,378,0),52,28,Y,n=(20,11,6))
    p.t(metal,(0,396,0),25,6,Z,n=(19,11,6),m=(6,4,3))
    if p.near:
        for i in range(10):
            a=(i+.5)*TAU/10
            x,z=1.28*171*cos(a),.95*171*sin(a)
            p.d(WARM,(x,24,z),9,24,n=6,bevel=0)
            p.d(green,(x,23,z),15,7,n=7,bevel=0)
        for k in range(5):
            p.r(metal,(62+k*13,22,258-k),21,17,5,X,n=10,bevel=0)
        mottled(dome,lambda x,y,z:max(0,1-abs(y-127)/65)*(.55+.49*sin(.105*x+.071*z)),(.13,.75,.86))
        mottled(dome,lambda x,y,z:max(0,1-abs(y-319)/34)*(.26+.29*cos(.044*x+.051*z)),(.36,.98,.99))



def p_eff55161(p):
    p.hero=(26,9)
    p.focus((43,1341,99),884,17,14)
    lilac,shade,yellow="Mortar.Lilac","Paint.Vacation","Paint.Custard"
    p.b(lilac,(0,1108,-44),(1342,2216,180),22,14)
    p.b(shade,(0,1022,49),(957,2042,41),13,7)
    p.b(lilac,(0,1035,72),(917,2006,31),9,5)
    for s in SIGNS:
        p.b(yellow,(517*s,1066,59),(87,2123,147),9,4)
        p.b(shade,(558*s,1068,72),(19,2123,136),7,steps=2)
    p.b(yellow,(0,2098,61),(1127,84,151),12,5)
    p.slab("Stone.Ash",(0,17,88),(1193,39,318),29,6)
    p.slab(ALU,(0,33,171),(991,19,105),12,3,steps=2)
    p.b(yellow,(0,1589,89),(355,175,26),59,8,steps=(9,4,1))
    p.b(shade,(0,1589,107),(322,147,18),52,5,steps=(8,3,1))
    p.b(ANTHRACITE,(370,980,94),(91,284,43),14,6,steps=(4,2,0))
    p.d(WARM,(370,922,154),41,113,Z,n=(24,11,6))
    if p.far:return
    for side in SIGNS:
        for h in ((218,1042,1855) if side<0 else ()):
            p.d(PIT,(-466,h,79),16,129,n=(18,8,4))
            p.b(WARM,(-427,h,91),(61,84,19),7,steps=2)
        p.b("Paint.Vacation",(499*side,1025,126),(12,2041,26),5,steps=1)
        p.screw((side*128,1590,115.96),8,Z,ALU)
    p.d(ABS,(370,1061,116),29,13,Z,n=(26,12,5))
    p.d(WARM,(370,1061,128),21,21,Z,n=(23,11,5))
    p.b(ABS,(370,1061,138),(9,22,7),3,steps=2)
    p.d(COLD,(370,922,185),43,38,Z,n=(29,12,5))
    p.d("Metal.Chrome",(0,1422,85),24,19,Z,n=(24,11,5))
    p.d("Glass.Obsidian",(0,1422,94),15,9,Z,n=(24,11,5))
    p.b(shade,(0,131,92),(822,87,34),7,3,steps=2)
    if p.near:
        imprint(p,(0,1589,116.4),"16",91,yellow,Z,0,.127,1.06)
        p.screw((369,980,115.5),7,Z,COLD)
        for t in SIGNS:
            for j in range(3):p.screw((-433,(218,1040,1856)[j]+t*23,100.34),7,Z,WARM)
            rubs(p,(367*t,231,87.48),(54,92),shade,Z,73,7)
            rubs(p,(518*t,78,132.49),(61,44),"Paint.Cream",Z,14,5)
            rubs(p,(222*t,136,109.07),(188,37),lilac,Z,19,6)
        for j in range(5):p.screw((j*171-342,42.48,145),8,Y,PIT)
        for y in (759,854):rubs(p,(348,y,87.47),(132,37),shade,Z,29,4)
    else:
        p.b(yellow,(-31,1589,118),(14,88,8),3,steps=1)
        p.r(yellow,(40,1571,117),30,14,9,Z,n=11,bevel=0)
        p.b(yellow,(23,1604,118),(15,69,8),2,roll=-20,steps=1)



def p_f2980701(p):
    p.hero=(34,13)
    p.focus((77,229,88),318,31,21)
    olive="Cloth.Armour"
    binding="Cloth.Ranger"
    cuff="Cloth.Olive"
    def pad(k,i,a,r,h):
        g=r*(1+.019*sin(a*11+h*.031)+.014*cos(4*a-h*.022))
        return g,h+h/100*(12*cos(2*a)+5*sin(7*a+h*.031))
    # Overlapping ballistic collar, tucks in the outer cover and recessed neck opening.
    with p.group(scale=(1.11,1,1.094)):
        p.l(olive,O,[(122,0),(188,0),(211,13),(212,37),(203,71),(186,104),(166,128),
                (143,128),(107,89),(99,34),(101,5)] if p.hi else
                [(124,0),(194,0),(211,44),(173,119),(109,86)],n=(45,21,8),
                loop=True,shape=pad,bands={3:binding,7:cuff,8:cuff,9:ABS} if p.hi else None)
    # Empty cloth-lined helmet. The open section of the back shell stops at the two pivots.
    p.l(olive,(0,0,-17),[(0,277),(107,265),(143,271),(146,291),(132,325),(112,352),
            (82,372),(28,384),(0,385)] if p.hi else [(0,263),(146,275),(111,348),(0,386)],
            n=(43,22,8),bands={0:"Cloth.Coal",1:binding})
    sweep(p,binding,(0,0,-17),[(141,90),(156,223),(144,293),(104,275),(84,102)]
            if p.hi else [(144,88),(147,283),(93,278),(89,102)],(73,287),
            n=(28,14,6),axis=Y,bands=None)
    def visor(u,v):
        a=2.37*(u-.5)
        r=168+6.5*sin(pi*v)
        return (r*sin(a),108+175*v+12*cos(a*1.6)*(v-.33),20+(r+16)*cos(a)-21*v)
    p.skin("Glass.Ballistic",visor,(12,7,3),(29,14,6),8.6,edge="Glass.Smoke")
    for v in (0,1):
        n=p.q(31,13,5)
        p.wire(TREAD,[visor(i/(n-1),v) for i in range(n)],8.5 if v else 5,n=(8,5,3))
    for s in SIGNS:
        p.b(olive,(s*142,171,-11),(162,196,46),33,16,axis=X,steps=(5,2,0))
        p.d(ABS,(s*152,260,70),28,81,X,n=(25,12,5))
        if p.hi:
            p.b(binding,(s*161,183,50),(106,160,26),18,6,axis=X,steps=2)
            p.b(olive,(s*167,178,-41),(105,114,24),19,7,axis=X,steps=2)
            p.b(cuff,(s*179,172,-41),(44,107,11),6,axis=X,steps=2)
            p.d(ANTHRACITE,(s*192,260,70),22,9,X,n=(21,11,5))
            p.d(COLD,(s*197,260,70),10,8,X,n=6)
            p.wire(TREAD,[visor((s+1)/2,j/10) for j in range(11)],7,n=(7,4,3))
            p.b(olive,(s*75,61,199),(147,97,39),19,9,roll=-s*4,steps=2)
            p.b(binding,(s*45,61,218),(78,73,17),8,roll=-s*4,steps=2)
        if p.near:
            p.screw((s*179,138,-12),6,mul(X,s),WARM)
            p.b(ABS,(s*165,230,87),(27,71,26),8,axis=X,steps=2)
            for i in range(4):p.b(TREAD,(s*184,179+i*11,-41),(37,4,4),1,axis=X,steps=1)
    if p.hi:
        p.b("Rubber.Charcoal",(0,213,-165),(131,127,38),18,steps=2)
        p.b(olive,(0,153,-175),(174,79,39),15,steps=2)
        p.b(ABS,(0,65,226),(67,46,21),9,roll=3,steps=2)
        p.b(ANTHRACITE,(0,65,237),(47,29,7),6,roll=3,steps=1)
        p.b(binding,(0,293,157),(119,43,35),8,steps=2)
        if p.near:
            for j in range(7):
                p.b(ANTHRACITE,(0,216+8*j,-185),(91,4.5,9),2,steps=1)
            p.b("Cloth.Khaki",(0,294,175),(96,23,7),4,steps=2)
            imprint(p,(0,294,178.5),"04",13,STITCH,Z,0,.114)
            for s in SIGNS:
                p.screw((s*42,294,178.45),4.9,Z,OXIDE)
                p.b("Cloth.Coal",(s*88,214,49),(72,114,55),19,steps=3)
                p.b(cuff,(s*91,212,75),(56,98,21),17,steps=4)
                p.b(binding,(s*88,200,86),(36,24,4),4,steps=2)


def p_a27ef7c6(p):
    p.hero=(31,21)
    p.focus((-47,69,108),192,-13,29)
    hat="Felt.Cabernet"
    ribbon="Cloth.Plum"
    n=p.q(68,31,12)
    def edge(y,rx,rz,k=0):
        return [((rx+1.15*sin(5*a+y*.02))*sin(a),y+k*(1-cos(2*a))*.5+.01*y*sin(3*a),
                  (rz+.98*cos(7*a-y*.021))*cos(a)) for i in range(n) for a in [i*TAU/n]]
    profile=[(188,79,101),(151,88,108),(62,85,102),(6,85,105),(0,87,107),(0,98,118),
          (3,134,150,14),(7,139,155,15),(11,138,154,15),(15,129,147,14),(13,97,117),
          (26,96,116),(121,94,112),(179,102,125),(202,106,127),(209,104,124),
          (211,95,115),(210,59,69)]
    if p.far:profile=[profile[i] for i in (1,4,5,7,9,10,12,14,16)]
    crown=p.loft(hat,[edge(*s) for s in profile],crease=53,bands={0:"Cloth.Satin",
                1:ABS,2:"Hide.Bat",3:"Hide.Piping",6:ribbon,7:"Felt.Velvet",15:"Felt.Velvet"}
                if p.hi else {0:ABS,2:ABS})
    star_caps(crown)
    for i,(x,y,z) in enumerate(crown.vertices):
        dust=.81+.13*sin(x*.059+z*.134)+.096*sin(x*.173+y*.07)+.25*(y/211)**5
        crown.colors[i]=(dust,dust*.97,dust*.93)
    if p.hi:
        closed_loft(p,ribbon,[edge(22,96,115),edge(21,99,119),edge(41,97,118),
                     edge(58,98,117),edge(56,92,107)],crease=38)
        p.wire("Felt.Velvet",edge(9,138,154,15),2.31,n=(8,4,3),closed=True)
        with p.group(O,Y,-45):
            p.b("Cloth.Wine",(1,41,105),(72,31,14),6)
            p.b("Cloth.Plum",(0,41,113),(21,38,12),6)
            for s in SIGNS:p.b(ribbon,(s*21,41,108),(34,36,12),7,roll=7*s,steps=2)
        if p.near:
            p.wire("Felt.Velvet",edge(204,105.52,126),1.71,n=6,closed=True)
            for h in (24,54):
                p.wire("Wool.Bordeaux",edge(h,98,117.61),1.2,n=6,closed=True)
            # More of the nap has worn off at the corners where the brim was pinched.
            for j,(x,y,z) in enumerate(crown.vertices):
                if y>173 or y<24:
                    lift=1+.31*exp(-((x+43)/46)**2)*(.72+.28*sin(z*.15))
                    crown.colors[j]=mul(crown.colors[j],lift)

