# 視閱單的象徵物件

本批已完成 3 件樣品，書籍、電影、紀錄片各一件。網站端可從 [objects.json](objects.json) 讀取物件名稱、說明、尺寸、材質與製作狀態。

## 依作品 ID 載入

每件作品用 `site/data.json` 的 `id` 做資料夾名稱。模型位於 `objects/<id>/<id>.glb`。同層的 `why.txt` 存放一句 UTF-8 中文說明，內容與清單的 `why` 一致。

| 作品 | 模型 | 說明 |
| --- | --- | --- |
| 《小王子》 | [一盆紅玫瑰](1a70bb1c/1a70bb1c.glb) | [why.txt](1a70bb1c/why.txt) |
| 《春光乍現》 | [底片單眼相機](1cef70b7/1cef70b7.glb) | [why.txt](1cef70b7/why.txt) |
| 《Between The Folds》 | [展翅的紙鶴](b2bf5710/b2bf5710.glb) | [why.txt](b2bf5710/why.txt) |

同一份 GLB 內有三個場景，依序為 `Near`、`Medium`、`Far`，每個場景各含一個 LOD 節點。預設開啟近景。使用 Three.js 的 `GLTFLoader` 時，依觀看距離選取下表的場景，一次只顯示一層。

| 用途 | 節點 | 讀取方式 | 三角面上限 |
| --- | --- | --- | ---: |
| 近景 | `LOD0` | `gltf.scenes[0]` 或 `gltf.scene` | 15,000 |
| 中景 | `LOD1` | `gltf.scenes[1]` | 3,000 |
| 遠景 | `LOD2` | `gltf.scenes[2]` | 400 |

## 座標與材質

模型以公尺為單位，+Y 朝上、+Z 朝前。原點在底部接觸面的中心。清單的 `size_m` 按 X、Y、Z 記錄近景的寬、高、深，`tris` 依序列出近、中、遠景的三角面數。中遠景會省略小零件，本批檢查各軸尺寸與近景的差距是否在 5% 內。檔案上限為每件 600,000 位元組，全部 GLB 合計 150,000,000 位元組。

三層共用 [材質庫](src/materials.py) 的 glTF PBR 金屬度與粗糙度設定。每層按材質合併網格。頂點位置使用 32 位元浮點數，法線與切線透過 `KHR_mesh_quantization` 儲存為正規化的 16 位元有號整數。複製或部署時請保留 `objects/textures/`，GLB 會透過 `../textures/` 讀取共用 PNG。

| 貼圖 | 像素 |
| --- | --- |
| 一般表面 | 256 × 256 |
| 紙面與水漬 | 512 × 512 |
| 陶盆釉面 | 1,024 × 256 |
| 鏡筒滾花 | 1,024 × 64 |
| 鏡筒刻度 | 2,048 × 128 |

底色使用 sRGB。切線空間法線圖與粗糙度、金屬度圖使用線性資料。檔名的 `-n` 代表法線，`-mr` 的綠色通道記錄粗糙度，藍色通道記錄金屬度。光源與接觸陰影只用於算圖。

## 驗收

以《春光乍現》的相機為質感基準。暗棚用柔和主光和較弱的輪廓光，另以中性光檢查色偏。每張驗收圖小於 1,000,000 位元組。

[六角度總圖](qa/pilot.png) · [磨損特寫](qa/wear.jpg) · [中性光對照](qa/neutral.jpg) · [精度比較](qa/lod.jpg)

從儲存庫根目錄執行 `python objects/check.py`。檢查需要 Python、Node.js、本機的 `gltf-validator` 與 Blender 4.5。參數、檔案路徑、老化程度和驗收鏡頭集中在 [config.py](src/config.py)。製作紀錄和重建指令見 [PROGRESS.md](PROGRESS.md)。
