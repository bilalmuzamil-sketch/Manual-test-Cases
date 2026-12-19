#!/bin/bash
# Bill To on STAGING — queue 33: old-invoice phone (10000959) + maintenance work order (10005314)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG33-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 3000 npx playwright test tests/zz-stg-old.spec.ts --grep "@r10000959|@r10005314" --workers=1 --output=/tmp/claude-0/out/stg33 --reporter=line > /tmp/claude-0/q-stg33.log 2>&1
echo "STG33-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
