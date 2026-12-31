"""原生程序紋理。python maps.py 產生四色壁紙、舊漆水痕與公寓立面三張圖。"""
from pathlib import Path
import cv2
import numpy as np

OUT = Path(__file__).resolve().parents[3] / "site" / "worlds" / "w05"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(10505)
SIZE = 1024
y, x = np.mgrid[:SIZE, :SIZE].astype(np.float32)
cv2.setNumThreads(2)


def write(name, *channels):
    layer = np.stack(channels[::-1], axis=-1)
    out = np.rint(np.clip(layer, 0, 1)*255).astype("uint8")
    options = [cv2.IMWRITE_JPEG_QUALITY, 97]
    if hasattr(cv2, "IMWRITE_JPEG_SAMPLING_FACTOR"):
        options.extend([cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    ok, jpg = cv2.imencode(".jpg", out, options)
    if not ok:
        raise OSError(f"無法編碼 {name}.jpg")
    (OUT / (name + ".jpg")).write_bytes(jpg.tobytes())


def field(n, m=None):
    f = rng.standard_normal((m or n, n)).astype(np.float32)
    return cv2.remap(f, x*(n/SIZE), y*((m or n)/SIZE), cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)


def network(n):
    # 比較最近的兩個種點，將分界線略為扭曲，外圈也能接回來。
    k = SIZE/n
    u = (x + field(17)*3.2 + field(74)*.72 + field(220)*.24)/k
    v = (y + field(17)*3.2 + field(74)*.72 + field(220)*.24)/k
    a, b = np.floor(u).astype(int), np.floor(v).astype(int)
    fx, fy = rng.uniform(.03, .97, (2, n, n))
    d0 = d1 = np.full((SIZE, SIZE), 20)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            du = (a+i+fx[(a+i) % n, (b+j) % n]-u)
            dv = (b+j+fy[(a+i) % n, (b+j) % n]-v)
            d = np.sqrt(du*du+dv*dv)
            d1, d0 = np.minimum(d1, np.maximum(d0, d)), np.minimum(d0, d)
    return np.exp(-((d1-d0)*k)**2/.8).astype(np.float32)


def wallpaper():
    # 手繪四組可對花的版。先以兩倍解析度建立花莖和花版，上下左右各帶一個完整循環。
    from math import pi, sin, cos
    grid = 512
    size = grid*2
    atlas = np.zeros((1024, 1024, 3), np.float32)
    def paper(i, bg):
        page = np.zeros((size,size,3), np.uint8)
        page[:] = rgb(bg)
        return page
    def rgb(col):
        return tuple(bytes.fromhex(col))
    def stroke(pts,col,r=1,area=False):
        p = np.asarray(pts,dtype=np.float32)
        for dx in range(-1,2):
            for dy in range(-1,2):
                q=np.rint((p+[dx*grid,dy*grid])*2).astype(np.int32)
                if q[:,0].max()<-12 or q[:,1].max()<-12 or q[:,0].min()>=size+12 or q[:,1].min()>=size+12:continue
                if area: cv2.fillPoly(a,[q],rgb(col),cv2.LINE_AA)
                else:cv2.polylines(a,[q],False,rgb(col),max(1,int(2*r)),cv2.LINE_AA)
    def dot(cx,cy,r,c):
        for dx in range(-1,2):
            for dy in range(-1,2):
                cv2.circle(a,(round((cx+dx*grid)*2),round((cy+dy*grid)*2)),round(r*2),rgb(c),-1,cv2.LINE_AA)
    def leaf(x,y,ang,length,width,body,edge,vein,curve=0):
        def at(u,v):
            return x+length*u*cos(ang)-v*sin(ang),y+length*u*sin(ang)+v*cos(ang)
        def pt(u,d):
            return at(u, (curve+d*width*(.82+.26*u))*max(0,sin(pi*u))**.8)
        shape=[pt(k/23,d) for d in [-1,1] for k in (range(24) if d==-1 else reversed(range(24)))]
        stroke(shape,body,area=True)
        if edge:stroke(shape,edge,1.36)
        if vein:
            stroke([pt(k/24,0) for k in range(23)],vein,1)
            for k in range(3,8,2):
                for d in [-1,1]:stroke([pt(k/10,0),pt((k+1.4)/10,d*.87)],vein,.64)
    def finish(i):
        tile=cv2.resize(a,(grid,grid),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        row,col=divmod(i,2)
        atlas[row*grid:row*grid+grid,col*grid:col*grid+grid]=tile

    # 01 山茶。色塊套印，花心留米黃色。
    a=paper(0,'681f23')
    for u in [0,256]:
        for v in [0,256]:
            cx,cy=u+107,v+99+(u//256)*123
            stem=[(cx+72*sin(k*pi/33),cy+k*256/66) for k in range(67)]
            stroke(stem,'301b16',6)
            stroke(stem,'b08846',2)
            for j in range(8):
                xs,ys=stem[7+7*j]
                d=(-1)**j
                leaf(xs,ys,-.56 if d==1 else 3.89,54+(j%3)*13,12+j%2*3,'435039' if j%3 else '626340','ba8d55','af9357',d*9)
            for j in range(6):
                leaf(cx,cy,pi*j/3+.28,91,18,'394434','ceb376','bea663',12)
            for rad,n,col,edge in [(72,11,'a64130','dc9456'),(54,9,'c2683c','dfa86c'),(33,7,'943124','ecb875')]:
                for j in range(n):
                    angle=j*2*pi/n+rad*.09
                    leaf(cx,cy,angle,rad*(.986+.083*cos(12.7*j)),rad*.257,col,edge,None,rad*.097)
            dot(cx,cy,14,'5e201e')
            for n in range(11):dot(cx+12*cos(n*.573),cy+12*sin(n*.573),2.6,'eed28a')
            dot(cx,cy,6,'d69345')
    finish(0)

    # 02 麻質直條。窄帶間是向上攀的金葉。
    a=paper(1,'2e483d')
    for j in range(4):
        t=j*128
        for xx,w,c in [(0,39,'4b6050'),(0,22,'364334'),(23,4,'b49960'),(-23,4,'b49960'),
                       (30,2,'947548'),(-30,2,'947548'),(64,36,'657159'),(64,20,'867853'),(64,12,'374839')]:
            stroke([(t+xx,0),(t+xx,512)],c,w)
        for k in range(8):
            yy=k*64
            dot(t,yy,4,'d8c080')
            for d in [-1,1]:
                leaf(t,yy-8,-pi/2+d*.38,30,6,'8e8c5b','d6b979',None,d*4)
                dot(t+13*d,yy+7,1.9,'e5d5a2')
            dot(t+64,yy+32,3,'dac498')
    finish(1)

    # 03 茶金紙。菱格由細線、半月與四葉花交疊。
    a=paper(2,'ac7c46')
    for j in range(4):
        for k in range(3):
            cx=j*128; cy=k*512/3+j%2*512/6
            for scale,r,c in [(1,4,'754434'),(.92,2,'eed08f'),(.81,3,'5b4232'),(.75,1,'f2d29b'),(.55,5,'845737'),(.46,1,'d6ad61')]:
                pts=[(cx+dx*scale,cy+dy*scale) for dx,dy in [(0,-85.333),(64,0),(0,85.333),(-64,0),(0,-85.333)]]
                stroke(pts,c,r)
            for d in range(4):leaf(cx,cy,pi*.5*d,23,6,'63412f','e5b06d',None)
            dot(cx,cy,4,'ecd893')
            dot(cx+64,cy,10,'633927')
            dot(cx+64,cy,6,'cfac65')
            dot(cx+64,cy,2,'5c4834')
    finish(2)

    # 04 散落的白花、紅果，疏密交錯。
    a=paper(3,'384535')
    for j in range(6):
        for k in range(6):
            cx=(.3+j)*512/6
            cy=(.25+k+j%2*.5)*512/6
            stroke([(cx-17,cy+51),(cx+2,cy+17),(cx-2,cy+2)],'9d9b65',1.7)
            for angle in [-.49,3.64]:
                leaf(cx,cy+21,angle,31.7,6.4,'7d8557','baa46b',None,-5)
            for n in range(6):
                ang=pi*n/3
                leaf(cx,cy,ang,20,6,'d5c693' if (k+j)%3 else 'b56242','e4c68d',None,2.5)
            dot(cx,cy,5,'ca8448')
            for dx,dy in [(-36,-7),(-29,2),(-24,-8)]:dot(cx+dx,cy+dy,4,'c05c38')
    finish(3)
    paper_grain=1+field(338)*.029+field(82,156)*.023+field(440,43)*.012
    write('paper',*(np.moveaxis(atlas,-1,0)*paper_grain))


def patina():
    # R 受潮與大面積深淺，G 雨水、刷痕與木紋，B 舊漆與浮起的漆泡。沒有固定分格。
    broad=field(5)*.16+field(13)*.086+field(31)*.057+field(87)*.039+field(328)*.022
    drip=field(37,3)*.088+field(129,9)*.093+field(378,17)*.066+field(467,79)*.047
    crack=network(9)*np.clip((field(8)+.12)*1.23,0,1)
    tooth=field(480)*.061+field(225,42)*.038+field(64)*.029
    spots=.45+field(10)*.209+field(39)*.098+field(64)*.052+field(196)*.042+tooth
    peel=np.clip((spots-.895)*11,0,1)
    lip=np.exp(-((spots-.896)*39)**2)
    height=.54+tooth+field(113)*.036+lip*.204-.367*peel-.299*crack
    for j in range(380):
        x0,y0=rng.uniform(0,SIZE,2)
        r=rng.uniform(1.2,9)
        cv2.circle(height,(int(x0),int(y0)),int(r),.32,1,cv2.LINE_AA)
        cv2.circle(height,(int(x0),int(y0)-1),int(r),.85,1,cv2.LINE_AA)
    write('patina',.5+broad+tooth*.21,.51+drip+.047*field(19)+.027*field(339),height)



def facades():
    # 每格一扇窗，R 是牆面與騎樓的遮蔽，G 是玻璃透光，B 是窗沿、格柵與反射。
    cells = 8
    size = 256
    out = np.zeros((cells*size, cells*size, 3), np.float32)
    Y, X = np.mgrid[:size, :size].astype(np.float32)
    field64 = [cv2.resize(rng.normal(0, 1, (9, 96)).astype(np.float32), (size, size), interpolation=cv2.INTER_CUBIC) for _ in range(8)]
    for row in range(cells):
        for col in range(cells):
            c = out[row*size:row*size+size, col*size:col*size+size]
            lum = rng.uniform(.72, .96)
            c[:, :, 0] = lum*(1-.3*np.exp((Y-256)/24))
            def rect(x0, y0, x1, y1, rgb):
                c[max(0, y0):min(size, y1), max(0, x0):min(size, x1), :] = rgb

            # 層間分色、雨痕與垂直管道
            c[Y < 80, 0] *= .76
            c[(Y > 78) & (Y < 82), 0] *= .43
            c[:, :, 0] *= 1-np.clip(field64[col]*.095, 0, .38)
            c[(Y<9), 0] *= .42
            c[(Y<4), 0] = .94
            c[:, :, 0] *= 1-rng.uniform(0, .08, (1, size))
            if col in (1, 5):
                rect(5, 0, 19, 256, (.32, 0, 0))
                rect(7, 0, 13, 256, (.9, 0, .37))
                for cy in (35, 211):
                    rect(4, cy, 17, cy+3, (.78, 0, .15))

            l, r = (28, 229) if col % 4 else (50, 190)
            a, b = 61, 207
            if col in (2, 3, 6): a, b = 40, 217
            if col == 7: l, r, a = 94, 183, 108
            # 遮雨棚、深窗洞、滑窗與紗簾
            c[max(a-42, 0):b, l-6:r+7, 0] *= 1-.55*np.exp(-np.abs(Y[max(a-42, 0):b, :1]-a)/16)
            rect(l-4, a-4, r+4, b+4, (.19, 0, .04))
            rect(l, a, r, b, (.55, 0, .37))
            rect(l+4, a+3, r-3, b-3, (.09, 0, .09))
            n = 3 if col in (2, 3, 6) else 2
            panes = np.linspace(l+6, r-5, n+1, dtype=int)
            for u0, u1 in zip(panes, panes[1:]):
                gl = rng.uniform(.15, .86)
                rect(u0, a+6, u1-4, b-9, (.045, gl, .08+gl*.52))
                curtain = int(rng.uniform(0, .62)*(u1-u0))
                for j in range(u0+1, u0+curtain):
                    rect(j, a+8, j+1, b-11, (.10, .42+.14*np.sin(j*.55), .21))
                if rng.random() < .24:
                    for j in range(b-10, a+52, -5):
                        rect(u0, j, u1-3, j+2, (.22, gl*.71, .17))
                rect(u0, b-42, u1, b-38, (.13, 0, .18))
                rect(u1-5, a+1, u1-3, b-2, (.62, 0, .23))
            c[b-31:b, l:r, 1:] *= .65
            rect(l-9, a-3, r+7, a+3, (.89, 0, .26))
            rect(l-9, b+2, r+8, b+7, (.98, 0, .33))
            if (col+row)%3:
                # 凸窗防盜格
                for j in range(l+3, r, 14):
                    rect(j, a, j+2, b, (.16, 0, .06))
                    rect(j+2, a, j+3, b, (.59, 0, .29))
                for j in [a+17, a+27, b-28]:
                    rect(l, j, r, j+2, (.32, 0, .1))
            if (row+2*col)%5 < 2:
                # 舊窗機的支架、面板與圓風扇
                ox, oy = (146, 18) if col != 7 else (29, 34)
                rect(ox-3, oy-5, ox+68, oy+48, (.20, 0, 0))
                rect(ox, oy, ox+66, oy+48, (.92, 0, .16))
                rect(ox+53, oy+3, ox+55, oy+44, (.38, 0, .22))
                r0 = np.hypot(X-ox-26,Y-oy-24)
                c[r0<21] = (.23, 0, .04)
                c[(r0<20)&(r0%4<1)] = (.65, 0, .26)
                c[(r0<4)] = (.78, 0, .13)
            if col in (2, 3, 6):
                rect(0, 9, 256, 20, (.32, 0, .15))
                for j in range(4, 256, 13):
                    rect(j, 14, j+2, 79, (.39, 0, .10))
                    rect(j+2, 14, j+3, 79, (.86, 0, .3))
                rect(0, 75, 256, 81, (.85, 0, .42))
                rect(0, 71, 256, 75, (.25, 0, .12))
    write("facade", *np.moveaxis(out, -1, 0))


wallpaper()
patina()
facades()
