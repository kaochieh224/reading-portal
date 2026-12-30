# 象徵物件製作紀錄

本期依 [清單](objects.json) 製作 386 部電影、19 部紀錄片。書籍暫停，保留玫瑰。已通過 211/406 件（電影 209/386、紀錄片 1/19、玫瑰 1 件），尚有 195 件待驗收。批次與列序見 [batches](src/batches/__init__.py)。

| 批次 | 驗收圖 | 件數 | 實際檢查與修正 |
| --- | --- | ---: | --- |
| 01 未來科技 | [逐列看完七欄](qa/batch-01.jpg) | 27 | 同鏡位比對全批。重做舊靴、鬧鐘、刻字木球、月塵胎塊、鑽孔碟盤、墨跡白板、透光稜鏡、頭帶和線圈帽，另依握持與接合位置調整磨損。 |
| 02 電影敘事 | [逐列看完七欄](qa/batch-02.jpg) | 23 | 複查字桿、太空艙鏽痕、鏡燈與刀鞘側面。調整吉他和斜櫃的木紋、划艇座板、舞台下方支撐與盤中鞋帶。 |
| 03 媒體與觀看 | [逐列看完七欄](qa/batch-03.jpg) | 23 | 修正讀稿機玻璃角度與麥克風網頭，分開處理石膏氣孔和涵管水痕。核對調色盤殘漆、馬鈴薯芽眼與螺旋梯支撐。 |
| 04 藝術與設計 | [逐列看完七欄](qa/batch-04.jpg) | 34 | 修正椅背穿出的橫管、葉包的接點和木楦尺寸字。比對蘭瓣、網球氈毛、米粒、方糖和借書卡的同鏡位細節。 |
| 05 感官與旅途 | [逐列看完七欄](qa/batch-05.jpg) | 26 | 修正緞帶落點、提鍋磨痕、小號彎管和麥克風柵條。比對罐身凹痕與紙標、馬鈴薯裂皮和鞦韆樹皮，複查小鼓響弦與車頂架織帶扣。 |
| 06 權力與階級 | [逐列看完七欄](qa/batch-06.jpg) | 26 | 依前後圖修正圍籬劈裂處、腳架木紋、竹刀纏繩、景石底座和刷毛。複查裂鏡、焦黑幣面、烤魷魚、鋼筆與蛋白石切面。 |
| 07 文明與國族 | [逐列看完七欄](qa/batch-07.jpg) | 23 | 修正皮箱背面、披薩切口、施工圖透線及蘆葦籃的織紋。複查安全扣、船錨繩股、球網和麻布袋口的咖啡豆。 |
| 08 自我與信仰 | [逐列看完七欄](qa/batch-08.jpg) | 26 | 修正木桶穿出的水體、吉他盒內襯及槓片卡榫。比對燈塔落漆、打火機火焰、陀螺、球瓶磨痕、彎釘與尾鰭皮膚的同鏡位前後圖。 |
<!-- batches -->

## 接續製作

以 `python objects/check.py --inventory` 查狀態。共用貼圖已備妥。要重建量產用的材質，依序用有 NumPy 和 Pillow 的 Python 執行 `objects/src/finishes.py`、`objects/src/lettering.py` 和 `objects/src/patina.py`。

每批先用 `python -B objects/src/studio.py --batch 01 --make --publish --render` 建模、檢查及算圖，再用有 Pillow 的 Python 執行 `objects/src/boards.py 01`。只重做某幾列時，在前一條指令加上 `--ids 2 5` 等列號，全批再排一次圖。中間圖和固定鏡位留在 `objects/.work/`。

看完該批七欄、檢查需要修正的部位後，執行 `python objects/check.py --batch 01 --approve`。審核前可用 `--built` 試驗。已簽核的批次用 `python objects/check.py --batch 01` 複查。最後執行 `python objects/check.py --complete`。第 16 批須等電影全數通過才建模。

## 樣品原始紀錄

2026-12-30 完成 3 件樣品，原驗收圖與模型保留不動。模型與 `why.txt` 放在各自的作品 ID 資料夾。網站載入方式見 [README.md](README.md)。

| 作品與驗收圖 | ID | 近景寬 × 高 × 深（毫米） | LOD0 | LOD1 | LOD2 | GLB 位元組 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| [《小王子》紅玫瑰](qa/1a70bb1c.jpg) | `1a70bb1c` | 135.1 × 218.6 × 90.0 | 14,976 | 2,996 | 398 | 597,000 |
| [《春光乍現》底片單眼相機](qa/1cef70b7.jpg) | `1cef70b7` | 158.6 × 95.2 × 111.9 | 14,494 | 2,666 | 398 | 560,740 |
| [《Between The Folds》紙鶴](qa/b2bf5710.jpg) | `b2bf5710` | 163.0 × 77.2 × 174.0 | 8,256 | 1,924 | 400 | 420,392 |

