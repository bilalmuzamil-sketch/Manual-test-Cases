#!/bin/bash
# the 15 tests with the new Remit To set-up line, run again from their new text: printing tests now, design tests after the design queue
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 SITE=staging ST_WORKPLACE="Heavy Duty" WHY_NOW="run again from the corrected text"
LANES=2 ./lanes_new_tester.sh w79 "10005727 10005729 10005730 10005731 10005733 10005735 10005746 10005936" > /tmp/claude-0/shipto/w79.log 2>&1
while pgrep -f "chain28d\.sh" >/dev/null; do sleep 5; done
LANES=2 ./lanes_new_tester.sh w79d "10005867 10005858 10005859 10005860 10005861 10005866 10005870" > /tmp/claude-0/shipto/w79d.log 2>&1
