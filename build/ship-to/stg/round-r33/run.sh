#!/bin/bash
# run.sh — 29 Dec 2026: Staging got v26.52.5-15cfb97 after the whole Ship To run passed on -c960de8. Every test of run 70 that the new version can touch (lists.json, PLAN.md) runs once more, before the release. Posts nothing: post.sh does that, one at a time. State "AGAIN33 DONE"
# Usage: ./run.sh [browsers, default 2] | ./run.sh --check (only lists, opens nothing) | ./run.sh --putback (settings back after a stop). ONLY="print credit" = only these groups. NOQB=1 = everything except the QuickBooks lanes. Stop: touch /tmp/claude-0/shipto/r33/stop (what runs ends, nothing new starts); the same command goes on where it stopped.
D=$(cd "$(dirname "$0")" && pwd); X=$D/../../e2e; Q=$D/../../../testing-tools/qbo; L=/tmp/claude-0/shipto/r33; O=/tmp/claude-0/qbo/out; ST=/tmp/claude-0/shipto.status; export VER=${VER:-16c3ca9} ONLY
export ST_LITERAL=1 SITE=staging WHY_NOW="again on the newest Staging version, because on the evening of 29 Dec the server of Staging still ran older code"; say() { echo "$1 $(date -u +%H:%M)" >> $ST; }; ids() { python3 $D/plan.py ids $1; }
case "$1" in --check) exec python3 $D/plan.py check $2;; esac
mkdir -p $L; cd $X
rel() { for c in $(ids $1); do SECT=20 ST_REL=1 ST_STAMP=none ST_T=480000 ./run.sh staging grel33$c tests/run.spec.ts -g "@c$c"; done; }
rep() { for k in 1 2 3; do (cd $Q; timeout 240 node rep.mjs "$1" 2>&1 | grep REPORT | cut -c1-300); [ -s $O/rep-$1.json ] && [ $O/rep-$1.json -nt $L/us.start ] && break; done; }
US() { grep -q "^US$" $L/done && return; export ST_WORKPLACE="Las Goku"; touch $L/us.start; sleep 1; MODE=set ./run.sh staging q33map tests/101-qb-us-map.spec.ts; MODE=set TAX="GST" ./run.sh staging q33tax tests/102-location-tax.spec.ts
  (cd $Q && timeout 120 node company.mjs "QA 2 US"); rep sg33-0; prev=0
  for c in 10005767 10005768 10007902 10007835; do   # the tax report before and after each: no other US invoice may come between
    [ $c = 10007902 ] && export ST_USRATE="California Dept rate" || unset ST_USRATE; [ $c = 10007835 ] && { rep sg33-7835prev; prev=7835prev; }
    LANES=1 ./lanes_new_tester.sh "qr33$c" "$c"; for k in 1 2 3 4 5 6; do rm -f $O/rep-sg33-$c.json; rep sg33-$c; cmp -s $O/rep-sg33-$c.json $O/rep-sg33-$prev.json || break; sleep 15; done; prev=$c
  done; unset ST_USRATE; say "QBREP33 DONE"; LANES=1 ./lanes_new_tester.sh q33us "$(ids us)"; rel us_old
  MODE=empty ./run.sh staging q33mapback tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q33taxback tests/102-location-tax.spec.ts; echo US >> $L/done; say "US33 DONE"; }
CA() { grep -q "^CA$" $L/done && return; export ST_WORKPLACE="Heavy Duty"; LANES=1 ./lanes_new_tester.sh q33ca "$(ids ca)"; rel ca_old; echo CA >> $L/done; say "CA33 DONE"; }
RD() { for c in 10005776 10005786 10005789 10005790 10005797; do grep -q "^$c$" $L/done && continue; BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="Heavy Duty" ./run.sh staging rd33$c tests/82-release-day.spec.ts -g $c; tail -4 /tmp/claude-0/st-rd33$c.log | grep -q "1 passed" && echo $c >> $L/done; done; }
PT() { grep -q "^PT$" $L/done && return; ST_WORKPLACE="Heavy Duty" ./run.sh staging portal33 tests/14-portal-run.spec.ts; ST_WORKPLACE= SECT=13 ./run.sh staging g13r315769 tests/run.spec.ts -g "@c10005769"; tail -4 /tmp/claude-0/st-portal33.log | grep -q "2 passed" && echo PT >> $L/done; }
SP() { grep -q "^SP$" $L/done && return; MODE=empty ./run.sh staging r33spareA tests/118-no-tax-location.spec.ts; SECT=09 ST_WORKPLACE="ZZAUTOTEST Spare Location" ./run.sh staging g09r33x tests/run.spec.ts -g "@c10005906"; MODE=back ./run.sh staging r33spareB tests/118-no-tax-location.spec.ts; tail -4 /tmp/claude-0/st-g09r33x.log | grep -q "1 passed" && echo SP >> $L/done; }
solo() { LANES=1 ./lanes_new_tester.sh s33 "$(ids solo)"   # tests that switch a company setting (older invoice layout, review), one after another
  if python3 $D/plan.py ids last | grep -q 10005785 && ! grep -q "^10005785$" $L/done; then BT_CANNED_LINE=5fd21946-4da4-43b6-9331-cf7df66c3032 MODE=check ST_WORKPLACE="Heavy Duty" ./run.sh staging rd3110005785 tests/82-release-day.spec.ts -g 10005785; ./run.sh staging sw33 tests/112-legacy-switch.spec.ts; echo 10005785 >> $L/done; fi; }
