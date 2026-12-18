#!/bin/bash
# 18 Dec 2026 01:10 — RESUMABLE, ONE FILE PER PART; a part whose JSON exists is skipped, so after a container restart just start it again.
# A part that comes back VOID (Staging refused the sign-in, proof.sh exit 3) is tried again after 5 min, at most 4 times.
# Order: the rest of h3 (files 10–23; h3c was void), then headed (all files), then h4 (all files).
cd /home/user/Manual-test-Cases/build/bill-to/e2e
ALL="01 02 03 04 05 06 07 08 08b 09 10 11 12 13 14 15 16 17 18 19 20 22 23"; REST="10 11 12 13 14 15 16 17 18 19 20 22 23 08 08b"   # 08, 08b added 18 Dec 03:30: h3b had skipped them
run() { local P=$1 F=$2 H=$3; for t in 1 2 3 4; do [ -s /tmp/claude-0/proof/$P-$F.json ] && return; handover/proof.sh $P-$F $H tests/$F-; [ $? -ne 3 ] && return; sleep 300; done; }
for F in $REST; do run h3 $F -; done; echo "proof-h3 rest done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
for F in $ALL; do run headed $F headed; done; echo "proof-headed ALL PARTS done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
for F in $ALL; do run h4 $F -; done; echo "proof-h4 ALL PARTS done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
echo "proof-chain10 done $(date -u +%H:%M)" >> /tmp/claude-0/stg.status
# 18 Dec 2026: then re-run whole files until every test has a current pass in both ways (at most 2 rounds) — handover/proof_repair.sh
handover/proof_repair.sh
