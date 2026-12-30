"""視閱書閣模型。單位公尺，Z 向上。尺寸常數同時給 refs.py 畫設計立面。"""
import math
from geo import *
pi=math.pi
def column(px,py,z0,H,s=1.0,name='col'):
    """柱：方形柱礎、圓環線腳、收分柱身、鐘形柱頭、頂板。H = 總高"""
    a=.47*s
    box(name+'_plinth',px-a,px+a,py-a,py+a,z0,z0+.17*s,'marble',.014)
    zb=.17*s; zt=H-.17*s; r0=.34*s; r1=.285*s
    p=[(.44*s,zb-.004)]+[(.40*s+.05*s*math.cos(t),zb+.06*s+.06*s*math.sin(t)) for t in [(-pi/2+pi*i/8) for i in range(9)]]
    p+=[(.385*s,zb+.135*s),(.36*s,zb+.17*s),(.365*s,zb+.19*s)]+[(.355*s+.028*s*math.cos(t),zb+.225*s+.032*s*math.sin(t)) for t in [(-pi/2+pi*i/6) for i in range(7)]]
    p+=[(r0+.012*s,zb+.275*s),(r0,zb+.33*s)]
    zs=zb+.33*s; ze=zt-.42*s
    for i in range(1,11):
        t=i/10; p.append((r0+(r1-r0)*t+.012*s*math.sin(pi*t),zs+(ze-zs)*t))
    p+=[(r1+.035*s,ze+.02*s),(r1+.035*s,ze+.055*s),(r1+.004*s,ze+.075*s)]
    for i in range(0,9):
        t=i/8; p.append((r1+.006*s+(.155*s)*(1-math.cos(t*pi/2)),ze+.10*s+.26*s*math.sin(t*pi/2)))
    p+=[(r1+.175*s,zt-.045*s),(r1+.175*s,zt+.004)]
    lathe(name+'_shaft',p,'marble',(px,py,z0),48)
    box(name+'_abacus',px-.49*s,px+.49*s,py-.49*s,py+.49*s,z0+zt,z0+H,'marble',.014)

# ---------- 精裝書 ----------
BK=dict(W=.82,H=1.15,T=.24,board=.02,over=.02,bulge=.035)
def book():
    W,H,T,b,ov,bu=(BK[k] for k in('W','H','T','board','over','bulge'))
    xs=-W/2+bu; xf=W/2; yo=T/2
    def side(off):
        h=yo-off; g=.010
        s=[(xf,-h),(xs+.085,-h),(xs+.066,-h+g*.7),(xs+.05,-h+g),(xs+.034,-h+g*.7),(xs+.018,-h)]
        n=12; R=[]
        for i in range(n+1):
            t=-pi/2-pi*i/n; R.append((xs-(bu-off)*abs(math.cos(t))**.8, h*math.sin(t) if True else 0))
        return s+R[0:]+[(x,-y) for x,y in reversed(s)]
    o=side(0); inn=side(b)
    poly=o+list(reversed(inn))
    # 去除重複點
    q=[poly[0]]
    for p in poly[1:]:
        if math.dist(p,q[-1])>1e-4: q.append(p)
    fr=((1,0,0),(0,1,0),(0,0,1),(0,0,0))
    plate('cover',q,[],fr,-H/2,H/2,'cloth',.004,2)
    h=yo-b+.0005; xe=W/2-ov
    pg=[(xs+.002-(bu-b)*math.cos(-pi/2+pi*i/12)*.96,h*math.sin(-pi/2+pi*i/12)) for i in range(13)]
    fe=[(xe-.014*math.cos(-pi/2+pi*i/10),h*math.sin(pi/2-pi*i/10)) for i in range(11)]
    plate('pages',pg+fe,[],fr,-H/2+ov,H/2-ov,'paper',0)
    for z in(-1,1):
        n=12; path=[((xs-(bu-b)*.6*math.cos(-pi/2+pi*i/n),h*.94*math.sin(-pi/2+pi*i/n),z*(H/2-ov+.002)),(0,0,1),(-math.cos(-pi/2+pi*i/n),math.sin(-pi/2+pi*i/n),0)) for i in range(n+1)]
        sweep('headband%d'%z,path,[(.007*math.cos(t),.007*math.sin(t)) for t in[2*pi*k/8 for k in range(8)]],'cloth')
    box('ribbon',.10,.118,-.0012,.0012,-H/2-.06,-H/2+ov+.02,'cloth',0)

