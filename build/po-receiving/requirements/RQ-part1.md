# RQ-part1 — Requirements extract: header, sections 1–6, Stories 1–5

## 1. Header

| Field | Value |
| --- | --- |
| Feature / squad | Fast, Flexible Purchase Orders and Receiving — "PO and Receiving" (Jira epic SV-13714; PRD-27) |
| Source | Confluence page 943128585, **version 146**, "Draft v1.3", 20 Dec 2026, owner Ammar Mughamis |
| File read | `build/po-receiving/sources/split/PRD-part1-header-to-story5.md` (105,296 characters, 495 lines) |
| Character ranges read | 0–20,000 · 20,000–40,000 · 40,000–60,000 · 60,000–80,000 · 80,000–105,296 (end) |
| Coverage | **100% read** (every character 0–105,296) |
| Read on | 2026-12-21 |
| Extract method | Verbatim blocks below were copied **programmatically** from the source file (each requirement bullet and its indented sub-bullets), so the quote is byte-identical to the source, including its markdown escapes such as `\[N\]`. Analysis fields are our plain-word notes, never a replacement for the quote. |
| Requirement ids defined in this file | **179** (Story 1: 57 · Story 2: 33 · Story 3: 33 · Story 4: 22 · Story 5: 34) |

Field legend for each id: **Verbatim** (the source text) · **Testable behaviours** · **Screen / labels** (quoted on-screen text found in the requirement is listed automatically, then our additions) · **Data needed** · **"As today" / must-not-change** (sentences in the requirement that mention today/existing/unchanged, auto-extracted verbatim, plus notes) · **Timing / failure** · **Unclear / conflicting** · **Cross-refs**.

## 2. Context (header and sections 1–6)

### Document facts (header)
- Epic SV-13714; PRD project item PRD-27. Owner: Ammar Mughamis. Status (verbatim): "Draft v1.3. Fabian approved the design in the December 18 review, and the Quick Receive changes on December 20. Engineering handoff is pending."
- Design: "V2 Purchase Orders and Receiving working design" — claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, "master prototype Main v2.99z31, version 1797792174-b3a8, December 20, matching PRD Draft v1.3". Design authority: Fabian Bonjean and Mathieu Lachapelle (Mat).
- Story Jira tickets in this file: Story 1 SV-13715 · Story 2 SV-13716 · Story 3 SV-6941 · Story 4 SV-13717 · Story 5 SV-13718.

### Screens and navigation names (as written in the PRD)
- **Parts › Supply Chain › Tasks** (new). Tabs: Requested, Auth To Order, Inventory, Receive. Toolbar: Search; Group By; Assignee; Drafts; Quick Receive; Add Part; ⋮ (Audit Log).
- **Purchase Orders** list (row Receive button, row ⋮ with Add Part and History, ⋮ right of New PO with Audit Log, Receive Selected), **PO detail** (⋮ with Expand All Rows, Collapse All Rows, Delete PO; Add Part; Order; Phoned in at; Order Details Complete; Remove Item; Cancel; Undo Placement; Discard Draft), **New PO** = today's "New Purchase Order" modal (Save & Close, Save as Draft, Destination box), **Drafts** modal (on Tasks only).
- **Receive Parts** (refreshed receive screen, a modal over the starting page), **Quick Receive** (Tasks and Inventory page), bulk receive page (Receive Selected from Purchase Orders list; SV-14242).
- **Vendor Invoices** list (Status column, Needs Export Review badge and filter, row ⋮: Continue Receiving, Edit Vendor Invoice, Confirm Correction, Discard Correction, Delete Vendor Invoice), vendor invoice page (one Edit Vendor Invoice button), Returns › Credits.
- **Settings › Work Orders**, Parts section: "Alternate purchase order numbering" switch below today's three Parts switches (four Parts settings, boards 19.1–19.12).
- Existing settings that drive behaviour: **Require Ordering Parts**, **Require Picking Inventory Parts**, **Require Receiving Parts Before Completion**; permission **Receive Later**.
- Permissions named: Vendor and order management › View / Create & Edit / Delete; Part Library and Inventory › View / Create & Edit; See Financial Data; Work order lines › Create & Edit; Settings › App Settings.

### Terminology (§5, verbatim)
- "Use **vendor** for the business the client buys from on every PRD-27 staff screen, including labels, actions, settings, help text and warnings."
- "**PO number** is the client’s purchasing reference. **Vendor invoice number** identifies the vendor’s document. **Printed total** is the total printed on the vendor’s document. **This location’s share** is the part of a shared invoice’s printed total that one location records (S13-R37). **Vendor invoice** is the payable recorded from it."
- "**Vendor order** is one vendor’s order under a PO: its vendor, its lines, its placement state and its delivery state. A work-order or part-sale PO can hold several vendor orders. An inventory PO has one vendor."
- "**Receive** is the Tasks tab for parts waiting on a vendor receipt. Such a part has today’s work-order part status **Awaiting**, which keeps that label on the work order, and its PO shows **Ordered** or **Partial Delivery**, as today. A PO with nothing ordered yet shows **Draft**; it becomes **Ordered** when placed. Today every PO is Ordered when saved. **Receive Later** is the existing permissioned customer-invoicing exception. Using it leaves the supplier receipt outstanding."
- "**Inventory** is the parts kept in stock at a location."
- "**Posted** means the client’s accounting system (QuickBooks or Accounting Hub) has accepted the vendor invoice. For a client with no accounting connection, a vendor invoice counts as posted when it is saved with no hold under S13-R23."
- "**Price override** is a change from the applicable matrix selling price. A supplier cost discrepancy or genuinely missing cost is a separate financial issue."

### Key decisions (§4, verbatim)
- "**One PO per work order, and one order per vendor call.** Part sales and stock keep their own POs, and staff record one vendor's order across them (Stories 2–5). *Reason:* one call to a vendor shouldn't mean building several POs, and each part must still land on its own job."
- "**One vendor invoice is one vendor invoice.** Staff receive across the POs it covers, and it exports once under the vendor's own invoice number, per location (Stories 6, 13 and 17). *Reason:* today one invoice becomes several vendor invoices that staff reconcile by hand or renumber with -1, -2."

### Assumptions (§6, verbatim highlights)
- "The master prototype is the design of record; the flow boards illustrate it. The design uses the Shopview Design System: its components, Lucide icons and the Inter font."
- "The feature targets the first release of 2027. Coding starts in December 2026."
- "QA tests the feature on staging before release. There is no client pilot. The feature releases to every client on the same day, with no feature flag. “Release day” in this PRD means that date. Before release, clients connected to Accounting Hub or QuickBooks are told to set a Freight account, because a vendor invoice with freight is held from export until they do (S18-R5, S18-R12)."

### Feature overview facts a tester needs (§2, verbatim where it states behaviour)
- PO numbering: "For work-order purchasing, the PO number defaults to the work-order number. Use one PO per work order under either numbering setting." "Apply the setting in effect when the PO number is first assigned, even on an already open work order. Existing assigned PO numbers stay intact."
- Receiving: "Receiving uses the existing receive screen, refreshed, which opens as a modal over the page where staff started." "Short quantities remain on their original PO." "As today, an outstanding vendor receipt doesn’t stop Create Invoice once the sale is Complete. An invoiced or paid part sale can still receive its outstanding parts (S9-R36)."
- Multi-PO invoice: "When the same vendor supplies parts for several POs on one invoice, staff select the covered parts and enter the invoice once. The completed vendor invoice is saved once and retains each original PO and part destination." "Receive itself doesn’t add parts or create POs, apart from the new inventory PO a wrong-vendor correction needs (S13-R60)."
- Duplicate number: "The vendor invoice number belongs to its vendor. If that vendor and invoice number already exist at the same location, ShopView asks before adding the receipt to the saved vendor invoice." "Two different vendors can use the same invoice number."
- Freight: "Staff choose once per receipt: split evenly across the part lines (the default) or don’t split." "Either way, the whole charge posts to the Freight account" "A **Charge freight to customers** checkbox, off by default, adds each covered work order’s share to its one Freight line." "A line’s freight share doesn’t change its cost, job cost, inventory value or Avg Cost."
- Reports: "Reports keep today’s layouts. They read the new costs, freight shares and vendor invoices the same way they read today’s, except that A/P Aging and A/P Unpaid Invoices leave out unposted held vendor invoices (S13-R31)."
- Out of scope (verbatim): "A general-purpose PO that combines multiple work orders for ordering, a separate arrival or invoice-to-come workflow, and automated supplier quoting and ordering are outside this release. Existing exclusions for mobile receiving, [invoice scanning (SV-5385)](https://shopview.atlassian.net/browse/SV-5385) and receipt reversal continue to apply." Plus: vendor discount pricing, unattended replenishment, donor-vehicle/assembly leftovers, kit splitting, pushed arrival alerts, manual PO-number editing, automatic catalog lookup, automatic PO email (SV-13605), customer on inventory PO (SV-13367), editing a core charge after receipt (SV-13423), overriding average cost (SV-5116, SV-13092), drop-shipping, PowerTools requests #584, #355, #347, #395, #162/#86, #562. "Inventory count corrections and existing Returns keep their current routes."
- Planned later (not this release): linking receipts from two locations to one vendor invoice (V2; S13-R37); Parts setting to type vendor invoice total before Receive (S6-R19).

### "Changes from today" (§2) — the V2 delta list (each is a change; everything else is 'must not change')
Verbatim items that touch Stories 1–5 (others belong to Stories 6–19 and are recorded for the invariant set):
- "A line added with Add Part is Draft, even on a placed PO, until staff order it (S2-R4). On a PO flagged Parts Missing it shows as Ordered (S2-R29). Today it is placed with the PO."
- "With Require Ordering Parts off, approval still moves blank-vendor parts to the Receive tab (S4-R1)."
- "On the Purchase Orders list, Receive stays a visible button on each row, and a row ⋮ holds Add Part and History where each applies (S6-R25, S2-R4, S15-R19). Today the row has a Receive button in an unlabelled column and no ⋮."
- "Deleting a whole PO from PO detail ⋮ › Delete PO is new. It uses the right that removes a PO line today, Vendor and order management › Delete. It is a plain confirmation, recorded in the PO’s History (S5-R13, S16-R19)."
- "Cancel asks whether the job still needs the cancelled quantity (S5-R6). Today a short receipt asks for the Delivery status, and Fulfilled writes the shortfall off and closes the PO. Neither Receive Parts nor the bulk receive page asks it (S5-R5). Deleting a partly received PO line offers Cancel, on work-order, part-sale and inventory POs alike (S5-R23). Today a work-order PO line with anything received can’t be removed, while an inventory PO line can be removed even when received, unless it is the PO’s last line and a vendor invoice points to the PO."
- "On a Complete, invoiced, paid or closed job, a quantity cancelled with Cancel shows on the Auth To Order tab and Order places it; on an invoiced, paid or closed job, receiving it changes the part’s cost only (S5-R24). Today Order is refused on a Complete, invoiced, paid or closed work order."
- "Each part records an assignee: the staff member who last acted on it, from their login (S1-R22). Staff filter Tasks by it with the Assignee filter (S1-R33). Today parts have no assignee."
- "New PO can save a Draft PO with no vendor or parts. Today Save & Close needs a vendor and at least one part (S3-R14, S3-R15)."
- "Parts › Supply Chain › Tasks is new (S1-R1). Tasks’ Inventory tab lists parts at or below Min by vendor, with a suggested order quantity, and orders them (S2-R9, S2-R20). Today ShopView has no reorder list. Inventory’s Under-supplied filter is unchanged." (also S1-R45, S1-R10, S1-R33, S1-R42)
- "Overdue pill on parts still waiting more than 10 days after their clock starts (S1-R7). Today there is no overdue flag. POs open on release day show on the Receive tab like any PO; their Overdue clock starts on release day (S15-R5, S15-R10)."
- "Moving an ordered part to another job keeps it on its original PO. Today it moves to the new job’s PO (S7-R18)."
- "Supply Chain shows in the Parts menu for staff with Part Library and Inventory › View as well. Today it needs Vendor and order management › View (S16-R11)."
- "With Require Ordering Parts off, a part sale’s vendor parts skip Order, as work-order parts do. Today the setting applies only to work orders (S8-R17)."
- Other change items (verbatim list in source lines 67–122) reference S6, S7, S9, S10, S11, S13, S14, S15, S16, S17, S18, S19 — to be covered by the part files for those stories.

### Business case / success measures (not directly testable; context)
- Primary metric: share of receiving locations that renumber/split a vendor invoice (baseline 218 of 563, 39%). Leading signal: locations receiving one invoice across POs (baseline 0). Guardrail: vendor invoices not posted within 7 days must not rise. Retro check on bulk receive page usage. Measured in FoxyDB — no manual test case.


## 3. Requirements by id (Stories 1–5)

---

## Story 1: Gather and follow parts needs

> As a parts person, I want to see purchasing needs and delivery follow-up together so I can gather an order without opening every job.

- Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Tasks; boards 1.1–1.6 (1.1 the bar, 1.4 Overdue flag and Undo Placement from the bar), 1.9 and 1.10 Requested sell price; 1.16 to 1.24 Add Part, 1.11 Tasks as it opens, 1.12 and 1.13 Inventory tab, 1.27–1.30 + Add Part on a No Parts Yet PO, 1.31 a moved line highlighted, 1.32 and 1.37 PO Created, 1.33 and 1.34 Receive tab edits and one vendor at a time, 1.35 and 1.36 unsaved edits, 1.38 and 1.39 the Assignee filter, 9.2 PO detail.
- Jira: [SV-13715](https://shopview.atlassian.net/browse/SV-13715)
- Form factor: Desktop-first Tasks workspace.
- Phone: later, because ordering, receiving and vendor invoices are done at a desk today; the narrow Tasks layout follows Branko’s redesign.
- Prerequisites (verbatim): The active location is selected. Existing entry-point and financial-visibility rules apply as in Story 16. Master-page entry follows S16-R11; part-reference and history access follow S16-R12/R13.

### S1-R1
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R1: The Tasks workspace brings together work-order, part-sale and inventory purchasing needs for the active location. The Parts navigation keeps the parts catalog label “Part Library”, as today. Tasks sits under Supply Chain in the Parts left navigation. Tasks groups parts by work order when it opens. Staff switch to grouping by vendor with Group By (S1-R45).

**Testable behaviours:**
1. Open the Parts left navigation: a Supply Chain group holds Tasks.
2. The parts catalog entry still reads “Part Library”.
3. Open Tasks with parts from a work order, a part sale and an inventory need at the active location: all three kinds are listed.
4. Tasks opens grouped by work order; switch Group By to Vendor and the parts regroup by vendor.
5. Parts from another location are not listed.

**Screen / labels:** quoted in requirement: “Part Library” — labels: Parts › Supply Chain › Tasks; “Part Library”; Group By

**Data needed:** Two locations; at the active one: a work order with an approved vendor part, an authorized part sale with a vendor part, an Under-supplied inventory part; user with access to Supply Chain (S16-R11).

**"As today" / must-not-change:** source sentences (auto-split): «The Parts navigation keeps the parts catalog label “Part Library”, as today.» — note: Parts catalog label “Part Library” unchanged.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R45

### S1-R45
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R45: Group By sets the grouping. It is a filter chip in the Tasks toolbar (S1-R36), like the filters on today’s Work Orders list. It reads “Group By: Work Order” or “Group By: Vendor” and opens a menu with Work Order and Vendor, in that order. It shows on the Requested, Auth To Order and Receive tabs; the Inventory tab always groups by vendor (S1-R18). Tasks opens on Work Order; staff choose Vendor to see one vendor’s parts together. Picking a choice closes the menu. The choice stays while staff switch tabs. With Vendor chosen, the chip shows an X on hover, which returns it to Work Order.

**Testable behaviours:**
1. The Group By chip sits in the Tasks toolbar and reads “Group By: Work Order” when Tasks opens.
2. Click it: a menu lists Work Order then Vendor.
3. Pick Vendor: the menu closes and the chip reads “Group By: Vendor”.
4. Switch from Requested to Auth To Order to Receive: Vendor grouping stays.
5. Open the Inventory tab: no Group By chip; parts are grouped by vendor.
6. With Vendor chosen, hover the chip: an X shows; click it: grouping returns to Work Order.
7. With Work Order chosen, hover: no X.

**Screen / labels:** quoted in requirement: “Group By: Work Order” · “Group By: Vendor” — labels: “Group By: Work Order”, “Group By: Vendor”; menu items Work Order, Vendor

**Data needed:** Parts on Requested, Auth To Order and Receive tabs from at least two vendors and two work orders.

**"As today" / must-not-change:** source sentences (auto-split): «It is a filter chip in the Tasks toolbar (S1-R36), like the filters on today’s Work Orders list.» — note: Chip styled like the filters on today’s Work Orders list.

**Timing / failure:** none stated

**Unclear / conflicting:** Does the Group By choice persist after leaving Tasks from the menu and coming back (S1-R18 keeps it only on Back/return, not from the menu)?

**Cross-refs:** S1-R36, S1-R18

### S1-R46
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R46: On every Tasks tab the Description column sits right after Part Number.

**Testable behaviours:**
1. On each of the four tabs, Description is the column immediately right of Part Number.

**Screen / labels:** labels: Part Number, Description

**Data needed:** At least one part on each tab.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-R47
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R47: Every Tasks tab has a PO column right after Vendor. It shows the part’s PO number once it has one, and a dash before that.

**Testable behaviours:**
1. On each tab, a PO column is immediately right of Vendor.
2. A part already on a PO shows that PO number; a part with no PO yet shows a dash.

**Screen / labels:** labels: Vendor, PO; dash

**Data needed:** A part with a PO (e.g. ordered part on Receive) and one with none (e.g. a Requested part, an Inventory reorder).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Inventory tab parts are not yet ordered, so PO is presumably always a dash there; confirm what shows for a part whose PO is a Draft (S2-R4 Draft lines count in On draft PO).

**Cross-refs:** none

### S1-R41
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R41: A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day. It shows nowhere else on Tasks.

**Testable behaviours:**
1. On release day, a blue New pill shows next to Tasks in the Parts left navigation.
2. No New pill shows anywhere on the Tasks page itself.
3. After one working week from release day the pill no longer shows.

**Screen / labels:** labels: New (blue pill)

**Data needed:** Release day date known; ability to check across days.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** “One working week” is not defined (5 business days? 7 calendar days? which time zone?). Not checkable on staging before release day.

**Cross-refs:** none

### S1-R42
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R42: The Tasks page has a ⋮ menu with Audit Log at the right end of the toolbar, after Add Part (S1-R36). It opens the Purchase Orders Audit Log (S15-R23), listing actions taken on Tasks, including changes to POs.

**Testable behaviours:**
1. The Tasks toolbar ends with a ⋮ menu after Add Part.
2. Open it: it holds Audit Log only.
3. Choose Audit Log: the Purchase Orders Audit Log opens.
4. Make an action on Tasks (e.g. Order, row Save): it is listed there, including the PO change.

**Screen / labels:** labels: ⋮, Audit Log

**Data needed:** A Tasks action performed by the tester beforehand.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Does Audit Log open as a page or modal, and is it filtered to Tasks actions or the whole Purchase Orders log (S15-R23 governs)?

**Cross-refs:** S1-R36, S15-R23

### S1-R2
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R2: Show four tabs in the Tasks workspace, in this order: Requested, Auth To Order, Inventory and Receive. Tasks opens on Requested. With Require Ordering Parts off, the Auth To Order tab is hidden (S1-R15), leaving Requested, Inventory and Receive. An order recorded from the workspace or work order moves the affected parts to the Receive tab in both places.

**Testable behaviours:**
1. With Require Ordering Parts on, Tasks shows four tabs in order: Requested, Auth To Order, Inventory, Receive, and opens on Requested.
2. With Require Ordering Parts off, only Requested, Inventory and Receive show.
3. Order a part from Tasks: it moves to Receive on Tasks and shows Awaiting on the work order.
4. Order a part from the work order: it moves to the Receive tab on Tasks too.

**Screen / labels:** labels: Requested, Auth To Order, Inventory, Receive

**Data needed:** Require Ordering Parts on and off (Settings); a work order with an orderable approved vendor part.

**"As today" / must-not-change:** note: Follows the client’s existing Require Ordering Parts setting.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R15

### S1-R29
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R29: Each part shows on one tab, from its status today:
>     - Inventory: an Under-supplied tracked inventory part (S2-R20).
>     - Requested: a vendor part on a work-order line still awaiting approval that is Requested: it lacks a description, a quantity or a sell price (S1-R17).
>     - Auth To Order: a part on an approved work-order line or an authorized part sale, with or without a cost (S1-R20). With Require Ordering Parts off, these parts are on the Receive tab instead (S1-R15).
>     - Receive: ordered (Awaiting), until it is received. A part whose PO line is placed stays here until it is received or its placement is undone or cancelled, even if its line is no longer approved. On the work order it shows Awaiting with Receive while its PO line is placed.
>     - A Quoted part on a line still awaiting approval is not on Tasks until the line is approved.
>     - An In Stock part is not on Tasks. Staff pick it from the work order. The Requested and Auth To Order tabs list parts on estimates and on work orders and part sales that aren’t invoiced or paid, and a part that comes off its PO after its work order or part sale is invoiced, paid or closed (S5-R24). The Receive tab lists every ordered part until it is received, undone or cancelled, whatever the work order’s status. Estimate rows show the estimate’s number as work-order rows do, with no extra marker.

**Testable behaviours:**
1. An Under-supplied tracked inventory part shows only on Inventory.
2. A vendor part on an unapproved line missing description, quantity or sell price shows on Requested.
3. A part on an approved line or authorized part sale shows on Auth To Order, with or without a cost (setting on).
4. With the setting off, the same part shows on Receive instead.
5. An ordered part shows on Receive until received, undone or cancelled, even after its line is unapproved; the work order shows Awaiting with Receive.
6. A Quoted part on an unapproved line is not on Tasks.
7. An In Stock part is not on Tasks.
8. Parts on an estimate show on Requested/Auth To Order with the estimate number, no extra marker.
9. Parts on invoiced or paid jobs are not on Requested/Auth To Order, except one that came off its PO after invoicing (S5-R24).
10. An ordered part on an invoiced/paid/closed job still shows on Receive.

**Screen / labels:** labels: Awaiting, Receive; tab names

**Data needed:** Work order with lines in each state (Requested, Quoted, approved, ordered, In Stock); an estimate; an invoiced job with an ordered part; an Under-supplied inventory part; Require Ordering Parts on and off.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R29: Each part shows on one tab, from its status today:     - Inventory: an Under-supplied tracked inventory part (S2-R20).» — note: Tab placement is “from its status today”; Awaiting label on the work order kept.

**Timing / failure:** none stated

**Unclear / conflicting:** How can an estimate’s part be on Auth To Order (estimate lines are not approved work-order lines)? Which estimate parts show on which tab? “A part whose PO line is placed stays here … even if its line is no longer approved” — how can an approved line become unapproved today?

**Cross-refs:** S2-R20, S1-R17, S1-R20, S1-R15, S5-R24

### S1-R3
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R3: Every part line identifies its work order, part sale or Inventory destination. Show Vendor Missing where there is no vendor. A separately reserved empty PO remains visible by its assigned reference. On a row, the work-order or part-sale number links to that record for staff who can open it (S16-R11); for others it is plain text.

**Testable behaviours:**
1. Each row shows its work order, part sale or Inventory destination.
2. A row with no vendor shows Vendor Missing.
3. A reserved empty PO stays visible by its PO number.
4. With permission to open work orders, the work-order/part-sale number is a link opening the record; without it, plain text.

**Screen / labels:** labels: Vendor Missing

**Data needed:** A vendorless part; a reserved empty PO (Save as Draft with no lines); a user without work-order access (S16-R11).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Where on Tasks does a separately reserved empty PO show (Drafts modal per S3-R15, or a No Parts Yet group per S1-R49 only when placed)?

**Cross-refs:** S16-R11

### S1-R4
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R4: Staff find purchasing needs with Search, which matches part number, description, vendor, PO number, work-order or part-sale number and customer, without losing deliberate selection. Inventory needs are on the Inventory tab (S2-R20).

**Testable behaviours:**
1. Search by part number, description, vendor, PO number, work-order/part-sale number and customer name: matching parts show.
2. Tick a part, then search: the tick is kept.

**Screen / labels:** labels: Search

**Data needed:** Parts with distinct values in each searched field.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Partial or exact match? Case sensitivity? Does Search on Inventory tab also match (inventory parts have no customer/work order)?

**Cross-refs:** S2-R20

### S1-R5
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R5: A PO flagged Parts Missing (S4-R13) is listed in Drafts on Tasks (S3-R15, S4-R16). After authorized staff use Receive Later, Tasks shows the part on the Receive tab with the Awaiting Vendor Invoice label until receiving is complete.

**Testable behaviours:**
1. Flag a PO Parts Missing (Order on PO detail with no lines): it is listed in the Drafts modal on Tasks.
2. After authorized staff use Receive Later, the part shows on Receive labelled Awaiting Vendor Invoice until receiving is complete.

**Screen / labels:** labels: Drafts, Parts Missing, Awaiting Vendor Invoice

**Data needed:** A Draft PO with vendor and no lines; a service work order with a vendor part; user with Receive Later permission.

**"As today" / must-not-change:** note: Receive Later is the existing permissioned exception.

**Timing / failure:** none stated

**Unclear / conflicting:** Where is the Awaiting Vendor Invoice label shown on the row (Status column?)

**Cross-refs:** S4-R13, S3-R15, S4-R16

### S1-R6
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R6: The Receive tab shows the remaining quantities and original POs. A partly received part shows how many are still to come in the Status column, for example “1 remaining”, with the tooltip “1 of 2 received” (S1-R39). ShopView doesn’t record an ETA for parts.

**Testable behaviours:**
1. On Receive, a part shows remaining quantity and its original PO.
2. Receive 1 of 2: Status shows “1 remaining”; hover shows “1 of 2 received”.
3. No ETA shows for any part.

**Screen / labels:** quoted in requirement: “1 remaining” · “1 of 2 received” — labels: Status, “1 remaining”, “1 of 2 received”

**Data needed:** An ordered part with quantity 2 on a placed PO; receive 1.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R39

### S1-R49
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R49: On the Receive tab, a placed PO with no lines shows as its own group, open, labelled with its PO number and “No Parts Yet”. A + Add Part link under it opens the add-part row (S1-R48) for that PO and its vendor, with Destination empty, so staff choose one (S3-R23).

**Testable behaviours:**
1. On Receive, a placed PO with no lines shows as its own open group labelled with its PO number and “No Parts Yet”.
2. Click + Add Part under it: the add-part row opens with that PO and its vendor, Destination empty.

**Screen / labels:** quoted in requirement: “No Parts Yet” — labels: “No Parts Yet”, + Add Part, Destination

**Data needed:** A placed PO with no lines (Draft PO with vendor, then Order on PO detail).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** S3-R23 says Destination starts as Inventory on New PO and PO detail Add Part, but here it is empty; confirm. Does the group show in Vendor grouping too?

**Cross-refs:** S1-R48, S3-R23

### S1-R7
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R7: A part still waiting to be received more than 10 calendar days after its clock starts, counted in the location’s time zone, is flagged with an Overdue pill on its Tasks row and PO detail line. It flags again every further 10 days. The pill reads “Overdue 10 days” when first flagged, then “Overdue 20 days”, and so on. For a PO open on release day, the clock starts on release day (S15-R10). With Require Ordering Parts on, start the clock when staff record the actual vendor order; approval, automatic PO creation and vendor selection alone do not start it. With the setting off, approval, or a part sale’s authorization, starts the clock (S4-R1). For example, a hose approved Nov 1 is flagged Nov 12 if it hasn’t arrived. A partial receipt keeps the original order date. Flag only the quantity still due and clear its flag on arrival or vendor-confirmed cancellation.

**Testable behaviours:**
1. Setting on: a part ordered on day D and not received shows “Overdue 10 days” on its Tasks row and PO detail line from D+11.
2. At D+21 the pill reads “Overdue 20 days”.
3. Setting on: approval, automatic PO creation or picking a vendor do not start the clock.
4. Setting off: approval / part-sale authorization starts the clock (hose approved Nov 1 flagged Nov 12).
5. Partial receipt: clock keeps the original order date; only the remaining quantity is flagged.
6. Receive the rest or cancel it: the pill clears.
7. A PO open on release day: clock starts on release day.
8. Days counted in the location’s time zone.

**Screen / labels:** quoted in requirement: “Overdue 10 days” · “Overdue 20 days” — labels: “Overdue 10 days”, “Overdue 20 days”

**Data needed:** Parts ordered 11+ and 21+ days ago (needs back-dated data on staging, Rule 151); location time zone set; Require Ordering Parts on and off.

**"As today" / must-not-change:** none stated

**Timing / failure:** Time-boundary: exact day the pill appears; location vs browser time zone.

**Unclear / conflicting:** Back-dated orders cannot be made through the UI; needs staging data. “vendor-confirmed cancellation” — is that Cancel (S5-R5)? On a partly received row, does the pill describe only the remaining quantity?

**Cross-refs:** S15-R10, S4-R1

### S1-R9
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R9: Show 50 rows per page with search and navigation to further results. In Tasks, each work-order group or vendor group counts as one row in its respective view. The Vendor Missing group counts as one row in the vendor view. Expanding a group shows all its parts that match the selected tab and active filters on that same page.

**Testable behaviours:**
1. With 51+ groups, page 1 shows 50 groups and navigation to the next page.
2. Each work-order or vendor group counts as one row; Vendor Missing counts as one in vendor view.
3. Expanding a group shows all its matching parts on the same page.

**Screen / labels:** labels: page navigation

**Data needed:** 51+ work orders with Tasks parts (bulk data, staging).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Pagination control labels not given in PRD (design).

**Cross-refs:** none

### S1-R10
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R10: Staff sort a tab by clicking a column header; a second click reverses the order. There is no Sort dropdown; grouping uses Group By (S1-R45). Tasks opens sorted oldest first. Oldest goes by when a part entered its current task status. Apply active filters first. Keep the sort while staff switch between Requested, Auth To Order and Receive. The Inventory tab keeps its own sort and opens sorted by Total Qty, lowest first (S2-R27).

**Testable behaviours:**
1. Click a column header: the tab sorts by it; click again: reversed.
2. No Sort dropdown exists.
3. Tasks opens oldest first (by when the part entered its current status).
4. Apply a filter: sort applies to the filtered result.
5. Sort on Requested, switch to Auth To Order and Receive: same sort kept.
6. Inventory tab keeps its own sort and opens by Total Qty lowest first.

**Screen / labels:** labels: column headers

**Data needed:** Parts entered into current status at known different times.

**"As today" / must-not-change:** source sentences (auto-split): «Oldest goes by when a part entered its current task status.»

**Timing / failure:** none stated

**Unclear / conflicting:** If the kept sort column doesn’t exist on the next tab (e.g. PO Created only on Receive, Margin only on Requested), what sort applies? Which column shows the “oldest” order (no date column on Requested)?

**Cross-refs:** S1-R45, S2-R27

### S1-R24
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R24: Sorting by a column sorts groups by their first value in it, and parts inside a group the same way. Ties break by work order number, then part number. For parts already in a status at release, use the time the part was last updated. The Inventory group always stays first, whatever the sort.

**Testable behaviours:**
1. Sort by a column: groups order by their first value in it; parts inside groups sort the same way.
2. Ties break by work order number then part number.
3. The Inventory group stays first whatever the sort.

**Screen / labels:** none stated

**Data needed:** Several groups with tied values; an inventory part on Receive/Auth tabs.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** What is “the Inventory group” in work-order grouping — inventory-PO parts on the Receive tab grouped as “Inventory”? Not described elsewhere in Story 1. Release-time parts sorted by last updated time: only checkable at release.

**Cross-refs:** none

### S1-R12
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R12: For each Parts working list, distinguish initial loading, a genuinely empty result and a refresh failure. A failed refresh retains the last known permitted data under the S1-R8 message, with Try Again, rather than replacing it with an empty or completed result. Preserve the current location, filters, deliberate selection and list position while staff correct or retry; new data must still respect current record/action/financial access.

**Testable behaviours:**
1. While loading, a loading state shows (not an empty message).
2. A genuinely empty tab shows an empty state, not an error.
3. A failed refresh keeps the last data with “Parts could not be loaded.” and Try Again.
4. Location, filters, ticks and scroll position are kept on retry.

**Screen / labels:** labels: “Parts could not be loaded.”, Try Again

**Data needed:** Network failure (browser offline / devtools) during refresh.

**"As today" / must-not-change:** source sentences (auto-split): «Preserve the current location, filters, deliberate selection and list position while staff correct or retry; new data must still respect current record/action/financial access.»

**Timing / failure:** Refresh failure; retry. — source sentences (auto-split): «S1-R12: For each Parts working list, distinguish initial loading, a genuinely empty result and a refresh failure.» | «A failed refresh retains the last known permitted data under the S1-R8 message, with Try Again, rather than replacing it with an empty or completed result.»

**Unclear / conflicting:** Empty-state text for a tab with no parts is not given (S1-N2 gives only the no-search-match text). Failure needs network throttling, not normal manual action.

**Cross-refs:** S1-R8

### S1-R15
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R15: Follow the client’s existing Require Ordering Parts setting. When a vendor-sourced part awaits a manual Order action, show it on the Auth To Order tab. With Require Ordering Parts off, work-order and part-sale parts skip Order. A part goes to the Receive tab once its line is approved or its part sale is authorized, in both Tasks and the work order, even when no vendor has been selected. A part that would otherwise go to the Auth To Order tab (S5-R6, S5-R14, S5-R16, S5-R24, S5-R25) goes to the Receive tab instead. Keep the Vendor Missing indicator for those parts. Staff can select the missing vendor in Receive under S6-R2. With Require Ordering Parts off, Tasks hides the Auth To Order tab.

**Testable behaviours:**
1. Setting on: a vendor part awaiting Order shows on Auth To Order.
2. Setting off: on approval / part-sale authorization the part goes to Receive in Tasks and on the work order, even with no vendor, showing Vendor Missing.
3. Setting off: the Auth To Order tab is hidden.
4. Setting off: parts that would go to Auth To Order after Cancel, Delete PO, Undo, Remove Item go to Receive.
5. Staff choose the missing vendor in Receive.

**Screen / labels:** labels: Auth To Order, Receive, Vendor Missing

**Data needed:** Require Ordering Parts on/off; approved vendor part with and without vendor; authorized part sale.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R15: Follow the client’s existing Require Ordering Parts setting.» — note: Follows existing Require Ordering Parts setting; Vendor Missing indicator kept.

**Timing / failure:** none stated

**Unclear / conflicting:** With the setting off, a part returned by Remove Item/Delete PO/Undo goes to Receive — does it count as placed again (S5-R25 and S5-R14 say it isn’t placed again by itself)?

**Cross-refs:** S5-R6, S5-R14, S5-R16, S5-R24, S5-R25, S6-R2

### S1-R50
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R50: Follow the client’s existing Require Picking Inventory Parts setting, as today. With it off, inventory parts on an approved line need no Pick step.

**Testable behaviours:**
1. With Require Picking Inventory Parts off, an inventory part on an approved line needs no Pick step.
2. With it on, Pick is still required as today.

**Screen / labels:** labels: Pick

**Data needed:** Require Picking Inventory Parts on/off; approved line with an inventory part.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R50: Follow the client’s existing Require Picking Inventory Parts setting, as today.» — note: Follows existing setting, as today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-R16
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R16: Group by work order is the default view (S1-R45). In Group by vendor, parts without an assigned vendor show in a Vendor Missing group. Each row still shows its work order, part sale or Inventory destination. In either grouping view, display only the parts that match the selected tab and active filters. Applying a filter keeps the grouping staff selected.

**Testable behaviours:**
1. Tasks opens grouped by work order.
2. Group by vendor: vendorless parts show in a Vendor Missing group.
3. Each row still shows its destination in both views.
4. Only parts matching tab and filters show.
5. Apply a filter: grouping is kept.

**Screen / labels:** labels: Vendor Missing

**Data needed:** Vendor and vendorless parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R45

### S1-R17
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R17: On the Requested tab, automatically show vendor parts on work-order lines awaiting customer approval when their existing part status is Requested. Only parts on lines still awaiting approval show on the Requested tab. Staff do not need to send the part to the queue separately. When the work-order part becomes Quoted, remove it from the Requested tab. It is not on Tasks while its line still awaits approval. Use the existing work-order status in both views. A part is Quoted once it has a description, a quantity and a sell price. A $0.00 sell price counts. Part number, vendor and cost aren’t needed. Until then the part is Requested. Part statuses follow the [Work Order Status Flow](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1082753046/Work+Order+Status+Flow) page, the rules [SV-14242](https://shopview.atlassian.net/browse/SV-14242) ships on today’s screens this year.

**Testable behaviours:**
1. Add a vendor part with no sell price to an unapproved line: it appears on Requested automatically.
2. Give it description, quantity and sell price (on WO or Tasks): it becomes Quoted and leaves Requested and Tasks.
3. A $0.00 sell price counts as having a sell price.
4. Part number, vendor and cost are not needed to be Quoted.
5. Statuses match on the work order and Tasks.

**Screen / labels:** labels: Requested, Quoted

**Data needed:** Unapproved work-order line with a vendor part missing one of description/quantity/sell price.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R17: On the Requested tab, automatically show vendor parts on work-order lines awaiting customer approval when their existing part status is Requested.» | «Use the existing work-order status in both views.» | «Part statuses follow the [Work Order Status Flow](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1082753046/Work+Order+Status+Flow) page, the rules [SV-14242](https://shopview.atlassian.net/browse/SV-14242) ships on today’s screens this year.» — note: Uses the existing work-order status; statuses per Work Order Status Flow page and SV-14242.

**Timing / failure:** none stated

**Unclear / conflicting:** Depends on the Confluence “Work Order Status Flow” page (1082753046) and SV-14242, which must be read.

**Cross-refs:** none

### S1-R18
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R18: Every group on every tab starts collapsed when staff open Tasks from the menu and when they switch tabs, except a No Parts Yet group (S1-R49). A work-order group shows its work order number, vehicle and the count of part lines matching the tab and filters. Each part sale is its own group (number and customer). On the Inventory tab, parts are grouped by vendor. Coming back to Tasks from another page or with the browser’s Back button keeps it as staff left it: the tab, search, filter, Group By, ticks, open groups and scroll position. Opening Tasks from the menu always starts groups collapsed. A work-order group’s number is a link that opens the work order, as in today’s app. The group’s arrow expands or collapses its parts. It uses the same up and down arrows, size and click area as work order lines today. When staff scroll through an open group, its group row stays pinned under the table header until the next group row reaches it, as an expanded row does in reports today. Each group counts as one row under S1-R9.

**Testable behaviours:**
1. Open Tasks from the menu: every group is collapsed (except No Parts Yet).
2. Switch tabs: groups collapse again.
3. A work-order group shows WO number, vehicle and count of matching lines; each part sale is its own group (number and customer).
4. Inventory tab groups by vendor.
5. Leave to another page and come back (or browser Back): tab, search, filter, Group By, ticks, open groups and scroll are kept.
6. WO group number is a link to the work order; arrow expands/collapses (same arrows/size/click area as WO lines).
7. Scroll an open group: its group row stays pinned under the header until the next group row arrives.

**Screen / labels:** labels: group arrow (up/down)

**Data needed:** Several work orders and a part sale with parts on one tab.

**"As today" / must-not-change:** source sentences (auto-split): «A work-order group’s number is a link that opens the work order, as in today’s app.» | «It uses the same up and down arrows, size and click area as work order lines today.» | «When staff scroll through an open group, its group row stays pinned under the table header until the next group row reaches it, as an expanded row does in reports today.» — note: WO link as in today’s app; arrows as work order lines today; sticky row as expanded rows in reports today.

**Timing / failure:** none stated

**Unclear / conflicting:** Conflict with S2-R13 “Ticks clear when staff switch tabs” is fine, but how does “coming back keeps ticks” interact with S1-R53 (unsaved edits never kept)? S1-R56 opens the group a moved part lands in — exception to “starts collapsed”.

**Cross-refs:** S1-R49, S1-R9

### S1-R40
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R40: Every tab has one arrow button next to the select-all checkbox. Its tooltip reads Expand All, or Collapse All when every group on the page is open. It opens or closes every group on the current page.

**Testable behaviours:**
1. Each tab has one arrow button next to select-all; tooltip “Expand All”.
2. Click it: all groups on the current page open; tooltip becomes “Collapse All”.
3. Click again: all close.

**Screen / labels:** labels: Expand All, Collapse All

**Data needed:** More than one group on the page.

**"As today" / must-not-change:** source sentences (auto-split): «It opens or closes every group on the current page.»

**Timing / failure:** none stated

**Unclear / conflicting:** Does it affect groups on other pages? (says current page).

**Cross-refs:** none

### S1-R19
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R19: Tasks shows the PO line’s cost to five decimals when one exists; otherwise the work-order part’s cost to two decimals. Apply S16-R5. Tasks and the work order show the same part record. A part number, description, quantity, vendor, cost or sell price edited on a Requested tab row is written to the work-order part when staff choose the row’s Save (S1-R21), and an edit saved on the work order shows on Tasks at once. Costs keep two decimals.

**Testable behaviours:**
1. A part with a PO line cost shows it to five decimals (e.g. 12.34567).
2. A part with no PO line shows the work-order part cost to two decimals.
3. Edit part number/description/qty/vendor/cost/sell price on a Requested row and Save: the work order shows the change.
4. Edit on the work order: Tasks shows it at once.
5. Cost visibility follows See Financial Data (S16-R5).

**Screen / labels:** labels: Cost

**Data needed:** Part with a PO line cost having 5 decimals; part without a PO line; user with and without See Financial Data.

**"As today" / must-not-change:** none stated

**Timing / failure:** source sentences (auto-split): «A part number, description, quantity, vendor, cost or sell price edited on a Requested tab row is written to the work-order part when staff choose the row’s Save (S1-R21), and an edit saved on the work order shows on Tasks at once.»

**Unclear / conflicting:** Same requirement says “five decimals” and “Costs keep two decimals” — contradiction or does the last sentence mean saved Requested costs? “shows on Tasks at once” — without refresh (live update)?

**Cross-refs:** S16-R5, S1-R21

### S1-R20
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R20: A part on an approved work-order line shows on the Auth To Order tab, or on the Receive tab under S1-R15, even if it has no cost yet. Its row then shows “No cost yet” in the cost cell.

**Testable behaviours:**
1. A part on an approved line with no cost shows on Auth To Order (or Receive with setting off) with “No cost yet” in the cost cell.

**Screen / labels:** quoted in requirement: “No cost yet” — labels: “No cost yet”

**Data needed:** Approved line with a vendor part with blank cost.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Is $0.00 cost shown as $0.00 or “No cost yet”?

**Cross-refs:** S1-R15

### S1-R21
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R21: On the Requested tab, staff can edit a part’s cost, quantity, part number, description and vendor in place on its row, with no dialog. Clicking a field selects its text so staff can type over it. Each editable row on the Requested, Auth To Order and Receive tabs has a Save button. Edits are held on the row until staff choose Save, which writes them to the work-order part and records them in the Audit Log (S15-R18). Save is disabled while the row lacks a description or a quantity, or on the Requested tab a sell price, with the tooltip “Still needed: \[fields\].”, and while nothing on the row has changed, with the tooltip “No changes to save.” If the save fails, show “Couldn’t save.” with a Try Again button and keep the typed values on the row. On the Requested tab, the bar’s Save (S2-R16) saves every ticked row at once, as each row’s Save does, all or none: if any row can’t be saved, none is saved and “Couldn’t save.” shows with a Try Again button. It is disabled unless every ticked row has its required fields and at least one has changes, with the tooltip “Still needed on \[N\] parts: \[fields\].”, or “No changes to save.” when no ticked row has changed. On the Requested tab, the quantity edit changes the work-order line quantity, as editing the line on the work order does today. Existing part-edit permissions apply, and cost needs See Financial Data (S16-R5).

**Testable behaviours:**
1. On Requested, click a field: its text is selected; type cost/qty/part number/description/vendor in the row (no dialog).
2. Each editable row on Requested, Auth To Order and Receive has Save.
3. Unchanged row: Save disabled, tooltip “No changes to save.”
4. Missing description/quantity (or sell price on Requested): Save disabled, tooltip “Still needed: [fields].”
5. Save: written to the work-order part and the Audit Log.
6. Save failure: “Couldn’t save.” with Try Again; typed values kept.
7. Bar Save on Requested saves all ticked rows, all or none; failure shows “Couldn’t save.” with Try Again.
8. Bar Save disabled unless all ticked rows complete and at least one changed: “Still needed on [N] parts: [fields].” / “No changes to save.”
9. Requested qty edit changes the work-order line quantity.
10. Cost editing needs See Financial Data.

**Screen / labels:** quoted in requirement: “Still needed: \[fields\].” · “No changes to save.” · “Couldn’t save.” · “Couldn’t save.” · “Still needed on \[N\] parts: \[fields\].” · “No changes to save.” — labels: Save, “Still needed: [fields].”, “No changes to save.”, “Couldn’t save.”, Try Again, “Still needed on [N] parts: [fields].”

**Data needed:** Requested parts with and without missing fields; user with/without See Financial Data and part-edit permission.

**"As today" / must-not-change:** source sentences (auto-split): «On the Requested tab, the quantity edit changes the work-order line quantity, as editing the line on the work order does today.» | «Existing part-edit permissions apply, and cost needs See Financial Data (S16-R5).» — note: Quantity edit as editing the line on the WO today; existing part-edit permissions.

**Timing / failure:** Row Save failure; bar Save all-or-none; double-click Save; edit during save. — source sentences (auto-split): «Save is disabled while the row lacks a description or a quantity, or on the Requested tab a sell price, with the tooltip “Still needed: \[fields\].”, and while nothing on the row has changed, with the tooltip “No changes to save.” If the save fails, show “Couldn’t save.” with a Try Again button and keep the typed values on the row.» | «On the Requested tab, the bar’s Save (S2-R16) saves every ticked row at once, as each row’s Save does, all or none: if any row can’t be saved, none is saved and “Couldn’t save.” shows with a Try Again button.»

**Unclear / conflicting:** Because Save on Requested needs a sell price, a partial edit (e.g. only a part number) can never be saved there — intended? Exact wording of [fields] (field labels, separators) not given.

**Cross-refs:** S15-R18, S2-R16, S16-R5

### S1-R51
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R51: A row with unsaved edits shows an amber “Unsaved” beside its Save button until it is saved.

**Testable behaviours:**
1. Edit a row without saving: an amber “Unsaved” shows beside Save.
2. Save: the label disappears.

**Screen / labels:** quoted in requirement: “Unsaved” — labels: “Unsaved” (amber)

**Data needed:** Any editable row.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Does reverting the edit to the original value remove “Unsaved”?

**Cross-refs:** none

### S1-R52
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R52: Leaving Tasks, switching tabs or choosing Receive while any row is unsaved asks once: “You have unsaved changes on \[N\] lines.”, with Keep Editing and Save Changes. Save Changes saves every unsaved row, as each row’s Save does, then continues. If an unsaved row lacks a required field, the prompt stays open and says “\[N\] lines need finishing before they can be saved. Finish them or keep editing.” Keep Editing stays on the page.

**Testable behaviours:**
1. With an unsaved row, switch tabs / leave Tasks / choose Receive: prompt “You have unsaved changes on [N] lines.” with Keep Editing and Save Changes, asked once.
2. Keep Editing: stays on the page.
3. Save Changes: saves all unsaved rows then continues.
4. If an unsaved row misses a required field: prompt stays and says “[N] lines need finishing before they can be saved. Finish them or keep editing.”

**Screen / labels:** quoted in requirement: “You have unsaved changes on \[N\] lines.” · “\[N\] lines need finishing before they can be saved. Finish them or keep editing.” — labels: “You have unsaved changes on [N] lines.”, Keep Editing, Save Changes, “[N] lines need finishing before they can be saved. Finish them or keep editing.”

**Data needed:** Two or more rows with unsaved edits, one missing a required field.

**"As today" / must-not-change:** none stated

**Timing / failure:** Save Changes failure not specified.

**Unclear / conflicting:** No option to leave without saving (discard) — is that intended? Is Save Changes all-or-none like the bar Save? What if the save fails? Does “leaving Tasks” include browser Back, refresh, closing the tab, the location switch?

**Cross-refs:** none

### S1-R53
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R53: Unsaved edits are never kept. Coming back to Tasks shows the saved values, as on the work order.

**Testable behaviours:**
1. Edit a row, leave (after discarding via browser close/refresh if possible), come back: saved values show, edits are gone.

**Screen / labels:** none stated

**Data needed:** Editable row.

**"As today" / must-not-change:** note: As on the work order.

**Timing / failure:** none stated

**Unclear / conflicting:** How can staff leave with unsaved edits if S1-R52 always prompts with only Keep Editing/Save Changes? (Browser refresh/close only?)

**Cross-refs:** none

### S1-R30
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R30: The Requested tab shows these columns, in order: Work Order, Part Number, Description, Qty, Vendor, PO, Cost, Sell Price and Margin. Staff edit Sell Price in the row. Margin is read-only and stays blank until the part has both a cost and a sell price. It is worked out as on the work order today.

**Testable behaviours:**
1. Requested tab columns in order: Work Order, Part Number, Description, Qty, Vendor, PO, Cost, Sell Price, Margin.
2. Sell Price is editable in the row.
3. Margin is read-only, blank until cost and sell price exist, computed as on the work order.

**Screen / labels:** labels: Work Order, Part Number, Description, Qty, Vendor, PO, Cost, Sell Price, Margin

**Data needed:** Requested parts with and without cost/sell price.

**"As today" / must-not-change:** source sentences (auto-split): «It is worked out as on the work order today.» — note: Margin worked out as on the work order today.

**Timing / failure:** none stated

**Unclear / conflicting:** Margin formula/format not in PRD (as today) — tester needs today’s WO calculation to judge.

**Cross-refs:** none

### S1-R31
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R31: Typing a cost on a Requested tab row fills in the sell price from the pricing matrix, as on the work order today (S9-R2). Staff can change it. A sell price saved from the row is the part’s sell price on the work-order line, as if typed there. A part on the Requested tab becomes Quoted only when staff choose Save on a row with a description, a quantity and a sell price; it then leaves the Requested tab (S1-R17).

**Testable behaviours:**
1. Type a cost on a Requested row: sell price fills from the pricing matrix.
2. Change the sell price: allowed.
3. Save: that sell price is on the work-order line.
4. Save with description, quantity and sell price: part becomes Quoted and leaves Requested.

**Screen / labels:** labels: Cost, Sell Price

**Data needed:** Pricing matrix configured with a known markup; Requested part.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R31: Typing a cost on a Requested tab row fills in the sell price from the pricing matrix, as on the work order today (S9-R2).» — note: Matrix fill as on the work order today (S9-R2).

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S9-R2, S1-R17

### S1-R35
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R35: Editing Cost and Sell Price on the Requested tab needs Work order lines › Create & Edit and See Financial Data (S16-R5).

**Testable behaviours:**
1. User with Work order lines › Create & Edit and See Financial Data can edit Cost and Sell Price on Requested.
2. User lacking either cannot edit them.

**Screen / labels:** none stated

**Data needed:** Users: both rights; only Create & Edit; only See Financial Data.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** What does a user without See Financial Data see in Cost/Sell Price (hidden, dash)? See S16-R5.

**Cross-refs:** S16-R5

### S1-R25
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R25: The same in-place edits and row Save (S1-R21) are available on the Auth To Order tab; the quantity edit there follows S2-R18. Order is disabled for a ticked part with Vendor Missing, with the tooltip “Choose a vendor for every ticked part first.” While a ticked part shows Vendor Missing, the same sentence also shows above the table.

**Testable behaviours:**
1. Auth To Order rows have in-place edits and row Save as on Requested.
2. Qty edit on Auth To Order follows S2-R18.
3. Tick a Vendor Missing part: Order disabled with tooltip “Choose a vendor for every ticked part first.” and the same sentence above the table.

**Screen / labels:** quoted in requirement: “Choose a vendor for every ticked part first.” — labels: Order, “Choose a vendor for every ticked part first.”

**Data needed:** Auth To Order parts with and without vendor.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** On the work order a vendorless part can be ordered (S4-R15) but on Tasks it can’t — deliberate difference? Can a vendor be chosen in the row on Auth To Order (S1-R21 lists vendor edit on Requested only)?

**Cross-refs:** S1-R21, S2-R18

### S1-R43
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R43: On the Receive tab, staff edit a part’s part number, description, vendor, cost and sell price in place on its row and save them with the row’s Save, as in S1-R21. The part number follows the locks in S14-R1. Cost and Sell Price follow S1-R35. The saved change goes to the PO line and the work-order or part-sale line. A vendor change moves only that line. A Vendor Missing part has an Assign Vendor list on its row, which lets staff choose the vendor as in Receive (S6-R2).

**Testable behaviours:**
1. On Receive, edit part number, description, vendor, cost, sell price in the row and Save.
2. Part number respects S14-R1 locks.
3. Saved change reaches the PO line and the work-order/part-sale line.
4. Change vendor: only that line moves.
5. Vendor Missing part has an Assign Vendor list.

**Screen / labels:** labels: Assign Vendor, Save

**Data needed:** Ordered parts on Receive, one Vendor Missing; user with financial access.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Where does a vendor-changed line move to (another vendor order on the same PO? new PO)?

**Cross-refs:** S1-R21, S14-R1, S1-R35, S6-R2

### S1-R54
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R54: The Receive tab has a PO Created column after PO, showing the PO’s creation date. Clicking its header sorts newest first; a second click sorts oldest first.

**Testable behaviours:**
1. Receive tab has PO Created column right after PO, showing the PO creation date.
2. Click its header: newest first; again: oldest first.

**Screen / labels:** labels: PO Created

**Data needed:** Parts on POs created on different dates.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Date format not stated.

**Cross-refs:** none

### S1-R55
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R55: On the Receive tab, Vendor, Cost and Sell Price show as plain values. Hovering shows a box around the value, and clicking it lets staff type.

**Testable behaviours:**
1. On Receive, Vendor, Cost, Sell Price show as plain values; hover shows a box; click allows typing.

**Screen / labels:** none stated

**Data needed:** Ordered part on Receive.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-R44
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R44: On every tab, each work-order and part-sale group on Tasks ends with a + Add Part link under its lines, as on the work order today. It works exactly as + Add Part on a work order today. The new part line goes on that work order or part sale and shows on the tab its status gives it (S1-R29). Choosing it expands the group. Vendor groups have the link only on the Inventory tab (S1-R48).

**Testable behaviours:**
1. Each work-order and part-sale group on every tab ends with + Add Part.
2. Click it: the group expands and the add-part row works as on a work order today.
3. Saved part goes on that work order/part sale and shows on the tab its status gives it.
4. Vendor groups have + Add Part only on the Inventory tab.

**Screen / labels:** labels: + Add Part

**Data needed:** Work order and part sale groups.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R44: On every tab, each work-order and part-sale group on Tasks ends with a + Add Part link under its lines, as on the work order today.» | «It works exactly as + Add Part on a work order today.» — note: Works exactly as + Add Part on a work order today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R29, S1-R48

### S1-R48
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R48: Tasks also has a page-level Add Part, the blue main button in the toolbar on every tab (S1-R36), with a Destination list: Inventory, or a work order or part sale. It opens the same add-part row as + Add Part on a work order today (S1-R44), with Destination first and Vendor added. Destination is a search field, focused when the row opens, with Inventory pinned at the top, then the work orders and part sales matching what staff type. Typing in Part number lists matching Part Library parts, as on the work order today, and staff can still type a new part number. When the chosen work order has more than one line, the dialog “Which line is this part for?” says “\[work order\] has \[N\] lines. Choose the line this part goes on.” and lists its lines with their descriptions. Staff choose a line, then Add Part; Cancel adds nothing. Each vendor group on the Inventory tab ends with a + Add Part link under its lines, as in S1-R44, which opens the same row with Destination Inventory and that vendor. With Inventory, the part is a stock order, not a part on a job. It needs a part number not already used at this location, and the quantity entered is its order quantity. It goes on the Inventory tab, not Requested, even when it isn’t Under-supplied. With no vendor it shows under Vendor Missing with Assign Vendor (S2-R20). Staff order it with Order (S2-R21). It stays on the Inventory tab until it is ordered or removed with the row’s Remove. Adding or removing it needs Vendor and order management › Create & Edit, and both are recorded in the Tasks Audit Log (S1-R42).

**Testable behaviours:**
1. The blue Add Part button is in the toolbar on every tab.
2. Click it: add-part row opens with Destination first (focused search), then Vendor.
3. Destination lists Inventory pinned top, then matching work orders/part sales.
4. Typing Part number lists Part Library parts; a new number can be typed.
5. Choose a work order with >1 line: dialog “Which line is this part for?” / “[work order] has [N] lines. Choose the line this part goes on.”; Cancel adds nothing.
6. Inventory vendor group + Add Part opens with Destination Inventory and that vendor.
7. Destination Inventory: part goes on Inventory tab even if not Under-supplied; no vendor → Vendor Missing with Assign Vendor.
8. Remove on the row removes it; add/remove need Vendor and order management › Create & Edit and are in the Audit Log.

**Screen / labels:** quoted in requirement: “Which line is this part for?” · “\[work order\] has \[N\] lines. Choose the line this part goes on.” — labels: Add Part, Destination, Inventory, Vendor, Part number, “Which line is this part for?”, Add Part, Cancel, Remove, Assign Vendor

**Data needed:** Work order with several lines; one with one line; part sale; Part Library parts; user with and without Create & Edit.

**"As today" / must-not-change:** source sentences (auto-split): «It opens the same add-part row as + Add Part on a work order today (S1-R44), with Destination first and Vendor added.» | «Typing in Part number lists matching Part Library parts, as on the work order today, and staff can still type a new part number.» — note: Same add-part row as + Add Part on a work order today; Part Library lookup as today.

**Timing / failure:** none stated

**Unclear / conflicting:** “It needs a part number not already used at this location” contradicts listing Part Library parts — does it mean a new part only, or not already on the Inventory tab? What message if the number is used? Does the line dialog open on choosing Destination or on saving (S3-R27 says saving)?

**Cross-refs:** S1-R36, S1-R44, S2-R20, S2-R21, S1-R42

### S1-R32
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R32: On the Receive tab, the bar offers Undo Placement for the ticked parts (S5-R16). Staff can’t move a part to another tab by hand. A part’s tab follows its approval and order status (S1-R29).

**Testable behaviours:**
1. Tick parts on Receive: the bar offers Undo Placement.
2. There is no way to drag/move a part to another tab by hand.

**Screen / labels:** labels: Undo Placement

**Data needed:** Placed parts on Receive.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R16, S1-R29

### S1-R28
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R28: On the Auth To Order tab, a saved cost edit changes the PO line’s cost when one exists, otherwise the work-order part’s cost. It never changes the selling price.

**Testable behaviours:**
1. On Auth To Order, save a cost edit on a part with a PO line: the PO line cost changes.
2. Without a PO line: the work-order part cost changes.
3. The selling price never changes.

**Screen / labels:** none stated

**Data needed:** Auth To Order part with a Draft PO line and one without; user with See Financial Data.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Conflicts with S1-R31 matrix fill on Requested? (On Auth To Order the sell price must not change — matrix fill must not happen.)

**Cross-refs:** none

### S1-R22
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R22: Each part records an assignee: the staff member who last acted on the part, from their login. Acting means adding the part, editing and saving it, ordering, receiving or cancelling it, or undoing its placement, on Tasks, the work order or PO detail. A technician’s request doesn’t count. A part nobody has acted on has no assignee. Staff can’t set or change the assignee by hand, and no Tasks tab shows it as a column. At release, each open part takes the last person who quoted, ordered or received it in today’s log, otherwise no assignee. Each action is recorded with who and when in the work order’s Audit Log (S15-R18) and the Purchase Orders Audit Log (S15-R23). The assignee sends no notification and doesn’t change what other staff can see or do.

**Testable behaviours:**
1. Act on a part (add, edit+save, order, receive, cancel, undo) on Tasks, WO or PO detail: assignee becomes the user.
2. A technician’s request does not set the assignee.
3. A part nobody acted on has no assignee.
4. No column shows assignee; it cannot be set by hand.
5. Each action is in the WO Audit Log and Purchase Orders Audit Log with who/when.
6. No notification is sent; visibility/rights unchanged.

**Screen / labels:** labels: Audit Log

**Data needed:** Two staff users; a technician user; parts acted on by each.

**"As today" / must-not-change:** source sentences (auto-split): «At release, each open part takes the last person who quoted, ordered or received it in today’s log, otherwise no assignee.»

**Timing / failure:** none stated

**Unclear / conflicting:** What exactly is a “technician’s request” (part added by a technician to a line?) vs “adding the part”. Release-time back-fill only checkable at release.

**Cross-refs:** S15-R18, S15-R23

### S1-R33
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R33: The Assignee filter is a filter chip in the Tasks toolbar, right of Group By, like the Technician filter on today’s Work Orders list. Its menu lists Unassigned, then each staff member at the location whose role has Vendor and order management › Create & Edit. Staff tick one or more, and the menu stays open while they tick. Unassigned shows the parts with no assignee. With none ticked, Tasks shows every part. The filter applies on every tab and stays while staff switch tabs.

**Testable behaviours:**
1. Assignee chip is right of Group By.
2. Its menu lists Unassigned then each staff member at the location with Vendor and order management › Create & Edit.
3. Tick several: menu stays open.
4. Unassigned shows parts with no assignee; none ticked shows every part.
5. Filter applies on every tab and stays on tab switch.

**Screen / labels:** labels: Assignee, Unassigned

**Data needed:** Staff with and without Create & Edit at the location; parts with different assignees and none.

**"As today" / must-not-change:** source sentences (auto-split): «S1-R33: The Assignee filter is a filter chip in the Tasks toolbar, right of Group By, like the Technician filter on today’s Work Orders list.» — note: Like the Technician filter on today’s Work Orders list.

**Timing / failure:** none stated

**Unclear / conflicting:** An assignee without Create & Edit (e.g. advisor who added a part, which counts as acting) is not in the menu, so their parts can’t be filtered — intended?

**Cross-refs:** none

### S1-R57
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R57: Once staff tick a name, the Assignee chip reads “Assignee: \[first choice\]”, adding “, +\[N\]” for more. Hovering it shows an X in place of its arrow, which clears the filter. Clicking the chip reopens its menu.

**Testable behaviours:**
1. Tick one name: chip reads “Assignee: [first choice]”.
2. Tick more: “, +[N]” is appended.
3. Hover: X replaces the arrow; click X clears the filter.
4. Click the chip: menu reopens.

**Screen / labels:** quoted in requirement: “Assignee: \[first choice\]” · “, +\[N\]” — labels: “Assignee: [first choice]”, “, +[N]”

**Data needed:** Three or more staff in the list.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** “First choice” = first ticked or first in list order?

**Cross-refs:** none

### S1-R36
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R36: The Tasks title sits at the top of the page, with the four tabs directly under it. Below the tabs, a toolbar above the table has Search at the left. At the right it has, in this order: Group By (S1-R45), Assignee (S1-R33), Drafts (S3-R15), Quick Receive (S6-R42), Add Part (S1-R48) and the ⋮ menu (S1-R42). The Tasks ⋮ menu holds Audit Log only. Every confirmation after an action on Tasks shows as a toast at the bottom right, for example after Order (S2-R14) and Save & Close in the New PO modal (S3-R14, S3-R20).

**Testable behaviours:**
1. Title Tasks at the top, four tabs under it.
2. Toolbar: Search on the left; right side in order Group By, Assignee, Drafts, Quick Receive, Add Part, ⋮.
3. ⋮ holds only Audit Log.
4. After Order or New PO Save & Close a toast shows at bottom right.

**Screen / labels:** labels: Tasks, Search, Group By, Assignee, Drafts, Quick Receive, Add Part, ⋮

**Data needed:** At least one draft PO so Drafts shows.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R45, S1-R33, S3-R15, S6-R42, S1-R48, S1-R42, S2-R14, S3-R14, S3-R20

### S1-R37
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R37: Expanding or collapsing a group doesn’t move or resize any column. A line separates each group from the next, and an open group has a light background. Column headers may wrap to two lines to fit the page and show in full; Work Order and Part Number stay on one line. Sell Price amounts are centred in their column. A long read-only description wraps onto more lines on every tab, Inventory included. Other cell text longer than its column is cut off with “…”, and hovering shows the full text.

**Testable behaviours:**
1. Expand/collapse a group: no column moves or resizes.
2. A line separates groups; an open group has a light background.
3. Headers may wrap to two lines; Work Order and Part Number headers stay on one line.
4. Sell Price amounts are centred.
5. Long read-only descriptions wrap (Inventory tab too).
6. Other long cell text is cut with “…” and hover shows full text.

**Screen / labels:** quoted in requirement: “…” — labels: “…”

**Data needed:** Long description, long vendor name, long part number (stress data, with and without spaces).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-R56
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R56: When a part moves to another group or tab on Tasks, for example after a vendor change or a save, Tasks opens the group it lands in, scrolls to it and highlights the row in amber, fading out over about two seconds. Saving a new PO or a draft highlights its row the same way.

**Testable behaviours:**
1. Change a part’s vendor (or save causing a move): Tasks opens the destination group, scrolls to it and highlights the row amber, fading over ~2 s.
2. Save a new PO or a draft: its row is highlighted the same way.

**Screen / labels:** none stated

**Data needed:** Part whose vendor change moves it to another vendor group (vendor grouping).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Where does a new PO/draft “row” show on Tasks (Drafts modal? Receive group?)

**Cross-refs:** none

### S1-R38
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R38: Every Tasks table fits the page width and shows all its columns, with no sideways scrolling. The table scrolls inside its own area, so the title, tabs, toolbar and bar stay in view.

**Testable behaviours:**
1. Every Tasks table fits the page width with no sideways scroll; all columns visible.
2. The table scrolls in its own area; title, tabs, toolbar and bar stay in view.

**Screen / labels:** none stated

**Data needed:** Many parts to scroll; check at 1440 and 1536 px.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Minimum supported width not stated (narrow layout board 1.1).

**Cross-refs:** none

### S1-R39
Story 1 — Gather and follow parts needs · section: Requirements

**Verbatim:**

> S1-R39: Only the Receive tab has a Status column. It shows the Overdue pill (S1-R7) and, on a partly received part, “\[N\] remaining” on one line with Cancel centred under it (S1-R6, S5-R5). Every other Tasks cell also stays on one line, except a long read-only description (S1-R37).

**Testable behaviours:**
1. Only Receive has a Status column.
2. It shows the Overdue pill and, for a partly received part, “[N] remaining” on one line with Cancel centred under it.
3. Other cells stay on one line except long read-only descriptions.

**Screen / labels:** quoted in requirement: “\[N\] remaining” — labels: Status, “[N] remaining”, Cancel

**Data needed:** Partly received, overdue part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R7, S1-R6, S5-R5, S1-R37

### S1-N1
Story 1 — Gather and follow parts needs · section: Negative cases

**Verbatim:**

> S1-N1: A location switch must not expose another location’s orders or carry its selected parts into a new order.

**Testable behaviours:**
1. Tick parts at location A, switch to location B: B’s Tasks shows no parts/orders of A and no ticks are carried.
2. Order at B: none of A’s parts are included.

**Screen / labels:** none stated

**Data needed:** Two locations each with Tasks parts; user with access to both.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Does the S1-R52 unsaved prompt appear on a location switch?

**Cross-refs:** none

### S1-N2
Story 1 — Gather and follow parts needs · section: Negative cases

**Verbatim:**

> S1-N2: A search with no match shows “No parts match your search.” with Clear Search. An empty worklist is not shown as a loading failure.

**Testable behaviours:**
1. Search for a term matching nothing: “No parts match your search.” with Clear Search.
2. Clear Search restores the list.
3. An empty worklist is not shown as a loading failure.

**Screen / labels:** quoted in requirement: “No parts match your search.” — labels: “No parts match your search.”, Clear Search

**Data needed:** A term with no match; a tab with no parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** source sentences (auto-split): «An empty worklist is not shown as a loading failure.»

**Unclear / conflicting:** Empty-tab message text not given.

**Cross-refs:** none

### S1-E1
Story 1 — Gather and follow parts needs · section: Edge cases

**Verbatim:**

> S1-E1: After authorized staff use Receive Later on a work-order part, Tasks shows it on the Receive tab with its PO reference and the Awaiting Vendor Invoice label. When staff finish receiving it against the vendor invoice, clear the label.

**Testable behaviours:**
1. Use Receive Later on a work-order part: Tasks shows it on Receive with its PO reference and “Awaiting Vendor Invoice”.
2. Receive it against the vendor invoice: the label clears.

**Screen / labels:** labels: Awaiting Vendor Invoice

**Data needed:** Service work order with an ordered vendor part; user with Receive Later.

**"As today" / must-not-change:** note: Receive Later existing permission.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-E2
Story 1 — Gather and follow parts needs · section: Edge cases

**Verbatim:**

> S1-E2: If 51 groups match in either Tasks grouping, the first page shows 50 groups and the next page shows the remaining group. In Group by vendor, Vendor Missing counts as one group when present. Expanding any group keeps all its matching parts on the group’s page. Staff can search matching records beyond the currently visible page. Paging or searching POs open on release day doesn’t itself raise Overdue pills (S15-R10).

**Testable behaviours:**
1. With 51 groups: page 1 shows 50, page 2 shows 1 (either grouping).
2. Vendor Missing counts as one group.
3. Expanding keeps all its parts on that page.
4. Search finds records beyond the visible page.
5. Paging/searching release-day POs doesn’t raise Overdue pills.

**Screen / labels:** none stated

**Data needed:** 51 groups (bulk staging data).

**"As today" / must-not-change:** source sentences (auto-split): «Staff can search matching records beyond the currently visible page.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S15-R10

### S1-E3
Story 1 — Gather and follow parts needs · section: Edge cases

**Verbatim:**

> S1-E3: On work order S2-1042, the radiator is Quoted on a line still awaiting approval, and an approved hose on the same job has no cost yet. The radiator is not on Tasks. Auth To Order shows the hose, and staff enter its cost there (S1-R28).

**Testable behaviours:**
1. WO with a Quoted radiator on an unapproved line and an approved hose with no cost: radiator not on Tasks; hose on Auth To Order.
2. Enter the hose cost on Auth To Order and Save: cost saved.

**Screen / labels:** none stated

**Data needed:** Work order (e.g. S2-1042) with those two lines; Require Ordering Parts on.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R28

### S1-E4
Story 1 — Gather and follow parts needs · section: Edge cases

**Verbatim:**

> S1-E4: An advisor saves an unpriced vendor rotor on a work-order line awaiting approval. Tasks lists the rotor on the Requested tab. The rotor has a part number and vendor. Staff enter a $120.00 cost, the sell price fills in from the pricing matrix, and staff choose Save. The work order shows the price, and the rotor is Quoted and leaves Tasks. When the customer approves the line, the rotor shows on the Auth To Order tab.

**Testable behaviours:**
1. Unpriced vendor rotor on unapproved line appears on Requested.
2. Enter cost $120.00: sell price fills from matrix; Save.
3. WO shows the price; rotor Quoted and leaves Tasks.
4. Approve the line: rotor shows on Auth To Order.

**Screen / labels:** none stated

**Data needed:** Work order with unapproved line; vendor rotor with part number and vendor; pricing matrix; Require Ordering Parts on.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-E5
Story 1 — Gather and follow parts needs · section: Edge cases

**Verbatim:**

> S1-E5: Work order S2-1057 has 60 part lines, of which 12 match Auth To Order. In that tab, show one collapsed row with the work order number, its vehicle and a count of 12 parts. Expand it to show all 12 matching lines on the current page, even if its collapsed row is the 50th on that page.

**Testable behaviours:**
1. WO with 60 lines, 12 Auth To Order: one collapsed row with WO number, vehicle and count 12.
2. Expand: all 12 lines on the current page even if it is the 50th row.

**Screen / labels:** none stated

**Data needed:** Work order with 60 part lines, 12 approved & unordered; 49 other groups.

**"As today" / must-not-change:** source sentences (auto-split): «Expand it to show all 12 matching lines on the current page, even if its collapsed row is the 50th on that page.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S1-R8
Story 1 — Gather and follow parts needs · section: Error handling

**Verbatim:**

> S1-R8: “Parts could not be loaded.” shows with a Try Again button. Keep the active location and filters; Try Again reloads the parts. Leave existing visible data identified as not refreshed.

**Testable behaviours:**
1. Force a load failure: “Parts could not be loaded.” with Try Again.
2. Location and filters kept; Try Again reloads.
3. Existing visible data stays marked as not refreshed.

**Screen / labels:** quoted in requirement: “Parts could not be loaded.” — labels: “Parts could not be loaded.”, Try Again

**Data needed:** Network failure.

**"As today" / must-not-change:** source sentences (auto-split): «Leave existing visible data identified as not refreshed.»

**Timing / failure:** Load failure; retry. — source sentences (auto-split): «S1-R8: “Parts could not be loaded.” shows with a Try Again button.» | «Keep the active location and filters; Try Again reloads the parts.»

**Unclear / conflicting:** How is “not refreshed” identified on screen? Not stated.

**Cross-refs:** none

---

## Story 2: Order work-order parts and inventory

> As a parts person, I want to act on the parts already associated with a work order or prepare an inventory order so I can record the order without recreating the job’s PO.

- Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Tasks (Order, Inventory tab) and PO detail; boards 1.1–1.4, 1.12, 1.13, 9.2 PO detail (Add Part), 17.9 Order on Draft lines.
- Jira: [SV-13716](https://shopview.atlassian.net/browse/SV-13716)
- Form factor: Mobile-optimized for existing work-order entry points; the new purchasing workspace is desktop-first.
- Phone: same as desktop for Add to PO on the work order; Tasks later, as Story 1.
- Prerequisites (verbatim): The user has the applicable existing ordering permission and can access the active location and source records. Keep the existing work-order PO and line attribution.

### S2-R1
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R1: Use the existing work-order PO for that job’s requested parts. Staff can select and order the applicable lines directly from the job or the grouped Tasks workspace.

**Testable behaviours:**
1. Order an approved part from the work order: it goes on that job’s existing PO.
2. Order from Tasks: same PO is used.

**Screen / labels:** labels: Order

**Data needed:** Work order with an existing PO and approved vendor parts.

**"As today" / must-not-change:** source sentences (auto-split): «S2-R1: Use the existing work-order PO for that job’s requested parts.» — note: Existing work-order PO used.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R2
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R2: On Tasks, only the parts staff tick are ordered. Other available parts stay unticked. On the work order, each part has its own Order button (S4-R15).

**Testable behaviours:**
1. On Tasks only ticked parts are ordered; nothing starts ticked.
2. On the work order each part has its own Order button.

**Screen / labels:** labels: Order

**Data needed:** Several Auth To Order parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S4-R15

### S2-R3
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R3: A work-order part already associated with its PO does not need Add Part before ordering. Recording the order updates both the work order and Tasks workspace.

**Testable behaviours:**
1. Order a part already on its WO PO without Add Part: both the work order and Tasks show it ordered.

**Screen / labels:** none stated

**Data needed:** WO part already associated with its PO (Draft line).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R4
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R4: Staff add parts to an inventory PO with PO detail’s Add Part, as today, or from the PO’s row ⋮ on the Purchase Orders list: on any inventory PO that isn’t fully received, with today’s cost rule. Unlike today, the new line is Draft, even on a placed PO, until staff order it on PO detail, because staff may not have ordered it from the vendor yet. On PO detail, Order shows beside the vendor order’s name when it has Draft lines, to staff with Vendor and order management › Create & Edit; each such line shows Draft as its status. Order places only those lines and records Ordered (S15-R12); a failure shows S4-R10’s message. Until then they count in On draft PO (S2-R9) and show unticked on Receive; receiving one places it (S4-R9).

**Testable behaviours:**
1. Add Part on inventory PO detail (or row ⋮ on Purchase Orders list) on a not fully received PO.
2. On a placed PO the new line is Draft; its status shows Draft.
3. Order shows beside the vendor order name (Create & Edit only) and places only the Draft lines, recording Ordered.
4. Failure shows “Placement could not be confirmed. Check the PO and try again.”
5. Draft lines count in On draft PO and show unticked on Receive; receiving one places it.

**Screen / labels:** labels: Add Part, ⋮, Order, Draft, Ordered

**Data needed:** Placed inventory PO not fully received; fully received PO; user with and without Create & Edit.

**"As today" / must-not-change:** source sentences (auto-split): «S2-R4: Staff add parts to an inventory PO with PO detail’s Add Part, as today, or from the PO’s row ⋮ on the Purchase Orders list: on any inventory PO that isn’t fully received, with today’s cost rule.» | «Unlike today, the new line is Draft, even on a placed PO, until staff order it on PO detail, because staff may not have ordered it from the vendor yet.» — note: Add Part on PO detail as today; today’s cost rule. Change: today the line is placed with the PO.

**Timing / failure:** Order failure (S4-R10). — source sentences (auto-split): «Order places only those lines and records Ordered (S15-R12); a failure shows S4-R10’s message.»

**Unclear / conflicting:** Is Add Part in the row ⋮ also for work-order/part-sale POs? “today’s cost rule” not stated in PRD.

**Cross-refs:** S15-R12, S4-R10, S2-R9, S4-R9

### S2-R29
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R29: PO detail’s Add Part is also on work-order and part-sale POs that aren’t fully received. Destination starts as Inventory (S3-R23); staff choose the PO’s work order or part sale, or another, and the new line goes on the PO and on the job chosen. On a PO flagged Parts Missing (S4-R13), the new line belongs to the order already given to the vendor, so it shows as Ordered with no separate Order step, and the order’s confirmation time doesn’t change (S4-R14). Saving Add Part keeps the flag, so staff can enter the phoned-in parts in more than one save. Order Details Complete clears it (S4-R14); a part added after that is a later purchase (S4-R5). On any other work-order or part-sale PO, the new line is Draft until staff order it, as in S2-R4. It needs Vendor and order management › Create & Edit and the destination’s ordering permission (S16-R4). On an invoiced or paid work order or part sale it is disabled, with the tooltip “Parts can’t be added to an invoiced or paid work order or part sale.”

**Testable behaviours:**
1. Add Part on PO detail of a WO or part-sale PO not fully received: Destination starts as Inventory; choose the job.
2. New line goes on the PO and the chosen job.
3. On a Parts Missing PO the new line shows Ordered with no Order step; confirmation time unchanged; flag stays after save.
4. Order Details Complete clears the flag; a part added after is a later purchase.
5. On other WO/part-sale POs the new line is Draft.
6. Needs Create & Edit and the destination’s ordering permission.
7. On an invoiced/paid job, Add Part disabled with tooltip “Parts can’t be added to an invoiced or paid work order or part sale.”

**Screen / labels:** quoted in requirement: “Parts can’t be added to an invoiced or paid work order or part sale.” — labels: Add Part, Destination, Inventory, Ordered, Draft, Order Details Complete, “Parts can’t be added to an invoiced or paid work order or part sale.”

**Data needed:** WO PO and part-sale PO not fully received; Parts Missing PO; invoiced WO with a PO; users with differing rights.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Disabled based on the PO’s own job, but staff may choose another destination — what if the chosen destination is invoiced? A WO PO with destination Inventory default — can an inventory line be put on a work-order PO?

**Cross-refs:** S3-R23, S4-R13, S4-R14, S4-R5, S2-R4, S16-R4

### S2-R9
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R9: On the Inventory tab, each part’s order quantity defaults to the configured Max, or Min if Max is unset or below Min, less Total Qty, On order (unreceived placed inventory quantity) and On draft PO, and staff can edit it in the row. Floor the suggestion at zero. Count a negative Total Qty as zero for the suggestion. For example, with Max 10, Total Qty −2, On order 3 and On draft PO 1, the suggestion is 10 − 0 − 3 − 1 = 6. Suggest quantities only for active parts tracked at the active location. Keep an untracked part’s saved Min, Max and bin details under Part Lifecycle without using them to suggest an order.

**Testable behaviours:**
1. Order Qty defaults to Max (or Min if Max unset/below Min) − Total Qty (negative as 0) − On order − On draft PO, floored at 0.
2. Example Max 10, Total −2, On order 3, On draft 1 → 6.
3. Edit the quantity in the row.
4. Inactive or untracked parts are not suggested; untracked part keeps Min/Max/bin under Part Lifecycle.

**Screen / labels:** labels: Order Qty

**Data needed:** Tracked active inventory part with Min/Max set, negative Total Qty, an open placed inventory PO (On order) and a Draft PO (On draft PO).

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** On order/On draft PO are not columns (S2-R20) so tester must compute from POs. Does On draft PO include Draft lines on placed POs (S2-R4)?

**Cross-refs:** none

### S2-R11
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R11: Keep job parts on their work-order PO and inventory parts on a separate inventory PO, including when staff order both from the same vendor in one call.

**Testable behaviours:**
1. Order a job part and an inventory part from the same vendor: job part on the WO PO, inventory on a separate inventory PO.

**Screen / labels:** none stated

**Data needed:** Same vendor on a WO part and an Under-supplied inventory part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R13
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R13: In Tasks, staff tick permitted lines on the current tab across vendors at the active location, in either work-order or vendor grouping. Ticks clear when staff switch tabs. Keep ordering and receiving actions separate by vendor. Carry forward known vendors. On the Inventory tab, staff edit a part’s order quantity in place on its row. Inventory tab rows have no Save: their edits change this order only (S2-R27). On the Receive tab, a part’s quantity is read-only; staff edit its part number, description, vendor, cost and sell price in place and save them with the row’s Save (S1-R43). Staff enter what arrived in Receive Parts. Receive opens Receive Parts directly (S6-R1).

**Testable behaviours:**
1. Tick parts across vendors on one tab in either grouping.
2. Switch tabs: ticks clear.
3. Inventory tab: order qty editable, no row Save.
4. Receive tab: quantity read-only; other fields editable with row Save.
5. Receive opens Receive Parts directly.

**Screen / labels:** labels: Receive, Receive Parts

**Data needed:** Parts of several vendors on each tab.

**"As today" / must-not-change:** source sentences (auto-split): «S2-R13: In Tasks, staff tick permitted lines on the current tab across vendors at the active location, in either work-order or vendor grouping.»

**Timing / failure:** none stated

**Unclear / conflicting:** “Keep ordering and receiving actions separate by vendor” vs ticking across vendors — does Receive across vendors open one Receive Parts or one per vendor (board 1.34 “one vendor at a time”)?

**Cross-refs:** S2-R27, S1-R43, S6-R1

### S2-R18
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R18: On the Auth To Order tab, the quantity edit changes only the quantity ordered on the PO line. The work-order or part-sale line keeps its approved quantity. If staff order fewer, the rest stays on the Auth To Order tab. Staff can’t order more than the line still needs; to buy extra for stock, they add it to the vendor’s inventory PO with Add Part (S2-R4).

**Testable behaviours:**
1. On Auth To Order lower qty and Order: PO line gets the lower qty; WO line keeps approved qty; the rest stays on Auth To Order.
2. Try to order more than still needed: not allowed.

**Screen / labels:** none stated

**Data needed:** Approved line qty 4.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** What happens/what message when qty above remaining need is typed? Not specified.

**Cross-refs:** S2-R4

### S2-R14
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R14: When staff choose Order, record the order for the ticked parts straight away, with no review screen. Record one order per vendor. After the save, a message names what was ordered and the PO, for example “Ordered 4 parts on PO S2-1042 (Napa).”, with Open PO S2-1042 for each PO. Route each part to the PO for its work order or part sale, reusing its existing PO when applicable. Keep one PO per work order. Inventory parts follow S2-R23. Apply existing permissions to each line.

**Testable behaviours:**
1. Tick parts and Order: no review screen; one order per vendor recorded.
2. Toast like “Ordered 4 parts on PO S2-1042 (Napa).” with Open PO S2-1042 per PO.
3. Each part goes to its job’s PO, reusing an existing one; one PO per WO.
4. Permissions apply per line.

**Screen / labels:** quoted in requirement: “Ordered 4 parts on PO S2-1042 (Napa).” — labels: “Ordered 4 parts on PO S2-1042 (Napa).”, Open PO

**Data needed:** Parts from two work orders and two vendors ticked.

**"As today" / must-not-change:** source sentences (auto-split): «Route each part to the PO for its work order or part sale, reusing its existing PO when applicable.» | «Apply existing permissions to each line.»

**Timing / failure:** Double-click Order; order during another save. — source sentences (auto-split): «S2-R14: When staff choose Order, record the order for the ticked parts straight away, with no review screen.»

**Unclear / conflicting:** Toast wording when several POs/vendors are ordered at once (one toast or several)?

**Cross-refs:** S2-R23

### S2-R23
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R23: For ticked inventory parts, Order creates and places a new inventory PO for each vendor, with only the ticked parts. It leaves that vendor’s Draft inventory POs unchanged. For example, with a Napa draft holding 4 filters, ticking 6 hoses and choosing Order places a new Napa PO for the 6 hoses, and the draft still holds the 4 filters. Each line takes the part’s cost as today’s inventory PO does, or the cost staff set on the row for this order (S2-R28). A part with no cost or a $0.00 cost goes on the PO at $0.00, as today’s Add Order Item stores for staff without See Financial Data; staff enter the cost on Receive (S9-R32).

**Testable behaviours:**
1. Tick inventory parts of one vendor and Order: a new placed inventory PO per vendor with only ticked parts.
2. Existing Draft inventory PO for that vendor unchanged (Napa draft 4 filters stays; 6 hoses on new PO).
3. Line cost is part cost or row cost; no/$0 cost → $0.00.

**Screen / labels:** none stated

**Data needed:** Napa Draft inventory PO with filters; Under-supplied hoses with Napa vendor; part with no cost.

**"As today" / must-not-change:** source sentences (auto-split): «It leaves that vendor’s Draft inventory POs unchanged.» | «Each line takes the part’s cost as today’s inventory PO does, or the cost staff set on the row for this order (S2-R28).» | «A part with no cost or a $0.00 cost goes on the PO at $0.00, as today’s Add Order Item stores for staff without See Financial Data; staff enter the cost on Receive (S9-R32).» — note: Cost as today’s inventory PO; $0.00 as today’s Add Order Item.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S2-R28, S9-R32

### S2-R15
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R15: When staff choose Order in Tasks, check whether any ticked part has already been ordered since the list loaded. If so, pause the whole action before recording any order or changing any PO. Highlight each already ordered part with “\[Part\] was ordered by \[name\] at \[time\]. Untick it to continue.” Keep the other parts ticked so staff can order them again.

**Testable behaviours:**
1. User A ticks parts; user B orders one; A chooses Order: whole action paused, nothing recorded.
2. Already ordered part highlighted “[Part] was ordered by [name] at [time]. Untick it to continue.”
3. Other parts stay ticked; untick and Order again orders them.

**Screen / labels:** quoted in requirement: “\[Part\] was ordered by \[name\] at \[time\]. Untick it to continue.” — labels: “[Part] was ordered by [name] at [time]. Untick it to continue.”

**Data needed:** Two users, two browsers.

**"As today" / must-not-change:** none stated

**Timing / failure:** Concurrency (two sessions). — source sentences (auto-split): «S2-R15: When staff choose Order in Tasks, check whether any ticked part has already been ordered since the list loaded.» | «If so, pause the whole action before recording any order or changing any PO.»

**Unclear / conflicting:** Applies on Inventory tab? An inventory part “already ordered” by another user may still be listed. Time format?

**Cross-refs:** none

### S2-R16
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R16: In Tasks, the bar appears once a part is ticked. It stays in place while the table scrolls (S2-R30), so staff can keep ticking parts. On Inventory it offers Order. On the Requested tab it offers Save (S1-R21). On the Auth To Order tab it offers Order. On the Receive tab it offers Receive and Undo Placement (S1-R32). Select all is in the table header (S2-R19). Each Inventory and Auth To Order row has an Order button, and each Receive tab row has a Receive button. Order saves all vendors’ orders or none. If any line fails a check, nothing is ordered and that check’s message shows (S1-R25, S2-R15). If the save fails, nothing is ordered and S2-R10 shows.

**Testable behaviours:**
1. Tick a part: the bar appears and stays while scrolling.
2. Bar actions: Inventory → Order; Requested → Save; Auth To Order → Order; Receive → Receive and Undo Placement.
3. Inventory/Auth rows have Order; Receive rows have Receive.
4. Order saves all vendors’ orders or none; a failed check orders nothing and shows its message; failed save shows S2-R10.

**Screen / labels:** labels: Order, Save, Receive, Undo Placement

**Data needed:** Parts on each tab.

**"As today" / must-not-change:** none stated

**Timing / failure:** All-or-none order; save failure. — source sentences (auto-split): «If any line fails a check, nothing is ordered and that check’s message shows (S1-R25, S2-R15).» | «If the save fails, nothing is ordered and S2-R10 shows.»

**Unclear / conflicting:** none found

**Cross-refs:** S2-R30, S1-R21, S1-R32, S2-R19, S1-R25, S2-R15, S2-R10

### S2-R30
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R30: The bar takes the place of the Tasks toolbar while parts are ticked, full width above the table and in the same place on every tab. No empty space is kept for it. Staff can’t move it, and it covers no row. Its close button (X) clears every tick, which hides the bar.

**Testable behaviours:**
1. Tick a part: bar replaces the toolbar, full width above the table, same place on all tabs, no reserved space, covers no row.
2. Click the bar’s X: all ticks clear and bar hides.

**Screen / labels:** labels: X

**Data needed:** Any tickable part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R31
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R31: While two or more parts are ticked, each row’s Order and Receive buttons stay in place but are disabled, with the tooltip “Use the bar above for the ticked parts.”, so staff act on the ticked parts from the bar. A row’s Save stays available, because it saves only that row’s edits (S1-R21). With one part or none ticked, the row buttons work as usual.

**Testable behaviours:**
1. With 2+ ticked: row Order/Receive disabled with tooltip “Use the bar above for the ticked parts.”
2. Row Save stays available.
3. With 0 or 1 ticked: row buttons work.

**Screen / labels:** quoted in requirement: “Use the bar above for the ticked parts.” — labels: “Use the bar above for the ticked parts.”

**Data needed:** Two tickable parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** With one ticked, can a row button on a different (unticked) row act?

**Cross-refs:** S1-R21

### S2-R32
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R32: The PO detail parts table shows these columns, in order: Part Number, Description, Destination, Ordered, Received, Cancelled, Outstanding and State, then the line’s actions. Items Per Package shows after Destination only when a line has a package size. Ordered keeps the quantity originally ordered after Cancel (S5-E2). PO detail shows no cost per line; cost shows on Receive, the vendor invoice and the work order.

**Testable behaviours:**
1. PO detail parts table columns: Part Number, Description, Destination, Ordered, Received, Cancelled, Outstanding, State, actions.
2. Items Per Package shows after Destination only when a line has a package size.
3. Ordered keeps the original qty after Cancel.
4. No cost column.

**Screen / labels:** labels: Part Number, Description, Destination, Items Per Package, Ordered, Received, Cancelled, Outstanding, State

**Data needed:** PO with a package-size part and a cancelled line.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-E2

### S2-R19
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R19: The Tasks table has checkboxes at three levels: select all in its header, in its own cell left of the first column, one on each group row and one on each part. Each level is indented one step from the level above. Select all acts on every part staff can tick in the open groups that matches the current tab, search and filter. It leaves the parts in collapsed groups as they are. A group’s checkbox acts on those parts in its group. Neither opens or closes a group. Select all and each group checkbox are ticked when all their parts are ticked, show a minus when only some are, and are empty when none are. Clicking one that is ticked or shows a minus clears all its parts; clicking one that is empty ticks them all. A part hidden by the search or filter is never ticked this way. Select all’s tooltip reads “Select all”, or “Deselect all” when all are ticked. It is disabled only when no part on the tab can be ticked.

**Testable behaviours:**
1. Checkboxes at three levels, indented.
2. Select all ticks every tickable part in open groups matching tab/search/filter; collapsed groups untouched.
3. Group checkbox ticks its group’s parts; neither opens/closes groups.
4. Ticked / minus / empty states; clicking ticked or minus clears.
5. Hidden parts never ticked this way.
6. Tooltip “Select all” / “Deselect all”; disabled only when no part can be ticked.

**Screen / labels:** quoted in requirement: “Select all” · “Deselect all” — labels: “Select all”, “Deselect all”

**Data needed:** Open and collapsed groups; a search hiding some parts.

**"As today" / must-not-change:** source sentences (auto-split): «Select all acts on every part staff can tick in the open groups that matches the current tab, search and filter.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R25
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R25: The bar’s count and actions cover the ticked parts that match the current tab, search and filter. A ticked part stays ticked and counted while its group is collapsed, whether ticked on its row, with its group’s checkbox or with select all; the count then says so, for example “12 parts selected, 8 in collapsed groups”. A ticked part hidden by the search or filter stays ticked and is left out until it shows again.

**Testable behaviours:**
1. Tick parts then collapse their group: still ticked and counted, e.g. “12 parts selected, 8 in collapsed groups”.
2. Search hides a ticked part: it stays ticked but left out of count/actions until shown.

**Screen / labels:** quoted in requirement: “12 parts selected, 8 in collapsed groups” — labels: “12 parts selected, 8 in collapsed groups”

**Data needed:** Groups with several parts.

**"As today" / must-not-change:** source sentences (auto-split): «S2-R25: The bar’s count and actions cover the ticked parts that match the current tab, search and filter.»

**Timing / failure:** none stated

**Unclear / conflicting:** Count wording when none are in collapsed groups not given.

**Cross-refs:** none

### S2-R20
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R20: The Inventory tab lists tracked inventory parts at the active location whose Total Qty (a negative count as zero), On order and On draft PO quantities together are at or below Min, which makes it Under-supplied. A part exactly at Min is listed when its Max is above Min. A part with Min blank or 0 isn’t listed. A part whose suggested quantity is 0 isn’t listed. A part with no vendor shows under Vendor Missing with Assign Vendor on its row, which sets the vendor for this order only (S2-R28). Order stays disabled until a vendor is chosen, with the tooltip “Choose a vendor for every ticked part first.” The part’s own vendor is set in today’s Edit Inventory Part dialog (Part Library and Inventory › Create & Edit). For example, with Min 4, Max 10, Total Qty −2, On order 3 and On draft PO 1, the part is listed (0 + 3 + 1 = 4). Its order quantity defaults as in S2-R9. On order and On draft PO count toward this rule but aren’t columns on the Inventory tab.

**Testable behaviours:**
1. Listed when max(Total,0)+On order+On draft ≤ Min; at Min only if Max > Min.
2. Min blank/0 not listed; suggested 0 not listed.
3. Vendorless part under Vendor Missing with Assign Vendor (this order only); Order disabled with “Choose a vendor for every ticked part first.”
4. Example Min 4, Max 10, Total −2, On order 3, On draft 1 → listed.

**Screen / labels:** quoted in requirement: “Choose a vendor for every ticked part first.” — labels: Vendor Missing, Assign Vendor, “Choose a vendor for every ticked part first.”

**Data needed:** Tracked parts at boundaries (below, at Min with Max>Min, at Min with Max=Min, Min blank, Min 0); vendorless part.

**"As today" / must-not-change:** source sentences (auto-split): «Order stays disabled until a vendor is chosen, with the tooltip “Choose a vendor for every ticked part first.” The part’s own vendor is set in today’s Edit Inventory Part dialog (Part Library and Inventory › Create & Edit).» — note: Part’s own vendor set in today’s Edit Inventory Part dialog.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S2-R28, S2-R9

### S2-R27
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R27: The Inventory tab shows these columns, in order: Part Number, Description, Vendor, PO, Bin Location, Total Qty, Min, Max, Cost and Order Qty. Bin Location is the part’s default bin at the active location. Above the table it says “Vendor and Cost here change this order only. The Inventory part is not edited.” It has no work-order sorts. Clicking the Total Qty header first sorts lowest first.

**Testable behaviours:**
1. Inventory columns: Part Number, Description, Vendor, PO, Bin Location, Total Qty, Min, Max, Cost, Order Qty.
2. Bin Location = default bin at active location.
3. Text above table: “Vendor and Cost here change this order only. The Inventory part is not edited.”
4. No work-order sorts; Total Qty first click lowest first.

**Screen / labels:** quoted in requirement: “Vendor and Cost here change this order only. The Inventory part is not edited.” — labels: “Vendor and Cost here change this order only. The Inventory part is not edited.”

**Data needed:** Under-supplied parts with bins.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R21
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R21: On the Inventory tab, Order places a new inventory PO per vendor for the ticked parts straight away (S2-R23). Tasks has no Create Draft PO; staff make drafts with New PO and add parts with Add Part (S3-R14, S2-R4). Ordered parts move to the Receive tab. Receiving them raises Total Qty. Units not yet received stay on the Receive tab (S6-R9).

**Testable behaviours:**
1. Order on Inventory places a new inventory PO per vendor; no Create Draft PO button on Tasks.
2. Ordered parts move to Receive; receiving raises Total Qty; unreceived units stay on Receive.

**Screen / labels:** none stated

**Data needed:** Under-supplied parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** source sentences (auto-split): «S2-R21: On the Inventory tab, Order places a new inventory PO per vendor for the ticked parts straight away (S2-R23).»

**Unclear / conflicting:** none found

**Cross-refs:** S2-R23, S3-R14, S2-R4, S6-R9

### S2-R28
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R28: On the Inventory tab, staff can change a part’s vendor or cost on its row for this order only. The change goes on the inventory PO line and doesn’t edit the Inventory part; the next suggestion uses the part’s own vendor and cost again. Changing the cost needs See Financial Data, as other cost edits do (S16-R5).

**Testable behaviours:**
1. Change vendor/cost on an Inventory row and Order: PO line uses them; Inventory part unchanged; next suggestion uses part’s own vendor/cost.
2. Cost change needs See Financial Data.

**Screen / labels:** none stated

**Data needed:** Under-supplied part; users with/without See Financial Data.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S16-R5

### S2-R22
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R22: Inventory reorders show only on the Inventory tab, never on the Requested or Auth To Order tab.

**Testable behaviours:**
1. Inventory reorders never show on Requested or Auth To Order.

**Screen / labels:** none stated

**Data needed:** Under-supplied part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-R24
Story 2 — Order work-order parts and inventory · section: Requirements

**Verbatim:**

> S2-R24: On the Inventory tab, Order needs Vendor and order management › Create & Edit at the active location, the right that creates inventory POs today (S6-R15). Staff without it can’t tick Inventory parts. Their disabled checkbox and Order show the tooltip “Ordering needs Vendor and order management › Create & Edit.”

**Testable behaviours:**
1. User without Vendor and order management › Create & Edit: Inventory checkboxes and Order disabled with tooltip “Ordering needs Vendor and order management › Create & Edit.”
2. User with it can order.

**Screen / labels:** quoted in requirement: “Ordering needs Vendor and order management › Create & Edit.” — labels: “Ordering needs Vendor and order management › Create & Edit.”

**Data needed:** Two users.

**"As today" / must-not-change:** source sentences (auto-split): «S2-R24: On the Inventory tab, Order needs Vendor and order management › Create & Edit at the active location, the right that creates inventory POs today (S6-R15).»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S6-R15

### S2-N1
Story 2 — Order work-order parts and inventory · section: Negative cases

**Verbatim:**

> S2-N1: Placed or received parts can’t be bought again by adding them to another PO. Recording previously unentered details of the same actual order under S4-R14 is a separate permitted completion action; it is not adding a later purchase or buying an existing need again.

**Testable behaviours:**
1. A placed/received part cannot be added to another PO to buy it again.
2. Entering missing details of the same phone order (S4-R14) is allowed.

**Screen / labels:** none stated

**Data needed:** Placed part; Parts Missing PO.

**"As today" / must-not-change:** source sentences (auto-split): «Recording previously unentered details of the same actual order under S4-R14 is a separate permitted completion action; it is not adding a later purchase or buying an existing need again.»

**Timing / failure:** none stated

**Unclear / conflicting:** How is the block shown (part not offered? message?)

**Cross-refs:** S4-R14

### S2-N2
Story 2 — Order work-order parts and inventory · section: Negative cases

**Verbatim:**

> S2-N2: Keep a vendorless part visible in its applicable task state. For manually recording an actual vendor order in Tasks, staff identify the vendor. An empty separately reserved PO can remain unplaced without a vendor. The existing automatic work-order transition with Require Ordering Parts off follows S4-R1, with missing vendor selection in Receive under S6-R2.

**Testable behaviours:**
1. A vendorless part stays visible in its tab.
2. Ordering it in Tasks requires a vendor.
3. A reserved empty PO can stay unplaced without a vendor.

**Screen / labels:** none stated

**Data needed:** Vendorless parts; reserved empty PO.

**"As today" / must-not-change:** source sentences (auto-split): «The existing automatic work-order transition with Require Ordering Parts off follows S4-R1, with missing vendor selection in Receive under S6-R2.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S4-R1, S6-R2

### S2-N3
Story 2 — Order work-order parts and inventory · section: Negative cases

**Verbatim:**

> S2-N3: Reviewing or confirming a draft does not place the order.

**Testable behaviours:**
1. Open/review/save a draft without Order: it stays Draft, not placed.

**Screen / labels:** none stated

**Data needed:** Draft PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** What does “confirming a draft” mean on screen (Save & Close confirm dialog?)

**Cross-refs:** none

### S2-N4
Story 2 — Order work-order parts and inventory · section: Negative cases

**Verbatim:**

> S2-N4: If a ticked part’s order quantity is blank or 0, Order on the Inventory tab orders nothing and shows “Enter an order quantity for \[part\].”

**Testable behaviours:**
1. On Inventory, blank or 0 order qty and Order: nothing ordered; “Enter an order quantity for [part].”

**Screen / labels:** quoted in requirement: “Enter an order quantity for \[part\].” — labels: “Enter an order quantity for [part].”

**Data needed:** Under-supplied part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** All-or-none: other ticked parts with valid qty also not ordered? (S2-R16 says yes.)

**Cross-refs:** none

### S2-E1
Story 2 — Order work-order parts and inventory · section: Edge cases

**Verbatim:**

> S2-E1: A job with 60 part lines remains grouped by work order. Staff can order its 10 Auth To Order lines while its 5 Requested lines and 3 Vendor Missing lines keep their own states.

**Testable behaviours:**
1. WO with 60 lines: order its 10 Auth To Order lines; 5 Requested and 3 Vendor Missing keep their states.

**Screen / labels:** none stated

**Data needed:** Work order with 60 lines in mixed states.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-E3
Story 2 — Order work-order parts and inventory · section: Edge cases

**Verbatim:**

> S2-E3: On the Inventory tab, staff tick Napa’s Under-supplied filters and hoses, adjust the quantities in the row and choose Order: one inventory PO for Napa. Kenworth’s parts stay listed for a separate order.

**Testable behaviours:**
1. Tick Napa filters and hoses on Inventory, adjust qty, Order: one Napa inventory PO; Kenworth parts stay listed.

**Screen / labels:** none stated

**Data needed:** Under-supplied parts from Napa and Kenworth.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S2-E4
Story 2 — Order work-order parts and inventory · section: Edge cases

**Verbatim:**

> S2-E4: To meet Napa’s free-shipping threshold, staff tick a radiator for work order S2-1057 and brake pads for part sale P2-1062 on the Auth To Order tab and choose Order. Then they tick six filters on the Inventory tab and choose Order. Each part goes to its work-order PO, part-sale PO or a new Napa inventory PO. If Napa sends one invoice for all three POs, receive the covered parts on one vendor invoice under S13-R1, with each original PO traceable.

**Testable behaviours:**
1. Order radiator (S2-1057) and brake pads (P2-1062) from Auth To Order, then filters from Inventory: three POs.
2. Receive one Napa invoice for all three as one vendor invoice, POs traceable.

**Screen / labels:** none stated

**Data needed:** WO and part sale with Napa parts; Napa Under-supplied filters.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S13-R1

### S2-E5
Story 2 — Order work-order parts and inventory · section: Edge cases

**Verbatim:**

> S2-E5: While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator. When the first employee chooses Order, the action pauses and highlights the radiator as already ordered. The brake pads and filters stay ticked to order again. The radiator is ordered only once.

**Testable behaviours:**
1. Two users; user B orders radiator; user A’s Order pauses and highlights radiator; pads and filters stay ticked; radiator ordered once.

**Screen / labels:** none stated

**Data needed:** Two users and browsers.

**"As today" / must-not-change:** none stated

**Timing / failure:** Concurrency. — source sentences (auto-split): «S2-E5: While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator.» | «When the first employee chooses Order, the action pauses and highlights the radiator as already ordered.»

**Unclear / conflicting:** Filters are Inventory tab parts but the example ticks them with Auth To Order parts — ticks clear on tab switch (S2-R13), so they can’t be ticked together.

**Cross-refs:** none

### S2-R10
Story 2 — Order work-order parts and inventory · section: Error handling

**Verbatim:**

> S2-R10: “The purchase order could not be saved. Your entries are kept.” shows as a toast with a Try Again button. Keep selection, quantities and entered costs so staff can correct or retry without creating another order. Show a validation error beside the action that needs attention. Clear that error when staff correct it or leave that form. When the underlying order changes, offer Refresh to load the latest details and keep staff’s entries. Staff review and save separately.

**Testable behaviours:**
1. Force an order save failure: toast “The purchase order could not be saved. Your entries are kept.” with Try Again.
2. Selection, quantities, costs kept; retry creates only one order.
3. Validation error shows beside the action; clears on correction or leaving.
4. If the order changed underneath: Refresh offered, entries kept.

**Screen / labels:** quoted in requirement: “The purchase order could not be saved. Your entries are kept.” — labels: “The purchase order could not be saved. Your entries are kept.”, Try Again, Refresh

**Data needed:** Network failure; two users.

**"As today" / must-not-change:** none stated

**Timing / failure:** Save failure; retry no duplicate. — source sentences (auto-split): «S2-R10: “The purchase order could not be saved.» | «Your entries are kept.” shows as a toast with a Try Again button.»

**Unclear / conflicting:** How is “underlying order changes” detected and where does Refresh show?

**Cross-refs:** none

---

## Story 3: Obtain and share the PO reference

> As an employee ordering parts, I want to obtain a supplier-order reference before entering every part so I can give the vendor the correct number during a phone order.

- Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders › New PO and Settings › Work Orders (Parts section); boards 2.1–2.4, 2.5–2.10 Destination on New PO lines, 3.9 one PO, two vendor orders, 9.10 Add Part on an empty placed PO, 19.1–19.12 the four Parts settings.
- Jira: [SV-6941](https://shopview.atlassian.net/browse/SV-6941)
- Form factor: Mobile-optimized for existing work-order entry points; new purchasing screens remain desktop-first.
- Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- Prerequisites (verbatim): The user can create a PO through the current entry point.

### S3-R1
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R1: Assign the reference immediately when staff reserve a separate PO at the active location. Let them reserve the reference before entering all details and complete those details afterward.

**Testable behaviours:**
1. Reserve a separate PO (New PO → Save as Draft): a PO number is assigned at once.
2. Complete vendor/lines later.

**Screen / labels:** none stated

**Data needed:** User who can create POs.

**"As today" / must-not-change:** none stated

**Timing / failure:** source sentences (auto-split): «S3-R1: Assign the reference immediately when staff reserve a separate PO at the active location.»

**Unclear / conflicting:** Which control is “reserve” — Save as Draft in New PO? No separate Reserve button is named.

**Cross-refs:** none

### S3-R2
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R2: Use one PO per work order, including when the job buys from multiple vendors, except as S3-R17 and S15-R22 allow. By default its PO number is the work-order number, in today’s format: the type letter, the location’s shop number, a dash and the sequence. For example, work order S2-1057 has PO S2-1057, part sale P2-1062 has PO P2-1062, and an inventory PO is numbered like I2-2001. If the client enables alternate numbering, assign that work-order PO one separate generated number and retain its link to the work order. Keep existing assigned references intact.

**Testable behaviours:**
1. A WO’s PO number equals the WO number (S2-1057 → PO S2-1057); part sale P2-1062 → PO P2-1062; inventory PO like I2-2001.
2. A WO buying from two vendors still has one PO.
3. With alternate numbering on, WO PO gets one generated number and stays linked.
4. Existing PO numbers unchanged.

**Screen / labels:** none stated

**Data needed:** Work order, part sale, inventory PO; alternate numbering setting.

**"As today" / must-not-change:** source sentences (auto-split): «By default its PO number is the work-order number, in today’s format: the type letter, the location’s shop number, a dash and the sequence.» | «Keep existing assigned references intact.» — note: Today’s number format.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R17, S15-R22

### S3-R3
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R3: Where a next-number preview is available for separately numbered POs, refresh it each time the new PO action opens. Staff can reserve a number through the new PO action.

**Testable behaviours:**
1. Open New PO twice: next-number preview refreshes each time (where shown).

**Screen / labels:** none stated

**Data needed:** New PO access.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Is a preview shown at all in the New PO modal? Conditional wording.

**Cross-refs:** none

### S3-R4
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R4: Staff quote the number assigned to their created draft, rather than a number seen only in the preview.

**Testable behaviours:**
1. Save the draft: the number shown on the saved draft is the assigned one (may differ from preview).

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R5
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R5: Discarded or abandoned reserved numbers are never reused. A separately generated or reserved PO number is never reused, even after its PO is deleted. With default numbering, a work order’s or part sale’s PO carries the job’s number (S3-R2), so if that PO is deleted and the job orders again, the new PO takes the same number, as today. For example, after PO S2-1057 is deleted, the next purchase for work order S2-1057 goes on a new PO S2-1057.

**Testable behaviours:**
1. Discard a reserved draft, reserve again: the old number is not reused.
2. Delete a generated/reserved-number PO: number never reused.
3. Default numbering: delete PO S2-1057 and order again for S2-1057: new PO S2-1057.

**Screen / labels:** none stated

**Data needed:** Reserved draft; WO PO with default numbering.

**"As today" / must-not-change:** source sentences (auto-split): «With default numbering, a work order’s or part sale’s PO carries the job’s number (S3-R2), so if that PO is deleted and the job orders again, the new PO takes the same number, as today.» — note: Same number after deletion with default numbering, as today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R2

### S3-R6
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R6: Staff may email, print or download the vendor copy when needed; a phone or website order does not require sending that document.

**Testable behaviours:**
1. Place an order without emailing/printing: allowed.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R7
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R7: An optional vendor copy shows the assigned PO number and only that vendor order’s lines. Draft lines show on it. Exclude every other vendor’s lines. Job, part-sale or inventory references identify the parts without sharing customer names. Download, Send Email and Print keep today’s permissions: Part Library and Inventory › View to download or print, and › Create & Edit to email. The copy shows each line’s cost and the order total, as today, because it is for the vendor. This is the one exception to S16-R5.

**Testable behaviours:**
1. Vendor copy shows the PO number and only that vendor order’s lines, including Draft lines.
2. Destinations show job/part-sale/inventory references without customer names.
3. Download/Print need Part Library and Inventory › View; Send Email needs › Create & Edit.
4. Copy shows each line’s cost and order total.

**Screen / labels:** labels: Download, Send Email, Print

**Data needed:** WO PO with two vendor orders; users with differing rights.

**"As today" / must-not-change:** source sentences (auto-split): «Download, Send Email and Print keep today’s permissions: Part Library and Inventory › View to download or print, and › Create & Edit to email.» | «The copy shows each line’s cost and the order total, as today, because it is for the vendor.» — note: Today’s permissions and cost display.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S16-R5

### S3-R10
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R10: An optional emailed, printed or downloaded vendor copy identifies the selected vendor order’s recorded Draft or Ordered state when generated, alongside its assigned PO reference and permitted line destinations. Sending or generating the copy is not proof of actual ordering and never itself changes placement state; do not label an unplaced draft as a confirmed order.

**Testable behaviours:**
1. Vendor copy of a Draft order shows Draft state, not confirmed.
2. Generating/sending the copy does not change placement.

**Screen / labels:** labels: Draft, Ordered

**Data needed:** Draft and placed vendor orders.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** How is the state labelled on the copy?

**Cross-refs:** none

### S3-R11
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R11: When staff record another purchase on an open work order, ShopView automatically shows its assigned PO number and records the new vendor order separately under that same PO. The employee does not need to re-enter the number. This applies under both numbering settings, including purchases from another vendor and purchases made after all earlier parts were received. Each vendor’s invoice for those orders is its own vendor invoice (S13-R14).

**Testable behaviours:**
1. Order another part on an open WO: same PO number shown, new vendor order recorded separately.
2. Works for another vendor and after earlier parts were fully received, under both numbering settings.

**Screen / labels:** none stated

**Data needed:** Open WO with a fully received PO; two vendors.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S13-R14

### S3-R12
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R12: Staff who can open Settings › Work Orders today, which needs Settings › App Settings, manage the Alternate purchase order numbering switch there, below today’s three Parts switches. Use the client’s numbering setting in effect when a work-order PO number is first assigned, including on a work order that was already open. Changing the setting never renumbers an existing assigned PO. A generated alternate number uses the letter A, the location’s number as today’s PO numbers show it, and its own counter per location, for example A2-3001, so it never equals a work-order number.

**Testable behaviours:**
1. Settings › Work Orders, Parts section: Alternate purchase order numbering switch below the three existing switches (needs Settings › App Settings).
2. Turn on, first PO on an already open WO: gets A2-3001-style number.
3. Existing POs not renumbered.
4. Counter per location; never equals a WO number.

**Screen / labels:** labels: Settings › Work Orders, Alternate purchase order numbering

**Data needed:** User with Settings › App Settings; open WO without PO.

**"As today" / must-not-change:** source sentences (auto-split): «S3-R12: Staff who can open Settings › Work Orders today, which needs Settings › App Settings, manage the Alternate purchase order numbering switch there, below today’s three Parts switches.» | «Changing the setting never renumbers an existing assigned PO.» | «A generated alternate number uses the letter A, the location’s number as today’s PO numbers show it, and its own counter per location, for example A2-3001, so it never equals a work-order number.» — note: Settings access as today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R13
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R13: New PO opens today’s New Purchase Order modal. Each part line adds a Destination box, below Description and next to Quantity (S3-R21).

**Testable behaviours:**
1. New PO opens today’s New Purchase Order modal; each line has a Destination box below Description, next to Quantity.

**Screen / labels:** labels: New Purchase Order, Destination

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «S3-R13: New PO opens today’s New Purchase Order modal.» — note: Today’s modal.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R21

### S3-R14
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R14: With a vendor and at least one part, each with a destination, Save & Close saves a placed PO, as today. With no vendor, no parts or a part with no destination, Save & Close opens the confirm “Save now and add the details later?” (§8). Cancel returns to the modal with the entries kept. Save as Draft saves a Draft PO with its number, even with no vendor or lines.

**Testable behaviours:**
1. Vendor + ≥1 part with destinations: Save & Close saves a placed PO.
2. No vendor / no parts / no destination: Save & Close opens confirm “Save now and add the details later?”; Cancel returns with entries.
3. Save as Draft saves a numbered Draft PO even with no vendor/lines.

**Screen / labels:** quoted in requirement: “Save now and add the details later?” — labels: Save & Close, “Save now and add the details later?”, Cancel, Save as Draft

**Data needed:** New PO access.

**"As today" / must-not-change:** source sentences (auto-split): «S3-R14: With a vendor and at least one part, each with a destination, Save & Close saves a placed PO, as today.» — note: Placed on Save & Close as today.

**Timing / failure:** none stated

**Unclear / conflicting:** Confirm dialog body and other button are in §8 (other PRD part).

**Cross-refs:** §8 (dialog texts, other PRD part)

### S3-R15
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R15: A Draft PO with no vendor, no lines or a line with no destination is a draft on Tasks until all are added. A placed PO flagged Parts Missing (S4-R13) is a draft too, until Order Details Complete (S4-R14), and so is a PO whose vendor invoice is held for a missing Freight account: Freight account needed in Accounting Hub (S18-R5, S13-R23), or Freight Account Needed in QB Unexported for QuickBooks clients (S18-R12). While any PO is a draft, the Tasks toolbar shows a secondary Drafts button with their count, for example “Drafts (6)” (S1-R36). With none, the button is hidden. It opens the Drafts modal with a table of those POs, newest first. Each row shows the PO number, what is missing (Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one), the vendor, Created By and the Created On date. The Purchase Orders page has no Drafts button. Each row has Open PO. The modal has Close. Staff add the vendor and lines from the modal (S3-R20, S4-R16), or with Add Part on PO detail (S2-R4), then receive them (S6-R15). A Draft PO saved with no lines isn’t discarded automatically.

**Testable behaviours:**
1. Drafts button shows “Drafts (N)” when any draft exists; hidden when none.
2. Drafts modal lists POs newest first with PO number, what is missing, vendor, Created By, Created On, Open PO; Close.
3. Missing values: Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or several.
4. Purchase Orders page has no Drafts button.
5. Draft with no lines is not discarded automatically.

**Screen / labels:** quoted in requirement: “Drafts (6)” — labels: “Drafts (6)”, Vendor Missing, Parts Missing, Destination Missing, Freight Hold, Created By, Created On, Open PO, Close

**Data needed:** Drafts with each missing reason; Accounting Hub/QuickBooks client without Freight account and a received freight invoice.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** How is “more than one” missing item shown? Freight-held POs are placed/received yet called drafts.

**Cross-refs:** S4-R13, S4-R14, S18-R5, S13-R23, S18-R12, S1-R36, S3-R20, S4-R16, S2-R4, S6-R15

### S3-R20
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R20: Open PO on a Draft PO in the Drafts modal (S3-R15) closes that modal and opens the PO over Tasks in today’s New Purchase Order modal (S3-R13). The modal is filled with the PO’s number, vendor and lines. Staff add what is missing and save there under S3-R14’s rules, without leaving Tasks. Closing the modal returns to Tasks as staff left it. On a row whose only missing item is Freight Hold, Open PO closes the Drafts modal and opens PO detail.

**Testable behaviours:**
1. Open PO on a Draft in Drafts modal: modal closes, PO opens over Tasks in New Purchase Order modal prefilled.
2. Add missing details and save (S3-R14 rules); stays on Tasks.
3. Close returns to Tasks unchanged.
4. Freight Hold only: Open PO opens PO detail.

**Screen / labels:** labels: Open PO

**Data needed:** Draft POs; Freight-held PO.

**"As today" / must-not-change:** source sentences (auto-split): «S3-R20: Open PO on a Draft PO in the Drafts modal (S3-R15) closes that modal and opens the PO over Tasks in today’s New Purchase Order modal (S3-R13).»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R15, S3-R13, S3-R14

### S3-R21
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R21: Destination on a New PO part line is the same search as Add Part on Tasks (S1-R48): Inventory at the top, then the work orders and part sales that match what staff type.

**Testable behaviours:**
1. Destination on a New PO line lists Inventory first then matching WOs/part sales.

**Screen / labels:** labels: Destination, Inventory

**Data needed:** Open WOs and part sales.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R48

### S3-R22
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R22: A line’s destination ties it to that work order or part sale. The line shows on that record and on its Tasks row, and Receive puts it there.

**Testable behaviours:**
1. Choose a WO destination: the line shows on that WO and its Tasks row; receiving puts it there.

**Screen / labels:** none stated

**Data needed:** Open WO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R23
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R23: On New PO and on Add Part on PO detail, a line’s Destination starts as Inventory, and staff can choose an open work order or part sale (S13-R9) instead. Elsewhere a line has no destination until staff choose one. A line with no destination is a missing detail under S3-R14 and S3-R15.

**Testable behaviours:**
1. On New PO and PO-detail Add Part, Destination starts as Inventory; can choose an open WO/part sale.
2. Elsewhere no destination until chosen; missing destination is a draft reason.

**Screen / labels:** labels: Destination, Inventory

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Conflicts with S1-R49 (Destination empty from No Parts Yet + Add Part) — which is it?

**Cross-refs:** S13-R9, S3-R14, S3-R15

### S3-R24
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R24: On a Draft PO’s detail, each line’s Destination can be changed with the same search, so staff can complete the PO later.

**Testable behaviours:**
1. On Draft PO detail change a line’s Destination with the same search.

**Screen / labels:** labels: Destination

**Data needed:** Draft PO with lines.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Can a placed PO line’s destination change?

**Cross-refs:** none

### S3-R25
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R25: A PO with no lines, Draft or placed, always needs attention as Parts Missing until it has a line. Order Details Complete (S4-R14) is offered only once the PO has at least one line.

**Testable behaviours:**
1. PO with no lines (Draft or placed) shows Parts Missing until it has a line.
2. Order Details Complete offered only once the PO has a line.

**Screen / labels:** labels: Parts Missing, Order Details Complete

**Data needed:** PO with no lines.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S4-R14

### S3-R26
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R26: Add Part on PO detail asks for a Destination, which starts as Inventory (S3-R23).

**Testable behaviours:**
1. Add Part on PO detail asks for Destination, starting as Inventory.

**Screen / labels:** labels: Add Part, Destination

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R23

### S3-R27
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R27: When a chosen work order has more than one line, saving the part opens “Which line is this part for?” (S1-R48), and the part goes on the line staff choose. A work order with one line uses that line.

**Testable behaviours:**
1. Destination WO with >1 line: saving opens “Which line is this part for?”; part goes on chosen line.
2. WO with one line: no dialog.

**Screen / labels:** quoted in requirement: “Which line is this part for?” — labels: “Which line is this part for?”

**Data needed:** WOs with one and several lines.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R48

### S3-R16
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R16: The vendor copy of each vendor order under a work-order PO lists only that vendor’s parts (S3-R10).

**Testable behaviours:**
1. Vendor copy of each vendor order on a WO PO lists only that vendor’s parts.

**Screen / labels:** none stated

**Data needed:** WO PO with two vendors.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R10

### S3-R17
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R17: When staff put a work-order or part-sale part on a reserved PO that is still Draft, the reserved PO becomes that destination’s PO only if the destination has no PO. It then takes the destination’s PO number under S3-R2. Otherwise the part goes on the destination’s existing PO. Either way the reserved number is released and never reused (S3-R5). For example, with default numbering, PO I2-1050 is reserved for a radiator for work order S2-1057, which has no PO yet: the PO becomes PO S2-1057. If S2-1057 already has PO S2-1057, the radiator goes on it. In both cases I2-1050 is never used again. If a job’s PO is later deleted, the job’s next PO is numbered under S3-R5. A reserved PO already marked Placed after a phone order (S4-R13) keeps its number: the part goes on it, and the job lists it among its POs, as for a work order with several POs (S15-R22).

**Testable behaviours:**
1. Put a WO part on reserved Draft I2-1050 when WO has no PO: PO becomes PO S2-1057.
2. When WO already has PO S2-1057: part goes there.
3. I2-1050 is never used again.
4. Reserved PO already placed via phone order keeps its number; WO lists it among its POs.

**Screen / labels:** none stated

**Data needed:** Reserved Draft PO; WO with and without PO; placed reserved PO.

**"As today" / must-not-change:** source sentences (auto-split): «Otherwise the part goes on the destination’s existing PO.»

**Timing / failure:** none stated

**Unclear / conflicting:** Renumbering a reserved PO conflicts with S3-N2 (no renumbering). With alternate numbering on, what number does it take? In the second case, what happens to the reserved Draft PO itself (stays empty, deleted)?

**Cross-refs:** S3-R2, S3-R5, S4-R13, S15-R22

### S3-R18
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R18: A part sale has one PO, as a work order does. A later purchase for a part sale goes on its existing PO as a separate vendor order (S3-R11), including a reorder after the sale is invoiced or paid (S5-R24).

**Testable behaviours:**
1. A part sale has one PO; a later purchase (also after invoicing) goes on the existing PO as a separate vendor order.

**Screen / labels:** none stated

**Data needed:** Part sale with a PO; invoiced part sale.

**"As today" / must-not-change:** source sentences (auto-split): «A later purchase for a part sale goes on its existing PO as a separate vendor order (S3-R11), including a reorder after the sale is invoiced or paid (S5-R24).»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R11, S5-R24

### S3-R19
Story 3 — Obtain and share the PO reference · section: Requirements

**Verbatim:**

> S3-R19: ShopView never generates a PO number that a work order or another PO already uses. If the next generated number is taken, it uses the next free number.

**Testable behaviours:**
1. Generated PO numbers never duplicate a WO or PO number; a taken number is skipped.

**Screen / labels:** none stated

**Data needed:** Hard to force a collision manually.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Not testable by hand without crafted data.

**Cross-refs:** none

### S3-N1
Story 3 — Obtain and share the PO reference · section: Negative cases

**Verbatim:**

> S3-N1: Emailing, printing or downloading does not mark the order placed.

**Testable behaviours:**
1. Email/print/download a Draft PO: it remains Draft.

**Screen / labels:** none stated

**Data needed:** Draft PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-N2
Story 3 — Obtain and share the PO reference · section: Negative cases

**Verbatim:**

> S3-N2: An existing PO is not renumbered to fit the new sequence.

**Testable behaviours:**
1. Turn alternate numbering on/off: existing POs keep their numbers.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «S3-N2: An existing PO is not renumbered to fit the new sequence.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-E1
Story 3 — Obtain and share the PO reference · section: Edge cases

**Verbatim:**

> S3-E1: If another employee takes the previewed number first, the created draft receives the next available number and shows its actual assigned reference.

**Testable behaviours:**
1. Two users open New PO; one saves first; the other’s draft gets the next number and shows it.

**Screen / labels:** none stated

**Data needed:** Two users.

**"As today" / must-not-change:** none stated

**Timing / failure:** Concurrency. — source sentences (auto-split): «S3-E1: If another employee takes the previewed number first, the created draft receives the next available number and shows its actual assigned reference.»

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-E2
Story 3 — Obtain and share the PO reference · section: Edge cases

**Verbatim:**

> S3-E2: Staff reserve PO I2-1050 before choosing where to buy a radiator. It stays Draft with Vendor Missing while they obtain prices. When they choose Northline, they assign Northline to that draft and keep PO I2-1050. They then explicitly confirm the order they placed with Northline.

**Testable behaviours:**
1. Reserve I2-1050, Vendor Missing; assign Northline later; number kept; then confirm with Order.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-E3
Story 3 — Obtain and share the PO reference · section: Edge cases

**Verbatim:**

> S3-E3: Work order S2-1057 orders a radiator from Napa and brake pads from Northline. Both vendors get PO S2-1057: one work-order PO, two vendor orders, two vendor invoices. Napa’s copy lists only the radiator, and Northline’s lists only the brake pads. With alternate PO numbering on, both orders carry the work order’s one generated PO number instead.

**Testable behaviours:**
1. S2-1057 orders from Napa and Northline: both under PO S2-1057, two vendor copies each with own parts; alternate numbering: one generated number.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-E4
Story 3 — Obtain and share the PO reference · section: Edge cases

**Verbatim:**

> S3-E4: PO I2-1050 was reserved and marked Placed after a phone order to Napa. Staff enter work order S2-1057’s radiator on it. The PO stays I2-1050, global search and Receive find it by I2-1050, and S2-1057 lists it among its POs.

**Testable behaviours:**
1. Placed reserved I2-1050 with radiator for S2-1057: PO stays I2-1050; global search and Receive find it; S2-1057 lists it.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R8
Story 3 — Obtain and share the PO reference · section: Error handling

**Verbatim:**

> S3-R8: “The PO number could not be reserved.” shows with a Try Again button. Do not show the preview as an assigned reference or create two POs when staff retry.

**Testable behaviours:**
1. Force reservation failure: “The PO number could not be reserved.” with Try Again; retry creates one PO; preview not shown as assigned.

**Screen / labels:** quoted in requirement: “The PO number could not be reserved.” — labels: “The PO number could not be reserved.”, Try Again

**Data needed:** Network failure.

**"As today" / must-not-change:** none stated

**Timing / failure:** Failure + retry no duplicate. — source sentences (auto-split): «S3-R8: “The PO number could not be reserved.” shows with a Try Again button.»

**Unclear / conflicting:** none found

**Cross-refs:** none

### S3-R9
Story 3 — Obtain and share the PO reference · section: Error handling

**Verbatim:**

> S3-R9: “The PO could not be emailed.” shows with a Try Again button. Keep the PO and its placement state; record only the actual send outcome, not a fabricated successful email.

**Testable behaviours:**
1. Force email failure: “The PO could not be emailed.” with Try Again; PO and state kept; no false success recorded.

**Screen / labels:** quoted in requirement: “The PO could not be emailed.” — labels: “The PO could not be emailed.”, Try Again

**Data needed:** Email failure (invalid vendor email?).

**"As today" / must-not-change:** none stated

**Timing / failure:** Failure. — source sentences (auto-split): «S3-R9: “The PO could not be emailed.” shows with a Try Again button.»

**Unclear / conflicting:** How can a tester force an email failure?

**Cross-refs:** none

---

## Story 4: Hold estimates and confirm actual placement

> As an employee ordering parts, I want to separate preparation from a confirmed vendor order so I can avoid placing a quote or unauthorized work by accident.

- Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › Purchase Orders › New PO and PO detail; boards 2.1 New PO, 2.2 Save & Close with no vendor or no parts: confirm Save as Draft, 2.3 saved as a Draft, details added later, 9.2 PO detail (Order and the Parts Missing flag), 9.8 a Parts Missing PO opened over Tasks.
- Jira: [SV-13717](https://shopview.atlassian.net/browse/SV-13717)
- Form factor: Mobile-optimized for existing work-order placement actions; the receiving part of a combined action remains desktop-first.
- Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size.
- Prerequisites (verbatim): The PO is available under the current entry point. Placement follows Story 16’s permission.

### S4-R1
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R1: When Require Ordering Parts is on, staff use the separate Order action for eligible work-order and part-sale parts. When it is off, approval, or a part sale’s authorization, moves eligible vendor-sourced parts to the Receive tab and creates or reuses the job’s PO even if the vendor is blank (S1-R15). Tasks reflects the same state. The status change records the part in ShopView; staff arrange the order with the supplier. If the vendor is still blank at receiving, apply S6-R2. With the setting off, approval, or a part sale’s authorization, starts visibility and the delivery clock (S1-R7). Deletion safeguards and Undo follow Story 5.

**Testable behaviours:**
1. Setting on: eligible parts need Order.
2. Setting off: approval / part-sale authorization moves parts to Receive and creates or reuses the job PO, even with blank vendor.
3. Tasks shows the same state.
4. Blank vendor at receipt is chosen in Receive (S6-R2).
5. Setting off: clock starts on approval.

**Screen / labels:** none stated

**Data needed:** Require Ordering Parts on/off; approved vendor parts with and without vendor; part sale.

**"As today" / must-not-change:** note: Existing automatic transition with the setting off.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R15, S6-R2, S1-R7

### S4-R2
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R2: Approval of an estimate line makes its eligible vendor parts ready for the Order action where manual ordering is required. If the work order advances eligible parts automatically under the client’s setting, show that same receiving state in both entry points.

**Testable behaviours:**
1. Approve an estimate line: its vendor parts become ready for Order (setting on) or Receive (setting off) in both entry points.

**Screen / labels:** none stated

**Data needed:** Estimate with vendor parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-R3
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R3: Where part lines are already prepared, separate the parts actually being ordered from unapproved or declined parts not being ordered. On the work order, only Auth To Order parts can be ordered (S4-R15). Nothing starts ticked in Tasks (S2-R2). Later recording of an original phone order must identify only what was actually purchased on that order; other estimate needs remain held rather than being silently added to the commitment.

**Testable behaviours:**
1. On the work order only Auth To Order parts can be ordered.
2. Nothing starts ticked on Tasks.
3. Late phone-order entry adds only purchased parts.

**Screen / labels:** none stated

**Data needed:** WO with approved and unapproved parts.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S4-R15, S2-R2

### S4-R15
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R15: On the work order, each Auth To Order part has a blue Order button in its row, as today. It orders only that part. A part with no vendor can be ordered, as today, and staff choose its vendor in Receive (S6-R2).

**Testable behaviours:**
1. Each Auth To Order part on the WO has a blue Order button; it orders only that part.
2. A vendorless part can be ordered on the WO; vendor chosen in Receive.

**Screen / labels:** labels: Order

**Data needed:** WO with approved parts with and without vendor.

**"As today" / must-not-change:** source sentences (auto-split): «S4-R15: On the work order, each Auth To Order part has a blue Order button in its row, as today.» | «A part with no vendor can be ordered, as today, and staff choose its vendor in Receive (S6-R2).» — note: As today.

**Timing / failure:** none stated

**Unclear / conflicting:** Differs from Tasks (S1-R25 blocks Order for Vendor Missing).

**Cross-refs:** S6-R2

### S4-R19
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R19: Completing a work-order line doesn’t take Order away from its Auth To Order parts. They keep their Order button on the work order and stay on the Tasks Auth To Order tab until they are ordered. Today Order disappears once the line is completed.

**Testable behaviours:**
1. Complete a work-order line with an unordered Auth To Order part: Order button stays on the WO and part stays on Auth To Order.

**Screen / labels:** labels: Order

**Data needed:** WO line with an approved unordered vendor part.

**"As today" / must-not-change:** source sentences (auto-split): «Today Order disappears once the line is completed.» — note: Change: today Order disappears once the line is completed.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-R4
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R4: A held part that is approved later becomes ready to order. Earlier order history stays intact when staff record the later purchase.

**Testable behaviours:**
1. A held part approved later becomes orderable; earlier order history remains.

**Screen / labels:** none stated

**Data needed:** WO with an earlier order and a later-approved part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-R5
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R5: Record a later actual purchase on an open work order as a separate order under its existing PO reference, under either numbering setting and even if the prior purchase was fully received. Record the vendor and the lines committed on each order so purchases from different vendors stay separate on the same PO. A price check or delivery follow-up does not create an order. Keep a backorder on the original purchase.

**Testable behaviours:**
1. A later purchase on an open WO is a separate order under the same PO, even after full receipt; vendors kept separate; backorder stays on original order.

**Screen / labels:** none stated

**Data needed:** WO with fully received PO.

**"As today" / must-not-change:** source sentences (auto-split): «S4-R5: Record a later actual purchase on an open work order as a separate order under its existing PO reference, under either numbering setting and even if the prior purchase was fully received.»

**Timing / failure:** none stated

**Unclear / conflicting:** “Keep a backorder on the original purchase” — how shown?

**Cross-refs:** none

### S4-R6
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R6: Staff can use the existing Order action from the job or Tasks workspace. The action advances the lines actually ordered straight to the Receive tab.

**Testable behaviours:**
1. Order from job or Tasks: ordered lines go straight to Receive.

**Screen / labels:** labels: Order

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «S4-R6: Staff can use the existing Order action from the job or Tasks workspace.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-R9
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R9: If goods and the vendor invoice arrive before placement was recorded, staff with the destination’s ordering permission (S16-R4) and the line’s receiving permission (S16-R20) can confirm the order and receive the actual quantities together.

**Testable behaviours:**
1. Parts arrive before placement: staff with ordering and receiving rights receive a Draft line; it is placed and received together.

**Screen / labels:** none stated

**Data needed:** PO with Draft lines; user with both rights; user with only one.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** What does a user with only receiving right see for Draft lines?

**Cross-refs:** S16-R4, S16-R20

### S4-R13
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R13: Once a real phone order has been given to the selected vendor, staff with the existing placement permission record it with Order on PO detail, before entering its original part lines. On a Draft PO, PO detail shows Vendor, Phoned in at and Order. Retain the PO number, the vendor for that order and its placement history, and show the Parts Missing flag on the PO and on the Tasks workspace while those details are incomplete. Zero entered lines does not make this an unused draft, a completed delivery or proof that every required part arrived; do not automatically receive anything or create a vendor invoice from the confirmation.

**Testable behaviours:**
1. On a Draft PO detail: Vendor, Phoned in at and Order show.
2. Order with no lines: PO placed, number/vendor/history kept, Parts Missing flag on PO and Tasks.
3. No receipt or vendor invoice created.

**Screen / labels:** labels: Vendor, Phoned in at, Order, Parts Missing

**Data needed:** Draft PO with vendor, no lines; user with placement permission.

**"As today" / must-not-change:** source sentences (auto-split): «S4-R13: Once a real phone order has been given to the selected vendor, staff with the existing placement permission record it with Order on PO detail, before entering its original part lines.»

**Timing / failure:** none stated

**Unclear / conflicting:** “Phoned in at” field: required? default? future time allowed? format?

**Cross-refs:** none

### S4-R14
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R14: Authorized staff can subsequently enter the missing parts and quantities belonging to that same original confirmed order on its existing PO with Add Part on PO detail (S2-R29) or in the modal on Tasks (S4-R16), subject to the existing part, location, cost and financial permissions. Retain the actual order confirmation separately from the employee/time of later data entry; do not backdate Added to PO, duplicate an existing purchasing need/receipt or bypass paid or partially paid document locks. Keep the Parts Missing flag through partial entry and clear it only when staff complete and save that original order’s details with Order Details Complete, in that modal or on PO detail; merely opening the PO does not clear it. Record a later purchase for an open work order separately on its existing PO under S4-R5. A later purchase on a standalone inventory PO is added with Add Part (S2-R4). This completion action does not make the placed PO eligible for general draft consolidation or silently receive/vendor invoice its lines.

**Testable behaviours:**
1. Add missing parts on the Parts Missing PO (Add Part on PO detail or modal on Tasks); flag stays through partial saves.
2. Order Details Complete (modal or PO detail) clears the flag; opening the PO doesn’t.
3. Original confirmation time kept separately from data-entry time/user.

**Screen / labels:** labels: Order Details Complete, Parts Missing

**Data needed:** Parts Missing PO.

**"As today" / must-not-change:** source sentences (auto-split): «S4-R14: Authorized staff can subsequently enter the missing parts and quantities belonging to that same original confirmed order on its existing PO with Add Part on PO detail (S2-R29) or in the modal on Tasks (S4-R16), subject to the existing part, location, cost and financial permissions.» | «Retain the actual order confirmation separately from the employee/time of later data entry; do not backdate Added to PO, duplicate an existing purchasing need/receipt or bypass paid or partially paid document locks.» | «Record a later purchase for an open work order separately on its existing PO under S4-R5.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S2-R29, S4-R16, S4-R5, S2-R4

### S4-R16
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R16: Open PO on a PO flagged Parts Missing in the Tasks Drafts modal (S3-R15) closes that modal and opens the PO over Tasks in the Add Part modal (S2-R29), without leaving Tasks. Closing the modal returns to Tasks as staff left it, as in S3-R20.

**Testable behaviours:**
1. Open PO on a Parts Missing row in Drafts: Add Part modal opens over Tasks; Close returns to Tasks as left.

**Screen / labels:** labels: Open PO

**Data needed:** Parts Missing PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S3-R15, S2-R29, S3-R20

### S4-R17
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R17: The modal shows the vendor, Ordered and Parts Missing, and when the order was phoned in and recorded, and by whom, for example “Phoned in at 09:00, recorded 12:14 by Dana Wells”. Open PO, for example Open PO I2-1050, goes to PO detail; it shows only when the modal is opened from Tasks. Order Details Complete sits before Save & Close and works as on PO detail (S4-R14).

**Testable behaviours:**
1. Modal shows vendor, Ordered, Parts Missing and e.g. “Phoned in at 09:00, recorded 12:14 by Dana Wells”.
2. Open PO I2-1050 goes to PO detail, shown only when opened from Tasks.
3. Order Details Complete is before Save & Close.

**Screen / labels:** quoted in requirement: “Phoned in at 09:00, recorded 12:14 by Dana Wells” — labels: “Phoned in at 09:00, recorded 12:14 by Dana Wells”, Open PO, Order Details Complete, Save & Close

**Data needed:** Parts Missing PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Time format (12/24 h, date shown?)

**Cross-refs:** S4-R14

### S4-R18
Story 4 — Hold estimates and confirm actual placement · section: Requirements

**Verbatim:**

> S4-R18: While parts added in the modal are unsaved, Order Details Complete is disabled with the tooltip “Save the parts you added first, or remove them.” It never saves them silently.

**Testable behaviours:**
1. Add parts in the modal without saving: Order Details Complete disabled, tooltip “Save the parts you added first, or remove them.”

**Screen / labels:** quoted in requirement: “Save the parts you added first, or remove them.” — labels: “Save the parts you added first, or remove them.”

**Data needed:** Parts Missing PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-N1
Story 4 — Hold estimates and confirm actual placement · section: Negative cases

**Verbatim:**

> S4-N1: Emailing, printing, downloading or opening a PO leaves placement unchanged. Estimate approval follows the existing Require Ordering Parts setting in S4-R1.

**Testable behaviours:**
1. Email/print/download/open a PO: placement unchanged.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «S4-N1: Emailing, printing, downloading or opening a PO leaves placement unchanged.» | «Estimate approval follows the existing Require Ordering Parts setting in S4-R1.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S4-R1

### S4-N2
Story 4 — Hold estimates and confirm actual placement · section: Negative cases

**Verbatim:**

> S4-N2: Confirming one vendor order does not place any other order or draft, including orders that share the same work-order PO.

**Testable behaviours:**
1. Order one vendor order on a WO PO with two vendor orders: the other stays Draft.

**Screen / labels:** none stated

**Data needed:** WO PO with two Draft vendor orders.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-N3
Story 4 — Hold estimates and confirm actual placement · section: Negative cases

**Verbatim:**

> S4-N3: Without a selected vendor, staff can retain the reserved draft but cannot confirm placement. Keep its number, entries and Draft state and prompt staff to choose a vendor; do not silently create a supplier, choose one or discard the reservation.

**Testable behaviours:**
1. Draft without vendor: can be saved, cannot be placed; prompted to choose a vendor; nothing created or discarded.

**Screen / labels:** none stated

**Data needed:** Vendorless Draft.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-N4
Story 4 — Hold estimates and confirm actual placement · section: Negative cases

**Verbatim:**

> S4-N4: An empty draft, price inquiry or quote does not qualify as an actual order. Late original-order entry cannot be used to append a genuinely later purchase, silently move another placed/received purchase, change vendor identity, fabricate an earlier history event or erase an unresolved actual commitment.

**Testable behaviours:**
1. Empty draft/quote is not an order; late entry can’t add later purchases, move other purchases, change vendor or fake history.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Mostly controls; which visible blocks exist?

**Cross-refs:** none

### S4-E1
Story 4 — Hold estimates and confirm actual placement · section: Edge cases

**Verbatim:**

> S4-E1: A phone order can be recorded afterwards; staff confirm its actual placement rather than pretending the PO document was sent. Staff enter the time the order was phoned in; history shows both that time and when it was recorded.

**Testable behaviours:**
1. Record a phone order later with its phoned-in time; history shows both times.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-E4
Story 4 — Hold estimates and confirm actual placement · section: Edge cases

**Verbatim:**

> S4-E4: Staff reserve PO I2-1050, select Northline and record the real phone order at 09:00. The Parts Missing flag stays visible until the original lines are entered. No receipt or vendor invoice is created by entering the order. A later 15:00 purchase has its own ordering history and is distinguishable from adding missing details for the 09:00 order.

**Testable behaviours:**
1. Reserve I2-1050, Northline, Order at 09:00; flag until lines entered; no receipt/invoice; 15:00 later purchase has own history.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S4-R10
Story 4 — Hold estimates and confirm actual placement · section: Error handling

**Verbatim:**

> S4-R10: “Placement could not be confirmed. Check the PO and try again.” Retain the last confirmed state; do not show Ordered until the action succeeds.

**Testable behaviours:**
1. Force placement failure: “Placement could not be confirmed. Check the PO and try again.”; state stays as before; no Ordered shown.

**Screen / labels:** quoted in requirement: “Placement could not be confirmed. Check the PO and try again.” — labels: “Placement could not be confirmed. Check the PO and try again.”

**Data needed:** Network failure.

**"As today" / must-not-change:** none stated

**Timing / failure:** Failure. — source sentences (auto-split): «S4-R10: “Placement could not be confirmed.» | «Check the PO and try again.” Retain the last confirmed state; do not show Ordered until the action succeeds.»

**Unclear / conflicting:** Try Again button? Not stated (others have one).

**Cross-refs:** none

### S4-R12
Story 4 — Hold estimates and confirm actual placement · section: Error handling

**Verbatim:**

> S4-R12: “Choose a vendor before ordering this PO.” It shows beside Order on PO detail, and Order stays disabled until a vendor is chosen. The reserved number, entries and Draft state are kept. This validation does not prevent saving the vendorless draft.

**Testable behaviours:**
1. Draft without vendor on PO detail: “Choose a vendor before ordering this PO.” beside Order; Order disabled; draft still savable.

**Screen / labels:** quoted in requirement: “Choose a vendor before ordering this PO.” — labels: “Choose a vendor before ordering this PO.”

**Data needed:** Vendorless Draft PO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Is the message always visible or only on hover/click?

**Cross-refs:** none

---

## Story 5: Correct preparation and resolve actual commitments

> As a parts person, I want to correct mistakes without erasing real purchases so I can keep the job need and supplier history truthful.

- Design: [V2 working design](https://claude.ai/artifact/EGZySpWd8PyEb7DSxmiHsV) · Main › PO detail (Undo Placement, Discard Draft, Cancel and Delete PO dialogs) and Main › Work Orders (Delete Work Order); boards 8.1–8.3, 1.4 Undo Placement from Tasks, 8.4 Delete Work Order, as today, 8.8 Delete PO dialog, 17.11 PO detail ⋮ with Delete PO, 8.9 Delete a part or line on a placed vendor order.
- Jira: [SV-13718](https://shopview.atlassian.net/browse/SV-13718)
- Form factor: Mobile-optimized for existing work-order actions; purchasing administration remains desktop-first.
- Phone: later for Tasks and receiving; existing work-order screens apply these rules on every screen size, including S5-R20’s warning.
- Prerequisites (verbatim): The current entry-point permission applies. Discarding a draft and deleting a PO use the right that removes a PO line today, Vendor and order management › Delete, as today. Cancel needs only the right to receive the line (S5-R5). On a work-order PO, removing an unplaced part uses the work-order ordering permission (S16-R4).

### S5-R1
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R1: Staff who can mark a vendor order placed can undo a mistaken placement of that vendor order from the same screen, before any of its units are received, after confirming that no actual order was given to the vendor. On PO detail, Undo Placement isn’t offered for a part that reached the Receive tab by approval alone; on the Tasks Receive bar it is disabled with S5-N6’s tooltip. A discarded draft, an undone placement or a cancelled quantity can’t be restored; each asks for confirmation first, as today.

**Testable behaviours:**
1. Placement user can Undo Placement before any receipt, after confirming no order was given.
2. PO detail: no Undo Placement for parts that reached Receive by approval alone; Tasks bar: disabled with S5-N6’s tooltip.
3. Discard, undo and cancel each ask for confirmation and can’t be restored.

**Screen / labels:** labels: Undo Placement

**Data needed:** Placed vendor order with nothing received; approval-only part (setting off).

**"As today" / must-not-change:** source sentences (auto-split): «A discarded draft, an undone placement or a cancelled quantity can’t be restored; each asks for confirmation first, as today.»

**Timing / failure:** none stated

**Unclear / conflicting:** S5-N6 has no tooltip text — the tooltip wording is missing. “as today” for Undo Placement confirmation (is Undo existing today?).

**Cross-refs:** S5-N6

### S5-R2
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R2: Undo Placement requires a reason and records the actor, time and previous/new state. It does not cancel an actual supplier order.

**Testable behaviours:**
1. Undo Placement requires a reason; actor, time, previous/new state recorded.

**Screen / labels:** none stated

**Data needed:** Placed vendor order.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Reason: free text or list? Required min length?

**Cross-refs:** none

### S5-R3
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R3: Removing an unplaced part from a draft leaves its work-order need intact and visible in the applicable task view.

**Testable behaviours:**
1. Remove an unplaced part from a draft: WO need stays visible on its tab.

**Screen / labels:** none stated

**Data needed:** Draft PO with a WO part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-R4
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R4: Staff discard a whole Draft PO with Discard Draft. Its dialog has the checkbox “I confirm nothing was actually ordered or received”, and Discard Draft stays disabled until it is ticked. Its work-order needs remain and its number/history are retained.

**Testable behaviours:**
1. Discard Draft dialog has checkbox “I confirm nothing was actually ordered or received”; button disabled until ticked.
2. After discard: WO needs remain; number/history retained.

**Screen / labels:** quoted in requirement: “I confirm nothing was actually ordered or received” — labels: Discard Draft, “I confirm nothing was actually ordered or received”

**Data needed:** Draft PO with WO lines; user with Vendor and order management › Delete.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Where is a discarded PO’s history seen?

**Cross-refs:** none

### S5-R5
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R5: Staff who can receive a PO line can cancel its quantity still to be received with Cancel, on Receive Parts (S6-R40) or on PO detail. A plain confirmation titled “Cancel the \[N\] \[part\] not yet received?” says “The unreceived \[N\] of \[part\] will be cancelled on the order. What was received stays. It is recorded in the PO history.”, with Keep on Order and Cancel, as deleting a part from a placed order does (S5-R20). The cancellation is recorded in the PO’s History with who and when. Received units are never cancelled. Neither Receive Parts nor the bulk receive page asks for today’s Delivery status after a short receipt; the rest stays on the PO until it arrives or is cancelled with Cancel. Cancel is also in the Status column of a partly received part on the Tasks Receive tab (S1-R39). On a work-order or part-sale line, the confirmation carries the tick box in S5-R6. A job part with units received and the rest cancelled shows the status Received and Cancelled.

**Testable behaviours:**
1. Cancel on Receive Parts or PO detail (receive right): dialog “Cancel the [N] [part] not yet received?” with “The unreceived [N] of [part] will be cancelled on the order. What was received stays. It is recorded in the PO history.”, Keep on Order, Cancel.
2. History records who/when; received units never cancelled.
3. No Delivery status question after a short receipt.
4. Cancel in Tasks Receive Status column.
5. Job part with some received and rest cancelled shows Received and Cancelled.

**Screen / labels:** quoted in requirement: “Cancel the \[N\] \[part\] not yet received?” · “The unreceived \[N\] of \[part\] will be cancelled on the order. What was received stays. It is recorded in the PO history.” — labels: Cancel, Keep on Order, “Received and Cancelled”

**Data needed:** Partly received PO line; user with receive right only.

**"As today" / must-not-change:** source sentences (auto-split): «Neither Receive Parts nor the bulk receive page asks for today’s Delivery status after a short receipt; the rest stays on the PO until it arrives or is cancelled with Cancel.» — note: Change: today a short receipt asks for Delivery status.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S6-R40, S5-R20, S1-R39, S5-R6

### S5-R6
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R6: On a work-order or part-sale line, the Cancel confirmation (S5-R5) carries one tick box, “The job still needs these \[N\]” (“The job still needs this 1” when \[N\] is 1), ticked by default. Ticked: the job part keeps its quantity and the cancelled quantity goes to the Auth To Order tab. Unticked: the job part’s quantity drops to the quantity received, its price follows at its unit price, and nothing goes to Auth To Order. With nothing received, unticking removes the part from the job, as S5-R20 does, and the PO’s History keeps the ordered, received and cancelled quantities (S5-R11). An inventory PO line shows no tick box. On an invoiced, paid or closed job the part’s quantity can’t change, as today, so the tick box shows ticked and can’t be cleared. Received units and the original purchasing history stay.

**Testable behaviours:**
1. WO/part-sale Cancel dialog has “The job still needs these [N]” (“…this 1”) ticked by default.
2. Ticked: job keeps qty, cancelled qty to Auth To Order.
3. Unticked: job qty drops to received qty, price follows; nothing to Auth To Order; nothing received → part removed.
4. Inventory line: no tick box.
5. Invoiced/paid/closed job: tick box ticked and locked.

**Screen / labels:** quoted in requirement: “The job still needs these \[N\]” · “The job still needs this 1” — labels: “The job still needs these [N]”, “The job still needs this 1”

**Data needed:** Partly received WO line; inventory line; invoiced WO.

**"As today" / must-not-change:** source sentences (auto-split): «On an invoiced, paid or closed job the part’s quantity can’t change, as today, so the tick box shows ticked and can’t be cleared.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R5, S5-R20, S5-R11

### S5-R23
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R23: Deleting a partly received PO line offers Cancel instead of Delete (S5-R5): the received units and their vendor invoice stay, and only the quantity not received is cancelled.

**Testable behaviours:**
1. Delete on a partly received line is replaced by Cancel; received units and vendor invoice stay.

**Screen / labels:** labels: Cancel

**Data needed:** Partly received line on WO, part-sale and inventory POs.

**"As today" / must-not-change:** note: Change from today (see Changes from today).

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R5

### S5-R25
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R25: On PO detail, a placed line with nothing received has Remove Item, for staff with Vendor and order management › Delete. It asks “Remove this item from the PO?” with Remove Item and Keep. A work-order or part-sale part goes to the tab S1-R29 gives it (Auth To Order for an approved line, and under S5-R24 once the job is Complete, invoiced, paid or closed, or the Receive tab with Require Ordering Parts off, S1-R15) and isn’t placed again by itself, as in S5-R16. An inventory line leaves the PO. The removal is recorded in the PO’s History.

**Testable behaviours:**
1. Placed line with nothing received: Remove Item (Delete right) asks “Remove this item from the PO?” with Remove Item and Keep.
2. WO/part-sale part goes to its tab (Auth To Order / Receive with setting off), not placed again.
3. Inventory line leaves PO; recorded in history.

**Screen / labels:** quoted in requirement: “Remove this item from the PO?” — labels: Remove Item, “Remove this item from the PO?”, Keep

**Data needed:** Placed PO lines (WO and inventory); Delete right.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Setting off → Receive tab vs “not placed again” contradiction.

**Cross-refs:** S1-R29, S5-R24, S1-R15, S5-R16

### S5-R24
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R24: On a Complete, invoiced, paid or closed job, where Order is otherwise refused, as today, the quantity Cancel sends to the Auth To Order tab (S5-R6) can be ordered: Order places it. A work-order or part-sale part that comes off its PO after its job is Complete, invoiced, paid or closed, by Delete PO (S5-R14), Remove Item (S5-R25) or Undo Placement (S5-R16), also goes to the Auth To Order tab, and Order places it. On a Complete work order that isn’t invoiced, receiving it works as on that work order today, and until it arrives Create Invoice follows Require Receiving Parts Before Completion, as in S13-R65. A part sale follows S8-R17. On an invoiced, paid or closed job, receiving it follows S13-R59: the part’s cost takes the received cost, and its sell price and the issued invoice don’t change.

**Testable behaviours:**
1. On a Complete/invoiced/paid/closed job, cancelled qty sent to Auth To Order can be ordered.
2. Parts off the PO via Delete PO/Remove Item/Undo go to Auth To Order and can be ordered.
3. Complete not invoiced: receive as today; Create Invoice follows Require Receiving Parts Before Completion.
4. Invoiced/paid/closed: receiving changes cost only; sell price/invoice unchanged.

**Screen / labels:** labels: Order, Create Invoice

**Data needed:** Complete, invoiced, paid and closed WOs with placed parts; part sale.

**"As today" / must-not-change:** source sentences (auto-split): «S5-R24: On a Complete, invoiced, paid or closed job, where Order is otherwise refused, as today, the quantity Cancel sends to the Auth To Order tab (S5-R6) can be ordered: Order places it.» | «On a Complete work order that isn’t invoiced, receiving it works as on that work order today, and until it arrives Create Invoice follows Require Receiving Parts Before Completion, as in S13-R65.» — note: Order otherwise refused, as today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R6, S5-R14, S5-R25, S5-R16, S13-R65, S8-R17, S13-R59

### S5-R7
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R7: Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order.

**Testable behaviours:**
1. Delete a work order with parts on order: WO and PO deleted, as today.

**Screen / labels:** none stated

**Data needed:** WO with placed parts.

**"As today" / must-not-change:** source sentences (auto-split): «S5-R7: Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order.» — note: As today.

**Timing / failure:** none stated

**Unclear / conflicting:** Should this case be a must-not-change check?

**Cross-refs:** none

### S5-R20
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R20: Deleting a part, or the job line it is on, from a work order or part sale while the part is on a placed vendor order and not yet received shows a warning first (§8). Staff can then delete it. Its PO line is removed, and the PO too if nothing else is left on it, as today.

**Testable behaviours:**
1. Delete a placed, unreceived part (or its line) from WO/part sale: warning first; then deletion removes PO line (and PO if empty).

**Screen / labels:** none stated

**Data needed:** WO with placed part.

**"As today" / must-not-change:** source sentences (auto-split): «Its PO line is removed, and the PO too if nothing else is left on it, as today.» — note: As today.

**Timing / failure:** none stated

**Unclear / conflicting:** Warning text is in §8.

**Cross-refs:** §8 (dialog texts, other PRD part)

### S5-R21
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R21: S5-R20 is an exception to S5-N3. As today, it needs only the right to edit the work order or part sale.

**Testable behaviours:**
1. User with only WO edit right can do S5-R20.

**Screen / labels:** none stated

**Data needed:** User without Delete right.

**"As today" / must-not-change:** source sentences (auto-split): «As today, it needs only the right to edit the work order or part sale.» — note: As today.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R20, S5-N3

### S5-R22
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R22: A removal under S5-R20 is recorded in the PO’s history and in the job’s Audit Log (S15-R18), with the PO number and vendor.

**Testable behaviours:**
1. After S5-R20 removal: PO history and job Audit Log show it with PO number and vendor.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R20, S15-R18

### S5-R11
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R11: Retain the original ordered quantity, physically received quantity and cancelled quantity separately in the PO’s History, with who cancelled it and when. Received units and their stock/financial history stay unchanged; use the existing Returns flow if those units are sent back. Cancellation does not rewrite the original vendor invoice or automatically create/apply a credit.

**Testable behaviours:**
1. After Cancel: PO History keeps ordered, received, cancelled qty with who/when; stock and vendor invoice unchanged; no credit created.

**Screen / labels:** none stated

**Data needed:** Partly received line.

**"As today" / must-not-change:** source sentences (auto-split): «Received units and their stock/financial history stay unchanged; use the existing Returns flow if those units are sent back.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-R12
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R12: Remove only cancelled outstanding quantities from delivery waiting. A vendor order leaves delivery-waiting follow-up when every unit it ordered has physically arrived or has been explicitly cancelled; the PO then shows Fulfilled, as today’s PO status does once every line is received. A PO leaves follow-up when all its vendor orders have. Separate invoice, cost and still-needed ordering follow-up remains visible until resolved. This is delivery progress, not financial settlement or a claim that every job has its usable parts. A placed reservation with original order details still missing does not leave follow-up or become complete merely because no part lines have yet been entered; retain its Parts Missing flag until the original details are completed.

**Testable behaviours:**
1. Vendor order with all units received or cancelled: leaves follow-up; PO shows Fulfilled when all vendor orders done.
2. Parts Missing placed PO with no lines stays in follow-up.

**Screen / labels:** labels: Fulfilled

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «A vendor order leaves delivery-waiting follow-up when every unit it ordered has physically arrived or has been explicitly cancelled; the PO then shows Fulfilled, as today’s PO status does once every line is received.» — note: Fulfilled as today’s PO status.

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-R13
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R13: Staff with Vendor and order management › Delete can delete a whole PO from PO detail ⋮ › Delete PO. A plain confirmation says how many unreceived lines will be removed and that received lines and their vendor invoices stay (§8), with Cancel and Delete PO, as Cancel does (S5-R5). The deletion is recorded in the PO’s History with who and when. Delete PO is new. It is added to PO detail’s existing ⋮, after Expand All Rows and Collapse All Rows, for staff with Vendor and order management › Delete, and isn’t shown on a fully received PO.

**Testable behaviours:**
1. PO detail ⋮ shows Delete PO after Expand All Rows and Collapse All Rows (Delete right); not on fully received PO.
2. Confirmation states number of unreceived lines and that received lines/vendor invoices stay; Cancel and Delete PO.
3. History records who/when.

**Screen / labels:** labels: Delete PO, Expand All Rows, Collapse All Rows, Cancel

**Data needed:** Partly received PO; fully received PO; users with/without Delete.

**"As today" / must-not-change:** source sentences (auto-split): «It is added to PO detail’s existing ⋮, after Expand All Rows and Collapse All Rows, for staff with Vendor and order management › Delete, and isn’t shown on a fully received PO.»

**Timing / failure:** none stated

**Unclear / conflicting:** Dialog text in §8.

**Cross-refs:** S5-R5, §8 (dialog texts, other PRD part)

### S5-R14
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R14: Delete PO is allowed when the PO has receipts. Received lines and their vendor invoices stay. Only the unreceived lines are removed: work-order and part-sale lines go to the tab S1-R29 gives them (Auth To Order for an approved line, and under S5-R24 once the job is Complete, invoiced, paid or closed, or the Receive tab with Require Ordering Parts off, S1-R15) and aren’t placed again by themselves, as today. Inventory lines leave the PO. A PO with no receipts is removed. For example, deleting PO S2-1057 with a received radiator and two unreceived filters on the placed Napa order keeps the radiator and its Napa vendor invoice and returns the two filters to the Auth To Order tab. A PO that was open on release day follows S15-R31 instead.

**Testable behaviours:**
1. Delete PO with receipts: received radiator + vendor invoice stay; 2 unreceived filters back to Auth To Order; inventory lines leave; PO with no receipts removed.

**Screen / labels:** none stated

**Data needed:** PO S2-1057 example.

**"As today" / must-not-change:** source sentences (auto-split): «Only the unreceived lines are removed: work-order and part-sale lines go to the tab S1-R29 gives them (Auth To Order for an approved line, and under S5-R24 once the job is Complete, invoiced, paid or closed, or the Receive tab with Require Ordering Parts off, S1-R15) and aren’t placed again by themselves, as today.»

**Timing / failure:** none stated

**Unclear / conflicting:** Release-day POs follow S15-R31.

**Cross-refs:** S1-R29, S5-R24, S1-R15, S15-R31

### S5-R15
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R15: Deleting a PO is recorded in the PO’s history, in the Purchase Orders list’s Audit Log (S15-R24) and in each affected work order’s or part sale’s Audit Log, with who, when and the lines removed, as other deletes are recorded today.

**Testable behaviours:**
1. After Delete PO: PO history, Purchase Orders Audit Log, and each job Audit Log show who/when/lines.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «S5-R15: Deleting a PO is recorded in the PO’s history, in the Purchase Orders list’s Audit Log (S15-R24) and in each affected work order’s or part sale’s Audit Log, with who, when and the lines removed, as other deletes are recorded today.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S15-R24

### S5-R16
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R16: Undo Placement in the Receive bar (S1-R32) opens the Undo Placement dialog for the ticked parts only. It lists them by PO and vendor order and requires a reason (S5-R2). Staff confirm “No order was given to the vendor for these parts.” Confirming returns those lines to Draft on their PO, and work-order and part-sale parts go to the tab S1-R29 gives them. A part on a line that isn’t approved becomes Quoted and leaves Tasks if it has a description, a quantity and a sell price. Otherwise it becomes Requested and shows on the Requested tab (S1-R17). Its line stays on the PO as Draft. With Require Ordering Parts off, an undone part on an approved line or an authorized part sale goes to the Receive tab (S1-R15). The vendor order’s other lines stay placed. Each undo is recorded as Undo Placement is, naming the parts (S5-R2, S15-R18).

**Testable behaviours:**
1. Tick placed parts on Receive, Undo Placement: dialog lists them by PO and vendor order, needs a reason and confirm “No order was given to the vendor for these parts.”
2. Lines return to Draft; parts go to their tab (unapproved: Quoted or Requested; setting off approved: Receive).
3. Other lines stay placed; recorded.

**Screen / labels:** quoted in requirement: “No order was given to the vendor for these parts.” — labels: Undo Placement, “No order was given to the vendor for these parts.”

**Data needed:** Placed vendor order with several lines.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S1-R32, S5-R2, S1-R29, S1-R17, S1-R15, S15-R18

### S5-R17
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R17: After a partial undo, the vendor order stays Placed while any of its lines is placed. When its last placed line is undone, the vendor order goes back to Draft.

**Testable behaviours:**
1. Partial undo: vendor order stays Placed; last line undone: back to Draft.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-R18
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R18: An undone inventory part stays Draft on its inventory PO. It shows on the Inventory tab again only if S2-R20 lists it, with its quantity counted in On draft PO.

**Testable behaviours:**
1. Undone inventory part stays Draft; on Inventory tab only if still Under-supplied, counted in On draft PO.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S2-R20

### S5-R19
Story 5 — Correct preparation and resolve actual commitments · section: Requirements

**Verbatim:**

> S5-R19: Undo Placement on Tasks needs the undo permission for each ticked part’s destination (S16-R4, S2-R24). It is disabled unless staff can undo every ticked part.

**Testable behaviours:**
1. Undo Placement disabled unless user can undo every ticked part’s destination.

**Screen / labels:** none stated

**Data needed:** Users with partial rights.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** Tooltip text not given.

**Cross-refs:** S16-R4, S2-R24

### S5-N1
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N1: Undo Placement is unavailable once any unit on that vendor order has been received. Other vendor orders on the same PO keep their own Undo Placement. Before that, S5-R1’s confirmation that no order was given is the control.

**Testable behaviours:**
1. Once any unit of a vendor order is received, Undo Placement unavailable; other vendor orders keep theirs.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R1

### S5-N2
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N2: A placed or received PO cannot be discarded as an unused draft.

**Testable behaviours:**
1. Placed/received PO: no Discard Draft.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-N3
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N3: Without Vendor and order management › Delete, staff cannot remove, discard or delete a PO through these actions, except removing an unplaced part from its work-order PO (S16-R2, S16-R4) and deleting a part from the job under S5-R20. Cancel needs only the right to receive the line (S5-R5). Existing job deletion locks remain.

**Testable behaviours:**
1. Without Delete: no remove/discard/delete PO, except removing an unplaced part and S5-R20; Cancel needs only receive right.

**Screen / labels:** none stated

**Data needed:** User without Delete.

**"As today" / must-not-change:** source sentences (auto-split): «Existing job deletion locks remain.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S16-R2, S16-R4, S5-R20, S5-R5

### S5-N4
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N4: Cancellation cannot exceed the still-unreceived balance or be applied to received units. It must not reduce recorded receipts or usable stock, rewrite a vendor invoice, create an automatic vendor credit, or delete a still-required job need.

**Testable behaviours:**
1. Cancel cannot exceed unreceived balance or touch received units/stock/vendor invoice.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** How would a tester attempt to exceed (Cancel takes the whole remainder)?

**Cross-refs:** none

### S5-N5
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N5: Undo Placement on Tasks is blocked when any unit on a ticked part’s vendor order has been received (S5-N1). Undo Placement is disabled, with S5-N5’s message as its tooltip. Nothing changes.

**Testable behaviours:**
1. Tick a part whose vendor order has a receipt: Undo Placement disabled with tooltip; nothing changes.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** S5-N5 refers to “S5-N5’s message” but contains no message text.

**Cross-refs:** S5-N1

### S5-N6
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N6: A part that reached the Receive tab by approval alone (S1-R15) can’t be undone from Tasks (S5-R1).

**Testable behaviours:**
1. Approval-only part (setting off) cannot be undone from Tasks.

**Screen / labels:** none stated

**Data needed:** Require Ordering Parts off.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** No tooltip text.

**Cross-refs:** S1-R15, S5-R1

### S5-N7
Story 5 — Correct preparation and resolve actual commitments · section: Negative cases

**Verbatim:**

> S5-N7: If the customer was already credited for a part, receiving its replacement doesn’t let the same sale be credited again (S5-R24).

**Testable behaviours:**
1. Customer credited for a part; replacement received: cannot credit same sale again.

**Screen / labels:** none stated

**Data needed:** Invoiced WO with credited part.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** How does a tester see this block?

**Cross-refs:** S5-R24

### S5-E1
Story 5 — Correct preparation and resolve actual commitments · section: Edge cases

**Verbatim:**

> S5-E1: A customer declining work after parts were ordered does not erase the PO. Received goods use the existing return flow when sent back.

**Testable behaviours:**
1. Customer declines after ordering: PO remains.

**Screen / labels:** none stated

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «Received goods use the existing return flow when sent back.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-E2
Story 5 — Correct preparation and resolve actual commitments · section: Edge cases

**Verbatim:**

> S5-E2: Ten filters were ordered and six physically received. Staff cancel the four still waiting with Cancel: preserve ten originally ordered, six received and four cancelled. Clear only those four from this PO’s delivery waiting; do not label all ten received or change the six already received. If staff leave “The job still needs these 4” ticked (S5-R6), the job part stays at ten, four go to the Auth To Order tab and the job’s usable readiness stays incomplete; if they untick it, the job part becomes six at its unit price. Existing invoice or cost follow-up remains independently visible.

**Testable behaviours:**
1. 10 ordered, 6 received, cancel 4: history 10/6/4; ticked → job 10, 4 on Auth To Order; unticked → job 6.

**Screen / labels:** quoted in requirement: “The job still needs these 4”

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** source sentences (auto-split): «Existing invoice or cost follow-up remains independently visible.»

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** S5-R6

### S5-E3
Story 5 — Correct preparation and resolve actual commitments · section: Edge cases

**Verbatim:**

> S5-E3: Paid work order S2-1042 has 6 of 10 filters received. Staff choose Cancel: the tick box shows ticked and locked, 4 appear on the Auth To Order tab, and Order places them. Receiving them changes the part’s cost only; the paid invoice doesn’t change.

**Testable behaviours:**
1. Paid S2-1042, 6 of 10 received, Cancel: tick locked, 4 on Auth To Order, Order places; receiving changes cost only.

**Screen / labels:** none stated

**Data needed:** Paid WO.

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-E4
Story 5 — Correct preparation and resolve actual commitments · section: Edge cases

**Verbatim:**

> S5-E4: A rotor, quantity 1, is on PO S2-1057 with nothing received; the vendor discontinues it and the customer declines the line. Staff choose Cancel and untick “The job still needs this 1”. The rotor leaves the work order, nothing goes to Auth To Order, and the PO’s History shows 1 ordered, 0 received and 1 cancelled, with who and when.

**Testable behaviours:**
1. Rotor qty 1 none received, Cancel unticked: rotor leaves WO; History 1/0/1 with who/when.

**Screen / labels:** quoted in requirement: “The job still needs this 1”

**Data needed:** none beyond the story prerequisites

**"As today" / must-not-change:** none stated

**Timing / failure:** none stated

**Unclear / conflicting:** none found

**Cross-refs:** none

### S5-R10
Story 5 — Correct preparation and resolve actual commitments · section: Error handling

**Verbatim:**

> S5-R10: “The change could not be saved. Your entries are kept.” shows with a Try Again button. Keep the last committed purchase and job records; do not report cancellation or undo as completed on failure.

**Testable behaviours:**
1. Force failure on cancel/undo: “The change could not be saved. Your entries are kept.” with Try Again; nothing reported done.

**Screen / labels:** quoted in requirement: “The change could not be saved. Your entries are kept.” — labels: “The change could not be saved. Your entries are kept.”, Try Again

**Data needed:** Network failure.

**"As today" / must-not-change:** none stated

**Timing / failure:** Failure. — source sentences (auto-split): «S5-R10: “The change could not be saved.» | «Your entries are kept.” shows with a Try Again button.» | «Keep the last committed purchase and job records; do not report cancellation or undo as completed on failure.»

**Unclear / conflicting:** none found

**Cross-refs:** none

---

## 4. Requirement id list

### 4a. Ids defined in this file (179)

- **Story 1 (57):** S1-R1, S1-R45, S1-R46, S1-R47, S1-R41, S1-R42, S1-R2, S1-R29, S1-R3, S1-R4, S1-R5, S1-R6, S1-R49, S1-R7, S1-R9, S1-R10, S1-R24, S1-R12, S1-R15, S1-R50, S1-R16, S1-R17, S1-R18, S1-R40, S1-R19, S1-R20, S1-R21, S1-R51, S1-R52, S1-R53, S1-R30, S1-R31, S1-R35, S1-R25, S1-R43, S1-R54, S1-R55, S1-R44, S1-R48, S1-R32, S1-R28, S1-R22, S1-R33, S1-R57, S1-R36, S1-R37, S1-R56, S1-R38, S1-R39, S1-N1, S1-N2, S1-E1, S1-E2, S1-E3, S1-E4, S1-E5, S1-R8
- **Story 2 (33):** S2-R1, S2-R2, S2-R3, S2-R4, S2-R29, S2-R9, S2-R11, S2-R13, S2-R18, S2-R14, S2-R23, S2-R15, S2-R16, S2-R30, S2-R31, S2-R32, S2-R19, S2-R25, S2-R20, S2-R27, S2-R21, S2-R28, S2-R22, S2-R24, S2-N1, S2-N2, S2-N3, S2-N4, S2-E1, S2-E3, S2-E4, S2-E5, S2-R10
- **Story 3 (33):** S3-R1, S3-R2, S3-R3, S3-R4, S3-R5, S3-R6, S3-R7, S3-R10, S3-R11, S3-R12, S3-R13, S3-R14, S3-R15, S3-R20, S3-R21, S3-R22, S3-R23, S3-R24, S3-R25, S3-R26, S3-R27, S3-R16, S3-R17, S3-R18, S3-R19, S3-N1, S3-N2, S3-E1, S3-E2, S3-E3, S3-E4, S3-R8, S3-R9
- **Story 4 (22):** S4-R1, S4-R2, S4-R3, S4-R15, S4-R19, S4-R4, S4-R5, S4-R6, S4-R9, S4-R13, S4-R14, S4-R16, S4-R17, S4-R18, S4-N1, S4-N2, S4-N3, S4-N4, S4-E1, S4-E4, S4-R10, S4-R12
- **Story 5 (34):** S5-R1, S5-R2, S5-R3, S5-R4, S5-R5, S5-R6, S5-R23, S5-R25, S5-R24, S5-R7, S5-R20, S5-R21, S5-R22, S5-R11, S5-R12, S5-R13, S5-R14, S5-R15, S5-R16, S5-R17, S5-R18, S5-R19, S5-N1, S5-N2, S5-N3, S5-N4, S5-N5, S5-N6, S5-N7, S5-E1, S5-E2, S5-E3, S5-E4, S5-R10

### 4b. Regex check

Regex `\bS\d+-[A-Z]+\d+\b` over the whole file: **522 matches, 260 distinct ids**. Every distinct id from Stories 1–5 that matches is defined above (179 of 179); none is referenced without a definition.

Ids from other stories referenced in this file (81; defined in other part files): S6-R1, S6-R2, S6-R5, S6-R9, S6-R10, S6-R15, S6-R19, S6-R25, S6-R40, S6-R42, S6-R47, S7-R8, S7-R9, S7-R18, S7-R19, S8-R17, S9-R2, S9-R18, S9-R32, S9-R36, S10-R16, S11-R20, S11-R21, S11-R25, S13-N5, S13-R1, S13-R3, S13-R4, S13-R6, S13-R9, S13-R10, S13-R14, S13-R15, S13-R16, S13-R18, S13-R23, S13-R31, S13-R37, S13-R41, S13-R44, S13-R51, S13-R53, S13-R56, S13-R57, S13-R58, S13-R59, S13-R60, S13-R61, S13-R64, S13-R65, S13-R66, S14-R1, S15-N1, S15-R1, S15-R5, S15-R10, S15-R11, S15-R12, S15-R18, S15-R19, S15-R22, S15-R23, S15-R24, S15-R26, S15-R27, S15-R31, S16-R2, S16-R4, S16-R5, S16-R11, S16-R12, S16-R19, S16-R20, S17-R1, S18-R2, S18-R5, S18-R11, S18-R12, S18-R13, S18-R14, S19-R2. Also the shorthand "S16-R12/R13" refers to S16-R13.

Numbering gaps (ids not present in v146, presumably removed in earlier versions; noted so nobody looks for them): S1-R: 11, 13, 14, 23, 26, 27, 34; S2-R: 5, 6, 7, 8, 12, 17, 26; S2-E: 2; S4-R: 7, 8, 11; S4-E: 2, 3; S5-R: 8, 9.

## 5. Open points (all "Unclear / conflicting" items)

1. **S1-R45** (Story 1) — Does the Group By choice persist after leaving Tasks from the menu and coming back (S1-R18 keeps it only on Back/return, not from the menu)?
2. **S1-R47** (Story 1) — Inventory tab parts are not yet ordered, so PO is presumably always a dash there; confirm what shows for a part whose PO is a Draft (S2-R4 Draft lines count in On draft PO).
3. **S1-R41** (Story 1) — “One working week” is not defined (5 business days? 7 calendar days? which time zone?). Not checkable on staging before release day.
4. **S1-R42** (Story 1) — Does Audit Log open as a page or modal, and is it filtered to Tasks actions or the whole Purchase Orders log (S15-R23 governs)?
5. **S1-R29** (Story 1) — How can an estimate’s part be on Auth To Order (estimate lines are not approved work-order lines)? Which estimate parts show on which tab? “A part whose PO line is placed stays here … even if its line is no longer approved” — how can an approved line become unapproved today?
6. **S1-R3** (Story 1) — Where on Tasks does a separately reserved empty PO show (Drafts modal per S3-R15, or a No Parts Yet group per S1-R49 only when placed)?
7. **S1-R4** (Story 1) — Partial or exact match? Case sensitivity? Does Search on Inventory tab also match (inventory parts have no customer/work order)?
8. **S1-R5** (Story 1) — Where is the Awaiting Vendor Invoice label shown on the row (Status column?)
9. **S1-R49** (Story 1) — S3-R23 says Destination starts as Inventory on New PO and PO detail Add Part, but here it is empty; confirm. Does the group show in Vendor grouping too?
10. **S1-R7** (Story 1) — Back-dated orders cannot be made through the UI; needs staging data. “vendor-confirmed cancellation” — is that Cancel (S5-R5)? On a partly received row, does the pill describe only the remaining quantity?
11. **S1-R9** (Story 1) — Pagination control labels not given in PRD (design).
12. **S1-R10** (Story 1) — If the kept sort column doesn’t exist on the next tab (e.g. PO Created only on Receive, Margin only on Requested), what sort applies? Which column shows the “oldest” order (no date column on Requested)?
13. **S1-R24** (Story 1) — What is “the Inventory group” in work-order grouping — inventory-PO parts on the Receive tab grouped as “Inventory”? Not described elsewhere in Story 1. Release-time parts sorted by last updated time: only checkable at release.
14. **S1-R12** (Story 1) — Empty-state text for a tab with no parts is not given (S1-N2 gives only the no-search-match text). Failure needs network throttling, not normal manual action.
15. **S1-R15** (Story 1) — With the setting off, a part returned by Remove Item/Delete PO/Undo goes to Receive — does it count as placed again (S5-R25 and S5-R14 say it isn’t placed again by itself)?
16. **S1-R17** (Story 1) — Depends on the Confluence “Work Order Status Flow” page (1082753046) and SV-14242, which must be read.
17. **S1-R18** (Story 1) — Conflict with S2-R13 “Ticks clear when staff switch tabs” is fine, but how does “coming back keeps ticks” interact with S1-R53 (unsaved edits never kept)? S1-R56 opens the group a moved part lands in — exception to “starts collapsed”.
18. **S1-R40** (Story 1) — Does it affect groups on other pages? (says current page).
19. **S1-R19** (Story 1) — Same requirement says “five decimals” and “Costs keep two decimals” — contradiction or does the last sentence mean saved Requested costs? “shows on Tasks at once” — without refresh (live update)?
20. **S1-R20** (Story 1) — Is $0.00 cost shown as $0.00 or “No cost yet”?
21. **S1-R21** (Story 1) — Because Save on Requested needs a sell price, a partial edit (e.g. only a part number) can never be saved there — intended? Exact wording of [fields] (field labels, separators) not given.
22. **S1-R51** (Story 1) — Does reverting the edit to the original value remove “Unsaved”?
23. **S1-R52** (Story 1) — No option to leave without saving (discard) — is that intended? Is Save Changes all-or-none like the bar Save? What if the save fails? Does “leaving Tasks” include browser Back, refresh, closing the tab, the location switch?
24. **S1-R53** (Story 1) — How can staff leave with unsaved edits if S1-R52 always prompts with only Keep Editing/Save Changes? (Browser refresh/close only?)
25. **S1-R30** (Story 1) — Margin formula/format not in PRD (as today) — tester needs today’s WO calculation to judge.
26. **S1-R35** (Story 1) — What does a user without See Financial Data see in Cost/Sell Price (hidden, dash)? See S16-R5.
27. **S1-R25** (Story 1) — On the work order a vendorless part can be ordered (S4-R15) but on Tasks it can’t — deliberate difference? Can a vendor be chosen in the row on Auth To Order (S1-R21 lists vendor edit on Requested only)?
28. **S1-R43** (Story 1) — Where does a vendor-changed line move to (another vendor order on the same PO? new PO)?
29. **S1-R54** (Story 1) — Date format not stated.
30. **S1-R48** (Story 1) — “It needs a part number not already used at this location” contradicts listing Part Library parts — does it mean a new part only, or not already on the Inventory tab? What message if the number is used? Does the line dialog open on choosing Destination or on saving (S3-R27 says saving)?
31. **S1-R28** (Story 1) — Conflicts with S1-R31 matrix fill on Requested? (On Auth To Order the sell price must not change — matrix fill must not happen.)
32. **S1-R22** (Story 1) — What exactly is a “technician’s request” (part added by a technician to a line?) vs “adding the part”. Release-time back-fill only checkable at release.
33. **S1-R33** (Story 1) — An assignee without Create & Edit (e.g. advisor who added a part, which counts as acting) is not in the menu, so their parts can’t be filtered — intended?
34. **S1-R57** (Story 1) — “First choice” = first ticked or first in list order?
35. **S1-R56** (Story 1) — Where does a new PO/draft “row” show on Tasks (Drafts modal? Receive group?)
36. **S1-R38** (Story 1) — Minimum supported width not stated (narrow layout board 1.1).
37. **S1-N1** (Story 1) — Does the S1-R52 unsaved prompt appear on a location switch?
38. **S1-N2** (Story 1) — Empty-tab message text not given.
39. **S1-R8** (Story 1) — How is “not refreshed” identified on screen? Not stated.
40. **S2-R4** (Story 2) — Is Add Part in the row ⋮ also for work-order/part-sale POs? “today’s cost rule” not stated in PRD.
41. **S2-R29** (Story 2) — Disabled based on the PO’s own job, but staff may choose another destination — what if the chosen destination is invoiced? A WO PO with destination Inventory default — can an inventory line be put on a work-order PO?
42. **S2-R9** (Story 2) — On order/On draft PO are not columns (S2-R20) so tester must compute from POs. Does On draft PO include Draft lines on placed POs (S2-R4)?
43. **S2-R13** (Story 2) — “Keep ordering and receiving actions separate by vendor” vs ticking across vendors — does Receive across vendors open one Receive Parts or one per vendor (board 1.34 “one vendor at a time”)?
44. **S2-R18** (Story 2) — What happens/what message when qty above remaining need is typed? Not specified.
45. **S2-R14** (Story 2) — Toast wording when several POs/vendors are ordered at once (one toast or several)?
46. **S2-R15** (Story 2) — Applies on Inventory tab? An inventory part “already ordered” by another user may still be listed. Time format?
47. **S2-R31** (Story 2) — With one ticked, can a row button on a different (unticked) row act?
48. **S2-R25** (Story 2) — Count wording when none are in collapsed groups not given.
49. **S2-N1** (Story 2) — How is the block shown (part not offered? message?)
50. **S2-N3** (Story 2) — What does “confirming a draft” mean on screen (Save & Close confirm dialog?)
51. **S2-N4** (Story 2) — All-or-none: other ticked parts with valid qty also not ordered? (S2-R16 says yes.)
52. **S2-E5** (Story 2) — Filters are Inventory tab parts but the example ticks them with Auth To Order parts — ticks clear on tab switch (S2-R13), so they can’t be ticked together.
53. **S2-R10** (Story 2) — How is “underlying order changes” detected and where does Refresh show?
54. **S3-R1** (Story 3) — Which control is “reserve” — Save as Draft in New PO? No separate Reserve button is named.
55. **S3-R3** (Story 3) — Is a preview shown at all in the New PO modal? Conditional wording.
56. **S3-R10** (Story 3) — How is the state labelled on the copy?
57. **S3-R14** (Story 3) — Confirm dialog body and other button are in §8 (other PRD part).
58. **S3-R15** (Story 3) — How is “more than one” missing item shown? Freight-held POs are placed/received yet called drafts.
59. **S3-R23** (Story 3) — Conflicts with S1-R49 (Destination empty from No Parts Yet + Add Part) — which is it?
60. **S3-R24** (Story 3) — Can a placed PO line’s destination change?
61. **S3-R17** (Story 3) — Renumbering a reserved PO conflicts with S3-N2 (no renumbering). With alternate numbering on, what number does it take? In the second case, what happens to the reserved Draft PO itself (stays empty, deleted)?
62. **S3-R19** (Story 3) — Not testable by hand without crafted data.
63. **S3-R9** (Story 3) — How can a tester force an email failure?
64. **S4-R15** (Story 4) — Differs from Tasks (S1-R25 blocks Order for Vendor Missing).
65. **S4-R5** (Story 4) — “Keep a backorder on the original purchase” — how shown?
66. **S4-R9** (Story 4) — What does a user with only receiving right see for Draft lines?
67. **S4-R13** (Story 4) — “Phoned in at” field: required? default? future time allowed? format?
68. **S4-R17** (Story 4) — Time format (12/24 h, date shown?)
69. **S4-N4** (Story 4) — Mostly controls; which visible blocks exist?
70. **S4-R10** (Story 4) — Try Again button? Not stated (others have one).
71. **S4-R12** (Story 4) — Is the message always visible or only on hover/click?
72. **S5-R1** (Story 5) — S5-N6 has no tooltip text — the tooltip wording is missing. “as today” for Undo Placement confirmation (is Undo existing today?).
73. **S5-R2** (Story 5) — Reason: free text or list? Required min length?
74. **S5-R4** (Story 5) — Where is a discarded PO’s history seen?
75. **S5-R25** (Story 5) — Setting off → Receive tab vs “not placed again” contradiction.
76. **S5-R7** (Story 5) — Should this case be a must-not-change check?
77. **S5-R20** (Story 5) — Warning text is in §8.
78. **S5-R13** (Story 5) — Dialog text in §8.
79. **S5-R14** (Story 5) — Release-day POs follow S15-R31.
80. **S5-R19** (Story 5) — Tooltip text not given.
81. **S5-N4** (Story 5) — How would a tester attempt to exceed (Cancel takes the whole remainder)?
82. **S5-N5** (Story 5) — S5-N5 refers to “S5-N5’s message” but contains no message text.
83. **S5-N6** (Story 5) — No tooltip text.
84. **S5-N7** (Story 5) — How does a tester see this block?

