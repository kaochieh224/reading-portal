"""第 3 世界的零件。python3 props.py → /tmp/w3/props.pkl"""
from lib import *
from lib import _m
import pickle,time
P={}
def add(k,m,lines=True): P[k]=(m,lines)
r=np.random.RandomState(7)
sq=lambda a,b=None: sbox(-a/2,-(b or a)/2,a/2,(b or a)/2)
mir=lambda g: af.scale(g,-1,1,origin=(0,0))
# ---- 鉛字：字面是反的，字身有缺口（nick）、字腳溝、字肩斜邊
SORTS=[('a','bodoni'),('g','bodoni'),('R','sans'),('&','bodoni'),('?','bodoni'),('永','song'),('字','sans'),('的','song'),(',','bodoni'),('S','grot'),('e','sans'),('8','bodoni'),('鋒','song'),('Q','bodoni')]
def sort(ch,font,lo=0,top=BLACK): # 1×1 底、高 2.2（含字面）
    g=mir(fit(ch,font,.012 if not lo else .02)); g=af.scale(g,.80,.80,origin=(0,0)); ms=[ext(g,2.02,2.2,GREY,top)]
    if lo: return join(ms+[b2(-.5,.5,0,2.02,-.5,.5,PAPER)])
    ms+=[bx((0,1.93,0),(.46,.09,.46),PAPER),b2(-.5,.5,1.62,1.88,-.5,.5,PAPER),b2(-.5,.5,1.5,1.62,-.5,.47,GREY),b2(-.5,.5,.74,1.5,-.5,.5,PAPER),b2(-.5,.5,.62,.74,-.5,.47,GREY),b2(-.5,.5,.5,.62,-.5,.5,PAPER),b2(-.5,.5,.38,.5,-.5,.47,GREY),b2(-.5,.5,.1,.38,-.5,.5,PAPER),b2(-.5,-.14,0,.1,-.5,.5,GREY),b2(.14,.5,0,.1,-.5,.5,GREY)]
    ms+=[cyl((.5,.95,.12),(.512,.95,.12),.12,GREY,16),ext(af.scale(glyph('8','med',.02)[0],.18,.18,origin=(0,0)),0,.004,BLACK,R=rz(-np.pi/2)@ry(np.pi/2),t=(.512,.9,.17))] # 側面的鑄造記號
    return join(ms)
for i,(c,f) in enumerate(SORTS): add(f'so{i}',sort(c,f)); add(f'so{i}_lo',sort(c,f,1))
add('quad',join([b2(-.5,.5,1.62,2,-.5,.5,PAPER),b2(-.5,.5,1.5,1.62,-.5,.47,GREY),b2(-.5,.5,.1,1.5,-.5,.5,PAPER),b2(-.5,.5,0,.1,-.46,.46,GREY)])); add('quad_lo',b2(-.5,.5,0,2,-.5,.5,PAPER))
# ---- 站著的大字：正面朝 +z，厚 .26，寬高 1
GL=[('A','sans'),('g','bodoni'),('R','grot'),('永','song'),('e','sans'),('字','sans'),('&','bodoni'),('S','sans'),('鋒','song'),('t','bodoni'),('8','sans'),('網','sans'),('Q','bodoni'),('格','song'),('n','grot'),('?','bodoni'),('白','sans'),('B','bodoni')]
for i,(c,f) in enumerate(GL): m=ext(fit(c,f,.006),-.13,.13,BLACK,BLACK,rx(np.pi/2),(0,.5,0)); add(f'gl{i}',m)
# ---- 印版框：四邊鐵框、楔子、角鐵；內側 60×60
def chase():
    ms=[]
    for a in range(4):
        R=ry(a*np.pi/2); ms+=[xf(b2(-30,30,-1.6,.5,29.2,30,BLACK),R=R),xf(b2(-29.2,29.2,-.2,.62,28.6,29.2,GREY),R=R)]
        for x in (-20,-6,12,23): ms+=[xf(bx((x,.45,28.9),(1.5,.3,.34),PAPER,ry(.05)),R=R),xf(cyl((x-.5,.7,28.9),(x-.5,.86,28.9),.2,BLACK,12),R=R)]
        ms+=[xf(ext(Polygon([(28,28),(30,28),(30,30),(28,30)]).difference(Point(29,29).buffer(.4)),.5,.8,PAPER),R=R)]
    return join(ms)
add('chase',chase())
# 版台：十層疊起來的金屬與木底，側面看得到分層
def bed():
    ms=[]; y=-1.6
    for i,(h,q,k) in enumerate([(.5,0,PAPER),(1.2,.35,GREY),(.3,.0,BLACK),(1.6,.3,PAPER),(.25,0,GREY),(2.2,.5,PAPER),(.4,.1,BLACK),(5,.6,PAPER),(.5,.2,GREY),(14,1,PAPER)]): ms.append(b2(-30+q,30-q,y-h,y,-30+q,30-q,k)); y-=h
    for a in range(4):
        R=ry(a*np.pi/2)
        for x in range(-27,28,6): ms.append(xf(b2(x-.35,x+.35,-3.0,-1.9,29.3,30.2,BLACK),R=R)); ms.append(xf(b2(x+2.0,x+3.2,-7.4,-5.5,29.2,29.9,GREY),R=R))
    return join(ms)
add('bed',bed())
# ---- 階梯：高 6、寬 3，兩側扶手（往 -z 上升）
def stair():
    ms=[]; n=30
    for i in range(n): y=6*(i+1)/n; z=-i*.27; ms.append(b2(-1.6,1.6,y-.2,y,z-.29,z,PAPER if i%2 else GREY))
    for x in (-1.75,1.75):
        ms.append(bar((x,-.1,.15),(x,5.9,-8.1),.22,BLACK,.5)); ms.append(bar((x,1.1,.1),(x,7.1,-8.05),.09,BLACK)); ms+= [bar((x,6*i/10+.1,-.81*i),(x,6*i/10+1.15,-.81*i),.07,BLACK) for i in range(11)]
    return join(ms)
add('stair',stair())
# ---- 小道具（人的尺寸）
def ladder(h=9): return join([bar((x,0,0),(x*.8,h,-h*.28),.12,BLACK) for x in (-.45,.45)]+[bar((-.43,y,-y*.28),(.43,y,-y*.28),.07,BLACK) for y in np.arange(.4,h,.42)]+[bar((x,0,-h*.5),(x*.8,h*.97,-h*.29),.09,BLACK) for x in (-.45,.45)])
add('ladder',ladder())
add('stool',join([cyl((0,.62,0),(0,.70,0),.24,PAPER,20)]+[bar((np.cos(a)*.24,0,np.sin(a)*.24),(np.cos(a)*.14,.62,np.sin(a)*.14),.045,BLACK) for a in np.arange(4)*np.pi/2+.4]+[ring(.17,.2,.24,.27,BLACK,16)]))
def shelf():
    ms=[b2(-1.5,-1.42,0,2.4,-.2,.2,BLACK),b2(1.42,1.5,0,2.4,-.2,.2,BLACK),b2(-1.5,1.5,0,2.4,-.22,-.18,GREY)]
    for y in (.08,.62,1.16,1.7,2.32): ms.append(b2(-1.42,1.42,y,y+.06,-.2,.2,BLACK))
    for y in (.14,.68,1.22,1.76):
        x=-1.4
        while x<1.25:
            w=r.uniform(.03,.09); h=r.uniform(.3,.44); lean=r.rand()<.06
            if r.rand()<.93: ms.append(bx((x+w/2+(.05 if lean else 0),y+h/2,0),(w/2*.92,h/2,.14),r.choice([PAPER,PAPER,GREY,BLACK]),rz(-.2) if lean else None))
            x+=w+(.12 if lean else 0)
    return join(ms)
