#!/bin/bash
# fixed.sh <site 資料夾> <輸出資料夾>：金字塔固定鏡頭，1280x720、畫質 1、WebGL2；同時輸出 cameras.json
cd "$(dirname "$0")"; mkdir -p "$2"; R='{const c=__p.cam,f=c.position.toArray().map(v=>+v.toFixed(3)),q=c.quaternion.toArray().map(v=>+v.toFixed(5));console.error("CAM "+JSON.stringify({name:N,at:K,pos:f,quat:q,fov:+c.fov.toFixed(2)}))}'
run(){ SITE=$1 GL=1 QS="&still&q=1" W=1280 H=720 LT=90000 STEPS="$3" timeout 175 node shot.mjs "$2" | grep '^CAM' | sed 's/^CAM //'; }
u(){ for t in "$@"; do printf '{"n":"u%s","js":"const N=\\"u%s\\",K=\\"u=%s\\";__p.st.open=1;__p.st.u=__p.st.uT=%s;__p.reset();for(let i=0;i<6;i++)__p.frame(.03);%s"},' $t $t $t $t "$(echo "$R"|sed 's/"/\\"/g')"; done; }
p(){ printf '{"n":"_","js":"__p.st.open=1;__p.st.u=__p.st.uT=.06;__p.frame(.03);__p.enter()"},'; for t in "$@"; do printf '{"n":"p%s","js":"const N=\\"p%s\\",K=\\"過場 %s 秒\\";for(let i=0;i<4;i++){__p.pas.t=%s-.03;__p.frame(.03)};%s"},' $t $t $t $t "$(echo "$R"|sed 's/"/\\"/g')"; done; }
A=$(u .02 .055 .15 .24 .36); B=$(u .52 .66 .82 .97); C=$(p 1.6 3.4 5.2 6.8 9.2)
(run "$1" "$2" "[${A%,}]" >/tmp/c1)& (run "$1" "$2" "[${B%,}]" >/tmp/c2)& (run "$1" "$2" "[${C%,}]" >/tmp/c3)& wait
cat /tmp/c1 /tmp/c2 /tmp/c3 | sed 's/$/,/' | sed '1s/^/[/;$s/,$/]/' > "$2/cameras.json"
