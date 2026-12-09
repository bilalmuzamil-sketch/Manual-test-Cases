# Bill To full pass, 9 Dec 2026: what was written (record rebuilt after a container restart)

The container was replaced at about 16:00 UTC on 9 Dec 2026, before these outputs were committed: write-result-2026-12-09-main.json,
the before/after results snapshots of both writes, ops-write-2026-12-09.jsonl, retire.py, write-iwo.out and
sheet-values-2026-12-09.json. The TMS and Google Sheets writes themselves had finished. This file records what the outputs said
(seen in the session before the restart) and a fresh read-back from TMS after it.

## Main write (`apply.py --set=main --apply`)
- Gates 0 problems; results snapshot before and after: 0 results anywhere in folder 10000025; the only differences were our edits.
- 29 cases updated, 11 created, 0 read-back mismatches. Created: NEW-S5-22 10005937, NEW-S5-23 10005938, NEW-S7-34 10005939,
  NEW-S7-35 10005940, NEW-S7-36 10005941, NEW-S7-37 10005942, NEW-S10-11 10005943, NEW-D-88 10005944, NEW-D-89 10005945,
  NEW-D-90 10005946, NEW-D3 10005947 (HOLD on question 31). Run 62: 2 added, 2 moved to the latest version; total 386.

## Internal Work Orders set (`apply.py --set=iwo --apply`; QA lead "Release now (Recommended)")
- Before snapshot: 386 cases, 29 runs, 7,323 run entries, 0 results. Gates 0; 4 "does not / never" results read for a control.
- 10 moved to folder 10000049 "Internal and No Charge work orders" and rewritten without the hold line: 10000826-10000831,
  10005911, 10005912, 10005923, 10005924; 0 mismatches; run 62 moved to the new versions (HTTP 200).
- 10005187 (Vladimir's) left as is in 10000190 "Held on Internal Work Orders - 26.50.0" (QA lead "No, leave it").

## Duplicate removed (retire.py; QA lead "Remove C10005351 (Recommended)")
- 10005351 removed from run 62 (no result, untested; HTTP 200), then deleted (HTTP 204; deleted_at 2026-12-09T15:45:45Z). Run 62: 385.

## Read-back after the restart (9 Dec 2026)
- Run 62: 385 entries; 10005351 not in it; 10005937-10005947 all in it; the 10 released cases show folder 10000049.
- 10005187's run entry still shows 10000049 (a move makes no case version; it changes on that case's next real edit).
- Fresh results snapshot of folder 10000025: results-snapshot-after-all-2026-12-09.json (see snapshot-after-all.out).
- Folder 10000025 currency note re-stamped to 12/09/2026 (Rule 140; read back equal).

## Google Sheets
- Question sheet 1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8: questions 31-35 in rows 34-38 (header row 33, tan); colour guide J3.
- PRD and tech plan differences sheet 1HC8SYjbSGHTqBeLKRlhmIhRFfmFEJh26nbuZgTwrfiE: Summary A1:B16; settled tab 51 rows (A5:I55),
  totals row 57; Findings 50 rows (A4:I53), TP-29, TP-34 and TP-46 same meaning (Summary only). Read back: row ids complete on both tabs.
  The sheet is the record of its values (the local JSON copy was lost in the restart).

## Rule 142 check after everything (fresh snapshot, compared with held-folder-2026-12-09/results-snapshot-after.json)
- results-snapshot-after-all-2026-12-09.json: 385 cases, 29 runs, 7,314 run entries, 0 results anywhere.
- Entries gone: 9, all 10005351 (the deleted duplicate): run 62 and the nightly runs 63, 64, 65, 67, 68, 69, 71, 72. Every one was
  untested, unassigned and had no result, so deleting the case removed nobody's result, status, comment or assignee.
- Entries added: 11, all in run 62 (10005937-10005947). Nothing else changed.
