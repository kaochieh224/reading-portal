"""收進指定網站。只更新要求的資產，舊烘焙日誌仍可從 /tmp 匯入。"""
import ast, base64, json, os, re, shutil, sys
from pathlib import Path
from lmfix import fix

work=Path(os.environ.get('RP_WORK','/tmp'))
out=Path(sys.argv[1])/'assets'
bake=work/'bake'
meta=out/'meta.json'
M=json.loads((meta if meta.exists() else work/'site3/assets/meta.json').read_text())
assets=sys.argv[2:] or ['gate','floor','hall','ledge']
logs={}
for f in ('b6l','b6h2','b6g','bgA','bgD','bgY'):
    p=work/(f+'.log')
    if not p.exists(): continue
    for n,values in re.findall(r"## scale (\w+) (\{.*?\})",p.read_text(encoding='utf-8-sig')):
        logs.setdefault(n,{}).update(ast.literal_eval(values))
for n in assets:
    scales={}
    for tag in ('ADY' if n in ('gate','floor') else 'AD'):
        src=bake/f'{n}_{tag}.jpg'; k=src.with_suffix('.json')
        if k.exists():
            scales[tag]=json.loads(k.read_text())['scale']
        elif tag in logs.get(n,{}): scales[tag]=logs[n][tag]
        else: continue
        if not src.is_file(): raise FileNotFoundError(src)
    if not scales and len(sys.argv)==2: continue
    if n in ('gate','floor') and set(scales)!=set('ADY'):
        raise ValueError(f'{n} 缺少同批 A、D、Y 光照')
    for tag,v in scales.items():
        src=bake/f'{n}_{tag}.jpg'; dest=out/src.name
        if n=='floor' or src.with_suffix('.json').exists(): shutil.copyfile(src,dest)
        else: fix(str(src),str(dest),*((5,1.2) if n=='gate' else (9,2.2)))
        M.setdefault(n,{})[tag]=round(v,5)
    if n!='floor' and scales:
        data=base64.b64encode((bake/f'{n}.glb').read_bytes()).decode('ascii')
        (out/f'{n}.json').write_text(json.dumps({'glb':data}),encoding='ascii')
    print(n,M[n])
meta.write_text(json.dumps(M),encoding='utf-8')
