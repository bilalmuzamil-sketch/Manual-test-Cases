#!/bin/bash
# Final pass, QuickBooks batch (Part 3 step Q): runs as soon as section 03 is done, while the QuickBooks sign-in (about 5 h) is fresh.
# Pauses the automated queue (one Staging sign-in, one job at a time), seeds fresh BT-F19 records, runs the 10 QuickBooks tests, then resumes the queue.
S=/tmp/claude-0/final.status; L=/tmp/claude-0/final/qb; mkdir -p $L
until grep -q 'final-03-bill-to-on-job-customer-card done' $S; do sleep 30; done
pkill -f 'stg/final/final_queue.sh'; sleep 2; pkill -f 'playwright test tests/04-' ; sleep 5
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
echo "final3-Q START $(date -u +%H:%M) (automated queue paused for the QuickBooks tests)" >> $S
cd /home/user/Manual-test-Cases/build/bill-to/stg/qb
for ph in 1 2 3; do PHASE=$ph QBWHICH=final-1219 timeout 3600 node seed_final.mjs > $L/seed$ph.log 2>&1; echo "final3-Q seed phase $ph exit $? $(date -u +%H:%M)" >> $S; done
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Heavy Duty" BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) BT_DPR=2 BT_VW=1440 BT_VH=900 QBWHICH=final-1219
ONLY=296806,296807,296808,296809,296811,296812,296814,296815,296816,296817 timeout 10800 npx tsx ../stg/qb/s16final.mts > $L/s16.log 2>&1
echo "final3-Q done $(date -u +%H:%M) (runner exit $?; verdicts judged by hand)" >> $S
cd /home/user/Manual-test-Cases && setsid nohup bash build/bill-to/stg/final/final_queue.sh > /tmp/claude-0/final-queue.log 2>&1 < /dev/null &
