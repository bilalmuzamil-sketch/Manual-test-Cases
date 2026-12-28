#!/bin/bash
# rebuild_after.sh <run> — the moment that run ends (while the left-over taxes are cleared) the full package is built again, so the next run has every repair
cd "$(dirname "$0")"; S=/tmp/claude-0/shipto.status; until grep -q "PW-$1 done" $S; do sleep 2; done; echo "REBUILT $(python3 make_handover.py | tail -1) $(date -u +%H:%M)" >> $S; (cd ../playwright && node_modules/.bin/tsc --noEmit) || echo "REBUILT package does NOT compile" >> $S
