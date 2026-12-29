# PO and Receiving - staging records made 29 Dec 2026 (before the feature)

PO and Receiving (SV-13714): staging 'before' records, pictures and export made 29 Dec 2026, before the feature reached staging. Do not edit, order, receive or invoice these records before the tests are run.

- App version: v26.52.4-487fd3d
- Location: Staging Heavy Duty - 9919
- Time zones: app America/Edmonton, browser America/Edmonton. The app and browser show America/Edmonton as UTC-6 in December 2026 (current time-zone data keeps Alberta on UTC-6 all year; the work order logs show 04:09 AM for 10:09 UTC). Mountain Standard Time (America/Denver) is UTC-7. Both are given where a time matters.
- Feature on staging: No: no "Tasks" under Supply Chain in the Parts left navigation, /parts/tasks answers 404, same app version as given. The "Supply Chain" group itself (Returns, Purchase Orders, Vendor Invoices, Vendors) is NOT a sign of the feature: it was already there on 21 and 28 Dec. The tick boxes on Purchase Orders were already there on 28 Dec (not on 21 Dec).
- Settings: None changed. 'Require Ordering Parts' was on (read before and after).
- QuickBooks: Nothing sent.
- Pictures: 1440 x 900 window, scale 2 (full page height); e-mail addresses are masked by the picture tool

## PR-S1-53 (TMS 10006621) - made

- user: Admin Shopview (Admin)
- early: workOrder: S2-48296; po: S2-48296; part: PR-S1-53 Early Part; vendor: PR-S1-53 Vendor; orderedAtUtc: 2026-12-29T10:01:25Z; location: 04:01:25 AM (UTC-6); mountainStandard: 03:01:25 AM (UTC-7)
- late: workOrder: S2-48297; po: S2-48297; part: PR-S1-53 Late Part; vendor: PR-S1-53 Vendor; orderedAtUtc: 2026-12-29T10:06:59Z; location: 04:06:59 AM (UTC-6); mountainStandard: 03:06:59 AM (UTC-7)
- note: Ordered 5 minutes 34 seconds apart. Both parts show "Awaiting"; nothing received; nothing else changed. Ordered with the same action as the Order button, sent directly to the app.

| Picture | What it shows | Taken (UTC) | User |
|---|---|---|---|
| PR-S1-53/01-S2-48296-early-ordered.png | Work order S2-48296, Parts tab: PR-S1-53 Early Part ordered (Awaiting) | 2026-12-29T10:11:13 | Admin Shopview |
| PR-S1-53/02-S2-48297-late-ordered.png | Work order S2-48297, Parts tab: PR-S1-53 Late Part ordered (Awaiting) | 2026-12-29T10:11:22 | Admin Shopview |
| PR-S1-53/03-purchase-orders.png | Purchase Orders searched for PR-S1-53: the two POs with their vendor, status and Created On | 2026-12-29T10:11:28 | Admin Shopview |
| PR-S1-53/04-S2-48296-audit-log.png | Work order S2-48296, Audit Log: PR-S1-53 Early Part ordered, with the time | 2026-12-29T10:13:23 | Admin Shopview |
| PR-S1-53/05-S2-48297-audit-log.png | Work order S2-48297, Audit Log: PR-S1-53 Late Part ordered, with the time | 2026-12-29T10:13:34 | Admin Shopview |

## PR-S1-133 (TMS 10006701) - made

- records: workOrder: S2-76998; workOrderId: 0c505f47-6c5c-4124-b904-e4c0b40cb125; customer: PR-S1-133 Quoted; part: PR-S1-133-BELT (description and part number), quantity 1, cost $20.00, sell price $30.00; vendor: PR-S1-133 Vendor; status: line Approved, part "Auth To Order", not ordered; quotedBy: PR-S1-133 Quoter (role PR-S1-133 Orderer Role); quotedAtUtc: 2026-12-29T10:09:43Z; quotedLocation: 04:09:43 AM (UTC-6); quotedMountainStandard: 03:09:43 AM (UTC-7); approvedBy: Admin Shopview, 2026-12-29T10:10:05Z (after the quote)
- howQuoted: Admin requested the part with no price. The Quoter gave it its part number, vendor and cost; on saving the cost the app turned it from Requested to Quoted. The Audit Log records "Part quoted" with the user PR-S1-133 Quoter. The Quoter then set the sell price to $30.00 (10:09:45 UTC).
- note: The vendor column is cut off on the Parts tab picture; the vendor was read back from the app as PR-S1-133 Vendor.

