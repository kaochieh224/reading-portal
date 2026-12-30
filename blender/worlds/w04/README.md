# 第 4 世界的建模工具

零件用程式建模，逐件烘焙環境遮蔽後打包。需要 `numpy scipy shapely mapbox_earcut scikit-image fast-simplification embreex pillow`。暫存檔放 `/tmp/w4/`，不進版本控制。

```
mkdir -p /tmp/w4
python3 props.py              # 125 種零件，並輸出總覽圖
python3 props.py desk hall    # 只重做指定的零件
python3 world.py              # 配置、烘焙並輸出到 site/worlds/w04/
python3 world.py cam          # 只重出鏡頭與位置
```

`lib.py` 是共用的造型函式，`view.py` 是檢查造型用的簡易算圖。
