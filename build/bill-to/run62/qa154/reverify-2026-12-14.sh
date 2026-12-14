#!/bin/bash
cd /home/user/Manual-test-Cases/build/bill-to/run62
run() { echo "=== $(date -u +%H:%M) $*"; timeout 1500 env "$@" 2>&1 | tail -12; echo "=== done $(date -u +%H:%M) rc=$?"; }
run ONLY=296610 node s01a.mjs
run ONLY=296609 node s01b.mjs
run ONLY=296612,296613 node s02.mjs
run ONLY=296878,296885,296886 node sdA.mjs
run ONLY=296696,296697,296698 node s07a.mjs
run ONLY=296904,296947 node sdD.mjs
run ONLY=296652 node s04b.mjs
run ONLY=296790 node s14a.mjs
run ONLY=296929,296932 node sdH.mjs
echo ALLDONE
