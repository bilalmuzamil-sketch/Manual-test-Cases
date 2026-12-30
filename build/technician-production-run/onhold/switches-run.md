# Switch tests 10008802 to 10008812: how to run them, and the shortest plan for the developer

**The two switches:** "Technician Production" (inside the app `TechnicianProduction`) and "My Timesheets summary card" (`TechnicianProductionMyTimesheets`). All ten shops are made on https://sv13755.qa.shopview.com, both switches are off in every one of them.

| Shop | Test | Ready in it |
|---|---|---|
| TP-S0-1 Organization | 10008802 | location |
| TP-S0-2 Organization | 10008803 | work order ST1-2, 1.50 hours on 30 Dec, line Complete |
| TP-S0-3 Organization | 10008804 | the same, department, Time Clock |
| TP-S0-4 Organization | 10008805 | the same, department, Time Clock |
| TP-S0-5 Organization | 10008806 | clocked in 30 Dec 03:13:52 UTC, still running (see prepared-switches.json) |
| TP-S0-6 Organization | 10008807 (run) | 60 records of 0.10 hours |
| TP-S0-7 Organization | 10008808 | five records of December, three on the work order, two shop time |
| TP-S0-8 Organization | 10008809 | work order ST1-2, 1.50 hours on 30 Dec, line Complete |
| TP-S0-9 Organization | 10008810 | the same, department, Time Clock |
| TP-S0-11 Organization | 10008812 (run) | location |

Locations are in time zone Europe/London, so "today" is 30 Dec from 00:00 to 24:00 UTC.

## The plan: three messages to the developer

**Start the script first** (it does the steps before the first switch, then waits by itself and reads every 10 seconds whether each shop's switch has changed; nobody has to press anything):

```
cd /home/user/Manual-test-Cases/build/technician-production-run
export TP_ROUND=final1; . /tmp/claude-0/tp/final/final1/env
TP_LIMIT=20000 TOGETHER=1 SW_WAIT=300 TP_IDS=10008802,10008808 final/lane.sh sw-a tests/132-sw-run.spec.ts      # in the background
```
Send message 1 only when both `/tmp/claude-0/tp/sw/waiting-10008802` and `/tmp/claude-0/tp/sw/waiting-10008808` exist.

| Message | Ask the developer | What runs after it |
|---|---|---|
| 1 | Turn ON **Technician Production** for TP-S0-1, TP-S0-2, TP-S0-3 and TP-S0-8 Organization. Turn ON the **My Timesheets summary card** for TP-S0-4, TP-S0-7 and TP-S0-9 Organization. (Nothing else in these shops, no new version.) | 10008802 and 10008808 finish by themselves; 10008804 and 10008805 run to the end; 10008803, 10008809 and 10008810 do their first steps and wait |
| 2 | Turn OFF **Technician Production** for TP-S0-2 and TP-S0-8. Turn OFF the **summary card** for TP-S0-9. | 10008803 finishes; 10008809 and 10008810 do the next step and wait |
| 3 | Turn **Technician Production** ON again for TP-S0-8 and the **summary card** ON again for TP-S0-9. | 10008809 and 10008810 finish |

After message 1 is answered (both of the first two have ended):
```
TP_IDS=10008804,10008805 final/lane.sh sw-b tests/132-sw-run.spec.ts
TP_LIMIT=20000 TOGETHER=1 SW_WAIT=300 TP_IDS=10008803,10008809,10008810 final/lane.sh sw-c tests/132-sw-run.spec.ts      # in the background
```
Send message 2 when `waiting-10008803`, `waiting-10008809` and `waiting-10008810` exist in `/tmp/claude-0/tp/sw/`; send message 3 when the last two exist again (their text then says "turn it on again").

**Never touch the switches of TP-S0-5, TP-S0-6 and TP-S0-11** (10008806 needs the card off until it has run).

## One command per test

`TP_IDS=<test> final/lane.sh sw-one tests/132-sw-run.spec.ts` for each of 10008802, 8803, 8804, 8805, 8807, 8808, 8809, 8810, 8811, 8812. The test waits by itself at its "Ask the developers" steps.

**10008806, on 31 Dec, 03:16 UTC or later and before midnight UTC:** `final/lane.sh sw-806 tests/133-sw-clockout.spec.ts` (clocks out in the top bar, then runs the test; refuses to start too early).

**If the developer comes on 31 Dec instead of 30 Dec:** first `SW=2,3,4,8,9 final/lane.sh sw-today tests/134-sw-today.spec.ts` (puts the 1.50 hours record on that day), because My Timesheets opens on "Today". From 1 January the records of TP-S0-7 (five "this month") would have to be made again.

## Good to know

- **Read both switches of all ten shops at any time (changes nothing):** `TP_ROUND=swtest final/lane.sh sw-state tests/136-sw-state.spec.ts`, about two minutes; result in the log under `/tmp/claude-0/tp/final/swtest/logs/`.

- Results: `/tmp/claude-0/tp/final/final1/out/<group>/sw-<test>/` (result.json, step-n.png). Sign-ins of the shops: `/tmp/qa-cookies/tp-s0-<n>.json` (never in the repository); a fresh site cookie in `/tmp/qa-cookies/sv13755-sso.txt` is taken at each start, so a script that waits past the cookie's end must be started again.
- Making a shop again: `SW=<n> final/lane.sh sw-make tests/130-sw-make.spec.ts`, records: `SW=<n> final/lane.sh sw-data tests/131-sw-data.spec.ts` (both skip what is there; notes in `/tmp/claude-0/tp/sw/<n>/made.json`).
- "Control" for 10008803 step 5 (no file downloads): 10008804 downloads the same file with the switch on.

## What to look at when the developer has flipped

- **10008803 step 6 and 10008809 step 5 will probably differ:** in rehearsals (the switch changed in my own browser only) one reload after the switch goes off gave an empty page beside the list of reports, and only a second reload gave the error page. The scripts wait 30 seconds, take the picture and then note what a second reload shows (`step-<n>-second-reload.png`).
- **10008805 step 2 cannot come true as written** (Escape closes nothing on a desktop window): it is marked for a look, not as a fault of the product.
- **A rehearsal without the developer:** `TP_ROUND=swtest FAKE=1 TP_IDS=<test> final/lane.sh sw-fake tests/132-sw-run.spec.ts` changes the switch answer in this browser only; the server still refuses the figures. Never a result, and kept out of the round's folder.
