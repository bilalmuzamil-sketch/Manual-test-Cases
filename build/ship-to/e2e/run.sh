#!/bin/bash
# run.sh — run Ship To specs. Usage: ./run.sh <site: sv13430|qb1|staging|prod> <run-name> [playwright args…]
# Sign-in: /tmp/qa-cookies/<site>-sso.txt (sv_sso_session=<value>, chmod 600, never committed). Status lines: /tmp/claude-0/shipto.status
SITE=$1; NAME=$2; shift 2; HERE="$(cd "$(dirname "$0")" && pwd)"
case $SITE in prod) export BT_APP=https://app.shopview.com BT_USER="$(cat /tmp/shopview/prod-user.txt)" BT_PASS="$(cat /tmp/shopview/prod-pass.txt)";; staging) export BT_APP=https://app.staging.shopview.com;; *) export BT_APP=https://$SITE.qa.shopview.com;; esac
[ $SITE = qb1 ] && export BT_API=sv13430api.qa.shopview.com   # qb1 is a second front door to sv13430's own API and data (read from its served code, 23 Dec 2026)
[ $SITE = prod ] || export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/$SITE-sso.txt); export BT_DPR=2 BT_STEPSHOTS=1
[ -n "$ST_WORKPLACE" ] && export BT_WORKPLACE="$ST_WORKPLACE"
[ "$ST_WORKPLACE" = "ZZAUTOTEST Ship To No Tax" ] && export BT_WORKPLACE="ZZAUTOTEST Ship To No Tax|ZZAUTOTEST Remit Elsewhere"   # renamed 23 Dec so a check for "no Ship To shown" does not read the location's own name
cd "$HERE/../../bill-to/e2e" || exit 2; mkdir -p /tmp/claude-0/out
echo "ST-$NAME-START $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
timeout ${ST_LIMIT:-7200} npx playwright test -c "$HERE/playwright.config.ts" --trace off --output=/tmp/claude-0/out/st-$NAME --reporter=line "$@" > /tmp/claude-0/st-$NAME.log 2>&1
echo "st-$NAME done $(date -u +%H:%M) $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' /tmp/claude-0/st-$NAME.log | tr '\n' ' ')" >> /tmp/claude-0/shipto.status
