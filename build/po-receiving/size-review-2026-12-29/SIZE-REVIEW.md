# PO and Receiving: are the tests good, and is the number right? (29 Dec 2026)
Asked by the QA lead on 29 Dec 2026. Read-only: nothing changed in TMS, no approval yet.

**Method.** All 1,714 live tests and the 152 drafts of the eighth list read in full by 11 reviewers (`BRIEF.md`, `out/W*.json`). Loops and chains resolved (`combine.py`, `resolve.py`): 293 proposed removals. Four fresh reviewers tried to disprove each (`BRIEF-CHECK.md`, `out/C*.json`): 68 repeats, 130 safe once a line is added to the kept test (114 kept tests), 82 need new clicks (Rule 136: stay separate), 13 would lose a check (stay). Three fresh reviewers checked 234 fix notes against the sources (`out/F*.json`): 214 real (78 wrong, 53 stuck, 83 wording), 20 not; 19 are already fixed in the eighth list.

**Result.** 1,714 - 198 = 1,516. Of the 123 new drafts 112 are worth adding as tests, 11 become a line elsewhere: 1,628. Run order of the 1,516: 313 must pass, 834 ordinary, 369 rare. Design tests stay in their own folder (Rule 126): 28 merges into story tests were not taken. List: `PO-and-Receiving-test-review-2026-12-29.xlsx` (`excel.py`, `final.py`).

**Rulings used.** Receive on Purchase Orders and PO detail: only with Create & Edit (PRD comment 1105920184 item 100), so 10007403's "Receive button shows" is wrong and its line in 10007374 must say no Receive button. Unit costs in Receive Parts: five decimals (S6-R22). White buttons: item 153 of the same comment.

**Also seen, to confirm while correcting.** 10006842 (same as 10006841), 10007032, 10007057, 10008014, 10008017 (five decimals), 10007193, 10008533, 10007346 and 10007629 (message "starts with"), payment action not in the vendor invoice's menu: 10007613, 10007621, 10008242, 10008478, 10008521, 10008528 and the setup file line 210; 10007989, 10007172 (button named loosely), 10007018 (role), 10006804, 10008329, 10007440, 10007000 (white, not grey), 10007445 (tick step).

**Missing checks.** After a cost correction, the four other sales reports (PO item 109; add to PR-F8-3-03). Choosing the Freight Item in QuickBooks settings. Deleting the Freight line on a part sale (10007158 only edits it). To verify against the PRD before writing.

**Before the feature reaches staging, only possible then:** QuickBooks pictures for 10007422 and 10007487; "Vendor Bill" export file for 10007601 and 10007618; control invoice for 10007583; two ordered parts for 10006621; a quoted part for 10006701. The setting "Require Ordering Parts" must be off at the deployment for some tests and on for others: the order is to be written in the run plan.

**Not build verified:** no build exists (34 tickets: 20 Open, 13 Board Backlog, 1 Blocked on 29 Dec).
