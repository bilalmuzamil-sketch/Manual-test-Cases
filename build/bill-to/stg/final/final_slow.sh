#!/bin/bash
# final_slow.sh — 20 Dec 2026: 10006545 again with BT_SLOW_RACE=1 (slow connection simulated in the test browser, COMPARISON ONLY), after the
# invoice-email phases (final3-E1inv done). At normal speed step 4 could not be done (the Bill To picker is shut while the warning opens).
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-E1inv done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_WORKPLACE="Staging Lethbridge"
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-SLOW START $(date -u +%H:%M)" >> $S
BT_SLOW_RACE=1 PLAYWRIGHT_JSON_OUTPUT_FILE=$O/SLOW.json timeout 1800 npx playwright test tests/25b-quick-clicks-discount-warning.spec.ts --workers=1 --retries=0 --output=/tmp/claude-0/out/final3-SLOW --reporter=line,json > $O/SLOW.log 2>&1
echo "final3-SLOW done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/SLOW.log | grep -aoE '[0-9]+ (passed|failed|skipped)' | tr '\n' ' ')" >> $S
