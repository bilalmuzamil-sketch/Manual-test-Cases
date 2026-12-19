#!/bin/bash
# final_part3.sh — 19 Dec 2026: Bill To FINAL PASS Part 3, the automatic batches (stg/final/PART3-PLAN.md), run after the automated queue ends (FINAL-DONE).
# R rechecks · A old data · B release-day Edit Customer/imported · C Remit To locations · D Remit To print layouts. One job at a time; each step logs
# "final3-<name> START/done" to /tmp/claude-0/final.status (read by make_final_progress_csv.py). Batches that need Gmail or hand restores are run by hand.
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; mkdir -p $O
until grep -q 'FINAL-DONE' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
base() { export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md; source /tmp/claude-0/portal-stg-run.env
  export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) BT_PUBLIC_API_KEY=${BT_PUBLIC_API_KEY:-$(cat /tmp/svapi/staging-key 2>/dev/null)}; }
step() { local name=$1 ws=$2; shift 2; base; echo "final3-$name START $(date -u +%H:%M)" >> $S
  BT_WORKPLACE="$ws" PLAYWRIGHT_JSON_OUTPUT_FILE=$O/$name.json timeout 5400 npx playwright test "$@" --workers=1 --output=/tmp/claude-0/out/final3-$name --reporter=line,json > $O/$name.log 2>&1
  echo "final3-$name done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/$name.log | grep -aoE '[0-9]+ (passed|failed|flaky|skipped)' | tr '\n' ' ')" >> $S; }
step R1 "Staging Lethbridge" tests/zz-final-recheck.spec.ts
unset BT_ONEOFFS; step R2 "Staging Lethbridge" tests/06-change-customer.spec.ts tests/11-reverse-and-invoice-again.spec.ts tests/22-what-must-not-change.spec.ts --grep "@c10000721|@c10000793|@c10000886"
BT_NOQB_LOCATION="Staging Lethbridge" step R3 "Staging Lethbridge" tests/16-quickbooks.spec.ts --grep @c10000845
step A "Staging Lethbridge" tests/zz-stg-old.spec.ts --grep "@r10000959|@r10005314"
step B "Staging Lethbridge" tests/zz-stg-relday2.spec.ts --grep "@r10005192|@r10000887"
step C1 "Staging Lethbridge" tests/zz-stg-remit.spec.ts --grep "@remitlocs|@r10000935|@r10005339"
step C2 "BT-S8-22 Coast" tests/zz-stg-remit.spec.ts --grep "@r10005478"
step C3 "BT-S8-23 Coast" tests/zz-stg-remit.spec.ts --grep "@r10005479"
BT_STEPSHOTS=1 step D "Staging Lethbridge" tests/zz-stg-remit.spec.ts --grep "@dremit" --retries=0
echo "final3-auto ALL-DONE $(date -u +%H:%M)" >> $S
