#!/bin/bash
# start_staging.sh — the 35 after-release tests of run 90 on Staging, the minute Technician Production is there. ONLY AFTER THE QA LEAD'S GREEN SIGNAL.
#   --check    is the report on Staging, sign-in, readings before the release, plan, scripts; changes nothing      --watch   asks every 5 minutes until it is there, then says so (starts nothing)
#   (nothing)  starts in the background: 1. reads the 24 pages again and compares every row (2 browsers, read only) 2. the tests with ready records that only look 3. the two that measure loading, alone 4. the three that use a record up (S2-54998, S2-55000, S2-15119), last. Goes on where it stopped.
#   --status
H="$(cd "$(dirname "$0")" && pwd)"; export TP_ROUND=staging1; R=/tmp/claude-0/tp/final/$TP_ROUND; T="$H/.."; AF=/tmp/claude-0/tp/stg/after; BF=$(ls -d /tmp/claude-0/tp/stg/before-20* 2>/dev/null | tail -1)
case "$1" in --check) exec python3 "$H/check.py";; --status) tail -14 $R/status; tail -1 $R/post.log 2>/dev/null; exit;; --watch) while true; do python3 "$H/check.py" > /tmp/claude-0/tp/stg/watch.txt; C=$?; [ $C = 3 ] || break; sleep 300; done; cat /tmp/claude-0/tp/stg/watch.txt; exit $C;; esac
mkdir -p $R/out $R/made $AF; if [ "$1" != --inner ]; then [ -f $R/pid ] && kill -0 "$(cat $R/pid)" 2>/dev/null && { echo "already running"; exit; }; python3 "$H/check.py" || exit $?; setsid nohup "$0" --inner > $R/start.log 2>&1 & echo $! > $R/pid; echo "started; status: $0 --status"; exit; fi
say() { echo "$(date -u +%H:%M:%S) $*" | tee -a $R/status; }; say "Staging round begins"; [ -f "$T/final/START" ] || date -u +%Y-%m-%dT%H:%M:%SZ > "$T/final/START"
grp() { python3 -c "import json,sys; print(','.join(next(g['ids'] for g in json.load(open('$H/queue.json')) if g['name']==sys.argv[1])))" $1; }
snap() { [ -f $R/done-$1 ] && return; SNAP_ONLY=$(grp $1) SNAP_DIR=$AF "$H/lane.sh" $1 snap.spec.ts && touch $R/done-$1; python3 "$H/compare.py" "$BF" $AF --only $(grp $1) --results $R/out/$1 > $R/compare-$1.txt; say "$1: $(tail -1 $R/compare-$1.txt)"; grep -E "DIFFERENT|NOT READ" $R/compare-$1.txt | cut -c1-400 | tee -a $R/status; }
tests() { [ -f $R/done-$1 ] && return; TP_IDS=$(grp $1) TP_MADE=$R/made OUT=$R/out "$H/lane.sh" $1 after.spec.ts; [ $? -le 1 ] && touch $R/done-$1; say "$1: $(grep -aoE 'RES [0-9]+ .{0,160}' $(ls -t /tmp/claude-0/tp/stg/logs/$1-*.log | head -1) | tr '\n' ';' | cut -c1-900)"; }
( while true; do (cd "$T" && python3 post_run90.py > $R/post.tmp 2>&1; head -1 $R/post.tmp | sed "s/^/$(date -u +%H:%M) /" >> $R/post.log); [ -f $R/DONE ] && exit; sleep 240; done ) &
rm -f $R/DONE; (snap pages1) & A=$!; tests look; (snap pages2) & B=$!; wait $A $B; tests speed; tests useup; date -u > $R/DONE; wait; say "DONE: $(cd "$T" && python3 summary.py | tail -1)"
