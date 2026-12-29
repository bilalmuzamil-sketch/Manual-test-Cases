#!/bin/bash
# redo_qb.sh — 29 Dec 2026: the QuickBooks readings that failed while the computer was full (r30): (1) US release-day documents again, (2) the three US tax-report tests one after the other with a report before and after each, (3) Canada: credits of 10007838/10007905 and the release-day documents again. One QuickBooks browser, so everything one after another. State lines "REDO US DONE", "REDO CA DONE"
S=/home/user/Manual-test-Cases/build/ship-to/stg; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; X=$S/../e2e; L=/tmp/claude-0/shipto; O=/tmp/claude-0/qbo/out; ST=/tmp/claude-0/shipto.status
export ST_LITERAL=1 SITE=staging WHY_NOW="the whole Ship To run again before the release"
rep() { for k in 1 2 3; do (cd $Q; timeout 240 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); [ -s $O/rep-$1.json ] && [ $O/rep-$1.json -nt $L/redo.start ] && break; done; }
touch $L/redo.start; cd $S
round-r30/rel_read.sh us > $L/rel-us2.log 2>&1
cd $X; export ST_WORKPLACE="Las Goku"; MODE=set ./run.sh staging q30map2 tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q30tax2 tests/102-location-tax.spec.ts
(cd $Q && timeout 120 node company.mjs "QA 2 US"); rep sg30-0; prev=0
for c in 10005767 10005768 10007902 10007835; do
  [ $c = 10007902 ] && export ST_USRATE="California Dept rate" || unset ST_USRATE
  [ $c = 10007835 ] && { rep sg30-7835prev; prev=7835prev; }
  LANES=1 ./lanes_new_tester.sh "qs30$c" "$c"; for k in 1 2 3 4 5 6; do rm -f $O/rep-sg30-$c.json; rep sg30-$c; cmp -s $O/rep-sg30-$c.json $O/rep-sg30-$prev.json || break; sleep 15; done; prev=$c
done; unset ST_USRATE
MODE=empty ./run.sh staging q30mapback2 tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q30taxback2 tests/102-location-tax.spec.ts
cd $S; ./qb_read_all.sh "Las Goku" > $L/qbr-us2.log 2>&1; TALL=1560 round-r30/qb_full.sh "Las Goku" > $L/qbf-us2.log 2>&1
echo "REDO US DONE $(date -u +%H:%M)" >> $ST
cd $X; CASES="10007838 10007905" ST_WORKPLACE="Heavy Duty" ./run.sh staging cred30ca2 tests/122-credits-of.spec.ts
(cd $Q && timeout 120 node company.mjs "STAGING Canada"); python3 $S/round-r30/qbcr.py ca > $L/qbcr-ca2.txt; cd $Q
while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-250; n=$(echo "$r" | awk -F'|' '{gsub(" ","",$3); print $1"-"$3}'); TALL=1090 timeout 110 node full.mjs "$n" < /dev/null 2>&1 | tail -1 | cut -c1-150; done < $L/qbcr-ca2.txt
cd $S; round-r30/rel_read.sh ca > $L/rel-ca2.log 2>&1
echo "REDO CA DONE $(date -u +%H:%M)" >> $ST
