# Design visual inventory — Fast, Flexible Purchase Orders and Receiving (PO and Receiving)

Design v1797792174-b3a8, driven 21 Dec 2026 (Rule 126, lessons L-01, L-21). Measured with Playwright at 1440 × 900 and 1536 × 900, deviceScaleFactor 1 (`work/visual-measure.json`, screenshots `shots/visual/`). Every row is classified: **CASE-NEEDED** (a "Design — how it looks" case should check it), **SPEC-CONFLICT** (design and PRD disagree; see DESIGN-VS-PRD.md), **DATA** (example data), **OUT-OF-SCOPE** (today's screen or prototype control).

## 1 · Page frame and header style

| Item | Seen in the design | Class |
|---|---|---|
| Heading H1 - | 30px, weight 600, colour rgb(54, 65, 82) (seen 56×) | CASE-NEEDED (page title / dialog title style) |
| Heading DIV sv-modal__title | 20px, weight 500, colour rgb(54, 65, 82) (seen 20×) | CASE-NEEDED (page title / dialog title style) |
| Heading H2 - | 16px, weight 600, colour rgb(54, 65, 82) (seen 6×) | CASE-NEEDED (page title / dialog title style) |
| Heading H1 - | 20px, weight 600, colour rgb(54, 65, 82) (seen 4×) | CASE-NEEDED (page title / dialog title style) |
| Heading SPAN sv-modal__title | 16px, weight 600, colour rgb(54, 65, 82) (seen 2×) | CASE-NEEDED (page title / dialog title style) |
| Left navigation | Sections PARTS, SALES & SERVICE, SUPPLY CHAIN; Parts items Part Sales, Inventory, Part Library, Tasks, Returns, Purchase Orders, Vendor Invoices, Vendors (Tasks under Supply Chain) | CASE-NEEDED (Tasks placement, S1-R1); rest OUT-OF-SCOPE |
| Top bar | Location "Calgary North", search "Search customers, work orders, parts..." (placeholder cut off in its 224 px box), time clock, account menu | OUT-OF-SCOPE (as today) |
| Content width | Main tables are [1136, 1232] px wide at both 1440 and 1536: the content area does not widen with the window | CASE-NEEDED (layout stays put at 1440/1536) |
| Table header cells | 12px, weight 600, colour rgb(105, 117, 134), white background, no capitals | CASE-NEEDED |
| Prototype bar | Clipped at 1440 (prototype only) | OUT-OF-SCOPE |

## 2 · Default columns, in order

| Screen | Columns (width px at 1440) | Row height | Class |
|---|---|---|---|
| Tasks › Requested | (tick/menu)(60) · Work Order(94) · Part Number(118) · Description(158) · Qty(56) · Vendor(156) · PO(74) · Cost(120) · Sell Price(116) · Margin(52) · (tick/menu)(130) | 72 | CASE-NEEDED |
| Tasks › Auth To Order | (tick/menu)(60) · Work Order(94) · Part Number(118) · Description(256) · Qty(56) · Vendor(156) · PO(74) · Cost(120) · (tick/menu)(200) | 72 | CASE-NEEDED |
| Tasks › Receive | (tick/menu)(56) · Work Order(84) · Part Number(108) · Description(112) · Qty(40) · Vendor(106) · Status(92) · PO(64) · PO Created(84) · Cost(106) · Sell Price(82) · (tick/menu)(200) | 72 | CASE-NEEDED |
| Tasks › Inventory | (tick/menu)(66) · Part Number(114) · Description(142) · Vendor(188) · PO(66) · Bin Location(116) · Total Qty(90) · Min(44) · Max(44) · Cost(87) · Order Qty(92) · (tick/menu)(87) | 72 | CASE-NEEDED |
| Drafts window | PO(98) · Missing(159) · Vendor(159) · Created(134) · Created By(125) · (tick/menu)(132) | 49 | SPEC-CONFLICT (S3-R15 order and labels) |
| Purchase Orders list | (tick/menu)(44) · Work Order(121) · Purchase Order Number(190) · Vendor(134) · Order Status(137) · Created On(122) · Ordered By(105) · Total Cost(98) · Note(62) · Actions(121) | 48 | CASE-NEEDED |
| Receive Parts from a PO (Purchase Order S2-1070) | (tick/menu)(40) · Part Number(136) · Description(158) · Destination(92) · PO(74) · Cost(140) · Sell(124) · Qty Ordered(104) · Qty Received(132) · Total(92) | 80 | CASE-NEEDED |
| Vendor Invoices | Work Order(89) · Invoice Number(117) · Order Number(107) · Received By(94) · Vendor Name(102) · Date Received(108) · Invoice Date(104) · Due Date(104) · Total Cost(80) · Note(45) · Status(138) · (tick/menu)(13) · (tick/menu)(34) | 44 | CASE-NEEDED |
| Vendors | Name ▲(118) · Telephone(138) · Email(219) · Address 1(180) · Address 2(96) · City(114) · State/Province(136) · Zip/Postal Code(133) | 41 | OUT-OF-SCOPE (as today) |
| Inventory (and Look up a part at another location) | (tick/menu)(52) · Part Number(138) · Tags(57) · Category(87) · Manufacturer(109) · Vendor(104) · Bin Location / Qty(92) · Total Qty(109) · Avg Cost(73) · Core(56) · Sell Price(78) · Min(50) · Max(53) · Last Count Date(74) | 81 | CASE-NEEDED |
| Inventory (and Look up a part at another location) | Part(229) · Numbers(320) · Looked Up At(320) · Total Qty(231) | 60 | CASE-NEEDED |
| Quick Receive | Part Number(130) · Description(218) · Destination(260) · Cost(110) · Sell Price(110) · Qty(80) · Total(100) · (tick/menu)(40) | 58 | CASE-NEEDED |
| New PO dialog | Description(97) · Part Number(75) · Vendor(71) · Destination(96) · Manufacturer(109) · Category(83) · Quantity(79) · Cost(56) · Total Cost(57) · Action(67) | None | CASE-NEEDED |
| PO detail (8.1) | Part Number(200) · Description(122) · Destination(121) · Ordered(97) · Received(104) · Cancelled(110) · Outstanding(128) · State(96) · (tick/menu)(157) | 60 | CASE-NEEDED |
| Bulk receive page (9.5, as updated this year) | (tick/menu)(44) · Part Number(172) · Description(259) · Qty(172) · Cost(213) · Sell(213) | 58 | CASE-NEEDED |
| Part Numbers dialog (12.2) | Number(143) · Status(162) · (tick/menu)(251) | 44 | CASE-NEEDED |
| Create Return / Delivery page (16.9) | Part Number(155) · Description(145) · Bin Location(153) · Qty In Stock(152) · Qty To Return(165) · Price Per Unit(164) · Restocking Fee(179) · Total(86) | None | OUT-OF-SCOPE (as today) |
| Create Return / Delivery page (16.9) | Part Number(274) · Description(256) · Quantity(210) · Work Order / Part Sale(426) | 43 | OUT-OF-SCOPE (as today) |
| Tasks toolbar (all tabs) | Search (left) · Group By · Assignee · Drafts (N) (secondary) · Quick Receive (secondary) · Add Part (primary) · ⋮ ; Expand All / Collapse All above the table | — | CASE-NEEDED (S1-R36 order) |
| Tasks tabs | Requested N · Auth To Order N · Inventory N · Receive N (Auth To Order hidden when Require Ordering Parts is off) | — | CASE-NEEDED |
| Assignee menu | Unassigned, then staff names (Dana Wells, Sam Kerr, Priya Rao, Morgan Bell) | — | DATA (names) / CASE-NEEDED (Unassigned first) |

## 3 · Buttons

| Style | Colours (background / text) | Height px | Labels seen (1440) | Class |
|---|---|---|---|---|
| ghost/link | rgba(0, 0, 0, 0) / rgb(105, 117, 134) | [20] | Address 1, Address 2, City, Email, Name ▲, State/Province, Telephone, Zip/Postal Code | CASE-NEEDED |
| ghost/link | rgba(0, 0, 0, 0) / rgb(23, 92, 211) | [16, 17, 32] | + Add Freight, + Add Part, + Add Vendor Charge, + Record Carrier Invoice, 41188, 41290, 41295, 41301, 88150, 88200, 88290, 88301, 88310, 88419, 88421, 88422, 88433, Collapse All, P2-1058, P2-1062, PUR-5521, Purchase Orders, S2-1042, S2-1051, S2-1057, S2-1066, S2-1070, S2-1088, S2-1093, ▴ | CASE-NEEDED |
| ghost/link | rgba(0, 0, 0, 0) / rgb(54, 65, 82) | [28, 32, 36] | Remove Item, Search | CASE-NEEDED |
| primary | rgb(37, 124, 255) / rgb(255, 255, 255) | [32, 36] | Add, Add Number, Add Part, Edit Vendor Invoice, New PO, New Vendor, Order, Receive, Receive Selected, Receive Selected (4), Save & Close, Save Return | CASE-NEEDED |
| primary (disabled) | rgb(37, 124, 255) / rgb(255, 255, 255) | [32, 36] | Receive Parts, Receive Parts (2), Receive Parts (3), Undo Placement | CASE-NEEDED |
| secondary | rgb(238, 242, 246) / rgb(54, 65, 82) | [28] | Open PO | CASE-NEEDED |
| secondary (disabled) | rgb(255, 255, 255) / rgb(205, 213, 223) | [28, 32] | Order, Receive, Receive This PO (0), Save | CASE-NEEDED |
| secondary | rgb(255, 255, 255) / rgb(54, 65, 82) | [28, 32, 36] | Add Part, Cancel, Close, Create Credit, Create Return, Discard Draft, Drafts, Drafts (10), Drafts (11), Open PO, Quick Receive, Receive, Receive This PO (1), Receive This PO (3), Record Carrier Invoice, Search, Set as Current, Undo Placement | CASE-NEEDED |
| Note | A disabled primary button (Receive Parts (N), Undo Placement) keeps the blue fill; its tooltip says what is missing | — | — | CASE-NEEDED (disabled look + tooltip) |

## 4 · Pills, badges and chips

| Colours (background / text) | Texts seen | Class |
|---|---|---|
| rgb(237, 252, 242) / rgb(8, 116, 67) | 11 Available, 2 Available, 20 Available, 4 Available, 5 Available, 7 Available, Current, Paid | CASE-NEEDED |
| rgb(238, 242, 246) / rgb(54, 65, 82) | Draft, Ordered, Partial Delivery, Posted, Unpaid | CASE-NEEDED |
| rgb(255, 250, 235) / rgb(181, 71, 8) | 11 Available, 12 Available, 2 Available, 3 Available | DATA (counts) / CASE-NEEDED (colour by stock level) |
| rgb(255, 255, 255) / rgb(105, 117, 134) | Assignee, Group By | CASE-NEEDED |
| rgb(37, 124, 255) / rgb(255, 255, 255) | New | CASE-NEEDED |
| rgb(233, 245, 255) / rgb(23, 92, 211) | Partial | CASE-NEEDED |
| rgb(254, 243, 242) / rgb(180, 35, 24) | 0 Available | DATA (counts) / CASE-NEEDED (colour by stock level) |
| color(srgb 0.91451 0.948627 1) / rgb(23, 92, 211) | Group By: Vendor | CASE-NEEDED |
| Needs Export Review (warning badge), Needs Freight Review (warning badge), Cost missing (amber box and border) | seen on Vendor Invoices, delivery page, Receive Parts (3.13) | CASE-NEEDED |

## 5 · Icons and icon-only controls

| Glyph | Accessible name / tooltip | Times seen across boards | Class |
|---|---|---|---|
| (svg) | Select <row> | 592 | CASE-NEEDED |
| (svg) | Select all in <row> | 393 | CASE-NEEDED |
| (svg) | Expand or collapse <row> | 393 | CASE-NEEDED |
| (svg) | Sell Price | 317 | CASE-NEEDED |
| ⋮ | Actions for invoice <row> | 201 | CASE-NEEDED |
| (svg) | Stop time clock | 194 | OUT-OF-SCOPE (page frame / prototype) |
| DW | User menu (design-system header menu, covered by the prototype hotspot) | 194 | OUT-OF-SCOPE (page frame / prototype) |
| (svg) | Account and shop menu | 194 | OUT-OF-SCOPE (page frame / prototype) |
| ⋮ | Actions for <row> | 132 | CASE-NEEDED |
| ⋮ | More actions | 75 | CASE-NEEDED |
| (svg) | Expand All | 68 | CASE-NEEDED |
| (svg) | Cost | 62 | CASE-NEEDED |
| (svg) | Close | 51 | CASE-NEEDED |
| ⋮ |  | 44 | CASE-NEEDED |
| (svg) | Dismiss | 37 | OUT-OF-SCOPE (page frame / prototype) |
| − | Remove <row> | 28 | CASE-NEEDED |
| on |  | 27 | CASE-NEEDED |
| (svg) | Receive <row> | 22 | CASE-NEEDED |
| (svg) | Description | 16 | CASE-NEEDED |
| (svg) | Sell price | 15 | CASE-NEEDED |
| (svg) | To enter a discount, type a negative amount. | 13 | CASE-NEEDED |
| (svg) | Part number | 13 | CASE-NEEDED |
| ⋮ | Labor menu | 13 | CASE-NEEDED |
| (svg) | Part history | 13 | CASE-NEEDED |
| ⋮ | PO actions | 12 | CASE-NEEDED |
| ▾ | More receive options | 11 | CASE-NEEDED |
| (svg) | Remove <row> | 10 | CASE-NEEDED |
| ▾ |  | 10 | CASE-NEEDED |
| ⋮ | More | 9 | CASE-NEEDED |
| (svg) | Collapse All | 8 | CASE-NEEDED |
| (svg) | Clear selection | 8 | CASE-NEEDED |
| ⋮ | Line menu | 8 | CASE-NEEDED |
| (svg) | Core Charge | 7 | CASE-NEEDED |
| (svg) | Columns | 7 | CASE-NEEDED |
| (svg) | Qty | 7 | CASE-NEEDED |
| (svg) | Note | 6 | CASE-NEEDED |
| × | Close | 6 | CASE-NEEDED |
| ⌃ | Collapse All lines | 6 | CASE-NEEDED |
| (svg) | Require Ordering Parts | 6 | CASE-NEEDED |
| (svg) | Require Receiving Parts Before Completion | 6 | CASE-NEEDED |

## 6 · Empty, disabled and tooltip states

| State | Design text | Boards | Class |
|---|---|---|---|
| Empty PO | "No part lines on this PO yet." | 2.3, 3.6, 8.2, 9.2 | CASE-NEEDED |
| New PO without parts | "Please add parts to order" | 2.1, 2.2, 2.5, 2.9 | CASE-NEEDED |
| Placed PO with no lines on Receive | Group labelled with the PO number and "No Parts Yet", + Add Part under it | 1.26, 1.27 | CASE-NEEDED |
| Drafts button with no drafts | Hidden (caption 1.1a) | 1.1a | CASE-NEEDED |
| Disabled "+ Add Part" | tooltip: Adding a part needs Vendor and order management › Create & Edit. | (see screens.json) | CASE-NEEDED |
| Disabled "12/02/2026" | tooltip: A delivery has already been paid. Delete payment before editing. | (see screens.json) | CASE-NEEDED |
| Disabled "88290" | tooltip: A delivery has already been paid. Delete payment before editing. | (see screens.json) | CASE-NEEDED |
| Disabled "Add Part" | tooltip: Adding a part needs Vendor and order management › Create & Edit. | (see screens.json) | CASE-NEEDED |
| Disabled "Order" | tooltip: Choose a vendor for every ticked part first. / Ordering needs Vendor and order management › Create & Edit. | (see screens.json) | CASE-NEEDED |
| Disabled "Quick Receive" | tooltip: Receiving needs Vendor and order management › Create & Edit. | (see screens.json) | CASE-NEEDED |
| Disabled "Receive" | tooltip: Choose a vendor for this PO first. | (see screens.json) | CASE-NEEDED |
| Disabled "Receive Parts" | tooltip: Choose a vendor from the list. / Description is required. / Still needed: Vendor Invoice #, at least one part. / Still needed: Vendor from the list, Vendor Invoice #, at least one part. | (see screens.json) | CASE-NEEDED |
| Disabled "Receive Parts (1)" | tooltip: Enter the vendor invoice number. / Vendor invoice 88290 from Napa can't take more parts. Correct the number. | (see screens.json) | CASE-NEEDED |
| Disabled "Receive Parts (2)" | tooltip: Enter the vendor invoice number. | (see screens.json) | CASE-NEEDED |
| Disabled "Receive Parts (3)" | tooltip: Enter the vendor invoice number. | (see screens.json) | CASE-NEEDED |
| Disabled "Save" | tooltip: No changes to save. / Still needed: Description, Sell Price. / Still needed: Sell Price. | (see screens.json) | CASE-NEEDED |
| Disabled "on" | tooltip: A core row follows its part | (see screens.json) | CASE-NEEDED |
| Native tooltips | 3777 elements carry a title attribute (shown by the browser next to the pointer) | all boards | CASE-NEEDED where the PRD names the tooltip; position is the browser's |
| Custom tooltips found by hovering in the sweep | 11 | sweep | CASE-NEEDED |

## 7 · Density and overlap at 1440 and 1536 px

| Screen | 1440: page sideways scroll / cut-off texts / header overlap | 1536: same | Class |
|---|---|---|---|
| Flow1-1 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow1-11a | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| Flow1-12 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow1-14 | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| Flow12-2 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow16-11 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow16-9 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow18-1 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow19-1 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow2-1 | no / none / none / table scrolls sideways | no / none / none / table scrolls sideways | CASE-NEEDED (design defect, L-01: confirmed in the screenshot) |
| Flow20-1 | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| Flow20-11 | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| Flow3-1 | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| Flow3-6 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow8-1 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow9-1 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow9-4 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| Flow9-5 | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-inventory | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-new-po | no / none / none / table scrolls sideways | no / none / none / table scrolls sideways | CASE-NEEDED (design defect, L-01: confirmed in the screenshot) |
| main-purchase-orders | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-quick-receive | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-receive-modal-from-po | no / Cab mount bushing / none | no / Cab mount bushing / none | CASE-NEEDED (design defect, L-01: confirmed in the screenshot) |
| main-tasks-auth-to-order | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-tasks-drafts | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-tasks-inventory | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-tasks-receive | no / none / Qty; Qty→Vendor | no / none / Qty; Qty→Vendor | CASE-NEEDED (Qty text box measured wider than its 40 px cell; no visible overlap in the screenshot) |
| main-tasks-requested | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-vendor-invoices | no / none / none | no / none / none | CASE-NEEDED (no overlap) |
| main-vendors | no / none / none | no / none / none | CASE-NEEDED (no overlap) |

## 8 · Before and after: layout stays put (L-21)

Compared the design's own pictures of each state: Tasks collapsed vs expanded (1.1 vs 1.2), Group By Work Order vs Vendor (1.1 vs 1.31), Requested vs Receive tab (column set changes: Margin goes, Status / PO Created come), sort by PO Created (master journey M23). The table width stays at the content width in every state; only the Tasks Receive tab narrows Qty to 40 px (no visible overlap in the screenshot). CASE-NEEDED: one case per state change checking that columns keep their order and width and nothing overlaps.

## 9 · Stress data (L-21)

The design uses short example names only (part descriptions up to about 25 characters, vendor names up to "Valley Diesel"). The Receive Parts Description input already cuts off "Cab mount bushing" from a PO. CASE-NEEDED: long part descriptions and vendor names with and without spaces and with special characters on Tasks rows, Receive Parts, Drafts and the Purchase Orders list.
