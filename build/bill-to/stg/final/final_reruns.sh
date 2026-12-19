#!/bin/bash
# final_reruns.sh — 19 Dec 2026: last re-runs after the invoice-mail seed (final3-E1b done): @paycols (10005403 step 3 comparison picture; the first
# try hit Staging's "could not load") in soft mode, and 10006526 (Stripe's 3D Secure test page never showed COMPLETE) with the portal switches.
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-E1b done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_WORKPLACE="Staging Lethbridge" BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-RR START $(date -u +%H:%M)" >> $S
BT_STEPSHOTS=1 BT_SOFT=1 timeout 1800 npx playwright test tests/24-design.spec.ts --grep "@paycols" --workers=1 --retries=0 --output=/tmp/claude-0/out/final-paycols2 --reporter=line > $O/paycols2.log 2>&1
BT_NEW1216=1 BT_EV1216=/tmp/claude-0/final-ev-portal BT_MAILBASE="$(cat /tmp/claude-0/mailbase)" PLAYWRIGHT_JSON_OUTPUT_FILE=$O/P2.json timeout 2400 npx playwright test tests/15-customer-portal.spec.ts --grep "@c10006526" --workers=1 --retries=0 --output=/tmp/claude-0/out/final3-P2 --reporter=line,json > $O/P2.log 2>&1
echo "final3-RR done $(date -u +%H:%M) paycols:$(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/paycols2.log | grep -aoE '[0-9]+ (passed|failed)' | tr '\n' ' ') 10006526:$(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/P2.log | grep -aoE '[0-9]+ (passed|failed)' | tr '\n' ' ')" >> $S
