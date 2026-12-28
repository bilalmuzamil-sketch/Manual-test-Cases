# Part A: PRD v146 lines 1 to 725 (sections 1 to 6, Stories 1 to 9), read 28 Dec 2026

**Read in full:** PRD lines 1–725; ANSWERS.txt lines 1–1498 (all answers on both pages); Ammar's comment of 27 Dec (62 points); older comments (174 lines); OPEN-QUESTIONS.md.
**Read as a cross-check, outside my range:** PRD 726–840, most of Story 13, Stories 14–16, section 8. Searched by word only: Stories 17–19, the change log, the tech plan, the design's main prototype, the 1,541 tests.

**Result:** 9 questions in A.json (5 big, 4 small).

## Candidates dropped, and what settles each

| Candidate | Settled by |
|---|---|
| Order clicked while the row has an unsaved quantity: typed or saved value? | The typed value is ordered: S2-R18 (line 289) and S2-R10 (line 322, "Keep selection, quantities and entered costs so staff can correct or retry") |
| Quantity lowered and saved on Auth To Order, then ordered from the work order | Question 15 ("the quantity saved there is the quantity to order") and S2-R18; rare in practice |
| Receive clicked on one work order's part when the same part waits for another job | Question 32 (27 Dec, later than S6-R1): the rows start unticked, and its two exceptions are listed (ticked on Tasks; one job plus one stock order). Comment item 36 agrees |
| Cost Pending on work order screens | Question 53 lists the columns, all in reports; PRD Review 22 says "reports show"; S8-R6 (line 647) leaves an unknown cost blank |
| Vendor changed on the Tasks Receive tab for a partly received part | Stock: PRD Review 80 and comment item 30. Job: PRD Review 42 ("stays on the job's PO, under the new vendor") with S5-R23 (received units and their invoice stay) |
| Bulk receive page for a PO with several vendors | S15-R26 (line 1048): today's page, one vendor per invoice (S6-R2, line 539) |
| Overdue clock for a part on no PO with ordering off | S1-R7 (line 209), S5-R14, comment item 13 |
| Inventory tab quantity typed, then leaving the tab | S1-R53 (line 225), S2-R13: this order only, never kept |
| Search, Group By or Assignee used while a row is unsaved | S1-R52 and S1-R53 (lines 224, 225): only leaving, switching tab and Receive ask; the row itself is not closed. Too weak to ask |
| Right needed to edit a stock line's cost on the Receive tab | S1-R43 with S1-R35 (lines 230, 228) names it |
| Words of the message after Cancel, Undo Placement, Discard Draft, Delete PO, row Save | S1-R36 (line 240): a toast shows; the result on screen is what is tested. Style only |
| More than ordered on an invoiced job: does the invoice change? | S9-R30, S9-R9: never |
| Reopened preview number; vendor copy quantities; Require Ordering Parts switch text | Question 21; PRD Review T2 and comment item 24; question 103 and Q15/Q18/Q19 |
| Teammate checks on Save and Order | Questions 13 and 14; comment item 58 |
| Undo Placement with ordering off | Question 22; S5-R16 (line 471) |
| Quantity edits after a partial receipt | PRD Review 68 and 69; comment items 18 and 19 |
| Same number typed again in Add Part or Quick Receive; stock number added twice before receipt | Question 17; PRD Review 55 and comment item 31 |
| Tax-only correction (US), no part number, part deleted by a teammate, last line, unsaved carrier box | Already open in OPEN-QUESTIONS.md |
