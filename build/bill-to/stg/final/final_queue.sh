#!/bin/bash
# final_queue.sh — 19 Dec 2026: Bill To FINAL PASS (TMS Evidence Run, Rule 168) — every automated run-62 test on Staging, one spec file at a time,
# with the FULL config (playwright.config.ts: design + portal included, zz one-offs left out), the same way as the first Staging pass (stg/queues/e2e_stg1.sh).
# Status lines go to /tmp/claude-0/final.status ("final-<file> done HH:MM N passed M failed"); outputs /tmp/claude-0/out/final-<file> (step pictures for post_staging.py).
# Waits for any other Playwright job (one Staging job at a time) and for a fresh sign-in when the saved one ends within 15 min (as handover/proof.sh).
# A part whose log shows a sign-in refusal is VOID and is tried again (max 3). Run detached: setsid nohup bash final_queue.sh [files…] &
cd /home/user/Manual-test-Cases/build/bill-to/e2e
S=/tmp/claude-0/final.status; EXP=/tmp/qa-cookies/staging-sso.expires
FILES=${*:-01-saved-default-bill-to 02-bill-invoices-to-in-customer-windows 03-bill-to-on-job-customer-card 04-authorizer-list 05-locked-bill-to 06-change-customer 07-invoicing-to-the-bill-to 08-documents-address-row 08b-remit-to-this-address 09-invoice-email 10-receivables 11-reverse-and-invoice-again 12-delete-payer 13-work-order-log 14-asset-work-orders-tab 20-totals-and-balances 22-what-must-not-change 23-internal-and-no-charge 17-accountinghub 18-ibs-and-invoice-export 16-quickbooks 15-customer-portal 19-public-api 24-design}
signin_ok() {
  if [ -s $EXP ] && [ $(( $(date +%s) + 900 )) -ge $(cat $EXP) ]; then
    OLD=$(md5sum < /tmp/qa-cookies/staging-sso.txt); echo "final WAITING for a new Staging sign-in $(date -u +%H:%M) (the saved one ends $(date -u -d @$(cat $EXP) +%H:%M))" >> $S
    while [ "$(md5sum < /tmp/qa-cookies/staging-sso.txt)" = "$OLD" ] || [ $(( $(date +%s) + 900 )) -ge $(cat $EXP) ]; do sleep 60; done
    echo "final new sign-in found $(date -u +%H:%M)" >> $S
  fi
}
echo "FINAL-START $(date -u +%H:%M)" >> $S
for f in $FILES; do
  [ -f /tmp/claude-0/final/done-$f ] && continue
  for try in 1 2 3; do
    while pgrep -f "playwright test" >/dev/null; do sleep 30; done
    signin_ok
    export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
    source /tmp/claude-0/portal-stg-run.env; unset BT_ONEOFFS; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
    export BT_PUBLIC_API_KEY=${BT_PUBLIC_API_KEY:-$(cat /tmp/svapi/staging-key 2>/dev/null)}
    mkdir -p /tmp/claude-0/final; L=/tmp/claude-0/final/$f.log
    echo "final-$f START $(date -u +%H:%M)" >> $S
    PLAYWRIGHT_JSON_OUTPUT_FILE=${L%.log}.json timeout 7200 npx playwright test tests/$f.spec.ts --workers=1 --output=/tmp/claude-0/out/final-$f --reporter=line,json > $L 2>&1
    if grep -aq "Could not sign in to\|Staging needs a live session cookie" $L; then echo "final-$f VOID $(date -u +%H:%M) (sign-in refused) — trying again in 5 min" >> $S; sleep 300; continue; fi
    echo "final-$f done $(date -u +%H:%M) $(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' $L | grep -aoE '[0-9]+ (passed|failed|flaky|skipped|did not run)' | tr '\n' ' ')" >> $S
    touch /tmp/claude-0/final/done-$f; break
  done
done
echo "FINAL-DONE $(date -u +%H:%M)" >> $S
