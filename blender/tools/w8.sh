#!/bin/bash
# w8.sh <GL> <前綴> u1 u2 ... 第 8 世界定點截圖（同樣的鏡頭路徑）
G=$1; P=$2; shift 2; S='[{"n":"_a","js":"await __p.load8();await __p.travel(8);__p.warp.st.t=12.3;__p.frame(.01);__p.frame(.01)"}'; for t in $@; do S+=",{\"n\":\"$P$t\",\"js\":\"__p.st.u=__p.st.uT=$t;for(let i=0;i<${FR:-6};i++)__p.frame(.03);await new Promise(r=>setTimeout(r,900));for(let i=0;i<${FR:-6};i++)__p.frame(.03)\"}"; done; S+=']'
cd /tmp/w3; GL=${G#0} QS="&still&q=${Q:-0}" W=${W:-960} H=${H:-540} LT=60000 STEPS="$S" timeout ${TO:-110} node shot.mjs /tmp/s4 | grep -v "^shot\|ERR_FAILED\|404 (Not" | cut -c1-900
