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
    for s in SIGNS:stamp(panel,"Print.Sugar",(0,87,0),194,169,mul(Z,s))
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
            p.b(paper,(0,165,s*94.3),(197,17,3),2,1,steps=3)
            p.b(paper,(s*98,163,0),(2.9,21,183),1,steps=2)
            p.b("Paper.Cut",(0,166,s*95.84),(180,.72,.71),0,0,steps=0)
        for s in SIGNS:
            p.slab(paper,(0,175.33,s*46.7),(194,1.9,93),5.5,.4)
    for s in SIGNS:
        p.b(tie,(70,87,s*95.5),(17,174,4.4),1,.8,steps=(3,1,0))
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
        mottled(shell,lambda a,b,c:.18+.35*sin(.017*c+.0025*a)+.33*abs(a/w)**3,(.56,.37,.32))
        shell.transform(lambda x,y0,z0:(x,y0+h*.37*sin((z0-z)/d*2.2),z0))
        if p.near and w>2000:
            for s in SIGNS:
                for j in range(1,7):
                    x=w*.13*j*s
                    path=[(x,y+26*j/6+h*(.983*sqrt(1-v*v)+.37*sin(v*2.2)),z-22+d*v)
                          for v in (-.9,-.62,-.33,0,.37,.64,.91)]
                    p.wire(brace,path,12,n=4)
    body=section(p,wing,[(-3940,0,1679,73,158),(-3454,0,1642,169,270),(-1643,0,1535,382,489),
            (210,0,1511,537,591),(1379,0,1535,514,563),(1783,0,1537,466,493)],
             Z,n=(26,14,6),m=(3,1,1),power=.86)
    mottled(body,lambda x,y,z:.71*exp(-((y-1642)/249)**2-((z-435)/1003)**2)+.37*max(0,1-(y-953)/340),(.27,.38,.37))
    airfoil(1214,400,4261,91,747)
    airfoil(2882,897,4566,97,784)
    if p.hi:
        airfoil(1686,-3360,1445,58,491)
        p.s(plane,(0,2124,-3331),(93,772,533),n=(20,10,5),m=(11,6,4))
        p.l(TIN,(0,1546,0),[(542,1657),(570,1716),(564,2124),(526,2181),(436,2188),(398,2110)],
            axis=Z,n=(30,14,5),bands={1:plane,4:CAST})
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



def p_cc061d61(p):
    p.hero=(-23,32)
    p.focus((41,29,115),137,-17,24)
    dark="Bark.Oak"
    def at(a,j):
        t=6*a+j*TAU/3
        r=111+6.5*cos(t)+2.8*sin(3*a)+2*sin(8*a+j)
        return r*sin(a),21+8*sin(t)+2*cos(11*a)+1.5*sin(3*a),r*.93*cos(a)
    if p.far:
        p.r(dark,(0,19,0),121,99,22,n=17,bevel=0)
    else:
        for j in range(3):
            n=p.q(63,36,15)
            m=p.q(10,5,3)
            rings=[]
            for i in range(n):
                a=TAU*i/n
                rad=6.5+.92*sin(i*7+j)
                rings.append([point(at(a,j),Y,rad*sin(TAU*k/m),(sin(a),0,cos(a)),rad*cos(TAU*k/m))
                              for k in range(m)])
            b=closed_loft(p,(dark,"Bark.Sapling","Timber.Beam")[j],rings,crease=79)
            mottled(b,lambda x,y,z:.21+.31*cos(x*.31+y*.11),(.43,.28,.21))
    for i in range(3):
        a=TAU*i/3+.24
        p.s(dark,(112*sin(a),9,105*cos(a)),(8,9,7),n=(11,6,4),m=(6,3,2),foot=.19)
    for i in range(48):
        j=i%3
        if p.far and i%3:continue
        if p.mid and i%4==3:continue
        a=TAU*i/48+.024*sin(i*7)
        up=(.97,.49,-.18,.18)[i%4]
        r=.37 if up>.9 else (1 if (i%3==0 or i%5) else -.94)
        reach=31+13*(.5+.5*cos(i*3))
        start=at(a,j) if p.hi else (112*sin(a),20,108*cos(a))
        axis=unit((r*sin(a)+.34*cos(a),up,r*cos(a)-.34*sin(a)))
        end=add(start,mul(axis,reach))
        q=add(mix(start,end,.57),(-2*cos(a),1.6,1.51*sin(a)))
        mat="Thorn.Clot" if i%7==1 else "Timber.Handle" if j==1 else dark
        if p.far:
            p.l(dark,start,[(7,0),(.52,reach*(1.2 if up>.9 else 1.32))],axis=axis,n=3)
        else:
            p.wire(mat,[start,q,end],[4.7,2.5,.14],n=(7,4,3))
            if p.near:
                p.s(mat,add(start,mul(axis,3)),(5.7,5.8,5.6),n=6,m=3)
                if i%3==1:
                    p.wire("Bark.Twig",[start,q,add(q,(2.75,11,4.55))],[2.31,1.5,.31],n=5)


def p_bb1cb7ed(p):
    p.hero=(-153,12)
    p.focus((55,1123,-192),795,166,17)
    green="Rain.Bottle"
    edge="Rain.Hem"
    p.d("Timber.Ebony",(0,22,0),244,44,n=(36,16,6))
    p.d(CAST,(0,649,0),37,1239,n=(14,7,4))
    with p.group(axis=Y,angle=180):
        coat=garment(p,green,[(174,-14,0,623,257),(260,-8,-3,608,254),
                       (518,0,13,530,249),(824,11,7,451,223),(1113,3,0,338,211),
                       (1226,3,4,283,186),(1323,1,8,144,151)],
                     n=(55,25,12),steps=(4,2,1),phase=.54,fold=.047)
        def drape(x,y,z):
            t=min(1,max(0,(740-y)/504))
            return x,y+t*(63*(x/630)**2+25*cos(.014*x)+32*sin(.019*x+z*.012)),z+t*10*sin(.028*x+y*.004)
        facet(coat.transform(drape))
        if p.far:coat.transform(lambda x,y,z:(x,y,z*1.078))
        if p.hi:
            rim=coat.vertices[:p.q(55,25,12)]
            p.wire(edge,rim,7,n=(6,4,3),closed=True)
            with surface_print(p,coat,0):
                first=len(p.parts)
                imprint(p,(0,1096,1),"SECURITY",77,"Pigment.Signal",Z,0,.148,.86)
                for q in p.parts[first:]:q.transform(lambda x,y,z:(x,y,1+2.67*z))
            if p.near:
                for s in SIGNS:
                    with surface_print(p,coat,0):
                        p.wire(edge,[(s*(176+285*(1-t)),303+927*t,0) for t in [j/25 for j in range(26)]],4,n=5)
    hood=[(47,-184),(124,-128),(168,-53),(184,51),(169,155),(151,216),(144,225),(126,216),(132,91),(103,43)]
    if p.far:hood=[(105,-189),(178,-46),(164,217),(127,217),(103,76)]
    part=p.l(green,(0,1413,0),hood,Z,n=(34,16,7),bands={6:edge,7:edge,8:"Cloth.Coal"})
    part.transform(lambda x,y,z:(x+.042*(y-1400),1413+(y-1413)*1.34+10*sin(x*.034+z*.015),z+(y-1413)*.17))
    if p.hi:
        p.d("Cloth.Coal",(0,1412,58),122,51,Z,n=(20,10,5))
        if p.near:
            with surface_print(p,coat,0):
                for i in range(6):
                    p.d(WARM,(-18,482+i*109,2),10.5,9,Z,n=13)
        p.wire(edge,[(9,1285,147),(1,1146,196),(-4,851,239),(5,569,264),(0,218,216)],11,n=(7,5,3))
        for s in SIGNS:
            p.wire("Cloth.Khaki",[(s*73,1233,152),(s*78,1200,193),(s*83,1119,217),(s*88,1022-29*s,242)],6.1,n=(7,4,3))
            if p.near:
                p.d(ABS,(s*87,1026-29*s,242),11,31,n=10)



