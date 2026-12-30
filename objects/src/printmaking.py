"""Small, original printed designs. Work in pixels and downsample the ink edges once."""
from math import sin,cos,pi,hypot,tau
from random import Random
import numpy as np
from PIL import Image,ImageDraw
from config import TEXTURES
from lettering import GLYPHS,PATHS


class Press:
    def __init__(self,ground='#e6d5a7',size=512,factor=3,seed=42):
        self.scale=factor
        self.size=(size,size) if isinstance(size,int) else size
        self.im=Image.new('RGB',tuple(s*factor for s in self.size),ground)
        self.d=ImageDraw.Draw(self.im)
        self.rng=Random(seed)

    def xy(self,pts):
        return tuple(round(q*self.scale) for q in pts)

    def pts(self,points):
        return [self.xy(p) for p in points]

    def line(self,points,fill,w=1):
        self.d.line(self.pts(points),fill=fill,width=max(1,round(w*self.scale)),joint='curve')

    def poly(self,pts,c,stroke=None,w=1):
        self.d.polygon(self.pts(pts),fill=c)
        if stroke:self.line(list(pts)+[pts[0]],stroke,w)

    def box(self,box,c,stroke=None,w=1,r=0):
        self.d.rounded_rectangle(self.xy(box),round(r*self.scale),c,stroke,max(1,round(w*self.scale)))

    def disk(self,x,y,a,b,c,stroke=None,w=1):
        self.d.ellipse(self.xy((x-a,y-b,x+a,y+b)),c,stroke,max(1,round(w*self.scale)))

    def curve(self,pts,c,w=1):
        path=[]
        for a,b,m,n in zip(pts[::3],pts[1::3],pts[2::3],pts[3::3]):
            for j in range(25):
                t=j/24
                v=1-t
                path.append(tuple(v**3*x+3*v*v*t*u+3*v*t*t*q+t**3*z for x,u,q,z in zip(a,b,m,n)))
        self.line(path,c,w)

    def letters(self,x,y,word,h,color,w=.13,spacing=.88,slant=0,rough=0,rot=0):
        """A monoline type case, with optional irregular motion of pen and baseline."""
        for j,ch in enumerate(word):
            if ch==' ':continue
            points=PATHS[GLYPHS.index(ch)]
            jx=self.rng.uniform(-rough,rough)*h
            jy=self.rng.uniform(-rough,rough)*h
            for group in points.split():
                stroke=[]
                for a,b in zip(group[::2],group[1::2]):
                    dx=((j-(len(word)-1)*.5)*spacing+(int(a)-2)*.157)*h+jx
                    dy=(int(b)-3)*h/6+jy
                    dx-=dy*slant
                    stroke.append((x+dx*cos(rot)-dy*sin(rot),y+dy*cos(rot)+dx*sin(rot)))
                self.line(stroke,color,w*h)

    def flower(self,x,y,r,c,core,leaves=6):
        for j in range(leaves):
            a=tau*j/leaves
            self.disk(x+r*.72*cos(a),y+r*.72*sin(a),r*.37,r*.37,c)
        self.disk(x,y,r*.41,r*.41,core)

    def image(self):
        return self.im.resize(self.size,Image.Resampling.LANCZOS)

    def save(self,name,grain=2.5,colors=128):
        pic=self.image()
        if grain:
            arr=np.asarray(pic,dtype=float)
            a=np.random.default_rng(38522).normal(0,grain,(arr.shape[0],arr.shape[1],1))
            pic=Image.fromarray(np.clip(arr+a,0,255).astype('uint8'))
        if colors:pic=pic.quantize(colors=colors,dither=Image.Dither.NONE)
        pic.save(TEXTURES/(name+'.png'),optimize=True)

