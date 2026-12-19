#!/bin/bash
# Bill To on STAGING — queue 31: release-day Edit Customer (10005192) + imported invoice (10000887)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG31-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 3000 npx playwright test tests/zz-stg-relday2.spec.ts --grep "@r10005192|@r10000887" --workers=1 --output=/tmp/claude-0/out/stg31 --reporter=line > /tmp/claude-0/q-stg31.log 2>&1
echo "STG31-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
