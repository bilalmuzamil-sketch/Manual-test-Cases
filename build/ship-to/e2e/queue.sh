#!/bin/bash
# queue.sh — start lanes one after another, never more than N at once. Usage: ./queue.sh <max> "<section> <tag> <ids>" "SOLO <section> <tag> <ids>" … (SOLO waits until nothing else runs, and blocks the rest while it runs)
M=$1; shift; H=$(cd "$(dirname "$0")" && pwd); n() { pgrep -fc "[r]un.sh sv13430"; }
for j in "$@"; do set -- $j; if [ "$1" = SOLO ]; then shift; while [ "$(n)" -gt 0 ]; do sleep 3; done; ST_SOLO=1 bash "$H/rerun.sh" "$1" "$2" "$3" >/dev/null 2>&1; continue; fi
 while [ "$(n)" -ge "$M" ]; do sleep 3; done; bash "$H/rerun.sh" "$1" "$2" "$3" >/dev/null 2>&1 & sleep 5; done; wait; echo "ST-queue done $(date +%H:%M)" >> /tmp/claude-0/shipto.status
