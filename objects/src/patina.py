"""Manufacturing and weathering maps. Coordinates are tile-local, not scene lighting."""
import numpy as np
from PIL import Image, ImageDraw
import textures as tx
from textures import pbr, field, ramp, mix, light

R=np.random.default_rng(728019)
TAU=np.pi*2


def layers(n=512):
    tx.R=np.random.default_rng(321908)
    y,x=np.mgrid[0:n,0:n]/n
    def noise(s): return field(s,(n,n))
    return x,y,noise


def scores(n,count,span=1.,angle=.2):
    image=Image.new("L",(n,n))
    brush=ImageDraw.Draw(image)
    for i in range(count):
        x,y=R.uniform(-.15,1.15,2)*n
        a=angle+R.normal(0,.24 if i%3 else 1.6)
        r=n*span*R.uniform(.009,.235)**1.2
        w=1+int(i%9==0)
        for u in (-n,0,n):
            for v in (-n,0,n):
                brush.line((x+u,y+v,x+u+r*np.cos(a),y+v+r*np.sin(a)),int(R.integers(70,252)),w)
    return np.asarray(image)/255.


def stock():
    x,y,N=layers()
    grit=N(512)
    stain=N(4)+.55*N(10)+.23*N(36)
    fibres=N((225,6))*.47+N((74,3))*.39
    tooth=N(38)+.6*N(87)+.47*grit
    rub=scores(512,295)
    cut=scores(512,610,.54,-.93)
    drops=N((8,73))*.57+N((2,49))*.34+.14*grit
    wash=ramp(.48,1.83,stain*.62+drops)
    pits=ramp(1.92,2.94,tooth+.47*stain)
    # Cast iron, intermittently soaked along rolled seams and then re-polished.
    rust=ramp(.55,1.76,stain*.6+.77*drops+.24*tooth)
    chipped=np.maximum(ramp(1.2,1.79,.59*stain+.47*tooth+.23*N(12)),pits*.6)
    steel=light((148,149,145),.94+.112*fibres+.076*grit+.078*stain-.27*pits)
    steel=mix(steel,(93,65,47),rust*.88)
    steel=mix(steel,(213,206,192),np.clip(.73*rub+.48*cut,0,1))
    pbr("steel",steel,.14*fibres-.21*rust-.61*pits-.26*rub-.18*cut+.09*grit,
        .38+.28*rust+.068*fibres+.067*grit-.146*rub,1-.68*rust-.3*pits,intensity=.41)
    # Age the binder, reveal the primer and let small exposed flecks catch light.
    scrapes=np.clip(.94*rub+.78*cut+.34*pits,0,1)
    enamel=light((219,217,214),.91+.061*grit+.083*stain-.28*wash)
    enamel=mix(enamel,(102,96,82),chipped*.89)
    enamel=mix(enamel,(248,238,219),np.clip(.8*scrapes+.54*ramp(.73,1,chipped),0,1))
    pbr("lacquer",enamel,.055*grit-.83*chipped-.69*scrapes-.19*wash,
        .41+.13*wash+.16*chipped+.058*grit+.069*stain-.19*scrapes,
        .21+.61*chipped+.48*scrapes,intensity=.38)
    # Rubber blooms a dusty grey in unhandled areas. Oils polish high points.
    dull=ramp(-.4,1.68,N(5)+.41*N(18)+.27*N(74))
    dust=ramp(1.08,2.21,N(24)+grit*.51+.19*stain)
    elastomer=light((49,47,44),.76+.53*dull+.128*tooth+.24*dust+.41*scrapes)
    elastomer=mix(elastomer,(119,114,103),dust*.43)
    pbr("rubber",elastomer,.27*grit+.076*tooth-.43*cut+.15*dust,
        .53+.23*dull+.11*dust+.051*grit,intensity=.33)
    resin=light((57,54,51),.74+.48*dull+.064*grit+.15*fibres+.22*wash)
    resin=mix(resin,(170,162,142),np.clip(.62*rub+.23*cut+.23*pits,0,1))
    pbr("bakelite",resin,.048*grit-.63*rub-.36*pits-.27*cut,
        .29+.27*wash+.11*dull+.043*grit-.08*rub,.7-.31*dust,intensity=.41)
    flowers = ramp(.13,1.19,stain*.65+.43*drops+.27*tooth)
    copper = mix(light((134,112,80),1+.092*grit+.13*fibres), (61,54,43), rust)
    aged = mix(copper,light((80,98,84),1+.124*tooth),flowers)
    aged = mix(aged,(175,155,123),np.clip(.72*rub+.38*cut,0,1))
    pbr("oxide",aged,.17*fibres-.52*pits+.61*flowers+.087*grit,
        .33+.34*flowers+.052*grit+.13*rust, .94-.65*flowers-.32*rust,intensity=.53)
    # Powder compacts under a tyre but remains pale in its sheltered flanks.
    talc=ramp(-1.06,1.31,N(6)+.61*N(22)+.34*N(63)+.42*grit)
    rock=mix((77,77,74),(148,146,142),np.clip(.73*talc+.21+.13*grit,0,1))
    rock=light(rock,1+.111*grit-.34*pits+.13*scrapes)
    pbr("silt",rock,.54*talc-.65*pits+.21*grit-.4*cut,.49+.32*talc+.079*grit,
        1-.73*talc,intensity=.45)


