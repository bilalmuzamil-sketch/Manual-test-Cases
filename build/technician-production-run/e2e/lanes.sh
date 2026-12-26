#!/bin/bash
# lanes.sh <name> <how many lanes> <id,id,…> — each lane first makes the data of all its tests, then runs them (env TP_LOC, TP_TAG, TP_TZ as in run.sh); returns at once, progress in /tmp/claude-0/tp.status.
HERE="$(cd "$(dirname "$0")" && pwd)"; N=$2; IFS=, read -ra A <<< "$3"; for ((i=0;i<N;i++)); do L=""; for ((j=i;j<${#A[@]};j+=N)); do L="$L,${A[j]}"; done; [ -n "$L" ] && (export TP_IDS=${L#,}; TP_MAKE=1 "$HERE/run.sh" "$1$i.make" tests/10-run.spec.ts; sleep 31; "$HERE/run.sh" "$1$i" tests/10-run.spec.ts) > /dev/null 2>&1 & sleep 1; done
