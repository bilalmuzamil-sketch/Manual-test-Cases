#!/bin/bash
# Bill To on STAGING — queue 5: portal contacts for section 15 (after queue 4)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
until grep -q "^STG4-DONE" /tmp/claude-0/stg.status; do sleep 30; done
source /tmp/claude-0/portal-stg.env
run stg5-portal-seed tests/zz-portal-seed-staging.spec.ts --output=/tmp/claude-0/out/stg5-portal-seed
echo "STG5-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
