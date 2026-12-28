#!/bin/bash
# last_runs.sh — after the whole runs: every test that has not yet two passes without a screen and two on screen since its last change runs again, twice each way (e1 e2 without, e3 e4 on screen). IDS=<id,id> instead of reading tests.csv
cd "$(dirname "$0")"; S=/tmp/claude-0/shipto.status; until grep -q "ALLRUNS done" $S || [ -n "$IDS" ]; do sleep 5; done; C=/tmp/claude-0/pkge
while [ -f /tmp/claude-0/hold.last ]; do sleep 5; done   # a repair is still being made: its test must be in the package
[ -n "$IDS" ] || { (cd ../report/playwright && python3 make_pw_csv.py > /dev/null); IDS=$(python3 -c "import csv;print(','.join(r['test'] for r in csv.DictReader(open('../report/playwright/tests.csv')) if r['ready'] != 'Ready to hand over'))"); }
[ -n "$IDS" ] || { echo "LASTRUNS nothing left to run $(date -u +%H:%M)" >> $S; exit 0; }
echo "$IDS" > /tmp/claude-0/last.ids; HANDOVER_OUT=$C HANDOVER_TRY=$IDS python3 make_handover.py | tail -1 >> $S; [ -d $C/node_modules ] || cp -r ../playwright/node_modules $C/
for n in e1 e2; do PKG=$C ./prove.sh $n -; done; for n in e3 e4; do PKG=$C ./prove.sh $n headed; done; echo "LASTRUNS done $(date -u +%H:%M)" >> $S
