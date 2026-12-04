#!/bin/bash
# d_resume.sh — 4 Dec 2026: run one Design script under the shared qa.lock, after a read-only sign-in check (d80); stops with SIGNIN-LOST if the QA site sends the browser to Google.
cd "$(dirname "$0")"; L=/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/qa.lock; S=/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad/dchain.log
f=$1; o=$2; wait_for=$3
[ -n "$wait_for" ] && until grep -q "$wait_for" $S 2>/dev/null; do sleep 20; done
grep -q "SIGNIN-LOST" $S && { echo "$o skipped (sign-in lost)" | tee -a $S; exit 3; }
flock $L bash -c "rm -rf ./d80; timeout 180 node d80_login_x.mjs > d80.log 2>&1; if grep -q accounts.google d80/out.json 2>/dev/null; then echo SIGNIN-LOST >> $S; exit 9; fi; rm -rf ./$o; timeout 3300 node $f > $o.log 2>&1; echo \"$o exit=\$?\" >> $S"
tail -1 $S
