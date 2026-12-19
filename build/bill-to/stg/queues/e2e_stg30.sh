#!/bin/bash
# Bill To on STAGING — queue 30: @r10005479 at "BT-S8-23 Coast" (custom BC Remit To, long city) — browser and work order at that location
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="BT-S8-23 Coast" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG30-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/zz-stg-remit.spec.ts --grep "@r10005479" --workers=1 --output=/tmp/claude-0/out/stg30c --reporter=line > /tmp/claude-0/q-stg30.log 2>&1
echo "STG30-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