add('shelf',shelf())
def cabinet(): # 字盤櫃：十二個抽屜，一個沒關
    ms=[b2(-1,1,0,1.5,-.6,.52,PAPER),b2(-1.06,1.06,1.5,1.58,-.66,.6,BLACK)]
    for i in range(12):
        y=.1+i*.115; o=.42 if i==8 else 0; ms+=[b2(-.94,.94,y,y+.10,.5,.56+o,PAPER)]; ms+=[ring(.03,.05,.58+o,.61+o,BLACK,8)] and [b2(-.5,-.2,y+.03,y+.07,.56+o,.585+o,BLACK),b2(.2,.5,y+.03,y+.07,.56+o,.585+o,GREY)]
    for i in range(6): ms.append(b2(-.9+i*.3,-.62+i*.3,.98+.06,1.02+.06,.56,.96,GREY))
    return join(ms)
add('cabinet',cabinet())
def galley(): # 排字盤：一行字排到一半，停在逗號
    ms=[b2(-3,3,0,.12,-1.1,1.1,GREY),b2(-3,3,.12,.5,.95,1.1,BLACK),b2(-3,-2.85,.12,.5,-1.1,1.1,BLACK),b2(-3,3,.12,.5,-1.1,-.95,BLACK)]; x=-2.8
    for ch in '好的設計，是':
        if ch=='是': break
        g=af.scale(mir(fit(ch,'song',.02)),.42,.42,origin=(0,0)) if ch!='，' else af.translate(af.scale(mir(fit(',','bodoni',.02)),.14,.14,origin=(0,0)),.12,.16); ms+=[b2(x,x+.56,.12,.72,-.3,.3,PAPER),ext(g,.72,.80,GREY,BLACK,t=(x+.28,0,0))]; x+=.6
    for j,z in enumerate((-.62,.62)):
        for i in range(9): ms.append(b2(-2.8+i*.6,-2.24+i*.6,.12,.66,z-.28,z+.28,PAPER if (i*7+j)%3 else GREY))
    return join(ms)
add('galley',galley())
add('ink',join([lathe([(0,0),(.5,0),(.5,.06),(.47,.06),(.47,.8),(.5,.8),(.5,.88),(.42,.88),(.42,.7),(0,.7)],28,PAPER),lathe([(0,.72),(.42,.72)],28,BLACK),bar((.1,.7,0),(.55,1.25,.1),.05,GREY,.14)]))
def brayer(): return join([cyl((-.7,.3,0),(.7,.3,0),.3,BLACK,28),bar((-.85,.3,0),(-.85,.3,.6),.06,GREY),bar((.85,.3,0),(.85,.3,.6),.06,GREY),bar((-.85,.3,0),(-.7,.3,0),.08,GREY),bar((.7,.3,0),(.85,.3,0),.08,GREY),bar((-.88,.3,.6),(.88,.3,.6),.08,GREY),cyl((0,.3,.6),(0,.42,1.7),.09,PAPER,16,.12)])
add('brayer',brayer())
def lampp(): return join([cyl((0,0,0),(0,.08,0),.32,BLACK,24),bar((0,.05,0),(-.5,1.1,0),.05,BLACK),bar((-.5,1.1,0),(.3,1.9,0),.05,BLACK),cyl((-.5,1.1,-.05),(-.5,1.1,.05),.07,GREY,12),xf(lathe([(.05,.0),(.12,-.04),(.32,-.36),(.30,-.36),(.10,-.06),(.05,-.02)],24,PAPER),(.36,1.9,0),rz(.5)),xf(lathe([(0,-.16),(.07,-.2),(.08,-.27),(0,-.33)],14,GREY),(.36,1.9,0),rz(.5))])
add('lamp',lampp())
# 起重架：採石場的人字起重機，吊著一塊字
def derrick(): 
    ms=[cyl((0,0,0),(0,1,0),2.2,BLACK,28),cyl((0,1,0),(0,1.6,0),1.5,GREY,28)]
    for x in (-1,1):
        for z in (-1,1): ms.append(bar((x*1.1,1.4,z*1.1),(x*.35,26,z*.35),.3,BLACK))
    for i in range(11):
        t=i/11; w=lambda t:1.1-.75*t; y=1.6+24.4*t; a,b=w(t),w(t+1/11); y2=y+24.4/11
        for s in (-1,1): ms+=[bar((-a,y,s*a),(b,y2,s*b),.13,BLACK),bar((s*a,y,-a),(s*b,y2,b),.13,BLACK),bar((-a,y,s*a),(a,y,s*a),.12,BLACK),bar((s*a,y,-a),(s*a,y,a),.12,BLACK)]
    A=np.array((0,3.,0)); B=np.array((22,30.,0)); d=(B-A)
    for i,(y,z) in enumerate(((0,.6),(0,-.6),(1.2,0))): ms.append(bar(A+(0,y,z),B+(0,y*.3,z*.4),.24,BLACK))
    for i in range(16): p=A+d*i/16; q=A+d*(i+1)/16; ms+=[bar(p+(0,0,.6*(1-.6*i/16)),q+(0,1.2-.05*i,0),.1,BLACK),bar(p+(0,1.2-.05*i,0),q+(0,0,-.6*(1-.6*i/16)),.1,BLACK)]
    ms+=[tube([(0,26,0),(11,28.8,0),(22,30.3,0)],.09,BLACK,5),tube([(0,26,0),(-12,2,0)],.12,BLACK,5),bx((-12,1.5,0),(1.5,1.6,1.5),PAPER),b2(-2.4,-.6,1.6,4.2,-1.1,1.1,PAPER),b2(-2.42,-1.2,2.7,3.8,-.8,.8,BLACK),ring(.5,.9,29.6,30,GREY,16)]
    return join(ms)
add('derrick',derrick())
def hook(): # 吊在鋼索下的字塊，原點在滑輪
    return join([bar((-.2,0,0),(-.2,-16,0),.1,BLACK),bar((.2,0,0),(.2,-16,0),.1,BLACK),b2(-.6,.6,-17.2,-16,-.4,.4,GREY)]+[bar((0,-17.1,0),(x*1.9,-19.4,z*1.9),.1,BLACK) for x in (-1,1) for z in (-1,1)]+[xf(sort('木','song') if 0 else sort('鋒','song'),(0,-28.2,0),s=4)])
