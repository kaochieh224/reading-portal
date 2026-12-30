"""Reproducible surface studies for the revised objects. No image inputs."""
import numpy as np
from PIL import Image
import textures as tx
from textures import field, ramp, mix, light, pbr, save, TEXTURES


def metals():
    tx.R=np.random.default_rng(941738)
    y,x=tx.Y,tx.X
    grain=field(342)
    cut=field((335,11))+.43*field((295,3))
    stain=field(6)*.62+field(21)*.31+field(52)*.16
    printmask=np.zeros_like(x)
    for a,b,angle in ((.11,.16,.53),(.205,.214,.45),(.85,.31,-.47),(.83,.798,-.85)):
        u=(x-a)*np.cos(angle)+(y-b)*np.sin(angle)
        v=-(x-a)*np.sin(angle)+(y-b)*np.cos(angle)
        r=(u**2+(.61*v+.016*np.sin(u*35))**2)**.5
        whorl=.53+.4*np.cos(866*r+1.3*stain)
        printmask+=ramp(.07,.026,r)*whorl*(.7+.16*grain)
    for name,mask in [('satinmill',0),('handling',printmask)]:
        grease=np.maximum(mask,0)
        rgb=light((229,230,231),.966+.014*cut+.023*grain+.026*stain-.29*grease)
        pbr(name,rgb,None,.36+.042*stain+.044*cut+.021*grain+.56*grease,.97-.25*grease)
    # Rain runoff, blue-black rolling skin, exposed orange scale, pitting.
    s=field(7)+field(12)*.58+field(46)*.44+grain*.24
    streak=field((6,92))*.15+field((27,32))*.21
    coarse=ramp(-.17,.68,s+streak)
    orange=ramp(.54,1.82,s+field(74)*.54)
    pit=ramp(.79,1.63,field(112)+grain*.34)
    col=mix((69,68,64),(102,53,34),coarse)
    col=mix(col,(148,87,50),orange)
    col=light(col,1+.071*grain+.11*stain+.13*streak-.42*pit)
    pbr("sheetiron",col,.28*coarse-.69*pit+.17*grain+.11*stain,
        .46+.34*coarse+.12*pit+.067*grain,.88-.78*coarse,intensity=.84)


def fire():
    y,x=np.mgrid[0:256,0:64]
    t=1-(y+.5)/256
    u=np.cos(x*np.pi/16)*.011+np.sin(x*np.pi/32)*.021
    v=t+u*(1-t)
    stops=[(0,37,93,205,34),(.088,40,135,255,160),(.192,121,204,255,185),
           (.263,241,231,169,168),(.43,255,220,98,188),(.68,255,166,41,151),
           (.865,255,130,31,84),(.964,243,90,20,70),(1,235,89,18,6)]
    pix=np.stack([np.interp(v,[s[0] for s in stops],[s[i] for s in stops]) for i in range(1,5)],axis=-1)
    Image.fromarray(pix.astype('uint8')).save(TEXTURES/'wick.png',compress_level=9)


def vane():
    """A warm, divided hackle with a chalky shaft and staggered barbs."""
    y,x=np.mgrid[0:256,0:256]/255
    r=np.abs(x*2-1)
    phase=(y+.106*r**1.43+.04*(x-.5)*np.cos(y*9))*319
    barb=np.cos(phase+.96*np.sin(phase*2.33-2*r))
    brown=.74+.15*barb+.18*np.sin(phase*.127)+.18*np.cos(y*18)-.26*r**3
    light=np.exp(-(r/(.031+.062*y))**2)
    g=np.maximum(0,np.cos(phase*.213+1.5*x))**9*r**2
    rgb=np.stack((.98*brown+.11,.87*brown+.19,.71*brown+.21),axis=-1)*(1-.59*g[:,:,None])
    rgb=rgb*(1-light[:,:,None])+light[:,:,None]*np.array([1.17,1.29,1.47])
    Image.fromarray(np.clip(rgb*212,0,255).astype('uint8')).save(TEXTURES/'hackle.png',compress_level=9)


if __name__=='__main__':
    metals()
    fire()
    vane()
