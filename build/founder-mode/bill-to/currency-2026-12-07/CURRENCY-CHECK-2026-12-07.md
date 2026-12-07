# Bill To, currency check (7 Dec 2026)

Live TMS folder 10000025: 361 cases (336 created by Bilal Muzamil, 25 by Vladimir Tomovic), newest edit 2 Dec 2026 16:24Z.
Suite format (Rule 117, 16th amendment): NO quotes and no "References from Design" block (0 of 361 carry them).

| Source | Last check | Now | Result |
|---|---|---|---|
| PRD, Confluence 1003585538 | v24 (2 Dec) | v24 (2 Dec 15:25, Chris Ward) | unchanged |
| Epic SV-12289 and tickets | 1 Dec | 2 tickets updated 2 Dec | see below |
| Tech plan | rev 4 (27 Nov) | SV-13498 records decision D22 on 2 Dec ("no separate prep PR"); shared copy on PowerTools needs a login | may have a newer revision; ask the QA lead for the current file |
| Design 2prSHgwt2tWCz96QD2DWkd | 1796113750-b233 (1 Dec) | 1796330709-a76b (2 Dec, PRD v22 build) | 4 boards changed, see below |

## Tickets
- SV-13232 (Phase 5, updated 2 Dec 08:52): adds "deposit link paid after Change Customer on an invoiced work order is accepted" (S10-R4, S16-R7, PRD v22) = covered by 10005345; and D21 "Reverse, change the Bill To, invoice again while the work order holds a deposit taken under the old payer: the deposit stays held and is not applied".
  **D21 has NO case.** The 1 Dec ledger note says it was covered; it was not: REVIEW-B.json (1 Dec) left it undrafted because it waited on the portal deposit-link question, which PRD v22 S16-R7 settled on 2 Dec. GAP: 1 new case.
- SV-13498 (Phase 0, updated 2 Dec 02:46): now "in the feature PR" (D22, no prep PR) and a check a tester can do: the Customers list, asset Invoices tab and contact view load with Bill To rows = covered by 10005352. Ledger outcome NO-CASE -> COVERED.

## Design 1796330709-a76b (files kept in design-2026-12-07/files/project)
Unchanged: AssetTab, DefaultBillTo, DeletePayer, Main, design system. Changed (text diff read in full):
- BillJob (p2): new row "Long Bill To names, and the current Bill To's place in the list" (S3-R10, S3-R3; pictures after-p2-long-bill-to-hover, after-p2-phone-long-bill-to(-tap), after-p2-current-bill-to-a-z). Design adds: "On a locked field the same tooltip shows the full name first, then the lock reason" (PRD S3-R10 is silent on locked fields).
- Blocked (p3): caption only ("Rechecked again on the PRD v22 build").
- GettingPaid (p5): new picture "Reverse, deposit only (M7)" (S11-R5a).
- ServiceFor (p4): new row "Province and postal code never split" (S8-R3a, S8-R3), legacy and modern.
- canvas.json: board heights only.
Behaviour cases exist for all four (10005473, 10005474, 10005313, 10000792, 10005478, 10005479, written 2 Dec from PRD v22).
Missing: "Design:" cases for the four new picture rows, and a case for the locked-field tooltip (full name, then lock reason).

## Proposed named set (Rule 122 ask)
1 new D21 case; up to 5 new "Design:" cases (long name look desktop/phone, current Bill To highlighted in the work order list, M7 window, province/postal look) incl. the locked-field tooltip; pictures attached to the 6 behaviour cases; ledger rows SV-13232/SV-13498 corrected; new cases added to run 62.
