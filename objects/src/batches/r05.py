"""The railway, the room and the journey. Measures in millimetres."""
from metalwork import *


def bar(p,mat,a,b,w,d=None):
    v=sub(b,a)
    return p.b(mat,mix(a,b,.5),(w,d or w,length(v)),0,0,axis=unit(v),steps=0)


def p_5cd66b6e(p):
    """Wood-burning American 4-4-0. Eccentric pins drive the side rods."""
    p.hero=(-32,17)
    p.focus((-2895,2115,380),3080,-45,10)
    red="Paint.Garnet"
    iron="Alloy.Boiler"
    cap="Timber.Coach"
    p.b(OXIDE,(-52,990,0),(7850,294,1310),68,steps=(1,0,0))
    p.b(iron,(2310,1660,0),(2210,1870,1290),95,steps=(1,0,0))
    p.d(iron,(-619,2000,0),720,5572,X,n=(24,14,8),bevel=44)
    p.d(CAST,(-3118,2000,0),782,1032,X,n=(20,11,7),bevel=51)
    
    p.b(iron,(-2535,613,0),(2130,513,1390),35,steps=0)
    p.b(cap,(2802,1659,0),(2220,366,2367),56,steps=(1,0,0))
    p.b(cap,(2786,2409,0),(2160,1093,2310),30,steps=(1,0,0))
    p.b(COAL,(2786,3268,0),(2166,790,2260),44,steps=(1,0,0))
    p.slab(OXIDE,(2777,3768,0),(2656,220,2682),83,steps=(1,0,0))
    p.b(red,(-3871,861,0),(310,454,2190),33,steps=(1,0,0))
    if p.far:
        p.l(CAST,(-2985,0,0),[(226,2680),(266,3230),(588,3797),(413,4090)],n=6)
        p.b(iron,(-4340,438,0),(1378,256,2140),0,0,roll=28,steps=0)
        p.d("Metal.Brass",(611,2786,0),350,544,n=6)
    else:
        chimney=[(286,2700),(325,2749),(325,2855),(253,2897),(258,3246),
                 (548,3681),(599,3698),(603,3756),(434,3986),(412,4064),
                 (447,4081),(447,4127),(381,4131),(369,4066),(208,3427),(199,3288)]
        if p.mid:chimney=[(297,2699),(231,3207),(585,3710),(434,4126),(361,4112),(220,3560)]
        p.l(CAST,(-2985,0,0),chimney,n=(16,8,6),bands={6:WARM,10:WARM,13:COAL})
        for z in (-640,640):
            bar(p,iron,(-4743,165,z),(-3852,948,z),130,142)
        for i in range(-5,6,1 if p.near else 2):
            front=(-5012+85*abs(i),146,i*219)
            bar(p,red,front,(-3928,929,i*206),73,101)
        for s in SIGNS:
            bar(p,iron,(-5011,162,0),(-4574,162,s*1158),144,207)
        for x,r,h in ((-1255,337,593),(664,413,701)):
            p.l(WARM if x<0 else CAST,(x,2641,0),[(r,0),(r+37,76),(r,154),(r,h-88),(r+36,h-65),(r*.88,h)],n=(13,7,5))
        p.d(COLD,(-3650,1993,0),559,103,X,n=(19,9,5),bevel=50)
        p.d(CAST,(-3705,1993,0),510,121,X,n=(18,10,5))
        p.d(WARM,(-3761,1993,0),161,87,X,n=(14,8,4),bevel=11)
        p.b(CAST,(-3751,2799,0),(365,594,606),64,steps=(3,0,0))
        p.d(WARM,(-3960,2817,0),238,134,X,n=(17,9,5))
        p.d("Light.Ivory",(-4034,2817,0),190,57,X,n=(13,7,5),bevel=0)
        for s in SIGNS:
            z=s*1153
            for x in (1770,2740,3790):
                p.b(cap,(x,3244,z),(116,914,142),13,steps=0)
            p.b("Timber.Wheel",(2786,2886,z),(2230,85,148),14,steps=0)
            p.b(iron,(-771,1693,s*888),(5041,90,520),16,steps=0)
            p.d(CAST,(-2184,849,s*901),314,1103,X,n=(17,9,4),bevel=49)
            if p.near:
                for x in (2208,3283):
                    p.b("Glass.Obsidian",(x,3301,s*1130),(798,643,17),36,steps=0)
                    for j in (-1,0,1):
                        bar(p,cap,(x+j*399,2919,z),(x+j*399,3679,z),55)
                p.b(cap,(3862,3170,s*569),(89,1040,92),0,0,steps=0)
                p.b("Timber.Wheel",(3864,2903,s*599),(68,103,1188),0,0,steps=0)
                p.b(OXIDE,(3870,2265,s*348),(73,1109,686),0,0,steps=0)
                p.b("Timber.Wheel",(2786,2465,s*1172),(781,419,42),38,steps=0)
                p.d(WARM,(2786,2465,1193*s),119,23,Z,n=9,bevel=0)
                p.rod(WARM,(-3030,2208,778*s),(1780,2208,778*s),36,n=7,bevel=0)
                for x in (-2984,-1103,1259):
                    p.rod(WARM,(x,2208,662*s),(x,2208,815*s),45,n=6,bevel=0)
        if p.near:
            for x in (-2422,-415,1162):
                p.d("Alloy.Pitted",(x,2000,0),747,84,X,n=17,bevel=0)
            for i in range(8):
                a=TAU*i/8
                p.d(WARM,(-3637,2000+650*sin(a),650*cos(a)),39,45,X,n=6,bevel=0)
            p.l(GILT,(-331,2750,0),[(191,-54),(201,-15),(127,34),(89,193),(23,249)],n=18)
            for s in SIGNS:
                p.rod(CAST,(-331,2600,s*169),(-331,3020,s*169),22,n=7)
            p.rod(CAST,(-331,2971,-179),(-331,2971,179),33,n=8)
    for i,x in enumerate((-3220,-1840,282,2166)):
        drive=i>1
        r=811 if drive else 436
        if p.hi:
            p.d(CAST,(x,r,0),167,1578,Z,n=(11,6,5),bevel=0)
        for s in SIGNS:
            z=756*s
            c=x,r,z
            if p.far or p.mid and not drive:
                m=7 if drive else 5
                p.d(CAST,(x,r*cos(pi/m),z),r,222,Z,n=m,bevel=0)
                continue
            k=p.q(25 if drive else 17,13,7)
            p.r(COLD,(x,r*cos(pi/k),z),r,.84*r,158,Z,n=k,bevel=0)
            p.d(red,c,r*.227,237,Z,n=(10,6,4),bevel=0)
            m=(6 if drive else 4) if p.near else 4
            for j in range(m):
                a=TAU*(j+.21)/(2*m)
                v=(cos(a)*r*.915,sin(a)*r*.915,0)
                bar(p,red,sub(c,v),add(c,v),r*.092,81)
            if p.near:
                if drive:p.d(PIT,(x,r,s*866),.117*r,75,Z,n=8,bevel=0)

            if drive:
                p.rod(CAST,(x,r,z),(x-137,r-206,z+s*202),108,n=(8,5,4),bevel=0)
                p.d(EDGE,(x-137,r-206,s*964),92,224,Z,n=(12,7,4),bevel=0)
                if i==2:
                    bar(p,COLD,(-2011,792,s*953),(2042,582,s*953),108,111)
                    p.b(WARM,(-1380,793,s*951),(640,236,165),22,edge=12,steps=0)



