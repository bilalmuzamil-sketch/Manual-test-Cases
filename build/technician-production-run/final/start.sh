#!/bin/bash
# start.sh — the whole final round of run 90 with one command. ONLY AFTER THE QA LEAD'S GREEN SIGNAL.
#   start.sh --check      proves that everything is ready (sign-in, every test-site test in the plan once, scripts readable); makes and changes nothing
#   start.sh [--lanes N]  starts (or goes on with) the round in the background, 2 browsers unless told otherwise; change while it runs:  echo 3 > /tmp/claude-0/tp/final/final1/lanes
#   start.sh --status     the last lines and the counts          start.sh --stop   stops the round (the same command goes on where it stopped)
export TP_ROUND=${TP_ROUND:-final1}; R=/tmp/claude-0/tp/final/$TP_ROUND; HERE="$(cd "$(dirname "$0")" && pwd)"; T="$HERE/.."; TT="$HERE/../../testing-tools"
case "$1" in --check) exec python3 "$HERE/check.py";; --status) tail -${2:-12} $R/status; python3 "$T/summary.py" | tail -1; tail -2 $R/post.log 2>/dev/null; exit;; --stop) kill -- -"$(cat $R/pid)" 2>/dev/null && echo stopped; exit;; esac
mkdir -p $R/out $R/logs $R/made; [ "$1" = --lanes ] && echo "$2" > $R/lanes; [ -f $R/lanes ] || echo 2 > $R/lanes
if [ "$1" != --inner ]; then if [ -f $R/pid ] && kill -0 "$(cat $R/pid)" 2>/dev/null; then echo "already running; lanes $(cat $R/lanes)"; exit; fi; python3 "$HERE/check.py" || exit 1; setsid nohup "$0" --inner > $R/start.log 2>&1 & echo $! > $R/pid; echo "started; status: $0 --status"; exit; fi
say() { echo "$(date -u +%H:%M:%S) $*" | tee -a $R/status; }; stopit() { say "STOPPED before the first test: $*"; exit 1; }
if [ ! -f $R/queue.json ]; then
  say "round $TP_ROUND begins"; [ -f "$HERE/START" ] || date -u +%Y-%m-%dT%H:%M:%SZ > "$HERE/START"
  (cd "$T" && python3 run90_snapshot.py $R/snap-start.json) | tail -1 | tee -a $R/status; [ -s $R/snap-start.json ] || stopit "the state of the run could not be saved"
  python3 "$TT/run_update_versions.py" --run 90 --apply > $R/versions.log 2>&1 || stopit "bringing the run to the newest words: $(tail -1 $R/versions.log)"; say "run 90 shows the newest words: $(tail -1 $R/versions.log)"
  python3 "$HERE/fetch.py" > $R/fetch.log 2>&1 || stopit "the tests could not be read"; HOLD=$(python3 "$HERE/changed.py") || stopit "comparing the words"; [ -n "$HOLD" ] && say "HELD BACK, words changed after the scripts were made: $HOLD"
  python3 "$HERE/zones.py" > $R/z.json; python3 - "$R" <<'P'
import json, sys, time; R = sys.argv[1]; z = json.load(open(R + '/z.json')); z['nightloc'] = 'TP Night ' + time.strftime('%d%H%M', time.gmtime()); json.dump(z, open(R + '/round.json', 'w')); open(R + '/env', 'w').write(f"export TP_ZONE={z['main']} TP_NIGHT={z['night']} TP_NIGHTLOC='{z['nightloc']}' TP_TZ={z['main']}\n")
P
  . $R/env; say "locations work in $TP_ZONE, two-day tests in $TP_NIGHT"; "$HERE/lane.sh" setup tests/101-setup.spec.ts || "$HERE/lane.sh" setup tests/101-setup.spec.ts || stopit "locations, role and users (see $R/logs/setup-*.log)"
  python3 "$HERE/plan.py" --hold "$HOLD" --zones $R/zones.json --out $R/queue.json | tee -a $R/status; [ "${PIPESTATUS[0]}" = 0 ] || { rm -f $R/queue.json; stopit "the plan is not complete"; }
fi
( while true; do (cd "$T" && python3 post_run90.py > $R/post.tmp 2>&1; head -1 $R/post.tmp | sed "s/^/$(date -u +%H:%M) /" >> $R/post.log; python3 final/make_final_csv.py > $R/csv.log 2>&1); [ -f $R/DONE ] && [ -f $R/DONE.posted ] && exit; [ -f $R/DONE ] && touch $R/DONE.posted; sleep 240; done ) & P=$!
rm -f $R/DONE $R/DONE.posted; python3 "$HERE/sched.py" || { kill $P; exit 1; }; wait $P; say "posting finished: $(tail -1 $R/post.log)"; (cd "$T" && python3 final/compare.py | tail -3 | tee -a $R/status)
