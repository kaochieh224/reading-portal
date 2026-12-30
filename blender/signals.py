"""signals.py：訊號金字塔的電視、門、控制台與牆面迴路。座標 z 朝上、正面朝 -y；輸出時轉成 y 朝上、正面 +z。
頂點資料：位置、法線、顏色+遮蔽、粗糙度/金屬度/紋理種類/發光。用法：python signals.py <輸出.json> [預覽資料夾]"""
import sys,math,random,json,base64,numpy as np,bpy,bmesh
from math import pi,sin,cos
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import geo
from geo import box,lathe,plate,finish,bm_mesh
# 名稱: 顏色, 粗糙, 金屬, 紋理種類, 發光   種類 0 素面 1 木紋 2 壁紙 3 織物 4 剝落油漆 5 黏土 6 流動鉻 7 銅綠 8 流動顏料 9 石 10 針織
T={'blk':((.022,.022,.025),.42,0,0,0),'cream':((.46,.40,.29),.45,0,0,0),'wood':((.13,.055,.022),.42,0,1,0),'wood2':((.22,.12,.055),.6,0,1,0),'steel':((.30,.31,.32),.38,1,0,0),'grey':((.16,.17,.17),.5,.1,0,0),'chrome':((.62,.62,.63),.16,1,0,0),'brass':((.55,.38,.15),.30,1,0,0),
'cloth':((.20,.15,.09),.95,0,3,0),'hole':((.004,.004,.005),.9,0,0,0),'lampr':((1,.12,.05),.5,0,0,1),'olive':((.10,.12,.07),.55,0,0,0),'orange':((.50,.13,.03),.35,0,0,0),'red':((.42,.03,.03),.4,0,0,0),
'clay1':((.62,.20,.12),.75,0,5,0),'clay2':((.10,.36,.40),.75,0,5,0),'clay3':((.70,.56,.30),.75,0,5,0),'liq':((.85,.86,.90),.06,1,6,0),'paper':((.80,.78,.73),.85,0,0,0),'inkred':((.55,.02,.02),.6,0,0,0),
'glowr':((1,.05,.02),.5,0,0,1),'green':((.030,.085,.060),.45,0,4,0),'cgreen':((.52,.45,.28),.5,0,4,0),'rouge':((.20,.025,.035),.8,0,2,0),'gold':((.62,.42,.14),.28,1,0,0),'flow':((.3,.2,.4),.4,0,8,.12),
'knit1':((.50,.10,.10),.95,0,10,0),'knit2':((.62,.52,.38),.95,0,10,0),'glowo':((1,.36,.08),.5,0,0,1),'pink':((.72,.36,.38),.30,0,0,0),'mint':((.38,.62,.55),.32,0,0,0),'pine':((.50,.34,.18),.7,0,1,0),'white':((.72,.70,.66),.35,0,0,0),
'verd':((.12,.26,.21),.6,.4,7,0),'bronze':((.20,.12,.06),.4,1,7,0),'sand':((.42,.29,.16),.95,0,9,0),'ink':((.002,.002,.003),1,0,0,0),'dgold':((.30,.20,.07),.34,1,0,0),'rock':((.085,.085,.09),.85,0,9,0),'pdoor':((.10,.15,.16),.5,0,4,0),'pdoor2':((.24,.10,.06),.45,0,1,0),'key':((.60,.57,.50),.4,0,0,0)}
KEYS=list(T)
for k,v in T.items(): geo.MATS[k]=v[0]
SCR=[]
def rr(w,h,r,cx=0,cz=0,n=5):          # 圓角矩形，n 是每個角的段數
    r=min(r,w/2-1e-4,h/2-1e-4); o=[]
    for q,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for i in range(n+1): a=(q+i/n)*pi/2; o.append((cx+sx*(w/2-r)+r*cos(a),cz+sz*(h/2-r)+r*sin(a)))
    return o
def loft(rows,m,cap0=False,cap1=True,ang=32,close=True):   # rows: [(y, 輪廓)]
    bm=bmesh.new(); R=[[bm.verts.new((x,y if not callable(y) else y(x,z),z)) for x,z in l] for y,l in rows]
    for a,b in zip(R,R[1:]):
        n=len(a)
        for i in range(n if close else n-1): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if cap0: bm.faces.new(R[0][::-1])
    if cap1: bm.faces.new(R[-1])
    return finish('l',bm_mesh(bm),m,0,ang=ang)
def screen(w,h,r,cx,cz,y,bulge,round_=False,nx=18,nz=14):   # 映像管玻璃：球面鼓起，uv 0–1
    V=[];UV=[];F=[]
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx*2-1; v=j/nz*2-1; k=.30 if not round_ else .5
            x=u*math.sqrt(1-k*v*v*(1 if round_ else abs(v)**4)); z=v*math.sqrt(1-k*u*u*(1 if round_ else abs(u)**4))
            V.append((cx+x*w/2,y-bulge*(1-(x*x+z*z)/2.05),cz+z*h/2)); UV.append((x*.5+.5,z*.5+.5))
    for j in range(nz):
        for i in range(nx): a=j*(nx+1)+i; F+=[(a,a+1,a+nx+2),(a,a+nx+2,a+nx+1)]
    SCR.append((np.array(V),np.array(UV),np.array(F)))