def skins():
    x,y,N=layers()
    grain=N(512)
    lines=N((92,7))+.47*N((202,23))
    fox=N(5)+.49*N(17)+.32*N(61)
    scratch=scores(512,242,1,-.53)
    # A fibrous pull-up hide changes colour at flex points. Creases are radial
    # cracks in the finish over the darker collagen, not the stitches themselves.
    tx.N=512
    _,edge=tx.cells(45,.22)
    _,stress=tx.cells(8,.33)
    crack=(1-ramp(0,.066,stress))*ramp(-.6,1.45,fox+.24*grain)
    pore=1-ramp(.01,.23,edge)
    polished=ramp(-1.31,.94,fox+.12*grain)
    dye=light((145,108,79),.86+.112*fox+.063*grain-.26*crack-.12*pore+.27*scratch)
    pbr("hide",dye,-.42*pore-.61*crack+.18*grain-.47*scratch,
        .68-.24*polished+.088*pore+.06*grain,intensity=.36)
    leather=mix((63,42,34),(137,107,82),ramp(-1.48,1.63,fox+.15*grain))
    leather=light(leather,1-.092*pore-.39*crack+.052*lines+.068*grain)
    leather=mix(leather,(196,172,139),np.clip(.81*scratch+.28*crack*polished,0,1))
    pbr("pullup",leather,-.41*pore-.59*crack+.17*grain-.59*scratch,
        .62-.23*polished+.077*pore+.068*grain+.19*scratch,intensity=.42)
    tx.save("nap",light((177,154,131),1+.075*fox+.041*lines-.087*pore-.26*crack+.053*grain+.23*scratch))
    tx.N=384
    # Radial cut through a spherical spindle. UV wraps the circumference.
    lat=np.pi*(y-.5)
    v=.5+.5*np.sin(lat)
    ray=np.cos(lat)*np.cos(TAU*x)
    coord=v+.076*ray+.055*ray**2+.017*np.sin(ray*7+lat)+.005*N(8)+.012*np.sin(v*13+ray*4)
    annual=np.sin(TAU*(coord*18+.035*lines))
    late=ramp(.19,.96,annual)
    pore=ramp(1.15,2.16,lines+.47*grain)
    spin=np.sin(TAU*(y*167+.02*grain))*.041
    sap=light((145,106,75),.94-.155*late-.215*pore+.079*fox+.079*lines+spin)
    pbr("lathe",sap,-late*.19-.45*pore+.085*grain+spin,
        .52+.084*late-.046*fox+.032*grain,intensity=.41)
    # Humidity migrates in from the dial bezel and dries against the paper.
    r=np.hypot(x-.5,y-.5)*2
    db=np.hypot(x-.34,y-.82)+.008*N(19)+.002*N(83)
    tide=ramp(.205,.193,db)-ramp(.198,.187,db)
    foot=ramp(.209,.171,db)
    edge=ramp(.68,1.03,r+.044*N(9)+.011*grain)
    fleck=ramp(1.74,2.91,N(135)+.36*grain+.11*fox)
    face=light((193,170,126),.98+.049*grain+.063*fox-.35*edge-.25*tide-.14*foot)
    face=mix(face,(85,65,39),fleck*.8)
    # Ink on paper shares the dial's aging and carries no sticker backing.
    from lettering import PATHS
    label=Image.new("L",(1024,1024))
    lettering=ImageDraw.Draw(label)
    for i in range(1,13):
        a=i*np.pi/6
        cx,cy=512+356*np.sin(a),512-356*np.cos(a)
        for j,d in enumerate(str(i)):
            left=cx+(j-(len(str(i))-1)/2)*49-18
            for line in PATHS[int(d)].split():
                xy=[(left+9*int(q),cy-34+int(v)*11) for q,v in zip(line[::2],line[1::2])]
                lettering.line(xy,fill=239,width=9,joint="curve")
    pigment=np.asarray(label.resize((512,512),Image.Resampling.LANCZOS))/255.
    face=mix(face,(38,32,23),pigment*np.clip(.95+.081*grain,0,1))
    pbr("dial",face,.128*grain+.21*fleck+.41*tide,.77+.047*grain-.041*edge,intensity=.28)


def friction():
    x,y,N=layers(1024)
    r=np.hypot(x-.5,y-.5)*2
    a=np.arctan2(y-.5,x-.5)
    grit=N(1024)
    wear= .49*np.sin(491*r)+.24*np.sin(1129*r)+.42*np.sin(747*r+np.sin(38*r)*3)
    blue=ramp(.1,.92,np.sin(a*4+1.2)*.46+.73*np.sin(r*26)+.18*N(15))
    heat=ramp(.82,.63,r)+ramp(.9,1.01,r)
    oxide=mix((133,101,73),(75,80,100),blue)
    metal=mix((160,156,146),oxide,np.clip(heat+.21*blue,0,1))
    band=sum(np.exp(-((r-u)/.0045)**2) for u in (.67,.703,.736,.783,.84,.926,.985))
    scored=light(metal,.94+.092*wear-.19*band+.034*grit+.038*N(7))
    pbr("rotor",scored,.29*wear-.53*band+.043*grit,.31+.074*wear+.067*band+.13*heat,
        .95-.12*heat,intensity=.45)


