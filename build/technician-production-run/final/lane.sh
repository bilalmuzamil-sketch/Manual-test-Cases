#!/bin/bash
# lane.sh <name> <spec> — one browser of the final round (TP_ROUND, default final1). Env: TP_IDS, TP_MAKE, TP_DAY, TP_TZ (zone of location and browser), BT_WORKPLACE (start location). Results in /tmp/claude-0/tp/final/<round>/out/<name>, log beside it, one line in status.
case "$1" in re-*) export TP_STAND=1; unset TP_AS TP_AS_NAME;; esac   # second tries work as our own administrator who sees every standing location (e2e/stand.ts)
export TP_ROUND=${TP_ROUND:-final1}; R=/tmp/claude-0/tp/final/$TP_ROUND; mkdir -p $R/out $R/logs; NAME=$1-$(date -u +%H%M%S); shift; HERE="$(cd "$(dirname "$0")" && pwd)"
export BT_APP=https://sv13755.qa.shopview.com BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/sv13755-sso.txt) BT_DPR=2 BT_STEPSHOTS=1 BT_VW=1700 BT_VH=1000 TZ=${TP_TZ:-America/Los_Angeles} BT_WORKPLACE="${BT_WORKPLACE:-TP Main}"
[ "$BT_WORKPLACE" = "TP Main" ] && BT_WORKPLACE="TP Main|TP Location-A|TP S5|TP S8"   # 31 Dec 2026: the administrator's list holds 100 places, and TP Main can drop out of it when new ones are added
[ -n "$TP_STAND" ] && BT_WORKPLACE="TP Location-A|TP X2|TP D3|TP S5"   # the first sign-in only has to land somewhere: the test then works as our own administrator
cd "$HERE/../../bill-to/e2e" || exit 2; echo "$(date -u +%H:%M:%S) start $NAME" >> $R/status
timeout ${TP_LIMIT:-7200} npx playwright test -c ../../technician-production-run/e2e/playwright.config.ts --trace off --output=$R/out/$NAME --reporter=line "$@" > $R/logs/$NAME.log 2>&1; C=$?
echo "$(date -u +%H:%M:%S) end $NAME code $C $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' $R/logs/$NAME.log | tail -4 | tr '\n' ' ')" >> $R/status; exit $C
