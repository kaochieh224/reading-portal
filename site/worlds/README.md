# 世界模組規格

每個世界是一個獨立資料夾，放進來就能用，不必改網站其他檔案。
內容依據 `docs/worlds/`：畫風、主色、材質、物理規則、場景、作品分配、三層動態、過場分段都以它為準。這份只寫怎麼接上網站；兩邊衝突時，介面與檔案以這份為準。

最快的開始方式：複製 `_example/` 成 `w01/`，開 `?dev=1#w1`。`_example/world.js` 是能跑的最小範例，美術不算標準；完整做法看 `../w8.js`（第 8 世界的場景）與 `../warp.js`（蟲洞過場）。

## 1. 分工與檔案

| 路徑 | 誰改 |
|---|---|
| `site/worlds/wNN/`（01–11，兩位數） | 做該世界的人 |
| `blender/worlds/wNN/`、`qa/worlds/wNN/` | 做該世界的人 |
| `site/worlds/index.js`、`kit.js`、`scenes.json`、`_example/` | 場景討論串 |
| `site/main.js`、`mats.js`、`art.js`、`objects.js`、`ui.js`、`tower.js`、`passage.js`、`assets/`、`data.json` | 做世界時不改；需要新的掛載點就提出來 |
| `objects/` | 象徵物件討論串 |

世界之間不互相引用，也不共用貼圖或材質。同一段程式兩個世界都要用時，各放一份。

```
site/worlds/w01/
  world.js        必要，輸出 build(ctx)
  transit.js      10 秒過場，由 world.js 引入
  *.js            材質、場景可再拆檔
  meta.json       光照貼圖倍率，例如 {"horse":{"A":7.2,"D":0.8}}；用 ctx.load 時必要
  horse.json      模型：{"glb":"<base64>"}，用 blender/tools/glb2json.py 轉
  horse_A.jpg     光照貼圖
  README.md       場景表對照、單位、重建步驟、已知限制
```
不要放 `.glb`、`.hdr`、`.ktx2`、`.wasm`：網頁的公開連結讀不到這些格式。不從外部網址載入任何東西，唯一例外是 `three` 與 `three/addons`（已在 importmap）。

## 2. build(ctx)

`export async function build(ctx)` 回傳一個世界。建議用 `ctx.KIT.makeWorld({...})` 組成，它會處理點選、清單跳轉與區名。

ctx 內容：

| 名稱 | 用途 |
|---|---|
| `items` | 這個世界的作品，已照 `scenes.json` 的步道順序排好。欄位：`id`、`k`（b 書、f 電影、d 紀錄片）、`t` 名稱、`c` 分類、`l` 程度 1–3、`scene` 所屬場景 |
| `scenes` | 這個世界的場景：`id`、`name`、`level`、`alludes`、`works`（作品 id）。不用自己讀檔 |
| `load({horse:'AD'})` | 載入模型與光照貼圖，讀 `meta.json` |
| `place('horse', group, [矩陣…], {W, gA, gain})` | 用共用石材與燈具材質實例化，材質名稱取自 Blender。畫風不同時不要用，改寫自己的材質 |
| `model(名稱)`、`img(檔名, 選項)`、`json(檔名)` | 讀自己資料夾的檔案。經由這裡載入的貼圖會在離開後自動釋放 |
| `shared(檔名)` | 讀 `assets/` 的共用貼圖，不會被釋放。常用 `noise.jpg` |
| `objects({W, uHov})` | 象徵物件，見第 4 節 |
| `X` | `mats.js` 全部輸出：`shade`（GGX 與 Fresnel）、`nz3`（貼圖雜訊）、`U`（共用 uniform） |
| `A` | `art.js`：書衣、字卡、`mainTitle`、`splitFilm` |
| `U` | 共用 uniform。`U.t` 是秒數，減少動態時會停住 |
| `Q` | 畫質 0、1、2。`GPU` 為 false 代表 WebGL2；`COARSE` 是手機；`RM` 是減少動態 |
| `KIT` | `track`、`makeWorld`、`makeTransit`、`eventClock` 大事件時鐘、`rnd` 固定種子亂數、`smooth`、`V3` |

`makeWorld` 參數：

| 名稱 | 說明 |
|---|---|
| `id` | `ctx.n` |
| `scene` | 你的 `THREE.Scene`，要自帶天空 |
| `pose` | `KIT.track(keys)`；keys 每列 `[u, 位置xyz, 看向xyz, 視角, 側傾, 上方xyz]`，u 從 0 到 1，跟捲動對應。0–0.12 是全景，會顯示世界名稱 |
| `slots` | 作品位置，見第 3 節 |
| `tick(t, cam, sel, dt)` | 每格更新。`sel` 是選取中的作品 id 或 null。拍攝 360 度環境時也會呼叫，此時 `dt` 是 0 |
| `exp` | 曝光 |
| `grade(tex, bloom)` | 可省略。自訂後製，回傳 0–1 的 sRGB `vec4`。平面印刷、水墨、粗顆粒底片這類畫風用這個改，不寫就用全站的 AgX 底片色調 |
| `makeTransit(o)` | 10 秒過場。不寫就用蟲洞代替 |
| `leave(k, dir, to)` | 離開這個世界的 0–2 秒，見第 5 節 |
| `skin` | 選填。給「別的世界離開時」用的代表材質：`{ color, rough, metal, map, normal }`，`color` 是十六進位色碼，`map`、`normal` 是可重複的貼圖 |
| slot 的 `zone` | 左下角的區名，預設是「程度　場景名」 |
| `dispose()` | 可省略。釋放計算著色器、渲染目標等自己建立的東西 |
| `cams` | 固定鏡頭 `[['全景', 0], …]`，每個場景至少一個 |