def calligraphy():
    x,y,N=layers(1024)
    fine=N(1024)
    water=N(13)+.42*N(74)
    r=np.hypot((x-.5)*1.47,y-.47)
    a=np.arctan2(y-.47,(x-.5)*1.47)
    rho=r-.329-.012*np.cos(a*3+.25)-.003*np.sin(8*a)-.002*water
    weight=.013+.008*np.sin(a*3+.7)+.007*np.cos(a*5+2)+.009*np.sin(2*a)
    brush=.006+np.maximum(.004,weight)
    ink=ramp(brush+.004,brush-.004,abs(rho)+.002*fine)
    striae=np.sin(1200*rho+.7*water+3*np.sin(5*a))
    veil=ramp(-.58,1.22,striae+.55*fine+.4*np.cos(a*6))
    ink*=1-.61*veil*ramp(.003,.018,abs(rho))
    image=Image.new("L",(1024,1024))
    draw=ImageDraw.Draw(image)
    for _ in range(268):
        az=R.uniform(-np.pi,np.pi)
        da=R.normal(0,.14)
        def pt(t):
            d=.329+.012*np.cos(az*3+.25)+t
            return (int(512+1024*np.cos(az)*d/1.47),int(481+1024*np.sin(az)*d))
        scale=R.uniform(.002,.026)
        u,v=pt(R.normal(0,.048))
        k=R.uniform(.5,3.3)
        draw.ellipse((u-k,v-k,u+k,v+k),fill=int(R.integers(90,255)))
        if R.uniform()<.33:
            u,v=pt(0)
            j,h=pt(R.normal(.016,.044))
            for t in np.linspace(0,1,22):
                q=(1-t)*u+t*(j+da*77)+R.normal(0,1.15)
                b=(1-t)*v+t*h+R.normal(0,.62)
                if R.random()<.41*t: continue
                rad=R.uniform(.58,3.4)*(1.35-t)
                draw.ellipse((q-rad,b-rad,q+rad,b+rad),fill=int(R.integers(57,249)))
    ink=np.maximum(ink,np.asarray(image)/255)
    ink*=np.clip(.93+.091*N(41)+.058*water+.061*fine,.06,1)
    wipe=ramp(.1,1.2,N((51,4))+.32*N(12))
    edge=ramp(.39,.5,np.maximum(abs(x-.5),abs(y-.5)))
    board=light((209,211,198),.97-.047*wipe-.155*edge+.018*water+.017*fine)
    board=mix(board,(25,25,25),ink*(.95+.052*water))
    pbr("inkwash",board,ink*.31+fine*.027,.34+.25*ink+.031*wipe+.02*water,intensity=.22)


def woven():
    # Round wires alternately pass above and below each other. Valleys reveal
    # the dark acoustic foam, crests have had their oxide rubbed away.
    x,y,N=layers()
    grit=N(512)
    u,v=(x+y)*np.pi*12,(x-y)*np.pi*12
    cross=np.cos(u)*np.cos(v)
    a=np.sqrt(np.maximum(0,1-(np.sin(u)/.68)**2))
    b=np.sqrt(np.maximum(0,1-(np.sin(v)/.68)**2))
    height=np.maximum(a*(.68+.32*cross),b*(.68-.32*cross))
    wire=ramp(.03,.28,height)
    rub=ramp(.33,.99,height)
    nickel=light((94,91,86),.57+.89*rub+.089*N(8)+.077*grit)
    face=mix(light((24,24,23),1+.15*grit),nickel,wire)
    pbr("mesh",face,height*6+.055*grit,.85-.36*wire-.21*rub+.042*grit,
        .14+.85*wire,intensity=.59)


def aggregate():
    x,y,N=layers()
    fines=N(512)
    stone=.63*N(89)+.29*N(193)+.21*fines
    drips=N((5,51))+.76*N((4,18))+.53*N(6)
    film=ramp(.35,1.8,drips+.36*stone)
    salt=ramp(.53,1.49,N(19)+.32*N(65)+.49*drips)
    pit=ramp(.97,1.64,stone+.29*N(11))
    grain=ramp(1.18,1.64,.94*N(153)+.3*fines)
    mortar=light((147,146,138),.93+.053*N(6)+.074*N(16)+.114*fines-.33*pit-.24*grain)
    mortar=mix(mortar,(86,80,59),.74*film)
    mortar=mix(mortar,(193,186,170),.57*salt)
    pbr("aggregate",mortar,-.89*pit-.46*grain+.13*salt+.19*fines+.16*stone,
        .79+.16*pit-.23*film+.07*stone,intensity=.62)


