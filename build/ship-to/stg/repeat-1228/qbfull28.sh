#!/bin/bash
# after the first readings and the late US tests: read what is new, tall pictures, US first (the browser is there), then Canada
until ! pgrep -f "qbread28\.sh" >/dev/null && grep -q "LANES n28us DONE" /tmp/claude-0/shipto.status; do sleep 5; done; S=/home/user/Manual-test-Cases/build/ship-to/stg; Q=/home/user/Manual-test-Cases/build/testing-tools/qbo
cd $S; ./qb_read_all.sh "Las Goku" > /tmp/claude-0/shipto/qbr-us2.log 2>&1
TALL=1560 repeat-1228/qb_full_28.sh "Las Goku" > /tmp/claude-0/shipto/qbf-us.log 2>&1
until grep -q "LANES n28ca DONE" /tmp/claude-0/shipto.status; do sleep 5; done
(cd $Q && timeout 120 node company.mjs "STAGING Canada") > /tmp/claude-0/shipto/qbf-ca.log 2>&1
./qb_read_all.sh "Heavy Duty" > /tmp/claude-0/shipto/qbr-ca2.log 2>&1
repeat-1228/qb_full_28.sh "Heavy Duty" >> /tmp/claude-0/shipto/qbf-ca.log 2>&1
echo "QBFULL28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
