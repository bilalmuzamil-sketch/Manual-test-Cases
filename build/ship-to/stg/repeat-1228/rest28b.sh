#!/bin/bash
# 10005936 again (its set-up line moved from 4 to 5 when "Remit To" was added); alone, after rest28.sh
until grep -q "REST28 DONE" /tmp/claude-0/shipto.status; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export WHY_NOW="repeat on the newest Staging version before the release"
ST_LITERAL=1 SITE=staging LANES=1 ST_WORKPLACE="Heavy Duty" ./lanes_new_tester.sh rfin4 "10005936 10007830 10005791" > /tmp/claude-0/shipto/rfin4.log 2>&1
echo "REST28B DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
