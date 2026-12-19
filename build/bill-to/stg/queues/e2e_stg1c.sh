#!/bin/bash
# Bill To on STAGING — full Playwright pass, one section at a time (16 Dec 2026)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }

until grep -q "STG1b-DONE" /tmp/claude-0/stg.status; do sleep 60; done
echo "STG1c-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
for f in 17-accountinghub 18-ibs-and-invoice-export 16-quickbooks 15-customer-portal 19-public-api 24-design; do
  rm -rf /tmp/claude-0/out/stg-$f; run stg-$f tests/$f.spec.ts --output=/tmp/claude-0/out/stg-$f
done
echo "STG1-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
