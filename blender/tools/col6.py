import sys; sys.path.insert(0,'/tmp/w3')
import re,json,base64,os,shutil,sys
from lmfix import fix; S=sys.argv[1]; O=S+'/assets/'; M=json.load(open('/tmp/site3/assets/meta.json'))
for n in('arch','camp','scaffold','lantern','stele'):
    M.pop(n,None); [os.remove(O+f) for f in os.listdir(O) if re.match(n+r'(\.json|_[ADY]\.jpg)$',f)]
for f in('b6l','b6h2','b6g','bgA','bgD','bgY'):
    p=f'/tmp/{f}.log'
    if not os.path.exists(p): continue
    t=open(p).read()
    for m in re.finditer(r"## scale (\w+) (\{.*?\})",t):
        n,d=m[1],eval(m[2]); M.setdefault(n,{}); M[n].update({k:round(v,5) for k,v in d.items()})
        for k in d: (shutil.copyfile(f'/tmp/bake/{n}_{k}.jpg',O+f'{n}_{k}.jpg') if n=='floor' else fix(f'/tmp/bake/{n}_{k}.jpg',O+f'{n}_{k}.jpg',*((5,1.2) if n=='gate' else (9,2.2))))
        if n!='floor' and '## done' in t: json.dump({'glb':base64.b64encode(open(f'/tmp/bake/{n}.glb','rb').read()).decode()},open(O+n+'.json','w'))
json.dump(M,open(O+'meta.json','w')); print({k:M[k] for k in('gate','hall','ledge','floor') if k in M})