# ---------- 書閣（半開間，右側） ----------
B=dict(L=6.0,xw=3.6,xb=6.0,z0=.30,zc=5.92,ra=2.4,zv=9.05,rl=2.0,case_x=4.95,case_y0=.62,case_y1=5.38,shelf=[.50,1.95,3.40],top=4.85,lay=1.1)
def bay():
    L=B['L']; z0=B['z0']; zc=B['zc']; ra=B['ra']; zv=B['zv']
    box('ledge',2.6,6.25,0,L,-.7,z0,'marble',.0)
    sweep('nosing',[((2.6,y,z0),(1,0,0),(0,0,1)) for y in(0,L)],[(0,-.10),(-.05,-.075),(-.06,-.03),(-.045,-.004),(-.02,.004),(.02,.004),(.02,-.10)],'marble')
    box('step',2.2,2.6,0,L,-.7,.10,'marble',0)
    # 拱廊牆（含桶形龕）
    U=((0,1,0),(0,0,1),(1,0,0),(0,0,0))
    ar=arc(L/2,zc,ra,pi,0,40)
    outer=[(0,zc),(L/2-ra,zc)]+ar[1:-1]+[(L/2+ra,zc),(L,zc),(L,zv),(0,zv)]
    plate('arcade',outer,[],U,3.6,6.02,'marble',0)
    # 拱邊線腳
    P=[((3.6,L/2+ra*math.cos(t),zc+ra*math.sin(t)),(0,math.cos(t),math.sin(t)),(-1,0,0)) for t in[pi*i/40 for i in range(41)]]
    sweep('archivolt',P,[(-.012,-.02),(-.012,.05),(.05,.075),(.10,.05),(.13,.05),(.22,.055),(.25,.085),(.31,.085),(.33,.05),(.33,-.02)],'marble')
    # 拱心石
    w0,w1=.17,.25; ks=[(L/2-w0,zc+ra-.05),(L/2+w0,zc+ra-.05),(L/2+w1,zc+ra+.44),(L/2-w1,zc+ra+.44)]
    plate('keystone',ks,[],U,3.44,3.66,'marble',.014)
    # 簷口
    pr=[(.02,-.44),(-.05,-.44),(-.05,-.36),(-.09,-.33),(-.09,-.24),(-.13,-.21),(-.20,-.15),(-.26,-.12),(-.26,-.04),(-.29,0),(.02,0)]
    sweep('cornice',[((3.6,y,zv),(1,0,0),(0,0,1)) for y in(0,L)],pr,'marble',cap=False)
    # 後牆＋弧窗
    rl=B['rl']; lu=arc(L/2,zc+.06,rl,pi,0,36)
    hole=lu
    plate('backwall',[(0.4,z0),(L-.4,z0),(L-.4,zv),(.4,zv)],[hole],U,6.0,6.2,'marble',0)
    Pw=[((6.0,L/2+rl*math.cos(t),zc+.06+rl*math.sin(t)),(0,math.cos(t),math.sin(t)),(-1,0,0)) for t in[pi*i/36 for i in range(37)]]
    sweep('winframe',Pw,[(-.07,-.10),(-.07,.05),(-.02,.07),(.05,.05),(.05,-.02),(0,-.02),(0,-.10)],'brass')
    box('winsill',5.93,6.10,L/2-rl-.05,L/2+rl+.05,zc-.01,zc+.10,'brass',.008)
    glass=[(L/2+(rl-.02)*math.cos(pi*i/36),zc+.08+(rl-.04)*math.sin(pi*i/36)) for i in range(37)]
    plate('glass_lunette',glass,[],U,6.055,6.075,'glass',0)
    bookcase(); 
    # 筒形拱頂（藻井）
    a1=math.acos(B['lay']/3.6)
    n=20; m=24
    f=lambda u,v:(Vector((3.6*math.cos(u),v,zv+3.6*math.sin(u))),Vector((math.cos(u),0,math.sin(u))))
    us=[a1*i/n for i in range(n+1)]; vs=[.25+(L-.5)*j/m for j in range(m+1)]
    grid_shell('vault',f,us,vs,.28,'marble',coffer=(4,6,.13,.20))
    zt=zv+3.6*math.sin(a1)
    sweep('layframe',[((B['lay'],y,zt),(1,0,0),(0,0,1)) for y in(0,L)],[(-.05,-.05),(.10,-.05),(.10,.10),(-.05,.10)],'brass',cap=False)
    for k in range(7):
        y=k*1.0
        if k<6: box('laybar%d'%k,0,B['lay']-.05,y-.02,y+.02,zt-.03,zt+.03,'brass',0)
    box('layrail',.53,.57,0,L,zt-.028,zt+.028,'brass',0)
    plate('glass_lay',[(0,0),(B['lay'],0),(B['lay'],L),(0,L)],[],((1,0,0),(0,1,0),(0,0,1),(0,0,zt)),.032,.044,'glass',0)