| Picture | What it shows | Taken (UTC) | User |
|---|---|---|---|
| PR-S1-133/01-S2-76998-quoted-not-ordered.png | Work order S2-76998, Parts tab: PR-S1-133-BELT, $20.00, line approved, not ordered | 2026-12-29T10:12:00 | Admin Shopview |
| PR-S1-133/02-S2-76998-audit-log.png | Work order S2-76998, Audit Log: PR-S1-133-BELT quoted by PR-S1-133 Quoter, with the time | 2026-12-29T10:12:49 | Admin Shopview |

## PR-INV-049-3 (TMS 10007601) - made

- alsoFor: PR-INV-063 (TMS 10007618), Vendor Bill Export part
- user: PR-INV-49c Tester (role PR-INV-49c Role)
- file: PR-INV-049-3/vendor_bill-12-21-2026-to-12-21-2026.csv
- originalFileName: vendor_bill.csv
- exportedAtUtc: 2026-12-29T10:15:33Z
- columns: *BillNo, *Supplier, *BillDate, *DueDate, Terms, Location, Memo, *LineAmount, LineTaxAmount, *Account, LineDescription, *LineTaxCode
- rows: 43
- ourRows: (invoice: PR-INV-49c-88412-1; po: I2-1699 (Memo column); amount: 10; tax: 0), (invoice: PR-INV-49c-88412-2; po: I2-1700 (Memo column); amount: 10; tax: 0)
- content: Unchanged copy, nothing removed. All 43 rows read: no e-mail address or phone number. Mostly test vendors; "4Refuel" and "123 Cannabis Forestlawn" are company-like vendor names of the staging account.
- note: The file has rows of four locations (Staging Heavy Duty - 9919, QB Location, Las Goku, Staging Lethbridge - 4310), not only the signed-in one. The picture is cut to the dialog, because the page behind it lists staff names.

| Picture | What it shows | Taken (UTC) | User |
|---|---|---|---|
| PR-INV-049-3/01-vendor-bill-export-dialog.png | Export dialog: Vendor Bill, Custom, 12/21/2026 to 12/21/2026 | 2026-12-29T10:15:32 | PR-INV-49c Tester |

## PR-INV-036 (TMS 10007583) - RECEIVED 29 Dec 2026, 18:12 UTC (12:12 PM at the location), picture on the test

- user: PR-INV-36 Tester
- records: po: I2-1731; poId: 279d0683-74cc-4eba-b46a-4fdeb01bb6c1; vendor: PR-INV-36 Vendor (Net 7); part: PR-INV-36 Filter (PRINV36-FLT), quantity 1, $8.00; createdAtUtc: 2026-12-29T10:10:22Z; vendorInvoiceToMake: PR-INV-36-C
- command: `cd /home/user/Manual-test-Cases && bash build/testing-tools/ensure_bridge.sh && node /home/user/Manual-test-Cases/build/po-receiving/staging-seed-2026-12-29/tools/receive-36c.mjs`
- when: 12:00 to 14:00 at the location = 18:00 to 20:00 UTC (UTC-6); the command refuses outside it. 19:05 UTC is 1:05 PM at the location. Between 18:05 and 18:55 UTC the calendar date is also the same in Asia/Karachi (29 Dec); from 19:00 UTC it is already 30 Dec there, so a control received after that is not independent of the computer time zone.
- expectedRow: Date Received and Invoice Date 29 Dec 2026, Due Date Jan 5, 2027 (Net 7)
- notes: Tried with --dry (nothing saved): the receive screen opens as PR-INV-36 Tester with 1 filter ticked and Invoice Date 12/29/2026. After the real run the picture goes to PR-INV-036/.
