"""第 7 世界的零件：全部是毛線、棉布、蕾絲做的。單位公尺，底部在 y=0，正面朝 +z。
M 欄是針法（0 平針、.25 羅紋、.5 十字繡、.75 緞面繡、1 毛線本身），S 欄是針目走向的編號"""
import pickle,sys,os; from lib import *; from shapely.geometry import Polygon,Point,box as sb,LineString; from shapely.ops import unary_union as UU; from shapely import affinity as af
LI,LG,CR,MT,WH,DP='#c9b8da','#8e7fa3','#f6efe2','#d9c8b0','#ffffff','#5e5274'; RO,HO,SG,OR='#dcb4c4','#e6cfa0','#b4c0a4','#e58a4a'; P={}; HI=lambda: LOD[0]==1; PI=np.pi
def prop(f): P[f.__name__]=f; return f
def pick(*n):
    def d(f):
        for i,k in enumerate(n): P[k]=(lambda i=i: f(i))
        return f
    return d
at=lambda m,*t: xf(m,t); seg=lambda n: max(5,int(n*LOD[0])); T_=lambda a,b: a if HI() else b; circ=lambda x,y,r,n=24: Point(x,y).buffer(r,n//4)
def pt(m,k): m['M']=np.full(len(m['V']),k,F); return m
KN=lambda m: pt(m,0.); RB=lambda m: pt(m,.25); XS=lambda m: pt(m,.5); ST=lambda m: pt(m,.75); YA=lambda m: pt(m,1.)
def cord(p,r=.05,c=CR,n=None,ply=2,tw=9.): # 麻花繩：兩三股毛線絞在一起，是真的幾何
    Q=np.array(p,float); Q=Q[np.r_[True,np.linalg.norm(np.diff(Q,axis=0),axis=1)>1e-6]]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; l=d[-1]
    if not HI(): return YA(tube(Q[np.unique(np.linspace(0,len(Q)-1,min(len(Q),13)).astype(int))],r*1.25,c,.95,5))
    n=int(min(l/(r*2.2),220)) if n is None else n; s=np.linspace(0,l,max(n,6)); C=np.stack([np.interp(s,d,Q[:,i]) for i in range(3)],1); t=np.gradient(C,axis=0); t/=np.maximum(np.linalg.norm(t,axis=1),1e-9)[:,None]; u=np.cross(t,[.13,.97,.21]); u/=np.maximum(np.linalg.norm(u,axis=1),1e-6)[:,None]; w=np.cross(t,u); o=[]
    for k in range(ply): a=s/(r*tw)*2*PI+k*2*PI/ply; o.append(tube(C+(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w)*r*.62,r*.72,c,.95,5))
    return YA(join(o))
def loops(a,b,h=.10,c=CR,r=.022,drop=(0,-1,0)): # 一排鎖鍊針或流蘇的線圈
    a=np.array(a,float); b=np.array(b,float); l=np.linalg.norm(b-a); n=int(min(max(l/(h*.9),2),80))
    if not HI(): n=max(2,n//3)
    dr=np.array(drop,float); t=(b-a)/l; W=l/n; s=np.linspace(0,1,n*(7 if HI() else 4)+1); ph=s*n*2*PI; p=a+np.outer(s*l,t)+np.outer(np.sin(ph)*W*.30,t)+np.outer((1-np.cos(ph))*.5*h,dr)+np.outer(np.sin(ph)*r*1.2,np.cross(t,dr)); return YA(tube(p,r,c,.95,4))
def fringe(a,b,h=.4,c=CR,r=.018,seed=0,n=None): # 垂下的線頭，長短不一
    rs=np.random.RandomState(seed); a=np.array(a,float); b=np.array(b,float); n=n or int(np.linalg.norm(b-a)/.13); n=n if HI() else max(2,n//4); o=[]
    for i in range(n):
        p=a+(b-a)*(i+rs.rand()*.8)/n; l=h*rs.uniform(.45,1.3); q=[p+np.array([np.sin(k*1.7+i)*.05*l,-l*k/4,np.cos(k*2.1+i)*.05*l])*(1) for k in range(5)]; o.append(tube(q,[r,r,r*.9,r*.8,r*.5],c,.95,4))
    return YA(join(o))
def pad(c,h,col=LI,k=0.,b=None,edge=None,R=None,puff=.06): # 塞了棉花的方塊：面微微鼓起，邊上有滾繩
    h=np.array(h,float); b=min(h.min()*.55,.35) if b is None else b
    if HI():
        n=6; g=beam((0,0,0),h,col,.95,b); m=[g]
    else: m=[beam((0,0,0),h,col,.95,b)]
    pt(m[0],k)
    if edge and HI(): x,y,z=h; m+=[cord([(-x,s*y,z),(x,s*y,z)],edge,CR) for s in (1,-1)]+[cord([(s*x,-y,z),(s*x,y,z)],edge,CR) for s in (1,-1)]
    m=join(m); return xf(m,c,R)
def soft(parts,lo,hi,v,t,k=0.,amp=.012,freq=3.,**q): # 布偶：縫起來、塞滿棉花
    m=solid(parts,lo,hi,T_(v,v*1.9),T_(t,max(90,int(t*.22))),.95,amp=amp,freq=freq,**q); return pt(m,k)
def pipe(p,r,c=CR,k=.25,n=10): return pt(tube(p,r,c,.95,seg(n)),k)
def turn(pr,c,k=0.,n=24): return pt(lathe(pr,seg(n),c,.95,sharp=70),k)
def quilt(w,d,n,m_,cs,t=.3,seed=0,k=0.): # 拼布：一格一格不同顏色，中間鼓起
    rs=np.random.RandomState(seed); o=[]; a,b=w/n,d/m_
    for i in range(n):
        for j in range(m_): o.append(pad((-w/2+(i+.5)*a,0,-d/2+(j+.5)*b),(a/2*1.01,t*rs.uniform(.85,1.1),b/2*1.01),cs[rs.randint(len(cs))],[0,0,.25,.5][rs.randint(4)] if k==0 else k,min(t*.7,a*.2)))
    return join(o)
WC=[LI,CR,MT,LG,'#b9a7cf','#e9dfef']
# ---- 巨構：長桌與兩把椅子
@pick('tabA','tabB')
def _tab(i): # 桌面一段：長 20、寬 14；桌布、蕾絲邊、桌緣滾繩
    m=[KN(beam((0,-.55,0),(7,.55,10.02),MT,.95,.25)),at(quilt(9.0,20.02,3,7,[CR,'#efe6f2',LI],.10,i),0,.06,0),RB(beam((0,-1.7,0),(6.2,.7,10.0),'#b9a08a',.95,.25))]
    for s in (-1,1):
        m+=[cord([(s*7.02,.02,-10),(s*7.02,.02,10)],.16,LG),cord([(s*4.55,.14,-10),(s*4.55,.14,10)],.09,DP)]
        n=T_(10,5) # 桌布垂下的蕾絲：一片片扇形
        for k in range(n): z=-10+(k+.5)*20/n; r=20/n/2; g=circ(0,0,r,T_(24,10)).difference(UU([circ(r*.62*np.cos(a),r*.62*np.sin(a),r*.17,8) for a in np.linspace(PI,2*PI,5)]+[circ(0,-r*.25,r*.2,8)])) if HI() else circ(0,0,r,10); g=g.intersection(sb(-r,-r,r,0)); m.append(xf(ST(ext(g,-.04,.04,CR,.95)),(s*7.12,-.05,z),ry(PI/2)@np.diag([1,1.7,1])))
        m.append(fringe((s*7.15,-1.8,-10),(s*7.15,-1.8,10),1.4,CR,.03,i*2+s+1,T_(46,12)))
    return join(m)
@prop
def tabX(): # 斷口：拉長的線、裂開的布邊、縫到一半就停的橋。斷面在 z=0，往 +z 是缺口
    rs=np.random.RandomState(5); m=[]
    for k in range(9): x=-7+(k+.5)*14/9; l=rs.uniform(.2,3.2); m+=[KN(beam((x,-.55,-5+l/2),(14/18*1.02,.55,5+l/2),MT,.95,.2)),KN(beam((x,.03,-5+l*.4),(14/18*1.02,.09,5+l*.4),[CR,LI,'#efe6f2'][k%3],.95,.05)),RB(beam((x,-1.7,-5+l*.2),(14/18,.7,5+l*.15),'#b9a08a',.95,.2))]; m.append(fringe((x-.7,-.2,l),(x+.7,-.2,l),3.6,[CR,LI,LG][k%3],.028,k,T_(9,3)))
    for k in range(T_(26,8)): x=rs.uniform(-6.8,6.8); y=rs.uniform(-1.6,.1); m.append(YA(tube([(x,y,.5),(x+rs.uniform(-.2,.2),y-.4,2.2),(x+rs.uniform(-.5,.5),y-1.6,3.4),(x+rs.uniform(-.6,.6),y-4.6-rs.rand()*3,3.9)],.035,WC[k%6],.95,5)))
    return join(m)
@prop
def stitchB(): # 半座縫出來的橋：寬 3、長 9，盡頭的針還插著
    m=[at(pad((0,0,0),(1.5,.09,.42),WC[k%4],.25,.06),0,0,-k*.9) for k in range(8)]+[cord([(s*1.5,.08,.6),(s*1.5,.02,-3),(s*1.5,-.12,-6.4),(s*1.3,-.5,-7.6),(s*1.1,-1.8,-8.2)],.07,DP) for s in (-1,1)]+[cord([(s*1.5,1.1,.6),(s*1.5,.8,-2.6),(s*1.5,.9,-6),(s*1.4,-.3,-7.7)],.045,CR) for s in (-1,1)]
    m+=[YA(rod((-.9,.35,-7.0),(1.6,.75,-8.6),.05,'#efe8da',.4,8)),fringe((-1.4,-.05,-6.7),(1.4,-.05,-6.7),1.8,CR,.024,3,T_(16,5))]; return join(m)
@prop
def leg(): # 桌腳：車旋的燈心絨柱，高 70，往下鬆成線
    return join([turn([(0,-70),(1.2,-70),(1.5,-66),(1.0,-60),(1.9,-44),(1.1,-30),(2.1,-14),(1.3,-8),(2.6,-4),(2.4,-1.6),(0,-1.6)],'#b9a08a',.25,28)]+[cord([(2.0*np.cos(a),y,2.0*np.sin(a)) for a in np.linspace(0,2*PI,T_(26,9))],.16,LG) for y in (-4.2,-9,-31)])
@prop
def chair(): # 高 60 的椅子：織到一半的毛衣另外放
    W_,D_,S_=11.,10.,26.; c='#a593bd'; m=[pad((0,S_-1.2,0),(W_+1,1.2,D_+1),c,0,.7,.22),pad((0,S_+.7,0),(W_+.4,1.1,D_+.4),CR,.5,1.0,.2)]
    for sx in (-1,1):
        m+=[turn([(0,0),(1.0,0),(1.25,1.4),(.8,3),(1.35,9),(.9,14),(1.45,20),(1.2,22),(1.6,S_-2),(0,S_-2)],c,.25,20)]; m[-1]=at(m[-1],sx*W_,0,D_); m+=[pipe(curve([(sx*W_,0,-D_),(sx*W_,14,-D_-.3),(sx*W_,S_,-D_),(sx*(W_-.2),44,-D_-1.6),(sx*(W_-.4),59,-D_-3.6)],T_(6,3)),[1.15]*(4*T_(6,3)+1),c,.25,16),at(turn([(0,0),(1.5,.2),(1.9,1.4),(1.2,2.6),(.5,3.1),(0,3.2)],LG,0,18),sx*(W_-.4),58.4,-D_-3.6)]
        m+=[pipe([(sx*W_,8,-D_),(sx*W_,8,D_)],.6,LG,.25)]+[cord([(sx*W_+1.5*np.cos(a),y,D_+1.5*np.sin(a)) for a in np.linspace(0,2*PI,T_(20,8))],.13,CR) for y in (3,14,22)]
    m+=[pipe([(-W_,6,D_),(W_,6,D_)],.6,LG,.25),pipe([(-W_,6,-D_),(W_,6,-D_)],.6,LG,.25)]
    for k in range(5): x=-7.6+k*3.8; m.append(pipe(curve([(x,S_+1,-D_),(x*1.03,40,-D_-1.0),(x,53,-D_-2.6)],T_(6,3)),.55,CR if k%2 else c,.25,12))
    m+=[pad((0,54.2,-D_-2.9),(W_-.6,2.6,.75),c,.5,.5,.2,rx(-.12)),pad((0,34,-D_-.6),(W_-.6,.8,.5),LG,0,.35)]
    for k in range(T_(6,3)): a=k*PI/3; m.append(xf(ST(pad((0,0,0),(.42,1.05,.16),[RO,CR][k%2],.75,.14)),(1.1*np.sin(a),54.4+1.1*np.cos(a),-D_-1.95),rz(-a)))
    return join(m)
@prop
def sweater(): # 織到一半的毛衣，搭在椅面上；兩根棒針；線一路垂下去
    m=[soft([(box((0,.5,0),(4.6,.5,3.6),.45),RO,.3),(cap((4,.6,-2),(8.4,.5,1.6),1.25,1.0),RO,.6),(cap((8.4,.5,1.6),(10.6,-1.2,4.6),1.0,.85),RO,.5),(cap((-4,.6,-2),(-6.6,.5,-.2),1.25,1.15),RO,.6),(tor((0,.9,-2.6),(0,1,.2),1.5,.35),CR,.1)],(-9,-3,-6),(13,3,7),.22,5200,0,amp=.12,freq=.8,seed=4)]
    m+=[YA(rod((-9.5,1.4,1.4),(-3.4,2.2,-1.6),.17,'#efe3cc',.4,10)),YA(rod((-8.6,2.3,-2.6),(-4.4,1.3,1.6),.17,'#efe3cc',.4,10)),fringe((-7.6,.6,-1.3),(-7.2,.6,.8),1.6,RO,.09,2,8),cord(curve([(-7,.6,.6),(-8.6,.4,4),(-9,-2,9.5),(-9.2,-14,11),(-9,-40,11.4),(-10,-84,11)],T_(9,4)),.16,RO)]; return join(m)
@prop
def island(): # 懸空的地塊底：塞滿棉花的布包，底下拖著線
    rs=np.random.RandomState(8); m=[soft([(ell((rs.uniform(-6,6),-1.9-rs.rand()*2.4,rs.uniform(-18,18)),rs.uniform(3.2,6.4,3)*(1,.55,1.2)),[LI,MT,'#b9a7cf',LG][k%4],1.4) for k in range(15)]+[(box((0,-1.1,0),(9,.9,23),.8),MT,1.2)],(-15,-9,-28),(15,1,28),.62,5200,0,amp=.35,freq=.5,seed=3)]
    for k in range(T_(34,9)): x,z=rs.uniform(-8,8),rs.uniform(-22,22); l=rs.uniform(5,22); m.append(YA(tube([(x,-2.5,z),(x+rs.uniform(-.6,.6),-2.5-l*.4,z+rs.uniform(-.6,.6)),(x+rs.uniform(-1.4,1.4),-2.5-l*.75,z+rs.uniform(-1,1)),(x+rs.uniform(-1.6,1.6),-2.5-l,z+rs.uniform(-1,1))],[.09,.08,.06,.03],WC[k%6],.95,5)))
    return join(m)
@prop
def bridge(): # 織出來的吊橋：長 6，一段一段接
    m=[pad((0,-.09,-3+(k+.5)*.6),(1.25,.07,.27),WC[(k*3)%5],.25,.05) for k in range(10)]
    for s in (-1,1):
        m+=[cord([(s*1.3,0,-3.05),(s*1.3,0,3.05)],.055,DP),cord([(s*1.38,1.12,-3.05),(s*1.38,1.05,0),(s*1.38,1.12,3.05)],.05,CR)]
        for k in range(T_(12,5)): z=-3+(k+.5)*6/T_(12,5); m.append(YA(tube([(s*1.3,0,z),(s*1.36,.55,z+.14),(s*1.38,1.08,z)],.016,CR,.95,4)));
        if HI(): m.append(YA(tube([(s*(1.31+.04*np.sin(k)),.35+.32*np.sin(k*PI/2),-3+k*.25) for k in range(25)],.014,LI,.95,4)))
    return join(m)
# ---- 作品的框：繡框與吊籃
@prop
def hoop(): # 繡框：兩圈木環、鎖緊螺絲，內徑 1.24 半徑；中間是空的
    r=.92; m=[pt(lathe([(r-.03,-.05),(r+.03,-.06),(r+.05,0),(r+.03,.06),(r-.03,.05),(r-.03,-.05)],T_(64,24),'#d8b98c',.6,ax='z'),.75),pt(lathe([(r+.055,-.045),(r+.10,-.05),(r+.115,0),(r+.10,.05),(r+.055,.045),(r+.055,-.045)],T_(64,24),'#c9a679',.6,ax='z'),.75),beam((0,r+.16,0),(.05,.07,.06),'#c9a679',.6,.015),YA(rod((-.13,r+.17,0),(.15,r+.17,0),.02,'#a89a86',.4,8))]
    n=T_(44,14); o=[]
    for k in range(n): a=k*2*PI/n; q=np.array([np.cos(a),np.sin(a),0]); o.append(tube([q*(r-.05)+(0,0,.07),q*(r+.03)+(0,0,.105),q*(r+.125)+(0,0,.03),q*(r+.12)-(0,0,.06),q*(r-.04)-(0,0,.07)],.013,[DP,CR][k%2],.95,4))
    return join(m+[YA(join(o))])
@prop
def nest(): # 托座：鉤出來的籃子，墊著坐墊。頂高 .62
    m=[turn([(0,0),(.40,0),(.52,.08),(.60,.30),(.63,.50),(.58,.52),(.50,.44),(0,.42)],MT,.25,28),soft([(ell((0,.50,0),(.50,.14,.50)),LI,.1)],(-.7,.2,-.7),(.7,.8,.7),.05,700,.5,amp=.02)]
    for y,r in ((.52,.62),(.28,.605),(.05,.50)): m.append(cord([(r*np.cos(a),y,r*np.sin(a)) for a in np.linspace(0,2*PI,T_(48,12))],.035,[CR,LG,CR][int(y*4)%3]))
    n=T_(14,6); m+=[loops((.61*np.cos(a),.50,.61*np.sin(a)),(.61*np.cos(a+2*PI/n),.50,.61*np.sin(a+2*PI/n)),.10,CR,.016) for a in np.arange(n)*2*PI/n] if HI() else []; return join(m)
# ---- 7-01 海邊小屋
@pick('hutA','hutB')
def _hut(i): # 小屋的一段：寬 9、深 6；木板牆是一排排織帶，A 有窗、B 有門洞
    m=[]; H=4.4; n=T_(14,7)
    for s in (-1,1):
        for k in range(n):
            y=(k+.5)*H/n; w=[(-3,3)]
            if i==0 and 1.4<y<3.2: w=[(-3,-1.1),(1.1,3)]
            if i==1 and s>0 and y<3.0: w=[(-3,-.2),(1.9,3)]
            for a,b in w: m.append(pad((s*4.5,y,(a+b)/2),(.09,H/n/2*1.02,(b-a)/2),[CR,'#efe4d2',CR,LI][k%4],0,.05))
        if i==0: m+=[pad((s*4.5,1.36,0),(.2,.08,1.25),LG,.25),pad((s*4.5,3.26,0),(.2,.09,1.25),LG,.25),pipe([(s*4.5,1.4,0),(s*4.5,3.2,0)],.04,LG),pipe([(s*4.5,2.3,-1.1),(s*4.5,2.3,1.1)],.04,LG)]+[xf(soft([(box((0,0,0),(.05,.9,.42),.04),RO,.02)],(-.25,-1.1,-.6),(.25,1.1,.6),.06,300,.5,amp=.10,freq=5,seed=k),(s*4.32,2.3,(k*2-1)*.86)) for k in (0,1)]
        r=[(s*4.95,H-.15),(0,H+2.7)]; L_=np.hypot(r[1][0]-r[0][0],r[1][1]-r[0][1]); a=np.arctan2(r[1][1]-r[0][1],r[1][0]-r[0][0])
        for k in range(T_(9,5)): t=(k+.5)/T_(9,5); m.append(pad((r[0][0]*(1-t),r[0][1]+(r[1][1]-r[0][1])*t,0),(L_/T_(9,5)/2*1.08,.10,3.1),[LG,'#a593bd'][k%2],0,.06,None,rz(a)))
        m.append(cord([(s*5.0,H-.2,-3.1),(s*5.0,H-.2,3.1)],.07,CR)); m.append(loops((s*5.02,H-.25,-3.1),(s*5.02,H-.25,3.1),.26,CR,.03))
    m+=[pad((0,H+.1,z),(4.5,.13,.13),MT,.25) for z in (-2.8,2.8)]+[cord([(0,H+2.85,-3.1),(0,H+2.85,3.1)],.10,DP)]; return join(m)
@prop
def fridge(): # 冰箱：門上一張便條，字被抽掉只剩針孔
    m=[pad((0,1.0,0),(.48,1.0,.42),CR,0,.12,.02),pad((0,1.62,.43),(.45,.34,.05),CR,0,.05,.014),pad((0,.62,.43),(.45,.60,.05),CR,0,.05,.014),pipe([(-.34,1.40,.52),(-.34,1.64,.55),(-.34,1.80,.52)],.028,LG),pipe([(-.34,.72,.52),(-.34,.95,.55),(-.34,1.14,.52)],.028,LG),pad((.12,1.02,.495),(.13,.17,.006),HO,.5,.004)]
    if HI(): m+=[YA(rod((.02+.045*i,1.13-.055*j,.50),(.02+.045*i,1.13-.055*j,.508),.007,DP,.9,5)) for i in range(5) for j in range(5) if (i*j)%4!=3]
    return join(m)
@prop
def bed():
    m=[pad((0,.35,0),(1.0,.16,1.5),MT,.25,.1),pad((0,.62,0),(.98,.17,1.46),CR,0,.15,.02),at(quilt(2.1,2.1,4,4,[LI,CR,RO,MT,LG],.07,4),0,.82,.42),pad((0,.95,-1.56),(1.06,.85,.09),'#b9a08a',.25,.08),pad((0,.55,1.56),(1.06,.42,.09),'#b9a08a',.25,.08)]+[soft([(ell((x,.92,-1.05),(.42,.15,.28)),WH,.05)],(-1.1,.6,-1.5),(1.1,1.3,-.6),.05,360,.5,amp=.02,seed=int(x*9+9)) for x in (-.47,.47)]+[turn([(0,0),(.08,0),(.10,.2),(0,.24)],LG,0,10)]; return join(m)
@pick('chairS','stoolS')
def _cs(i): # 餐椅、守門的凳子（上面放著帽子）
    if i==0: m=[pad((0,.47,0),(.25,.05,.25),LI,.5,.045,.012)]+[pipe([(sx*.21,0,sz*.21),(sx*.2,.46,sz*.2)],.032,'#b9a08a') for sx in (-1,1) for sz in (-1,1)]+[pipe([(sx*.2,.46,-.21),(sx*.2,1.02,-.29)],.030,'#b9a08a') for sx in (-1,1)]+[pad((0,.95,-.28),(.23,.09,.03),'#b9a08a',.25,.03)]+[pipe([(x,.48,-.22),(x,.90,-.27)],.016,CR) for x in (-.1,0,.1)]
    else: m=[turn([(0,.42),(.24,.42),(.27,.46),(.25,.52),(0,.54)],LG,.5,20)]+[pipe([(.2*np.cos(a),0,.2*np.sin(a)),(.15*np.cos(a),.44,.15*np.sin(a))],.03,'#b9a08a') for a in (.5,2.6,4.7)]+[at(turn([(0,0),(.22,.0),(.23,.02),(.13,.03),(.125,.13),(.09,.17),(0,.16)],DP,0,22),0,.545,0),cord([(.128*np.cos(a),.60,.128*np.sin(a)) for a in np.linspace(0,2*PI,14)],.012,RO)]
    return join(m)
@pick('lampF','tableR','teacup')
def _ho(i): # 落地燈、圓桌、裝得下書房的茶杯
    if i==0: g=turn([(.40,1.35),(.42,1.36),(.26,1.86),(.24,1.86),(.40,1.35)],HO,.5,20); g['G']+=.55; return join([turn([(0,0),(.24,0),(.25,.04),(.05,.08),(.03,.5),(.05,.9),(.03,1.5),(0,1.5)],LG,.25,16),g,loops((-.4,1.35,.05),(.4,1.35,.05),.08,CR,.012),cord([(.41*np.cos(a),1.35,.41*np.sin(a)) for a in np.linspace(0,2*PI,20)],.018,CR)]+([fringe((.4*np.cos(a),1.34,.4*np.sin(a)),(.4*np.cos(a+.7),1.34,.4*np.sin(a+.7)),.12,CR,.009,int(a*9),6) for a in np.arange(9)*.7]))
    if i==1: return join([turn([(0,.68),(.78,.68),(.82,.72),(.80,.78),(0,.79)],MT,0,30),turn([(0,0),(.34,0),(.32,.06),(.07,.12),(.06,.5),(.12,.66),(0,.68)],'#b9a08a',.25,14),turn([(.0,.80),(.55,.80),(.56,.815),(0,.83)],CR,.75,24)]+[loops((.8*np.cos(a),.72,.8*np.sin(a)),(.8*np.cos(a+.35),.72,.8*np.sin(a+.35)),.10,CR,.014) for a in np.arange(18)*.35])
    m=[turn([(0,0),(2.4,0),(2.6,.25),(4.6,2.6),(5.6,5.4),(5.9,6.2),(5.6,6.3),(5.2,5.4),(4.2,2.9),(2.2,.9),(0,.8)],CR,0,40),turn([(0,-.5),(5.2,-.4),(8.4,.3),(8.5,.5),(5.2,0),(0,-.1)],LI,.25,44),pipe(curve([(5.2,5.0,0),(7.6,5.4,0),(8.2,3.6,0),(6.4,1.9,0),(4.2,2.2,0)],T_(7,3)),.42,CR,.25,12),cord([(5.9*np.cos(a),6.25,5.9*np.sin(a)) for a in np.linspace(0,2*PI,T_(70,16))],.17,LG)]
    for k in range(T_(12,6)): a=k*PI/6; m.append(xf(pad((0,0,0),(.5,.5,.08),[RO,LG][k%2],.75,.07,None,rz(PI/4)),(5.02*np.cos(a),3.9,5.02*np.sin(a)),ry(PI/2-a)@rx(-.38)))
    return join(m)
@prop
def study(): # 茶杯裡的書房：書架、書桌、燈（半徑 3.6 內）
    rs=np.random.RandomState(2); m=[turn([(0,0),(3.7,0),(3.8,.08),(0,.10)],RO,.5,30)]
    for a in (-.9,-.3,.3,.9):
        s=[pad((x,1.2,0),(.05,1.2,.22),'#b9a08a',.25,.04) for x in (-.55,.55)]+[pad((0,y,0),(.55,.04,.22),'#b9a08a',.25,.03) for y in (.1,.7,1.3,1.9,2.36)]
        for y in (.14,.74,1.34,1.94):
            x=-.47
            while x<.44: w=rs.uniform(.03,.06); h=rs.uniform(.30,.44); s.append(pad((x+w,y+h/2,.02),(w,h/2,.15),[LI,CR,LG,RO,MT,HO][rs.randint(6)],.25,.015)); x+=2*w+.008
        m.append(xf(join(s),(3.1*np.sin(a),.1,-3.1*np.cos(a)),ry(-a)))
    m+=[pad((0,.86,.2),(.95,.05,.45),MT,.25,.04)]+[pipe([(sx*.85,.1,.2+sz*.36),(sx*.85,.84,.2+sz*.36)],.05,'#b9a08a') for sx in (-1,1) for sz in (-1,1)]; return join(m)
# ---- 7-02 山
@prop
def tent():
    m=[]; n=T_(9,5)
    for s in (-1,1):
        for k in range(n): t=(k+.5)/n; m.append(pad((s*1.55*(1-t),2.0*t,0),(1.27/n*1.08,.045,1.7),[CR,'#e9dfef',MT][k%3],0,.03,None,rz(np.arctan2(2.0,-s*1.55))))
    m+=[pipe([(0,0,z),(0,2.12,z)],.045,'#b9a08a') for z in (-1.66,1.66)]+[cord([(0,2.06,-1.8),(0,2.06,1.8)],.035,DP)]+[cord([(0,2.05,s*1.75),(0,.0,s*3.0)],.018,CR) for s in (-1,1)]+[quilt(2.4,2.8,3,3,[LI,RO,MT],.06,6)]; return join(m)
@prop
def fire(): # 營火：圓木、石頭；火焰另外做
    m=[xf(turn([(0,-.62),(.09,-.62),(.11,-.5),(.10,.5),(.09,.62),(0,.62)],['#8c6f5a','#a58468'][k%2],.25,12),(0,.16+.05*(k%2),0),ry(k*PI/3)@rz(PI/2-.18)) for k in range(4)]+[soft([(ell((0,.1,0),(.19,.14,.16)),[LG,MT,'#b9a7cf'][k%3],.05)],(-.3,-.1,-.3),(.3,.3,.3),.05,160,0,amp=.03,seed=k) for k in range(1)]
    s=m.pop(); m+=[xf(s,(.72*np.cos(a),0,.72*np.sin(a)),ry(a*3)) for a in np.arange(9)*2*PI/9]; return join(m)
@prop
def flame(): # 橙色毛線火舌，高 1
    m=[]; rs=np.random.RandomState(4)
    for k in range(T_(11,6)): a=k*2.4; r=.06+.20*(k/11); h=rs.uniform(.6,1.05)*(1-r*1.2); g=YA(tube(curve([(r*np.cos(a),0,r*np.sin(a)),(r*1.5*np.cos(a+.5),h*.35,r*1.5*np.sin(a+.5)),(r*.9*np.cos(a+1.4),h*.7,r*.9*np.sin(a+1.4)),(r*.2*np.cos(a+2),h,r*.2*np.sin(a+2))],T_(5,3)),[*np.linspace(.085,.02,3*T_(5,3)+1)],[OR,'#f0b45a','#dd6f3c'][k%3],.95,seg(8))); g['G']+=.9; m.append(g)
    return join(m)
@prop
def sheep(): # 毛球羊
    rs=np.random.RandomState(3); c=[(ell((0,.62,0),(.36,.30,.52)),CR,.08)]+[(sph((.33*np.cos(a)*np.sin(b),.64+.28*np.cos(b),.50*np.sin(a)*np.sin(b)),rs.uniform(.10,.15)),CR,.05) for a,b in zip(rs.uniform(0,6.28,26),rs.uniform(.2,2.2,26))]
    m=[soft(c,(-.7,.1,-.8),(.7,1.2,.8),.045,1700,0,amp=.03,freq=9),soft([(ell((0,.82,.62),(.13,.15,.20)),DP,.05),(ell((.16,.88,.56),(.10,.04,.05)),DP,.03),(ell((-.16,.88,.56),(.10,.04,.05)),DP,.03)],(-.4,.5,.3),(.4,1.1,.95),.035,420,0)]+[pipe([(sx*.18,.0,sz*.30),(sx*.18,.42,sz*.30)],.05,DP) for sx in (-1,1) for sz in (-1,1)]; return join(m)
@prop
def shirts(): # 衣架上兩件襯衫套在一起
    m=[pipe([(-.9,0,0),(-.9,1.9,0)],.035,'#b9a08a'),pipe([(.9,0,0),(.9,1.9,0)],.035,'#b9a08a'),pipe([(-1.0,1.88,0),(1.0,1.88,0)],.035,'#b9a08a'),pad((-.9,.03,0),(.05,.03,.35),'#b9a08a'),pad((.9,.03,0),(.05,.03,.35),'#b9a08a'),pipe(curve([(0,1.74,0),(0,1.86,0),(.05,1.95,0),(.10,1.88,0)],4),.014,DP)]
    for c,d,k in ((LG,.0,.5),(MT,.045,.25)): m.append(soft([(box((0,1.22,-d*.2),(.31-d*.5,.40+d*.2,.075-d*.4),.05),c,.05),(cap((.28,1.54,0),(.46,.92-d,.04),.085-d*.35,.07-d*.3),c,.05),(cap((-.28,1.54,0),(-.46,.92-d,.04),.085-d*.35,.07-d*.3),c,.05),(tor((0,1.63,.01),(0,1,.3),.10-d*.2,.03),c,.02)],(-.7,.5,-.3),(.7,1.9,.3),.03,1400,k,amp=.02,freq=7,seed=int(d*100)))
    return join(m)
@prop
def saddle(): return join([soft([(ell((0,.78,0),(.30,.16,.42)),'#a07a5e',.12),(ell((0,.98,-.34),(.24,.14,.09)),'#a07a5e',.1),(cap((0,.92,.30),(0,1.12,.38),.06,.07),'#a07a5e',.08),(ell((.30,.55,.0),(.06,.32,.24)),'#8c6650',.06),(ell((-.30,.55,.0),(.06,.32,.24)),'#8c6650',.06)],(-.5,.1,-.6),(.5,1.3,.6),.04,1500,.75),turn([(0,-.75),(.2,-.75),(.22,-.6),(.20,.6),(.2,.75),(0,.75)],'#b9a08a',.25,14) and xf(turn([(0,-.75),(.2,-.75),(.22,-.6),(.20,.6),(.2,.75),(0,.75)],'#b9a08a',.25,14),(0,.5,0),rx(PI/2))]+[pipe([(sx*.28,0,sz*.5),(sx*.05,.5,sz*.5)],.04,'#b9a08a') for sx in (-1,1) for sz in (-1,1)])
@pick('rock','log','pine')
def _na(i):
    if i==0: return soft([(ell((0,.4,0),(.8,.5,.65)),MT,.3),(ell((.5,.25,.3),(.5,.35,.45)),LG,.3),(ell((-.45,.25,-.2),(.45,.32,.5)),LI,.3)],(-1.4,-.2,-1.2),(1.4,1.2,1.2),.09,700,0,amp=.06,freq=2.5)
    if i==1: return join([xf(turn([(0,-1),(.26,-1),(.30,-.9),(.27,0),(.30,.9),(.26,1),(0,1)],'#a58468',.25,18),(0,.27,0),rz(PI/2))]+[cord([(s*1.01,.27+r*np.cos(a),r*np.sin(a)) for a in np.linspace(0,2*PI,16)],.02,CR) for s in (-1,1) for r in (.08,.17)])
    m=[turn([(0,0),(.20,0),(.14,.8),(0,.9)],'#a58468',.25,10)]
    for k in range(4): m+=[at(turn([(0,0),(1.25-k*.26,-.05),(1.3-k*.26,.05),(.55-k*.1,.7),(.08,1.3),(0,1.32)],[SG,'#9aa893','#c4cdb8','#a9b69e'][k],0,18),0,.6+k*.85,0),loops((-1.2+k*.26,.58+k*.85,0),(1.2-k*.26,.58+k*.85,0),.2,CR,.03)]
    return join(m)
# ---- 7-03 水裡的房間
@pick('tub','cabinet','sofa')
def _w3(i):
    if i==0: return join([soft([(ell((0,.45,0),(.52,.42,.98)),WH,.1)],(-.8,-.1,-1.2),(.8,.72,1.2),.05,1900,0,amp=.01,cuts=[(ell((0,.62,0),(.42,.42,.86)),.04),(box((0,1.05,0),(1,.35,1.4)),.02)]),cord([(.50*np.cos(a),.70,.96*np.sin(a)) for a in np.linspace(0,2*PI,T_(44,14))],.045,LI)]+[soft([(cap((0,0,0),(0,.16,0),.05,.09),LG,.03)],(-.2,-.1,-.2),(.2,.3,.2),.04,120,0)]*0+[pipe([(sx*.34,0,sz*.6),(sx*.30,.16,sz*.55)],.06,LG) for sx in (-1,1) for sz in (-1,1)]+[pipe(curve([(0,.5,-1.05),(0,.98,-1.05),(0,1.02,-.9),(0,.92,-.82)],4),.03,HO)])
    if i==1: return join([pad((0,.95,0),(.62,.95,.28),MT,.25,.08,.02)]+[pad((s*.30,1.25,.29),(.27,.55,.03),CR,.5,.03,.012) for s in (-1,1)]+[pad((0,.18+.22*k,.29),(.56,.09,.03),LI,0,.03,.01) for k in range(2)]+[turn([(0,0),(.03,0),(.02,.03),(0,.04)],LG,0,8)]+[xf(turn([(0,0),(.035,.01),(.02,.05),(0,.05)],LG,0,8),(s*.07,1.2,.32),rx(PI/2)) for s in (-1,1)])
    return join([soft([(box((0,.36,0),(1.0,.20,.42),.12),RO,.05),(box((0,.78,-.36),(1.0,.36,.13),.12),RO,.08),(box((.98,.52,0),(.15,.28,.44),.13),RO,.05),(box((-.98,.52,0),(.15,.28,.44),.13),RO,.05)],(-1.3,.0,-.7),(1.3,1.3,.7),.05,2300,0,amp=.02)]+[pad((s*.44,.62,.06),(.42,.09,.34),'#e6c5d2',.5,.08,.016) for s in (-1,1)]+[turn([(0,0),(.05,0),(.04,.16),(0,.16)],'#b9a08a',0,8)]*0)
@pick('egg','ticket')
def _eg(i): return soft([(ell((0,0,0),(.10,.135,.10)),CR,.02)],(-.2,-.2,-.2),(.2,.2,.2),.025,200,0,amp=.004) if i==0 else join([ST(ext(rr_(.30,.15),-.012,.012,HO,.95)),pad((-.08,0,.014),(.10,.05,.004),CR,.5,.003),pipe([(.15,-.13,.014),(.15,.13,.014)],.005,DP)])
def rr_(w,h): return sb(-w+.04,-h+.04,w-.04,h-.04).buffer(.04,2).difference(UU([circ(s*w,0,.05,8) for s in (-1,1)]))
@pick('aptA','aptB')
def _apt(i): # 公寓的牆：高 7（比天花板還高的水位線縫在 6.2），A 有窗、B 有門與掛畫
    m=[]; H=7.; n=T_(16,8)
    for k in range(n):
        y=(k+.5)*H/n; w=[(-3,3)]
        if i==0 and 1.5<y<4.0: w=[(-3,-1.2),(1.2,3)]
        if i==1 and y<3.2: w=[(-3,-2.2),(-.6,3)]
        for a,b in w: m.append(pad(((a+b)/2,y,0),((b-a)/2,H/n/2*1.02,.10),['#cfe0da','#dbe7de','#c5d6d6'][k%3] if y<6.2 else CR,0,.05))
    m+=[cord([(-3,6.2,.13),(-1,6.26,.13),(1,6.15,.13),(3,6.2,.13)],.06,DP),pad((0,.12,.12),(3,.14,.06),LG,.25,.04)]
    if i==0: m+=[pipe([(x,1.5,0),(x,4.0,0)],.05,LG) for x in (-1.2,0,1.2)]+[pipe([(-1.2,y,0),(1.2,y,0)],.05,LG) for y in (1.5,2.7,4.0)]+[pad((0,1.42,.2),(1.4,.07,.22),MT,.25)]
    else: m+=[pad((-1.4,1.55,-.02),(.74,1.55,.05),LG,.25,.04,.02),pad((1.5,2.6,.12),(.62,.45,.05),MT,.25,.04),pad((1.5,2.6,.16),(.50,.34,.02),CR,.5,.02)]
    return join(m)
# ---- 7-04 相片
@pick('photo','photoB')
def _ph(i): # 相片：厚紙邊、針孔；背面縫了一句話。影像由網頁畫，臉已經拆掉
    m=[ST(ext(sb(-.62,-.76,.62,.76).buffer(.02,2),-.02,.02,'#fbf6ea',.95)),pad((0,.10,.024),(.52,.52,.008),['#b9a7cf','#d9c8b0'][i],.5,.006)]
    if HI():
        m+=[YA(rod((.13*np.cos(a)*(1+.1*np.sin(3*a)),.24+.16*np.sin(a),.03),(.13*np.cos(a),.24+.16*np.sin(a),.036),.009,DP,.9,5)) for a in np.linspace(0,2*PI,16)]+[soft([(ell((0,-.24,.02),(.30,.18,.03)),[LG,RO][i],.04)],(-.5,-.5,-.1),(.5,.1,.1),.04,160,.75)]
        for r in range(4): m.append(YA(tube([(-.42+k*.06,.36-r*.17+.022*np.sin(k*2.3+r*5)*(k%5>0),-.028) for k in range(T_(15,6)-r%3*2)],.010,DP,.95,4)))
    m+=[pad((x,.80,0),(.03,.07,.035),'#b9a08a',.25,.012) for x in (-.4,.4)]; return join(m)
@prop
def clothes(): # 晾相片的繩：長 6
    return join([cord([(0,0,-3),(0,-.10,-1),(0,-.12,1),(0,0,3)],.03,CR),pipe([(0,0,3),(0,-3.6,3)],.07,'#b9a08a'),pad((0,-.02,3),(.45,.05,.05),'#b9a08a',.25)])
# ---- 7-05 月光海浪
@prop
def dinner(): # 沙灘上的餐桌：兩人份的碗筷
    m=[pad((0,.74,0),(.95,.04,.55),MT,.25,.035),pad((0,.80,0),(.80,.025,.50),CR,.5,.02)]+[pipe([(sx*.82,0,sz*.42),(sx*.80,.72,sz*.42)],.045,'#b9a08a') for sx in (-1,1) for sz in (-1,1)]
    for s in (-1,1): m+=[at(turn([(0,0),(.06,0),(.13,.07),(.14,.10),(.12,.095),(.05,.03),(0,.03)],[RO,LI][s>0],0,16),s*.5,.83,0),pipe([(s*.5+.18,.845,-.12),(s*.5+.19,.845,.14)],.008,DP),pipe([(s*.5+.21,.845,-.12),(s*.5+.22,.845,.14)],.008,DP),at(turn([(0,0),(.04,0),(.045,.10),(.04,.10),(.035,.02),(0,.02)],HO,.25,12),s*.32,.83,-.22)]
    return join(m)
@prop
def moon(): # 鉤針月亮：一圈圈的蕾絲圓盤，半徑 10
    m=[]
    for k,r in enumerate((1.6,3.4,5.2,7.0,8.8)):
        n=T_([10,16,24,32,40][k],[6,8,12,14,18][k]); m.append(cord([(r*np.cos(a),r*np.sin(a),0) for a in np.linspace(0,2*PI,n*3+1)],.20,CR))
        for j in range(n): a=j*2*PI/n; b=a+PI/n; m.append(YA(tube([((r)*np.cos(a),(r)*np.sin(a),0),((r+1.5)*np.cos(a+.25/r),(r+1.5)*np.sin(a+.25/r),.15),((r+1.75)*np.cos(b),(r+1.75)*np.sin(b),0),((r+1.5)*np.cos(2*b-a-.25/r),(r+1.5)*np.sin(2*b-a-.25/r),-.15),(r*np.cos(2*b-a),r*np.sin(2*b-a),0)],.13,[CR,'#efe6f2'][k%2],.95,4)))
    m.append(turn([(0,-.2),(1.2,-.15),(1.5,0),(1.2,.15),(0,.2)],CR,0,20)); m[-1]=xf(m[-1],(0,0,0),rx(PI/2)); g=join(m); g['G']+=.55; return g
# ---- 7-06 港口
@prop
def boat():
    o=[(cap((0,.55,-2.1),(0,.5,1.6),.72,.66),'#a593bd',.2),(cap((0,.5,1.6),(0,1.0,3.0),.62,.12),'#a593bd',.3),(box((0,.7,-2.7),(.62,.5,.2),.1),'#a593bd',.2)]
    m=[soft(o,(-1.2,-.4,-3.4),(1.2,1.6,3.5),.08,2600,0,amp=.02,cuts=[(ell((0,1.25,-.4),(.62,.75,2.3)),.05),(box((0,2.0,0),(2,.9,4)),.03)]),cord([(.70*np.sin(a)*(1-.35*max(np.cos(a),0)**3),1.08+.10*max(np.cos(a),0)**2,-.1+2.75*np.cos(a)) for a in np.linspace(0,2*PI,T_(50,16))],.06,CR)]+[pad((0,.82,z),(.62,.04,.16),MT,.25,.03) for z in (-1.5,-.1,1.2)]+[pipe([(0,.4,.5),(0,4.4,.35)],.07,'#b9a08a'),pipe([(0,1.5,.42),(0,1.35,-2.2)],.05,'#b9a08a')]
    n=T_(8,4)
    for k in range(n): t=(k+.5)/n; w=2.5*(1-t); m.append(pad((.08*np.sin(k),1.62+t*2.7,.38-w/2),(.03,2.7/n/2*1.03,w/2+.04),[CR,'#efe6f2'][k%2],0,.025))
    return join(m)
@pick('crate','pier','light')
def _hb(i):
    if i==0: return join([pad((0,.36,0),(.46,.34,.46),'#c9b08e',0,.05)]+[pad((sx*.45,.36,sz*.45),(.05,.36,.05),'#b9a08a',.25,.03) for sx in (-1,1) for sz in (-1,1)]+[pad((0,y,s*.47),(.42,.045,.03),'#b9a08a',.25,.02) for y in (.10,.62) for s in (-1,1)]+[cord([(-.50,.36,0),(-.50,.74,0),(.50,.74,0),(.50,.36,0)],.025,CR)])
    if i==1: return join([pad((0,-.10,-2.5+(k+.5)*.5),(1.7,.08,.235),['#c9b08e','#bfa585','#d3bd9e'][(k*5)%3],.25,.05) for k in range(10)]+[turn([(0,-7),(.2,-7),(.24,-1),(.22,.9),(.26,.95),(.24,1.05),(0,1.08)],'#b9a08a',.25,14)][0:0]+[at(turn([(0,-6),(.2,-6),(.24,-1),(.22,.75),(.26,.80),(.24,.92),(0,.95)],'#b9a08a',.25,14),s*1.75,0,1.6) for s in (-1,1)]+[cord([(s*(1.75+.25*np.cos(a)),.45+a*.012,1.6+.25*np.sin(a)) for a in np.linspace(0,12.5,T_(40,12))],.035,CR) for s in (-1,1)])
    g=turn([(0,9.0),(.7,9.0),(.7,10.2),(0,10.2)],HO,.5,16); g['G']+=.9; return join([turn([(0,0),(2.0,0),(2.1,.3),(1.8,.6),(1.25,8.0),(1.7,8.3),(1.7,8.6),(0,8.7)],CR,0,30),g,turn([(1.2,10.2),(1.3,10.25),(.5,11.2),(.1,11.6),(0,11.6)],DP,.25,20)]+[turn([(1.86-j*.21,.9+j*2.1),(1.92-j*.21,.95+j*2.1),(1.80-j*.21,1.85+j*2.1),(1.74-j*.21,1.9+j*2.1)],LG,0,30) for j in range(4)]+[pipe([(1.0*np.cos(a),8.7,1.0*np.sin(a)),(1.0*np.cos(a),10.2,1.0*np.sin(a))],.05,LG) for a in np.arange(6)*PI/3]+[cord([(1.65*np.cos(a),9.2,1.65*np.sin(a)) for a in np.linspace(0,2*PI,T_(30,10))],.05,CR)])
@prop
def wrapped(): # 用布包好的三個相框，沒有拆開
    m=[]
    for k,(x,a,h) in enumerate(((-.62,.10,.52),(0,-.05,.62),(.60,.12,.45))): m+=[xf(join([soft([(box((0,h,0),(.30+.03*k,h*.98,.07),.05),[MT,CR,LI][k],.03)],(-.5,-.1,-.25),(.5,1.4,.25),.045,520,.5,amp=.02,freq=6,seed=k),cord([(-.36,h,.09),(.36,h,.09)],.018,DP),cord([(0,.0,.09),(0,h*2,.09)],.018,DP),YA(tube(curve([(0,h,.10),(.12,h+.10,.13),(.16,h,.12),(0,h,.10),(-.12,h+.10,.13),(-.16,h,.12),(0,h,.10)],4),.016,DP,.95,5))]),(x,0,0),ry(a)@rx(-.12))]
    return join(m)
# ---- 7-07 地底列車
@prop
def car(): # 列車廂：長 7
    m=[]; H=2.3; n=T_(9,5)
    for s in (-1,1):
        for k in range(n):
            y=.55+(k+.5)*H/n; win=1.5<y<2.3; w=[(-3.4+j*1.7+(0 if not win else 0),-3.4+(j+1)*1.7) for j in range(4)] if win else [(-3.4,3.4)]
            for a,b in w: m.append(pad((s*1.2,y,(a+b)/2),(.07,H/n/2*1.02,(b-a)/2 if not win else .18),[LG,'#a593bd'][k%2],0,.04)) if not win else m.append(pad((s*1.2,y,a+.02),(.07,H/n/2*1.02,.22),CR,.25,.04))
        g=pad((s*1.14,1.9,0),(.02,.40,3.3),HO,.5,.01); g['G']+=.9; m.append(g)
    m+=[soft([(box((0,2.95,0),(1.28,.28,3.5),.26),DP,.05)],(-1.6,2.4,-3.8),(1.6,3.5,3.8),.10,700,0,amp=.02),pad((0,.45,0),(1.2,.14,3.45),DP,.25,.1)]+[pad((0,1.7,s*3.4),(1.2,1.15,.07),LG,0,.05) for s in (-1,1)]
    for sx in (-1,1):
        for z in (-2.4,-1.4,1.4,2.4): m.append(xf(turn([(0,-.08),(.32,-.08),(.36,0),(.32,.08),(0,.08)],LG,.75,18),(sx*1.12,.36,z),rz(PI/2)))
    return join(m)
@prop
def platf(): # 月台牆：沒有站名，只有一排排針數。長 6
    m=[pad((0,1.6,-.0),(3,1.6,.14),'#cbbfae',0,.08),pad((0,3.25,.05),(3.05,.10,.22),LG,.25,.06),pad((0,.10,.5),(3,.10,.6),MT,.25,.05)]; rs=np.random.RandomState(7)
    if HI():
        for r in range(6):
            x=-2.7
            while x<2.6:
                for j in range(4): m.append(YA(tube([(x+j*.09,.75+r*.38+.24*rs.uniform(.9,1.05),.155),(x+j*.09+.01,.75+r*.38,.155)],.013,DP,.95,4)))
                m.append(YA(tube([(x-.05,.79+r*.38,.17),(x+.33,.95+r*.38,.17)],.013,DP,.95,4))); x+=.50
    return join(m)
@prop
def hole(): # 地面的破口：一圈翻起的布邊與垂線。半徑 3
    m=[]; rs=np.random.RandomState(9); n=T_(22,10); q=[(3.0*(1+.12*np.sin(3*a)+.07*np.sin(7*a))*np.cos(a),.16+.16*np.sin(5*a+1),2.4*(1+.12*np.sin(3*a)+.07*np.sin(7*a))*np.sin(a)) for a in np.linspace(0,2*PI,T_(60,20))]; m+=[cord(q,.10,LG),pipe(q,.17,MT,0,8)]
    for k in range(n): a=k*2*PI/n+rs.rand()*.1; x,y,z=q[int(a/(2*PI)*(len(q)-1))%len(q)]; l=rs.uniform(.6,2.6); m.append(YA(tube([(x,y,z),(x*.93,y-.2,z*.93),(x*.90,y-l*.6,z*.90),(x*.91,y-l,z*.91)],.024,WC[k%6],.95,4)))
    return join(m)
@prop
def pickax(): return join([pipe([(0,0,0),(.05,1.3,-.25)],.035,'#b9a08a'),soft([(cap((.04,1.28,-.25),(-.45,1.10,-.2),.06,.025),LG,.05),(cap((.04,1.28,-.25),(.5,1.12,-.3),.06,.025),LG,.05)],(-.7,.9,-.5),(.7,1.5,0),.035,420,.75),at(turn([(0,0),(.14,0),(.16,.04),(.10,.08),(.12,.36),(.05,.42),(0,.42)],HO,.5,14),.5,0,.1)])
# ---- 7-08 城牆與圖書館
@pick('wallA','wallB')
def _wl(i): # 高 15、寬 8 的織牆；磚是一塊塊織片。B 有城門
    rs=np.random.RandomState(20+i); m=[]; r=T_(10,6); 
    for j in range(r):
        c=T_(5,3)
        for k in range(-1,c+1):
            w=8/c; x0=max(-4,-4+k*w+(j%2)*w/2); x1=min(4,-4+(k+1)*w+(j%2)*w/2); y=(j+.5)*15/r
            if x1-x0<.1 or (i==1 and y<8 and abs((x0+x1)/2)<2.2+(-.9 if y>6 else 0)): continue
            m.append(pad(((x0+x1)/2,y,rs.uniform(-.08,.08)),((x1-x0)/2*.985,15/r/2*.985,.75),[LI,'#b9a7cf',MT,'#cbbfd8',CR][rs.randint(5)],[0,0,.25,.5][rs.randint(4)],.22))
    m+=[pad((-3.2+k*1.6,15.5,0),(.52,.55,.8),LG,0,.2) for k in range(5)]+[cord([(-4,15.0,.8),(4,15.0,.8)],.12,CR),fringe((-4,.1,.6),(4,.1,.6),.9,CR,.03,i,T_(30,8))]
    if i==1: m.append(cord([(2.3*np.cos(a)*1.0,5.6+2.4*np.sin(a),.82) for a in np.linspace(0,PI,T_(26,8))]+[(-2.3,0,.82)],.18,DP)); m.append(cord([(2.3,0,.82),(2.3,5.6,.82)],.18,DP))
    return join(m)
@prop
def stack(): # 過場的書架樓房：寬 6、高 15，每一格都塞滿織出來的書，頂上掛著流蘇
    rs=np.random.RandomState(12); m=[pad((s*3.0,7.5,0),(.16,7.5,.85),LG,.25,.08) for s in (-1,1)]+[pad((0,.12+k*2.46,0),(3.0,.12,.85),'#b9a08a',.25,.06) for k in range(7)]+[pad((0,7.5,-.78),(2.95,7.4,.06),DP,0,.04)]
    for k in range(6):
        x=-2.72
        while x<2.5:
            w=rs.uniform(.16,.36) if HI() else rs.uniform(.42,.62); h=rs.uniform(1.35,2.05); a=rs.uniform(-.02,.02) if rs.rand()>.12 else .16; c=[LI,CR,MT,LG,RO,'#b9a7cf',HO][rs.randint(7)]
            if rs.rand()>.08: m.append(xf(pad((0,h/2,0),(w*.46,h/2,rs.uniform(.5,.68)),c,.75 if rs.rand()>.5 else 0,.03),(x+w/2,.24+k*2.46,.10),rz(a)))
            x+=w
    return join(m)
@prop
def shelf(): # 圖書館的架子，架上是一顆顆舊的夢
    m=[pad((s*1.2,1.5,0),(.07,1.5,.28),'#b9a08a',.25,.05) for s in (-1,1)]+[pad((0,y,0),(1.2,.05,.28),'#b9a08a',.25,.04) for y in (.12,.95,1.78,2.6,2.95)]; rs=np.random.RandomState(4)
    for y in (.17,1.0,1.83):
        for k in range(4):
            x=-.88+k*.58; r=rs.uniform(.16,.22); c=[HO,LI,RO,CR,'#b9a7cf'][rs.randint(5)]; g=soft([(sph((x,y+r,0),r),c,.02)],(x-.3,y-.1,-.3),(x+.3,y+.55,.3),.05,170,0,amp=.004); g['G']+=.28; m.append(g)
            if HI(): m+=[YA(tube([(x+r*1.03*(np.cos(t)*q[0]+np.sin(t)*q[3]),y+r+r*1.03*(np.cos(t)*q[1]+np.sin(t)*q[4]),r*1.03*(np.cos(t)*q[2]+np.sin(t)*q[5])) for t in np.linspace(0,2*PI,13)],.014,c,.95,4)) for q in ((1,0,0,0,1,0),(0,.7,.7,1,0,0),(.6,.8,0,0,0,1),(.7,-.7,0,.3,.3,.9))]
    return join(m)
# ---- 7-09 橫向長廊
@pick('galA','galB')
def _gal(i): # 掛毯牆一格：寬 5、高 6，中間門洞；B 縫著日子
    H=6.; m=[]; n=T_(13,7)
    for k in range(n):
        y=(k+.5)*H/n; w=[(-2.5,-1.05),(1.05,2.5)] if y<3.3 else [(-2.5,2.5)]
        for a,b in w: m.append(pad(((a+b)/2,y,0),((b-a)/2,H/n/2*1.02,.16),[['#a593bd','#8e7fa3','#b9a7cf'],['#d9c8b0','#cdb99e','#e4d6c2']][i][k%3],0,.05))
    m+=[cord([(-1.05,0,.18),(-1.05,3.0,.18),(-.6,3.4,.18),(0,3.5,.18),(.6,3.4,.18),(1.05,3.0,.18),(1.05,0,.18)],.08,CR),pad((0,5.9,.1),(2.5,.12,.2),DP,.25,.05),pad((0,.1,.16),(2.5,.12,.08),DP,.25,.04)]
    if HI():
        for s in (-1,1):
            for r in range(3): y=.9+r*.9; m+=[pad((s*1.78,y,.17),(.30,.30,.03),[RO,CR,HO][r],.75,.02,None,rz(PI/4))]
        if i==1:
            for r in range(3):
                for c in range(5): x=-2.1+c*.9; m+=[YA(tube([(x+j*.10,4.0+r*.55,.175),(x+j*.10,4.36+r*.55,.175)],.014,DP,.95,4)) for j in range(4)]+[YA(tube([(x-.06,4.06+r*.55,.19),(x+.36,4.30+r*.55,.19)],.014,DP,.95,4))]
        else: m+=[xf(pad((0,0,0),(.24,.24,.03),[CR,RO][k%2],.75,.02,None,rz(PI/4)),(-2+k*.8,4.6,.17)) for k in range(6)]
    return join(m)
# ---- 7-10 雨林
@pick('treeA','treeB')
def _tr(i): # 毛線大樹：板根、樹洞、絞在一起的枝。高 16
    rs=np.random.RandomState(40+i); q=[(cap((0,0,0),(.3,7,.2),1.15,.75),'#8c7a94',.5),(cap((.3,7,.2),(-.3,14,-.2),.75,.38),'#8c7a94',.4)]
    for k in range(6): a=k*PI/3+rs.rand()*.5; q.append((cap((.5*np.cos(a),2.2,.5*np.sin(a)),(2.6*np.cos(a),-.2,2.6*np.sin(a)),.42,.20),'#a08fa6',.5))
    e=[]
    for k in range(6): a=k*1.1+rs.rand(); y=9.5+k*.8; t=(4.2*np.cos(a),y+2.6,4.2*np.sin(a)); q.append((cap((0,y,0),t,.30,.12),'#8c7a94',.3)); e.append(t)
    m=[soft(q,(-5,-.6,-5),(5,16,5),.20,3600,.25,amp=.07,freq=1.3,seed=i,cuts=[(ell((.0,2.6+i*.4,1.2),(.62,.85,.9)),.12)]),cord([(.68*np.cos(a),2.6+i*.4+.92*np.sin(a),1.02-.10*np.cos(a)**2) for a in np.linspace(0,2*PI,T_(26,10))],.08,CR)]
    for k,(x,y,z) in enumerate(e+[(-.3,14.6,-.2)]): m.append(soft([(ell((x+rs.uniform(-1,1),y+rs.uniform(-.2,.8),z+rs.uniform(-1,1)),rs.uniform(.9,1.7,3)*(1,.6,1)),[SG,'#a3a9a0','#b7a9c4','#93a08c'][(k+j)%4],.4) for j in range(4)],(x-3.4,y-2,z-3.4),(x+3.4,y+3,z+3.4),.24,520,0,amp=.16,freq=2.2,seed=k)); m.append(fringe((x-1.6,y-.6,z),(x+1.6,y-.6,z),3.6,[SG,CR][k%2],.035,k,T_(11,4)))
    return join(m)
@prop
def stilt(): # 吊腳屋的陽台
    m=[pad((0,2.2,-3+(k+.5)*.6),(3,.08,.28),['#b9a08a','#a89080'][k%2],.25,.05) for k in range(10)]+[turn([(0,-1),(.17,-1),(.14,2.1),(0,2.1)],'#a89080',.25,10)]*0+[pipe([(sx*2.7,-1,sz*2.7),(sx*2.6,2.2,sz*2.6),(sx*2.5,5.0,sz*2.5)],.13,'#a89080') for sx in (-1,1) for sz in (-1,1)]
    for s in (-1,1):
        for k in range(T_(7,4)): t=(k+.5)/T_(7,4); m.append(pad((s*3.6*(1-t),4.9+1.8*t,0),(4.03/T_(7,4)/2*1.12,.08,3.5),[MT,HO][k%2],0,.05,None,rz(np.arctan2(1.8,-s*3.6))))
        m.append(fringe((s*3.6,4.85,-3.4),(s*3.6,4.85,3.4),.5,HO,.025,s+3,T_(34,10)))
    m+=[pad((0,3.6,-2.6),(2.5,1.35,.08),LG,0,.05)]+[pad((-2.7,2.9,0),(.05,.05,2.6),'#a89080',.25)]+[pipe([(-2.7,2.25,z),(-2.7,2.9,z)],.035,CR) for z in np.linspace(-2.4,2.4,7)]; return join(m)
@prop
def vine(): # 垂下的藤，長 9
    rs=np.random.RandomState(6); p=curve([(0,0,0),(.3,-2.4,.1),(-.2,-5,.2),(.2,-7.4,0),(0,-9,.1)],T_(6,3)); m=[cord(p,.05,'#93a08c')]
    for k in range(T_(16,5)): q=p[rs.randint(len(p))]; a=rs.rand()*6.28; m.append(xf(pad((.18,0,0),(.17,.03,.09),[SG,'#b7a9c4'][k%2],.75,.025),tuple(q),ry(a)@rz(-.5)))
    return join(m)
@prop
def supper(): # 晚餐桌：多擺了一副碗筷，那個位子的椅子拉開了
    m=[pad((0,.70,0),(1.5,.05,.7),'#b9a08a',.25,.04),pad((0,.765,0),(1.35,.02,.55),CR,.5,.018)]+[pipe([(sx*1.35,0,sz*.55),(sx*1.35,.68,sz*.55)],.055,'#a89080') for sx in (-1,1) for sz in (-1,1)]
    for x,z in ((-.9,.36),(0,.36),(.9,.36),(-.45,-.36),(.6,-.36)): m+=[at(turn([(0,0),(.05,0),(.11,.06),(.12,.09),(.10,.085),(0,.03)],[RO,LI,CR][int(x*9)%3],0,14),x,.79,z),pipe([(x+.17,.80,z-.1),(x+.17,.80,z+.12)],.007,DP)]
    g=turn([(0,0),(.05,0),(.09,.10),(.06,.24),(0,.24)],HO,.5,12); g['G']+=.9; return join(m+[at(g,0,.79,0)])
# ---- 會飄的東西
@pick('lint','lint2','book','ball','shoe','umbr')
def _fl(i):
    if i<2: rs=np.random.RandomState(i); return YA(tube(curve([(rs.uniform(-.4,.4),rs.uniform(-.15,.15)+k*.05,rs.uniform(-.4,.4)) for k in range(5)],4),[*np.linspace(.03,.018,17)],WH,.95,5))
    if i==2: return join([pad((0,0,0),(.36,.05,.26),LG,.25,.03),pad((0,.0,.02),(.34,.04,.25),CR,.5,.015),pad((0,.05,0),(.36,.012,.26),LI,0,.01)])
    if i==3: m=[soft([(sph((0,0,0),.5),LI,.02)],(-.7,-.7,-.7),(.7,.7,.7),.09,300,0)]; rs=np.random.RandomState(2); return join(m+[YA(tube([(np.cos(t)*a+np.sin(t)*b)*.52 for t in np.linspace(0,2*PI,T_(18,8))],.04,[LI,'#b9a7cf'][k%2],.95,5)) for k in range(T_(16,7)) for a,b in [np.linalg.qr(rs.normal(size=(3,2)))[0].T]])
    if i==4: return soft([(ell((0,.07,.06),(.10,.075,.22)),DP,.04),(cap((0,.08,-.09),(0,.26,-.10),.085,.075),DP,.05)],(-.2,-.05,-.3),(.2,.45,.35),.03,420,.75)
    m=[]; 
    for k in range(8): a=k*PI/4; m+=[pt(lathe([(.02,.62),(.35,.55),(.62,.34),(.74,.10),(.72,.10),(.60,.32),(.33,.52),(.02,.59)],3,[RO,CR][k%2],.95,a0=a,a1=a+PI/4),0.),cord([(.02*np.cos(a),.63,.02*np.sin(a)),(.36*np.cos(a),.56,.36*np.sin(a)),(.63*np.cos(a),.35,.63*np.sin(a)),(.75*np.cos(a),.09,.75*np.sin(a))],.012,DP)]
    return join(m+[pipe([(0,.7,0),(0,-.5,0),(.05,-.60,0),(.12,-.58,0),(.14,-.5,0)],.018,'#b9a08a')])
def axes(m): # 每一塊（相連的面）的長軸，換成 32 個方向之一；針目沿著它排
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    V,f=m['V'],m['F']; n=len(V); u,ix=np.unique(np.round(V,4),axis=0,return_inverse=True); ix=ix.ravel(); q=ix[f]; k=len(u); c=cc(coo_matrix((np.ones(len(q)*2),(np.r_[q[:,0],q[:,1]],np.r_[q[:,1],q[:,2]])),(k,k)),directed=False)[1][ix]; A=DIRS(); o=np.zeros(n,F)
    for k in range(c.max()+1):
        i=np.where(c==k)[0]; X=V[i]-V[i].mean(0)
        if len(i)<4: continue
        s,w=np.linalg.eigh(X.T@X/len(i)); a=w[:,2]; r=np.sqrt(np.maximum(s,0)); a=a if r[2]>r[1]*1.12 else np.array([1.,.0,.0]); o[i]=np.abs(A@a).argmax()
    return o
def DIRS(): # 三個主軸放前面，方正的東西針目才會對齊
    i=np.arange(29)+.5; y=1-i/29; r=np.sqrt(1-y*y); t=i*2.39996; return np.r_[np.eye(3),np.stack([r*np.cos(t),y,r*np.sin(t)],1)]
if __name__=='__main__':
    from view import *; from concurrent.futures import ProcessPoolExecutor as PE; fn='/tmp/w7/props.pkl'; D=pickle.load(open(fn,'rb')) if os.path.exists(fn) and len(sys.argv)>1 else {}; w=sys.argv[1:] or list(P)
    def one(k):
        LOD[0]=1.; g=join([P[k]()]); l=None
        if len(g['F'])>600: LOD[0]=.34; l=join([P[k]()]); LOD[0]=1.
        b=(g['V'].max(0)-g['V'].min(0)).max(); c=(g['V'].max(0)+g['V'].min(0))/2; g['S']=axes(g); 
        if l is not None: l['S']=axes(l)
        v2=dict(g); v2['C']=np.maximum(g['C'],.05); return g,l,np.asarray(view(v2,c+np.array([.62,.42,1.2])*b*.95,c,45,320,260))
    ims=[]
    for k in w:
        try: g,l,im=one(k)
        except Exception as e: import traceback; print('!!',k,repr(e)[:200],traceback.extract_tb(e.__traceback__)[-2:][0].line[:160]); continue
        D[k]=g; D.pop(k+'_lo',None)
        if l is not None and len(l['F'])<.75*len(g['F']): D[k+'_lo']=l
        print(k,len(g['F']),len(l['F']) if l else '',end=' | '); ims.append(Image.fromarray(im))
    pickle.dump(D,open(fn,'wb')); print('\n',len(D),sum(len(m['F']) for m in D.values())); sheet(ims,9,'/tmp/w7/props.png')
