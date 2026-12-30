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

