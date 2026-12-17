#!/bin/bash
# Bill To on STAGING — queue 45 (17 Dec): "Change" on its own line under the name (PRD v37 S1-R2, Chris Q47) — 10005369/10005370 phone, 10000626 computer.
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG45-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 900 npx playwright test tests/24-design.spec.ts tests/01-saved-default-bill-to.spec.ts --grep "@c10005369|@c10005370|@c10000626" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg45 --reporter=line > /tmp/claude-0/q-stg45.log 2>&1
echo "stg45 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg45.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
