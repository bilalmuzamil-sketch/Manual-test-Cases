# PO and Receiving - staging "before" pictures retaken, second batch (22 Dec 2026)

Staging `v26.50.3-b388dda`, location Staging Heavy Duty - 9919, app time zone America/Edmonton, browser time zone America/Edmonton, pictures at 2x. Feature not deployed (see DEPLOYMENT-CHECK.md). These replace the 21 Dec pictures for the five cases below (21 Dec files kept). Full detail per case in MANIFEST.json.

| Case | TMS id | Status | Pictures | Note |
|---|---|---|---|---|
| PR-INV-015 | 10007558 | DONE | 3 | Parts tab now visible: Strut "Quoted" with no Order button and no ordering choice in its menu; Mount "Auth To Order" with "Order" |
| PR-INV-021 | 10007568 | DONE | 4 | Fresh invoiced copy S2-48444: Quantity field greyed out, typing 3 does nothing, still 2 after reload (S2-48336 kept for the after run) |
| PR-INV-041-3 | 10007591 | DONE | 4 | S2-48339: Complete → Missing Details (VIN) → "1 line completed.", work order Complete, pump not received, nothing said about it (S2-48340 kept for the after run) |
| PR-INV-054-3 | 10007607 | DONE | 2 | List view: no "Waiting On Parts" column; Tech View: "Waiting On Parts" is the second column |
| PR-INV-093 | 10007667 | DONE | 16 | Fresh copy S2-48443, setting on, nothing received: line completes ("1 line completed."), work order stops at Review with no message; as the tester (with invoicing permissions added), Create Invoice shows: Need to "Receive Parts" first in order to complete the work order (S2-48351 kept for the after run) |

## Roles changed (read back after saving)

| Role | Added | Why |
|---|---|---|
| PR-INV-15 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-21 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-41c Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-54c Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-93 Role | seeFinancialData, seeLaborFinancials | The work order Parts tab needs Work Orders - Order Parts AND See Financial Data (WorkOrderTabs.vue:30-36); the role editor forces See Financial Data on with Order Parts (PermissionEditor.vue SV-8176), so a real tester with this role sees the Parts tab. |
| PR-INV-93 Role | invoicingPaymentsCreateAndEdit, invoicingPaymentsView | PR-INV-093: the work order "Create Invoice" pictures must be taken as PR-INV-93 Tester (Rule 141, same user on both sides); Create Invoice needs Invoicing & payments - View and Create & Edit. Added at the coordinator's request. |

## Shared settings changed and restored

| When (UTC) | Setting | Before | Set to | Read back | Why |
|---|---|---|---|---|---|
| 2026-12-22T07:04:19.412Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:06:16.096Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |
| 2026-12-22T07:06:30.904Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:08:34.716Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |
| 2026-12-22T07:09:45.146Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 before pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:11:18.110Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093: restore after the pictures |
| 2026-12-22T07:16:47.094Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 follow-up pictures: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:17:52.532Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 follow-up: restore after the pictures |
| 2026-12-22T07:18:56.529Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 follow-up (work-order completion): Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:20:27.089Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 follow-up (work-order completion): restore after the pictures |
| 2026-12-22T07:22:46.472Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 follow-up (Admin: Mark Reviewed on S2-48443): Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:23:15.561Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 follow-up (Admin): restore after the pictures |
| 2026-12-22T07:24:17.459Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 follow-up (Admin: Mark Reviewed on S2-48443): Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:25:30.584Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 follow-up (Admin): restore after the pictures |
| 2026-12-22T07:26:10.544Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 follow-up (Admin: Mark Reviewed on S2-48443): Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:27:10.507Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 follow-up (Admin): restore after the pictures |
| 2026-12-22T07:31:30.844Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | False | True | True | PR-INV-093 Create Invoice as PR-INV-93 Tester: Require Receiving Parts Before Completion on only for the pictures |
| 2026-12-22T07:32:33.485Z | Require Receiving Parts Before Completion (stored as requireVendorInvoiceNumber) | True | False | False | PR-INV-093 Create Invoice as tester: restore after the pictures |

Settings pictures: `_settings-check/01-settings-work-orders-on.png` (while on) and `_settings-check/02-settings-work-orders-after.png` (after restore: off).

## Records

