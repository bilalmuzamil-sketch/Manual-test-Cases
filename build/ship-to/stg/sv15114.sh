#!/bin/bash
# sv15114.sh — the retest of SV-15114 in one line. ONLY AFTER THE QA LEAD'S GREEN SIGNAL (29 Dec 2026). Plan: run70/SV-15114-PLAN.md
#   sv15114.sh [both|after|before|side] [lanes, default 2 per site] [checks, e.g. "3 8 21"]     both = Staging without the change + the ticket's own site, side by side; side = only compare again
#   sv15114.sh staging [lanes] [checks]     the change is on Staging: all checks there as "after" (folder staging-after), compared with Staging before and with the ticket's site
#   sv15114.sh --check      nothing is opened or called: sign-in file there, spec lists its tests, types right
S=$(cd "$(dirname "$0")" && pwd); E=$S/../e2e; T=sv15114; K=/tmp/qa-cookies; O=/tmp/claude-0/shipto/$T; LOG=/tmp/claude-0/shipto.status; NEED=35
if [ "$1" = --check ]; then bad=0
  [ -s $K/staging-sso.txt ] && echo "sign-in file: there (Staging's, opens every test site; written $(date -u -r $K/staging-sso.txt '+%d %b %H:%M') UTC; not tried)" || { echo "sign-in file: MISSING, ask for a sign-in at https://app.staging.shopview.com"; bad=1; }
  n=$(cd $E/../../bill-to/e2e && BT_APP=https://$T.qa.shopview.com npx playwright test -c $E/playwright.config.ts --list tests/182-sv15114 2>&1 | grep -c '› SV-15114'); [ "$n" = $NEED ] && echo "spec: $n tests (34 checks + the set-up)" || { echo "spec: $n tests listed, $NEED expected"; bad=1; }
  j=$(mktemp -d); B=$(cd $E/../../bill-to/e2e && pwd); echo "{\"extends\":\"$B/tsconfig.json\",\"compilerOptions\":{\"baseUrl\":\"$B\",\"typeRoots\":[\"$B/node_modules/@types\"],\"paths\":{\"*\":[\"./node_modules/*\"]}},\"include\":[],\"files\":[\"$(cd $E && pwd)/tests/182-sv15114.spec.ts\"]}" > $j/tsconfig.json; if (cd $B && npx tsc -p $j/tsconfig.json) | grep -a error; then bad=1; else echo "types: right"; fi; rm -r "$j"
  [ $bad = 0 ] && echo "READY, nothing started" ; exit $bad; fi
W=${1:-both}; L=${2:-2}; C=$3
[ "$W" = side ] && exec /usr/bin/python3 $S/sv15114_side.py
case $W in both|after|before|staging) ;; *) echo "both, after, before, staging, side or --check"; exit 2;; esac
[ -s $K/staging-sso.txt ] || { echo "no sign-in file"; exit 1; }; mkdir -p $O
one() { # <site> <phase> <folder>: the set-up alone, then the checks in lanes; a whole run starts with an empty folder (the older one is kept), chosen checks are added to it
  local F=$3; export ST_PHASE=$2 ST15114_OUT=$O/$F ST_WORKPLACE="$([ $1 = staging ] && echo 'Heavy Duty' || echo 'South Dallas')"; [ -z "$C" ] && [ -d $O/$F ] && mv $O/$F $O/$F-$(date -u -r $O/$F +%m%d%H%M%S)
  if [ $1 != staging ]; then install -m 600 $K/staging-sso.txt $K/$1-sso.txt; # 29 Dec: the login page goes to Google now, so wake_branch.mjs never sees its Admin button; the site is up when it answers the sign-in
    local i; for i in 1 2 3 4; do python3 $S/../../testing-tools/signin_alive.py $1 | tee /dev/stderr | grep -q ALIVE && break; node $S/../../testing-tools/wake_branch.mjs $1 2 > /dev/null 2>&1; done; [ $i = 4 ] && ! python3 $S/../../testing-tools/signin_alive.py $1 | grep -q ALIVE && { echo "$1 did not wake up"; return 1; }; fi
  ST_LIMIT=900 $E/run.sh $1 $T-$F-setup tests/182-sv15114.spec.ts -g "SV-15114 set-up"; grep -a 'SET-UP' /tmp/claude-0/st-$T-$F-setup.log; grep -aq '1 passed' /tmp/claude-0/st-$T-$F-setup.log || { echo "$1: the set-up did not pass, see /tmp/claude-0/st-$T-$F-setup.log"; return 1; }
  local g="SV-15114 check $([ -n "$C" ] && echo "($(echo $C | tr ' ' '|')):" || echo '\d+:')"; ST_LIMIT=14400 $E/run.sh $1 $T-$F tests/182-sv15114.spec.ts -g "$g" --workers=$L --fully-parallel; echo "$1 ($2): $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' /tmp/claude-0/st-$T-$F.log | tr '\n' ' ')"; }
[ $W = staging ] && { one staging after staging-after; SIDE_OUT=$O/side-staging /usr/bin/python3 $S/sv15114_side.py $O/before $O/staging-after > $O/side-staging.txt; r=$?; NOPICS=1 SIDE_OUT=$O/side-two /usr/bin/python3 $S/sv15114_side.py $O/after $O/staging-after > $O/side-two-sites.txt; tail -7 $O/side-staging.txt; echo "$T staging done $(date -u +%H:%M), $O/side-staging.txt (before and after on Staging), $O/side-two-sites.txt (ticket's site and Staging)" | tee -a $LOG; exit $r; }
[ $W != after ] && { (one staging before before) & }; [ $W != before ] && { (one $T after after) & }; wait
/usr/bin/python3 $S/sv15114_side.py > $O/side.txt; r=$?; tail -7 $O/side.txt; echo "$T $W done $(date -u +%H:%M), all claims side by side: $O/side.txt" | tee -a $LOG; exit $r
