# Credit Terms — re-check of Chris Ward's open questions (Task 2), 3 Dec 2026

Sheet 15S4Giqs10rQZ69CSK4RgqoYalryaSqxHM0iWBv7fdVw, range A1:J60, read 3 Dec 2026 with the Google Sheets tool (read only), saved as
`QUESTION-SHEET-2026-12-03.json`: 18 questions (rows 6–17 and 19–24), **column E (answers) empty on every row**. Question 3 is settled (given).
Checked against PRD v10 (read in full) and the tech plan revised 1 Dec 2026 (read in full). Cases held on each question were found by searching
the 342 live TMS cases' full text (title, preconditions, steps, expected) for "question N", and by meaning (topic words), not by refs.

## Summary

| Q | Verdict | Cases held on it today | What becomes of them |
|---|---|---|---|
| 1 | STILL OPEN (recommend withdrawing) | none | — |
| 2 | STILL OPEN (recommend withdrawing) | 723867 (S1-03) mentions it in its note; it is not held | KEEP; the note line can stay |
| 4 | **SETTLED** | 724105 (S11-20) | UPDATE V10-U04 (A/R Aging Collection) + NEW V10-N02 (work order), split |
| 5 | **SETTLED for the note**; the Credit Terms Log half is re-asked as new question 22 | 723999 (S4-35) | UPDATE V10-U01 (released) |
| 6 | **SETTLED** | 724000 (S4-36) | UPDATE V10-U02 (released) |
| 7 | **SETTLED** | 724046 (S7-10) | UPDATE V10-U03 (released) + NEW V10-N03 |
| 8 | STILL OPEN (design) | 724206 (D-50, held design version) | stays held |
| 9 | STILL OPEN (design) | 724207 (D-51, held); 724164 (D-10) notes it | stay as they are |
| 10 | STILL OPEN (design) | 724208 (D-52, held); 724177 (D-15) notes it | stay |
| 11 | STILL OPEN (design) | 724209 (D-53, held) | stays held |
| 12 | STILL OPEN (design) | 724157 (D-01), 724173 (D-11), 724174 (D-12), 724175 (D-13), 724178 (D-16), 724179 (D-17), 724182 (D-19): one look attribute each "depends on question 12" | stay |
| 13 | STILL OPEN (text reworded) | none | no case until answered (no_manual_case row) |
| 14 | STILL OPEN (text reworded) | none | — |
| 15 | STILL OPEN (text unchanged) | none | — |
| 16 | STILL OPEN (text unchanged) | none | — |
| 17 | STILL OPEN (text unchanged) | none | — |
| 18 | **SETTLED** (by the PRD; the plan now agrees for Make Default) | none held; 723936 (S2-36) already follows the PRD | KEEP 723936; NEW V10-N07 (Delete after a rename) |

Totals: SETTLED 5 (4, 5 for the note, 6, 7, 18) · OBSOLETE 0 · STILL OPEN 12 (1, 2, 8–17; 5's log half re-asked as 22).

## Reason lines to quote (SETTLED)

- **Q4 — SETTLED.** PRD v10 S5-R8 (changed 30 Nov 2026, Chris ruling): "Every other screen that shows a customer's term, including A/R Aging
  Collection and the work order, shows the plain name." That is option (a).
- **Q5 — SETTLED for the move note.** PRD v10 S4-R11: "{old term} is the term's plain name in the shop's spelling, never with "(Inactive)"". That
  is option (a) for the note. The question also asked about the Credit Terms Log ("{n} customers from {from} to {to}", S12-R3), which v10 does
  not answer; it is re-asked on its own as new question 22. The held case 723999 checks the note only, so it is released.
- **Q6 — SETTLED.** PRD v10 S4-R11: "even when the customer's stored text differs in capitals or spaces (a customer stored as "NET 30" reads "from
  Net 30")." That is option (a).
- **Q7 — SETTLED.** PRD v10 S7-R8: "the due date is recalculated from the term the invoice holds (S7-R7), never the customer's current term …
  Example: an invoice dated Oct 5 on Net 30 whose customer was later moved to Net 60, re-dated Oct 10, is due Nov 9." That is option (a).
- **Q18 — SETTLED.** The PRD itself answers it (option (a)): Story 2 Error Handling, "Someone else changed this credit term. Reload the page and try
  again." (the term was changed by another user after the page loaded, and did not become in use or the default, S2-E2), and S2-E2 "If a term …
  is changed by another user after the page loaded, the save is refused". The plan revised 1 Dec 2026 now builds it for Make Default ("S2-E2
  version check on Make Default"); it still lists no such refusal for Delete, which is reported to the QA lead as a plan contradiction (not a PO
  question). Recommend withdrawing the row (Rule 131 amendment of 13 Nov 2026: copy kept, row deleted).

