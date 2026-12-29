#!/bin/bash
# qb.sh — beside a.sh: as soon as the US and then the Canada records are made, each is read in QuickBooks and pictured (invoices, cheques, credit memos). State "QB30 DONE"
S=/home/user/Manual-test-Cases/build/ship-to/stg; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; X=/home/user/Manual-test-Cases/build/ship-to/e2e; L=/tmp/claude-0/shipto; W() { until grep -q "$1" /tmp/claude-0/shipto.status; do sleep 5; done; }
more() { python3 $S/round-r30/qbcr.py $1 > $L/qbcr-$1.txt; cd $Q; while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-250; n=$(echo "$r" | awk -F'|' '{gsub(" ","",$3); print $1"-"$3}'); TALL=${2:-1090} timeout 110 node full.mjs "$n" < /dev/null 2>&1 | tail -1 | cut -c1-150; done < $L/qbcr-$1.txt; }
# reading needs QuickBooks signed in: wait for a fresh sign-in, the records stay in QuickBooks and nothing else waits for this
QW() { until bash $Q/alive.sh | grep -q =alive; do grep -q "QB30 WAITS" /tmp/claude-0/shipto.status || echo "QB30 WAITS for a QuickBooks sign-in $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status; sleep 120; done; }
W "US30 DONE"; (cd $X; CASES="10007839 10007906" ST_WORKPLACE="Las Goku" ./run.sh staging cred30us tests/122-credits-of.spec.ts)
QW; cd $S; ./qb_read_all.sh "Las Goku" > $L/qbr-us.log 2>&1; more us 1560 > $L/qbcr-us.log 2>&1; cd $S; TALL=1560 round-r30/qb_full.sh "Las Goku" > $L/qbf-us.log 2>&1
W "CA30 DONE"; (cd $X; CASES="10007838 10007905" ST_WORKPLACE="Heavy Duty" ./run.sh staging cred30ca tests/122-credits-of.spec.ts); QW; (cd $Q && timeout 120 node company.mjs "STAGING Canada") > $L/qbf-ca.log 2>&1
cd $S; ./qb_read_all.sh "Heavy Duty" > $L/qbr-ca.log 2>&1; more ca > $L/qbcr-ca.log 2>&1; cd $S; round-r30/qb_full.sh "Heavy Duty" >> $L/qbf-ca.log 2>&1
cd $Q; cp -r /tmp/claude-0/qbo/after /tmp/claude-0/qbo/after-before-r30 2>/dev/null; bash $S/round-r30/rel_read.sh ca > $L/rel-ca.log 2>&1; timeout 500 node before.mjs check "STAGING Canada" > $L/before-ca.txt 2>&1; bash $S/round-r30/rel_read.sh us > $L/rel-us.log 2>&1; timeout 500 node before.mjs check "QA 2 US" > $L/before-us.txt 2>&1; timeout 200 node lists.mjs QB3-customer QB5-customer >> $L/before-us.txt 2>&1
echo "QB30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
