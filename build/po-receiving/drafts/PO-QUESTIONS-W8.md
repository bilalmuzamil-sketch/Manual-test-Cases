# PO questions — W8 "What must not change" (PO and Receiving)

**For:** Ammar Mughamis (PO) · **Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) ·
**PRD:** Confluence 943128585, version 146 · **Drafted:** 21 Dec 2026 by worker W8, re-checked the same day against the review-decisions digest (all 464 lines) and PRD v146 · **Format:** whichever format the coordinator chose for the suite (Rule 131); numbers W8-Q1 to W8-Q5 are draft numbers and get renumbered when merged.

Each question is about something ShopView does now that the PRD either describes differently from the version being built, or does not mention.
The test cases named under each question are written and held until you answer. Our suggestion is given with its reason; it is only a suggestion.

---

### W8-Q1 — Receiving at a new cost: which rule will testers see at release? (high risk)
- **What is already settled:** the price changes automatically, with no Keep / Apply choice (review item IT-55), and on December 10 you settled that receipts follow Tiered Pricing's first-cost price and notice from Tiered Pricing's release (S9-R2; review note R23, OP-1).
- **What the PRD says until then:** S9-R1 and S9-R2: when a part is received at a new cost, the sell price changes to keep the line's margin (new cost × current price ÷ previous cost); a price typed before the part had a cost is kept at the first cost; and the notice reads "Updating the cost also updates the sell price to keep the margin." (section 8, S9-R1 row).
- **What the version being built does:** it already follows the Tiered Pricing way: the first cost sets the price by tier even over a typed price, and the notice reads "Updating the cost also updates the sell price."
- **What is still open:** which of the two releases reaches production first, so testers know which rule and which notice to expect on this feature's build.
- **Options:** (a) Tiered Pricing reaches production before or with this feature: testers expect the tier rule and the shorter notice. (b) This feature ships first: testers expect keep-the-margin, a typed price kept at first cost, and the longer notice. (c) Something else (please describe).
- **Held cases:** PR-INV-043 (a $60.00 cost / $90.00 price part received at $66.00 → price $66.00 × $90.00 ÷ $60.00 = $99.00, with the longer notice), PR-INV-043-2 (a typed $85.00 price kept when the first cost is $50.00).
- **Our suggestion:** tell us the release order; if it is not known yet, (a), because that is what the build testers receive does today.

### W8-Q2 — What staff see when sending a vendor invoice to Accounting Hub fails (high risk)
- **What the PRD says:** S17-R4 covers a QuickBooks failure (the receipt stays saved, shows in QB Unexported, with Retry). Nothing covers a failed send to Accounting Hub.
- **Why it matters:** if a send fails silently, a vendor invoice never reaches the books and nobody knows.
- **Options:** (a) Same as QuickBooks: the receipt stays saved, the vendor invoice shows it failed, and staff with the right permission can send it again (please name the place). (b) The receipt stays saved and Accounting Hub retries by itself; staff see nothing. (c) Something else.
- **Held case:** PR-INV-080.
- **Our suggestion:** (a), so a failure is always visible and staff can fix it.

### W8-Q3 — Deleting a work order after its received parts were returned (high risk)
- **What the PRD says:** S5-R7 (v146): "Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order."
- **What ShopView does now:** if all received parts of a work order were returned and the work order is then deleted, its PO stays on the Purchase Orders list but can't be opened. So "as today" and "its PO is deleted" point different ways for this one case.
- **Why it matters:** the PO carries the returned lines and their vendor invoices; deleting it, or leaving it listed but unopenable, both affect money records.
- **Options:** (a) The PO is deleted with the work order (its vendor invoices and returns stay on their own lists). (b) The PO stays listed and can be opened. (c) It stays exactly as it is now (listed, cannot be opened).
- **Held case:** PR-INV-018 (written for option a).
- **Our suggestion:** (b) if vendor invoices must keep a PO to point to; otherwise (a), as the PRD sentence says.

### W8-Q4 — Who sees Receive on the Purchase Orders list and on PO detail
- **What the sources say:** S6-R2 says choosing a missing vendor from the Purchase Orders list needs Vendor and order management › Create & Edit; S16-R20 and review item IT-83 say a work-order line can be received with Vendor and order management › Create & Edit or Work orders › Order parts, "whichever page Receive was opened from"; review item IT-46 says receiving is checked per line, by the line's destination, with lines the user can't receive shown read-only; and an existing test says Receive on the list needs Work orders › Order parts. None of them says plainly whether the Receive button itself shows on the Purchase Orders list and PO detail for a user with only Work orders › Order parts.
- **Why it matters:** testers can't judge the permission cases while these read differently.
- **Options:** (a) A user with Work orders › Order parts but not Vendor and order management › Create & Edit sees Receive on both pages for work-order POs. (b) They don't; they receive from the work order or Tasks only. (c) Something else.
- **Held case:** PR-INV-073 (written for option a).
- **Our suggestion:** (a), because S16-R20 is the most specific sentence and matches IT-83.

### W8-Q5 — A work-order PO received short: is anything asked?
- **What the PRD says:** under "Changes from today": "Today a short receipt asks for the Delivery status, and Fulfilled writes the shortfall off and closes the PO." The feature replaces this with Cancel the Rest (S5-R5, S5-R6). Your December 13 answer (carried into v0.70) also says bulk receive drops the Delivery status dialog.
- **What ShopView does now:** only an inventory PO asks for the Delivery status. A work-order or part-sale PO received short asks nothing and stays Partial Delivery.
- **Why it matters:** an unexpected question could close POs that should stay open.
- **Options:** (a) After release, Receive Parts asks nothing for any PO; the rest stays open and is closed only with Cancel the Rest. (b) Work-order and part-sale POs ask something new (please describe). (c) Something else.
- **Held case:** PR-INV-091 (3 ordered, 1 received → no question, stays Partial Delivery with Receive for the other 2).
- **Our suggestion:** (a), because it matches what work-order POs do now and the Cancel the Rest design.

---

## Withdrawn — not for the sheet (copy kept here; the sources already answer them)

- **Old W8-Q2 — Average Cost after a vendor invoice edit (INV-48).** Answered by review item IT-31 and PRD v146 S9-R12, S9-R18 and S13-R61: a cost or quantity change re-averages the stock still on hand, and units already used keep their cost. Case PR-INV-048 released; PR-INV-048-2 added (4 filters at $10.00, 2 used, cost edited to $12.00 → Avg Cost $12.00 on the 2 on hand, the work order's parts still cost $10.00).
- **Old W8-Q4 — Which right removes a PO line or deletes a PO (INV-77).** Answered by review items IT-49, IT-66 and OQ-67 and PRD v146 S16-R2: Vendor and order management › Delete, as today, and no role gains or loses a right. Case PR-INV-077 released and reworded (Delete PO lives in the PO detail ⋮).
- **Old W8-Q8 — Part-number search on Receive (INV-32).** Answered by review item OQ-21: today's code already ignores asterisks and spaces, and Receive's search reuses today's normalisation, as S6-R5 says; review item IT-104 keeps search ignoring dots while the duplicate check starts counting them. Case PR-INV-032 released.
