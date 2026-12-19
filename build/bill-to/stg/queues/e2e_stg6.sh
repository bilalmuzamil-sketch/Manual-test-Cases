#!/bin/bash
# Bill To on STAGING — queue 6: restart after the 17:14 sign-in expiry (needs a new staging-sso.txt)
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
echo "STG6-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
TZ=America/Edmonton BT_DPR=2 BT_WORKPLACE="Staging Heavy Duty" run stg6-relday-309188v5r --config ../stg/relday/relday.config.ts --grep @i309188v5r
source /tmp/claude-0/portal-stg.env; run stg6-portal-seed tests/zz-portal-seed-staging.spec.ts --output=/tmp/claude-0/out/stg6-portal-seed
run stg6-05-nosfd tests/05-locked-bill-to.spec.ts --grep "@c10000709|@c10005315" --output=/tmp/claude-0/out/stg6-05-nosfd
run stg6-02-c10000650 tests/02-bill-invoices-to-in-customer-windows.spec.ts --grep @c10000650 --output=/tmp/claude-0/out/stg6-02-c10000650
run stg6-07-c10006523 tests/07-invoicing-to-the-bill-to.spec.ts --grep @c10006523 --output=/tmp/claude-0/out/stg6-07-c10006523
run stg6-09 tests/09-invoice-email.spec.ts --grep "@c10000768|@c10005177" --output=/tmp/claude-0/out/stg6-09
BT_WORKPLACE="Staging Heavy Duty" run stg6-08 tests/08-documents-address-row.spec.ts --grep "@c10000755|@c10005175" --output=/tmp/claude-0/out/stg6-08
run stg6-14 tests/14-asset-work-orders-tab.spec.ts --grep @c10000813 --output=/tmp/claude-0/out/stg6-14
echo "STG6-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
