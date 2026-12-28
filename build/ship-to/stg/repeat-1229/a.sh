#!/bin/bash
# a.sh — 28 Dec 2026 evening, QA lead: "Then you have to re-run ALL the tests of Ship TO". Part A, all at once: main tests (4 lanes) + QuickBooks US lane + QuickBooks Canada lane. Then b.sh. State lines in /tmp/claude-0/shipto.status
S=$(cd "$(dirname "$0")/.." && pwd); X=$S/../e2e; Q=$S/../../testing-tools/qbo; L=/tmp/claude-0/shipto; O=/tmp/claude-0/qbo/out; cd $X
export ST_LITERAL=1 SITE=staging WHY_NOW="the whole Ship To run again before the release"; date +%s > $L/r29.start
ids() { python3 -c "import json;print(' '.join(json.load(open('$S/run-lists.json'))['$1']))"; }
rep() { (cd $Q; timeout 110 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); }
(LANES=4 ./lanes_new_tester.sh r29 "$(ids main)" > $L/r29.log 2>&1) &
( export ST_WORKPLACE="Las Goku"; MODE=set ./run.sh staging q29map tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q29tax tests/102-location-tax.spec.ts
  (cd $Q && timeout 120 node company.mjs "QA 2 US"); rep sg29-0; prev=0
  for c in 10005767 10005768 10007902 10007835; do
    [ $c = 10007902 ] && export ST_USRATE="California Dept rate" || unset ST_USRATE
    LANES=1 ./lanes_new_tester.sh "qr29$c" "$c"; for k in 1 2 3 4 5; do rep sg29-$c; cmp -s $O/rep-sg29-$c.json $O/rep-sg29-$prev.json || break; sleep 15; done; prev=$c
  done; unset ST_USRATE; echo "QBREP29 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
  LANES=1 ./lanes_new_tester.sh q29us "10007831 10007832 10007833 10007834 10007836 10007837"
  ST_NEW18=1 LANES=1 ./lanes_new_tester.sh n29us "10007839 10007906 10008127 10008128 10008130"
  MODE=empty ./run.sh staging q29mapback tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q29taxback tests/102-location-tax.spec.ts; echo "US29 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status ) > $L/us29.log 2>&1 &
( export ST_WORKPLACE="Heavy Duty"; LANES=1 ./lanes_new_tester.sh q29ca "10005761 10005762 10005763 10005764 10005765 10005766 10005770"
  ST_NEW18=1 LANES=1 ./lanes_new_tester.sh n29ca "10008129 10008131 10008132 10008133 10008134 10008135 10008136 10008137 10008138 10008139 10008140 10008141 10008142 10008143 10008144 10008145"
  echo "CA29 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status ) > $L/ca29.log 2>&1 &
wait; echo "PART A 29 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
