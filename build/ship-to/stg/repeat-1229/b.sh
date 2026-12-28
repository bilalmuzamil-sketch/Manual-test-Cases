#!/bin/bash
# b.sh — after a.sh: (1) tests that switch a company setting, one at a time; (2) the 24 newest and the design tests; (3) tests with their own method. State lines in /tmp/claude-0/shipto.status, end "PART B 29 DONE"
until grep -q "PART A 29 DONE" /tmp/claude-0/shipto.status; do sleep 5; done
S=$(cd "$(dirname "$0")/.." && pwd); L=/tmp/claude-0/shipto; cd $S/../e2e; export ST_LITERAL=1 SITE=staging WHY_NOW="the whole Ship To run again before the release"; HD="Heavy Duty"
ids() { python3 -c "import json;print(' '.join(json.load(open('$S/run-lists.json'))['$1']))"; }
cu() { python3 -c "import json;print(json.load(open('../run70/overnight-staging.json'))['$1']['$2'])"; }
LANES=1 ./lanes_new_tester.sh s29 "$(ids solo)" > $L/s29.log 2>&1
LANES=1 ./lanes_new_tester.sh s29v "10008377 10008391" >> $L/s29.log 2>&1
LANES=4 ./lanes_new_tester.sh v29 "10008370 10008371 10008372 10008373 10008374 10008375 10008376 10008378 10008379 10008380 10008381 10008382 10008383 10008384 10008385 10008386 10008387 10008388 10008389 10008390 10008392 10008393" > $L/v29.log 2>&1
LANES=5 ./lanes_new_tester.sh d29 "$(ids design)" > $L/d29.log 2>&1
( export ST_WORKPLACE="$HD"; ./run.sh staging r29seed tests/111-earlier-day-seeds.spec.ts; KEY=ST-S12-11 FLOW=refund TAG=r29a ./run.sh staging r29gwA tests/41-goodwill-credit.spec.ts
  export CO=$(cu ST-S12-13 customerId) NUM=$(cu ST-S12-13 number); FLOW=apply CDAY=2026-12-26 AMT=55.00 TAG=r29b ./run.sh staging r29gwB tests/41-goodwill-credit.spec.ts; FLOW=reverse TAG=r29c ./run.sh staging r29gwC tests/41-goodwill-credit.spec.ts; unset CO NUM
  SECT=12 ST_CREDIT_DONE=1 ./run.sh staging g12r29x tests/run.spec.ts -g "@c1000(5760|5915)" ) > $L/cr29.log 2>&1 &
( MODE=empty ./run.sh staging r29spareA tests/118-no-tax-location.spec.ts; SECT=09 ST_WORKPLACE="ZZAUTOTEST Spare Location" ./run.sh staging g09r29x tests/run.spec.ts -g "@c10005906"; MODE=back ./run.sh staging r29spareB tests/118-no-tax-location.spec.ts
  ST_OLDWAY=1 LANES=1 ./lanes_new_tester.sh o29 "10005594 10005698 10006539" ) > $L/sp29.log 2>&1 &
( export ST_WORKPLACE="$HD"; ./run.sh staging addr29 tests/99-address-suggestions.spec.ts; ./run.sh staging portal29 tests/14-portal-run.spec.ts; SECT=13 ./run.sh staging g13r295769 tests/run.spec.ts -g "@c10005769"
  LANES=1 ./lanes_new_tester.sh x29 "10007830 10005697 10005791 10005802 10005805 10005807 10005809 10005812 10005814 10005815" ) > $L/x29.log 2>&1 &
( for c in 10005776 10005786 10005787 10005788 10005789 10005790 10005797; do BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="$HD" ./run.sh staging rd29$c tests/82-release-day.spec.ts -g $c; done ) > $L/rd29.log 2>&1 &
wait; BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="$HD" ./run.sh staging rd2910005785 tests/82-release-day.spec.ts -g 10005785
echo "PART B 29 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
