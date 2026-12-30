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

