#!/bin/bash
# rerun.sh — run only the tests of a section that are not fully verified yet (their newest result has a miss, stopped, or is absent), into a new output folder. Usage: ./rerun.sh <section> <tag> [ids regex]
S=$1; T=$2; H=$(cd "$(dirname "$0")" && pwd)
IDS=${3:-$(python3 - "$S" "$H" <<'P'
import sys,json,glob,os
s,h=sys.argv[1:3]; best={}; hold=set(json.load(open(f'{h}/../run70/hold.json'))) if not os.environ.get('ST_HELD') else set()
for f in glob.glob(f'/tmp/claude-0/out/st-s{s}*/*/result.json'):
    j=json.load(open(f)); m=os.path.getmtime(f)
    if j['id'] not in best or m>best[j['id']][0]: best[j['id']]=(m,j)
done=set() if os.environ.get('ST_REDO') else {k for p in ('posted.json','posted-hand.json') if os.path.exists(f'{h}/../run70/results/{p}') for k in json.load(open(f'{h}/../run70/results/{p}'))}  # already in the run
out=[]
for c in json.load(open(f'{h}/cases/{s}.json')):
    if c['id'] in done: continue
    if c['id'] in hold or (not os.environ.get('ST_SOLO') and any('Require Review Before Completion' in t and 'off' in t for t in c['pre'])): continue
    j=best.get(c['id'],(0,None))[1]; n=sum(len(v) for v in c['exp'].values())
    if not j or j.get('stopped') or len(j['lines'])<n or any(l['st']!='ok' for l in j['lines']): out.append(c['id'])
print('|'.join(out))
P
)}
[ -z "$IDS" ] && { echo "section $S: nothing left"; exit; }
echo "section $S rerun: $IDS"; SECT=$S ST_WORKPLACE="${ST_WORKPLACE:-$([ "$SITE" = staging ] && echo "Heavy Duty" || echo "South Dallas")}" ST_LIMIT=${ST_LIMIT:-7000} "$H/run.sh" ${SITE:-sv13430} $([ "$SITE" = staging ] && echo g || echo s)$S${T}-$(date +%H%M%S) tests/run.spec.ts -g "@c($IDS)"
