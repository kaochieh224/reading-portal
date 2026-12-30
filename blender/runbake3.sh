cd /tmp/bl
run(){ v/bin/python src/bake.py $1 $2 $3 2>&1 | grep -E "^##|rror|line "; date +%T; }
run panel 640 32; run door 512 32; run facade 1536 32; run wedge 1024 40; run zoe 768 32; run bay 1536 40; run pier 1024 40; run pendant 256 32; run post 256 32
echo ALLDONE
