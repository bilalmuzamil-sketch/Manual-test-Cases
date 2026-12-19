#!/bin/bash
# Bill To on STAGING — queue 2: sections 01-05 again (pictures at every step + Staging fixes), after the release-day worker is done signing in
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge"
export BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
run() { local name=$1; shift; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt); timeout 5400 npx playwright test "$@" --reporter=line > /tmp/claude-0/q-$name.log 2>&1; sed 's/\x1b\[[0-9;]*[A-Za-z]//g' /tmp/claude-0/q-$name.log | grep -E "^\s+[0-9]+ (passed|failed|flaky|skipped|did not run)|^\s+[0-9]+\) |Error:|^\s+>|Expected|Received" | cut -c1-260 > /tmp/claude-0/q-$name.sum; echo "$name done $(date -u +%H:%M) $(grep -E '^\s+[0-9]+ (passed|failed)' /tmp/claude-0/q-$name.sum | tr -s ' ' | tr '\n' ' ')" >> /tmp/claude-0/stg.status; }
until grep -q "RELDAY-DONE" /tmp/claude-0/stg.status && grep -q "INV-DONE" /tmp/claude-0/stg.status; do sleep 60; done
echo "STG2-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
run stg2-relday-309188v5 --config ../stg/relday/relday.config.ts --grep @i309188v5
for f in 01-saved-default-bill-to 02-bill-invoices-to-in-customer-windows 03-bill-to-on-job-customer-card 04-authorizer-list 05-locked-bill-to; do
  rm -rf /tmp/claude-0/out/stg2-$f; run stg2-$f tests/$f.spec.ts --output=/tmp/claude-0/out/stg2-$f
done
[ -f /tmp/claude-0/e2e_stg2_extra.sh ] && source /tmp/claude-0/e2e_stg2_extra.sh
echo "STG2-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
