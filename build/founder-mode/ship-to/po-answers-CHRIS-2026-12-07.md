# Ship To: Chris Ward's answers (question page, read 7 Dec 2026)

Read with ArtifactData from https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR (answers/u_lN27UdEKyPOrfdXGWTexdQ/log a01-a15, saved
2026-12-07T18:00Z; raw copies in questions-2026-12-07/answers-read-2026-12-07/). QA lead, 7 Dec: "Chris has answered all the questions."
The PRD page 1044676610 was edited the same day (last modified 2026-12-07T14:25Z) after these answers.

| Q | Choice | Chris's note (verbatim) | Held case |
|---|---|---|---|
| 1 | a | No checkbox. A Ship To always applies its tax, default or picked by hand, as the PRD says. The epic's line will be updated. | none |
| 2 | a | Falls back as with "This customer": the customer's tax, else the location's. The toast is "Tax changed back to your usual tax." A manual tax or an Exempt customer still wins. S9-N3 will be reworded. | 10005713 |
| 3 | a | A $0 invoice is a normal invoice and prints the Ship To like any invoice. There is no separate no-charge document. The "package of several invoices" is the batch invoice (S11-R6), each invoice showing its own Ship To. | 10005749 |
| 4 | c | The Sales Tax report's list has invoice rows only; credits only lower the totals. So the Ship To column shows on invoice rows only (the developer check's credit rows are wrong). S12-R4 will say so. | 10005760 |
| 5 | a | Yes: searching "Ship To" or a word of the old or new address finds it. Searching the words "This customer" does not, and that is fine. | 10005759 |
| 6 | a | A VIN change alone keeps the asset's Ship To. All 3 merge paths follow S7-R10: merging from the asset page, editing an asset's VIN to one that already exists, and changing the VIN on a work order. Today the asset-form path overwrites (and can clear) the kept asset's Ship To: please file it as a defect. | 10005679 |
| 7 | a | No tax is pre-selected or saved, and the "Used before in [ZIP/Postal]" hint is hidden too. Today the hint still shows: please file it as a defect. | 10005606 |
| 8 | a | (no note) | none |
| 9 | a | Only customers of the same organization are ever suggested. | 10005659 |
| 10 | a | Left out: this customer's own address and saved Ship To addresses, the walk-in Counter Sale customer, and incomplete addresses (no street, missing ZIP/Postal, or a region that does not fit the country). At most 5 show. S6-N1 will say so. | none |
| 11 | a | (no note) | 10005800 |
| 12 | a | (no note) | none |
| 13 | a | (no note) | 10005660 |
| 14 | a | Applies to both the Ship To and Bill To blocks on every printed document. Today the line breaks inside the postal code: please file it as a defect. | 10005876 |
| 15 | a | S2-R1 will be reworded: one joined line that wraps when long. | 10005877 |

Defect requests in answers 6, 7 and 14: NOT filed. QA lead, 7 Dec 2026: "Wait for a QA build" — file each only after QA sees it on a Ship To build (Rule 62 permission still asked per ticket then). Tracked in OUTSTANDING until then.

## Questions 16-25 (answered 7 Dec 2026, saved 21:00:16-21:00:25Z on the page; read 7 Dec; QA lead: "Questions have been answered.")
Raw copies: questions-2026-12-07/answers-read-2026-12-07b/. PRD page 1044676610 edited again 2026-12-07T18:28Z.

| Q | Choice | Chris's note (verbatim) | Held case |
|---|---|---|---|
| 16 | a | (no note) | 10005654 |
| 17 | a | (no note) | none (10005707, 10005846 follow S9-R4) |
| 18 | a | (no note) | none |
| 19 | a | (no note) | none (10005708) |
| 20 | a | (no note) | none (10005548) |
| 21 | a | (no note) | none |
| 22 | a | (no note) | 10005574 |
| 23 | a | (no note) | 10005881 |
| 24 | a | Yes. Dipesh updates the tech plan to the latest PRD version. | none |
| 25 | a | (no note) | 10005891 |

## 8 Dec 2026: question 26, and answer 4 changed (read 8 Dec; raw copies questions-2026-12-07/answers-read-2026-12-08b/)
| Q | Choice | Chris's note (verbatim) |
|---|---|---|
| 26 | a | No toast when the tax stays the same. The toast shows only when the document's tax changes. PRD v24: S9-R4 and S9-R5 reworded, new S9-N4. Also new S9-N5: Change Customer shows no tax toast, even when the tax changes. |
| 4 (changed, a04b, replaces 4 (c)) | b | Updated 8 Dec (replaces the earlier answer). The list keeps its rows as today: invoice rows, plus the row for an earlier invoice with a credit applied or reversed in the period (SV-11116). That credit row shows a blank Ship To. PRD v24 S12-R4. |
Ship To PRD page edited 2026-12-08T13:07Z (version 24).

## 8 Dec 2026: question 27 (read 8 Dec, doc a27, saved 2026-12-08T19:00:00Z page time / 13:42Z server)
| Q | Choice | Chris's note (verbatim) |
|---|---|---|
| 27 | a | A held address (added, not saved until the window's Save) counts and is checked when it is added; a one-off address may use any Name. PRD v25 S3-N6; SV-13629 updated. The local build already works this way. |
At reading, the PRD page still showed last modified 2026-12-08T13:07Z (v24); v25 to be confirmed before its cases are written.

## 8 Dec 2026: question 28 (read 8 Dec; raw copy questions-2026-12-07/answers-read-2026-12-08c/ for 1-27)
| Q | Choice | Note | Saved by |
|---|---|---|---|
| 28 | a | (no note) | page account u_hlrk6pURDDfAp1g9DMgXyw, 2026-12-08T14:45:34Z (a different account from answers 1-27; the page gives no names; the QA lead confirmed "Chris has answered question 28") |
PRD unchanged (v25, 13:42Z).

## 9 Dec 2026: question 29 (read 9 Dec; raw copy questions-2026-12-07/answers-read-2026-12-09/)
| # | Choice | Note (verbatim) | Saved |
|---|---|---|---|
| 29 | a | "Same call as question 21: Canada, the United States, New Zealand and Australia get the app's phone format; any other country keeps the digits as typed. PRD S3-R11 stays as written. Dipesh brings the tech plan's Phase 6 tests in line, and the SV-13856 developer check is corrected to name all four countries." | page account u_lN27UdEKyPOrfdXGWTexdQ, 2026-12-09T12:30:00Z |
Effect: no case change (10005904, 10005905 already follow S3-R11). Sheet row 22 moved to group A.
