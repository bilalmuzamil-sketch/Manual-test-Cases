#!/bin/bash
# post.sh — writes the results of round r35 into run 70, apart from run.sh and strictly one after another (three at once lost lines of the record on 29 Dec, L1022): a second post.sh waits until the first has ended. Every step asks for its own word; without one it only prints this help.
# prepare    once, before the first post: saves the state of run 70, makes the r35 scripts in run70/
# auto       every finished test whose lines are all proved by the screen or judged in run70/judged-r35.json (sections 13 and 20 apart); may be repeated at any time
# auto-loop  the same every 8 minutes until "AGAIN35 DONE" and once more after it
# design     after the pictures were looked at (tiles_design.py): fills judged-r35.json for the design tests
# qb         after "QB35 DONE": fills in what QuickBooks showed. Then LOOK at the pictures, then: qb-post
# hand       after "PART B 35 DONE": makes the pairs and the texts of the tests written by hand. Then LOOK, then: hand-post
# compare    at the end: is every older result still there
D=$(cd "$(dirname "$0")" && pwd); R=$D/../../run70; L=/tmp/claude-0/shipto; RES=$L/r35-results; export ST_SITE=staging ST_ROUND=r35; cd $R
case "$1" in prepare|auto|auto-loop|design|qb|qb-post|hand|hand-post|compare) ;; *) sed -n '2,10p' $D/post.sh; exit 2;; esac
[ -f $L/r35.start ] || { echo "round r35 has not started, nothing to post"; exit 1; }
exec 8> $L/r35-post.lock; flock 8
[ "$1" = prepare ] || [ -f $L/snap-70-before-r35.json ] || { echo "first: post.sh prepare"; exit 1; }
sec() { python3 -c "
import json, glob, os, sys
W = {i for v in json.load(open('$D/lists.json'))['groups'].values() for i in v['tests']}
print(','.join(c['id'] for c in json.load(open('../e2e/cases/$1.json')) if c['id'] in W))"; }
one() { ids=$(sec $1); [ -z "$ids" ] || nice -n 10 python3 post_run70.py $1 --only $ids 2>&1 | sed "s/^/$1 /" | tee -a $L/post-r35.log; }
auto() { for s in $(ls ../e2e/cases | grep -oE '^[0-9]+' | sort -u | grep -vE '^(9[0-9]|13|20)$'); do one $s; done; echo "POST r35 $(date -u +%H:%M) $(python3 -c "import json,os;p='$RES/posted-r35.json';print(len(json.load(open(p))) if os.path.exists(p) else 0)") posted" | tee -a $L.status; }
case "$1" in
  prepare) [ -f $L/snap-70-before-r35.json ] || python3 run70_snapshot.py $L/snap-70-before-r35.json | tail -1; mkdir -p $RES; [ -f judged-r35.json ] || echo '{}' > judged-r35.json; python3 $D/make_post.py;;
  auto) auto;;
  auto-loop) until grep -q "AGAIN35 DONE" $L.status; do auto; sleep 480; done; auto;;
  design) /usr/bin/python3 judge_design_r35.py;;
  qb) /usr/bin/python3 qb_fill_r35.py; /usr/bin/python3 release_day_r35.py;;
  qb-post) for s in 13 19 20; do one $s; done;;
  hand) /usr/bin/python3 r35_pairs.py && /usr/bin/python3 r35_hand.py;;
  hand-post) for f in hand/r35-*.json; do python3 post_hand.py $f; done;;
  compare) python3 run70_snapshot.py $L/snap-70-after-r35.json --compare $L/snap-70-before-r35.json;;
esac