def peel():
    x,y,N=layers()
    grit=N(512)
    tone=N(5)+.57*N(13)+.26*N(37)
    sun=ramp(-.46,1.47,tone)
    pit=ramp(1.42,2.38,N(87)+.36*N(151)+grit*.23)
    dot=ramp(1.67,2.32,N(110)+grit*.37)
    russet=ramp(1.18,2.45,.76*N(24)+.69*N(12)+.27*grit)
    fleck=ramp(1.67,2.5,N(78)+.53*N(31))
    skin=light((216,206,184),.917+.117*sun-.076*tone+.054*grit-.43*dot+.112*fleck)
    skin=mix(skin,(104,77,50),.92*russet)
    skin=mix(skin,(118,83,55),pit*.75)
    pbr("peel",skin,.14*grit-.88*pit+.29*russet-.31*dot+.16*fleck,
        .58+.084*tone+.16*russet-.12*sun+.044*grit,intensity=.48)


def orchid():
    x,y,N=layers()
    u=x-.5
    grit=N(512)
    rib=np.cos(142*u+6*np.sin(y*4)*u+6*u*y+.37*N(11))
    veins=ramp(.61,.97,rib+.10*N(41))*(.5+.17*N(6))
    freckles=ramp(.78,1.27,N(26)+.28*N(64)-.32)*(y**1.13)
    blush=ramp(.37,1.02,y+.12*N(7)-.4*abs(u))
    dry=ramp(.42,.51,abs(u)+.021*N(8)+.019*grit)
    petals=light((239,217,197),.99+.036*grit+.024*N(9))
    petals=mix(petals,(189,100,112),.61*blush+.41*veins)
    petals=mix(petals,(112,28,55),freckles)
    petals=mix(petals,(158,116,76),.49*dry)
    pbr("orchid",petals,.55*veins+.1*grit+.11*N(42),
        .52+.086*dry+.021*grit-.13*veins,intensity=.81)


def felt():
    x,y,N=layers()
    n=512
    g=np.random.default_rng(88076)
    data=Image.new("L",(n,n))
    pencil=ImageDraw.Draw(data)
    for i in range(33000):
        u,v=g.uniform(0,n,2)
        a=g.normal(0,1.41)
        size=g.uniform(2,11)
        for ox in (-n,0,n):
            for oy in (-n,0,n):
                if 12<u+ox<n-12 and (oy or ox):continue
                if -11<u+ox<n+11 and -11<v+oy<n+11:
                    pencil.line((u+ox,v+oy,u+ox+size*np.cos(a),v+oy+size*np.sin(a)),int(g.integers(66,252)),1)
    nap=np.asarray(data)/255.
    grain=N(512)
    soil=ramp(.23,1.67,N(6)+.52*N(13)+.26*N(31)+.19*grain)
    dust=ramp(.63,1.55,grain*.68+.51*N(74))
    grit=ramp(1.45,2.43,N(118)+.55*grain+.31*N(19))
    cloth=light((206,201,176),.87+.095*grain+.23*nap+.14*dust-.54*grit)
    cloth=mix(cloth,(112,94,77),.67*soil)
    pbr("felt",cloth,.36*grain+1.28*nap-.56*grit,
        .84+.07*grain-.3*soil+.07*nap,intensity=.66)


def rice():
    x,y,N=layers()
    g=np.random.default_rng(99082)
    n=512
    h=np.zeros((n,n))
    value=np.zeros_like(h)
    # Overlapping ellipsoids in a periodic patch. The exposed tips are modelled
    # separately where they change the silhouette.
    for j in range(630):
        x0,y0=g.integers(0,n,2)
        a=g.random()*TAU
        dx,dy=np.mgrid[-25:26,-25:26]
        u=(dx*np.cos(a)+dy*np.sin(a))/g.uniform(14,23)
        v=(dx*np.sin(a)-dy*np.cos(a))/g.uniform(6.9,10.2)
        w=1-u*u-(v+.15*u*u)**2
        idx=((x0+dx)%n,(y0+dy)%n)
        lift=np.where(w>0,np.sqrt(np.maximum(w,0))+.87*j/630,0.)
        mask=lift>h[idx]
        h[idx]=np.maximum(h[idx],lift)
        value[idx]=np.where(mask,.74+.18*np.sqrt(np.maximum(w,0))+.1*g.random()-.045*u,value[idx])
    k=N(512)
    tone=np.maximum(value,.76)+.025*k+.033*N(11)
    pbr("rice",light((235,222,188),tone),h+.024*k,
        .48+.05*k+.07*N(16),intensity=1.26)


def crystals():
    x,y,N=layers()
    g=np.random.default_rng(151032)
    n=28
    px,py=x*n,y*n
    jitter=g.random((n,n,4))
    near=np.full_like(x,10)
    runner=near.copy()
    gain=np.zeros_like(x)
    slope=np.zeros_like(x)
    for u in (-1,0,1):
        for v in (-1,0,1):
            i,j=px.astype(int)+u,py.astype(int)+v
            q=jitter[i%n,j%n]
            dx,dy=px-i-q[:,:,0],py-j-q[:,:,1]
            a=q[:,:,2]*TAU
            d=np.abs(dx*np.cos(a)+dy*np.sin(a))**2.7+np.abs(dy*np.cos(a)-dx*np.sin(a))**2.7
            runner,near=np.minimum(runner,np.maximum(d,near)),np.minimum(near,d)
            gain=np.where(d<=near,q[:,:,3],gain)
            slope=np.where(d<=near,dx*np.cos(a)+dy*np.sin(a),slope)
    line=np.exp(-23*(runner-near))
    grit=N(512)
    base=light((221,216,204),.887+.15*gain-.11*line+.055*grit+.026*N(8))
    pbr("crystals",base,-.65*line+.55*slope+.42*gain+.083*grit,
        .55-.33*gain+.12*line+.071*grit,intensity=1.38)