| Case | Before picture | After run (left untouched) |
|---|---|---|
| PR-INV-015 | S2-48334 (unchanged since 21 Dec; nothing ordered) | S2-48334 |
| PR-INV-021 | S2-48444 (new today, invoiced) | S2-48336 |
| PR-INV-041-3 | S2-48339 (now Complete after the picture) | S2-48340 |
| PR-INV-054-3 | none | none |
| PR-INV-093 | S2-48443 (new today; line now Complete, work order Review, contact ZZAUTOTEST PR-INV-93 Customer set, pump not received, not invoiced) | S2-48351 (contact ZZAUTOTEST PR-INV-93 Customer set on 22 Dec 07:31 UTC, nothing else changed) |

The unit "ZZAUTOTEST PR-INV-41c Customer" (shared by S2-48339 and S2-48340) now has VIN/Serial # 1ZZTEST41C0000001, entered in the Missing Details window; the after run on S2-48340 will therefore not see that window. Likewise the unit "ZZAUTOTEST PR-INV-93 Customer" (shared by S2-48443 and S2-48351) now has VIN 1ZZTEST930000001A. ShopView refuses to remove a VIN ("Cannot remove VIN form vehicle, update to valid one"), so neither could be put back.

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

Require Receiving Parts Before Completion was off; turned on only while these pictures were taken and restored to off straight after, read back each time (times in settingsChanged, including runs that failed and changed nothing). Before copy: S2-48443 (fresh today). S2-48351 (21 Dec) is left untouched for the after run (read back: Approved, line approved, pump waiting to receive). First run (01-04): Complete opened a "Receive parts" window, Cancel clicked. Follow-up run (05-09) as PR-INV-93 Tester, nothing received: the only way on is the "Missing Details (1)" step chip (no Next/Skip); VIN 1ZZTEST930000001A entered; "Complete Line" -> "1 line completed."; after reload the LINE is Complete but the WORK ORDER is "Review", not Complete; no message said it could not be completed. The tester has no work-order-level finish control (no Mark Reviewed / Complete / Create Invoice; the ⋮ menu has Audit Log, Add Work Order Fee / Discount, Convert to No Charge, Print Work Order). As Admin Shopview (10-13, taken as Admin, superseded by 14-16 for the tester): "Create Invoice" was greyed out ("Contact must be selected for this work order before invoicing"); after the contact was set on S2-48443 it became available, and clicking it opened "Receive parts": Need to "Receive Parts" first in order to complete the work order (Cancel / Receive Parts). Nothing was received; S2-48443 stays "Review", uninvoiced. Then, at the coordinator's request (Rule 141, same user both sides), PR-INV-93 Role got Invoicing & payments View and Create & Edit, and as PR-INV-93 Tester (14-16, 07:31-07:32 UTC, setting on): "Create Invoice" is in the Lines tab header next to New Line; clicking it opens the same "Receive parts" window: Need to "Receive Parts" first in order to complete the work order (Cancel / Receive Parts / pale Create Invoice); closed with Cancel; still Review, no invoice. The after-run copy S2-48351 had its contact set to ZZAUTOTEST PR-INV-93 Customer (only that field; status stays Approved) so the after run can reach Create Invoice. So with the setting on, the line completes but the work order does not: it stops at Review and the block message appears when completing/invoicing the work order. Point for the case author: the case's step 3 expects a "can't be completed" message after clicking Complete on the line; as the tester the line completes and the work order goes to Review without any message; the message ("Need to \"Receive Parts\" first in order to complete the work order") is shown only at the work-order finish step, which this tester could not reach before the invoicing permissions were added. Unit VIN: the VIN entered in the Missing Details step is stored on the unit "ZZAUTOTEST PR-INV-93 Customer", which S2-48351 shares; ShopView refuses to remove a VIN ("Cannot remove VIN form vehicle, update to valid one"), so the after run on S2-48351 will not get the Missing Details step.

