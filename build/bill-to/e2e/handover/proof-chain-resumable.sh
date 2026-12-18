#!/bin/bash
# 18 Dec 2026 01:05 — RESUMABLE: the container restarted twice (00:10, 00:56) and killed whole passes. The headed pass and h4 now run ONE FILE PER
# PART (headed-01 … headed-23, h4-01 …); a part whose JSON already exists is skipped, so after a restart just start this script again.
cd /home/user/Manual-test-Cases/build/bill-to/e2e
FILES="01 02 03 04 05 06 07 08 08b 09 10 11 12 13 14 15 16 17 18 19 20 22 23"
for P in headed h4; do for F in $FILES; do
  [ -s /tmp/claude-0/proof/$P-$F.json ] && continue
  if [ "$P" = headed ]; then handover/proof.sh $P-$F headed tests/$F-; else handover/proof.sh $P-$F - tests/$F-; fi
done; echo "proof-$P ALL PARTS done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status; done
echo "proof-chain9 done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
