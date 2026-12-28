#!/bin/bash
# after chain28: fresh credits on the earlier-day invoices (10005760, 10005915) and the no-tax location (10005906)
while pgrep -f "chain28.sh" >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 WHY_NOW="repeat on the newest Staging version before the release"
cu() { python3 -c "import json;print(json.load(open('../run70/overnight-staging.json'))['$1']['$2'])"; }
export ST_WORKPLACE="Heavy Duty"
KEY=ST-S12-11 FLOW=refund TAG=r28a ./run.sh staging r28gwA tests/41-goodwill-credit.spec.ts
export ST_WORKPLACE="Heavy Duty"; export CO=$(cu ST-S12-13 customerId) NUM=$(cu ST-S12-13 number)
FLOW=apply CDAY=2026-12-26 AMT=20.00 TAG=r28b ./run.sh staging r28gwB tests/41-goodwill-credit.spec.ts
FLOW=reverse TAG=r28c ./run.sh staging r28gwC tests/41-goodwill-credit.spec.ts
unset CO NUM
SECT=12 ST_CREDIT_DONE=1 ./run.sh staging g12r28x tests/run.spec.ts -g "@c1000(5760|5915)"
unset ST_WORKPLACE
MODE=empty ./run.sh staging r28spareA tests/118-no-tax-location.spec.ts
SECT=09 ST_WORKPLACE="ZZAUTOTEST Spare Location" ./run.sh staging g09r28x tests/run.spec.ts -g "@c10005906"
MODE=back ./run.sh staging r28spareB tests/118-no-tax-location.spec.ts
echo "CHAIN28B DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
