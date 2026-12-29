#!/bin/bash
# start_all.sh — repeat of ALL test-site tests of run 90 on Staging, with one command. ONLY AFTER THE QA LEAD'S GREEN SIGNAL, after the feature is on Staging and after start_staging.sh (the 35 before/after tests) has finished.
#   --check [--offline]   proves that everything is ready, makes nothing; --offline asks no site at all
#   [--lanes N] [--post]  starts (or goes on with) the round in the background, 2 browsers unless told otherwise (1 to 4; while it runs: echo 3 > /tmp/claude-0/tp/final/staging2/lanes). Without --post nothing goes into the test system: results are only gathered; --post any time later switches the posting into run 90 on
#   --status   --stop     (the same start command goes on where it stopped)
export TP_ROUND=staging2; R=/tmp/claude-0/tp/final/$TP_ROUND; HERE="$(cd "$(dirname "$0")" && pwd)"; T="$HERE/../.."; TT="$T/../testing-tools"; G="$HERE/gen"
case "$1" in --check) exec python3 "$HERE/check_all.py" $2;; --status) tail -${2:-12} $R/status; python3 "$G/summary.py" | tail -1; tail -2 $R/post.log 2>/dev/null; exit;; --stop) kill -- -"$(cat $R/pid)" 2>/dev/null && echo stopped; exit;; esac
IN=$1; mkdir -p $R/out $R/logs $R/made; while [ $# -gt 0 ]; do case $1 in --lanes) echo "$2" > $R/lanes; shift;; --post) touch $R/POST;; esac; shift; done; [ -f $R/lanes ] || echo 2 > $R/lanes
if [ "$IN" != --inner ]; then if [ -f $R/pid ] && kill -0 "$(cat $R/pid)" 2>/dev/null; then echo "already running; lanes $(cat $R/lanes); posting $([ -f $R/POST ] && echo on || echo off)"; exit; fi; python3 "$HERE/check_all.py" || { echo "not started"; exit 1; }; setsid nohup "$0" --inner > $R/start.log 2>&1 & echo $! > $R/pid; echo "started; status: $0 --status"; exit; fi
say() { echo "$(date -u +%H:%M:%S) $*" | tee -a $R/status; }; stopit() { say "STOPPED before the first test: $*"; exit 1; }; step() { for i in 1 2; do "$HERE/lane.sh" "$1" "tests/$2.spec.ts" && return 0; done; return 1; }
if [ ! -f $R/queue.json ]; then
  say "the repeat on Staging begins"; [ -f $R/START ] || date -u +%Y-%m-%dT%H:%M:%SZ > $R/START
  (cd "$T" && python3 run90_snapshot.py $R/snap-start.json) | tail -1 | tee -a $R/status; [ -s $R/snap-start.json ] || stopit "the state of the run could not be saved"
  if [ -f $R/POST ]; then python3 "$TT/run_update_versions.py" --run 90 --apply > $R/versions.log 2>&1 || stopit "bringing the run to the newest words: $(tail -1 $R/versions.log)"; fi
  python3 "$T/final/fetch.py" > $R/fetch.log 2>&1 || stopit "the tests could not be read"; HOLD=$(python3 "$T/final/changed.py") || stopit "comparing the words"; [ -n "$HOLD" ] && say "HELD BACK, words changed after the scripts were made: $HOLD"; echo "$HOLD" > $R/hold-words
  python3 "$T/final/zones.py" > $R/z.json; python3 - "$R" <<'P'
import json, sys, time; R = sys.argv[1]; z = json.load(open(R + '/z.json')); z['nightloc'] = 'TP Night ' + time.strftime('%d%H%M', time.gmtime()); json.dump(z, open(R + '/round.json', 'w')); open(R + '/env', 'w').write(f"export TP_ZONE={z['main']} TP_NIGHT={z['night']} TP_NIGHTLOC='{z['nightloc']}' TP_TZ={z['main']}\n")
P
  . $R/env; say "locations work in $TP_ZONE, two-day tests in $TP_NIGHT"; [ -s $R/setup.json ] || echo '{"loc":{},"dep":[],"role":{}}' > $R/setup.json; [ -s $R/users.json ] || echo '{}' > $R/users.json; rm -f $R/people.json; python3 "$HERE/mirror.py" staging2 > $R/mirror.log || stopit "the copies for Staging: $(tail -2 $R/mirror.log)"
  BT_WORKPLACE='Staging Heavy Duty - 9919' step standing 110-standing || stopit "our own locations (see $R/logs/standing-*.log)"; grep -q 'TP No Reports User' $R/users.json || step roles 04-roles || stopit "roles and users (see $R/logs/roles-*.log)"; step setup 101-setup || stopit "time zones, night location, role (see $R/logs/setup-*.log)"
  TP_TZ=America/Edmonton BT_WORKPLACE='Staging Heavy Duty - 9919' step people 111-people || say "the shop's own technicians were not found: the tests with real names stop with that reason"; say "$(grep -ahoE '(STANDING|PEOPLE) OK.*' $R/logs/*.log | tail -2 | tr '\n' ' ')"
fi
[ -f $R/env ] && . $R/env; "$HERE/prep.sh" staging2 > $R/prep.log 2>&1 || stopit "the scripts: $(tail -2 $R/prep.log)"
OUT=$(python3 -c "import json;print(','.join(json.load(open('$HERE/not-on-staging.json'))['out']))"); [ -f $R/queue.json ] || python3 "$G/plan.py" --hold "$OUT,$(cat $R/hold-words)" --zones $R/zones.json --out $R/queue.json | tee -a $R/status; [ -s $R/queue.json ] || stopit "no plan"; cp "$G/look.json" "$G/firstrun.json"
( while true; do [ -f $R/POST ] && { python3 "$G/post_run90.py" > $R/post.tmp 2>&1; head -1 $R/post.tmp | sed "s/^/$(date -u +%H:%M) /" >> $R/post.log; }; [ -f $R/DONE ] && [ -f $R/DONE.posted ] && exit; [ -f $R/DONE ] && touch $R/DONE.posted; sleep 240; done ) & P=$!
rm -f $R/DONE $R/DONE.posted; TP_LANE="$HERE/lane.sh" TP_SHOPS="$HERE/shops.sh" python3 "$G/sched.py" || { kill $P; exit 1; }; wait $P; say "finished; posting $([ -f $R/POST ] && tail -1 $R/post.log || echo off)"
