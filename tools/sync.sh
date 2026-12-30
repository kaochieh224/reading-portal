#!/usr/bin/env bash
# 從專案資料夾同步到此儲存庫。用法：tools/sync.sh [來源資料夾] [網站子資料夾]
# 網站子資料夾預設 site；改版進行中時可指定已完成的版本。
set -euo pipefail
SRC="${1:-/mnt/project-files/reading-portal}"; SITE="${2:-site}"
cd "$(dirname "$0")/.."
if [ -f tools/SYNC_PAUSED ]; then
  echo '整批同步暫停中，請改為逐檔加入：' >&2; cat tools/SYNC_PAUSED >&2; exit 1
fi
# 海報與書封（圖集及其座標表）一律不進版本紀錄
# 各世界的 wNN/ 由製作者直接開 PR，以 main 為準，不從專案資料夾覆蓋
EX=(--exclude='./worlds/w[0-9][0-9]' --exclude='poster*' --exclude='cover*' --exclude=images.json --exclude=__pycache__ --exclude='.env*' --exclude=.DS_Store)
put() { # 來源資料夾 目標資料夾
  [ -d "$1" ] || { echo "找不到 $1" >&2; exit 1; }
  local t; t="$(mktemp -d)"
  tar -C "$1" "${EX[@]}" -cf - . | tar -C "$t" -xf -
  # 只新增與更新，不刪除；專案資料夾沒有的檔案列出來，由人判斷
  git ls-files -z -- "$2" | while IFS= read -r -d '' f; do
    case "$f" in */worlds/w[0-9][0-9]/*) ;; *) [ -e "$t/${f#"$2"/}" ] || echo "專案資料夾沒有：$f" ;; esac
  done
  mkdir -p "$2"; cp -r "$t/." "$2/"; rm -rf "$t"
}
# data/（Notion 原始清單）依高捷決定不公開
for d in blender qa; do put "$SRC/$d" "$d"; done
put "$SRC/$SITE" site
sed -e 's/^- `data\/`.*/- `data\/` 從 Notion 匯出的原始清單（不公開，未放進此儲存庫）/' -e '/^- `site-v1-webgl/d' "$SRC/README.md" > README.md
# 移除 Netflix 連結的追蹤參數，保留連結；清完仍找得到就中止
grep -rlIE 'netflix\.com[^"[:space:]]*\?' site blender README.md | while read -r f; do
  sed -i -E 's#(netflix\.com/[^"?[:space:]]*)\?[^"[:space:]]*#\1#g' "$f"; echo "已清除 Netflix 追蹤碼：$f"
done || true
if grep -rnIE 'netflix\.com[^"[:space:]]*\?|trackId=|trkid=|tctx=' site blender README.md | cut -c1-160 | grep .; then
  echo '仍有 Netflix 追蹤碼，請先處理再提交。' >&2; exit 1
fi
# 公開儲存庫：擋下私人連結、信箱與金鑰
# 金鑰前後要有邊界，避免誤判模型檔裡的 base64；只印前 160 字
if grep -rnIoP 'app\.notion\.com|(?<![A-Za-z0-9+/_-])(AIza[\w-]{35}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,})(?![A-Za-z0-9+/=_-])|[\w.%+-]+@(gmail|outlook|hotmail|yahoo|icloud)\.' site blender README.md | cut -c1-160 | grep .; then
  echo '發現私人連結、信箱或金鑰，請先移除再提交。' >&2; exit 1
fi
big="$(find site blender qa -type f -size +50M)"
[ -z "$big" ] || { echo "超過 50 MB，請先壓縮或拆分：$big" >&2; exit 1; }
# 圖片存檔時嵌入的來源標記每次不同；畫面沒變就還原，避免重複上傳
python3 - <<'PY' || echo '略過圖片比對（需要 Python 與 Pillow）'
import io, re, subprocess as sp
from PIL import Image
px = lambda b: (lambda i: (i.size, i.mode, i.tobytes()))(Image.open(io.BytesIO(b)))
svg = lambda b: re.sub(rb'\s*xmlns:c2pa="[^"]*"|<metadata>\s*<c2pa:.*?</metadata>|<c2pa:.*?</c2pa:[^>]*>', b'', b, flags=re.S).strip()
out = sp.check_output(['git', '-c', 'core.quotepath=off', 'diff', '--name-only', '--diff-filter=M', '--', 'site', 'blender', 'qa'], text=True)
for f in out.splitlines():
    if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        old = sp.check_output(['git', 'show', 'HEAD:' + f])
        if px(old) == px(open(f, 'rb').read()):
            open(f, 'wb').write(old)
    elif f.lower().endswith('.svg'):
        old = sp.check_output(['git', 'show', 'HEAD:' + f])
        if svg(old) == svg(open(f, 'rb').read()):
            open(f, 'wb').write(old)
PY
echo '同步完成。有變動的檔案（沒有列出就不用提交）：'
git status --short -- site blender qa README.md
echo '用 git add <路徑> 指定提交，不用 git add -A。原則見 CONTRIBUTING.md。'
