#!/bin/bash
# Bill To on STAGING — queue 34 (restarted 11:37 after the session restart killed it at test 13; Staging build changed to v26.50.3-d69db05): the 40 design tests (pictures for judging)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
echo "STG34-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
timeout 5400 npx playwright test tests/24-design.spec.ts --grep "@c10005355|@c10005356|@c10005358|@c10005359|@c10005360|@c10005363|@c10005365|@c10005366|@c10005367|@c10005369|@c10005370|@c10005371|@c10005374|@c10005377|@c10005378|@c10005379|@c10005380|@c10005382|@c10005386|@c10005390|@c10005391|@c10005397|@c10005399|@c10005403|@c10005405|@c10005406|@c10005408|@c10005412|@c10005413|@c10005414|@c10005415|@c10005419|@c10005425|@c10005427|@c10005429|@c10005430|@c10005482|@c10005483|@c10005523|@c10005525" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg34 --reporter=line > /tmp/claude-0/q-stg34.log 2>&1
echo "stg34-design-1217 done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed)' /tmp/claude-0/q-stg34.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
