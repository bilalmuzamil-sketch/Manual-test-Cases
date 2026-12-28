#!/bin/bash
# prove.sh <name> [headed] [extra playwright words…] — one proof pass of the hand-over package on Staging, exactly the engineer's command (npm run handover), with this machine's sign-in; results in /tmp/claude-0/proof-st/<name>
N=$1; H=$2; shift; [ "$H" = headed ] && shift; P="${PKG:-$(cd "$(dirname "$0")/../playwright" && pwd)}"; D=/tmp/claude-0/proof-st/$N; mkdir -p $D; cd "$P" || exit 2
export BT_SSO=$(cut -d= -f2 /tmp/qa-cookies/staging-sso.txt) ST_WORKERS=${ST_WORKERS:-4} ST_WORKDIR=$D/work
touch $D/started; echo "PW-$N-START $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
if [ "$H" = headed ]; then xvfb-run -a npm run handover:headed -- "$@" > $D/log 2>&1; else npm run handover -- "$@" > $D/log 2>&1; fi
cp -r results $D/ 2>/dev/null; rm -rf $D/test-results; mv test-results $D/ 2>/dev/null; echo "PW-$N done $(date -u +%H:%M) $(grep -a '^SHIP TO SUITE' $D/log)" >> /tmp/claude-0/shipto.status
