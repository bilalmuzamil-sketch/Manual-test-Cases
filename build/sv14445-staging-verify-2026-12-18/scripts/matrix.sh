#!/bin/bash
# runs WO 2..18 through the modes; WO1 (S-46251) already used for gap
cd "$(dirname "$0")"
mapfile -t W < <(awk '{print $1}' ../ev/wos.txt)
MODES=(skip gap normal pickfirst cancel cancel fail fail fail failbefore failbefore failbefore offline1 offline1 offline1 offline2 offline2 offline2)
for i in $(seq 1 17); do m=${MODES[$i]}; id=${W[$i]}
  echo "=== $i $m $id" >> ../ev/matrix.log
  TAG="-r$i" NODE_USE_ENV_PROXY=1 timeout 200 node race.mjs staging $m $id "10 Trucking" 6000 2>&1 | grep -E "MARKER|clicked|picked|message seen|RES |SUMMARY|NO GAP|BACK ONLINE|STATE (continue|settled|online)" | cut -c1-300 >> ../ev/matrix.log
done
echo DONE >> ../ev/matrix.log
