#!/bin/bash
# redo_last.sh — after redo_tall.sh: the "See the math" window of the US invoice of 10007902, then the Canadian invoice of 10005762 once more (its tax code was not drawn yet when it was read). State line "REDO LAST DONE"
S=/home/user/Manual-test-Cases/build/ship-to/stg; cd $S/../../testing-tools/qbo; until grep -q "REDO TALL DONE" /tmp/claude-0/shipto.status; do sleep 3; done
timeout 150 node math.mjs 10007902-Invoice < /dev/null 2>&1 | tail -2 | cut -c1-300
timeout 120 node company.mjs "STAGING Canada" | tail -1 | cut -c1-100
j=$(python3 -c "import json;v=json.load(open('$S/qb-prepared-staging.json'))['10005762'];print('10005762|'+v['workOrder']+'|Invoice|'+v['customer'])")
timeout 150 node read.mjs "$j" < /dev/null 2>&1 | tail -1 | cut -c1-250; TALL=1090 timeout 120 node full.mjs 10005762-Invoice < /dev/null 2>&1 | tail -1 | cut -c1-200
echo "REDO LAST DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
