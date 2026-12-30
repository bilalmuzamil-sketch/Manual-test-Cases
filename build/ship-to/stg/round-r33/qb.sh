#!/bin/bash
# qb.sh — started by run.sh, posts nothing: as soon as the US and then the Canada records are made, each is read in QuickBooks and pictured (invoices, credit memos, cheques), then the documents of the before/after tests. One QuickBooks browser, so one after another. State "QB33 DONE" (from round-r30, with the later corrections of its redo_qb.sh, redo_tall.sh and redo_last.sh)
S=$(cd "$(dirname "$0")/.." && pwd); R=$S/round-r33; Q=$S/../../testing-tools/qbo; X=$S/../e2e; L=/tmp/claude-0/shipto/r33; O=/tmp/claude-0/qbo/out; ST=/tmp/claude-0/shipto.status; mkdir -p $L
W() { until grep -q "$1" $ST; do [ -f $L/stop ] && exit; sleep 5; done; }
more() { python3 $R/qbcr.py $1 > $L/qbcr-$1.txt; cd $Q; while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-250; n=$(echo "$r" | awk -F'|' '{gsub(" ","",$3); print $1"-"$3}'); TALL=${2:-1090} timeout 110 node full.mjs "$n" < /dev/null 2>&1 | tail -1 | cut -c1-150; done < $L/qbcr-$1.txt; }
QW() { until bash $Q/alive.sh | grep -q =alive; do grep -q "QB33 WAITS" $ST || echo "QB33 WAITS for a QuickBooks sign-in $(date -u +%H:%M)" >> $ST; sleep 120; done; }

W "US33 DONE"; (cd $X; CASES="10007839 10007906" ST_WORKPLACE="Las Goku" ./run.sh staging cred33us tests/122-credits-of.spec.ts)
QW; (cd $Q && timeout 120 node company.mjs "QA 2 US") > $L/qbf-us.log 2>&1
cd $S; ./qb_read_all.sh "Las Goku" > $L/qbr-us.log 2>&1; more us 1560 > $L/qbcr-us.log 2>&1; TALL=1560 $R/qb_full.sh "Las Goku" >> $L/qbf-us.log 2>&1
(cd $Q; timeout 150 node math.mjs 10007902-Invoice < /dev/null 2>&1 | tail -2 | cut -c1-300) > $L/math.log 2>&1
bash $R/rel_read.sh us > $L/rel-us.log 2>&1
cd $Q; timeout 500 node before.mjs check "QA 2 US" > $L/before-us.txt 2>&1; timeout 200 node lists.mjs QB3-customer QB5-customer >> $L/before-us.txt 2>&1
python3 -c "
import json, sys
S, O = sys.argv[1:]; K = {x['key']: x for x in json.load(open(S + '/release-day-us33/list.json'))}
for k in ('QB3-invoice', 'QB5-invoice'): j = json.load(open(f'{O}/{k}-new.json')); j['url'] = '/app/invoice?txnId=' + str(K[k]['id']); json.dump(j, open(f'{O}/{k}-new.json', 'w'))
" "$S" "$O" > $L/tall.log 2>&1 && for f in QB3-invoice-old QB3-invoice-new QB5-invoice-old QB5-invoice-new; do TALL=1560 timeout 120 node full.mjs $f < /dev/null 2>&1 | tail -1 | cut -c1-200; done >> $L/tall.log 2>&1
echo "QB US 33 READ $(date -u +%H:%M)" >> $ST

W "CA33 DONE"; (cd $X; CASES="10007838 10007905" ST_WORKPLACE="Heavy Duty" ./run.sh staging cred33ca tests/122-credits-of.spec.ts)
QW; (cd $Q && timeout 120 node company.mjs "STAGING Canada") > $L/qbf-ca.log 2>&1
cd $S; ./qb_read_all.sh "Heavy Duty" > $L/qbr-ca.log 2>&1; more ca > $L/qbcr-ca.log 2>&1; $R/qb_full.sh "Heavy Duty" >> $L/qbf-ca.log 2>&1
bash $R/rel_read.sh ca > $L/rel-ca.log 2>&1
cd $Q; timeout 500 node before.mjs check "STAGING Canada" > $L/before-ca.txt 2>&1
echo "QB33 DONE $(date -u +%H:%M)" >> $ST
