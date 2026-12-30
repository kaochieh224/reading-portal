# 第 7 世界的建模工具

零件用程式建模，逐件烘焙環境遮蔽後打包。需要 `numpy scipy shapely mapbox_earcut scikit-image fast-simplification embreex pillow`。暫存檔放 `/tmp/w7/`，不進版本控制。

```
mkdir -p /tmp/w7
python3 props.py              # 128 種零件，並輸出總覽圖
python3 props.py chair fridge  # 只重做指定的零件
python3 world.py              # 配置、烘焙並輸出到 site/worlds/w07/
python3 world.py cam          # 只重出鏡頭與位置
```

每個面都帶一個織線方向（`S`，32 個方向之一）與針法（`M`：0 平針、.25 羅紋、.5 十字繡、.75 緞面繡、1 毛線）。`lib.py` 是共用的造型函式，`view.py` 是檢查造型用的簡易算圖。
