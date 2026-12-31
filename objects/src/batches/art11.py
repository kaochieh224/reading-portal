"""Procedurally drawn skins, grain, wear and fibre for the last retouch."""
from batches.art10 import noise, tile, relief
from printmaking import *


def scales():
    """Recessed channels and raised armoured skin, in a seamless sheet."""
    rng=np.random.default_rng(1482)
    y,x=np.mgrid[:256,:256]/256
    grains=rng.normal(size=x.shape)
    wash=noise(rng,6,x,y)
    u=x*13+.128*wash+.035*noise(rng,43,x,y)
    v=y*17+.166*noise(rng,9,x,y)+.023*noise(rng,76,x,y)
    j,i=np.floor(v).astype(int),np.floor(u).astype(int)
    centers=rng.uniform(.23,.77,(17,13,2))
    colors=rng.uniform(-1,1,(17,13))
    first=np.full_like(x,20)
    second=first.copy()
    color=x*0
    ridge=x*0
    for a in (-1,0,1):
        for b in (-1,0,1):
            k,l=(j+a)%17,(i+b)%13
            du,dv=u-(i+b+centers[k,l,0]),v-(j+a+centers[k,l,1])
            dist=(du**4+dv**4)**.25
            closer=dist<first
            second=np.minimum(second,np.maximum(first,dist))
            first=np.minimum(first,dist)
            color=np.where(closer,colors[k,l],color)
            ridge=np.where(closer,np.exp(-22*(dv-.064)**2),ridge)
    relief_mask=1-np.exp(-np.maximum(0,second-first-.006)*12)
    h=relief_mask*(.31+.074*color+.26*ridge)+.018*grains+.052*noise(rng,67,x,y)
    base=69+32*color+18*noise(rng,3,x,y)+12*wash+66*h-21*(1-relief_mask)+6*grains
    tile("scutes",np.stack([base*.97,base,base*.91],axis=-1),112)
    relief("scutes-n",h,1.45)
    tile("scutes-mr",np.stack((0*x,156-82*h+36*(1-relief_mask)+8*grains,0*x+255),axis=-1),64)


def register():
    dial=Press('#9b835b',256,3,2002)
    ink='#332923'
    dial.disk(128,128,125,125,'#d4c297',ink,3)
    dial.disk(128,128,115,115,None,'#765638',1.3)
    for j in range(121):
        t=-2.43+j*.0405
        length=26 if not j%10 else (15 if not j%5 else 7)
        p=lambda r:(128+r*sin(t),128-r*cos(t))
        dial.line([p(109),p(109-length)],ink if j<106 else '#8a301c',2.3 if not j%5 else 1.4)
        if not j%20:dial.letters(*p(69),str(j//2),14,ink,.154,.79,rot=t*180/pi)
    dial.line([(128,130),(53,85),(127,118),(146,144)],'#9b301c',3)
    dial.disk(128,128,9,9,ink,'#f0cb87',2)
    dial.box((94,158,162,181),'#46342b')
    dial.letters(128,170,'0317',14,'#eddcb2',.12,.88)
    for j in range(62):
        x=dial.rng.randint(22,235)
        y=dial.rng.randint(14,232)
        dial.line([(x,y),(x+4,y+1)],'#9d804e',.7)
    dial.save('escapement',3.6,96)

