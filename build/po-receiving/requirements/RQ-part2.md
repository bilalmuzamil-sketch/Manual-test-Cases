# PO and Receiving — Requirements extract, part 2 (Stories 6–13)

**Feature:** Fast, Flexible Purchase Orders and Receiving (squad "PO and Receiving"), Jira epic SV-13714  
**Source:** Confluence PRD page 943128585, **version 146** ("Draft v1.3", 20 Dec 2026, owner Ammar Mughamis)  
**File read:** `build/po-receiving/sources/split/PRD-part2-story6-to-story13.md` — 106,563 characters (107,530 bytes)  
**Character ranges read:** 0–20,000 · 20,000–40,000 · 40,000–60,000 · 60,000–80,000 · 80,000–100,000 · 100,000–106,563 (end). **100% read.**  
**Extracted:** 2026-12-21. Verbatim blocks are copied programmatically from the source file (no retyping), so they are byte-exact, including the source's Markdown escapes (`\[number\]`).

**How to read each block.** *Verbatim* is the expected-behaviour source. *Testable behaviours*, *Data needed*, *Numbers* and *Unclear* are the extractor's plain-word notes (not PRD text). *Screen / labels — quoted in PRD* and *"As today" sentences* are pulled automatically from the verbatim text; *Screen / labels — also named* are other on-screen names in the text. Worked examples marked "own" are computed by the extractor from the PRD formula; PRD examples are restated.

---


## Story 6: Receive actual quantities in one flow

**Story context (verbatim, from the PRD):**

