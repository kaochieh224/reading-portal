"""Faded original prints for the hand props. The files contain no film imagery."""
from printmaking import *


def rosette():
    p=Press('#cb5825',256,3,1063)
    red,gold,olive,ink,vanilla='#ad3324','#eda954','#385345','#562e1a','#ffdfa1'
    for y in (0,165):
        p.box((0,y,256,y+91),red,gold,2.2)
        for x in range(0,257,32):
            p.poly([(x,y+5),(x+19,y+45),(x,y+86),(x-19,y+45)],'#d2652e',ink,1)
            p.flower(x,y+45,12.5,vanilla,red,6)
        for yy in (11,78):
            p.line([(0,y+yy),(256,y+yy)],gold,3.2)
            for j in range(14):p.disk(20*j,y+yy,4,4,olive,vanilla,1)
    p.box((2,50,254,207),red,ink,2.9,9)
    p.box((6,54,250,203),gold,vanilla,3,7)
    for x in (16,240):
        for j in range(5):p.flower(x,74+j*27,8,red,olive)
    p.disk(128,128,94,66,olive,ink,3)
    p.disk(128,128,87,59,red,vanilla,3)
    for x in (65,191):
        p.flower(x,127,11,gold,olive)
    p.letters(128,100,'JOLIE',15,vanilla,.14,1.18)
    p.letters(128,129,'FLEUR',22,vanilla,.17,1.01,.12)
    p.letters(128,158,'PARIS',10,gold,.14,1.41)
    for j in range(630):
        a,b=p.rng.random()*256,p.rng.random()*256
        p.line([(a,b),(a+p.rng.random()*5,b+p.rng.random()*1.6)],p.rng.choice((ink,gold,vanilla)),.91)
    p.save('rosette',3.3,70)



def retina():
    p=Press('#263938',256,3,711)
    p.poly([(-22,149),(48,38),(164,14),(227,70),(278,174),(147,218),(35,205)],'#aeb89f')
    p.disk(135,118,99,108,'#122120')
    p.disk(135,118,93,103,'#987241')
    for j in range(829):
        a=tau*p.rng.random()
        r=p.rng.uniform(34,56)
        q=p.rng.uniform(60,93)
        p.line([(135+r*cos(a),118+1.1*r*sin(a)),(134+q*cos(a+.021*sin(j)),118+1.1*q*sin(a+.021*sin(j)))],
               p.rng.choice(('#3c3631','#d39935','#5e6440','#e5c379','#837f54')),p.rng.uniform(.6,2))
    p.disk(135,118,42,47,'#0c1b1d')
    p.disk(109,82,13,12,'#f2ecdc')
    p.disk(143,72,5,6,'#e5eee9')
    p.curve([(-16,140),(42,-21),(236,-34),(270,169)],'#1b2524',34)
    p.curve([(-16,144),(63,229),(207,230),(277,159)],'#32342e',14)
    for i in range(3,256,4):p.line([(0,i),(255,i)],'#253f36',.84)
    for x in (12,243):
        for i in range(17):
            y=24+i*13
            p.line([(x,y),(x+(-1 if x>130 else 1)*(17 if i%4==0 else 6),y)],'#bee2b3',1.5)
    p.save('retinal',1.53,74)


def plaid():
    p=Press('#dbceb1',256,2,9012)
    for i in range(2):
        for j in (0,128,256):
            for x,w,c in [(j+16,16,'#b8ab96'),(j+11,2,'#715448'),(j+22,3,'#98735f'),(j+38,2,'#856255'),
                   (j+74,3,'#8a6b65'),(j+84,2,'#856554'),(j+103,8,'#cdc0a2')]:
                if i==0:p.line([(x,0),(x,256)],c,w)
                else:
                    for a in range(-1,257,2):
                        p.line([(a,x-w*.5),(a+1,x+w*.5)],c,1.2)
    for i in range(128):
        p.line([(2*i,0),(2*i,256)],'#bcad96',.36)
    p.save('creamcheck',2.9,56)


def cloth_and_eye():
    plaid()
    retina()



def pineapple():
    p=Press('#133e36',256,3,1994)
    ink,green,gold,cream,deep='#5b3521','#87ae54','#e09e31','#ffe6ab','#103632'
    for i in range(24):
        a=tau*i/24
        p.line([(128,121),(128+221*cos(a),121+212*sin(a))],'#295642',4.7)
    for y in (7,241):
        p.line([(0,y),(256,y)],gold,5.8)
        p.line([(0,y+6),(256,y+6)],cream,2)
    for s in (-1,1):
        for j in range(5):
            x=128+s*(80+9*sin(j))
            y=51+33*j
            p.poly([(x,y-12),(x+11,y),(x,y+12),(x-11,y)],'#49855c')
            p.disk(x,y,4,5,cream)
    p.disk(128,117,68,91,'#472c21',gold,3)
    p.disk(128,117,63,85,'#e7d197')
    p.disk(128,138,44,51,gold,ink,3)
    for s in (-1,1):
        for j in range(-3,4):
            path=[]
            for x in range(-44,45):
                y=j*22+x*.84*s
                if (x/44)**2+(y/51)**2<1:path.append((128+x,138+y))
            if len(path)>1:p.line(path,'#9c5f25',2.4)
    for i in (3,-3,2,-2,1,-1,0):
        x=128+i*18
        y=35+10*abs(i)
        p.poly([(127,104),(x-10,y+27),(x,y),(x+10,y+29),(135,99)],green if i%2 else '#44874d',deep,1.92)
    p.box((42,194,214,229),deep,gold,1.56,9)
    p.letters(128,211,'PINEAPPLE',16,cream,.153,1.05)
    for i in range(318):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+p.rng.random()*3,y+1)],p.rng.choice((ink,cream)),.81)
    p.save('orchard',3.11,72)



