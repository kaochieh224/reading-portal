"""Hand-lettered prop graphics. All images are original, with no scanned labels."""
from printmaking import *


def island():
    p=Press('#dfdfd6',256,4,177)
    ink='#12344b'
    p.box((0,0,256,76),'#b4dcdf')
    for j in range(4):
        p.line([(0,46+j*6),(89,51+j*6),(177,36+j*6),(257,21+j*6)],'#dfecdc',1.17)
    p.disk(217,55,24,39,'#efb55e')
    p.poly([(0,93),(85,34),(94,40),(108,62),(147,51),(230,132),(257,109),(257,178),(0,178)],'#438994')
    for j,col in enumerate(('#d35743','#e89145','#f0d06b','#6bb37b','#2f85ac','#7a658c')):
        p.curve([(-6,26+j*12),(42,1+j*12),(142,65+j*12),(266,148+j*12)],col,13)
    p.letters(146,31,'HAWAII',20,ink,.162,1.15)
    p.box((13,27,77,150),'#9db5ba','#f1ebd4',3,6)
    p.disk(43,80,18,37,ink)
    p.box((35,96,51,130),ink)
    p.poly([(15,146),(17,132),(35,114),(52,114),(73,131),(75,146)],ink)
    for x,y in ((43,189),(24,209),(47,220),(228,193)):
        p.flower(x,y,8,'#df9e59','#efcc9a')
    p.box((80,126,216,175),'#f3ebd7',r=4)
    # A deliberately fictional, mixed-case prop card.
    def pen(points,w=3.9):p.line(points,ink,w)
    pen([(85,170),(85,132),(94,159),(103,132),(103,170)])
    p.curve([(122,149),(105,131),(105,182),(123,166)],ink,4)
    pen([(130,132),(130,169),(145,169)])
    p.disk(155,157,7,13,None,ink,3.9)
    pen([(166,145),(173,169),(181,145)])
    pen([(188,144),(188,170)])
    p.disk(188,134,2.5,3.3,ink)
    pen([(196,145),(196,170),(196,154),(201,145),(208,145),(212,152),(212,170)])
    p.line([(82,184),(216,184)],ink,1.3)
    p.letters(148,211,'MOVIE PROP',13,'#7f4c41',.163,1.09)
    for j in range(117):
        x,y=p.rng.random()*255,p.rng.random()*255
        p.line([(x,y),(x+p.rng.random()*8,y+p.rng.uniform(-3,3))],'#e5dfcb',.61)
    p.save('islandpass',1.72,88)



def carpet():
    p=Press('#922927',256,3,678)
    gold,cream,ink,blue,red='#c29362','#f6d7a0','#372a26','#304254','#ab3930'
    for i,col in enumerate((ink,gold,blue,red,cream,ink)):
        margin=(2,4,18,21,28,30)[i]
        p.box((margin,margin,256-margin,256-margin),None,col,2)
    for j in range(15):
        x=12+j*16.5
        for a,b in ((x,11),(x,245),(11,x),(245,x)):
            p.flower(a,b,5.4,gold if j%2 else cream,ink,5)
    for k in range(4):
        def t(x,y):
            u,v=x-128,y-128
            for _ in range(k):u,v=-v,u
            return 128+u,128+v
        p.poly([t(x,y) for x,y in ((128,36),(154,72),(130,101),(99,74))],blue,cream,1.5)
        p.poly([t(x,y) for x,y in ((39,40),(78,48),(99,72),(71,99),(48,81))],ink,gold,1.5)
        p.flower(*t(128,71),15,red,cream)
        p.flower(*t(65,65),18,gold,red,8)
        for a in (81,175):p.flower(*t(a,108),6.2,cream,blue)
        p.line([t(x,y) for x,y in ((36,92),(62,106),(62,128),(47,147),(36,132))],gold,2.5)
    for r,col in ((41,ink),(39,cream),(35,blue),(29,red)):
        p.poly([(128+r*cos(j*pi/8)*(1-.16*(j%2)),128+r*sin(j*pi/8)*(1-.16*(j%2))) for j in range(16)],col)
    p.flower(128,128,17,cream,ink,8)
    for j in range(380):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+.2,y+p.rng.uniform(1,4))],p.rng.choice((gold,ink,red)),.75)
    p.save('madder',4,94)



def tomato():
    p=Press('#dfc9a6',256,4,581)
    red,white,navy='#c92d26','#fff2d7','#173746'
    def print_can(x,y,w,h):
        p.box((x-w,y-h,x+w,y+h),white)
        p.box((x-w,y-h,x+w,y-.14*h),red)
        p.letters(x,y-.59*h,'SOUP',w*.38,white,.21,1.08)
        p.disk(x,y-.105*h,w*.557,h*.323,navy)
        p.disk(x,y-.092*h,w*.489,h*.295,white)
        p.disk(x,y-.082*h,w*.372,h*.226,red)
        p.poly([(x-w*.36,y-h*.27),(x-w*.056,y-h*.281),(x-w*.18,y-h*.418),
            (x+w*.12,y-h*.292),(x+w*.33,y-h*.304),(x+w*.03,y-h*.204),
            (x-w*.15,y-h*.151)],navy)
        p.letters(x,y+.48*h,'TOMATO',w*.269,navy,.15,1.02)
        for j in range(6):
            p.disk(x+w*(-.681+j*.27),y+h*.737,.044*w,.027*h,red)
        p.line([(x-w,y+h*.88),(x+w,y+h*.88)],red,w*.06)
    print_can(64,128,64,128)
    p.box((129,0,256,256),'#beceb0')
    p.disk(192,52,44,16,navy)
    p.disk(192,198,44,16,red)
    print_can(192,126,44,74)
    p.disk(192,53,44,12,navy)
    p.disk(192,53,41,10,'#dfcc9b')
    p.disk(192,54,35,7,None,navy,1.1)
    for i in range(515):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+p.rng.random()*3,y+.51)],p.rng.choice((navy,white)),.71)
    p.save('souppress',1.7,84)


if __name__=="__main__":
    island()
    carpet()
    tomato()

