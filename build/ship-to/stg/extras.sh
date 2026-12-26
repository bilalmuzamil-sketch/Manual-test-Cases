#!/bin/bash
# extras.sh — the extra checks of Stefan's list, one after another on two lanes. Usage: ./extras.sh "<s7 s9 …>" <tag> <location>
cd "$(dirname "$0")/../e2e"; for k in $1; do ST_WORKPLACE="$3" ST_LIMIT=300 ./run.sh staging stf-$k$2 tests/100-stefan-list.spec.ts -g "$k\$"; done; echo "EXTRAS $1 DONE" >> /tmp/claude-0/shipto.status
