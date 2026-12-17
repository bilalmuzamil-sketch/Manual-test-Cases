#!/bin/bash
# Bill To on STAGING — queue 43 (17 Dec): 10005403 again, now with a step-1 picture @paycols (payment window for a self-paying customer)
# Waits for queue 42 (one Staging browser job at a time).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg42 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg43 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
G=${STG43_GREP:-"@c10005403"}
echo "STG43-START $(date -u +%H:%M) $G" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg43 --reporter=line > /tmp/claude-0/q-stg43.log 2>&1
echo "stg43 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg43.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
