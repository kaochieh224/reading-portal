#!/bin/bash
# mergepack.sh <世界編號>…：從 /tmp/ids<N> 打包物件到 /tmp/Z，驗證無損，放進 /tmp/new；並重算 /tmp/chg 的小圖
R=/home/user/kaochieh224/reading-portal; PY=/tmp/bl/v/bin/python; cd /tmp; rm -rf Z Zraw; mkdir Z
(cd $R; git sparse-checkout add '/objects/*/*.glb')
for n in "$@"; do rm -rf G$n; mkdir G$n; for i in $(cat ids$n); do cp $R/objects/$i/$i.glb G$n/; done; done
for n in "$@"; do $PY w3/objpack2.py $n /tmp/G$n /tmp/Z & done; wait
$PY w3/objtex3.py $R/objects/textures /tmp/Z/tex "$@"; cp -r Z Zraw; $PY w3/objzip.py /tmp/Z "$@"; node ck/v2.mjs | tail -2
for n in "$@"; do rm -f new/assets/obj/${n}_*.json; done; cp Z/obj*.json new/assets/; cp Z/obj/* new/assets/obj/; for f in Z/tex/*; do g=new/assets/tex/$(basename $f); cmp -s $f $g || { echo -n "$(basename $f) "; cp $f $g; }; done; echo
[ -s chg ] && { cd w3; node r2.cjs $R /tmp/w3/node_modules /tmp/atl $(cat /tmp/chg); cd ..; $PY at.py; $PY /mnt/project-files/reading-portal/blender/tools/atlas.py /tmp/atw /tmp/new; }
