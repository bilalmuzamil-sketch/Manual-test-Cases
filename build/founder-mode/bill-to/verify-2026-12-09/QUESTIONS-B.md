# Bill To, worker B (scope B): PO questions, 9 Dec 2026

**PO questions: none.**

Every case in scope B was checked against PRD v27 (8 Dec 2026), the epic and every ticket under it (read 9 Dec), the tech plan (rev 4)
and the current design (1796737277-68ef). Where the sources differ in scope B, a source we hold already settles it, so no question passes
the skill 07 §6.0 check (lesson L-20):

| Where the sources differ | What settles it | Cases |
|---|---|---|
| The Jira stories (last edited 1 Dec) still carry older PRD wording. SV-12309 S7-R5 reads "The Over Credit warning measures the Bill To's limit ... it never blocks." PRD v27 S7-R5 reads "The work order's "Over limit" badge (S7-R11) measures the Bill To's limit ... No new warning appears at invoice creation." The same kind of difference appears in S7-R6 (banner place), S9-R2 ("marked Billing" against "whose Department is Billing"), S16-R7, S17-R4/R4a/R4b, S18-R2 and S19-R5/R6. | Rule 32: the latest source wins. PRD v27 is newer, and each story says "Full rules ... Bill To PRD". The cases follow PRD v27. | 10000735, 10000737, 10000768, 10000837, 10005345, 10005346 to 10005348, 10000848, 10000858 |
| The design's M7 picture (GettingPaid, "Reverse, deposit only") shows "Reverse the deposit before reversing." with "Open Deposits". PRD v26 and v27 M7 read "Reverse the payment that applied it before reversing." with "Open Payments". | Chris Ward's ruling (Slack, 8 Dec, answer 5) and PRD v26. The cases already say the picture is out of date. | 10000792, 10005480, 10005909 |
| The design cover once said the AccountingHub v4 event was "not built yet" (register BT-D12). | The current cover says invoices billed to someone else reach AccountingHub "under the Bill To, in the same format as today (PRD Story 18)", which matches PRD v27 S18-R2. The register row is stale (worker C). | 10000848, 10000850 to 10000852, 10005190 |
| The PRD does not say what happens to a deposit at Create Invoice. | Tech plan rev 4 D21 says auto-apply takes the active deposits on the invoice's own account. The PRD says nothing that conflicts, so the case follows the plan. | 10000875, 10000851 (drafts) |

## Notes for the coordinator (not PO questions)
- **Possible duplicate.** 10005332 (Totals and balances, scope B) and 10005351 (What must not change, scope A) have the same title,
  "The asset's Invoices tab names the customer the work was for, not the payer". 10005332 also has a self-billed control row. Keep one
  of them, with the QA lead's go-ahead. Two other pairs overlap without being duplicates: 10000876 with 10005195 (Sales by Customer),
  and 10005183 with 10005353 (Sales by Rep). Each pair uses different data.
- **Not testable by hand, so no case was drafted.** S10-R9 / M5 (a payment that uses another customer's deposit or credit, also from
  AccountingHub), S7-R10 (any capitalization of Credit Hold), S16-E1 (the charge-then-refund window), the portal webhook payload and
  deposit-check endpoint, and the AccountingHub contracts gate. All are developer checks.
- **Tech plan against PRD contradictions (Rule 144)** belong to worker D's sheet and are not repeated here.
