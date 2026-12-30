"""A light falloff chart, shared between the diffuse and emissive inputs of an optical unit."""
import numpy as np
from PIL import Image
from config import TEXTURES


def retina():
    y,x=np.mgrid[-127.5:128,-127.5:128]/128
    d=np.sqrt(x*x+y*y)
    a=np.arctan2(y,x)
    noise=np.random.default_rng(24912).normal(0,.9,x.shape)
    r=np.maximum(0,1.0-d**1.23)
    ring=np.exp(-((d-.72)*105)**2)+.55*np.exp(-((d-.67)*97)**2)
    shade=np.maximum(0,1-.36*d+.093*np.sin(8*a)*d)
    rgb=np.stack((r**1.24*208*shade+10+21*ring,r**4.2*51+1+3*ring,r**2.1*11+6),axis=-1)
    Image.fromarray(np.clip(rgb+noise[:,:,None],0,255).astype('uint8')).save(
        TEXTURES/'retina.png',compress_level=9)


if __name__=='__main__':
    retina()