def p_564e62bf(p):
    """A seaside carpenter's cottage lifted by a cluster of individually tied balloons."""
    p.hero=(-28,7)
    p.focus((0,2800,1400),6514,-23,11)
    trim="Paint.Dove"
    roof="Shingle.Rain"
    aqua="Siding.Lagoon"
    yellow="Siding.Mango"
    p.b("Timber.Beam",(0,190,0),(6085,380,4720),32,steps=(1,0,0))
    p.b(aqua,(0,1980,-280),(5780,3311,3720),16,steps=0)
    p.cut(yellow,[(-2855,3591),(0,5371),(2855,3591)],3680,-274)
    for s in SIGNS:
        p.b(roof,(s*1503,4471,-271),(3771,232,4450),31,23,roll=-s*31.92,steps=(1,0,0))
    p.b("Timber.Coach",(114,4877,1),(621,2174,689),25,steps=(2,0,0))
    p.b(CAST,(514,-326,-892),(228,793,237),21,steps=(1,0,0))
    if p.hi:
        p.slab(roof,(-1354,2883,1991),(2807,169,1257),41,steps=(1,0,0))
        p.b("Paint.Claret",(-1353,1478,1621),(1048,2208,178),31,steps=1)
        p.b(ABS,(-1384,1911,1717),(693,853,53),15,steps=0)
        p.b(yellow,(1425,1798,1793),(1817,2894,877),39,steps=1)
        p.slab(roof,(1425,3236,1830),(2050,217,1179),28,steps=1)
        p.b("Paint.Ivory",(114,5854,1),(771,239,770),21,steps=1)
        for x in (-2536,-191):
            p.b(trim,(x,1549,2240),(142,2690,183),13,steps=1)
        for x,y,z,w,h in [(1413,1876,2256,1260,1630),(0,4152,1593,836,723)]:
            p.b(trim,(x,y,z),(w,h,138),25,steps=1)
            p.b("Light.Amber",(x,y,z+61),(w-181,h-182,76),steps=0)
            for u,v in ((65,h),(w,70)):
                p.b(trim,(x,y,z+89),(u,v,61),steps=0)
        for s in SIGNS:
            for t in SIGNS:
                p.b(trim,(s*2896,1981,t*891-262),(188,1602,1070),steps=0)
                p.b("Glass.Scout",(s*2989,2002,t*891-262),(66,1382,892),steps=0)
            p.wire(CAST,[(s*1690,36,891),(s*1732,-346,886),(s*1590,-536,814),(s*1690,-612,544)],87,n=(8,4,3))
            if p.near:
                p.b(trim,(s*1518,4486,1946),(3786,125,132),steps=0,roll=-s*31.92)
                p.b(trim,(s*1180,1938,-2142),(1200,1520,132),steps=0)
                p.b("Glass.Scout",(s*1180,1978,-2221),(1004,1336,118),steps=0)
                for i in range(8):
                    p.b("Paint.Petrol",(s*2889,530+361*i,-270),(31,26,3654),steps=0)
        if p.near:
            p.b("Timber.Beam",(0,234,-1527),(5913,406,192),steps=0)
            for i in range(7):
                p.b(trim,(1427,515+114*i,2241),(1755,24,34),steps=0)
            p.d(WARM,(-951,1240,1725),77,159,Z,n=10,bevel=0)
    count=p.q(108,32,7)
    palette=("Coral","Blue","Lemon","Ice","Berry","Lime","Lilac")
    hub=(114,5768,1)
    if p.hi:
        p.rod("Twine.Crimson",hub,(0,10144,0),74,n=6,bevel=0)
        for i in range(p.q(16,8,4)):
            a=TAU*i/p.q(16,8,4)
            p.rod("Timber.Wheel",hub,(2564*cos(a),11614,2472*sin(a)),26,n=4,bevel=0)
    else:
        p.rod("Timber.Wheel",hub,(0,13362,0),110,n=4)
    if p.far:
        for j in range(7):
            a=j*TAU/5
            x,z=(2254*cos(a),2283*sin(a)) if j<5 else (0,0)
            y=13418 if j<5 else 11148 if j==5 else 15836
            p.s("Helium."+palette[j],(x,y,z),(2081,2326,2024),n=5,m=3,foot=.31)
        return
    for i in range(count):
        h=2*(i+.5)/count-1
        t=sqrt(1-h*h)
        a=i*2.39996
        R=p.q(3382,2988,2000)+111*sin(i*3.12)
        x=R*cos(a)*t*(1.046 if p.mid else 1)
        y=13395+1.14*h*R
        z=R*sin(a)*t
        r=p.q(616,1053,1810)*(1+.066*cos(3*i))
        color="Helium."+palette[(i*5+(i//6)**2)%7]
        profile=[(0,-1.27),(.73,-.684),(1,.15),(.73,.891),(0,1.19)]
        if p.mid:profile=[(0,-1.35),(.89,-.42),(.91,.56),(0,1.22)]
        p.l(color,(x,y,z),[(u*r,v*r) for u,v in profile],n=(8 if z>2000 else 7,6,5),crease=85)
    if p.hi:
        p.s("Helium.Blue",(0,13381,0),(3044,3584,3044),n=(13,10,5),m=(9,5,3))



def p_4ed3ec33(p):
    p.hero=(-34,16)
    p.focus((659,3172,789),2921,31,13)
    wall="Brick.Kiln"
    frame=CAST
    rust="Steel.Spalled"
    p.b(wall,(0,2642,-184),(5200,5284,368),43,12,steps=(3,0,0))
    for j,x in enumerate((-1296,1081)):
        y=3301
        p.b("Timber.Ebony",(x,y,98),(1534,2185,225),40,steps=(2,0,0))
        p.b("Light.Room" if j else "Glass.Scout",(x,y,219),(1283,1968,62),17,steps=0)
        if p.hi:
            for a,b in [(x-686,y),(x,y),(x+686,y)]:
                p.b(frame,(a,b,258),(77,2035,83),steps=1)
            for v in (-1,0,1):
                p.b(frame,(x,y+955*v,248),(1395,91,123),steps=1)
            p.b("Stone.Waterline",(x,y+1182,118),(1852,246,317),15,steps=1)
            p.b("Stone.Ash",(x,y-1132,157),(1713,146,384),18,steps=1)
            if j and p.near:
                for i in range(7):
                    p.b("Timber.Walnut",(x,y+902-91*i,283),(1353,46,81),0,0,steps=0)
    for x in (287,1942):
        p.b(frame,(x,1779,1099),(125,194,2463),14,steps=(2,0,0))
        if p.hi:
            bar(p,rust,(x,490,-122),(x,1797,2178),91,114)
            p.b(rust,(x,958,51),(261,1244,143),18,steps=1)
            if p.near:
                for s in SIGNS:
                    p.d(WARM,(x,938+s*443,122),45,82,Z,n=6,bevel=0)
    p.b(frame,(0,1844,2312),(4523,156,153),13,steps=(1,1,0))
    p.b(frame,(0,1844,372),(4523,156,152),13,steps=(1,1,0))
    if p.hi:
        for i in range(21):
            gap=i<=10
            p.b(rust,(-2194+i*219,1924,788 if gap else 1330),(173,54,936 if gap else 2051),7,steps=0)
        p.b(frame,(-1040,1844,1257),(2451,161,113),13,steps=1)
        p.b(frame,(119,1844,1784),(121,161,1080),13,steps=1)
        for x in (-2176,2176):
            p.b(frame,(x,2433,2319),(75,1135,75),steps=1)
            p.b(frame,(x,2950,1152),(72,76,2444),steps=1)
            for i in range(7):
                bar(p,frame,(x,1876,347+i*303),(x,2957,347+i*303),39)
    else:
        p.b(frame,(0,1921,1330),(4511,117,2041),steps=0)
        for x in (-2110,2110):
            bar(p,frame,(x,1850,2312),(x,2960,2312),98)
    p.b(frame,(0,2966,2319),(4446,85,98),12,steps=(3,0,0))
    if p.hi:
        for i in range(24):
            bar(p,frame,(-2070+i*181,1888,2319),(-2070+i*181,2979,2319),37,44)
        p.b(frame,(0,2143,2315),(4358,63,69),steps=1)
    for j in (0,1):
        y=1946+j*2187
        drop=2187 if j else 1834
        for z in ((494,1119) if j else (1477,2121)):
            bar(p,rust,(-2290,y-drop,z),(152,y,z),126,198)
            bar(p,frame,(-2290,y-drop+883,z),(152,y+881,z),57)
            for t in range(0,11,2 if p.hi else 10):
                x,h=-2290+t*244,y-drop+t*drop*.1
                bar(p,frame,(x,h-18,z),(x,h+918,z),54)
            if j==0 and p.hi and z>2000:bar(p,rust,(-2174,303,z),(-2174,303,-74),113)
        if p.hi:
            for i in range(10):
                x,h=-2139+238*i,y-drop+169+drop*.1*i
                p.b(CAST,(x,h,805 if j else 1799),(273,71,747),6,steps=(1,0,0))
        if j:
            p.b(rust,(119,4132,646),(357,161,1438),13,steps=(2,0,0))


def p_5b5942f8(p):
    """Rain collects in the broken eaves of a gate sheltered by six great posts."""
    p.hero=(25,13)
    p.focus((3008,6312,2411),5786,-27,17)
    stone="Stone.Ash"
    post="Timber.Gate"
    beam="Timber.Soak"
    tile="Tile.Rain"
    for i in range(3):
        p.slab(stone,(0,178+i*322,-i*181),(13460-614*i,368,8744-760*i),137,47,steps=(1,0,0))
    for x in (-4680,4680):
        for z in (-2295,2295):
            if p.hi:
                p.d("Stone.Waterline",(x,1145,z),753,428,n=(13,8,5),bevel=0)
                p.d(beam,(x,1463,z),562,493,n=(15,7,4),bevel=0)
            shaft=p.l(post,(x,0,z),[(520,1201),(493,3231),(458,6410)] if p.hi else [(556,966),(482,6400)],n=(21,9,6))
            mottled(shaft,lambda a,b,c:max(0,1-(b-1142)/3036),(.39,.35,.31))
            if p.hi:
                p.b(beam,(x,5871,z),(1350,486,1489),51,steps=0)
                for i in (-1,1):
                    bar(p,post,(x+i*749,5779,z),(x+i*1312,6476,z),240,417)
                if p.near:
                    for i in range(1):
                        p.r("Steel.Ferrous",(x,2009+i*1308,z),530-i*21,409,137,n=13,bevel=0)
    for z in (-2295,2295):
        p.b(post,(0,6334,z),(12655,715,903),39,steps=(0,0,0))
        if p.hi:
            p.b(beam,(0,5162,z),(11309,348,631),29,steps=0)
            for j in range(-3,4,2):
                p.b(post,(j*966,5652,z),(275,1227,319),29,steps=0)
            if p.near:
                for i in range(-6,7,2):
                    p.b(post,(i*904,6828,z),(393,422,2214),36,steps=0)
                p.b(beam,(0,5466,z+(417 if z>0 else -417)),(1231,1865,289),79,steps=1)
    for x in (-4740,0,4740):
        p.b(beam,(x,6690,0),(593,693,7494),57,steps=(0,0,0))
        if x<=0:
            p.b(post,(x,8292,0),(473,3514,513),41,steps=(0,0,0))
            for s in SIGNS:
                if p.hi:bar(p,beam,(x,9849,0),(x,7251,s*3412),364,282)
    for s in SIGNS:
        def eave(x,t):
            return x,9994-4696*t+2012*t*t+608*(x/7200)**4,4074*t*s
        if p.hi:
            for j in (-7,-5,-3,-1,1,2,3,4,5,7):
                x=916*j
                if 2<=j<=5 and s>0:
                    end=(.38,.22,.51,.79)[j-2]
                else:end=1.018
                p.wire(beam,[eave(x,.012*s+(end-.012*s)*i/4) for i in range(5)],141,n=4)
            def roof(u,v):
                x=-7064+14128*u
                k=1
                if s>0 and x>1322:k=1-.65*exp(-((x-3727)/1434)**4)*(.9+.12*sin(.004*x))
                return add(eave(x,v*k),(0,146+46*cos(40*pi*u),0))
            facet(p.skin(tile,roof,(7,5,2),(41,17,4),251))
            if p.near:
                for i in range(13):
                    a=roof((2+3*i)/40,.984)
                    p.wire("Water.Spout",[a,add(a,(6,-601,96)),add(a,(46,-2734-199*(i%6),133))],
                           [36,19,4],n=4)
        else:
            p.b(tile,(0,8776,s*2022),(14128,550,4106),steps=0).transform(
                lambda x,y,z:(x,y-(abs(z)-2022)*.712,z))
    p.rod(tile,(-7264,10186,0),(6892,10186,0),327,n=(18,8,4))
    if p.hi:
        for i in range(11):
            x=3641+2110*sin(i*85)
            p.b(tile,(x,1091+11*(i%5),217+1263*cos(i*1.702)),(471,246,840),51,
                 steps=(0,0,0),roll=9*sin(i))
        for x in (-5879,5960):
            p.b(beam,(x,4205,-1987),(481,6485,478),21,steps=0,roll=3)
        if p.near:
            for x in (-4215,3436):
                for i in range(3):
                    p.s("Water.Pool",(x-438*i,1022,1987+185*sin(i)),(613,21,303),n=8,m=3)



def p_98662fce(p):
    """Theatrical props drying on the landing. A strip of sewn lining turns over the waist."""
    p.hero=(-32,31)
    p.focus((18,617,-291),839,-18,45)
    for j in range(4):
        step=p.slab("Stone.Waterline",(0,79+j*153,-j*195),(1331-7*j,158,1932-397*j),12,5,steps=(4,1,0))
        mottled(step,lambda x,y,z:.7*(y<298)+.14*sin(.043*x),(.4,.56,.49))
    tail=section(p,"Scale.Foil",[(-829,-183,691,216,64),(-744,-190,683,235,75),
            (-422,-222,695,251,83),(-225,-266,705,226,96),(-139,-267,603,211,99),
            (-54,-188,553,182,97),(168,-154,546,154,87),(269,-144,402,131,84),
            (361,-127,380,114,76),(555,-89,368,93,64),(625,-72,247,77,49),(679,-63,219,69,47)],
            axis=Z,n=(22,12,5),m=(3,1,1),power=.7)
    star_caps(tail).transform(lambda x,y,z:(x+6*sin(y*.09+z*.013),y+6.7*cos(.058*x+.021*z),z))
    facet(tail)
    for f in tail.faces:
        if abs(polygon_normal(tail.vertices,f.ids)[1])>.2:
            f.uv=tuple((x/273,z/295) for x,y,z in (tail.vertices[k] for k in f.ids))
    for s in SIGNS:
        wing=section(p,"Scale.Foil",[(628,-72+s*12,223+s*2,54,46),(694,-71+s*77,202,114,42),
            (765,-80+s*129,201,132,33),(826,-62+s*181,199,113,26),
            (914,-61+s*213,186,52,17),(951,-56+s*251,182,13,7)],
            axis=Z,n=(17,9,4),m=(3,1,1),power=.95)
        star_caps(wing).transform(lambda x,y,z:(x,y+9*sin(.033*x+.006*z),z))
        if p.near:
            for i in range(5):
                p.curve("Metal.Copper",[(-64+s*22,248,665),(-39+s*122,262,706),
                   (-105+s*(182+i*16),221,723),(-33+s*(119+i*31),192,849+22*i)],3.4,n=5,k=10)
    if p.hi:
        p.s("Canvas.Rib",(-180,688,-826),(198,47,28),n=(21,11,5),m=(8,5,3))
        p.s("Cloth.Night",(-181,689,-844),(171,29,19),n=(17,9,4),m=(7,4,3))
        for x,z,r in ((319,765,109),(-409,335,99),(117,872,125),(380,-541,191)):
            y=159 if z>540 else 312 if z>184 else 620
            p.s("Water.Pool",(x,y,z),(r,8,r*.39),n=(11,7,4),m=(4,3,2),warp=.069)
    hair="Hair.Flax"
    p.s(hair,(229,728,-559),(197,169,214),n=(24,13,6),m=(12,8,4),warp=.054)
    section(p,hair,[(-561,244,767,166,91),(-238,308,714,186,107),(-107,348,552,163,91),
              (155,361,519,128,63),(236,294,409,127,57),(334,212,363,109,56),(462,176,337,61,25)],
            axis=Z,n=(21,10,5),m=(3,1,1))
    if p.hi:
        for j in range(p.q(16,5,3)):
            f=j/p.q(15,4,2)-.5
            pts=[(201+f*248,743+123*cos(2*f),-633),
                 (278+f*422,916-60*abs(f),-310),(251+f*379,875,-208),(302+f*345,722-30*abs(f),-157),
                 (338+f*304,574,-58),(392+f*239,640,169),(344+f*282,556,204),
                 (282+f*295,402,265),(147+f*212,357,414),(159+f*241,335,477+49*cos(j*1.77))]
            lock=p.curve(hair if j%4 else "Timber.Wheel",pts,15+5*cos(j),n=(5,4,3),k=(7,4,3))
            lock.transform(lambda x,y,z:(x+16*sin(z*.017+5*j),y+14*sin(z*.017+j*11),z+16*sin(j)))
            mottled(lock,lambda x,y,z:.44+.32*cos(j*3.11)+.19*sin(.032*z),(.69,.63,.42))



def p_b0868636(p):
    """A woven storm hat displayed above a folded length of indigo cloth."""
    p.hero=(-27,12)
    p.focus((147,262,284),476,-21,23)
    yarn="Cloth.Vest"
    cane="Cane.Straw"
    p.d("Timber.Ebony",(0,1,0),195,27,n=(19,11,6),bevel=3)
    garment(p,yarn,[(0,0,0,288,199),(62,0,0,329,202),(106,0,0,277,193),
            (156,-11,0,223,177),(243,6,0,151,122)],base=True,fold=.042,n=(39,19,7),steps=(3,2,1))
    brim=[(81,205),(191,199),(374,183),(470,201),(491,223),(489,237),(451,223),
           (378,208),(203,223),(156,261)]
    if p.far:brim=[(209,174),(492,193),(490,241),(123,247)]
    p.l("Cloth.Straw",O,brim,n=(54,25,8),bands={3:cane,5:cane},crease=69)
    p.d("Cloth.Straw",(0,541,0),154,27,n=(29,16,7))
    if p.near:
        for i in range(-6,7):
            x=i*21
            h=sqrt(150**2-x*x)
            p.b(cane,(x,554,0),(13,7,2*h),steps=0,roll=0)
            p.b("Timber.Handle",(0,557,x),(2*h,7,11),steps=0)
    if p.far:
        p.l(cane,O,[(234,211),(152,546)],n=8)
    else:
        p.l("Bark.Oak",O,[(173,213),(97,533)],n=(21,10,6))
        for a in (TAU*i/p.q(36,20,8) for i in range(p.q(36,20,8))):
            d=sin(a)
            e=cos(a)
            p.wire(cane,[(224*d,213,224*e),(197*d,332,197*e),(144*d,538,144*e)],
                   [12,11,8],n=(6,4,3))
            if p.near:
                p.wire("Timber.Handle",[(192*d,230,192*e),(359*d,207,359*e),(482*d,228,482*e)],6,n=4)
        for h,r in ((224,217),(306,201),(446,168),(508,155),(528,151)):
            p.r("Timber.Wheel",(0,h,0),r+10,r-9,22,n=(31,13,5),bevel=0)
        if p.near:
            p.t(cane,(0,228,0),483,11,n=58,m=6)
            for i in range(5):
                x=-203+97*i
                p.wire("Cloth.Indigo",[(x,16,139),(x*.67,93,201),(x*.42,151,196)],13,n=6)
    for j in range(3):
        paths=[
          [(-372,202,211),(-494,199,314),(-449,165,358),(-549,87,308),(-517,161,293),(-570,142,264)],
          [(336,201,268),(438,161,343),(516,225,249),(495,250,266),(578,284,185)],
          [(-97,202,402),(-4,293,414),(109,268,448),(166,306,374),(251,265,348),(247,207,368)]]
        pts=paths[j]
        if p.near:
            pts=[v for a,b in zip(pts,pts[1:]) for v in (a,add(mix(a,b,.36),tuple(p.rng.uniform(-13,13) for k in range(3))))]+pts[-1:]
        for a,b in zip(pts,pts[1:]):
            v=mul(unit(sub(b,a)),8)
            p.rod("Light.Arc",sub(a,v),add(b,v),5.7-.77*j,n=(7,4,3),bevel=0)
        if p.near:
            for a in pts[2:-1:3]:
                h=p.rng.choice((-1,1))
                p.wire(AZURE,[a,add(a,(19,h*37,17)),add(a,(59,h*43,11)),add(a,(48,h*52,37))],
                       [3,2,1,.6],n=5)


def p_668c4318(p):
    p.hero=(32,14)
    p.focus((-12,1341,67),985,-23,16)
    cane="Cane.Straw"
    ink="Cloth.Village"
    canvas="Canvas.Foxed"
    p.d("Timber.Beam",(-347,47,0),186,94,n=(25,10,6))
    p.d(cane,(-347,1261,0),33,2403,n=(17,10,5))
    p.rod(cane,(-449,2348,0),(426,2348,0),23,n=(15,9,4),bevel=2)
    def cloth(u,v):
        x=-301+699*u+25*v+4*sin(v*31)
        amp=60*(.16+v)*(.25+.94*u)
        y=2334-1607*v+v*(27*sin(8*u)+32*abs(sin(u*68))**8)+32*u*v
        z=-4+amp*sin(u*9-v*3)+14*v*sin(14*u+6*v)+19*cos(u*5)*v
        return x,y,z
    m,n=p.q(28,15,6),p.q(54,27,10)
    data=[(i/(n-1),j/(m-1)) for j in range(m) for i in range(n)]
    panels=[f for a,b,c,d in grid(m,n) for f in ((a,b,c),(a,c,d))]
    sheet1=p.put(sheet("banner",ink,[cloth(*q) for q in data],panels,3,
               edge=canvas,uv=data,underside=(.76,.73,.69)))
    mottled(sheet1,lambda x,y,z:.5*max(0,(1170-y)/478)+.17*cos(x*.118+y*.036),(.49,.39,.28))
    if p.hi:
        for j in range(6):
            x,y,z=cloth(j/5,0)
            p.t("Cloth.Strap",(x,2340,0),31,12,X,n=(14,8,5),m=(6,4,3))
        for t in (.03,.42,.75,.98):
            x,y,z=cloth(0,t)
            p.rod("Cloth.Straw",(-362,y,0),(x+5,y,z),9,n=(7,4,3),bevel=0)
        for i in range(8):
            p.d("Timber.Handle",(-347,207+319*i,0),39,23,n=(14,8,5))
        if p.near:
            for j in range(22):
                a=cloth((1+j*2)/(n-1),1)
                end=add(a,(6*sin(j),-18-31*(1+cos(j*12)),17*sin(j*.75)))
                p.wire(canvas,[a,add(mix(a,end,.5),(-8,0,3)),end],[2.5,2,1.27],n=4)
            p.t("Hide.Calf",(-347,2373,0),38,12,Y,n=17,m=6)
            p.t("Hide.Calf",(-347,2314,0),37,10,Y,n=15,m=5)



def p_e85872ac(p):
    p.hero=(31,21)
    p.focus((42,89,223),166,21,18)
    cloth="Canvas.Tan"
    shell="Resin.Olive"
    dark="Rain.Hem"
    # Rolled fabric rim and deep liner. No head inside.
    profile=[(112,6),(127,3),(141,16),(149,61),(143,119),(121,166),
             (83,193),(41,208),(0,211)]
    if p.far:profile=[(133,1),(147,78),(128,143),(79,194),(0,216)]
    dome=p.l(cloth,O,profile,n=(40,19,9),bands={0:dark,1:GRIP})
    dome.transform(lambda x,y,z:(x,max(0,y-5+max(0,(99-y)/100)*max(0,z*.389)),z*1.17))
    p.l(dark,(0,0,0),[(99,0),(121,0),(138,18),(142,59)],n=(32,14,7))
    p.b(ABS,(0,126,169),(59,67,64),8,steps=(3,1,0))
    p.b(shell,(0,132,206),(73,42,71),8,steps=(2,1,0))
    p.b(shell,(0,108,213),(203,22,29),5,steps=(3,1,0))
    for s in SIGNS:
        if p.hi:
            p.b(CAST,(s*37,102,212),(42,42,43),7,steps=2)
            p.d(WARM,(s*39,113,214),16,51,Y,n=(15,8,4))
            p.b(dark,(s*139,68,-16),(23,57,158),4,steps=2)
            for i in range(4):
                p.b(shell,(s*151,69,-65+i*34),(14,45,16),4,steps=1)
            if p.near:
                p.wire("Cloth.Olive",[(0,210,0),(s*42,207,1),(s*81,192,3),(s*119,163,13),
                                    (s*141,120,16),(s*149,88,20)],6,n=8)
                p.rod("Cloth.Olive",(s*139,48,-43),(s*112,17,-91),8,n=7)
                p.d(ABS,(s*137,57,61),14,45,X,n=15)
                p.d(COLD,(s*158,57,61),7.8,6,X,n=12)
        for j in range(2):
            x=(36+j*(66 if p.far else 61))*s
            with p.group((x,64,207),Y,s*j*28):
                c=(x,66,0)
                profile=[(23,146),(31,158),(32,176),(26,189),(28,198),(29,254),
                        (33,262),(33,291),(31,299),(24,299),(24,287)]
                if not p.near:profile=[(25,152),(31,168),(29,254),(32,291),(26,301)]
                optic=p.l(shell,c,profile,Z,n=(25,12,6),bands=({1:ABS,6:ABS,8:GRIP} if p.near else {3:GRIP}))
                if p.hi:
                    p.d(ABS,(x,67,207),32,17,Z,n=(21,10,6))
                    p.d("Light.Amplifier",(x,66,293),24.7,11,Z,n=(16,10,6))
                    p.l("Glass.Cornea",c,[(23,295),(22,298),(16,302),(8,304),(0,304.2)],
                        Z,n=(18,9,6),crease=78)
                    if p.near:
                        p.r(GRIP,(x,66,301),31,23,7,Z,n=23,bevel=0)
                        for i in range(12):
                            a=TAU*i/12
                            p.rod(CAST,(x+33*cos(a),66+33*sin(a),265),(x+33*cos(a),66+33*sin(a),288),
                                  2.6,n=5,bevel=0)
            if p.far:optic.faces[-1].mat="Light.Amplifier"



def p_dc3259a6(p):
    p.hero=(35,15)
    p.focus((409,792,68),1049,44,13)
    green="Paint.Trail"
    cream="Paint.Dove"
    p.hull("Aluminium.Ramp",[(-189,2562,1372,67,0,0),(-131,2560,1368,54,0,0),
              (-33,2560,1131,37,0,0),(0,2560,512,21,0,0)],steps=(2,1,0))
    if p.hi:
        for i in (-1,1):
            p.b(CAST,(0,-83,626*i),(2543,29,57),11,steps=1)
            p.b("Metal.Dust",(0,-17,414*i),(2523,44,43),steps=1)
            if p.near:
                for j in range(-4,5):
                    p.d(WARM,(264*j,-63,631*i),14,21,n=6,bevel=0)
    for s in SIGNS:
        x=s*704
        if p.far:
            p.d(TREAD,(x,324,0),352,156,Z,n=8,bevel=0).transform(lambda a,b,c:(a,max(-2,b),c))
        else:
            n=p.q(32,16,6)
            c=(x,346,0)
            tread=p.l(TREAD,c,[(265,-48),(303,-69),(333,-61),(344,-33),(344,36),
                       (326,63),(296,69),(262,45)] if p.near else [(261,-58),(346,-44),(346,51),(262,53)],
                       Z,n=n,loop=True,crease=70)
            mottled(tread,lambda a,b,d:.86-.51*(b/682),(.91,.72,.45))
            if p.near:
                for i in range(24):
                    a=i*TAU/24
                    p.b(TREAD,(x+342*sin(a),346+342*cos(a),(-1)**i*7),
                        (46,21,106),0,0,roll=-i*15,steps=0)
            p.r(ALU,c,276,253,92,Z,n=(28,14,6),bevel=0)
            p.d(PIT,c,68,274,Z,n=(17,9,6),bevel=0)
            for i in range(p.q(9,5,3)):
                a=i*pi/p.q(9,5,3)
                v=cos(a)*266,sin(a)*266,26*(-1)**i
                p.rod(ALU,sub(c,v),add(c,v),6,n=4,bevel=0)
            p.d(ANTHRACITE,(x,346,67),113,24,Z,n=(19,11,5),bevel=0)
            if p.near:
                p.r(COLD,(x,346,81),129,84,13,Z,n=24,bevel=0)
        z=107*s
        p.rod(CAST,(-704,346,z),(-59,389,z),39,n=(9,5,3),bevel=0)
        p.rod(COLD,(704,346,z),(361,1082,z),35,n=(12,6,4),bevel=0)
        if p.hi:
            p.rod(ABS,(532,718,z),(394,1016,z),51,n=(11,7,4),bevel=0)
            p.rod(CAST,(-167,382,z),(364,891,z),31,n=(8,4,3),bevel=0)
            p.rod(CAST,(-342,727,z),(-99,357,z),33,n=(8,4,3),bevel=0)
            p.rod(GRIP,(365,1119,z*2.39),(348,1112,z*3.66),32,n=(11,6,3),bevel=0)
            if p.near:
                p.rod(TIN,(330,1146,218*s),(288,1112,364*s),11,n=6)
                p.rod(ABS,(367,1103,219*s),(330,1146,218*s),19,n=8,bevel=2)
                p.d(ALU,(-105,385,z),129,83,Z,n=19,bevel=21)
                p.d(CAST,(-111,386,153*s),68,20,Z,n=13,bevel=0)
                p.d(COLD,(704,346,127*s),49,37,Z,n=9)
                p.wire(CAST,[(368,1116,218*s),(534,1108,143*s),(633,904,113*s),(643,745,z)],9,n=6)
    p.rod(CAST,(367,1103,-380),(367,1103,380),25,n=(12,6,4),bevel=0)
    p.b(CAST,(-47,479,0),(502,361,231),64,steps=(4,1,0))
    p.b(GRIP,(-317,814,0),(783,117,257),43,roll=-7,steps=(4,1,0))
    p.b(green,(-706,858,0),(676,84,227),34,roll=-9,steps=(4,1,0))
    p.b(green,(178,792,0),(503,303,322),119,54,roll=13,steps=(6,2,0))
    p.b(cream,(-302,679,0),(489,259,303),87,45,roll=-7,steps=(4,1,0))
    p.b(cream,(488,985,0),(117,289,293),23,roll=19,steps=(3,1,0))
    if p.hi:
        section(p,green,[(394,763,0,41,121),(641,828,0,52,139),(933,846,0,45,102),
                      (1069,830,0,22,69)],X,n=(16,9,4),m=(3,1,1))
        p.rod(CAST,(422,844,0),(191,361,0),47,n=(11,7,4))
        p.d(COLD,(-646,754,-104),65,551,X,n=(16,8,5))
        p.d(ABS,(-923,756,-104),44,54,X,n=(13,6,3))
        if p.near:
            for i in range(5):
                p.b(PIT,(123,421+i*48,0),(142,22,304),6,steps=1)
            imprint(p,(-308,693,152),"34",123,CAST,Z,0,.18,.91)
            p.d(ABS,(267,941,0),44,71,n=13)
            p.rod(CAST,(-117,366,-131),(-292,-43,-403),19,n=8,bevel=0)
            p.b(PIT,(-283,-30,-390),(103,29,66),8,steps=2)
            p.d(PIT,(-704,346,119),104,35,Z,n=19,bevel=0)
            p.d(CAST,(-704,346,142),66,23,Z,n=18,bevel=0)
            for a,b in ((246,306),(446,463)):
                bar(p,OXIDE,(-705,a,141),(-136,b,144),19)
            for i in range(9):
                a=TAU*i/9
                p.d(TIN,(-704+83*sin(a),346+83*cos(a),137),7.5,11,Z,n=6,bevel=0)
            p.rod(COLD,(-246,384,96),(-240,365,211),14,n=10)
            p.b(GRIP,(-240,366,195),(91,22,63),6,steps=2)
            for i in range(12):
                y=628+16*(i%4)
                u=-434+23*i
                p.d("Metal.Dust",(u,y,151.41),2+i%5,1.54,Z,n=5,bevel=0)
            rubs(p,(190,783,161),(120,28),"Metal.Dust",Z,22,3)
    else:
        p.b(green,(750,806,0),(734,93,256),steps=0)



def p_741fab95(p):
    """A thumb-polished leather folio, with a separate earpiece in its folded flap."""
    p.hero=(-23,27)
    p.focus((-22,62,13),86,22,19)
    leather="Hide.Folio"
    backing="Hide.Oxblood"
    p.slab(backing,(0,1.6,6),(144,3.2,55),9,1.3)
    p.d(backing,(0,55,-13),5.2,107,n=(21,10,5))
    for s in SIGNS:
        with p.group((0,0,-13),Y,-s*18):
            x=36*s
            jacket=p.b(leather,(x,54,-13),(71,106,11),7,2.1)
            mottled(jacket,lambda a,b,c:max(0,1-b/41)+.28*sin(a*.33),(.53,.41,.32))
            p.b(backing,(x,55,-8),(67,101,4),5.5,1.24)
            p.b(leather,(x,55,-6.2),(64,99,4),5,1)
            if s<0:
                p.d(WARM,(x,82,-4),8.3,4,Z,n=(27,12,5))
                p.d(ABS,(x,82,-2),6.7,2,Z,n=(23,10,5))
                if p.hi:
                    p.r(ALU,(x,82,-1.04),6,5,.91,Z,n=(19,9,5),bevel=0)
                    p.s("Glass.Cornea",(x,82,-.53),(4.5,4.5,2.1),n=(17,9,5),m=(8,5,3))
                    p.d("Glass.Obsidian",(x,82,-1.02),4.6,1.2,Z,n=(22,9,5))
                    p.b(backing,(x,11,-3.8),(47,1.8,1),.63,steps=1)
            else:
                p.b("Paint.Golden",(x,55,-3.7),(56,83,3),4,1.16)
                p.b("Light.Parchment",(x,55,-2.17),(52,79,1.27),2.8,.31)
                if p.hi:
                    for j in range(-8,9):
                        h=1.6+(1+.7*sin(j*12))*11*exp(-.062*j*j)
                        p.b("Pigment.Print",(x+2.05*j,58,-1.52),(1.1,h,.39),.51,steps=(2,0,0))
                    p.b("Hide.Folio",(x,29,-1.54),(27,.76,.57),.1,steps=1)
                    p.d("Paint.Carmine",(x-5,29,-1.34),1.49,.68,Z,n=(14,7,4))
                    for j in range(8):
                        p.d(ABS,(x+2.5*j-9,100,-4.14),.57,.51,Z,n=6,bevel=0)
            if p.near:
                for j in range(19):
                    p.b(STITCH,(x+32.95*s,11+4.9*j,-6.42),(.46,2.8,.59),0,0,steps=0)
                rubs(p,(x,55,-18.46),(32,7),"Hide.Raw",Z,22,3)
                p.b(WARM,(x+35.2*s,67,-13),(2.1,11,4.4),.86,steps=2)
    with p.group((0,0,27),Y,23,(-27,0,0)):
        p.s(MEDICAL,(0,10.5,27),(10.8,8.1,7.1),n=(21,12,6),m=(11,6,3))
        p.d(GRIP,(0,11,32),5.8,6,Z,n=(21,9,5))
        if p.hi:
            p.r(MEDICAL,(0,11,35),5,3.7,1.7,Z,n=(18,10,4),bevel=0)
            p.d("Cloth.Grille",(0,11,35.1),3.71,.86,Z,n=(16,9,4),bevel=0)
            p.d(WARM,(-8,11,27),3.77,6,X,n=(15,8,4))


def p_1ffcd760(p):
    p.hero=(23,10)
    p.focus((29,124,62),156,17,9)
    ivory="Flora.Ghost"
    root="Flora.AirRoot"
    bark=section(p,"Bark.Oak",[(0,-36,-34,41,32),(25,-31,-39,39,37),
            (121,-36,-51,36,34),(199,-49,-62,34,36),(228,-42,-73,29,34)],
            n=(24,12,6),m=(3,1,1))
    bark.transform(lambda x,y,z:(x+2.21*cos(1.5*z+.055*y),y,z+1.91*sin(.61*x-.04*y)))
    star_caps(bark)
    facet(bark)
    stalk=(-19,145,-34 if p.far else -18)
    bloom=(28,144,66)
    p.curve(root,[stalk,(18,182,9),(23,167,49),bloom],(2.46,1.33),n=(11,7,4),k=(22,10,3))
    p.s("Flora.Sepal",bloom,(5,5,4),n=(17,10,5),m=(8,5,3))
    if p.hi:
        for j in range(7):
            a=TAU*j/7
            x,y=-28+27*sin(a),126+87*cos(a)
            p.curve(root,[add(stalk,(.23*j,.16*j,0)),(-9+13*sin(a),144+32*cos(a),-7),(-21+45*sin(a),y+8,-12),
                (x,y,-18-y*.012)],(3.4,1.7),n=(7,4,3),k=(16,8,4))
            if p.near:
                p.rod("Flora.Bast",(x,y,-29),(x,y,-18-y*.012),1.98,n=6)
        for i in range(4):
            p.wire("Bark.Sapling",[(-39-i*6,19,-18),(-34-i*6,97,-21),(-36-i*7,155,-31),
                   (-42-i*7,218,-48)],4,n=(6,4,3))
    for i,(a,l,w) in enumerate(((4,54,18),(64,61,13),(-67,55,14),(110,50,14),(-114,52,13))):
        with p.group(bloom,Z,a):
            blade_leaf(p,[bloom,(24,159,70),(27,136+l,61),(29,144+l,73+3*i)],w,
                       mat=ivory,ripple=.35,vein=False,cup=.162,twist=.41*sin(3*i),
                       grids=((16,7),(9,4),(3,2)))
    p.s(ivory,(28,141,75),(13,7,11),n=(21,12,6),m=(9,6,3))
    if p.hi:
        throat=p.s("Flora.Spotted",(28,143,82),(6.5,5,7),n=(18,10,4),m=(9,5,3))
        for f in throat.faces:
            f.uv=tuple((.43+x*.003,.051+.002*(y-144)+.00001*z) for x,y,z in (throat.vertices[k] for k in f.ids))
        p.s("Flora.Vein",(28,145,88),(2.3,2.1,3.1),n=(13,7,4),m=(8,4,3))
    for s in SIGNS:
        path=[(28,141,82),(28+56*s,113,91),(28+36*s,90,79),(28+24*s,71,76),
              (28+8*s,39,68),(28+14*s,16,67),(28+39*s,12+8*s,79)]
        ribbon(p,path,(11.6,1.1),.47,ivory,X,twist=1.32*s,cols=(7,4,2),k=(21,10,3),bow=.16)



def p_055e86ae(p):
    """A floating restaurant assembled from timber decks and salvaged marine fittings."""
    p.hero=(28,14)
    p.focus((968,8627,3871),11521,29,24)
    red="Paint.Opera"
    teal="Tile.Petrol"
    wood="Timber.Rail"
    p.hull("Timber.Gate",[(0,16420,4803,1311,-666,0),(610,19744,6573,2488,-672,0),
            (2370,23672,8656,3410,116,0),(3497,25235,9822,3921,294,0)],steps=(5,2,1))
    p.slab(red,(219,3226,0),(25130,699,9866),3844,44,steps=(5,2,0))
    p.slab(wood,(246,3675,0),(24719,474,10210),3833,51,steps=(5,2,0))
    for j,(x,y,z,w,d,h) in enumerate(((119,3910,0,19367,7921,3480),(-862,7712,-69,14564,6317,3186),
                                  (-2451,11235,-91,9153,4702,2953),(-1885,14502,0,5033,3907,2301))):
        mat=teal if j%2==0 else red
        panel=red if j%2==0 else teal
        p.b(panel,(x,y+.5*h-78,z),(w,h+300,d),119,steps=(1,0,0))
        p.slab(wood,(x,y+145,z),(w+983,356,d+1513),287,steps=0)
        if p.hi:
            for s in SIGNS:
                zp=z+s*d*.5
                p.b(("Light.Room","Light.Fluorescent","Light.Shade","Light.Room")[j],(x,y+h*.509,zp),(w-711,h*.471,153),steps=0)
                m=9-j*2
                for k in range(m+1):
                    x1=x+(k/m-.5)*(w-529)
                    p.b(wood,(x1,y+h*.52,zp),(188,h*.97,311),steps=0)
                if p.near:
                    for i in range(1,m,2):
                        p.b(panel,(x+(i/m-.5)*(w-529)+w/(2*m),y+h*.5,zp+s*74),
                            (93,h*.51,113),steps=0)
                    p.b(wood,(x,y+h*.558,zp+s*69),(w-241,117,107),steps=0)
                    p.b("Light.Room",(x+s*w*.5,y+h*.47,z),(104,h*.48,.67*d),steps=0)
                    p.b(wood,(x+s*(w*.5+59),y+h*.47,z),(113,h*.49,169),steps=0)
        over=w+2452
        def top(u,v):
            a=abs(2*u-1)
            return (x+(u-.5)*over,y+h+686+776*a**5-686*abs(v*2-1),z+(v-.5)*(d+2275))
        facet(p.skin(mat,top,(4,3,3),(12,7,3),411,edge=wood))
        if p.hi:
            for s in SIGNS:
                for i in range(3 if p.near and s>0 else 2):
                    a=(i/(2 if p.near and s>0 else 1)-.5)*.946
                    cx=x+a*w
                    cz=z+s*(d*.5+646)
                    cy=y+h-338+676*abs(2*a*w/over)**5
                    p.l("Light.Melon",(cx,cy,cz),[(264,-973),(451,-629),(424,-227),
                         (134,0),(71,391)] if p.near else [(292,-864),(317,78),(61,388)],
                         n=(7,5,4),bands={3:wood} if p.near else {})
    p.rod("Alloy.Boiler",(-9249,4847,-221),(-9249,14531,-221),571,n=(10,7,5),bevel=0)
    if p.near:
        for i in range(6):
            t=i/5
            q=(-9134+5802*t,13701+1732*t-807*sin(pi*t),114)
            p.d("Light.Melon" if i%2 else "Light.Room",q,281,437,n=8,bevel=0)
            if i:bar(p,CAST,prev,q,51)
            prev=q
    if p.hi:
        for i in range(5):
            x=-5270+i*2460
            p.d(CAST,(x,2013,4178),527,384,Z,n=(10,6,4),bevel=0)
            p.d("Light.Room",(x,2013,4389),327,162,Z,n=(10,6,4),bevel=0)
        p.l(CAST,(-9249,13954,-221),[(626,0),(671,321),(856,802),(862,895),(694,923),(611,525)],n=(13,8,6))
        for i in range(3):
            p.wire("Metal.Copper",[(6632+713*i,2494,3941),(6647+741*i,4769,4286),
                (7163+668*i,7336,3781),(7614+681*i,9145,3103),(6816,10862-i*411,798)],
                181,n=(7,4,3))
        if p.near:
            for s in SIGNS:
                for i in range(2):
                    p.d(PIT,(12224-317*i,3535+81*i,2167*s),228,1216,n=7,bevel=0)


def p_e3dca744(p):
    """Elastic straps hung from a wire hanger, seen without a body."""
    p.hero=(-24,13)
    p.focus((22,144,36),315,-12,24)
    lime="Fabric.Lime"
    hem="Fabric.Fern"
    p.slab("Timber.Walnut",(0,13,-53),(283,26,168),29,5)
    p.rod(CAST,(0,21,-116),(0,947,-116),10,n=(15,8,4),bevel=0)
    p.rod(CAST,(0,946,-116),(0,946,24),15,n=(15,8,4),bevel=0)
    if p.far:
        p.rod(WARM,(0,804,0),(0,948,0),11,n=4)
    else:
        p.curve(WARM,[(0,825,0),(0,893,0),(-52,899,0),(-36,938,0),(-21,985,0),
                  (56,950,0),(32,911,0)],5.1,n=(10,6,4),k=(14,7,3))
    for s in SIGNS:
        p.rod(WARM,(0,833,0),(s*224,758,0),6,n=(11,6,4),bevel=0)
        if p.hi:
            p.rod(WARM,(s*224,758,0),(s*213,733,0),6,n=(11,6,4),bevel=0)
        for t in SIGNS:
            if p.far and t<0:continue
            def strap(u,v):
                r=(u-.5)*(49+18*v+5*cos(32*v))
                x=s*(29+133*v+7*sin(5.1*v)+6*sin(13*v)+r)
                y=128+660*v-8*cos(v*10)-.24*r
                z=t*(11+26*sin(pi*v)**.35+12*(1-v))+5*sin(v*22+u*3)+3*cos(u*14+v*8)
                return x,y,z
            strip=facet(p.skin(lime if t>0 else hem,strap,(36,16,5),(10,4,2),3.1,edge=hem))
            mottled(strip,lambda x,y,z:.15+.21*sin(y*.041+x*.019)+.4*exp(-((y-719)/72)**2),(.73,.74,.54))
            if p.near and t>0:
                for u in (.04,.96):
                    p.wire(hem,[strap(u,i/32) for i in range(33)],1.73,n=5)
        p.b(lime,(s*150,782,0),(64,19,55),8,roll=-s*16,steps=(3,1,0))
    p.rod(WARM,(-219,736 if p.hi else 762,0),(219,736 if p.hi else 762,0),5,n=(11,6,4),bevel=0)
    garment(p,lime,[(44,0,7,17,18),(63,1,6,28,34),(142,-2,2,61,47),
           (196,0,0,84,45),(213,0,0,75,41)],n=(23,14,5),steps=(3,1,1),fold=.059)



def p_81e77b75(p):
    """An original plaster comedy moon, with an embedded riveted capsule."""
    p.hero=(25,9)
    p.focus((-134,407,318),458,-24,16)
    face="Plaster.Orbit"
    cheek="Plaster.Rim"
    shell=ANTHRACITE
    moon=p.s(face,(0,340,0),(343,340,322),n=(57,28,10),m=(31,16,9),foot=.052)
    if p.hi:
        pits=[]
        for j in range(34):
            pt=unit(tuple(p.rng.uniform(-1,1) for _ in range(3)))
            if pt[2]>.73 or pt[1]<-.79:continue
            pits.append((pt,p.rng.uniform(.105,.24)))
        def model(x,y,z):
            v=unit((x,y-340,z))
            d=0
            for a,r in pits:
                q=length(sub(v,a))/r
                if q<1.5:d+=r*(-.358*exp(-3.74*q*q)+.192*exp(-19*(q-.84)**2))
            if z>100:
                d-=.056*exp(-((abs(x)-136)/99)**2-((y-407)/72)**2)
                d+=.053*exp(-((abs(x)-159)/111)**2-((y-295)/64)**2)
                d-=.044*exp(-(x/120)**2-((y-201)/51)**2)
            d+=.013*sin(x*.059+z*.04)*sin(y*.076)
            return add((x,y,z),mul(v,341*d*min(1,y/59)))
        facet(moon.transform(model))
        mottled(moon,lambda x,y,z:.47+.27*sin(x*.023+z*.019)+.19*sin(y*.11+x*.05),(.74,.71,.67))
    p.s(cheek,(128,406,268),(84,66,42),n=(20,11,5),m=(10,6,3))
    p.s("China.Bone",(126,408,287),(64,51,47),n=(18,10,5),m=(10,6,3))
    p.s(ABS,(108,415,328),(26,29,16),n=(14,8,4),m=(8,5,3))
    p.s(face,(2,340,311),(66,56,65),n=(19,10,5),m=(11,6,3))
    p.s("Timber.Ebony",(7,203,278),(113,57,39),n=(21,11,5),m=(11,6,3))
    if p.hi:
        p.s(face,(101,427,342),(8,8,5),n=(10,6,4),m=(5,3,2))
        for s in SIGNS:
            p.s("Timber.Beam",(s*34,318,357),(17,9,13),n=(12,7,4),m=(7,4,3))
            p.curve(face,[(8*s,425,289),(53*s,553,284),(173*s,530,237),(219*s,457,204)],
                     (33,21),n=(10,6,4),k=(12,6,3))
            p.curve(cheek,[(-107,209,278),(-74,219+s*67,325),(82,203+s*65,320),(119,202,256)],
                     (18,12),n=(10,5,4),k=(14,7,3))
        p.curve(face,[(54,401,304),(68,469,326),(181,496,308),(200,398,241)],
                 (21,16),n=(10,5,3),k=(12,6,3))
        p.wire("Glaze.Whey",[(-168,351,288),(-176,283,277),(-174,245,265),
                 (-177,205,255)], [28,17,19,10],n=(10,6,4))
        p.s("Glaze.Whey",(-177,205,255),(15,23,14),n=(11,7,4),m=(6,3,2))
        p.curve("Glaze.Whey",[(-130,345,309),(-106,312,337),(-134,273,317),(-128,238,298)],
                 (17,6),n=(9,5,3),k=(16,7,3))
    eye=(-139,408,251)
    v=unit((-.92,.46,.66))
    local=frame(eye,v)
    p.l(CAST,eye,[(21,-128),(85,-31),(88,222),(97,225),(97,258),(88,265)],
           axis=v,n=(28,14,6),bands={1:shell,3:COLD})
    if p.hi:
        p.r(cheek,local(0,0,4),113,81,88,v,n=(28,13,4),bevel=14)
        p.d(ABS,local(0,0,263),69,14,v,n=(24,12,5))
        p.r(PIT,local(0,0,270),62,46,9,v,n=(21,12,5),bevel=0)
        p.d(TIN,local(0,0,268),32,12,v,n=(14,8,4),bevel=0)
        if p.near:
            for h in (63,202):
                p.r(PIT,local(0,0,h),91,86,12,v,n=22,bevel=0)
            for j in range(12):
                a=TAU*j/12
                p.d(WARM,local(79*cos(a),79*sin(a),264),5.8,9,v,n=6,bevel=0)
                p.rod(PIT,local(86*cos(a),86*sin(a),38),local(86*cos(a),86*sin(a),229),
                      3.6,n=5,bevel=0)



def p_1bdf8f08(p):
    """A new long-wheelbase concept with a split chin fairing and a wraparound screen."""
    from coachwork import tyre
    p.hero=(38,17)
    p.focus((684,724,95),1227,41,14)
    red="Paint.Fairing"
    for s in SIGNS:
        x=s*966
        c=(x,382,0)
        tyre(p,c,382,376 if s>0 else 421,1,"alloy")
        if p.hi:
            for t in SIGNS:
                side=mul(Z,t)
                p.d(ANTHRACITE,(x,382,t*183),243,129,side,n=(24,12,5),bevel=15)
                p.d(red,(x,382,t*241),216,44,side,n=(25,12,5),bevel=18)
                p.d(COAL,(x,382,t*263),93,31,side,n=(17,9,5),bevel=0)
                if p.near:
                    p.d(COLD,(x,382,t*279),62,24,side,n=14)
                    for j in range(5):
                        a=TAU*j/5
                        p.d(WARM,(x+151*cos(a),382+151*sin(a),t*262),13,13,side,n=6,bevel=0)
        if p.hi:
            sweep(p,red,c,[(397,-202),(426,-186),(465,-138),(465,147),(436,187),(399,201)],
                  (-76,43) if s>0 else (-52,97),n=(24,10,4))
        p.rod(ABS,(x,382,0),(s*362,242,0),129,n=(13,7,4),bevel=0)
    levels=[(-811,496,0,136,139),(-488,354,0,201,303),(-162,326,0,181,321),
            (253,289,0,169,312),(601,397,0,266,325),(804,536,0,152,233)]
    if p.far:levels=[levels[i] for i in (0,1,3,4,5)]
    section(p,red,levels,X,n=(22,12,5),m=(3,1,1),power=.59)
    p.b(GRIP,(-61,511,0),(729,144,516),61,42,roll=-5,steps=(5,2,0))
    p.b(GRIP,(-459,666,0),(159,498,524),61,42,roll=25,steps=(4,1,0))
    if p.far:
        p.b(red,(-847,796,0),(803,209,501),steps=0,roll=9)
        p.b(red,(834,725,0),(1113,384,586),steps=0,roll=-24)
        p.b("Glass.Shield",(617,975,0),(626,112,512),roll=-28,steps=0)
        p.rod(GRIP,(398,699,-403),(398,699,403),51,n=4)
        return
    section(p,red,[(-1323,804,0,44,178),(-1104,836,0,108,279),
             (-788,844,0,146,331),(-532,738,0,185,313),(-369,581,0,96,282)],
             X,n=(19,10,4),m=(3,1,1),power=.68)
    section(p,red,[(295,677,0,114,249),(439,773,0,167,341),(761,853,0,175,378),
             (1032,802,0,124,308),(1287,639,0,112,243),(1376,571,0,67,183)],
             X,n=(22,11,5),m=(3,1,1),power=.63)
    def screen(u,v):
        t=(u-.5)*pi
        return (324+216*v+(115+405*v)*cos(t),1184-376*v-189*sin(t)**2,326*sin(t)*(1+.067*v))
    facet(p.skin("Glass.Shield",screen,(9,5,2),(19,10,3),19,edge="Glass.Horizon"))
    for t in SIGNS:
        p.rod(ABS,(499,732,t*133),(318,788,366*t),31,n=(10,6,4))
        p.rod(GRIP,(312,793,233*t),(301,796,393*t),37,n=(10,5,4))
        p.b(CAST,(18,282,t*316),(774,99,58),25,roll=-3,steps=2)
        p.b(red,(-482,532,t*302),(581,277,82),117,33,roll=39,steps=(4,1,0))
        p.b(red,(532,498,t*327),(633,273,88),115,26,roll=47,steps=(4,1,0))
        p.rod(red,(-807,754,t*193),(-965,370,t*206),68,n=(11,7,5))
        if p.near:
            p.wire(ABS,[screen((t+1)*.5,j/10) for j in range(11)],12,n=6)
            p.b("Light.Shade",(1361,632,t*102),(41,61,144),13,roll=-36,steps=2)
            p.b("Light.Carmine",(-1314,810,t*101),(32,73,149),13,steps=2)
            for i in range(4):
                p.b("Paint.Dove",(-578+41*i,562+33*i,t*343),(21,135,8),3,roll=9,steps=0)
                p.b(ANTHRACITE,(369+46*i,708+18*i,t*287),(19,91,98),3,roll=-23,steps=0)
            p.d("Paint.Dove",(551,524,372*t),93,7,Z,n=19,bevel=0)
            p.d("Dye.Lapis",(551,524,376*t),76,6,Z,n=19,bevel=0)
            cutout(p,[(-57,-11),(5,51),(-6,9),(52,9),(-7,-48),(4,-11)],
                   "Paper.Ivory",381*t,6,steps=1,c=(551,524,0))
    if p.near:
        p.wire(ANTHRACITE,[screen(j/24,0) for j in range(25)],9,n=5)
        p.b(ABS,(423,947,0),(105,113,321),37,18)
        p.b(AZURE,(369,947,0),(13,87,228),5,steps=2)
        rubs(p,(459,407,371),(108,27),EDGE,Z,-14,3)

