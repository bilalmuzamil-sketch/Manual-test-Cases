#!/bin/bash
# x.sh s|p|b  (js on stdin)
c=$(cat); case $1 in s) P=7101;; p) P=7102;; b) P="7101 7102";; esac; for q in $P; do curl -s -m 55 --noproxy '*' --data-binary "$c" http://127.0.0.1:$q/ > /tmp/coach/x.$q & done; wait; for q in $P; do cat /tmp/coach/x.$q; done