def fortunes():
    # Three woodcut designs in a single strip. Blocks of colour sit slightly off register.
    p=Press('#f1dda4',256,4,723)
    ink,blue,sea,gold,red,milk='#382b23','#264962','#427f70','#e9a640','#b85435','#fff1b7'
    for j in range(3):
        x=42.5+85.4*j
        def patch(*q,color):p.poly([(x+a,b) for a,b in q],color,ink,1.26)
        def stroke(*q,color=ink,w=1.2):p.line([(x+a,b) for a,b in q],color,w)
        p.box((x-39,6,x+39,250),None,ink,1.58,2)
        p.box((x-35.8,37,x+35.8,218),('#9eb9a2','#d6ae58','#7aa8a4')[j],ink,1.75)
        p.letters(x,21,('III','XIII','I')[j],14,ink,.115,1)
        p.letters(x,234,('REGINA','FINIS','MAGUS')[j],10,ink,.129,1.08,.07,.017)
        for s in (-1,1):
            p.flower(x+s*31,21,4.2,red,ink,4)
            for i in range(6):
                p.line([(x+s*(16+i*3),39),(x+s*7,92)],milk,1.4)
        p.disk(x,79,24,34,gold if j!=1 else red,ink,1.62)
        patch((-35,203),(-13,181),(9,200),(35,184),(35,216),(-35,216),color=sea)
        if j==1:
            patch((-30,195),(-20,134),(-24,97),(-13,70),(4,63),(21,89),(16,133),(29,208),
                  (15,203),(10,194),(6,206),(-4,204),(-20,189),color=blue)
            for i in range(4):stroke((-14+i*4,132),(-18+i*9,187),color=sea,w=2)
            p.disk(x-1,93,14,22,milk,ink,1.8)
            p.box((x-8,102,x+7,120),milk,ink,1.7,2)
            for s in (-1,1):p.disk(x+s*6,91,3.9,6,ink)
            for i in range(-6,7,3):stroke((i,108),(i,118))
            stroke((-7,112),(6,112))
            patch((0,96),(2,102),(-3,102),color=ink)
            stroke((-23,205),(24,53),w=4.4)
            patch((29,60),(8,47),(-11,50),(-28,75),(-10,60),(9,60),(24,69),color=milk)
            for i in range(4):stroke((2+i*2,130),(i*2,141),color=milk,w=1.6)
            continue
        patch((-23,200),(-17,128),(-22,117),(-9,95),(9,94),(20,110),(15,142),(28,198),
              (6,207),(-4,199),color=sea if j==0 else red)
        patch((-13,100),(-3,111),(14,99),(6,133),(17,199),(0,194),(-12,203),(-5,139),color=blue)
        for i in range(4):stroke((-4+i*3,147),(-8+i*6,187-i),color=milk,w=1)
        p.disk(x-2,85,12,22,red if j==0 else ink,ink,1.55)
        p.disk(x+2,85,8,15,milk,ink,1.3)
        stroke((2,81),(7,81),(4,89),(8,89))
        stroke((2,94),(7,93),color=red,w=2)
        if not j:
            patch((-13,74),(-19,51),(-6,61),(1,46),(6,61),(17,51),(11,74),color=gold)
            p.disk(x,66,3.6,5,red,ink)
            stroke((-25,84),(-19,192),w=3)
            p.flower(x-25,82,8,red,gold,5)
            patch((-27,132),(-18,110),(-8,129),(-12,139),color=red)
            p.disk(x+19,135,12,25,gold,ink,2)
            p.flower(x+19,135,9,blue,milk,6)
        else:
            patch((-28,76),(-18,66),(-9,54),(2,60),(12,54),(18,64),(29,66),(25,77),(-8,69),color=blue)
            stroke((12,119),(23,133),(27,81),color=ink,w=8)
            stroke((12,119),(23,133),(27,81),color=milk,w=5)
            stroke((16,82),(32,70),w=3.6)
            patch((-30,149),(16,147),(28,158),(-29,161),color=gold)
            stroke((-20,160),(-22,209),w=5)
            p.disk(x-15,142,5,6,red,ink)
    for i in range(460):
        x,y=p.rng.uniform(0,256),p.rng.uniform(0,256)
        p.line([(x,y),(x+p.rng.uniform(.3,3),y-.7)],p.rng.choice((milk,'#97794a')),.78)
    p.save('fortunes',3.6,110)



if __name__=="__main__":
    rosette()
    cloth_and_eye()
    pineapple()
    fortunes()

