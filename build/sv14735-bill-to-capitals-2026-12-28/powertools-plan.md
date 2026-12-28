# QA Handoff — Auto Generated (from diff)

**Branch:** SV-14735-preserve-bill-to-case
**Base:** develop
**Scope:** FE
**Files changed:** 6 (BE: 0, FE: 6)
**Generated:** 2026-12-28
**QA env:** https://sv14735.qa.shopview.com

---

## What Changed (plain English)
- Bill To names now show exactly as saved. "a1 towing" no longer shows as "A1 Towing".
- "This customer" no longer shows as "This Customer".
- Styling only. No saved data, saving rules or permissions changed.

## Where This Applies

### Frontend
- **Screens:** Work Order customer card, Part Sale customer card, Customer page
- **Components:** Bill To field (editable, view-only and locked), "Bill Invoices To" line on the Customer page
- **Dialogs:** New Customer, Edit Customer, "Bill Invoices To"
- **Store / API:** none
- **Permissions / feature flags:** unchanged

## Setup
1. **Customers → New Customer:** create `a1 towing sv14735` (all lowercase). This is the payer.
2. Create a second payer, `eParts supply sv14735`.
3. Create a customer to be billed, `Test Fleet sv14735`.
4. Open `Test Fleet sv14735`, click the edit icon, set **Bill Invoices To** to `a1 towing sv14735` and save. This applies to **new** work orders and part sales only.
5. Then create a work order and a part sale for `Test Fleet sv14735`.

## QA Checklist (do these)

### New and Edit Customer
- [ ] **Customers → New Customer:** before picking anything, **Bill Invoices To** reads "This customer".
- [ ] In the same dialog, pick `a1 towing sv14735`. The field shows it all lowercase, the same as in the list.
- [ ] Edit `Test Fleet sv14735`. The filled-in **Bill Invoices To** reads `a1 towing sv14735`.

### Customer page
- [ ] Open `Test Fleet sv14735`. The **Bill Invoices To** line reads `a1 towing sv14735`.
- [ ] Click **Change**. The dialog's field shows the same lowercase name.
- [ ] In that dialog pick "Test Fleet sv14735 (this customer)". It reads "This customer". Click Cancel.

### Work order
- [ ] Open the new work order. The **Bill To** field on the customer card reads `a1 towing sv14735`, matching the list.
- [ ] Pick `eParts supply sv14735`. It keeps the lowercase "e".
- [ ] Pick the "(this customer)" option. The field reads "This customer". Switch back to `a1 towing sv14735`, reload, and check the case is unchanged.
- [ ] Finish the lines and click **Create Invoice**. The locked Bill To field reads `a1 towing sv14735`, and hovering shows "Invoiced. Reverse the invoice to change who's billed."
- [ ] Invoice a work order billed to the customer itself. The locked field reads "This customer".
- [ ] On another open work order, add a deposit (**Finance → Add Deposit**). The locked Bill To name is still shown as saved.

### Part sale (Parts → Part Sales)
- [ ] Open the new part sale. **Bill To** reads `a1 towing sv14735`.
- [ ] Invoice it. The locked field still reads `a1 towing sv14735`.

### View-only and long names
- [ ] Sign in as a user who can view but not edit work orders, and open a work order billed to `a1 towing sv14735`. The name shows as saved. (A permission change signs the user out, so sign in again.)
- [ ] Create a payer with a very long lowercase name and bill to it. The field and the Customer page line cut it with "..." and hovering (tap on touch) shows the full name as saved.

## What is NOT Impacted (safe to skip)
- [ ] The Bill To dropdown list (it already showed names as saved)
- [ ] Ship To
- [ ] Saved data, search, invoices and printed documents
- [ ] **Contact** and **Authorizer** fields, and the **Customer** field in the New Work Order and New Part Sale dialogs. These still capitalize names. They aren't Bill To fields and aren't part of this ticket, so don't report them as a regression from it.

## Risk Level: Low

**Justification:**
- Three styling rules (`text-transform: none`) on Bill To elements only.
- No logic, API, database or permission change.

## Dev Verification
- [x] Self-review approved (Claude + Codex), round 1
- [x] Frontend CI passed
- [x] Deployed to https://sv14735.qa.shopview.com
- [ ] Bill To screens checked in a real browser (the tests run in a simulated one, and no Playwright test was added)

## Regression Hotspots (top 5)
1. Locked Bill To field: name case and "..." cut-off
2. Part sale customer card: shares the same card
3. "This customer" wording in pickers and locked fields
4. Customer page "Bill Invoices To" line and its Change dialog
5. Long names in the closed picker

## Coverage Proof

**Files covered:** 6/6 (all under `app/src/components/ts/`)

| File | Domain | Covered |
|------|--------|---------|
| shared/customer-info/CustomerCard.vue | UI | Yes |
| shared/customer-info/BillToSelect.vue | UI | Yes |
| customers/CustomerLeftSection.vue | UI | Yes |
| shared/customer-info/tests/CustomerCard.spec.ts | TEST | Yes |
| customers/tests/CustomerDialog.spec.ts | TEST | Yes |
| customers/tests/CustomerLeftSection.spec.ts | TEST | Yes |