add('hook',hook())
add('frame',join([b2(-.5,.5,0,.02,-.5,-.47,FLAT if 0 else INKFLAT),b2(-.5,.5,0,.02,.47,.5,INKFLAT),b2(-.5,-.47,0,.02,-.5,.5,INKFLAT),b2(.47,.5,0,.02,-.5,.5,INKFLAT)]+[b2(x-.004,x+.004,0,.02,-.62,-.52,INKFLAT) for x in (-.5,.5)]+[b2(-.62,-.52,0,.02,z-.004,z+.004,INKFLAT) for z in (-.5,.5)]),False)
# ---- 2 拆解桌：每個零件的原點在組裝位置
add('t_top',join([b2(-20,20,1.2,1.6,-13,13,PAPER),b2(-20,20,.9,1.2,-12.6,12.6,BLACK)]+[b2(x-.5,x+.5,0,.9,z-.5,z+.5,GREY) for x in (-18,-6,6,18) for z in (-11,11)]+[b2(-19.4+i*.8,-19.38+i*.8,1.6,1.612,-12.4,12.4,INKFLAT) for i in range(0,49,2)]+[b2(-19.4,19,1.6,1.612,-12.4+i*1.55,-12.38+i*1.55,INKFLAT) for i in range(17)]))
def ruler(): # 刻度在 14–17 公尺那段被磨掉了
    ms=[b2(-20,20,1.6,1.75,11.0,12.6,PAPER)]
    for i in range(201):
        x=-19.8+i*.198; worn=112<i<134
        if worn and r.rand()<.85: continue
        ms.append(b2(x-.02,x+.02,1.75,1.756,11.0,11.0+(.75 if i%10==0 else .5 if i%5==0 else .3)*(r.uniform(.2,.6) if worn else 1),INKFLAT))
    ms+=[ext(text(str(i),.55,'med',anchor='c'),1.75,1.758,INKFLAT,t=(-19.8+i*1.98,0,12.35)) for i in range(1,20) if i not in (12,13)]; return join(ms)
add('t_ruler',ruler(),True)
RAD={ # 收音機 9×5.6×3
 'r_back':join([b2(-4.5,4.5,0,5.6,-1.5,-1.3,GREY)]+[b2(-3+i*.5,-2.75+i*.5,1,2.6,-1.52,-1.5,BLACK) for i in range(13)]),
 'r_body':join([b2(-4.5,4.5,5.4,5.6,-1.3,1.2,PAPER),b2(-4.5,4.5,0,.2,-1.3,1.2,PAPER),b2(-4.5,-4.3,.2,5.4,-1.3,1.2,PAPER),b2(4.3,4.5,.2,5.4,-1.3,1.2,PAPER),bar((-3.2,5.6,0),(-3.2,6.3,0),.3,BLACK),bar((3.2,5.6,0),(3.2,6.3,0),.3,BLACK),bar((-3.35,6.3,0),(3.35,6.3,0),.34,BLACK)]),
 'r_face':xf(ext(sq(9,5.6).difference(unary_union([Point(-3.4+i*.42,-1.6+j*.42).buffer(.14,8) for i in range(9) for j in range(9)])).difference(sbox(.9,-1.9,3.9,-.7)),0,.2,PAPER),(0,2.8,1.2),rx(np.pi/2)),
 'r_cone':join([xf(lathe([(1.9,0),(2,0),(2,.25),(1.75,.25),(.6,-.7),(0,-.75)],40,GREY),(-1.7,2.8,.8),rx(np.pi/2)),xf(cyl((0,-1.3,0),(0,-.7,0),.9,BLACK,28),(-1.7,2.8,.8),rx(np.pi/2))]),
 'r_dial':join([xf(ext(sbox(.95,-1.85,3.85,-.75),0,.08,PAPER),(0,2.8,1.1),rx(np.pi/2))]+[b2(1.1+i*.2,1.12+i*.2,3.8,4.1 if i%4 else 4.4,1.18,1.2,INKFLAT) for i in range(14)]+[b2(2.36,2.44,3.6,4.6,1.2,1.24,BLACK)]),
 'r_knob':join([cyl((3.0,1.5,1.4),(3.0,1.5,2.1),.75,PAPER,36),cyl((3.0,1.5,2.1),(3.0,1.5,2.25),.55,BLACK,36),b2(2.96,3.04,1.6,2.0,2.25,2.27,FLAT)]),
 'r_knob2':join([cyl((1.4,1.5,1.4),(1.4,1.5,1.9),.42,PAPER,28),cyl((1.4,1.5,1.9),(1.4,1.5,2.0),.30,BLACK,28)]),
 'r_board':join([b2(-.2,4.1,.4,4.9,-.6,-.5,GREY)]+[cyl((.4+i*.8,.8+j*1.1,-.5),(.4+i*.8,.8+j*1.1,-.5+r.uniform(.2,.7)),r.uniform(.1,.28),r.choice([PAPER,BLACK]),14) for i in range(5) for j in range(4)]+[tube([(.2,4.6,-.45),(1.4,4.6,-.3),(1.5,2.2,-.3),(3.9,2.2,-.45)],.03,BLACK,5)]),
 'r_batt':join([cyl((-3.6+i*1.2,.9,-1.1),(-3.6+i*1.2,3.3,-1.1),.45,[PAPER,GREY][i%2],24) for i in range(3)]+[cyl((-3.6+i*1.2,3.3,-1.1),(-3.6+i*1.2,3.45,-1.1),.16,BLACK,14) for i in range(3)]),
 'r_ant':join([cyl((3.9,5.6,-.8),(3.9,7.6,-.8),.10,GREY,12),cyl((3.9,7.6,-.8),(3.9,9.6,-.8),.07,PAPER,12),cyl((3.9,9.6,-.8),(3.9,11.4,-.8),.045,GREY,12),cyl((3.9,11.4,-.8),(3.9,11.6,-.8),.09,BLACK,12)])}
def shell(w,dp,cv,t,n=14): # 彎板
    x=np.linspace(-w/2,w/2,n); a=[(p,cv*(2*p/w)**2) for p in x]; q=Polygon(a+[(p,y+t) for p,y in a[::-1]]); return ext(q,-dp/2,dp/2,PAPER,R=rx(np.pi/2)@rz(np.pi),bottom=True)
CH={'c_seat':xf(shell(5,4.6,.5,.22),(0,4.0,0)),'c_back':xf(shell(5,2.4,.7,.22),(0,8.2,-2.4),rx(np.pi/2-.2)),
 'c_legs':join([bar((x*1.6,3.8,z*1.4),(x*2.3,0,z*2.2),.24,BLACK) for x in (-1,1) for z in (-1,1)]+[cyl((x*2.3,0,z*2.2),(x*2.3,.15,z*2.2),.26,GREY,14) for x in (-1,1) for z in (-1,1)]),
 'c_x':join([bar((-1.6,3.7,-1.4),(1.6,3.7,1.4),.2,BLACK),bar((-1.6,3.7,1.4),(1.6,3.7,-1.4),.2,BLACK),b2(-.5,.5,3.6,3.85,-.5,.5,GREY)]),
 'c_spine':join([tube([(x,3.8,.6),(x,3.7,-1.8),(x,4.4,-2.5),(x,8.6,-2.9)],.13,BLACK,8) for x in (-.7,.7)]),
 'c_screw':join([cyl((x,4.6,z),(x,5.0,z),.14,GREY,10) for x in (-.7,.7) for z in (-.8,.8)]+[cyl((x,5.0,z),(x,5.12,z),.28,BLACK,6) for x in (-.7,.7) for z in (-.8,.8)])}
