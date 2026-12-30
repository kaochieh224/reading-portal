# 金字塔交接：給接手精修的人（2026-12-30）

範圍：金字塔外觀、塔內、書櫃、影片平台、彩繪玻璃、地面、10 秒過場。第 8 世界與其他世界不在這一批。
不要動：構圖、鏡頭路徑、物件位置、點選與連結、書與書櫃的外觀設定、SCCD 官方 logo（只能等比縮放）、`objects/`。
高捷已定案：不用海報或書封圖片；門前不放帳篷、桌椅、燈、鷹架；閃光每秒最多 3 次；過場可略過，並支援減少動態。

## 檔案
| 內容 | 可編輯來源 | 網頁使用的成品 |
|---|---|---|
| 金字塔 gate、塔內 hall、影片平台 ledge | `blender/models6.py` | `site/assets/{gate,hall,ledge}.json` 與 `_A/_D/_Y.jpg` |
| 書櫃 shelf、彩繪玻璃框 rose | `blender/models4.py`（烘焙 `bake5.py`） | `site/assets/{shelf,rose}.*` |
| 書、光碟盒 | `blender/models.py`、`hero.py` | `site/assets/{book,dvd}.json` |
| 共用零件與材質 | `blender/geo.py`（倒角、合併、延後載入） | — |
| 地面光照 | `blender/bakeg6.py` | `site/assets/floor_*.jpg` |
| 天空、石材 | `terrain.py`、`render.py`、`compose.py`、`stone.py`、`noise.py`、`ground.py` | `sky_*.jpg`、`stone*.jpg`、`ground*.jpg` |
| 過場 | `site/passage.js`（幾何在執行時產生） | 同左 |
| 塔內配置、鏡頭路徑、升空巨塊 | `site/tower.js` | 同左 |
| 彩繪玻璃圖樣 | `site/art.js` 的 `windowGlass`、`LOGO_K` | 執行時產生 |

`*.json` 模型是 `{"glb": "<base64>"}`，解開就是一般 GLB。沒有 .blend 檔，模型全部由程式產生。

## 重建步驟
環境：Python 3.13、`pip install bpy==5.3.1 numpy opencv-python-headless oidn`，Linux 或 WSL。
程式內的路徑是固定的，先放好：`blender/*.py` → `/tmp/bl/src/`，`blender/pano/*.hdr` → `/tmp/pano/`，`site/` → `/tmp/site3/`，`blender/tools/` → `/tmp/w3/`（在該處 `npm i`，另需 three@0.180.0 與 puppeteer-core）。

1. 預覽：`python pv6.py <視角 0-2> <gate|hall|ledge>`
2. 模型驗收：`python qa6.py gate`（參考輪廓 IoU、四視角、懸空零件）
3. 烘焙：`python bake6.py <資產> <解析度> <取樣數> <通道>`，現行解析度 gate 2048（A、D、Y）、hall 3072（A、D）、ledge 1024（A、D）；地面 `python bakeg6.py <A|D|Y> <取樣數>`（1280×1840）。輸出在 `/tmp/bake`，把畫面輸出存成 `/tmp/b6g.log`（gate）、`/tmp/b6h2.log`（hall）、`/tmp/b6l.log`（ledge）、`/tmp/bgA|bgD|bgY.log`（地面），下一步要讀裡面的倍率。這次的取樣數沒有留下紀錄，請自行試到沒有雜點。
4. 收進網站：`python col6.py /tmp/site3`，會補黑點（`lmfix.py`）、更新 `meta.json` 倍率。
5. 固定鏡頭截圖：`tools/fixed.sh <site 資料夾> <輸出資料夾>`

單位：金字塔 1 單位約 6 公尺，小門窗是用來襯托尺度的，不要放大。塔心 (0, -74)、塔高 70，內牆半寬 `60 - 35z/70`，玻璃在 y=70、半徑 22。Blender 的 (x, y, z) 對應網頁的 (x, z, -y)。

## 固定鏡頭（修改前基準：`qa/r14/fixed/`）
14 個鏡頭，1280×720、畫質 1、WebGL2 軟體算圖。位置、方向與視角在 `cameras.json`；p3.4、p5.2、p6.8 用過場自己的相機（`passage.js` 的 `cam`），那三筆數值是主相機，請以時間點為準。
曝光寫在 `site/main.js`：入口為 `lerp(2.7*(1+.30*ins), 1.45, day)`，`ins` 是進塔程度，`day` 是白天程度；過場固定 2.0。比較時不要改曝光、鏡頭與解析度。
畫面裡有漂浮與極光動態，逐像素比對會有小差異，請以結構與光影判斷。

## 已實作的渲染
- 線性流程、16 位元 HDR；AgX 色調、輕度泛光與銳化
- 光照貼圖：Cycles 多次反彈（漫射 4 次），分燈光 A、暮色 D、日光 Y 三份，平方根編碼，倍率在 `meta.json`；柔和陰影與大範圍遮蔽都在裡面
- 半解析度環境遮蔽、體積光（帶彩繪玻璃顏色）、時間抗鋸齒（深度重投影與鄰域裁切）
- 混凝土材質 `conc`：模板分割、螺栓孔、滲水痕；GGX 高光、Fresnel、天空環境反射、法線貼圖
- 積水平面反射（只在畫質 2）、書本與光碟盒的實例化、點選物件的細節分級載入
- 畫質 0／1／2 自動降級：先降解析度，再關倒影，最後關環境遮蔽
程式位置：`site/mats.js`（材質、環境遮蔽、體積光、抗鋸齒、合成）、`site/main.js` 的 `render()`（管線順序）。

## 已知限制，也是精修重點
1. 沒有即時全域光照與會動的陰影：升空巨塊、書、影片元件不會投影到牆面，也不受彼此遮蔽。
2. 塔內 3072 貼圖要蓋滿整座塔，近看牆面的陰影偏糊；gate 約 1.9 萬、hall 約 6.5 萬三角形，近處細節不足。
3. 塔內色光偏均勻，中景與背景層次不夠。
4. 過場的混凝土塊是執行時產生的倒角方塊，沒有光照貼圖，斷面也沒有骨材與鋼筋。
5. 沒有螢幕空間反射、折射、焦散；沒有貼圖壓縮（KTX2），總量約 54 MB。
6. 光照貼圖拼接處可能有細縫，沒有逐塊檢查。
7. 真實顯示卡的 FPS 與 GPU 成本從未量測。本機執行網站時加 `?perf` 會在左下角顯示 FPS、解析度、繪製次數。
8. 書櫃底部的漂浮是刻意的；其他懸空零件都算錯誤。

## 著色器注意
- 迴圈裡不要用 `mx_noise`（WebGPU 編譯會耗掉數 GB 記憶體），改取 `assets/noise.jpg`。
- 實例編號進片段著色器前要先四捨五入。
- 塔內零件有 `portal` 裁切，鏡頭在門外時只從三角門看得到，改模型時要保留。
- 改完要同時檢查 WebGPU 與 `?webgl` 兩種模式。