`tick` 每格要先寫 `U.day.value = 0; U.sp.value.w = 0;`，不然入口的光會漏進來。天空球要跟著鏡頭走。

大事件用共用的時鐘，閱讀面板開著（`sel` 不是 null）時會暫停：
```js
const event = KIT.eventClock({ every: 90, len: 8, states: 3 });   // build 裡建立一次
const e = event(dt, !!sel || RM);                                   // tick 每格呼叫
// e.from、e.to 是狀態編號；e.warn 預兆、e.k 變形、e.settle 落定，都是 0–1；e.on 是否進行中
```

單位：1 單位等於 1 公尺，視線高 1.75。巨構用真實尺寸做到數百公尺，遠裁切面是 2400。Y 朝上；Blender 的 (x, y, z) 是網頁的 (x, z, -y)。各世界有自己的原點，不必避開彼此。

## 3. 作品位置

每件 slot：`{ o, p, n, up, sz, seat, zone?, big?, hero? }`
`p` 中心、`n` 面向觀眾的單位向量、`up` 上方、`sz` 點選直徑、`seat` 底座的 `Matrix4`（書翻開時用它的方向）。

- 每一件 `items` 都要有位置，一件不缺、不重複；件數與分區照 `scenes.json`。
- 作品前方 4.5 單位內要淨空，那是點選後鏡頭站的地方。空間特殊時寫 `hero(r)` 自訂：回傳 `{ p, cam, look, up, fov, scale }`。
- 位置可以每格移動，直接改 `p`、`n`、`up` 的內容，不要換成新物件。被選取時（`q.o.id === sel`）必須停住。
- 書用共用的書本外觀，不改。書與書櫃維持人的尺寸，其他東西可以巨大。

點選後的書頁、光碟、借閱與觀看連結由網站處理，不用寫。

## 4. 象徵物件

`const obj = await ctx.objects({ W, uHov })`
- `obj.pack[id]` 有值代表象徵物件已完成，用 `obj.make(id, 序號, 尺寸)`。
- 沒有就用 `obj.media(o, 序號, 尺寸)`，會放書或影碟盒。之後補上物件時不必改程式。
- 鏡頭靠近 9 單位內呼叫 `g.userData.near?.()`，載入高精度版。
- 打包檔 `assets/objN.json` 由場景討論串產生，製作期間沒有也能跑。

`W` 是這個世界的光，`X.shade` 與象徵物件都用它，五個欄位都要給：`lamp`（vec3）、`up(P)`、`env(方向, 粗糙度)`、`sun(N, P)`、`fog(顏色)`。

## 5. 10 秒過場

| 秒 | 誰負責 |
|---|---|
| 0–2 離開 | 網站依方向移動鏡頭，同時呼叫出發世界的 `leave(k, dir, to)`。五種移動方式的特效由場景討論串做 |
| 2–10 抵達 | 目的地世界的 `makeTransit` |

**離開**：`leave(k, dir)` 的 `k` 是 0–1，`dir` 是 `fwd`、`down`、`up`、`side`、`back`。讓場景用自己的材質瓦解，例如黏土被壓平、毛線被拉直。`k` 回到 0 時要完全復原，因為訪客可能再回來。`to` 是目的地：`{ id, world, skin }`，回到金字塔時 `id` 是 0、其餘為 null；`skin` 沒提供時請用自己的預設材質。只要有 `leave`，去任何地方（包括金字塔）都會呼叫。

**抵達**：跟世界要像同一顆鏡頭。第 2 秒跟出發地畫面完全一致，第 10 秒跟世界的 u=0 完全一致。

```js
export const transit = ({ KIT, src, dst, RM, Q, ...ctx }) => {
  const scene = new THREE.Scene();
  const T = KIT.makeTransit({ scene, src, dst, begin(st, cam) {}, frame(t, dt, st, cam, u) { /* t 是 2–10 */ } });
  return T;
};
```
- `src`、`dst` 是出發地與目的地的 360 度環境，每次穿越時由網站拍好。出發地可能是金字塔，也可能是任何一個世界，不要假設內容。
- `T.from(方向)`、`T.to(方向)` 在自己的材質裡取這兩張環境的顏色，可做折射、鏡面、碎片，讓兩種材質在同一個畫面交接。背景已自動放好，用 `u.k` 切換：0 出發地、1 目的地。曝光與後製會跟著 `u.k` 銜接，超過 0.5 時換成目的地的 `grade`，請把這一刻藏在畫面最亂或最亮的時候。
- `frame` 每格設定 `cam.quaternion` 與 `cam.fov`。`st.q0` 是出發方向、`st.q1` 是抵達方向，開始與結束要對上。
- `st.kick` 0–1 是放射模糊，`st.flash` 0–1 是閃白，`st.dim` 壓暗出發地。
- 7–8 秒的停頓要幾乎靜止。兩部電影的手法接成一段，不切鏡、不用黑畫面。
- `frame` 只能由 `t`、`dt` 與固定種子決定；略過時 `t` 會直接跳到尾端，畫面仍要正確。
- 閃光每秒最多 3 次。減少動態時網站改用淡入淡出，不會播放過場。
- 只借空間邏輯與運動方式，不出現角色、標誌、台詞、原片畫面或音樂。