LP={'l_base':join([lathe([(0,0),(2,0),(2,.3),(1.7,.5),(.35,.6),(.35,1),(0,1)],40,BLACK)]),'l_arm1':join([bar((0,1,z),(-2.6,6,z),.16,GREY) for z in (-.3,.3)]),'l_arm2':join([bar((-2.6,6,z),(2.4,9.6,z),.16,PAPER) for z in (-.22,.22)]),
 'l_joint':join([cyl((-2.6,6,-.5),(-2.6,6,.5),.4,BLACK,24),cyl((0,1,-.5),(0,1,.5),.35,BLACK,24),cyl((2.4,9.6,-.4),(2.4,9.6,.4),.3,BLACK,20)]),
 'l_spring':tube([(-.3-1.6*t+.22*np.cos(t*60),1.6+3.1*t,.22*np.sin(t*60)) for t in np.linspace(0,1,110)],.05,BLACK,5),
 'l_shade':xf(lathe([(.35,.5),(.5,.5),(.6,0),(2.2,-2.2),(2.1,-2.2),(.5,-.05),(.35,.1)],44,PAPER),(2.7,9.4,0),rz(.45)),'l_bulb':xf(join([lathe([(0,-.5),(.3,-.5),(.3,-.1),(.28,-.1),(.3,-.5),(.62,-1.1),(.66,-1.4),(.45,-1.8),(0,-1.95)],28,FLAT),lathe([(.31,-.5),(.34,-.44),(.31,-.38),(.34,-.32),(.31,-.26),(.34,-.2),(.31,-.1)],20,BLACK)]),(2.7,9.4,0),rz(.45))}
CK={'k_case':ring(2.4,2.7,0,1,PAPER,56),'k_face':join([cyl((0,.2,0),(0,.3,0),2.4,PAPER,56)]+[xf(b2(-.05,.05,.3,.32,1.85,2.25 if i%3 else 1.6,INKFLAT),R=ry(i*np.pi/6)) for i in range(12)]),'k_h1':b2(-.1,.1,.42,.48,-1.2,.3,BLACK),'k_h2':b2(-.06,.06,.52,.58,-.3,1.8,BLACK),'k_glass':ring(2.2,2.5,.95,1.1,BLACK,56)}
def gear(n,R0,h,ink=GREY,hub=.3,spokes=5):
    p=[]; 
    for i in range(n*4): a=i/(n*4)*2*np.pi; q=R0*(1.0 if i%4 in (0,1) else .90); p.append((np.cos(a)*q,np.sin(a)*q))
    g=Polygon(p); g=g.difference(Point(0,0).buffer(R0*.76,24)); g=g.union(Point(0,0).buffer(R0*hub,16)); 
    for i in range(spokes): a=i/spokes*2*np.pi; g=g.union(LineString([(0,0),(np.cos(a)*R0*.8,np.sin(a)*R0*.8)]).buffer(R0*.06))
    return ext(g.difference(Point(0,0).buffer(R0*.1,10)),0,h,ink,PAPER if ink!=BLACK else BLACK,bottom=True)
CK['k_gear']=join([xf(gear(24,1.3,.18),(-.6,-.7,.3)),xf(gear(16,.8,.18,BLACK),(1.1,-.9,-.5))])
for g in (RAD,CH,LP,CK):
    for k,m in g.items(): add(k,m)
# ---- 3 減法走廊：九片牆，元素越來越少。面板 6 寬 9 高，正面 +z
def panel(k):
    ms=[b2(-2.9,2.9,0,9,-.25,.25,PAPER),b2(-3,3,-.1,.25,-.4,.45,BLACK)]; f=lambda g,h=.08,ink=BLACK: ext(af.intersection if 0 else g.intersection(sbox(-2.7,-8.8,2.7,-.4)),0,h,ink,INKFLAT,rx(np.pi/2),(0,0,.25))
    dots=unary_union([Point(-2.6+i*.36,-.6-j*.36).buffer(.085,3) for i in range(15) for j in range(23) if (i+j)%2]); hat=unary_union([LineString([(-9+i*.5,0),(i*.5,-9)]).buffer(.05) for i in range(26)]); gx=unary_union([sbox(-2.7+i*.9-.05,-9,-2.7+i*.9+.05,0) for i in range(7)]+[sbox(-3,-i*.9-.05,3,-i*.9+.05) for i in range(11)]); big=unary_union([Point(-.6,-5.6).buffer(1.9,32),af.rotate(sbox(-1,-3.2,2.4,-1.2),18)]); tri=Polygon([(-2.4,-.9),(2.2,-.9),(-.3,-4.2)]); wave=unary_union([LineString([(-3+t*.1,-7.4-i*.3+.18*np.sin(t*.5+i)) for t in range(61)]).buffer(.055) for i in range(5)])
    if k<=0: ms.append(f(dots.difference(big.buffer(.15)),.05))
    if k<=1: ms.append(f(hat.difference(big.buffer(.15)),.04))
    if k<=2: ms.append(f(wave.difference(big.buffer(.12)),.07))
    if k<=3: ms.append(f(gx.difference(big.buffer(.1)),.06))
    if k<=4: ms.append(f(tri.difference(big),.12))
    if k<=5: ms.append(f(af.rotate(sbox(-1,-3.2,2.4,-1.2),18),.18))
    if k<=6: ms.append(f(Point(-.6,-5.6).buffer(1.9,32).difference(Point(-.6,-5.6).buffer(1.2,24)),.24))
    ms.append(f(Point(-.6,-5.6).buffer(.42 if k>6 else .7,24),.3)); return join(ms)
for k in range(9): add(f'pn{k}',panel(k))
def heap(): # 被掃成一堆的線條
    ms=[]
    for i in range(150):
        a=r.rand()*6.28; q=abs(r.normal())*1.7; y=max(.06,1.5*np.exp(-q*q/3)*r.uniform(.3,1)); d=ry(r.rand()*6.28)@np.array((1,r.normal()*.25,0))*r.uniform(.5,1.5); p=np.array((np.cos(a)*q,y,np.sin(a)*q)); ms.append(bar(p-d,p+d,.07,BLACK if i%4 else GREY))
    for i in range(26): a=r.rand()*6.28; q=r.uniform(.6,3); ms.append(cyl((np.cos(a)*q,0,np.sin(a)*q),(np.cos(a)*q,.06,np.sin(a)*q),r.uniform(.08,.3),BLACK,12))
    return join(ms)
add('heap',heap())
add('broom',join([bar((0,.7,0),(.5,4.2,-.4),.09,PAPER),b2(-.7,.7,.5,.75,-.14,.14,BLACK)]+[bar((-.65+i*.07,.5,0),(-.75+i*.08,0,.1*np.sin(i)),.03,GREY) for i in range(20)]))
# ---- 4 鑄字機（高 30）
def cframe():
    ms=[b2(-9,9,0,1.2,-5,5,BLACK),b2(-8.4,8.4,1.2,2,-4.4,4.4,GREY)]
    for x in (-7,7):
        for z in (-3.4,3.4): ms.append(b2(x-.5,x+.5,2,22,z-.5,z+.5,PAPER)); ms+=[b2(x-.75,x+.75,2,2.6,z-.75,z+.75,BLACK)]
    for y in (9,16,22):
        for z in (-3.4,3.4): ms.append(b2(-7.6,7.6,y,y+.7,z-.4,z+.4,BLACK if y==22 else PAPER))
        for x in (-7,7): ms.append(b2(x-.4,x+.4,y,y+.7,-3.4,3.4,PAPER))
    for z in (-3.4,3.4): ms+=[bar((-6.5,9.7,z),(6.5,16,z),.3,GREY),bar((6.5,9.7,z),(-6.5,16,z),.3,GREY)]
    ms+=[cyl((x,y,3.8),(x,y,4.0),.16,BLACK,8) for x in (-7,7) for y in np.arange(3.2,22,1.2)]
    ms+=[b2(-8,2,8.6,9,3.8,6.6,PAPER)]+[bar((x,9,6.5),(x,10.1,6.5),.08,BLACK) for x in np.arange(-8,2.1,1.25)]+[bar((-8,10.1,6.5),(2,10.1,6.5),.09,BLACK)] # 走道
    for i in range(20): ms+=[bar((-9.0,.6+i*.42,5.2),(-8.2,.6+i*.42,5.2),.07,BLACK)]
    ms+=[bar((-9,0,5.2),(-9,10,5.2),.12,BLACK),bar((-8.2,0,5.2),(-8.2,10,5.2),.12,BLACK)]
    return join(ms)
