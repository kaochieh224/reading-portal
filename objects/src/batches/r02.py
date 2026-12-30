"""Second revision. The open knife through the subterranean clock."""
from metalwork import *
from batches import b01,b02,b09,b10,b12,b13,b15


def p_f1052444(p):
    p.hero=(28,67)
    p.focus((-50,16,1),131,12,64)
    horn="Resin.Horn"
    h=8.55
    # Dark horn with chased silver flourishes between the bolsters.
    outline=[(-58,-6),(-54,-10),(-21,-8),(19,-8),(49,-10),(58,-6),
             (58,6),(50,10),(15,8),(-20,8),(-56,10),(-58,7)]
    cutout(p,outline,WARM,h,6.86,.018,(5,2,1),Y,(-54,0,0),binding=COLD)
    profile=[(-43,-8),(-18,-6.88),(0,-6.8),(27,-7.5),(43,-7.4),(46,-5),
             (46,6),(42,8),(18,7),(-8,6.73),(-43,8),(-46,6),(-46,-6)]
    for s in SIGNS:
        side=h+s*5.87
        scale=cutout(p,profile,horn,side,5.36,.054,(5,2,1),Y,(-54,0,0),binding=ABS)
        mottled(scale,lambda x,y,z:.54+.31*cos(.45*x+z*.71),(.62,.49,.38))
        for x in (-106,-2):
            p.slab(WARM,(x,h+5.82*s,0),(13.4,5.4,19),3.5)
        if p.hi:
            for x in (-105,-91,-37,-2):
                p.d(COLD,(x,h+s*8.45,0),1.63,1.33,n=(12,6,3))
            for j in range(p.q(7,4,1)):
                x=-94+j*p.q(9.2,15,21)
                y=h+s*8.42
                # Mirrored chased leaves next to the narrow spine.
                for t in SIGNS:
                    p.curve("Nickel.Smoked",[(x,y,.3*t),(x+6,y,1.61*t),(x+7,y,6.9*t),(x+11,y,4.33*t)],
                            (.72,.27),n=(5,3,3),k=(7,4,2))
                if p.near:
                    for t in SIGNS:
                        p.wire(ABS,[(x+1.17,y+.025*s,t*1.64),(x+4.4,y,t*4.76),(x+5.8,y,t*4.34)],
                               [.49,.57,.21],n=5)
                    p.d(EDGE,(x+5.9,y,0),.98,.99,n=8,bevel=0)
    blade(p,0,h,0,[(0,7.6,2.1,0),(7,8.7,2.11,0),(14,7.5,2.37,0),(59,6.7,2.21,.31),
            (90,5.7,1.84,.61),(103,3.38,1.09,.46),(118,.26,.23,.064)],ALU,EDGE,.23)
    # Quillons flare in opposite directions and curl back along the blade.
    for s in SIGNS:
        p.curve(WARM,[(-5,h,s*6),(-9,h,s*18),(-1,h,s*18),(2.6,h,s*(19 if p.hi else 20.4))],
               (6.12,2.5),n=(14,8,4),k=(12,5,2))
        if p.hi:
            p.s(COLD,(3.02,h,s*19),(3.1,3.2,3.74),n=(15,8,4),m=(8,4,2),warp=.025)
            p.d(ANTHRACITE,(-23.7,h+8.46*s,0),4.23,1.77,n=(21,8,4))
            p.d(COLD,(-23.7,h+9.25*s,0),3.04,1.2,n=(17,8,4))
            p.screw((-3,h+s*8.51,0),2.8,(0,s,0),COLD)
        else:p.d(COLD,(-23,h+s*8.91,0),3.8,1.7,n=5)
    if p.hi:
        p.slab(ANTHRACITE,(-57,17.12,0),(11,1.23,3.9),1.6)
        p.slab(EDGE,(-54,17.71,0),(5,.69,3.84),1.3)
        if p.near:
            for i in range(5):
                p.slab(GRIP,(-55.53+.79*i,18.07,0),(.35,.12,2.98),.15,steps=1)
            p.wire(ANTHRACITE,[(26,10.54,2.3),(42,10.54,2.54),(62,10.36,2.91)],
                   [.073,.44,.12],n=6)
            rubs(p,(-105,17.045,1),(5,1.8),EDGE,Y,33,4)
            rubs(p,(-7,16.99,-3.2),(4,1.34),PIT,Y,11,4)


