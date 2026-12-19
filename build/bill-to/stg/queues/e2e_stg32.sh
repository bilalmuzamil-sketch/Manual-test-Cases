#!/bin/bash
# Bill To on STAGING — queue 32: old paid work order seed (10000673)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG32-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 3000 npx playwright test tests/zz-stg-old.spec.ts --grep "@oldpaidseed" --workers=1 --output=/tmp/claude-0/out/stg32 --reporter=line > /tmp/claude-0/q-stg32.log 2>&1
echo "STG32-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