add('m_frame',cframe())
def mag(): # 斜置的字模匣
    ms=[b2(-6,6,0,.7,-4.5,4.5,PAPER),b2(-6.3,6.3,-.4,0,-4.8,4.8,BLACK)]+[b2(-5.7+i*.38,-5.55+i*.38,.7,.82,-4.3,4.3,GREY) for i in range(31)]; 
    for i in range(31): z=r.uniform(-4,2); ms.append(b2(-5.8+i*.38,-5.46+i*.38,.7,1.0,z,z+r.uniform(.5,2),BLACK))
    return join(ms)
add('m_mag',xf(mag(),(0,25.2,-.5),rx(.55)))
def keyb():
    ms=[b2(-3.4,3.4,0,3.4,-1,1,PAPER),bx((0,3.8,1.6),(3.4,.2,1.4),BLACK,rx(.25))]
    for j in range(6):
        for i in range(15): ms.append(xf(cyl((0,0,0),(0,.22,0),.15,PAPER if (i+j)%5 else GREY,12),(-3.0+i*.43,4.14-j*.105,.55+j*.42),rx(.25)))
    return join(ms+[b2(-2.6,2.6,4.6,6.4,-.3,-.1,PAPER)]+[b2(-2.2,-2.2+r.uniform(1.5,4.2),6.0-i*.24,6.06-i*.24,-.1,-.08,INKFLAT) for i in range(6)])
add('m_key',keyb())
add('m_pot',join([lathe([(0,0),(2.4,0),(2.9,1),(3.1,3.4),(3.4,3.4),(3.4,3.8),(2.7,3.8),(2.6,1.2),(0,1.0)],40,BLACK),cyl((3,.9,0),(5.2,.5,0),.4,GREY,16)]+[bar((np.cos(a)*2.2,0,np.sin(a)*2.2),(np.cos(a)*2.8,-2.4,np.sin(a)*2.8),.3,GREY) for a in np.arange(4)*np.pi/2+.7]+[xf(lathe([(0,-1.6),(.25,-1.2),(.12,-.8),(0,-.3)],10,FLAT),(np.cos(a)*1.2,-.1,np.sin(a)*1.2)) for a in np.arange(7)*.9]))
add('m_melt',lathe([(0,3.0),(2.62,3.0)],40,GREY))
add('m_wheel',xf(join([gear(40,5,.6,BLACK,.2,6),ring(3.4,4.0,-.1,.7,GREY,48)]),R=rx(np.pi/2)))
add('m_gear',xf(gear(20,2.5,.5,GREY,.3,4),R=rx(np.pi/2)))
add('m_rod',join([b2(0,1,-.018,.018,-.03,.03,PAPER)]))
add('m_pin',join([cyl((0,0,-.4),(0,0,.4),.42,BLACK,20),cyl((0,0,.4),(0,0,.55),.24,PAPER,14)]))
add('m_ram',join([b2(-1.6,1.6,-1.2,1.2,-1.4,1.4,PAPER),b2(-1.9,1.9,-1.6,-1.2,-1.7,1.7,BLACK),b2(-1.9,1.9,1.2,1.5,-1.7,1.7,GREY),cyl((0,-1.6,0),(0,-3.4,0),.6,GREY,20),b2(-1.2,1.2,-.5,.5,1.4,1.5,HATCH)]))
def slug(s,f='song'): # 一整行鉛字條
    g=mir(text(s,1.0,f,.04,'c',.02)); a,b,c,d=g.bounds; return join([b2(-3.4,3.4,0,1.7,-.62,.62,PAPER),b2(-3.4,3.4,.5,.62,.62,.66,BLACK),b2(-3.4,3.4,1.0,1.12,.62,.66,BLACK),ext(af.translate(g,-(a+c)/2,-(b+d)/2),1.7,1.95,GREY,BLACK)])
for i,(s,f) in enumerate([('少即是多','song'),('Typography','bodoni'),('形隨機能','sans'),('Grid 9pt','sans'),('一字一格','song')]): add(f'sl{i}',slug(s,f))
def conv(n=36): # 輸送線，沿 x 長 36
    ms=[b2(-18,18,1.9,2.4,z-.12,z+.12,BLACK) for z in (-1.3,1.3)]+[cyl((x,2.15,-1.2),(x,2.15,1.2),.22,PAPER,14) for x in np.arange(-17.6,18,.8)]+[b2(x-.16,x+.16,0,1.9,z-.16,z+.16,GREY) for x in (-16,-8,0,8,16) for z in (-1.3,1.3)]+[bar((x,.4,-1.3),(x,1.7,1.3),.12,BLACK) for x in (-16,-8,0,8,16)]; return join(ms)
add('conv',conv()); add('chute',join([bx((0,0,0),(1.5,.1,6),PAPER,rx(-.5)),bx((-1.5,.3,0),(.1,.4,6),BLACK,rx(-.5)),bx((1.5,.3,0),(.1,.4,6),BLACK,rx(-.5))]))
# ---- 5 放大十倍：六層，每層半徑 1（中心那個點就是下一層）
def pw_disc(): return [cyl((0,-.02,0),(0,0,0),1,PAPER,96),ring(.985,1.0,0,.006,INKFLAT,96)]+[xf(b2(-.0015,.0015,0,.004,.93,.985 if i%5 else .985,INKFLAT),R=ry(i*np.pi/36)) for i in range(72)]
def mat_(s): # 野餐墊
    n=8; ms=[b2(-s,s,0,s*.02,-s,s,PAPER)]
    for i in range(n):
        for j in range(n):
            if (i+j)%2: ms.append(b2(-s+2*s*i/n,-s+2*s*(i+1)/n,s*.02,s*.026,-s+2*s*j/n,-s+2*s*(j+1)/n,INKFLAT))
    return ms+[b2(s*x0,s*x1,s*.02,s*.09,s*z0,s*z1,k) for x0,x1,z0,z1,k in ((-.7,-.3,-.6,-.1,BLACK),(-.66,-.34,-.56,-.14,PAPER))]+[xf(lathe([(0,0),(.3,0),(.42,.08),(.38,.08),(.28,.03),(0,.03)],24,PAPER),(s*.45,s*.026,s*.3),s=s),xf(lathe([(0,.0),(.12,.0),(.14,.22),(.12,.22),(.1,.04),(0,.04)],16,BLACK),(-s*.2,s*.026,s*.55),s=s),bx((s*.45,s*.2,-s*.5),(s*.28,s*.17,s*.2),HATCH),tube([(s*(.45+.28*np.cos(a)),s*(.37+.3*np.sin(a)),-s*.5) for a in np.linspace(0,np.pi,14)],s*.02,BLACK,6)]
