# 第 3 世界的建模工具

零件用程式建模，字塊由字型輪廓擠出，再抽出輪廓線與打包。需要 `numpy scipy fonttools brotli shapely mapbox_earcut`。暫存檔放 `/tmp/w3/`，不進版本控制。

字型從 npm 的 `@fontsource` 套件取得（Inter、Archivo Black、Libre Bodoni、Noto Sans TC、Noto Serif TC，皆為 OFL），解開後把資料夾路徑設在環境變數 `FONTS`，預設 `/tmp/f3`。

```
mkdir -p /tmp/w3
python3 props.py        # 172 種零件
python3 world.py        # 配置並輸出到 site/worlds/w03/
python3 world.py cam    # 只重出鏡頭與位置
```
