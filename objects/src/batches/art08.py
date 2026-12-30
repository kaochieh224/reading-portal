"""Designed at print scale. No film stills, brand names, logos or external fonts."""
from printmaking import *


def address():
    p=Press('#dce054',256,3,42)
    p.box((4,6,252,250),None,'#c6cd44',8,28)
    for i in range(95):
        x,y=p.rng.uniform(1,255),p.rng.uniform(0,256)
        p.line([(x,y),(x+p.rng.uniform(3,14),y-p.rng.uniform(0,4))],
               p.rng.choice(('#b9bf48','#ebeb7e')),p.rng.uniform(1,4))
    for y,word,h,spacing in ((60,'42',31,1.45),(119,'WALLABY WAY',18.44,.851),(184,'SYDNEY NSW',18.5,.849)):
        p.letters(128,y,word,h,'#243435',.115,spacing,.171,.107,-.042)
    p.curve([(64,222),(111,202),(141,216),(185,210)],'#314342',3)
    p.save('scribble',3.2,67)



def transferware():
    p=Press('#f3f0e2',256,3,59)
    blue,light,ink,paper='#214577','#728caa','#132d52','#efefdb'
    p.box((-1,0,257,63),blue)
    for y,w,c in ((2,6,ink),(11,2,paper),(51,3,paper),(59,4,ink),(69,3,blue),(244,6,blue),(253,3,ink)):
        p.line([(0,y),(256,y)],c,w)
    for i in range(8):
        x=32*i
        p.line([(x-16,14),(x+16,49),(x+48,14)],light,1.5)
        p.line([(x-16,49),(x+16,14),(x+48,49)],paper,1.5)
        p.flower(x+16,30,7,paper,ink,4)
        p.disk(x+16,76,6,7,blue)
        p.disk(x+16,77,2,3,paper)
    def leaf(x,y,dx,dy):
        p.poly([(x,y),(x+dx*.31-dy*.22,y+dy*.31+dx*.22),(x+dx,y+dy),
                (x+dx*.51+dy*.18,y+dy*.51-dx*.18)],blue,ink,1.41)
        p.line([(x,y),(x+.77*dx,y+.77*dy)],light,2.34)
    for s in (-1,1):
        p.curve([(128,238),(128+s*58,209),(128+s*37,116),(128+s*104,119)],blue,4.8)
        p.curve([(128,196),(128+s*62,241),(128+s*108,147),(128+s*111,111)],ink,2.2)
        for i in range(6):
            h=sin(i*.73)
            leaf(128+s*(37+11*i),218-13*i,s*(26+17*h),3-43*h)
            leaf(128+s*(27+11*i),216-13*i,s*(8-31*h),-24)
        p.flower(128+s*85,118,21,blue,ink,6)
        p.flower(128+s*85,118,14,paper,light,6)
        p.flower(128+s*85,118,9,ink,paper,6)
    for j in range(3):
        x,y,r=[(132,148,42),(83,195,32),(169,201,26)][j]
        for i in range(8):
            a=i*tau/8
            xx=x+r*.69*cos(a)
            yy=y+r*.69*sin(a)
            p.disk(xx,yy,r*.39,r*.46,light,ink,2)
            p.disk(xx,yy,r*.31,r*.28,paper,blue,3)
            p.line([(xx,yy),(x,y)],blue,1.76)
        p.flower(x,y,r*.56,blue,ink,6)
        p.flower(x,y,r*.28,paper,light,6)
    p.save("blueleaf",2.3,82)



def sour():
    green,sea,ink,gold,cream,red='#22795a','#116153','#183c32','#e5b346','#fff2bc','#b63629'
    p=Press(green,256,3,867)
    for i in range(22):
        a=i*tau/22
        p.line([(126,133),(128+243*cos(a),132+216*sin(a))],sea,10)
    for y in (9,247):
        p.line([(0,y),(256,y)],red,16)
        p.line([(0,y),(256,y)],gold,3)
    for s in (-1,1):
        for i in range(6):
            a=i*pi/6
            p.line([(128+104*s,190),(128+(108+8*cos(a))*s,189-75*sin(a))],cream,2)
            p.disk(128+(108+8*cos(a))*s,189-75*sin(a),1.7,3,gold)
    p.poly([(128,18),(213,71),(195,192),(125,235),(58,198),(44,69)],red,gold,5)
    p.disk(128,76,42,48,cream,ink,3)
    for j in range(3):
        x,y=105+22*j,72+5*cos(3*j)
        p.curve([(x-3,y+24),(x+6,y+19),(x+1,y-12),(x-1,y-21)],ink,18)
        p.curve([(x-3,y+24),(x+6,y+19),(x+1,y-12),(x-1,y-21)],'#88a33d',11)
        for i in range(4):p.disk(x-2*cos(i),y-12+10*i,2,2,green)
    p.box((21,113,235,172),red,cream,3.2,9)
    p.letters(126,142,'GURKEN',27,cream,.151,1.12,.11,.019)
    p.letters(128,195,'S 68',12,cream,.171,1)
    p.save('pickles',3.75,71)



