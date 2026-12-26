#!/bin/bash
# run.sh <name> <spec> [-g ...] — one lane on the Technician Production QA site. Env: TP_IDS (tests), TP_LOC (location name), TP_TZ (its time zone; the browser uses the same one).
NAME=$1-$(date +%H%M%S)$RANDOM; shift; HERE="$(cd "$(dirname "$0")" && pwd)"; SITE=${TP_SITE:-sv13755}; case $SITE in staging) export BT_APP=https://app.staging.shopview.com;; *) export BT_APP=https://$SITE.qa.shopview.com;; esac
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/$SITE-sso.txt) BT_DPR=2 BT_STEPSHOTS=1 BT_VW=${BT_VW:-1700} BT_VH=${BT_VH:-1000} TZ=${TP_TZ:-America/Los_Angeles}; [ -n "$TP_LOC" ] && export BT_WORKPLACE="$TP_LOC"
cd "$HERE/../../bill-to/e2e" || exit 2; mkdir -p /tmp/claude-0/out; echo "TP-$NAME-START $(date -u +%H:%M)" >> /tmp/claude-0/tp.status
timeout ${TP_LIMIT:-7200} npx playwright test -c "$HERE/playwright.config.ts" --trace off --output=/tmp/claude-0/out/tp-$NAME --reporter=line "$@" > /tmp/claude-0/tp-$NAME.log 2>&1
echo "tp-$NAME done $(date -u +%H:%M) $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' /tmp/claude-0/tp-$NAME.log | tr '\n' ' ')" >> /tmp/claude-0/tp.status
