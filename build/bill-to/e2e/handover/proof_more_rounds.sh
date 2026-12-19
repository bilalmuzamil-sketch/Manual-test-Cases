#!/bin/bash
# proof_more_rounds.sh — 19 Dec 2026: proof_repair.sh stops after 2 rounds. This waits for it to finish ("proof-repair done" in stg.status),
# then runs rounds 3 and 4 with the same rule (only files still not "Ready to hand over"; parts headed4-/h7- then headed5-/h8-).
cd "$(dirname "$0")/.."   # proof_repair_rounds.sh = proof_repair.sh with ROUNDS (a copy, so the running proof_repair.sh is never edited mid-run)
# also waits for the one-off zz check that runs between the two (/tmp/claude-0/after-chain.sh) — only ONE Staging job at a time
until grep -q "proof-repair done" /tmp/claude-0/stg.status && { grep -q "zz-network exit" /tmp/claude-0/stg.status || ! pgrep -f after-chain.sh >/dev/null; } && ! pgrep -f "playwright test" >/dev/null; do sleep 60; done
echo "proof-more-rounds start $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
ROUNDS="3 4" bash handover/proof_repair_rounds.sh
echo "proof-more-rounds done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