def chalkboard():
    p=Press('#253033',256,3,8671)
    ink,light,ochre='#dce1d8','#95a4a2','#d4c193'
    for i in range(600):
        x,y=p.rng.uniform(-30,267),p.rng.uniform(0,256)
        dr=p.rng.uniform(-7,11)
        p.curve([(x,y),(x+17,y+dr),(x+39,y+dr),(x+43,y+dr*.71)],
                p.rng.choice(('#273337','#414a4f','#333e42','#354043','#384143')),p.rng.uniform(.32,4))
    p.letters(88,22,'N = 6      E = 5',10,ink,.14,.93,.18,.062,-.016)
    p.letters(205,21,'T6 = 6',9.1,ochre,.15,.86,.06,.1,.05)
    p.line([(13,33),(108,31),(237,35)],light,1.32)
    # All six unlabelled trees of order six.
    trees=[
        ([(0,.16),(.17,.86),(.41,.26),(.59,.86),(.79,.27),(1,.81)],[(0,1),(1,2),(2,3),(3,4),(4,5)]),
        ([(.06,.08),(.08,.91),(.3,.52),(.74,.5),(.94,.03),(.96,.86)],[(0,2),(1,2),(2,3),(3,4),(3,5)]),
        ([(.11,.06),(.12,.9),(.37,.49),(.72,.51),(.56,.03),(.98,.92)],[(0,2),(1,2),(2,3),(2,4),(3,5)]),
        ([(.51,.54),(.13,.07),(.97,.19),(.48,1),(.06,.55),(.48,0)],[(0,i) for i in range(1,6)]),
        ([(.51,.81),(.29,.53),(.77,.49),(.48,.36),(.03,.94),(.98,.04)],[(0,1),(0,2),(0,3),(1,4),(2,5)]),
        ([(.22,.18),(.21,.87),(.33,.48),(.58,.51),(.73,.07),(1,.14)],[(0,2),(1,2),(2,3),(3,4),(4,5)])]
    for j,(pts,edges) in enumerate(trees):
        x,y=14+79*(j%3),49+88*(j//3)
        pts=[(x+64*u,y+53*v) for u,v in pts]
        for a,b in edges:
            aa,bb=pts[a],pts[b]
            p.line([aa,((aa[0]+bb[0])*.5+.64,(aa[1]+bb[1])*.5-1.24),bb],ink,1.55)
        for a,b in pts:
            p.disk(a,b,3.01,3.22,ink)
            p.disk(a+.64,b-.7,1.03,1.31,'#798686')
        p.letters(x+33,y+65,str(j+1),8,ochre,.13,.92,.1)
        p.line([(x+24,y+72),(x+40,y+71)],light,.7)
    p.line([(20,221),(8,221),(16,229),(8,239),(20,239)],ink,1.12)
    p.letters(94,230,'D = 2E = 10',10.5,ink,.132,1.05,.23,.068,-.036)
    p.letters(204,226,'E = N - 1',8.8,light,.128,.927,.18,.062,.05)
    for i in range(1057):
        x,y=p.rng.uniform(0,256),p.rng.uniform(0,256)
        p.line([(x,y),(x+1.28,y-.31)],'#424b4f',.71)
    p.save('chalktrees',3.25,67)



def memories():
    # Colour front winds around a sphere in object space. The map repeats at longitude zero.
    v,u=np.mgrid[0:256,0:256]
    u=(u/256-.5)*tau
    v=(.5-v/255)*pi
    x,y,z=np.sin(u)*np.cos(v),np.sin(v),np.cos(u)*np.cos(v)
    f=np.sin(7*x+6*y-5*z+1.6*np.sin(z*4))+np.cos(y*11+2*z+3*np.sin(5*x))
    k=np.sin(y*31+4*f+x*12+z*4)
    mist=(y-.43*x+.12*np.cos(4*z)+.11*f+.04*k+.057)
    t=np.clip(.5+1.87*mist,0.,1.)
    t=(t*t*(3-2*t))[...,None]
    warm=np.array([1.,.616,.05])
    cold=np.array([.018,.472,1.])
    core=np.array([.52,.987,.989])
    rim=(np.exp(-np.square(mist*5.1))*.69)[...,None]
    rgb=(1-t)*cold+t*warm
    rgb=(1-rim)*rgb+rim*core
    rgba=np.clip((rgb*(.975+.068*f+.013*k)[...,None]+np.clip(.093*f,0,.3)[...,None])*255,0,255)
    pic=Image.fromarray(rgba.astype(np.uint8)).quantize(colors=188,dither=Image.Dither.NONE)
    pic.save(TEXTURES/'memories.png',optimize=True)



def autographs():
    p=Press('#ef4889',256,3,6178)
    plum,ink,white='#501f53','#2e2141','#ffb6d6'
    for i in range(90):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x-16,y+2),(x,y)],p.rng.choice(('#ee6998','#d93c77')),p.rng.uniform(.3,2.2))
    for x in range(-35,321,32):
        p.line([(x+19,-1),(x-26,256)],'#cf3d79',3)
        p.line([(x+17,-1),(x-28,256)],'#f679a6',1.5)
    def signature(x,y,size,slope,c):
        pts=[(-1,.21),(-.6,-.03),(-.48,-1),(-.68,-.9),(-.95,-.71),(-.86,.65),(-.19,.28),
             (.09,.17),(.13,-.91),(-.04,-.4),(-.44,.93),(.57,-.97),(.42,-.23),
             (.27,.42),(.73,-.34),(.65,.09),(.52,.67),(.68,.13),(.98,.23)]
        p.curve([(x+u*size*1.44,y+v*size+u*slope) for u,v in pts],c,2.15)
        p.line([(x-size*1.41,y+.73*size-slope),(x+size*1.71,y+.51*size+slope)],c,1.2)
    for a in ((57,25,16,6,plum),(177,55,23,-9,ink),(91,168,21,-13,plum),(178,219,14,-4,ink),
              (226,118,17,11,ink),(119,98,19,5,ink),(45,206,14,3,ink)):
        signature(*a)
    for x,y in ((60,66),(162,143),(189,178),(222,26)):
        p.curve([(x,y+16),(x-32,y-5),(x-9,y-19),(x,y-4),
                 (x+9,y-19),(x+31,y-4),(x,y+16)],ink,2.8)
    p.letters(113,49,'17',18,plum,.114,1,.13,.07,-.24)
    p.letters(178,92,'MIA',16,ink,.13,.95,.41,.14,-.21)
    p.letters(47,130,'BEA',16,plum,.144,.92,.21,.14,.22)
    p.letters(119,212,'XO',22,white,.196,1.1,.34,.05,-.15)
    for i in range(128):
        p.line([(0,i*2),(256,i*2)],'#cf4378',.33)
        p.line([(i*2,0),(i*2,256)],'#f498aa',.28)
    p.save('autographs',4.41,94)



