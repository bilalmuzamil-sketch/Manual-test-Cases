#!/bin/bash
# after the late US tests: every new record, cheque and credit memo is read in QuickBooks and pictured, US first (the browser is there), then Canada
S=/home/user/Manual-test-Cases/build/ship-to/stg; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; X=/home/user/Manual-test-Cases/build/ship-to/e2e
more() { python3 /tmp/claude-0/shipto/qbcr28.py $1 > /tmp/claude-0/shipto/qbcr-$1.txt; cd $Q; while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-250; n=$(echo "$r" | awk -F'|' '{gsub(" ","",$3); print $1"-"$3}'); TALL=${2:-1090} timeout 110 node full.mjs "$n" < /dev/null 2>&1 | tail -1 | cut -c1-150; done < /tmp/claude-0/shipto/qbcr-$1.txt; }
until grep -q "LANES n28us DONE" /tmp/claude-0/shipto.status; do sleep 5; done
(cd $X; CASES="10007839 10007906" ST_WORKPLACE="Las Goku" ./run.sh staging cred28us tests/122-credits-of.spec.ts)
cd $S; ./qb_read_all.sh "Las Goku" > /tmp/claude-0/shipto/qbr-us2.log 2>&1
more us 1560 > /tmp/claude-0/shipto/qbcr-us.log 2>&1
cd $S; TALL=1560 repeat-1228/qb_full_28.sh "Las Goku" > /tmp/claude-0/shipto/qbf-us.log 2>&1
until grep -q "LANES n28ca DONE" /tmp/claude-0/shipto.status; do sleep 5; done
(cd $Q && timeout 120 node company.mjs "STAGING Canada") > /tmp/claude-0/shipto/qbf-ca.log 2>&1
cd $S; ./qb_read_all.sh "Heavy Duty" > /tmp/claude-0/shipto/qbr-ca2.log 2>&1
more ca > /tmp/claude-0/shipto/qbcr-ca.log 2>&1
cd $S; repeat-1228/qb_full_28.sh "Heavy Duty" >> /tmp/claude-0/shipto/qbf-ca.log 2>&1
echo "QBFULL28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
