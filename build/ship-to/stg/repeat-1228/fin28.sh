#!/bin/bash
# alone, after every test that switches the invoice layout: the long address test and the ones that stopped because the site was slow
while pgrep -f "/w79\.sh|/last28\.sh|/chain28d\.sh|/new18\.sh" >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 ST_NEW18=1 SITE=staging ST_WORKPLACE="Heavy Duty" WHY_NOW="run again alone from the corrected text"
LANES=1 ./lanes_new_tester.sh fin "10005730 10005936" > /tmp/claude-0/shipto/fin.log 2>&1
LANES=2 ./lanes_new_tester.sh fin2 "10008131 10005872 $(cat /tmp/claude-0/shipto/fin.more 2>/dev/null)" > /tmp/claude-0/shipto/fin2.log 2>&1
