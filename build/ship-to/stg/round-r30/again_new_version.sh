#!/bin/bash
# again_new_version.sh — 29 Dec 2026: Staging got SV-15114 at 13:43 UTC in the middle of round r30. After the main lists: every test that goes through the changed code (run70/SV-15114-PLAN.md, List 1) and ran on the older version runs once more on the new one. State "AGAIN30 DONE"
until grep -q "PART A 30 DONE" /tmp/claude-0/shipto.status; do sleep 5; done
cd "$(dirname "$0")/../../e2e"; I=$(python3 - <<'P'
import glob, json, os, calendar, time
W = open('/tmp/claude-0/shipto/sv15114/list1.txt').read().split(); t = calendar.timegm(time.strptime('2026-12-29 13:43', '%Y-%m-%d %H:%M')); ok = set()
for f in glob.glob('/tmp/claude-0/out/st-g*r30*/*/result.json'):
    d = os.path.dirname(f)
    if os.path.getmtime(f) > t and os.stat(d + '/step-1.png').st_mtime > t if os.path.exists(d + '/step-1.png') else False:
        j = json.load(open(f)); j.get('stopped') or ok.add(j['id'])
print(' '.join(i for i in W if i not in ok))
P
); echo "AGAIN30 $(echo $I | wc -w) tests on the new version" >> /tmp/claude-0/shipto.status; export ST_LITERAL=1 SITE=staging WHY_NOW="again on the version with SV-15114"
LANES=${1:-2} ./lanes_new_tester.sh r30n "$I" > /tmp/claude-0/shipto/r30n.log 2>&1; echo "AGAIN30 DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
