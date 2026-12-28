# PO and Receiving: two staging tests that need the QA lead's yes (28 Dec 2026)

## 1. "A pre-release PO still missing a vendor is not exported" (https://tms.shopview.com/cases/10007646)
Why: the test asks for an inventory PO with no vendor. The app refuses to save one. A work order's PO can have no vendor, and one is ready: S2-62724.
Source: the "must not change" list (INV-83); the disabled Receive on an inventory PO (S6-R15) stays covered by cases 10006967 and 10007413.

Preconditions: sign-in, same-conditions and picture bullets stay. The QuickBooks bullet goes (nothing in the steps opens QuickBooks). The record bullet becomes:
- Have work order S2-62724 for "PR-INV-83 Customer" on staging, made on 12/28/2026, before the deployment. Its PO holds "PR-INV-83 Filter" (part number PRINV83-FLT, quantity 1, cost $8.00), has no vendor and has not been received.

Steps and results:
1. Click "Parts" in the top menu. -> The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation. -> The Purchase Orders list opens.
3. Type "S2-62724" in the list's search. -> The PO is listed with no vendor, as in the "before" picture.
4. Click "Reports" in the top menu. -> The Reports page opens.
5. Click "Export Reports" in the left menu. -> "Export Report" opens.
6. Choose "Vendor Bill" in "Report Name". -> "Vendor Bill" shows.
7. Choose "Custom" in "Date Range" and set 12/28/2026 to today (two steps in the final text). -> The dates show.
8. Click "Export". -> A file downloads.
9. Open the file. -> It has no row for S2-62724. It does have a row for vendor invoice PR-F5-3-31-INV.

## 2. "Received By shows N/A when no receiver is recorded" (https://tms.shopview.com/cases/10007617)
Why: no vendor invoice without a receiver exists on staging and none can be made in the app.
Proposal: keep the test, move it to "Developer or automated checks" with "AUTOMATION: HOLD - a vendor invoice with no receiver cannot be made in the app", and take it out of run 99. The named-receiver half is already covered by case 10007238.
