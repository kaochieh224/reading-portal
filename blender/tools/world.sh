#!/bin/bash
# world.sh <編號[:資料夾]> <輸出資料夾> [gl|gpu]：檢查一個世界。固定鏡頭、10 秒過場、點選、返回入口。SITE 指向 site 資料夾
cd "$(dirname "$0")"; A=$1; N=${A%%:*}; O=$2; mkdir -p $O; GLV=1; [ "$3" = gpu ] && GLV=
S='[{"n":"_a","js":"window.__w=await __p.loadW('$N');__p.st.open=1;__p.st.u=__p.st.uT=.24;__p.frame(.03);__p.frame(.03);await __p.travel('$N');for(let i=0;i<14&&__p.st.dep;i++)__p.frame(.1)"},{"n":"dep","js":"for(let i=0;i<40&&__p.st.dep;i++)__p.frame(.1)"}'
for t in ${T:-2.1 3.5 5.5 7.5 9.95}; do S+=',{"n":"t'$t'","js":"const T=__p.tv;for(let i=0;i<4;i++){T.st.t='$t'-(T.custom?2:0)-.03;__p.frame(.03)}"}'; done
S+=',{"n":"w0","js":"for(let i=0;i<40&&__p.tv;i++){__p.tv.st.t=Math.max(__p.tv.st.t,__p.tv.LEN-.1);__p.frame(.05)}for(let i=0;i<5;i++)__p.frame(.03);console.error(\"IN\",__p.cx&&__p.cx.id)"}'
i=0; for u in ${UU:-.05 .16 .33 .5 .7 .9 1}; do S+=',{"n":"w'$u'","js":"__p.st.u=__p.st.uT='$u';__p.reset();for(let i=0;i<6;i++)__p.frame(.03)"}'; done
S+=',{"n":"sel","js":"const q=__p.cx.slots[2];__p.select(q.o.id);await new Promise(r=>setTimeout(r,2500));for(let i=0;i<6;i++)__p.frame(.06);console.error(\"SEL\",__p.st.sel===q.o.id)"},{"n":"back","js":"__p.release();for(let i=0;i<4;i++)__p.frame(.05);__p.st.tw=null;await __p.travel(0);for(let i=0;i<60&&__p.tv;i++){__p.tv.st.t=Math.max(__p.tv.st.t,__p.tv.LEN-.1);__p.frame(.05)}__p.frame(.03);console.error(\"BACK\",__p.cx===null)"}]'
GL=$GLV QS="&still&q=${Q:-0}&dev=$A" W=${W:-960} H=${H:-540} LT=120000 STEPS="$S" timeout ${TO:-280} node shot.mjs $O | grep -v "ERR_FAILED\|404 (Not"
