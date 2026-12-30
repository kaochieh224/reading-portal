# 金字塔交接｜第一輪（2026-12-31）

本輪重建入口與門前地面，修正半解析度環境遮蔽的格紋，加入 31 根活動扶壁、間接光、即時投影和反射。驗收圖、行程表和效能紀錄在 [qa/r15/round-1](../qa/r15/round-1/README.md)。依 2026-12-31 更新的工作單，本次只交第一輪，第二至四輪取消。

**塔內以新設定為準**。舊版保留書櫃與影片平台的要求已作廢。請以[訊號金字塔](../docs/worlds/00-訊號金字塔.md)及[世界觀總覽](../docs/worlds/README.md)為準。塔內配置、電視與裂縫介面由另一位製作者負責。下文列出舊展品，只為說明目前網站的接法和測試範圍。

本輪保留構圖、鏡頭路徑、作品位置、點選和連結。SCCD 官方 logo 不重畫、不改色，只能等比縮放。請保留 `objects/`、`site/w8.js`、`site/warp.js`、`site/worlds/`、`docs/` 和 `main.js` 的「世界與穿越」段落。

入口維持使用中的混凝土巨構。門前不擺帳篷、桌椅、燈架或鷹架。原步道燈留在原位，三角門和光縫仍是主光。沿用既有作品視覺，勿加海報、書封或其他 IP 圖像。過場可略過，支援減少動態，閃光每秒不超過三次。

## 模型與座標

網頁 1 單位約 6 公尺。塔心在平面 (0, -74)，塔高 70，原塔內牆半寬為 `60 - 35 × 高度 / 70`，彩繪玻璃在 y=70、半徑 22。Blender 的 (x, y, z) 對應網頁 (x, z, -y)。小門窗維持人體尺度，例如踏階深 0.054、高約 0.029，換算約 32 × 17 公分。

| 部位 | 可編輯來源 | 網頁資產 |
|---|---|---|
| 入口與扶壁 | `blender/models6.py`、`facade6.py`、`gatepack6.py` | `site/assets/gate.json`、`gate_{A,D,Y}.jpg` |
| 地面、光照與反射 | `bakeg6.py`、`lighting6.py`、`dn.py`、`probes6.py` | `floor_{A,D,Y}.jpg`、`irradiance.jpg`、`reflection.jpg` |
| 塔內與影片平台 | `models6.py` 的 hall、ledge | `hall.json`、`ledge.json` 與各自的 A、D 貼圖 |
| 書櫃與玻璃框 | `models4.py`、`bake5.py` | `shelf.*`、`rose.*` |
| 書、片盒、共用零件 | `models.py`、`hero.py`、`geo.py` | `book.json`、`dvd.json` |
| 天空、石材與地表 | `terrain.py`、`render.py`、`compose.py`、`stone.py`、`noise.py`、`ground.py` | `sky_*.jpg`、`stone*.jpg`、`ground*.jpg` |
| 網頁執行時產生 | `site/tower.js`、`passage.js`、`art.js` | 塔內配置、過場、`windowGlass` 與 `LOGO_K` |

模型由程式產生，沒有要手改的 .blend 檔。入口使用 `EXT_mesh_gpu_instancing` 和 `KHR_mesh_quantization`。位置與安裝矩陣用 float32，法線為 i8、每筆對齊 4 bytes，光照 UV 為 u16。`gatepack6.py` 量化時一併檢查共用邊，微調細倒角的取樣點，以免 UV 三角形壓成線或翻面。網站維持 `{"glb":"<base64>"}`，原始 GLB 與環境 HDR 只用於建置。

## 重建第一輪

從含 `repo/`、`venv/`、`tool/` 的工作資料夾執行。此處使用 Python 3.13、bpy 5.3.1、NumPy、OpenCV、bpy 內附 Open Image Denoise、Node 24、Three.js 0.180.0、puppeteer-core 和本機 Chrome。先備妥原網站的塔內模型、貼圖及 `meta.json`。以下只覆寫網站中的入口、地面、探針和兩組光照倍率。