def pw0(): return join(pw_disc()+mat_(.34)+[b2(-.1,.1,.0,.012,.45,.75,PAPER),b2(-.09,.09,.012,.016,.46,.74,GREY),cyl((.5,.012,.5),(.75,.012,.62),.012,BLACK,8)]+[xf(cyl((0,0,0),(0,.05,0),.05,BLACK if i%2 else PAPER,16),(.55*np.cos(i*.7+2),0,.55*np.sin(i*.7+2))) for i in range(5)])
def pw1(): # 公園
    ms=pw_disc()+mat_(.034)+[ring(.30,.42,0,.004,GREY,64),b2(-.98,-.36,0,.004,-.05,.05,GREY)]
    for i in range(46):
        a=r.rand()*6.28; q=np.sqrt(r.uniform(.24,.9)); h=r.uniform(.07,.16); x,z=q*np.cos(a),q*np.sin(a)
        if abs(z)<.09 and x<0: continue
        ms+=[bar((x,0,z),(x,h*.5,z),.008,BLACK),xf(lathe([(0,0),(.5,.12),(.62,.5),(.42,.86),(0,1)],12,[GREY,PAPER,HATCH][i%3]),(x,h*.4,z),s=h*.8)]
    for x,z in ((.16,.1),(-.15,.16),(.05,-.2)): ms+=[b2(x-.05,x+.05,.02,.026,z-.012,z+.012,BLACK),b2(x-.045,x-.038,0,.02,z-.01,z+.01,BLACK),b2(x+.038,x+.045,0,.02,z-.01,z+.01,BLACK)]
    return join(ms)
def pw2(): # 城市
    ms=pw_disc()+[b2(-.1,.1,0,.004,-.1,.1,GREY)]+mat_(.0034)
    for i in range(-8,9):
        for j in range(-8,9):
            x,z=i*.115,j*.115
            if np.hypot(x,z)>.92 or (abs(i)<1 and abs(j)<1): continue
            h=r.uniform(.04,.12)+.30*np.exp(-((x-.35)**2+(z+.4)**2)*14)*r.uniform(.5,1.3); k=r.choice([PAPER,PAPER,PAPER,GREY,BLACK]); w=r.uniform(.034,.047); ms.append(b2(x-w,x+w,0,h,z-w,z+w,k))
            if h>.1: ms.append(b2(x-w*.6,x+w*.6,h,h+.02,z-w*.6,z+w*.6,k)); ms+=[b2(x-w-.001,x+w+.001,y,y+.004,z-w-.001,z+w+.001,BLACK if k!=BLACK else FLAT) for y in np.arange(.02,h-.01,.028)]
            else: ms.append(b2(x-w*.3,x+w*.1,h,h+.012,z-w*.4,z+w*.2,GREY))
    return join(ms)
def coast(sd,q0,n=90): rs=np.random.RandomState(sd); a=np.linspace(0,2*np.pi,n,endpoint=False); q=q0*(1+sum(rs.uniform(.03,.16)/(k**.5)*np.sin(a*k+rs.rand()*6.28) for k in range(2,12))); return Polygon(np.c_[np.cos(a)*q,np.sin(a)*q]).buffer(0)
def pw3(): # 海岸：等高線疊起來的陸地
    ms=pw_disc(); base=af.translate(coast(3,.6),-.12,-.1).intersection(Point(0,0).buffer(.97,48))
    for i in range(7): g=base.buffer(-.055*i); ms.append(ext(g,.016*i,.016*(i+1),GREY if i%2 else PAPER))
    for k in range(1,7): e=base.buffer(.035*k+.004*k*k); e=e.difference(e.buffer(-.004)).intersection(Point(0,0).buffer(.97,48)); ms.append(ext(e,0,.002,INKFLAT))
    ms+=[b2(-.012,.012,.11,.114,-.012,.012,BLACK),cyl((.52,0,.42),(.52,.09,.42),.014,PAPER,12,.009),cyl((.52,.09,.42),(.52,.11,.42),.012,BLACK,12)]+[xf(ext(Polygon([(-1,0),(-.6,.3),(.8,.3),(1.2,0),(.8,-.3),(-.6,-.3)]),0,.3,BLACK),(x,0,z),ry(a),s=.03) for x,z,a in ((.7,-.3,.4),(.62,.62,2),(-.5,.75,1),(.2,.86,3))]
    return join(ms)
def pw4(): # 星球：經緯與網點
    m=lathe([(np.sin(t)*.62,-np.cos(t)*.62) for t in np.linspace(0,np.pi,25)],48,PAPER); ms=pw_disc()+[xf(m,(0,.66,0))]
    for g in range(6): 
        c=coast(20+g,.22,40); la=r.uniform(-.7,.8); lo_=g*1.05+.3; q=np.array(c.exterior.coords)[:-1]; ph=q[:,1]+la; th=q[:,0]/np.cos(la)+lo_; V=np.c_[np.cos(ph)*np.cos(th),np.sin(ph),np.cos(ph)*np.sin(th)]*.626; ce=V.mean(0); ce*=.63/np.linalg.norm(ce); n=len(V); A=np.vstack([V,V*.5+ce*.5,ce]); A[n:2*n]*=(.63/np.linalg.norm(A[n:2*n],axis=1))[:,None]; i=np.arange(n); j=(i+1)%n; ms.append(xf(_m(A,np.concatenate([np.c_[i,j,i+n],np.c_[j,j+n,i+n],np.c_[i+n,j+n,np.full(n,2*n)]]),A,BLACK),(0,.66,0)))
    ms+=[xf(ring(.78,.90,-.004,.004,GREY,72),(0,.66,0),rz(.35)),xf(ring(.93,.95,-.004,.004,BLACK,72),(0,.66,0),rz(.35)),cyl((0,0,0),(0,.05,0),.16,BLACK,32)]; return join(ms)
def pw5(): # 星圖：軌道，正中是一個點
    ms=pw_disc()+[ring(q-.003,q+.003,0,.004,INKFLAT,96) for q in (.2,.34,.5,.68,.86)]+[xf(lathe([(np.sin(t),1-np.cos(t)) for t in np.linspace(0,np.pi,13)],24,k),(q*np.cos(a),0,q*np.sin(a)),s=s) for q,a,s,k in ((.2,1,.02,BLACK),(.34,3.6,.034,GREY),(.5,5.2,.04,PAPER),(.68,2.2,.07,HATCH),(.86,.3,.05,BLACK))]+[lathe([(np.sin(t)*.07,.07-np.cos(t)*.07) for t in np.linspace(0,np.pi,17)],28,BLACK)]
    for i in range(90): a=r.rand()*6.28; q=np.sqrt(r.uniform(.03,.9)); s=r.choice([.004,.006,.01]); ms.append(b2(q*np.cos(a)-s,q*np.cos(a)+s,0,.003,q*np.sin(a)-s,q*np.sin(a)+s,INKFLAT))
    return join(ms)
for i,f in enumerate((pw0,pw1,pw2,pw3,pw4,pw5)): add(f'pw{i}',f())
# ---- 6 幾何劇場
def stage(): return join([cyl((0,0,0),(0,.8,0),14,PAPER,96),ring(13.6,14.2,.8,1.0,BLACK,96),ring(9.2,9.4,.8,.83,INKFLAT,72)]+[xf(b2(-.08,.08,.8,.83,9.4,13.6,INKFLAT),R=ry(i*np.pi/12)) for i in range(24)]+[xf(b2(-1.2,1.2,0,.4,14,15,GREY),R=ry(a)) for a in (.4,2.5,4.6)])
add('g_stage',stage()); add('g_turn',join([cyl((0,0,0),(0,.5,0),3.6,BLACK,56),cyl((0,.5,0),(0,.62,0),3.2,PAPER,56)]+[xf(b2(-.05,.05,.62,.64,.3,3,INKFLAT),R=ry(i*np.pi/8)) for i in range(16)]))
def plug(n=48): # 從三個方向看分別是圓、方、三角的那個塞子：圓柱用兩個斜面切成楔形
    a=np.linspace(0,2*np.pi,n,endpoint=False); x,z=np.cos(a),np.sin(a); top=2*(1-np.abs(z)); V=[];N=[];Fc=[]
    for i in range(n): j=(i+1)%n; o=len(V); V+=[(x[i],0,z[i]),(x[j],0,z[j]),(x[j],top[j],z[j]),(x[i],top[i],z[i])]; N+=[(x[i],0,z[i]),(x[j],0,z[j]),(x[j],0,z[j]),(x[i],0,z[i])]; Fc+=[(o,o+1,o+2),(o,o+2,o+3)]
    for s in (1,-1): i=[k for k in range(n) if s*z[k]>=-1e-9]; i.sort(key=lambda k:x[k]); o=len(V); V+=[(x[k],top[k],z[k]) for k in i]+[(x[k],2,0) for k in i]; N+=[(0,1,2*s)]*(2*len(i)); m=len(i); Fc+=[t for q in range(m-1) for t in ((o+q,o+q+1,o+m+q),(o+q+1,o+m+q+1,o+m+q))]
    return _m(V,Fc,N,GREY)
