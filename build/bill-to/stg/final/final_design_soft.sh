#!/bin/bash
# final_design_soft.sh — 19 Dec 2026: the design tests that failed the strict final-pass run, again in SOFT mode (BT_SOFT=1: every check recorded,
# every step pictured), as the first pass did (stg/queues/e2e_stg35.sh); judged by hand. Starts after the automatic Part 3 batches.
S=/tmp/claude-0/final.status; until grep -q 'final3-auto ALL-DONE' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "final3-DS START $(date -u +%H:%M)" >> $S
timeout 9000 npx playwright test tests/24-design.spec.ts --grep "$(cat /tmp/claude-0/final/design-soft-ids.txt)" --workers=1 --retries=0 --output=/tmp/claude-0/out/final-design-soft --reporter=line > /tmp/claude-0/final/design-soft.log 2>&1
echo "final3-DS done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/final/design-soft.log | grep -aoE '[0-9]+ (passed|failed|did not run)' | tr '\n' ' ')" >> $S
