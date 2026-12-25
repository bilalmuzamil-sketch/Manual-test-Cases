#!/usr/bin/env bash
# alive.sh — QuickBooks: is the kept signed-in browser (serve.mjs, port 9333) still there and signed in? Starts it again from the last saved session when it is gone (a machine restart kills it; the sign-in ends after about an hour without it). Prints "quickbooks=alive|ended"; exit 0 = alive. Usage: bash build/testing-tools/qbo/alive.sh
D=$(cd "$(dirname "$0")" && pwd); W=/tmp/claude-0/qbo; mkdir -p $W
u() { curl -s -m 5 --noproxy '*' http://127.0.0.1:9333/json | grep -oE '"url": "https://[^"?]*(intuit)[^"?]*' ; }
if [ -z "$(u)" ] && [ -s /tmp/intuit/qb-shipto-live.json ] && [ -n "$(find /tmp/intuit/qb-shipto-live.json -mmin -90)" ]; then rm -f $W/profile/Singleton*; (cd "$D"; exec nohup node serve.mjs > $W/serve.log 2>&1 < /dev/null) > /dev/null 2>&1 & for i in $(seq 12); do sleep 4; u | grep -q intuit && break; done; sleep 5; fi
r=$(cd "$D" && timeout 70 node check.mjs 2>/dev/null | tail -1); case "$r" in alive*) echo "quickbooks=alive (${r#alive })";; *) echo "quickbooks=ended"; exit 1;; esac
