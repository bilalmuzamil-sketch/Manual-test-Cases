#!/bin/bash
# final_p4.sh — 20 Dec 2026: 10006526 again after final_p3 (Stripe ignored the Pay click at step 8); the test now presses Pay up to three more times.
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-P3 done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_WORKPLACE="Staging Lethbridge" BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-P4 START $(date -u +%H:%M)" >> $S
BT_NEW1216=1 BT_EV1216=/tmp/claude-0/final-ev-portal3 BT_MAILBASE="$(cat /tmp/claude-0/mailbase)" PLAYWRIGHT_JSON_OUTPUT_FILE=$O/P4.json timeout 2400 npx playwright test tests/15-customer-portal.spec.ts --grep "@c10006526" --workers=1 --retries=0 --output=/tmp/claude-0/out/final3-P4 --reporter=line,json > $O/P4.log 2>&1
echo "final3-P4 done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/P4.log | grep -aoE '[0-9]+ (passed|failed)' | tr '\n' ' ')" >> $S
