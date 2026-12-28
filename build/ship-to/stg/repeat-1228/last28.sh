#!/bin/bash
# after the design and late tests: release-day checks against the pictures and values of before Ship To, then the last tests the runner can follow
while pgrep -f "chain28d\.sh|new18\.sh" >/dev/null; do sleep 5; done
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export WHY_NOW="repeat on the newest Staging version before the release"
for c in 10005776 10005786 10005787 10005788 10005789 10005790 10005797 10005785; do echo $c; done | xargs -P 2 -I{} bash -c 'BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="Heavy Duty" ./run.sh staging rd28{} tests/82-release-day.spec.ts -g {}'
ST_LITERAL=1 SITE=staging LANES=3 ./lanes_new_tester.sh x28 "10007830 10005697 10005791 10005802 10005805 10005807 10005809 10005812 10005814 10005815"
SECT=13 ST_LITERAL=1 ./run.sh staging g13x5769 tests/run.spec.ts -g "@c10005769"
SITE=staging ./run.sh staging addr28 tests/99-address-suggestions.spec.ts
echo "LAST28 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
