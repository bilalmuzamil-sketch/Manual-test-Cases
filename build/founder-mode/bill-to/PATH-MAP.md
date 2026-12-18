# Bill To — path map (Rule 147 amendment, 18 Dec 2026; lesson L-29, SV-14445)

For each flow Bill To changes: every dialog, warning, prompt and gate already on that flow (from any PRD or the ShopView
repository's labels), and the case that combines it with Bill To. Sources read: Bill To PRD v35, tech plan 9 Dec 2026,
Discounts PRD S6-R12 (over-discount warning), ShopView repo 9bacf397 (labels only).

| Flow Bill To changes | Existing dialog / warning / gate on that flow | Case that combines it with Bill To |
|---|---|---|
| Bill To field on the work order / part sale card (saves at once, S3-R5) | Invoiced lock (M4) and deposit lock (M1) toasts | C10000715, C10000716, C10000700, C10000705 |
| | Save fails: standard error toast, field keeps its previous value | C10006546 (message branch), C10000715 |
| Create Invoice (invoice to the Bill To, S7-R1) | "Discount exceeds subtotal" over-discount warning (Discounts S6-R12) | C10006545 (SV-14445, expect fail) |
| | Create Invoice right after a Bill To change | C10006546; C10006549 (double-click) |
| | Credit Hold M2 (banner, tooltip, toast) | C10000737, C10000742 (another tab), C10006548 (right after the change), C10005326 (selected work orders) |
| | PO is required setting of the payer | C10000733, C10000734 |
| | Stale page / customer changed in another tab | C10005329, C10005330 |
| Add Deposit (deposit lands on the Bill To, S10-R2) | Create Deposit window | C10000716 (another tab), C10006547 (right after the change) |
| | Portal deposit link and card reader (S16) | C10006520, C10006521, C10006526 |
| Change Customer | Deposit held refusal | C10005321, C10005955 |
| Reverse invoice | Paid / partly paid / deposit warnings | C10000789, C10000790, C10000792, C10005481 |
| Delete customer | Default Bill To window, work order refusal | C10000794, C10000795, C10000800, C10000802, C10000803, C10000804 |
