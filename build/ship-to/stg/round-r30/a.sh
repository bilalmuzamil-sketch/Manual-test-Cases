#!/bin/bash
# a.sh — 28 Dec 2026 evening, QA lead: "Then you have to re-run ALL the tests of Ship TO". Part A, all at once: main tests (4 lanes) + QuickBooks US lane + QuickBooks Canada lane. Then b.sh. State lines in /tmp/claude-0/shipto.status
S=$(cd "$(dirname "$0")/.." && pwd); X=$S/../e2e; Q=$S/../../testing-tools/qbo; L=/tmp/claude-0/shipto; O=/tmp/claude-0/qbo/out; cd $X
export ST_LITERAL=1 SITE=staging WHY_NOW="the whole Ship To run again before the release"; date +%s > $L/r30.start
ids() { python3 -c "import json;print(' '.join(json.load(open('$S/run-lists.json'))['$1']))"; }
rep() { (cd $Q; timeout 110 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); }
(LANES=${LN:-4} ./lanes_new_tester.sh r30 "$(ids main)" > $L/r30.log 2>&1) &
( export ST_WORKPLACE="Las Goku"; MODE=set ./run.sh staging q30map tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q30tax tests/102-location-tax.spec.ts
  (cd $Q && timeout 120 node company.mjs "QA 2 US"); rep sg30-0; prev=0
  for c in 10005767 10005768 10007902 10007835; do
    [ $c = 10007902 ] && export ST_USRATE="California Dept rate" || unset ST_USRATE
    LANES=1 ./lanes_new_tester.sh "qr30$c" "$c"; for k in 1 2 3 4 5; do rep sg30-$c; cmp -s $O/rep-sg30-$c.json $O/rep-sg30-$prev.json || break; sleep 15; done; prev=$c
  done; unset ST_USRATE; echo "QBREP30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
  LANES=1 ./lanes_new_tester.sh q30us "10007831 10007832 10007833 10007834 10007836 10007837"
  ST_NEW18=1 LANES=1 ./lanes_new_tester.sh n30us "10007839 10007906 10008127 10008128 10008130"
  for c in 10007842 10007844 10007846; do SECT=20 ST_LITERAL=1 ST_REL=1 ST_STAMP=none ST_T=480000 ./run.sh staging grel30$c tests/run.spec.ts -g "@c$c"; done
  MODE=empty ./run.sh staging q30mapback tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q30taxback tests/102-location-tax.spec.ts; echo "US30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status ) > $L/us30.log 2>&1 &
( export ST_WORKPLACE="Heavy Duty"; LANES=1 ./lanes_new_tester.sh q30ca "10005761 10005762 10005763 10005764 10005765 10005766 10005770"
  ST_NEW18=1 LANES=1 ./lanes_new_tester.sh n30ca "10008129 10008131 10008132 10008133 10008134 10008135 10008136 10008137 10008138 10008139 10008140 10008141 10008142 10008143 10008144 10008145"
  for c in 10007840 10007841 10007843; do SECT=20 ST_LITERAL=1 ST_REL=1 ST_STAMP=none ST_T=480000 ./run.sh staging grel30$c tests/run.spec.ts -g "@c$c"; done
  echo "CA30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status ) > $L/ca30.log 2>&1 &
wait; echo "PART A 30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