def shell(w,h,r,hole,front,back,m,mb='blk',tube=.05,lip=.014,cz=None):  # 外殼＋面板＋內斜框＋螢幕。hole=(w,h,r,cx,cz)
    cz=h/2 if cz is None else cz; hw,hh,hr,hx,hz=hole; c=.016
    loft([(front+c,rr(w,h,r,0,cz)),(front+c*.3,rr(w-c*.6,h-c*.6,r,0,cz)),(front,rr(w-c*2,h-c*2,max(r-c,.01),0,cz)),(front,rr(hw+c*2,hh+c*2,hr+c,hx,hz)),(front+c*.5,rr(hw+c*.4,hh+c*.4,hr,hx,hz)),(front+c*1.5,rr(hw,hh,hr,hx,hz))],m,cap1=False)
    loft([(front+c*1.5,rr(hw,hh,hr,hx,hz)),(front+tube,rr(hw-tube*.9,hh-tube*.9,hr,hx,hz)),(front+tube+.012,rr(hw-tube*.9-.01,hh-tube*.9-.01,hr,hx,hz))],mb,cap1=False)
    loft([(front+c,rr(w,h,r,0,cz))]+[(y,rr(w*sw,h*sh,r*max(sw,.3),0,cz+o)) for y,sw,sh,o in back],m)
    screen(hw-tube*.9,hh-tube*.9,hr,hx,hz,front+tube+.012,min(hw,hh)*.075)
def knob(x,z,y,r,m='chrome',d=.05,n=14):    # 朝 -y 的旋鈕，有刻痕與指示線
    bm=bmesh.new(); rows=[]
    for rr_,yy in ((r*1.15,0),(r*1.15,-d*.18),(r*.96,-d*.24),(r*.90,-d*.92),(r*.78,-d),(r*.30,-d*.9)): rows.append([bm.verts.new((x+rr_*(1+(.045 if i%2 and -d*.95<yy<-d*.2 else 0))*cos(i*pi/n),y+yy,z+rr_*(1+(.045 if i%2 and -d*.95<yy<-d*.2 else 0))*sin(i*pi/n))) for i in range(n*2)])
    for a,b in zip(rows,rows[1:]): [bm.faces.new((a[i],a[(i+1)%(2*n)],b[(i+1)%(2*n)],b[i])) for i in range(2*n)]
    bm.faces.new(rows[-1]); finish('k',bm_mesh(bm),m,0,ang=28); box('ki',x-r*.05,x+r*.05,y-d*1.02,y-d*.9,z+r*.3,z+r*.78,'white',0)
def slots(x0,x1,z0,z1,y,n,m='hole',vert=False,d=.006):  # 散熱孔／喇叭縫
    for i in range(n):
        if vert: x=x0+(x1-x0)*(i+.5)/n; w=(x1-x0)/n*.28; box('s',x-w,x+w,y-d,y+d,z0,z1,m,0)
        else: z=z0+(z1-z0)*(i+.5)/n; w=(z1-z0)/n*.28; box('s',x0,x1,y-d,y+d,z-w,z+w,m,0)
def tube(P,r,m,n=6,r1=None):
    P=[Vector(p) for p in P]; bm=bmesh.new(); R=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=t.cross(Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0))).normalized(); b=t.cross(a); q=r+(0 if r1 is None else (r1-r)*i/(len(P)-1)); R.append([bm.verts.new(p+a*q*cos(k*2*pi/n)+b*q*sin(k*2*pi/n)) for k in range(n)])
    for a,b in zip(R,R[1:]): [bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])) for k in range(n)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); return finish('t',bm_mesh(bm),m,0,ang=60)
def jack(x,z,y): lathe('j',[(.0,0),(.030,0),(.030,.03),(.018,.04),(.018,.07),(.0,.07)],'blk',segs=10).data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(-pi/2,4,'X')); 
# ---------- 六種電視：總寬約 1，底部 z=0 ----------
def tv_console():      # 落地木櫃：橫長、右側布面喇叭、四支斜腳
    shell(1.0,.66,.03,(.60,.46,.09,-.15,.35),-.21,[(.17,1,1,0),(.18,.97,.96,0),(.185,.62,.70,.02),(.30,.52,.60,.02),(.31,.46,.54,.02)],'wood')
    loft([(-.222,rr(.255,.36,.012,.335,.40)),(-.226,rr(.24,.345,.01,.335,.40))],'cloth',cap1=True); [box('v',.225+i*.031,.231+i*.031,-.236,-.222,.225,.575,'brass',.002,1) for i in range(8)]
    loft([(-.215,rr(.255,.13,.01,.335,.13)),(-.222,rr(.245,.12,.01,.335,.13))],'blk'); knob(.27,.13,-.222,.036,'brass'); knob(.38,.13,-.222,.036,'brass'); box('l',.43,.44,-.226,-.22,.125,.135,'lampr',0)
    box('t',-.52,.52,-.225,.19,.655,.685,'wood2',.008); box('g',-.505,.505,-.216,-.205,.012,.028,'brass',.002,1)
    for sx in(-1,1):
        for y in(-.14,.12): tube([(sx*.40,y,.01),(sx*.455,y+(.03 if y>0 else -.03),-.17)],.020,'wood2',8,.011); lathe('f',[(0,-.18),(.012,-.18),(.012,-.165),(0,-.165)],'brass',center=(sx*.456,y+(.03 if y>0 else -.03),0),segs=8)
    slots(-.24,.24,.18,.52,.312,9); jack(.12,.10,.17)
