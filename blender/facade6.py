"""門廳的構件。Blender 用完整實體投影，網頁用 EXT_mesh_gpu_instancing 重複安裝同一組零件。"""
import math, random
import bpy
from mathutils import Matrix, Vector
import geo
from models2 import F, off, chev
from models3 import tube, cyl, bolt, rbox

geo.MATS.update(precast=(.32,.304,.284),steel=(.36,.34,.32), glazing=(.07,.095,.125), lens=(.76,.68,.53))
pi=math.pi
T=Matrix.Translation
X=(1,0,0); Y=(0,1,0); Z=(0,0,1)
kits={}
slots=[]
def reset():
    kits.clear(); slots.clear()

def fit(key, build, p, rot=None, scale=(1,1,1)):
    """每組原型只造一次。保留零件分件，腳本可逐件檢查支撐。"""
    M=T(p)@(rot if rot is not None else Matrix.Identity(4))@Matrix.Diagonal((*scale,1))
    if key not in kits:
        i=len(geo.PARTS); build()
        parts=geo.PARTS[i:]
        kits[key]=([(o.data,o.matrix_world.copy()) for o in parts],[])
    else:
        parts=[]
        for mesh,_ in kits[key][0]:
            o=bpy.data.objects.new(key,mesh)
            parts.append(o); geo.PARTS.append(o)
            if not geo.LAZY: bpy.context.collection.objects.link(o)
    src,placements=kits[key]
    placements.append(M)
    for o,(_,local) in zip(parts,src):
        o.matrix_world=M@local
        o['kit']=key

def block(n,x0,x1,y0,y1,z0,z1,m='iron',b=.006):
    return geo.box(n,*sorted((x0,x1)),*sorted((y0,y1)),*sorted((z0,z1)),m,b,1)
def rail(n,a,b,r=.007,m='steel',k=7):
    return tube(n,[a,b],r,m,k)
def plate(n,profile,x0,x1,m='conc',b=.012):
    return geo.plate(n,profile,[],(Y,Z,X,(0,0,0)),*sorted((x0,x1)),m,b,1)
def trim(n,outer,inner,y0,y1,m='iron',b=.003):
    return geo.plate(n,outer,[inner],F,y0,y1,m,b,1)
def rect(w,h,z=0):
    return [(-w,z-h),(w,z-h),(w,z+h),(-w,z+h)]

def lightwell():
    # 退進的透光面、壓條和外斜的石窗台。牆面在 y=0。
    trim('reveal',rect(.114,.184),rect(.082,.152),-.073,.037,'iron',.004)
    block('lit',-.087,.087,-.037,.008,-.157,.157,'lens',.004)
    block('transom',-.086,.086,-.064,-.036,.052,.065,'steel',.002)
    plate('sill',[(-.115,-.196),(-.115,-.18),(.027,-.156),(.027,-.196)],-.133,.133,'steel',.004)

def window(x,y,z,w,h,tilt=False):
    fit('lightwell',lightwell,(x,y,z),Matrix.Rotation(-math.atan(.2),4,'X') if tilt else None,(w/.16,1,h/.30))

def aperture():
    block('latch',-.086,.086,-.075,.065,-.15,.15,'iron',.014)
    block('ceramic',-.066,.066,-.102,-.069,-.127,.127,'steel',.009)
    block('diffuser',-.041,.041,-.128,-.097,-.103,.103,'lens',.01)
    for x in (-.049,.049):
        rail('guard',(x,-.128,-.108),(x,-.128,.108),.006)
        for z in (-.105,.105): rail('mount',(x,-.13,z),(x,-.083,z),.008)
    for z in (-.118,.119):
        block('hood',-.069,.069,-.156,-.089,z-.009,z+.009,'iron',.004)
        for x in (-.056,.056): bolt((x,-.076,z*1.13),(0,-1,0),.006)
    for z in (-.046,.046): rail('bar',(-.05,-.134,z),(.05,-.134,z),.004)
    cyl('gland',(0,-.04,-.171),(0,-.04,-.136),.019,'steel',8)