def p_ee077406(p):
    p.hero=(26,19)
    p.focus((29,47,98),136,-8,11)
    # The lower cradle joins the temples behind the ears. The two loops are padded inside.
    for cy,r,deep in [(73,96,27),(11,94,22)]:
        if cy<30:
            band=sweep(p,GRIP,(0,cy,0),[(r,-11),(r,11),(r-12,11),(r-12,-11)],
                       (-102,102),(31,16,6),Y)
            band.transform(lambda x,y,z:(x*.94,y,-z*1.13))
        else:
            p.r(COAL,(0,cy,0),r,r-13,deep,Y,n=(34,21,10)).transform(
                lambda x,y,z:(x*.94,y,z*1.13))
            if p.hi:
                p.r(GRIP,(0,cy,0),r-11,r-16,23,Y,n=(28,15,7),bevel=0).transform(
                    lambda x,y,z:(x*.94,y,z*1.13))
                for dy in ((-11,) if p.near else ()):
                    p.t(ABS,(0,cy+dy,0),95.8,1.91,Y,n=(29,18,7),m=(4,3,3)).transform(
                         lambda x,y,z:(x*.94,y,z*1.13))
    for s in SIGNS:
        p.b(COAL,(s*84,45,1),(49,78,14),6,axis=X,roll=-4,steps=(3,1,0))
        p.d(ANTHRACITE,(s*93,55,3),27.6,19,X,n=(20,11,6))
        if p.hi:
            p.d(GRIP,(s*104,55,3),23,6,X,n=(15,8,4),bevel=0)
            p.b(COLD,(s*76,75,53),(9,38,19),2.3)
            p.b(WARM,(s*63,74,79),(25,12,14),3,roll=s*13)
            p.rod(COLD,(s*65,77,76),(s*70,34,94),2.01,n=(9,5,3))
            p.b(RED,(s*72,51,86),(17,6,9),1.43,steps=(2,1,0))
            p.screw((s*65,77,86),3.42,Z,ALU)
            p.rod(WARM,(s*70,34,94),(s*52,37,106),2.31,n=(8,5,3))
        else:
            p.rod(WARM,(s*55,68,89),(s*52,35,104),4.54,n=4)
        for v in SIGNS:
            # Polished springs, curved eyelid blades and a fine adjustment collar.
            pts=[(53*s,37,106),(45*s,37+v*12,109),(30*s,37+v*11,113),(19*s,37+v*10,109)]
            p.curve(COLD,pts,1.36 if p.hi else 2.76,n=(6,4,3),k=(9,5,2))
            if p.hi:
                p.b(COLD,(28*s,37+v*10.1,110),(18,3.77,7.4),1.5,steps=(2,1,0))
                p.rod(WARM,(s*61,37+v*.16,103),(s*56,37+v*12,106),1.21,n=(8,4,3))
                p.rod(ANTHRACITE,(s*56,37+v*12,106),(s*36,37+v*10.88,111),1.08,n=(8,4,3))
        if p.hi:
            p.d(WARM,(s*53,37,105),4.77,7,Z,n=(15,7,3))
            dial(p,(s*56,37,110),3.68,8,Z,ANTHRACITE,(10,6,3),0)
            p.screw((s*53,37,114),1.97)
        # Leads fan out from the binding posts along the back of the band.
        for i in range(p.q(5,3,1)):
            a=(.36+.35*i)*s
            x,z=83*sin(a),102*cos(a)
            h=96+7*cos(1.63*i)
            mat=(ABS,"Paint.Garnet","Rubber.Soot","Cloth.Khaki",COAL,"Paint.Wine")[i]
            if p.far:h=104
            p.d(ANTHRACITE,(x,87,z),4.43,17 if p.far else 10,n=(7,5,4),bevel=0)
            if p.hi:
                p.d(mat,(x,93,z),3.81,6,n=(7,5,3),bevel=0)
                p.d(COLD,(x,89,z),5.5,2.41,n=(7,5,4),bevel=0)
            cord=p.curve(mat,[(x,94,z),(x+10*s,h+38,z+14),(s*((185 if p.far else 169)+9*cos(i)),h-4*i,-70+27*i),
                   (s*(148+8*sin(i)),45,-94+i*10),(s*(126+22*sin(i)),6,-117-8*i),
                   (s*50,5,-182-i*6),(s*32,6,(-232 if p.far else -184)-i*5)],(1.84,1.41),n=(4,4,3),k=(11,7,4))
            cord.transform(lambda x,y,z:(x,max(1.88,y),z))
        if p.hi:
            p.curve(TREAD,[(s*97,55,8),(s*171,16,141),(s*126,2,157),(s*36,6,100)],
                    3.41,k=(19,9,4),n=(6,4,3))
    if p.near:
        for j in range(8):
            a=(j-3.5)*.361
            x,z=89.8*sin(a),108.1*cos(a)
            raised(p,(x,72,z),2.73,(sin(a),0,cos(a)),WARM,n=7)



