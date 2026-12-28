#!/bin/bash
# after chain28c: the design tests, 4 lanes
while pgrep -f "chain28c\.sh" >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_LITERAL=1 SITE=staging WHY_NOW="repeat on the newest Staging version before the release"
LANES=4 ./lanes_new_tester.sh r28g "$(python3 -c "import json;print(' '.join(json.load(open('../stg/run-lists.json'))['design']))")" > /tmp/claude-0/shipto/r28g.log 2>&1
