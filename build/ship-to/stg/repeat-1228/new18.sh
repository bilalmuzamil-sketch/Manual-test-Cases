#!/bin/bash
# the tests added late to run 70 (Stefan's check list and four others), US lane and Canada lane, then the US settings go back
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_NEW18=1 ST_LITERAL=1 WHY_NOW="repeat on the newest Staging version before the release"
(SITE=staging LANES=1 ST_WORKPLACE="Heavy Duty" ./lanes_new_tester.sh n28ca "10008129 10008131 10008132 10008133 10008134 10008135 10008136 10008137 10008138 10008139 10008140 10008141 10008142 10008143 10008144 10008145" > /tmp/claude-0/shipto/n28ca.log 2>&1) &
(SITE=staging LANES=1 ST_WORKPLACE="Las Goku" ./lanes_new_tester.sh n28us "10007839 10007906 10008127 10008128 10008130" > /tmp/claude-0/shipto/n28us.log 2>&1
 export ST_WORKPLACE="Las Goku"; MODE=empty ./run.sh staging n28mapback tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging n28taxback tests/102-location-tax.spec.ts) & wait
echo "NEW18 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
