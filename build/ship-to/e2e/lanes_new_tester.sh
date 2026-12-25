#!/bin/bash
# lanes_new_tester.sh — run the tests reworded for a new tester (Rule 171) on the Ship To test site, grouped by section, 4 lanes. Usage: [SITE=staging] [LANES=4] ./lanes_new_tester.sh <tag> "<ids>"  (Staging: location Heavy Duty, results in /tmp/claude-0/out/st-g…)
H=$(cd "$(dirname "$0")" && pwd); TAG=$1; IDS=$2
[ $(echo $IDS | wc -w) -gt 20 ] && [ -z "$WHY_NOW" ] && { echo 'More than 20 tests: read build/IN-FLIGHT.md and the run plans first. If a planned run will prove the same thing, fold it in there (Rule 174 clause 6). Otherwise: WHY_NOW="…" ./lanes_new_tester.sh …'; exit 1; }
python3 - "$H" "$IDS" > /tmp/claude-0/shipto/lanes-$TAG.txt <<'P'
import json,glob,os,sys,collections
h,ids=sys.argv[1],sys.argv[2].split(); g=collections.defaultdict(list)
for f in sorted(glob.glob(h+'/cases/*.json')):
    for c in json.load(open(f)):
        if c['id'] in ids:
            solo=any('Require Review Before Completion' in t and 'off' in t for t in c['pre']) or any('Legacy invoice layout' in t and ' on ' in t for t in c['pre'])
            g[(os.path.basename(f)[:2],solo)].append(c['id'])
par=[]; so=[]
for (s,solo),v in g.items():
    for k in range(0,len(v),4): (so if solo else par).append(f"{s} {'|'.join(v[k:k+4])}")
print('\n'.join('P '+x for x in par)); print('\n'.join('S '+x for x in so))
P
# the first test id is in the folder name: two lanes of one section started in the same second shared a folder (24 Dec)
run(){ ST_REDO=1 ST_HELD=1 ST_SOLO=$3 ST_WORKPLACE="$ST_WORKPLACE" ST_T=${ST_T:-480000} ST_LIMIT=2000 "$H/rerun.sh" "$1" "$TAG$(echo "$2" | cut -c5-8)" "$2"; }; export -f run; export H TAG
grep '^P ' /tmp/claude-0/shipto/lanes-$TAG.txt | cut -c3- | xargs -P ${LANES:-2} -L 1 bash -c 'sleep $((RANDOM % 6)); run "$0" "$1" ""'
grep '^S ' /tmp/claude-0/shipto/lanes-$TAG.txt | cut -c3- | xargs -P 1 -L 1 bash -c 'run "$0" "$1" 1'
echo "LANES $TAG DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
