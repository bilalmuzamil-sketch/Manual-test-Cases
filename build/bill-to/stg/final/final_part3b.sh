#!/bin/bash
# final_part3b.sh — 19 Dec 2026: Bill To FINAL PASS Part 3, second automatic group, after the design soft-mode run (final3-DS done):
# RS restore used-up release-day states (stg/relday/restore.spec.ts) · RD2 release-day 296847 + 396671 again · R4 10000650 as written ·
# N the five 18 Dec quick-click tests · P portal refund/card-reader tests (then their emails are read by hand) · E1 invoice-mail seed (invites are read by hand).
S=/tmp/claude-0/final.status; O=/tmp/claude-0/final/p3; mkdir -p $O
until grep -q 'final3-DS done' $S; do sleep 30; done
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
base() { export BT_APP=https://app.staging.shopview.com BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md; source /tmp/claude-0/portal-stg-run.env
  export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) BT_PUBLIC_API_KEY=${BT_PUBLIC_API_KEY:-$(cat /tmp/svapi/staging-key 2>/dev/null)}; }
step() { local name=$1 ws=$2; shift 2; base; echo "final3-$name START $(date -u +%H:%M)" >> $S
  BT_WORKPLACE="$ws" PLAYWRIGHT_JSON_OUTPUT_FILE=$O/$name.json timeout 5400 npx playwright test "$@" --workers=1 --output=/tmp/claude-0/out/final3-$name --reporter=line,json > $O/$name.log 2>&1
  echo "final3-$name done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $O/$name.log | grep -aoE '[0-9]+ (passed|failed|flaky|skipped)' | tr '\n' ' ')" >> $S; }
TZ=America/Edmonton RD_OUT=/tmp/claude-0/final-relday-pics/ step RS "Staging Heavy Duty" --config ../stg/relday/relday.config.ts restore.spec.ts
TZ=America/Edmonton RD_OUT=/tmp/claude-0/final-relday-pics2/ step RD2 "Staging Heavy Duty" --config ../stg/relday/relday.config.ts relday.spec.ts --grep "@i296847|@i396671"
step R4 "Staging Lethbridge" tests/02-bill-invoices-to-in-customer-windows.spec.ts --grep @c10000650
step N "Staging Lethbridge" tests/25-quick-clicks-after-bill-to-change.spec.ts --retries=0
BT_NEW1216=1 BT_EV1216=/tmp/claude-0/final-ev-portal BT_MAILBASE="$(cat /tmp/claude-0/mailbase)" step P "Staging Lethbridge" tests/15-customer-portal.spec.ts --grep "@c10006520|@c10006526|@c10006527|@c10006528"
step E1 "Staging Lethbridge" tests/zz-stg-invmail.spec.ts --grep "@invmailseed"
echo "final3-auto2 ALL-DONE $(date -u +%H:%M)" >> $S
