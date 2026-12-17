#!/bin/bash
# Bill To on STAGING — queue 40 (17 Dec): re-run batch-4 design tests after instrument fixes (search button, scroll, New Line, PDF spaces) @paycols (payment window for a self-paying customer)
# Waits for queue 39 (one Staging browser job at a time).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg39 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg40 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
G=${STG40_GREP:-"@c10005415|@c10005425|@c10005482|@c10005430|@c10005525"}
echo "STG40-START $(date -u +%H:%M) $G" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg40 --reporter=line > /tmp/claude-0/q-stg40.log 2>&1
echo "stg40 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg40.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