def tv_portable():     # 攜帶式：圓角塑膠殼、提把、兔耳天線
    shell(1.0,.80,.13,(.68,.56,.13,-.11,.42),-.27,[(-.02,1.0,1.0,0),(.0,.985,.985,0),(.20,.86,.86,-.01),(.34,.50,.52,-.02),(.36,.44,.46,-.02)],'orange')
    loft([(-.268,rr(.19,.58,.04,.375,.42)),(-.276,rr(.18,.57,.035,.375,.42))],'cream'); knob(.375,.60,-.276,.060,'blk',.06); knob(.375,.45,-.276,.042,'chrome'); slots(.31,.44,.17,.36,-.278,8); box('l',.37,.38,-.280,-.274,.665,.675,'lampr',0)
    tube([(-.26,-.08,.78),(-.25,-.08,.89),(-.20,-.08,.92),(.20,-.08,.92),(.25,-.08,.89),(.26,-.08,.78)],.022,'blk',8); lathe('a',[(0,.79),(.055,.79),(.05,.83),(.0,.85)],'blk',center=(0,.10,0),segs=14)
    [ (tube([(0,.10,.83),(s*.22,.13,1.25)],.008,'chrome',5),tube([(s*.22,.13,1.25),(s*.36,.15,1.52)],.005,'chrome',5),lathe('b',[(0,-.012),(.012,0),(0,.012)],'chrome',center=(s*.36,.15,1.525),segs=8)) for s in(-1,1)]
    [box('f',sx*.33-.04,sx*.33+.04,-.2,.06,-.025,.01,'blk',.006) for sx in(-1,1)]; slots(-.30,.30,.30,.66,.13,10,'hole'); jack(.10,.25,.32)
def tv_monitor():      # 攝影棚監視器：鐵殼、機架提把、一排按鍵
    shell(1.0,.90,.02,(.80,.62,.06,0,.54),-.34,[(.42,1,1,0),(.425,.97,.97,0),(.426,.60,.55,.05),(.50,.52,.48,.05)],'grey')
    loft([(-.338,rr(.90,.14,.006,0,.105)),(-.344,rr(.89,.13,.005,0,.105))],'blk')
    for i in range(9): box('b',-.40+i*.052,-.362+i*.052,-.358,-.34,.085,.125,'key' if i!=3 else 'red',.004,1)
    [knob(.13+i*.075,.105,-.344,.023,'steel',.035,10) for i in range(4)]; box('l',.425,.437,-.35,-.342,.10,.112,'lampr',0)
    for sx in(-1,1): tube([(sx*.465,-.34,.30),(sx*.465,-.40,.31),(sx*.465,-.40,.77),(sx*.465,-.34,.78)],.013,'chrome',8); box('r',sx*.5-.008,sx*.5+.008,-.30,.38,.02,.06,'steel',.002,1)
    for i in range(12): [box('v',sx*.5-.004,sx*.5+.004,-.18+i*.045,-.165+i*.045,.55,.80,'hole',0) for sx in(-1,1)]
    for i in range(10): box('vt',-.36+i*.075,-.31+i*.075,-.1,.30,.896,.904,'hole',0)
    [lathe('sc',[(0,0),(.012,0),(.012,.006),(0,.008)],'chrome',segs=8).data.transform(Matrix.Translation((sx*.478,-.34,z))@Matrix.Rotation(pi/2,4,'X')) for sx in(-1,1) for z in(.03,.87)]; jack(-.2,.15,.42); jack(.2,.15,.42)
def tv_ball():         # 頭盔造型：球殼、凹進去的面罩、圓盤底座
    n=36; bm=bmesh.new(); R=.52; rows=[]
    hole=rr(.70,.56,.20,0,.55,8)
    def onS(x,z): x-=0; z-=.55; return -math.sqrt(max(R*R-x*x-z*z*1.0,0))
    loft([(lambda x,z:onS(x,z)+.14,[(x*.90,.55+(z-.55)*.90) for x,z in hole]),(lambda x,z:onS(x,z)+.02,hole),(lambda x,z:onS(x,z)-.012,[(x*1.03,.55+(z-.55)*1.03) for x,z in hole]),(lambda x,z:onS(x,z)-.012,[(x*1.10,.55+(z-.55)*1.10) for x,z in hole]),(lambda x,z:onS(x,z)+.01,[(x*1.13,.55+(z-.55)*1.13) for x,z in hole])],'chrome',cap1=False,ang=40)
    H=[(x*1.12,.55+(z-.55)*1.12) for x,z in hole]; m=len(H); rows=[[Vector((x,onS(x,z),z)) for x,z in H]]
    for k in range(1,13):
        t=k/12; row=[]
        for i,(x,z) in enumerate(H):
            d=Vector((x,onS(x,z),z-.55)).normalized(); a0=math.acos(max(-1,min(1,-d.y))); az=math.atan2(d.z,d.x); a=a0+(pi-.12-a0)*t; row.append(Vector((R*sin(a)*cos(az),-R*cos(a),.55+R*sin(a)*sin(az))))
        rows.append(row)
    V=[[bm.verts.new(p) for p in r] for r in rows]; [bm.faces.new((a[i],a[(i+1)%m],b[(i+1)%m],b[i])) for a,b in zip(V,V[1:]) for i in range(m)]; bm.faces.new(V[-1]); finish('s',bm_mesh(bm),'cream',0,ang=50)
    screen(.64,.51,.2,0,.55,-.33,.07); lathe('b',[(0,-.02),(.30,-.02),(.32,0),(.30,.03),(.17,.05),(.15,.10),(0,.10)],'cream',segs=32); lathe('br',[(.323,-.004),(.329,0),(.323,.006)],'chrome',segs=32)
    lathe('top',[(0,1.12),(.016,1.12),(.03,1.09),(.09,1.075),(.10,1.05),(0,1.05)],'chrome',segs=20); [tube([(cos(a)*.10,sin(a)*.10,1.06),(cos(a)*.40,sin(a)*.40,.95)],.005,'chrome',4) for a in(.8,2.4)]
    knob(-.10,.045,-.29,.022,'chrome',.04,10); knob(.0,.045,-.31,.022,'chrome',.04,10); knob(.10,.045,-.29,.022,'chrome',.04,10)
