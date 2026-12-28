#!/bin/bash
# tick.sh — one look at the round: which lists have run, what differs, what the poster could not post, load; and fresh page data
cd "$(dirname "$0")/../.."; date -u +%H:%M; for l in main solo design noengine; do echo "$l: $(python3 stg/repeat-1229/r29.py $l | cut -c1-500 | sed -E 's/no result ([0-9]+) \[.*\] \{/no result \1 {/')"; done
grep -v "Counter" /tmp/claude-0/shipto/post-r29.last | cut -c1-220 | head -12; tail -2 /tmp/claude-0/shipto.status; uptime; grep -l "sso_required\|signed out" $(ls -t /tmp/claude-0/st-g*.log | head -8) 2>/dev/null | head -3; bash report/repeat/refresh.sh
