# Commit 與 push 原則

所有參與者（Codex、Claude 討論串與人）動手前先讀這份。目的：避免重複上傳與衝突。

## 1. 一個資料夾只有一個負責方

| 範圍 | 負責方 | 進入 `main` 的方式 |
|---|---|---|
| `objects/` | Codex | 分批直接推到 `main` |
| `site/`、`blender/`、`qa/`、`tools/`、根目錄檔案（含 `AGENTS.md` 與本檔） | Claude「同步視閱單網站到 GitHub」討論串 | 工作分支開 pull request，檢查通過後自行併入（高捷 2026-12-30 同意） |

不改別人的資料夾。需要對方調整時，請對方改。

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
