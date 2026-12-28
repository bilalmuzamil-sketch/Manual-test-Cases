# C: answers against each other, held tests, technical plan, design register

Analysis only. Nothing was written outside C.json and C.md.

## Read

| Source | How |
|---|---|
| `ANSWERS.txt` | lines 1 to 1498, every line (197 answers) |
| Comment of 27 December | every line (62 points and section F) |
| `OPEN-QUESTIONS.md`, `FINISH-NOTES.md`, `HELD-CASES-2026-12-21.md`, older PRD comments read on 24 December | every line |
| `techplan-2026-12-24/FINDINGS.json` (36), `new-questions.json` (9), `sheet/findings.csv` (55 rows) | every entry |
| `DESIGN-DIVERGENCE-REGISTER.json` | every entry, by script |
| PRD v146 | lines 60 to 113, 172 to 384, 395 to 496, 511 to 579, 594 to 624, 637 to 725, 740 to 836, 855 to 943, 1005 to 1062, 1078 to 1111, 1126 to 1153, 1168 to 1203, 1251 to 1377. Other lines by search |
| `live-cases.json` (1,356) and `FIFTH-LIST.json` | by script: hold, held and "not known" wording, then by word for each candidate. Not read in full |
| `READER-FINDINGS.md` | first part and its "Not settled" list; the rest by search |
| `ANSWER-LEDGER.md`, `out/NOTES-1..6.md`, technical plan | by search only |

## Questions kept: 4

1. Delete PO with a partly received part (big)
2. Sell price on a Fixed Line Total line while receiving (small)
3. Not A Separate Vendor Invoice after a return or credit (small)
4. "N Parts Waiting" for a part on no PO (small)

## Held tests

- Held in the fifth list: PR-S9-55 and PR-F5-5-23 to -33 (Milan, point 59), PR-F5-5-40 (open question 1), PR-INV-090 (open question 2). All are on a list already.
- Live tests 10007732, 10007733, 10007734, 10007755 and 10007757 still say they wait for the PO (questions 90 to 93 and 110). Those are answered, and the fifth list retires the five tests.
- The other live HOLD tests wait for a tool or a developer, not for the PO.

## Technical plan and design register

- Every technical plan row marked as waiting for the PO now has an answer: 46 by question 35, 47 by item 1, 48 by item 5, 49 by item 4, 50 by question 122, 51 by Review 10, 52 by question 124, 53 by item 38, 54 by item 52, 55 by question 126. F08 and F13 are replaced by question 44 and item 6.
- All 36 QUESTION entries in the design register point to answered questions. The other 15 are settled or closed.

## Dropped, with what settles each

"Q" is an answer on the question page, "Review" one on the PRD Review page, "item" a point in the comment.

| Candidate | Settled by |
|---|---|
| Destination and PO columns, Review 40 against Q99 | item 37 |
| First row of Quick Receive | Q111, item 37 |
| Number preview on New PO | Q21, item 16 |
| Date of a held correction, S13-R52 against S9-R13 | item 52, Review 78 |
| Freight share in Continue Receiving | Q48, item 40 |
| Cost decimals, Q4 against S1-R19 | item 29 |
| Deleting a PO open on release day, S15-R31 | item 1 |
| Turning Require Ordering Parts back on | Q103 |
| Retry and badge after the account is set | Q83, item 56 |
| First cost typed after the receipt, on a job part with a typed price | S9-R24 (line 704) calls it the first cost, and item 6 replaces a typed price at the first cost; the comment also withdraws the older "kept" answer (Q8 to Milan). No test covers this path on an ordinary receipt |
| Vendor change on a partly received job part | Review 42: the part stays on the job's PO under the new vendor; Review 80 shows how the units split |
| Overdue clock of a part taken off its PO with ordering off | S1-R7 (line 209): approval starts it; item 13 names the only exceptions |
| Status on the work order of that part | S1-R15 (line 214): it is on Receive in both Tasks and the work order |
| Freight line after Not A Separate Vendor Invoice | S13-R50 (line 942) |
| Continue Receiving while a correction waits | S13-N3: open period only, so it is not offered. Payments and credits are blocked by S13-R52 |
| Placed PO with a Draft part in Drafts | S3-R15 (line 354) lists only Draft POs, Parts Missing and freight holds; Review 81 covers the list |
| Receiving more than ordered on a job part | S6-R9 and Q40; the only change from today is the question asked before saving (section 2), so the job part works as today |
| US QuickBooks: credits and additional invoices with tax | item 5; the tax-only case is open question 1 |
| Decimals of the unit cost on the bulk receive page | nothing written, so as today |
| Total Cost on PO detail | item 17 |
