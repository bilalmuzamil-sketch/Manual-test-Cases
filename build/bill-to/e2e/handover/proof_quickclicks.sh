#!/bin/bash
# proof_quickclicks.sh — 20 Dec 2026 (QA lead "A", W14): the four quick-click tests added to the hand-over set, proved like the rest —
# two whole-file runs without a screen, then two on screen (Xvfb), one after another, with the hand-over config.
cd "$(dirname "$0")/.."
for p in qc1:- qc2:- qc3:headed qc4:headed; do handover/proof.sh ${p%%:*} ${p##*:} tests/25-quick-clicks-after-bill-to-change.spec.ts; done
echo "PROOF-QC ALL-DONE $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
