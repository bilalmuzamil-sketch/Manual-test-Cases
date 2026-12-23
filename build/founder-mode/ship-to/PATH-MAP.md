# Ship To — path map (Rule 147 amendment, 18 Dec 2026)

For each flow Ship To changes: every dialog, warning, prompt and gate already on that flow (from any PRD or the ShopView
repository's labels), and the case that combines it with Ship To. Sources read: Ship To PRD v29, tech plan 9 Dec 2026,
Discounts PRD S6-R12 (over-discount warning), Bill To PRD v35 (Credit Hold M2), ShopView repo 9bacf397 (labels only).

| Flow Ship To changes | Existing dialog / warning / gate on that flow | Case that combines it with Ship To |
|---|---|---|
| Ship To field on the work order / part sale card (saves at once, S5-R3) | Invoiced lock M1 (tooltip, toast) | C10005625, C10005626, C10005629 (another tab), C10006556 (refused, same page) |
| | Tax change toast (S9-R4/R5) | C10006535 and the Story 9 cases; C10006552 (two quick picks), C10006555 (double-click) |
| | Permission / history mode read-only | C10005621, C10005623 |
| Create Invoice (invoice keeps a copy of the Ship To) | "Discount exceeds subtotal" over-discount warning (Discounts S6-R12; `OverDiscountWarningDialog`) | C10006551 (S5-E3, PRD v32) |
| | Create Invoice right after a Ship To change (PRD v35: can't be used until the save ends) | C10006550 (Finance tab), C10007804 (part sale), C10007817 (top of the work order), C10007818 (lines bar), C10007828 ("⋮" menu) |
| | No internet: Create Invoice after a Ship To change | C10007827 (held on question 40) |
| | Continue in the over-discount warning while the change saves, fails or waits | C10007825, C10007826 (developer or automated check) |
| | Credit Hold of the Bill To (M2, Bill To PRD S7-R8/R9) | No combined case: a Credit Hold refusal creates no invoice, so no Ship To is copied; Bill To's own C10006548 covers the timing |
| | Invoiced in another tab | C10005629 |
| Change Customer (resets the Ship To, S8-R4) | Change Customer window; Customer warning prompts (Credit Hold, over limit) in edit mode | C10005692, C10005693, C10006543, C10006554 (right after a Ship To change) |
| Print Work Order (S11-R9) | none besides the print itself | C10006540-C10006542, C10006553 (S11-R9, PRD v32) |
| Split / Reopen (S8, copy Ship To and tax) | Split window; reopen action | C10005696, C10005697, C10005698, C10006539 |
| Saved address add / edit / delete on the card (saves at once, S5-R9) | Edit Address window, Delete, "Update All" question (S10) | Story 5/10 cases; C10006557 (edit a saved address, then pick it before the save ends; S5-E5, PRD v32) |
| Asset Ship To pointer (S7) | Asset Save; refusal for another customer's address | C10005677 |
| "Update All" question on a saved address (S10-R9, S10-N5, PRD v36) | Documents the user can't edit; more than 10; more than 500 | C10007847, C10007848, C10007849, C10007850, C10007851 |
| Settings → Taxes, Delete (S9-E1, PRD v35) | "In use" block on Delete | C10007807, C10007820, C10007821, C10007829 |
| Reverse Invoice with a deleted Ship To tax (PRD review question 12) | Reverse Invoice window | C10007819 |
