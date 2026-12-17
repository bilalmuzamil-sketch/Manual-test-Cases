#!/bin/bash
# Bill To on STAGING — queue 36 (17 Dec): re-run, in soft mode, the design tests whose first Staging run stopped on my own test script's traps
# (New Line window that Staging opens by itself on a phone; slow-filling contact/customer lists). Waits for queue 35 to finish (one Staging browser job at a time).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg35-chunk4 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg36 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
G=${STG36_GREP:-"@c10005374|@c10005377|@c10005378|@c10005386"}
echo "STG36-START $(date -u +%H:%M) $G" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg36 --reporter=line > /tmp/claude-0/q-stg36.log 2>&1
echo "stg36 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg36.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