def tv_big():          # 厚重家用機：黑色塑膠、下方喇叭柵、後方漏斗
    shell(1.0,.86,.035,(.90,.68,.06,0,.485),-.30,[(-.10,1,1,0),(-.09,.96,.96,0),(.02,.94,.93,-.01),(.26,.56,.58,-.04),(.36,.52,.52,-.05),(.37,.46,.46,-.05)],'blk')
    slots(-.46,-.12,.035,.105,-.302,5,'hole'); slots(.12,.46,.035,.105,-.302,5,'hole'); box('p',-.09,.09,-.306,-.298,.035,.105,'grey',.004,1); [box('b',-.075+i*.03,-.055+i*.03,-.312,-.304,.05,.062,'key',.002,1) for i in range(5)]; box('l',.07,.078,-.31,-.304,.085,.093,'lampr',0)
    [slots(sx*.30-.09,sx*.30+.09,.45,.75,.10,7) for sx in(-1,1)]; [box('fin',-.34+i*.068,-.33+i*.068,-.05,.10,.80,.835,'blk',.002,1) for i in range(11)]; jack(.1,.25,.36)
def tv_deco():         # 早期直立木箱：近圓形螢幕、階梯頂、放射狀喇叭
    shell(.80,1.16,.05,(.60,.54,.24,0,.82),-.25,[(.20,1,1,0),(.205,.96,.97,0),(.206,.5,.45,.15),(.30,.42,.38,.15)],'wood')
    for i,(w,h) in enumerate(((.66,.05),(.50,.10),(.32,.145))): box('st',-w/2,w/2,-.22+i*.03,.17-i*.03,1.15,1.15+h,'wood2',.012)
    loft([(-.252,rr(.60,.34,.15,0,.31)),(-.262,rr(.58,.32,.14,0,.31))],'cloth')
    for i in range(9): a=pi*(i+.5)/9; x=cos(a); tube([(x*.05,-.268,.16+sin(a)*.04),(x*.27,-.268,.17+sin(a)*.27)],.008,'wood2',5)
    [knob(x,.075,-.252,.030,'brass') for x in(-.21,-.07,.07,.21)]; box('pl',-.10,.10,-.258,-.25,.505,.525,'brass',.002,1); [box('fo',sx*.33-.06,sx*.33+.06,-.26,.19,-.05,.01,'wood2',.01) for sx in(-1,1)]; [box('fl',sx*.355-.012,sx*.355+.012,-.262,-.245,.06,1.08,'wood2',.006) for sx in(-1,1)]; slots(-.15,.15,.45,.75,.302,8); jack(.1,.12,.20)
# ---------- 十一扇門：高 2、寬約 1，腳底 z=0。leaf 是會開的門板 ----------
LEAF=[]
def leaf(i0): LEAF.extend(geo.PARTS[i0:])
def arch(w,h,n=10): r=w/2; return [(r,0)]+[(r*cos(i*pi/n),h-r+r*sin(i*pi/n)) for i in range(n+1)]+[(-r,0)]
def frame_box(w,h,t,d,m,casing=None):
    for sx in(-1,1): box('j',sx*(w/2+t/2)-t/2,sx*(w/2+t/2)+t/2,-d,d,0,h+t,m,.008); 
    box('h',-w/2-t,w/2+t,-d-.004,d+.004,h,h+t,m,.008); box('sill',-w/2-t,w/2+t,-d-.02,d+.02,-.045,0,m,.008)
    if casing: [box('c',sx*(w/2+t*.9)-.035,sx*(w/2+t*.9)+.035,s*d-.012,s*d+.012,-.04,h+t+.05,casing,.006) for sx in(-1,1) for s in(-1,1)]; [box('ch',-w/2-t-.07,w/2+t+.07,s*(d+.01)-.02,s*(d+.01)+.02,h+t+.02,h+t+.10,casing,.008) for s in(-1,1)]
def panels(w,h,m,d=.03,rows=((.12,.85),(.95,1.85)),cols=2,mp=None):
    box('lf',-w/2+.006,w/2-.006,-d,d,.012,h-.006,m,.005); cw=(w-.12*(cols+1))/cols
    for z0,z1 in rows:
        for c in range(cols):
            x=-w/2+.12+c*(cw+.12)+cw/2
            for s in(-1,1): 
                if s<0: loft([(-d-.001,rr(cw,z1-z0,.004,x,(z0+z1)/2,2)),(-d-.012,rr(cw-.02,z1-z0-.02,.004,x,(z0+z1)/2,2)),(-d-.001,rr(cw-.06,z1-z0-.06,.004,x,(z0+z1)/2,2)),(-d-.010,rr(cw-.12,z1-z0-.12,.004,x,(z0+z1)/2,2))],mp or m)
                else: box('pb',x-cw/2+.03,x+cw/2-.03,d,d+.012,z0+.03,z1-.03,mp or m,.006)
def handle(x,z,d,m='brass'):
    for s in(-1,1): 
        box('pl',x-.025,x+.025,s*d-.006,s*d+.006,z-.10,z+.08,m,.004); o=lathe('kn',[(0,.0),(.012,.0),(.012,.03),(.034,.045),(.040,.065),(.030,.085),(0,.092)],m,segs=16); o.data.transform(Matrix.Translation((x,s*d,z))@Matrix.Rotation(pi/2*(1 if s<0 else -1),4,'X'))
