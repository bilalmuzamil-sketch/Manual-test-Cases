#!/bin/bash
# everything that stopped when the Staging sign-in ended (28 Dec 06:42 UTC): start after a new sign-in is saved
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export WHY_NOW="repeat on the newest Staging version before the release"; HD="Heavy Duty"
ST_LITERAL=1 SITE=staging LANES=1 ST_WORKPLACE="$HD" ./lanes_new_tester.sh rfin "10005730 10005936" > /tmp/claude-0/shipto/rfin.log 2>&1
(ST_NEW18=1 ST_LITERAL=1 SITE=staging LANES=2 ST_WORKPLACE="$HD" ./lanes_new_tester.sh rfin2 "10008140 10008129 10005872 10007830 10005697 10005791 10005802 10005805 10005807 10005809 10005812 10005814 10005815" > /tmp/claude-0/shipto/rfin2.log 2>&1) &
(ST_WORKPLACE="$HD" ./run.sh staging addr28r tests/99-address-suggestions.spec.ts; ST_WORKPLACE="$HD" ./run.sh staging portal28r tests/14-portal-run.spec.ts; SECT=13 ST_LITERAL=1 ./run.sh staging g13r5769 tests/run.spec.ts -g "@c10005769"
 for c in 10005776 10005786 10005787 10005788 10005789 10005790 10005797; do BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="$HD" ./run.sh staging rd28$c tests/82-release-day.spec.ts -g $c; done) & wait
ST_LITERAL=1 SITE=staging LANES=1 ST_WORKPLACE="$HD" ./lanes_new_tester.sh rfin3 "10005899" > /tmp/claude-0/shipto/rfin3.log 2>&1
BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="$HD" ./run.sh staging rd2810005785 tests/82-release-day.spec.ts -g 10005785
echo "REST28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