def p_81e77b75(p):
    """A short cylindrical pressure shell with riveted courses and a spun, conical nose."""
    p.hero=(33,18)
    p.focus((465,1566,924),1273,-5,19)
    body="Alloy.Pitted"
    dark="Steel.Blue"
    edge="Aluminium.Dark"
    p.l(dark,O,[(943,0),(1027,15),(1049,64),(1044,127),(994,157),(993,1934),
          (1002,1990),(962,2026),(65,2782),(27,2787)]
         if p.hi else [(1025,0),(1044,111),(996,1980),(37,2782)],Y,n=(42,24,13))
    if p.hi:
        p.r(WARM,(0,127,0),1036,985,41,n=(40,22,8),bevel=0)
        p.r(edge,(0,1940,0),1027,978,77,n=(42,22,8),bevel=0)
        for k in range(4):
            y=160+438*k
            for j in range(14):
                a=j*360/14+(k%2)*360/28
                ring=sweep(p,body,(0,y,0),[(990,-217),(1010,-217),(1010,217),(990,217)],
                    (a-12.69,a+12.69),(4,2,2),Y,crease=49)
                v=.81+.12*sin(j*19.438+k*4.31)
                ring.transform(lambda x,h,z:(x,h+218,z))
                tint(ring,(v,v*.984,v*.958))
                if p.near:
                    for t in ((-1,1) if j%2==0 else (1,)):
                        b=radians(a+11.43)
                        axis=(-sin(b),0,cos(b))
                        p.d(WARM,(-1008*sin(b),y+218+t*184,1008*cos(b)),16.4,21,
                            axis,n=5,bevel=0)
        # Folded longitudinal joints on the nose.
        for j in range(14):
            a=TAU*j/14
            p.rod(WARM,(954*sin(a),2028,954*cos(a)),(79*sin(a),2770,79*cos(a)),
                  11,n=(6,4,3))
            if p.near:
                for h,r in [(1940,1025),(72,1043)]:
                    p.d(WARM,(r*sin(a),h,r*cos(a)),22,18,(sin(a),0,cos(a)),n=6,bevel=0)
        p.l(ANTHRACITE,(0,0,0),[(137,2721),(57,2789),(26,2795)],n=(29,14,5))
        p.r(body,(0,26,0),861,762,53,n=(37,22,7),bevel=0)
        p.d(ABS,(0,2,0),735,12,n=(25,18,7),bevel=0)
    # An iron escutcheon with an inset viewport.
    p.d(dark,(0,1088,982),246,125,Z,n=(25,16,7),bevel=0)
    p.d("Glass.Smoke",(0,1088,1048),198,17,Z,n=(25,16,6),bevel=0)
    if p.hi:
        p.r(WARM,(0,1088,1049),239,192,49,Z,n=(29,15,5),bevel=0)
        if p.near:
            for j in range(12):
                a=j*TAU/12
                raised(p,(217*sin(a),1088+217*cos(a),1073),13,Z,ANTHRACITE,7)
            for j in range(4):
                p.b(GRIP,(0,776-163*j,989),(310,53,57),19,steps=2)
                p.rod(WARM,(-133,770-163*j,1023),(133,770-163*j,1023),17,n=8)

