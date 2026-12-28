#!/bin/bash
# 10005730 on the fixed Staging version, once the tests that switch the invoice layout are done
until grep -q "LANES r28s DONE" /tmp/claude-0/shipto.status; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; SECT=11 ST_LITERAL=1 WHY_NOW="fix of SV-15020 on Staging" ./run.sh staging g11fixB tests/run.spec.ts -g "@c10005730"
