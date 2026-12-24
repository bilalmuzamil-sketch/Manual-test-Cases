# PO and Receiving, group A notes (stories 1-5), 24 Dec 2026

353 tests read: 336 CONFIRMED, 16 CHANGE, 1 RETIRE. 44 drafts: 16 updates (15 can be run once the build exists, PR-S4-11 stays held) and 28 new (27 can be run, PR-TP-A-18 is held on NEW-A-1).
"Comments" = `sources/CONFLUENCE-943128585-comments-read-2026-12-24.md`. "Plan" = `sources/TECH-PLAN-PO-and-Receiving-2026-12-24.md`. "PRD" = v146.

## a. Open questions of stories 1-5

**Settled by Ammar's answers**

| Question | His words | Test |
|---|---|---|
| 11, when the New pill ends | Q7: "end the New pill at one fixed time for everyone, as today's pills do, not by location time zone." | PR-S1-139 released |
| 20, first part, which PO a New PO with a work-order part becomes | Q3: "one inventory PO plus each job's own PO, with all the numbers shown." | PR-S3-11 released |

**The plan (or a PRD line not used before) states a behaviour: the test is released, the question stays for Ammar to confirm**

| Question | Words and place | Test |
|---|---|---|
| 8, the Destination list only | Plan 1227: "Filter by action and destination rights." Ammar's Q2, about Quick Receive: "Only show destinations the user is permitted to use." The "+ Add Part" link under a vendor group is still open. | PR-S1-122 |
| 13, does the teammate check cover Inventory parts | Plan 1546: "Validate all selected versions and report every stale part before writing anything". PRD S2-R15: "any ticked part". | PR-S2-08 |
| 14, when Refresh shows | Plan 1228 and 1268: a save is checked against the version the row was loaded with; "409 for changed versions … Preserve input". Exact place of "Refresh" on the row is not stated. | PR-S2-12 |
| 16, invoiced destination | PRD S3-R23 "an open work order or part sale (S13-R9)" and S13-R9 "a work order before Complete, and a part sale before it is invoiced". Plan 1227: "open permitted jobs". This also answers the permission half, see PR-TP-A-19 and PR-TP-A-20. The PRD line itself looks sufficient to withdraw the question. | PR-S2-24 |
| 29 part (iii), cancel after a teammate received | Plan 1229: "Reject … received undo and invalid residuals". PRD S5-N4 and the S5-R10 message. That this message is the one shown is our reading (plan 1268: "Map codes to the exact PRD §8 messages"). | PR-S5-18 |

**Still open (tests stay held):** 1 (PR-S1-16; plan 1617 says only "Keep a placed part visible when approval is withdrawn", not how approval is withdrawn), 2 (PR-S1-49), 3 (PR-S1-84), 4 (PR-S1-85), 5 (PR-S1-95, PR-S2-11), 6 (PR-S1-105), 7 (PR-S1-106), 9 (PR-S1-131), 10 (PR-S1-138), 12 (PR-S1-144), 15 (PR-S2-13), 17 (PR-S2-57), 18 (PR-S2-59; plan 1546 points the same way: "Approval, PO creation, preview, email and PDF have no placement effect"), 20 second part (PR-S3-45), 21 (PR-S3-20, PR-S3-22), 22 (PR-S5-63), 23 (PR-S5-62), 24 (PR-S4-11, role corrected), 26 (PR-S3-30, PR-S4-27, PR-S4-28), 29 parts (i) and (ii) (PR-S3-52, PR-S4-29), 35 (PR-S5-65, PR-S5-66), 117 (PR-S3-07, PR-S3-08).

**For the other groups:** question 78 (PR-S16-16) looks settled by plan 1370 ("Add Part … take Create & Edit *and* the destination's ordering permission") and PRD S2-R29. Question 103 (PR-D-75, design: each parts switch "saves at once") does not fit Ammar's Q15 and Q19, which approve the words of a confirmation shown before the switch is saved.

**Tests that were held for a failure "that cannot be caused from the screens"** (no question number): PR-S1-32, PR-S1-79 and PR-S2-09 now switch the network off, as PR-S4-22 and PR-S5-55 to -58 do; PR-S1-80 and PR-S1-107 use a second user who deletes one part. PR-S2-18 repeats PR-S4-22 and is proposed for removal. PR-S1-33 (the loading moment) stays as it is.

## b. Differences that need the PO

