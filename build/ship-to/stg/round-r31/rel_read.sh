#!/bin/bash
# rel_read.sh — reads tonight's documents of the six before/after tests (section 20) in QuickBooks: customers' lists, then each document by its own address. Usage: rel_read.sh ca|us (nothing else may use the QuickBooks browser). Values: stg/release-day-<c>31/qb-before.json, pictures: /tmp/claude-0/qbo/new31
c=$1; S=$(cd "$(dirname "$0")" && pwd); Q=$S/../../../testing-tools/qbo; D=$S/../release-day-${c}31; CO="QA 2 US"; [ $c = ca ] && CO="STAGING Canada"; N=/tmp/claude-0/qbo/new31; mkdir -p $N; cd $Q
timeout 120 node company.mjs "$CO" | tail -1 | cut -c1-160; python3 $S/rel_list.py customers $c || exit 1; DOCS=$(realpath $D/list.json) timeout 500 node before.mjs save "$CO"
python3 $S/rel_list.py jobs $c > /tmp/claude-0/shipto/r31/rel31-$c.txt || exit 1; while IFS= read -r r; do timeout 150 node read.mjs "$r" < /dev/null 2>&1 | tail -1 | cut -c1-260; done < /tmp/claude-0/shipto/r31/rel31-$c.txt
python3 $S/rel_list.py docs $c || exit 1; DOCS=$(realpath $D/list.json) timeout 900 node before.mjs save "$CO"
python3 -c "import json,shutil,sys;[shutil.copy2(f'/tmp/claude-0/qbo/before/{x[\"key\"]}{e}.png','$N/') for x in json.load(open('$D/list.json')) for e in (['','-details'] if x['type']=='Customer' else [''])]"; echo "REL READ $c DONE $(date -u +%H:%M)" | tee -a /tmp/claude-0/shipto.status
