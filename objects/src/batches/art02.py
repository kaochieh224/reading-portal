"""Weathered paint on the sled. All decoration is drawn directly in the design plane."""
from printmaking import *


def rosebud():
    p=Press('#af2724',256,4,18111)
    d=p.disk
    ink="#301e20"
    brass="#daa65a"
    outline="#321b19"
    cream="#e3cca4"
    p.line([(12,12),(244,12),(244,244),(12,244),(12,12)],'#932520',3)
    for j,ch in enumerate('ROSEBUD'):
        x=128+(j-3)*25
        y=64+.00231*(x-128)**2
        a=.0044*(x-128)
        p.letters(x-1,y-1,ch,26,brass,.218,rot=a)
        p.letters(x,y,ch,26,ink,.144,rot=a)
    p.curve([(111,198),(115,165),(147,152),(122,118)],ink,5)
    p.curve([(96,125),(124,145),(111,164),(129,192)],'#4c4a31',4)
    for j in range(5):
        x,y=118+7*sin(j*6.51),143+8*j
        side=(-1)**j
        tip=(x+side*(44+j),y-22+j*2)
        p.poly([(x,y),(x+side*18,y-20),tip,(x+side*29,y+2)],'#29382b',ink,2.1)
        p.line([(x,y),tip],brass,1.93)
    for x,y,r,c in [(125,116,26,cream),(104,117,8,'#aa6036'),(142,106,12,'#a84d34'),
                    (116,101,13,cream),(124,122,11,'#a73a28'),(129,111,10,'#d77048')]:
        d(x,y,r,r*.81,c,outline,1.86)
    p.curve([(104,105),(110,111),(130,131),(149,107)],ink,2.81)
    p.curve([(134,110),(124,121),(118,102),(128,105)],ink,2.2)
    for j in range(273):
        x=p.rng.uniform(0,256)
        y=p.rng.uniform(0,256)
        c=p.rng.choice(('#bb4533','#972420','#d87444','#812520'))
        p.line([(x,y),(x+.15,y+p.rng.uniform(1,8))],c,p.rng.uniform(.17,.87))
    p.save('petal',2.1,128)



def camellia():
    """Repeating tea blossoms, outlined in two inks on a faded jade ground."""
    p=Press('#72b4aa',256,4,13490)
    leaves=['#346456','#405c52','#2a5249','#4b7e65']
    red=['#8e1e34','#a12438','#c83441','#d34a4b','#ec7061']
    for x,y,a in [(36,39,.6),(107,174,-1.2),(192,91,2.68),(221,214,3.9)]:
        for i in range(-1,2):
            for j in range(-1,2):
                p.rng.seed(x)
                u,v=x+i*256,y+j*256
                def offset(t,s):return u+cos(a)*t-s*sin(a),v+sin(a)*t+s*cos(a)
                p.curve([offset(-24,-32),offset(34,25),offset(-14,41),offset(39,77)],'#35504a',2.6)
                for t in range(5):
                    s=(-1)**t
                    b=17+t*11
                    p.poly([offset(8,b),offset(8+12*s,b-4),offset(8+34*s,b+8),offset(8+14*s,b+12)],
                           p.rng.choice(leaves),'#294d4c',1.2)
                    p.line([offset(8,b),offset(8+28*s,b+6)],'#92ad72',1.2)
                    p.flower(*offset(-28,s*b*.47),4.54,'#f6ddad','#6b4034',5)
                for k,(size,color) in enumerate([(30,0),(24,1),(20,2),(14,3),(8,4)]):
                    for l in range(6-k//2):
                        th=l*tau/(6-k//2)+k*1.38+a
                        x1=u+.64*size*cos(th)
                        y1=v+.51*size*sin(th)
                        p.disk(x1,y1,size*.42,size*.38,red[(color+l%2)%5],'#7d2337',.57)
                        p.curve([(x1-3,y1),(x1-4,y1-3),(x1+2,y1-5),(x1+5,y1)],'#ff8e78',.9)
                for l in range(6):
                    p.disk(u+4*cos(l*3.32),v+3*sin(l*3.32),1.21,1.33,'#f6c669')
    p.save('camellia',2.9,160)


if __name__=='__main__':
    rosebud()
    camellia()
