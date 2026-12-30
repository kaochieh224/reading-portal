"""Round nine. Author-drawn printing plates, lining and garment decoration."""
from printmaking import *


def glow():
    p=Press('#000000',256,1)
    y,x=np.mgrid[-1:1:256j,-1:1:256j]
    q=np.exp(-1.96*(x*x+(y+.02)**2))
    r=q*(1-.083*np.cos(x*15)*np.sin((x-.5*y)*13))
    warm=np.stack((284*r**.76,228*r**1.08,86*r**3.31),axis=2)
    p.im=Image.fromarray(np.clip(warm,0,255).astype('uint8'))
    p.save('insideglow',.24,128)



def caution():
    p=Press('#a83225',256,3,936)
    cream='#f4e5c7'
    p.box((4,4,252,252),None,cream,6)
    p.box((14,65,242,192),cream)
    p.letters(128,38,'HANDLE WITH CARE',15,cream,.15,.855)
    p.letters(128,130,'FRAGILE',39,'#a33325',.146,.824)
    p.letters(128,218,'KEEP DRY',21,cream,.16,.89)
    for x in (29,226):
        p.poly([(x-7,217),(x,201),(x+7,217),(x+3,217),(x+3,235),(x-3,235),(x-3,217)],cream)
    for j in range(205):
        x,y=p.rng.uniform(0,257),p.rng.uniform(0,257)
        p.line([(x,y),(x+1+9*p.rng.random(),y-1)],p.rng.choice(('#dbb485','#e6d8b8','#a5301f')),p.rng.uniform(.5,1.9))
    p.save('delicate',4,89)



def readings():
    p=Press('#e8e3d3',256,3,277)
    p.letters(54,32,'TAKE 03',9,'#48494a',.11,.95)
    p.letters(208,31,'01',10,'#48494a')
    for j in range(4):
        for i in range(5):
            y=53+46*j+6.75*i
            x=25+13*(i==0)
            while x<(130 if i==4 else 208):
                w=p.rng.randrange(9,30)
                for u in range(w//2):
                    a=x+u*2
                    p.line([(a,y-1.1),(a+.21,y+p.rng.uniform(-2.44,.23)),(a+1.64,y),
                            (a+1.52,y-1.7)],p.rng.choice(('#525155','#787877','#464553')),1)
                x+=w+4
        if j%2:
            p.curve([(202,y-23),(212,y-28),(248,y-28),(230,y-24)],'#2d4967',1.43)
            p.curve([(104,y-5),(127,y-2),(137,y-5),(152,y-3)],'#973831',1.43)
        else:
            p.line([(13,y-26),(18,y-27),(18,y-2),(15,y-2)],'#39486e',1.28)
    p.save('shortscript',2,56)



def passage():
    p=Press('#c48956',256,3,874)
    ink='#483629'
    cream='#ece0bd'
    # Independent hand-drawn motifs, staggered for a repeat on leather.
    def palm(x,y):
        p.poly([(x-12,y+39),(x-7,y+38),(x+3,y+3),(x,y-3),(x-5,y+6)],'#725331')
        p.curve([(x-10,y+37),(x-4,y+16),(x-1,y+6),(x,y)],cream,1.71)
        for j in range(8):
            a=j*pi/4-.28
            u=x+32*cos(a)
            v=y+21*sin(a)+5
            p.poly([(x,y),(u*.58+x*.42-5*sin(a),v*.58+y*.42-5),
                    (u,v),(u*.61+x*.39,v*.61+y*.39+3)],('#385137','#537d5b','#2b7059')[j%3])
            p.line([(x,y),(x+15*cos(a),y+7*sin(a)-1)],'#bac38f',1)
        p.disk(x,y,3,3,'#c74e27')
    def elephant(x,y):
        blue='#859fac'
        p.disk(x,y,25,16,blue,ink,1.28)
        for d in (-19,-8,8,19):p.line([(x+d,y+8),(x+d-1,y+22)],blue,6)
        p.disk(x+22,y-3,10,11,blue,ink,1.2)
        p.curve([(x+29,y-2),(x+39,y-7),(x+24,y+28),(x+40,y+17)],blue,5)
        p.line([(x+25,y+6),(x+36,y+9)],cream,2.8)
        p.disk(x+14,y-4,6,10,'#6c726e',cream,1.1)
        p.disk(x+25,y-5,1.72,1.72,ink)
        p.line([(x-24,y-4),(x-32,y+9)],ink,1.56)
    def stripes(x,y):
        p.curve([(x-11,y+5),(x-53,y+2),(x-37,y-34),(x-18,y-15)],ink,3)
        p.disk(x,y,23,11,'#e5ba5c',ink,1.44)
        for j in range(4):
            p.line([(x+j*10-17,y+6),(x+j*12-18,y+16)],'#e5ba5c',5)
        for j in range(6):
            u=x-16+6*j
            p.poly([(u,y-9),(u+3,y-9),(u+5,y+6)],ink)
        p.disk(x+22,y-7,9,8,'#dfb349',ink,1.13)
        p.disk(x+24,y-7,1,1,ink)
        p.poly([(x+18,y-12),(x+20,y-18),(x+25,y-11)],ink)
    elephant(46,51)
    palm(128,43)
    stripes(211,53)
    palm(49,132)
    stripes(138,142)
    elephant(199,130)
    stripes(56,221)
    elephant(117,219)
    palm(210,201)
    for j in range(253):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+7*p.rng.random(),y-2)],p.rng.choice(('#cd9c6d','#bd854c','#d3a67e')),1)
    p.save('journey',3,94)


if __name__=='__main__':
    glow()
    caution()
    readings()
    passage()

