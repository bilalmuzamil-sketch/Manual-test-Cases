#!/bin/bash
# lane.sh <name> <spec> — one browser of the repeat on Staging. Site and sign-in are parameters: TP_APP (default https://app.staging.shopview.com), TP_SSO (file, default /tmp/qa-cookies/staging-sso.txt). Else like final/lane.sh, with the scripts of e2e-stg/ (mirror.py).
export TP_ROUND=${TP_ROUND:-staging2}; R=/tmp/claude-0/tp/final/$TP_ROUND; mkdir -p $R/out $R/logs; NAME=$1-$(date -u +%H%M%S); shift; HERE="$(cd "$(dirname "$0")" && pwd)"; SSO=${TP_SSO:-/tmp/qa-cookies/staging-sso.txt}
export BT_APP=${TP_APP:-https://app.staging.shopview.com} BT_SSO=$(cut -d= -f2 "$SSO") BT_DPR=2 BT_STEPSHOTS=1 BT_VW=1700 BT_VH=1000 TZ=${TP_TZ:-America/Los_Angeles} BT_WORKPLACE="${BT_WORKPLACE:-TP Main}"
cd "$HERE/../../../bill-to/e2e" || exit 2; echo "$(date -u +%H:%M:%S) start $NAME" >> $R/status
timeout ${TP_LIMIT:-7200} npx playwright test -c ../../technician-production-run/e2e-stg/playwright.config.ts --trace off --output=$R/out/$NAME --reporter=line "$@" > $R/logs/$NAME.log 2>&1; C=$?
echo "$(date -u +%H:%M:%S) end $NAME code $C $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' $R/logs/$NAME.log | tail -4 | tr '\n' ' ')" >> $R/status; exit $C
