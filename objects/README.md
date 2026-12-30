# 視閱單的象徵物件

406 件都已通過驗收，包含 386 部電影、19 部紀錄片和保留的玫瑰。其餘書籍暫停製作。網站端從 [objects.json](objects.json) 讀取物件名稱、說明、尺寸、材質與製作狀態，只載入 `passed`。

## 依作品 ID 載入

每件作品用 `site/data.json` 的 `id` 做資料夾名稱。模型位於 `objects/<id>/<id>.glb`。同層的 `why.txt` 存放一句 UTF-8 中文說明，內容與清單的 `why` 一致。清單中有 51 件標為 `confidence: low`，表示物件依片名、分類或主題發想，無法確認片中是否出現。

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

模型以公尺為單位，+Y 朝上、+Z 朝前。原點在底部接觸面的中心。清單的 `size_m` 按 X、Y、Z 記錄近景的寬、高、深，`tris` 依序列出近、中、遠景的三角面數。中遠景會省略小零件，各軸尺寸與近景相差不超過 5%。每件 GLB 上限為 600,000 位元組，全部 GLB 含共用貼圖合計不超過 250,000,000 位元組。

三層共用 [材質庫](src/materials.py) 的 glTF PBR 金屬度與粗糙度設定。每層按材質合併網格。頂點位置使用 32 位元浮點數，法線與切線透過 `KHR_mesh_quantization` 儲存為正規化的 16 位元有號整數。部署時請保留 `objects/textures/`，GLB 會透過 `../textures/` 讀取共用 PNG。406 個 GLB 與 179 張共用貼圖合計 239,822,167 位元組。驗收圖、原始碼和 `.work/` 都不需要上線。

| 貼圖 | 像素 |
| --- | --- |
| 一般表面、細拉絲、指痕、鏽蝕薄鐵、羽枝、絨毛、鏡眼紅光、自繪印花與彩繪 | 256 × 256 |
| 火焰色溫與透明度 | 64 × 256 |
| 木材、布料、陶釉 | 256 × 256 |
| 紙面、水漬、共用刻字字盤 | 512 × 512 |
| 鋼材、漆面、皮革、橡膠、電木、鏽蝕、月塵、車製木紋、鐘面、編織金屬網、筆刷纖維、烤香腸油脂、四格漫畫紙、舊壁紙、螺殼生長紋、褪色的拍立得乳劑、褪色格紋布、咖啡豆、蛋白石切面、泛黃報紙、樹皮、結晶顆粒、米粒、磨舊氈布、蘭瓣脈紋、果皮、水泥骨材 | 512 × 512 |
| 手繪墨跡、車削磨痕 | 1,024 × 1,024 |
| 陶盆釉面 | 1,024 × 256 |
| 鏡筒滾花 | 1,024 × 64 |
| 鏡筒刻度 | 2,048 × 128 |

透明稜鏡、酒杯和玻璃碎片等透光部件用 `KHR_materials_transmission`、`KHR_materials_ior` 與 `KHR_materials_volume` 表現玻璃的透光、折射與厚度。霓虹燈管等發光部件另有 `emissiveFactor`，火焰以 `alphaMode: BLEND` 和共用漸層貼圖控制透明度、藍焰與黃焰，並用 `KHR_materials_emissive_strength` 設定亮度。鏡眼的紅光使用 `emissiveTexture`。藥丸外殼、水面與薄霧用 `alphaMode: BLEND`。模型不附光源。底色使用 sRGB。切線空間法線圖與粗糙度、金屬度圖使用線性資料。檔名的 `-n` 代表法線，`-mr` 的綠色通道記錄粗糙度，藍色通道記錄金屬度。光源與接觸陰影只用於算圖。

## 驗收

以《春光乍現》的相機為質感基準。[16 批驗收圖](PROGRESS.md)每列一件，依序為正面、右側、背面、底部、四分之三、近距離和中性光對照。暗棚用柔和主光和較弱的輪廓光，另以中性光檢查色偏。每張驗收圖小於 1,000,000 位元組。

[三件樣品六角度總圖](qa/pilot.png) · [磨損特寫](qa/wear.jpg) · [中性光對照](qa/neutral.jpg) · [精度比較](qa/lod.jpg) · [劇照比對與修訂紀錄](REWORK.md)

在儲存庫根目錄執行 `python -B objects/check.py --complete`，可檢查全部 406 件。檢查需要 Python、Node.js、本機的 `gltf-validator` 與 Blender 4.5。共用設定見 [config.py](src/config.py)，各批的驗收鏡位存放在 [framing.json](src/batches/framing.json)。製作紀錄和重建指令見 [PROGRESS.md](PROGRESS.md)。
