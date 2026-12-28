#!/bin/bash
# proof on Staging for the checks of the 16 fixed Ship To tickets that no test of the run covers; 3 at a time
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_WORKPLACE="Heavy Duty"
cat <<'L' | xargs -P 3 -I{} bash -c '{}'
WHAT=shipto N=3 ./run.sh staging tk57s tests/57-leave-while-saving.spec.ts
WHAT=billto N=3 ./run.sh staging tk57b tests/57-leave-while-saving.spec.ts
N=3 ./run.sh staging tk56 tests/56-double-click.spec.ts
./run.sh staging tk68 tests/68-long-name-part-sale.spec.ts
./run.sh staging tk71 tests/71-long-name-invoiced.spec.ts
./run.sh staging tk60 tests/60-long-name-tap.spec.ts
HOW=delete ./run.sh staging tk62 tests/62-rename-after-refusal.spec.ts
./run.sh staging tk67e tests/67-asset-refusal-table.spec.ts -g "[Ee]dit asset"
./run.sh staging tk67n tests/67-asset-refusal-table.spec.ts -g "[Nn]ew asset"
SECT=98 ST_HELD=1 ./run.sh staging g98tk tests/run.spec.ts -g "@c9800000[123]"
L
echo "TK28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
