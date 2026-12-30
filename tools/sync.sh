#!/usr/bin/env bash
# 從專案資料夾同步到此儲存庫。用法：tools/sync.sh [來源資料夾] [網站子資料夾]
# 網站子資料夾預設 site；改版進行中時可指定已完成的版本。
set -euo pipefail
SRC="${1:-/mnt/project-files/reading-portal}"; SITE="${2:-site}"
cd "$(dirname "$0")/.."
# 海報與書封（圖集及其座標表）一律不進版本紀錄
EX=(--exclude='poster*' --exclude='cover*' --exclude=images.json --exclude=__pycache__ --exclude='.env*' --exclude=.DS_Store)
put() { # 來源資料夾 目標資料夾
  [ -d "$1" ] || { echo "找不到 $1" >&2; exit 1; }
  local t; t="$(mktemp -d)"
  tar -C "$1" "${EX[@]}" -cf - . | tar -C "$t" -xf -
  rm -rf "./$2"; mkdir -p "$2"; cp -r "$t/." "$2/"; rm -rf "$t"
}
# data/（Notion 原始清單）依高捷決定不公開
for d in blender qa; do put "$SRC/$d" "$d"; done
put "$SRC/$SITE" site
sed -e 's/^- `data\/`.*/- `data\/` 從 Notion 匯出的原始清單（不公開，未放進此儲存庫）/' -e 's/、海報圖集）/）/' "$SRC/README.md" > README.md
echo '同步完成。提交前請看 git status，確認沒有新的海報或書封檔。'
