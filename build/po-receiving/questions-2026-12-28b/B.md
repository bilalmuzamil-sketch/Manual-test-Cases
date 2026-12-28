# B: PRD v146 lines 726 to 1378 (Stories 10 to 19 and section 8)

Analysis only. Nothing was written outside B.json and B.md.

## Read

| Source | Lines read |
|---|---|
| PRD v146 (`sources/CONFLUENCE-943128585-v146-read-2026-12-21.md`) | 726 to 1378, every line; other lines by search |
| `ANSWERS.txt` | 1 to 1498, every line (197 answers) |
| Ammar's comment of 27 December | every line (62 items and section F) |
| Older comments read on 24 December | every line |
| `OPEN-QUESTIONS.md` | every line |
| Live tests (1,356), tech plan, review decisions, design texts | by search only, not in full |

## Questions kept: 5

1. Dividing a freight credit over several jobs (big)
2. Changing saved freight in Edit Vendor Invoice (big)
3. Crediting a vendor charge (small)
4. A vendor credit that can't reach QuickBooks (small)
5. Status and later changes after Mark as Exported (small)

Questions 1 and 2 should be sent together: they need the same rule.

## Dropped, with what settles each

"QP" is an answer on the question page, "PR" one on the PRD Review page, "item" a point in the 27 December comment.

| Candidate | Settled by |
|---|---|
| Cancel or X in Add Freight | QP 48, item 40 |
| Leftover cents, and which line is first | QP 45 and 47, item 41 |
| Job with a $0.00 freight share | QP 46, item 41 |
| Freight on Complete, invoiced, Internal or No Charge jobs | QP 50 and 57, S11-R20 |
| Charge freight box with Don't split | QP 51 |
| Tax on a part sale's freight | QP 52 |
| Freight after a split work order | PR 34, item 42 |
| Freight in Subtotal, discounts and reports | PR 23, QP 53, item 42 |
| Processing Fee includes freight | S11-R23 (line 796), Q14 |
| Where Mark Reviewed shows | QP 55, item 43 |
| Fixing or deleting a carrier invoice; no Create Credit on it | PR 37, item 50, S7-R19 (line 601) |
| Vendor invoice number already used | QP 60 and 65, item 47 |
| Core charge edit | PR 5, item 3 |
| Part number change and header fields on a paid invoice | QP 66 and 67, S13-R16 (line 878) |
| Date of a closed-period correction | PR 78, item 52 |
| QuickBooks check before a receipt is added | PR 7, item 55 |
| QuickBooks refuses a delete | QP 124, item 55 |
| Someone paid while the delete question is open | QP 126, item 49 |
| Holds in shops with no accounting system; account holds and Retry | QP 82 and 83, item 56 |
| Failed send to Accounting Hub | QP 87, item 56 |
| Words of the QuickBooks reasons | QP 86 |
| US QuickBooks tax on bills | PR 9, item 5 |
| Discount below $0.00 | Q8 and Q16 |
| History that is empty or fails to load | QP 75 |
| Audit Log names and which ⋮ menu has it | QP 74 and 76, item 57 |
| Alternate numbers, and lists matched by part number | QP 70 and 71 |
| Purchase Orders columns | QP 72, item 20 |
| Open API points | PR 10, 17, 25, 27, Q20 |
| Receive Later on Tasks; Part Library viewers | QP 79 and 80, item 34 |
| Rights on QB Unexported | PR 30 |
| Total Cost; default tax and cores | PR 46 and 52, item 53 |
| Cancelled duplicate: status, export, number, row menu | PR 51 and 77, item 48 |
| Closed Internal and No Charge jobs | QP 64, S13-R66 (line 908) |
| Vendor Credit Memo export "(new)" (line 877) | The export already exists: the tech plan (line 2253) only modifies it. "New" means linked credits now appear in it. No live test covers it yet |
| Not A Separate Vendor Invoice acts without asking first | Not a gap: the PRD names no confirmation step (S13-R50), and the design's saved texts hold only the result message, no question. The board itself was not opened again |
| Tax after a vendor change on an unpaid invoice | S13-R61 (line 879): "as an unpaid vendor invoice edit works today" |
| Number check on a correction's own number | S13-R16 (line 878): the S13-R4 check applies; item 47 gives the message |

## Dropped without a settling line

Too rare or too small to ask. Each could still be raised if the QA lead wants it.

| Candidate | Why dropped |
|---|---|
| Accounting Hub can't post the reversal after a vendor invoice is deleted (S13-R57, S18-R11) | No line says where staff see it. It needs a system failure that a tester can't cause |
| A third location types a different printed total while the shares still fit (S13-R47 against S13-R40) | Three locations sharing one invoice with a mistyped total. The two rules can be read differently |
| Exact words of "who can clear this hold" for each hold (S13-R63) | Only one example is given. Tests check that the line shows, not its words |
| Success messages of the hold buttons (Confirm Location Share, Correct Printed Total, Confirm Correction) | No words given except for Confirm Separate Documents. Tests check the result, not a message |
| Every Qty Received set to 0 on an unpaid invoice that also has freight | S13-R61 allows 0. What the freight does is partly covered by question 2 |