def p_a432ce75(p):
    from formalwear import display
    p.hero=(19,12)
    p.focus((81,497,144),251,15,18)
    display(p)
    bow="Wool.Dinner"
    if p.far:
        p.b(bow,(0,594,112),(157,44,95),steps=0)
    for s in SIGNS if p.hi else ():
        section(p,bow,[(s*4,600,137,18,15),(s*37,602,140,23,22),
                     (s*68,604,128,37,24),(s*79,605,127,34,18)],axis=X,
                      n=(16,9,5),m=(2,1,1))
    if p.hi:p.b("Silk.Lapel",(0,600,138),(38,51,74),14,5)
    if p.hi:
        for j in range(4):
            p.d(COAL,(0,356+j*54,133-7*(j==3)),6.5,11,Z,n=(13,6,4))
    x,y,z=106,474,139
    p.s("Bouquet.Shade",(x,y,127),(35,35,41),n=(14,10,6),m=(8,6,3))
    if not p.hi:return
    p.rod("Flora.Stalk",(138,411,108),(x,y,z),4,n=7)
    if p.near:
        for d in (-1,1):
            p.s("Flora.Sepal",(x+25*d,y-29,123),(20,23,11),n=12,m=6)
    for j in range(p.q(13,6,1)):
        t=1-j/p.q(16,9,3)
        a=j*2.4+1.72
        def petal(u,v):
            b=a+1.53*(u-.5)*(.93+.3*v)+.44*v
            r=t*(20+27*v**1.7)+1.6*sin(9*u+7*v+a)
            h=6+v*(38-10*t+(9 if p.near else 6)*sin(pi*u)+1.5*sin(u*10+a))-16*t*v**5
            return x+r*sin(b),y+r*cos(b),z+h
        part=facet(p.skin("Bouquet.Garnet",petal,(6,4,3),(8,5,2),.79,edge="Bouquet.Shade"))
        mottled(part,lambda xx,yy,zz:.88-(zz-z)*.018+.13*sin(a+xx*.27),(.63,.22,.22))


