#!/bin/bash
# the QuickBooks tests again on the newest Staging version: Canada lane and US lane side by side, then every record is read in QuickBooks
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 WHY_NOW="repeat on the newest Staging version before the release"
(SITE=staging LANES=1 ST_WORKPLACE="Heavy Duty" ./lanes_new_tester.sh q28ca "10005761 10005762 10005763 10005764 10005765 10005766 10005770") > /tmp/claude-0/shipto/q28ca.log 2>&1 &
( export ST_WORKPLACE="Las Goku"; MODE=set ./run.sh staging q28map tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q28tax tests/102-location-tax.spec.ts
  SITE=staging LANES=1 ./lanes_new_tester.sh q28us "10005767 10005768 10007831 10007832 10007833 10007834 10007835 10007836 10007837 10007902" ) > /tmp/claude-0/shipto/q28us.log 2>&1 &
wait; echo "QB28 MAKE DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
