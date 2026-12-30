"""沙漠版模型驗收：固定正交相機；參考輪廓 vs 模型輪廓 IoU、熱力圖、裁切、四視角、前後對比。用法 qa2.py 輪次 [資產]"""
import sys,os,json,math; sys.path.insert(0,os.path.dirname(__file__))
import bpy,numpy as np,cv2
from mathutils import Vector
import importlib.util,types
src=open(os.path.join(os.path.dirname(__file__),'qa.py')).read().split("os.makedirs(f'{OUT}/r{rnd}'")[0]
import geo,models,models2,refs; g={'__file__':__file__}; exec(src.replace("names=sys.argv[2:] or","names=sys.argv[2:] or ['gate','shelf','arch','stele'] or"),g)
OUT='/tmp/qa2'; RES=480; rnd=int(sys.argv[1]); names=sys.argv[2:] or ['gate','shelf','arch','stele']
g['CAM'].update({'gate':((0,5,14.2),62),'shelf':((0,.15,.0),10.4),'arch':((0,0,11.6),26),'stele':((0,0,0),4.6)}); [g['FRONT'].__setitem__(n,-90) for n in names]
def ref(n):
    px=RES/g['CAM'][n][1]; cx,_,cz=g['CAM'][n][0]; M=np.zeros((RES,RES),np.uint8); P=lambda pts:np.int32([[(RES/2+(x-cx)*px)*16,(RES/2-(z-cz)*px)*16] for x,z in pts]); fill=lambda pts,c=255:cv2.fillPoly(M,[P(pts)],c,cv2.LINE_8,4)
    if n=='gate': # 直接取高捷參考圖：外框頂點與左右腳的像素座標，換算成公尺
        k=30/428; q=lambda x,y:((x-779)*k,(568-y)*k); fill([q(393,568),q(780,140),q(1165,568)]); fill([(-5.5,0),(0,8.2),(5.5,0)],0)
        for i in range(4): a=models2.off(models2.TRI[8],.10+i*.5); b=models2.off(models2.TRI[8],i*.5); fill(models2.chev(a,b))
        for s in(-1,1): fill([(s*5.62,-.4),(s*27.6,-.4),(s*27.6,.16),(s*5.62,.16)])
    if n=='shelf': fill([(-2.44,-2.36),(2.44,-2.36),(2.44,2.27),(-2.44,2.27)]); fill([(-2.6,2.17),(2.6,2.17),(2.6,2.33),(-2.6,2.33)]); fill([(-2.62,2.32),(2.62,2.32),(0,4.44)]); fill([(-2.54,-2.375),(2.54,-2.375),(2.54,-2.175),(-2.54,-2.175)])
    if n=='arch':
        for k in(1,-1):
            o=[(11.3,-.3),(11.3,5)]+[(-11+22.3*math.cos(math.acos(11/22.3)*i/50),5+22.3*math.sin(math.acos(11/22.3)*i/50)) for i in range(51)]; q=[(-11+21.7*math.cos(math.acos(11/21.7)*i/50),5+21.7*math.sin(math.acos(11/21.7)*i/50)) for i in range(50,-1,-1)]+[(10.7,5),(10.7,-.3)]
            fill([(k*x,z) for x,z in o+q]); fill([(k*10.38,-.4),(k*11.62,-.4),(k*11.62,.34),(k*10.38,.34)]); fill([(k*10.53,.33),(k*11.47,.33),(k*11.47,.62),(k*10.53,.62)])
    if n=='stele': fill([(-1.86,-1.1),(1.86,-1.1),(1.86,1.1),(-1.86,1.1)]); fill([(-.9,-1.3),(.9,-1.3),(.9,-1.09),(-.9,-1.09)])
    return M
D=f'{OUT}/r{rnd}'; prev=f'{OUT}/r{rnd-1}'; os.makedirs(D,exist_ok=True); A=[];B=[];log={}; lab,on=g['lab'],g['onwhite']
for n in names:
    geo.reset(); cam,li=g['setup'](); models2.ASSETS[n](); parts=list(geo.PARTS); rep=g['checks'](parts)
    for m in bpy.data.materials:
        if m.name=='lamp': b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.4,.8,1); b.inputs['Emission Strength'].default_value=1
    for v in g['OFF']: g['shoot'](cam,li,n,v,f'{D}/{n}_{v}.png')
    M=(cv2.imread(f'{D}/{n}_front.png',-1)[...,3]>127).astype(np.uint8)*255; R=ref(n)
    if n=='shelf': c=int(RES/2+2.39*RES/10.4); M[c:]=0; R[c:]=0   # 岩塊是自由形，不列入輪廓比對
    iou=((M>0)&(R>0)).sum()/((M>0)|(R>0)).sum(); X=((M>0)!=(R>0)).astype(np.uint8); hd=cv2.distanceTransform(X,cv2.DIST_L2,5); heat=cv2.GaussianBlur(np.clip(hd*28,0,255).astype(np.uint8),(9,9),0)
    base=cv2.cvtColor(255-(R//5),cv2.COLOR_GRAY2BGR); cm=cv2.applyColorMap(np.clip(heat.astype(int)*3,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO); al=np.clip(heat[...,None]/40.,0,1); hm=(base*(1-al)+cm*al).astype(np.uint8); cv2.drawContours(hm,cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0],-1,(190,90,0),1)
    k=np.unravel_index(np.argmax(heat),heat.shape); s=70; cy,cx=[min(max(int(q),s),RES-s) for q in k]; cr=lambda p:cv2.resize(on(p)[cy-s:cy+s,cx-s:cx+s],(RES,RES),interpolation=cv2.INTER_CUBIC)
    A.append(np.hstack([lab(hm,f'{n} IoU {iou:.4f}'),lab(cr(f'{prev}/{n}_front.png'),'before crop'),lab(cr(f'{D}/{n}_front.png'),'after crop')]))
    hv=lambda d,t:np.hstack([lab(on(f'{d}/{n}_{v}.png'),f'{t} {n} {v}') for v in g['OFF']]); B.append(hv(D,'after') if not os.path.exists(f'{prev}/{n}_front.png') else np.vstack([hv(prev,'before'),hv(D,'after')]))
    log[n]=dict(iou=round(float(iou),4),max_dev_px=round(float(hd.max()),1),tris=g['tris'](parts),**rep); print('##',n,json.dumps(log[n],ensure_ascii=False)[:600])
json.dump(log,open(f'{D}/log.json','w'),ensure_ascii=False,indent=1); cv2.imwrite(f'{D}/A.png',np.vstack(A)); cv2.imwrite(f'{D}/B.jpg',np.vstack(B))