### NEW-A-1 · Stock added with Add Part from a work order's PO
- **PRD S2-R29:** "Destination starts as Inventory (S3-R23); staff choose the PO's work order or part sale, or another, and the new line goes on the PO and on the job chosen."
- **PRD S2-R11:** "Keep job parts on their work-order PO and inventory parts on a separate inventory PO".
- **Ammar, Q3:** "On Add Part, a part for a different job goes on that job's own PO … This replaces that part of S2-R29." Stock is not named. Milan had proposed "route a different destination to its own PO too". Plan 1544 also names only "a different job".
- **Example:** on PO S2-1057 (a radiator for work order S2-1057), staff click Add Part, leave Destination on Inventory and add 4 filters.
- **Options:** (a, recommended) the 4 filters go on a separate inventory PO and its number is shown, because S2-R11 keeps stock and job parts apart and it matches the answer for a different job. (b) The 4 filters become a line on PO S2-1057.
- **Tests:** PR-TP-A-18 (held).

### NEW-A-2 · Ordering a part that has no vendor from the work order
- **PRD S4-R15:** "A part with no vendor can be ordered, as today, and staff choose its vendor in Receive (S6-R2)."
- **Plan 1229 (placing orders):** "Reject missing vendor for placement". It may be meant only for Tasks, where PRD S1-R25 already disables Order for such a part; the plan does not say so.
- **Example:** work order S2-1057 has an approved hose with no vendor; staff click its blue Order button on the work order.
- **Options:** (a, recommended) it is ordered and shows on Receive with Vendor Missing, as S4-R15 says and as today; only Tasks asks for the vendor first. (b) The work order's Order button also refuses it until a vendor is chosen.
- **Tests:** PR-S4-06 follows the PRD and is not held. PR-S4-02 (ordering off) is unaffected either way.

### NEW-A-3 · Deleting a PO that was open on release day
- **PRD S15-R31, repeated in plan 930 and applied in plan 1550 and 1565:** "None return to a Tasks tab, for work-order, part-sale and inventory lines alike."
- **Ammar, PRD Validation question 3 (21 Dec 2026):** "S15-R31 predates the Dec 18 decision that release-day POs show on the Receive tab (S15-R5). Deleting one follows S5-R14 like any PO: job parts go to the tab S1-R29 gives them, and inventory lines leave the PO."
- **Example:** PO S2-48295, open on release day, has a received radiator and an unreceived hose. After Delete PO the hose is on Auth To Order (Ammar) or on no Tasks tab (plan).
- **What is needed:** the answer exists; the plan was written from the PRD text, which does not carry it. **Options:** (a, recommended) Ammar confirms his 21 Dec answer to engineering and the plan's release-day exception is dropped. (b) The exception stays and the tests change.
- **Tests:** PR-S5-42, and group D's PR-S15-S11, -S12, -S13. They follow Ammar's answer and are not held.

## c. Rows for the differences sheet