## 看圖後做了哪些修正

先看三件草稿的四分之三視角與近距離圖，再用相同鏡位複查修訂結果。[草稿與成品對照](qa/revision.jpg)保留了這六組比較。《春光乍現》相機的拉絲金屬、刻度、滾花和磨損是本批的質感基準。

- **玫瑰**　花心加了一層內捲的花瓣，外圈沿彎曲處加密，瓣緣逐漸變薄。葉片沿主脈起伏，兩片葉子的蟲咬缺口深淺不同。盆緣削出不規則的凹口，能看見釉層下的陶胎。盆底保留排水孔、土漬與苔痕。中遠景重新對齊盆身水痕，遠景仍看得出七片葉和花心的層次。
- **相機**　握把下緣的蒙皮沿接縫捲起，露出內襯和殘膠。近看能分辨底板轉角的黃銅、鏡筒凹槽裡的積塵與磨淡的刻度。遠景沿用近景的刻度和滾花貼圖。
- **紙鶴**　紙色由橘褐調成灰米色，縮小纖維紋理，保留翼面水漬、摺痕和起毛的紙邊。用反摺補合頸部和翼根，攤開腹底。三層的接地範圍都是 22.84 × 17.36 毫米，貼地三角面的面積合計各為 310.876 平方毫米。

## 實際看過的驗收圖

逐件看過表中的三張大圖及[六角度總圖](qa/pilot.png)，共 18 個視角，含正面、右側、背面、底部、四分之三和近距離。另看過[暗棚特寫](qa/details.jpg)、[中性光對照](qa/neutral.jpg)、[局部結構與磨損](qa/wear.jpg)及[三級精度對照](qa/lod.jpg)。

[玫瑰初版的三張原圖](qa/rose-original/)保留原檔。已用[同鏡位對照圖](qa/comparison.jpg)比對正面、四分之三與花心特寫，第二列沿用初版燈光，第三列採用暗棚燈光。含原圖在內共 13 張，最大一張為 975,242 位元組。

## 檢查結果與限制

- `python objects/check.py` 通過。三件 GLB 合計 1,578,132 位元組，36 張共用 PNG 合計 5,056,853 位元組。以相同種子重建模型和貼圖，逐檔比對內容一致。[驗收紀錄](qa/review.json)列出各層尺寸、面數、封閉殼體數、接地量測值及檔案雜湊。
- `gltf-validator` 2.0.0-dev.3.10 回報 0 錯誤、0 警告。`URI_GLB` 是引用外部貼圖的資訊提示。Blender 4.5 成功匯入 9 層網格。另用 Three.js r188 的 `GLTFLoader` 在本機讀取三件 GLB，以 PNG 解碼器載入外部貼圖，逐層核對尺寸與面數。
- 檢查程式讀回 GLB 的三角面，核對邊界、頂點順序與連接方式、法線、材質及原點，並確認每個封閉殼體的體積都大於零。Blender 在 9 層網格中都未發現孤立零件或殼體自交。測試時刻意移除一個面、重複一個面、壓扁三角形、翻面或讓模型離地，五種情況都被攔下。
- 裝配處容許零件嵌合，接觸檢查無法判定每一處嵌合的深度是否合適。六角度圖中未見破面或懸空。遠景放大後仍可見簡化的輪廓，尤其是玫瑰外圈和鏡筒。網站場景的夜間光照、切換距離與互動未納入這批測試。

## 重建這三件樣品

在儲存庫根目錄執行。模型、材質和鏡位使用 [config.py](src/config.py) 的設定。零件與材質分別在 [parts.py](src/parts.py) 和 [materials.py](src/materials.py)，[glb.py](src/glb.py) 負責合併網格及匯出。現有貼圖可以直接使用。重算貼圖需要 NumPy 和 Pillow，排驗收圖需要 Pillow。本次使用 NumPy 2.3.5、Pillow 12.3.0，字型為 Noto Sans TC 和 Consolas。

```text
python -B objects/src/textures.py
python -B objects/src/build.py
python objects/check.py --built
python -B objects/src/studio.py night
python -B objects/src/studio.py neutral --studio neutral --lod 0 --views three_quarter detail
python -B objects/src/studio.py matched --studio original --ids 1a70bb1c --lod 0 --views front three_quarter detail --size 550 --spp 10
python -B objects/src/plates.py
```

`studio.py` 用 Blender 背景模式和原廠設定啟動 Cycles，使用 CPU 的四個執行緒。中間算圖只留在 `objects/.work/`。若本機沒有當時的 `.work/draft/` 草稿，排圖程式會保留現有的 `qa/revision.jpg`。

