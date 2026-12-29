#!/bin/bash
# save_round.sh — while a round goes on: commits and pushes the result texts, the ledger and the record lists every 10 minutes (secret scan first), until "POST ROUND r30 DONE"
cd "$(dirname "$0")/../../.."; one() { cp /tmp/claude-0/shipto/r30-results/*.txt /tmp/claude-0/shipto/r30-results/posted-r30.json build/ship-to/run70/results/ 2>/dev/null; git add -- build/ship-to/run70/results build/ship-to/stg/*.json build/ship-to/run70/overnight-staging.json; git diff --cached --quiet && return; python3 build/testing-tools/scan_secrets.py --staged --quiet && git commit -qm "Ship To second full run: results saved

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FWbxRKg4riKCp3gpbbwYzA" -- build/ship-to/run70/results build/ship-to/stg build/ship-to/run70/overnight-staging.json && git push -q; }
while ! grep -q "POST ROUND r30 DONE" /tmp/claude-0/shipto.status; do sleep 600; one; done; one