def d1():
    A=arch(1.22,2.12); I=arch(.92,1.94); loft([(-.02,I),(-.16,[(x*1.02,z) for x,z in I]),(-.20,[(x*.62+x*.45,z*1.03) for x,z in I]),(-.16,A),(0,[(x*1.03,z*1.01) for x,z in A]),(.16,A),(.20,[(x*1.07,z*1.03) for x,z in I]),(.02,I)],'clay2',cap1=False,close=True,ang=80); i=len(geo.PARTS)
    L=arch(.90,1.92); loft([(-.02,[(x*.92,z*.97+.03) for x,z in L]),(-.07,[(x*.97,z*.99+.01) for x,z in L]),(-.02,L),(.05,L),(.08,[(x*.93,z*.97+.03) for x,z in L])],'clay1',cap0=True,ang=80)
    for x,z,r in((.0,1.42,.17),(-.18,.55,.10),(.17,.72,.12)): o=lathe('blob',[(0,.05),(r*.6,.04),(r,.0),(r,-.02),(0,-.02)],'clay3',segs=20,smooth_ang=80); o.data.transform(Matrix.Translation((x,-.08,z))@Matrix.Rotation(pi/2,4,'X'))
    o=lathe('kn',[(0,0),(.03,0),(.03,.05),(.07,.07),(.075,.11),(.04,.15),(0,.155)],'clay3',segs=18,smooth_ang=80); o.data.transform(Matrix.Translation((.32,-.07,1.0))@Matrix.Rotation(pi/2,4,'X')); leaf(i)
def grid(w,h,cx,cz,y,nx,nz,m,f=lambda u,v:0):
    bm=bmesh.new(); V=[[bm.verts.new((cx-w/2+w*i/nx,y+f(i/nx,j/nz),cz-h/2+h*j/nz)) for i in range(nx+1)] for j in range(nz+1)]
    [bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i])) for j in range(nz) for i in range(nx)]; return finish('g',bm_mesh(bm,False),m,0,ang=180)
def d2():
    frame_box(1.24,2.0,.07,.07,'steel'); i=len(geo.PARTS)
    for s in(-1,1): grid(.60,1.97,s*.312,1.0,-.035,20,44,'liq',lambda u,v:-.030*sin(pi*u)*sin(pi*v)-.012*sin(v*19+u*4)); box('bk',s*.312-.30,s*.312+.30,-.03,.04,.015,1.985,'steel',.006); tube([(s*.05,-.06,.80),(s*.05,-.13,.82),(s*.05,-.13,1.30),(s*.05,-.06,1.32)],.014,'chrome',10)
    leaf(i)
def d3():
    box('f',-.62,.62,-.006,.006,-.03,2.14,'paper',.002,1); i=len(geo.PARTS); box('l',-.45,.45,-.016,-.007,0,2.0,'paper',.002,1); box('ln',-.462,-.456,-.019,-.006,0,2.0,'ink',0); box('ln',.456,.462,-.019,-.006,0,2.0,'ink',0); box('ln',-.46,.46,-.019,-.006,2.0,2.006,'ink',0); box('r',-.45,.45,-.022,-.015,.92,.945,'inkred',0); leaf(i); box('k',.34,.38,-.10,-.016,.90,.965,'ink',.004,1)
def d4():
    for y0,y1,r0,r1 in((-.12,.12,.98,1.12),(-.15,-.11,.93,1.05)): bm=bmesh.new(); o=lathe('r',[(r0,y0),(r1,y0),(r1+.012,y0+.012),(r1+.012,y1-.012),(r1,y1),(r0,y1),(r0,y0)],'blk',segs=64); o.data.transform(Matrix.Translation((0,0,1.05))@Matrix.Rotation(pi/2,4,'X'))
    for k in range(40): a=k*2*pi/40; o=box('kn',-.012,.012,-.13,.09,1.128,1.142,'steel',.003,1); o.data.transform(Matrix.Translation((0,0,1.05))@Matrix.Rotation(a,4,'Y'))
    o=lathe('gl',[(0,.0),(.5,0)],'glowr',segs=40); o.data.transform(Matrix.Translation((0,.05,1.05))@Matrix.Rotation(pi/2,4,'X')); i=len(geo.PARTS)
    for k in range(9):
        a=k*2*pi/9; P=[(.99*cos(a+t),.99*sin(a+t)) for t in np.linspace(-.42,.62,9)]+[(.22*cos(a+1.9),.22*sin(a+1.9)),(.22*cos(a+1.2),.22*sin(a+1.2)),(.55*cos(a+.2),.55*sin(a+.2))]
        o=loft([(-.0,[(x,z) for x,z in P]),(-.006,[(x,z) for x,z in P])],'grey',cap0=True); 
        for v in o.data.vertices: v.co.y+=-.05+.030*((math.atan2(v.co.z,v.co.x)-a+pi)%(2*pi)-pi)-.02*(1-math.hypot(v.co.x,v.co.z)); v.co.z+=1.05
    leaf(i); box('t',-.10,.10,-.10,.10,-.14,-.05,'blk',.01); knob(0,2.24,-.05,.05,'steel',.08)
def d5():
    frame_box(1.04,2.04,.08,.10,'wood2','green'); box('tr',-.52,.52,-.05,.05,1.62,1.68,'green',.006); grid(1.0,.34,0,1.86,-.02,4,2,'rouge'); box('sh',-.6,.6,-.06,.06,2.02,2.05,'wood2',0); i=len(geo.PARTS)
    for s in(-1,1):    # 對折的兩半
        n=len(geo.PARTS); W=.50; box('lo',-W/2,W/2,-.028,.028,.02,.92,'green',.004); box('up',-W/2,W/2,-.028,.028,.92,1.60,'cgreen',.004); box('rail',-W/2,W/2,-.036,.036,.90,.945,'wood2',.004)
        for z0,z1,m in((.12,.80,'green'),(1.04,1.50,'rouge')): loft([(-.028,rr(W-.14,z1-z0,.004,0,(z0+z1)/2,2)),(-.040,rr(W-.165,z1-z0-.025,.004,0,(z0+z1)/2,2)),(-.026,rr(W-.20,z1-z0-.06,.004,0,(z0+z1)/2,2))],m)
        M=Matrix.Translation((s*.255,-.055,0))@Matrix.Rotation(s*.24,4,'Z'); [p.data.transform(M) for p in geo.PARTS[n:]]
    for z in(.25,.95,1.45): tube([(0,-.12,z-.05),(0,-.12,z+.05)],.012,'brass',8)
    o=lathe('kn',[(0,0),(.012,0),(.012,.03),(.034,.045),(.040,.065),(.030,.085),(0,.092)],'brass',segs=16); o.data.transform(Matrix.Translation((.12,-.13,.99))@Matrix.Rotation(pi/2,4,'X')); leaf(i); box('gl',-.50,.50,.04,.05,.01,1.62,'glowr',0)
