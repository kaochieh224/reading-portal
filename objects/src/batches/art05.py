"""Original confectioner's cartouche and hand-brushed cloth, facade and scales."""
from printmaking import *


def sugar():
    p=Press('#f0bdc3',256,3,1771)
    a,b,c='#9f4759','#ba5861','#f8d4ce'
    for x in (8,12):
        p.box((x,x,256-x,256-x),None,b,1.2 if x==8 else .7,9)
    p.disk(128,128,101,72,c,a,2.2)
    p.disk(128,128,96,67,None,b,1)
    for x,d in [(31,1),(225,-1)]:
        for y,f in [(33,1),(223,-1)]:
            p.flower(x,y,6,b,c)
            p.curve([(x+5*d,y),(x+70*d,y+17*f),(x+81*d,y-33*f),(x+97*d,y+8*f)],a,1.8)
            p.curve([(x,y+6*f),(x-27*d,y+78*f),(x+18*d,y+12*f),(x+54*d,y+28*f)],a,1.6)
    p.letters(128,81,'NO 36',10,a,.12,1.24)
    p.letters(128,166,'CONFISERIE',10,a,.14,1.08)
    def hand(path,w=2.4): p.curve(path,a,w)
    hand([(40,144),(58,167),(96,90),(86,102),(80,91),(48,134),(61,124),(95,106),(118,156),(147,140)],2.3)
    hand([(63,103),(51,112),(127,69),(106,109),(98,126),(80,122),(72,123)],3)
    for x in (112,176):
        hand([(x+8,131),(x+18,111),(x-6,120),(x-3,137),(x,151),(x+11,124),(x+13,121),(x+6,145),(x+14,139),(x+23,130)],2.8)
    hand([(135,129),(139,106),(145,115),(139,140),(149,139),(175,93),(158,108),(143,123),(146,140),(171,132)],3)
    for i in range(182):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+p.rng.random()*2,y+1)],'#dda899',.64)
    p.save('sugarwork',1.48,54)


def bricks():
    p=Press('#968878',256,2,2418)
    for row in range(12):
        for j in range(-1,4):
            x=(j+.5*(row%2))*64
            y=256*row/12
            red=p.rng.choice(('#8e4d39','#823f30','#9d5c46','#865042','#724136','#9b6049','#774638'))
            p.box((x+1,y+1,x+62.8,y+20.3),red,'#5e392f',.86,1.21)
            p.line([(x+3,y+2.38),(x+57,y+2.38)],'#b97859',.66)
            for _ in range(35):
                a=x+p.rng.random()*55+2
                b=y+2+p.rng.random()*17
                p.line([(a,b),(a+p.rng.random()*4,b+p.rng.random())],
                       p.rng.choice(('#522b24','#ae7557','#653a31','#91563b')),.7)
    p.save('kiln',2.6,60)


def fins():
    p=Press('#6e1b21',256,2,524)
    for j in range(-2,10):
        for i in range(-2,9):
            x=32*i+16*(j%2)
            y=256-25.6*j
            c=p.rng.choice(('#dc4322','#da4c28','#e66d2f','#e35f30','#c53720','#ce3727'))
            p.disk(x,y,16.2,17.8,c,'#742226',1.4)
            p.curve([(x-12,y+5),(x-7,y+17),(x+8,y+17),(x+13,y+6)],'#f6b167',1.44)
            p.disk(x-6,y+9,3.2,1.94,'#ffe8aa')
    p.save('fins',1.62,74)


def brush():
    p=Press('#cfbf9e',256,3,418)
    for i in range(611):
        u=p.rng.random()*256
        v=p.rng.random()*256
        p.line([(u,v),(u+3,v+4)],'#b29974',.61)
    black='#252426'
    for x in (72,178):
        for y in (31,83,135):
            a=p.rng.random()*tau
            for j in range(36):
                k=p.rng.gauss(0,3)
                path=[]
                for i in range(50-j//6):
                    v=a+tau*i/50
                    path.append((x+(36+k+2*sin(v*4))*sin(v),y+(19+k*.48+sin(v*3))*cos(v)))
                p.line(path,p.rng.choice((black,black,'#353739')),.88)
    for j in range(31):
        p.line([(126+p.rng.uniform(-4,4),166),(84+p.rng.gauss(0,4),204),(177,200+p.rng.gauss(0,2)),
                (122+p.rng.gauss(0,2),166)],black,.92)
    for path in [[(77,223),(103,223),(128,219)],[(112,211),(90,245)],[(132,227),(152,222),(166,224)],
                 [(127,232),(121,239),(129,244),(165,243)]]:
        for j in range(22):
            p.line([(a+p.rng.gauss(0,2),b+p.rng.gauss(0,1)) for a,b in path],black,1.3)
    p.save('village',2,54)


def panels():
    bricks()
    fins()
    brush()


if __name__=="__main__":
    sugar()
    panels()