def pier():
    z0=B['z0']; zc=B['zc']; zv=B['zv']; a1=math.acos(B['lay']/3.6)
    column(4.05,0,z0,zc-z0)
    box('pier',4.52,6.25,-.6,.6,z0-.01,zc+.01,'marble',.02)
    rib=[((3.6*math.cos(t),0,zv+3.6*math.sin(t)),(math.cos(t),0,math.sin(t)),(0,1,0)) for t in[a1*i/24 for i in range(25)]]
    sweep('rib',rib,[(.06,-.26),(-.10,-.26),(-.13,-.22),(-.13,.22),(-.10,.26),(.06,.26)],'marble')
    box('ribtie',0,B['lay']+.06,-.2,.2,zv+3.6*math.sin(a1)-.09,zv+3.6*math.sin(a1)+.10,'brass',.01)
def bookcase():
    x0,x1=B['case_x'],5.99; y0,y1=B['case_y0'],B['case_y1']; ym=(y0+y1)/2; top=B['top']; z0=B['z0']
    box('case_l',x0,x1,y0,y0+.09,z0,top,'wood',.008); box('case_r',x0,x1,y1-.09,y1,z0,top,'wood',.008)
    box('case_m',x0+.015,x1,ym-.04,ym+.04,z0+.2,top-.01,'wood',.006)
    box('case_back',5.90,5.985,y0+.05,y1-.05,z0+.1,top,'wood',0)
    box('case_base',x0-.03,x1,y0+.085,y1-.085,z0,.50,'wood',.008)
    for i,z in enumerate(B['shelf'][1:]): 
        for a,b_ in((y0+.085,ym-.035),(ym+.035,y1-.085)): box('shelf%d'%i,x0+.01,x1,a,b_,z-.06,z,'wood',.006)
    pr=[(.0,-.03),(-.02,-.03),(-.02,.22),(-.04,.25),(-.09,.28),(-.10,.35),(-.13,.37),(-.13,.43),(.3,.43),(.3,-.03)]
    yy=[(y0,1),(y1,1)]
    sweep('crown',[((x0,y0-.06,top),(1,0,0),(0,0,1)),((x0,y1+.06,top),(1,0,0),(0,0,1))],pr,'wood')
    box('case_top',x0+.25,x1,y0-.055,y1+.055,top-.02,top+.425,'wood',0)
    for i,z in enumerate(B['shelf']): box('rail%d'%i,x0-.012,x0+.012 if i else x0-.028,y0+.10,y1-.10,z-.045,z-.015,'brass',.004) if i else None
    box('plate',x0-.05,x0-.012,ym-.55,ym+.55,top+.02,top+.17,'brass',.006)
    for k,y in enumerate((ym-1.2,ym+1.2)):
        pth=[]; n=10
        for i in range(n+1):
            t=pi*i/n; pth.append(((x0-.17-.21*math.cos(t)*-1*-1,y,top+.24+.26*math.sin(t)),(math.cos(t),0,-math.sin(t)) ,(0,1,0)))
        pth=[((x0-.12-.21+.21*math.cos(t)+.21,y,top+.41+.27*math.sin(t)),(math.cos(t),0,math.sin(t)),(0,1,0)) for t in[pi*i/n for i in range(n+1)]]
        sweep('arm%d'%k,pth,[(.016*math.cos(s),.016*math.sin(s)) for s in[2*pi*j/10 for j in range(10)]],'brass')
        cx=x0-.12-.21; cz=top+.41
        sh=[((cx+.10*math.cos(t),0,cz+.10*math.sin(t))) for t in[-.35+ (pi+.7)*i/14 for i in range(15)]]
        inn=[((cx+.088*math.cos(t),0,cz+.088*math.sin(t))) for t in[-.35+ (pi+.7)*i/14 for i in range(15)]][::-1]
        sweep('shade%d'%k,[((0,y-.6,0),(1,0,0),(0,0,1)),((0,y+.6,0),(1,0,0),(0,0,1))],[(a,c) for a,_,c in sh+inn],'brass',ang=50)
        lathe('lampcap%da'%k,[(.0001,-.597),(.094,-.597),(.094,-.582),(.0001,-.582)],'brass',(0,0,0),20); o=PARTS[-1]; o.data.transform(Matrix.Translation((cx,y,cz))@Matrix.Rotation(-pi/2,4,'X'))
        lathe('lampcap%db'%k,[(.0001,.582),(.094,.582),(.094,.597),(.0001,.597)],'brass',(0,0,0),20); o=PARTS[-1]; o.data.transform(Matrix.Translation((cx,y,cz))@Matrix.Rotation(-pi/2,4,'X'))
        box('lamp_tube%d'%k,cx-.03,cx+.03,y-.594,y+.594,cz+.015,cz+.045,'lamp',0)