| Item | Topic | Example | PRD said | Plan / answer said | How settled | Only the PRD would have… | Only the plan would have… | Tests changed | Risk |
|---|---|---|---|---|---|---|---|---|---|
| F02 | Who can add a job part, and which destinations are offered | User with Vendor and order management › Create & Edit but not Work orders › Order parts opens New PO | S2-R29 asks both rights for Add Part; New PO's list (S3-R21) names no right | Q2: "needs that job's ordering permission as well … Only show destinations the user is permitted to use"; plan 1370 applies it to New PO | Ammar's answer, extended to New PO by the plan | left the New PO list unchecked for rights | tested the same | PR-S1-122; new PR-TP-A-19, -20 | High |
| F03 | One New PO, several destinations | 4 filters for stock, a hose for S2-1057, pads for part sale P2-1062 | Silent on several destinations | Q3: "one inventory PO plus each job's own PO, with all the numbers shown" | Ammar's answer | had no test | tested the same | PR-S3-11; new PR-TP-A-14, -15 | High |
| F03 | Add Part for a different job | On an inventory PO, add a hose for S2-1057 | S2-R29: the line goes on the open PO | Q3: on "that job's own PO, using the existing one if there is one" | Ammar's answer replaces S2-R29 | failed a correct build | tested the same | PR-S3-42; new PR-TP-A-16 | High |
| F03 | Mixed reserved Draft | Draft I2-1050 holds stock filters, then a hose for S2-1057 is added | S3-R17: the Draft becomes the job's PO and its number is released | Q3: reserved number kept for stock, job part moves | Ammar's answer; S3-R17 still holds for an empty Draft | expected I2-1050 to disappear | tested the same | New PR-TP-A-17 | High |
| F07 | Drafts window size | 51 drafts | No page size | Q7: 50 POs per page | Ammar's answer | had no test | tested the same | New PR-TP-A-10 | Low |
| F07 | Ticks across pages | Tick a part on page 1 and one on page 2 | S2-R13: ticks clear on a tab change; pages not named | Q7: ticks kept across pages of the same tab | Ammar's answer | left it open | tested the same | New PR-TP-A-11, -12 | Medium |
| F07 / P04 | Save Changes when one row fails | 3 unsaved rows, 1 cannot be saved | S1-R52: "saves every unsaved row … then continues"; a failure is not described | Q7: stay on Tasks with the failed edit; plan 1228: each row saved on its own | Ammar's answer and plan | kept all 3 rows unsaved, as our old test did | tested 2 saved, 1 kept | PR-S1-107 | Medium |
| F07 | End of the New pill | Two shops in different time zones | S1-R41: "one working week from release day" | Q7: one fixed time for everyone; plan 1621: end of the fifth weekday | Ammar's answer | could have expected each shop's own time | tested the same | PR-S1-139 | Low |
| F09 | Switching Require Ordering Parts off after release | 3 hoses approved, not ordered | S1-R15 describes the setting when off, not parts already waiting | Q9 and Q18: they move to Receive, keep quantities, clock starts that day, no manual order | Ammar's answers | left those parts untested | tested the same | New PR-TP-A-04 to -09 | High |
| F15 | Words of the switch confirmation | 2 job parts and 1 part-sale part will move | Silent | Q15 and Q19: new text, "3 parts at this location…", no "No record is changed by this switch." | Ammar's answers | had no test | tested the same | New PR-TP-A-01, -02, -03 | Medium |
| P04 | Bar Save on Requested | 3 ticked rows, 1 cannot be saved | S1-R21: all or none | Plan 1158 and 1634: same | They agree | tested the same | tested the same | PR-S1-80 released | Medium |
| P10 | Who can pick a different part on a PO line | Vendor permission without Part Library permission | S14-R1 (story 14) | Plan phase 3 | Belongs to group B (PR-S14-12, PR-S14-14) | n/a | n/a | None in group A | n/a |
| P14 | Large lists | Work order with 105 parts | S1-R9: opening a group shows all its parts | Plan 1225: fetched 100 at a time, then the rest | They agree; the size matters | tested 60 lines only | tested above 100 | New PR-TP-A-13 | Medium |
| P14 | Suggested quantity with negative stock | Min 4, Max 10, stock −2, on order 3, draft 1 → 10 − 0 − 3 − 1 = 6 | S2-R20: a negative count is zero | Plan 1634: 6 | They agree | tested the same | tested the same | None, PR-S2-26 covers it | Low |
| P15 | Two people at once | A teammate orders, receives or deletes first | S2-R15, S5-N1, S5-N2, S5-N4, S5-R14 give the rules, not every message | Plan 1229, 1268, 1546, 2355: checked again at save | PRD rule with the story's own failure message | covered one ordered part only | tested the same | PR-S2-08, PR-S2-12, PR-S5-18; new PR-TP-A-22, -23, -26, -27, -28 | High |
| P15 | Late answers | New search or location switch while the list loads | S1-N1: never show another location's orders | Plan 1137 and 1619: the late answer is dropped | They agree | tested the switch after loading only | tested the same | New PR-TP-A-24, -25 | Medium |
| P16 | Buyer without the vendor permission | Has Work orders › Order parts only | S16-R20: can receive; S2-R29: Add Part needs both rights | Plan 1370: same | They agree | tested the same | tested the same | PR-S4-11 role; new PR-TP-A-21 | Medium |
| P20 | Assignee of old parts | Part ordered before release | S1-R22: last person who quoted, ordered or received it | Plan: same | They agree | tested the same | tested the same | None, PR-S1-133; PR-S1-59 corrected (a part you add has you as assignee) | Low |
| NEW-A-1 | Stock added from a job's PO | 4 filters added on PO S2-1057 | S2-R29 and S2-R11 point different ways | Names a different job only | Waiting on the PO | put them on S2-1057 | left it open | PR-TP-A-18 held | Medium |
| NEW-A-2 | Order with no vendor | Hose with no vendor on a work order | S4-R15: can be ordered | Plan 1229: missing vendor refused | Tests follow the PRD; PO asked | tested ordering works | expected a refusal | None | High |
| NEW-A-3 | Delete a release-day PO | Unreceived hose on PO S2-48295 | S15-R31: goes to no Tasks tab | Plan same as S15-R31; Ammar on 21 Dec: follows S5-R14 | Tests follow Ammar; PO asked to tell engineering | expected no Tasks tab | expected no Tasks tab | None | High |