def bark():
    x,y,N=layers()
    fines=N(512)
    curl=N((14,6))*.027+N((43,12))*.0032
    bark=N((3,43))+.69*N((7,21))+.27*N((19,63))
    warp=np.mod(np.round(512*(x+curl*.43)),512).astype(int)
    cells=bark[np.arange(512)[:,None],warp]
    furrow=ramp(.52,1.76,cells+.18*N((80,122))+.09*fines)
    knots=ramp(.33,1.52,N(5)+.53*N((6,15)))
    moss=ramp(.7,1.67,N((3,5))+.41*N(15)+.23*fines+.23*furrow)
    crack=ramp(.85,1.84,N((37,112))+.34*fines+.23*furrow)
    fibre=light((117,98,82),.95+.124*fines+.17*N(12)+.16*knots-.51*furrow-.31*crack)
    fibre=mix(fibre,(74,77,44),moss*.7)
    pbr("bark",fibre,.29*fines-.96*furrow-.55*crack+.16*moss+.32*knots,
        .83+.09*cells-.21*moss+.04*fines,intensity=1.13)


def press():
    """Three columns of uneven letterpress, with a screen-printed architectural cut."""
    x,y,N=layers()
    img=Image.new("L",(512,512))
    pen=ImageDraw.Draw(img)
    rng=np.random.default_rng(7715)
    for j in range(3):
        x0=12+j*165
        pen.line((x0-6,16,x0-6,498),147)
        for row in range(60):
            v=17+8*row
            if j==0 and 1<=row<18:continue
            if j==2 and 28<row<31:continue
            end=x0+150-(rng.integers(33,72) if row%11==10 else 0)
            i=x0+(8 if row%11==0 else 0)
            while i<end:
                n=int(rng.integers(2,9))
                strength=int(rng.integers(145,224))
                for _ in range(n):
                    width=int(rng.choice((1,2,3)))
                    h=int(rng.choice((2,3,3,4,5)))
                    pen.line((i,v+5,i,v+5-h),strength)
                    pen.line((i,v+3,i+width-1,v+3),strength)
                    pen.point((i+width-1,v+5),strength)
                    i+=width+1
                    if i>end:break
                i+=3
    for j in [13,161]:
        pen.line((j,28,j,153),224,2)
    pen.rectangle((14,27,160,153),84)
    pen.polygon([(19,79),(87,43),(155,79)],197)
    pen.rectangle((27,84,148,141),160)
    for j in range(7):
        a=33+16*j
        pen.rectangle((a,85,a+5,139),24)
    pen.rectangle((17,141,156,147),186)
    pen.line((339,252,494,252),212,3)
    marks=np.asarray(img)/255
    fines=N(512)
    stains=ramp(.76,1.91,N(4)+.32*N(17)+.21*fines)
    grey=light((194,183,156),.98+.046*fines+.055*N(14)-.16*stains)
    coat=mix(grey,(37,35,30),marks*(.96+.1*fines))
    pbr("press",coat,.24*fines+.09*N(160)-marks*.21,
        .82+.06*N(54)-.05*marks,intensity=.57)


def opal():
    """Mineral matrix and a polished seam of colour, all distances in local cut space."""
    x,y,N=layers()
    rng=np.random.default_rng(6148)
    dust=N(512)
    fault=N((9,4))*.021+.011*N(17)+.006*N(41)+.003*N(107)
    t=y-.092*np.sin(7*x-.5)-.42+fault
    seam=np.maximum(.083+.067*np.sin(x*17)+.061*N(6)-abs(t),
                    .091+.046*np.sin(x*11)-abs(t-.218+.04*np.cos(x*13)))
    seam=np.maximum(seam,.042-abs(t+.232+np.sin(x*18)*.03))
    stone=light((115,92,72),.94+.18*N(25)+.16*dust+.18*N(7)+.22*N(75))
    stone=mix(stone,(167,152,117),ramp(-.046,-.004,seam+.012*N(32))*.72)
    cells=np.zeros_like(x)
    pigment=np.zeros((512,512,3))
    for m,n,a in [(22,44,.27),(51,68,-.76),(99,143,.43)]:
        u=np.floor(n*(x*np.cos(a)+np.sin(a)*y+fault*.15)).astype(int)%n
        v=np.floor(m*(y*np.cos(a)-np.sin(a)*x+fault*.24)).astype(int)%m
        z=rng.random((m,n))[v,u]
        hue=(3.5*x+2*y+z*.55+.28*N(5)+.17*N(14))
        chips=np.dstack([.5+.5*np.cos(TAU*hue+a) for a in (0,2.1,4.2)])
        chips=light(chips**1.87*188+53,.59+.49*z)
        pigment=mix(pigment,chips,(.7 if n==44 else .39)*np.ones_like(y))
        cells+=z/3
    frost=ramp(-1.6,2.3,N(7)+.6*N(16))
    matrix=mix(pigment,(133,181,177),.72*frost)
    gleam=ramp(.45,.84,cells+.21*N(11))
    opalescence=mix(matrix,(199,213,209),gleam*.53)
    mask=ramp(-.006,.004,seam+.004*dust)
    rgb=mix(stone,opalescence,mask)
    h=(.127*dust+.19*N(51))*(1-mask)+.086*cells*mask+mask*.39
    pbr("opal",rgb,h,.71-.58*mask+.09*cells+.04*N(13),
        .085+.74*mask,intensity=.93,wrap=False)


