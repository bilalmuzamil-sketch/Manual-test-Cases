#!/bin/bash
# after_h2.sh <id,id,…> — 28 Dec 2026: waits for proof run h2, then runs the tests that were added or repaired since run 1 twice without a screen (c1, c2), then builds the full package and does the two runs on screen (s1, s2)
cd "$(dirname "$0")"; IDS=$1; S=/tmp/claude-0/shipto.status; free() { (cd ../e2e; SIX=1 ST_WORKPLACE="Heavy Duty" ST_LIMIT=900 ./run.sh staging free-$1 tests/152-free-taxes.spec.ts); }
until grep -q "PW-h2 done" $S; do sleep 10; done; free h2
IDS=$IDS,$(grep -a "✘" /tmp/claude-0/proof-st/h2/log | grep -ao "@c[0-9]*" | tr -d '@c' | sort -u | paste -sd,)
C=/tmp/claude-0/pkgc; HANDOVER_OUT=$C HANDOVER_TRY=${IDS%,} python3 make_handover.py | tail -1 >> $S; ls -d $C/node_modules >/dev/null || cp -r ../playwright/node_modules $C/
for n in c1 c2; do PKG=$C ./prove.sh $n -; done; free c2
python3 make_handover.py | tail -1 >> $S; (cd ../playwright && node_modules/.bin/tsc --noEmit) || { echo "AFTER stopped: the package does not compile" >> $S; exit 1; }
exec ./all_runs.sh s1 s2
