cd /tmp/bl
run(){ v/bin/python src/bake.py $1 $2 $3 2>&1 | grep -E "^##|rror|line "; date +%T; }
run pier 1024 32; run wedge 1024 32; run portal 1024 24; run bay 1536 32; run facade 1536 20; run panel 640 32; run door 512 32; run zoe 768 32; run pendant 256 24; run post 256 24
echo ALLDONE