Not in stories 1-5: F01, F04, F05, F06, F08, F13, F14, F16, F17, F20, P01, P02, P03, P05 to P09, P11, P12, P13, P17, P18, P19, P21. None changes a group A test.

## d. Not reachable by hand
- Saving "off" a second time without restarting the Overdue clock (plan 1548): the switch cannot be saved off again while it shows off; an old open page would have to be kept for 11 days.
- The New pill ending at the same instant in two time zones (plan 1621): the exact hour is written nowhere a tester can read. PR-S1-139 avoids the last day. If engineering gives the hour, a two-browser test is possible.
- Two actions at the exact same instant (plan 2355), and a save whose answer was lost then retried (plan 1268): needs tooling. The hand version (one person acts first, the other has an old page) is tested.
- The loading moment itself (PR-S1-33): too short to see reliably.
- PR-TP-A-24 and -25 depend on acting before the list has loaded. On a fast connection the list may load first; the result is still correct, but the late answer is then not exercised.

## e. Reading coverage

| File | Lines read | 100% |
|---|---|---|
| WORKER-BRIEF.md, FINDINGS.json | all | yes |
| Comments file | 1-174 | yes |
| cases-A.txt | all 353 tests, through a condensed copy (2,117 lines) that shortens repeated sentences only | yes |
| Plan | 1-478, 1141-1403, 1465-1643, 2321-2555, plus single lines 930 and 1137 | assigned sections yes; whole file no |
| PRD v146 | each requirement used, by its number | whole file no |
| PO-QUESTIONS-ALL | 1-29, 35, 78-80, 90, 93-97, 100, 102-104, 106-108, 112-118 | stories 1-5 yes; whole file no |
| RULES-61-96.md (14th to 17th amendments), LESSONS-REGISTER.md table | as the brief asks | that part yes |

The on-screen words "Turn off Require Ordering Parts?", "Turn on Require Ordering Parts?", "Turn off", "Turn on" and "Cancel" were read as labels from the ShopView repository (commit 9bacf397aa, 14 Dec 2026). No expected behaviour comes from there.

## f. Risk lines
- 239: PR-S1-32, PR-S1-33
- 330: PR-S2-09, PR-S2-12
- 381: PR-S3-20 (held, question 21)
- 1147: no on-screen behaviour of its own (one save, one effect); double clicks in PR-S1-93, PR-S2-10, PR-S3-51
- 1149: no on-screen behaviour of its own (reads current data); PR-S1-84 (held, question 3) is the nearest
- 1225: PR-TP-A-13, PR-S1-45
- 1467: a list of requirement numbers, no on-screen behaviour of its own
- 1544: PR-S3-11, -14, -24, -26 to -29, -42 to -44, -46, -47, -49, PR-TP-A-14 to -17, PR-TP-A-18 (held)
- 1546: PR-S2-07, PR-S2-08, PR-S2-58, PR-S3-16, PR-S5-18, PR-S5-43, PR-S5-51, PR-TP-A-22, PR-TP-A-26
- 1565: PR-S3-21, -23, -24, PR-S2-07, PR-S5-09, PR-S5-42 (see NEW-A-3), PR-TP-A-02, PR-TP-A-05
- 1576: a list of requirement numbers, no on-screen behaviour of its own
- 1619: PR-S1-04, -30, -43, -44, -46, -80, -107, PR-S2-45, PR-TP-A-11, -12, -24, -25
- 1635: PR-S1-43, -45, -31, -32, -101, PR-S2-07, PR-TP-A-24
- 2374: PR-S1-32
- 2376: PR-S1-79, PR-S1-80, PR-S1-107
- 2412: PR-S2-09
- 2416: PR-S3-20 (held, question 21)
- 2417: PR-S3-19
- 2427: PR-S5-18, PR-S5-40, PR-S5-55 to -58, PR-TP-A-26, PR-TP-A-28
- 2433: PR-S5-11 to PR-S5-14
- 2355: PR-S2-07, PR-S3-21, PR-S5-18, PR-TP-A-22, -23, -26, -27, -28; receipts, payments and period close belong to the other groups
