#!/bin/bash
# post_all.sh — post the verified Staging results of the given sections one after another (no time limit; run with nohup). Usage: ./post_all.sh 05 06 07
cd "$(dirname "$0")/.."; export ST_SITE=staging ST_BUILD=${ST_BUILD:-v26.52.3-96e24f7}
for s in "$@"; do python3 run70/post_run70.py $s 2>&1 | grep -v "waits for" | tail -3 | cut -c1-300; echo "POSTED $s $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status; done