def p_ac07921f(p):
    p.hero=(26,20)
    p.focus((-342,508,307),635,-26,27)
    frame="Timber.Walnut"
    wool="Tweed.Malt"
    side="Tweed.Caramel"
    p.slab("Timber.Beam",(120,21,0),(1610,42,1070),22,steps=(2,0,0))
    if p.near:
        for i in range(-3,4):
            bar(p,"Timber.Ebony",(-680,41,i*143),(919,41,i*143),3,5)
    for x in (-441,237):
        for z in (-301,312):
            p.d(frame,(x,96,z),51,121,n=(14,8,4))
    p.slab(frame,(-102,186,0),(927,117,843),43,steps=(4,1,0))
    p.slab(side,(-102,268,20),(899,155,853),59,steps=(5,2,0))
    pad=section(p,wool,[(-297,-102,391,304,61),(-258,-102,399,344,88),
               (162,-102,413,349,99),(357,-102,408,340,99),(432,-102,399,285,74)],
               axis=Z,n=(26,12,5),m=(3,1,1),power=.39)
    pad.transform(lambda x,y,z:(x,y-32*exp(-((x+100)/176)**2-((z-66)/243)**2),z))
    section(p,wool,[(314,-102,-260,405,110),(564,-103,-307,445,121),
            (824,-102,-362,454,129),(904,-102,-379,447,112),(942,-103,-380,416,81)],
            n=(32,16,6),m=(3,1,1),power=.41)
    for s in SIGNS:
        x=-102+s*392
        p.b(side,(x,452,82),(176,388,681),51,49,steps=(5,2,0))
        cusp=section(p,side,[(-374,x,634,72,98),(-242,x,635,97,84),
                  (46,x,606,99,65),(324,x,611,94,65),(417,x,607,83,65),(443,x,595,62,45)],
                  axis=Z,n=(23,11,5),m=(3,1,1),power=.52)
        mottled(cusp,lambda a,b,c:(c-146)/244,(.72,.62,.47))
        if p.hi:
            p.b(frame,(x,555,57),(181,51,699),26,18,steps=3)
            p.b(frame,(x,456,406),(176,251,23),46,6,steps=3)
            p.b(side,(x,462,420),(144,218,27),41,9,steps=3)
            p.wire("Hide.Calf",[(x+76*s,327,398),(x+74*s,503,408),(x+67*s,597,431),
                       (x,652,433),(x-s*62,608,424),(x-s*65,527,417)],6,n=(7,4,3))
            if p.near:
                for i in range(8):
                    p.d(WARM,(x+s*76,342+i*25,396),7.5,11,Z,n=7,bevel=0)
                p.rod(frame,(x+s*52,611,-300),(x+s*52,891,-355),20,n=10)
                p.rod(frame,(x,214,-380),(x,891,-438),23,n=10)
                for j in range(3):
                    p.d(WARM,(x+s*75,569,300-j*200),9,51,X,n=8,bevel=0)
    if p.hi:
        for i in (-2,-1,0,1,2):
            p.d(side,(-101+i*144,723,-219-(abs(i)==2)*13),19,51,Z,n=(15,7,4))
    p.l(frame,(642,40,18),[(233,0),(244,32),(112,59),(63,133),(56,521),(230,539),
            (254,552),(254,586),(248,597)] if p.hi else [(230,0),(65,71),(55,524),(258,559),(251,596)],n=(30,14,6))
    if p.hi:
        p.l("Glass.Amber",(584,633,56),[(78,0),(96,7),(119,61),(110,69),(95,59),(73,21)],n=(24,10,6))
        p.d("Residue.Dust",(584,654,56),69,6,n=(17,8,4),bevel=0)
        if p.near:
            p.rod("Hide.Calf",(596,668,79),(731,724,40),14,n=12,bevel=2)
            p.rod("Stone.Ash",(589,665,81),(612,675,74),14,n=8)
            p.r(GILT,(642,599,18),253,232,14,n=34,bevel=0)



