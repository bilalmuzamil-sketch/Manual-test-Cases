# Flows — Fast, Flexible Purchase Orders and Receiving (PO and Receiving), design v1797792174-b3a8

Driven 21 Dec 2026 with Playwright Chromium at 1440 × 900 viewport, deviceScaleFactor 1. Design text is data; expected behaviour comes from the PRD (v146), not from this file.

## Summary
- Boards on the canvas: **194**; rendered **194/194** with no page error; one full-page screenshot each in `shots/`.
- Master prototype "All screens" list: **184** entries, all distinct, all open (each link clicked in the sweep). **10** canvas boards are not in that list and are reached only from the canvas: Flow3-4a, Flow9-11, Flow17-21, Flow17-22, Flow17-23, Flow20-12, Flow20-13, Flow20-14, Flow20-15, Flow20-16.
- **31** boards have no prototype bar (no ‹ ›, no "All screens"); the › chain from the master stops at the first of them (Flow3-1, after 18 boards). They were opened directly from the canvas file. Boards without a bar: Flow3-1, Flow3-4, Flow3-4a, Flow3-12, Flow3-13, Flow3-14, Flow5-1, Flow5-6, Flow5-7, Flow5-8, Flow9-11, Flow1-31, Flow1-32, Flow1-33, Flow1-34, Flow1-35, Flow1-36, Flow1-37, Flow1-38, Flow1-39, Flow17-13, Flow17-21, Flow17-22, Flow17-23, Flow20-2, Flow20-5, Flow20-12, Flow20-13, Flow20-14, Flow20-15, Flow20-16.
- Master journeys run end to end: **43**, finished **43**, stopped **0** (table at the bottom). Every page flow below: all boards rendered and opened; a flow board is a still picture of one step, so "finished" for a page means every step board was opened and its clickables swept.

## Flow pages (boards in canvas order, which is the All screens order)

### Prototype — 1 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Main | PRD-27 master prototype (Design rebuild) | 1 | yes 1 / 184 | Flow1-11 | 42 | `shots/main-000-master-start.png` |