- `PR-INV-093/01-lines-tab.png` - Work order S2-48443 (PR-INV-93 Customer, fresh copy made today for this picture), Lines tab, as PR-INV-93 Tester, Require Receiving Parts Before Completion on: status Approved; the approved line (story "ZZAUTOTEST work done") with its green "Complete" button; PR-INV-93 Pump ordered on PO S-48443, not received, with a Receive button
- `PR-INV-093/02-receive-parts-dialog.png` - After clicking "Complete" on the line of S2-48443: a "Receive parts" window (S2-48443 · PR-INV-93 Customer) with steps "Receive parts (1)" > "Missing Details (1)", the text "1 part waiting to receive" and "Optional for this line. Receive it now, or later from the line.", and the buttons Cancel and Receive Parts
- `PR-INV-093/03-missing-details-step.png` - The same window after clicking its "Missing Details (1)" step: it asks for the unit's VIN/Serial #, with the buttons Cancel and Complete Line (nothing was entered or clicked)
- `PR-INV-093/04-after-cancel.png` - Work order S2-48443 after clicking Cancel and reloading: still Approved, the line not completed, PR-INV-93 Pump still not received
- `PR-INV-093/05-complete-receive-parts-window.png` - Follow-up run (07:16-07:18 UTC, setting on), work order S2-48443 as PR-INV-93 Tester: after clicking "Complete" on the line, the same "Receive parts" window: "1 part waiting to receive" / "Optional for this line. Receive it now, or later from the line."; buttons Cancel and Receive Parts; step chips "Receive parts (1)" > "Missing Details (1)". The only way on without receiving is the "Missing Details (1)" step chip (there is no Next or Skip button)
- `PR-INV-093/06-missing-details-vin-filled.png` - After clicking the "Missing Details (1)" chip (nothing received): the window now titled "Missing Details" with the VIN/Serial # field filled with 1ZZTEST930000001A; buttons Cancel and Complete Line
- `PR-INV-093/07-after-complete-line.png` - After clicking "Complete Line": the message "1 line completed." with a Close button; no message that the work order cannot be completed; PR-INV-93 Pump still not received
- `PR-INV-093/08-after-reload.png` - Work order S2-48443 reloaded as PR-INV-93 Tester: the work order status is "Review" (not Complete); the line is "Complete, Closed Dec 22, 2026"; PR-INV-93 Pump is "Awaiting" with a Receive button; the unit now shows VIN/Serial # 1ZZTEST930000001A
- `PR-INV-093/09-work-order-status-menu.png` - Work-order-level controls for PR-INV-93 Tester on S2-48443 (status Review): the "Review" badge opens nothing; the ⋮ menu beside New Line lists only Audit Log, Add Work Order Fee / Discount, Convert to No Charge, Print Work Order; no Mark Reviewed, Complete or Create Invoice control is shown to this tester
- `PR-INV-093/10-admin-create-invoice-tooltip.png` - Taken as Admin, superseded by 14+ for the tester. Same work order as Admin Shopview (DEV quick-login Admin, setting on, 07:26 UTC): the header shows a greyed-out "Create Invoice" button; its tooltip reads "Contact must be selected for this work order before invoicing"
- `PR-INV-093/11-admin-create-invoice-with-contact.png` - Taken as Admin, superseded by 14+ for the tester. As Admin Shopview after the contact "ZZAUTOTEST PR-INV-93 Customer" was set on S2-48443 (reloaded): "Create Invoice" is now available (blue, no tooltip)
- `PR-INV-093/12-admin-after-create-invoice.png` - Taken as Admin, superseded by 14+ for the tester. As Admin Shopview after clicking "Create Invoice": a "Receive parts" window (S2-48443 · ZZAUTOTEST PR-INV-93 Customer) with "1 part waiting to receive" and the words: Need to "Receive Parts" first in order to complete the work order; buttons Cancel and Receive Parts (with a drop-down arrow). Nothing was received; the window was closed
- `PR-INV-093/13-admin-after-reload.png` - Taken as Admin, superseded by 14+ for the tester. S2-48443 reloaded as Admin Shopview after closing that window: still "Review", not completed and not invoiced; PR-INV-93 Pump still Awaiting
- `PR-INV-093/14-tester-create-invoice.png` - As PR-INV-93 Tester (role now with Invoicing & payments View and Create & Edit), setting on, 07:31 UTC: work order S2-48443 (status Review, contact ZZAUTOTEST PR-INV-93 Customer), Lines tab; "Create Invoice" is in the header at the top right, next to New Line, available (blue, no tooltip); a Finance tab is now shown too
- `PR-INV-093/15-tester-after-create-invoice.png` - As PR-INV-93 Tester after clicking "Create Invoice": the "Receive parts" window (S2-48443 · ZZAUTOTEST PR-INV-93 Customer): "1 part waiting to receive" and, word for word: Need to "Receive Parts" first in order to complete the work order; buttons Cancel, Receive Parts and a pale "Create Invoice" (not clicked). Closed with Cancel; nothing received
- `PR-INV-093/16-tester-after-reload.png` - S2-48443 reloaded as PR-INV-93 Tester after Cancel: still "Review", not completed, no invoice; PR-INV-93 Pump still Awaiting with a Receive button