# ---------- 吊燈 ----------
def pendant():
    lathe('rod',[(.0001,.34),(.018,.34),(.018,4.7),(.0001,4.7)],'brass',segs=12)
    lathe('capb',[(.0001,.27),(.12,.27),(.15,.30),(.13,.34),(.05,.40),(.03,.46),(.0001,.46)],'brass',segs=32)
    lathe('lamp_globe',[(max(.0001,.32*math.sin(pi*i/18)),-.32*math.cos(pi*i/18)) for i in range(19)],'lamp',segs=36)
    P=[((.42*math.cos(t),.42*math.sin(t),0),(math.cos(t),math.sin(t),0),(0,0,1)) for t in[2*pi*i/56 for i in range(56)]]
    sweep('ring',P,[(-.012,-.05),(.012,-.05),(.012,.05),(-.012,.05)],'brass',closed=True)
    for k in range(3):
        t=2*pi*k/3; c,s=math.cos(t),math.sin(t)
        sweep('strut%d'%k,[((.12*c,.12*s,.30),(0,0,1),(-s,c,0)),((.425*c,.425*s,.03),(0,0,1),(-s,c,0))],[(.009*math.cos(a),.009*math.sin(a)) for a in[2*pi*j/8 for j in range(8)]],'brass')

# ---------- 盡端圓窗牆 ----------
PW=dict(zc=5.0,ri=2.05,ro=3.25)
def portal():
    zc,ri,ro=PW['zc'],PW['ri'],PW['ro']; fr=((1,0,0),(0,0,1),(0,-1,0),(0,0,0))
    out=[(-6.25,-.7),(6.25,-.7),(6.25,9.05),(3.62,9.05)]+arc(0,9.05,3.62,0,pi,40)[1:-1]+[(-3.62,9.05),(-6.25,9.05)]
    plate('wall',out,[arc(0,zc,ro,0,2*pi,96)[:-1]],fr,-.3,.3,'marble',.0)
    ring=lambda r,pr,n,m,name:sweep(name,[((r*math.cos(t),0,zc+r*math.sin(t)),(math.cos(t),0,math.sin(t)),(0,1,0)) for t in[2*pi*i/n for i in range(n)]],pr,m,closed=True)
    ring(ro,[(-.10,-.36),(.16,-.36),(.20,-.31),(.20,.31),(.16,.36),(-.10,.36)],96,'marble','ring_out')
    ring(ri,[(-.08,-.22),(.04,-.24),(.09,-.16),(.09,.16),(.04,.24),(-.08,.22),(-.10,.15),(-.10,-.15)],96,'brass','ring_in')
    ring((ri+ro)/2,[(-.02,-.06),(.02,-.06),(.02,.06),(-.02,.06)],96,'brass','ring_mid')
    for k in range(24):
        t=2*pi*k/24; c,s=math.cos(t),math.sin(t)
        sweep('spoke%d'%k,[((r*c,0,zc+r*s),(-s,0,c),(0,1,0)) for r in(ri+.05,ro-.05)],[(-.018,-.05),(.018,-.05),(.018,.05),(-.018,.05)],'brass')
    plate('glass_ring',arc(0,zc,ro-.06,0,2*pi,96)[:-1],[arc(0,zc,ri+.03,0,2*pi,96)[:-1]],fr,-.01,.01,'glass',0)

