"""Sculpted prop hands. Palm faces +Z, measured from the wrist crease."""
from metalwork import *


def palm(p,s=1,skin="Skin.Umber",pad="Skin.Palm",nail="Skin.Nail",crease="Skin.Umber",spread=1):
    begin=len(p.parts)
    def level(rows,med,far):
        return rows if p.near else [rows[j] for j in (med if p.mid else far)]
    sections=[(-18,0,-2,29,18.7),(-3,1,-2,30,17.5),(9,1,-.6,33,16.9),
      (23,1,0,37,16.7),(44,2,0,41,15.8),(60,0,1,41,14.8),(75,-1,1,42.4,14.5),
      (87,-1,2,42.1,13.3),(95,-1,1.7,39,11.5),(101,2,1.8,27,8),(103,6,1,18,4.1)]
    shell=section(p,skin,level(sections,(0,2,4,7,8,10),(0,4,7,9)),Y,n=(22,13,6),m=(2,1,1),power=.79)
    def palm_arch(x,y,z):
        pad=exp(-((y-37)/27)**2-((x-24)/15)**2)*7.8
        z+=max(0,min(1,(z+2)/14))*(pad+2.67*cos(y*.087)+.0042*x*x)
        y+=min(1,max(0,(y-65)/29))*(x*.11-.0031*x*x)
        return x,y,z
    shell.transform(palm_arch)
    for f in shell.faces:
        if any(shell.vertices[i][2]>-.75 for i in f.ids):f.mat=pad
    mottled(shell,lambda x,y,z:.27+.52*max(0,(y-70)/37)+.13*cos(x*.314),(.74,.62,.6))
    # Each finger has a tapered root, two knuckles, fleshy pads and a curled tip.
    for j,(x,start,dx,length0,w) in enumerate([(-31,76,-16,67,8.42),(-11,87,-7,81,9.53),
                (9,91,3,89,10.19),(29,88,12,82,10.11)]):
        def axis(v):
            return (x+dx*spread*v+1.41*sin(v*4+j*2.1),start+length0*v,
                    2.15+19*v**2*(1.11-.089*j)+2*cos(5.5*v+j*.4))
        shape=[(0,1.15),(.18,1.04),(.35,.95),(.49,1.01),(.55,.94),(.72,.9),
               (.77,.93),(.86,.88),(.929,.81),(.982,.54),(1,.23)]
        rows=[]
        for v,r in level(shape,(0,3,6,8,10),(0,6,9)):
            u,h,z=axis(v)
            rows.append((h,u,z,w*r,w*r*(.94+.093*sin(5*pi*v))))
        finger=section(p,skin,rows,n=(11,7,4),m=1,power=.91,crease=72)
        for f in finger.faces:
            if all(finger.vertices[i][2]>axis((finger.vertices[i][1]-start)/length0)[2]-.8 for i in f.ids):
                f.mat=pad
        if p.near:
            with surface_print(p,finger,0):
                for t in (.49,.76):
                    x0,y,z=axis(t)
                    p.wire(crease,[(x0+v*w*.59,y+.94*v*v,.015) for v in (-1,-.44,0,.43,1)],.41,n=4)
            x0,y,z=axis(.889)
            with p.group((x0,y,z),X,19):
                p.s(nail,(x0,y,z-w*.76),(.55*w,6.94,1.22),n=9,m=4)
    # The thumb opposes the fingers, rolling towards the centre of the palm.
    thumb=[(23,16,4),(32,35,8),(48,49,13),(54,60,17),(57,67,20),(61,76,23),(63,86,23)]
    p.curve(pad,thumb,(17.1,8.12),k=(9,5,2),n=(12,7,3))
    if p.hi:
        p.s(pad,(62,85,24),(8.75,9.42,8.04),n=(14,8,4),m=(7,4,2))
    if p.near:
        p.s(nail,(66,84,18.5),(4.58,6.3,2.48),n=10,m=4)
        with surface_print(p,shell,0):
            for pts in [[(-26,53,.067),(-13,54,.1),(0,59,.13),(14,63,.07),(29,62,.11)],
                        [(-23,77,.08),(-10,74,.03),(5,74,.17),(19,78,.11)],
                        [(23,61,.11),(11,46,.11),(8,34,.16),(9,21,.02)]]:
                p.wire(crease,pts,.37,n=4)
    for part in p.parts[begin:]:
        part.transform(lambda x,y,z:(x*s,y,z))
    return shell

