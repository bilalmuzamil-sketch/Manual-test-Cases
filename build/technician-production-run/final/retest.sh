#!/bin/bash
# retest.sh <SV-ticket> [lanes] — repeats every Failed test of one ticket of run 90 on the test site and prints each expected line that is not right (30 Dec 2026; Nikola moves each ticket to Ready for QA when its fix is on sv13755).
# ALL = every Failed test except those of SV-15358, in one go.
# Tests come from final/status.csv (state Failed, ticket named). SV-15358 is checked with the browser's memory (137/138-sw-memory*.spec.ts): shop 2 is really off, shop 8 really on; tests 10008803 and 10008809 themselves need one more flip by the developer.
# After it: look at the pictures, clear judged.json of the changed lines, post_run90.py --force --only <ids>, tms_prefix_sweep.py --run 90, qa_pass_ticket.py, refresh both numbers of the page.
cd "$(dirname "$0")/.." || exit 2; K=$1; N=${2:-3}; . /tmp/claude-0/tp/final/final1/env; export TP_ROUND=final1; curl -s https://sv13755.qa.shopview.com/ | grep -oE 'v26[^"<]{3,25}' | head -1
if [ "$K" = SV-15358 ]; then export TP_ROUND=swtest TP_LIMIT=260 OUT=/tmp/claude-0/tp/sw/mem-$(date -u +%H%M); (SW=2 REMEMBER=on final/lane.sh mem2 tests/137-sw-memory.spec.ts) & (SW=8 REMEMBER=off final/lane.sh mem8 tests/137-sw-memory.spec.ts) & (SW=8 final/lane.sh memm tests/138-sw-memory-menu.spec.ts) & wait; for m in mem2 mem8 memm; do grep -aE "MEMORY|MENU|Error:" "$(ls -t /tmp/claude-0/tp/final/swtest/logs/$m-*.log | head -1)" | cut -c1-260; done; echo "pictures $OUT"; exit; fi
if [ "$K" = SV-15346 ]; then export TP_ROUND=swtest TP_LIMIT=300 OUT=/tmp/claude-0/tp/sw/shared-$(date -u +%H%M); final/lane.sh shared tests/142-sv15346-shared-line.spec.ts; grep -aE "LABOR|DELETED|Error:|WO " "$(ls -t /tmp/claude-0/tp/final/swtest/logs/shared-*.log | head -1)" | grep -oE "LABOR.{0,40}:|Labor .{0,90}|DELETED.*|Error:.*|WO .*"; echo "right = no \"Deleted user\" after the delete; pictures $OUT"; exit; fi   # reported by the build session: Bug, no test in run 90
IDS=$(python3 -c "import csv,sys;print(' '.join(r['case'] for r in csv.DictReader(open('final/status.csv')) if r['state']=='Failed' and ('$K' in r['ticket'] or ('$K'=='ALL' and 'SV-15358' not in r['ticket']))))"); [ -z "$IDS" ] && { echo "no Failed test names $K"; exit 1; }; echo "$K: $IDS"; S=rt${K#SV-}
for t in $IDS; do m=/tmp/claude-0/tp/final/final1/made/$t.json; [ $t = 10008840 ] && [ -f $m ] && mv $m $m.$(date -u +%d%H%M); done   # 10008840 uses its technician up: new records each time
declare -a P; i=0; for t in $IDS; do P[$((i%N))]="${P[$((i%N))]},$t"; i=$((i+1)); done
for k in "${!P[@]}"; do (TP_AS="TP Main" TP_AS_NAME="TP Retest $k $(date -u +%H%M)" TP_LIMIT=2400 TP_IDS=${P[$k]#,} final/lane.sh $S-$k tests/100-final.spec.ts) & done; wait
python3 - "$S" $IDS <<'P'
import glob,json,os,sys
for i in sys.argv[2:]:
    F=sorted(glob.glob(f'/tmp/claude-0/tp/final/final1/out/{sys.argv[1]}-*/*{i}*/result.json'),key=os.path.getmtime)
    if not F: print(i,'NO RESULT'); continue
    r=json.load(open(F[-1])); bad=[l for l in r['lines'] if l['st']!='ok']; print(i,r.get('build'),r['title'][:70],'| lines',len(r['lines']),'| not right:',len(bad),r.get('stopped') or '')
    for l in bad: print('   step',l['step'],l['st'],'|',l['exp'][:110],'| seen:',str(l.get('seen'))[:160])
P
