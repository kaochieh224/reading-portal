"""Original exterior markings and textile and paper studies for round ten."""
from printmaking import *


def drums():
    p=Press('#2f2c27',256,4,177)
    for i,c in enumerate(('#9f4535','#2d587c','#477350','#c29755','#348889','#8b5639')):
        x=256*((i%3+.5)/3)
        y=64+(i//3)*128
        p.disk(x,y,42,63,c,'#635a4b',1.1)
        p.disk(x,y,32,48,None,'#e4cfa4',.9)
        p.disk(x,y,21,31,'#292b29','#9f8c68',2.6)
        p.disk(x,y,13,19,'#86827d','#514b44',1.6)
        t=i*5.73
        p.line([(x-9*cos(t),y-13*sin(t)),(x+9*cos(t),y+13*sin(t))],'#2e302d',3)
        for j in range(28):
            a=j*tau/28
            v=26 if j%4 else 23
            p.line([(x+v*sin(a),y+1.5*v*cos(a)),(x+32*sin(a),y+48*cos(a))],'#e3d4b0',1.43)
        for j in range(29):
            u,w=x+p.rng.uniform(-26,26),y+p.rng.uniform(-39,39)
            p.line([(u,w),(u+3,w-3)],'#846954',p.rng.random()*1.2)
    p.save('faceplate',5,89)


def kiszone():
    p=Press('#e4d09e',256,3,1938)
    red='#96382c'
    green='#385036'
    paper='#dec997'
    for y,c,w in ((4,red,9),(18,red,2),(83,green,2),(222,red,2),(241,red,12)):
        p.line([(0,y),(256,y)],c,w)
    p.letters(128,54,'OGORKI',34,green,.167,.88)
    p.line([(111,32),(118,23)],green,4.4)
    p.disk(128,151,85,59,green,red,3.3)
    p.disk(128,151,78,54,paper,green,1.7)
    for j in (1,2,0):
        x=128+27*j-27
        y=146+8*j
        p.curve([(x-27,y+23),(x-10,y+2),(x+21,y+6),(x+29,y-31)],green,22)
        p.curve([(x-26,y+23),(x-10,y+2),(x+21,y+6),(x+28,y-30)],'#949b44',15)
        for i in range(12):
            u=i*4.4-22
            p.disk(x+u,y-u*.81+p.rng.uniform(-4,4),1.61,2.05,p.rng.choice((green,paper)))
    p.box((45,187,211,217),red)
    p.letters(128,202,'KISZONE',18,'#efd8ae',.147,.94)
    for j in range(375):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+1.3,y+6*p.rng.random())],p.rng.choice(('#be9f6b','#ece0b7','#d9be8b')),1.37)
    p.save('kiszone',4,96)



# These tiles are synthesised from a dry surface, not photographed.
def noise(rng,n,x,y):
    a=rng.standard_normal((n,n))
    u,v=x*n,y*n
    i,j=u.astype(int)%n,v.astype(int)%n
    r,t=u-np.floor(u),v-np.floor(v)
    r,t=r*r*(3-2*r),t*t*(3-2*t)
    return ((1-t)*((1-r)*a[j,i]+r*a[j,(i+1)%n])
            +t*((1-r)*a[(j+1)%n,i]+r*a[(j+1)%n,(i+1)%n]))


def tile(name,pixels,colors=0):
    im=Image.fromarray(np.clip(pixels,0,255).astype('uint8'))
    if colors:im=im.quantize(colors=colors,dither=Image.Dither.NONE)
    im.save(TEXTURES/(name+'.png'),optimize=True)


def relief(name,h,strength):
    dy,dx=[strength*(np.roll(h,1,k)-np.roll(h,-1,k)) for k in range(2)]
    v=np.stack([dx,-dy,np.ones_like(h)],axis=-1)
    v/=np.linalg.norm(v,axis=-1,keepdims=True)
    tile(name,127.5*(v+1),192)


