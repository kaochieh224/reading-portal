"""Repeatable two-row checker trim, also used on the airborne cab."""
from printmaking import *


def checks():
    p=Press('#dccda9',256,2,67)
    for j in range(2):
        for i in range(2):
            if (j+i)%2:p.box((128*i,128*j,128*i+128,128*j+128),'#28272a')
    for i in range(1041):
        x,y=p.rng.random()*256,p.rng.random()*256
        p.line([(x,y),(x+p.rng.random()*6,y-p.rng.random()*1.37)],p.rng.choice(('#6d6557','#988a68','#b8ab85')),.66)
    p.save('checker',.52,32)


if __name__=='__main__':
    checks()