## STILL OPEN — does "What we know today" need rewording?

- **Q1 — yes.** New text: "Story 11 still lists S11-R14 and then S11-R16 in version 10 (1 Dec 2026). The engineers' plan (revised 27 Nov 2026)
  says S11-R15 existed in an earlier page edit and was removed on 26 Nov ("S11-R15 no longer exists"); no change-log row records it." Recommendation
  to the QA lead: withdraw it — no case depends on it and the plan explains the gap (L-20: a question must be needed).
- **Q2 — yes.** New text: "S1-R5 is unchanged in version 10. The engineers' plan (revised 1 Dec 2026) gives a term only five kinds (COD, Due on
  Receipt, Credit Hold, Net days, day of the following month), so nothing on the Credit Terms page falls under "any other term"; in a customer's
  dropdown, text that matches no term shows after the active terms (S5-E2), not in the S1-R5 place." Recommendation: withdraw — the live case
  checks every kind a shop can create and is not held.
- **Q8 — no change.** S1-R8 and §8 keep "You can charge the invoice to the customer's account instead of taking payment."; the design is
  byte-identical to 23 Oct (DESIGN-CURRENCY-2026-12-03.md); the plan copies the PRD text (Appendix A). Still open.
- **Q9 — no change.** S1-N2 / §8 still "in place of the table"; the plan builds "'No inactive terms' (S1-N2)" without saying whether the headings
  stay. Still open.
- **Q10 — no change.** S3-R5 unchanged; the plan does not say whether the line shows while only the name is wrong. Still open.
- **Q11 — small addition.** Add: "The engineers' plan (revised 1 Dec 2026) follows the spec: the Name uses a "has typed" rule ("the `hasTypedName`
  lazy rule (S3-R10)")." Still open because it is a design-vs-spec question.
- **Q12 — no change.** Design unchanged; still open.
- **Q13 — yes.** New text: "The spec (version 10) still says only: S4-E1 "A customer ticked in the window whose term another user changed meanwhile
  is left alone and not counted in the toast." The engineers' plan (decision D32, revised 27 Nov 2026) cancels the whole move when a ticked
  customer was deleted and records the sign-off as "follow as per plan, Chris also agrees" — if that is right, please just confirm (a)."
- **Q14 — yes.** New text: "S3-R9 (version 10) still says "ignoring capitals and spaces". The engineers' plan (decision D30, now ADD-3) also
  ignores accents and was signed off by engineering on 27 Nov 2026; the plan says additions users can see also need your OK, which it does not
  record."
- **Q15 — no change** (D34 unchanged; version 10 still silent).
- **Q16 — no change** (D29 unchanged; version 10 Story 5 Error Handling still names New Customer only).
- **Q17 — no change** (D25 unchanged; version 10 still silent).

## Design questions 8–12 (coordinator's item 4c)

All five are still open: PRD v10 did not touch S1-R8, S1-N2, S3-R5, S3-R10 or the look; the design canvas is byte-identical to the 23 Oct drive;
the plan follows the PRD on each (Appendix A copies the PRD tooltip text; S3-R10 "has typed" rule) and adds nothing about headings, the blue line
with a wrong name, or which pictures to follow. Their held cases (D-50 … D-53) and the seven look cases that name question 12 stay as they are.

## New questions

Drafted in `NEW-QUESTIONS-2026-12-03.md`: 19 (S8-R6 QuickBooks, with the design caption), 20 (Vendor Bill Export calendar), 21 (QuickBooks
999-day clamp), 22 (Credit Terms Log naming of a deactivated source term).
