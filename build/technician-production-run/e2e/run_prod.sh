#!/bin/bash
# run_prod.sh <name> <spec> — one Technician Production script on PRODUCTION (app.shopview.com) with the test account in /tmp/shopview (never committed).
NAME=$1-$(date +%H%M%S)$RANDOM; shift; HERE="$(cd "$(dirname "$0")" && pwd)"; export BT_APP=https://app.shopview.com BT_USER="$(cat /tmp/shopview/prod-user.txt)" BT_PASS="$(cat /tmp/shopview/prod-pass.txt)" BT_DPR=2 BT_STEPSHOTS=1 BT_VW=${BT_VW:-1700} BT_VH=${BT_VH:-1000}
cd "$HERE/../../bill-to/e2e" || exit 2; timeout ${TP_LIMIT:-600} npx playwright test -c "$HERE/playwright.config.ts" --trace off --output=/tmp/claude-0/out/tpp-$NAME --reporter=line "$@" > /tmp/claude-0/tpp-$NAME.log 2>&1; echo "/tmp/claude-0/tpp-$NAME.log"
