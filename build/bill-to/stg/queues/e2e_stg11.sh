#!/bin/bash
# Bill To on STAGING — queue 11: 14 after the boot.ts location fix + 2 controls (Rule 129)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
echo "STG11-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
run stg11-14 tests/14-asset-work-orders-tab.spec.ts --grep @c10000813 --output=/tmp/claude-0/out/stg11-14
source /tmp/claude-0/portal-stg-run.env; run stg11-ctl-15-838 tests/15-customer-portal.spec.ts --grep @c10000838 --output=/tmp/claude-0/out/stg11-ctl-15-838
run stg11-ctl-01-631 tests/01-saved-default-bill-to.spec.ts --grep @c10000631 --output=/tmp/claude-0/out/stg11-ctl-01-631
echo "STG11-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
