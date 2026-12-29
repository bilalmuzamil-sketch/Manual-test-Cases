# Run sheet: final Ship To run (round r30) on Staging

Starts ONLY after the QA lead's green signal. The release is on 30 Dec 2026 and this run has to be DONE on 29 Dec (QA lead: "needs to be run on Staging today"), so everything below runs side by side. Python scripts that make pictures: `/usr/bin/python3`.

| When | Who | What |
|---|---|---|
| 0 min | main | `bash build/ship-to/stg/start_round.sh r30 3` (4 lanes when Technician Production does not run). It checks, saves the state of run 70, takes the newest words, starts all lists, the poster and the QuickBooks reader |
| 0 min | main | QuickBooks: a new sign-in goes to /tmp/intuit/qb-shipto-live.json, then `bash build/testing-tools/qbo/alive.sh`; the reader goes on by itself |
| every 10 to 15 min | main | `bash stg/round-r30/tick.sh` (what ran, what differs, what was posted, load). Load above 6: one lane fewer (`pkill -USR2 -f "xargs.*-P"` only for my own lanes) |
| from about 45 min | helper A | `python3 stg/round-r30/eye.py main solo noengine`: look at each picture, write judged-r30.json (last night: 15 tests, 46 lines). A stopped test: read its log /tmp/claude-0/st-<tag>.log, run it once more alone, only then judge |
| from about 2½ h | helper B | Design, 75 tests: `/usr/bin/python3 run70/tiles_design.py <ids>` in portions of 15, look at every sheet, then `/usr/bin/python3 run70/judge_design_r30.py`; write the lines it prints as NUMBER or NO TEXT into run70/judge-design-r30-own.json from tonight's picture and run it again |
| when "QB30 DONE" | helper C | `/usr/bin/python3 run70/qb_fill_r30.py`, `/usr/bin/python3 run70/release_day_r30.py`, look at the pictures, `cd run70; ST_SITE=staging ST_ROUND=r30 python3 post_run70.py 13`, then `… 20` |
| when "PART B 30 DONE" | helper C | `/usr/bin/python3 run70/r30_pairs.py`, `/usr/bin/python3 run70/r30_hand.py` (time, day, version, invoice number and QuickBooks marks fill themselves in), LOOK at every picture, `ST_ROUND=r30 python3 post_hand.py hand/r30-*.json` |
| every 30 min | main | page: `bash report/final/refresh.sh`, upload both CSVs, update datasets/tests + datasets/tickets |
| end | main | `python3 run70/run70_snapshot.py … --compare` (nothing lost), duplicates, `failed_have_tickets.py 70`, prefix sweep, settings of Staging read back, report to him |

**What a helper must keep:** passed only when the picture shows it; a difference is first run once more on a new record with a control, then `genuine_gate.py`; a real fault in a test that passed before goes to the QA lead first (Rule 178); no word of a test is changed; never post by hand a section the poster posts (all except 13 and 20 and the hand files).
**Do not touch on Staging:** S2-54998 to S2-55004, S2-69830, S2-15119, S2-33016, anything dated November 2026 or 1 to 26 Dec 2026 at Staging Heavy Duty - 9919, "ZZAUTOTEST No Tax Location", the kept customer of "ZZAUTOTEST Second Org", the clock-in on S2-48455.
**Order when time runs out:** main list and QuickBooks first (tax, address, printed documents), then settings tests, then design.
