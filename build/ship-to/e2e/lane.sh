#!/bin/bash
# lane.sh — one lane: for each section, run every test not fully verified yet (rerun.sh). Usage: ./lane.sh <tag> <section> [<section>…]
T=$1; shift; H=$(cd "$(dirname "$0")" && pwd); for s in "$@"; do "$H/rerun.sh" $s $T; done; echo "LANE $T [$*] done $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
