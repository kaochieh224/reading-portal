"""把物件圖鑑的圖縮成網站用的兩種大小。物件重做、圖鑑更新後重跑。
用法：python atlas.py <圖鑑 img 資料夾> <site 資料夾>
  assets/img/a<N>.webp   2048 見方，每格 256，一張 64 件；格號取自 assets/img/index.json 的 at
  assets/img/h<N>.webp   1344 見方，每格 448，一張 9 件；點開作品時才載入那一張
index.json 的 sym（物件名、說明）不由這裡更新，取自 objects/objects.json。"""
import json, os, sys
from multiprocessing import Pool
from PIL import Image
SRC, SITE = sys.argv[1:3]; IMG = os.path.join(SITE, 'assets/img'); AT = json.load(open(os.path.join(IMG, 'index.json')))['at']
src = lambda i: os.path.join(SRC, i + '.webp')
def page(q):
    k, c, z, p = q; a = Image.new('RGBA', (c * z, c * z))  # 檔名字首、每邊格數、格的大小、頁碼
    for i, n in AT.items():
        if n // (c * c) == p and os.path.exists(src(i)): a.paste(Image.open(src(i)).convert('RGBA').resize((z, z), Image.LANCZOS), (n % c * z, n // c % c * z))
    a.save(os.path.join(IMG, f'{k}{p}.webp'), quality=74, method=4)
if __name__ == '__main__':
    m = max(AT.values())
    with Pool(4) as q: q.map(page, [('a', 8, 256, p) for p in range(m // 64 + 1)] + [('h', 3, 448, p) for p in range(m // 9 + 1)], 2)