# ---------- 入口立面 ----------
FA=dict(hw=10.5,H=12.6,door=1.9,dz=4.3,wx=[4.4,7.9],wr=.95,wz0=1.5,wz1=5.2)
def facade():
    hw,H,d,dz=FA['hw'],FA['H'],FA['door'],FA['dz']; fr=((1,0,0),(0,0,1),(0,1,0),(0,0,0)); z0=.30
    door=[(-d,-.7),(-d,dz)]+arc(0,dz,d,pi,0,40)[1:-1]+[(d,dz),(d,-.7)]
    outer=[(-hw,-.7)]+door+[(hw,-.7),(hw,10.4),(-hw,10.4)]
    wins=[]
    for x in FA['wx']:
        for s in(-1,1):
            r=FA['wr']; wins.append([(s*x-r,FA['wz0']),(s*x+r,FA['wz0'])]+arc(s*x,FA['wz1'],r,0,pi,24)[0:])
    plate('wall',outer,wins,fr,0,1.6,'marble',0)
    for i,w in enumerate(wins):
        cx=(w[0][0]+w[1][0])/2; r=FA['wr']; z1=FA['wz1']
        pts=[((cx-r,0,FA['wz0']),(-1,0,0))]+[((cx+r*math.cos(t),0,z1+r*math.sin(t)),(math.cos(t),0,math.sin(t))) for t in[pi-pi*k/24 for k in range(25)]]+[((cx+r,0,FA['wz0']),(1,0,0))]
        sweep('wtrim%d'%i,[(p,n,(0,-1,0)) for p,n in pts],[(-.012,-.02),(-.012,.06),(.05,.08),(.16,.08),(.20,.05),(.20,-.02)],'marble')
        box('wsill%d'%i,cx-r-.28,cx+r+.28,-.16,.3,FA['wz0']-.16,FA['wz0']+.004,'marble',.014)
        g=[(cx-r+.01,FA['wz0']+.01),(cx+r-.01,FA['wz0']+.01)]+arc(cx,z1,r-.01,0,pi,24)
        plate('glass_w%d'%i,g,[],fr,.52,.54,'glass',0)
        for x in(-.32,.32): box('mull%d%d'%(i,x>0),cx+x-.02,cx+x+.02,.47,.58,FA['wz0'],z1+math.sqrt(r*r-.32**2)-.01,'brass',0)
        for z in(2.4,3.3,4.2,5.2): box('tran%d%d'%(i,z*10),cx-r+.005,cx+r-.005,.475,.575,z-.02,z+.02,'brass',0)
    pts=[((-d,0,z0),(-1,0,0))]+[((d*math.cos(t),0,dz+d*math.sin(t)),(math.cos(t),0,math.sin(t))) for t in[pi-pi*k/48 for k in range(49)]]+[((d,0,z0),(1,0,0))]
    sweep('dtrim',[(p,n,(0,-1,0)) for p,n in pts],[(-.012,-.02),(-.012,.07),(.06,.10),(.14,.07),(.30,.07),(.34,.11),(.42,.11),(.45,.06),(.45,-.02)],'marble')
    ks=[(-.2,dz+d-.05),(.2,dz+d-.05),(.3,dz+d+.62),(-.3,dz+d+.62)]; plate('keyst',ks,[],fr,-.22,.05,'marble',.016)
    for i,x in enumerate((-9.75,-6.15,-2.95,2.95,6.15,9.75)): 
        column(x,-.55,z0,7.55-z0,1.12,'c%d'%i)
    ent=[(-10.45,7.55),(10.45,7.55),(10.45,7.95),(-10.45,7.95)]
    box('architrave',-10.45,10.45,-1.08,.05,7.55,7.98,'marble',.012); box('frieze',-10.4,10.4,-1.02,.05,7.98,9.05,'marble',.008)
    pr=[(.0,-.02),(-.06,-.02),(-.06,.06),(-.12,.10),(-.12,.20),(-.24,.25),(-.40,.30),(-.40,.40),(-.46,.46),(-.46,.52),(.9,.52),(.9,-.02)]
    def ret(prof): # 簷口沿正面並轉折回兩側
        X=10.4; Y=-1.02; z=9.05; path=[((-X,.05,z),(1,0,0),(0,0,1)),((-X,Y,z),(1,1,0),(0,0,1)),((X,Y,z),(-1,1,0),(0,0,1)),((X,.05,z),(-1,0,0),(0,0,1))]
        return path
    p2=[(a,b) for a,b in pr if a<.5]+[(.02,.52)]
    p2=[(0,-.02),(-.06,-.02),(-.06,.06),(-.12,.10),(-.12,.20),(-.24,.25),(-.40,.30),(-.40,.40),(-.46,.46),(-.46,.52),(0,.52)]
    sweep('cornice',ret(p2),p2,'marble'); box('corn_fill',-10.41,10.41,-1.03,.05,9.0,9.565,'marble',0)
    box('attic',-10.0,10.0,-.5,1.54,9.55,11.5,'marble',.015); box('attcap',-10.2,10.2,-.68,1.7,11.5,11.78,'marble',.03)
    for i,z in enumerate((.30,.10)): box('fstep%d'%i,-10.9-.45*i,10.9+.45*i,-1.5-.5*i,1.55-.05*i,-.72-.02*i,z,'marble',.02)
    glyphs('高捷的視閱清單',0,-1.02,8.515,.80,1.32,'/tmp/fonts/NotoSansTC-Bold.otf')
