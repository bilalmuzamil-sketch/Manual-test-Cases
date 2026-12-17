#!/bin/bash
# Bill To on STAGING — queue 37 (17 Dec): the four print-layout design tests (@dremit in zz-stg-remit.spec.ts) at Staging Lethbridge - 4310. Waits for queue 36.
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg36 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg37 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG37-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/zz-stg-remit.spec.ts --grep "@dremit" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg37 --reporter=line > /tmp/claude-0/q-stg37.log 2>&1
echo "stg37 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg37.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