def d6():
    P=[(.0,0),(.02,-.05),(.05,-.06),(.07,-.10),(.11,-.12),(.15,-.09),(.18,-.10),(.21,-.05),(.21,.04),(0,.04)]; W,H=.52,.94; cz=1.0
    loft([(y,[(sx*(W+o),cz+sz*(H+o)) for sx,sz in((1,1),(-1,1),(-1,-1),(1,-1))]) for o,y in P+[P[0]]],'gold',cap1=False,ang=20)
    for q in range(40):    # 邊框上的珠飾與四角花飾
        for sx in(-1,1): o=lathe('bd',[(0,-.014),(.014,0),(0,.014)],'gold',center=(sx*(W+.165),-.10,cz-H+(q+.5)*2*H/40),segs=8)
    for q in range(22):
        for sz in(-1,1): lathe('bd',[(0,-.014),(.014,0),(0,.014)],'gold',center=(-W+(q+.5)*2*W/22,-.10,cz+sz*(H+.165)),segs=8)
    for sx in(-1,1):
        for sz in(-1,1):
            for q in range(5): a=(q-2)*.35+pi/4; o=lathe('lf',[(0,-.10),(.022,-.05),(.026,0),(.012,.06),(0,.09)],'gold',segs=8,smooth_ang=80); o.data.transform(Matrix.Translation((sx*(W+.10+.07*cos(a)),-.125,cz+sz*(H+.10+.07*sin(a))))@Matrix.Rotation(sx*sz*(pi/2-a)*1.0 if 1 else 0,4,'Y'))
    grid(2*W,2*H,0,cz,.0,14,30,'flow')
def d7():
    A=arch(1.16,2.08,14); I=arch(.94,1.96,14); loft([(-.02,I),(-.08,[(x*1.06,z*1.01) for x,z in I]),(-.08,[(x*1.0,z) for x,z in A]),(0,[(x*1.03,z*1.01) for x,z in A]),(.07,A),(.05,I)],'knit2',cap1=False,ang=80); i=len(geo.PARTS)
    L=arch(.92,1.94,14); loft([(-.045,[(x*.95,z*.98+.02) for x,z in L]),(-.02,L),(.02,L),(.045,[(x*.95,z*.98+.02) for x,z in L])],'knit1',cap0=True,ang=80); lathe('b',[(0,-.05),(.035,-.035),(.05,0),(.035,.035),(0,.05)],'knit2',center=(.32,-.085,.98),segs=14,smooth_ang=80); leaf(i)
    rn=random.Random(3)
    for q in range(9): x=.50+rn.random()*.10; z=.15+q*.21; tube([(x+k*.045*(1+.3*sin(q)),-.05+.03*sin(k*1.3+q),z-.02*k*k*.5+.06*sin(k*1.7+q*2)) for k in range(9)],.008,'knit1',5)
def d8():
    def ring(P,m,s=56,y=0): o=lathe('r',P,m,segs=s); o.data.transform(Matrix.Translation((0,y,1.05))@Matrix.Rotation(pi/2,4,'X'))
    ring([(.88,-.16),(.92,-.18),(1.10,-.18),(1.14,-.14),(1.14,.12),(1.10,.16),(.92,.16),(.88,.14),(.88,-.16)],'white'); ring([(.86,.0),(.885,-.14),(.90,-.14),(.90,.05),(.86,.0)],'blk')
    for k in range(24): a=k*2*pi/24; o=box('bt',-.026,.026,.17,.205,.985,1.035,'steel',.006,1); o.data.transform(Matrix.Translation((0,-.0,1.05))@Matrix.Rotation(a,4,'Y')@Matrix.Scale(-1,4,(0,1,0)))
    i=len(geo.PARTS); ring([(.30,.0),(.30,.09),(.34,.11),(.40,.11),(.44,.06),(.62,.05),(.66,.075),(.80,.075),(.85,.04),(.86,-.05),(.30,-.05)],'steel'); ring([(0,.02),(.30,.02)],'glowo',40)
    for k in range(6): a=k*pi/3+.3; o=box('sp',-.045,.045,-.115,-.04,.44,.80,'orange' if k%3==0 else 'white',.010); o.data.transform(Matrix.Translation((0,0,1.05))@Matrix.Rotation(a,4,'Y'))
    o=lathe('wh',[(.20,.17),(.222,.15),(.24,.17),(.222,.19),(.20,.17)],'red',segs=32); o.data.transform(Matrix.Translation((0,0,1.05))@Matrix.Rotation(pi/2,4,'X')); [tube([(0,-.17,1.05),(.22*cos(a),-.17,1.05+.22*sin(a))],.014,'steel',6) for a in(.5,.5+2.09,.5+4.19)]; leaf(i)