def roast():
    """Overlapping coffee beans and their furrows, painted in height on the sack interior."""
    x,y,N=layers()
    rand=np.random.default_rng(77190)
    n=512
    z=np.zeros((n,n))
    v=np.ones_like(z)*.27
    for _ in range(690):
        i,j=rand.integers(0,n,2)
        r=rand.uniform(14,24)
        b=rand.uniform(0,TAU)
        row,col=np.mgrid[-25:26,-25:26]
        a=(row*np.cos(b)+col*np.sin(b))/r
        c=(row*np.sin(b)-col*np.cos(b))/(r*.69)
        d=np.maximum(0,1-a*a-c*c)**.65
        seam=np.exp(-112*(c+.12*np.sin(a*4+.81))**2)*d
        q=(d-.35*seam)*rand.uniform(.54,1.13)
        ids=((i+row)%n,(j+col)%n)
        mask=q>z[ids]
        v[ids]=np.where(mask,rand.uniform(.71,1.21)*(.57+.56*d-.52*seam),v[ids])
        z[ids]=np.maximum(q,z[ids])
    pigment=light((97,56,37),v+.065*N(217)+.044*N(35))
    pbr("roast",pigment,z*7+.074*N(431),.74-.22*z+.03*N(36),intensity=1.2)


def flannel():
    """Warp-faced plaid where the dark bands overlap. The pale yarn has pilled."""
    x,y,N=layers()
    p=N(6)*.0014+.0009*N(34)
    q=N(8)*.0019+.0008*N(26)
    grain=N(512)
    def yarn(c):
        v=np.abs((c*2)%1-.5)
        return .56*ramp(.32,.331,v)+.21*(1-ramp(.066,.078,v))+.43*(1-ramp(.009,.015,np.abs(v-.247)))
    a,b=yarn(x+p),yarn(y+q)
    twill=.5+.5*np.sin(TAU*(x+y)*76)
    weft=(np.sin(TAU*106*x)*twill+np.sin(TAU*106*y)*(1-twill))
    dye=light((190,154,106),.96+.069*weft+.043*N(33)+.071*grain)
    dye=mix(dye,(68,55,49),np.minimum(1,(.51+.38*twill)*a+(.89-.38*twill)*b))
    red=np.maximum(1-ramp(.01,.019,np.abs((x*2)%1-.56)),1-ramp(.01,.019,np.abs((y*2)%1-.56)))
    dye=mix(dye,(123,61,43),red*.75)
    pbr("flannel",dye,.28*weft+.23*grain-.17*(a+b),.84+.049*N(50)+.04*grain,intensity=.49)


def instant():
    """A fictitious roadside motel from a hand-drawn perspective grid, with dye fade."""
    from PIL import ImageFilter
    x,y,N=layers()
    rng=np.random.default_rng(4521)
    im=Image.new("RGB",(512,512),(138,161,167))
    ink=ImageDraw.Draw(im)
    for i in range(180):
        g=int(152+i*.27)
        ink.line((0,i,511,i),(g-29,g-10,g))
    ink.polygon([(0,253),(61,180),(152,192),(197,151),(300,192),(511,137),
                 (511,419),(0,433)],(81,83,71))
    ink.rectangle((-1,382,514,512),(102,93,82))
    ink.polygon([(-18,78),(540,215),(540,364),(-18,457)],(196,174,139))
    def bay(u,v):return (int(532-592*u),int(207-142*u+v*(173+204*u)))
    def plane(a,b,c,d,colour):
        ink.polygon([bay(a,b),bay(c,b),bay(c,d),bay(a,d)],colour)
    for a,b in [(0,.12),(.93,1.05)]:
        plane(-.1,a,1.1,b,(53,47,37))
        plane(-.1,a+.02,1.1,a+.06,(109,54,35))
    for a,c in ((.01,.19),(.19,.47),(.47,.912)):
        def block(u,v,r,s,col):plane(a+(c-a)*u,v,a+(c-a)*r,s,col)
        block(.087,.26,.381,.925,(64,51,37))
        block(.1,.28,.36,.899,(121,51,36))
        block(.207,.478,.266,.515,(197,159,107))
        block(.31,.598,.333,.623,(221,196,144))
        block(.46,.244,.951,.772,(48,48,37))
        block(.489,.266,.931,.741,(42,60,58))
        for j in range(24):
            u=.49+j*.0181
            h=int(rng.integers(57,103))
            block(u,.287,u+.0155,.67,(h-12,h+4,h))
        for u in [.601,.714,.846]:
            block(u,.257,u+.012,.768,(29,35,31))
        block(.45,.74,.96,.78,(105,78,51))
        block(.002,.163,.039,.971,(52,49,42))
        block(-.012,.87,.047,1.013,(138,75,47))
        block(.068,.167,.193,.194,(251,213,138))
    ink.polygon([(0,465),(511,381),(511,395),(0,493)],(172,147,103))
    ink.polygon([(0,35),(511,173),(511,218),(0,97)],(75,42,35))
    ink.polygon([(0,38),(511,175),(511,186),(0,55)],(144,74,48))
    ink.line((107,-2,137,55,298,88,449,67,523,25),(55,53,48),3)
    im=im.filter(ImageFilter.GaussianBlur(1.24))
    grain=N(512)
    base=np.asarray(im).astype(float)+grain[:,:,None]*5.2
    bleed=ramp(.3,1.0,np.maximum(abs(x-.45)*1.75,abs(y-.53)*1.85)+N(21)*.054)
    base=mix(base,(188,132,97),bleed*.36)
    base=mix(base,(170,174,149),.08+.06*grain)
    shine=ramp(1.37,2.16,.92*N(6)+N(31)*.21+.14*grain)
    pbr("instant",base,.036*grain+.04*N(17),.31+.074*shine+.052*N(4)+.037*grain,
        intensity=.41,wrap=False)