```powershell
New-Item -ItemType Directory -Force work | Out-Null
$env:RP_WORK = (Resolve-Path work).Path
$env:RP_DEVICE = 'OPTIX'
$env:PYTHONDONTWRITEBYTECODE = '1'
venv/Scripts/python.exe repo/blender/qa6.py gate
venv/Scripts/python.exe repo/blender/bake6.py gate 2688 128 ADY
venv/Scripts/python.exe repo/blender/bakeg6.py ADY 128
venv/Scripts/python.exe repo/blender/tools/col6.py repo/site gate floor
venv/Scripts/python.exe repo/blender/probes6.py repo/site
node repo/blender/tools/motion6.mjs repo/site work/motion
venv/Scripts/python.exe repo/blender/tools/check_slides6.py work/motion/sweep.json
node repo/blender/tools/sight6.mjs repo/site work/motion/sweep.json
```

- 每一步都要成功才進下一步。預覽可先跑 `venv/Scripts/python.exe repo/blender/pv6.py 0 gate`，另有 1、2 兩個視角。原始驗收圖在 `RP_WORK/qa3/out`，貼圖、倍率與未封裝 GLB 在 `RP_WORK/bake`。地面固定 1280 × 1840，可把 ADY 換成單一通道。換了靜態幾何或 UV 要重烘全組。單獨調整活動扶壁時，重匯入口網格後，須確認所有靜態幾何、法線與 UV 和烘焙當時相同。
- `RP_WORK` 預設為 `/tmp`，未設 `RP_DEVICE` 時使用 CPU。Linux 可繼續使用 `/tmp/bl/src`、`/tmp/pano`、`/tmp/site3` 和 `/tmp/w3`。設定 `RP_WORK` 後，如果該處缺少環境圖，會讀 `blender/pano/`。工具目錄可用 `RP_TOOL` 指定，`NM` 指向 three 套件根目錄，`CHROME` 指向瀏覽器執行檔。驗視線的工具只從本機讀檔，在記憶體中讓測試頁讀取相機資料。
- 入口配置用種子 17 和 41，Cycles 使用 41。扶壁排程在 `site/buttress.js`，種子為 `0x1140bf`。靜態網格分島後依觀看距離分配光照像素，封口與背面保留。燈光 A、暮光 D、日光 Y 各 128 樣本，經降噪、平方根編碼後另存倍率。入口漫射反彈 4 次，地面 3 次。不同裝置和降噪函式庫可能造成細微差異。
- `col6.py` 讀取同名倍率 JSON，依指定的資產名稱更新。舊版 hall 3072、ledge 1024 的 A、D 烘焙仍可讀 `b6h2.log`、`b6l.log`。重烘塔內後也要重跑 `probes6.py`。舊的 `tools/fixed.sh` 用於軟體算圖，無法取代真實顯示卡的格紋與效能檢查。

## 即時渲染

`site/main.js` 載入探針，設定畫質和場景後交給 `pyramid.js`。入口、塔內及巨廊各有自己的投影範圍。第 8 世界及世界穿越沿用原本的光照與色調。半解析度環境遮蔽修正和 TAA 重投影則由共用管線處理。

