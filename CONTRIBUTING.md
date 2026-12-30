# Commit 與 push 原則

所有參與者（Codex、Claude 討論串與人）動手前先讀這份。目的：避免重複上傳與衝突。

## 1. 一個資料夾只有一個負責方

| 範圍 | 負責方 | 進入 `main` 的方式 |
|---|---|---|
| `objects/` | Codex | 分批直接推到 `main` |
| 第 1、2、3、4、6、7、9、10、11 世界的 `site/worlds/wNN/`、`blender/worlds/wNN/`、`qa/worlds/wNN/` | Claude「製作其他九個世界」討論串 | 自己的分支開 pull request，檢查後自行併入（高捷 2026-12-31 同意） |
| 第 5、8 世界的 `site/worlds/wNN/`、`blender/worlds/wNN/`、`qa/worlds/wNN/` | 製作該世界的討論串或 Codex | 自己的分支開 pull request，由同步討論串檢查後併入 |
| `site/`、`blender/`、`qa/`、`docs/`、`preview/`、`tools/`、根目錄檔案（含 `AGENTS.md` 與本檔） | Claude「同步視閱單網站到 GitHub」討論串 | 工作分支開 pull request，檢查通過後自行併入（高捷 2026-12-30 同意） |

不改別人的資料夾。需要對方調整時，請對方改。

各世界的資料夾是 `site/`、`blender/`、`qa/` 的例外，負責方以上表為準；規格見 [site/worlds/README.md](site/worlds/README.md)。自行併入的 pull request 只能包含自己負責的 `wNN/` 資料夾；要登記到 `site/worlds/index.js` 或改共用檔時，通知負責方處理。

### 世界的精修階段（2026-12-31 起）

第 1、2、3、4、6、7、9、10、11 世界先由製作討論串完成，再交給 Codex 精修。輪到誰，看 `main` 上 `site/worlds/wNN/README.md` 的第一行：

| 第一行 | 誰可以改這個世界的三個 `wNN/` 資料夾 |
|---|---|
| 沒有檔案，或是其他內容 | 製作討論串 |
| `狀態：完成，可精修` | Codex，在分支 `codex/refine-wNN`；其他人先不動 |
| `狀態：已精修` | 精修結束；要再修改，先通知同步討論串 |

- Codex 依 1、2、3、4、6、7、9、10、11 的順序，一次精修一個，每個世界一個 pull request，只改該世界的三個 `wNN/` 資料夾。
- 同步討論串檢查後併入，並通知場景討論串更新網頁。第 5 世界與金字塔第一輪的 pull request 也依此檢查。

### 例外：金字塔精修（2026-12-30 起，暫時）

Codex 精修金字塔期間，可以修改 `site/`、`blender/`、`qa/` 中與金字塔相關的檔案，範圍見 [blender/HANDOFF-pyramid.md](blender/HANDOFF-pyramid.md)。

- **Codex**：從最新的 `main` 開自己的分支修改，分批開 pull request，不直接推 `main`。由同步討論串檢查後併入。
- **同步討論串**：這段期間不執行 `tools/sync.sh`（`tools/SYNC_PAUSED` 存在時腳本會中止）。其他世界的新檔案逐檔加入，不覆蓋金字塔檔案。
- **兩邊都要改的共用檔**（`site/main.js`、`site/mats.js`、`site/art.js`、`site/assets/meta.json`、`blender/geo.py`）：先併入的為準，後到的更新到最新 `main`、解決衝突後再推。
- **結束**：Codex 的 pull request 全部併入後，同步討論串把成果存回專案資料夾、刪除 `tools/SYNC_PAUSED` 與本節，恢復原本分工。

## 2. 推送前先更新

直接推 `main`（Codex）：

```bash
git fetch origin
git pull --rebase origin main
git push origin HEAD:main
```

- 推送被拒，就重新 `git pull --rebase origin main` 再推。
- 工作分支已經推送過的話，用 `git merge origin/main` 更新，不用 rebase。
- 禁止 force push，也不改寫已推送的紀錄。

## 3. 衝突

保留該資料夾負責方的版本。無法判斷就停下來問高捷。

## 4. 只提交有變動的檔案

- 用 `git add <路徑>` 指定範圍，例如 `git add objects/15b3ac62`；不用 `git add -A` 或 `git add .`。
- 提交前看 `git status` 與 `git diff --cached --stat`。沒有變動就不提交。

## 5. 物件命名

- 一件作品一個資料夾：`objects/<作品 id>/`，id 以 `site/data.json` 為準。
- 修改時覆蓋原檔，不另存 `v2`、`final`、`copy`；舊版由 git 紀錄保存。

## 6. 提交時機與訊息

- 一批完成並檢查後才提交，一次提交只做一件事。
- 訊息格式「範圍: 做了什麼」，例如 `objects: 新增設計類 20 件物件`。

## 7. 不提交的內容

這個儲存庫是公開的。以下一律不提交：

- 金鑰、信箱、私人連結（含 Notion 頁面連結）
- `data/`（Notion 原始清單）
- 電影海報與書封圖片
- 含追蹤碼的網址
- 暫存檔、`.blend1` 等 Blender 備份、算圖中間檔

`.gitignore` 只能依檔名擋掉一部分，網址與檔案內容仍要自己檢查。

## 8. 檔案大小

單一檔案超過 50 MB 先壓縮或拆分。GitHub 的上限是 100 MB。