def jamb(s,k,d,y):
    # 兩根立管沿人字框，電纜藏在同一條檢修槽內，線盒落在燈殼後面。
    w,h=off((5.5,8.2),d+.45)
    def at(t): return (s*w*(1-t),y-.036,h*t)
    rail('raceway',at(.0002),at(5.08/6.5),.022,'iron',8)
    for q in range(1,6):
        t=q/6.5
        fit('bulkhead',aperture,(s*w*(1-t),y-.025,h*t))
        x,_,z=at(t-.067)
        block('cleat',x-.047,x+.047,y-.068,y+.08,z-.029,z+.029,'steel',.004)
    # 混凝土內緣的折板、兩側包腳及截水邊
    if k:
        a=off((5.5,8.2),d+.13); b=off((5.5,8.2),d+.038)
        t0=.002; t1=.995
        def L(p,t): return (s*p[0]*(1-t),p[1]*t)
        geo.plate('arris',[L(a,t0),L(a,t1),L(b,t1),L(b,t0)],[],F,y-.039,y+.06,'steel',.009,1)
    a,b=off((5.5,8.2),d+.17),off((5.5,8.2),d+.80)
    geo.plate('shoe',[(s*a[0],-.08),(s*b[0],-.08),(s*(b[0]-.34),.51),(s*(a[0]-.34),.51)],[],F,y-.12,y+.06,'iron',.025,1)
    for x in (.11,.43): bolt((s*(a[0]+x),y-.119,.137),(0,-1,0),.024)

def service():
    # 雙層鋼門、高窗、門弓器、門檻、把手。門檻落在平台上。
    block('liner',-.166,.166,-.036,.024,-.008,.423,'iron',.006)
    block('leaf',-.137,.137,-.055,-.033,.01,.398,'steel',.004)
    trim('light-rim',rect(.108,.077,.279),rect(.094,.063,.279),-.074,-.054,'iron',.003)
    block('translucent',-.095,.095,-.064,-.054,.215,.343,'lens',.003)
    for x in (-.046,0,.046): rail('grille',(x,-.072,.214),(x,-.072,.345),.003,'iron',6)
    for z in (.065,.164,.331):
        block('butt',-.151,-.112,-.058,-.032,z-.017,z+.017,'iron',.0015)
        cyl('hinge',(-.139,-.058,z-.018),(-.139,-.058,z+.018),.008,'iron',8)
        for h in (-.010,.010): bolt((-.121,-.057,z+h),(0,-1,0),.0024,'steel')
    block('kick',-.13,.13,-.060,-.054,.014,.068,'iron',.002)
    block('latch',.078,.119,-.063,-.054,.119,.207,'iron',.003)
    tube('pull',[(.097,-.06,.181),(.097,-.084,.181),(.09,-.087,.181),(.041,-.087,.181)],.005,'steel',8)
    block('lintel',-.198,.198,-.173,.016,.417,.435,'steel',.004)
    block('saddle',-.16,.16,-.107,-.023,-.006,.012,'steel',.004)
    block('reader',.177,.23,-.038,.014,.167,.253,'iron',.005)
    block('tag',.181,.226,-.042,-.036,.22,.242,'steel',.002)
    # 讀卡機上方的機電警示牌。圖記由薄鋼片沖切，兩側各用一根鉚釘。
    geo.plate('voltage',[(.204,.241),(.197,.230),(.204,.230),(.200,.221),(.211,.233),(.204,.233),(.210,.241)],[],F,-.0438,-.041,'iron',.00027,1)
    for x in (.186,.221): bolt((x,-.0415,.231),(0,-1,0),.0018,'iron')
    rail('feed',(.20,-.015,.229),(.20,-.015,.44),.006,'steel')
    for z in (.106,.126,.146): block('vent',-.11,.032,-.063,-.054,z,z+.006,'iron',.001)

    # 讀卡機面板、狹縫及兩顆固定螺絲。上方有獨立的電線接頭和滴水彎。
    block('face',.181,.226,-.045,-.036,.175,.218,'steel',.002)
    block('reader-slot',.187,.22,-.047,-.042,.205,.210,'iron',.001)
    for x in (.188,.219): bolt((x,-.044,.182),(0,-1,0),.0025,'iron')
    cyl('lead',(.2,-.015,.252),(.2,-.015,.270),.009,'iron',8)
    tube('loop',[(.2,-.015,.435),(.2,-.02,.46),(.179,-.021,.468),(.152,-.025,.453),(.148,-.06,.431)],.005,'iron',6)
    for x in (-.105,.105):
        bolt((x,-.059,.026),(0,-1,0),.0037,'steel')
        bolt((x,-.059,.056),(0,-1,0),.0037,'steel')
    # 門弓器與回轉臂固定在門楣下。
    block('closer',-.121,-.034,-.079,-.046,.37,.394,'iron',.003)
    tube('link',[(-.08,-.071,.39),(-.08,-.098,.402),(.036,-.083,.41),(.036,-.083,.426)],.004,'steel',6)