def post():
    lathe('base',[(.0001,-.7),(.30,-.7),(.30,.06),(.26,.10),(.20,.14),(.20,.30),(.12,.42),(.085,.55),(.07,.70),(.055,3.4),(.085,3.44),(.085,3.50),(.05,3.56),(.05,3.70),(.16,3.76),(.17,3.80),(.0001,3.80)],'dark',segs=28)
    lathe('lamp_g',[(max(.0001,.25*math.sin(pi*i/16)),4.03-.25*math.cos(pi*i/16)) for i in range(17)],'lamp',segs=32)
    lathe('hat',[(.0001,4.22),(.19,4.22),(.21,4.25),(.10,4.36),(.03,4.42),(.03,4.52),(.0001,4.56)],'brass',segs=28)

# ---------- 圓形放映廳（1/20 扇形） ----------
R=dict(n=20,rw=13.0,rp=8.4,z0=.30,H=5.0,ze=5.95,dome=7.4,ocu=2.3,sw=3.30,sh=1.856,sz=2.72)
def pol(r,a,z): return Vector((r*math.cos(a),r*math.sin(a),z))
def wedge():
    n=R['n']; h=pi/n; rw,rp,z0,ze=R['rw'],R['rp'],R['z0'],R['ze']; S=6; A=[-h+2*h*i/S for i in range(S+1)]
    ringp=lambda name,prof,m:sweep(name,[(pol(0,0,0),(math.cos(a),math.sin(a),0),(0,0,1)) for a in A],prof,m,cap=False)
    ringp('ledge',[(rp,-.7),(rp-.05,.20),(rp-.06,.265),(rp-.04,.296),(rp,.30),(rw+.5,.30),(rw+.5,-.7)],'marble')
    ringp('rstep',[(rp-.45,-.7),(rp-.45,.08),(rp-.43,.10),(rp+.02,.10),(rp+.02,-.7)],'marble')
    c=pol(rw-.75,-h,0); column(0,0,z0,R['H'],.92,'rc')
    for o in PARTS[-3:]: o.data.transform(Matrix.Translation((c.x,c.y,0))@Matrix.Rotation(-h,4,'Z'))
    ringp('entab',[(rw+.5,z0+R['H']),(rw-1.17,z0+R['H']),(rw-1.17,z0+R['H']+.26),(rw-1.20,z0+R['H']+.28),(rw-1.20,z0+R['H']+.42),(rw-1.30,z0+R['H']+.48),(rw-1.40,z0+R['H']+.52),(rw-1.40,z0+R['H']+.60),(rw-1.44,ze),(rw-1.44,ze+.04),(rw+.5,ze+.04)],'marble')
    r0=rw-1.2; H=R['dome']; ph1=math.acos(R['ocu']/r0)
    f=lambda u,v:(pol(r0*math.cos(u),v,ze+H*math.sin(u)),Vector((math.cos(v)*math.cos(u)/r0,math.sin(v)*math.cos(u)/r0,math.sin(u)/H)).normalized())
    us=[ph1*(i/20) for i in range(21)]; m=12; vs=[-h+2*h*j/m for j in range(m+1)]
    coffer_dome('dome',f,us,vs)
    ringp('oculus',[(R['ocu']-.12,ze+H*math.sin(ph1)-.115),(R['ocu']+.10,ze+H*math.sin(ph1)-.135),(R['ocu']+.14,ze+H*math.sin(ph1)-.045),(R["ocu"]+.05,ze+H*math.sin(ph1)+.163),(R['ocu']-.12,ze+H*math.sin(ph1)+.163)],'brass')