- **格紋**　半解析度的像素中心落在全解析度四個深度像素交界。現在先對準深度像素中心，取樣、法線和反投影用相同座標。TAA 保留次像素抖動，重投影時扣除本格的偏移。
- **間接光**　`probes6.py` 讀取網站的入口、塔內與地面貼圖，在 32 × 16 × 40 格中每格投 128 條射線，分存上下半球。場景依位置和法線取樣，供扶壁、書、影片元件、巨塊及過場斷塊使用。巨廊沿用偏移後的塔內光場。探針只記錄靜態環境，物件移動時改變取樣位置。
- **動態陰影**　`shadows.js` 每格重畫活動件的光源深度。入口使用扶壁和滑座，塔內用升空巨塊及書、片盒、象徵物件的簡化投影外形，巨廊用框體和斷塊。以收影面和遮擋物的距離估半影，再交給 TAA 累積。每個區域只用一個主方向。入口及地面烘焙、探針都排除活動扶壁。
- **反射與材質**　`mats.js` 分開計算清水混凝土、預鑄踏階、鋼、玻璃、沙、濕土和積水。反射圖含門外左、中、右及塔內四個 640 × 320 環景，依粗糙度切換 mip 層。畫質 2 的水面另有半解析度平面反射。環景不會即時收進移動中的物件。沒有另外計算螢幕空間反射、折射或焦散。
- **曝光與色調**　保留 `lerp(2.7 * (1 + .30 * ins), 1.45, day)`，巨廊固定 2.0。原本的 16 位元線性 HDR、AgX、泛光和銳化保留。塔內依景深調整冷暖，入口收斂高窗光暈。從門外看，塔內燈具和玻璃都有門洞遮罩。SCCD 彩繪玻璃以 HDR 目標的 alpha 標記已通過透明度測試的像素，經過間接光合成與 TAA，讓這些像素沿用原分色。玻璃正面先畫，後方的五片玻璃共用一批實例。

| 畫質 | 陰影 | 光場與反射 | 其餘降級 |
|---|---|---|---|
| 2 | 2048，4 次搜尋、12 次濾波 | 雙半球、側面混合、平面反射 | 體積光 20 步，TAA 9 點 |
| 1 | 1024，4 次搜尋、5 次濾波 | 雙半球、門外中央與塔內環景 | 體積光 14 步，TAA 9 點，片盒視錐剔除 |
| 0 | 512，單次抖動深度比較 | 上半球、積水取中央環景，金屬與玻璃用天空 | 體積光 6 步，TAA 5 點，停用環境遮蔽，遠景合批，剔除視野外的書和片盒 |

不透明的建築先寫入深度，之後才畫地面與天空，省去被遮住的部分。天球半徑 2000，涵蓋整片地面，仍在主相機與穿越相機的遠裁切面 2400 之內。展台上閉合的片盒只省略藏在裡面的卡榫，點開時仍用原本的完整模型。

系統會先縮小解析度。降至 1、0 時一併切換上述取樣。畫質 0 的極光使用 320 × 320 貼圖，每四格更新一次。書和片盒在實例矩陣改變時才重算包圍球。剔除書本時預留浮動範圍，封面與書頁共用同一組可見編號。主相機畫完就還原完整清單，給點選、投影與世界穿越使用。迴圈內用 `assets/noise.jpg`，不要展開 `mx_noise`。實例編號傳入片段著色器前要四捨五入。

## 塔內換成電視時怎麼接

入口與過場的投影各自獨立。現有展品的投影外形、浮動與視錐剔除都在 `tower.js` 的 `exhibits()`。新配置接手時，從 `main.js` 的 `PY.setup` 移除 `exhibits: TW.exhibits(X, G, bookMeshes, MED)` 這個選項即可解開舊展品與渲染器的連結。這只影響渲染接點，模型載入、作品清單與點選仍由配置端管理。

保留載入階段的 `PY.probes(img, Q)`、入口的 `PY.placeGate`，以及 `render()` 裡的畫質、分區、投影和後製呼叫。沿用 `main.js` 已有的 `PY`、`X` 與 `texN` 匯入，另從 `three/tsl` 匯入 `vec3`。下例取代現有的初始化，只需建立一次。

```js
const pyramid = PY.setup(renderer, {
  gate: G.gate, passage: PAS, still: QS.has('still'), reduced: RM
});

// root 含已經組好的機殼與螢幕，picture 是配置端提供的 THREE.Texture。
function mountDisplay(root, cabinet, screen, picture) {
  cabinet.material = X.pyramidMat({
    albedo: vec3(.13, .11, .09), roughness: .57, metalness: .04
  });
  screen.material = X.pyramidMat({
    albedo: vec3(.025, .029, .035), roughness: .14,
    emission: texN(picture).rgb
  });
  scene.add(root);
  const detach = pyramid.addCaster(cabinet);
  return () => {
    detach();
    root.removeFromParent();
  };
}
```

