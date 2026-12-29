#!/bin/bash
# prep.sh [staging2 | staging2-dry] — no site: makes the copies again (mirror.py), lets the scripts read every test (90-dry), makes the plan (94-plan) and the lists of tests to look at first. Used by the start, by every go-on and by the check.
HERE="$(cd "$(dirname "$0")" && pwd)"; RD=${1:-staging2}; case $RD in *-dry) D=-dry; python3 "$HERE/standin.py" || exit 1;; esac; python3 "$HERE/mirror.py" $RD || exit 1
R=/tmp/claude-0/tp/final/$RD; mkdir -p $R/logs; cd "$HERE/../../../bill-to/e2e" || exit 1; export TP_ROUND=$RD TZ=${TP_TZ:-America/Los_Angeles} BT_APP=https://app.staging.shopview.com; [ -n "$D" ] && export BT_SSO=x
for t in 90-dry 94-plan; do timeout 900 npx playwright test -c ../../technician-production-run/e2e-stg$D/playwright.config.ts --output=$R/pw --reporter=line tests/$t.spec.ts > $R/logs/prep-$t.log 2>&1 || { echo "PROBLEM $t: $(tail -5 $R/logs/prep-$t.log | cut -c1-300)"; exit 1; }; done
python3 - "$HERE" "$HERE/gen$D" <<'P'
import json, re, sys
H, G = sys.argv[1:]; O = json.load(open(H + '/not-on-staging.json')); p = json.load(open(G + '/plan.json')); late = {'10008610', '10006298', '10008604'}   # the number relation of 10008610 wants Location-A used more than B; the two others put invoices with old dates into our own locations: after everything that reads all locations
for q in p:
    if q['id'] in late: q['kind'] = 'waitdev'
json.dump(p, open(G + '/plan.json', 'w'), indent=0); own = re.findall(r"^  '(\d{8})':|(?<=, )'(\d{8})': (?:people|\{ \.\.\.special3)", open(H + '/special-all.ts').read(), re.M); json.dump(sorted({a or b for a, b in own} | set(O['look_first']) | set(O['words'])), open(G + '/look.json', 'w'))
P
