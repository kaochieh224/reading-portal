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