- **材質**　`X.pyramidMat` 接受 TSL 節點。底色與自發光用線性 RGB，粗糙度與金屬度介於 0、1，`normal` 接世界座標法線。材質會取樣間接光、彩繪玻璃色光和環境反射，並套用霧與門洞裁切。螢幕的 `emission` 可帶出泛光，沒有回寫靜態光場。範例數值只用來說明接法。
- **自訂著色器**　`PY.indirect(P, N)` 取線性間接光。`PY.localSpec(P, R, rough, sky, dusk)` 回傳依粗糙度模糊的環境色，低畫質用傳入的天空色。P 是世界位置，N 和反射方向 R 都要正規化，`dusk` 可傳 `X.U.day.oneMinus()`。把結果用於自己的光照計算，使用 `X.pyramidMat` 時不必再加一次。
- **投影**　`addCaster` 可登記 Mesh、InstancedMesh 或整個 Group，會讀取父層變換與顯示狀態。先組完再登記。群組增刪子物件時，呼叫傳回的函式取消登記，再重新登記。投影使用背面深度，請選封閉的機殼，略過只有單面的螢幕。可只為單一網格指定局部座標下的簡化外殼，例如 `pyramid.addCaster(batch, { geometry: hull })`。批次會共用 `instanceMatrix` 和目前的 `count`。用 `setMatrixAt` 更新後要設定 `batch.instanceMatrix.needsUpdate = true`。若頂點在著色器裡移動，投影要傳同一個 `positionNode`。卸載後由配置端釋放不用的幾何、材質與貼圖。
- **收影與遮蔽**　在主場景繪製並寫入深度的不透明表面會接收即時投影。畫質 1、2 另有半解析度環境遮蔽。物件本身只需登記一次，無須另開陰影通道。畫質切換交給主迴圈。
- **烘焙範圍**　光場取樣範圍為世界座標 x −60 至 60、y 0.4 至 70、z −138 至 26，超出時取邊界。探針與反射環景來自靜態入口、塔內和地面，未烘入書櫃或影片平台。只換活動物件可沿用。若修改靜態建築、地面或照明，先重烘對應光照圖，再執行 `probes6.py`。

用測試頁省略 `exhibits`，另放群組與實例，已在 WebGL2、WebGPU 的三檔畫質檢查位移、隱藏、變更實例數和解除登記。另在兩個後端直接執行上方的 `mountDisplay` 範例。用一張 1 × 1 貼圖從紅色換成藍色，確認發光面變色，呼叫回傳的函式後，場景和光源深度圖都不再有測試物件。量測見 [checks.json](../qa/r15/round-1/checks.json) 的 `layoutIndependent`。實際電視配置尚未併入。

## 動作和驗收

安裝時，`facade6.py` 避開飛扶壁、斜索和鄰近樓層。正面保留四道橫箍，背面四對滑塊的中心分別在板高的 12%、30.4%、48.1% 和 65.6%。移低最上方的滑座，板頭就能升過軌尾，八片滑塊仍貼著兩側的軌道。行程中露出的軌道後面有實體背板，底座固定在原位。

`site/buttress.js` 的 `limits` 依實例安裝順序記錄每根可用的垂直和進深距離。第二欄正值指向塔內，網頁座標為負 Z。改動位置、樓層或安裝順序時，一併重算限位，切勿把位移等比例放大。現在去程為 0.846 至 2.971 單位，正常播放時有 8 至 14 根在動。[行程圖](../qa/r15/round-1/motion.svg)與[遠景位移](../qa/r15/round-1/far.csv)沿用同一組編號。

扶壁、橫箍與滑座共用實例矩陣。每根有不同的方向、速度、起動和停留時間。去程先加速、再減速，達到 101.7% 時回彈，退到約 99.6% 後沉降。靠近台座的回程只超過起點 0.2%，避免撞到底座。細沙從鋼箍邊緣落下。閱讀時整組漸停，避免相鄰的行程錯位。開啟減少動態時停在設計原位。背景恢復或掉格後，每次最多前進 0.06 秒。

