#!/bin/bash
# all_runs.sh <first> … — runs the counting proof passes one after the other (h* without a screen, s* on screen) and clears the taxes the pass left behind in between; a failure does not stop it (STOP=1 does). Status: /tmp/claude-0/shipto.status
cd "$(dirname "$0")"; E=../e2e
for n in "$@"; do case $n in s*) m=headed;; *) m=-;; esac; ./prove.sh $n $m; (cd $E; SIX=1 ST_WORKPLACE="Heavy Duty" ST_LIMIT=900 ./run.sh staging free-$n tests/152-free-taxes.spec.ts); tail -30 /tmp/claude-0/proof-st/$n/log | grep -aq "^SHIP TO SUITE: [0-9]* passed, 0 failed" || [ -z "$STOP" ] || { echo "ALLRUNS stopped after $n $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status; exit 1; }; done; echo "ALLRUNS done $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
