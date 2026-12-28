#!/bin/bash
# the four tests that compare QuickBooks' Sales Tax Liability Report before and after ONE invoice (US company): report, invoice, report, one after the other; settings of Las Goku set first and put back at the end
cd /home/user/Manual-test-Cases/build/ship-to/e2e; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo; O=/tmp/claude-0/qbo/out; export ST_LITERAL=1 ST_WORKPLACE="Las Goku" WHY_NOW="repeat on the newest Staging version before the release"
rep() { (cd $Q; timeout 110 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); }
MODE=set ./run.sh staging q28map3 tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q28tax3 tests/102-location-tax.spec.ts
rep sg28-0; prev=0
for c in 10005767 10005768 10007902 10007835; do
  SITE=staging LANES=1 ./lanes_new_tester.sh "qr$c" "$c"
  for k in 1 2 3 4 5; do rep sg28-$c; cmp -s $O/rep-sg28-$c.json $O/rep-sg28-$prev.json || break; sleep 15; done; prev=$c
done
MODE=empty ./run.sh staging q28map4 tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q28tax4 tests/102-location-tax.spec.ts
echo "QBREP28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
