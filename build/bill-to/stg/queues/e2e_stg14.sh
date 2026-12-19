#!/bin/bash
# Bill To on STAGING — queue 14: SV-14207 (reader set-up, then the ticket check) — start only after the QuickBooks worker is done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
echo "STG14-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
source /tmp/claude-0/portal-stg-run.env; export BT_SV14207=1
run stg14-sv14207-pos tests/15-customer-portal.spec.ts --grep @sv14207pos --output=/tmp/claude-0/out/stg14-sv14207-pos
run stg14-sv14207 tests/15-customer-portal.spec.ts --grep "@sv14207$" --output=/tmp/claude-0/out/stg14-sv14207
run stg14-15-c10006520 tests/15-customer-portal.spec.ts --grep @c10006520 --output=/tmp/claude-0/out/stg14-15-c10006520
echo "STG14-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
