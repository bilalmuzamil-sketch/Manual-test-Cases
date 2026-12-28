#!/bin/bash
# after r28: run the interrupted tests again alone (2 lanes), then the solo list one at a time
while pgrep -f "lanes_new_tester.sh r28 " >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 SITE=staging WHY_NOW="repeat on the newest Staging version before the release"
LANES=2 ./lanes_new_tester.sh r28b "10007820 10007805 10007901 10005712 10005719 10007917 10005531 $(cat /tmp/claude-0/shipto/r28.more 2>/dev/null)" > /tmp/claude-0/shipto/r28b.log 2>&1
LANES=1 ./lanes_new_tester.sh r28s "10007818 10007828 10007903 10007907 10005731 10005732 10005734 10005736 10005739 10005893" > /tmp/claude-0/shipto/r28s.log 2>&1
