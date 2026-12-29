#!/usr/bin/env bash
# Takes every "before" picture of the other reports on staging, four browsers at a time (look only). STAGING_SSO = sign-in file in /tmp.
cd "$(dirname "$0")"; L=${LOGDIR:-/tmp/claude-0/s/009377708766/scratchpad/log29}; mkdir -p $L; rm -f $L/*.log
r(){ OUT=$PWD MAX=$3 ONLY=$2 timeout 900 node shoot.mjs > $L/$1.log 2>&1; }
( r a1 Technician-Efficiency,Sales-By-Customer,Technician-Utilization,Sales-By-Representative 6; r a2 AR-Aging-Summary,AR-Aging-Collection 3 ) &
( r b1 Timesheet-Activities 9; r b2 Sales,Advisor-Analysis,Shop-Efficiency,Sales-By-Tier,Sales-By-Category 5 ) &
( r c1 Sales-Tax-Collected,Parts-Velocity,Work-In-Progress,Inventory-Value 3; r c2 AP-Aging-Summary,AP-Unpaid-Invoices 3) &
( PART=a timeout 400 node shoot2.mjs > $L/d1.log 2>&1; timeout 300 node shoot4.mjs > $L/d2.log 2>&1; timeout 300 node shoot5.mjs > $L/d3.log 2>&1 ) &
wait; echo ALLDONE > $L/done