def d9():
    frame_box(.96,2.0,.09,.08,'white','white'); i=len(geo.PARTS); panels(.96,2.0,'pink',.03,((.14,.72),(.86,1.28)),2,'mint'); 
    for q in range(5): a=(q+.5)*pi/5; loft([(-.028,[(.30*cos(a+t)*k,1.46+.30*sin(a+t)*k) for k,t in((.35,-.22),(1,-.27),(1,.27),(.35,.22))]),(-.040,[(.30*cos(a+t)*k,1.46+.30*sin(a+t)*k) for k,t in((.42,-.20),(.95,-.24),(.95,.24),(.42,.20))])],'white')
    handle(.38,1.0,.03,'chrome'); box('mail',-.14,.14,-.044,-.03,.775,.815,'chrome',.004,1); leaf(i)
    for sx in(-1,1): box('st',sx*.56-.03,sx*.56+.03,.09,.13,-.04,2.2,'pine',.003,1); tube([(sx*.56,.11,1.7),(sx*.56,.85,-.03)],.028,'pine',4); box('bs',sx*.56-.03,sx*.56+.03,.09,.92,-.05,-.005,'pine',.003,1)
    box('cb',-.6,.6,.10,.14,1.62,1.68,'pine',.003,1); box('cb',-.6,.6,.84,.90,-.045,.0,'pine',.003,1)
def d10():
    O=lambda k:rr((1.16)*k,(2.10)*(1+(k-1)*.55),.50*k,0,1.05,9); loft([(-.02,O(.90)),(-.12,O(.92)),(-.14,O(.96)),(-.14,O(1.13)),(-.10,O(1.18)),(.10,O(1.18)),(.13,O(1.12)),(.13,O(.96)),(.02,O(.90))],'verd',cap1=False,ang=24)
    for k in range(34): a=k*2*pi/34; x=.60*math.copysign(abs(cos(a))**.62,cos(a)); z=1.05+1.06*math.copysign(abs(sin(a))**.72,sin(a)); lathe('rv',[(0,.022),(.018,.014),(.026,0),(0,0)],'bronze',segs=8).data.transform(Matrix.Translation((x,-.138,z))@Matrix.Rotation(pi/2,4,'X'))
    i=len(geo.PARTS); loft([(-.02,O(.885)),(-.06,O(.87)),(-.07,O(.78)),(-.10,O(.74)),(-.115,O(.45)),(-.115,O(.2))],'verd',ang=24); [box('bar',-.40,.40,-.135,-.09,z-.035,z+.035,'bronze',.010) for z in(.55,1.55)]
    o=lathe('wh',[(.20,.0),(.225,-.022),(.25,0),(.225,.022),(.20,0)],'bronze',segs=28); o.data.transform(Matrix.Translation((0,-.21,1.05))@Matrix.Rotation(pi/2,4,'X')); tube([(0,-.1,1.05),(0,-.22,1.05)],.03,'bronze',10); [tube([(0,-.21,1.05),(.225*cos(a),-.21,1.05+.225*sin(a))],.014,'bronze',6) for a in(.3,1.87,3.44,5.01)]; leaf(i)
    lathe('sd',[(0,.20),(.10,.15),(.26,.05),(.42,.0),(.40,-.03),(0,-.05)],'sand',center=(.05,-.10,.03),segs=22,smooth_ang=80); [tube([(x,-.36,.0),(x+.01,-.40,-.25),(x,-.41,-.75-.4*abs(sin(x*20)))],.022,'sand',5,.002) for x in(-.18,-.05,.08,.20)]
def d11():
    rn=random.Random(8)
    def rock(x0,x1,z0,z1,d):
        o=box('rk',x0,x1,-d,d,z0,z1,'rock',0); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=4,use_grid_fill=True); [setattr(v,'co',v.co+Vector([rn.uniform(-1,1)*.030 for _ in range(3)])) for v in bm.verts]; bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=.35)
    rock(-.78,-.50,-.06,2.02,.20); rock(.50,.80,-.06,1.96,.18); rock(-.86,.84,1.98,2.32,.23)
    A=arch(1.0,1.96,16); I=arch(.95,1.93,16); loft([(-.21,I),(-.23,I),(-.23,A),(-.19,A),(-.19,I)],'dgold',cap1=False); loft([(-.14,I)],'ink')
def dplain(m,rows,cols,casing): 
    frame_box(.92,2.0,.07,.07,casing,casing); i=len(geo.PARTS); panels(.92,2.0,m,.028,rows,cols); handle(.38,1.0,.028); leaf(i); [tube([(-.462,-.03,z-.05),(-.462,-.03,z+.05)],.011,'brass',6) for z in(.25,1.0,1.75)]
def dempty(): frame_box(1.0,2.0,.08,.09,'wood2','wood2')
def console():        # 人用尺寸的控制台：斜面、磨平的按鍵，只有「返回」是新的
    for s in(-1,1): plate('sd',[(-.30,0),(.30,0),(.30,.95),(.10,1.05),(-.34,.72)],[],((0,1,0),(0,0,1),(1,0,0),(s*1.02,0,0)),-.03,.03,'olive',.01)
    M=Matrix.Translation((0,-.12,.885))@Matrix.Rotation(.645,4,'X'); n=len(geo.PARTS); box('dk',-1,1,-.275,.275,-.03,.0,'grey',.008)
    rn=random.Random(2)
    for r in range(4):
        for c in range(17):
            if c in(8,): continue
            if rn.random()<.93: box('ky',-.93+c*.108,-.93+c*.108+.074,-.22+r*.085,-.22+r*.085+.055,0,.024,'key' if (c+r)%5 else 'grey',.008,1)
    box('rt',-.075,.075,-.21,-.05,0,.05,'red',.014); [knob_z(-.055+k*.055,.06+.05*(k%2)) for k in range(3)]; [p.data.transform(M) for p in geo.PARTS[n:]]
    box('bk',-1,1,.12,.30,.0,.95,'olive',.01); box('fr',-1,1,-.26,-.20,0,.70,'olive',.01); box('ft',-1.06,1.06,-.32,.32,-.05,.03,'blk',.01); slots(-.8,.8,.12,.40,-.262,8); [lathe('mt',[(0,.0),(.0,.0)],'blk') for _ in()]
    for k in range(5): n=len(geo.PARTS); lathe('gz',[(.07,0),(.085,.01),(.085,.03),(.075,.04)],'chrome',segs=20); lathe('gf',[(0,.02),(.074,.02)],'key',segs=20); box('nd',-.003,.003,-.01,.055,.022,.026,'red',0); M2=Matrix.Translation((-.72+k*.36,.115,1.02))@Matrix.Rotation(1.2,4,'X'); [p.data.transform(M2) for p in geo.PARTS[n:]]