def voile():
    # Sparse plain weave. The selvage has denser warp and broken weft ends.
    rng=np.random.default_rng(4072)
    y,x=np.mgrid[:256,:256]/256
    wav=noise(rng,4,x,y)
    slub=noise(rng,23,x,y)
    u=64*x+.19*wav+.084*slub
    v=57*y+.23*noise(rng,6,x,y)+.068*slub
    thread=np.cos(tau*u)*.5+.5
    weft=np.cos(tau*v)*.5+.5
    crossing=np.cos(pi*u)*np.cos(pi*v)
    warp=np.maximum(thread,weft)
    grain=rng.normal(0,1,x.shape)
    hem=np.minimum(1-x,x)
    seam=(np.abs(hem-.034)<.005)*(np.cos(tau*y*25)>.08)
    edge=np.maximum(0,1-15*hem)
    soil=np.clip(.26+.13*wav+.13*slub,0,1)
    a=185+41*warp+14*crossing-67*soil+7*grain+28*seam+19*edge
    alpha=(.51+.5*warp+.11*edge-.065*soil)*255
    tile('voile',np.stack((a+12,a+9-soil*6,a+3-soil*15,alpha),axis=-1),192)
    relief('voile-n',warp+.3*crossing+.09*grain+.52*seam,.56)
    tile('voile-mr',np.stack((x*0,209+33*warp-9*wav,255+0*x),axis=-1),48)


def parasol():
    # Polar paper chart. Twenty pieces of oiled fibre meet on bamboo ribs.
    rng=np.random.default_rng(54210)
    y,x=(np.mgrid[:256,:256]+.5)/256
    s,t=(x-.5)/.467,(y-.5)/.467
    r=np.hypot(s,t)
    a=np.arctan2(t,s)
    cloud=noise(rng,6,x,y)
    decay=.47*cloud+.3*noise(rng,14,x,y)+.23*noise(rng,47,x,y)
    fleck=rng.normal(0,1,x.shape)
    v=a*20/tau
    panel=np.floor(v).astype(int)%20
    tint=rng.uniform(-.09,.07,20)[panel]
    rib_dist=(v-np.round(v))*np.maximum(r,.23)
    shade=np.exp(-(rib_dist/.038)**2)
    bind=np.exp(-((rib_dist-.047)/.019)**2)
    flood=r+.026*decay+.013*np.sin(13*a)+.014*np.cos(7*a)
    stain=.41*np.exp(-((flood-.824)/.015)**2)+.33*(flood>.829)+.29*np.maximum(0,decay)
    for u,w,q in ((.31,.78,.11),(-.57,.48,.14),(-.36,.61,.106),(-.21,-.66,.15),
            (.63,-.12,.081),(.41,-.41,.074),(-.77,.24,.07)):
        z=np.hypot(s-u,t-w)+.011*decay
        stain+=.63*np.exp(-((z-q)/.009)**2)+.21*(z<q)
    rag=np.clip((r-.953)*48,0,1)
    glaze=np.clip((.5-.41*decay)*.45+.5*np.cos(10*a+3*r)**12+.33*r,0,1)
    dull=tint-.41*shade+.18*bind-.31*stain+.093*decay+.054*fleck-.29*rag
    red=198+166*dull+31*glaze
    green=53+70*dull+39*glaze
    blue=41+64*dull+26*glaze
    fibers=Press('#7f7f7f',256,2,991)
    for j in range(3700):
        f= fibers.rng
        u,w=f.random()*256,f.random()*256
        i=f.uniform(-pi,pi)
        size=f.uniform(1.4,10)
        fibers.line([(u,w),(u+.54*size*cos(i+.24),w+.54*size*sin(i+.24)),
                (u+size*cos(i),w+size*sin(i))],f.choice(('#261514','#ededed','#c3ac98')),.58)
    grain=np.asarray(fibers.image(),dtype=float)[:,:,0]-127
    tile("oilpaper",np.stack((red,green,blue),axis=-1)+.47*grain[:,:,None],192)
    relief("oilpaper-n",.009*grain+.08*fleck+.14*decay+.58*shade-.38*bind-.11*stain,.62)
    tile("oilpaper-mr",np.stack((x*0,184+18*fleck+17*decay-57*stain+24*shade,255+x*0),axis=-1),64)


