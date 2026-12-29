#!/usr/bin/env bash
# Repeat earlier look-only walks on the site's current version, one after another. usage: sweep.sh <tag> "<probe args>"...
# Each walk's output: $OUT/sweep-<tag>-<n>.txt; the end line is "SWEEP END".
source /tmp/claude-0/s/251706331645/scratchpad/sbt/env.sh; set -a; . /tmp/techprod/alias.env; set +a
tag=$1; shift; i=0; : > "$OUT/sweep-$tag.txt"
for w in "$@"; do i=$((i+1)); set -- $w; { echo "=== $w"; timeout 100 node "$1.mjs" "${@:2}" 2>&1 | cut -c1-700; } >> "$OUT/sweep-$tag.txt"; done; echo "SWEEP END" >> "$OUT/sweep-$tag.txt"
