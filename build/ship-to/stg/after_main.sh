#!/bin/bash
# after_main.sh — Staging run: when the main lanes are done, run every test again that has a miss (once), then the tests that switch a company setting (alone), then the design tests. Each start is written to /tmp/claude-0/shipto.status. Usage: nohup bash after_main.sh &
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging
while pgrep -f 'lanes_new_tester.sh main' >/dev/null; do sleep 10; done
miss() { python3 - <<'P'
import glob,json,os
best={}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    j=json.load(open(f)); m=os.path.getmtime(f)
    if j['id'] not in best or m>best[j['id']][0]: best[j['id']]=(m,j)
L=json.load(open('../stg/run-lists.json'))['main']; print(' '.join(i for i in L if i not in best or best[i][1].get('stopped') or any(l['st']!='ok' for l in best[i][1]['lines'])))
P
}
LANES=5 ./lanes_new_tester.sh again "$(miss)"
LANES=1 ./lanes_new_tester.sh solo "$(python3 -c "import json;print(' '.join(json.load(open('../stg/run-lists.json'))['solo']))")"
LANES=5 ./lanes_new_tester.sh design "$(python3 -c "import json;print(' '.join(json.load(open('../stg/run-lists.json'))['design']))")"
echo "AFTER MAIN ALL DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
