#!/bin/bash
# Bill To on STAGING — queue 41 (17 Dec): second re-run of 10005374 (authorizer contacts), 10005377 (searchable customer), 10005378 (New Line close icon) @paycols (payment window for a self-paying customer)
# Waits for queue 40 (one Staging browser job at a time).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
until grep -q "stg40 done" /tmp/claude-0/stg.status; do sleep 30; done
grep -q "stg41 done" /tmp/claude-0/stg.status && exit 0
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
G=${STG41_GREP:-"@c10005374|@c10005377|@c10005378"}
echo "STG41-START $(date -u +%H:%M) $G" >> /tmp/claude-0/stg.status
timeout 1800 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg41 --reporter=line > /tmp/claude-0/q-stg41.log 2>&1
echo "stg41 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg41.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