def airmesh():
    p=Press('#edece3',256,3,2005)
    for j in range(-1,32):
        for i in range(-2,17):
            x=8+16*i+8*(j%2)
            y=4+8*j
            p.disk(x,y,5.7,3.33,'#a8a6a0','#f6f5ee',1)
            p.disk(x,y,3.7,2.15,'#5b5c58','#868783',.85)
            p.line([(x-5,y+2),(x-2,y+3),(x+4,y+3)],'#b7b7b6',.68)
    p.save("airmesh",3.9,72)



def vacancy():
    p=Press('#b9ada5',256,4,20)
    for j in range(256):
        c=tuple(int(u+(v-u)*(j/255)**.83) for u,v in zip((88,123,159),(171,165,155)))
        p.line([(0,j),(256,j)],c,2)
    cream,shade,blue,washed='#e9e6cd','#302936','#23456e','#446281'
    p.curve([(-4,53),(62,123),(184,84),(263,10)],shade,1.48)
    p.curve([(-4,87),(61,131),(193,137),(262,47)],shade,.87)
    for j in (105,152):
        p.line([(j,123),(j-10,262)],shade,11)
        p.line([(j+3,143),(j-7,262)],washed,3)
    p.poly([(38,42),(55,21),(211,53),(222,174),(196,192),(24,181)],shade)
    p.poly([(23,178),(39,40),(207,66),(199,190)],blue,cream,2)
    p.poly([(38,38),(55,20),(210,48),(208,67)],washed,shade,2)
    p.line([(41,84),(204,105)],cream,2)
    for i,ch in enumerate('DUSK'):
        p.letters(73+i*31,67+i*4.98,ch,20,cream,.18,.89,0,.005,.14)
    for i,ch in enumerate('INN'):
        p.letters(71+i*43,133+4*i,ch,49,cream,.188,1,.013,.002,.089)
    p.poly([(37,190),(224,199),(225,231),(37,227)],shade)
    p.poly([(27,196),(213,204),(213,232),(27,229)],cream,shade,1.3)
    p.letters(121,215,'MOTOR COURT',13,'#963f3d',.15,.94,.027,.044,.03)
    p.line([(35,42),(24,179)],'#81746c',2)
    for i in range(54):
        x,y=p.rng.randrange(252),p.rng.randrange(255)
        p.line([(x,y),(x+.9,y+p.rng.random()*4)],'#cabaa6',.76)
    p.save('vacancy',5.1,109)



if __name__=="__main__":
    address()
    transferware()
    sour()
    chalkboard()
    memories()
    autographs()
    airmesh()
    vacancy()