- `qa6.py gate` 輸出四向正交圖、支撐關係、開口與退化網格、地面上同向共面重疊檢查。本輪的進場基準是 `IoU_new=0.9146`，輸出 0.9147。`IoU_old` 指更早的 models4。
- `motion6.mjs` 由網站檔案讀取實例與網格。輸出 `motion.csv`、`sweep.json`。同層左右相鄰及上下相近者，去返程都不重疊。檢查包含跨週期的全部起訖點和點間區段。換了模型一定要重產，否則位置核對會失敗。
- `check_slides6.py` 驗兩個極限位置及每條邊掃過的區域。承壓面另驗每根 133 個位置，含兩端回彈。32,984 次接觸檢查都通過，輸出 `support.json`。`sight6.mjs` 將主路徑分為 1,664 段，用控制點包圍整段三次曲線，再驗巨廊相機及 680 件作品的原位、閱讀與返回視線。淨空預留 1 單位。結果在 `clearance.json`，只涵蓋本輪的 31 根外牆扶壁。
- `far6.mjs` 固定 1920 × 1080、畫質 2，在 `u=.02` 與 `u=.055` 各拍第 5 秒、第 11 秒。工具只抵消鏡頭呼吸，會驗證兩次投影矩陣相同，再讀出實例上的鋼箍中心。優先採用從下數第二道，其次第三、第一、第四道。用相機射線檢查兩格的第一個交點，必須都是同一根扶壁的同一道鋼箍，才計入可見數。`full_px` 是起點到終點的投影距離，`pair_px` 是兩張實拍相差的距離。`visible_both=0` 時仍列出第二道的幾何投影，方便核對。輸出在 `work/motion/far-gl`、`work/motion/far-gpu`。`far.json` 的 `tenSeconds` 每秒取 60 格，從 1,440 個起點各往後看 10 秒。在兩格都可見的鋼箍中，逐段計算投影行程達 12 像素的數量，沒有逐格再驗遮擋。
- 塔內與過場的柱子維持原狀，等新配置併入後再另行安排。本次的作品視線紀錄對應現有 680 件作品。換配置後須依實際作品位置與相機重驗。

## 相同鏡頭重拍

上一版的 `qa/r14/fixed/` 使用軟體算圖。本輪以同一張 4090 的結果比較。網址加 `?perf` 可在左下角查看即時畫質、解析度和繪製次數。

從同一工作資料夾執行。兩組固定鏡頭為 1280 × 720、畫質 1。近照工具依 `qa/r15/round-1/views.json` 逐一設定 20 個機位，用畫質 2 拍攝。效能使用 1920 × 1080、每組 24 格，跑五組取中位數。門外遠景及過場一併看圖，別用受螢幕更新率限制的 FPS 判斷。

```powershell
$env:W = '1280'
$env:H = '720'
$env:Q = '1'
foreach ($mode in 'gl','gpu') {
  node tool/cap.mjs repo/site "work/fixed/$mode" $mode
  node repo/blender/tools/views6.mjs repo/site "work/close/$mode" $mode
  node repo/blender/tools/far6.mjs repo/site work/motion/sweep.json $mode
}
$env:W = '1920'
$env:H = '1080'
foreach ($quality in '0','1','2') {
  $env:Q = $quality
  foreach ($mode in 'gl','gpu') {
    node tool/perf.mjs repo/site $mode
  }
}
```

`?webgl&still&q=2` 和 `?x&still&q=2` 分別固定 WebGL2 與 WebGPU。修改 `__p.U.t.value` 後重設 `__p.reset()`，再以 `__p.frame(.016)` 累積畫面。扶壁時間直接跟著這個值。固定鏡頭的 p3.4、p5.2、p6.8 使用巨廊相機，請核對過場秒數。`cameras.json` 那三筆記的是主相機。
