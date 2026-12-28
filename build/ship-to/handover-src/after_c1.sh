#!/bin/bash
# after_c1.sh <id,id,…> — 28 Dec 2026: after the first half of Run 3 (c1): the second half (c2), once more the tests repaired since (c3), then the full package and the two runs on screen
cd "$(dirname "$0")"; S=/tmp/claude-0/shipto.status; C=/tmp/claude-0/pkgc; free() { (cd ../e2e; SIX=1 ST_WORKPLACE="Heavy Duty" ST_LIMIT=900 ./run.sh staging free-$1 tests/152-free-taxes.spec.ts); }
until grep -q "PW-c1 done" $S; do sleep 5; done; PKG=$C ./prove.sh c2 -
IDS=$1,$(cat /tmp/claude-0/proof-st/c[12]/log | grep -a "✘" | grep -ao "@c[0-9]*" | tr -d '@c' | sort -u | paste -sd,); IDS=$(echo ${IDS#,} | tr , '\n' | sort -u | paste -sd'|')
ST_WORKERS=1 PKG=$C ./prove.sh c3 - --grep "@c($IDS)"; free c3
python3 make_handover.py | tail -1 >> $S; (cd ../playwright && node_modules/.bin/tsc --noEmit) || { echo "AFTER stopped: the package does not compile" >> $S; exit 1; }
exec ./all_runs.sh s1 s2