def coffer_dome(name,f,us,vs):
    # 每扇形一直行藻井，向上漸縮
    bm=bmesh.new(); V=[[bm.verts.new(f(u,v)[0]) for v in vs] for u in us]; G={}
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            fa=bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1])); G.setdefault(i//4,[]).append(fa)
    bm.normal_update()
    for k,fs in G.items():
        for st in range(2):
            w=min(e.calc_length() for e in fs[0].edges)*len(vs)
            bmesh.ops.inset_region(bm,faces=fs,thickness=(.10 if st==0 else .055)*max(.35,1-k*.17),depth=0,use_even_offset=True,use_boundary=True)
            vv=set(v for fa in fs for v in fa.verts)
            for v in vv:
                a=math.atan2(v.co.y,v.co.x); d=Vector((v.co.x/R['rw']**2,v.co.y/R['rw']**2,(v.co.z-R['ze'])/R['dome']**2)).normalized(); v.co+=d*.10
    shell(bm,V,lambda i,j:f(us[i],vs[j])[1],.30,lambda i,j:f(us[i],vs[j])[0])
    ob=finish(name,bm_mesh(bm,False),'marble'); ob.data.materials.append(mat('hidden'))
def wedge_panel():
    h=pi/R['n']; rw=R['rw']; w=rw*math.tan(h)+.06; fr=((0,1,0),(0,0,1),(1,0,0),(0,0,0)); a,b=R['sw']/2,R['sh']/2; z=R['sz']
    q=lambda e:[(-a-e,z-b-e),(a+e,z-b-e),(a+e,z+b+e),(-a-e,z+b+e)]
    plate('wall',[(-w,.28),(w,.28),(w,5.32),(-w,5.32)],[q(.10)],fr,rw,rw+.45,'marble',0)
    def frame(name,e,pr,m):
        P=[]; 
        for (y,zz),(sy,sz) in zip(q(e),((-1,-1),(1,-1),(1,1),(-1,1))): P.append(((rw,y,zz),(0,sy,sz),(-1,0,0)))
        sweep(name,P,pr,m,closed=True,ang=20)
    frame('mframe',.10,[(-.0,-.06),(-.0,.07),(.05,.10),(.14,.10),(.18,.06),(.18,-.02)],'marble')
    frame('bframe',.0,[(-.03,-.10),(-.03,.02),(.0,.045),(.06,.045),(.11,.01),(.11,-.10)],'brass')
    plate('glass_screen',q(-.02),[],fr,rw+.07,rw+.08,'glass',0)
    box('dado',rw-.05,rw+.05,-w-.012,w+.012,.27,.62,'marble',.012); box('chair',rw-.09,rw+.05,-w-.012,w+.012,1.36,1.46,'marble',.014)
    box('pl',rw-.06,rw+.02,-.45,.45,1.12,1.26,'brass',.006)
def wedge_door():
    h=pi/R['n']; rw=R['rw']; w=rw*math.tan(h)+.06; fr=((0,1,0),(0,0,1),(1,0,0),(0,0,0)); d=1.55; dz=3.2
    outer=[(-w,.28),(-d,.28),(-d,dz)]+arc(0,dz,d,pi,0,32)[1:-1]+[(d,dz),(d,.28),(w,.28),(w,5.32),(-w,5.32)]
    plate('wall',outer,[],fr,rw,rw+.6,'marble',0)
    pts=[((rw,-d,.3),(0,-1,0))]+[((rw,d*math.cos(t),dz+d*math.sin(t)),(0,math.cos(t),math.sin(t))) for t in[pi-pi*k/32 for k in range(33)]]+[((rw,d,.3),(0,1,0))]
    sweep('trim',[(p,n,(-1,0,0)) for p,n in pts],[(-.012,-.02),(-.012,.06),(.05,.08),(.20,.08),(.24,.04),(.24,-.02)],'brass')
# ---------- 中央放映機（旋轉畫筒） ----------
def zoe():
    lathe('ped',[(.0001,-.7),(2.3,-.7),(2.3,.10),(2.26,.14),(1.9,.14),(1.9,.30),(1.86,.34),(1.0,.36),(.62,.46),(.46,.62),(.40,.85),(.40,1.05),(.52,1.12),(.52,1.2),(.0001,1.2)],'marble',segs=64)
    lathe('dish',[(.0001,1.195),(.50,1.195),(.60,1.24),(1.10,1.50),(1.16,1.52),(1.16,1.58),(1.08,1.60),(.0001,1.60)],'brass',segs=64)
    n=19; r=1.05
    for k in range(n):
        a0=2*pi*k/n+.05; a1=2*pi*(k+1)/n-.05
        sweep('leaf%d'%k,[(pol(r,a0+(a1-a0)*i/6,0),(math.cos(a0+(a1-a0)*i/6),math.sin(a0+(a1-a0)*i/6),0),(0,0,1)) for i in range(7)],[(-.02,1.58),(.02,1.58),(.02,2.92),(-.02,2.92)],'brass')
    full=[2*pi*i/76 for i in range(76)]
    for nm,z in(('rimb',1.60),('rimt',2.90)):
        sweep(nm,[(pol(0,0,0),(math.cos(a),math.sin(a),0),(0,0,1)) for a in full],[(r-.05,z-.05),(r+.05,z-.05),(r+.06,z),(r+.05,z+.05),(r-.05,z+.05)],'brass',closed=True)
    lathe('lid',[(1.02,2.94),(1.10,2.97),(.95,3.10),(.55,3.24),(.30,3.30),(.30,3.42),(.36,3.46),(.30,3.56),(.10,3.64),(.05,3.85),(.0001,3.9)],'brass',segs=64)
    lathe('lamp_core',[(max(.0001,.30*math.sin(pi*i/16)),2.26-.52*math.cos(pi*i/16)) for i in range(17)],'lamp',segs=32)
    lathe('spindle',[(.0001,1.59),(.05,1.59),(.05,1.78),(.0001,1.78)],'brass',segs=16)
# ---------- DVD 盒（高 1.20，依實物 135×190×14 mm 放大） ----------
DV=dict(W=.853,H=1.20,T=.092,w=.010)
def rrect(x0,x1,y0,y1,rl,rr,n=6):
    P=[]
    for cx,cy,r,a in((x1-rr,y1-rr,rr,0),(x0+rl,y1-rl,rl,pi/2),(x0+rl,y0+rl,rl,pi),(x1-rr,y0+rr,rr,3*pi/2)): P+=[(cx+r*math.cos(a+pi/2*i/n),cy+r*math.sin(a+pi/2*i/n)) for i in range(n+1)]
    return P
def dvd():
    W,H,T,w=(DV[k] for k in('W','H','T','w')); fr=((1,0,0),(0,0,1),(0,-1,0),(0,0,0)); x0,x1=-W/2,W/2; hx=x0+.034
    def half(nm,sg):
        # 面板＋三邊圍框；sg=+1 前蓋（朝 -Y）
        a,b=(T/2-w,T/2) if sg>0 else (-T/2,-T/2+w)
        plate(nm+'_panel',rrect(hx,x1,-H/2,H/2,.002,.022),[],fr,a,b,'dark',.003)
        o=rrect(hx,x1-.002,-H/2+.002,H/2-.002,.002,.021); i=rrect(hx+.012,x1-.014,-H/2+.014,H/2-.014,.002,.012)
        notch=[]
        plate(nm+'_rim',o,[i],fr,*((.0004,T/2-w+.002) if sg>0 else (-T/2+w-.002,-.0004)),'dark',0)
    half('lid',1); half('tray',-1)
    # 書背
    n=8; r=.012; sp=[(hx-.004,-T/2)]+[(x0+r-r*math.sin(pi/2*i/n),-T/2+r-r*math.cos(pi/2*i/n)) for i in range(n+1)]+[(x0+r-r*math.cos(pi/2*i/n),T/2-r+r*math.sin(pi/2*i/n)) for i in range(n+1)]+[(hx-.004,T/2),(hx-.004,T/2-.004),(hx+.006,T/2-.004),(hx+.006,T/2-w-.004),(x0+w,T/2-w-.004),(x0+w,-T/2+w+.004),(hx+.006,-T/2+w+.004),(hx+.006,-T/2+.004),(hx-.004,-T/2+.004)]
    plate('spine',sp,[],((1,0,0),(0,1,0),(0,0,1),(0,0,0)),-H/2,H/2,'dark',0)
    cx=.02; zc=.0; R_=.379; Ry=lambda o,y:o.data.transform(T_((cx,y,zc))@Matrix.Rotation(pi/2,4,'X'))
    T_=Matrix.Translation
    lathe('disc',[(.048,-.004),(R_-.004,-.004),(R_,0),(R_-.004,.004),(.145,.004),(.142,.0052),(.139,.004),(.048,.004),(.047,0),(.048,-.004)],'paper',segs=96); Ry(PARTS[-1],.020)
    lathe('hub',[(.0001,-.02),(.095,-.02),(.095,-.006),(.045,-.006),(.045,.010),(.036,.014),(.0001,.014)],'dark',segs=40); Ry(PARTS[-1],.020)
    box('traybed',hx+.010,x1-.012,.026,T/2-w+.002,-H/2+.012,H/2-.012,'dark',0)
    for o in PARTS:
        o.data.set_sharp_from_angle(angle=math.radians(24))
        for p in o.data.polygons:
            if p.area>.01: p.use_smooth=False
ASSETS=dict(dvd=dvd,pier=pier,book=book,bay=bay,facade=facade,portal=portal,wedge=wedge,panel=wedge_panel,door=wedge_door,zoe=zoe,pendant=pendant,post=post)
