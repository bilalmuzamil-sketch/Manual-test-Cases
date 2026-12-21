# PO questions — W8 "What must not change" (PO and Receiving)

**For:** Ammar Mughamis (PO) · **Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) ·
**PRD:** Confluence 943128585, version 146 · **Drafted:** 21 Dec 2026 by worker W8 · **Format:** whichever format the coordinator chose for the suite (Rule 131); numbers W8-Q1 to W8-Q8 are draft numbers and get renumbered when merged.

Each question is about something ShopView does now that the PRD either describes differently from the version being built, or does not mention.
The test cases named under each question are written and held until you answer. Our suggestion is given with its reason; it is only a suggestion.

---

### W8-Q1 — Receiving at a new cost: keep the margin, or the newer pricing rule? (high risk)
- **What the PRD says:** S9-R1 and S9-R2 describe today's behaviour "until Tiered Pricing is released": when a part is received at a new cost, the sell price changes to keep the line's margin; a price typed before the part had a cost is kept at the first cost; and the notice reads "Updating the cost also updates the sell price to keep the margin." (section 8, S9-R1 row).
- **What the version being built does:** it already follows the Tiered Pricing way: the first cost sets the price by tier even over a typed price, and the notice reads "Updating the cost also updates the sell price."
- **Why it matters:** this changes the sell price on every received line of every work order. Testers need one rule and one notice to check.
- **Options:** (a) Tiered Pricing reaches production before or with this feature: testers expect the tier rule and the shorter notice. (b) This feature ships first: testers expect keep-the-margin, a typed price kept at first cost, and the longer notice. (c) Something else (please describe).
- **Held cases:** PR-INV-043 (a $60.00 cost / $90.00 price part received at $66.00 → price $99.00 with the longer notice), PR-INV-043-2 (a typed $85.00 price kept when the first cost is $50.00).
- **Our suggestion:** tell us the release order first; if unknown, (a), because that is what will be in the build testers receive, and the PRD text then needs a small update.

### W8-Q2 — Average Cost after a vendor invoice is edited, corrected or deleted (high risk)
- **What ShopView does now:** when someone edits a received inventory part's quantity or cost on an unpaid vendor invoice, the part's Average Cost is recalculated straight away.
- **What the PRD says:** S13-R16 and S13-R61 describe what happens to work-order parts after such an edit, and that a part-number change on an inventory line "moves stock and Avg Cost", but say nothing about Average Cost after a quantity or cost edit, a paid-invoice correction (linked credit or additional invoice), or a deleted vendor invoice.
- **Why it matters:** Average Cost feeds inventory value and margins; a wrong figure is hard to spot later.
- **Options:** (a) All three (unpaid edit, paid correction, deletion) recalculate Average Cost at once, as an unpaid edit does now. (b) Only the unpaid edit does; corrections and deletions leave it. (c) Another rule — please also say what happens when some of those units were already sold or used.
- **Held case:** PR-INV-048 (4 units received at $10.00, cost edited to $12.00 on the unpaid invoice → Avg Cost $12.00).
- **Our suggestion:** (a), because it keeps today's behaviour for the unpaid edit and treats every money change the same way.

### W8-Q3 — What staff see when sending a vendor invoice to Accounting Hub fails (high risk)
- **What the PRD says:** S17-R4 covers a QuickBooks failure (the receipt stays saved, shows in QB Unexported, with Retry). Nothing covers Accounting Hub.
- **Why it matters:** if a send fails silently, a bill never reaches the books and nobody knows.
- **Options:** (a) Same as QuickBooks: the receipt stays saved, the vendor invoice shows it failed, and staff with the right permission can send it again (please name the place). (b) The receipt stays saved and Accounting Hub retries by itself; staff see nothing. (c) Something else.
- **Held case:** PR-INV-080.
- **Our suggestion:** (a), so a failure is always visible and can be fixed by staff.

