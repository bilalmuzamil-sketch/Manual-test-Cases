# PO and Receiving - staging "before" pictures retaken (22 Dec 2026)

Staging `v26.50.3-b388dda`, location Staging Heavy Duty - 9919, app time zone America/Edmonton, browser time zone America/Edmonton, pictures at 2x. Feature not deployed (see DEPLOYMENT-CHECK.md). These replace the 21 Dec pictures for the six cases below (21 Dec files kept). Full detail per case in MANIFEST.json.

| Case | TMS id | Status | Pictures | Note |
|---|---|---|---|---|
| PR-INV-003-2 | 10007537 | DONE | 2 | Clock icon with tooltip "Part History" and the Part History page, both as PR-INV-3b Tester |
| PR-INV-040-3 | 10007588 | DONE | 4 | Lines tab: no Receive control on the pump row, ⋮ menu has "Receive part"; Parts tab: status Awaiting with a plain "Receive" button |
| PR-INV-041-4 | 10007592 | DONE | 2 | Status Approved; Finance tab shows "Create Invoice" available (not clicked) |
| PR-INV-095 | 10007669 | DONE | 1 | Parts tab lists the picked wiper and the received pump, both "Received" |
| PR-INV-094 | 10007668 | DONE | 2 | Fresh work order S2-48440: before Pick line total $375 / Total $432.34; after Pick (clicked in the UI) the same |
| PR-S18-26 | 10007518 | DONE | 4 | Received with PRS18-26-LEGACY-LONG1; Accounting Hub bill posted (12/21/2026, $88.00); exactly one bill with that number among all 13,908 |

## Roles changed (read back after saving)

| Role | Added | Why |
|---|---|---|
| PR-INV-3b Role | viewHistoryLogs | The Part History clock icon and page need View History Logs (viewHistoryLogs). |
| PR-INV-40c Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36). |
| PR-INV-41d Role | seeFinancialData, seeLaborFinancials | The Finance tab needs Invoicing & Payments view AND See Financial Data (WorkOrderTabs.vue:108-110); the Parts tab also needs See Financial Data. |
| PR-INV-95 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36). |
| PR-INV-94 Role | woPickParts | The line's Pick button needs Work Orders - Pick Parts (woPickParts, PartRequestActionButton.vue:74-81). |

## Shared settings changed and restored

| When (UTC) | Setting | Before | Set to | Read back | Why |
|---|---|---|---|---|---|
| 2026-12-22T05:24:49.040Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-041-4 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T05:26:15.381Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-041-4: restore after the pictures |
| 2026-12-22T05:27:03.956Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-041-4 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T05:27:50.351Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-041-4: restore after the pictures |
| 2026-12-22T05:28:02.860Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-041-4 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T05:28:49.869Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-041-4: restore after the pictures |
| 2026-12-22T05:29:09.501Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-041-4 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T05:29:58.566Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-041-4: restore after the pictures |

## PR-INV-003-2 (TMS 10007537) - DONE

Part History page keeps the same layout and entry names. User: PR-INV-3b Tester.

Re-taken because the role lacked View History Logs (21 Dec pictures of the icon/page were taken as Admin Shopview). After adding it, PR-INV-3b Tester sees the clock icon and the Part History page.

- `PR-INV-003-2/01-inventory-row-part-history-icon.png` - Parts → Inventory as PR-INV-3b Tester, searched for PRINV3B-AF: the PR-INV-3b Air Filter row (vendor PR-INV-3b Vendor, bin H3B, quantity 4, 4 available) with the Part History clock icon at the start of the row; hovering it shows the tooltip "Part History"
- `PR-INV-003-2/02-part-history.png` - Part History page of PR-INV-3b Air Filter (part number PRINV3B-AF), opened from the clock icon as PR-INV-3b Tester: one entry only, by Admin Shopview on Dec 21, 2026 09:52 AM: "Received | PR-INV-3b Vendor - PR-INV-3b-1 | Bin: H3B | Starting qty: 0 | New qty: 4 | Qty change: 4"

## PR-INV-040-3 (TMS 10007588) - DONE

With Require Receiving off the Receive control stays as before. User: PR-INV-40c Tester.

Require Receiving Parts Before Completion was OFF throughout (read back from the settings before and after; see _settings-check picture); it was not changed for this case. With See Financial Data added, PR-INV-40c Tester now sees the Parts tab. On the Lines tab the pump row shows no Receive button, arrow or "Receive Later", and its ⋮ menu offers "Receive part"; on the Parts tab the row shows status "Awaiting" and a plain "Receive" button. Nothing was received.

- `PR-INV-040-3/01-work-order-lines-pump-row.png` - Work order S2-48338 (PR-INV-40c Customer), Lines tab, as PR-INV-40c Tester, pointer on the PR-INV-40c Pump row (ordered, not received), Require Receiving Parts Before Completion off: the row shows no Receive button, no arrow and no "Receive Later"
- `PR-INV-040-3/02-pump-row-menu.png` - The PR-INV-40c Pump row's ⋮ menu on the Lines tab of S2-48338: Move, Add Part Fee / Discount, Receive part
- `PR-INV-040-3/03-parts-tab-pump-row.png` - Work order S2-48338, Parts tab, as PR-INV-40c Tester: PR-INV-40c Pump (PRINV40C-PMP, quantity 1, cost $60.00, sell $90.00, vendor PR-INV-40c Vendor) has the status "Awaiting" and a plain blue "Receive" button (no arrow, no "Receive Later")
- `PR-INV-040-3/04-parts-tab-pump-menu.png` - The PR-INV-40c Pump row's ⋮ menu on the Parts tab of S2-48338: Move, Add Part Fee / Discount (no receive choice in this menu)

