# 第 9 世界的建模工具

零件用程式建模，逐件烘焙環境遮蔽後打包。需要 `numpy scipy shapely mapbox_earcut scikit-image fast-simplification embreex pillow`。暫存檔放 `/tmp/w9/`，不進版本控制。

```
mkdir -p /tmp/w9
python3 props.py               # 全部零件，並輸出總覽圖
python3 props.py houseA fence  # 只重做指定的零件
python3 world.py               # 配置、烘焙並輸出到 site/worlds/w09/
python3 world.py cam           # 只重出鏡頭與位置
```

每個面帶一個材質（`M`：0 塑膠、.25 窗玻璃、.5 夾板、.75 草與樹葉、1 金屬）、是否乘上實例顏色（`S`）與是否發光（`G`：.9 以上恆亮、.5 可亮的窗）。`lib.py` 是共用的造型函式，`view.py` 是檢查造型用的簡易算圖。
