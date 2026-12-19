#!/bin/bash
# Bill To on STAGING — queue 9: reruns after the 19:2x script fixes (tier filter, attachments box id, Charge Account method, Profile button, portal pictures + card fee)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
echo "STG9-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
run stg9-07-c10006523 tests/07-invoicing-to-the-bill-to.spec.ts --grep @c10006523 --output=/tmp/claude-0/out/stg9-07-c10006523
run stg9-09 tests/09-invoice-email.spec.ts --grep "@c10000768|@c10005177" --output=/tmp/claude-0/out/stg9-09
BT_WORKPLACE="Staging Heavy Duty" run stg9-08-c10005175 tests/08-documents-address-row.spec.ts --grep @c10005175 --output=/tmp/claude-0/out/stg9-08-c10005175
run stg9-14 tests/14-asset-work-orders-tab.spec.ts --grep @c10000813 --output=/tmp/claude-0/out/stg9-14
source /tmp/claude-0/portal-stg-run.env; run stg9-15 tests/15-customer-portal.spec.ts --grep "@c10000839|@c10005956|@c10000832|@c10000833|@c10005188|@c10000837" --output=/tmp/claude-0/out/stg9-15
echo "STG9-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
