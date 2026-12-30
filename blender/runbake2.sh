cd /tmp/bl
run(){ v/bin/python src/bake.py $1 $2 $3 2>&1 | grep -E "^##|rror|line "; date +%T; }
run panel 640 48; run door 512 48; run facade 1536 40; run portal 1024 40; run bay 1536 48; run wedge 1024 48; run pier 1024 48; run zoe 768 48; run pendant 256 32; run post 256 32
echo ALLDONE