def nacre():
    """Growth stops and interrupted spiral colour bands, longitudinal UV follows the coil."""
    u,v,N=layers()
    powder=N(512)
    rib=v+.023*np.sin(TAU*u)+.005*N((5,3))+.00098*N(32)
    line=np.sin(TAU*42*rib)*.5+np.sin(TAU*119*rib)*.29+np.sin(TAU*9*rib)*.16
    a=u+.005*N(7)+.0019*N(21)+.00091*powder
    mask=np.zeros_like(u)
    for center,t in ((.021,.016),(.087,.012),(.162,.043),(.318,.018),(.39,.009),
                     (.54,.04),(.68,.026),(.789,.011),(.872,.031),(.937,.014)):
        mask+=1-ramp(.69*t,t,abs(a-center))
    missing=ramp(.33,1.91,N((147,11))+.53*N((24,7))+.21*N(32))
    mask=np.minimum(mask,1)*(.98-.59*missing)
    base=mix((212,178,129),(88,41,21),mask)
    fade=ramp(.01,1.5,N(7)+N(29)*.19)
    stain=mix(base,(233,221,193),.3*fade)
    colour=stain*(.924+.11*line+.033*N(24)+.021*powder)[:,:,None]
    pbr("nacre",colour,.32*line+.067*N(53)+.04*powder,.51+.073*line+.14*fade-.06*mask,
        intensity=.48)


def wallpaper():
    """Faded, overprinted sprigs on a half-drop repeat. A small misregister exposes the pulp."""
    x,y,N=layers()
    f=N(512)
    grain=.38*f+.34*N((97,17))+.23*N(41)
    stain=ramp(.19,1.42,.75*N(4)+.47*N((7,28))+.13*f)
    fibre=.65*N((46,153))+.4*N(191)
    xx=x*3+.0031*N((27,7))
    yy=y*4+.0036*N(17)
    u=xx%1-.5
    v=(yy+.5*np.floor(xx))%1-.5
    leaf=np.zeros_like(x)
    for angle in np.arange(6)*np.pi/3:
        a=u*np.cos(angle)+v*np.sin(angle)
        b=v*np.cos(angle)-u*np.sin(angle)
        distance=((a-.172)/.147)**2+((b-.032*np.sin(a*11))/.066)**2
        leaf+=ramp(.024,.3,1-distance+.091*grain)*(.75+.25*(b>0))
    dots=ramp(0,.013,.055-np.hypot(u,v))
    twig=ramp(.0,.012,.014-np.abs(u+.068*np.sin(v*TAU))) * ramp(.11,.22,np.abs(v))
    line=ramp(.0,.012,.018-np.abs(np.abs(u)+.74*np.abs(v)-.425))
    ink=np.clip(leaf+twig+.42*line,0,1)*np.clip(.89+.21*grain-.57*stain,0,1)
    colour=light((175,160,124),.89+.076*fibre+.109*grain-.2*stain)
    colour=mix(colour,(68,79,65),ink)
    colour=mix(colour,(120,69,54),dots*.86)
    pbr("wallpaper",colour,.124*fibre+.13*grain+.22*ink+.085*dots-.25*stain,
        .81+.064*f-.05*ink+.09*stain,intensity=.53)