def marker():
    # 沿用原有步道燈位。底板錨定，柱內走線，頂部百葉遮光。
    block('pad',-.085,.085,-.085,.085,-.012,.039,'conc',.009)
    for i in (-1,1):
        for j in (-1,1): bolt((i*.058,j*.058,.038),Z,.009)
    geo.lathe('post',[(.061,.031),(.06,.062),(.039,.086),(.027,.52),(.034,.54),(.034,.575)],'iron',segs=10)
    geo.lathe('lantern',[(.05,.55),(.059,.572),(.057,.58),(.048,.588)],'steel',segs=10)
    geo.lathe('lamp',[(.044,.581),(.044,.655),(.041,.66)],'lens',segs=10)
    geo.lathe('shade',[(.06,.653),(.06,.664),(.041,.679)],'iron',segs=10)
    for u in range(4):
        a=u*pi/2; x=.044*math.sin(a); y=.044*math.cos(a)
        rail('guard',(x,y,.578),(x,y,.659),.004,'iron',5)

def nosing():
    # 角鋼包覆踏階前緣，防滑條嵌進鋼板上表面。螺絲退到兩側。
    plate('nosing',[(-.002,-.009),(.003,-.009),(.003,-.001),(.019,-.001),(.019,.002),(-.002,.002)],-.5,.5,'steel',.00055)
    block('inlay',-.469,.469,.004,.014,.001,.00275,'iron',.00036)
    for x in (-.483,.483): bolt((x,.009,.0016),Z,.002,'iron')

def stepflight(x0,x1,y,z0,z1):
    # 室外階梯，每階約 17 × 32 公分，梯段有底板，扶手回彎。
    n=round((z1-z0)/.029); run=.054; rise=(z1-z0)/n; a=y-n*run
    p=[(a,z0-.023)]
    for i in range(n):
        z=z0+rise*(i+1); p.extend([(a+i*run,z),(a+(i+1)*run,z)])
    p.extend([(y+.21,z1-.013),(y+.21,z0-.023)])
    plate('flight',p,x0,x1,'precast',.003)
    for i in range(n):
        fit('tread',nosing,((x0+x1)/2,a+i*run,z0+(i+1)*rise),scale=(x1-x0-.15,1,1))
    for x in (x0+.045,x1-.045):
        pts=[]
        for i in range(4):
            j=round((n-1)*i/3); yy=a+(j+.5)*run; z=z0+rise*(j+1)
            block('foot',x-.021,x+.021,yy-.019,yy+.019,z-.004,z+.011,'iron',.003)
            rail('baluster',(x,yy,z),(x,yy,z+.174),.009,'iron')
            pts.append((x,yy,z+.173))
        u,v=pts[0],pts[-1]
        tube('return',[(x,u[1]-.054,u[2]-.04),(x,u[1]-.054,u[2]-.012),(x,u[1]-.042,u[2]),u,v,(x,y+.074,v[2]),(x,y+.088,v[2]-.012),(x,y+.088,z1-.003)],.008,'steel',8)
        rail('lower',(x,u[1],u[2]-.076),(x,v[1],v[2]-.076))

def barrier(x0,x1,y,z):
    n=max(1,math.ceil(abs(x1-x0)/.42))
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        block('socket',x-.024,x+.024,y-.025,y+.025,z-.006,z+.017,'iron',.003)
        rail('stanchion',(x,y,z+.01),(x,y,z+.19),.008,'steel',6)
    for h in (.095,.19): rail('handrail',(x0,y,z+h),(x1,y,z+h),.008,'steel')
    block('toe',x0,x1,y-.008,y+.008,z+.017,z+.044,'iron',.002)

