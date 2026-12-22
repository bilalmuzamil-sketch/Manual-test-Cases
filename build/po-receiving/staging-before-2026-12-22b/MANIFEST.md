# PO and Receiving - staging "before" pictures retaken, second batch (22 Dec 2026)

Staging `v26.50.3-b388dda`, location Staging Heavy Duty - 9919, app time zone America/Edmonton, browser time zone America/Edmonton, pictures at 2x. Feature not deployed (see DEPLOYMENT-CHECK.md). These replace the 21 Dec pictures for the five cases below (21 Dec files kept). Full detail per case in MANIFEST.json.

| Case | TMS id | Status | Pictures | Note |
|---|---|---|---|---|
| PR-INV-015 | 10007558 | DONE | 3 | Parts tab now visible: Strut "Quoted" with no Order button and no ordering choice in its menu; Mount "Auth To Order" with "Order" |
| PR-INV-021 | 10007568 | DONE | 4 | Fresh invoiced copy S2-48444: Quantity field greyed out, typing 3 does nothing, still 2 after reload (S2-48336 kept for the after run) |
| PR-INV-041-3 | 10007591 | DONE | 4 | S2-48339: Complete → Missing Details (VIN) → "1 line completed.", work order Complete, pump not received, nothing said about it (S2-48340 kept for the after run) |
| PR-INV-054-3 | 10007607 | DONE | 2 | List view: no "Waiting On Parts" column; Tech View: "Waiting On Parts" is the second column |
| PR-INV-093 | 10007667 | DONE | 4 | Fresh copy S2-48443, setting on: Complete → "Receive parts" window ("Optional for this line...") with Cancel / Receive Parts; Cancel clicked (S2-48351 kept for the after run) |

## Roles changed (read back after saving)

| Role | Added | Why |
|---|---|---|
| PR-INV-15 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-21 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-41c Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-54c Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-93 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |

## Shared settings changed and restored

| When (UTC) | Setting | Before | Set to | Read back | Why |
|---|---|---|---|---|---|
| 2026-12-22T07:04:19.412Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:06:16.096Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |
| 2026-12-22T07:06:30.904Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:08:34.716Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |
| 2026-12-22T07:09:45.146Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:11:18.110Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |

Settings pictures: `_settings-check/01-settings-work-orders-on.png` (while on) and `_settings-check/02-settings-work-orders-after.png` (after restore: off).

## Records

| Case | Before picture | After run (left untouched) |
|---|---|---|
| PR-INV-015 | S2-48334 (unchanged since 21 Dec; nothing ordered) | S2-48334 |
| PR-INV-021 | S2-48444 (new today, invoiced) | S2-48336 |
| PR-INV-041-3 | S2-48339 (now Complete after the picture) | S2-48340 |
| PR-INV-054-3 | none | none |
| PR-INV-093 | S2-48443 (new today; Cancel clicked, still Approved) | S2-48351 |

The unit "ZZAUTOTEST PR-INV-41c Customer" (shared by S2-48339 and S2-48340) now has VIN/Serial # 1ZZTEST41C0000001, entered in the Missing Details window; the after run on S2-48340 will therefore not see that window.

## PR-INV-015 (TMS 10007558) - DONE

Ordering a part on an unapproved line is refused as before. User: PR-INV-15 Tester.

