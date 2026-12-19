#!/bin/bash
# final_n.sh — 19 Dec 2026: the five 18 Dec quick-click tests (files 25 and 25b), after the design re-runs (final3-DR done). 25 at Staging Lethbridge;
# 25b (10006545, discount warning) uses its own top-level workplace (BT_DISCOUNT_WORKPLACE, default "US Location", which has a QuickBooks discount item).
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; until grep -q 'final3-DR done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_WORKPLACE="Staging Lethbridge"
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-N2 START $(date -u +%H:%M)" >> $S
PLAYWRIGHT_JSON_OUTPUT_FILE=$O/N2.json timeout 5400 npx playwright test tests/25-quick-clicks-after-bill-to-change.spec.ts tests/25b-quick-clicks-discount-warning.spec.ts --workers=1 --retries=0 --output=/tmp/claude-0/out/final3-N2 --reporter=line,json > $O/N2.log 2>&1
echo "final3-N2 done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/N2.log | grep -aoE '[0-9]+ (passed|failed|flaky|skipped)' | tr '\n' ' ')" >> $S
