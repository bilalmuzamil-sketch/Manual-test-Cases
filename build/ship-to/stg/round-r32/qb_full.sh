#!/bin/bash
# qb_full.sh — after qb_read_all.sh: the tall picture (address + totals) with the place of every text, for every record read without an error since r32.start and not pictured since. Usage: qb_full.sh "Las Goku"|"Heavy Duty"; ends with "QB FULL <location> DONE" (from round-r30)
H=/home/user/Manual-test-Cases/build/ship-to/stg; cd "$H/../../testing-tools/qbo" || exit 2; until ! pgrep -f "qb_read_all.sh" >/dev/null; do sleep 4; done
python3 - "$1" "$H" <<'P' > /tmp/claude-0/shipto/r32/qb-full-todo.txt
import json,sys,os
O='/tmp/claude-0/qbo/out/'
for k,v in json.load(open(sys.argv[2]+'/qb-prepared-staging.json')).items():
    if v['location']!=sys.argv[1]: continue
    for t in ('Invoice','CreditMemo','Cheque','Check'):
        f=f'{O}{k}-{t}.json'
        if os.path.exists(f) and '"ERR"' not in open(f).read() and os.path.getmtime(f)>float(open('/tmp/claude-0/shipto/r32.start').read()):
            p=f'{O}{k}-{t}-full.png'
            if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime(f): print(f'{k}-{t}')
P
while IFS= read -r r; do timeout 110 node full.mjs "$r" < /dev/null 2>&1 | grep -v "^ \|^$\|Node.js\|^}" | tail -1 | cut -c1-200; done < /tmp/claude-0/shipto/r32/qb-full-todo.txt
echo "QB FULL $1 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
