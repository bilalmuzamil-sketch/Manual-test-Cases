#!/bin/bash
# Bill To on STAGING — queue 26: register the three contacts for the two invoice-email tests (run 62 items 296803 / 587673)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env
export BT_INVITES="$(cat /tmp/claude-0/invites-1217.json)"; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG26-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 1200 npx playwright test tests/zz-stg-invmail.spec.ts --grep "@invmailreg" --output=/tmp/claude-0/out/stg26 --reporter=line > /tmp/claude-0/q-stg26.log 2>&1
echo "STG26-DONE $(date -u +%H:%M) rc=$?" >> /tmp/claude-0/stg.status
