#!/bin/bash
# lane.sh <name> <spec> — one browser on Staging, signed in as Admin at Staging Heavy Duty - 9919, clock America/Edmonton. Env: SNAP_DIR, SNAP_ONLY, SNAP_WHEN. Log in /tmp/claude-0/tp/stg/logs.
N=$1-$(date -u +%H%M%S); shift; H="$(cd "$(dirname "$0")" && pwd)"; L=/tmp/claude-0/tp/stg/logs; mkdir -p $L; export BT_APP=${BT_APP:-https://app.staging.shopview.com}
case $BT_APP in *staging*) export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt);; *) export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/sv13755-sso.txt);; esac
export BT_DPR=${BT_DPR:-1} BT_VW=${BT_VW:-1700} BT_VH=${BT_VH:-1000} TZ=${TP_TZ:-America/Edmonton} BT_WORKPLACE="${BT_WORKPLACE:-Staging Heavy Duty - 9919}"
cd "$H/../../bill-to/e2e" || exit 2; timeout ${TP_LIMIT:-3000} npx playwright test -c ../../technician-production-run/staging/e2e/playwright.config.ts --trace off --output=${OUT:-/tmp/claude-0/tp/stg/pw}/$N --reporter=line "$@" > $L/$N.log 2>&1; C=$?; echo "$(date -u +%H:%M:%S) $N code $C" >> $L/status; exit $C
