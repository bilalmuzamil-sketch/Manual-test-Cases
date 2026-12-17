#!/bin/bash
# Bill To on STAGING — queue 38 (17 Dec): "Change" beside the name, short vs long payer name (@chg in zz-stg-change.spec.ts). Waits for queue 37.
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg37 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg38 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG38-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/zz-stg-change.spec.ts --grep "@chg" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg38 --reporter=line > /tmp/claude-0/q-stg38.log 2>&1
echo "stg38 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg38.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
