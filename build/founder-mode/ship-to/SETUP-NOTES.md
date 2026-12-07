# Ship To — setup notes: how to create each kind of record the cases need (worker A, 7 Dec 2026)

For the coordinator and Claude sessions; a manual tester never needs this file (each case's preconditions say what must exist). No secrets
here. Routes come from `build/APP-ACTIONS-PLAYBOOK.md` and the Bill To suite; every route is to be checked on the build before the first run
(Rule 57: the build confirms how to get there, never what should happen). No Ship To build is named yet, so every runnable case carries
`AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026`.

## Accounts, roles and places

- **Sign-in.** Most cases name the exact permissions. Make a custom role per permission set from the Admin template with the other named
  permissions switched off ('Customers → View', 'Customers → Create & Edit', 'Customers → Delete', 'Work orders → View', 'Work orders →
  Create & Edit', 'Work orders → Delete', 'Part sales → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing &
  payments → Create & Edit', 'See Financial Data', 'View and Manage AP/AR Data', 'View History Logs', 'App Settings', Reports page access).
  Editing a staff record logs that user out (playbook §G): finish role changes before signing in as the user.
- **Location with a 5% tax.** Many tax cases say "Work at a location whose own tax rate is 5%". If the test location's own tax differs, use its
  rate in the arithmetic (5% of $100.00 = $5.00) or pick a location that has 5%. ST-S9-08 needs a location with no tax of its own.
- **Modern / legacy document design.** Per location (Bill To precedent: "Use a location whose invoices use the modern document design").
- **Second location the user cannot reach** (ST-S10-10): give the role access to the test location only.
- **Counter Sale customer:** the organization's system walk-in customer; find its name before running ST-S1-24, ST-S1-25, ST-S2-12, ST-S5-22,
  ST-S8-16.
- **Integrations:** a QuickBooks Online sandbox company connected to the test organization (ST-S13-01 to ST-S13-06, ST-S13-10); a QuickBooks
  test company with Automated Sales Tax on (ST-S13-07, ST-S13-08); an AccountingHub company the organization sends to (ST-S14); the customer
  portal with a contact login (ST-S15-01, ST-S15-02); a Public API key, its documentation and a REST client (ST-API-01 to ST-API-05).
- **Production-day cases** (ST-REL-03 to ST-REL-06, ST-S13-12, ST-S14-04, and the comparison cases ST-REL-01, ST-REL-02, ST-REL-13): the
  production test account; before-release screenshots and PDFs are taken on production shortly before the release, with the same user,
  location, app time-zone setting and computer time zone as after (Rule 141).

## Records

- **Customer created for this test.** Customers → New Customer → name (the case's per-case name, e.g. "ST-S5-7 Shop") → address and Country as
  the case says → leave "Bill Invoices To" and "Ship To" on "This customer" → Save. "With Taxes on ..." is the customer's Taxes field in Edit
  Customer (needs 'View and Manage AP/AR Data'); "Exempt" is the organization's exempt tax in that field.
- **Saved Ship To address.** Edit Customer → Ship To → Add Address → Name, Address 1 (+ for Address 2), City, ZIP/Postal Code, State/Province,
  Country, Contact Phone, Taxes → Save in Add Address → Save in Edit Customer. Setting Taxes needs 'Work orders → Create & Edit'. Use the case's
  exact street and postal code: two cases never share an address, because a Ship To used before at the same street, city and postal code
  pre-selects its tax (S4-R2) and the same postal code shows a "Used before" hint (S4-R3).
- **Default Ship To.** Pick the saved address in Edit Customer's Ship To field → Save (or the customer page's "Change" window). Set it BEFORE
  creating the work orders or part sales that must start on it (S8-R2).
- **Asset with a Ship To.** Customer page → the asset → Edit Asset → Ship To → pick a saved address of that customer → Save. Set it BEFORE
  creating the work orders that must start on it (S8-R1).
- **Work order with a Ship To.** Work Orders → New Work Order (customer + asset) → open it → expand the Customer card → Ship To → pick (saves at
  once). For a one-off: Add Address → untick "Save to this customer's Ship To addresses" → fill in → Save.
- **Work order for tax arithmetic.** One line carrying one part sold at $100.00, no labor, no fees, no shop supplies (customer with no default
  shop supplies). Expected tax: 12% → $12.00, total $112.00; 7% → $7.00; 5% → $5.00; exempt → $0.00. Rounding case: one part at $33.33, 12% →
  $4.00 (3.9996), total $37.33.
- **Tax created for this test.** Settings → Taxes → new tax with the case's name and rate (e.g. "ST-S9-1 HST" at 12%). ST-S4-01 needs one tax
  made of two rates (5% + 7% = 12%). A tax used by an Open document's Ship To cannot be deleted (S9-E1); a tax held only by a saved address can.
- **Tax changed by hand on a work order.** The work order's tax control on the Finance tab (route to be confirmed on the build); needs
  'Work orders → Create & Edit'.
- **Work order statuses.** Estimate on create; Approved by approving a line; In Progress by starting work; Complete after the Review step
  (playbook "Complete the Review step"); Invoiced via Finance → Create Invoice (every part received with a real part number, playbook);
  Paid by taking a payment; Declined by declining the estimate.
- **Deposit.** Finance → Add Deposit → Create Deposit → Submit Deposit (ST-S9-09: $50.00).
- **Reverse, Issue Credit, refund.** Invoice three-dot → Reverse (needs 'Work orders → Delete'); invoice three-dot → Issue Credit; refund the
  credit to the customer for the refund-receipt case (ST-S13-05).
- **Split, reopen.** Work order lines → select → Split work order; part sale → Split Part Sale; a paid work order → its reopen action.
- **History mode.** Make a later change to the work order (add a line) so it has an earlier version; open that version from its history.
- **Two browser tabs** (ST-S1-13, ST-S4-08, ST-S5-23): open the same record twice; act in tab 2; go back to tab 1 without reloading.
- **Other customers for the "From other customers" suggestions.** Each case uses made-up words ("Zorvane", "Plovric", "Trelvigo" ...) so no
  other customer in the account matches; if one does, rename the case's customers with another made-up word and keep the counts.
- **Asset moved to another customer** (ST-S7-11): Change Customer on a work order moves its asset to the new customer (playbook).
- **Asset merge** (ST-S7-14, ST-S7-15): the app's asset merge; route to be confirmed on the build.
- **Appointment, Maintenance, Inspection** (ST-S8-10 to ST-S8-12): an appointment on the Schedule with no work order yet; an asset with a due
  maintenance service; a completed inspection that offers to create a work order.
- **Statement / purchase order** (ST-S11-21, ST-S11-22): customer statement with today as its end date; a part ordered on a purchase order.

## Naming

Every record a case creates carries the case's prefix ("ST-S<story>-<n> ...", "ST-API-<n> ...", "ST-REL-<n> ..."), so no two cases share a
record (Rule 117, seventeenth amendment) and a run can be cleaned up by searching "ST-S". The library's builder fails if two cases share a name.
