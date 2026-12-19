#!/bin/bash
# Final pass Part 2: release-day checks (batch F of stg/final/PART3-PLAN.md) at the next break between sections, then resume the queue.
S=/tmp/claude-0/final.status; n0=$(grep -c '^final-.* done ' $S)
until [ "$(grep -c '^final-.* done ' $S)" -gt "$n0" ]; do sleep 20; done
pkill -f 'stg/final/final_queue.sh'; sleep 2; pkill -f 'playwright test tests/'; sleep 5
while pgrep -f "playwright test" >/dev/null; do sleep 15; done
echo "final-rd START $(date -u +%H:%M) (queue paused for the release-day checks)" >> $S
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export TZ=America/Edmonton BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Heavy Duty" BT_DPR=2 BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) RD_OUT=/tmp/claude-0/final-relday-pics/ BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
timeout 7200 npx playwright test --config ../stg/relday/relday.config.ts --grep "@i296731|@i296748|@i296758|@i296819|@i296828|@i296829|@i296845|@i296847|@i296848|@i296849|@i296850|@i296851|@i396671|@i296864|@i296813" > /tmp/claude-0/final/relday.log 2>&1
r1=$?
timeout 3600 npx playwright test --config ../stg/relday/relday.config.ts --grep "@i296819b|@i296851b" > /tmp/claude-0/final/relday-b.log 2>&1
echo "final-rd done $(date -u +%H:%M) (runs exit $r1/$?; verdicts judged by hand against the before-values)" >> $S
cd /home/user/Manual-test-Cases && setsid nohup bash build/bill-to/stg/final/final_queue.sh > /tmp/claude-0/final-queue.log 2>&1 < /dev/null &
