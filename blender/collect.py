import re,json,shutil,glob,os
m={}
for l in list(open('/tmp/bake.log'))+list(open('/tmp/bake2.log')):
    k=re.match(r"## scale (\w+) (\{.*\})",l)
    if k: m[k[1]]=eval(k[2])
A='/tmp/site/assets/'
for f in glob.glob('/tmp/bake/*'):
    n=re.sub(r'(_[AB])?\.\w+$','',os.path.basename(f)); g='/tmp/bake/'+n+'.glb'; a='/tmp/bake/'+n+'_A.jpg'
    if os.path.exists(a) and (not os.path.exists(g) or os.path.getmtime(g)<os.path.getmtime(a)): print('略過未完成',n); continue
    if not os.path.getsize(f): continue
    if f.endswith('.glb'): # 模型包成 JSON，公開連結的訪客才讀得到
        import base64; json.dump({'glb':base64.b64encode(open(f,'rb').read()).decode()},open(A+os.path.basename(f)[:-4]+'.json','w'))
    else: shutil.copy(f,A)
json.dump(m,open(A+'meta.json','w')); print(m.keys())
