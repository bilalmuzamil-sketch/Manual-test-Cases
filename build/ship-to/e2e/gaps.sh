#!/bin/bash
# gaps.sh — what the engine cannot yet follow or check, for the given sections. Usage: ./gaps.sh 01,02
cd "$(dirname "$0")/../../bill-to/e2e" && SECT=$1 timeout 60 npx playwright test -c ../../ship-to/e2e/playwright.config.ts --trace off --output=/tmp/claude-0/out/st-gaps --reporter=line tests/gaps.spec.ts 2>&1 | grep -aE "section|rror" ; wc -l /tmp/claude-0/shipto/gaps.txt
