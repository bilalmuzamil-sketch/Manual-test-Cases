# Ship To — path map (Rule 147 amendment, 18 Dec 2026)

For each flow Ship To changes: every dialog, warning, prompt and gate already on that flow (from any PRD or the ShopView
repository's labels), and the case that combines it with Ship To. Sources read: Ship To PRD v29, tech plan 9 Dec 2026,
Discounts PRD S6-R12 (over-discount warning), Bill To PRD v35 (Credit Hold M2), ShopView repo 9bacf397 (labels only).

| Flow Ship To changes | Existing dialog / warning / gate on that flow | Case that combines it with Ship To |
|---|---|---|
| Ship To field on the work order / part sale card (saves at once, S5-R3) | Invoiced lock M1 (tooltip, toast) | C10005625, C10005626, C10005629 (another tab), C10006556 (refused, same page) |
| | Tax change toast (S9-R4/R5) | C10006535 and the Story 9 cases; C10006552 (two quick picks), C10006555 (double-click) |
| | Permission / history mode read-only | C10005621, C10005623 |
| Create Invoice (invoice keeps a copy of the Ship To) | "Discount exceeds subtotal" over-discount warning (Discounts S6-R12; `OverDiscountWarningDialog`) | C10006551 (held, question 30) |
| | Create Invoice right after a Ship To change | C10006550 (held, question 30) |
| | Credit Hold of the Bill To (M2, Bill To PRD S7-R8/R9) | No combined case: a Credit Hold refusal creates no invoice, so no Ship To is copied; Bill To's own C10006548 covers the timing |
| | Invoiced in another tab | C10005629 |
| Change Customer (resets the Ship To, S8-R4) | Change Customer window; Customer warning prompts (Credit Hold, over limit) in edit mode | C10005692, C10005693, C10006543, C10006554 (right after a Ship To change) |
| Print Work Order (S11-R9) | none besides the print itself | C10006540-C10006542, C10006553 (held, question 32) |
| Split / Reopen (S8, copy Ship To and tax) | Split window; reopen action | C10005696, C10005697, C10005698, C10006539 |
| Saved address add / edit / delete on the card (saves at once, S5-R9) | Edit Address window, Delete, "Update All" question (S10) | Story 5/10 cases. **Timing on one page not yet covered** (edit a saved address, then pick it before the save ends): listed for the QA lead, 18 Dec 2026 |
| Asset Ship To pointer (S7) | Asset Save; refusal for another customer's address | C10005677 |
