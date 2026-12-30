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