pool() { python3 $D/plan.py pool $1 | { [ -n "$NOQB" ] && grep -vE "^C (US|CA)$" || cat; } > $L/pool-$1.txt; xargs -a $L/pool-$1.txt -d '\n' -r -P $2 -I{} $D/run.sh --job "{}"; }
case "$1" in
  --job) [ -f $L/stop ] && exit; read -r k a b <<< "$2"; case $k in C) $a > $L/$a.log 2>&1;; T) sleep $((RANDOM % 6)); LANES=1 ./lanes_new_tester.sh $a "${b//,/ }" > $L/$a.log 2>&1;; esac; exit 0;;
  --putback) (export ST_WORKPLACE="Las Goku"; MODE=empty ./run.sh staging q33mapback tests/101-qb-us-map.spec.ts; MODE=back ./run.sh staging q33taxback tests/102-location-tax.spec.ts); MODE=back ./run.sh staging r33spareB tests/118-no-tax-location.spec.ts; ./run.sh staging sw33 tests/112-legacy-switch.spec.ts; tail -4 $ST; exit;;
  ''|[1-6]) N=${1:-2};; *) echo "not known: $1 (see the top of this file)"; exit 2;;
esac
exec 9> $L/lock; flock -n 9 || { echo "round r33 is running already"; exit 1; }
python3 $D/plan.py check || exit 1; $X/typecheck.sh || exit 1
v=$(curl -s -m 20 https://app.staging.shopview.com/ | grep -oE 'v[0-9]+\.[0-9.]+-[0-9a-f]+' | head -1); a=$(curl -s -o /dev/null -w '%{http_code}' -m 20 -H "Cookie: sv_sso_session=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)" https://api.staging.shopview.com/api/quick-login/users); echo "Staging $v, sign-in $a"
case "$v" in *$VER*) ;; *) echo "Staging does not show $VER: first look at what changed since, then start with VER=<end of the version>"; exit 1;; esac; [ "$a" = 200 ] || exit 1
QB=; case " ${ONLY:-quickbooks} " in *" quickbooks "*) [ -z "$NOQB" ] && QB=1;; esac
[ -z "$QB" ] || bash $Q/alive.sh | grep -q =alive || { echo "QuickBooks is signed out: sign in first, or start with NOQB=1 and later again without it"; exit 1; }
if [ ! -f /tmp/claude-0/shipto/r33.start ]; then   # what the last round left stays: the files that every round writes again are copied first
  mkdir -p $L/keep; cp -rp $O $L/keep/qbo-out; cp -rp /tmp/claude-0/shipto/rd/after $L/keep/rd-after; cp -rp /tmp/claude-0/shipto/portal $L/keep/portal; cp -p $D/../qb-prepared-staging.json $D/../qb-credits-staging.json $L/keep/; date +%s > /tmp/claude-0/shipto/r33.start
fi
rm -f $L/stop; touch $L/done; say "ROUND r33 STARTED with $N browsers"
[ -n "$QB" ] && ! grep -q "QB33 DONE" $ST && ! pgrep -f "round-r33/qb.sh" > /dev/null && { nohup $D/qb.sh > $L/qb.out 2>&1 < /dev/null 9>&- & }
pool first $N; [ -f $L/stop ] && { say "R33 STOPPED"; exit; }; say "PART A 33 DONE"
if [ $N = 1 ]; then solo > $L/solo.log 2>&1; pool second 1; else solo > $L/solo.log 2>&1 & pool second $((N - 1)); wait $!; fi; say "PART B 33 DONE"
echo "AGAIN33 DONE $(date -u +%H:%M) without a result: $(python3 $D/plan.py open)" | tee -a $ST