def gallery(s):
    # 可由檢修門踏出的鋼格柵平台，斜撐接回牆上。低處的雨水接頭可在這裡拆換。
    a,b=sorted((s*11.86,s*13.55))
    block('landing',a,b,-5.923,-5.409,.785,.854,'iron',.011)
    block('deck',a+.01,b-.01,-5.91,-5.438,.848,.879,'steel',.006)
    fit('service',service,(s*12.56,-5.50,.879))
    barrier(a+.018,b-.018,-5.883,.879)
    for x in (a+.055,a+.296,b-.303,b-.055):
        plate('knee',[(-5.92,.806),(-5.42,.806),(-5.42,.43),(-5.59,.50)],x-.032,x+.032,'steel',.009)
        block('seat',x-.075,x+.075,-5.546,-5.451,.42,.811,'iron',.006)
        for z in (.467,.75): bolt((x,-5.543,z),(0,-1,0),.014)
    for x in (a+.018,b-.018):
        for h in (.096,.19): rail('return',(x,-5.884,.879+h),(x,-5.451,.879+h))
    for i in range(12):
        yy=-5.872+.029*i
        block('grip',a+.036,b-.036,yy,yy+.008,.878,.883,'iron',.001)

    # 門後是連到塔內的設備間，不讓門和管夾伸出基座。
    block('vestibule',a-.095,b+.095,-5.50,4.9,.797,2.05,'conc',.049)
    block('coping',a-.14,b+.14,-5.68,2.56,2.01,2.14,'conc',.026)
    block('drip',a-.12,b+.12,-5.699,-5.575,2.028,2.061,'steel',.007)
    for x in (a+.12,b-.12):
        rail('loom',(x,-5.523,1.04),(x,-5.523,1.984),.016,'iron')
        for z in (1.13,1.74,1.97):
            block('keeper',x-.034,x+.034,-5.549,-5.467,z-.02,z+.02,'steel',.004)
    block('bus',a+.065,b-.065,-5.554,-5.48,1.632,1.683,'iron',.004)
    for i in range(6):
        x=a+.305+i*.156
        block('louvre',x,x+.105,-5.543,-5.478,1.725,1.901,'glazing',.004)
    rail('conduit',(s*12.76,-5.509,1.301),(s*12.76,-5.509,1.65),.008,'steel')

def joint(x,w,y,t,ymax):
    # 扶壁根部抗剪鍵與錨板，頂端的支承伸入後方牆身。
    block('abutment',x-w*.57,x+w*.57,ymax-1.2,ymax+7,t-4.38,t-.27,'conc',.064)
    block('bolster',x-w*.607,x+w*.607,ymax-1.36,ymax+1.66,t-3.73,t-3.29,'steel',.042)
    block('footing',x-w*.61,x+w*.61,y-.41,y+5.06,-.31,.59,'conc',.057)
    block('kerb',x-w*.548,x+w*.548,y-.22,y+4.83,.53,.75,'iron',.027)
    for s in (-1,1):
        cx=x+s*(w*.5-.12)
        block('flitch',cx-.158,cx+.158,y-.09,y+.15,.64,4.52,'steel',.021)
        for z in (1.04,2.63,4.15): bolt((cx,y-.089,z),(0,-1,0),.041)
    for z in (1.58,3.45):
        block('seam',x-w*.5+.06,x+w*.5-.06,y-.028,y+.06,z-.027,z+.027,'iron',.006)
    # 下緣的洩水孔和突出的導水嘴
    plate('spout',[(y-.185,.81),(y-.168,.899),(y+.1,.926),(y+.1,.817)],x-.185,x+.185,'steel',.012)
    block('grate',x-.139,x+.139,y-.184,y-.124,.836,.877,'iron',.004)

def saddle():
    geo.lathe('bearing',[(.255,0),(.291,.042),(.291,.087),(.248,.116),(.192,.125),(.139,.263),(.126,.385),(.101,.44)],'steel',segs=16)
    for j in range(8): bolt((.228*math.cos(j*pi/4),.228*math.sin(j*pi/4),.108),Z,.022,'iron')
    for z in (.39,.56,.85):
        geo.lathe('ferrule',[(.098,z-.025),(.132,z-.014),(.134,z+.017),(.105,z+.027)],'steel',segs=12)
    cyl('thimble',(0,0,.371),(0,0,.857),.102,'iron',12)

def socket(origin,axis,normal,gap):
    # 斜索法蘭完整落在楔形鋼座上。座底平貼錨板，兩側肋板把拉力傳回基座。
    n=Vector(normal); u=axis-n*axis.dot(n); c=axis.dot(n); s=u.length
    u.normalize(); w=u.cross(n); frame=(u,n,w,origin)
    a=.314*c; b=.314*s
    geo.plate('wedge',[(-a-.105,-gap),(-a,b+.01),(a,-b+.01),(a+.077,-gap)],[],frame,-.303,.303,'iron',.012,1)
    for sign in (-1,1):
        lo,hi=sorted((sign*.296,sign*.352))
        geo.plate('gusset',[(-a-.145,-gap+.006),(-a+.03,b-.077),(a+.058,-gap+.006)],[],frame,lo,hi,'steel',.008,1)
    fit('saddle',saddle,origin,axis.to_track_quat('Z','Y').to_matrix().to_4x4())

