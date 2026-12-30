"""A weathered enamel checker strip frozen to a shaped side panel."""
from metalwork import *


def checkband(p,c,w,h,side):
    part=p.b("Enamel.Carbon",c,(w,h,24),2,0,steps=0)
    return stamp(part,"Trim.Checker",c,h,h,(0,0,side))

