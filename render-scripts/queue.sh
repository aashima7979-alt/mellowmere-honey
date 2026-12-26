cd .; PY=.venv/bin/python; mkdir -p out/hive out/jar
while pgrep -f "comb.py run" >/dev/null; do sleep 2; done
unset SMP PCT
for sc in keeper water winter; do SC=$sc $PY blend/scenes.py still; done
for v in 1 2 3; do VAR=$v $PY blend/jar.py prod; done
$PY blend/hivefilm.py run 72 0 72
$PY blend/jar.py run 60 0 60
SC=flower SMP=14 $PY blend/scenes.py run 48 0 48
SC=door SMP=14 $PY blend/scenes.py run 48 0 48
echo ALLDONE
