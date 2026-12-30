"""共用的暫存區、Cycles 裝置與光照貼圖編碼。"""
import os, json
from pathlib import Path
import bpy, cv2, numpy as np
import dn

ROOT=Path(os.environ.get('RP_WORK','/tmp'))
OUT=ROOT/'bake'
OUT.mkdir(exist_ok=True,parents=True)
def pano(name):
    p=ROOT/'pano'/name
    if not p.exists() and 'RP_WORK' in os.environ: p=Path(__file__).parent/'pano'/name
    return str(p)

def cycles(scene):
    scene.cycles.seed=41
    mode=os.environ.get('RP_DEVICE','CPU').upper()
    if mode=='CPU': return
    p=bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type=mode; p.refresh_devices()
    for d in p.devices: d.use=d.type==mode
    if not any(d.use for d in p.devices): raise RuntimeError('找不到 '+mode)
    scene.cycles.device='GPU'

def lights(tag):
    m=bpy.data.materials.get('lens')
    if m:
        e=m.node_tree.nodes['Principled BSDF'].inputs
        e['Emission Color'].default_value=(1,1,1,1)
        e['Emission Strength'].default_value=32 if tag=='A' else 0

def encode(im,name,tag,res,quality=90):
    w,h=im.size
    a=np.empty(w*h*4,'f'); im.pixels.foreach_get(a)
    rgb=np.ascontiguousarray(a.reshape(h,w,4)[:,:,:3])
    # 降噪前先抑制孤立的高亮樣本。平方根編碼前補滿圖島邊緣，避免縮圖時混到全黑的空白。
    rgb=np.nan_to_num(rgb,nan=0,posinf=0,neginf=0)
    mx=rgb.max(2)
    med=cv2.medianBlur(mx,3)
    rgb*=np.minimum(1.,(med*3.2+.025)/np.maximum(mx,1e-8))[:,:,None]
    rgb=np.maximum(dn.denoise(rgb),0)
    if name=='gate':
        mask=(mx>1e-9).astype('uint8')
        if np.any(mask):
            _,ix=cv2.distanceTransformWithLabels(1-mask,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
            rgb=rgb[mask>0][ix-1]
    rgb=rgb[::-1]
    if tag=='A' and name=='gate': rgb=rgb.mean(2,keepdims=True)
    bright=rgb.max(2)
    scale=max(float(np.percentile(bright[bright>0],99.65 if name=='gate' else 99.7)),1e-5)
    out=(np.sqrt(np.clip(rgb/scale,0,1))*255+.5).astype('uint8')
    dest=OUT/f'{name}_{tag}.jpg'
    if not cv2.imwrite(str(dest),out[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,quality,cv2.IMWRITE_JPEG_OPTIMIZE,1]):
        raise IOError(dest)
    (OUT/f'{name}_{tag}.json').write_text(json.dumps({'scale':scale,'samples':bpy.context.scene.cycles.samples,'size':res}))
    print('## baked',name,tag,round(scale,6),dest.stat().st_size,flush=True)
    return scale
