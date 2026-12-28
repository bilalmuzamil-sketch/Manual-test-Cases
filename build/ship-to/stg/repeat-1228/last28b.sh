#!/bin/bash
# after last28: address suggestions at Heavy Duty and the customer portal tests
until grep -q "LAST28 DONE" /tmp/claude-0/shipto.status; do sleep 5; done; cd /home/user/Manual-test-Cases/build/ship-to/e2e; export ST_WORKPLACE="Heavy Duty"
./run.sh staging addr28b tests/99-address-suggestions.spec.ts & ./run.sh staging portal28 tests/14-portal-run.spec.ts; wait
echo "LAST28B DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
