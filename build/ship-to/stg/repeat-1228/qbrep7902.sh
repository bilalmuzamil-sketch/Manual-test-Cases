#!/bin/bash
# 10007902 again with its own tax matched to "California Dept rate" (ST_USRATE, rules13.ts; the rate named only "California" is filed under Alabama's agency); settings put back at the end
cd /home/user/Manual-test-Cases/build/ship-to/e2e; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; O=/tmp/claude-0/qbo/out; export ST_LITERAL=1 ST_WORKPLACE="Las Goku" WHY_NOW="repeat on the newest Staging version before the release"
rep() { (cd $Q; timeout 110 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); }
MODE=set ./run.sh staging q28map5 tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q28tax5 tests/102-location-tax.spec.ts
rep sg28-b; SITE=staging LANES=1 ST_USRATE="California Dept rate" ./lanes_new_tester.sh qrc7902 "10007902"
for k in 1 2 3 4 5; do rep sg28-7902c; cmp -s $O/rep-sg28-7902c.json $O/rep-sg28-b.json || break; sleep 15; done
MODE=empty ./run.sh staging q28map6 tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q28tax6 tests/102-location-tax.spec.ts
echo "QBREP7902C DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