def stay(x,xt,yt,zt,y):
    # 錨頭沿垂纜切線，首末兩段都插入承壓套筒。
    a=Vector((x,y+.215,1.442)); b=Vector((xt,yt-.545,zt))
    def at(t): return a.lerp(b,t)-Vector((0,0,3.2*math.sin(pi*t)))
    tube('stay',[tuple(at(i/24)) for i in range(25)],.075,'iron',8)
    block('anchor',x-1.1,x+1.1,y-1.30,y+1,-.60,1,'conc',.105)
    block('shoe',x-.80,x+.8,y-.45,y+.85,.96,1.102,'iron',.024)
    for dx in (-.64,.64):
        for dy in (-.27,.66):
            bolt((x+dx,y+dy,1.092),Z,.054,'steel')
    socket(a,(at(.01)-a).normalized(),Z,.355)
    block('abutment',xt-.44,xt+.44,yt-.072,yt+5.4,zt-.58,zt+.61,'conc',.05)
    block('plate',xt-.36,xt+.36,yt-.12,yt+.055,zt-.47,zt+.48,'iron',.021)
    socket(b,(at(.99)-b).normalized(),(0,-1,0),.44)
    for i in (-1,1):
        block('rib',x+i*.838-.078,x+i*.838+.078,y-1.37,y-1.23,.08,.817,'iron',.017)
        for z in (.23,.69): bolt((x+i*.838,y-1.363,z),(0,-1,0),.037,'steel')
    for z in (.42,.78): block('joint',x-.992,x+.992,y-1.312,y-1.29,z-.012,z+.012,'steel',.003)

def clamp():
    block('tab',-.124,.124,-.003,.225,-.041,.041,'iron',.006)
    geo.lathe('clamp',[(.088,-.04),(.112,-.034),(.112,.034),(.088,.04)],'steel',segs=12)
    for i in (-1,1): bolt((i*.121,-.008,0),(0,-1,0),.021,'steel')

def runoff(s):
    # 簷口的集水斗 → 落水管 → 踢腳彎 → 地下排水溝，固定點都要落在結構上。
    x=s*9.98; y=-8.817
    block('funnel',x-.228,x+.228,-8.993,-8.495,22.02,22.67,'iron',.039)
    plate('hopper',[(-8.97,22.13),(-8.67,22.13),(-8.7,21.82),(-8.91,21.82)],x-.138,x+.138,'steel')
    block('mouth',x-.165,x+.165,-9.002,-8.96,22.432,22.581,'glazing',.009)
    for i in range(5):
        cx=x+(i-2)*.063
        rail('screen',(cx,-9.017,22.425),(cx,-9.017,22.595),.016,'steel',6)
    # 管線沿懸臂簷底後退，在側壁前轉入直管。
    pts=[(x,y,21.90),(x,y,16.14),(x,y+.055,15.92),(x,y+.23,15.801),(x,-8.36,15.72),(x,-7.92,15.51),(x,-5.59,15.01),(x,-3.17,14.37),(x,-2.46,14.19),(x,-2.25,14.037),(x,-2.20,13.86),(x,-2.20,1.05),(x,-2.264,.958),(x,-2.37,.901)]
    tube('leader',pts,.087,'iron',12)
    for z in (16.83,18.34,19.87,21.48): fit('clamp',clamp,(x,y,z))
    # 直管附在門廳的側翼牆，底部通到排水井。
    block('chase',x-.239,x+.239,-2.037,7.14,.61,13.73,'conc',.043)
    for z in (1.29,2.74,4.32,5.89,7.48,9.09,10.7,12.43): fit('clamp',clamp,(x,-2.20,z))
    for yy,zz in ((-7.96,15.51),(-5.59,15.01),(-3.05,14.34)):
        block('hanger',x-.112,x+.112,yy-.055,yy+.055,zz-.115,zz+.38,'steel',.009)
    block('catch',x-.31,x+.31,-2.79,-2.011,.868,.955,'iron',.016)
    for i in range(9):
        cx=x+(i-4)*.06
        block('grille',cx-.013,cx+.013,-2.76,-2.095,.947,.969,'steel',.004)

