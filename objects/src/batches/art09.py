"""Round nine. Author-drawn printing plates, lining and garment decoration."""
from printmaking import *


def glow():
    p=Press('#000000',256,1)
    y,x=np.mgrid[-1:1:256j,-1:1:256j]
    q=np.exp(-1.96*(x*x+(y+.02)**2))
    r=q*(1-.083*np.cos(x*15)*np.sin((x-.5*y)*13))
    warm=np.stack((292*r**.72,196*r**1.29,91*r**3.6),axis=2)
    p.im=Image.fromarray(np.clip(warm,0,255).astype('uint8'))
    p.save('insideglow',.24,128)

