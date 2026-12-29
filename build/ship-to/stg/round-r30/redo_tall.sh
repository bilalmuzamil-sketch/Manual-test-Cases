#!/bin/bash
# redo_tall.sh — after redo_qb.sh: the tall "before" and "now" pictures of the two US invoices of the release-day tests (10007842, 10007844), each opened by its own address. Usage: redo_tall.sh ; state line "REDO TALL DONE"
S=/home/user/Manual-test-Cases/build/ship-to/stg; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; O=/tmp/claude-0/qbo/out
until grep -q "REDO CA DONE" /tmp/claude-0/shipto.status; do sleep 3; done
python3 - "$S" "$O" <<'P'
import json,sys
S,O=sys.argv[1:]; L={x['key']:x for x in json.load(open(S+'/release-day-us30/list.json'))}
for k in ('QB3-invoice','QB5-invoice'):
    j=json.load(open(f'{O}/{k}-new.json')); j['url']='/app/invoice?txnId='+str(L[k]['id']); json.dump(j,open(f'{O}/{k}-new.json','w'))
P
cd $Q; timeout 120 node company.mjs "QA 2 US" | tail -1 | cut -c1-120
for f in QB3-invoice-old QB3-invoice-new QB5-invoice-old QB5-invoice-new; do TALL=1560 timeout 120 node full.mjs $f < /dev/null 2>&1 | tail -1 | cut -c1-200; done
echo "REDO TALL DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