def knob_z(x,y): lathe('kz',[(0,.04),(.016,.04),(.02,.03),(.022,0),(0,0)],'chrome',center=(x,y,0),segs=12)

def pack(P,N,C,M,I,UV=None):
    lo,hi=P.min(0),P.max(0); s=float((hi-lo).max()); u=np.c_[(P-lo)/s*65535,np.zeros(len(P))].round().astype('<u2'); b=[u.tobytes(),np.c_[N*127,np.zeros(len(N))].round().astype('i1').tobytes()]
    if C is not None: b+=[(np.clip(C,0,1)*255).round().astype('u1').tobytes(),(np.clip(M,0,1)*255).round().astype('u1').tobytes()]
    if UV is not None: b.append((UV*65535).round().astype('<u2').tobytes())
    I=I.astype('<u2'); assert len(P)<65536; b.append(I.tobytes()); return dict(n=len(P),i=int(I.size),lo=lo.round(5).tolist(),hi=hi.round(4).tolist(),s=round(s,6),d=base64.b64encode(b''.join(b)).decode())
YUP=np.array([[1,0,0],[0,0,1],[0,-1,0]],float)
DIRS=[]; ga=pi*(3-5**.5)
for i in range(56): z=1-(i+.5)/56; r=math.sqrt(1-z*z); DIRS.append((r*cos(ga*i),r*sin(ga*i),z))   # 半球方向，由上到下
def gather(parts,bvh,reach):
    P=[];N=[];C=[];M=[];I=[];b=0
    for o in parts:
        me=o.data; me.calc_loop_triangles(); k=o.data.materials[0].name; t=T[k]; seen={}; cn=[c.vector for c in me.corner_normals]; vs=me.vertices
        for tr in me.loop_triangles:
            for l,v in zip(tr.loops,tr.vertices):
                n=cn[l]; key=(v,round(n.x,2),round(n.y,2),round(n.z,2)); q=seen.get(key)
                if q is None:
                    q=seen[key]=b; b+=1; p=vs[v].co; P.append(p[:]); N.append(n[:]); a=0; h=Vector((0,0,1)) if abs(n.z)<.9 else Vector((1,0,0)); tx=n.cross(h).normalized(); ty=n.cross(tx); s=0;w=0
                    if t[4]<.5:
                        for dx,dy,dz in DIRS[:44:2]:
                            hit=bvh.ray_cast(p+n*.004,tx*dx+ty*dy+n*dz,reach); w+=dz; s+=dz*(1 if hit[0] is None else min(1,hit[3]/reach)**.7*.9)
                        a=s/w
                    else: a=1
                    C.append([math.sqrt(max(0,x)) for x in t[0]]+[a]); M.append([t[1],t[2],t[3]/16,t[4]])
                I.append(q)
    P=np.array(P)@YUP.T; N=np.array(N)@YUP.T; return P,N,np.array(C),np.array(M),np.array(I)
def build(name,fn):
    geo.PARTS.clear(); SCR.clear(); LEAF.clear(); fn(); ps=list(geo.PARTS)
    for o in ps:
        if o.matrix_world!=Matrix(): o.data.transform(o.matrix_world); o.matrix_world=Matrix()
    V=[];F=[];b=0
    for o in ps: me=o.data; V+=[v.co.copy() for v in me.vertices]; F+=[[b+i for i in p.vertices] for p in me.polygons]; b+=len(me.vertices)
    for v,_,f in SCR: V+=[Vector(q) for q in v]; F+=[[b+int(i) for i in t] for t in f]; b+=len(v)
    bvh=BVHTree.FromPolygons(V,F); out={}; lf=set(id(o) for o in LEAF); a=[o for o in ps if id(o) not in lf]; g=[o for o in ps if id(o) in lf]
    out['b']=pack(*gather(a,bvh,.45)); 
    if g: out['l']=pack(*gather(g,bvh,.45))
    if SCR: v,uv,f=SCR[0]; v=v@YUP.T; e=v[f]; n=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]); vn=np.zeros_like(v); [np.add.at(vn,f[:,i],n) for i in range(3)]; vn/=np.linalg.norm(vn,axis=1,keepdims=True); vn*=np.sign(vn[:,2:3].mean()); out['s']=pack(v,vn,None,None,f.ravel(),uv); out['s']['c']=[float(x) for x in ((v.min(0)+v.max(0))/2).round(4)]; out['s']['w']=[float(x) for x in (v.max(0)-v.min(0)).round(4)]
    print(name,{k:(q['n'],q['i']//3) for k,q in out.items()},flush=True); return out
ALL={'tv0':tv_big,'tv1':tv_console,'tv2':tv_monitor,'tv3':tv_portable,'tv4':tv_ball,'tv5':tv_deco,**{f'd{i}':globals()[f'd{i}'] for i in range(1,12)},'d0':dempty,'p0':lambda:dplain('pdoor',((.12,.85),(.95,1.85)),2,'wood2'),'p1':lambda:dplain('pdoor2',((.12,.62),(.74,1.24),(1.36,1.86)),2,'white'),'desk':console}
if __name__=='__main__':
    geo.reset(); out={}; only=sys.argv[3].split(',') if len(sys.argv)>3 else ALL
    for k in only: out[k]=build(k,ALL[k])
    json.dump(out,open(sys.argv[1],'w'),separators=(',',':'))
    if len(sys.argv)>2 and sys.argv[2]!='-':   # 白模預覽
        pass
