#!/bin/bash
# qb_read_all.sh — read every prepared Staging QuickBooks record of ONE country that has not been read yet (invoice, and the credit when there is one), one after another. Usage: ./qb_read_all.sh "Heavy Duty"|"Las Goku"   (log /tmp/claude-0/shipto/qb-read.log)
H=$(cd "$(dirname "$0")" && pwd); cd "$H/../../testing-tools/qbo" || exit 2
python3 - "$1" "$H" <<'P' > /tmp/claude-0/shipto/qb-todo.txt
import json,sys,os
from datetime import datetime   # 30 Dec 2026: a reading older than the document is no reading (a number found by chance in an old file left one credit out)
for k,v in json.load(open(sys.argv[2]+'/qb-prepared-staging.json')).items():
    if v['location']!=sys.argv[1] or v.get('notSent'): continue
    a=[(v['workOrder'],'Invoice')]+([(v['credit'],'Credit Memo')] if v.get('credit') else [])
    for n,t in a:
        f=f"/tmp/claude-0/qbo/out/{k}-{t.replace(' ','')}.json"; ok=os.path.exists(f) and os.path.getmtime(f) > datetime.fromisoformat(v['at'].replace('Z','+00:00')).timestamp() and n.split('-')[-1] in open(f).read() and '"ERR"' not in open(f).read()
        if not ok: print(f"{k}|{n}|{t}|{v['customer']}")
P
while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-300; done < /tmp/claude-0/shipto/qb-todo.txt
echo "QB READ $1 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