## PR-INV-041-4 (TMS 10007592) - DONE

With Require Receiving on invoicing waits for the receipt as before. User: PR-INV-41d Tester.

Require Receiving Parts Before Completion was off; it was turned on only while the pictures were taken and restored to off straight after, read back each time. It was cycled four times (05:24-05:30 UTC) because the first three picture runs failed (Finance tab disabled until the contact was set, then two runs where the script did not find the Create Invoice button); all four restores read back off. With the setting on and the pump not received, "Create Invoice" shows and is available (blue, clickable, no tooltip). It was not clicked, so the work order stays uninvoiced; whether a click would be refused was not tested.

- `PR-INV-041-4/01-work-order-status.png` - Work order S2-48341 (PR-INV-41d Customer) as PR-INV-41d Tester with Require Receiving Parts Before Completion on: status Approved, one approved line with its tech story written ("ZZAUTOTEST work done"), PR-INV-41d Pump ordered and not received; the tabs are Lines, Parts, Notes, Stats, Finance
- `PR-INV-041-4/02-finance-tab-create-invoice.png` - Finance tab of work order S2-48341 as PR-INV-41d Tester with Require Receiving Parts Before Completion on: "Create Invoice" shows at the top right and is available (blue, clickable, not greyed out, no tooltip); it was not clicked, so the work order stays uninvoiced

## PR-INV-095 (TMS 10007669) - DONE

A received vendor part and a picked stock part show the same status as before. User: PR-INV-95 Tester.

Require Picking Inventory Parts was ON (read back: autoPickInventoryParts false, which means picking is required; see _settings-check picture). With See Financial Data added, PR-INV-95 Tester now sees the Parts tab. Both rows show the status "Received". The pump's sell price shows $0.90 (as seeded on 21 Dec); not changed.

- `PR-INV-095/01-parts-tab-both-parts.png` - Work order S2-48352 (PR-INV-95 Customer), Parts tab, as PR-INV-95 Tester: PR-INV-95 Wiper (PRINV95-WP, from Inventory, picked) shows the status "Received"; PR-INV-95 Pump (PRINV95-PMP, received on vendor invoice PR-INV-95-1) shows the status "Received"

## PR-INV-094 (TMS 10007668) - DONE

An In Stock part counts in the line total only after Pick. User: PR-INV-94 Tester.

Require Picking Inventory Parts was ON (read back; see _settings-check picture). With Pick Parts added, PR-INV-94 Tester sees the green "Pick" button and clicked it in the UI (no dialog appeared). The inventory part's own sell price is $40.00; the wiper was put on the line at $25.00 as on 21 Dec. Today the $25 wiper already counts in the line total ($375) and the Total ($432.34) before Pick, and both stay the same after Pick.

- `PR-INV-094/01-before-pick.png` - Work order S2-48440 (PR-INV-94 Customer) as PR-INV-94 Tester before Pick: PR-INV-94 Wiper (PRINV94-WP, quantity 1, $25.00) shows "In Stock" and a green "Pick" button; the line total is $375 (labor $350 + wiper $25); Financial Info shows Parts $25.00 and Total $432.34
- `PR-INV-094/02-after-pick.png` - The same work order S2-48440 after PR-INV-94 Tester clicked "Pick" (page reloaded): "In Stock" and "Pick" are gone from the wiper row; the line total is still $375 and Financial Info still shows Parts $25.00 and Total $432.34

## PR-S18-26 (TMS 10007518) - DONE

Accounting Hub bills from before release are unchanged after release. User: Admin Shopview (DEV quick-login Admin).

Yesterday's attempt (30-character number) was refused with "Invoice number is too long. Max length is 21 characters."; today the 21-character number PRS18-26-LEGACY-LONG1 was received in the UI as Admin at Staging Heavy Duty - 9919. The bill posted to Accounting Hub within a minute. All 13,908 Accounting Hub bills (140 pages) were read through the bill list and exactly one has the number PRS18-26-LEGACY-LONG1; the Bills list filtered on PRS18-26 shows only that one. The bill date is 12/21/2026 because it was still 21 Dec at the location when it was received.

- `PR-S18-26/01-receive-filled.png` - Receive Parts for purchase order I2-1714 (PR-S18-26 Vendor) as Admin Shopview at Staging Heavy Duty - 9919: 1 PR-S18-26 Pump (PRS1826-PMP) at $88.00, Vendor Invoice # "PRS18-26-LEGACY-LONG1" (21 characters), total $88.00, before clicking Receive Parts
- `PR-S18-26/02-shopview-vendor-invoice.png` - ShopView vendor invoice PRS18-26-LEGACY-LONG1 (PR-S18-26 Vendor, purchase order I2-1714): invoice date Today (21 Dec 2026, location time), due Jan 20, 2027, 1 PR-S18-26 Pump at $88.00
- `PR-S18-26/03-accounting-hub-bill.png` - Accounting Hub bill PRS18-26-LEGACY-LONG1 (PR-S18-26 Vendor), status Posted: Bill # PRS18-26-LEGACY-LONG1, Date 12/21/2026, Due 01/20/2027, one line PR-S18-26 Pump 1 × $88.00, Total $88.00, Balance due $88.00, journal entry #26801
- `PR-S18-26/04-accounting-hub-bills-list.png` - Accounting Hub Bills list with the Bill # filter set to PRS18-26: 1 bill shown, PRS18-26-LEGACY-LONG1 (PR-S18-26 Vendor, 12/21/2026, $88.00, Posted)
