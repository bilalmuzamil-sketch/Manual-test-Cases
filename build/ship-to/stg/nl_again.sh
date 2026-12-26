#!/bin/bash
# nl_again.sh — the 86 tests that got the "New Line" sentence (QA lead 26 Dec "2. Accept"): every one whose newest full Staging run still had the old text is run again from its new text (Rule 173), after the main, "again" and solo lanes. Status line "NL AGAIN DONE"
cd "$(dirname "$0")/../e2e"; until grep -qE "LANES solo DONE|AFTER MAIN ALL DONE" <(tail -n +$(grep -n "ST-qlca-START" /tmp/claude-0/shipto.status | tail -1 | cut -d: -f1) /tmp/claude-0/shipto.status); do sleep 15; done
IDS=$(python3 - <<'P'
import csv,json,glob,os
N=[r[0] for r in list(csv.reader(open('../run70/new-line-proposal.csv')))[1:]]; best={}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    j=json.load(open(f)); m=os.path.getmtime(f)
    if j['id'] in N and (j['id'] not in best or m>best[j['id']][0]): best[j['id']]=(m,j)
print(' '.join(i for i in N if i not in best or not any('window opens by itself' in s for s in best[i][1]['text']['steps'])))
P
); echo "again: $IDS"; WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging LANES=${LANES:-3} ./lanes_new_tester.sh nlagain "$IDS"; echo "NL AGAIN DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
