#!/bin/bash
# Bill To on STAGING — queue 28: Remit To tests at Lethbridge ("To this address"): make the Coast locations, then 10000935 (batch) and 10005339 (legacy)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG28-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 3000 npx playwright test tests/zz-stg-remit.spec.ts --grep "@remitlocs|@r10000935|@r10005339" --workers=1 --output=/tmp/claude-0/out/stg28 --reporter=line > /tmp/claude-0/q-stg28.log 2>&1
echo "STG28-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
