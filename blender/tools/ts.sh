#!/bin/bash
# ts.sh <前綴> u... 入口世界定點截圖（WebGL、低畫質）
P=$1; shift; S='['; for t in $@; do S+="{\"n\":\"$P$t\",\"js\":\"__p.st.open=1;__p.st.u=__p.st.uT=$t;__p.reset();for(let i=0;i<${FR:-5};i++)__p.frame(.03)\"},"; done; S=${S%,}']'
cd /tmp/w3; SITE=${SITE:-/tmp/site3t} GL=1 QS="&still&q=${Q:-0}" W=${W:-960} H=${H:-540} LT=${LT:-90000} STEPS="$S" timeout ${TO:-170} node shot.mjs /tmp/s4 | grep -v "^shot\|ERR_FAILED\|404 (Not" | cut -c1-900