def strip():
    # 向下照明。遮光翼包住發光面，端蓋接到跨樑的鋼管。
    block('housing',-.383,.383,-.087,.087,-.065,.06,'iron',.018)
    block('opal',-.314,.314,-.036,.036,-.084,-.059,'lens',.006)
    for s in (-1,1):
        block('lip',-.35,.35,s*.037,s*.056,-.114,-.059,'steel',.005)
        block('end',s*.345,s*.373,-.066,.066,-.111,-.058,'iron',.006)
        cyl('cable-nut',(s*.362,0,-.028),(s*.417,0,-.028),.036,'steel',8)
        bolt((s*.356,0,-.109),(0,0,-1),.012,'steel')

def strap():
    block('strap',-.44,.44,-.014,.039,-.058,.058,'iron',.009)
    for x in (-.343,.343): bolt((x,.038,0),(0,1,0),.028,'steel')

def backfix(a,b):
    # 各道鋼襯板分別從背面錨固，留出兩側伸縮縫與檢修空間。
    for s in (-1,1):
        for u in (.081,.297,.521,.743,.912):
            x,z=s*(a[0]+b[0])*.5*(1-u),(a[1]+b[1])*.5*u
            dx,dz=s*(a[0]-b[0])*(1-u),(a[1]-b[1])*u
            rot=Matrix.Rotation(-math.atan2(dz,dx),4,'Y')
            fit('backfix',strap,(x,13.054,z),rot,(math.hypot(dx,dz)*.85,1,1))

def cornice():
    # 懸臂端的封邊、檢修步道、樑頭支承。跨中央光縫的構件只在底面。
    for s in (-1,1):
        a,b=sorted((s*.53,s*10.39))
        block('fascia',a,b,-8.719,-8.508,22.59,22.772,'steel',.024)
        block('drip',a,b,-8.735,-8.43,16.625,16.83,'iron',.021)
        block('sill',a,b,-8.902,-8.492,21.247,21.346,'conc',.015)
        block('ribbon',a+.09,b-.09,-8.623,-8.476,21.345,21.857,'glazing',.014)
        block('gutter',a,b,-8.733,-8.51,21.855,21.924,'steel',.011)
        # 通長的線槽接到兩端的立管旁
        block('tray',a,b,-8.68,-8.523,17.164,17.29,'steel',.011)
        for q in range(5):
            x=s*(1.55+q*1.92)
            block('pier',x-.061,x+.061,-8.724,-8.532,16.707,21.27,'iron',.014)
            block('head',x-.249,x+.249,-8.79,-8.475,16.75,17.131,'conc',.025)
        for k in range(1,6):
            x=s*k*1.9
            plate('capital',[(-8.525,16.72),(-8.525,15.59),(-8.123,15.29),(-7.79,15.31),(-7.57,16.63)],x-.287,x+.287,'conc',.036)
            block('keeper',x-.211,x+.211,-8.579,-8.475,15.763,16.444,'steel',.027)
            for z in (15.904,16.32): bolt((x,-8.572,z),(0,-1,0),.045,'iron')
        runoff(s)
    for s in (-1,1):
        # 跨樑接線。導管在燈殼處終止，另一端接回中線上的縱管。
        for xx in (2.85,6.65): fit('utility',strip,(s*xx,-5.60,15.073))
        for a,b in ((.74,2.456),(3.244,6.256),(7.044,9.98)):
            rail('branch',(s*a,-5.6,15.045),(s*b,-5.6,15.045),.022,'steel',8)
        for xx in (.74,1.9,3.8,5.7,7.6,9.5,9.98):
            x=s*xx
            block('sling',x-.048,x+.048,-5.664,-5.536,14.991,15.135,'iron',.012)
    for x in (-.74,.74):
        t=[(x,-8.216,15.465),(x,-5.6,14.983),(x,-3,14.424),(x,-.6,13.783),(x,1.6,13.267)]
        tube('conduit',t,.046,'steel',8)
        for _,yy,zz in t:
            block('hanger',x-.074,x+.074,yy-.055,yy+.055,zz-.053,zz+.274,'iron',.009)

def terrace(x0,x1,front,z,cap,wall,level):
    # 樓板前緣的滴水槽與連續窗楣，背面梁接到下一層的退台。
    a,b=x0+.091,x1-.091
    block('flashing',a,b,cap-.038,cap+.132,z-.309,z-.213,'steel',.012)
    block('sill',a,b,front-.235,front+.13,wall-.043,wall+.061,'conc',.012)
    if level<5:
        for x in (a+.32,b-.32):
            plate('joist',[(cap+.13,z-.283),(cap+.13,z-.42),(front+.081,z-.64),(front+.081,z-.276)],x-.083,x+.083,'conc',.013)

