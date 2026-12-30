"""glb2json.py <in.glb> <out.json>：把 GLB 包成網站讀得到的 .json（公開連結下 .glb 會被擋）"""
import sys,json,base64; json.dump({'glb':base64.b64encode(open(sys.argv[1],'rb').read()).decode()},open(sys.argv[2],'w'))
