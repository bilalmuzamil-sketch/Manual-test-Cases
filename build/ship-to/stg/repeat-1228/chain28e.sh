#!/bin/bash
# fresh invoices of an earlier day, then a refund and a store credit used and reversed, then 10005760 and 10005915
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 ST_WORKPLACE="Heavy Duty" WHY_NOW="repeat on the newest Staging version before the release"
cu() { python3 -c "import json;print(json.load(open('../run70/overnight-staging.json'))['$1']['$2'])"; }
./run.sh staging r28seed tests/111-earlier-day-seeds.spec.ts
KEY=ST-S12-11 FLOW=refund TAG=r28d ./run.sh staging r28gwD tests/41-goodwill-credit.spec.ts
export CO=$(cu ST-S12-13 customerId) NUM=$(cu ST-S12-13 number)
FLOW=apply CDAY=2026-12-26 AMT=55.00 TAG=r28e ./run.sh staging r28gwE tests/41-goodwill-credit.spec.ts
FLOW=reverse TAG=r28f ./run.sh staging r28gwF tests/41-goodwill-credit.spec.ts
unset CO NUM
SECT=12 ST_CREDIT_DONE=1 ./run.sh staging g12r28y tests/run.spec.ts -g "@c1000(5760|5915)"
echo "CHAIN28E DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