def sand():
    # 側風由左往右吹。背風側留長尾，迎風面薄，中央通道和積水區留空。
    r=random.Random(1729)
    def drift(x,y,l,w,h,ang):
        c,s=math.cos(ang),math.sin(ang)
        def pos(u,v,z): return (x+c*u-s*v,y+s*u+c*v,z)
        n=16; rings=[]; vs=[]; faces=[]
        shape=[r.uniform(.86,1.16) for _ in range(n)]
        for scale,height in ((1,-.054),(.86,.11),(.59,.44),(.24,.86)):
            ring=[]
            for i in range(n):
                a=i*2*pi/n; f=shape[i]*scale; u=math.cos(a)*f; v=math.sin(a)*f
                ring.append(len(vs))
                vs.append(pos((u*(1+u*.34)-.13)*l,(v*(1-.28*u)+.105*math.sin(4*u))*w,
                              height if height<0 else height*h*r.uniform(.9,1.09)))
            rings.append(ring)
        faces.append(rings[0][::-1])
        for lo,hi in zip(rings,rings[1:]):
            for i in range(n):
                j=(i+1)%n
                faces.extend(((lo[i],lo[j],hi[j]),(lo[i],hi[j],hi[i])))
        for i in range(n): faces.append((rings[-1][i],rings[-1][(i+1)%n],len(vs)))
        vs.append(pos(-.15*l,0,h))
        me=bpy.data.meshes.new('drift'); me.from_pydata(vs,[],faces)
        geo.finish('drift',me,'sand',ang=62)
    for s in (-1,1):
        for x,y in ((15.5,-17),(27,-20),(39,-17),(20,-28.3),(27.5,-25.8),(35,-23.3)):
            x*=s
            drift(x+1.41,y-.21,r.uniform(2.3,3.45),r.uniform(.72,1.17),r.uniform(.21,.39),-.14)
            drift(x-.71,y-.07,1.69,.67,r.uniform(.105,.195),-.095)
            drift(x+2.18,y-1.21,r.uniform(1.18,2.04),.304,.078,-.24)
        for x in (16,24,31,39.4,46):
            drift(x*s,-9.58,r.uniform(1.51,3.42),r.uniform(.5,1.3),r.uniform(.12,.257),-.112)
        for x,y in ((8.9,-5.61),(9.1,-6.12),(10.52,-9.86),(11.52,-10.22)):
            drift(s*x,y,r.uniform(.74,1.53),r.uniform(.38,.72),r.uniform(.086,.189),-.21)

# 活動鋼筋混凝土扶壁用同一種截面，導軌高度按各層樓高調整。行程只沿牆的縱剖面。
geo.MATS.update(blade=(.35,.329,.305), runner=(.24,.22,.20))
def blade():
    plate('blade',[(0,0),(.49,3.28),(2.55,9.61),(3,10),(3.65,9.84),(1.22,3.15),(.74,0)],-.5,.5,'blade',.056)
    # 保留四道正面鋼箍。上端越過軌尾時，第四道箍只束住混凝土，滑座留在下方。
    for z,f in ((1.2,.18),(3.04,.452),(6.56,1.56),(8.94,2.337)):
        block('band',-.51,.51,f-.067,f+.267,z-.086,z+.089,'runner',.018)
        for s in (-1,1):
            cyl('stud',(s*.386,f-.057,z),(s*.386,f-.118,z),.049,'runner',8)
    # 最上方軸承中心在板高 65.6%，其餘三對分攤荷重。滿行程仍有八片耐磨滑塊貼軌。
    for z,f in ((1.2,.18),(3.04,.452),(4.81,.988),(6.56,1.56)):
        block('tongue',-.263,.263,f+.585,f+1.873,z-.212,z+.215,'runner',.022)
        for sign in (-1,1):
            block('pad-slide',sign*.252,sign*.288,f+1.055,f+1.849,z-.145,z+.145,'runner',.008)
        block('sleeve',-.346,.346,f+.622,f+.926,z-.248,z+.249,'runner',.031)

def vane(x,w,z0,z1,d,over,bk,neighbour):
    slots.append((x,w,z0,z1,d,over,bk,neighbour))