> As an employee receiving parts, I want to record the delivery from the page where I started so I can avoid re-entering the vendor and invoice for every PO.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts (modal), from Tasks and from a PO, and today’s bulk receive page from the Purchase Orders list; boards 2.3 (Receive on a PO saved as a Draft), 3.1, 3.2, 3.6, 9.2, 9.4, 9.5, 17.12 Receive disabled on an inventory PO with no vendor, 17.13 Qty Ordered on an invoiced or paid work order or part sale (checked against today’s code), 5.8 Vendor changed on Receive Parts, 20.1–20.11 Quick Receive.
> Jira: [SV-13719](https://shopview.atlassian.net/browse/SV-13719)
> Form factor: Desktop-first receiving. Phone/tablet receiving remains out of scope.
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
> Prerequisites
> - Each line needs its destination’s receiving permission (S16-R20). The receipt covers one vendor at the active location.

### S6-R1

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R1: Receive from any entry point in S6-R25 through the familiar receiving flow with the originating context visible. Receiving from a work order keeps the work order in context. Receive opened from a part on the work order ticks that part and every other part still waiting from the same vendor on that work order, on any line. A part with no vendor ticks only that part. Choosing Receive in Tasks opens Receive Parts directly with only the selected receiving lines ticked, shown first. Staff check the parts, POs and quantities there before saving. On an actual vendor invoice, show one editable Invoice Date, defaulted to today, and save it on that invoice across all covered POs. Keep the vendor invoice date distinct from the physical receipt date. An invoice date in a closed accounting period follows S13-R32.

**Testable behaviours:**

1. Open a work order whose part A (vendor Napa) is waiting; click Receive on part A. Receive Parts opens with part A and every other part on that work order still waiting from Napa ticked, whatever line they are on; the work order stays visible as context.
2. On the same work order, click Receive on a waiting part that has no vendor. Only that part is ticked.
3. On Tasks › Receive tab, tick two of five receiving lines and choose Receive. Receive Parts opens directly with only those two ticked, listed first.
4. Check there is one editable Invoice Date, prefilled with today's date. Change it to another open-period date and save a receipt covering two POs: the one vendor invoice carries that date for both POs.
5. Check that the vendor invoice's invoice date and the physical receipt date are recorded separately (e.g. invoice date 12/18/2026, received today 12/21/2026).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Receive · Receive Parts · Invoice Date · Tasks Receive tab

**Data needed:** Work order with ≥2 lines, ≥2 waiting Napa parts on different lines, one waiting part with no vendor; a second Napa PO; Tasks with ≥3 receiving lines; user with receiving permission (S16-R20). *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; a work order with waiting vendor parts; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** Closed-period invoice date → S13-R32 (nothing saves; entries kept), Accounting Hub + Fiscal Period Closure only.

**Unclear / conflicting:**
- The "physical receipt date" is required to stay distinct, but no screen or field showing it is named — where does a tester read it (PO History? Part History? vendor invoice page)?

**Cross-refs:** Requirements: S6-R25, S13-R32

---
### S6-R25

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R25: Every Receive entry point opens the same refreshed receive screen: the work order and part sale, PO detail, a row’s Receive button on the Purchase Orders list, the Work Orders list, Tasks and the Complete work order wizard’s receive step. It builds on today’s PO receive page. Opened from a PO, it is titled “Purchase Order \[number\]” and shows the Purchase Order Details card, as today’s PO receive page does. From every other entry point it is titled “Receive Parts”. It opens as a modal over the page staff started from, with Cancel and X to close it. Saving or closing it returns staff to that page, for example the work order, or Tasks. The work-order receive dialog is replaced by it. Receiving selected POs from the Purchase Orders list keeps the bulk receive page as [SV-14242](https://shopview.atlassian.net/browse/SV-14242) updates it this year, with separate Part Number and Description columns and a subtotal, tax and total on each vendor invoice, calculated as in S6-R19, with breadcrumbs in place of its back arrow (S15-R27) and no freight control: staff add freight on the receive screen (S10-R1) or as a carrier invoice (S10-R18). Its vendor invoices follow Story 13: POs from one vendor with the same invoice number save as one vendor invoice (S13-R1). When POs from one vendor on the page have the same invoice number, compared as in S13-R4, they save together as one vendor invoice. Their Invoice dates must match. The vendor invoice’s tax is the sum of their Tax amounts, each worked out as today. For example, Napa invoice 88123 covers S2-1088 with $10.00 tax and I2-1049 with $5.00 tax: one vendor invoice with $15.00 tax. If the dates don’t match, nothing saves for that invoice and the page shows “POs on invoice \[number\] have different invoice dates. Make them match.” Receive this PO on one of them saves all POs with that invoice number. The duplicate checks in S13-R4 and S13-R18 apply here, with the S13-R10 and S13-R19 messages. It behaves the same way from every entry point, including its tab order. The one exception is who can choose a missing vendor (S6-R2). In this PRD, Receive Parts means this screen. On a PO with parts from more than one vendor, a PO-level entry such as a Purchase Orders row opens the modal with Vendor as a choice of the PO’s vendors with parts still to receive, starting with the first. Choosing another vendor shows that vendor’s parts. If staff have entered anything, a confirm asks first and the entries are cleared (§8).

**Testable behaviours:**

1. Open Receive from each entry point in turn: work order, part sale, PO detail, a Purchase Orders list row's Receive button, the Work Orders list, Tasks, and the Complete work order wizard's receive step. Each opens the same modal over the starting page, with Cancel and X.
2. From PO detail the modal is titled "Purchase Order [number]" and shows the Purchase Order Details card; from every other entry point it is titled "Receive Parts".
3. Save, and separately Cancel / X: each returns you to the page you started from (e.g. the work order, Tasks).
4. Confirm the old work-order receive dialog no longer appears anywhere.
5. On the Purchase Orders list, select several POs and receive them: the bulk receive page has separate Part Number and Description columns, a Subtotal / Tax / Total per vendor invoice, breadcrumbs instead of a back arrow, and no freight control.
6. On the bulk page, give two Napa POs the same invoice number and the same Invoice date: they save as one vendor invoice whose tax is the sum of the two Tax amounts.
7. Repeat with different Invoice dates: nothing saves for that invoice and the page shows "POs on invoice [number] have different invoice dates. Make them match."
8. On the bulk page use "Receive this PO" on one of two POs sharing an invoice number: both POs save.
9. Enter an invoice number that already exists for the vendor: the S13-R4 / S13-R18 duplicate checks fire with the S13-R10 / S13-R19 messages.
10. Check the tab order is identical from every entry point.
11. On a PO with parts from two vendors, click its Purchase Orders row Receive: Vendor is a choice of the PO's vendors with parts still to receive, starting with the first; choosing the other vendor shows that vendor's parts; if you had entered anything, a confirm asks first and your entries are cleared.

**Screen / labels — quoted in PRD:** “Purchase Order \[number\]” · “Receive Parts” · “POs on invoice \[number\] have different invoice dates. Make them match.”

**Screen / labels — also named:** "Purchase Order [number]" · Purchase Order Details · "Receive Parts" · Cancel · X · Part Number · Description · Subtotal / Tax / Total · Receive this PO · Vendor · "POs on invoice [number] have different invoice dates. Make them match."

**Data needed:** A work order, a part sale, an inventory PO and a work-order PO from one vendor with waiting parts; a PO with lines from two vendors; Complete work order wizard with an outstanding part; an existing vendor invoice number for duplicate checks. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; freight on the receipt; a carrier set up as a vendor; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- It builds on today’s PO receive page.
- Opened from a PO, it is titled “Purchase Order \[number\]” and shows the Purchase Order Details card, as today’s PO receive page does.
- The vendor invoice’s tax is the sum of their Tax amounts, each worked out as today.

**Numbers:** Vendor invoice tax = sum of each PO's Tax. PRD example: S2-1088 $10.00 + I2-1049 $5.00 = $15.00. Own example: $7.25 + $0.80 = $8.05.

**Timing / failure:** Mismatched dates: nothing saves for that invoice. Vendor switch with entries: confirm first, entries cleared (§8 text in PRD part 3).

**Unclear / conflicting:**
- Is a Purchase Orders list row's Receive "opened from a PO" (titled "Purchase Order [number]" with the details card) or "every other entry point" (titled "Receive Parts")? The list names it separately from PO detail.
- "Saving or closing it returns staff to that page" conflicts with S6-R10, which sends staff to Vendor Invoices after a PO's final receipt and to Work Orders from the Work Orders list.
- When invoice dates mismatch on the bulk page, do the other invoices on the same page still save?
- The full content of SV-14242's bulk receive page update is outside this PRD (separate ticket).
- The vendor-switch confirm text is in §8 (PRD part 3).

**Cross-refs:** Requirements: S6-R19, S15-R27, S10-R1, S10-R18, S13-R1, S13-R4, S13-R18, S13-R10, S13-R19, S6-R2 · Tickets: SV-14242 · Also: §8 (PRD messages section, in PRD part 3)

---
### S6-R26

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R26: The receiving table has these columns: Part Number, Description, Cost, Sell, Qty Ordered, Qty Received and Total, plus Items Per Package when a line has a package size and Freight when freight is split (S10-R6). Under each part’s description, a line shows its destination and PO, for example “S2-1057 · PO S2-1057”. There is no destination column. Staff choose a destination only when a line matches more than one PO or need (S6-R6, S7-R10), in that step. Staff edit a work-order or part-sale line’s part number and description in place (S6-R37).

**Testable behaviours:**

1. Open Receive Parts with a normal line: the columns are exactly Part Number, Description, Cost, Sell, Qty Ordered, Qty Received, Total, in that order.
2. Add a packaged line: Items Per Package appears. Split freight evenly: a Freight column appears. Without either, neither column shows.
3. Under each description a line shows destination and PO, e.g. "S2-1057 · PO S2-1057"; there is no Destination column.
4. A destination picker appears only for a line matching more than one PO or need.
5. Edit a work-order line's part number and description in place.

**Screen / labels — quoted in PRD:** “S2-1057 · PO S2-1057”

**Screen / labels — also named:** Part Number · Description · Cost · Sell · Qty Ordered · Qty Received · Total · Items Per Package · Freight · "S2-1057 · PO S2-1057"

**Data needed:** Work-order PO line, packaged inventory line, freight split evenly, a part matching two POs. *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The example line covers a work order only; what does the line read for an Inventory line or a part sale (e.g. "Inventory · PO I2-2001", "P2-1062 · PO P2-1062")?
- Sell is listed as a column, but S6-R29 hides Sell on inventory lines and from staff without See Financial Data: is the column hidden or blank in those cases?

**Cross-refs:** Requirements: S10-R6, S6-R6, S7-R10, S6-R37

---
### S6-R37

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R37: On Receive Parts, staff edit Qty Received, Cost and Sell (S6-R29) on part lines, plus freight, carrier invoices, Tax and vendor charges (S6-R19). On a work-order or part-sale line, staff also edit the part number and description in place, as on the Tasks Receive tab (S1-R43). The change goes to the PO line and the work-order or part-sale line, with the locks in S14-R1. On an inventory line, staff fill in a missing part number (S14-R1). Staff can change Vendor, as on today’s PO receive page. The parts being received move to that vendor, each showing “Moves to \[vendor\] when received.”, and the vendor invoice is saved under it. Parts are added on Tasks (S1-R44) or with Add Part on PO detail (S2-R4, S2-R29). This is the same from every entry point (S6-R25).

**Testable behaviours:**

1. On Receive Parts edit Qty Received, Cost and Sell on a part line; add freight, a carrier invoice, Tax and a vendor charge.
2. On a work-order line change the part number and description in place and save: the PO line and the work-order line both show the new values.
3. On an inventory line with no part number, type one and save.
4. Change Vendor: each part being received shows "Moves to [vendor] when received."; after saving, the vendor invoice is under the new vendor.
5. Confirm there is no Add Part on Receive Parts (parts are added on Tasks or with Add Part on PO detail), from every entry point.

**Screen / labels — quoted in PRD:** “Moves to \[vendor\] when received.”

**Screen / labels — also named:** Qty Received · Cost · Sell · Tax · Vendor · "Moves to [vendor] when received."

**Data needed:** Work-order PO and inventory PO with waiting parts (one inventory line missing a part number); a second vendor. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an inventory part / inventory PO; freight on the receipt; a carrier set up as a vendor; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- Staff can change Vendor, as on today’s PO receive page.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The part-number/description locks are in S14-R1 (PRD part 3).
- Is an inventory line's existing part number editable, or only a missing one?
- Does changing Vendor need a permission (S6-R2 has entry-point rules for a missing vendor; this says "as on today's PO receive page")?

**Cross-refs:** Requirements: S6-R29, S6-R19, S1-R43, S14-R1, S1-R44, S2-R4, S2-R29, S6-R25

---
### S6-R38

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R38: The save button reads “Receive Parts (N)”, N being the ticked lines, or “Save to Saved Invoice (N)” when continuing a saved vendor invoice (S13-N3). While a receipt can’t be saved, the button is disabled and its tooltip says the first thing missing, in this order: “Tick the parts you received.”, “Enter the vendor invoice number.”, “Vendor invoice number can be at most 100 characters.”, “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” when S13-R72 blocks it, or “Enter the invoice date as MM/DD/YYYY.” A number that matches a saved vendor invoice that can take more parts doesn’t disable it; saving asks first (S13-R10).

**Testable behaviours:**

1. Tick 3 lines: the button reads "Receive Parts (3)"; untick one: "Receive Parts (2)".
2. Continue a saved vendor invoice: the button reads "Save to Saved Invoice (N)".
3. Untick everything: disabled, tooltip "Tick the parts you received."
4. Tick a line, leave Vendor Invoice # empty: tooltip "Enter the vendor invoice number."
5. Type a 101-character number: tooltip "Vendor invoice number can be at most 100 characters."; 100 characters is accepted.
6. Type the number of a saved vendor invoice from this vendor that is paid or in a closed period: tooltip "Vendor invoice [number] from [vendor] can’t take more parts. Correct the number."
7. Clear the Invoice Date or type 13/45/2026: tooltip "Enter the invoice date as MM/DD/YYYY."
8. With two problems at once (nothing ticked and no number), the tooltip shows only the first in the order above.
9. Type the number of an unpaid open-period vendor invoice: the button stays enabled and saving asks first (S13-R10).

**Screen / labels — quoted in PRD:** “Receive Parts (N)” · “Save to Saved Invoice (N)” · “Tick the parts you received.” · “Enter the vendor invoice number.” · “Vendor invoice number can be at most 100 characters.” · “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” · “Enter the invoice date as MM/DD/YYYY.”

**Screen / labels — also named:** "Receive Parts (N)" · "Save to Saved Invoice (N)" · the five tooltip texts above

**Data needed:** Waiting parts; a paid vendor invoice and an unpaid open-period vendor invoice from the same vendor. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Length boundary: 100 characters allowed, 101 blocked.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Which invalid date entries count as "not MM/DD/YYYY" (e.g. 2/3/2026 without leading zeros)?

**Cross-refs:** Requirements: S13-N3, S13-R72, S13-R10

---
### S6-R39

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R39: On the bulk receive page, typing a cost fills in the sell price as Receive Parts does (S9-R1, S9-R33). The sell price stays editable for a fixed price.

**Testable behaviours:**

1. On the bulk receive page type a new cost on a work-order line: the sell price fills in as Receive Parts does (S9-R1 / S9-R33); then type a fixed sell price: it stays.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Two POs selected on the Purchase Orders list, one with a work-order line priced $60.00 cost / $90.00 sell.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Cost $60.00 → $66.00 on a $90.00 line gives $99.00 (66 × 90 ÷ 60).

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- On inventory lines S6-R29 shows no Sell, and S9-R32 prices them from the matrix without a prompt: does the bulk page show a sell price on inventory lines?

**Cross-refs:** Requirements: S9-R1, S9-R33

---
### S6-R40

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R40: When staff receive fewer than were ordered on a line, Receive Parts offers Cancel on that line for the quantity not received (S5-R5). Left alone, the rest stays on order and the Tasks row shows “1 remaining” (S1-R6).

**Testable behaviours:**

1. Receive 1 of a line ordered at 2: Cancel is offered on that line for the 1 not received.
2. Leave it: the remaining 1 stays on order and the Tasks row shows "1 remaining".

**Screen / labels — quoted in PRD:** “1 remaining”

**Screen / labels — also named:** Cancel · "1 remaining"

**Data needed:** PO line ordered at Qty 2. *Auto-derived from wording:* Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Remaining = ordered − received: 2 − 1 = 1.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S5-R5, S1-R6

---
### S6-R42

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R42: Quick Receive, a secondary button on Tasks (S1-R36) and on the Inventory page next to Search, receives parts that arrived with a vendor invoice before any PO was made. It needs Vendor and order management › Create & Edit; others see it disabled with the tooltip “Receiving needs Vendor and order management › Create & Edit.” Staff without See Financial Data can use it too. Cost, Sell Price and Total are hidden from them (S16-R5). A line saved without a cost holds the vendor invoice as Line cost missing until staff with See Financial Data enter the cost with Edit Vendor Invoice (S6-R50, S13-R28, S13-R63).

**Testable behaviours:**

1. Find Quick Receive as a secondary button on Tasks and on the Inventory page next to Search.
2. Sign in without Vendor and order management › Create & Edit: Quick Receive is disabled with tooltip "Receiving needs Vendor and order management › Create & Edit."
3. Sign in with Create & Edit but without See Financial Data: Quick Receive works; Cost, Sell Price and Total are hidden.
4. Save a line without a cost: the vendor invoice is held as Line cost missing until a user with See Financial Data enters the cost with Edit Vendor Invoice.

**Screen / labels — quoted in PRD:** “Receiving needs Vendor and order management › Create & Edit.”

**Screen / labels — also named:** Quick Receive · Search · "Receiving needs Vendor and order management › Create & Edit." · Line cost missing · Edit Vendor Invoice

**Data needed:** Three users: no Create & Edit; Create & Edit without See Financial Data; Create & Edit with See Financial Data. A vendor. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; an inventory part / inventory PO; Quick Receive access; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Quick Receive receives parts with no PO; S7-R4 says an unordered part "isn't received". Confirm Quick Receive is the deliberate exception.

**Cross-refs:** Requirements: S1-R36, S16-R5, S6-R50, S13-R28, S13-R63

---
### S6-R50

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R50: When staff without See Financial Data use Quick Receive, each part line is saved with its cost missing (S13-R28), even if the part has a saved cost. The first cost entered then prices the line from the pricing matrix (S9-R24). This applies only to Quick Receive. Receiving against a PO keeps the PO’s cost, as today (S9-R1).

**Testable behaviours:**

1. As a user without See Financial Data, Quick Receive a part that has a saved cost of $12.00: the line saves with its cost missing and the vendor invoice holds (Line cost missing).
2. As a user with See Financial Data, enter $10.00 on that line: the sell price is set from the pricing matrix.
3. As a user without See Financial Data, receive a PO line: the PO's cost is kept.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Part with a saved cost; pricing matrix (e.g. cost × 1.5); both users. *Auto-derived from wording:* users with and without See Financial Data; Quick Receive access; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- Receiving against a PO keeps the PO’s cost, as today (S9-R1).

**Numbers:** Example: matrix cost × 1.5 → first cost $10.00 gives sell $15.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R28, S9-R24, S9-R1

---
### S6-R43

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R43: Quick Receive opens an empty receive window like Receive Parts, with Vendor (a search over the vendor list), Vendor Invoice # and Invoice Date, which defaults to today. Quick Receive opens with the cursor in Vendor.

**Testable behaviours:**

1. Click Quick Receive: an empty receive window opens with Vendor (search over the vendor list), Vendor Invoice # and Invoice Date set to today; the cursor is in Vendor.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Vendor · Vendor Invoice # · Invoice Date

**Data needed:**  *Auto-derived from wording:* Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R44

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R44: + Add Part sits beside + Add Freight and + Record Carrier Invoice. It adds a part line that works like + Add Part on a work order today, with Part Number, Description, Destination, Cost, Sell Price, Qty and Total. + Add Part puts the cursor in the new line’s Part Number. Tab moves through the line’s fields and its delete icon, then to the next line, and after the last line to + Add Part. Typing a cost fills in the Sell Price from the pricing matrix, as on a work order today (S1-R31). Staff can change it.

**Testable behaviours:**

1. In Quick Receive, + Add Part sits beside + Add Freight and + Record Carrier Invoice.
2. Click + Add Part: a line with Part Number, Description, Destination, Cost, Sell Price, Qty, Total appears and the cursor is in Part Number.
3. Press Tab repeatedly: through the line's fields, its delete icon, then the next line, and after the last line to + Add Part.
4. Type a cost: Sell Price fills from the pricing matrix; overwrite it.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** + Add Part · + Add Freight · + Record Carrier Invoice · Part Number · Description · Destination · Cost · Sell Price · Qty · Total

**Data needed:** Pricing matrix; user with See Financial Data and Create & Edit. *Auto-derived from wording:* a work order with waiting vendor parts; freight on the receipt; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Matrix cost × 1.5: Cost $20.00 → Sell Price $30.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- For staff without See Financial Data, + Add Freight and + Record Carrier Invoice are hidden (S10-R17): where does + Add Part sit then?

**Cross-refs:** Requirements: S1-R31

---
### S6-R45

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R45: Destination starts as Inventory, and staff can choose an open work order or part sale (S13-R9) instead, as on New PO (S3-R23). A work order with more than one line asks “Which line is this part for?” (S3-R27).

**Testable behaviours:**

1. The new line's Destination starts as Inventory; open it: only open work orders and part sales are offered (not a Complete work order or an invoiced part sale).
2. Choose a work order with two lines: "Which line is this part for?" asks.

**Screen / labels — quoted in PRD:** “Which line is this part for?”

**Screen / labels — also named:** Destination · Inventory · "Which line is this part for?"

**Data needed:** Open work order with two lines; open part sale; a Complete work order and an invoiced part sale (must not show). *Auto-derived from wording:* a part sale; a work order with waiting vendor parts; an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R9, S3-R23, S3-R27

---
### S6-R46

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R46: Receive Parts in Quick Receive is disabled until it has a vendor from the list, a Vendor Invoice # of 100 characters or fewer, an Invoice Date as MM/DD/YYYY and at least one part line, each with a part number, a description, a quantity above 0 and a destination from the list, as today. A work-order or part-sale line also needs a Sell Price, as today. For staff without See Financial Data, the Sell Price takes the part’s sell price, or $0.00, as Add Part does today, and the first cost entered prices it (S9-R24). Cost may be left blank. A Cost or Sell Price that is entered must be a number of 0 or more. Its tooltip says what is still needed, as in S6-R38.

**Testable behaviours:**

1. With nothing entered, Receive Parts is disabled. Fill in each requirement in turn (vendor from the list, invoice # ≤ 100 characters, MM/DD/YYYY date, one line with part number, description, quantity above 0 and destination); the button enables only when all are present.
2. Set a line to a work order with no Sell Price: disabled until a Sell Price is entered.
3. Leave Cost blank: allowed. Enter −1 in Cost or Sell Price: disabled. Enter 0: allowed.
4. Set quantity 0: disabled.
5. As a user without See Financial Data, a work-order line's Sell Price takes the part's sell price, or $0.00.
6. Hover the disabled button: the tooltip says what is still needed.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Receive Parts · Vendor · Vendor Invoice # · Invoice Date · Sell Price · Cost

**Data needed:** Vendor; part with and without a saved sell price; open work order. *Auto-derived from wording:* users with and without See Financial Data; Quick Receive access.

**"As today" / must-not-change:**
- S6-R46: Receive Parts in Quick Receive is disabled until it has a vendor from the list, a Vendor Invoice # of 100 characters or fewer, an Invoice Date as MM/DD/YYYY and at least one part line, each with a part number, a description, a quantity above 0 and a destination from the list, as today.
- A work-order or part-sale line also needs a Sell Price, as today.

**Numbers:** Boundaries: Qty 0 blocked, 1 allowed; Cost/Sell −0.01 blocked, 0.00 allowed; 101-character invoice # blocked.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- S6-R38's tooltip list has no texts for line-level gaps (part number, description, quantity, destination, Sell Price, negative amounts). What do those tooltips say?

**Cross-refs:** Requirements: S9-R24, S6-R38

---
### S6-R47

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R47: Receiving puts the parts on POs as New PO would. Inventory parts go on one new inventory PO. Each work-order or part-sale part goes on that job’s PO, or on a new PO numbered like the job. Each PO is placed and received at once, and its History records that Quick Receive created it.

**Testable behaviours:**

1. Quick Receive two inventory parts and one work-order part for S2-1057, then save.
2. The two inventory parts are on one new inventory PO; the work-order part is on S2-1057's PO (or a new PO numbered S2-1057 if none).
3. Each PO is placed and received; its History records that Quick Receive created it.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Vendor; open work order with and without an existing PO; open part sale. *Auto-derived from wording:* an inventory part / inventory PO; Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The History wording for "Quick Receive created it" is not given.
- When the job already has a PO for a different vendor, does the part join it as a new vendor order (S3-R11)?

**Cross-refs:** —

---
### S6-R48

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R48: Quick Receive saves one vendor invoice for the receipt, under Story 13, with the same totals and hint as Receive Parts (S6-R19).

**Testable behaviours:**

1. Save a Quick Receive: one vendor invoice is created, with the same Subtotal / Tax / Freight / vendor charges / Total and the grey hint as Receive Parts.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** "Check this against the total on the vendor invoice."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R19

---
### S6-R41

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R41: Receive Parts has a Note field. A note saved with a receipt, for example what the driver said about a short delivery, shows with that receipt in the PO’s History.

**Testable behaviours:**

1. On Receive Parts type a note (e.g. "Driver said one box short") and save: the PO's History shows the note with that receipt.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Note

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Is this the same note as the Vendor Invoices list's Note column (S13-R55)?

**Cross-refs:** —

---
### S6-R27

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R27: Opening Receive puts the cursor in Vendor Invoice #. Opening **+ Add Freight** or **+ Record Carrier Invoice** puts the cursor in its first field.

**Testable behaviours:**

1. Open Receive: the cursor is in Vendor Invoice #.
2. Click + Add Freight: cursor in its first field (Vendor Freight Amount). Click + Record Carrier Invoice: cursor in its first field (Carrier).

**Screen / labels — quoted in PRD:** “+ Add Freight” · “+ Record Carrier Invoice”

**Screen / labels — also named:** Vendor Invoice # · + Add Freight · + Record Carrier Invoice

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Quick Receive opens with the cursor in Vendor (S6-R43) — exception to this rule, confirm.

**Cross-refs:** —

---
### S6-R28

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R28: Vendor tax fills from the vendor’s tax rate and stays editable, as today, so staff can match the vendor’s invoice. The calculated total isn’t editable.

**Testable behaviours:**

1. For a vendor with a 5% tax rate, receive $200.00 of parts: Tax fills with $10.00 and can be changed; Total cannot be typed.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Tax · Total

**Data needed:** Vendor with a tax rate.

**"As today" / must-not-change:**
- S6-R28: Vendor tax fills from the vendor’s tax rate and stays editable, as today, so staff can match the vendor’s invoice.

**Numbers:** Tax = subtotal × vendor tax rate: $200.00 × 5% = $10.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Is the vendor tax worked out on parts only, or also on freight and vendor charges ("as today")?
- S6-R19 limits changing Tax to staff with See Financial Data and Create & Edit; this rule names no permission.

**Cross-refs:** —

---
### S6-R29

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R29: On each receiving line, staff edit Qty Received and Cost (S6-R37). Qty Ordered is read-only; staff change it on Tasks or PO detail. Sell shows only on work-order and part-sale lines, to staff with See Financial Data. Staff who can edit the job part can change it; the saved value becomes that part’s sell price. Inventory lines show no Sell, as today. Prices follow S9-R1 on work-order and part-sale lines and S9-R32 on inventory lines.

**Testable behaviours:**

1. On a receiving line edit Qty Received and Cost; Qty Ordered cannot be edited.
2. Sell shows only on work-order and part-sale lines, and only to staff with See Financial Data; inventory lines show no Sell.
3. As staff who can edit the job part, change Sell and save: the work-order part's sell price is the saved value.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Qty Received · Cost · Qty Ordered · Sell

**Data needed:** Work-order, part-sale and inventory lines; users with/without See Financial Data and job-edit rights. *Auto-derived from wording:* users with and without See Financial Data; an inventory part / inventory PO; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- Inventory lines show no Sell, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Staff with See Financial Data who can't edit the job part: is Sell visible but locked?

**Cross-refs:** Requirements: S6-R37, S9-R1, S9-R32

---
### S6-R32

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R32: Core and environmental-fee rows on Receive Parts keep today’s behaviour:
>     - A core row follows its parent part’s line and shows its status read-only, “OK · returned” or “Not OK · charged”, as today. Staff choose OK or Not OK on the work order, as today.
>     - An environmental-fee row can’t be ticked on its own.
>     - Neither row gets a freight share (S10-R6).

**Testable behaviours:**

1. A core row follows its parent part's line and shows "OK · returned" or "Not OK · charged" read-only; the choice is made on the work order.
2. An environmental-fee row can't be ticked on its own.
3. With freight split evenly, neither row gets a freight share.

**Screen / labels — quoted in PRD:** “OK · returned” · “Not OK · charged”

**Screen / labels — also named:** "OK · returned" · "Not OK · charged"

**Data needed:** Work-order part with a core (marked OK, and another marked Not OK) and a part with an environmental fee. *Auto-derived from wording:* a work order with waiting vendor parts; a part with a core; freight on the receipt.

**"As today" / must-not-change:**
- S6-R32: Core and environmental-fee rows on Receive Parts keep today’s behaviour:     - A core row follows its parent part’s line and shows its status read-only, “OK · returned” or “Not OK · charged”, as today.
- Staff choose OK or Not OK on the work order, as today.     - An environmental-fee row can’t be ticked on its own.     - Neither row gets a freight share (S10-R6).

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- When the parent part is ticked, is the environmental-fee row ticked with it automatically?

**Cross-refs:** Requirements: S10-R6

---
### S6-R33

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R33: Each vendor invoice has one Due date, calculated from the invoice date and the vendor’s terms, as today. It shows read-only on the vendor invoice page, not on Receive Parts, as today. Changing the invoice date or the vendor recalculates it, as today. For example, an invoice dated December 6 from a vendor on Net 30 terms is due January 5.

**Testable behaviours:**

1. Receive with invoice date 12/06/2026 from a Net 30 vendor: the vendor invoice page shows Due date 01/05/2027 read-only; Receive Parts shows no Due date.
2. Change the invoice date or the vendor in Edit Vendor Invoice: the Due date recalculates.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Due date

**Data needed:** Vendors on Net 30 and Net 15 terms. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- S6-R33: Each vendor invoice has one Due date, calculated from the invoice date and the vendor’s terms, as today.
- It shows read-only on the vendor invoice page, not on Receive Parts, as today.
- Changing the invoice date or the vendor recalculates it, as today.

**Numbers:** Due = invoice date + terms days. Dec 6 + 30 = Jan 5. Own example: 12/15/2026 on Net 15 → 12/30/2026.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R2

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R2: A vendor invoice is for one vendor. On the Tasks Receive tab, once a part is ticked, other vendors’ parts can’t be ticked. Their tick boxes are disabled with the tooltip “Receive one vendor at a time. Untick the other vendor to pick this one.” Staff enter invoice details once per actual vendor invoice, and each vendor’s invoice number, parts, freight and totals stay separate. Retrying unfinished work preserves saved receipts and quantities. If the vendor is missing on a work-order PO’s selected parts, show Vendor Missing with an Assign Vendor button, which lets staff choose the actual vendor in Receive before saving the receipt. Who can choose it follows today’s permissions for the page Receive was opened from. From a work order, the Complete work order wizard’s receive step, a part sale or the Purchase Orders list, it needs Vendor and order management › Create & Edit, as today. From PO detail or the Work Orders list, as on today’s PO receive page, and from Tasks, anyone who can receive the line can choose it. Staff who can’t choose it see “Needs Vendor and order management › Create & Edit to set the vendor.” on that line and can save the other lines; that line stays on the Receive tab. No role gains or loses a right. Apply the vendor to the selected parts it covers and leave other lines and vendor orders as recorded. In the same receiving flow, select other permitted POs covered by that same vendor invoice at the active location.

**Testable behaviours:**

1. On Tasks › Receive tab tick a Napa part: other vendors' tick boxes are disabled with tooltip "Receive one vendor at a time. Untick the other vendor to pick this one."
2. Receive a work-order PO line with no vendor: Vendor Missing shows with Assign Vendor; choose Napa and save: the receipt saves under Napa.
3. Permission by entry point: from a work order, the Complete wizard, a part sale or the Purchase Orders list, choosing the vendor needs Create & Edit; from PO detail, the Work Orders list or Tasks anyone who can receive the line can.
4. As a user who can't choose it, the line shows "Needs Vendor and order management › Create & Edit to set the vendor."; other lines save; that line stays on the Receive tab.
5. After assigning, only the selected parts get the vendor; other lines and vendor orders are unchanged.
6. In the same receipt, add other permitted POs covered by the same vendor invoice at the active location.

**Screen / labels — quoted in PRD:** “Receive one vendor at a time. Untick the other vendor to pick this one.” · “Needs Vendor and order management › Create & Edit to set the vendor.”

**Screen / labels — also named:** Vendor Missing · Assign Vendor · "Receive one vendor at a time. Untick the other vendor to pick this one." · "Needs Vendor and order management › Create & Edit to set the vendor."

**Data needed:** Work order with Require Ordering Parts off and a vendor-less line on its PO; Napa and Valley parts on Tasks; users with/without Create & Edit. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; users with and without Vendor and order management › Create & Edit; a part sale; a work order with waiting vendor parts; freight on the receipt; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- Who can choose it follows today’s permissions for the page Receive was opened from.
- From a work order, the Complete work order wizard’s receive step, a part sale or the Purchase Orders list, it needs Vendor and order management › Create & Edit, as today.
- From PO detail or the Work Orders list, as on today’s PO receive page, and from Tasks, anyone who can receive the line can choose it.

**Numbers:** — (no calculation)

**Timing / failure:** Retrying unfinished work keeps saved receipts and quantities.

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R3

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R3: Outstanding parts and remaining quantities start selected only for the PO or POs chosen for the receipt and the selected vendor. Staff adjust what actually arrived before saving. When a PO has several vendors, receive only the selected vendor’s covered lines on its invoice. Other vendors’ lines remain on the PO for their own receipts. If a single supplier line serves a work order and stock, prefill the matched split and let staff adjust the destinations under S7-R10.

**Testable behaviours:**

1. Open Receive from PO A: only PO A's outstanding parts for the selected vendor start ticked, at their remaining quantities; change a quantity before saving.
2. On a PO with two vendors, receive Napa's lines: Valley's lines stay on the PO for their own receipt.
3. A supplier line serving a work order and stock opens with the matched split prefilled; adjust it (S7-R10).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** PO with two vendors; a supplier line split between a work order and stock. *Auto-derived from wording:* a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- How is "a single supplier line serves a work order and stock" created in the UI? (S7-R10 setup not described.)

**Cross-refs:** Requirements: S7-R10

---
### S6-R4

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R4: Every receiving line shows its destination and PO (S6-R26) and the quantity being received. For an Inventory line, apply the saved receipt quantity once through the existing PO-to-inventory bin allocation. Stock with no PO is received on an inventory PO made first (S6-R15) or with Quick Receive (S6-R42). Use the existing inventory part’s default bin where one exists. A new inventory part with no bin selected gets the received quantity in the location’s default storage bin. Work-order and part-sale lines do not add to inventory bins. When an Inventory part has more than one bin at the active location, staff choose the bin on Receive Parts, not on the bulk receive page. It starts on the part’s default bin. This keeps Multiple Bin Locations (SV-3707) as shipped.

**Testable behaviours:**

1. Each line shows its destination and PO and the quantity being received.
2. Receive 5 of an inventory part with a default bin: that bin increases by 5, once.
3. Receive a new inventory part with no bin chosen: the location's default storage bin gets the quantity.
4. Receive a work-order line: no bin changes.
5. For a part with two bins at the location, a bin choice shows on Receive Parts starting on the default bin; the bulk receive page has no bin choice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Inventory part with default bin; part with two bins; new inventory part; Multiple Bin Locations (SV-3707) on. *Auto-derived from wording:* two locations on the same company books where the rule needs them; an inventory part / inventory PO; Quick Receive access.

**"As today" / must-not-change:**
- For an Inventory line, apply the saved receipt quantity once through the existing PO-to-inventory bin allocation.
- Use the existing inventory part’s default bin where one exists.
- This keeps Multiple Bin Locations (SV-3707) as shipped.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- On the bulk receive page, which bin gets a multi-bin part's quantity (default bin?)

**Cross-refs:** Requirements: S6-R26, S6-R15, S6-R42 · Tickets: SV-3707

---
### S6-R5

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R5: Staff can find an existing PO by vendor or part number when the supplier document has no ShopView PO number. Search ignores spaces, hyphens, dots and asterisks in part numbers, and letter case, as today’s search does (saving a part number counts periods, S14-R11), so OF51, of-51 and OF.51 find the same part. Each match shows its saved part number. For example, searching 332.34 or 33234 shows both eligible lines, 332.34 and 33234, and staff pick one under S6-R6.

**Testable behaviours:**

1. Search by part number "of-51", "OF.51" and "OF51": the same part is found. Search "332.34" and "33234": both lines 332.34 and 33234 show, each with its saved part number.
2. Search by vendor name: that vendor's eligible PO lines show.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Parts OF51, 332.34 and 33234 on outstanding POs.

**"As today" / must-not-change:**
- S6-R5: Staff can find an existing PO by vendor or part number when the supplier document has no ShopView PO number.
- Search ignores spaces, hyphens, dots and asterisks in part numbers, and letter case, as today’s search does (saving a part number counts periods, S14-R11), so OF51, of-51 and OF.51 find the same part.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Which screen holds this search (a search field on Receive Parts is not named elsewhere)?

**Cross-refs:** Requirements: S14-R11, S6-R6

---
### S6-R6

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R6: Search suggestions show outstanding ordered parts first, then requested parts on open jobs and part sales. When an invoice line matches more than one PO or need, show every match and require staff to pick one before saving rather than guessing the oldest PO or Inventory.

**Testable behaviours:**

1. Search suggestions list outstanding ordered parts first, then requested parts on open jobs and part sales.
2. When a line matches two POs, every match shows and saving is blocked until one is picked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Same part on two outstanding POs and requested on an open job. *Auto-derived from wording:* a part sale; an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- What message or tooltip shows while a match is unpicked?

**Cross-refs:** —

---
### S6-R7

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R7: On an editable receipt in Receive Parts, show + Add Freight and + Record Carrier Invoice side by side directly under the parts list. Each opens its own box with Cancel and X. A part on the vendor invoice that isn’t on the receipt is added first on Tasks (S1-R44) or with Add Part on PO detail (S2-R4, S2-R29), then received. An existing linked order line can still be received after its part is retired or renamed. Preserve the linked part identity. Opening or finishing that receipt does not reactivate the part or create a duplicate.

**Testable behaviours:**

1. On an editable receipt, + Add Freight and + Record Carrier Invoice sit side by side directly under the parts list; each opens its own box with Cancel and X.
2. Retire (or rename) a part after ordering it, then receive the order line: it receives; the part stays retired and no duplicate part is created.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** + Add Freight · + Record Carrier Invoice · Cancel · X

**Data needed:** Ordered part later retired; another later renamed. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- An existing linked order line can still be received after its part is retired or renamed.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S1-R44, S2-R4, S2-R29

---
### S6-R9

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R9: A short delivery the vendor hasn’t billed leaves the unreceived remainder on its original PO and on the Receive tab until it arrives or is cancelled. When the vendor bills fewer than arrived, staff receive the billed quantity; the rest stays on the Receive tab and is received on the vendor’s later invoice for it. For example, 4 filters arrive and Napa invoice 88300 bills 3: staff receive 3, and the 4th when Napa invoices it. A billed part that hasn’t arrived follows S13-N5. On an open vendor invoice, if the vendor delivers and bills more of the same ordered part than remains on the PO, the line shows “More than ordered: \[N\] ordered originally, \[M\] already received.” Saving asks “Receive more than is on the order?”, so staff confirm the quantity the client accepts. Preserve the original ordered quantity in history. Goods the client did not buy or accept follow S7-R4.

**Testable behaviours:**

1. 4 filters arrive, Napa bills 3: receive 3; the 4th stays on the PO and Receive tab; receive it later on Napa's next invoice.
2. On an open vendor invoice, receive more than remains: the line shows "More than ordered: [N] ordered originally, [M] already received."; saving asks "Receive more than is on the order?"; the original ordered quantity is kept in history.

**Screen / labels — quoted in PRD:** “More than ordered: \[N\] ordered originally, \[M\] already received.” · “Receive more than is on the order?”

**Screen / labels — also named:** "More than ordered: [N] ordered originally, [M] already received." · "Receive more than is on the order?"

**Data needed:** PO line of 4; a second PO line that is partly received. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Example: ordered 4, received 3 earlier; receiving 2 more exceeds the remaining 1, so N = 4, M = 3.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "On an open vendor invoice" — does the over-quantity warning appear only on Continue Receiving, or on every receipt?
- After confirming, does Qty Ordered on the PO change?

**Cross-refs:** Requirements: S13-N5, S7-R4

---
### S6-R10

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R10: After saving a receipt started in Tasks, return directly to the same Tasks tab, filters, search, grouping and list position. Refresh the list to show what is still waiting. Keep unfinished selections available. Show “Receipt saved” with a link to the vendor invoice only if staff can open that vendor invoice (S16-R5).
>     - From a PO, return to its detail after a partial receipt with Remaining and Received refreshed. After its final receipt, open Vendor Invoices searched by that PO’s number, with all linked vendor invoices. The Vendor Invoices list has no breadcrumbs (S15-R27); staff reach the PO list from the Parts navigation. Staff who can’t open Vendor Invoices return to the PO’s detail instead.
>     - From Work Orders, return to Work Orders. For other entry points, retain the originating context, search, filters and position. Preserve the accounting-attention route under S18-R7 when posting fails.

**Testable behaviours:**

1. From Tasks (with a filter, search, grouping and scrolled position), save a receipt: you return to the same tab, filters, search, grouping and position; the list is refreshed; unfinished selections remain; "Receipt saved" shows with a link to the vendor invoice only if you can open it.
2. From a PO, a partial receipt returns to PO detail with Remaining and Received refreshed.
3. From a PO, the final receipt opens Vendor Invoices searched by the PO number, listing all linked vendor invoices; users who can't open Vendor Invoices return to PO detail.
4. From Work Orders, saving returns to Work Orders.

**Screen / labels — quoted in PRD:** “Receipt saved”

**Screen / labels — also named:** "Receipt saved" · Remaining · Received · Vendor Invoices

**Data needed:** Tasks list with filters; PO with two lines; user who can't open Vendor Invoices. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Conflicts with S6-R25 ("Saving or closing it returns staff to that page").
- Posting-failure route is in S18-R7 (PRD part 3).

**Cross-refs:** Requirements: S16-R5, S15-R27, S18-R7

---
### S6-R12

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R12: On a later purchase for the same open work order, make the newly ordered parts available to receive. Keep previously received quantities and their vendor invoice history intact. Receive only the newly arrived quantities from the new purchase when those are the parts being delivered.

**Testable behaviours:**

1. Work order S2-1042 has a received radiator; a new purchase adds a hose; receive only the hose: the radiator stays received and its vendor invoice is unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Work order with a received part and vendor invoice; later purchase on the same work order. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R13

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R13: Receive calculates each line total from Qty Received and unit cost, rounded to the nearest cent, half away from zero, as ShopView does today. For example, 7 × $1.23456 = $8.64192 shows $8.64. It totals the lines across all POs on the vendor invoice and adds the vendor tax, freight and vendor charges entered on the receipt (S13-R6). Before saving, staff with See Financial Data can compare this total with the vendor’s invoice (S6-R19).

**Testable behaviours:**

1. Receive 7 at $1.23456: line Total shows $8.64.
2. Check Total = sum of line totals on all POs + Tax + Freight + vendor charges.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); users with and without See Financial Data; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Line total = Qty Received × unit cost, rounded half away from zero. PRD: 7 × $1.23456 = $8.64192 → $8.64. Half case: 1 × $1.00500 = $1.005 → $1.01. Total example: $8.64 + $20.00 (2 × $10.00) + Tax $1.43 + Freight $5.00 + charge $2.00 = $37.07.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R6, S6-R19

---
### S6-R15

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R15: To receive stock with no PO, staff use Quick Receive (S6-R42) or create an inventory PO with New PO, choosing the vendor and Save as Draft when asked (S3-R14), then choose Receive on it. Receive is offered on such a PO even with no lines. Staff add the parts with Add Part on PO detail (S2-R4); no other PO is created. Saving places the PO and receives the parts. The PO’s history records Added to PO and Ordered (S15-R11), and Part History records Received, as today. Quantities and costs are entered once, in Receive Parts. On an inventory PO with no vendor, Receive is disabled on PO detail and the Purchase Orders list, with the tooltip “Choose a vendor for this PO first.”

**Testable behaviours:**

1. Create an inventory PO with New PO, choose the vendor, Save as Draft; Receive is offered on it with no lines.
2. Add parts with Add Part on PO detail, then Receive and save: the PO is placed and received; PO history records Added to PO and Ordered; Part History records Received. No other PO is created.
3. On an inventory PO with no vendor, Receive is disabled on PO detail and on the Purchase Orders list with tooltip "Choose a vendor for this PO first."

**Screen / labels — quoted in PRD:** “Choose a vendor for this PO first.”

**Screen / labels — also named:** New PO · Save as Draft · Receive · Add Part · Added to PO · Ordered · Received · "Choose a vendor for this PO first."

**Data needed:** Vendor; inventory part; inventory PO with no vendor. *Auto-derived from wording:* an inventory part / inventory PO; Quick Receive access.

**"As today" / must-not-change:**
- The PO’s history records Added to PO and Ordered (S15-R11), and Part History records Received, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Receive is "offered even with no lines", but parts are added only on PO detail, not in Receive Parts: what does Receive Parts show for a PO with no lines?

**Cross-refs:** Requirements: S6-R42, S3-R14, S2-R4, S15-R11

---
### S6-R19

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R19: At the bottom of Receive Parts, below the part lines, show Subtotal, Tax, Freight, each vendor charge and Total. ShopView works out Total (S6-R13), and staff can’t type it. Under Total, a grey hint reads “Check this against the total on the vendor invoice.” Staff with See Financial Data and Vendor and order management › Create & Edit at the active location can change Tax so that Total matches the vendor invoice to the cent. Hovering over Tax shows a box, and clicking it lets staff type. Total follows. Subtotal is the sum of the line totals and can’t be typed. The bulk receive page works the same way. None of this changes the work order’s selling price or the customer invoice amount.

**Testable behaviours:**

1. At the bottom of Receive Parts: Subtotal, Tax, Freight, each vendor charge and Total; Total and Subtotal cannot be typed; grey hint "Check this against the total on the vendor invoice." under Total.
2. As a user with See Financial Data and Create & Edit, hover Tax (a box appears), click and type: Total follows.
3. Same on the bulk receive page.
4. After saving, the work order's selling price and the customer invoice amount are unchanged.

**Screen / labels — quoted in PRD:** “Check this against the total on the vendor invoice.”

**Screen / labels — also named:** Subtotal · Tax · Freight · Total · "Check this against the total on the vendor invoice."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Subtotal $100.00 + Tax $5.00 + Freight $10.00 + charge $3.00 = $118.00; change Tax to $5.37 → $118.37.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R13

---
### S6-R49

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R49: Subtotal, Tax, Freight, each vendor charge and Total line up in one right-aligned column. A vendor charge’s delete icon sits to the left of its amount.

**Testable behaviours:**

1. Subtotal, Tax, Freight, vendor charges and Total line up in one right-aligned column; a vendor charge's delete icon is left of its amount.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R20

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R20: Staff with receiving access but without the S6-R19 permissions can save the quantities received. The financial fields stay hidden under S16-R5, or visible but locked for staff with See Financial Data only.

**Testable behaviours:**

1. As a user with receiving access but without See Financial Data, receive and save quantities: financial fields are hidden.
2. As a user with See Financial Data but without Create & Edit: financial fields are visible but locked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** The two users. *Auto-derived from wording:* users with and without See Financial Data.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R19, S16-R5

---
### S6-R21

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R21: Across the Parts purchasing and receiving screens, display ordinary monetary amounts with a dollar sign, comma thousands separators and two decimal places, for example $1,234.50. Omit the CAD or USD label. Receive unit costs follow S6-R22.

**Testable behaviours:**

1. On Parts purchasing and receiving screens, amounts show as $1,234.50 with no CAD or USD label.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R22

---
### S6-R22

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R22: In Receive Parts, accept unit costs to five decimal places and display all five. For example, $1.23456 remains $1.23456 when staff save and reopen the receipt, and a unit cost of $2 displays as $2.00000. Use the recorded unit cost to calculate the line total under S6-R13, which sets the rounding.

**Testable behaviours:**

1. Enter a unit cost of $1.23456, save, reopen: it shows $1.23456. Enter $2: it shows $2.00000.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Line total uses the 5-decimal cost: 3 × $1.23456 = $3.70368 → $3.70.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- What happens on a 6th decimal (rejected or rounded)? Do Edit Vendor Invoice and the vendor invoice page also show 5 decimals?

**Cross-refs:** Requirements: S6-R13

---
### S6-R36

*Story 6 — Receive actual quantities in one flow · section: Requirements*

**Verbatim:**

> S6-R36: A packaged inventory line (today’s Package option, N items per package) works as today. It is ordered, received and billed in packages, and stock counts units (packages × N). The unit cost that updates Avg Cost is the package cost ÷ N. The Inventory tab suggests and orders units; staff who buy by the box use Add Part with Package on PO detail. On order and On draft PO (S2-R9, S2-R20) count a packaged line in units (packages × N).

**Testable behaviours:**

1. Receive 3 packages of a 12-per-package part at $24.00 a package: stock rises by 36 units and Avg Cost uses $2.00 a unit.
2. On order and On draft PO count the packaged line in units.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Inventory part with Package option (N = 12). *Auto-derived from wording:* an inventory part / inventory PO.

**"As today" / must-not-change:**
- S6-R36: A packaged inventory line (today’s Package option, N items per package) works as today.

**Numbers:** Units = packages × N = 3 × 12 = 36. Unit cost = package cost ÷ N = $24.00 ÷ 12 = $2.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S2-R9, S2-R20

---
### S6-N1

*Story 6 — Receive actual quantities in one flow · section: Negative cases*

**Verbatim:**

> S6-N1: When staff open Receive Parts from Tasks and close it before saving, they return to Tasks with their selection intact so they can change it. This records no receipt, stock movement or vendor invoice. Saving receives only checked lines. Retrying must not receive the same units twice.

**Testable behaviours:**

1. From Tasks open Receive Parts, change ticks, close without saving: you return to Tasks with your selection intact; no receipt, stock change or vendor invoice exists.
2. Save with some lines unticked: only ticked lines are received.
3. Double-click Receive Parts (N) / retry after a failure: the same units are not received twice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** Double action / retry must not duplicate.

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-N2

*Story 6 — Receive actual quantities in one flow · section: Negative cases*

**Verbatim:**

> S6-N2: The same receipt does not span different vendors or locations.

**Testable behaviours:**

1. Try to receive parts from two vendors, or two locations, on one receipt: not possible.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-E1

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E1: Inventory and work-order lines can arrive on one invoice without first putting job parts into general shelf stock.

**Testable behaviours:**

1. Receive an inventory line and a work-order line on one invoice: the work-order part goes to the job, not into shelf stock.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-E2

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E2: If an entry-point context no longer matches the selected vendor or location, staff see “This receipt no longer matches the vendor or location you started from.” and must resolve it before saving rather than silently reassigning the parts.

**Testable behaviours:**

1. Start Receive from a context, then make the context no longer match the vendor or location (e.g. change location in another tab): "This receipt no longer matches the vendor or location you started from." shows and saving needs it resolved; parts are not reassigned silently.

**Screen / labels — quoted in PRD:** “This receipt no longer matches the vendor or location you started from.”

**Screen / labels — also named:** "This receipt no longer matches the vendor or location you started from."

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- How a tester triggers the mismatch is not described.

**Cross-refs:** —

---
### S6-E3

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E3: A pre-release PO contains Northline and Valley Diesel parts. Receiving a Northline invoice records only its covered Northline quantities against the original PO number. Valley’s lines, original quantities and history remain unchanged until their own permitted receipt. Keep the legacy PO intact and leave every other legacy line’s follow-up state as recorded.

**Testable behaviours:**

1. On a pre-release PO with Northline and Valley Diesel parts, receive a Northline invoice: only Northline quantities are recorded against the original PO number; Valley lines, quantities and history are unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** A PO created before release with two vendors (needs staging data made before deployment; Rule 151).

**"As today" / must-not-change:**
- Valley’s lines, original quantities and history remain unchanged until their own permitted receipt.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-E4

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E4: Napa delivers a radiator for work order S2-1042 in the morning. The client later orders a hose using PO S2-1042 and records a separate purchase. Staff receive only the hose when it arrives. The radiator remains received and any existing radiator vendor invoice stays intact.

**Testable behaviours:**

1. Napa radiator received on S2-1042; later a hose ordered on PO S2-1042; receive only the hose: radiator stays received, its vendor invoice is intact.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts.

**"As today" / must-not-change:**
- The radiator remains received and any existing radiator vendor invoice stays intact.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-E5

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E5: The client ordered a radiator and hose together for work order S2-1057, but the placed PO lists only the radiator. When both arrive on one invoice, an authorized receiver confirms the hose belonged to the original order, adds it to the placed PO and receives both on the same vendor invoice. The history records who added the hose and when, with the original placement event intact.

**Testable behaviours:**

1. Radiator and hose ordered for S2-1057, placed PO lists only the radiator; an authorized receiver adds the hose to the placed PO and receives both on one vendor invoice; history shows who added the hose and when, with the original placement event intact.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "Authorized receiver" — which permission allows adding a part to a placed PO?

**Cross-refs:** —

---
### S6-E6

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E6: Napa delivers a $400 radiator for work order S2-1057 and six $10 oil filters bought for inventory on one $460 invoice before tax. The radiator is on its work-order PO and there is no inventory PO for the filters. Staff create an inventory PO for Napa with New PO, save it as a Draft (S3-R14), add the six filters with Add Part (S6-R15), then receive both POs together in Receive Parts. The same $460 vendor invoice links both POs.

**Testable behaviours:**

1. Radiator $400 on S2-1057's PO and six $10 filters with no PO: create a Napa inventory PO, Save as Draft, Add Part (6 filters), then receive both POs together: one $460 vendor invoice links both POs.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $400 + 6 × $10 = $460 before tax.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S3-R14, S6-R15

---
### S6-E7

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E7: Napa delivers a $400 radiator for work order S2-1057 and $150 brake pads for part sale P2-1062 on one $550 invoice before tax. The pads aren’t on a PO yet. Staff order the pads from the part sale or Tasks first, then receive the radiator and the pads together in Receive Parts. The same $550 vendor invoice links both POs.

**Testable behaviours:**

1. Radiator $400 for S2-1057, pads $150 for part sale P2-1062 not yet on a PO: order the pads first, then receive both: one $550 vendor invoice links both POs.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $400 + $150 = $550.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-E8

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E8: Napa sends one $600 invoice for a $400 radiator, $150 brake pads and a $50 hose whose job staff can’t yet identify. Staff receive the radiator and pads, and Total shows $550.00. When staff confirm work order S2-1070 needs the hose, they add and order it there, then receive it on the same vendor invoice with Continue Receiving (S13-R5). Total then shows the printed $600.00.

**Testable behaviours:**

1. Napa $600 invoice: receive radiator and pads; Total shows $550.00. Then add and order the hose on S2-1070 and receive it with Continue Receiving: Total shows $600.00.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $400 + $150 = $550; + $50 = $600.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R5

---
### S6-E11

*Story 6 — Receive actual quantities in one flow · section: Edge cases*

**Verbatim:**

> S6-E11: A customer approves a vendor-sourced hose on a work order with Require Ordering Parts off. The hose moves to the Receive tab on the job’s PO even though the supplier is blank. When it arrives with a Napa invoice, staff open Receive, see Vendor Missing, select Napa for the hose and save it on the existing work-order PO. Other vendors’ lines stay unchanged.

**Testable behaviours:**

1. With Require Ordering Parts off, approve a vendor-sourced hose with blank supplier: it moves to Receive on the job's PO. Open Receive: Vendor Missing; choose Napa for the hose; save on the existing PO; other vendors' lines unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Require Ordering Parts off; part with no vendor on a work order. *Auto-derived from wording:* a work order with waiting vendor parts; the setting Require Ordering Parts (on/off).

**"As today" / must-not-change:**
- When it arrives with a Napa invoice, staff open Receive, see Vendor Missing, select Napa for the hose and save it on the existing work-order PO.
- Other vendors’ lines stay unchanged.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S6-R11

*Story 6 — Receive actual quantities in one flow · section: Error handling*

**Verbatim:**

> S6-R11: “The receipt could not be saved. Your entries are kept.” shows as a toast with a Try Again button. Preserve entered quantities, matches and invoice details. If availability changes, offer Refresh. Show the latest permitted details and keep what staff entered so they can review the changes before saving. Refresh does not save the receipt.

**Testable behaviours:**

1. Make the save fail: toast "The receipt could not be saved. Your entries are kept." with Try Again; quantities, matches and invoice details are kept.
2. If availability changed, Refresh is offered; it shows the latest details, keeps your entries and does not save.

**Screen / labels — quoted in PRD:** “The receipt could not be saved. Your entries are kept.”

**Screen / labels — also named:** "The receipt could not be saved. Your entries are kept." · Try Again · Refresh

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** Save failure, retry, refresh without saving.

**Unclear / conflicting:**
- How a manual tester forces a save failure or an availability change (likely two browser sessions or an automation hold).

**Cross-refs:** —

---

## Story 7: Track delivery problems and corrections

**Story context (verbatim, from the PRD):**

> As a parts person, I want to record problems with delivered parts and resolve their disposition so I can avoid losing shortages or parts for the wrong shop.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · board 7.1 (damaged part received, then returned); Returns › Credits as today, boards 14.1, 14.3–14.5.
> Jira: [SV-13720](https://shopview.atlassian.net/browse/SV-13720)
> Form factor: Desktop-first receiving; issue visibility on existing technician/work-order surfaces remains mobile-optimized.
> Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
> Prerequisites
> - The user can receive through the current entry point; returns retain their existing permissions.

**Unnumbered error-handling line(s) in this story (verbatim, no requirement id):**

> - A failed return or credit save shows the existing Returns flow’s message, as today. A failed receipt save follows S6-R11.

### S7-R4

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R4: An unordered or wrong part delivered to this shop, including goods meant for another shop, isn’t received. Staff sort it out with the vendor, as today.

**Testable behaviours:**

1. Confirm Receive Parts gives no way to receive a delivered part that is on no PO or need (other than the deliberate Quick Receive path, S6-R42).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- Staff sort it out with the vendor, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Quick Receive (S6-R42) receives parts with no PO; confirm it is not in conflict with "An unordered or wrong part ... isn't received".

**Cross-refs:** —

---
### S7-R5

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R5: Keeping a misdelivered part requires explicit vendor authorization; a staff preference to keep it is insufficient. An authorization or resolution note alone does not purchase or receive the goods: any subsequent acquisition/receiving must be a separate deliberate permitted action with its destination and financial details.

**Testable behaviours:**

1. Confirm no "keep misdelivered part" action exists; any purchase of such goods is a separate New PO / receive.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Not checkable by hand beyond the absence of a keep action; process rule only.

**Cross-refs:** —

---
### S7-R8

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R8: Staff start a return from the original vendor invoice, not from the PO. Create Return on the vendor invoice opens today’s Create Return page, with the same layout and fields and the breadcrumbs in S15-R27. The vendor comes from that vendor invoice and is locked. Its inventory lines are listed, and only those lines can be chosen. Its work-order and part-sale lines are returned from their work order or part sale, as today, and the page links to each of them. A vendor credit starts the same way on today’s Create Credit page. Starting from Returns works as today.

**Testable behaviours:**

1. Open an original vendor invoice with an inventory line and a work-order line; click Create Return: today's Create Return page opens with the same layout and fields and breadcrumbs; Vendor is that vendor and locked; only that invoice's inventory lines are listed and selectable; the work-order line is not selectable and the page links to its work order.
2. Click Create Credit: today's Create Credit page opens the same way.
3. Start a return from Returns: works as today.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Create Return · Create Credit · Returns

**Data needed:** Vendor invoice with an inventory line, a work-order line and a part-sale line. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; an inventory part / inventory PO.

**"As today" / must-not-change:**
- Create Return on the vendor invoice opens today’s Create Return page, with the same layout and fields and the breadcrumbs in S15-R27.
- Its work-order and part-sale lines are returned from their work order or part sale, as today, and the page links to each of them.
- A vendor credit starts the same way on today’s Create Credit page.
- Starting from Returns works as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Breadcrumb wording is in S15-R27 (PRD part 3).

**Cross-refs:** Requirements: S15-R27

---
### S7-R19

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R19: Create Return and Create Credit are buttons on the page of an original vendor invoice with part lines, except a carrier invoice. They are grey and sit at the top right, beside the blue Edit Vendor Invoice (S13-R16). They show to staff who can open today’s Create Return and Create Credit pages.

**Testable behaviours:**

1. On a vendor invoice with part lines, Create Return and Create Credit are grey buttons top right beside the blue Edit Vendor Invoice.
2. On a carrier invoice they are absent.
3. As a user who can't open today's Create Return / Create Credit pages, they are absent.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Create Return · Create Credit · Edit Vendor Invoice

**Data needed:** Parts vendor invoice; carrier invoice; user without returns access. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a carrier set up as a vendor.

**"As today" / must-not-change:**
- They show to staff who can open today’s Create Return and Create Credit pages.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16

---
### S7-R9

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R9: Recording a return or credit leaves the original vendor invoice unchanged. The vendor credit is a separate record that names the vendor invoice it started from and the line it credits. Today a return or credit made on the Create Return or Create Credit page doesn’t name a vendor invoice.

**Testable behaviours:**

1. Create a return or credit from a vendor invoice: the original vendor invoice's lines and totals are unchanged; the credit shows which vendor invoice and line it came from.
2. A credit made from Returns (not from a vendor invoice) names no vendor invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- S7-R9: Recording a return or credit leaves the original vendor invoice unchanged.
- Today a return or credit made on the Create Return or Create Credit page doesn’t name a vendor invoice.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Where on screen does the credit name its vendor invoice and line?

**Cross-refs:** —

---
### S7-R17

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R17: A core return is linked to the vendor invoice the core came on. Returning a work-order part in full creates its core return automatically and puts both on the same vendor credit, as today.

**Testable behaviours:**

1. Return a work-order part with a core in full: a core return is created automatically and both are on the same vendor credit, linked to the vendor invoice the core came on.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Work-order part with a core, received on a vendor invoice. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part with a core.

**"As today" / must-not-change:**
- Returning a work-order part in full creates its core return automatically and puts both on the same vendor credit, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-R10

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R10: A job-assignment correction requires the new destination’s ordering permission at the active location (S16-R4). It retains the original PO and vendor invoice and records the old/new destination, actor and time. Financial document locks remain. For a single supplier line matching multiple destinations, prefill each matched quantity in Receive and let staff adjust the split before saving. Preserve one supplier line and vendor invoice. Ten filters matched six to a job and four to stock may be changed to five and five. Compare the total delivered now with the combined quantity still outstanding on those matched orders. Confirm any excess under S6-R9.

**Testable behaviours:**

1. As a user with ordering permission at the active location, reassign a received line from job A to job B: PO and vendor invoice are kept; history records old/new destination, who and when.
2. As a user without ordering permission for job B's destination: not allowed.
3. Receive 10 filters matched 6 to a job and 4 to stock: the split is prefilled; change to 5 and 5 and save: one supplier line and one vendor invoice remain.
4. Deliver more than the combined outstanding quantity: the excess is confirmed under S6-R9.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** One supplier line split job/stock; two jobs; user with and without ordering permission (S16-R4). *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 6 + 4 = 10 → 5 + 5 = 10; excess = delivered − combined outstanding (e.g. 12 − 10 = 2).

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Which screen performs a job-assignment correction is not named in this part.

**Cross-refs:** Requirements: S16-R4, S6-R9

---
### S7-R18

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R18: Moving, splitting or reassigning a line to another job keeps it on its original vendor order and PO. The new job then lists that PO among its POs (S13-R8).

**Testable behaviours:**

1. Move or split a line to another job: it stays on its original vendor order and PO, and the new job lists that PO among its POs.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R8

---
### S7-R12

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R12: A physical return and a price-only supplier credit are distinct. A physical return changes the returned quantity once; a price-only credit adjusts value without another physical movement.

**Testable behaviours:**

1. Record a physical return of 2: stock drops by 2 once. Record a price-only credit: value changes, quantity does not.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-R13

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R13: Recording a supplier credit after a physical return does not deduct the same quantity again. Cost and quantity corrections are traceable to their original receipt, return and vendor invoice.

**Testable behaviours:**

1. Physical return of 2, then a supplier credit for the same 2: quantity is not deducted again; each correction traces to its receipt, return and vendor invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-R14

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R14: A credit against an already paid vendor invoice can remain available for an authorized later application or refund through the established accounting route; the original vendor invoice remains intact. List it on Returns › Credits as an unapplied credit.

**Testable behaviours:**

1. Credit a paid vendor invoice: the original is intact and the credit is listed on Returns › Credits as unapplied.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Returns › Credits

**Data needed:** Paid vendor invoice. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-R16

*Story 7 — Track delivery problems and corrections · section: Requirements*

**Verbatim:**

> S7-R16: A damaged part is received like any other part and returned through the existing Returns flow, as today. Receive has no damaged-part entry.

**Testable behaviours:**

1. Receive a damaged part like any other, then return it through Returns; Receive Parts has no damaged-part option.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- S7-R16: A damaged part is received like any other part and returned through the existing Returns flow, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-N4

*Story 7 — Track delivery problems and corrections · section: Negative cases*

**Verbatim:**

> S7-N4: Recording a credit does not automatically apply it to another vendor invoice, issue a refund or satisfy a still-required usable replacement.

**Testable behaviours:**

1. Record a credit: it is not auto-applied to another vendor invoice, not refunded, and does not mark a replacement as received.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-N5

*Story 7 — Track delivery problems and corrections · section: Negative cases*

**Verbatim:**

> S7-N5: Goods delivered to the wrong shop create no receipt, stock movement, work-order allocation or vendor invoice.

**Testable behaviours:**

1. Goods for the wrong shop: nothing is received, no stock movement, no work-order allocation, no vendor invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Process rule; nothing is entered in ShopView, so only the absence can be checked.

**Cross-refs:** —

---
### S7-E1

*Story 7 — Track delivery problems and corrections · section: Edge cases*

**Verbatim:**

> S7-E1: A partial return does not imply all parts on the PO were returned. Retain distinct receipt, return and credit records.

**Testable behaviours:**

1. Return 1 of 3 parts on a PO: the other 2 stay received; receipt, return and credit are separate records.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S7-E3

*Story 7 — Track delivery problems and corrections · section: Edge cases*

**Verbatim:**

> S7-E3: A price-only credit for goods the client keeps adjusts the financial value without reducing physical quantity. A partial physical return adjusts only the units actually returned.

**Testable behaviours:**

1. Price-only credit on kept goods: quantity unchanged; partial return of 1 of 3 reduces stock by 1 only.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---

## Story 8: Receive when a packing slip comes before the vendor invoice

**Story context (verbatim, from the PRD):**

> As an employee receiving parts, I want to finish the job when supplier paperwork arrives later so I can keep outstanding receiving visible and preserve the existing controlled invoice exception.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › work order record (Complete) and the part sale; boards 6.1, 6.2, 10.7 Complete follows Require Receiving Parts Before Completion.
> Jira: [SV-13721](https://shopview.atlassian.net/browse/SV-13721)
> Form factor: Desktop-first receiving and financial completion.
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
> Prerequisites
> - The service work order or part sale has vendor parts waiting to receive. On a service work order, only staff with the existing Work orders › Receive later permission can use the exception.

**Unnumbered error-handling line(s) in this story (verbatim, no requirement id):**

> - Receive Later and Create Invoice keep their existing messages. A failed receipt save follows S6-R11.

### S8-R1

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R1: If staff have only a packing slip, keep the parts on the Receive tab until the vendor invoice arrives.

**Testable behaviours:**

1. With only a packing slip, leave the parts unreceived: they stay on the Receive tab.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-R2

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R2: Allow a technician to complete the work line while the supplier receipt is outstanding.

**Testable behaviours:**

1. As a technician, complete the work line while its part is still waiting to be received.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-R3

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R3: Once supplier paperwork arrives, receive the actual quantities once in the usual flow.

**Testable behaviours:**

1. When the vendor invoice arrives, receive the actual quantities once through Receive Parts.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-R4

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R4: For service work orders, follow Require Receiving Parts Before Completion. When on, an outstanding vendor receipt blocks work-order completion, review and customer invoicing unless staff receive the part or an employee with Work orders › Receive later uses the existing exception. A technician can still complete the job line under S8-R2. The exception leaves the supplier receipt and vendor invoice outstanding. In Tasks, mark deferred parts Awaiting Vendor Invoice on the Receive tab under S1-R5.

**Testable behaviours:**

1. With Require Receiving Parts Before Completion on and a part waiting: work-order completion, review and customer invoicing are blocked.
2. A technician can still complete the job line.
3. A user with Work orders › Receive later uses the exception: the work order proceeds; the receipt and vendor invoice stay outstanding; on Tasks › Receive the part shows Awaiting Vendor Invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Require Receiving Parts Before Completion · Receive later · Awaiting Vendor Invoice

**Data needed:** Setting on; user with Receive later and one without; technician. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; a user with Work orders › Receive later; the setting Require Receiving Parts Before Completion (on/off); Tasks › Receive tab entries.

**"As today" / must-not-change:**
- When on, an outstanding vendor receipt blocks work-order completion, review and customer invoicing unless staff receive the part or an employee with Work orders › Receive later uses the existing exception.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S8-R2, S1-R5

---
### S8-R6

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R6: Distinguish an unknown supplier cost from a supplier-confirmed no-charge amount. An unknown unit cost shows blank. A vendor-confirmed no-charge cost shows $0.00.

**Testable behaviours:**

1. A line with an unknown cost shows a blank cost; a vendor-confirmed no-charge line shows $0.00.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- How does staff mark a $0.00 as vendor-confirmed rather than unknown (see S13-R28 "entered or confirmed")?

**Cross-refs:** —

---
### S8-R7

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R7: A receiver without financial access cannot see or change restricted supplier or customer amounts.

**Testable behaviours:**

1. As a receiver without financial access, supplier and customer amounts are hidden or locked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-R16

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R16: When Require Receiving Parts Before Completion is off, an outstanding vendor receipt does not block completing the service work order or invoicing the customer. The receipt stays outstanding for staff to record when the vendor invoice arrives.

**Testable behaviours:**

1. With Require Receiving Parts Before Completion off and a part waiting, complete the work order and invoice the customer: allowed; the receipt stays outstanding.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; the setting Require Receiving Parts Before Completion (on/off).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-R17

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Requirements*

**Verbatim:**

> S8-R17: Keep the existing part-sale flow for vendor parts. As today, an outstanding vendor receipt doesn’t stop staff from creating the customer invoice from Finance once the sale is Complete. When the vendor invoice arrives, staff receive the parts with Receive on the part sale, or on its PO in Parts › Purchase Orders (S6-R25). Enter the vendor invoice number and save the receipt. Staff can still receive outstanding parts after the sale is invoiced or paid (S9-R36). Require Ordering Parts applies to part sales too: with it off, a part sale’s vendor parts skip Order (S1-R15). Today it applies only to work orders. Require Receiving Parts Before Completion applies only to work orders, and part sales otherwise keep today’s flow.

**Testable behaviours:**

1. Complete a part sale with a vendor part waiting: Finance › Create Invoice is enabled.
2. When the vendor invoice arrives, receive on the part sale or its PO; enter the invoice number and save. Repeat after the sale is invoiced or paid: still allowed.
3. With Require Ordering Parts off, approve a part sale's vendor part: it skips Order and goes straight to Receive.
4. Require Receiving Parts Before Completion does not affect part sales.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Create Invoice · Finance · Receive · Require Ordering Parts · Require Receiving Parts Before Completion

**Data needed:** Part sale with a vendor part; both settings on and off. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a part sale; a work order with waiting vendor parts; the setting Require Receiving Parts Before Completion (on/off); the setting Require Ordering Parts (on/off).

**"As today" / must-not-change:**
- S8-R17: Keep the existing part-sale flow for vendor parts.
- As today, an outstanding vendor receipt doesn’t stop staff from creating the customer invoice from Finance once the sale is Complete.
- Today it applies only to work orders.
- Require Receiving Parts Before Completion applies only to work orders, and part sales otherwise keep today’s flow.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Require Ordering Parts now applying to part sales is a change from today; it is a "must change" item, not an invariant.

**Cross-refs:** Requirements: S6-R25, S9-R36, S1-R15

---
### S8-N1

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Negative cases*

**Verbatim:**

> S8-N1: A packing slip does not change the received quantity or create a supplier payable.

**Testable behaviours:**

1. Recording nothing from a packing slip: received quantity and payables unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-N2

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Negative cases*

**Verbatim:**

> S8-N2: Receiving permission does not grant authority to use the customer invoicing exception.

**Testable behaviours:**

1. A user with receiving permission but without Receive later can't use the invoicing exception.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-N3

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Negative cases*

**Verbatim:**

> S8-N3: A quote estimate or undocumented amount must not become the final supplier cost.

**Testable behaviours:**

1. A quote estimate never becomes the final supplier cost automatically.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Not a UI step by itself; check that the received cost is only what staff enter.

**Cross-refs:** —

---
### S8-N4

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Negative cases*

**Verbatim:**

> S8-N4: The service work order’s Receive Later exception is unavailable on the part-sale path. A part sale doesn’t need it (S8-R17).

**Testable behaviours:**

1. On a part sale, no Receive Later exception is offered.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a part sale; a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S8-R17

---
### S8-E1

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Edge cases*

**Verbatim:**

> S8-E1: A technician can complete a work line while the part remains Awaiting. Where receipt is required for customer invoicing, authorized staff can use Receive Later.

**Testable behaviours:**

1. Technician completes a line while the part is Awaiting; where receipt is needed for invoicing, an authorized user uses Receive Later.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-E2

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Edge cases*

**Verbatim:**

> S8-E2: When the vendor invoice arrives after Receive Later, its covered parts are received once against the existing PO and its history.

**Testable behaviours:**

1. After Receive Later, receive the vendor invoice: the parts are received once against the same PO, history kept.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- S8-E2: When the vendor invoice arrives after Receive Later, its covered parts are received once against the existing PO and its history.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S8-E4

*Story 8 — Receive when a packing slip comes before the vendor invoice · section: Edge cases*

**Verbatim:**

> S8-E4: An approved part sale has one vendor part Awaiting and the client has only a packing slip. Once the sale is Complete, Finance enables Create Invoice, as today, and the part stays on the Receive tab. Staff receive the part on its PO when the vendor invoice arrives, even if the sale has been invoiced (S9-R36).

**Testable behaviours:**

1. Approved part sale with one part Awaiting; complete the sale: Finance enables Create Invoice; the part stays on Receive; receive it later even after invoicing.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale.

**"As today" / must-not-change:**
- Once the sale is Complete, Finance enables Create Invoice, as today, and the part stays on the Receive tab.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R36

---

## Story 9: Price parts at receipt and complete missing costs

**Story context (verbatim, from the PRD):**

> As a service advisor, I want to record real costs and see when receiving changes a customer price, so I can keep billing moving and margins honest.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts and Vendor Invoices; boards 1.10 sell price on Requested, 4.2, 4.3, 17.10 Receive cost notices, 17.5 closed-period correction waiting for confirmation, 17.6 Discard Correction.
> Jira: [SV-13722](https://shopview.atlassian.net/browse/SV-13722); task [SV-13868](https://shopview.atlassian.net/browse/SV-13868)
> Form factor: Mobile-optimized for existing work-order invoicing surfaces; detailed receiving remains desktop-first.
> Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
> Prerequisites
> - Existing cost, pricing and customer-invoicing permissions apply; issuing an invoice does not itself grant cost-edit rights.

**Unnumbered error-handling line(s) in this story (verbatim, no requirement id):**

> - A failed receipt save follows S6-R11. A correction that fails to post follows S17-R7 or S18-R7.

### S9-R1

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R1: When a work-order or part-sale line is received at a new cost, its selling price changes automatically to keep the line’s own margin, as today. The new price is the new cost × the current price ÷ the previous cost, rounded to the cent with half a cent rounding up. The new cost has no freight share (S9-R29). Staff without See Financial Data receive at the PO’s cost, as today, so their receipt doesn’t change an existing price. The customer isn’t asked to approve again. For example, a line with a $60.00 cost and a $90.00 price, received at $66, becomes $99.00. A line with no price takes the pricing matrix price at its first cost (S9-R2). Once Tiered Pricing is released, a tier-priced line takes its new tier price instead ([Tiered Pricing](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=938213378) TP-S11-R9).

**Testable behaviours:**

1. A work-order line at $60.00 cost / $90.00 price is received at $66.00 (by a user with See Financial Data): price becomes $99.00; no customer re-approval is asked.
2. As a user without See Financial Data, receive the same line: it is received at the PO's cost and the price is unchanged.
3. A line with no price takes the matrix price at its first cost.
4. With freight split, the new cost carries no freight share.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Work-order line with cost and price; pricing matrix; both users. *Auto-derived from wording:* users with and without See Financial Data; freight on the receipt; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- S9-R1: When a work-order or part-sale line is received at a new cost, its selling price changes automatically to keep the line’s own margin, as today.
- Staff without See Financial Data receive at the PO’s cost, as today, so their receipt doesn’t change an existing price.

**Numbers:** New price = new cost × current price ÷ previous cost, rounded to the cent, half a cent up. PRD: 66 × 90 ÷ 60 = $99.00. Own: cost $7.00 / price $10.00 received at $7.50 → 7.5 × 10 ÷ 7 = 10.714… → $10.71. Half-cent case: cost $2.00 / price $1.01 received at $1.00 → $0.505 → $0.51.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "Half a cent rounding up" here vs "half away from zero" in S6-R13 / S9-R34 — same for positive amounts; confirm there is one rounding rule.
- Tiered Pricing (TP-S11-R9) changes this after its release — another document.

**Cross-refs:** Requirements: S9-R29, S9-R2 · Other documents: Tiered Pricing TP-S11-R9

---
### S9-R29

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R29: Selling prices are worked out from the part cost without any freight share, whether or not Charge freight to customers is ticked (S10-R10). The customer pays freight only on the Freight line (S11-R20).

**Testable behaviours:**

1. With freight split and Charge freight to customers ticked or not, the new price is worked out from the part cost only.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S10-R10, S11-R20

---
### S9-R20

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R20: A Manual (overridden) price reprices under S9-R1, as today. A part with a Fixed Sell Price keeps its price, as today. On a Fixed Line Total line, the part price reprices and the line total doesn’t change, as today. On a Fixed Labor line, the part price reprices and the line total changes with it, as today. For example, $200.00 of Fixed Labor with a $90.00 part that reprices to $99.00 totals $299.00. A part received at $0.00 keeps its price (Tiered Pricing TP-S11-R9). A blank (unknown) cost never reprices a line (S9-N3). A later authorized selling-price override remains a separate action recorded under S9-R15.

**Testable behaviours:**

1. Manual (overridden) price $95.00 on $60.00 cost, received at $66.00: becomes $104.50.
2. Fixed Sell Price $120.00: stays $120.00.
3. Fixed Line Total $250.00: part price changes, line total stays $250.00.
4. Fixed Labor $200.00 with a $90.00 part repriced to $99.00: line total $299.00.
5. Received at $0.00: price kept. Blank cost: no repricing.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Lines with Manual price, Fixed Sell Price part, Fixed Line Total, Fixed Labor.

**"As today" / must-not-change:**
- S9-R20: A Manual (overridden) price reprices under S9-R1, as today.
- A part with a Fixed Sell Price keeps its price, as today.
- On a Fixed Line Total line, the part price reprices and the line total doesn’t change, as today.
- On a Fixed Labor line, the part price reprices and the line total changes with it, as today.

**Numbers:** 66 × 95 ÷ 60 = $104.50; $200.00 + $99.00 = $299.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R1, S9-N3, S9-R15 · Other documents: Tiered Pricing TP-S11-R9

---
### S9-R30

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R30: On an invoiced or paid service work order, a receipt can’t change a part’s filled cost, as today. A part reordered under S5-R24 is the exception: it takes its received cost, and its sell price and the issued invoice don’t change (S13-R59). Receive shows that cost read-only, with the note “Read-only: its work order is invoiced or paid.” A receipt that would change it is refused with today’s message (§8), and nothing in the receipt saves. A receipt at the line’s existing cost saves. A part with no cost yet, or a $0.00 cost, takes its first cost. If that part has no price, it takes the pricing matrix price at its first cost, as today (S9-R2), and the work order shows the new price. A part that already has a price keeps it. The issued customer invoice and payments don’t change (S9-R9). An invoiced or paid part sale follows S9-R36. A part returned to the Receive tab under S13-R59 follows S13-R59. From Tiered Pricing’s release, that first-cost price follows Tiered Pricing TP-S11-R9.

**Testable behaviours:**

1. On an invoiced service work order, Receive shows a filled cost read-only with "Read-only: its work order is invoiced or paid."
2. A receipt that would change that cost is refused with today's message; nothing in the receipt saves. A receipt at the same cost saves.
3. A part with no cost (or $0.00) takes its first cost; with no price it gets the matrix price and the work order shows it; with a price it keeps it. Issued invoice and payments are unchanged.
4. A part reordered under S5-R24 takes its received cost; its sell price and the invoice don't change.

**Screen / labels — quoted in PRD:** “Read-only: its work order is invoiced or paid.”

**Screen / labels — also named:** "Read-only: its work order is invoiced or paid."

**Data needed:** Invoiced work order and paid work order with an outstanding part (filled cost, no cost, $0.00 cost; with and without price); a part reordered under S5-R24. *Auto-derived from wording:* a paid or partly paid vendor invoice or job; a part sale; a work order with waiting vendor parts; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- S9-R30: On an invoiced or paid service work order, a receipt can’t change a part’s filled cost, as today.
- Receive shows that cost read-only, with the note “Read-only: its work order is invoiced or paid.” A receipt that would change it is refused with today’s message (§8), and nothing in the receipt saves.
- A receipt at the line’s existing cost saves.
- If that part has no price, it takes the pricing matrix price at its first cost, as today (S9-R2), and the work order shows the new price.

**Numbers:** — (no calculation)

**Timing / failure:** Refused receipt: nothing saves.

**Unclear / conflicting:**
- A $0.00 cost is treated as "no cost yet" here, but S8-R6 / S9-R20 treat a vendor-confirmed $0.00 as a real cost that keeps its price. Which applies on an invoiced work order?
- "today's message" text is in §8 (PRD part 3).

**Cross-refs:** Requirements: S5-R24, S13-R59, S9-R2, S9-R9, S9-R36 · Other documents: Tiered Pricing TP-S11-R9 · Also: §8 (PRD messages section, in PRD part 3)

---
### S9-R36

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R36: An invoiced or paid part sale can receive its outstanding parts. The receipt updates stock and the vendor invoice, and the part’s cost takes the received cost (S9-R33). Its sell prices never change, so S9-R1 doesn’t apply, and its issued invoice and payments stay as they are (S9-R9). Today ShopView refuses this receipt.

**Testable behaviours:**

1. Invoice (and separately pay) a part sale with an outstanding part; receive it: stock and the vendor invoice update; the part's cost becomes the received cost; sell price, invoice and payments unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Invoiced part sale; paid part sale. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a part sale.

**"As today" / must-not-change:**
- Today ShopView refuses this receipt.
- *Note:* Changed behaviour: today ShopView refuses this receipt.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R33, S9-R1, S9-R9

---
### S9-R21

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R21: S9-R1, S9-R2 and Story 11’s customer freight don’t apply to Internal or No Charge work orders, or to a no-charge line on a billable work order, as [Internal Work Orders](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=942243841) defines them (SV-11665). This applies once Internal Work Orders is released; until then there are no Internal or No Charge work orders.

**Testable behaviours:**

1. After Internal Work Orders is released: receiving at a new cost on an Internal or No Charge work order (or a no-charge line) does not reprice and gets no customer freight.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Depends on Internal Work Orders (SV-11665), not yet released; cases would be held until then.

**Cross-refs:** Requirements: S9-R1, S9-R2 · Tickets: SV-11665 · Also: Internal Work Orders

---
### S9-R32

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R32: Receiving an inventory line works as today, except for its cost. Staff with See Financial Data can edit its unit cost on Receive whether it is $0.00, blank or already filled in from the PO; today only a $0.00 or blank cost can be edited (SV-13868). For example, filters ordered on PO I2-2001 at $8.00 that Napa bills at $8.50 are received at $8.50. A part added for stock on a PO with no cost takes the cost staff type on Receive (S6-R15). The received cost updates the part’s Avg Cost. Stock received with a blank cost goes into Avg Cost at $0.00, as today. When the cost is entered, the Avg Cost of units still in stock is recalculated, and units already used keep $0.00. The sell price follows the part category’s pricing matrix, or the default matrix if the part has no category, with no prompt. A part with a Fixed Sell Price keeps its sell price. The PO line takes the received cost, as today; PO history keeps the ordered cost (S15-R3). This applies on today’s bulk receive page too.

**Testable behaviours:**

1. As a user with See Financial Data, edit an inventory line's unit cost on Receive whether it is $0.00, blank or filled from the PO: filters on I2-2001 at $8.00 received at $8.50.
2. Avg Cost updates; the sell price follows the category matrix (or default matrix) with no prompt; a Fixed Sell Price part keeps its price.
3. The PO line takes $8.50; PO history keeps the $8.00 ordered cost.
4. Receive with a blank cost: Avg Cost takes $0.00; enter the cost later: units still in stock are recalculated, used units keep $0.00.
5. Same on the bulk receive page.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Inventory part with category matrix; part without category; Fixed Sell Price part; PO I2-2001. *Auto-derived from wording:* users with and without See Financial Data; an inventory part / inventory PO; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- S9-R32: Receiving an inventory line works as today, except for its cost.
- Stock received with a blank cost goes into Avg Cost at $0.00, as today.
- The PO line takes the received cost, as today; PO history keeps the ordered cost (S15-R3).
- This applies on today’s bulk receive page too.
- *Note:* Changed behaviour: today only a $0.00 or blank cost can be edited (SV-13868).

**Numbers:** Avg Cost example (weighted, assumed as today's method): 10 in stock at $8.00 + 10 received at $8.50 → $8.25.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The Avg Cost recalculation formula for "units still in stock" after a blank-cost receipt is not given.

**Cross-refs:** Requirements: S6-R15, S15-R3 · Tickets: SV-13868

---
### S9-R33

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R33: On a work-order or part-sale line, the cost entered on Receive Parts becomes the part’s cost. Staff with See Financial Data can edit it on Receive whether or not it is already filled in, as today; on an invoiced or paid service work order, a filled cost can’t be edited (S9-R30). The sell price then follows S9-R1. For example, a line with a $60.00 cost and a $90.00 price received at $66 shows a $66.00 cost, a $99.00 price and the same 33.3% margin. When a line is received over several receipts at different unit costs, each receipt adds its own part to the work order at its own cost, as today. The line’s selling price follows the latest receipt under S9-R1 and applies to every part already received on that line, as today (not on an invoiced or paid work order or part sale; S9-R30, S9-R36). Each part keeps its own cost, so its margin differs. For example, 2 received at $10.00 and 2 at $12.00 on a $10.00 / $15.00 line give $10.00 / $18.00 and $12.00 / $18.00.

**Testable behaviours:**

1. Receive a $60.00 / $90.00 line at $66.00: shows $66.00 cost, $99.00 price, 33.3% margin.
2. Receive 2 at $10.00 then 2 at $12.00 on a $10.00 / $15.00 line: two parts on the work order, $10.00 / $18.00 and $12.00 / $18.00.
3. On an invoiced or paid service work order a filled cost can't be edited.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a paid or partly paid vendor invoice or job; users with and without See Financial Data; a part sale; a work order with waiting vendor parts.

**"As today" / must-not-change:**
- Staff with See Financial Data can edit it on Receive whether or not it is already filled in, as today; on an invoiced or paid service work order, a filled cost can’t be edited (S9-R30).
- When a line is received over several receipts at different unit costs, each receipt adds its own part to the work order at its own cost, as today.
- The line’s selling price follows the latest receipt under S9-R1 and applies to every part already received on that line, as today (not on an invoiced or paid work order or part sale; S9-R30, S9-R36).

**Numbers:** Margin = (price − cost) ÷ price: (99 − 66) ÷ 99 = 33.3%. Latest receipt: 12 × 15 ÷ 10 = $18.00, applied to both parts; margins 44.4% and 33.3%.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R30, S9-R1, S9-R36

---
### S9-R34

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R34: When a received unit cost becomes a work-order or part-sale part’s cost (S9-R33), it is rounded to two decimals, half away from zero. For example, $1.23456 becomes $1.23.

**Testable behaviours:**

1. Receive at $1.23456 on a work-order line: the part's cost shows $1.23.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Rounded to 2 decimals half away from zero: $1.23456 → $1.23; own: $1.23500 → $1.24.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R33

---
### S9-R2

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R2: For a new part’s initial suggested selling price, use the pricing matrix (Settings › Pricing) at the part cost, as today, without any freight share (S9-R29). Once Tiered Pricing is released, use the work order’s tier instead (Tiered Pricing TP-S10-R1). Fill a blank selling price on an unquoted draft when the actual cost and applicable matrix are available. Until Tiered Pricing is released, a price typed before the part had a cost keeps its price when its first cost arrives, as today. From Tiered Pricing’s release, a first cost prices the part by the work order’s tier, a typed price included (Tiered Pricing TP-S11-R9). Show the suggestion to staff with See Financial Data (S16-R5) and let the advisor choose whether to change the draft before quoting.

**Testable behaviours:**

1. A new part on an unquoted draft with a blank price gets the matrix price at its cost (no freight share); the suggestion shows to staff with See Financial Data; the advisor chooses whether to keep it.
2. A price typed before the part had a cost keeps its price when its first cost arrives.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* users with and without See Financial Data; a work order with waiting vendor parts; freight on the receipt; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- S9-R2: For a new part’s initial suggested selling price, use the pricing matrix (Settings › Pricing) at the part cost, as today, without any freight share (S9-R29).
- Until Tiered Pricing is released, a price typed before the part had a cost keeps its price when its first cost arrives, as today.

**Numbers:** Matrix cost × 1.5: cost $100.00 → $150.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- After Tiered Pricing's release (TP-S10-R1, TP-S11-R9) the rules change — another document.

**Cross-refs:** Requirements: S9-R29, S16-R5 · Other documents: Tiered Pricing TP-S10-R1, Tiered Pricing TP-S11-R9

---
### S9-R3

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R3: Job cost, part cost and margin reports include no vendor freight. Vendor freight is tracked in the Freight account (S10-R16). A customer Freight line counts where reports count fees today (S11-R21).

**Testable behaviours:**

1. Job cost, part cost and margin reports exclude vendor freight; a customer Freight line counts where fees count.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Which reports are "job cost, part cost and margin reports" is not listed.

**Cross-refs:** Requirements: S10-R16, S11-R21

---
### S9-R4

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R4: Freight allocation alone does not recalculate an existing stock selling price. Existing fixed-price and permitted deliberate price-change rules remain.

**Testable behaviours:**

1. Split freight on an inventory receipt: the part's stock sell price does not change because of the freight.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- S9-R4: Freight allocation alone does not recalculate an existing stock selling price.
- Existing fixed-price and permitted deliberate price-change rules remain.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-R8

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R8: Where cost is missing, affected amounts and margins show Cost Pending (S9-R14).

**Testable behaviours:**

1. A line with a missing cost shows Cost Pending for affected amounts and margins.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Cost Pending

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- On which screens exactly (work order Finance tab? reports?)

**Cross-refs:** Requirements: S9-R14

---
### S9-R9

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R9: Later actual supplier-cost recording preserves the issued customer invoice and payments; it does not silently edit or reverse a locked customer document.

**Testable behaviours:**

1. Enter a supplier cost later on an invoiced job: the issued customer invoice and payments are unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-R12

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R12: When staff correct an actual supplier cost, apply the confirmed treatment to the relevant inventory or job cost and profitability reporting. Preserve issued customer documents and payments. In an open accounting period, staff with See Financial Data and Vendor and order management › Create & Edit at that location can post the supplier cost adjustment. It posts once the other holds in S13-R23 clear. Units already used keep their cost; the correction updates the receipt and the Avg Cost of units still in stock, as a vendor invoice-line cost edit does today. Apply S9-R13 for closed periods.

**Testable behaviours:**

1. In an open period, a user with See Financial Data and Create & Edit at the location corrects a supplier cost: it posts once other holds clear; units used keep their cost; Avg Cost of units in stock updates.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Vendor invoice with an inventory line partly used. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The Avg Cost formula is "as a vendor invoice-line cost edit does today".

**Cross-refs:** Requirements: S13-R23, S9-R13

---
### S9-R18

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R18: While a vendor invoice is unpaid and in an open period, posted or not, staff with Vendor and order management › Create & Edit and See Financial Data can change a line’s unit cost and Qty Received without approval (S13-R61). Qty Received changes the vendor invoice amount, stock and job cost. A partially paid vendor invoice counts as paid, as today. Once it is paid or partly paid, or its period is closed, a change to a line’s unit cost or Qty Received is a correction under S13-R16, made by staff with the permissions in S9-R12. For example, Sam swaps the pads and filters unit costs entered on the wrong lines of this morning’s Napa vendor invoice, with no approval; the total doesn’t change.

**Testable behaviours:**

1. On an unpaid open-period vendor invoice (posted or not), a user with Create & Edit and See Financial Data changes unit cost and Qty Received with no approval; the amount, stock and job cost change.
2. On a partly paid or paid vendor invoice, or closed period, the same change is a correction (S13-R16).
3. Swap two line costs (pads/filters): total unchanged, no approval.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Unpaid, partly paid and paid vendor invoices. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit.

**"As today" / must-not-change:**
- A partially paid vendor invoice counts as paid, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R61, S13-R16, S9-R12

---
### S9-R25

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R25: Vendor invoices saved before release export as today. A posted one is corrected under S9-R18. Where today’s work-order receiving saved one vendor invoice per PO under the same vendor invoice number, those vendor invoices stay separate records with their numbers; nothing is merged at release. The S13-R4 check runs only when a vendor invoice number or vendor is entered or changed, so editing one of them without changing its number or vendor saves. Continue Receiving on one of them adds to that vendor invoice only. Search lists each of them (S13-R15). A new receipt that matches more than one of them is added to the most recent one that can still take parts (S13-R72), and the confirmation names its PO, for example “Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it.” (S13-R10). If none of them can, the receipt is blocked (S13-R72).

**Testable behaviours:**

1. A vendor invoice saved before release exports as today; editing it without changing its number or vendor saves.
2. Legacy invoices with the same number (one per PO) stay separate; Continue Receiving on one adds to that one only; search lists each.
3. A new receipt matching several is added to the most recent that can take parts; the confirmation names its PO, e.g. "Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it."; if none can, the receipt is blocked.

**Screen / labels — quoted in PRD:** “Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it.”

**Screen / labels — also named:** "Vendor invoice 88412 from Napa (PO S2-1042) already exists. These parts will be added to it."

**Data needed:** Pre-release vendor invoices with the same number on two POs (staging data made before deployment; Rule 151). *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- S9-R25: Vendor invoices saved before release export as today.
- Where today’s work-order receiving saved one vendor invoice per PO under the same vendor invoice number, those vendor invoices stay separate records with their numbers; nothing is merged at release.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "Most recent" — by invoice date or by date saved?

**Cross-refs:** Requirements: S9-R18, S13-R4, S13-R15, S13-R72, S13-R10

---
### S9-R24

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R24: A unit cost corrected after receipt, on an unpaid vendor invoice or later, doesn’t reprice the line; it keeps its selling price (Tiered Pricing TP-S11-R10). A cost mistyped at receipt reprices the line under S9-R1; staff fix the price with an override (S9-R15). A cost entered later on a line saved without one (S6-R42) is its first cost, so a line with no price takes the pricing matrix price (S9-R1). A Quick Receive line saved with its cost missing (S6-R50) also takes the pricing matrix price at its first cost, even when it holds the part’s sell price or $0.00. A part with a Fixed Sell Price keeps its price (S9-R20).

**Testable behaviours:**

1. Correct a unit cost after receipt (unpaid or later): the selling price is kept.
2. A mistyped cost at receipt reprices under S9-R1; fix the price with an override.
3. Enter a cost later on a line saved without one: a line with no price takes the matrix price; a Quick Receive cost-missing line takes the matrix price even if it holds the part's sell price or $0.00; a Fixed Sell Price part keeps its price.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; Quick Receive access; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Matrix cost × 1.5: first cost $40.00 → $60.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R1, S9-R15, S6-R42, S6-R50, S9-R20 · Other documents: Tiered Pricing TP-S11-R10

---
### S9-R13

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R13: A correction affecting a closed period is dated in the first open period (Fiscal Period Closure FPC-S2-R1). It is held until staff with the S9-R12 permissions at the vendor invoice’s location choose Confirm Correction on it; then it posts like any other correction (S9-R12). While it is held, staff with the S9-R12 permissions can choose Discard Correction instead; the vendor invoice goes back to how it was, and its history records who discarded it and when. Discard Correction asks for confirmation first (§8). A held correction doesn’t change Avg Cost, job cost or stock until it’s confirmed. This hold applies to Accounting Hub clients with Fiscal Period Closure live; QuickBooks clients get no closed-period hold.

**Testable behaviours:**

1. (Accounting Hub with Fiscal Period Closure live) Correct a vendor invoice in a closed period: the correction is dated in the first open period and held; Avg Cost, job cost and stock don't change yet.
2. Confirm Correction (by a user with S9-R12 permissions at the invoice's location): it posts.
3. Discard Correction: confirmation first; the vendor invoice goes back; history records who and when.
4. QuickBooks client: no closed-period hold.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Confirm Correction · Discard Correction

**Data needed:** Accounting Hub client with Fiscal Period Closure live and a closed month; QuickBooks client. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client; two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Discard confirmation text is in §8 (PRD part 3); Fiscal Period Closure (FPC-S2-R1) is another document.

**Cross-refs:** Requirements: S9-R12 · Other documents: Fiscal Period Closure FPC-S2-R1 · Also: §8 (PRD messages section, in PRD part 3)

---
### S9-R14

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R14: In existing affected cost/profit reports, keep the job or sale and known revenue visible under existing financial access. Where an item has no reliable cost, show Cost Pending for its profit and margin instead of a completed numeric result based on a guessed zero cost. Affected summaries retain a clear incomplete-cost indication and must not silently treat unknown costs as zero or label incomplete profit as final. This display rule does not block receiving/invoicing, remove revenue, add a new report or change the applicable valuation/tax policy.

**Testable behaviours:**

1. In affected cost/profit reports, a job with an unknown cost shows its revenue and Cost Pending for profit and margin, never a profit based on $0 cost.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- S9-R14: In existing affected cost/profit reports, keep the job or sale and known revenue visible under existing financial access.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-R15

*Story 9 — Price parts at receipt and complete missing costs · section: Requirements*

**Verbatim:**

> S9-R15: In the work order’s history, show each selling-price override to staff with the applicable history and financial access. Record the original matrix selling price, the override price, who made the change and when. This history entry is informational and requires no separate approval.

**Testable behaviours:**

1. Override a selling price: the work order's history shows original matrix price, override price, who and when, to staff with history and financial access.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a work order with waiting vendor parts; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-N1

*Story 9 — Price parts at receipt and complete missing costs · section: Negative cases*

**Verbatim:**

> S9-N1: Do not block this customer’s invoice because unrelated jobs or stock on the same PO lack costs.

**Testable behaviours:**

1. A PO shared by two jobs, one missing a cost: the other job's customer invoice is not blocked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-N2

*Story 9 — Price parts at receipt and complete missing costs · section: Negative cases*

**Verbatim:**

> S9-N2: Invoicing a customer while a part cost is pending shows no supplier cost to staff without See Financial Data and doesn’t unlock a locked customer document.

**Testable behaviours:**

1. As a user without See Financial Data, invoice a customer while a cost is pending: no supplier cost shows; locked documents stay locked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* users with and without See Financial Data.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-N3

*Story 9 — Price parts at receipt and complete missing costs · section: Negative cases*

**Verbatim:**

> S9-N3: Do not report an unknown-cost part as full revenue being profit, silently substitute zero, hide the underlying sale/revenue to conceal the missing cost, or expose financial data without the existing permission. Confirmed zero cost remains distinct from an unknown blank; this rule does not turn a genuine supported zero into missing data.

**Testable behaviours:**

1. An unknown-cost part shows Cost Pending, not full revenue as profit; a confirmed $0.00 cost shows as $0.00.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- S9-N3: Do not report an unknown-cost part as full revenue being profit, silently substitute zero, hide the underlying sale/revenue to conceal the missing cost, or expose financial data without the existing permission.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-E1

*Story 9 — Price parts at receipt and complete missing costs · section: Edge cases*

**Verbatim:**

> S9-E1: A $100 part with no price yet and a $10 split freight share keeps a $100.00 cost. With a matrix of cost × 1.5, its first price is $150.00 (S9-R2), and its Freight column shows $10.00. The matrix is an example, not a new pricing rule.

**Testable behaviours:**

1. A $100 part, no price, $10 freight share: cost $100.00, first price $150.00 (matrix × 1.5), Freight column $10.00.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 100 × 1.5 = $150.00; freight share not added.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R2

---
### S9-E2

*Story 9 — Price parts at receipt and complete missing costs · section: Edge cases*

**Verbatim:**

> S9-E2: A line with a $60.00 cost and a $90.00 price is received at $66 and becomes $99.00. A Manual price of $95.00 on the same cost becomes $104.50. A part with a Fixed Sell Price of $120.00 stays $120.00. On a $250.00 Fixed Line Total line, the part price changes and the line still totals $250.00.

**Testable behaviours:**

1. $60/$90 at $66 → $99.00; Manual $95.00 → $104.50; Fixed Sell Price $120.00 stays; $250.00 Fixed Line Total stays $250.00.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 66 × 90 ÷ 60 = 99; 66 × 95 ÷ 60 = 104.50.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S9-E3

*Story 9 — Price parts at receipt and complete missing costs · section: Edge cases*

**Verbatim:**

> S9-E3: If Accounting confirms under S9-R12 that an $80 cost on a paid vendor invoice must be corrected to $93, update the inventory or job cost by $13. The line keeps its selling price, because a correction under S9-R12 doesn’t reprice it (Tiered Pricing TP-S11-R10). The issued invoice and payment stay unchanged. A matching $80 invoice simply confirms the existing amount. A line received with a blank cost is priced by its first cost as S9-R2 describes; that first cost isn’t a correction.

**Testable behaviours:**

1. Correct a paid vendor invoice's $80 cost to $93: job or inventory cost rises $13; selling price, issued invoice and payment unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an inventory part / inventory PO.

**"As today" / must-not-change:**
- The issued invoice and payment stay unchanged.
- A matching $80 invoice simply confirms the existing amount.

**Numbers:** $93 − $80 = $13.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R12, S9-R2 · Other documents: Tiered Pricing TP-S11-R10

---
### S9-E4

*Story 9 — Price parts at receipt and complete missing costs · section: Edge cases*

**Verbatim:**

> S9-E4: A part sale has $200 of known revenue but no reliable part cost. Keep the $200 revenue visible to permitted staff and show Cost Pending for its unknown profit/margin rather than $200 profit. Once a supported amount is available, show the resulting profit and margin, without changing the issued customer invoice or payment.

**Testable behaviours:**

1. Part sale $200 revenue, no reliable cost: revenue $200 visible, profit/margin Cost Pending; after cost is entered, profit and margin show.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a part sale.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** e.g. cost $120 → profit $80, margin 40%.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---

## Story 10: Enter vendor and carrier freight on Receive

**Story context (verbatim, from the PRD):**

> As an employee recording a vendor invoice, I want to record freight where I enter the vendor invoice so I can keep the supplier document intact and track freight spend in one account.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts (+ Add Freight, Split evenly, + Record Carrier Invoice) and Parts › Vendors; boards 4.1, 4.4 Freight account row on the QuickBooks page, 5.1, 5.2, 5.3 Vendor Invoices › Record Carrier Invoice, 5.6 and 5.7 the Carrier search, 18.1–18.9 Vendors.
> Jira: [SV-13723](https://shopview.atlassian.net/browse/SV-13723)
> Form factor: Desktop-first receiving.
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
> Prerequisites
> - Staff have the existing receiving and applicable financial permissions. Account mappings and tax treatment follow the client’s accountant-confirmed policy.

**Unnumbered error-handling line(s) in this story (verbatim, no requirement id):**

> - A failed carrier invoice save follows S10-R3. A failed receipt save follows S6-R11. A missing Freight account follows S18-R5 and S18-R12.

### S10-R1

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R1: Enter the vendor freight amount in the existing Receive flow. The vendor invoice shows its parts and freight as the vendor charged them. On a new receipt, + Add Freight (S6-R7) sits under the parts list. Staff can save a receipt with no freight without opening it. + Add Freight opens a box with Vendor Freight Amount, Split evenly or Don’t split, and Charge freight to customers (S11-R1). Its buttons are Cancel and Add Freight; Add Freight is disabled until the amount is more than $0.00. After Add Freight, the receipt summary shows a Freight row. + Add Freight reopens the box with the amount entered, and Cancel or X removes it. A receipt that already has freight opens with it shown.

**Testable behaviours:**

1. On a new receipt, + Add Freight sits under the parts list; save without opening it: allowed.
2. Click + Add Freight: box with Vendor Freight Amount, Split evenly / Don't split, Charge freight to customers; buttons Cancel and Add Freight; Add Freight disabled at $0.00, enabled at $0.01.
3. Add Freight: the summary shows a Freight row. Click + Add Freight again: the box reopens with the amount; Cancel or X removes it.
4. Reopen a receipt that already has freight: it shows.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** + Add Freight · Vendor Freight Amount · Split evenly · Don’t split · Charge freight to customers · Cancel · Add Freight · Freight

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- S10-R1: Enter the vendor freight amount in the existing Receive flow.

**Numbers:** Boundary: $0.00 disabled, $0.01 enabled.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "Cancel or X removes it" on a reopened box: does Cancel delete the freight already added, or only discard the edit?

**Cross-refs:** Requirements: S6-R7, S11-R1

---
### S10-R17

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R17: Entering freight, choosing the split, ticking Charge freight to customers and Record carrier invoice need See Financial Data and Vendor and order management › Create & Edit at the location. Others don’t see **+ Add Freight** or **+ Record Carrier Invoice**.

**Testable behaviours:**

1. As a user without See Financial Data or without Create & Edit at the location: + Add Freight and + Record Carrier Invoice are not shown.

**Screen / labels — quoted in PRD:** “+ Add Freight” · “+ Record Carrier Invoice”

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R2

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R2: Staff choose once per receipt: Split evenly, ticked by default, or Don’t split. Show the choice beside the freight amount. Split evenly follows S10-R6. Either choice posts the full freight charge to the Freight account (S10-R16).

**Testable behaviours:**

1. Split evenly is ticked by default; choose Don't split; either way the full freight posts to the Freight account.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S10-R6, S10-R16

---
### S10-R3

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R3: When a carrier sends its own freight vendor invoice, record a separate payable under that carrier. Staff receive it like any vendor invoice. The Record Carrier Invoice box has Carrier (S10-R26), Invoice number, Invoice date and Subtotal. ShopView adds the carrier’s default tax; there is no tax field. Save Carrier Invoice is disabled until the invoice number and a subtotal above $0.00 are entered. From Receive Parts, staff with the S10-R17 permissions can select **+ Record Carrier Invoice**, beside + Add Freight under the parts list. Save Carrier Invoice and Cancel both return staff to the same open parts receipt with all entries intact. If the save fails, show “The carrier invoice could not be saved. Your entries are kept.” with a Try Again button and keep the carrier entries. Cancel closes the carrier form without creating a carrier payable. The client’s accountant configures the freight account mappings and applicable tax rules for carrier invoices.

**Testable behaviours:**

1. From Receive Parts click + Record Carrier Invoice: box with Carrier, Invoice number, Invoice date, Subtotal; no tax field; Save Carrier Invoice disabled until number and subtotal > $0.00.
2. Save Carrier Invoice: back on the same receipt with entries intact; carrier invoice created with the carrier's default tax.
3. Cancel: back, no carrier payable created.
4. Make the save fail: "The carrier invoice could not be saved. Your entries are kept." with Try Again.

**Screen / labels — quoted in PRD:** “The carrier invoice could not be saved. Your entries are kept.” · “+ Record Carrier Invoice”

**Screen / labels — also named:** + Record Carrier Invoice · Carrier · Invoice number · Invoice date · Subtotal · Save Carrier Invoice · Cancel · Try Again · "The carrier invoice could not be saved. Your entries are kept."

**Data needed:** Carrier vendor with a default tax rate. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Subtotal $30.00 with 5% carrier tax → $31.50.

**Timing / failure:** Carrier invoice saves on its own button, before the parts receipt is saved (S13-R57: it stays if the parts invoice is deleted).

**Unclear / conflicting:**
- Does the carrier invoice stay if the parts receipt is then cancelled?

**Cross-refs:** Requirements: S10-R26, S10-R17

---
### S10-R25

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R25: Carriers are vendors. Staff add a carrier with New Vendor on today’s Vendors page, which is unchanged.

**Testable behaviours:**

1. Add a carrier with New Vendor on the Vendors page; the page is unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a carrier set up as a vendor.

**"As today" / must-not-change:**
- Staff add a carrier with New Vendor on today’s Vendors page, which is unchanged.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R26

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R26: The Carrier field in Record Carrier Invoice searches the whole vendor list. It starts empty, and staff must choose a vendor from the list.

**Testable behaviours:**

1. Carrier field starts empty and searches the whole vendor list; a typed name not chosen from the list can't save.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R18

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R18: Staff can also record a carrier invoice from Vendor Invoices › Record Carrier Invoice, with the same fields and save-failure message. Save Carrier Invoice and Cancel both return staff to the Vendor Invoices list with its search and filters kept. Record Carrier Invoice needs the same permissions as on Receive (S10-R17); others don’t see it.

**Testable behaviours:**

1. Vendor Invoices › Record Carrier Invoice: same fields and failure message; Save and Cancel return to the list with its search and filters kept; hidden for users without the permissions.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Record Carrier Invoice

**Data needed:**  *Auto-derived from wording:* a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S10-R17

---
### S10-R4

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R4: A carrier invoice isn’t linked to work orders, part sales or POs. It posts to the mapped freight account. Preserve the carrier’s invoice information and freight cost.

**Testable behaviours:**

1. A carrier invoice links to no work order, part sale or PO, and posts to the freight account.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a part sale; a work order with waiting vendor parts; freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R6

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R6: Split evenly gives each covered part line an equal share of the supplier freight charge, whatever its value or quantity. Show each line’s share in a Freight column in the receiving table (S6-R26). If the split leaves a cent over or short, the first line in the receiving table’s order (the order parts were added) takes it. The split is set when the receipt is first saved. Lines added later by Continue Receiving carry no freight share. An edit doesn’t re-split. Keep each share traceable to its line and the original charge. Put a new Freight account setting in Accounting settings for Accounting Hub clients. For QuickBooks clients, add a Freight account row beside Cost of Parts in the Accounts section of Administration › Integrations › QuickBooks, under its ShopView Accounts and QuickBooks Accounts headings. That section is always shown, not behind Advanced mapping, as today. Every freight line on any vendor invoice, including a carrier invoice, exports to that account.

**Testable behaviours:**

1. Split $10 freight over 5 lines: each shows $2.00 in the Freight column.
2. Split $10.00 over 3 lines: shares add to $10.00; the first line (order parts were added) takes the odd cent.
3. Later lines added by Continue Receiving get no share; editing doesn't re-split.
4. Settings: Accounting Hub client has a Freight account setting; QuickBooks client has a Freight account row beside Cost of Parts in Administration › Integrations › QuickBooks › Accounts, always shown.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Freight · Cost of Parts · ShopView Accounts · QuickBooks Accounts · Administration › Integrations › QuickBooks

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a QuickBooks-connected client; an Accounting Hub client; freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- That section is always shown, not behind Advanced mapping, as today.

**Numbers:** $10 ÷ 5 = $2.00. $10.00 ÷ 3 = $3.333…: $3.34 + $3.33 + $3.33 = $10.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The base share rounding is not stated: $20.00 ÷ 3 rounds to $6.67 × 3 = $20.01 (first line $6.66) or truncates to $6.66 × 3 = $19.98 (first line $6.68)? "Takes it" for a cent over vs short needs a worked example.
- Is "the receiving table's order" the order parts were added on the PO or the order shown on screen (ticked lines first from Tasks, S6-R1)?

**Cross-refs:** Requirements: S6-R26

---
### S10-R19

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R19: The Freight column shows a line’s freight share. The share isn’t added to the line’s unit cost or Total. For example, a $20.00 part with a $2.00 share keeps a $20.00 unit cost and a $20.00 Total.

**Testable behaviours:**

1. A $20.00 part with a $2.00 share keeps $20.00 unit cost and $20.00 Total.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R7

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R7: Account for the full applicable supplier freight cost at the supported currency precision. With Split evenly, the shares add up to the supplier freight cost. Preserve the original vendor invoice amounts and applicable taxes.

**Testable behaviours:**

1. Split shares add up exactly to the freight; vendor invoice amounts and taxes unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-R10

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R10: With Split evenly, each line’s share is for display and tracing only. It doesn’t add to the line’s cost, inventory value, job cost or Avg Cost (S9-R32).

**Testable behaviours:**

1. After split, line cost, inventory value, job cost and Avg Cost don't include the share.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S9-R32

---
### S10-R16

*Story 10 — Enter vendor and carrier freight on Receive · section: Requirements*

**Verbatim:**

> S10-R16: Whether staff choose Split evenly or Don’t split, the whole vendor freight charge posts to the Freight account (S10-R6), so the client can track freight spend. Charging freight to customers, or not, leaves that posting unchanged (S11-R3).

**Testable behaviours:**

1. Split or not, charged to customers or not: the full freight posts to the Freight account.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- Charging freight to customers, or not, leaves that posting unchanged (S11-R3).

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Posting is seen in QuickBooks / Accounting Hub, not in ShopView.

**Cross-refs:** Requirements: S10-R6, S11-R3

---
### S10-N1

*Story 10 — Enter vendor and carrier freight on Receive · section: Negative cases*

**Verbatim:**

> S10-N1: Splitting freight doesn’t change the supplier’s invoice line amounts.

**Testable behaviours:**

1. Split freight: supplier line amounts unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-N2

*Story 10 — Enter vendor and carrier freight on Receive · section: Negative cases*

**Verbatim:**

> S10-N2: A separate carrier charge does not change the parts vendor’s payable.

**Testable behaviours:**

1. Record a carrier invoice: the parts vendor's payable is unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-N3

*Story 10 — Enter vendor and carrier freight on Receive · section: Negative cases*

**Verbatim:**

> S10-N3: Supplier freight accounting does not grant access to customer pricing or change an issued customer invoice.

**Testable behaviours:**

1. Freight entry doesn't change an issued customer invoice or expose customer pricing.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-E1

*Story 10 — Enter vendor and carrier freight on Receive · section: Edge cases*

**Verbatim:**

> S10-E1: Five inventory part lines cost $20 each and the supplier charges $10 freight. The vendor invoice shows $100 parts and $10 freight. Split evenly, each line shows a $2 share, and each part keeps its $20 cost and Avg Cost. For a mixed delivery with three job lines, two stock lines and $30 of shared freight, each line shows $6. The full $30 posts to the Freight account; job cost and inventory value don’t change. The vendor invoice still shows the original $30 freight charge.

**Testable behaviours:**

1. Five $20 inventory lines, $10 freight: vendor invoice shows $100 parts + $10 freight; each line $2 share; cost and Avg Cost stay $20.
2. Three job lines + two stock lines with $30 freight: each $6; full $30 to Freight account; job cost and inventory value unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an inventory part / inventory PO; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 5 × $20 = $100; $10 ÷ 5 = $2; $30 ÷ 5 = $6.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S10-E2

*Story 10 — Enter vendor and carrier freight on Receive · section: Edge cases*

**Verbatim:**

> S10-E2: Napa bills the parts on Monday and Purolator bills $30 for freight on Wednesday. Staff record one Purolator payable like any vendor invoice. Napa’s payable stays intact.

**Testable behaviours:**

1. Napa bills Monday; Purolator bills $30 freight Wednesday: record one Purolator payable; Napa's payable intact.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---

## Story 11: Show work-order freight and vendor extras

**Story context (verbatim, from the PRD):**

> As a service advisor, I want to see and manage a separate freight line on the affected work order so I can record freight accurately.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Work Orders (Freight line); boards 4.2, 4.3.
> Jira: [SV-13724](https://shopview.atlassian.net/browse/SV-13724)
> Form factor: Desktop-first receiving; permitted customer charge actions keep existing work-order behavior.
> Phone: same as desktop.
> Prerequisites
> - The vendor invoice identifies its supplier charges and related jobs/part sales. Existing customer-document and pricing permissions/locks apply.

**Unnumbered error-handling line(s) in this story (verbatim, no requirement id):**

> - A covered job that can’t be edited follows S11-R20. A failed receipt save follows S6-R11.

### S11-R1

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R1: In Receive, when staff with the S10-R17 permissions split a positive Vendor Freight Amount evenly (S10-R2), show a **Charge freight to customers** checkbox beside it, off by default. Internal and No Charge work orders get no customer freight (S9-R21). Preserve existing pricing permissions and issued customer documents.

**Testable behaviours:**

1. As a user with S10-R17 permissions, enter a positive freight with Split evenly: Charge freight to customers shows beside it, unticked by default.
2. Choose Don't split: the checkbox does not show.

**Screen / labels — quoted in PRD:** “Charge freight to customers”

**Screen / labels — also named:** —

**Data needed:** Work-order receipt with freight. *Auto-derived from wording:* a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- Preserve existing pricing permissions and issued customer documents.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- With Don't split there is no way to charge freight to customers — confirm intended.

**Cross-refs:** Requirements: S10-R17, S10-R2, S9-R21

---
### S11-R20

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R20: When the box is ticked, saving the receipt adds a Freight line to each covered, editable work order or part sale. The line equals the sum of that job’s line shares (S10-R6). A job has one Freight line. A later receipt adds its share to it, and the Audit Log shows the old and new amounts. If a covered job can’t be edited, save the receipt and show “Freight not added to \[job\]: it’s invoiced.” Staff change or remove it with the Freight row’s ⋮ (S11-R25). On a job not yet invoiced, a vendor credit for freight takes the credited amount off it, and the line is removed when nothing is left.

**Testable behaviours:**

1. Tick Charge freight to customers and save: each covered editable work order / part sale gets one Freight line equal to the sum of its lines' shares.
2. A later receipt adds its share to the same Freight line; Audit Log shows old and new amounts.
3. A covered invoiced job: receipt saves and "Freight not added to [job]: it’s invoiced." shows.
4. Vendor credit for freight on a job not yet invoiced: Freight line drops by the credit; removed at $0.

**Screen / labels — quoted in PRD:** “Freight not added to \[job\]: it’s invoiced.”

**Screen / labels — also named:** Freight · "Freight not added to [job]: it’s invoiced." · Audit Log

**Data needed:**  *Auto-derived from wording:* a part sale; a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Freight line $22.50, freight credit $7.50 → $15.00; credit of $22.50 → line removed.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- A job can be uneditable for reasons other than being invoiced (e.g. Complete, closed): what message then?

**Cross-refs:** Requirements: S10-R6, S11-R25

---
### S11-R21

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R21: The Freight line is its own line type on the work order, separate from fees and adjustments. It has a Taxable setting, ticked by default, and is taxed at the work order’s rate when ticked. Staff change it with Edit Freight (S11-R25). An unticked Freight line shows Not taxable on the work order. On the work order’s Lines tab it shows as a row labelled Freight after the job lines, with “Vendor freight charged to the customer” under it. On the Parts tab, a Freight group has one Freight row with the status Charged. It is included in the Work Orders list Total Price, the Finance tab totals, the invoice and its PDF. Reports count it where they count fees today. Every other place that shows or sends a job’s fees today treats it as a fee: the estimate and its PDF, the customer portal, the Open API invoice, the Customer Invoice Export, IBS batch invoices and invoice reversal. For an Accounting Hub client, it posts to a new Freight income mapping, set beside the freight cost account (S10-R6) in Accounting settings. Until a client sets it, the Freight line posts to the client’s existing fee income mapping. QuickBooks follows S11-R22. On the customer approval page, the Freight line is left out of the Price Summary, as fee lines are today.

**Testable behaviours:**

1. The Freight line is its own line type, Taxable ticked by default and taxed at the work order's rate; untick via Edit Freight: shows Not taxable.
2. Lines tab: a Freight row after job lines with "Vendor freight charged to the customer"; Parts tab: Freight group, one Freight row, status Charged.
3. Included in Work Orders list Total Price, Finance tab totals, invoice and PDF; treated as a fee on estimate/PDF, customer portal, Open API invoice, Customer Invoice Export, IBS batch invoices, invoice reversal.
4. Customer approval page: left out of the Price Summary.
5. Accounting Hub: posts to Freight income mapping; until set, the fee income mapping.

**Screen / labels — quoted in PRD:** “Vendor freight charged to the customer”

**Screen / labels — also named:** Freight · Taxable · Not taxable · Edit Freight · "Vendor freight charged to the customer" · Charged · Total Price · Price Summary

**Data needed:**  *Auto-derived from wording:* a QuickBooks-connected client; an Accounting Hub client; a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- Until a client sets it, the Freight line posts to the client’s existing fee income mapping.

**Numbers:** Freight $15.00 taxable at 8% → $1.20 tax.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Several surfaces (Open API, IBS batch, Customer Invoice Export) are not reachable by a manual tester in the UI.

**Cross-refs:** Requirements: S11-R25, S10-R6, S11-R22

---
### S11-R25

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R25: On the work order and the part sale, the Freight row’s ⋮ offers Edit Freight and Delete line to staff with the right to edit that work order or part sale, as for its other lines today. Others, and everyone on an invoiced job, see the row without the ⋮. Edit Freight has the amount and a Taxable box, with Cancel and Save. Delete line asks “Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight.” It removes only the Freight line.

**Testable behaviours:**

1. As a user who can edit the work order, the Freight row's ⋮ offers Edit Freight and Delete line; others and everyone on an invoiced job see no ⋮.
2. Edit Freight: amount and Taxable box, Cancel and Save.
3. Delete line asks "Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight." and removes only the Freight line.

**Screen / labels — quoted in PRD:** “Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight.”

**Screen / labels — also named:** ⋮ · Edit Freight · Delete line · Taxable · Cancel · Save · "Are you sure you want to delete this line? This cannot be undone. The vendor invoice keeps its freight."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-R22

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R22: For a QuickBooks client, the customer Freight line exports on the customer invoice as the Freight Item, as fee lines use the Fee Item today. The item carries its own income account. Freight Item is a row in the Fees & Discounts Items panel on Administration › Integrations › QuickBooks, after Discount Item. Until a client sets it, the Freight line exports as the client’s existing Fee Item. For a QuickBooks client with neither a Freight item nor a Fee Item mapped, Charge freight to customers is disabled on Receive (§8).

**Testable behaviours:**

1. QuickBooks client: the Freight line exports as the Freight Item (row after Discount Item in Fees & Discounts Items on Administration › Integrations › QuickBooks); unset → exports as Fee Item.
2. With neither Freight item nor Fee Item mapped, Charge freight to customers is disabled on Receive.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Freight Item · Fee Item · Discount Item · Fees & Discounts Items

**Data needed:**  *Auto-derived from wording:* a QuickBooks-connected client; freight on the receipt.

**"As today" / must-not-change:**
- Until a client sets it, the Freight line exports as the client’s existing Fee Item.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The disabled tooltip text is in §8 (PRD part 3).

**Cross-refs:** Also: §8 (PRD messages section, in PRD part 3)

---
### S11-R23

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R23: Percentage fees and shop supplies are worked out without the Freight line, including a fee set as a percentage of the grand total. A card processing fee includes it. For example, a 5% shop supplies fee on a work order with $200 of lines and a $15 Freight line is $10.00.

**Testable behaviours:**

1. 5% shop supplies on $200 of lines + $15 Freight line: $10.00. A card processing fee includes the Freight line.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 5% × $200 = $10.00 (Freight excluded); card fee e.g. 3% × ($200 + $15) = $6.45.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-R24

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R24: On a part sale, the Freight line shows as a row labelled Freight after the part lines. It is included in the part sale total, its invoice and the invoice PDF.

**Testable behaviours:**

1. On a part sale, the Freight row shows after part lines and is in the total, invoice and PDF.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a part sale; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Is the part-sale Freight line taxable like a work order's (S11-R21 speaks of the work order's rate)?

**Cross-refs:** —

---
### S11-R3

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R3: Keep the full freight charge on the vendor invoice and preserve its accounting treatment whether staff add, lower or leave off the work-order freight charge.

**Testable behaviours:**

1. Add, lower or remove the job Freight line: the vendor invoice keeps the full freight.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-R7

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R7: Named supplier charges such as handling or environmental fees remain separately identifiable on the vendor invoice.

**Testable behaviours:**

1. A handling or environmental charge stays a separate line on the vendor invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-R8

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R8: Any customer pass-through of named charges other than freight follows the existing permitted pricing and customer-document rules.

**Testable behaviours:**

1. Passing named charges (other than freight) to customers follows existing rules.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- S11-R8: Any customer pass-through of named charges other than freight follows the existing permitted pricing and customer-document rules.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-R11

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R11: Post the work-order Freight line’s revenue under S11-R21, independently of the supplier’s cost treatment.

**Testable behaviours:**

1. Freight line revenue posts under S11-R21 independently of supplier freight.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S11-R21

---
### S11-R12

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R12: A deliberately added customer Freight line or named-charge line follows the existing customer invoice-line and payment-total behavior. A named-charge line keeps its existing category and tax; the Freight line’s tax follows S11-R21. Representations of the same saved customer invoice show that chosen charge once and consistently on the invoice, its PDF/emailed copy, the customer portal and payment total. Supplier freight entry/allocation alone does not add a customer charge; the supplier amount is not charged again. Preserve existing approved-price, issued-document and payment locks; later supplier cost/allocation does not silently rewrite issued customer documents. This does not add automatic email/notifications or new portal controls.

**Testable behaviours:**

1. A Freight line shows once and consistently on the invoice, PDF/email copy, portal and payment total; supplier freight alone adds no customer charge.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- S11-R12: A deliberately added customer Freight line or named-charge line follows the existing customer invoice-line and payment-total behavior.
- A named-charge line keeps its existing category and tax; the Freight line’s tax follows S11-R21.
- Preserve existing approved-price, issued-document and payment locks; later supplier cost/allocation does not silently rewrite issued customer documents.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S11-R21

---
### S11-R16

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R16: A customer recovery choice does not set the accounting allocation. Keep the full supplier or carrier charge traceable and record it once. Vendor freight posts to the Freight account (S10-R16).

**Testable behaviours:**

1. Freight charged to customers or not: full supplier freight posts once to the Freight account.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them; freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S10-R16

---
### S11-R17

*Story 11 — Show work-order freight and vendor extras · section: Requirements*

**Verbatim:**

> S11-R17: If a later supplier credit reduces the applicable freight cost below the freight on an issued customer invoice, show a Needs Freight Review flag on the supplier credit on Returns › Credits and on the original vendor invoice’s page. Link to the affected work order or customer invoice for users who can access it. Show authorized reviewers the related supplier charge and credit, the customer charge and the difference. Preserve the issued customer invoice and its payments. An authorized reviewer decides whether to issue a separate customer credit through the permitted correction workflow. Do not issue one automatically. When a deleted vendor invoice (S13-R57) leaves an invoiced job’s Freight line above the vendor freight left on it, the flag shows in the deletion message and the job’s Audit Log, with the same amounts. Mark Reviewed clears the flag, for staff with the right to edit the work order or part sale; the job’s Audit Log records who and when. Deciding whether to issue a separate customer credit requires both See Financial Data and Invoicing & payments › Create & Edit at that customer invoice’s location.

**Testable behaviours:**

1. Issued invoice with $30 Freight; supplier credits $10: Needs Freight Review shows on the credit (Returns › Credits) and the vendor invoice page, linking the job.
2. Mark Reviewed (job-edit right) clears it; Audit Log records who and when.
3. Delete a vendor invoice leaving an invoiced job's Freight above remaining vendor freight: the flag shows in the deletion message and Audit Log.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Needs Freight Review · Mark Reviewed · Returns › Credits

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; a part sale; a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $30 − $10 = $20 remaining cost; difference $10.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The flag's text in the deletion message is not given.

**Cross-refs:** Requirements: S13-R57

---
### S11-N1

*Story 11 — Show work-order freight and vendor extras · section: Negative cases*

**Verbatim:**

> S11-N1: Editing the freight sell price does not change the supplier’s billed amount or the freight cost posted to the books.

**Testable behaviours:**

1. Edit the Freight line amount: supplier billed amount and posted freight cost unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-N2

*Story 11 — Show work-order freight and vendor extras · section: Negative cases*

**Verbatim:**

> S11-N2: Copies and views of the same saved customer invoice show the same charge once under the existing price, tax and rounding rules.

**Testable behaviours:**

1. Copies of the same invoice show the Freight charge once with the same tax and rounding.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- S11-N2: Copies and views of the same saved customer invoice show the same charge once under the existing price, tax and rounding rules.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-E1

*Story 11 — Show work-order freight and vendor extras · section: Edge cases*

**Verbatim:**

> S11-E1: The vendor invoices $15 freight for one editable work order, split evenly across its two part lines. With Charge freight to customers ticked, the job gets a $15 Freight line on save, and staff can lower it to $10 on the work order. Unticked, the job gets no freight charge. The vendor invoice and freight posting keep the full $15 either way.

**Testable behaviours:**

1. $15 freight split over two lines of one job; ticked: $15 Freight line; lower to $10. Unticked: no Freight line. Vendor invoice keeps $15.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $15 ÷ 2 = $7.50 each; job total $15.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-E2

*Story 11 — Show work-order freight and vendor extras · section: Edge cases*

**Verbatim:**

> S11-E2: The client charged $30 freight on an issued customer invoice. The supplier later credits $10 against the same freight, leaving $20 of applicable cost. Flag the $10 difference for an authorized reviewer. Keep the customer invoice and any payment intact. The reviewer can decide whether to issue a separate customer credit.

**Testable behaviours:**

1. $30 Freight invoiced; supplier credits $10: flag $10 difference; customer invoice and payment intact.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $30 − $10 = $20; difference $10.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-E3

*Story 11 — Show work-order freight and vendor extras · section: Edge cases*

**Verbatim:**

> S11-E3: Napa charges $30 freight for four part lines: three on work order S2-1057 and one on work order S2-1060. Split evenly, each line carries $7.50. With the box ticked, S2-1057 gets a $22.50 Freight line and S2-1060 gets $7.50. The vendor invoice keeps the full $30.

**Testable behaviours:**

1. $30 freight over four lines (three S2-1057, one S2-1060): $7.50 each; S2-1057 Freight $22.50, S2-1060 $7.50.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $30 ÷ 4 = $7.50; 3 × $7.50 = $22.50.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S11-E4

*Story 11 — Show work-order freight and vendor extras · section: Edge cases*

**Verbatim:**

> S11-E4: Napa bills $30 freight across two job lines and one stock line. Split evenly, the job’s two lines show $10 each and the stock line shows $10. With the box ticked, the job gets a $20 Freight line. The full $30 posts to the Freight account, and the vendor invoice keeps its original amount.

**Testable behaviours:**

1. $30 over two job lines + one stock line: $10 each; job Freight $20; $30 to Freight account.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $30 ÷ 3 = $10; 2 × $10 = $20.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---

## Story 12: Open Receive Parts from Waiting On Parts

**Story context (verbatim, from the PRD):**

> As a service advisor, I want to open a work order’s waiting parts from the Work Orders list so I can receive them when they arrive.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Work Orders list (Waiting On Parts); boards 10.1 and 10.3 Tech View.
> Jira: [SV-13725](https://shopview.atlassian.net/browse/SV-13725)
> Form factor: Desktop. The phone has no such column, as today.
> Prerequisites
> - The user can view the Work Orders list. The link grants no receiving or financial permission.

### S12-R9

*Story 12 — Open Receive Parts from Waiting On Parts · section: Requirements*

**Verbatim:**

> S12-R9: In the Work Orders list, today’s Waiting On Parts column keeps its name and shows a blue “N Parts Waiting” link (“1 Part Waiting” for one), or “—” when no parts are waiting or the work order has no PO, as today. The link shows only to staff who can receive the work order’s lines (S16-R20); others see the same text, not a link, as today. The column’s default stays as today in the Work Orders list and in Tech View. The phone has no such column, as today.

**Testable behaviours:**

1. Work Orders list Waiting On Parts column shows blue "3 Parts Waiting" / "1 Part Waiting", or "—" with none waiting or no PO.
2. As a user who can't receive the lines: same text, not a link.
3. Column default unchanged in Work Orders list and Tech View; no column on phone.

**Screen / labels — quoted in PRD:** “N Parts Waiting” · “1 Part Waiting” · “—”

**Screen / labels — also named:** Waiting On Parts · "N Parts Waiting" · "1 Part Waiting" · "—" · Tech View

**Data needed:** Work orders with 0, 1, 3 waiting parts and none with no PO; user without receiving permission. *Auto-derived from wording:* a work order with waiting vendor parts.

**"As today" / must-not-change:**
- S12-R9: In the Work Orders list, today’s Waiting On Parts column keeps its name and shows a blue “N Parts Waiting” link (“1 Part Waiting” for one), or “—” when no parts are waiting or the work order has no PO, as today.
- The link shows only to staff who can receive the work order’s lines (S16-R20); others see the same text, not a link, as today.
- The column’s default stays as today in the Work Orders list and in Tech View.
- The phone has no such column, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S16-R20

---
### S12-R10

*Story 12 — Open Receive Parts from Waiting On Parts · section: Requirements*

**Verbatim:**

> S12-R10: In the Work Orders list, “N Parts Waiting” opens Receive Parts (S6-R25) for the work order’s PO. Today it opens that PO’s Receive page. For staff who can’t open it, it is plain text.

**Testable behaviours:**

1. Click "N Parts Waiting": Receive Parts opens for that work order's PO (not the old Receive page); for users who can't open it, plain text.

**Screen / labels — quoted in PRD:** “N Parts Waiting”

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a work order with waiting vendor parts.

**"As today" / must-not-change:**
- Today it opens that PO’s Receive page.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- A work order can have several POs (S13-R8, reassigned lines): which PO does the link open?

**Cross-refs:** Requirements: S6-R25

---

## Story 13: Keep one vendor invoice across POs

**Story context (verbatim, from the PRD):**

> As a parts person, I want to receive one actual vendor invoice across its POs so I can keep ShopView’s record and books aligned with the supplier document.
> Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Receive Parts and Vendor Invoices; boards 3.2–3.5, 3.7, 3.8, 3.10, 16.11, 17.1 row ⋮, 17.2 and 17.3 Edit Vendor Invoice and Save Correction, 17.4 linked credits and additional vendor invoices, 17.14 search by work-order or part-sale number, 17.15 Delete Vendor Invoice, 3.12–3.14, 9.9, 17.19 and 17.20 Cost missing.
> Jira: [SV-13726](https://shopview.atlassian.net/browse/SV-13726)
> Form factor: Desktop-first invoice/receiving work.
> Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
> Prerequisites
> - Depends on a change to Accounting Hub Two-Way Vendor Payments and Payment Runs (S13-R35), built by Engineering as part of this feature (Story 18).
> - The receiving action is for one actual invoice from the same vendor, legal entity and currency. Staff receive only for their active location.

### S13-R1

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R1: Record one vendor invoice for one actual vendor invoice, even when it covers lines from several original POs. When one invoice covers more than one location, each location records its own share vendor invoice (S13-R37).

**Testable behaviours:**

1. Receive one Napa invoice covering lines from three POs: one vendor invoice.
2. An invoice covering two locations: each location records its own share.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R37

---
### S13-R2

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R2: Keep all original POs and their history. Make each PO and related part destination traceable from the vendor invoice in ShopView.

**Testable behaviours:**

1. From the vendor invoice, every PO and part destination is traceable; PO history kept.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R3

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R3: Use the full vendor invoice number as the ShopView vendor invoice number. S17-R1 defines its QuickBooks reference when the full number exceeds 21 characters. Two different vendors can use the same invoice number. Receive and editing a vendor invoice accept vendor invoice numbers up to 100 characters, as Accounting Hub stores; today’s 21-character limit in ShopView is removed. This includes the bulk receive page and the Open API. A longer number shows “Vendor invoice number can be at most 100 characters.” and keeps the entries.

**Testable behaviours:**

1. Enter a 100-character vendor invoice number on Receive, bulk receive and Edit Vendor Invoice: saves. 101: "Vendor invoice number can be at most 100 characters." and entries kept.
2. Two different vendors can use the same number.

**Screen / labels — quoted in PRD:** “Vendor invoice number can be at most 100 characters.”

**Screen / labels — also named:** "Vendor invoice number can be at most 100 characters."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a QuickBooks-connected client; an Accounting Hub client.

**"As today" / must-not-change:**
- Receive and editing a vendor invoice accept vendor invoice numbers up to 100 characters, as Accounting Hub stores; today’s 21-character limit in ShopView is removed.
- *Note:* Changed: today's 21-character limit removed. QuickBooks reference for > 21 characters in S17-R1 (PRD part 3).

**Numbers:** Limit 100 (was 21); 22–100 characters newly allowed.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S17-R1

---
### S13-R51

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R51: The older Accept Delivery screen is retired at release. Its address opens the same receive screen (S6-R25).

**Testable behaviours:**

1. Open the old Accept Delivery address: the new receive screen opens.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The Accept Delivery URL must be known to the tester.

**Cross-refs:** Requirements: S6-R25

---
### S13-R4

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R4: If the same vendor and vendor invoice number already exist at this location, including on another PO, Receive Parts, the bulk receive page and Quick Receive ask before saving (S13-R10). Add to Vendor Invoice saves the receipt on the saved vendor invoice, as Continue Receiving does (S13-N3, S13-R5). The saved vendor invoice keeps its invoice date. The tax, freight and vendor charges typed on the receipt are added to its own. Compare invoice numbers ignoring letter case and surrounding spaces. Continuing the same vendor invoice isn’t a duplicate. Each line they receive needs its destination’s receiving permission (S16-R20).

**Testable behaviours:**

1. Enter an existing vendor + invoice number at this location (also on another PO), in Receive Parts, bulk receive and Quick Receive: a confirmation asks first (S13-R10).
2. Add to Vendor Invoice: receipt saved on the saved vendor invoice; its invoice date kept; typed tax, freight and charges added to its own.
3. " napa-88123 " vs "NAPA-88123": treated as the same number.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Add to Vendor Invoice

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; freight on the receipt; Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** Saved invoice tax $10.00 + receipt tax $2.50 = $12.50; freight $5.00 + $3.00 = $8.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- The receipt's typed invoice date is silently dropped when added to a saved invoice, while S6-R25 blocks mismatched dates on the bulk page. Confirm.

**Cross-refs:** Requirements: S13-R10, S13-N3, S13-R5, S16-R20

---
### S13-R72

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R72: A receipt is added only to an original parts vendor invoice that is unpaid and in an open period, as Continue Receiving is (S13-N3). Otherwise the receipt is blocked and stays separate, and the saved vendor invoice keeps its number, PO links and receipt history. Changing a saved vendor invoice’s number or vendor to one that already exists is blocked too. A carrier invoice’s duplicate stays blocked (S10-R3). The Open API adds nothing to a saved vendor invoice; it rejects the duplicate.

**Testable behaviours:**

1. Receipt matching a paid or closed-period vendor invoice: blocked, stays separate; the saved one unchanged.
2. In Edit Vendor Invoice change number or vendor to one that exists: blocked.
3. Carrier invoice duplicate: blocked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a carrier set up as a vendor.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- S13-R61 says "the S13-R4 check runs against the new vendor" when editing; S13-R4 asks to add, while this says blocked. Which happens on edit?
- Open API rejection is not testable manually.

**Cross-refs:** Requirements: S13-N3, S10-R3

---
### S13-R5

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R5: Continuation retains already recorded receipts and charges; later sessions cannot receive the same units, duplicate tax/freight/fees or create another vendor invoice for the same actual invoice.

**Testable behaviours:**

1. Continue Receiving: earlier receipts and charges kept; the same units can't be received again; no duplicate tax/freight/fees or second vendor invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R6

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R6: Staff record one vendor tax amount for the whole invoice (on the bulk receive page, the sum under S6-R25). The accounting system applies the client’s tax treatment ([Canadian Purchase Tax](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=1015808001) PD-1). Keep refundable cores separately identifiable. Preserve the vendor document total and traceable charge/tax/credit amounts. Customer tax continues to follow existing category and confirmed client settings; collected customer tax is not additional freight recovery. On an editable vendor invoice, staff with financial access see Tax and + Vendor charge as soon as Receive Parts opens. + Vendor charge adds a row with a name and an amount. Each vendor charge has a trash icon that removes it. A discount is a vendor charge with a negative amount; the tooltip on + Vendor charge reads “To enter a discount, type a negative amount.” Staff can enter a vendor charge even when vendor tax is zero. Every vendor charge posts to the account in S18-R13.

**Testable behaviours:**

1. One vendor tax for the whole invoice; Tax and + Vendor charge show as soon as Receive Parts opens (financial access).
2. + Vendor charge adds name + amount row with trash icon; tooltip "To enter a discount, type a negative amount."; a −$5.00 charge reduces Total; charges allowed when tax is $0.

**Screen / labels — quoted in PRD:** “To enter a discount, type a negative amount.”

**Screen / labels — also named:** Tax · + Vendor charge · "To enter a discount, type a negative amount."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part with a core; freight on the receipt.

**"As today" / must-not-change:**
- Customer tax continues to follow existing category and confirmed client settings; collected customer tax is not additional freight recovery.

**Numbers:** Subtotal $100 + Tax $5 + charge −$5.00 = $100.00.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Canadian Purchase Tax (PD-1) is another document.

**Cross-refs:** Requirements: S6-R25, S18-R13 · Also: PD-1, Canadian Purchase Tax

---
### S13-R37

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R37: When one vendor invoice covers parts delivered to more than one location, each location records its own vendor invoice for the parts it received and its vendor invoice totals only the parts this location received. Each vendor invoice after the first needs the confirmation in S13-R42, which also records the total printed on the vendor invoice. A later vendor credit goes on the vendor invoice of the location that received the credited part. Freight and fees printed once for the whole invoice go on one share only. Tax goes with the parts: each share works out tax on its own parts, as a vendor invoice does today. For example, with 5% tax, Calgary’s $300 radiator carries $15 and Edmonton’s $160 pads carry $8. For example, Napa invoice 123 for $500 with no tax: Calgary records $340 (the $300 radiator plus $40 freight), and Edmonton records $160 for its pads. The share that carries the freight splits it over its own lines only. The other location’s parts carry no freight from that invoice.

**Testable behaviours:**

1. Napa invoice 123 covers Calgary and Edmonton parts: each location records its own vendor invoice; the second needs Confirm Location Share and the printed total.
2. Freight goes on one share and splits over that share's lines only; tax worked out per share.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** Two locations on shared books; user with rights at both. *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** 5% tax: $300 → $15; $160 → $8. No tax: Calgary $300 + $40 = $340; Edmonton $160; $340 + $160 = $500.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R42

---
### S13-R39

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R39: When a new location share would bring the shares for the same vendor and invoice number above the printed invoice total, hold only that new share’s invoice, for location shares above the printed total (S13-R23). The vendor invoice shows the total already recorded, for example “$340 of $500 already recorded”. Vendor invoices already recorded keep their status.

**Testable behaviours:**

1. A new share making the total exceed the printed total holds only that share; the page shows "$340 of $500 already recorded"; earlier invoices keep status.

**Screen / labels — quoted in PRD:** “$340 of $500 already recorded”

**Screen / labels — also named:** "$340 of $500 already recorded"

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $340 + $200 = $540 > $500 → hold.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R23

---
### S13-R45

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R45: Rerun the S13-R39 check whenever any share’s total or charges change, including a linked additional vendor invoice (S13-R16). If the shares then exceed the printed total, hold the changed share’s own document: the linked credit or additional vendor invoice (S13-R16) when the change came through one. The original vendor invoice keeps its status and period.

**Testable behaviours:**

1. Change a share's total so the shares exceed the printed total: the changed share's document holds (or the linked credit/additional invoice).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R39, S13-R16

---
### S13-R40

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R40: For S13-R39, the first vendor invoice and shares confirmed under S13-R42 count; supplier documents confirmed as separate don’t. Shares that add up to less don’t hold, because another location may not have recorded its share yet. The hold clears when the shares add up to no more than the printed total, including after an earlier share is corrected under S13-R61 or S13-R16. For example, if Edmonton also includes the $40 freight, $340 + $200 = $540 on a $500 invoice, so only Edmonton’s invoice holds.

**Testable behaviours:**

1. Shares adding to less than printed: no hold. Correct an earlier share so the sum ≤ printed: hold clears.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $340 + $200 = $540 > $500 holds Edmonton; correct Edmonton to $160 → $500 clears.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R39, S13-R42, S13-R61, S13-R16

---
### S13-R7

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R7: Each vendor invoice line shows its destination: a work order, a part sale or Inventory. The vendor invoice is owed, posted, paid and exported for its received total: its received lines with their tax, freight and vendor charges.

**Testable behaviours:**

1. Each line shows its destination; the invoice is owed/posted/paid/exported for the received total.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a part sale; a work order with waiting vendor parts; an inventory part / inventory PO; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R8

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R8: A PO shows the work orders its lines belong to. A vendor invoice line shows its own destination, which can differ after reassignment.

**Testable behaviours:**

1. PO shows the work orders of its lines; after reassignment the vendor invoice line shows its own destination.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R9

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R9: Receive, New PO and Quick Receive offer only open jobs as destinations, as today: a work order before Complete, and a part sale before it is invoiced. There is no future-visit placeholder.

**Testable behaviours:**

1. Destinations offered in Receive, New PO and Quick Receive: only work orders before Complete and part sales before invoicing.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a part sale; a work order with waiting vendor parts; Quick Receive access.

**"As today" / must-not-change:**
- S13-R9: Receive, New PO and Quick Receive offer only open jobs as destinations, as today: a work order before Complete, and a part sale before it is invoiced.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R12

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R12: Keep the physical receiving progress separate from the vendor invoice’s payment status. Paying or exporting the vendor invoice does not itself receive any outstanding part.

**Testable behaviours:**

1. Pay or export a vendor invoice with outstanding parts: nothing is received.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R14

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R14: One PO may have several actual deliveries and distinct vendor invoices over its life. Each genuine vendor invoice remains its own vendor invoice under the agreed vendor/location identity, and retains the original PO references. Keep invoices from different vendors on separate vendor invoices even when they share a work-order PO number. Several POs on one vendor invoice still produce one vendor invoice. Record a new purchase as a separate vendor order under S4-R5 when it belongs to an open work order.

**Testable behaviours:**

1. One PO, two deliveries, two invoices: two vendor invoices with the PO reference; two vendors on one work-order PO: separate vendor invoices.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S4-R5

---
### S13-R15

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R15: Global search finds each permitted vendor invoice once by vendor invoice number or any linked PO. Show its original PO numbers and permitted line destinations. The vendor invoice’s page shows every PO, work order and part sale on the vendor invoice. Its line quantity column is labelled Qty Received. On the Vendor Invoices list, the Order number cell shows the PO number when the vendor invoice has one PO. With more than one, it shows “Multiple orders”, and its tooltip lists every PO in the order S19-R2 uses for the lowest PO. It sorts by its first value. The list keeps today’s Work Order column. With more than one work order or part sale, it shows “Multiple work orders”, and its tooltip lists them all. The list search also matches work-order and part-sale numbers, including those on POs with other numbers; today it finds them only through a PO numbered as its work order. The Vendor Bill Export requires Reports access and keeps today’s rows, one per vendor invoice line with that line’s PO. It adds one row each for freight and each vendor charge, so the rows add up to the received total (S13-R7). Freight and vendor charge rows show $0.00 tax; the vendor invoice’s tax stays on the part rows. A vendor invoice with no part rows, such as a carrier invoice, puts its tax on its first row, and one with no rows, such as a tax-only correction, gets one Tax row; for example, a $30.00 carrier invoice with $1.50 tax exports one Freight row of $30.00 with $1.50 tax. A linked additional vendor invoice appears in the Vendor Bill Export and the Open API as a vendor invoice; a linked credit appears in the Vendor Credit Memo export (new); the Open API is unchanged. The Vendor Bill Export lists a vendor invoice’s lines together, ordered by its lowest PO (S19-R2), each line showing its own PO. A deleted vendor invoice drops out of the export; its deletion stays in PO history and the Audit Log.

**Testable behaviours:**

1. Global search by invoice number or linked PO finds the vendor invoice once.
2. Vendor invoice page lists every PO, work order, part sale; line column "Qty Received".
3. Vendor Invoices list: Order number shows the PO, or "Multiple orders" with tooltip; Work Order shows "Multiple work orders" with tooltip; search matches work-order / part-sale numbers.
4. Vendor Bill Export (Reports access): one row per line plus freight and each charge rows ($0.00 tax); carrier invoice $30.00 with $1.50 tax → one Freight row.

**Screen / labels — quoted in PRD:** “Multiple orders” · “Multiple work orders”

**Screen / labels — also named:** Qty Received · Order number · "Multiple orders" · Work Order · "Multiple work orders" · Vendor Bill Export · Vendor Credit Memo export

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; freight on the receipt; a carrier set up as a vendor.

**"As today" / must-not-change:**
- The list keeps today’s Work Order column.
- The Vendor Bill Export requires Reports access and keeps today’s rows, one per vendor invoice line with that line’s PO.
- A linked additional vendor invoice appears in the Vendor Bill Export and the Open API as a vendor invoice; a linked credit appears in the Vendor Credit Memo export (new); the Open API is unchanged.

**Numbers:** Export rows add to received total; e.g. parts $100 + tax $5 on part rows + freight row $10 + charge row $3 = $118.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Lowest-PO order is S19-R2 (PRD part 3).

**Cross-refs:** Requirements: S19-R2, S13-R7

---
### S13-R16

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R16: For a permitted financial correction of a paid or partially paid vendor invoice, or one in a closed period (S9-R18), retain the original vendor invoice and record a linked vendor credit when the amount falls, or a linked additional vendor invoice when it rises, with a traceable relationship to the original charges. Cores, freight and fees do not create an automatic exception to the financial locks or the closed-period rule in S9-R13. A price-only correction does not change physical quantities; a physical return affects stock only once under S7-R12/S7-R13. An additional correction vendor invoice does not itself create another receipt or a new physical purchase. Preserve the issued customer invoice and payment. Staff start a correction with Edit Vendor Invoice, the blue button at the top right of the vendor invoice page (not Accounting Hub’s Edit Bill page). Edit Vendor Invoice in the row ⋮ on Vendor Invoices opens that page in edit mode. Editing turns the page itself into the form. The page keeps its Vendor Invoice and PO panels, its Delivery items table and its totals. Every field of today’s Edit Vendor Invoice panel becomes a field in place on the page: the header (vendor, invoice number and invoice date), each line’s part number, description, quantity and cost, and the totals and tax. A line’s core can’t be changed after receipt, as today (SV-13423 is outside this release). The correction rules in this requirement apply unchanged. Subtotal and Total update as values change. No edit dialog opens, and a line has no Edit Item. On an unpaid vendor invoice in an open period, staff with Vendor and order management › Create & Edit edit the invoice number and invoice date, and the vendor and the tax too if they also have See Financial Data; a line’s quantity can be 0 (S13-R61). While staff edit, Save Vendor Invoice and Cancel replace Edit Vendor Invoice at the top right. Save Vendor Invoice becomes Save Correction once the Credit memo number or Additional Invoice Number field appears. Its number is suggested as the vendor invoice’s number with -C1 for a credit or -A1 for an additional vendor invoice, for example 88421-C1; staff can change it to the vendor’s own number. A later correction of the same kind suggests -C2 or -A2. The field is labelled Additional Invoice Number for an additional vendor invoice and Credit memo number for a credit, and the S13-R3 limits, the S13-R4 duplicate check for that vendor at the location and, in QuickBooks, the S17-R1 21-character rule apply. A correction that leaves the vendor invoice total unchanged updates the vendor invoice’s lines in place, with old and new values in its history and an update sent to QuickBooks or Accounting Hub, as an unpaid edit does today; no linked document is created. A Qty Received correction moves stock and job cost by the corrected quantity once, as on an unpaid vendor invoice (S9-R18); it isn’t a return. Changes that don’t touch money (invoice number, invoice date, description) save in place as today, with the due date following the invoice date as today, need only Vendor and order management › Create & Edit, and update QuickBooks or Accounting Hub; staff without See Financial Data get Edit Vendor Invoice with only these fields. A part-number change on an inventory line moves stock and Avg Cost, so it is a correction. A tax change always changes the total, so it is a correction. A quantity or cost change on a taxed line updates the Tax field at the vendor’s tax rate (S6-R28). The Tax field never goes below $0.00. A linked credit or additional vendor invoice still carries the full tax difference. Changing the vendor of a paid vendor invoice, or one in a closed period, isn’t allowed: staff set every line’s Qty Received to 0 in Edit Vendor Invoice, which saves a linked credit for the full vendor invoice total, including its tax, freight and vendor charges. Its stock and job cost come off and its parts go back to the Receive tab, to be received under the right vendor (S13-R60). On an invoiced or paid work order or part sale, the part’s cost and price don’t change (S13-R59). In Edit Vendor Invoice, a line’s quantity can be 0. On an unpaid vendor invoice, the vendor invoice and its credit are settled with a $0.00 vendor payment, as today, which closes both in QuickBooks too; on a paid vendor invoice, the credit stays open on Returns › Credits. On a paid vendor invoice, a correction that leaves the total unchanged still saves in place, since the amount owed doesn’t change; in a closed period it is held under S9-R13. A confirmed same-total correction in a closed period reaches Accounting Hub as an adjustment dated in the first open period; the closed period’s entries stay as they are. On a paid vendor invoice, or in a closed period, Edit Vendor Invoice’s header fields stay disabled with today’s reasons as tooltips: “A delivery has already been paid. Delete payment before editing.” and “This transaction is in a closed accounting period.” On a paid vendor invoice, Edit Vendor Invoice is disabled for staff without See Financial Data, with today’s paid reason as its tooltip. Money changes follow S9-R13. A linked additional vendor invoice is its own row on Vendor Invoices under its number, with its own status and hold badge. A linked credit is a vendor credit: it is listed on Returns › Credits under its number in Credit memo number and stays open until staff apply it to a vendor payment, as today. Both are listed on the original vendor invoice’s page, and the original keeps its status. Saving a linked document shows “Correction \[number\] saved.”; a save that creates none shows “Vendor Invoice \[invoice number\] saved.”

**Testable behaviours:**

1. On a paid (or closed-period) vendor invoice lower a cost: a linked credit is saved (suggested number e.g. 88421-C1); raise: linked additional invoice (-A1); later ones -C2 / -A2.
2. Edit Vendor Invoice (blue, top right; also row ⋮) turns the page into a form in place; Save Vendor Invoice and Cancel; becomes Save Correction when a Credit memo number / Additional Invoice Number field appears.
3. Same-total correction saves in place with history; Qty Received correction moves stock once.
4. Non-money changes need only Create & Edit; Tax never below $0.00; changing vendor on a paid invoice not allowed — set all quantities to 0 → full credit, parts back to Receive.
5. Paid / closed-period header fields disabled with tooltips "A delivery has already been paid. Delete payment before editing." / "This transaction is in a closed accounting period."
6. Messages "Correction [number] saved." / "Vendor Invoice [invoice number] saved."

**Screen / labels — quoted in PRD:** “A delivery has already been paid. Delete payment before editing.” · “This transaction is in a closed accounting period.” · “Correction \[number\] saved.” · “Vendor Invoice \[invoice number\] saved.”

**Screen / labels — also named:** Edit Vendor Invoice · Save Vendor Invoice · Cancel · Save Correction · Credit memo number · Additional Invoice Number · "Correction [number] saved." · "Vendor Invoice [invoice number] saved." · tooltips above

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client; two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; a part sale; a work order with waiting vendor parts; an inventory part / inventory PO; a part with a core; freight on the receipt.

**"As today" / must-not-change:**
- Every field of today’s Edit Vendor Invoice panel becomes a field in place on the page: the header (vendor, invoice number and invoice date), each line’s part number, description, quantity and cost, and the totals and tax.
- A line’s core can’t be changed after receipt, as today (SV-13423 is outside this release).
- The correction rules in this requirement apply unchanged.
- A correction that leaves the vendor invoice total unchanged updates the vendor invoice’s lines in place, with old and new values in its history and an update sent to QuickBooks or Accounting Hub, as an unpaid edit does today; no linked document is created.
- Changes that don’t touch money (invoice number, invoice date, description) save in place as today, with the due date following the invoice date as today, need only Vendor and order management › Create & Edit, and update QuickBooks or Accounting Hub; staff without See Financial Data get Edit Vendor Invoice with only these fields.
- On an unpaid vendor invoice, the vendor invoice and its credit are settled with a $0.00 vendor payment, as today, which closes both in QuickBooks too; on a paid vendor invoice, the credit stays open on Returns › Credits.
- On a paid vendor invoice, a correction that leaves the total unchanged still saves in place, since the amount owed doesn’t change; in a closed period it is held under S9-R13.
- On a paid vendor invoice, or in a closed period, Edit Vendor Invoice’s header fields stay disabled with today’s reasons as tooltips: “A delivery has already been paid.
- Delete payment before editing.” and “This transaction is in a closed accounting period.” On a paid vendor invoice, Edit Vendor Invoice is disabled for staff without See Financial Data, with today’s paid reason as its tooltip.
- A linked credit is a vendor credit: it is listed on Returns › Credits under its number in Credit memo number and stays open until staff apply it to a vendor payment, as today.

**Numbers:** Cost $80 → $93 on 1 unit: additional invoice $13 (+ tax difference, e.g. 5% → $0.65).

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Very long requirement mixing unpaid and paid rules; Accounting Hub "Edit Bill" exclusion; S13-R16 message (§8) in part 3.

**Cross-refs:** Requirements: S9-R18, S9-R13, S7-R12, S7-R13, S13-R61, S13-R3, S13-R4, S17-R1, S6-R28, S13-R60, S13-R59 · Tickets: SV-13423

---
### S13-R61

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R61: An unpaid vendor invoice in an open period is edited in place with Edit Vendor Invoice, including its vendor, as an unpaid vendor invoice edit works today. QuickBooks gets the updated vendor invoice, and Accounting Hub reverses and reposts it. No linked credit or additional vendor invoice is created. Changing the vendor moves only this vendor invoice’s lines to the new vendor, as S13-R60 does, and the S13-R4 check runs against the new vendor. Lowering a work-order or part-sale line’s quantity keeps the job part’s quantity; the rest goes back to the Receive tab, as with S13-R16 and Delete Vendor Invoice. A quantity of 0 is allowed.

**Testable behaviours:**

1. Unpaid open-period invoice: edit in place incl. vendor; no linked document; lowering a job line's quantity returns the rest to Receive; quantity 0 allowed.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a QuickBooks-connected client; an Accounting Hub client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R60, S13-R4, S13-R16

---
### S13-R64

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R64: For a QuickBooks client, before Delete Vendor Invoice (S13-R57) or an in-place change to the total of a vendor invoice already exported to QuickBooks (S13-R61), ShopView checks the bill in QuickBooks. If QuickBooks shows a payment on it, or QuickBooks’ closing date covers the vendor invoice date, nothing changes in ShopView and the message says where to fix it (§8). If QuickBooks can’t be reached, nothing changes. A vendor invoice not yet exported isn’t checked. A linked credit or additional vendor invoice (S13-R16) leaves the original bill untouched, so it isn’t checked; it exports as its own document (S17-R1).

**Testable behaviours:**

1. QuickBooks client: before delete or in-place total change on an exported bill with a QB payment or QB closing date covering it: nothing changes; message says where to fix.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a QuickBooks-connected client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Needs a QuickBooks sandbox; message in §8.

**Cross-refs:** Requirements: S13-R57, S13-R61, S13-R16, S17-R1 · Also: §8 (PRD messages section, in PRD part 3)

---
### S13-R60

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R60: When a full credit for the wrong vendor (S13-R16) returns lines to the Receive tab, staff choose the right vendor for those lines in Receive Parts. Only those lines move to the vendor chosen in the header Vendor field. Other lines and vendor orders stay as recorded, as with a missing vendor (S6-R2). On a work-order or part-sale PO, the lines join that vendor’s vendor order under the same PO (S3-R11). On an inventory PO, they go on a new inventory PO for that vendor, created and placed when the receipt saves.

**Testable behaviours:**

1. After a full credit for the wrong vendor, lines return to Receive; choose the right vendor in Receive Parts: only those lines move; inventory lines go on a new inventory PO.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16, S6-R2, S3-R11

---
### S13-R17

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R17: When one vendor invoice covers parts across work-order, part-sale or inventory POs, record one vendor invoice. Link all covered POs. Retain the work order, part sale or inventory destination for each received line. For PRD-27 receiving, this supersedes Simple Mode SM-S9-R2 and Simple Flow V2 Stories 13–14 where they describe applying an invoice number per PO or creating one vendor invoice per PO. Keep every covered PO and its history. A later, genuinely separate vendor invoice against the same PO creates its own vendor invoice. This delivers SV-10030 (receive multiple POs under a single vendor invoice).

**Testable behaviours:**

1. One invoice across work-order, part-sale and inventory POs: one vendor invoice linking all; destinations kept.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts; an inventory part / inventory PO.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)
- *Note:* Supersedes Simple Mode SM-S9-R2 and Simple Flow V2 Stories 13–14 (one vendor invoice per PO).

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Other documents: Simple Mode SM-S9-R2 · Tickets: SV-10030 · Also: PRD-27, Simple Flow V2 Stories 13–14

---
### S13-R18

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R18: If the same vendor and invoice number already appear at another location on the same company books, warn of a possible duplicate. Save the receipt and stock, and hold the new vendor invoice under S13-R19 until an authorized staff member confirms it. Record the confirmation and retain both original invoice numbers. Show only information the user is permitted to see.

**Testable behaviours:**

1. Same vendor + number at another location on the same books: warning; receipt and stock saved; vendor invoice held (S13-R19).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R19

---
### S13-R41

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R41: Staff can confirm that the supplier documents are genuinely separate. This requires See Financial Data and Vendor and order management › Create & Edit at both locations. The vendor invoice then posts or exports under S18-R1 or S17-R3.

**Testable behaviours:**

1. With See Financial Data and Create & Edit at both locations, Confirm Separate Documents: the invoice posts/exports.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Confirm Separate Documents

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S18-R1, S17-R3

---
### S13-R42

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R42: Staff can confirm that this vendor invoice is this location’s share of one invoice under S13-R37 with Confirm Location Share. This requires See Financial Data and Vendor and order management › Create & Edit at this location; access to the other location isn’t needed. It shows the total already recorded (S13-R39). The confirmation shows only the other location’s invoice number, date and total, not its lines. Unless S13-R39 holds it, the vendor invoice then posts or exports under S18-R1 or S17-R3.

**Testable behaviours:**

1. Confirm Location Share (rights at this location only): shows total already recorded and only the other location's number, date and total.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Confirm Location Share

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R37, S13-R39, S18-R1, S17-R3

---
### S13-R47

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R47: The first printed total recorded for a vendor and invoice number is stored. Later share confirmations show it read-only as Printed invoice total. A later confirmer whose vendor invoice shows a different total records that figure in Different total on this vendor invoice, and their share’s invoice holds under S13-R39.

**Testable behaviours:**

1. Second confirmer sees Printed invoice total read-only; enters a different figure in Different total on this vendor invoice: their invoice holds.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Printed invoice total · Different total on this vendor invoice

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R39

---
### S13-R48

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R48: Staff with the S13-R42 permissions can correct a mistyped printed total with Correct Printed Total, then Save Printed Total, after checking the supplier document. When another location recorded that printed total, the correction needs the S13-R42 permissions at both locations. S13-R39 then reruns against the corrected total.

**Testable behaviours:**

1. Correct Printed Total → Save Printed Total; S13-R39 reruns.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Correct Printed Total · Save Printed Total

**Data needed:**  *Auto-derived from wording:* two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R42, S13-R39

---
### S13-R23

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R23: In Vendor Invoices, show one Needs Export Review badge per vendor invoice held for any of these reasons: location shares above the printed total (S13-R39), a duplicate invoice number awaiting confirmation (S13-R19), a missing line cost (S13-R28), a correction affecting a closed period awaiting confirmation (S9-R13), a missing freight account in Accounting Hub (S18-R5) or a missing Other Vendor Charges account in Accounting Hub (S18-R14). This is the one list of export holds; other stories refer to it. Vendor Invoices has a Status filter (All, Pending/Held, Unpaid, Partial, Paid) and an Export filter (All, Needs Export Review, and QB Unexported for QuickBooks clients). The filters show only matching vendor invoices the user can access. Keep the badge while any reason remains.

**Testable behaviours:**

1. One Needs Export Review badge per held invoice for any of six reasons; Status filter (All, Pending/Held, Unpaid, Partial, Paid) and Export filter (All, Needs Export Review, QB Unexported for QuickBooks).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Needs Export Review · Status · Export · Pending/Held · Unpaid · Partial · Paid · QB Unexported

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client; two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R39, S13-R19, S13-R28, S9-R13, S18-R5, S18-R14

---
### S13-R53

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R53: On an opened held vendor invoice, list each remaining hold reason from S13-R23 in plain words under the badge, for example “Duplicate invoice number waiting for confirmation”. A reason leaves the list when it clears. The badge goes when the list is empty. The Vendor Invoices list has a Status column showing Pending/Held, Unpaid, Partial or Paid. A posted vendor invoice that is later held keeps its Unpaid, Partial or Paid status; its hold reasons show in the Status tooltip. The tooltip on a held vendor invoice’s status lists the same reasons, in these words:
>     - Over the printed total
>     - Duplicate invoice number waiting for confirmation
>     - Line cost missing
>     - Closed period correction waiting for confirmation
>     - Freight account needed
>     - Vendor charges account needed

**Testable behaviours:**

1. Opened held invoice lists each reason under the badge; reasons leave as cleared; Status column and tooltip use the six phrases.

**Screen / labels — quoted in PRD:** “Duplicate invoice number waiting for confirmation”

**Screen / labels — also named:** Over the printed total · Duplicate invoice number waiting for confirmation · Line cost missing · Closed period correction waiting for confirmation · Freight account needed · Vendor charges account needed

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R23

---
### S13-R55

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R55: In the Vendor Invoices list, a row with a note shows the word “Note” in the Note column, and hovering over it shows the full note. A row without a note shows nothing. Today the full note shows and the column widens to fit it.

**Testable behaviours:**

1. Row with a note shows "Note" in the Note column; hover shows full note; no note → blank.

**Screen / labels — quoted in PRD:** “Note”

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- Today the full note shows and the column widens to fit it.
- *Note:* Changed: today the full note shows and the column widens.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R58

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R58: In the Vendor Invoices list, the Received By column shows the full name of the staff member who received the vendor invoice, as plain text. With no receiver recorded, it shows N/A, as today. Today it shows their initials in a circle, with the name on hover.

**Testable behaviours:**

1. Received By shows the receiver's full name as plain text; none → N/A.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- With no receiver recorded, it shows N/A, as today.
- Today it shows their initials in a circle, with the name on hover.
- *Note:* Changed: today initials in a circle with name on hover.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R56

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R56: In the Vendor Invoices list, each vendor invoice has a ⋮ menu right after the row’s last column, not pushed to the far edge, with the actions that apply to it, in this order: History (S15-R19), the hold’s next steps (S13-R63), Continue Receiving (S13-N3, on an unpaid vendor invoice in an open period whose POs still have parts to receive), Edit Vendor Invoice (S13-R16, S13-R61), Confirm Correction and Discard Correction (S9-R13, on a vendor invoice with a correction waiting for confirmation) and Delete Vendor Invoice (S13-R57, on an unpaid vendor invoice in an open period with no payment, credit or return recorded against it). Continue Receiving, Edit Vendor Invoice and Delete Vendor Invoice are only on original vendor invoices; a linked document is corrected through its original. A linked additional vendor invoice held under S9-R13 shows Confirm Correction and Discard Correction on its own row. A held linked credit isn’t listed on Returns › Credits until it is confirmed; its Confirm Correction and Discard Correction are on the original vendor invoice’s row, whose Status tooltip lists Closed period correction waiting for confirmation. Discard Correction removes the held document. Actions the user doesn’t have permission for aren’t shown, and a row with no actions has no ⋮. Continue Receiving opens Receive Parts for that vendor invoice (S6-R25). Today the list has no row actions.

**Testable behaviours:**

1. Row ⋮ right after the last column with actions in order: History, hold next steps, Continue Receiving, Edit Vendor Invoice, Confirm/Discard Correction, Delete Vendor Invoice; only permitted actions; no ⋮ if none.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- Today the list has no row actions.
- *Note:* Changed: today the list has no row actions.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S15-R19, S13-R63, S13-N3, S13-R16, S13-R61, S9-R13, S13-R57, S6-R25

---
### S13-R62

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R62: Vendor invoice rows, on Vendor Invoices and on a PO, show Posted once the vendor invoice has been sent to QuickBooks or Accounting Hub, beside its Unpaid, Partial or Paid status. On a paid or partly paid vendor invoice, or one in a closed period, Edit Vendor Invoice shows S13-R16’s message before staff change a quantity or cost (§8).

**Testable behaviours:**

1. Posted shows beside Unpaid/Partial/Paid once sent to QuickBooks/Accounting Hub (on Vendor Invoices and on a PO).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Posted

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16 · Also: §8 (PRD messages section, in PRD part 3)

---
### S13-R67

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R67: On a vendor invoice already sent to QuickBooks or Accounting Hub, Edit Vendor Invoice says what saving sends in a blue information alert, full width at the top of the page, below the title (§8). When S13-R16’s paid or closed-period alert shows, this alert sits below it. It adds no confirm step. A vendor invoice not yet sent, or a shop with neither connected, shows no notice. It uses the shop’s connected accounting system, as today; there’s no new setting.

**Testable behaviours:**

1. Edit Vendor Invoice on a sent invoice shows a blue full-width information alert below the title; no confirm; not on an unsent invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client.

**"As today" / must-not-change:**
- It uses the shop’s connected accounting system, as today; there’s no new setting.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Alert text in §8 (PRD part 3).

**Cross-refs:** Requirements: S13-R16 · Also: §8 (PRD messages section, in PRD part 3)

---
### S13-R63

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R63: Each hold reason on a held vendor invoice shows its next step as a working button, on the vendor invoice page and in the row ⋮: Correct Printed Total for Over the printed total (S13-R39, S13-R48), the duplicate confirmation for Duplicate invoice number waiting for confirmation (S13-R19), Edit Vendor Invoice for Line cost missing (S13-R28), where staff enter the cost (S13-R70), with Continue Receiving too while its POs still have parts to receive (S13-R56), Confirm Correction for Closed period correction waiting for confirmation (S9-R13), Open Accounting Hub settings for Freight account needed (S18-R5) and Choose Vendor Charges Account for Vendor charges account needed (S18-R14). On a vendor invoice held for a duplicate invoice number, the duplicate confirmation is the Confirm Separate Documents button (S13-R41) and the number fix is the Correct Number button, for staff with the S13-R41 permissions (S13-R19). Correct Number opens New invoice number, with Save Number and Cancel. Staff who can’t take the step see who can, for example “An accountant clears this hold.” A paid vendor invoice, or one in a closed period, that is held shows the same next steps; when the user can take none of them, it offers Open Vendor Invoice To Correct. On Vendor Invoices, the duplicate and location-share steps also show as buttons in the row, before the ⋮.

**Testable behaviours:**

1. Each hold reason shows its working button (Correct Printed Total, Confirm Separate Documents, Correct Number, Edit Vendor Invoice, Confirm Correction, Open Accounting Hub settings, Choose Vendor Charges Account); users who can't see who can, e.g. "An accountant clears this hold."

**Screen / labels — quoted in PRD:** “An accountant clears this hold.”

**Screen / labels — also named:** Correct Number · New invoice number · Save Number · Cancel · "An accountant clears this hold." · Open Vendor Invoice To Correct

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; an Accounting Hub client; two locations on the same company books where the rule needs them; freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R39, S13-R48, S13-R19, S13-R28, S13-R70, S13-R56, S9-R13, S18-R5, S18-R14, S13-R41

---
### S13-R68

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R68: The vendor invoice page lists its parts one per row with their cost, quantity received and line total. Below the table, at the right, a summary shows the subtotal, tax, freight, each vendor charge and total, in Receive Parts’ order (S6-R13). Only amounts the vendor invoice has are shown.

**Testable behaviours:**

1. Vendor invoice page: one row per part with cost, quantity received, line total; summary at right in Receive Parts' order; only amounts it has.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); freight on the receipt.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R13

---
### S13-R57

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R57: Staff with Vendor and order management › Delete can delete an unpaid vendor invoice in an open period with no payment, credit or return recorded against it, including one held with Duplicate invoice number waiting for confirmation, with Delete Vendor Invoice in its row ⋮. A return or credit counts here only when it names the vendor invoice (S7-R9). Staff without that right don’t see Delete Vendor Invoice, as with Delete PO (S5-R13). Delete Vendor Invoice isn’t offered on a carrier invoice. A confirmation asks “Delete vendor invoice \[number\]?” and says “Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job.”, with Cancel and Delete Vendor Invoice. Deleting returns the vendor invoice’s lines to the Receive tab and removes the stock it added, and the job cost except on an invoiced, paid or closed job (S13-R65, S13-R66). Total Qty can go below zero, as in S13-N4. It also reverts the receipt’s other effects, as Not A Separate Vendor Invoice does (S13-R50): the price set at receipt, this vendor invoice’s share of the Freight line on each job not yet invoiced (the line is removed when nothing is left) and, on inventory lines, the Avg Cost and matrix sell price. On an invoiced or paid work order or part sale, deleting a vendor invoice or crediting it in full (S13-R16) removes the stock and returns the PO lines to the Receive tab, but the part’s cost and price on the job don’t change (S13-R59). The job’s customer Freight line also stays and is flagged Needs Freight Review; an authorized reviewer decides on a separate customer credit (S11-R17). The deletion is recorded with who, when, the vendor invoice number and its vendor in each PO’s history and in each affected work order’s or part sale’s Audit Log (S15-R18). If the vendor invoice was sent to QuickBooks, it is deleted there. If it was sent to Accounting Hub, the hub posts a reversing entry, dated as S18-R11 sets out. For a QuickBooks client, S13-R64 is checked first. A vendor invoice not yet sent loses its hold (S18-R11). The vendor invoice API stops returning it (S19-R9). A carrier invoice recorded on the same receipt stays, with its freight. A paid or partly paid vendor invoice, or one in a closed period, can’t be deleted; it is corrected under S13-R16. Today a vendor invoice can’t be deleted.

**Testable behaviours:**

1. With Vendor and order management › Delete, delete an unpaid open-period invoice with no payment/credit/return: confirm "Delete vendor invoice [number]?" with the text; lines back to Receive; stock and job cost off (not on invoiced/paid/closed job).
2. Without Delete right, no action; not offered on a carrier invoice or a paid / closed-period invoice.

**Screen / labels — quoted in PRD:** “Delete vendor invoice \[number\]?” · “Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job.”

**Screen / labels — also named:** Delete Vendor Invoice · "Delete vendor invoice [number]?" · "Its parts go back to Receive, and the stock they added comes off. Job costs come off too, except on an invoiced, paid or closed job."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a QuickBooks-connected client; an Accounting Hub client; a user with Vendor and order management › Delete; a part sale; a work order with waiting vendor parts; an inventory part / inventory PO; freight on the receipt; a carrier set up as a vendor; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- Today a vendor invoice can’t be deleted.
- *Note:* Changed: today a vendor invoice can't be deleted.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- "Total Qty can go below zero, as in S13-N4" and S13-N4 says "as today" — today there is no deletion; what is "as today" here?

**Cross-refs:** Requirements: S7-R9, S5-R13, S13-R65, S13-R66, S13-N4, S13-R50, S13-R16, S13-R59, S11-R17, S15-R18, S18-R11, S13-R64, S19-R9

---
### S13-R71

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R71: Deleting a vendor invoice takes off the lines Quick Receive created (S6-R48), instead of returning them to the Receive tab. Its other lines go back to the Receive tab (S13-R57). A PO left with no lines is deleted. A part Quick Receive added to a work order or part sale comes off the job. On an invoiced, paid or closed job, S13-R59 applies instead. When every line came from Quick Receive, its confirmation says “Its parts and the stock they added come off. Job costs come off too, except on an invoiced, paid or closed job.” The rest of S13-R57 applies.

**Testable behaviours:**

1. Delete an invoice from Quick Receive: its lines come off (not back to Receive); empty POs deleted; confirmation text "Its parts and the stock they added come off. ..."

**Screen / labels — quoted in PRD:** “Its parts and the stock they added come off. Job costs come off too, except on an invoiced, paid or closed job.”

**Screen / labels — also named:** "Its parts and the stock they added come off. Job costs come off too, except on an invoiced, paid or closed job."

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; a part sale; a work order with waiting vendor parts; Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S6-R48, S13-R57, S13-R59

---
### S13-R69

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R69: A core follows its part. Deleting a vendor invoice (S13-R57) or crediting it in full (S13-R16) sends each core back to the Receive tab with its part. On a job not yet invoiced, the job’s core part and core charge come off with its part. A core return or core credit, including a core marked Ok on the work order, counts as a return or credit under S13-R57, so Delete Vendor Invoice isn’t offered. Once one is recorded, a full credit credits the part, not its core.

**Testable behaviours:**

1. Delete or fully credit: cores go back to Receive with parts; a core return or core marked Ok blocks Delete Vendor Invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a work order with waiting vendor parts; a part with a core.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R57, S13-R16

---
### S13-R59

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R59: After Delete Vendor Invoice or a full credit (S13-R16) on an invoiced or paid job, the part shows on the Receive tab on Tasks and as Awaiting on the job, and its cost and price don’t change. A Not OK core charge on the customer’s invoice stays. Receiving it again works as S9-R36 does: staff with See Financial Data enter the cost on Receive, stock and the vendor invoice update, and the part’s cost takes the received cost. Its sell price and the issued invoice don’t change. S9-R30 doesn’t apply. A closed Internal or No Charge work order follows S13-R66.

**Testable behaviours:**

1. After delete/full credit on an invoiced job: part on Receive tab and Awaiting; cost and price unchanged; receive again → cost takes received cost, price unchanged.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; users with and without See Financial Data; a work order with waiting vendor parts; a part with a core; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16, S9-R36, S9-R30, S13-R66

---
### S13-R65

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R65: On a Complete work order that isn’t invoiced, Delete Vendor Invoice or a full credit (S13-R16) takes the part’s job cost off and shows the part as Awaiting; the work order stays Complete. With Require Receiving Parts Before Completion on, Create Invoice is then refused until the part is received again or someone with Work orders › Receive later defers it (S8-R4). With it off, Create Invoice stays available and the receipt stays outstanding (S8-R16).

**Testable behaviours:**

1. Complete, not invoiced work order: delete → job cost off, part Awaiting, stays Complete; Create Invoice refused if setting on, allowed if off.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a work order with waiting vendor parts; a user with Work orders › Receive later; the setting Require Receiving Parts Before Completion (on/off).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16, S8-R4, S8-R16

---
### S13-R66

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R66: On a closed Internal or No Charge work order (Internal Work Orders, SV-11665), Delete Vendor Invoice or a full credit works as on an invoiced job (S13-R59): the part goes back to the Receive tab and its cost on the work order doesn’t change. The books follow the vendor invoice: the cost moved to the internal category at Close for those lines is reversed, and receiving the part again moves the new cost to that category, as a vendor invoice edit after Close does today.

**Testable behaviours:**

1. Closed Internal/No Charge work order (after release): delete works as invoiced job.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; a work order with waiting vendor parts.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- Depends on Internal Work Orders (SV-11665), not released.

**Cross-refs:** Requirements: S13-R59 · Tickets: SV-11665 · Also: Internal Work Orders

---
### S13-R28

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R28: A blank line cost, or a $0.00 cost a line took under S2-R23 that staff with See Financial Data haven’t entered or confirmed, holds the vendor invoice from QuickBooks and Accounting Hub export. The hold clears when staff with See Financial Data and Vendor and order management › Create & Edit at that location enter the cost. The receipts and the vendor invoice number are kept. Vendor invoices saved through the Open API or the bulk receive page hold the same way. A Quick Receive line saved with its cost missing (S6-R50) holds its vendor invoice the same way.

**Testable behaviours:**

1. Blank cost (or unconfirmed $0.00 from S2-R23) holds the invoice from export; entering the cost (SFD + Create & Edit) clears the hold.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a QuickBooks-connected client; an Accounting Hub client; two locations on the same company books where the rule needs them; users with and without See Financial Data; users with and without Vendor and order management › Create & Edit; Quick Receive access.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- How does a tester tell an unconfirmed $0.00 from a confirmed one?

**Cross-refs:** Requirements: S2-R23, S6-R50

---
### S13-R70

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R70: On Receive, the bulk receive page and Edit Vendor Invoice, a line with a blank cost shows its cost box with an amber warning border and the hint “Cost missing”. It isn’t red, and saving stays allowed; the vendor invoice holds from export under S13-R28. The highlight clears once a cost is typed.

**Testable behaviours:**

1. Blank cost box has an amber border and "Cost missing"; not red; saving allowed; clears when typed.

**Screen / labels — quoted in PRD:** “Cost missing”

**Screen / labels — also named:** "Cost missing"

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R28

---
### S13-R31

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R31: A held vendor invoice keeps its receipt saved and shows in Vendor Invoices under Needs Export Review. An unposted vendor invoice held for any reason in S13-R23 stays in Pending/Held, outside posted Unpaid totals and the vendor’s payable balance. It is also left out of A/P Aging Summary, A/P Aging Detail and A/P Unpaid Invoices until it posts; Accounting Hub’s reports see a vendor invoice only once it posts (S18-R1). The Vendor Bill Export lists held vendor invoices, as today. Block payment and credit application until the applicable holds clear. A QuickBooks-only export problem doesn’t block payment (S17-R4). If a vendor invoice was already posted when a hold was applied, retain its outstanding amount in posted Unpaid totals and the vendor balance. At period-end, held vendor invoices follow S13-R33. A posted vendor invoice that is later held keeps its applied payments, credits and history, and blocks new payments and credits until the hold clears, in ShopView and in Accounting Hub (S13-R35).

**Testable behaviours:**

1. Held unposted invoice stays in Pending/Held, out of Unpaid totals, vendor balance and A/P Aging Summary / Detail / Unpaid Invoices; listed in Vendor Bill Export; payments and credits blocked.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** A/P Aging Summary · A/P Aging Detail · A/P Unpaid Invoices

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a QuickBooks-connected client; an Accounting Hub client.

**"As today" / must-not-change:**
- The Vendor Bill Export lists held vendor invoices, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R23, S18-R1, S17-R4, S13-R33, S13-R35

---
### S13-R54

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R54: A vendor invoice waiting in QB Unexported stays in Unpaid, Partial or Paid as usual. QB Unexported only lists it.

**Testable behaviours:**

1. An invoice in QB Unexported stays in Unpaid/Partial/Paid.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R52

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R52: When a linked credit or additional vendor invoice on a posted vendor invoice (S13-R16) is held, the original vendor invoice keeps its status and its posted amount in Unpaid. Payments and credits on the original are blocked until the hold clears. The held change is dated on the day of the edit, in the vendor invoice location’s time zone. It counts as unposted work in that period, so it blocks that period’s close (S13-R33), not the vendor invoice’s original period.

**Testable behaviours:**

1. Held linked credit on a posted invoice: original keeps status and Unpaid amount; payments blocked; dated on edit day in location time zone.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16, S13-R33

---
### S13-R32

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R32: For a client using Accounting Hub with [Fiscal Period Closure](https://shopview.atlassian.net/wiki/pages/viewpage.action?pageId=980910089) live, a receipt whose vendor invoice date is in a closed accounting period follows Fiscal Period Closure FPC-S1-R2: nothing saves, and the entries stay on screen. Show Fiscal Period Closure’s Story 1 message, for example “This can't be saved because November 2026 is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen November 2026.”

**Testable behaviours:**

1. (Accounting Hub + Fiscal Period Closure) Receipt dated in a closed period: nothing saves; entries stay; message e.g. "This can't be saved because November 2026 is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen November 2026."

**Screen / labels — quoted in PRD:** “This can't be saved because November 2026 is closed in Accounting. Choose a date in an open period, or ask your accounting administrator to reopen November 2026.”

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; an Accounting Hub client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Other documents: Fiscal Period Closure FPC-S1-R2

---
### S13-R33

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R33: For a client using Accounting Hub with Fiscal Period Closure live, a held vendor invoice counts as work ShopView has accepted but not posted (Fiscal Period Closure FPC-S3-R1). Closing its period is refused until the vendor invoice posts, is deleted (S13-R57) or is cancelled through an existing authorized workflow (Fiscal Period Closure FPC-S3-R2). Accounting Hub lists it among the blocking transactions (Fiscal Period Closure FPC-S3-R2). A held correction on a posted vendor invoice blocks a period under S13-R52 instead.

**Testable behaviours:**

1. Close a period with a held invoice: refused until it posts, is deleted or cancelled.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client.

**"As today" / must-not-change:**
- Closing its period is refused until the vendor invoice posts, is deleted (S13-R57) or is cancelled through an existing authorized workflow (Fiscal Period Closure FPC-S3-R2).

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R57, S13-R52 · Other documents: Fiscal Period Closure FPC-S3-R1, Fiscal Period Closure FPC-S3-R2

---
### S13-R34

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R34: For a client using Accounting Hub with Fiscal Period Closure live, a held vendor invoice dated in a closed period follows Fiscal Period Closure FPC-S6-R1: its header can’t be edited until the period reopens. Corrections are dated in an open period (Fiscal Period Closure FPC-S2-R1).

**Testable behaviours:**

1. Held invoice in a closed period: header not editable until reopened.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client with Fiscal Period Closure live and a closed period; an Accounting Hub client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Other documents: Fiscal Period Closure FPC-S2-R1, Fiscal Period Closure FPC-S6-R1

---
### S13-R35

*Story 13 — Keep one vendor invoice across POs · section: Requirements*

**Verbatim:**

> S13-R35: Accounting Hub vendor payments and payment runs treat a held vendor invoice as not eligible for new payments or credit applications until the hold clears.

**Testable behaviours:**

1. Accounting Hub payment run: held invoice not eligible.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an Accounting Hub client.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-N1

*Story 13 — Keep one vendor invoice across POs · section: Negative cases*

**Verbatim:**

> S13-N1: A warning alone must not allow two simultaneous saves to produce duplicate physical or financial records. When two staff save from separate sessions, preserve each committed receipt. Separate vendor invoices retain their own receipts. For the same vendor invoice, keep unsaved entries, apply the access rule for Open existing invoice in S13-R10 and support authorized Continue Receiving on the same vendor invoice. Reopening shows both receipts after confirmation, with each quantity recorded once.

**Testable behaviours:**

1. Two users save the same invoice from two browsers: each receipt kept once; no duplicates.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- For the same vendor invoice, keep unsaved entries, apply the access rule for Open existing invoice in S13-R10 and support authorized Continue Receiving on the same vendor invoice.

**Numbers:** — (no calculation)

**Timing / failure:** Simultaneous save.

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R10

---
### S13-N2

*Story 13 — Keep one vendor invoice across POs · section: Negative cases*

**Verbatim:**

> S13-N2: Continuing an invoice does not bypass existing paid or partially paid financial locks (S13-R16) or silently rewrite an issued customer document.

**Testable behaviours:**

1. Continue Receiving doesn't bypass paid locks.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- S13-N2: Continuing an invoice does not bypass existing paid or partially paid financial locks (S13-R16) or silently rewrite an issued customer document.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R16

---
### S13-N3

*Story 13 — Keep one vendor invoice across POs · section: Negative cases*

**Verbatim:**

> S13-N3: Continue Receiving is offered on any unpaid parts vendor invoice in an open period whose POs still have parts to receive. No hold is needed. It isn’t available on a carrier invoice (S10-R4). Staff add a part printed on the same vendor invoice to its PO on Tasks or PO detail (S1-R44, S2-R4, S2-R29), then receive it on the same vendor invoice with Continue Receiving. A part not on that vendor invoice is received on its own invoice. A billed part that hasn’t arrived follows S13-N5; a part the vendor forgot to ship arrives without a new invoice and changes no money.

**Testable behaviours:**

1. Continue Receiving offered on unpaid, open-period parts invoices whose POs have parts to receive; not on a carrier invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; a carrier set up as a vendor; Tasks › Receive tab entries.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S10-R4, S1-R44, S2-R4, S2-R29, S13-N5

---
### S13-N5

*Story 13 — Keep one vendor invoice across POs · section: Negative cases*

**Verbatim:**

> S13-N5: When the vendor bills a part that hasn’t arrived yet, staff receive only what arrived. The vendor invoice saves for what was received, and the rest stays on the Receive tab. When the rest arrives, staff receive it on the same vendor invoice with Continue Receiving, which is offered while the vendor invoice is unpaid and in an open period and its POs still have parts to receive (S13-N3). No hold is needed. For example, Napa invoice 88200 bills 2 radiators for $400.00 and 1 arrives: staff receive 1, and the vendor invoice is $200.00. When the second radiator arrives, Continue Receiving receives it, and the vendor invoice is $400.00, with no second vendor invoice. If the vendor cancels the rest instead, staff cancel the unreceived quantity (S5-R5).

**Testable behaviours:**

1. Napa bills 2 radiators ($400), 1 arrives: receive 1 → $200; second arrives → Continue Receiving → $400, no second invoice.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** $400 ÷ 2 = $200 each.

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-N3, S5-R5

---
### S13-N4

*Story 13 — Keep one vendor invoice across POs · section: Negative cases*

**Verbatim:**

> S13-N4: Not A Separate Vendor Invoice is blocked for the whole receipt when any work order or part sale on it is invoiced, or when any stock it added has since been used or sold. In its place, show “Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice.” Staff correct the vendor invoice number if it was mistyped (S13-R19), which clears the duplicate hold. If the same supplier document really was entered twice, staff delete the duplicate vendor invoice with Delete Vendor Invoice (S13-R57). Deleting follows S13-R57 and S13-R59; the stock comes off and Total Qty can go below zero, as today. Issued customer invoices don’t change.

**Testable behaviours:**

1. Not A Separate Vendor Invoice blocked when a job on it is invoiced or its stock used: "Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice."

**Screen / labels — quoted in PRD:** “Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice.”

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a part sale; a work order with waiting vendor parts.

**"As today" / must-not-change:**
- Deleting follows S13-R57 and S13-R59; the stock comes off and Total Qty can go below zero, as today.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R19, S13-R57, S13-R59

---
### S13-E2

*Story 13 — Keep one vendor invoice across POs · section: Edge cases*

**Verbatim:**

> S13-E2: Continuing a receipt does not itself authorize destructive reversal of a paid or partially paid financial document.

**Testable behaviours:**

1. Continue Receiving on a paid invoice doesn't allow reversal.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a paid or partly paid vendor invoice or job.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-E4

*Story 13 — Keep one vendor invoice across POs · section: Edge cases*

**Verbatim:**

> S13-E4: Calgary has recorded Napa invoice 123 on shared books. When Edmonton enters Napa invoice 123, show the possible duplicate warning. Edmonton’s receipt and stock save, and its vendor invoice stays held under S13-R19. If an authorized user confirms two separate supplier documents, retain both vendor invoices under their original numbers. Until someone with that authorization confirms, the vendor invoice stays held.

**Testable behaviours:**

1. Calgary has Napa 123; Edmonton enters 123: warning; receipt and stock save; held until confirmed.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R19

---
### S13-R10

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R10: When a receipt matches a saved vendor invoice under S13-R4, a confirmation titled “Add to vendor invoice \[number\]?” says “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.”, with Cancel and Add to Vendor Invoice. Staff with See Financial Data also see the vendor invoice’s new total in it. Cancel keeps the receipt on screen so staff can correct the number. When S13-R72 blocks it, show “Vendor invoice already exists” directly under Vendor Invoice #. Below it, show “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.” Show the Open existing invoice link beside the warning only to staff who can open that vendor invoice. Keep the unsaved receipt available for correction, including when staff return from the vendor invoice.

**Testable behaviours:**

1. Matching an open saved invoice: dialog "Add to vendor invoice [number]?" with body text, Cancel and Add to Vendor Invoice; SFD users see the new total.
2. Blocked match: "Vendor invoice already exists" under Vendor Invoice # and the "can’t take more parts" line; Open existing invoice link only for users who can open it; receipt kept.

**Screen / labels — quoted in PRD:** “Add to vendor invoice \[number\]?” · “Vendor invoice \[number\] from \[vendor\] already exists. These parts will be added to it.” · “Vendor invoice already exists” · “Vendor invoice \[number\] from \[vendor\] can’t take more parts. Correct the number.”

**Screen / labels — also named:** "Add to vendor invoice [number]?" · "Vendor invoice already exists" · Open existing invoice

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); users with and without See Financial Data.

**"As today" / must-not-change:**
- Correct the number.” Show the Open existing invoice link beside the warning only to staff who can open that vendor invoice.

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R4, S13-R72

---
### S13-R11

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R11: “This invoice changed. Refresh to see the latest details. Your entries will be kept.” shows as a yellow alert, full width under the page title, with Refresh. Preserve unsaved entries, identify the changed record and prevent a duplicate or stale save.

**Testable behaviours:**

1. When the invoice changed elsewhere: yellow full-width alert "This invoice changed. Refresh to see the latest details. Your entries will be kept." with Refresh.

**Screen / labels — quoted in PRD:** “This invoice changed. Refresh to see the latest details. Your entries will be kept.”

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** Concurrent edit; stale save prevented.

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R19

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R19: “This vendor invoice number is already used at another location.” Save the receipt and stock, and hold the vendor invoice under S13-R23. Keep restricted vendor invoice details hidden. The hold clears when any of these happens:
>     - an authorized staff member confirms a separate supplier document (S13-R41) or this location’s share of the same invoice (S13-R42);
>     - staff with the S13-R41 permissions correct a mistyped number on the vendor invoice. The corrected number must pass the S13-R4 check and match no other location’s invoice; or
>     - when S13-N4 blocks Not A Separate Vendor Invoice, staff delete the duplicate vendor invoice with Delete Vendor Invoice (S13-R57).

**Testable behaviours:**

1. "This vendor invoice number is already used at another location." receipt saved, held; hold clears on confirm, number correction or delete.

**Screen / labels — quoted in PRD:** “This vendor invoice number is already used at another location.”

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R23, S13-R41, S13-R42, S13-R4, S13-N4, S13-R57

---
### S13-R44

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R44: If a vendor invoice held under S13-R19 repeats the supplier document already recorded at the other location, staff with the permissions in S13-R41 can choose Not A Separate Vendor Invoice. This cancels the held vendor invoice, and the vendor invoice history records who chose it and when. Other receipt reversal stays out of scope, apart from Delete Vendor Invoice (S13-R57) and the full linked credit for a paid vendor invoice, or one in a closed period, under the wrong vendor (S13-R16).

**Testable behaviours:**

1. Not A Separate Vendor Invoice (S13-R41 rights) cancels the held invoice; history records who and when.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** Not A Separate Vendor Invoice

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); a paid or partly paid vendor invoice or job; an Accounting Hub client with Fiscal Period Closure live and a closed period; two locations on the same company books where the rule needs them.

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R19, S13-R41, S13-R57, S13-R16

---
### S13-R49

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R49: Not A Separate Vendor Invoice returns the receipt’s PO lines to the Receive tab and removes the stock the receipt added.

**Testable behaviours:**

1. Not A Separate Vendor Invoice returns PO lines to Receive and removes the stock.

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:** —

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** —

---
### S13-R50

*Story 13 — Keep one vendor invoice across POs · section: Error handling*

**Verbatim:**

> S13-R50: Not A Separate Vendor Invoice also reverts the receipt’s effects on its lines: the price set at receipt, the receipt’s share of each job’s Freight line, as in S13-R57, and the job cost. On inventory lines, it restores the part’s Avg Cost and matrix sell price to their values before the receipt. When later receipts or price changes exist for the part, Avg Cost and the matrix sell price are recalculated from the stock cost that remains, as a vendor invoice edit does today, instead of restored.

**Testable behaviours:**

1. It also reverts price, Freight share, job cost; inventory Avg Cost and matrix sell price restored (or recalculated if later receipts exist).

**Screen / labels — quoted in PRD:** — (none quoted)

**Screen / labels — also named:** —

**Data needed:**  *Auto-derived from wording:* a vendor invoice (state as each step needs: unpaid / partly paid / paid; open or closed period; posted or not); an inventory part / inventory PO; freight on the receipt; a pricing matrix (Settings › Pricing).

**"As today" / must-not-change:**
- No "as today" wording in this requirement. (V2 project, Rule 96: anything this requirement is silent about defaults to "must not change".)

**Numbers:** — (no calculation)

**Timing / failure:** — (none stated)

**Unclear / conflicting:**
- None found.

**Cross-refs:** Requirements: S13-R57

---

## Requirement id list

- **S6** (50): S6-R1, S6-R25, S6-R26, S6-R37, S6-R38, S6-R39, S6-R40, S6-R42, S6-R50, S6-R43, S6-R44, S6-R45, S6-R46, S6-R47, S6-R48, S6-R41, S6-R27, S6-R28, S6-R29, S6-R32, S6-R33, S6-R2, S6-R3, S6-R4, S6-R5, S6-R6, S6-R7, S6-R9, S6-R10, S6-R12, S6-R13, S6-R15, S6-R19, S6-R49, S6-R20, S6-R21, S6-R22, S6-R36, S6-N1, S6-N2, S6-E1, S6-E2, S6-E3, S6-E4, S6-E5, S6-E6, S6-E7, S6-E8, S6-E11, S6-R11
- **S7** (16): S7-R4, S7-R5, S7-R8, S7-R19, S7-R9, S7-R17, S7-R10, S7-R18, S7-R12, S7-R13, S7-R14, S7-R16, S7-N4, S7-N5, S7-E1, S7-E3
- **S8** (15): S8-R1, S8-R2, S8-R3, S8-R4, S8-R6, S8-R7, S8-R16, S8-R17, S8-N1, S8-N2, S8-N3, S8-N4, S8-E1, S8-E2, S8-E4
- **S9** (28): S9-R1, S9-R29, S9-R20, S9-R30, S9-R36, S9-R21, S9-R32, S9-R33, S9-R34, S9-R2, S9-R3, S9-R4, S9-R8, S9-R9, S9-R12, S9-R18, S9-R25, S9-R24, S9-R13, S9-R14, S9-R15, S9-N1, S9-N2, S9-N3, S9-E1, S9-E2, S9-E3, S9-E4
- **S10** (18): S10-R1, S10-R17, S10-R2, S10-R3, S10-R25, S10-R26, S10-R18, S10-R4, S10-R6, S10-R19, S10-R7, S10-R10, S10-R16, S10-N1, S10-N2, S10-N3, S10-E1, S10-E2
- **S11** (20): S11-R1, S11-R20, S11-R21, S11-R25, S11-R22, S11-R23, S11-R24, S11-R3, S11-R7, S11-R8, S11-R11, S11-R12, S11-R16, S11-R17, S11-N1, S11-N2, S11-E1, S11-E2, S11-E3, S11-E4
- **S12** (2): S12-R9, S12-R10
- **S13** (65): S13-R1, S13-R2, S13-R3, S13-R51, S13-R4, S13-R72, S13-R5, S13-R6, S13-R37, S13-R39, S13-R45, S13-R40, S13-R7, S13-R8, S13-R9, S13-R12, S13-R14, S13-R15, S13-R16, S13-R61, S13-R64, S13-R60, S13-R17, S13-R18, S13-R41, S13-R42, S13-R47, S13-R48, S13-R23, S13-R53, S13-R55, S13-R58, S13-R56, S13-R62, S13-R67, S13-R63, S13-R68, S13-R57, S13-R71, S13-R69, S13-R59, S13-R65, S13-R66, S13-R28, S13-R70, S13-R31, S13-R54, S13-R52, S13-R32, S13-R33, S13-R34, S13-R35, S13-N1, S13-N2, S13-N3, S13-N5, S13-N4, S13-E2, S13-E4, S13-R10, S13-R11, S13-R19, S13-R44, S13-R49, S13-R50

**Total requirement ids defined in this file: 214** (+ 5 unnumbered error-handling lines, in Stories 7, 8, 9, 10 and 11, quoted in the story context blocks above).

**Regex check** `S[0-9]+-[A-Z]+[0-9]+` over the whole file: 263 distinct matches.
- Defined here (all 214 appear above with a block): yes — every defined id has a block.
- Matches that are only parts of other documents' ids (prefix TP-, FPC-, SM-): FPC-S1-R2, FPC-S2-R1, FPC-S3-R1, FPC-S3-R2, FPC-S6-R1, SM-S9-R2, TP-S10-R1, TP-S11-R10, TP-S11-R9. The bare forms S1-R2, S2-R1, S3-R1, S3-R2, S11-R9, S11-R10 match only because of these prefixes; S6-R1, S9-R2 and S10-R1 also exist here as our own ids.
- References to requirements defined in other parts of the PRD (Stories 1–5 in part 1, 14–19 in part 3; not defined here): S1-R15, S1-R31, S1-R36, S1-R43, S1-R44, S1-R5, S1-R6, S2-R20, S2-R23, S2-R29, S2-R4, S2-R9, S3-R11, S3-R14, S3-R23, S3-R27, S4-R5, S5-R13, S5-R24, S5-R5, S14-R1, S14-R11, S15-R11, S15-R18, S15-R19, S15-R27, S15-R3, S16-R20, S16-R4, S16-R5, S17-R1, S17-R3, S17-R4, S17-R7, S18-R1, S18-R11, S18-R12, S18-R13, S18-R14, S18-R5, S18-R7, S19-R2, S19-R9.
- Story 6–13 ids referenced but not defined in this file: none.
- Numbering gaps (ids not present in v146, presumably removed in earlier versions; no action, listed so a later version that re-adds one is noticed):
  - S6 R: S6-R8, S6-R14, S6-R16, S6-R17, S6-R18, S6-R23, S6-R24, S6-R30, S6-R31, S6-R34, S6-R35
  - S6 E: S6-E9, S6-E10
  - S7 R: S7-R1, S7-R2, S7-R3, S7-R6, S7-R7, S7-R11, S7-R15
  - S7 N: S7-N1, S7-N2, S7-N3
  - S7 E: S7-E2
  - S8 R: S8-R5, S8-R8, S8-R9, S8-R10, S8-R11, S8-R12, S8-R13, S8-R14, S8-R15
  - S8 E: S8-E3
  - S9 R: S9-R5, S9-R6, S9-R7, S9-R10, S9-R11, S9-R16, S9-R17, S9-R19, S9-R22, S9-R23, S9-R26, S9-R27, S9-R28, S9-R31, S9-R35
  - S10 R: S10-R5, S10-R8, S10-R9, S10-R11, S10-R12, S10-R13, S10-R14, S10-R15, S10-R20, S10-R21, S10-R22, S10-R23, S10-R24
  - S11 R: S11-R2, S11-R4, S11-R5, S11-R6, S11-R9, S11-R10, S11-R13, S11-R14, S11-R15, S11-R18, S11-R19
  - S12 R: S12-R1, S12-R2, S12-R3, S12-R4, S12-R5, S12-R6, S12-R7, S12-R8
  - S13 R: S13-R13, S13-R20, S13-R21, S13-R22, S13-R24, S13-R25, S13-R26, S13-R27, S13-R29, S13-R30, S13-R36, S13-R38, S13-R43, S13-R46
  - S13 E: S13-E1, S13-E3

## Open points

Every "Unclear / conflicting" item above, in file order (candidate PO questions for Ammar Mughamis; squad: PO and Receiving).

1. **S6-R1** — The "physical receipt date" is required to stay distinct, but no screen or field showing it is named — where does a tester read it (PO History? Part History? vendor invoice page)?
2. **S6-R25** — Is a Purchase Orders list row's Receive "opened from a PO" (titled "Purchase Order [number]" with the details card) or "every other entry point" (titled "Receive Parts")? The list names it separately from PO detail.
3. **S6-R25** — "Saving or closing it returns staff to that page" conflicts with S6-R10, which sends staff to Vendor Invoices after a PO's final receipt and to Work Orders from the Work Orders list.
4. **S6-R25** — When invoice dates mismatch on the bulk page, do the other invoices on the same page still save?
5. **S6-R25** — The full content of SV-14242's bulk receive page update is outside this PRD (separate ticket).
6. **S6-R25** — The vendor-switch confirm text is in §8 (PRD part 3).
7. **S6-R26** — The example line covers a work order only; what does the line read for an Inventory line or a part sale (e.g. "Inventory · PO I2-2001", "P2-1062 · PO P2-1062")?
8. **S6-R26** — Sell is listed as a column, but S6-R29 hides Sell on inventory lines and from staff without See Financial Data: is the column hidden or blank in those cases?
9. **S6-R37** — The part-number/description locks are in S14-R1 (PRD part 3).
10. **S6-R37** — Is an inventory line's existing part number editable, or only a missing one?
11. **S6-R37** — Does changing Vendor need a permission (S6-R2 has entry-point rules for a missing vendor; this says "as on today's PO receive page")?
12. **S6-R38** — Which invalid date entries count as "not MM/DD/YYYY" (e.g. 2/3/2026 without leading zeros)?
13. **S6-R39** — On inventory lines S6-R29 shows no Sell, and S9-R32 prices them from the matrix without a prompt: does the bulk page show a sell price on inventory lines?
14. **S6-R42** — Quick Receive receives parts with no PO; S7-R4 says an unordered part "isn't received". Confirm Quick Receive is the deliberate exception.
15. **S6-R44** — For staff without See Financial Data, + Add Freight and + Record Carrier Invoice are hidden (S10-R17): where does + Add Part sit then?
16. **S6-R46** — S6-R38's tooltip list has no texts for line-level gaps (part number, description, quantity, destination, Sell Price, negative amounts). What do those tooltips say?
17. **S6-R47** — The History wording for "Quick Receive created it" is not given.
18. **S6-R47** — When the job already has a PO for a different vendor, does the part join it as a new vendor order (S3-R11)?
19. **S6-R41** — Is this the same note as the Vendor Invoices list's Note column (S13-R55)?
20. **S6-R27** — Quick Receive opens with the cursor in Vendor (S6-R43) — exception to this rule, confirm.
21. **S6-R28** — Is the vendor tax worked out on parts only, or also on freight and vendor charges ("as today")?
22. **S6-R28** — S6-R19 limits changing Tax to staff with See Financial Data and Create & Edit; this rule names no permission.
23. **S6-R29** — Staff with See Financial Data who can't edit the job part: is Sell visible but locked?
24. **S6-R32** — When the parent part is ticked, is the environmental-fee row ticked with it automatically?
25. **S6-R3** — How is "a single supplier line serves a work order and stock" created in the UI? (S7-R10 setup not described.)
26. **S6-R4** — On the bulk receive page, which bin gets a multi-bin part's quantity (default bin?)
27. **S6-R5** — Which screen holds this search (a search field on Receive Parts is not named elsewhere)?
28. **S6-R6** — What message or tooltip shows while a match is unpicked?
29. **S6-R9** — "On an open vendor invoice" — does the over-quantity warning appear only on Continue Receiving, or on every receipt?
30. **S6-R9** — After confirming, does Qty Ordered on the PO change?
31. **S6-R10** — Conflicts with S6-R25 ("Saving or closing it returns staff to that page").
32. **S6-R10** — Posting-failure route is in S18-R7 (PRD part 3).
33. **S6-R15** — Receive is "offered even with no lines", but parts are added only on PO detail, not in Receive Parts: what does Receive Parts show for a PO with no lines?
34. **S6-R22** — What happens on a 6th decimal (rejected or rounded)? Do Edit Vendor Invoice and the vendor invoice page also show 5 decimals?
35. **S6-E2** — How a tester triggers the mismatch is not described.
36. **S6-E5** — "Authorized receiver" — which permission allows adding a part to a placed PO?
37. **S6-R11** — How a manual tester forces a save failure or an availability change (likely two browser sessions or an automation hold).
38. **S7-R4** — Quick Receive (S6-R42) receives parts with no PO; confirm it is not in conflict with "An unordered or wrong part ... isn't received".
39. **S7-R5** — Not checkable by hand beyond the absence of a keep action; process rule only.
40. **S7-R8** — Breadcrumb wording is in S15-R27 (PRD part 3).
41. **S7-R9** — Where on screen does the credit name its vendor invoice and line?
42. **S7-R10** — Which screen performs a job-assignment correction is not named in this part.
43. **S7-N5** — Process rule; nothing is entered in ShopView, so only the absence can be checked.
44. **S8-R6** — How does staff mark a $0.00 as vendor-confirmed rather than unknown (see S13-R28 "entered or confirmed")?
45. **S8-R17** — Require Ordering Parts now applying to part sales is a change from today; it is a "must change" item, not an invariant.
46. **S8-N3** — Not a UI step by itself; check that the received cost is only what staff enter.
47. **S9-R1** — "Half a cent rounding up" here vs "half away from zero" in S6-R13 / S9-R34 — same for positive amounts; confirm there is one rounding rule.
48. **S9-R1** — Tiered Pricing (TP-S11-R9) changes this after its release — another document.
49. **S9-R30** — A $0.00 cost is treated as "no cost yet" here, but S8-R6 / S9-R20 treat a vendor-confirmed $0.00 as a real cost that keeps its price. Which applies on an invoiced work order?
50. **S9-R30** — "today's message" text is in §8 (PRD part 3).
51. **S9-R21** — Depends on Internal Work Orders (SV-11665), not yet released; cases would be held until then.
52. **S9-R32** — The Avg Cost recalculation formula for "units still in stock" after a blank-cost receipt is not given.
53. **S9-R2** — After Tiered Pricing's release (TP-S10-R1, TP-S11-R9) the rules change — another document.
54. **S9-R3** — Which reports are "job cost, part cost and margin reports" is not listed.
55. **S9-R8** — On which screens exactly (work order Finance tab? reports?)
56. **S9-R12** — The Avg Cost formula is "as a vendor invoice-line cost edit does today".
57. **S9-R25** — "Most recent" — by invoice date or by date saved?
58. **S9-R13** — Discard confirmation text is in §8 (PRD part 3); Fiscal Period Closure (FPC-S2-R1) is another document.
59. **S10-R1** — "Cancel or X removes it" on a reopened box: does Cancel delete the freight already added, or only discard the edit?
60. **S10-R3** — Does the carrier invoice stay if the parts receipt is then cancelled?
61. **S10-R6** — The base share rounding is not stated: $20.00 ÷ 3 rounds to $6.67 × 3 = $20.01 (first line $6.66) or truncates to $6.66 × 3 = $19.98 (first line $6.68)? "Takes it" for a cent over vs short needs a worked example.
62. **S10-R6** — Is "the receiving table's order" the order parts were added on the PO or the order shown on screen (ticked lines first from Tasks, S6-R1)?
63. **S10-R16** — Posting is seen in QuickBooks / Accounting Hub, not in ShopView.
64. **S11-R1** — With Don't split there is no way to charge freight to customers — confirm intended.
65. **S11-R20** — A job can be uneditable for reasons other than being invoiced (e.g. Complete, closed): what message then?
66. **S11-R21** — Several surfaces (Open API, IBS batch, Customer Invoice Export) are not reachable by a manual tester in the UI.
67. **S11-R22** — The disabled tooltip text is in §8 (PRD part 3).
68. **S11-R24** — Is the part-sale Freight line taxable like a work order's (S11-R21 speaks of the work order's rate)?
69. **S11-R17** — The flag's text in the deletion message is not given.
70. **S12-R10** — A work order can have several POs (S13-R8, reassigned lines): which PO does the link open?
71. **S13-R51** — The Accept Delivery URL must be known to the tester.
72. **S13-R4** — The receipt's typed invoice date is silently dropped when added to a saved invoice, while S6-R25 blocks mismatched dates on the bulk page. Confirm.
73. **S13-R72** — S13-R61 says "the S13-R4 check runs against the new vendor" when editing; S13-R4 asks to add, while this says blocked. Which happens on edit?
74. **S13-R72** — Open API rejection is not testable manually.
75. **S13-R6** — Canadian Purchase Tax (PD-1) is another document.
76. **S13-R15** — Lowest-PO order is S19-R2 (PRD part 3).
77. **S13-R16** — Very long requirement mixing unpaid and paid rules; Accounting Hub "Edit Bill" exclusion; S13-R16 message (§8) in part 3.
78. **S13-R64** — Needs a QuickBooks sandbox; message in §8.
79. **S13-R67** — Alert text in §8 (PRD part 3).
80. **S13-R57** — "Total Qty can go below zero, as in S13-N4" and S13-N4 says "as today" — today there is no deletion; what is "as today" here?
81. **S13-R66** — Depends on Internal Work Orders (SV-11665), not released.
82. **S13-R28** — How does a tester tell an unconfirmed $0.00 from a confirmed one?
