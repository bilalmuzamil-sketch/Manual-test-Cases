#!/bin/bash
# Bill To on STAGING — queue 35 (17 Dec): the 40 design tests in SOFT mode (BT_SOFT=1: every check recorded, every step pictured) in 4 resumable chunks (a session restart killed the single 36-test run twice).
# Each chunk writes "stg35-chunkN done" to stg.status; re-running this script skips finished chunks.
cd /home/user/Manual-test-Cases/build/bill-to/e2e
export BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Lethbridge" BT_DPR=2 BT_API_CHANGELOG=/tmp/claude-0/bt-docs/changelog.md BT_STEPSHOTS=1 BT_SOFT=1
source /tmp/claude-0/portal-stg-run.env
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt)
IDS=(10005355 10005356 10005358 10005359 10005360 10005363 10005365 10005366 10005367 10005369 10005370 10005371 10005374 10005377 10005378 10005379 10005380 10005382 10005386 10005390 10005391 10005397 10005399 10005403 10005405 10005406 10005408 10005412 10005413 10005414 10005415 10005419 10005425 10005427 10005429 10005430 10005482 10005483 10005523 10005525)
for n in 1 2 3 4; do grep -q "stg35-chunk$n done" /tmp/claude-0/stg.status && continue
  G=$(printf '%s\n' "${IDS[@]:$(( (n-1)*10 )):10}" | sed 's/^/@c/' | paste -sd'|')
  echo "STG35-CHUNK$n-START $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
  timeout 2400 npx playwright test tests/24-design.spec.ts --grep "$G" --workers=1 --retries=0 --output=/tmp/claude-0/out/stg35-c$n --reporter=line > /tmp/claude-0/q-stg35-c$n.log 2>&1
  echo "stg35-chunk$n done $(date -u +%H:%M)  $(grep -aoE '[0-9]+ (passed|failed|did not run)' /tmp/claude-0/q-stg35-c$n.log | tr '\n' ' ')" >> /tmp/claude-0/stg.status
done