def install():
    # 先依底座、窗台和鋼索找安裝位置。長行程另由 check_slides6.py 逐件掃過整段淨空。
    from mathutils.bvhtree import BVHTree
    from mathutils.geometry import convex_hull_2d
    V=[]; F=[]
    for o in geo.PARTS:
        me=o.data; base=len(V)
        V.extend(o.matrix_world@v.co for v in me.vertices)
        F.extend(tuple(base+i for i in t.vertices) for t in me.loop_triangles)
    wall=BVHTree.FromPolygons(V,F,all_triangles=True)
    keep=[]
    def hull(x,w,y,z,sy,h):
        # 預留安裝和檢修間隙。這裡的凸包只供排位，實際位移由 buttress.js 控制。
        pts=[Vector((y+f*sy+dy,z+u*h*.1+dz))
             for f,u in ((-.13,0),(.32,3.28),(2.37,9.62),(3,10.03),(3.71,9.87),
                         (4.245,9.21),(4.245,8.68),(3.47,6.30),(2.36,2.78),(2.09,.94),(.8,0))
             for dy in (-.52,.01) for dz in ((-.24,.51) if z>2 else (0,.51))]
        poly=[pts[i] for i in convex_hull_2d(pts)]
        n=len(poly)
        v=[(x+s*w*.527,*a) for s in (-1,1) for a in poly]
        f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        return BVHTree.FromPolygons(v,f)
    # 少量調整導座深度。只有與斜撐或上下層機構相交才側移。
    offsets=sorted(((a*.275,b*.3) for a in range(-11,12) for b in range(15)),
                   key=lambda ab: abs(ab[0])*1.6+ab[1])
    for x,w,z0,z1,d,over,bk,neighbour in slots:
        z=z0+.32 if z0 else .97
        if abs(x)<10.4 and 14.2<z<22.8: z=23.13  # 高於門廳懸臂簷
        y=z0*.3+min(d+.4,neighbour)-2.08
        h=z1+over+.5-z
        sy=min(1.,(1.28+(z1-z0)*.16)/3)
        for dx,depth in offsets:
            if abs(x+dx)+w*.55>max(abs(x)+w*.56,52*(1-z1/64)-.15): continue
            sweep=hull(x+dx,w,y-depth,z,sy,h)
            if wall.overlap(sweep) or any(a.overlap(sweep) for a in keep): continue
            # 當上下樓層重疊時，也要避開已安裝的滑軌。
            index=len(geo.PARTS)
            _mount(x+dx,w,z0,z,y-depth,h,sy,bk)
            vv=[]; ff=[]
            for o in geo.PARTS[index:]:
                if o.get('kit'): continue
                j=len(vv); vv.extend(o.matrix_world@v.co for v in o.data.vertices)
                ff.extend(tuple(j+i for i in t.vertices) for t in o.data.loop_triangles)
            seat=BVHTree.FromPolygons(vv,ff,all_triangles=True)
            if any(a.overlap(seat) for a in keep[::2]):
                for o in geo.PARTS[index:]: bpy.data.objects.remove(o,do_unlink=True)
                del geo.PARTS[index:]; kits['buttress'][1].pop()
                continue
            keep.extend((sweep,seat)); break
        else: raise ValueError(('沒有足夠行程',x,z0))

def _mount(x,w,z0,z,y,h,sy,bk):
    fit('buttress',blade,(x,y,z),scale=(w,sy,h*.1))
    def profile(a,cut=0):
        return [(y+(f+a)*sy,z+u*h*.1) for f,u in ((cut*.149,cut),(.49,3.28),(2.55-cut*.325,9.61-cut))]
    plate('spine',profile(1.97)+[(y+4.12*sy,z+h-.092),(bk-.21,z+h-.54),(bk-.21,z0-.038),(y+2.11*sy,z0-.038)],x-w*.41,x+w*.41,'conc',.039)
    for s in (-1,1):
        side=x+s*w*.383
        plate('guide',profile(1.215)+profile(2.156)[::-1],side-.061*w,side+.061*w,'iron',.015)
        plate('rail',profile(1.106,.066)+profile(1.474,.066)[::-1],side-.095*w,side+.095*w,'steel',.019)
        # 接頭伸到牆內，中央留一道可見深縫。
        for u,f in ((.126,.18),(.336,.524),(.666,1.593),(.92,2.45)):
            yc=y+(f+1.65)*sy; zc=z+h*u
            block('bearing',side-.09*w,side+.09*w,yc-.188*sy,yc+.56*sy,zc-.084,zc+.084,'steel',.019)
    if z0==0:
        block('plinth',x-w*.61,x+w*.61,y-.184,y+2.38,.736,.94,'conc',.033)
        block('runner-bed',x-w*.522,x+w*.522,y-.084,y+1.73,.923,.959,'iron',.01)