def timetable():
    # Fictitious rural stop. Compose the tiny columns as printed ink on the existing board.
    p=Press('#c8b790',256,3,27)
    ink='#303c50'
    p.box((7,7,249,249),None,ink,3)
    p.box((12,12,244,43),ink)
    p.letters(128,27,'KUMO',17,'#f1e4c0',.147,1.44)
    for i in range(5):
        x=14+i*57
        p.line([(x,52),(x,234)],ink,1)
    for i in range(7):
        y=52+i*30
        p.line([(14,y),(242,y)],ink,1.5)
        if i==6:continue
        for j in range(4):
            hour,minute=divmod(360+(i*4+j)*36,60)
            p.letters(43+57*j,y+15,f'{hour:02d}:{minute:02d}',10,ink,.16,.91,rough=.023)
    for i in range(124):
        x,y=p.rng.uniform(0,256),p.rng.uniform(0,256)
        p.line([(x,y),(x+1.75,y+5.8*p.rng.random())],'#b19a6f',.91)
    p.save("suburban",5.1,72)


def lagoon():
    rng=np.random.default_rng(51123)
    y,x=np.mgrid[:256,:256]/256
    n=15
    # River shingle. Jittered stone centres, rolled bevels and fine sand in the joints.
    a,b=noise(rng,6,x,y),noise(rng,27,x,y)
    u=x*n+.21*a+.045*b
    v=y*n+.32*noise(rng,7,x,y)+.072*noise(rng,38,x,y)
    i,j=np.floor(u).astype(int),np.floor(v).astype(int)
    o=rng.uniform(.05,.95,(n,n,2))
    tint=rng.uniform(0,1,(n,n,3))
    first=72+x*0
    second=first.copy()
    col=np.zeros((256,256,3))
    for s in range(-2,3):
        for t in range(-2,3):
            r=(j+t)%n
            c=(i+s)%n
            d=np.hypot(i+s+o[r,c,0]-u,j+t+o[r,c,1]-v)
            mask=d<first
            second=np.minimum(second,np.maximum(first,d))
            first=np.minimum(first,d)
            col[mask]=tint[r,c,:][mask]
    q=np.clip((second-first-.037)*4.6,0,1)
    height=q**.52*(.58+col[:,:,0]*.43)+.15*b+.081*rng.normal(size=x.shape)
    value=92+height*57+42*col[:,:,0]+24*a-37*first
    tan=col[:,:,1]
    tile('shingle',np.stack((value+tan*36-25,value+tan*11-1,value-tan*26+15),axis=-1),128)
    relief('shingle-n',height,1.43)
    # Two crossing wavelengths and smaller capillary ripples with a seamless normal field.
    y,x=np.mgrid[:512,:512]/512
    surf=np.zeros_like(x)
    for j,(f,g,amp) in enumerate(((1,5,1),(3,-12,.47),(-1,15,.35),
                       (2,24,.24),(6,38,.09),(9,-52,.042))):
        surf+=amp*np.sin(tau*(x*f*4+g*y*3)+2.2*noise(rng,13+j*2,x,y))
    relief("swell-n",surf,1.21)
    # Broken lamplight is confined to the lit crests, with no solid rods above the track.
    u,v=x*11000-5500,y*6800-3400
    ang=(np.roll(surf,1,0)-np.roll(surf,-1,0))
    tiny=noise(rng,127,x,y)
    focus=np.exp(-((u-1568-58*surf-51*noise(rng,16,x,y))/(264+v.clip(0)*.059))**2)
    span=np.exp(-((v-757)/1520)**4)*np.clip((v+301)/460,0,1)
    crest=np.clip((ang+.41*tiny-.12)*1.7,0,1)*np.clip(.57+.47*surf+.44*tiny,0,1)
    spark=focus*span*crest
    tile("backwash",np.stack((319*spark,236*spark,124*spark),axis=-1),64)
    y,x=np.mgrid[:256,:256]/256
    tile("swell-mr",np.stack((x*0,178+24*surf[::2,::2]+9*b,245-6*a),axis=-1),88)


