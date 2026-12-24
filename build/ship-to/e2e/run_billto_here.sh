#!/bin/bash
# run_billto_here.sh — run named Bill To tests (build/bill-to/e2e) on the Ship To test site, which carries Bill To too (Staging needs its own sign-in). Usage: ./run_billto_here.sh <run-name> "<id|id>"
export BT_APP=https://sv13430.qa.shopview.com BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/sv13430-sso.txt) BT_DPR=2 BT_STEPSHOTS=1 BT_WORKPLACE="${ST_WORKPLACE:-South Dallas}"
cd "$(dirname "$0")/../../bill-to/e2e" || exit 2
timeout ${ST_LIMIT:-900} npx playwright test --trace off --output=/tmp/claude-0/out/bt-$1 --reporter=line --timeout 300000 -g "@c($2)" > /tmp/claude-0/bt-$1.log 2>&1
echo "bt-$1 done $(date -u +%H:%M) $(grep -aoE '[0-9]+ (passed|failed|skipped|did not run)' /tmp/claude-0/bt-$1.log | tr '\n' ' ')" >> /tmp/claude-0/shipto.status
