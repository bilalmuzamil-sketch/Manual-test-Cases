#!/bin/bash
# proof.sh — 17 Dec 2026: one proof pass of the Mudassir hand-over set on Staging (our own runner; Mudassir uses `npm run handover`).
# Usage: handover/proof.sh <pass-name> [headed|-] [test files…]   e.g. h1, h2, h3, headed; extra args narrow the pass to those files.
# Run it detached (setsid nohup … &) — a full pass takes ~3–3.5 h (limit 5 h; 10000 s cut h1 and h2 short) and a tool time limit must not kill it. Raw results stay in /tmp (they can hold page text); the committed
# summary is handover/PROOF.md (proof_summary.py). Waits for any other Staging browser job first (one sign-in, one job at a time).
cd "$(dirname "$0")/.."
P=$1; H=$2; shift; [ $# -gt 0 ] && shift
while pgrep -f "playwright test" >/dev/null; do sleep 30; done
# 18 Dec 2026: the Staging sign-in has a known end (/tmp/qa-cookies/staging-sso.expires, epoch, written when a cookie is saved). Within 15 min of
# it, a part does not start: it waits until a DIFFERENT cookie is saved (and a new end written), so no part is burnt on a dead sign-in.
EXP=/tmp/qa-cookies/staging-sso.expires
if [ -s $EXP ] && [ $(( $(date +%s) + 900 )) -ge $(cat $EXP) ]; then
  OLD=$(md5sum < /tmp/qa-cookies/staging-sso.txt); echo "proof-$P WAITING for a new Staging sign-in $(date -u +%H:%M) (the saved one ends $(date -u -d @$(cat $EXP) +%H:%M))" >> /tmp/claude-0/stg.status
  while [ "$(md5sum < /tmp/qa-cookies/staging-sso.txt)" = "$OLD" ] || [ $(( $(date +%s) + 900 )) -ge $(cat $EXP) ]; do sleep 60; done
  echo "proof-$P new sign-in found $(date -u +%H:%M); starting" >> /tmp/claude-0/stg.status
fi
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md
source /tmp/claude-0/portal-stg-run.env; unset BT_ONEOFFS; export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
# The Public API tests (file 19) need the organisation key; on this machine it sits in /tmp/svapi/staging-key (never in the repo — Rule 82).
export BT_PUBLIC_API_KEY=${BT_PUBLIC_API_KEY:-$(cat /tmp/svapi/staging-key 2>/dev/null)}
mkdir -p /tmp/claude-0/proof; export PLAYWRIGHT_JSON_OUTPUT_FILE=/tmp/claude-0/proof/$P.json
echo "PROOF-$P-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
if [ "$H" = headed ]; then RUN="xvfb-run -a npx playwright test -c playwright.handover.config.ts --workers=1 --retries=0 --headed"; else RUN="npx playwright test -c playwright.handover.config.ts --workers=1 --retries=0"; fi
timeout 18000 $RUN --output=/tmp/claude-0/out/proof-$P --reporter=line,json "$@" > /tmp/claude-0/proof/$P.log 2>&1
# 18 Dec 2026 01:05: Staging answered the sign-in with HTTP 502 for a few minutes and a whole pass "failed" (83 of 84 at sign-in). A pass whose
# log shows a sign-in refusal is VOID — its results go to proof/void/ (kept, not counted) and the pass exits 3 so a chain can try it again.
if grep -aq "Could not sign in to" /tmp/claude-0/proof/$P.log; then mkdir -p /tmp/claude-0/proof/void; mv -f /tmp/claude-0/proof/$P.json /tmp/claude-0/proof/void/ 2>/dev/null; mv -f /tmp/claude-0/proof/$P.log /tmp/claude-0/proof/void/
  echo "proof-$P VOID $(date -u +%H:%M) — Staging refused the sign-in (see proof/void/$P.log); to be run again" >> /tmp/claude-0/stg.status; exit 3; fi
echo "proof-$P done $(date -u +%H:%M) $(grep -aoE '[0-9]+ (passed|failed|flaky|skipped|did not run)' /tmp/claude-0/proof/$P.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
python3 handover/proof_summary.py
