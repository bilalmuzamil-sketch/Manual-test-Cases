#!/bin/bash
# d_early.sh — design tests start as soon as the repeat on the new version is done (29 Dec 2026: nothing may stand idle)
until grep -q "AGAIN30 DONE" /tmp/claude-0/shipto.status; do sleep 5; done
cd "$(dirname "$0")/../../e2e"; export ST_LITERAL=1 SITE=staging WHY_NOW="the whole Ship To run again before the release"
LANES=3 ./lanes_new_tester.sh d30 "$(python3 -c "import json;print(' '.join(i for i in json.load(open('../stg/run-lists.json'))['design'] if i != '10005822'))")" > /tmp/claude-0/shipto/d30.log 2>&1