def p_ac21d09c(p):
    """Double folds in the tuck top. The tie runs along the right gusset."""
    p.hero=(32,26)
    p.focus((42,168,47),195,16,42)
    paper="Paper.Pastel"
    tie="Silk.Ice"
    panel=p.b(paper,(0,87,0),(195,169,187),4,1.2,steps=(5,2,0))
    stamp(panel,"Print.Sugar",(0,87,0),194,169,both=True)
    for s in SIGNS:
        stamp(panel,"Print.Sugar",(0,87,0),187,169,axis=mul(X,s))
        if p.hi:
            p.b(paper,(s*47.7,3,0),(96,3,184),3,.62,steps=2)
            if p.near:
                for t in SIGNS:
                    p.rod("Paper.Cut",(s*96.05,4,t*92.17),(s*96.05,171,t*92.17),1.2,n=6)
    p.slab(paper,(0,172,0),(199,6,191),5,1.4)
    if p.hi:
        for s in SIGNS:
            p.b(paper,(0,165,s*94),(197,17,3),2,1,steps=3)
            p.b(paper,(s*98,163,0),(2.9,21,183),1,steps=2)
            p.b("Paper.Cut",(0,166,s*95.44),(180,.72,.71),0,0,steps=0)
        for s in SIGNS:
            p.slab(paper,(0,175,s*46.7),(194,1.9,93),5.5,.4)
    for s in SIGNS:
        p.b(tie,(70,87,s*95),(17,173,3.6),1,.8,steps=(3,1,0))
        p.b(tie,(s*99,87,-53),(4,174,16),1,.8,steps=(3,1,0))
    for y in (2,176):
        p.slab(tie,(70,y,0),(17,3.75,192),1.7,.71)
        p.slab(tie,(0,y+.86,-53),(201,3.8,16),1.7,.71)
    p.b(tie,(65,188,-51),(25,24,21),9,4,roll=18)
    if p.far:
        p.b(tie,(65,196,-51),(125,22,32),roll=0)
        return
    for s in SIGNS:
        with p.group((65,0,-51),Y,28+12*s):
            def loop(u,v):
                a=.29+(TAU-.58)*v
                return 65+34*s*(1-cos(a))+u*3,189+13*sin(a)+8*(1-cos(a))+1.65*sin(2*pi*u),-51+(u-.5)*17+7*sin(a)
            facet(p.skin(tie,loop,(27,12,4),(7,4,2),.91))
    ribbon(p,[(60,185,-51),(44,198,-8),(-29,173,3),(-86,181,55)],17,1.02,tie,
           side=X,twist=.37,bow=.091,k=(28,13,3))
    ribbon(p,[(61,185,-51),(48,180,-23),(67,193,12),(42,181,43)],16,1.16,tie,
           side=X,twist=-.21,bow=.097,k=(23,12,3))
    if p.near:
        for s in SIGNS:
            for x in (62,78):
                p.wire("Satin.Marine",[(x,y,s*z) for y,z in ((2,96),(12,96.71),(128,96.7),(174,96))],.37,n=5)


