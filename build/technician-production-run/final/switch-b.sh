#!/bin/bash
# switch-b.sh — 10008803 and 10008809 in the shops 2b and 8b (set-up of 1 Jan 2027): waits for "on", makes today's records, runs both tests side by side, which wait for "off" and "on again" by themselves. Start again when it ends with "not turned on in time".
cd "$(dirname "$0")/.."; . /tmp/claude-0/tp/final/final1/env; export TP_ROUND=r0101 SFX=b
SW=2b,8b SW_WAIT=${1:-110} TP_LIMIT=100000 final/lane.sh sw-waiton tests/217-sw-wait-on.spec.ts || { echo "NOT ON YET, start it again"; exit 1; }
echo "ON at $(date -u)"; SW=2b TP_LIMIT=400 final/lane.sh sw-data2b tests/131-sw-data.spec.ts & SW=8b TP_LIMIT=400 final/lane.sh sw-data8b tests/131-sw-data.spec.ts & wait
TP_LIMIT=40000 TOGETHER=1 SW_WAIT=600 TP_IDS=10008803,10008809 final/lane.sh sw-c tests/132-sw-run.spec.ts; tail -n 4 /tmp/claude-0/tp/final/r0101/status