### W8-Q4 — Which right removes a PO line or deletes a PO (high risk)
- **What the PRD says:** S16-R2: removal and Delete PO use "Vendor and order management › Delete, as today".
- **What ShopView does now:** the screen checks Vendor and order management › Delete, but the server accepts a Part Library and Inventory delete right that several roles also have.
- **Why it matters:** this is a destructive action; testers need to know whether a user with Part Library and Inventory › Delete but not Vendor and order management › Delete can remove a line or delete a PO.
- **Options:** (a) Only Vendor and order management › Delete allows it, on screen and on the server. (b) Either right allows it. (c) Something else.
- **Held case:** PR-INV-077 (user with Part Library and Inventory › Delete only: no Remove Item, no Delete PO).
- **Our suggestion:** (a), because it matches the PRD's words and the screen.

### W8-Q5 — Deleting a work order after its received parts were returned (high risk)
- **What ShopView does now:** if all received parts of a work order were returned and the work order is then deleted, its PO stays on the Purchase Orders list but can't be opened.
- **What the PRD says:** S5-R7: deleting a work order deletes its PO "whether or not its parts are on order".
- **Why it matters:** the PO carries returned lines and vendor invoices; deleting it, or leaving it unopenable, both affect money records.
- **Options:** (a) The PO is deleted with the work order (vendor invoices and returns stay on their own lists). (b) The PO stays listed and can be opened. (c) It stays as it is now.
- **Held case:** PR-INV-018 (written for option a).
- **Our suggestion:** (b) if vendor invoices must keep a PO to point to; otherwise (a) as the PRD says. Please confirm which.

### W8-Q6 — Who sees Receive on the Purchase Orders list and PO detail
- **What the sources say:** an existing test says Receive needs Work orders › Order parts; S6-R2 says receiving from the Purchase Orders list needs Vendor and order management › Create & Edit; S16-R20 says a work-order line can be received with Work orders › Order parts "whichever page Receive was opened from".
- **Why it matters:** testers can't judge the permission cases while the three disagree.
- **Options:** (a) A user with Order parts but not Vendor and order management › Create & Edit sees Receive on both pages for work-order POs. (b) They don't; they receive from the work order only. (c) Something else.
- **Held case:** PR-INV-073 (written for option a).
- **Our suggestion:** (a), because S16-R20 is the more specific sentence.

### W8-Q7 — A work-order PO received short: is anything asked?
- **What the PRD says:** under "Changes from today": "Today a short receipt asks for the Delivery status, and Fulfilled writes the shortfall off and closes the PO." The feature replaces this with Cancel (S5-R5, S5-R6).
- **What ShopView does now:** only an inventory PO asks for the Delivery status. A work-order or part-sale PO received short asks nothing and stays Partial Delivery.
- **Why it matters:** an unexpected question could close POs that should stay open.
- **Options:** (a) After release, Receive Parts asks nothing for any PO; the rest stays open and is cancelled only with Cancel. (b) Work-order and part-sale POs ask something new (please describe). (c) Something else.
- **Held case:** PR-INV-091 (3 ordered, 1 received → no question, stays Partial Delivery with Receive for the other 2).
- **Our suggestion:** (a), because it matches what work-order POs do now and the PRD's Cancel design.

### W8-Q8 — Part-number search on Receive: which "today's search"?
- **What the PRD says:** S6-R5: finding a part on Receive "ignores spaces, hyphens, dots and asterisks … as today's search does".
- **What we know:** our product records show the current part search failing on asterisks and spaces.
- **Why it matters:** testers need to know whether OF51, of-51, OF.51 and OF*51 should all find the same part.
- **Options:** (a) All four forms find the part, on Receive and in the PO search. (b) Only the forms the current search handles (please name them). (c) Something else.
- **Held case:** PR-INV-032 (written for option a).
- **Our suggestion:** (a), because it is what the PRD sentence says.
