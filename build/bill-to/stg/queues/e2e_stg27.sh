#!/bin/bash
# Bill To on STAGING — queue 27: create the invoices for the two invoice-email tests (run 62 items 296803 / 587673)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG27-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 1200 npx playwright test tests/zz-stg-invmail.spec.ts --grep "@invmailinv" --output=/tmp/claude-0/out/stg27 --reporter=line > /tmp/claude-0/q-stg27.log 2>&1
echo "STG27-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
