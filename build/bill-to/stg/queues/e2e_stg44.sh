#!/bin/bash
# Bill To on STAGING — queue 44 (17 Dec): 10005377 with a contact on the branch customer @paycols (payment window for a self-paying customer)
# Waits for queue 43 (one Staging browser job at a time).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg43 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg44b done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
G=${STG44_GREP:-"@c10005377"}
echo "STG44B-START $(date -u +%H:%M) $G" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg44b --reporter=line > /tmp/claude-0/q-stg44b.log 2>&1
echo "stg44b done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg44b.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
