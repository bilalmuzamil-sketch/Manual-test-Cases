#!/bin/bash
# proof.sh — 17 Dec 2026: one proof pass of the Mudassir hand-over set on Staging (our own runner; Mudassir uses `npm run handover`).
# Usage: handover/proof.sh <pass-name> [headed|-] [test files…]   e.g. h1, h2, h3, headed; extra args narrow the pass to those files.
# Run it detached (setsid nohup … &) — a full pass takes ~3–3.5 h (limit 5 h; 10000 s cut h1 and h2 short) and a tool time limit must not kill it. Raw results stay in /tmp (they can hold page text); the committed
# summary is handover/PROOF.md (proof_summary.py). Waits for any other Staging browser job first (one sign-in, one job at a time).
cd "$(dirname "$0")/.."
P=$1; H=$2; shift; [ $# -gt 0 ] && shift
while pgrep -f "playwright test" >/dev/null; do sleep 30; done
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; unset BT_ONEOFFS; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
# The Public API tests (file 19) need the organisation key; on this machine it sits in /tmp/svapi/staging-key (never in the repo — Rule 82).
export BT_PUBLIC_API_KEY=${BT_PUBLIC_API_KEY:-$(cat /tmp/svapi/staging-key 2>/dev/null)}
mkdir -p /tmp/claude-0/proof; export PLAYWRIGHT_JSON_OUTPUT_FILE=/tmp/claude-0/proof/$P.json
echo "PROOF-$P-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
if [ "$H" = headed ]; then RUN="xvfb-run -a npx playwright test -c playwright.handover.config.ts --workers=1 --retries=0 --headed"; else RUN="npx playwright test -c playwright.handover.config.ts --workers=1 --retries=0"; fi
timeout 18000 $RUN --output=/tmp/claude-0/out/proof-$P --reporter=line,json "$@" > /tmp/claude-0/proof/$P.log 2>&1
echo "proof-$P done $(date -u +%H:%M) $(grep -aoE '[0-9]+ (passed|failed|flaky|skipped|did not run)' /tmp/claude-0/proof/$P.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
python3 handover/proof_summary.py
