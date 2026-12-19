#!/bin/bash
# proof_repair.sh — 18 Dec 2026: after the main proof chain, re-runs WHOLE test files until every test is "Ready to hand over" (a current pass
# with the browser on screen AND without a screen, no current failure — the rule in build/bill-to/report/make_automation_csv.py), at most 2 rounds (ROUNDS="3 4" runs rounds 3 and 4, parts headed4-/h7- and headed5-/h8-).
# Round r names its parts headed$((r+1))-NN (on screen) and h$((r+4))-NN (without a screen); a finished part is never run twice (resumable).
# A file whose tests still fail after a round is left for a person to root-cause (stg.status says which).
cd "$(dirname "$0")/.."
run() { local P=$1 F=$2 H=$3; for t in 1 2 3 4; do [ -s /tmp/claude-0/proof/$P-$F.json ] && return; handover/proof.sh $P-$F $H tests/$F-; [ $? -ne 3 ] && return; sleep 300; done; }
for r in ${ROUNDS:-1 2}; do
  python3 ../report/make_automation_csv.py > /dev/null 2>&1 || { echo "proof-repair: summary failed $(date -u +%H:%M)" >> /tmp/claude-0/stg.status; exit 1; }
  read -r HEADED HEADLESS < <(python3 - <<'P'
import csv
rows = list(csv.DictReader(open('../report/automation-tests.csv')))
hd = sorted({r['file_no'] for r in rows if r['ready'] != 'Ready to hand over' and not r['current_headed']})
hl = sorted({r['file_no'] for r in rows if r['ready'] != 'Ready to hand over' and (not r['current_headless'] or r['ready'] == 'Failed on the current tests')})
print(','.join(hd) or '-', ','.join(hl) or '-')
P
)
  echo "proof-repair round $r: on screen [$HEADED] without a screen [$HEADLESS] $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
  [ "$HEADED" = "-" ] && [ "$HEADLESS" = "-" ] && break
  for F in ${HEADED//,/ }; do [ "$F" = "-" ] || run headed$((r+1)) $F headed; done
  for F in ${HEADLESS//,/ }; do [ "$F" = "-" ] || run h$((r+4)) $F -; done
done
python3 ../report/make_automation_csv.py | head -1 | sed "s/^/proof-repair done $(date -u +%H:%M) /" >> /tmp/claude-0/stg.status
