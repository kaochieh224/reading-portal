# 第 2 世界的建模工具

硬表面零件用程式建模，再烘焙光照與打包。需要 `numpy scipy scikit-image fast-simplification meshoptimizer embreex pillow`。暫存檔放 `/tmp/w2/`，不進版本控制。

```
mkdir -p /tmp/w2
python3 props.py                # 28 種零件與低面數版本
python3 world.py pbake floor    # 配置、烘焙、輸出到 site/worlds/w02/
python3 view.py                 # 快速看單一零件
```

`world.py` 的選項：`fast` 低品質預覽；`map` 輸出俯視圖；`pbake` 重烘零件；`floor` 重烘地面。
