#!/bin/bash
# qb_us_again.sh — after the first US lane: run again every US QuickBooks test whose record did not reach QuickBooks, then 10005762 in Canada (needs the 12% tax). Status line "QB AGAIN DONE"
H=$(cd "$(dirname "$0")/../e2e" && pwd); cd "$H"; until ! pgrep -f "lanes_new_tester.sh qbus " > /dev/null; do sleep 5; done
IDS=$(python3 -c "import json;print(' '.join(k for k,v in json.load(open('../stg/qb-prepared-staging.json')).items() if v['location']=='Las Goku' and v['notSent'] and k.isdigit()))"); echo "US again: $IDS"
(WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging LANES=1 ST_WORKPLACE="Heavy Duty" ./lanes_new_tester.sh qbca2 "10005762") &
[ -n "$IDS" ] && WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging LANES=1 ST_WORKPLACE="Las Goku" ./lanes_new_tester.sh qbus2 "$IDS"; wait; echo "QB AGAIN DONE $(date -u +%H:%M)" >> /tmp/claude-0/shipto.status
