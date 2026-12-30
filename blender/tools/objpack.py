"""objpack.py <世界編號> <glb 資料夾> <輸出資料夾>：把象徵物件的 GLB 壓成網站用的量化格式
每件合併成一個網格；頂點帶底色、粗糙度、金屬度與貼圖層。LOD1 全部放在 obj<世界>.json，LOD0 各自一檔。"""
import json,struct,sys,os,base64,numpy as np
W,src,out=sys.argv[1:4]; os.makedirs(out+'/obj',exist_ok=True); OLD=False; TX=['none','steel','nickel','brass','lacquer','grain','hide','stencil','timber','twill','washi','slip'] if OLD else ['none']  # 第 8 世界用舊的 11 層；其他世界各自收集，貼圖由 objtex.py 產生
def layer(g,m,q):  # 貼圖層編號；名稱是「底色|法線」，沒有底色的寫成「|法線」
    e=lambda t:os.path.basename(g['images'][g['textures'][t['index']]['source']]['uri'])[:-4]; c=e(q['baseColorTexture']) if 'baseColorTexture' in q else ''
    if OLD: return 0 if not c else TX.index(c) if c in TX else (miss.add(c) or 1)
    n=e(m['normalTexture'])[:-2] if 'normalTexture' in m else ''; r=e(q['metallicRoughnessTexture'])[:-3] if 'metallicRoughnessTexture' in q else ''
    if not (c or n or r): return 0
    k=c+'|'+n+'|'+r; k in TX or TX.append(k); return TX.index(k)
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}; miss=set()
def load(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); return g,b[28+n:]
def acc(g,B,i):
    a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; dt=np.dtype(CT[a['componentType']]); c=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0) or dt.itemsize*c
    raw=np.frombuffer(B,np.uint8,count=st*(a['count']-1)+dt.itemsize*c,offset=o); r=np.lib.stride_tricks.as_strided(raw,(a['count'],dt.itemsize*c),(st,1)); r=np.ascontiguousarray(r).view(dt).reshape(a['count'],c).astype(np.float64)
    return r/np.iinfo(dt).max if a.get('normalized') else r
def lod(g,B,k):
    P,N,UV,C,M,I,A,GL=[],[],[],[],[],[],[],[]; base=0  # A：不透明材質存 255−自發光（每單位 51），玻璃存不透明度
    for ni in g['scenes'][k]['nodes']:
        nd=g['nodes'][ni]; assert not any(q in nd for q in('matrix','rotation','scale','translation','children')),nd
        for p in g['meshes'][nd['mesh']]['primitives']:
            a=p['attributes']; m=g['materials'][p['material']]; q=m['pbrMetallicRoughness']; X=m.get('extensions',{}); tr=X.get('KHR_materials_transmission',{}).get('transmissionFactor',0); al=q.get('baseColorFactor',[1]*4)[3]; gl=tr>.5 or m.get('alphaMode')=='BLEND' and al<.95; ef=np.array(m.get('emissiveFactor',[0]*3))*X.get('KHR_materials_emissive_strength',{}).get('emissiveStrength',1); ps=acc(g,B,a['POSITION']); n=len(ps); f=np.array(q.get('baseColorFactor',[1]*4))[:3]; c=np.tile(f,(n,1))
            if 'COLOR_0' in a: c=c*acc(g,B,a['COLOR_0'])[:,:3]
            if ef.max()>0 and 'emissiveTexture' not in m and not gl: c=np.tile(ef/ef.max(),(n,1))  # 發光面用發光的顏色
            GL.append(gl); A.append(np.full(n,round(255*(1-tr if tr>.5 else al)) if gl else 255-min(255,round(ef.max()*51)))); t=layer(g,m,q)
            uv=acc(g,B,a['TEXCOORD_0']) if 'TEXCOORD_0' in a else np.zeros((n,2)); I.append(acc(g,B,p['indices'])[:,0].astype(np.uint32)+base); base+=n
            P.append(ps); N.append(acc(g,B,a['NORMAL'])); UV.append(uv); C.append(c); M.append(np.tile([t,q.get('roughnessFactor',1)*255,q.get('metallicFactor',1)*255,m.get('normalTexture',{}).get('scale',1)*127],(n,1)))
    gi=sum(len(i) for i,k in zip(I,GL) if k); I=[i for i,k in zip(I,GL) if not k]+[i for i,k in zip(I,GL) if k]; A=np.concatenate(A)  # 玻璃的三角形排在最後
    P,N,UV,C,M,I=map(np.concatenate,(P,N,UV,C,M,I)); lo,hi=P.min(0),P.max(0); s=(hi-lo).max() or 1
    u=(P-lo)/s*65535; out=b''.join([np.c_[u,np.zeros(len(u))].round().astype('<u2').tobytes(),np.c_[N*127,np.zeros(len(u))].round().astype('i1').tobytes(),UV.astype('<f2').tobytes(),np.c_[np.sqrt(np.clip(C,0,1))*255,A].round().astype('u1').tobytes(),np.clip(M,0,255).round().astype('u1').tobytes(),I.astype('<u2' if len(u)<65536 else '<u4').tobytes()])
    return dict(n=len(u),i=len(I),**({'gi':gi} if gi else {}),lo=lo.round(5).tolist(),s=round(float(s),6),d=base64.b64encode(out).decode())
pack={}; L={o['id']:o for o in json.load(open('/tmp/objs.json'))}; tot=0
for f in sorted(os.listdir(src)):
    if not f.endswith('.glb'): continue
    i=f[:-4]; g,B=load(src+'/'+f); pack[i]={**lod(g,B,1),'o':L[i]['object'],'y':L[i]['why'],'z':L[i]['size_m']}; json.dump(lod(g,B,0),open(f'{out}/obj/{i}.json','w'),separators=(',',':')); tot+=os.path.getsize(f'{out}/obj/{i}.json')
if not OLD:  # 高精度版依 /tmp/ids<世界>（場景順序）每四件一包
    ids=[i for i in open('/tmp/ids'+W).read().split() if i in pack]; pack['_']={'tx':TX[1:],'near':ids}
    for k in range(0,len(ids),4): json.dump({i:json.load(open(f'{out}/obj/{i}.json')) for i in ids[k:k+4]},open(f'{out}/obj/{W}_{k//4}.json','w'),separators=(',',':'))
    for i in ids: os.remove(f'{out}/obj/{i}.json')
if not OLD: open('/tmp/tx'+W+'.txt','w').write('\n'.join(TX[1:]))
json.dump(pack,open(f'{out}/obj{W}.json','w'),ensure_ascii=False,separators=(',',':')); print(len(pack)-(not OLD),'件  中景合計',os.path.getsize(f'{out}/obj{W}.json')//1000,'KB  近景合計',tot//1000,'KB  未知貼圖',miss)
