#!/bin/bash
# Bill To on STAGING — queue 22: the three card-reader/online refund tests (run 62 items 614204-614206 = cases 10006526/27/28), mailbox halves read by hand afterwards
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_NEW1216=1 BT_EV1216=/tmp/claude-0/ev1217 BT_MAILBASE="$(cat /tmp/claude-0/mailbase)" BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; export BT_1216_WO=S3-44445
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG24-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 3000 npx playwright test tests/15-customer-portal.spec.ts --grep "@c10006528b" --output=/tmp/claude-0/out/stg24 --reporter=line > /tmp/claude-0/q-stg24.log 2>&1
echo "STG24-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