## 6. 渲染管線

網站負責：16 位元 HDR → 環境遮蔽（畫質 1 以上）→ 時間抗鋸齒 → 泛光 → 色調。世界只交出場景。
- 材質用 `MeshBasicNodeMaterial`（`fog: false, toneMapped: false`），`colorNode` 輸出線性光，光照自己算。不要用 three 的燈光與陰影貼圖。
- 靜態光照用 Cycles 烘焙多次反彈，存平方根編碼的 JPG：`e = sqrt(clip(光照 / 倍率, 0, 1))`。做法看 `blender/bake8.py`。
- 會動的大物件要自己處理接觸陰影或遮蔽，不能只有平塗。
- 迴圈裡不要用 `mx_noise`，WebGPU 編譯會吃掉數 GB 記憶體，改取 `noise.jpg`。
- 實例編號進片段著色器要先 `floor(x + .5)`。
- 時間抗鋸齒靠深度重投影，快速移動的物件會有輕微殘影；定格動畫的跳格每次位移要小，或讓整個物件一起跳。
- TSL 要同時能編成 WGSL 與 GLSL。`compute` 只在 WebGPU 用，WebGL2 要有替代。

## 7. 上限

| 項目 | 上限 |
|---|---|
| 一個世界的資料夾 | 12 MB、16 個檔案；單檔 6 MB |
| 貼圖 | 主要巨構 2048，其餘 1024 |
| 同時可見三角形 | 畫質 2：150 萬；畫質 0：40 萬 |
| 繪製次數 | 250 |
| 從選單點下到開始穿越 | RTX 4090 上 3 秒 |
| 每格時間（1920×1080） | 一律用毫秒回報，FPS 會卡在螢幕更新率上限。一般桌機 ≤16.7 ms、手機 ≤33 ms。只有 RTX 4090 可測時，畫質 2 的 GPU 時間 ≤8.3 ms，並附上畫質 0 的數字 |

網站最多同時保留 3 個世界在記憶體，其餘自動釋放。

## 8. 檢查

本機要用伺服器開啟，例如在 `site/` 執行 `npx http-server -p 8080`。
- WebGPU：`http://localhost:8080/?dev=1&perf#w1`
- WebGL2：`http://localhost:8080/?dev=1&perf&webgl#w1`
- `&q=0|1|2` 指定畫質；`perf` 顯示每格毫秒（CPU、GPU 分開）、解析度、繪製次數、三角形
- 自動截圖：`SITE=<site 路徑> CHROME=<瀏覽器路徑> blender/tools/world.sh 1 <輸出資料夾> [gl|gpu]`，會走一遍進入、過場、各鏡頭、點選、返回。先在 `blender/tools/` 執行 `npm i`，用 WSL 或 Linux 跑

交付前逐項確認：
1. 兩種模式都沒有主控台錯誤，畫面一致。
2. 過場第 2 秒與離開的最後一格、第 10 秒與世界的 u=0，重疊比對看不出接縫。
3. 作品數與 `items` 相同，每一件都點得到，書能翻開。大事件的每種狀態都走過一遍，步道沒有被擋住。
4. 從金字塔、第 8 世界、另一個世界進入都正常，也能返回。來回 5 次後記憶體不持續增加。
5. 三層動態都看得到：一直在動、每 1–2 分鐘的大事件、靠近作品時的回應。減少動態時大動作停止。
6. 模型從正面、45 度、側面、背面檢查，沒有破面、穿模、無故懸空；照世界觀文件列出的巨構輪廓做一次 IoU 比對。
7. 手機直式（390×844）構圖仍看得到主體。
8. 與其他世界並排，畫風、主色、材質不相撞。
結果放 `qa/worlds/wNN/`：固定鏡頭截圖、過場 5 格、每格毫秒紀錄。

## 9. 製作順序與合併

1. 第 5 世界（36 件，最小）先做，用來確認流程，合併後再繼續。
2. 之後依 1、2、3、4、6、7、9、10、11。
3. 每完成一個世界就推送並通知。場景討論串檢查後登記到 `index.js`、打包象徵物件、更新網頁給高捷看，不等全部完成。

另外，做世界時請照 `docs/worlds/README.md` 的「每個場景都要做到」與「每個世界完成時的檢查」。

概念圖不再是開工條件；高捷之後貼出 Midjourney 概念圖時，依圖修正該世界。第 8 世界已上線，改成燃橙行星光與自轉由場景討論串處理。
