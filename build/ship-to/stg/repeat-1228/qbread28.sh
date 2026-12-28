#!/bin/bash
# reads every new QuickBooks record of the repeat: Canada when its lane is done, then the US
cd /home/user/Manual-test-Cases/build/ship-to/stg; until grep -q "LANES q28ca DONE" /tmp/claude-0/shipto.status; do sleep 5; done
./qb_read_all.sh "Heavy Duty" > /tmp/claude-0/shipto/qbr-ca.log 2>&1
until grep -q "LANES q28us DONE" /tmp/claude-0/shipto.status; do sleep 5; done
(cd ../../testing-tools/qbo && timeout 120 node company.mjs "QA 2 US") > /tmp/claude-0/shipto/qbr-us.log 2>&1
./qb_read_all.sh "Las Goku" >> /tmp/claude-0/shipto/qbr-us.log 2>&1
