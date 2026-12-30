"""Original small decorations, printed without external assets."""
from printmaking import *


def cat():
    """A nocturne painted with short strokes on a deep teal ground."""
    p=Press('#183c40',256,4,237)
    r=p.rng
    line=p.line
    disk=p.disk
    for _ in range(5300):
        x,y=r.uniform(-8,256),r.uniform(-8,256)
        line([(x,y),(x+r.uniform(-8,13),y+r.uniform(-1,6))],
             r.choice(['#204249','#143536','#315250','#224747','#133637']),r.uniform(.3,2.5))
    for x,y in [(19,181),(208,227),(17,237),(234,147)]:
        for j in range(4):
            p.flower(x+11*sin(j*1.9),y-13*j,7,'#98392a','#f0a557',5)
    ink='#291b23'
    milk='#e6dfc9'
    gray='#aeb5ae'
    for a in (-1,1):
        ear=[(129+26*a,78),(121+79*a,13-7*a),(126+74*a,104)]
        p.poly(ear,milk,gray,2)
        p.poly([(129+a*44,71),(122+74*a,29-7*a),(126+a*65,85)],'#ad7064')
    disk(132,253,91,76,'#899992')
    disk(127,124,84,74,'#dedacc')
    for _ in range(10800):
        a=r.random()*tau
        k=r.random()**.57
        x=128+75*k*cos(a)
        y=123+75*k*sin(a)
        t=r.uniform(.29,.54)*cos(11*a+.1)
        length=(8+19*r.random())*(.5+.8*k)
        dx=cos(a+t)*length*(.86+.45*sin(a))
        dy=(sin(a+t)+.21)*length
        col=r.choice([milk,'#f0e8d6','#ded9be','#dcd6be','#f7f5e5','#c3c5b1'])
        if k>.71 and cos(a)<.28 and r.random()<.58:col=r.choice([gray,'#cad0bf','#8e9995'])
        line([(x,y),(x+.53*dx,y+.41*dy),(x+dx,y+dy)],col,r.uniform(.37,1.8))
    p.poly([(70,145),(98,151),(122,149),(151,148),(179,135),(169,163),
            (162,187),(144,207),(112,202),(101,192),(89,164)],'#972b26',ink,2.6)
    p.poly([(83,151),(115,157),(136,156),(170,146),(152,185),
             (130,198),(111,191)],ink)
    p.curve([(107,191),(121,177),(145,178),(152,186)],'#d55349',6)
    for j in range(11):
        x=87+j*7
        y=157-.004*(x-119)**2
        p.poly([(x,y),(x+6,y-1),(x+4,y+(22 if j in (1,9) else 8))],'#f9e8c5')
    for s in (-1,1):
        x,y=130+34*s,110-5*s
        p.poly([(x-25*s,y+9),(x-13*s,y-9),(x+19*s,y-15),(x+25*s,y-20),
                (x+18*s,y+2),(x+8*s,y+14),(x-8*s,y+12)],ink)
        disk(x,y,12,10,'#ff9719','#e17522',2)
        disk(x-1,y,3.2,11,ink)
        disk(x-4,y-4,1.8,2,'#ffefc1')
        for j in range(4):
            p.curve([(122+s*21,135+4*j),(127+s*37,129+4*j),
                     (132+84*s,113+8*j),(132+113*s,118+16*j)],'#fbebcb',1)
        for j in range(21):
            t=4*j+1
            line([(126+s*(12+.23*t),87-.3*t),(128+s*(21+.24*t),79-.3*t)],gray,.64)
    p.poly([(114,132),(122,127),(133,126),(139,130),(126,140)],ink)
    p.curve([(105,140),(111,147),(122,143),(126,139),(133,145),(143,145),(153,136)],ink,2.2)
    for i in range(450):
        x,y=r.uniform(0,256),r.uniform(0,256)
        line([(x,y),(x+.41,y+3)],r.choice(['#8d8168','#bfbaa8']),.21)
    p.save('nocturne',3.7,167)


if __name__=='__main__':
    cat()