Same record as 21 Dec (S2-48334), unchanged since (Strut still Quoted on the unapproved line, Mount still Auth To Order). With See Financial Data added, PR-INV-15 Tester now sees the Parts tab, so the Parts-tab picture is now a real Parts tab (21 Dec's "Parts tab" picture showed the Lines tab). Nothing was ordered.

- `PR-INV-015/01-work-order-lines.png` - Work order S2-48334 (PR-INV-15 Customer), Lines tab, as PR-INV-15 Tester: line 1 (Needs Approval, with Approve and Decline) holds PR-INV-15 Strut with status "Quoted" and no Order button; line 2 (Approved) holds PR-INV-15 Mount with status "Auth To Order" and a blue "Order" button
- `PR-INV-015/02-parts-tab.png` - Work order S2-48334, Parts tab (now shown to PR-INV-15 Tester): the PR-INV-15 Strut row under line 1 has status "Quoted" with only delete and ⋮ (no Order button); the PR-INV-15 Mount row under line 2 has status "Auth To Order" with a blue "Order" button
- `PR-INV-015/03-strut-row-menu.png` - The PR-INV-15 Strut row's ⋮ menu on the Parts tab of S2-48334: Move, Add Part Fee / Discount (no ordering choice)

## PR-INV-021 (TMS 10007568) - DONE

An invoiced work order's part quantity still cannot be changed. User: PR-INV-21 Tester.

Before picture taken on a fresh copy, S2-48444 (created, completed and invoiced today the same way as S2-48336), so the quantity attempt never touches the after-run copy. S2-48336 (21 Dec, Invoiced, Hose quantity 2) is left untouched for the after run; 21 Dec's click on it changed nothing (read back today: quantity 2, Invoiced). On S2-48444 the Quantity field is greyed out (disabled); typing 3 did nothing, no message showed, and after Tab and reload the quantity is still 2.

- `PR-INV-021/01-work-order.png` - Work order S2-48444 (PR-INV-21 Customer, fresh copy made today for this picture), Lines tab, as PR-INV-21 Tester: the line is Complete / Closed Dec 22, 2026; PR-INV-21 Hose quantity 2 with a Receive button
- `PR-INV-021/02-parts-tab.png` - Work order S2-48444, Parts tab (now shown to PR-INV-21 Tester): PR-INV-21 Hose (PRINV21-HSE, PR-INV-21 Vendor) quantity 2, status "Awaiting" with a Receive button; every field on the row is greyed out
- `PR-INV-021/03-try-change-qty.png` - Parts tab of S2-48444 after clicking the PR-INV-21 Hose quantity and typing 3: the Quantity field is greyed out (cannot be edited), still shows 2, and no message appears
- `PR-INV-021/04-after-reload.png` - Parts tab of S2-48444 after pressing Tab and reloading the page: PR-INV-21 Hose quantity is still 2

## PR-INV-041-3 (TMS 10007591) - DONE

With Require Receiving off completion works as before. User: PR-INV-41c Tester.

Require Receiving Parts Before Completion was OFF (read back; see _settings-check/02 picture); not changed for this case. S2-48339 (the 21 Dec before-picture copy) was still unchanged today (21 Dec's click stopped at the Missing Details window), so it was used; S2-48340 is left untouched for the after run. Clicking Complete first opened "Missing Details" asking for the unit's VIN/Serial #; VIN 1ZZTEST41C0000001 was entered and "Complete Line" clicked: "1 line completed." and the work order became Complete with the pump not received; no message or choice about the unreceived part appeared. NOTE for the after run: both copies share the unit "ZZAUTOTEST PR-INV-41c Customer", which now has that VIN, so the after run on S2-48340 will not show the Missing Details window; compare with picture 03/04.

- `PR-INV-041-3/01-lines-tab.png` - Work order S2-48339 (PR-INV-41c Customer), Lines tab, as PR-INV-41c Tester, Require Receiving Parts Before Completion off: status Approved; the approved line (story "ZZAUTOTEST work done") with its green "Complete" button; PR-INV-41c Pump ordered on PO S-48339, not received
- `PR-INV-041-3/02-missing-details.png` - After clicking "Complete" on the line of S2-48339: the "Missing Details" window asks only for the unit's VIN/Serial # (the unit had no VIN); nothing in it about the unreceived pump
- `PR-INV-041-3/03-after-complete.png` - After typing VIN 1ZZTEST41C0000001 and clicking "Complete Line": the message "1 line completed." with a Close button; no message or choice about the unreceived pump
- `PR-INV-041-3/04-after-reload.png` - Work order S2-48339 reloaded: the work order status is "Complete" and the line is complete, while PR-INV-41c Pump is still not received

## PR-INV-054-3 (TMS 10007607) - DONE

Waiting On Parts column defaults stay as before in both views. User: PR-INV-54c Tester.

Pictures only; no records. The view was switched back to the list view after the Tech View picture, as on 21 Dec. Work Orders list: no "Waiting On Parts" column by default; Tech View: "Waiting On Parts" is the second column by default.

- `PR-INV-054-3/01-work-orders-list.png` - Work Orders list, list view, as PR-INV-54c Tester (column settings never changed): default columns On Site, Status, Number, Customer, Asset, Unit, VIN/Serial #, Progress, Service Advisor, Lead Technician, Clocked In, Lines, Maintenance Schedule, Total Price, Created On; no "Waiting On Parts" column
- `PR-INV-054-3/02-tech-view.png` - Tech View as PR-INV-54c Tester (column settings never changed): default columns Status, Waiting On Parts, Number, Customer, Unit, Asset, Progress, Service Advisor, Clocked In, Lines, Assigned Techs, Created On, Total Price; "Waiting On Parts" is the second column

## PR-INV-093 (TMS 10007667) - DONE

The message when a waiting part blocks completion reads as before. User: PR-INV-93 Tester.

Require Receiving Parts Before Completion was off; turned on only for these pictures and restored to off straight after, read back each time (cycled three times, 07:04-07:11 UTC, because the first two picture runs failed: an impersonation retry, then the script looked for a VIN field that was not on the first screen; neither run clicked anything that saves). Before picture taken on a fresh copy, S2-48443; S2-48351 (21 Dec) is unchanged (read back: Approved, line approved, pump waiting to receive) and left untouched for the after run. Clicking Complete opened a "Receive parts" window saying "1 part waiting to receive" / "Optional for this line. Receive it now, or later from the line." (buttons Cancel, Receive Parts) with a second step "Missing Details (1)" (VIN/Serial #). Cancel was clicked; S2-48443 stays Approved and not completed. Point for the case author: the case's step 3 expects "A message says the work order can't be completed yet"; staging today shows this "Receive parts" window, which calls receiving optional for this line.

- `PR-INV-093/01-lines-tab.png` - Work order S2-48443 (PR-INV-93 Customer, fresh copy made today for this picture), Lines tab, as PR-INV-93 Tester, Require Receiving Parts Before Completion on: status Approved; the approved line (story "ZZAUTOTEST work done") with its green "Complete" button; PR-INV-93 Pump ordered on PO S-48443, not received, with a Receive button
- `PR-INV-093/02-receive-parts-dialog.png` - After clicking "Complete" on the line of S2-48443: a "Receive parts" window (S2-48443 · PR-INV-93 Customer) with steps "Receive parts (1)" > "Missing Details (1)", the text "1 part waiting to receive" and "Optional for this line. Receive it now, or later from the line.", and the buttons Cancel and Receive Parts
- `PR-INV-093/03-missing-details-step.png` - The same window after clicking its "Missing Details (1)" step: it asks for the unit's VIN/Serial #, with the buttons Cancel and Complete Line (nothing was entered or clicked)
- `PR-INV-093/04-after-cancel.png` - Work order S2-48443 after clicking Cancel and reloading: still Approved, the line not completed, PR-INV-93 Pump still not received
