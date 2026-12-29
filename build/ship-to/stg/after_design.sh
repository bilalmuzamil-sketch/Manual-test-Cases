#!/bin/bash
# after_design.sh — Staging run: after after_main.sh, the tests the first list called "noengine" that the runner can follow today (older version, split part sale, country search, seven design tests). Usage: nohup bash after_design.sh &
cd /home/user/Manual-test-Cases/build/ship-to/e2e; export WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging
while pgrep -f 'after_main.sh' >/dev/null; do sleep 10; done
LANES=4 ./lanes_new_tester.sh extra "10007830 10005697 10005791 10005802 10005805 10005807 10005809 10005812 10005814 10005815"
echo "EXTRA DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
