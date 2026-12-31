#!/bin/bash
# around-zone.sh — 31 Dec 2026: tests around the server's new time zone source (SV-15348), the time entry window (SV-12503), technicians on a line (SV-15295) and reversing an invoice, in four browsers; round r1231b. Usage: final/around-zone.sh <part 1-4>
. /tmp/claude-0/tp/final/final1/env; export TP_ROUND=r1231b
case $1 in 1) I=10008084,10008085,10008086,10008094,10008095,10008629,10008864,10008863;;
2) I=10006244,10006245,10006247,10006251,10006266,10006267,10006268,10006269;;
3) I=10006397,10006413,10008622,10008626,10008590,10008591,10008090,10008862;;
4) I=10006238,10008583,10006239,10006415,10006421,10006424,10008834,10008835;; esac
TP_IDS=$I TP_LIMIT=3300 final/lane.sh re-zn$1 tests/100-final.spec.ts
