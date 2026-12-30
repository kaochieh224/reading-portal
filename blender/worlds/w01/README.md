# 第 1 世界的建模工具

黏土用距離場建模，再轉成網格、減面、烘焙光照與打包。需要 `numpy scipy scikit-image fast-simplification meshoptimizer embreex pillow`。暫存檔放 `/tmp/w1/`，不進版本控制。

```
mkdir -p /tmp/w1
python3 tex.py            # 指紋貼圖
python3 props.py          # 39 種道具；後面加名稱只重做指定的幾種
python3 horse.py          # 木馬
python3 world.py          # 配置、靜態建築、三次反彈烘焙、輸出到 site/worlds/w01/
```

`world.py` 的選項：`fast` 低品質預覽；`cams` 只檢查鏡頭有沒有被擋住；`horse belts dock inner corr flap ground` 重建指定的靜態建築。