### 1 · Order from Tasks — 40 board(s); › chain: 9 board(s) without a bar; › jumps out of list order on Flow1-10; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow1-11 | 1.1 Tasks as it opens: the Requested tab opens first, every work order collapsed | 2 | yes 1 / 40 | Flow1-11a | 42 | `shots/flow1-1-11-tasks-as-it-opens-the-requested-tab-opens-first-every-work-o.png` |
| 2 | Flow1-11a | 1.1a The Drafts window over Tasks: the draft POs missing a vendor or parts, with Open PO and Close | 3 | yes 2 / 40 | Flow1-5 | 69 | `shots/flow1-1-11a-the-drafts-window-over-tasks-the-draft-pos-missing-a-vendor-.png` |
| 3 | Flow1-5 | 1.2 Requested, grouped by Work Order: edit a part in place; Cost, then Sell Price, then Margin (S1-R29) | 4 | yes 3 / 40 | Flow1-9 | 89 | `shots/flow1-1-5-requested-grouped-by-work-order-edit-a-part-in-place-cost-th.png` |
| 4 | Flow1-9 | 1.3 Requested: a part stays here until it has a description, a quantity and a sell price | 5 | yes 4 / 40 | Flow1-9a | 91 | `shots/flow1-1-9-requested-a-part-stays-here-until-it-has-a-description-a-qua.png` |
| 5 | Flow1-9a | 1.4 Requested: Save several ticked parts together from the black bar | 6 | yes 5 / 40 | Flow1-10 | 80 | `shots/flow1-1-9a-requested-save-several-ticked-parts-together-from-the-black-.png` |
| 6 | Flow1-10 | 1.5 After the sell price is entered and saved: the part moves to Auth To Order, with no Send Quote | 7 | yes 6 / 40 | Flow2-1 | 93 | `shots/flow1-1-10-after-the-sell-price-is-entered-and-saved-the-part-moves-to-.png` |
| 7 | Flow1-21 | 1.6 Requested: Add Part on a work-order group expands the group | 8 | yes 7 / 40 | Flow1-1 | 67 | `shots/flow1-1-21-requested-add-part-on-a-work-order-group-expands-the-group.png` |
| 8 | Flow1-1 | 1.7 Tasks: tick Auth To Order parts across work orders, part sale | 9 | yes 8 / 40 | Flow1-2 | 169 | `shots/flow1-1-1-tasks-tick-auth-to-order-parts-across-work-orders-part-sale.png` |
| 9 | Flow1-2 | 1.8 After Order: the ordered lines leave Auth To Order (they show in Receive) | 10 | yes 9 / 40 | Flow1-3 | 49 | `shots/flow1-1-2-after-order-the-ordered-lines-leave-auth-to-order-they-show-.png` |
| 10 | Flow1-3 | 1.9 State: a teammate already ordered a ticked part, nothing is ordered | 11 | yes 10 / 40 | Flow1-11b | 170 | `shots/flow1-1-3-state-a-teammate-already-ordered-a-ticked-part-nothing-is-or.png` |
| 11 | Flow1-11b | 1.10 Group row stays pinned while scrolling | 12 | yes 11 / 40 | Flow1-6 | 91 | `shots/flow1-1-11b-group-row-stays-pinned-while-scrolling.png` |
| 12 | Flow1-6 | 1.11 The assignee is set from the signed-in user, never picked by hand | 13 | yes 12 / 40 | Flow1-22 | 68 | `shots/flow1-1-6-the-assignee-is-set-from-the-signed-in-user-never-picked-by-.png` |
| 13 | Flow1-22 | 1.12 Require Ordering Parts is off: no Auth To Order tab | 14 | yes 13 / 40 | Flow1-7 | 57 | `shots/flow1-1-22-require-ordering-parts-is-off-no-auth-to-order-tab.png` |
| 14 | Flow1-7 | 1.13 Tasks for a Part Library and Inventory > Create & Edit only: the Inventory part is not edited (Vendor and | 15 | yes 14 / 40 | Flow1-8 | 55 | `shots/flow1-1-7-tasks-for-a-part-library-and-inventory-create-edit-only-the-.png` |
| 15 | Flow1-8 | 1.14 Part Numbers for a Part Library and Inventory > Create & Edit only: linking works, ordering and receiving | 16 | yes 15 / 40 | Flow1-12 | 20 | `shots/flow1-1-8-part-numbers-for-a-part-library-and-inventory-create-edit-on.png` |
| 16 | Flow1-12 | 1.15 Inventory tab: parts at or below Min, grouped by vendor, two ticked, Order | 17 | yes 16 / 40 | Flow1-13 | 50 | `shots/flow1-1-12-inventory-tab-parts-at-or-below-min-grouped-by-vendor-two-ti.png` |
| 17 | Flow1-13 | 1.16 After Order on the Inventory tab: PO I2-1101 with Valley Diesel, parts move to Receive | 18 | yes 17 / 40 | Flow1-15 | 52 | `shots/flow1-1-13-after-order-on-the-inventory-tab-po-i2-1101-with-valley-dies.png` |
| 18 | Flow1-15 | 1.17 Inventory tab: a part added with Add Part has a row ⋮ Remove that asks to confirm (S1-R48) | 19 | yes 18 / 40 | Flow1-16 | 72 | `shots/flow1-1-15-inventory-tab-a-part-added-with-add-part-has-a-row-remove-th.png` |
| 19 | Flow1-16 | 1.18 Add Part: one row, Destination first, Inventory pinned at the top | 20 | yes 19 / 40 | Flow1-17 | 69 | `shots/flow1-1-16-add-part-one-row-destination-first-inventory-pinned-at-the-t.png` |
| 20 | Flow1-17 | 1.19 Add Part: typing a part number suggests Part Library matches | 21 | yes 20 / 40 | Flow1-18 | 60 | `shots/flow1-1-17-add-part-typing-a-part-number-suggests-part-library-matches.png` |
| 21 | Flow1-18 | 1.20 Add Part: More options opens New Part Request | 22 | yes 21 / 40 | Flow1-19 | 69 | `shots/flow1-1-18-add-part-more-options-opens-new-part-request.png` |
| 22 | Flow1-19 | 1.21 Add Part: Esc with details asks to discard | 23 | yes 22 / 40 | Flow1-20 | 58 | `shots/flow1-1-19-add-part-esc-with-details-asks-to-discard.png` |
| 23 | Flow1-20 | 1.22 Add Part: a work order with several lines asks which line | 24 | yes 23 / 40 | Flow1-23 | 62 | `shots/flow1-1-20-add-part-a-work-order-with-several-lines-asks-which-line.png` |
| 24 | Flow1-23 | 1.23 Inventory tab: + Add Part under a vendor group | 25 | yes 24 / 40 | Flow1-24 | 67 | `shots/flow1-1-23-inventory-tab-add-part-under-a-vendor-group.png` |
| 25 | Flow1-24 | 1.24 Work order S2-1042, Lines: Add Part on a line uses the same row | 26 | yes 25 / 40 | Flow1-4 | 58 | `shots/flow1-1-24-work-order-s2-1042-lines-add-part-on-a-line-uses-the-same-ro.png` |
| 26 | Flow1-4 | 1.25 Receive: the Undo Placement dialog (reason required, ticked parts only); the Overdue flag is tested in Ma | 27 | yes 26 / 40 | Flow1-14 | 283 | `shots/flow1-1-4-receive-the-undo-placement-dialog-reason-required-ticked-par.png` |
| 27 | Flow1-14 | 1.26 No Parts Yet group on Receive | 28 | yes 27 / 40 | Flow1-27 | 60 | `shots/flow1-1-14-no-parts-yet-group-on-receive.png` |
| 28 | Flow1-27 | 1.27 No Parts Yet group on Receive has a + Add Part link under it | 29 | yes 28 / 40 | Flow1-28 | 61 | `shots/flow1-1-27-no-parts-yet-group-on-receive-has-a-add-part-link-under-it.png` |
| 29 | Flow1-28 | 1.28 + Add Part under No Parts Yet: the row opens with the PO and vendor filled in | 30 | yes 29 / 40 | Flow1-29 | 70 | `shots/flow1-1-28-add-part-under-no-parts-yet-the-row-opens-with-the-po-and-ve.png` |
| 30 | Flow1-29 | 1.29 Destination starts as Inventory: Save adds a stock part with no extra choice | 31 | yes 30 / 40 | Flow1-30 | 70 | `shots/flow1-1-29-destination-starts-as-inventory-save-adds-a-stock-part-with-.png` |
| 31 | Flow1-30 | 1.30 The part is added: it shows on Receive under the PO and No Parts Yet is gone | 32 | yes 31 / 40 | Flow1-31 | 58 | `shots/flow1-1-30-the-part-is-added-it-shows-on-receive-under-the-po-and-no-pa.png` |
| 32 | Flow1-31 | 1.31 A line moves on Tasks: its group opens, scrolls into view and flashes | 33 | no | — | 246 | `shots/flow1-1-31-a-line-moves-on-tasks-its-group-opens-scrolls-into-view-and-.png` |
| 33 | Flow1-32 | 1.32 Receive tab: a PO Created column after PO | 34 | no | — | 244 | `shots/flow1-1-32-receive-tab-a-po-created-column-after-po.png` |
| 34 | Flow1-33 | 1.33 Receive tab: vendor, cost and sell price edit in place | 35 | no | — | 244 | `shots/flow1-1-33-receive-tab-vendor-cost-and-sell-price-edit-in-place.png` |
| 35 | Flow1-34 | 1.34 Receive tab: ticking a part locks the other vendors | 36 | no | — | 236 | `shots/flow1-1-34-receive-tab-ticking-a-part-locks-the-other-vendors.png` |
| 36 | Flow1-35 | 1.35 A line with unsaved edits shows Unsaved beside its Save button | 37 | no | — | 244 | `shots/flow1-1-35-a-line-with-unsaved-edits-shows-unsaved-beside-its-save-butt.png` |
| 37 | Flow1-36 | 1.36 Leaving Tasks with unsaved lines: You have unsaved changes on 2 lines | 38 | no | — | 246 | `shots/flow1-1-36-leaving-tasks-with-unsaved-lines-you-have-unsaved-changes-on.png` |
| 38 | Flow1-37 | 1.37 Receive tab: PO Created sorted newest first | 39 | no | — | 244 | `shots/flow1-1-37-receive-tab-po-created-sorted-newest-first.png` |
| 39 | Flow1-38 | 1.38 Tasks: the Assignee filter is a multi-select chip | 40 | no | — | 254 | `shots/flow1-1-38-tasks-the-assignee-filter-is-a-multi-select-chip.png` |
| 40 | Flow1-39 | 1.39 Tasks: the x on an active chip clears it | 41 | no | — | 245 | `shots/flow1-1-39-tasks-the-x-on-an-active-chip-clears-it.png` |

### 2 · New PO for a phone order — 10 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow2-1 | 2.1 New PO: number assigned at once, vendor chosen later | 42 | yes 1 / 10 | Flow2-2 | 140 | `shots/flow2-2-1-new-po-number-assigned-at-once-vendor-chosen-later.png` |
| 2 | Flow2-2 | 2.2 Save & Close with no vendor or no parts: confirm Save as Draft | 43 | yes 2 / 10 | Flow2-3 | 142 | `shots/flow2-2-2-save-close-with-no-vendor-or-no-parts-confirm-save-as-draft.png` |
| 3 | Flow2-3 | 2.3 Saved as a Draft, details added later | 44 | yes 3 / 10 | Flow2-4 | 23 | `shots/flow2-2-3-saved-as-a-draft-details-added-later.png` |
| 4 | Flow2-4 | 2.4 Settings: Purchase Order Numbering (alternate numbering, off by default) | 45 | yes 4 / 10 | Flow2-5 | 28 | `shots/flow2-2-4-settings-purchase-order-numbering-alternate-numbering-off-by.png` |
| 5 | Flow2-5 | 2.5 New PO: click the Destination box for the work-order list, type to search | 46 | yes 5 / 10 | Flow2-6 | 78 | `shots/flow2-2-5-new-po-click-the-destination-box-for-the-work-order-list-typ.png` |
| 6 | Flow2-6 | 2.6 Save & Close with a work order Destination: Which line is this part for? | 47 | yes 6 / 10 | Flow2-7 | 99 | `shots/flow2-2-6-save-close-with-a-work-order-destination-which-line-is-this-.png` |
| 7 | Flow2-7 | 2.7 Tasks: Drafts (n) is on Tasks only | 48 | yes 7 / 10 | Flow2-8 | 58 | `shots/flow2-2-7-tasks-drafts-n-is-on-tasks-only.png` |
| 8 | Flow2-8 | 2.8 Drafts: each PO that is still missing something | 49 | yes 8 / 10 | Flow2-9 | 71 | `shots/flow2-2-8-drafts-each-po-that-is-still-missing-something.png` |
| 9 | Flow2-9 | 2.9 Reopened Draft: add what is missing, then Save & Close | 50 | yes 9 / 10 | Flow2-10 | 75 | `shots/flow2-2-9-reopened-draft-add-what-is-missing-then-save-close.png` |
| 10 | Flow2-10 | 2.10 After Save & Close: the part is on the line chosen, on Receive, and flashes | 51 | yes 10 / 10 | Flow3-1 | 95 | `shots/flow2-2-10-after-save-close-the-part-is-on-the-line-chosen-on-receive-a.png` |

### 3 · Receive one vendor invoice across POs — 15 board(s); › chain: 6 board(s) without a bar; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow3-1 | 3.1 Receive from Tasks: no Purchase Order Details card, each line shows its work order or part sale | 52 | no | — | 79 | `shots/flow3-3-1-receive-from-tasks-no-purchase-order-details-card-each-line-.png` |
| 2 | Flow3-2 | 3.2 No See Financial Data: no Cost, Sell or vendor charges; Total is calculated (S6-R19) | 53 | yes 2 / 14 | Flow3-3 | 96 | `shots/flow3-3-2-no-see-financial-data-no-cost-sell-or-vendor-charges-total-i.png` |
| 3 | Flow3-3 | 3.3 Vendor charge and discount: + Vendor charge, a negative amount is a discount, Tax editable | 54 | yes 3 / 14 | Flow3-4 | 111 | `shots/flow3-3-3-vendor-charge-and-discount-vendor-charge-a-negative-amount-i.png` |
| 4 | Flow3-4 | 3.4 State: a vendor invoice number already saved at this location asks to add to it | 55 | no | — | 107 | `shots/flow3-3-4-state-a-vendor-invoice-number-already-saved-at-this-location.png` |
| 5 | Flow3-4a | 3.4a State: a paid or closed-period vendor invoice number is blocked | not listed (canvas only) | no | — | 106 | `shots/flow3-3-4a-state-a-paid-or-closed-period-vendor-invoice-number-is-block.png` |
| 6 | Flow3-5 | 3.5 Vendor Invoices: one vendor invoice, every PO linked; Continue Receiving | 56 | yes 5 / 14 | Flow3-6 | 25 | `shots/flow3-3-5-vendor-invoices-one-vendor-invoice-every-po-linked-continue-.png` |
| 7 | Flow3-6 | 3.6 Receive from a PO: the Purchase Order Details card stays | 57 | yes 6 / 14 | Flow3-7 | 62 | `shots/flow3-3-6-receive-from-a-po-the-purchase-order-details-card-stays.png` |
| 8 | Flow3-7 | 3.7 Held duplicate: Napa invoice 88 is already recorded at Calgary South; choose what it is | 58 | yes 7 / 14 | Flow3-8 | 27 | `shots/flow3-3-7-held-duplicate-napa-invoice-88-is-already-recorded-at-calgar.png` |
| 9 | Flow3-8 | 3.8 Not A Separate Vendor Invoice: receipt reversed, or blocked | 59 | yes 8 / 14 | Flow3-9 | 18 | `shots/flow3-3-8-not-a-separate-vendor-invoice-receipt-reversed-or-blocked.png` |
| 10 | Flow3-9 | 3.9 One PO per work order, several vendors: PO S2-1057 holds a Napa order and a Northline order, each with its | 60 | yes 9 / 14 | Flow3-10 | 28 | `shots/flow3-3-9-one-po-per-work-order-several-vendors-po-s2-1057-holds-a-nap.png` |
| 11 | Flow3-10 | 3.10 Vendor Invoices: PO S2-1057 received from two vendors gives two vendor invoices, each with order number S | 61 | yes 10 / 14 | Flow3-11 | 26 | `shots/flow3-3-10-vendor-invoices-po-s2-1057-received-from-two-vendors-gives-t.png` |
| 12 | Flow3-11 | 3.11 Receive Parts: the save-fails toast with Try Again (S6-R11); the vendor-or-location, invoice-number-too-l | 62 | yes 11 / 14 | Flow3-12 | 107 | `shots/flow3-3-11-receive-parts-the-save-fails-toast-with-try-again-s6-r11-the.png` |
| 13 | Flow3-12 | 3.12 Tasks, Waiting On Parts: Receive on a part that has no cost yet | 63 | no | — | 123 | `shots/flow3-3-12-tasks-waiting-on-parts-receive-on-a-part-that-has-no-cost-ye.png` |
| 14 | Flow3-13 | 3.13 Receive: the empty Cost box is outlined in amber with Cost missing | 64 | no | — | 146 | `shots/flow3-3-13-receive-the-empty-cost-box-is-outlined-in-amber-with-cost-mi.png` |
| 15 | Flow3-14 | 3.14 Receive: the highlight goes away once a cost is typed | 65 | no | — | 146 | `shots/flow3-3-14-receive-the-highlight-goes-away-once-a-cost-is-typed.png` |

### 4 · Freight on Receive — 6 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow4-1 | 4.1 + Add freight: vendor freight, Split evenly (default) or Don't split | 66 | yes 1 / 6 | Flow4-2 | 112 | `shots/flow4-4-1-add-freight-vendor-freight-split-evenly-default-or-don-t-spl.png` |
| 2 | Flow4-2 | 4.2 Freight added with Split evenly: the Freight column and Freight line | 67 | yes 2 / 6 | Flow4-3 | 105 | `shots/flow4-4-2-freight-added-with-split-evenly-the-freight-column-and-freig.png` |
| 3 | Flow4-3 | 4.3 Work order S2-1042 after the receipt: the parts are Received and a Freight line is char | 68 | yes 3 / 6 | Flow4-4 | 29 | `shots/flow4-4-3-work-order-s2-1042-after-the-receipt-the-parts-are-received-.png` |
| 4 | Flow4-4 | 4.4 QuickBooks: Freight account in Accounts, Freight income in Advanced mapping | 69 | yes 4 / 6 | Flow4-5 | 25 | `shots/flow4-4-4-quickbooks-freight-account-in-accounts-freight-income-in-adv.png` |
| 5 | Flow4-5 | 4.5 Edit Freight dialog on the work order Freight line | 70 | yes 5 / 6 | Flow4-6 | 62 | `shots/flow4-4-5-edit-freight-dialog-on-the-work-order-freight-line.png` |
| 6 | Flow4-6 | 4.6 Needs Freight Review on work order S2-1051 after a freight credit: Mark Reviewed (S11-R17) | 71 | yes 6 / 6 | Flow5-1 | 37 | `shots/flow4-4-6-needs-freight-review-on-work-order-s2-1051-after-a-freight-c.png` |

### 5 · Carrier bill — 8 board(s); › chain: 4 board(s) without a bar; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow5-1 | 5.1 Receive Parts: the separate + Record Carrier Invoice link opens the carrier form; carrier is a vendor, ent | 72 | no | — | 92 | `shots/flow5-5-1-receive-parts-the-separate-record-carrier-invoice-link-opens.png` |
| 2 | Flow5-2 | 5.2 Carrier invoice saved as its own vendor invoice, not linked to jobs or POs | 73 | yes 2 / 8 | Flow5-3 | 57 | `shots/flow5-5-2-carrier-invoice-saved-as-its-own-vendor-invoice-not-linked-t.png` |
| 3 | Flow5-3 | 5.3 Vendor Invoices › Record Carrier Invoice: carrier, invoice number, date and subtotal, saved as an ordinary | 74 | yes 3 / 8 | Flow5-4 | 63 | `shots/flow5-5-3-vendor-invoices-record-carrier-invoice-carrier-invoice-numbe.png` |
| 4 | Flow5-4 | 5.4 Vendor invoice 88433 held for Freight account needed (Accounting Hub client): the row ⋮ offers Open Accoun | 75 | yes 4 / 8 | Flow5-5 | 54 | `shots/flow5-5-4-vendor-invoice-88433-held-for-freight-account-needed-account.png` |
| 5 | Flow5-5 | 5.5 Accounting settings (Accounting Hub, prototype simulation): six rows, the Freight account starts as Not se | 76 | yes 5 / 8 | Flow5-6 | 24 | `shots/flow5-5-5-accounting-settings-accounting-hub-prototype-simulation-six-.png` |
| 6 | Flow5-6 | 5.6 Receive Parts: totals right-aligned, the delete icon left of each charge | 77 | no | — | 283 | `shots/flow5-5-6-receive-parts-totals-right-aligned-the-delete-icon-left-of-e.png` |
| 7 | Flow5-7 | 5.7 Receive Parts: vendor, cost and sell price are editable, cost has a $ sign | 78 | no | — | 283 | `shots/flow5-5-7-receive-parts-vendor-cost-and-sell-price-are-editable-cost-h.png` |
| 8 | Flow5-8 | 5.8 Receive Parts: Vendor is editable | 79 | no | — | 283 | `shots/flow5-5-8-receive-parts-vendor-is-editable.png` |

### 6 · Packing slip first — 2 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow6-1 | 6.1 Receive Later on the Receive arrow (as today, with the Receive Later permission): the | 80 | yes 1 / 2 | Flow6-2 | 31 | `shots/flow6-6-1-receive-later-on-the-receive-arrow-as-today-with-the-receive.png` |
| 2 | Flow6-2 | 6.2 Part sale: Create Invoice still works while a vendor receipt is outstanding | 81 | yes 2 / 2 | Flow7-1 | 19 | `shots/flow6-6-2-part-sale-create-invoice-still-works-while-a-vendor-receipt-.png` |

### 7 · Delivery problems — 1 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow7-1 | 7.1 A damaged part is returned from its vendor invoice: Create Return lists the invoice's inventory parts (S7- | 82 | yes 1 / 1 | Flow8-1 | 32 | `shots/flow7-7-1-a-damaged-part-is-returned-from-its-vendor-invoice-create-re.png` |

### 8 · Cancel and undo — 7 board(s); › chain: › jumps out of list order on Flow8-3, Flow8-4, Flow8-10; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow8-1 | 8.1 Undo Placement: reason required, only before receipt | 83 | yes 1 / 7 | Flow8-2 | 38 | `shots/flow8-8-1-undo-placement-reason-required-only-before-receipt.png` |
| 2 | Flow8-2 | 8.2 Discard a Draft | 84 | yes 2 / 7 | Flow8-3 | 28 | `shots/flow8-8-2-discard-a-draft.png` |
| 3 | Flow8-3 | 8.3 Cancel: plain confirmation, the job still needs these | 85 | yes 3 / 7 | Flow9-1 | 29 | `shots/flow8-8-3-cancel-plain-confirmation-the-job-still-needs-these.png` |
| 4 | Flow8-4 | 8.4 Delete Work Order: a plain confirmation, as today | 86 | yes 4 / 7 | Flow12-6 | 28 | `shots/flow8-8-4-delete-work-order-a-plain-confirmation-as-today.png` |
| 5 | Flow8-8 | 8.8 Delete PO: ⋮ › Delete PO, a plain confirmation | 87 | yes 5 / 7 | Flow8-9 | 39 | `shots/flow8-8-8-delete-po-delete-po-a-plain-confirmation.png` |
| 6 | Flow8-9 | 8.9 Delete a part or line on a placed vendor order (S5-R20) | 88 | yes 6 / 7 | Flow8-10 | 24 | `shots/flow8-8-9-delete-a-part-or-line-on-a-placed-vendor-order-s5-r20.png` |
| 7 | Flow8-10 | 8.10 Remove this item from the PO? confirmation | 89 | yes 7 / 7 | Flow13-1 | 26 | `shots/flow8-8-10-remove-this-item-from-the-po-confirmation.png` |

### 9 · Find a PO or history — 11 board(s); › chain: 1 board(s) without a bar; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow9-1 | 9.1 Purchase Orders: open POs only; a fully received PO leaves the list (S15-R28) | 90 | yes 1 / 10 | Flow9-2 | 123 | `shots/flow9-9-1-purchase-orders-open-pos-only-a-fully-received-po-leaves-the.png` |
| 2 | Flow9-2 | 9.2 PO detail: part lines. History is a panel under the lines (9.3). The ⋮ has Audit Log (9.6) | 91 | yes 2 / 10 | Flow9-3 | 44 | `shots/flow9-9-2-po-detail-part-lines-history-is-a-panel-under-the-lines-9-3-.png` |
| 3 | Flow9-3 | 9.3 PO detail History: PO I2-2001 ordered with Napa, then received on vendor invoice 88421 | 92 | yes 3 / 10 | Flow9-4 | 24 | `shots/flow9-9-3-po-detail-history-po-i2-2001-ordered-with-napa-then-received.png` |
| 4 | Flow9-4 | 9.4 Purchase Orders: tick POs, "2 selected" and Receive Selected open the bulk receive page, as today | 93 | yes 4 / 10 | Flow9-5 | 102 | `shots/flow9-9-4-purchase-orders-tick-pos-2-selected-and-receive-selected-ope.png` |
| 5 | Flow9-5 | 9.5 Bulk receive page, as updated this year (SV-14242): vendor cards, PO rows, parts ticked, footer COST TOTAL | 94 | yes 5 / 10 | Flow9-6 | 58 | `shots/flow9-9-5-bulk-receive-page-as-updated-this-year-sv-14242-vendor-cards.png` |
| 6 | Flow9-6 | 9.6 Purchase Orders: the ⋮ after New PO opens Audit Log | 95 | yes 6 / 10 | Flow9-7 | 101 | `shots/flow9-9-6-purchase-orders-the-after-new-po-opens-audit-log.png` |
| 7 | Flow9-7 | 9.7 Purchase Order Log: Search, Event, User, PO, Details, Date, Time, newest first; a deleted PO stays as a ro | 96 | yes 7 / 10 | Flow9-8 | 102 | `shots/flow9-9-7-purchase-order-log-search-event-user-po-details-date-time-ne.png` |
| 8 | Flow9-8 | 9.8 Tasks: a placed PO with Parts Missing opens Add Part over Tasks, with Order Details Complete beside Save & | 97 | yes 8 / 10 | Flow9-9 | 42 | `shots/flow9-9-8-tasks-a-placed-po-with-parts-missing-opens-add-part-over-tas.png` |
| 9 | Flow9-9 | 9.9 Bulk receive: a part with no cost shows the same amber Cost box and Cost missing | 98 | yes 9 / 10 | Flow9-10 | 37 | `shots/flow9-9-9-bulk-receive-a-part-with-no-cost-shows-the-same-amber-cost-b.png` |
| 10 | Flow9-10 | 9.10 Add Part on an empty placed PO: Destination is chosen first, no Order Details Complete | 99 | yes 10 / 10 | Flow10-1 | 38 | `shots/flow9-9-10-add-part-on-an-empty-placed-po-destination-is-chosen-first-n.png` |
| 11 | Flow9-11 | 9.11 Add Part on a PO that already has lines: Destination is chosen first and starts as Inventory (S2-R29, S3- | not listed (canvas only) | no | — | 43 | `shots/flow9-9-11-add-part-on-a-po-that-already-has-lines-destination-is-chose.png` |

### 10 · Work Orders list and record as today — 7 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow10-1 | 10.1 Work Orders list: the Waiting On Parts column when staff turn it on (hidden by default, as today) | 100 | yes 1 / 7 | Flow10-2 | 39 | `shots/flow10-10-1-work-orders-list-the-waiting-on-parts-column-when-staff-turn.png` |
| 2 | Flow10-2 | 10.2 Work order S2-1057 record, as today: Lines tab with job lines (Story, Labor, Parts), Act | 101 | yes 2 / 7 | Flow10-3 | 31 | `shots/flow10-10-2-work-order-s2-1057-record-as-today-lines-tab-with-job-lines-.png` |
| 3 | Flow10-3 | 10.3 Tech View: the Waiting On Parts column, shown by default as today | 102 | yes 3 / 7 | Flow10-4 | 19 | `shots/flow10-10-3-tech-view-the-waiting-on-parts-column-shown-by-default-as-to.png` |
| 4 | Flow10-4 | 10.4 Work order S2-1057, Parts tab as today: parts grouped by line with Cost, Sell Price, Mar | 103 | yes 4 / 7 | Flow10-5 | 19 | `shots/flow10-10-4-work-order-s2-1057-parts-tab-as-today-parts-grouped-by-line-.png` |
| 5 | Flow10-5 | 10.5 Work order S2-1042: a line waiting for authorization shows Approve and Decline with it | 104 | yes 5 / 7 | Flow10-6 | 30 | `shots/flow10-10-5-work-order-s2-1042-a-line-waiting-for-authorization-shows-ap.png` |
| 6 | Flow10-6 | 10.6 Work order S2-1088: a part that is in stock shows In Stock and Pick; after Pick the line | 105 | yes 6 / 7 | Flow10-7 | 31 | `shots/flow10-10-6-work-order-s2-1088-a-part-that-is-in-stock-shows-in-stock-an.png` |
| 7 | Flow10-7 | 10.7 Require Receiving Parts Before Completion: a line can be completed, the work order cannot while a receipt | 106 | yes 7 / 7 | Flow12-1 | 29 | `shots/flow10-10-7-require-receiving-parts-before-completion-a-line-can-be-comp.png` |

### 12 · Alternate part numbers — 6 board(s); › chain: › jumps out of list order on Flow12-5, Flow12-6; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow12-1 | 12.1 Inventory: search finds a part by its old number, the row shows Also: OF-50 | 107 | yes 1 / 6 | Flow12-2 | 19 | `shots/flow12-12-1-inventory-search-finds-a-part-by-its-old-number-the-row-show.png` |
| 2 | Flow12-2 | 12.2 Part Numbers dialog: Current and Last received, alternates, add a number | 108 | yes 2 / 6 | Flow12-3 | 22 | `shots/flow12-12-2-part-numbers-dialog-current-and-last-received-alternates-add.png` |
| 3 | Flow12-3 | 12.3 Add Number: confirm the numbers identify the same part before saving | 109 | yes 3 / 6 | Flow12-4 | 24 | `shots/flow12-12-3-add-number-confirm-the-numbers-identify-the-same-part-before.png` |
| 4 | Flow12-4 | 12.4 Saved: both numbers find the part, Current is unchanged until you set it | 110 | yes 4 / 6 | Flow12-5 | 23 | `shots/flow12-12-4-saved-both-numbers-find-the-part-current-is-unchanged-until-.png` |
| 5 | Flow12-5 | 12.5 Conflict: the number already identifies another part, nothing is saved | 111 | yes 5 / 6 | Flow8-4 | 22 | `shots/flow12-12-5-conflict-the-number-already-identifies-another-part-nothing-.png` |
| 6 | Flow12-6 | 12.6 Look up at another location: found by either number, stock stays per location (S14-E2) | 112 | yes 6 / 6 | Flow1-21 | 18 | `shots/flow12-12-6-look-up-at-another-location-found-by-either-number-stock-sta.png` |

### 13 · Roles & Permissions: who can be assigned parts — 4 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow13-1 | 13.1 Settings > Roles & Permissions, as today; the pencil on Parts Technician or Parts Manager opens Edit Role | 113 | yes 1 / 4 | Flow13-2 | 59 | `shots/flow13-13-1-settings-roles-permissions-as-today-the-pencil-on-parts-tech.png` |
| 2 | Flow13-2 | 13.2 Edit Role: Parts Manager, as today; no Reassign parts tasks permission | 114 | yes 2 / 4 | Flow13-3 | 36 | `shots/flow13-13-2-edit-role-parts-manager-as-today-no-reassign-parts-tasks-per.png` |
| 3 | Flow13-3 | 13.3 Settings > Staff as today: filters, tabs and 11 columns | 115 | yes 3 / 4 | Flow13-4 | 34 | `shots/flow13-13-3-settings-staff-as-today-filters-tabs-and-11-columns.png` |
| 4 | Flow13-4 | 13.4 Edit Staff Member as today: fields, three switches, Technician Hours, billing notice | 116 | yes 4 / 4 | Flow14-1 | 41 | `shots/flow13-13-4-edit-staff-member-as-today-fields-three-switches-technician-.png` |

### 14 · Returns and Part Sales examples — 5 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow14-1 | 14.1 Returns, as today (Returns and Credits tabs, Search, Show cores only, Vendor, Total row) | 117 | yes 1 / 5 | Flow14-2 | 36 | `shots/flow14-14-1-returns-as-today-returns-and-credits-tabs-search-show-cores-.png` |
| 2 | Flow14-2 | 14.2 Part Sales, as today (Number to Returns columns) | 118 | yes 2 / 5 | Flow14-3 | 27 | `shots/flow14-14-2-part-sales-as-today-number-to-returns-columns.png` |
| 3 | Flow14-3 | 14.3 Credits tab, as today (Credit Memo Number to Notes, Date: 60 days, Create Credit) | 119 | yes 3 / 5 | Flow14-4 | 23 | `shots/flow14-14-3-credits-tab-as-today-credit-memo-number-to-notes-date-60-day.png` |
| 4 | Flow14-4 | 14.4 Vendor invoice 88310: Create Return and Create Credit buttons (S7-R8) | 120 | yes 4 / 5 | Flow14-5 | 15 | `shots/flow14-14-4-vendor-invoice-88310-create-return-and-create-credit-buttons.png` |
| 5 | Flow14-5 | 14.5 Create Return opened from vendor invoice 88310: vendor locked, inventory parts listed, Qty To Return blan | 121 | yes 5 / 5 | Flow15-1 | 20 | `shots/flow14-14-5-create-return-opened-from-vendor-invoice-88310-vendor-locked.png` |

### 15 · Top-right account menu — 1 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow15-1 | 15.1 Top-right profile and location menu, as today | 122 | yes 1 / 1 | Flow16-1 | 19 | `shots/flow15-15-1-top-right-profile-and-location-menu-as-today.png` |

### 16 · Records and pages — 12 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow16-1 | 16.1 Work order S2-1093 (Estimate): job line needs approval; its parts are Requested and held out of Tasks unt | 123 | yes 1 / 12 | Flow16-2 | 19 | `shots/flow16-16-1-work-order-s2-1093-estimate-job-line-needs-approval-its-part.png` |
| 2 | Flow16-2 | 16.2 Work order S2-1066 (Complete): three completed lines; oil filters and wheel seals Received, wiper blades  | 124 | yes 2 / 12 | Flow16-3 | 22 | `shots/flow16-16-2-work-order-s2-1066-complete-three-completed-lines-oil-filter.png` |
| 3 | Flow16-3 | 16.3 Work order S2-1051 (Invoiced): air filters Received, oil filters and cabin air filters still Awaiting (Re | 125 | yes 3 / 12 | Flow16-4 | 24 | `shots/flow16-16-3-work-order-s2-1051-invoiced-air-filters-received-oil-filters.png` |
| 4 | Flow16-4 | 16.4 Part sale record P2-1059 as today (Parts, Notes, Stats, Finance): parts from shared data, total $398.45;  | 126 | yes 4 / 12 | Flow16-5 | 11 | `shots/flow16-16-4-part-sale-record-p2-1059-as-today-parts-notes-stats-finance-.png` |
| 5 | Flow16-5 | 16.5 Customers list and customer record: work orders and part sales for the customer; every number opens its r | 127 | yes 5 / 12 | Flow16-6 | 19 | `shots/flow16-16-5-customers-list-and-customer-record-work-orders-and-part-sale.png` |
| 6 | Flow16-6 | 16.6 Vendors list and vendor record (Napa): Contacts, Purchase Orders (open the PO) and Unpaid Invoices from t | 128 | yes 6 / 12 | Flow16-7 | 21 | `shots/flow16-16-6-vendors-list-and-vendor-record-napa-contacts-purchase-orders.png` |
| 7 | Flow16-7 | 16.7 Dashboard: not part of this prototype (the master shows an outside-this-feature note) | 129 | yes 7 / 12 | Flow16-8 | 11 | `shots/flow16-16-7-dashboard-not-part-of-this-prototype-the-master-shows-an-out.png` |
| 8 | Flow16-8 | 16.8 Part Library, as today: list of Part Library parts (read-only here; PRD-27 does not change it) | 130 | yes 8 / 12 | Flow16-9 | 10 | `shots/flow16-16-8-part-library-as-today-list-of-part-library-parts-read-only-h.png` |
| 9 | Flow16-9 | 16.9 Delivery page (vendor invoice 88301), opened from the vendor invoice number on Vendor Invoices or Returns | 131 | yes 9 / 12 | Flow16-10 | 22 | `shots/flow16-16-9-delivery-page-vendor-invoice-88301-opened-from-the-vendor-in.png` |
| 10 | Flow16-10 | 16.10 Inventory: the history icon opens the history of the part (event, purchase order, quantity, when), with  | 132 | yes 10 / 12 | Flow16-11 | 11 | `shots/flow16-16-10-inventory-the-history-icon-opens-the-history-of-the-part-eve.png` |
| 11 | Flow16-11 | 16.11 Vendor Invoices with the seeded vendor invoices: each invoice number opens its vendor invoice page; Rece | 133 | yes 11 / 12 | Flow16-12 | 48 | `shots/flow16-16-11-vendor-invoices-with-the-seeded-vendor-invoices-each-invoice.png` |
| 12 | Flow16-12 | 16.12 Vendor Invoices, Export filter QB Unexported: vendor invoice 88301 shows QB Unexported, the reason line  | 134 | yes 12 / 12 | Flow17-1 | 25 | `shots/flow16-16-12-vendor-invoices-export-filter-qb-unexported-vendor-invoice-8.png` |

### 17 · Corrections and vendor invoice actions — 21 board(s); › chain: 4 board(s) without a bar; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow17-1 | 17.1 Vendor Invoices row ⋮: only the actions that apply (S13-R56) | 135 | yes 1 / 18 | Flow17-2 | 33 | `shots/flow17-17-1-vendor-invoices-row-only-the-actions-that-apply-s13-r56.png` |
| 2 | Flow17-2 | 17.2 Edit Vendor Invoice: Save Vendor Invoice and Save Correction on a posted vendor invoice (S13-R16) | 136 | yes 2 / 18 | Flow17-3 | 112 | `shots/flow17-17-2-edit-vendor-invoice-save-vendor-invoice-and-save-correction-.png` |
| 3 | Flow17-3 | 17.3 Edit Vendor Invoice on Napa 88290: what each change does | 137 | yes 3 / 18 | Flow17-4 | 10 | `shots/flow17-17-3-edit-vendor-invoice-on-napa-88290-what-each-change-does.png` |
| 4 | Flow17-4 | 17.4 Linked credits and additional vendor invoices: credits on Returns › Credits, additional vendor invoices o | 138 | yes 4 / 18 | Flow17-5 | 17 | `shots/flow17-17-4-linked-credits-and-additional-vendor-invoices-credits-on-ret.png` |
| 5 | Flow17-5 | 17.5 Closed-period correction waits for confirmation (S9-R13) | 139 | yes 5 / 18 | Flow17-6 | 25 | `shots/flow17-17-5-closed-period-correction-waits-for-confirmation-s9-r13.png` |
| 6 | Flow17-6 | 17.6 Discard this correction? dialog | 140 | yes 6 / 18 | Flow17-9 | 13 | `shots/flow17-17-6-discard-this-correction-dialog.png` |
| 7 | Flow17-9 | 17.9 Mark Placed: on the vendor order header of PO detail (S2-R4) | 141 | yes 7 / 18 | Flow17-10 | 10 | `shots/flow17-17-9-mark-placed-on-the-vendor-order-header-of-po-detail-s2-r4.png` |
| 8 | Flow17-10 | 17.10 Receive cost notices, and the PO line takes the received cost (S9-R1, S9-R32) | 142 | yes 8 / 18 | Flow17-11 | 10 | `shots/flow17-17-10-receive-cost-notices-and-the-po-line-takes-the-received-cost.png` |
| 9 | Flow17-11 | 17.11 PO detail ⋮: Expand All Rows, Collapse All Rows, Delete PO (S5-R13) | 143 | yes 9 / 18 | Flow17-12 | 10 | `shots/flow17-17-11-po-detail-expand-all-rows-collapse-all-rows-delete-po-s5-r13.png` |
| 10 | Flow17-12 | 17.12 Receive is disabled only on an inventory PO with no vendor | 144 | yes 10 / 18 | Flow17-13 | 12 | `shots/flow17-17-12-receive-is-disabled-only-on-an-inventory-po-with-no-vendor.png` |
| 11 | Flow17-13 | 17.13 Qty Ordered on Receive for an invoiced or paid work order or part sale (S6-R31) | 145 | no | — | 85 | `shots/flow17-17-13-qty-ordered-on-receive-for-an-invoiced-or-paid-work-order-or.png` |
| 12 | Flow17-14 | 17.14 Vendor Invoices search also matches work-order and part-sale numbers (S13-R15) | 146 | yes 12 / 18 | Flow17-15 | 13 | `shots/flow17-17-14-vendor-invoices-search-also-matches-work-order-and-part-sale.png` |
| 13 | Flow17-15 | 17.15 Delete Vendor Invoice: the row ⋮, the dialog and the result | 147 | yes 13 / 18 | Flow17-16 | 22 | `shots/flow17-17-15-delete-vendor-invoice-the-row-the-dialog-and-the-result.png` |
| 14 | Flow17-16 | 17.16 Delete Vendor Invoice on an invoiced job: Needs Freight Review | 148 | yes 14 / 18 | Flow17-17 | 87 | `shots/flow17-17-16-delete-vendor-invoice-on-an-invoiced-job-needs-freight-revie.png` |
| 15 | Flow17-17 | 17.17 Open Vendor Invoice To Correct | 149 | yes 15 / 18 | Flow17-18 | 63 | `shots/flow17-17-17-open-vendor-invoice-to-correct.png` |
| 16 | Flow17-18 | 17.18 Work order Audit Log after Mark Reviewed: Freight reviewed with who and when (S11-R17) | 150 | yes 16 / 18 | Flow17-19 | 36 | `shots/flow17-17-18-work-order-audit-log-after-mark-reviewed-freight-reviewed-wi.png` |
| 17 | Flow17-19 | 17.19 Vendor invoice that needs export review: the Edit Vendor Invoice button | 151 | yes 17 / 18 | Flow17-20 | 23 | `shots/flow17-17-19-vendor-invoice-that-needs-export-review-the-edit-vendor-invo.png` |
| 18 | Flow17-20 | 17.20 Edit Vendor Invoice: the line with no cost shows the amber Cost box and Cost missing | 152 | yes 18 / 18 | Flow18-1 | 34 | `shots/flow17-17-20-edit-vendor-invoice-the-line-with-no-cost-shows-the-amber-co.png` |
| 19 | Flow17-21 | 17.21 Edit Vendor Invoice without See Financial Data: no costs or totals, only invoice number, date and descri | not listed (canvas only) | no | — | 25 | `shots/flow17-17-21-edit-vendor-invoice-without-see-financial-data-no-costs-or-t.png` |
| 20 | Flow17-22 | 17.22 Delete Vendor Invoice saved by Quick Receive: its parts and the stock they added come off (S13-R71) | not listed (canvas only) | no | — | 54 | `shots/flow17-17-22-delete-vendor-invoice-saved-by-quick-receive-its-parts-and-t.png` |
| 21 | Flow17-23 | 17.23 Remove Item on a PO line: the message says where the part went back to | not listed (canvas only) | no | — | 24 | `shots/flow17-17-23-remove-item-on-a-po-line-the-message-says-where-the-part-wen.png` |

### 18 · Vendors — 9 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow18-1 | 18.1 The Parts left nav: Vendors | 153 | yes 1 / 9 | Flow18-2 | 34 | `shots/flow18-18-1-the-parts-left-nav-vendors.png` |
| 2 | Flow18-2 | 18.2 Vendors: the vendor list and New Vendor | 154 | yes 2 / 9 | Flow18-3 | 34 | `shots/flow18-18-2-vendors-the-vendor-list-and-new-vendor.png` |
| 3 | Flow18-3 | 18.3 New Vendor: the same fields as today, one Save & Close | 155 | yes 3 / 9 | Flow18-4 | 50 | `shots/flow18-18-3-new-vendor-the-same-fields-as-today-one-save-close.png` |
| 4 | Flow18-4 | 18.4 New Vendor filled in: Save & Close | 156 | yes 4 / 9 | Flow18-5 | 50 | `shots/flow18-18-4-new-vendor-filled-in-save-close.png` |
| 5 | Flow18-5 | 18.5 The new vendor is in the list | 157 | yes 5 / 9 | Flow18-6 | 36 | `shots/flow18-18-5-the-new-vendor-is-in-the-list.png` |
| 6 | Flow18-6 | 18.6 Vendor Invoices › Record Carrier Invoice: the Carrier box starts empty | 158 | yes 6 / 9 | Flow18-7 | 65 | `shots/flow18-18-6-vendor-invoices-record-carrier-invoice-the-carrier-box-start.png` |
| 7 | Flow18-7 | 18.7 The Carrier box searches the whole vendor list | 159 | yes 7 / 9 | Flow18-8 | 59 | `shots/flow18-18-7-the-carrier-box-searches-the-whole-vendor-list.png` |
| 8 | Flow18-8 | 18.8 Record Carrier Invoice filled in | 160 | yes 8 / 9 | Flow18-9 | 58 | `shots/flow18-18-8-record-carrier-invoice-filled-in.png` |
| 9 | Flow18-9 | 18.9 After Save Carrier Invoice: an ordinary vendor invoice for that vendor | 161 | yes 9 / 9 | Flow19-1 | 53 | `shots/flow18-18-9-after-save-carrier-invoice-an-ordinary-vendor-invoice-for-th.png` |

### 19 · Settings and their effects — 12 board(s); › chain: follows the All screens order; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow19-1 | 19.1 Settings › Work Orders: Require Ordering Parts is on | 162 | yes 1 / 12 | Flow19-2 | 27 | `shots/flow19-19-1-settings-work-orders-require-ordering-parts-is-on.png` |
| 2 | Flow19-2 | 19.2 Require Ordering Parts turned off: the confirmation line | 163 | yes 2 / 12 | Flow19-3 | 28 | `shots/flow19-19-2-require-ordering-parts-turned-off-the-confirmation-line.png` |
| 3 | Flow19-3 | 19.3 Work order Parts tab with ordering off: no Order button, parts are Awaiting | 164 | yes 3 / 12 | Flow19-4 | 37 | `shots/flow19-19-3-work-order-parts-tab-with-ordering-off-no-order-button-parts.png` |
| 4 | Flow19-4 | 19.4 Tasks with ordering off: Requested, Inventory and Receive; no Auth To Order tab | 165 | yes 4 / 12 | Flow19-5 | 42 | `shots/flow19-19-4-tasks-with-ordering-off-requested-inventory-and-receive-no-a.png` |
| 5 | Flow19-5 | 19.5 Receive with ordering off: a part with no vendor shows Assign Vendor | 166 | yes 5 / 12 | Flow19-6 | 121 | `shots/flow19-19-5-receive-with-ordering-off-a-part-with-no-vendor-shows-assign.png` |
| 6 | Flow19-6 | 19.6 Settings: Require Receiving Parts Before Completion is on | 167 | yes 6 / 12 | Flow19-7 | 28 | `shots/flow19-19-6-settings-require-receiving-parts-before-completion-is-on.png` |
| 7 | Flow19-7 | 19.7 Work order Lines tab: Complete on the last line | 168 | yes 7 / 12 | Flow19-8 | 48 | `shots/flow19-19-7-work-order-lines-tab-complete-on-the-last-line.png` |
| 8 | Flow19-8 | 19.8 Complete is blocked: the line completes but the work order cannot | 169 | yes 8 / 12 | Flow19-9 | 46 | `shots/flow19-19-8-complete-is-blocked-the-line-completes-but-the-work-order-ca.png` |
| 9 | Flow19-9 | 19.9 Settings: Require Picking Inventory Parts | 170 | yes 9 / 12 | Flow19-10 | 28 | `shots/flow19-19-9-settings-require-picking-inventory-parts.png` |
| 10 | Flow19-10 | 19.10 Picking turned off: the inventory part shows Picked with no Pick button | 171 | yes 10 / 12 | Flow19-11 | 29 | `shots/flow19-19-10-picking-turned-off-the-inventory-part-shows-picked-with-no-p.png` |
| 11 | Flow19-11 | 19.11 Settings: Alternate purchase order numbering | 172 | yes 11 / 12 | Flow19-12 | 28 | `shots/flow19-19-11-settings-alternate-purchase-order-numbering.png` |
| 12 | Flow19-12 | 19.12 Alternate numbering turned on: the confirmation line | 173 | yes 12 / 12 | Flow20-1 | 28 | `shots/flow19-19-12-alternate-numbering-turned-on-the-confirmation-line.png` |

### Quick Receive — 16 board(s); › chain: 7 board(s) without a bar; Finished: yes

| # | Board | Title | All screens position | Prototype bar | › goes to | Clickables swept | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | Flow20-1 | 20.1 Tasks: a secondary Quick Receive button, left of Add Part | 174 | yes 1 / 11 | Flow20-2 | 57 | `shots/flow20-20-1-tasks-a-secondary-quick-receive-button-left-of-add-part.png` |
| 2 | Flow20-2 | 20.2 Quick Receive opens empty: vendor, invoice number and date, then the parts | 175 | no | — | 78 | `shots/flow20-20-2-quick-receive-opens-empty-vendor-invoice-number-and-date-the.png` |
| 3 | Flow20-3 | 20.3 Vendor is searchable | 176 | yes 3 / 11 | Flow20-4 | 73 | `shots/flow20-20-3-vendor-is-searchable.png` |
| 4 | Flow20-4 | 20.4 Destination is searchable; it starts as Inventory | 177 | yes 4 / 11 | Flow20-5 | 83 | `shots/flow20-20-4-destination-is-searchable-it-starts-as-inventory.png` |
| 5 | Flow20-5 | 20.5 Quick Receive filled in: one Inventory part and parts for two work orders | 178 | no | — | 87 | `shots/flow20-20-5-quick-receive-filled-in-one-inventory-part-and-parts-for-two.png` |
| 6 | Flow20-6 | 20.6 Receive Parts on a work-order part: Which line is this part for? | 179 | yes 6 / 11 | Flow20-7 | 63 | `shots/flow20-20-6-receive-parts-on-a-work-order-part-which-line-is-this-part-f.png` |
| 7 | Flow20-7 | 20.7 A work-order part goes on that work order’s PO | 180 | yes 7 / 11 | Flow20-8 | 21 | `shots/flow20-20-7-a-work-order-part-goes-on-that-work-order-s-po.png` |
| 8 | Flow20-8 | 20.8 The PO page: History shows the receipt | 181 | yes 8 / 11 | Flow20-9 | 20 | `shots/flow20-20-8-the-po-page-history-shows-the-receipt.png` |
| 9 | Flow20-9 | 20.9 Vendor Invoices: the vendor bill was recorded | 182 | yes 9 / 11 | Flow20-10 | 52 | `shots/flow20-20-9-vendor-invoices-the-vendor-bill-was-recorded.png` |
| 10 | Flow20-10 | 20.10 Inventory: a Quick Receive button next to Search | 183 | yes 10 / 11 | Flow20-11 | 50 | `shots/flow20-20-10-inventory-a-quick-receive-button-next-to-search.png` |
| 11 | Flow20-11 | 20.11 Quick Receive: invoice number still empty, so Receive Parts stays off | 184 | yes 11 / 11 | Flow20-11 | 72 | `shots/flow20-20-11-quick-receive-invoice-number-still-empty-so-receive-parts-st.png` |
| 12 | Flow20-12 | 20.12 Quick Receive: Destination lists every open work order and part sale, including one created in this sess | not listed (canvas only) | no | — | 85 | `shots/flow20-20-12-quick-receive-destination-lists-every-open-work-order-and-pa.png` |
| 13 | Flow20-13 | 20.13 Quick Receive: typing a Cost fills Sell Price from the pricing matrix; staff can change it (S6-R44) | not listed (canvas only) | no | — | 72 | `shots/flow20-20-13-quick-receive-typing-a-cost-fills-sell-price-from-the-pricin.png` |
| 14 | Flow20-14 | 20.14 Quick Receive without See Financial Data: no Cost, Sell Price or Total (S6-R42) | not listed (canvas only) | no | — | 69 | `shots/flow20-20-14-quick-receive-without-see-financial-data-no-cost-sell-price-.png` |
| 15 | Flow20-15 | 20.15 Quick Receive: a vendor invoice number already saved asks to add to it (S13-R72) | not listed (canvas only) | no | — | 74 | `shots/flow20-20-15-quick-receive-a-vendor-invoice-number-already-saved-asks-to-.png` |
| 16 | Flow20-16 | 20.16 Quick Receive: Part Number searches the parts catalog | not listed (canvas only) | no | — | 73 | `shots/flow20-20-16-quick-receive-part-number-searches-the-parts-catalog.png` |

## Master journeys (Main.dc.html, in-memory state, fresh load per journey)

Each journey starts from a fresh load of the master (state resets on reload). Steps and screenshots: `work/flow-runs.json`, `shots/flows/<id>-NN.png`. "Finished" means every step was found and performed and the last screen was captured.

| Journey | What it does | Steps | Finished | Where it stops / note |
|---|---|---|---|---|
| M01-order-from-tasks | Order from Tasks: Auth To Order, tick Radiator, Order on the black bar, part shows on Receive | 7 | yes | end screen captured |
| M02-requested-save | Requested: type a sell price, row Save moves the part to Auth To Order | 5 | yes | end screen captured |
| M03-receive-from-tasks | Receive from Tasks: tick Gasket, Receive, invoice number and date, Receive Parts | 9 | yes | end screen captured |
| M03b-receive-two-pos | Receive one vendor invoice across two POs from the Receive tab (Napa parts on two POs) | 11 | yes | end screen captured |
| M04-quick-receive | Quick Receive from Tasks: vendor, invoice, one Inventory part, Receive Parts | 11 | yes | end screen captured |
| M05-new-po-draft | New PO with no vendor: Save & Close asks to Save as Draft | 6 | yes | end screen captured |
| M05b-new-po-order | New PO with vendor and a part: Add, Save & Close | 9 | yes | end screen captured |
| M06-drafts-open-po | Tasks Drafts window: Open PO on a placed PO with Parts Missing (I2-1059), add a part, Save & Close | 8 | yes | end screen captured |
| M07-freight | Freight on Receive (board 4.5 recipe): F-4410, + Add Freight 60, charge to customers, Receive Parts, work order Freight line, Edit Freight | 16 | yes | end screen captured |
| M08-carrier-bill | Record Carrier Invoice from Vendor Invoices: Purolator PU-9001, subtotal 105, Save | 8 | yes | end screen captured |
| M09-undo-placement | Undo Placement on PO detail S2-1070: reason, confirm | 7 | yes | end screen captured |
| M10-cancel-qty | Cancel unreceived quantity on PO detail S2-1070, keep 'The job still needs these' ticked | 6 | yes | end screen captured |
| M11-remove-item | Remove Item on PO I2-1048: confirm in the row | 5 | yes | end screen captured |
| M12-delete-po | Delete PO from PO detail ⋮ | 6 | yes | end screen captured |
| M13-find-po-history | Find a PO by part number (of-51), open it, History, ⋮ Audit Log | 8 | yes | end screen captured |
| M13b-po-audit-log | Purchase Orders ⋮ after New PO: Audit Log (Purchase Order Log) | 4 | yes | end screen captured |
| M14-edit-vendor-invoice | Vendor Invoices row ⋮: Edit Vendor Invoice | 4 | yes | end screen captured |
| M14b-delete-vendor-invoice | Vendor Invoices row ⋮: Delete Vendor Invoice | 5 | yes | end screen captured |
| M14c-create-return | Vendor invoice 88421 page: Create Return | 4 | yes | end screen captured |
| M15-new-vendor | Vendors: New Vendor, Save & Close | 5 | yes | end screen captured |
| M16-alt-part-numbers | Inventory OF-51: Part Numbers dialog, Add Number OF-49 | 6 | yes | end screen captured |
| M16b-alt-part-conflict | Inventory OF-51: Add Number BP-300 (conflict) | 5 | yes | end screen captured |
| M17-account-menu | Top-right account menu | 3 | yes | end screen captured |
| M18-add-part | Tasks Add Part to Inventory: destination Inventory, part, Save | 7 | yes | end screen captured |
| M19-work-order-order | Work order S2-1057: Order on an Auth To Order part | 4 | yes | end screen captured |
| M19b-work-order-receive | Work order S2-1057: Receive on an Awaiting part opens Receive Parts | 4 | yes | end screen captured |
| M20-group-by-vendor | Tasks Group By Vendor, then the x clears it | 3 | yes | end screen captured |
| M21-assignee-filter | Tasks Assignee filter | 2 | yes | end screen captured |
| M22-search-tasks | Tasks Search | 3 | yes | end screen captured |
| M23-receive-sort-po-created | Receive tab: sort PO Created | 3 | yes | end screen captured |
| M24-unsaved-leave | Edit a Receive row, then switch tab: unsaved changes dialog | 4 | yes | Only opens the row editor; the dialog itself is reached in M24b. |
| M25-bulk-receive | Purchase Orders: tick two POs, Receive Selected, bulk receive page | 5 | yes | end screen captured |
| M26-returns-credits | Returns › Credits tab | 2 | yes | end screen captured |
| M27-simulation | Simulation panel (prototype only): teammate order | 2 | yes | end screen captured |
| M20b-group-by-vendor-pick | Group By › Vendor, then the x puts it back to Work Order | 4 | yes | end screen captured |
| M21b-assignee-pick | Assignee filter: tick Dana Wells | 4 | yes | end screen captured |
| M28-inventory-tab-order | Tasks Inventory tab: tick parts, Order | 5 | yes | end screen captured |
| M29-receive-later | Work order S2-1057: Receive arrow, Receive Later | 5 | yes | Only opens the ▾ menu; Receive Later is chosen in M29b. |
| M30-settings-ordering-off | Settings › Work Orders: turn Require Ordering Parts off, Tasks loses the Auth To Order tab | 8 | yes | end screen captured |
| M31-settings-alt-numbering | Settings › Work Orders: turn Use alternate PO numbering on (flow board 19.11 calls it Alternate purchase order numbering) | 5 | yes | end screen captured |
| M32-roles | Settings › Roles & Permissions, pencil on Parts Manager, Edit Role | 5 | yes | end screen captured |
| M24b-unsaved-leave-dialog | Receive tab: type a cost on a row, switch to Requested: unsaved changes dialog | 6 | yes | Dialog "You have unsaved changes on 1 line" with Keep Editing / Save Changes. |
| M29b-receive-later-confirm | Work order S2-1057: Receive arrow, choose Receive Later | 6 | yes | Toast "Receive Later used for S2-1057: its waiting parts now show A…". |

## › chain jumps (the bar's › order differs from the All screens order)

| Board | › goes to | Next in All screens |
|---|---|---|
| Flow1-10 | Flow2-1 | Flow1-21 |
| Flow8-3 | Flow9-1 | Flow8-4 |
| Flow8-4 | Flow12-6 | Flow8-8 |
| Flow8-10 | Flow13-1 | Flow9-1 |
| Flow12-5 | Flow8-4 | Flow12-6 |
| Flow12-6 | Flow1-21 | Flow13-1 |

These six jumps mean ‹ › alone never visits every listed screen; all 184 were opened through the All screens list instead. Prototype navigation only, not a product behaviour.

## Unfinished or not reachable
- No page flow is unfinished: all 194 boards open and every non-bar clickable on each board was clicked in the one-click sweep (`work/sweep-log.json`).
- The 31 boards without a bar cannot be reached with ‹ › or All screens; they are reached only from the canvas. That is a prototype limit, not a product behaviour.
- Exploration probes `D*` and `X*` in `shots/flows/` are earlier locator trials (some marked STOPPED because a locator was wrong); they are not journeys and are superseded by the M-journeys above.