add('g_plug',plug()); add('g_ball',lathe([(np.sin(t),1-np.cos(t)) for t in np.linspace(0,np.pi,21)],36,PAPER)); add('g_cube',b2(-1,1,0,2,-1,1,PAPER)); add('g_cone',lathe([(0,0),(1,0),(0,2)],40,PAPER)); add('g_cyl',cyl((0,0,0),(0,2,0),1,PAPER,40)); add('g_tri',ext(Polygon([(-1,0),(1,0),(0,-1.732)]),-1,1,BLACK,R=rx(np.pi/2),bottom=True)); add('g_disc',xf(cyl((0,-.14,0),(0,.14,0),1,BLACK,48),(0,1,0),rx(np.pi/2))); add('g_ring',xf(ring(.72,1,-.14,.14,HATCH,48),(0,1,0),rx(np.pi/2)))
def pros(): # 台口與後台
    ms=[b2(-15,-12.6,0,20,-1,1,PAPER),b2(12.6,15,0,20,-1,1,PAPER),b2(-15,15,20,22.4,-1,1,BLACK),b2(-15.6,15.6,22.4,23,-1.4,1.4,GREY)]+[b2(x-.6,x+.6,0,20,1,1.3,HATCH) for x in (-13.8,13.8)]
    for s in (-1,1):
        for i in range(9): x=s*(12.2-i*.62); ms.append(xf(lathe([(.42,0),(.42,1)],8,GREY if i%2 else PAPER,0,2*np.pi),(x,.4,-.2),s=(1,19.4,1)))
    ms+=[bar((x,21.5,-.9),(x,14.5+3*np.sin(x),-3.4),.06,BLACK) for x in np.arange(-10,11,4)]+[xf(cyl((0,0,0),(0,-1.2,0),.5,BLACK,16,.75),(x,14.5+3*np.sin(x),-3.4),rx(-.5)) for x in np.arange(-10,11,4)]
    return join(ms)
add('g_pros',pros())
def costume(k): # 掛著的三件戲服：同尺寸，形狀不同
    ms=[bar((-1.1,0,0),(1.1,0,0),.1,BLACK),tube([(0,0,0),(0,.5,0),(.25,.75,0),(.5,.5,0)],.05,BLACK,6)]
    if k==0: ms+=[xf(lathe([(np.sin(t)*1.9,-np.cos(t)*1.9) for t in np.linspace(.15,np.pi-.15,19)],36,PAPER),(0,-2.6,0))]+[ring(1.90*np.sin(t),1.90*np.sin(t)+.08,-2.6-1.9*np.cos(t)-.05,-2.6-1.9*np.cos(t)+.05,BLACK,36) for t in (.8,1.57,2.3)]
    if k==1: ms+=[b2(-1.9,1.9,-4.5,-.7,-1.1,1.1,HATCH),b2(-2,2,-2.7,-2.5,-1.2,1.2,BLACK)]
    if k==2: ms+=[lathe([(.3,-.4),(2.1,-4.5),(1.95,-4.5),(.2,-.5)],36,GREY)]+[ring(q*.98,q*1.04,y-.05,y+.05,BLACK,36) for q,y in ((.9,-1.8),(1.55,-3.2),(2.08,-4.4))]
    return join(ms+[b2(-.35,.35,-5.2,-4.8,.0,.04,FLAT),bar((0,-4.5,.02),(0,-4.8,.02),.03,BLACK)])
for k in range(3): add(f'g_cos{k}',costume(k))
add('g_rail',join([bar((-9,9,0),(9,9,0),.24,BLACK)]+[bar((x,0,z),(x,9,0),.2,BLACK) for x in (-8.6,8.6) for z in (-1.8,1.8)]+[b2(x-.5,x+.5,0,.2,-2.2,2.2,GREY) for x in (-8.6,8.6)]))
# ---- 7 裝訂橋：書頁（12 段，著色器彎曲）、書帖、針
def page():
    n=16; ms=[]; x=np.linspace(0,1,n+1)
    V=[];N=[];Fc=[]
    for y,s in ((.012,1),(0,-1)):
        o=len(V); V+=[(p,y,z) for p in x for z in (-.5,.5)]; N+=[(0,s,0)]*(2*n+2); Fc+=[t for i in range(n) for t in ((o+2*i,o+2*i+1,o+2*i+2),(o+2*i+1,o+2*i+3,o+2*i+2))]
    ms.append(_m(V,Fc,N,PAPER))
    for z0 in (-.40,-.13,.14):
        for j in range(3): 
            for i in range(9): 
                if i==8 and j==2: continue
                ms.append(b2(.12+i*.088,.16+i*.088,.012,.0125,z0+j*.075,z0+j*.075+.045,INKFLAT))
    return join(ms)
