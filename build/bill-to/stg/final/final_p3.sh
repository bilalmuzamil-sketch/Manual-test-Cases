#!/bin/bash
# final_p3.sh — 20 Dec 2026: 10006526 once more after the slow-connection comparison (final3-SLOW done): the 00:02 run passed, but its step 11
# picture was taken before the portal's "billed to another customer" message appeared; the test now waits for the message, then takes the picture.
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-SLOW done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_WORKPLACE="Staging Lethbridge" BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-P3 START $(date -u +%H:%M)" >> $S
BT_NEW1216=1 BT_EV1216=/tmp/claude-0/final-ev-portal2 BT_MAILBASE="$(cat /tmp/claude-0/mailbase)" PLAYWRIGHT_JSON_OUTPUT_FILE=$O/P3.json timeout 2400 npx playwright test tests/15-customer-portal.spec.ts --grep "@c10006526" --workers=1 --retries=0 --output=/tmp/claude-0/out/final3-P3 --reporter=line,json > $O/P3.log 2>&1
echo "final3-P3 done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/P3.log | grep -aoE '[0-9]+ (passed|failed)' | tr '\n' ' ')" >> $S