def p_ec2bfcc9(p):
    """Two cambered fabric wings on staggered bays with a wooden propeller."""
    p.hero=(-38,15)
    p.focus((0,1801,2100),2942,31,14)
    wing="Canvas.Patch"
    plane="Enamel.Jet"
    brace="Canvas.Rib"
    def airfoil(y,z,w,h,d):
        levels=[(-1,45,.24,.55),(-.94,30,.85,.88),(-.82,24,1,.99),(0,0,1,1),
                (.82,24,1,.99),(.94,30,.85,.88),(1,45,.24,.55)]
        shell=section(p,wing,[(w*u,y+v,z-j*22,h*j,k*d) for u,v,j,k in levels],X,
                         n=(23,12,5),m=(3,1,1),power=.83)
        shell.transform(lambda x,y0,z0:(x,y0+h*.37*sin((z0-z)/d*2.2),z0))
        if p.near and w>2000:
            for s in SIGNS:
                for j in range(1,8):
                    x=w*.111*j*s
                    path=[(x,y+26*j/7+h*(.983*sqrt(1-v*v)+.37*sin(v*2.2)),z-22+d*v)
                          for v in (-.9,-.62,-.33,0,.37,.64,.91)]
                    p.wire(brace,path,12,n=4)
    section(p,wing,[(-3940,0,1679,73,158),(-3454,0,1642,169,270),(-1643,0,1535,382,489),
            (210,0,1511,537,591),(1379,0,1535,514,563),(1783,0,1537,466,493)],
             Z,n=(29,14,6),m=(3,1,1),power=.86)
    airfoil(1214,400,4261,91,747)
    airfoil(2882,897,4566,97,784)
    if p.hi:
        airfoil(1686,-3360,1445,58,491)
        p.s(plane,(0,2124,-3331),(93,772,533),n=(20,10,5),m=(11,6,4))
        p.l(TIN,(0,1546,0),[(542,1657),(570,1716),(564,2124),(526,2181),(436,2188),(398,2110)],
            axis=Z,n=(32,14,5),bands={1:plane,4:CAST})
        p.d(COAL,(0,1546,2152),423,121,Z,n=(25,11,5))
        p.d(COLD,(0,1546,2235),154,218,Z,n=(17,9,5))
        p.s(GRIP,(0,2055,56),(349,128,478),n=(18,11,5),m=(7,5,3))
        p.b("Hide.Calf",(0,2143,-214),(454,327,165),66,roll=-1,steps=(5,1,0))
        p.s("Glass.Shield",(0,2194,373),(326,275,153),n=(17,9,5),m=(9,5,3))
        p.rod(CAST,(0,1604,-3507),(0,184,-3882),69,n=(11,6,4))
        p.d(TREAD,(0,167*cos(pi/p.q(17,9,5)),-3890),167,157,X,n=(17,9,5))
        for s in SIGNS:
            for x in (961,3271):
                for z in (-1,1):
                    p.rod(CAST,(s*x,1188,403+z*457),(s*(x+186),2893,884+z*471),
                          42,n=(9,5,3),bevel=0)
                if p.near:
                    for z in (-1,1):
                        p.rod(TIN,(s*x,1188,411-z*455),(s*(x+189),2894,877+z*468),
                            9,n=5,bevel=0)
            p.rod(CAST,(s*394,1733,973),(s*681,2881,466),38,n=(8,5,3),bevel=0)
            for z in (-1,1):
                p.rod(WARM,(s*352,1013,728+536*z),(s*863,431,1066),49,n=(8,5,3),bevel=0)
            if p.near:
                for j in range(4):
                    p.rod(CAST,(s*457,1659,867+173*j),(s*641,1714,702+173*j),59,n=8)
                p.rod(TIN,(s*875,1264,807),(s*3450,2894,425),12,n=4,bevel=0)
                p.rod(TIN,(s*3140,1210,400),(s*1185,2865,986),12,n=4,bevel=0)
    else:
        p.b(plane,(0,1700,-3291),(2600,112,793),steps=0)
        p.b(plane,(0,2210,-3326),(199,1340,822),steps=0)
        p.d(CAST,(0,1546,1965),557,729,Z,n=7)
        p.rod(CAST,(0,1646,-3525),(0,85,-4064),87,n=4)
        for s in SIGNS:
            p.rod(CAST,(s*3231,1198,392),(s*3453,2880,861),71,n=4)
            p.rod(CAST,(s*330,1200,821),(s*868,382,1066),75,n=4)
    p.d(WARM,(0,1546,2338),186,268,Z,n=(20,10,5))
    with p.group((0,1546,0),Z,28):
        if p.far:
            p.b("Timber.Wheel",(0,1546,2325),(2648,216,142),steps=0)
        else:
            for s in SIGNS:
                section(p,"Timber.Wheel",[(a*s,1546+h*s,2306,r,t) for a,h,r,t in
                     [(102,0,78,64),(394,45,139,53),(865,10,126,45),(1217,-21,82,33),(1299,-64,42,23)]],
                        X,n=(13,6,4),m=(3,1,1))
    for s in SIGNS:
        n=p.q(27,13,7)
        c=(s*864,424*cos(pi/n),1066)
        p.d(TREAD,c,424,201,X,n=n,bevel=64)
        if p.hi:
            p.d(plane,(s*958,c[1],1066),286,54,X,n=(22,10,5))
            p.d(PIT,(s*994,c[1],1066),106,112,X,n=(12,7,4))
    if p.near:
        for j in range(9):
            a=TAU*j/9
            p.rod(PIT,(118*sin(a),1546+118*cos(a),2206),(404*sin(a),1546+404*cos(a),2193),49,n=7,bevel=0)