def classwork():
    # Grain runs along the hinged lid. The shoe mark follows toe, instep and heel separately.
    rng=np.random.default_rng(591)
    v,u=(np.mgrid[:512,:512]+.5)/512
    x,z=(u-.5)*658,370*v-145
    broad=noise(rng,5,u,v)
    skip=noise(rng,11,u,v)
    dust=noise(rng,51,u,v)
    speck=rng.standard_normal(x.shape)
    def knot(cx,cy):
        r=np.hypot((x-cx)*.44,z-cy)
        return (z-cy)*np.exp(-r/21),np.exp(-(r/5)**2)
    q,a=knot(-195,59)
    w,b=knot(248,-88)
    rings=z*.142+.13*np.sin(x*.014)+.34*np.sin(z*.12+u*1.7)+.13*broad+q*.31+w*.27
    pores=(.5-.5*np.cos(rings*tau+.062*speck))**6
    strip=.54*np.sin(4.82*rings)+.41*np.cos(3.57*rings)
    wear=np.clip((np.maximum(np.abs(x)/323,np.abs(z-40)/182)-.82)*5,0,1)
    light=5.7*broad+4.4*dust+4*speck-18*pores+8.6*strip+wear*18-68*a-51*b
    rgb=np.stack((183+light,131+.91*light+wear*8,84+.77*light+wear*16),axis=-1)
    # A partial transfer of ground-in chalk, with worn sole edges and fine tread.
    s=x*.959-z*.283+7
    t=x*.283+z*.959+111
    instep=8*np.exp(-((t-135)/32)**2)-2.3*np.sin(t*.052)
    d=np.minimum(np.hypot((s+9+instep)/49,(t-78)/80),np.hypot((s-.072*t+7+instep)/36,(t-121)/51))
    heel=((np.abs(s-6)/37.7)**3+np.abs((t-222)/35)**3)**(1/3)
    edge=np.minimum(d,heel)+.019*dust
    chevron=np.clip((np.cos(tau*(t-.56*np.abs(s))/9.2)-.13)*1.87,0,1)
    tread=np.where((np.abs(s)>2)&(np.abs(np.abs(s)-24)>2),chevron,0)
    pressed=np.clip(.61+.24*skip+.28*dust+.24*speck+.074*broad,0,1)
    pressed*=1-.57*np.exp(-((t-120)/41)**2)*np.exp(-((s-2)/33)**2)
    scuff=pressed*(edge<1.01)*(.17+.71*tread+.42*(edge>.89))
    rub=pressed*(edge<1.059)*(edge>1.01)
    rgb+=np.stack((-42*scuff+8*rub,-36*scuff+14*rub,-24*scuff+17*rub),axis=-1)
    ink=0*x
    for j in range(51):
        cx=-242+rng.normal()*30
        cz=-66+rng.normal()*29
        r=rng.uniform(.8,4.21) if j else 16
        ink=np.maximum(ink,np.clip(r+.64*speck+1.21*dust-np.hypot(x-cx,(z-cz)*1.21),0,1))
    ink=np.maximum(ink,.75*np.exp(-((np.hypot(x-221,z-65)-26+dust*1.5)/1.83)**2)*
                   (z>46)*np.clip(.67+.4*skip,0,1))
    ink*=np.clip(.83+.16*dust+.083*speck,.39,1)
    rgb=rgb*(1-ink[:,:,None]*.81)+ink[:,:,None]*np.array([25,28,41])
    tile('inkfoot',rgb,172)
    relief('inkfoot-n',.07*dust+strip*.068-pores*.21-ink*.12+.069*speck,.61)
    gloss=177+15*dust+12*pores-31*wear+18*scuff-17*ink
    tile('inkfoot-mr',np.stack((x*0,gloss,255+0*x),axis=-1),64)


def casework():
    rng=np.random.default_rng(163)
    v,u=np.mgrid[:256,:256]/256
    phase=33*v+.23*noise(rng,4,u,v)+.26*np.sin(v*tau*3+u*tau)
    warp=phase+.1*np.sin(tau*(phase*.3333-u))
    fleck=rng.standard_normal(u.shape)
    late=(.5-.5*np.cos(tau*warp+.032*fleck))**5
    light=5*noise(rng,3,u,v)+2.78*fleck+3.52*noise(rng,26,u,v)-23*late+4*np.sin(tau*phase)
    tile('rahmen',np.stack((179+light,131+.93*light,87+.82*light),axis=-1),88)



if __name__=="__main__":
    drums()
    kiszone()
    voile()
    parasol()
    timetable()
    lagoon()
    classwork()
    casework()