add('b_page',page()); add('b_sig',join([b2(-3.2,3.2,i*.16,i*.16+.13,-2.2+.03*(i%3),2.2-.02*(i%2),PAPER if i%3 else GREY) for i in range(9)]+[cyl((-3.2,.72,z),(-3.32,.72,z),.7,BLACK,8) for z in ()]+[b2(-3.26,-3.2,0,1.42,z-.08,z+.08,BLACK) for z in (-1.4,-.5,.5,1.4)]))
add('b_needle',join([cyl((0,0,0),(0,9,0),.26,GREY,16,.02),ring(.0,.0,0,0,GREY,3) if 0 else tube([(.3*np.cos(a),-1+1.1*np.sin(a),0) for a in np.linspace(0,2*np.pi,21)],.13,GREY,8)]))
add('b_press',join([b2(-6,6,0,1,-4,4,BLACK),b2(-6,6,4.6,5.4,-4,4,PAPER),b2(-7,7,11,12.4,-1,1,BLACK)]+[b2(x-.5,x+.5,1,11,-.7,.7,GREY) for x in (-6.2,6.2)]+[cyl((0,5.4,0),(0,14,0),.6,PAPER,20)]+[ring(.62,.78,y,y+.18,BLACK,20) for y in np.arange(5.6,13.6,.5)]+[bar((-4,14,0),(4,14,0),.36,BLACK)]+[xf(lathe([(np.sin(t)*.6,-np.cos(t)*.6) for t in np.linspace(0,np.pi,11)],16,GREY),(x,14,0)) for x in (-4,4)]+[b2(-4.6+.1*(i%2),4.6-.08*(i%3),1+i*.4,1.34+i*.4,-3+.06*(i%3),3,PAPER if i%2 else GREY) for i in range(9)]))
add('b_strip',(lambda n: _m([p for i in range(n+1) for p in ((i/n,0,-.5),(i/n,0,.5))],[t for i in range(n) for t in ((2*i,2*i+1,2*i+2),(2*i+1,2*i+3,2*i+2))],[(0,1,0)]*(2*n+2),PAPER))(40))
# ---- 8 新字母：每個字是一筆畫的折線，三個階段：曲線→斜線→只剩水平垂直
A8={'A':[[(0,1),(.5,0),(1,1)],[(.18,.64),(.82,.64)]],'B':[[(0,1),(0,0),('a',.1,0,.62,.24,.48),(0,.48)],[(0,.48),('a',.2,.48,.78,.74,1),(0,1)]],'C':[[('c',.95,.2,.5,.5,.5,-40,-320)]],'D':[[(0,0),(0,1),('c',0,0,.3,.5,.5,90,-90),(0,0)]],'E':[[(1,0),(0,0),(0,1),(1,1)],[(0,.5),(.8,.5)]],'G':[[('c',0,0,.5,.5,.5,-40,-360),(.55,.5)]],'K':[[(0,0),(0,1)],[(.95,0),(0,.55)],[(.3,.4),(1,1)]],'M':[[(0,1),(0,0),(.5,.6),(1,0),(1,1)]],'N':[[(0,1),(0,0),(1,1),(1,0)]],'O':[[('c',0,0,.5,.5,.5,0,-360)]],'P':[[(0,1),(0,0),('c',0,0,.62,.28,.28,-90,90),(0,.56)]],'Q':[[('c',0,0,.5,.5,.5,0,-360)],[(.6,.65),(1,1)]],'R':[[(0,1),(0,0),('c',0,0,.62,.27,.27,-90,90),(0,.54)],[(.45,.54),(1,1)]],'S':[[('c',0,0,.5,.27,.27,-30,-270),('c',0,0,.5,.74,.26,-90,150)]],'T':[[(0,0),(1,0)],[(.5,0),(.5,1)]],'U':[[(0,0),('c',0,0,.5,.5,.5,180,0),(1,0)]],'V':[[(0,0),(.5,1),(1,0)]],'W':[[(0,0),(.25,1),(.5,.3),(.75,1),(1,0)]],'X':[[(0,0),(1,1)],[(1,0),(0,1)]],'Z':[[(0,0),(1,0),(0,1),(1,1)]]}
def stroke(s):
    P=[]
    for p in s:
        if p[0]=='c': _,_,_,cx,cy,q,a0,a1=p; P+=[(cx+q*np.cos(a*D),cy+q*np.sin(a*D)) for a in np.linspace(a0,a1,20)]
        elif p[0]=='a': _,x0,y0,x1,ym,y1=p; q=(y1-y0)/2; P+=[(x1-q+q*np.cos(a),(y0+y1)/2+q*np.sin(a)) for a in np.linspace(-np.pi/2,np.pi/2,14)]
        else: P.append(p)
    return np.array(P,float)
def resample(P,n): d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,d[-1],n); return np.c_[np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])]
def diag(P,n): # 曲線換成 45 度的折線
    k=8; q=np.round(resample(P,k)*4)/4; return resample(q,n)
def ortho(P,n): # 只剩水平與垂直
    q=np.round(resample(P,7)*2)/2; o=[q[0]]
    for i in range(1,len(q)):
        a,b=o[-1],q[i]
        if abs(a[0]-b[0])>1e-6 and abs(a[1]-b[1])>1e-6: o.append(np.array((b[0],a[1]) if i%2 else (a[0],b[1])))
        o.append(b)
    o=[p for i,p in enumerate(o) if i==0 or np.linalg.norm(p-o[i-1])>1e-6]; return resample(np.array(o),n) if len(o)>1 else np.repeat([o[0]],n,0)
AL=[]
for ch,ss in A8.items():
    st=[]
    for s in ss: Q=stroke(s); st.append([np.round(f(Q,24),3).tolist() for f in (resample,diag,ortho)])
    AL.append(st)
json.dump(AL,open('/tmp/w3/alpha.json','w'),separators=(',',':'))
add('a_nail',join([cyl((0,0,-.4),(0,0,1.6),.12,GREY,12),cyl((0,0,1.6),(0,0,1.8),.42,BLACK,20)]))
add('a_wall',join([b2(-28,28,0,32,-1.2,0,PAPER),b2(-28.6,28.6,32,33,-1.6,.4,BLACK)]+[b2(x-.06,x+.06,0,32,0,.05,INKFLAT) for x in np.arange(-28,28.1,8)]+[b2(-28,28,y-.06,y+.06,0,.05,INKFLAT) for y in np.arange(0,32.1,8)]+[bar((x,0,-14),(x,28,-1.4),.7,BLACK) for x in np.arange(-24,25,12)]+[bar((x,14,-7.5),(x,14,-1.2),.4,GREY) for x in np.arange(-24,25,12)]))
# ---- 版面上的字（平的，印在紙上）
NAMES=['落字場','拆解桌','減法走廊','鑄字機','放大十倍','幾何劇場','裝訂橋','新字母']
for i,s in enumerate(NAMES): add(f'tt{i}',join([ext(text(s,4.2,'sans',.02,'l',.01),0,.0,INKFLAT),ext(text(f'3-{i+1:02d}',1.5,'med',0,'l',.02),0,0,INKFLAT,t=(.1,0,2.4)),b2(.1,20,0,.001,3.1,3.2,INKFLAT)]),False)
for i in range(8): add(f'n{i}',ext(af.scale(fit(str(i+1),'sans',.01),1,1),0,0,INKFLAT),False)
def regm(): return join([ext(Point(0,0).buffer(1,24).difference(Point(0,0).buffer(.9,24)),0,0,INKFLAT),b2(-1.5,1.5,0,.001,-.05,.05,INKFLAT),b2(-.05,.05,0,.001,-1.5,1.5,INKFLAT),ext(Point(0,0).buffer(.4,16),0,0,INKFLAT)])
add('reg',regm(),False)
# ---- 作品的底板：黑色色票卡、圓形底、立桿、裁切線
add('card',join([b2(-.66,.66,-.86,.86,-.10,-.04,BLACK),b2(-.70,.70,-.90,.90,-.14,-.10,GREY)]))
add('coin',join([cyl((0,0,-.16),(0,0,-.10),1.02,BLACK,48),cyl((0,0,-.10),(0,0,-.05),.90,FLAT,48)]))
add('pole',join([b2(-.05,.05,0,1,-.05,.05,BLACK)])); add('foot',join([cyl((0,0,0),(0,.16,0),.8,BLACK,32),cyl((0,.16,0),(0,.3,0),.35,PAPER,20)]))
add('crop',join([b2(*(sorted((x*.80,x*1.0))),y*.96-.012,y*.96+.012,0,.01,INKFLAT) for x in (-1,1) for y in (-1,1)]+[b2(x*.76-.012,x*.76+.012,*sorted((y*1.0,y*1.2)),0,.01,INKFLAT) for x in (-1,1) for y in (-1,1)]),False)
add('seg',b2(0,1,-.5,.5,0,1,BLACK),False)
if __name__=='__main__':
    t=time.time(); pickle.dump(P,open('/tmp/w3/props.pkl','wb')); print(len(P),'種',sum(len(m['F']) for m,_ in P.values()),'面',{k:len(m['F']) for k,(m,_) in P.items() if len(m['F'])>4000})
