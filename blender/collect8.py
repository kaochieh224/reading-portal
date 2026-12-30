import re,json,base64,os,shutil
O='/tmp/site3/assets/'; M={}
for f in('b8','b8_s8a','b8_s8b','b8_s8c','b8_cradle','b8_spine'):
    p=f'/tmp/{f}.log'
    if not os.path.exists(p): continue
    for m in re.finditer(r"## scale (\w+) (\{.*?\})",open(p).read()):
        n,d=m[1],eval(m[2]); M.setdefault(n,{}).update({k:round(v,5) for k,v in d.items()})
for n,d in M.items():
    for t in d:
        s=f'/tmp/bake/{n}_{t}.jpg'; shutil.copyfile(s,O+f'{n}_{t}.jpg')
    if n!='floor': json.dump({'glb':base64.b64encode(open(f'/tmp/bake/{n}.glb','rb').read()).decode()},open(O+n+'.json','w'))
K=json.load(open(O+'meta.json')); K.update(M); json.dump(K,open(O+'meta.json','w')); print(M)