def stripart():
    """Original four-panel pencil strip. A puddle, an empty pot and an unexpected bloom."""
    x,y,N=layers()
    img=Image.new("L",(512,512))
    pen=ImageDraw.Draw(img)
    rng=np.random.default_rng(631181)
    for i in range(4):
        top=31+114*i
        pen.rectangle((56,top,457,top+105),outline=238,width=3)
        for j in range(3):
            pen.line((60,top+81+6*j,451,top+84+5*j),99-j*19)
        for j in range(39):
            u=int(rng.integers(61,450))
            pen.line((u,top+int(rng.integers(84,97)),u+5,top+98),79)
        for u in (37,470):
            pen.line((u,top-3,u+8,top-3),97)
            pen.line((u,top-7,u,top+1),96)
        cx=216+i*17
        pen.ellipse((cx-51,top+78,cx+73,top+90),122)
        pen.polygon([(cx-42,top+51),(cx+40,top+51),(cx+26,top+85),(cx-27,top+85)],211)
        pen.polygon([(cx-37,top+54),(cx+30,top+54),(cx+17,top+80),(cx-23,top+82)],41)
        pen.rectangle((cx-44,top+49,cx+43,top+58),32,221,2)
        pen.ellipse((cx-45,top+44,cx+44,top+53),202,245,2)
        for j in range(7):
            u=cx+2+4*j
            pen.line((u,top+60,u-17,top+81),139)
        if i<2:
            for j in range(36 if i==0 else 12):
                u=int(rng.integers(90,437))
                v=int(rng.integers(5,47))
                pen.line((u,top+v,u-12,top+v+12),149,1)
        if i==0:
            pen.polygon([(cx,top+8),(cx-9,top+27),(cx+10,top+27)],210)
            pen.ellipse((cx-10,top+21,cx+10,top+36),212)
            pen.ellipse((cx-6,top+24,cx-2,top+29),16)
        if i==1:
            for j in (-1,1):
                pen.arc((cx+j*28-23,top+19,cx+j*28+23,top+74),185,353,221,3)
                pen.ellipse((cx+j*54-5,top+27,cx+j*54+6,top+33),201)
        if i>=2:
            pen.line((cx,top+50,cx+6,top+32,cx+6,top+21),232,3)
            pen.polygon([(cx+4,top+38),(cx-13,top+21),(cx-32,top+22),(cx-18,top+33)],218)
            pen.polygon([(cx+4,top+42),(cx+32,top+28),(cx+41,top+29),(cx+29,top+38)],230)
        if i==3:
            for j in range(7):
                u=cx+6+13*np.cos(TAU*j/7)
                v=top+19+9*np.sin(TAU*j/7)
                pen.ellipse((u-8,v-5,u+8,v+5),30,219,2)
            pen.ellipse((cx-1,top+14,cx+12,top+24),231)
            for j in (-1,1):
                pen.line((cx+j*71,top+34,cx+j*99,top+11),210,3)
                pen.line((cx+j*76,top+38,cx+j*117,top+32),210,2)
                pen.line((cx+j*77,top+46,cx+j*104,top+48),170,2)
    ink=np.asarray(img)/255.
    fibre=.071*N(512)+.023*N(38)
    brown=ramp(.54,1.72,N(7)+.31*N(23))*.29
    colour=mix(light((225,220,203),.966+fibre),(167,119,73),brown)
    colour=mix(colour,(32,31,33),ink)
    pbr("stripart",colour,fibre-.18*ink,.86+.05*N(512)-.14*ink,intensity=.63)


def salame():
    """Dry, cured salami. Flecks of fat, pepper seeds and blistered meat."""
    x,y,N=layers()
    fine=N(512)
    grain=.38*N(137)+.22*fine+.21*N(47)
    coarse=N(32)+.57*N(71)+.41*N(108)
    rendered=ramp(.69,1.33,N(9)+.39*grain)
    fatty=ramp(.98,1.45,coarse+.22*grain)
    skin=ramp(.96,1.78,N(15)+.44*N(37)+.33*fine)
    pepper=ramp(1.94,2.7,N(58)+.34*N(127)+.11*fine)
    colour=light((151,49,27),.89+.21*N(19)+.16*grain)
    colour=mix(colour,(221,155,100),fatty*.81)
    colour=mix(colour,(67,26,17),skin*.86)
    colour=mix(colour,(43,27,15),pepper)
    colour=mix(colour,(217,104,57),rendered*.31)
    pbr("salame",colour,.26*coarse+.42*grain-.31*fatty+.61*pepper-.39*rendered,
        .49+.12*skin+.087*grain-.19*rendered+.06*pepper,intensity=.65)


def bristle():
    """Bristle bundles broken by individual filaments, split tips and dry oil."""
    x,y,N=layers()
    bundle=N((4,37))*.52+.31*N((3,78))
    fine=N((4,440))+.56*N((6,221))
    comb=np.cos(TAU*(143*x+.26*np.sin(TAU*y+39*x)))
    marks=.66*bundle+.17*fine+.12*comb
    yellow=light((192,155,110),.93+marks*.42+.11*N((6,16)))
    root=ramp(.94,1.41,N((3,19))+.34*marks)
    base=mix(yellow,(80,57,38),root*.38)
    pbr("bristle",base,.61*bundle+.19*fine+.11*comb,.68+.064*marks-.16*root,intensity=1.04)


if __name__=="__main__":
    stock()
    skins()
    friction()
    calligraphy()
    woven()
    aggregate()
    peel()
    orchid()
    felt()
    rice()
    crystals()
    bark()
    press()
    opal()
    roast()
    flannel()
    instant()
    nacre()
    wallpaper()
    stripart()
    salame()
    bristle()
