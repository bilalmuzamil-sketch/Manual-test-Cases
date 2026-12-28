#!/bin/bash
# after chain28b: the three tests with a paid work order put back to Complete (ST_OLDWAY) and 10005635
while pgrep -f "chain28b\.sh" >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 SITE=staging WHY_NOW="repeat on the newest Staging version before the release"
ST_OLDWAY=1 LANES=1 ./lanes_new_tester.sh r28o "10005594 10005698 10006539" > /tmp/claude-0/shipto/r28o.log 2>&1
LANES=1 ./lanes_new_tester.sh r28d "10005635" > /tmp/claude-0/shipto/r28d.log 2>&1
LANES=1 ./lanes_new_tester.sh r28e "10005659" > /tmp/claude-0/shipto/r28e.log 2>&1
LANES=1 ./lanes_new_tester.sh r28f "10007818" > /tmp/claude-0/shipto/r28f.log 2>&1
