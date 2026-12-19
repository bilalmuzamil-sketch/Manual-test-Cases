#!/bin/bash
# Final pass: QuickBooks follow-up pictures (296812p, 296814v, 296816q, 296817p) at the next break between sections, then resume the queue.
S=/tmp/claude-0/final.status; L=/tmp/claude-0/final/qb; n0=$(grep -c '^final-.* done ' $S)
until [ "$(grep -c '^final-.* done ' $S)" -gt "$n0" ]; do sleep 20; done
pkill -f 'stg/final/final_queue.sh'; sleep 2; pkill -f 'playwright test tests/'; sleep 5
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
echo "final3-Qf START $(date -u +%H:%M) (queue paused for the QuickBooks follow-up pictures)" >> $S
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Heavy Duty" BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) BT_DPR=2 BT_VW=1440 BT_VH=900 QBWHICH=final-1219
ONLY=296812p,296814v,296816q,296817p timeout 3600 npx tsx ../stg/qb/s16final.mts > $L/s16-followup.log 2>&1
echo "final3-Qf done $(date -u +%H:%M) (runner exit $?)" >> $S
cd /home/user/Manual-test-Cases && setsid nohup bash build/bill-to/stg/final/final_queue.sh > /tmp/claude-0/final-queue.log 2>&1 < /dev/null &
