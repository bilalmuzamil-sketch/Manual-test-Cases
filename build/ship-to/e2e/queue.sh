#!/bin/bash
# queue.sh — run sections one after another in one lane. Usage: ./queue.sh <lane name> <section> [<section>…]  (log per section st-s<NN>.log)
L=$1; shift; H=$(dirname "$0"); export ST_WORKPLACE="${ST_WORKPLACE:-South Dallas}"
for s in "$@"; do SECT=$s ST_LIMIT=${ST_LIMIT:-7000} "$H/run.sh" ${SITE:-sv13430} s$s tests/run.spec.ts; done; echo "LANE $L done $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
