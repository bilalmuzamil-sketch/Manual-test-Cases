# Bill To — Chris Ward's answers, read 2 Dec 2026

Sheet: https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (column E, read in full 2 Dec 2026; Chris numbered
his answers 1-19 in his own order, the sheet's question numbers are on the left). Chris published PRD v22 the same day
("v22: Bilal QA answers 2026-12-02", Confluence 1003585538 version 22, 2026-12-02T13:46Z); diff in
`../sources/PRD-DIFF-v21-to-v22-2026-12-02.txt`. Where v22 states the answer, v22 is the source; Q10 and Q12 are only on the sheet.

| Q | Answer (verbatim) | In PRD v22 |
|---|---|---|
| 1 | "1. (a) The button needs both permissions. Missing either one, the message shows with no button. The screen each button opens needs both, so this matches the build." | S5-N1, S5-N2 |
| 2 | "2. (b) Nothing. The customer is not paying, so its own Credit Hold does not apply (S7-N1, S7-R11). If the Bill To on the invoice is on Credit Hold, the banner reads as today." | S7-N4 |
| 3 | "3. (a) The payer, the same as on a work order. Part sales use the same status card, so the build already does this. PRD S7-R11 will say \"work order or part sale\"." | S7-R11 |
| 4 | "4. (a) As the spec: \"(this customer)\" first, then every customer A to Z, with the current Bill To in its A to Z place. Test with a Bill To inside the first 50 names. The page 3 design pictures will be retaken." | S3-R3 (adds: listed second when not in the first 50) |
| 5 | "5. As built, which is neither (a) nor (b): with permission, the red message shows only its action button (\"Go To Invoice\" or \"Open Deposits\"), no Close. Without permission, the same red message shows with the standard close button every error message has. Both fade after 10 seconds. This is a click, not a server refusal, so the 3-second \"Please try to resolve this.\" rule does not apply. The design picture with both buttons will be fixed." | Section 8 intro |
| 6 | "6. (a) Keep Cancel and Save, as drawn. It is the app's standard form window. PRD S1-R4 will list \"Cancel\" and \"Save\"." | S1-R4 |
| 7 | "7. (a) Cancel, Remove, as drawn. It is the app's standard confirmation window. PRD S12-R4 and message D8 will be reordered." | S12-R4, D8 |
| 9 | "8. (b) Show \"...\" and the full name on hover or tap. A developer adds this; PRD Story 3 gets one line." | S3-R10 |
| 10 | "9. (a) Sideways scrolling inside the table at 1440 is fine when the Bill To column shows. Check that the page itself never scrolls sideways." | sheet only |
| 12 | "10. (a) As drawn. It is the app's standard search list, the same as the Customer and Asset fields. Check that the whole list is readable and clickable." | sheet only |
| 13 | "11. (a) As drawn: where today's Credit Hold banner already sits (under the tab bar, above the lines or the document). Part sales: Finance tab. PRD S7-R6 \"page header\" will be reworded." | S7-R6 |
| 19 | "12. (a) The same format as the Bill To block, per S8-R3. A developer fixes the Customer block; the design pictures will be retaken." | S8-R3 (unchanged) |
| 21 | "13. (a) X's name. The invoice still bills X (S5-R1a). After Reverse, the field shows the work order's Bill To. A developer adjusts tech plan D23 for this case." | S5-R1a |
| 22 | "14. (a) When someone else is billed, saving Edit Work Order asks: \"Are you sure you want to save this work order? The Bill To customer, [Bill To], is on Credit Hold and the work order will not be able to be invoiced.\" When the customer pays for itself, today's words stay. Added to the PRD as message N3." | S7-R5b, N3 |
| 23 | "15. (b) New reason once the invoice is marked as exported: \"Invoice [number] was marked as exported, so this payment is not sent automatically. Export it or mark it as exported.\" Added to the PRD as message Q3." | S17-R4b, Q3 |
| 24 | "16. (c) Billed to someone else, deposit applied, no payment: the \"Warning\" window reads \"This invoice has a deposit from [Bill To] applied. Reverse the deposit before reversing.\" with \"Open Deposits\" and \"Close\" (new message M7; same permissions as Open Payments). If a payment is also applied, M6 shows. A self-billed invoice stays as today." | S11-R5a, M7 |
| 25 | "17. (a) Never split. The province or state and the postal or ZIP code always stay together on one line, in every address block, modern and legacy. PRD S8-R3 gets the line; the legacy picture will be retaken." | S8-R3a |
| 26 | "18. (a) Intended. It becomes the 9th change on the release day list." | Release day list |
| 27 | "19. (b) Accept the payment. While invoiced, the invoice's Bill To counts (as for the locked field, S5-R1a), and it did not change. PRD S16-R7 will say so, and SV-13232 will be updated to expect the payment to go through." | S16-R7 |

QA lead, 2 Dec 2026: "Named set + new cases (Recommended)".
