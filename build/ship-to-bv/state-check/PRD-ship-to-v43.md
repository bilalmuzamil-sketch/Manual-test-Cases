|  |  |
| --- | --- |
| **Epic** | [SV-13430](https://shopview.atlassian.net/browse/SV-13430) |
| **Owner** | @Chris Ward |
| **Status** | In development - 2026-12-11 |
| **Design** | [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL) (Nenad Vasic) |
| **Design authority** | Nenad Vasic |

## 1. Business Case

Today a work order, estimate, part sale and its invoice carry one address: the customer's own. When the work happens at a yard or job site, or parts go to a delivery address, the document cannot say where, and the tax cannot follow that place. Customers have asked for this in SV-2353 (shipping address on the customer), SV-5196 and SV-5610 (separate Bill To and Ship To), SV-5402 (tax by customer or asset address) and SV-7825 (where parts on a part sale are delivered); in a customer review on 2026-11-25, a parts customer said they build the parts invoice in ShopView but redo the shipping and tax in QuickBooks and send the QuickBooks invoice instead. This PRD adds a Ship To to every work order, estimate, part sale and invoice: a saved or one-off address, printed on the document and sent to QuickBooks, which can carry its own tax. It builds on Bill To (SV-12289), which ships first. A shop that never sets a Ship To sees every document, total and tax exactly as before.

### Workarounds

- **Rebuilding the invoice in QuickBooks.** A parts customer's bookkeeper makes the parts invoice in ShopView, then re-keys the shipping address and the tax in QuickBooks and sends the customer the QuickBooks invoice (customer review, 2026-11-25). Every shipped order is entered twice, and the two systems disagree on the invoice the customer received.
- **Looking up and setting the tax by hand.** The same customer's parts staff look up the destination's tax on the web or in QuickBooks and change the work order's tax by hand (customer call, 2026-11-25). It is repeated on every order to that place, with nothing on the document saying why the tax differs.

## 2. Feature Overview

### Core Ship To

- Every work order, estimate, part sale and invoice has a Ship To: where the work is done or the parts go. It starts as "This customer", which means the customer's own address and nothing new prints.
- A customer keeps an address book of saved Ship To addresses (yards, job sites, delivery addresses), one of which can be its default.
- Staff pick a saved address, add a new one, or copy another customer's address, on the work order or part sale Customer card, until it is invoiced or closed.
- An asset can point at one of its customer's saved addresses. A new work order, estimate or part sale starts on the asset's Ship To, else the customer's default, else "This customer".
- The document keeps its own copy of the address. Editing or deleting a saved address never changes a document unless the user asks it to (Story 10). An invoice keeps the Ship To it was created with.
- A Ship To can carry a tax picked from the shop's own taxes. A Ship To applies its tax whether it is picked by hand or filled in as a default.
- When a Ship To differs from the customer's and the Bill To's address, printed documents show a "Ship To" block in the address row.
- Ship To accepts any country. Canada and the United States keep strict State/Province and ZIP/Postal checks.

### Integrations

- **QuickBooks Online:** the invoice and its credits are sent with the Ship To as the QuickBooks shipping address. ShopView's tax is never changed by it (Story 13).
- **AccountingHub:** nothing it receives changes. No Ship To address is sent. When a Ship To sets the invoice's tax, the invoice arrives with that tax, as it does today after a manual tax change (Story 14).
- **Customer portal:** no display change in this release. The printed invoice and its PDF show the Ship To, and so does the portal's invoice page, which shows the printed invoice; a Ship To field of its own in the portal is a follow-up (Story 15).
- **Public API:** unchanged. It neither reads nor sets a Ship To (Story 15).

### Release day

Nothing is migrated. No customer has a saved Ship To address and every existing document is "This customer", so every document, total, tax, report and QuickBooks invoice matches the day before. Ship To has no feature flag. These are the only changes a shop can see on release day:

- Users who can change a work order's or part sale's customer see a "Ship To" field reading "This customer" on every work order and part sale Customer card, under Bill To (Story 5).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Customer and Edit Customer, after "Bill Invoices To" (Story 1).
- Users with 'Customers → Create & Edit' see a "Ship To" field in New Asset and Edit Asset (Story 7).
- The Sales Tax report's invoice list and its export gain a "Ship To" column after Customer, blank on every invoice. In the export, every column from Labor Total on moves one place right (Story 12).
- The Print Work Order header keeps each label on one line and wraps long values beside it, on every work order, with or without a Ship To (S11-R9).
- In every window that uses the shared country picker (Customer, Vendor, Location, Remit To address, Organization, IBS Remit To), typing after a country is picked starts a new search instead of adding to the picked name (S3-R12).
- New Customer, Edit Customer and New Work Order no longer ask "Are you sure you want to close this dialog?" when nothing changed; the close X or Escape closes them at once. With a change they still ask (S1-R11).

### State by action

| **Action** | **Open** | **Invoiced or Closed** | **History mode** |
| --- | --- | --- | --- |
| Pick, add, copy or clear the Ship To | Allowed (Story 5) | Read-only, M1 tooltip | Read-only, shown only when it differs from the customer |
| Edit a saved address the document uses | The document changes only with "Update All" (Story 10) | Never changes | Never changes |
| Delete a saved address the document uses | The document keeps its copy | Keeps its copy | Keeps its copy |
| Change Customer | Ship To resets to the new customer's default, else "This customer" (S8-R4) | Not available; reverse the invoice or reopen the Closed work order first (S8-N2) | n/a |
| Create the invoice | The invoice keeps a copy of the Ship To | n/a | n/a |
| Reverse the invoice, or reopen a Closed work order | n/a | The work order is Open again; the Ship To is changeable again | n/a |
| Split, or reopen a paid work order onto a new one | The new document copies the Ship To and its tax | Reopen copies the Ship To and its tax | n/a |

### Out of Scope

- **Purchase orders shipped to the customer's site (drop ship).** Parked: few requests, and it only helps shops that send POs from ShopView. A follow-up if demand grows.
- **Tax lookups, rate data or a tax service (for example Avalara).** No subscription and no outside data in this release; the shop picks from its own taxes. Suggested taxes from an outside source are a follow-up.
- **A per-location switch for origin and destination tax states.** Tax follows the rules in Story 9 everywhere; the shop decides per address with its Taxes field.
- **Shipping charges, carriers, tracking or a "Shipped" status.** SV-7825 is covered for the delivery address only.
- **Ship To on the Work Orders list, Board View and Tech View.** No Ship To on these screens. Showing a job site to technicians on a phone (SV-4956) is a follow-up.
- **Ship To on statements, purchase orders and AccountingHub manual invoices.** Unchanged.
- **Showing the Ship To in the customer portal.** Portal follow-up. The printed invoice and its PDF already show it, and Ship To does not wait on the portal.
- **Customers or portal users setting a Ship To.** The shop sets it, because it drives the tax.
- **A Ship To filter on reports.** The Sales Tax report gets a column only.
- **Creating a customer from a Ship To.** A Ship To is an address, never a second customer (Key Decisions).
- **Asking before closing only when something changed, in other windows.** This PRD covers Add Address and Edit Address, the customer page's "Ship To" window, New and Edit Customer, and New Work Order. Every other window keeps today's behavior; the rest of the app is a separate ticket.

## 3. Jobs to be Done / Goals

> **When** I service a customer's units at their yard or job site, **I want to** record that address on the work order, **so I can** print it on the invoice and charge the tax that applies there.

> **When** I sell parts that ship to a customer's location, **I want to** put the delivery address on the part sale, **so I can** send one ShopView invoice instead of rebuilding it in QuickBooks.

> **When** a customer's units are always serviced at the same site, **I want to** set that once on the customer or the asset, **so I can** stop picking it on every new job.

> **When** a job's tax depends on where it is done, **I want** the address's tax to come with it when I pick it, **so I can** stop looking up and typing the tax by hand.

### Goals

- A shop can print a Ship To on a work order, estimate, part sale and invoice without changing the customer or the Bill To.
- Picking a saved Ship To sets the right tax in one step, with no manual tax change.
- A saved default (customer or asset) fills the Ship To on every new document for that customer or asset, with no step per job.
- A shop that never sets a Ship To sees every document, total, tax and QuickBooks invoice unchanged.

## 4. Key Decisions

- **A Ship To is an address, not a second customer.** One address book per customer; a document keeps a copy. **Rationale:** most Ship Tos are a yard or job site of the same customer, and an address carries no receivable, so nothing new reaches QuickBooks or AccountingHub as a customer. **Rejected:** creating a customer for every new Ship To (customer review, 2026-11-25), which floods the customer list and QuickBooks. Basis: owning PM, 2026-11-25.
- **"This customer" by default; Ship To shows only where it differs.** **Rationale:** about 90% of documents ship to the customer's own address (customer review, 2026-11-25), so an always-printed Ship To is noise. **Rejected:** always printing a Ship To block. Basis: d-optimize-common-case; Bill To's same rule (Bill To PRD, Key Decisions).
- **Documents keep a copy; an invoice keeps its Ship To for good.** Editing a saved address reaches open documents only when the user picks "Update All"; deleting one never changes a document. **Rationale:** a printed or sent document must not change under the reader. **Rejected:** saved-address edits flowing silently into open documents. Basis: d-credit-separate-document (decided 2026-01-15), invoices are never edited; owning PM, 2026-11-17.
- **No tax lookups in this release; the shop picks from its own taxes.** Precedence on a document: a manual tax change, then the customer's own tax when it charges nothing (S9-N2), then the Ship To's tax, then the customer's tax, then the location's tax, then the organization's default tax. **Rationale:** no paid subscription and no outside rate data; a shop knows its own taxes. **Rejected:** a tax service such as Avalara now (a follow-up); free state rate sources (too complex to keep right). Basis: owning PM, 2026-11-17, 2026-11-20 and 2026-12-17.
- **A Ship To always applies its tax, whether it is a default or picked by hand.** **Rationale:** the shop already chooses each address's tax in its Taxes field, so one rule leaves nothing to explain. In-shop repair is taxed where the customer receives the unit, which is the shop, in all ten US states checked (SSUTA section 310.A.1; Texas Rule 3.334; Washington WAC 458-20-145 example 6; research 2026-11-23), so for a yard whose units come into the shop, the shop sets that address's tax to its own. **Rejected:** working out the tax from the address automatically, which needs a tax-lookup integration (a follow-up). Basis: owning PM, 2026-11-30.
- **An asset points at one of its customer's saved addresses; defaults apply at creation only.** A new document takes the asset's Ship To, else the customer's default, else "This customer". **Rationale:** units are usually serviced where they are kept, and one address book avoids two copies of the same yard. **Rejected:** an address stored on the asset itself; re-defaulting existing documents when the asset or customer default changes. Basis: owning PM, 2026-11-23, from customer success review; d-new-default-existing-customers.
- **Form windows never close on a click outside.** **Rationale:** a stray click must not lose a typed address; the close X, "Cancel", where there is one, and Escape close, asking first only when something changed. This is the standard for every form window in ShopView, and the Add Address and Edit Address window follows it. **Rejected:** closing on a click outside, as a light modal does. Basis: d-modal-behaviour-contract, distinguished (form windows, not light modals); owning PM, 2026-12-01.
- **Any country; Canada and the United States keep strict checks.** **Rationale:** ShopView has customers outside Canada and the United States, which stay the primary ones. **Rejected:** Canada and the United States only. Basis: owning PM, 2026-11-20.
- **Other customers' addresses are copied, never linked.** **Rationale:** a delivery address shared by several customers (a common yard, a dealer) is typed once; neither customer changes. Another customer's address is copied by picking it from the suggestions under the Add Address window's Name field, the way a work order line's Title suggests saved lines. **Rejected:** a shared address book across customers. Basis: owning PM, 2026-11-25 and 2026-11-30; design review, 2026-11-27.
- **Ship To is a normal block in the address row; a full-width banner only when a fourth block is needed.** Row order: Customer, Bill To, Ship To, Remit Payment To; Remit Payment To never moves. A Ship To equal to the Customer's or Bill To's address prints nothing. Legacy documents are add-only. **Rationale:** one layout rule for every document. Basis: Bill To S8-R1 and S8-R9; owning PM, 2026-11-20; d-reversal-invoice-header-addresses (decided 2026-08-14), distinguished: the Ship To block renders only when set and different.
- **QuickBooks gets the Ship To as its shipping address and never changes ShopView's tax.** Tested in an Intuit sandbox with manual sales tax on 2026-11-20. Basis: owning PM, 2026-11-17.
- **AccountingHub is unchanged.** **Rationale:** AccountingHub's contract does not carry a Ship To, and a tax set by a Ship To already reaches it the way a manual tax change does. **Rejected:** adding the Ship To address to what AccountingHub receives, which needs an AccountingHub contract change and its owner's approval. No AccountingHub sign-off is needed for Ship To. Basis: owning PM, 2026-11-17 and 2026-11-27.
- **Purchase order drop ship is not in this release.** **Rationale:** few requests, and it helps only shops that send POs from ShopView. Basis: owning PM, 2026-11-23.
- **Permissions.** No new permission. Saved Ship To addresses (add, edit, delete, default, the customer page's Change, and Add Address in the asset window) need 'Customers → Create & Edit'; picking a saved address on an asset needs only what editing the asset needs. Changing a document's Ship To needs what Change Customer needs: 'Work orders → Create & Edit' for a work order or estimate; 'Part sales → Create & Edit' or 'Work orders → Create & Edit' for a part sale. Setting or changing a tax on any Ship To needs 'Work orders → Create & Edit', the permission that changes a work order's tax today. Anyone who can view a document sees its Ship To. Basis: d-inherit-nearest-permission; d-permissions-page-scoped-simplicity; owning PM, 2026-11-20.

## 5. Terminology

- **Ship To** → where the work is done or the parts go, on one document. Never a customer and never a payer.
- **"This customer"** → no Ship To: the customer's own address. Nothing new prints and the tax is worked out as without Ship To.
- **Saved Ship To address** → an address in a customer's address book, with an optional tax.
- **Default Ship To** → the saved address a customer's new work orders and part sales start on. At most one per customer.
- **Asset Ship To** → the saved address of the asset's customer that new documents with this asset start on.
- **One-off address** → an address typed for one document only, not saved to the customer.
- **Open / Invoiced / Closed** → Open means Estimate, Approved, In Progress, Ready for Review, Complete or Declined. Invoiced means Invoiced or Paid. Closed means a No Charge or Internal work order from Close Work Order until Reopen Work Order; it is not Open, and its Ship To follows the same rules as on an Invoiced document, with M1's Closed wording.
- **Vocabulary.** This PRD uses the frontend vocabulary, customer and location, which map to company and workplace in the backend.

## 6. Assumptions

- About 90% of documents ship to the customer's own address and never use a Ship To.
- A customer with job sites or branches may keep 15 or more saved Ship To addresses.
- Staff set a Ship To at a desk, with the work order or part sale open, before invoicing.

## 7. Requirements

### Story 1: Ship To in New Customer and Edit Customer

As an office manager, I want to keep a customer's Ship To addresses and its default where I set every other customer setting, so that new jobs start at the right address.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 2: Customer, default Ship To and saved addresses

**Jira:** [SV-13627](https://shopview.atlassian.net/browse/SV-13627)

**Form factor:** Desktop only by rule: this is a customer settings window.

**Prerequisites:**

- 'Customers → Create & Edit'.

**Requirements:**

- **S1-R1:** New Customer and Edit Customer show a searchable "Ship To" field after "Bill Invoices To" and before Sales Representative, reading "This customer" until a saved address is picked.
- **S1-R2:** Edit Customer shows the help line "New work orders and part sales ship to this address. Existing ones don't change." under the field.
- **S1-R3:** The field's list is the picker in Story 6, ending with "Add Address".
- **S1-R4:** Picking a saved address makes it the customer's default when the window is saved; picking the customer's own row ("This customer") clears the default.
- **S1-R5:** Saving a default applies only to work orders and part sales created afterwards.
- **S1-R6:** Every saved-address change in New Customer and Edit Customer (Add Address, an edit from a row's edit icon, Delete in Edit Address, a copy of another customer's address) is held and saved only with the window's Save.
- **S1-R7:** The close X discards every held change; nothing is saved.
- **S1-R8:** Editing an address that Open documents use still asks M2 (Story 10) in Edit Address; the answer is applied at the window's Save.
- **S1-R9:** If the customer's own save fails, the held addresses it created are removed again; nothing is half saved.
- **S1-R10:** A new saved address is never the default until it is picked.
- **S1-R11:** The close X or Escape closes New Customer, Edit Customer and New Work Order at once when nothing changed, held Ship To changes included; with a change, it asks "Are you sure you want to close this dialog?" first.

**Negative Cases:**

- **S1-N1:** Without 'Customers → Create & Edit', New Customer and Edit Customer do not open from the Customers pages, as today; where New Customer opens from New Work Order or New Part Sale, it opens as today with the Ship To field hidden.
- **S1-N2:** On Counter Sale, Edit Customer shows no Ship To field; Counter Sale keeps no saved addresses.
- **S1-N3:** New Customer shows no help line.

**Error Handling:**

- Saving a Ship To address on Counter Sale is refused with "Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead."
- If a save fails, the app's standard error toast shows and the window stays open.

### Story 2: Default Ship To on the customer page

As an office manager, I want to see and change a customer's default Ship To from its page, so that I don't have to open Edit Customer.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 2: Customer, default Ship To and saved addresses

**Jira:** [SV-13628](https://shopview.atlassian.net/browse/SV-13628)

**Form factor:** Desktop only by rule: this is a customer settings surface.

**Prerequisites:**

- The user can view the customer.
- To change the default: 'Customers → Create & Edit'.

**Requirements:**

- **S2-R1:** When the customer has a default Ship To, the customer page left card shows "Ship To" with the address as one joined line: name · street \[Address 2\] · city, State/Province ZIP/Postal (Address 2 only when filled). A long line wraps inside the card; it is never cut off.
- **S2-R2:** Users who may change it see "Change" on its own line under the address, on a computer and on a phone; it opens a window titled "Ship To".
- **S2-R3:** The window shows the help line "New work orders and part sales for \[customer\] will ship to this address. Existing ones don't change." above the field.
- **S2-R4:** The window has the Ship To field from Story 1 and a "Save" button.
- **S2-R5:** Saving sets the picked default, or clears it for "This customer"; the window closes and the card reloads, with no toast.
- **S2-R6:** Address changes made in this window are held and saved only with its Save, as in Edit Customer (S1-R6 to S1-R8); closing without Save discards them.
- **S2-R7:** The close X, "Cancel" or Escape closes the window at once when nothing changed; with a new pick or a held address change, it asks "Are you sure you want to close this dialog?" first.

**Negative Cases:**

- **S2-N1:** A customer with no default Ship To shows no "Ship To" line on the card; the default is set in Edit Customer (Story 1).
- **S2-N2:** Without 'Customers → Create & Edit', "Change" is hidden; the line still shows.
- **S2-N3:** On Counter Sale, no line and no "Change" show.

**Error Handling:**

- If saving fails, the app's standard error toast shows and the window stays open.

### Story 3: Add Address and Edit Address window

As a service writer, I want to enter a Ship To address in the same window I use for customer addresses, so that I don't have to learn a new form.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 3: Add Address and Edit Address window

**Jira:** [SV-13629](https://shopview.atlassian.net/browse/SV-13629)

**Form factor:** Mobile-optimized: one column on phones; the footer buttons stack full width; no hover-only control.

**Prerequisites:**

- The window is opened from "Add Address" or an address row's edit icon (Stories 1, 5, 6, 7).

**Requirements:**

- **S3-R1:** The window is titled "Add Address" for a new address and "Edit Address" for an existing one, with a close X in its header.
- **S3-R2:** Fields, in order: Name \*, Address 1 \*, City \* beside ZIP/Postal Code \*, State/Province \* beside Country, Contact Phone, Taxes.
- **S3-R3:** An empty Address 2 is hidden behind a + beside Address 1 (tooltip "Add Address 2"); an x beside a shown Address 2 (tooltip "Remove Address 2") clears and hides it.
- **S3-R4:** An address with Address 2 filled opens with Address 2 showing.
- **S3-R5:** Country lists every country of the app's list, with Canada, then United States, then a divider, then the rest A to Z; typing searches all of them.
- **S3-R6:** An existing address keeps its own country; a new address starts as S3-R19 says.
- **S3-R7:** For a country with a State/Province list, State/Province is a searchable pick from that list and required.
- **S3-R8:** For a country without a list, State/Province is free text and optional.
- **S3-R9:** ZIP/Postal Code is always required. Canada must read A1A 1A1 and the United States 12345 or 12345-6789; other countries have no format check.
- **S3-R10:** On leaving the field, a Canadian code is shown in capitals with one space (t2c4m5 reads T2C 4M5) and a nine-digit US code with a hyphen.
- **S3-R11:** Contact Phone is optional and uses the app's phone format for Canada, the United States, New Zealand and Australia; any other country keeps the digits as typed.
- **S3-R12:** Typing in Country after a country is picked starts a new search. This applies to every window that uses the shared country picker.
- **S3-R13:** Address 1 offers address suggestions near the shop's location; picking one fills Address 1, City, State/Province, ZIP/Postal Code and Country, and Name when empty. In Edit Address, Name offers the same suggestions; in Add Address, Name suggests other customers' addresses instead (Story 6).
- **S3-R14:** The footer shows "Cancel" and "Save". Editing a saved address the user may delete, or an address held in the asset window, adds a red "Delete" at the bottom left.
- **S3-R15:** "Delete" asks "Are you sure you want to delete the Ship To address "\[name\]"? Documents that already use it keep it." before deleting. The window's title is "Delete Address".
- **S3-R16:** The close X, "Cancel" or Escape closes at once when nothing changed; with a change, it asks "Are you sure you want to close this dialog?" first. Clicking outside the window never closes it.
- **S3-R17:** When a user adds an address on a work order, estimate or part sale, or edits its one-off address, saving an address whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own address (the S5-N6 rule) shows "This is the customer's own address. Use This customer instead?" with "Keep This Address" and "Use This Customer". Everywhere else (New Customer, Edit Customer, the customer page's "Ship To" window, New Asset, Edit Asset, and editing a saved address from a document) this question is skipped and the address is kept as typed; the window's other checks, M2 included, still apply.
- **S3-R18:** "Use This Customer" sets the document's Ship To to "This customer" and closes; "Keep This Address" saves the address as typed.
- **S3-R19:** A new address's Country starts as the customer's country, else the location's country. In New Customer, the customer's country is the Country chosen in that window so far. Picking a suggestion (Story 6) fills the suggestion's country instead.

**Negative Cases:**

- **S3-N1:** A missing required field shows "Required" under it and nothing is saved.
- **S3-N2:** A ZIP/Postal Code of the wrong shape shows "Enter a valid ZIP code" (United States) or "Enter a valid postal code" (Canada) under it.
- **S3-N3:** An address whose street (Address 1), Address 2, city and ZIP/Postal all match another saved address of this customer shows "Already saved as \[name\]" under Address 1 and is not saved. Two suites in one building (different Address 2) can both be saved. If another user saves the same address first, the later save is refused with the app's standard error toast "Already saved as \[name\]" and the window stays open (on a work order, estimate or part sale the same words also show in red in the address window); correcting the address and saving again works.
- **S3-N4:** Matching ignores capitals and extra spaces, and every space in ZIP/Postal.
- **S3-N5:** Editing a document's one-off address (from its row's edit icon) shows no "Delete".
- **S3-N6:** A Name that another saved address of this customer already has shows "Name already used" under Name and is not saved. Matching ignores capitals and extra spaces (S3-N4). An address added but held until the window's Save (S1-R6, S7-R5) counts as one of the customer's addresses and is checked when it is added; a one-off address (S5-R5) may use any Name. The window's list as it stands is what counts: a held delete or rename frees the old Name at once, and Save applies it before the new address. If another user saves the same Name first, the later save is refused at the window's Save with the app's standard error toast "Name already used" and the window stays open; renaming the address and saving again works.

**Edge Cases:**

- **S3-E1:** An address saved before these checks with a State/Province outside its country's list opens with State/Province empty and must be picked again before saving.
- **S3-E2:** An address saved without a country opens in Canada or the United States when its State/Province or ZIP/Postal shape says so.

**Error Handling:**

- The server refuses the same rules with "Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal.", "Choose a country.", "Choose a State/Province in the chosen country.", "Enter a valid ZIP code", "Enter a valid postal code", "Already saved as \[name\]" and "Name already used"; the message shows in the window in red and the window stays open. If another user saves the same Name first, only the app's standard error toast shows (S3-N6); if another user saves the same address first, S3-N3 applies.

### Story 4: Tax on a Ship To address

As an owner, I want each Ship To address to carry the tax that applies there, so that the right tax comes with the address.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 5: Tax follows the Ship To

**Jira:** [SV-13630](https://shopview.atlassian.net/browse/SV-13630)

**Form factor:** Mobile-optimized: the same window as Story 3.

**Prerequisites:**

- The Add Address or Edit Address window is open (Story 3).
- To set or change the tax: 'Work orders → Create & Edit'.

**Requirements:**

- **S4-R1:** "Taxes" lists "Default Tax Settings" first, then the organization's taxes as "\[tax name\] (\[total rate\]%)". "Default Tax Settings" means no Ship To tax.
- **S4-R2:** When the same street, city and ZIP/Postal (ignoring capitals and extra spaces, and every space in ZIP/Postal) is the Ship To of a work order, estimate or part sale in the organization with a Ship To tax that still exists, the most recently updated one's tax is pre-selected in Add Address, only if no tax is picked yet. Until the user picks a tax, this is worked out again each time the street, city or ZIP/Postal changes: the pre-selected tax changes to the new match, or is cleared when nothing matches. In Edit Address a saved "Default Tax Settings" counts as a choice: it is kept, and only the hint shows.
- **S4-R3:** When the same ZIP/Postal was the Ship To ZIP/Postal of a document with a Ship To tax, at the same street or another, a gray hint "Used before in \[ZIP/Postal\]: \[tax\]" shows under Taxes; the hint itself selects nothing. It names the tax of the most recently updated of those documents whose tax still exists. In Add Address and Edit Address, the hint is hidden only while it names the tax that is selected now.

**Negative Cases:**

- **S4-N1:** Without 'Work orders → Create & Edit', Taxes is disabled: no tax is pre-selected (S4-R2), the S4-R3 hint does not show, and the user cannot set or change a tax; saving other changes to an address that already has a tax keeps that tax.
- **S4-N2:** A tax deleted in Settings is never listed; an address that held it shows "Default Tax Settings".

**Error Handling:**

- Setting a tax without the permission is refused with "You need permission to change a work order's tax to set the tax on a Ship To."
- Saving a tax deleted meanwhile is refused with "That tax no longer exists. Choose another tax."

### Story 5: Ship To on the work order and part sale Customer card

As a service writer, I want to pick where the work is done on the Customer card, so that the document prints that address and takes its tax.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), pages 4 and 6: Work order and Part sale

**Jira:** [SV-13631](https://shopview.atlassian.net/browse/SV-13631)

**Form factor:** Mobile-optimized: the same Customer card on phones; the field is a standard searchable select with no hover-only control.

**Prerequisites:**

- The work order, estimate or part sale is Open.
- Work order or estimate: 'Work orders → Create & Edit'. Part sale: 'Part sales → Create & Edit' or 'Work orders → Create & Edit'.

**Requirements:**

- **S5-R1:** The card's expanded section shows a "Ship To" field under Bill To.
- **S5-R2:** The field reads "This customer", or the Ship To's name with a hint line under it: street, city. A name too long for the field ends in "…", and the full name shows on hover or tap, as Bill To does.
- **S5-R3:** The list is the picker in Story 6. Picking a saved address or the customer's own row saves at once.
- **S5-R4:** "Add Address" opens the window in Story 3 with "Save to this customer's Ship To addresses", ticked by default. On Counter Sale, or when the user lacks 'Customers → Create & Edit', the checkbox is hidden and the address is a one-off (S5-N4, S5-N5).
- **S5-R5:** Ticked, the address is saved to the customer and used on this document; unticked, it is a one-off for this document only.
- **S5-R6:** A document's one-off address (typed, or the copy of a saved address deleted since) is listed right after the customer's row: name, "\[City\], \[State/Province\] · \[tax\]", a check mark and an edit icon.
- **S5-R7:** The one-off row's edit icon opens Edit Address, which fixes the address on this document only.
- **S5-R8:** Users with 'Customers → Create & Edit' see an edit icon on each saved address; Delete is in that address's Edit Address window.
- **S5-R9:** On the Customer card, adding, editing or deleting a saved address saves at once.
- **S5-R10:** A one-off address whose street (Address 1), Address 2, city and ZIP/Postal all match a saved address of this customer (S3-N3) is refused with "Already saved as \[name\]".
- **S5-R11:** The field takes typing like Bill To: Backspace clears the shown text and typing narrows the saved addresses by name, street or city.

**Negative Cases:**

- **S5-N1:** Users without the permission see the field only when the Ship To differs from the customer's own address, read-only with its hint line.
- **S5-N2:** In history mode the field is read-only and shown only when it differs from the customer's own address. A saved version that does not hold the customer's address is compared with the customer's address as it is now.
- **S5-N3:** When Invoiced or Closed, the field is read-only; M1 shows as its tooltip on hover and as an error toast on click or tap.
- **S5-N4:** Without 'Customers → Create & Edit', "Add Address" makes a one-off only and saved addresses show no edit icon; the document's one-off row keeps its edit icon (S5-R7).
- **S5-N5:** On Counter Sale, "Add Address" makes a one-off only.
- **S5-N6:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the customer's own (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) counts as not different (S5-N1); the printed documents (S11-N2) and the Print Work Order printout (S11-R9) use the same rule.

**Edge Cases:**

- **S5-E1:** A document whose saved address was later deleted keeps its copy, listed as its one-off row (S5-R6).
- **S5-E2:** If the document is invoiced or closed while the page is open, a change is refused with M1.
- **S5-E3:** While a Ship To change is saving, Create Invoice can't be used; once it finishes, the invoice takes the newly picked Ship To and its tax. Continue in the "Discount exceeds subtotal" window waits for the save, then creates the invoice. If the Ship To change could not be saved, clicking Create Invoice or Continue creates no invoice and shows "Invoice not created. The Ship To change could not be saved." If the change is waiting for a connection, clicking Create Invoice or Continue creates no invoice and shows "Invoice not created. The Ship To change is waiting for a connection." While a change waits for a connection, the field keeps showing the earlier Ship To in grey with a loading ring; when the connection is back it switches to the new Ship To and saves. If the invoice itself cannot be created, the app's standard error message shows. The "could not be saved" message shows once: the next click on Create Invoice or Continue creates the invoice with the Ship To the field shows. While the change is still waiting for a connection, every click on Create Invoice or Continue creates no invoice and shows "Invoice not created. The Ship To change is waiting for a connection." again.
- **S5-E4:** While a Ship To change is saving, the Ship To field can't be used. A second Ship To can be picked once the first has saved: the field, the tax and the printouts then show the second address. A tax toast shows for each pick that moves the tax; the last one names the final tax.
- **S5-E5:** The Edit Address window stays open until the edit has saved, so the address can only be picked after that. When a saved address edited on the Customer card (S5-R9) is picked, the work order takes the edited address and its tax, the tax toast names the new tax, and a reload shows the same. If that cannot happen, a message says why.

**Error Handling:**

- If a save fails, the app's standard error toast shows and the field keeps its previous value.

### Story 6: The Ship To picker and copying another customer's address

As a service writer, I want one list with this customer's addresses, and another customer's address suggested as I type a name, so that I rarely type an address.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 4: Work order, pick a Ship To

**Jira:** [SV-13632](https://shopview.atlassian.net/browse/SV-13632)

**Form factor:** Mobile-optimized: a standard dropdown; tap does what click does.

**Prerequisites:**

- The Ship To field is editable in Stories 1, 2, 5 or 7.

**Requirements:**

- **S6-R1:** The list shows the customer's name with "This customer" under it, the document's one-off address when it has one (S5-R6), then the saved addresses A to Z by name, then any new address still held until the customer or asset window is saved, then a divider and "Add Address" last.
- **S6-R2:** Each saved address shows its name, and under it "\[City\], \[State/Province\] · \[tax\]", e.g. "Kelowna, BC · HST BC (12%)". With no tax ("Default Tax Settings") the line is "\[City\], \[State/Province\]" alone, e.g. "Kelowna, BC". Canada and the United States use the two-letter code. On the work order and part sale card the list is 320px wide; a long name ends in "…" and the line under it wraps, so the tax always shows.
- **S6-R3:** The current pick shows a check mark.
- **S6-R4:** In the Add Address window (Story 3 and Story 5), typing in Name suggests other customers' addresses under the field, headed "From other customers". Nothing else in the window changes; Name still takes any text.
- **S6-R5:** Suggestions appear once at least three characters other than spaces are typed, 250 milliseconds after typing stops. With fewer, or no match, nothing shows.
- **S6-R6:** A customer matches when the typed text matches the start of a word in its name, or the start of the whole name, ignoring capitals. A word starts at the beginning of the name or after a space, hyphen, slash, ampersand, comma, period or opening parenthesis. Streets and cities are not searched. This customer is never suggested.
- **S6-R7:** At most 5 suggestions show: customers A to Z, each customer's main address first, then its saved addresses by name.
- **S6-R8:** Each suggestion has two lines. Line 1: the customer's name in bold, followed by " · \[saved address name\]" for a saved address; a long line 1 ends in "…". Line 2, in gray: "\[street\], \[city\], \[State/Province\]" (Canada and the United States use the two-letter code), then " · Tax: \[tax\]" when it has one; line 2 wraps and is never cut off.
- **S6-R9:** Picking a suggestion fills every field from it, and the saved address's tax when it has one; a customer's main address brings no tax. Name becomes the customer's name for a main address, or the saved address's name. Every field stays editable before Save.
- **S6-R10:** Save follows the window's own rules: on a document the address is a one-off unless "Save to this customer's Ship To addresses" is ticked; in the customer or asset window it is held as a new saved address of this customer and saved with that window's Save.
- **S6-R11:** The other customer never changes and nothing links the two customers.
- **S6-R12:** After a pick, a gray line under Name reads "Copied from \[customer\]. Edit anything; \[customer\] won't change." until the window closes or Name is cleared.
- **S6-R13:** Nothing is highlighted when the suggestions open. Enter, Tab or moving to another field keeps what was typed and closes them; Arrow Down or Arrow Up highlights a suggestion and Enter picks it; a click picks it; Escape closes the suggestions, not the window.
- **S6-R14:** The suggestions show only in Add Address, never in Edit Address.

**Negative Cases:**

- **S6-N1:** No address of this customer (its main address or any of its saved addresses) and no address of the walk-in Counter Sale customer is ever suggested, nor a main address with no street, nor another customer's address whose street (Address 1), Address 2, city and ZIP/Postal all match an address this customer already has (matched as S3-N4 says).
- **S6-N2:** A main address with no ZIP/Postal, or with a State/Province outside its country's list, is not listed.
- **S6-N3:** Without 'Work orders → Create & Edit', the copy brings no tax.
- **S6-N4:** "Add Address" is hidden where the user may not add an address (the asset window without 'Customers → Create & Edit').
- **S6-N5:** Only customers of the same organization are ever suggested.

**Error Handling:**

- If the suggestions cannot load, nothing shows and Name keeps working as a plain field.

### Story 7: Ship To on the asset

As a service writer, I want an asset to remember the site it is serviced at, so that new work orders for it start there.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 7: Asset Ship To

**Jira:** [SV-13633](https://shopview.atlassian.net/browse/SV-13633)

**Form factor:** Desktop only by rule: the asset window is a settings window.

**Prerequisites:**

- The user can open New Asset or Edit Asset, as today.
- To add an address ("Add Address") or edit an unsaved one: 'Customers → Create & Edit'.

**Requirements:**

- **S7-R1:** New Asset and Edit Asset show a "Ship To" field, reading "This customer" until one of the customer's saved addresses is picked.
- **S7-R1a:** Anyone who can edit the asset can pick from the customer's saved addresses.
- **S7-R2:** The help line under it reads "New work orders and part sales with this asset ship to this address. Existing ones don't change."
- **S7-R3:** The customer's row reads its name with "This customer" under it, or "This customer · \[default name\]" when the customer has a default Ship To.
- **S7-R4:** The asset only points at a saved address of the customer it is created or edited under; it never holds an address of its own.
- **S7-R5:** "Add Address" holds a new address for the customer, including a copy of another customer's (Story 6), and points the asset at it; both are saved only with the asset's Save.
- **S7-R6:** Until Save, a held address shows an edit icon that opens Edit Address, with "Delete"; the customer's saved addresses are edited in Edit Customer, not here.
- **S7-R7:** If the asset's save fails, the held addresses created for it are removed again.
- **S7-R8:** The asset page shows "Ship To: \[name\]" in the asset's details, after Drivetrain, when the asset has one for that customer.
- **S7-R9:** Deleting the saved address puts every asset that pointed at it back on "This customer".
- **S7-R10:** A VIN change with no merge keeps the asset's Ship To. Assets merge only when a VIN is changed to one another asset of the customer already has, by changing the VIN in Edit Asset. The same rule applies when the VIN belongs to another customer's asset and the user picks "Add To Customer". Changing the VIN while completing a work order to one that another of the customer's own assets already has moves the work order to that asset but does not merge the two assets. When the VIN belongs to another customer's asset and the user picks "Add To Customer" while completing a work order, the two assets merge, the same as in Edit Asset. The asset that already had the VIN is kept and the edited asset is merged into it. The kept asset keeps its Ship To; it takes the merged asset's only when it has none.

**Negative Cases:**

- **S7-N1:** The field is hidden when the customer has no saved addresses, the asset has no Ship To and the user lacks 'Customers → Create & Edit'.
- **S7-N2:** Without 'Customers → Create & Edit', "Add Address" and the edit icon on unsaved rows are absent, and the server refuses adding an address.
- **S7-N3:** An asset moved to another customer has no Ship To for the new customer.
- **S7-N4:** Changing an asset's Ship To never changes an existing document.

**Error Handling:**

- Pointing an asset at another customer's address is refused with "Choose one of this customer's saved Ship To addresses, or This customer."

### Story 8: Which Ship To a new document starts with

As a service writer, I want a new work order or part sale to start at the right site without a click, so that I only change it when the job is somewhere else.

**Design:** No screen change.

**Jira:** [SV-13634](https://shopview.atlassian.net/browse/SV-13634)

**Form factor:** Mobile-optimized: no new controls.

**Prerequisites:**

- A work order, estimate or part sale is created, or its customer is changed.

**Requirements:**

- **S8-R1:** A new document with an asset takes the asset's Ship To for that customer, else the customer's default, else "This customer".
- **S8-R2:** A new document without an asset takes the customer's default, else "This customer".
- **S8-R3:** A default filled in this way brings its tax.
- **S8-R4:** Changing an Open document to a different customer resets the Ship To to the new customer's default, else "This customer", with the tax rule in S8-R3. Changing only the contact keeps the Ship To and its tax.
- **S8-R5:** Splitting a work order, splitting a part sale, or reopening a paid work order onto a new one copies the parent's Ship To and its tax; no default applies. If that tax was deleted since, the new document has no Ship To tax and its tax falls back as in S9-R3, with no message and no extra Work Order Log entry. A tax picked by hand on the parent is not copied, as today: the new document takes the copied Ship To's tax. The same applies when an invoice is reversed after its Ship To's tax was deleted (S9-E1): the work order keeps its Ship To, and its tax falls back as in S9-R3, with no message and no extra Work Order Log entry.
- **S8-R6:** New Work Order and New Part Sale show no Ship To; it shows on the Customer card after creation.
- **S8-R7:** S8-R1 to S8-R3 apply to every way a document is created: New Work Order (including from an appointment), from Maintenance, from Inspections, and New Part Sale.
- **S8-R8:** An estimate is a new work order in Estimate status and follows the same rules.
- **S8-R9:** A work order created through the Public API takes the same default as New Work Order (S8-R1 to S8-R3); no Public API path creates a part sale. The Public API neither returns nor sets a Ship To (S15-R2).
- **S8-R10:** Change Customer re-defaults from the new customer, never from the asset (S8-R4).

**Negative Cases:**

- **S8-N1:** Changing a customer's default, an asset's Ship To or a saved address never changes an existing document (Story 10 is the only way).
- **S8-N2:** An Invoiced document or a Closed work order has no Change Customer; staff reverse the invoice, or reopen the Closed work order, first, then S8-R4 applies to the Open document.
- **S8-N3:** A default whose tax was deleted brings no tax.

### Story 9: Ship To and the document's tax

As an owner, I want the tax to follow a Ship To I pick, so that the invoice charges the tax that applies there.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 5: Tax follows the Ship To

**Jira:** [SV-13635](https://shopview.atlassian.net/browse/SV-13635)

**Form factor:** Mobile-optimized: no new controls; the message is a toast.

**Prerequisites:**

- The document is Open.

**Requirements:**

- **S9-R1:** Picking a saved address by hand applies its tax.
- **S9-R2:** A one-off address, or a copy of another customer's address, applies the tax chosen with it.
- **S9-R3:** The document's tax is, in order: a manual tax change on the document, the customer's own tax when it charges nothing (S9-N2), the Ship To's tax (S9-R8), the customer's tax, then the location's tax, then the organization's default tax. The manual, customer, location and organization steps work as today; the charges-nothing step and the Ship To step are new.
- **S9-R4:** When a Ship To change applies that Ship To's own tax and the document's tax changes, a success toast reads "Tax changed to \[tax name\] (\[rate\]%)." and fades on its own.
- **S9-R5:** When the tax falls back (picking "This customer" or a Ship To with no tax of its own) and the document's tax changes, the toast reads "Tax changed back to your usual tax."
- **S9-R6:** "This customer" removes the Ship To's tax; the tax falls back as in S9-R3.
- **S9-R7:** Deposits are not touched; only the balance moves.
- **S9-R8:** When the Ship To's tax applies, it uses its own Tax Labor, Tax Parts and Tax Shop Supplies settings, except that anything turned off for the customer stays untaxed. Turned off means the setting is on in the customer's own tax and off on the customer. A setting that is off in both is not turned off for the customer, so the Ship To's tax decides it. Example: the customer's own tax charges labor and the customer has Tax Labor off, so labor stays untaxed at every Ship To.

**Negative Cases:**

- **S9-N1:** A document whose tax was changed by hand keeps that tax whatever the Ship To.
- **S9-N2:** A customer whose own tax charges nothing on labor, parts and shop supplies keeps their own tax whatever the Ship To, so they are taxed exactly as they are without a Ship To. That is a customer whose own tax is Exempt, or has a total rate of 0% under any name, or who has Tax Labor, Tax Parts and Tax Shop Supplies all off. A customer with no tax of their own is not included. A fee or discount is taxed or not as set on that fee or discount, as today: a taxable fee on a customer with Tax Labor, Tax Parts and Tax Shop Supplies all off is still taxed at the customer’s own tax (customer tax 5%, Ship To tax 0%, $100 taxable fee: tax $5.00).
- **S9-N3:** A Ship To with no tax ("Default Tax Settings") has no tax of its own: picking it removes the previous Ship To's tax, and the tax falls back as in S9-R6 (toast S9-R5).
- **S9-N4:** A Ship To change that leaves the document's tax the same shows no toast.
- **S9-N5:** Change Customer resetting the Ship To (S8-R4) shows no toast, even when the tax changes; the Work Order Log records it (S12-R3).

**Edge Cases:**

- **S9-E1:** A tax used by an Open document's Ship To counts as in use and cannot be deleted in Settings. Once no Open document uses it, for example right after the only one is deleted, it can be deleted straight away. Once the document is Invoiced or Closed, its Ship To no longer blocks deleting the tax; an invoice keeps the tax it was created with.

### Story 10: Editing or deleting a saved address that documents use

As an office manager, I want to choose whether a corrected address reaches the open jobs that use it, so that nothing changes behind my back.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 3: Add Address and Edit Address window

**Jira:** [SV-13636](https://shopview.atlassian.net/browse/SV-13636)

**Form factor:** Desktop only by rule: address book maintenance.

**Prerequisites:**

- 'Customers → Create & Edit'.
- The saved address is used by at least one Open document in any location of the organization.

**Requirements:**

- **S10-R1:** Saving an edit asks M2, listing each document as "Work order \[number\]", "Estimate \[number\]" or "Part sale \[number\]".
- **S10-R2:** The window shows "Invoiced documents never change." under the list. Closed work orders are not listed and "Update All" does not change them.
- **S10-R3:** "Just The Saved Address" saves only the address; documents keep their copy.
- **S10-R4:** "Update All" also updates every listed document the user may edit, in one save.
- **S10-R5:** On an updated document, the tax follows the address only when the document's Ship To tax was the address's old tax.
- **S10-R6:** Each updated document gets its Work Order Log entries (Story 12).
- **S10-R7:** Deleting a saved address never changes a document; each keeps its copy.
- **S10-R8:** Deleting the customer's default leaves the customer with no default.
- **S10-R9:** The list shows documents the user can't edit first. With more than 10 documents, it shows the first 10, then a blue "Show all" link that lists every document; the list scrolls inside the window and the buttons stay in view.

**Negative Cases:**

- **S10-N1:** A document the user may not edit, or at a location the user cannot access, is listed with "(you can't edit it, so it keeps the old address)" and is skipped.
- **S10-N2:** When no listed document can be edited, "Update All" is hidden.
- **S10-N3:** With no Open document using the address, the edit saves without asking.
- **S10-N4:** Deleting a customer removes its saved addresses: they are never suggested under "From other customers", and documents that used them keep their copies.
- **S10-N5:** "Update All" changes at most 500 documents for each address. Only the Open documents it would change (those the user may edit) count; others are not touched and do not count. When more than 500 count, clicking "Update All" shows "Update All can change up to 500 documents at once. Choose Just The Saved Address." at once, nothing changes, and the user can still pick "Just The Saved Address". This holds wherever Edit Address opens, including from Edit Customer; one Edit Customer save can update several addresses, each with its own limit of 500.

### Story 11: Ship To on printed documents

As a customer's accounts clerk, I want the document to say where the work was done or the parts went, so that I can match it to the site.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), page 8: Printed documents

**Jira:** [SV-13637](https://shopview.atlassian.net/browse/SV-13637)

**Form factor:** Desktop only by rule: printed and PDF documents.

**Prerequisites:**

- The document has a Ship To whose address differs from the Customer block's and the Bill To's address.

**Requirements:**

- **S11-R1:** The address row prints at most three blocks, ordered Customer, Bill To, Ship To, Remit Payment To; when all four are needed, S11-R5 applies (Bill To S8-R1).
- **S11-R2:** The Ship To block is headed "Ship To" and prints its name, street, Address 2 when filled, "City, State/Province ZIP/Postal" and the phone when filled, one per line. The ZIP/Postal never breaks and always stays on the same line as the State/Province; a long city line breaks only before the State/Province (e.g. "Kelowna," / "British Columbia V1X 7K5"). The Bill To block follows the same rule.
- **S11-R3:** Modern design: Ship To is its own white box with rounded corners and a thin gray border, like the Bill To block.
- **S11-R4:** Modern design: when a Ship To prints, Bill To and Remit Payment To print as separate boxes instead of today's joined box.
- **S11-R5:** When a fourth block would be needed (Customer, Bill To, Ship To and Remit Payment To), Ship To prints as a full-width banner under the row: name · street, Address 2 · city line · phone, leaving out empty parts, on both designs, on one line unless it is too long, then wrapping onto a second.
- **S11-R6:** Legacy design and batch invoice: Ship To is added to the row; with three blocks the middle block's text is centered (Bill To S8-R6).
- **S11-R7:** Applies to the modern and legacy invoice and estimate, the part sale invoice, the batch invoice, the credit memo, the part sale credit, and the No Charge Work Order and Internal Work Order documents. A $0 invoice prints it like any invoice.
- **S11-R8:** A credit prints its original invoice's Ship To.
- **S11-R9:** The Print Work Order printout shows a "Ship To" row after Company, only when a Ship To is set and it differs from the customer's own address (S5-N6): the address as one line with name, street, Address 2, city, State/Province and ZIP/Postal, without the phone. One that matches only the Bill To still prints, because this printout shows no Bill To. In the printout's header every label stays on one line and a long value wraps beside it, with or without a Ship To. While a Ship To change is saving, Print Work Order can't be used; once it finishes, the printout shows the newly picked Ship To.
- **S11-R10:** An invoice prints the Ship To it was created with; an estimate prints the current one.

**Negative Cases:**

- **S11-N1:** A document with "This customer" prints exactly as without Ship To.
- **S11-N2:** A Ship To whose street, Address 2, city, State/Province and ZIP/Postal match the Customer block's or the Bill To's (ignoring capitals, commas and extra spaces, and every space in ZIP/Postal) prints no block. A credit prints neither block, only Credit To, so a credit's Ship To is compared with its Credit To.
- **S11-N3:** On the legacy design no existing block is moved, hidden or relabeled.
- **S11-N4:** Statements, purchase orders and invoices created before release never print a Ship To.

### Story 12: Work Order Log and Sales Tax report

As an owner, I want to see when a Ship To changed and which invoices were for jobs where, so that I can explain the tax.

**Design:** [Ship To (design canvas)](https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL), pages 4 and 9: Work order (Work Order Log) and Sales Tax Collected report

**Jira:** [SV-13638](https://shopview.atlassian.net/browse/SV-13638)

**Form factor:** Desktop only by rule: a log and a detailed report.

**Prerequisites:**

- None beyond today's access to the Work Order Log and the Sales Tax report.

**Requirements:**

- **S12-R1:** Every Ship To change writes one Work Order Log entry "Ship To changed" showing "\[old\] → \[new\]", where each side is "\[name\] · \[street\] \[Address 2\] · \[City\], \[State/Province\] \[ZIP/Postal\]" or "This customer". A change of the phone alone also writes the entry, with the same address on both sides. The log's search finds the entry by "Ship To" or a word of either address.
- **S12-R2:** A Ship To change that moves the tax also writes the tax change entry a manual tax change writes.
- **S12-R3:** Change Customer resetting the Ship To writes the same entries. When the tax moves, one tax change entry covers the whole change, from the tax before Change Customer to the tax after, including any part caused by the new customer's own tax. When the Ship To does not change, Change Customer writes no tax change entry, as today.
- **S12-R4:** The Sales Tax report's invoice list and its export gain a "Ship To" column right after Customer: "\[City\], \[State/Province full name\]" of the invoice's Ship To (e.g. "Kelowna, British Columbia"), blank when it has none, sortable. The list keeps its rows as today: invoice rows, and the row for an earlier invoice with a credit applied or reversed in the period. That credit row shows a blank Ship To. In the export, every column from Labor Total on moves one place right. The report's search still finds invoices by invoice number and customer name only; it does not search the Ship To.

**Negative Cases:**

- **S12-N1:** Saving the same Ship To again, with the same phone, writes nothing.
- **S12-N2:** "Ship To" is blank on invoices without one.

### Story 13: QuickBooks sync

As an owner, I want QuickBooks to show where the order went, so that QuickBooks matches the invoice the customer got.

**Design:** No screen change.

**Jira:** [SV-13639](https://shopview.atlassian.net/browse/SV-13639)

**Form factor:** Desktop only by rule: no screen.

**Trigger:** When an invoice with a Ship To is created (S11-R10), or a credit is issued from one (S11-R8).

**Prerequisites:**

- The QuickBooks Online integration is connected.

**Requirements:**

- **S13-R1:** The invoice is sent with its Ship To as the QuickBooks shipping address: street, Address 2, city, State/Province by full name, ZIP/Postal and country.
- **S13-R2:** A credit sent to QuickBooks as a credit memo, including a part sale credit, carries its original invoice's Ship To. A refunded credit reaches QuickBooks as a credit memo plus a check: the credit memo carries its invoice's Ship To, and the check carries none, as today.
- **S13-R3:** The tax code and tax amount sent are the invoice's own tax, worked out by ShopView as in Story 9; the shipping address never changes ShopView's tax.

  **S13-R4:** In a QuickBooks company with Automated Sales Tax on, QuickBooks keeps ShopView's tax total. If the ShopView tax is linked to QuickBooks' automatic tax, QuickBooks works out how to split that total from the shipping address and its own company address, or from the address QuickBooks picks when none is sent; S13-R5 covers a state where the company collects no tax. If it is linked to one of the company's own QuickBooks rates, the whole total stays on that rate, whatever the Ship To, and S13-R5 doesn't apply.

  **S13-R5:** For a Ship To in a state where that QuickBooks company collects no tax, QuickBooks keeps ShopView's tax total and no state's tax agency gets it.

**Negative Cases:**

- **S13-N1:** With "This customer", no shipping address is sent, as today; QuickBooks may fill in the QuickBooks customer's own shipping address, as it does today.
- **S13-N2:** If QuickBooks is not connected, nothing is sent and invoicing works as without the integration.
- **S13-N3:** Invoices created before release are not re-sent.

**Error Handling:**

- A failed sync follows today's failure path (the Unexported report).

### Story 14: AccountingHub

As an owner, I want AccountingHub to keep working exactly as today, so that the books do not move because of Ship To.

**Design:** No screen change.

**Jira:** [SV-13640](https://shopview.atlassian.net/browse/SV-13640)

**Form factor:** Desktop only by rule: no screen in ShopView.

**Trigger:** When an invoice is created (S11-R10).

**Requirements:**

- **S14-R1:** What AccountingHub receives keeps its current format and fields; no Ship To address is sent.
- **S14-R2:** When a Ship To set the invoice's tax, the invoice arrives with that tax, as it does today after a manual tax change.
- **S14-R3:** Ship To needs no AccountingHub change and no AccountingHub sign-off.

**Negative Cases:**

- **S14-N1:** An invoice with "This customer" reaches AccountingHub exactly as today.
- **S14-N2:** AccountingHub manual invoices have no Ship To.

### Story 15: Customer portal and Public API

As an owner, I want the portal and our API users to stay right, so that nothing downstream breaks.

**Design:** No screen change in ShopView.

**Jira:** [SV-13641](https://shopview.atlassian.net/browse/SV-13641)

**Form factor:** Desktop only by rule: integrations.

**Trigger:** When an invoice with a Ship To is created (S11-R10).

**Requirements:**

- **S15-R1:** The invoice data the customer portal reads includes the invoice's Ship To, read-only. The portal's invoice page shows the printed invoice, so it includes the Ship To when the invoice prints one. A Ship To field or column of its own in the portal is out of scope (portal follow-up).
- **S15-R2:** The Public API neither returns nor sets a Ship To. Changing an Open document's customer through the Public API resets its Ship To, as any customer change does (S8-R4).
- **S15-R3:** Updating an asset through the Public API never changes the asset's Ship To.

**Negative Cases:**

- **S15-N1:** Portal users can never set or change a Ship To.

## 8. User Feedback Summary

Toasts fade on their own. Server refusals show as the app's standard error toast unless the table says otherwise. Buttons are listed as they render (Title Case).

| **Id** | **Trigger** | **Message** | **Behavior** |
| --- | --- | --- | --- |
| M1 | Change the Ship To on an Invoiced document or a Closed work order | Invoiced: "This document is invoiced, so its Ship To can no longer change." Closed: "This work order is closed. Reopen it from Finance to change its Ship To." | Field tooltip; server refusal |
| M2 | Save an edit to a saved address used by Open documents | "\[N\] open \[kind\], \[N\] \[kind\] and \[N\] \[kind\] use \[name\]. Update them too?" Kinds are named in the order work orders, estimates, part sales, only those present; "open" goes before the first kind named; a kind is singular for 1; exactly one document reads "…uses \[name\]. Update it too?". Example: "2 open work orders and 1 estimate use Yard 2. Update them too?" | Step in the Edit Address window with "Just The Saved Address" and "Update All" |
| M3 | A listed document the user cannot edit | "(you can't edit it, so it keeps the old address)" | Gray text after the document |
| Delete | Delete a saved address | "Are you sure you want to delete the Ship To address "\[name\]"? Documents that already use it keep it." | Delete confirmation |
| Close | Close the window with changes | "Are you sure you want to close this dialog?" | Close confirmation |
| Own | An address added on a work order, estimate or part sale, or that document's one-off address when edited, equals the customer's own (S3-R17) | "This is the customer's own address. Use This customer instead?" | Step with "Keep This Address" and "Use This Customer" |
| Field | Missing required field | "Required" | Under the field, until corrected |
| Field | Wrong ZIP/Postal shape | "Enter a valid ZIP code" / "Enter a valid postal code" | Under the field |
| Field | Duplicate saved address | "Already saved as \[name\]" | Under Address 1; when another user saved it first, as S3-N3 says |
| Field | Saved address name already used by another of this customer's saved addresses | "Name already used" | Under Name; a refusal at the window's Save shows the standard error toast (S3-N6) |
| Server | Missing field / country / region | "Enter the Ship To name, Address 1, City, State/Province and ZIP/Postal." / "Choose a country." / "Choose a State/Province in the chosen country." | Red text in the window |
| Tax | Tax without permission | "You need permission to change a work order's tax to set the tax on a Ship To." | Server refusal |
| Tax | Tax deleted meanwhile | "That tax no longer exists. Choose another tax." | Server refusal |
| Counter | Saved address on Counter Sale | "Counter Sale has no saved Ship To addresses. Type a one-off Ship To on the document instead." | Server refusal |
| Asset | Asset pointed at another customer's address | "Choose one of this customer's saved Ship To addresses, or This customer." | Server refusal |
| Toast | Ship To change moved the tax | "Tax changed to \[tax name\] (\[rate\]%)." / "Tax changed back to your usual tax." | Success toast |
| Hint | Same ZIP/Postal used before | "Used before in \[ZIP/Postal\]: \[tax\]" | Gray line under Taxes |
| Help | Edit Customer field | "New work orders and part sales ship to this address. Existing ones don't change." | Static line |
| Help | Customer page "Ship To" window | "New work orders and part sales for \[customer\] will ship to this address. Existing ones don't change." | Static line above the field |
| Help | Asset window field | "New work orders and part sales with this asset ship to this address. Existing ones don't change." | Static line |
| Picker | Name suggestions (Add Address) | "From other customers" / "Copied from \[customer\]. Edit anything; \[customer\] won't change." | Heading over the suggestions; gray line under Name after a pick |
| Invoice | Create Invoice, or Continue in "Discount exceeds subtotal", after the Ship To change failed to save (S5-E3) | "Invoice not created. The Ship To change could not be saved." | Error message; no invoice is created |
| Edit Address | Update All clicked when more than 500 Open documents the user may edit use the address (S10-N5) | "Update All can change up to 500 documents at once. Choose Just The Saved Address." | Error message in the window as soon as Update All is clicked; nothing changes and Just The Saved Address can still be picked |
| Invoice | Create Invoice, or Continue in "Discount exceeds subtotal", while the Ship To change waits for a connection (S5-E3) | "Invoice not created. The Ship To change is waiting for a connection." | Error message; no invoice is created |

## 9. Change Log

| **Date** | **Reporter** | **Change** | **Notes** |
| --- | --- | --- | --- |
| 2026-12-04 | Chris Ward | S8-R9: a work order created through the Public API now takes the same Ship To default and tax as New Work Order. | The Public API can now create service work orders (SV-12731). Raised in the tech plan. |
| 2026-12-07 | Chris Ward | S2-R1: the default Ship To line wraps, never cut off. S4-N1: without the permission, no tax pre-selected or saved and no hint. S6-R2: no-tax line is "\[City\], \[State/Province\]" alone. S6-N1: own addresses, the walk-in Counter Sale customer and addresses with no street are never suggested. S6-N5 added: same organization only. S7-R10: a VIN change keeps the Ship To; the rule holds on all three merges. S9-N3: an address with no tax falls back as "This customer" does (was: never changes the tax). S10-N4 added: a deleted customer's addresses are never suggested. S11-R2: the ZIP/Postal never breaks, Ship To and Bill To blocks. S11-R7: a $0 invoice prints it. S12-R1: log search. S12-R4: invoice rows only. | QA questions (QA lead), 2026-12-07. Chris ruling. |
| 2026-12-07 | Chris Ward | S1-N1: without the permission, New Customer from New Work Order or New Part Sale opens with the Ship To field hidden. S3-R11: phone format for Canada, the United States, New Zealand and Australia; other countries keep the digits as typed. S4-N1: without the permission, no tax can be set or changed; an address keeps the tax it already has. S6-N1: another customer's address at the same place as one this customer has is never suggested. S7-R10: on a VIN change to a VIN another asset has, that asset is kept. S9-R3: the organization's default tax comes last, as today. S9-R4, S9-R5: every fallback shows "Tax changed back to your usual tax." S11-R2: a long city line breaks only before the State/Province. | QA questions 16-25 (QA lead), 2026-12-07. Chris ruling. |
| 2026-12-08 | Chris Ward | S3-N6 added: two saved addresses of one customer cannot share a Name ("Name already used"); section 8 row added. S9-R4, S9-R5: the toast shows only when the document's tax changes. S9-N4, S9-N5 added: no toast when the tax stays the same, and none on Change Customer. S12-R4: the credit rows stay, with a blank Ship To. | Tech plan questions (Dipesh), 2026-12-08. Chris ruling. |
| 2026-12-08 | Chris Ward | S3-N6: an address held until the window's Save counts and is checked when added; a one-off address may use any Name. | QA question 27 (QA lead), 2026-12-08. Chris ruling. |
| 2026-12-08 | Chris Ward | S3-N6: a held delete or rename frees the old Name at once; Save applies it before the new address. | QA question 28 (QA lead), 2026-12-08. Chris ruling. |
| 2026-12-17 | Chris Ward | S2-R2: "Change" sits on its own line under the address, on a computer and on a phone. v27. | Matches Bill To (QA lead question 47), 2026-12-17. Chris ruling. No build change. |
| 2026-12-17 | Chris Ward | S1-N2: on Counter Sale, Edit Customer shows no Ship To field (was: shown disabled, reading "This customer"). v28. | Matches Bill To S2-N3 (Dipesh question), 2026-12-17. Chris ruling. Build change. |
| 2026-12-17 | Chris Ward | S9-R8 added: anything turned off for the customer stays untaxed under a Ship To's tax. S9-N2, S9-R3 and the tax Key Decision: any customer whose own tax charges nothing stays tax-free, not only Exempt. S11-R9, S5-N6: the Print Work Order hides a Ship To that matches the customer's own address; header wrapping stated. S9-E1: only Open documents block deleting a tax. S8-R5: a copied Ship To whose tax was deleted falls back quietly. S12-R3: one tax entry covers the whole Change Customer. v29. | QA questions (QA lead), 2026-12-17. Chris ruling. Build change: S9-R8, S9-N2, S11-R9. No build change: S8-R5, S9-E1, S12-R3. |
| 2026-12-18 | Chris Ward | S8-R5: a tax picked by hand on the parent is not copied; the new document takes the copied Ship To's tax. S12-R4: in the export every column from Labor Total on moves one place right; the report search does not search the Ship To. S13-R3: the tax sent is the invoice's own tax, worked out as in Story 9. Release day list: export column shift and the Print Work Order header added. v30. | QA questions (QA lead), 2026-12-18. Chris ruling. No build change. |
| 2026-12-18 | Chris Ward | S15-R1 and the portal line in Feature Overview: the portal's invoice page shows the printed invoice, so it includes the Ship To when the invoice prints one. v31. | Tech plan question (Dipesh), 2026-12-18. Chris ruling. No build change. |
| 2026-12-18 | Chris Ward | S5-E3, S5-E4, S5-E5 added and S11-R9 extended: a click or a second pick while a Ship To change is still saving waits for the save and uses the newest pick (Create Invoice, a second pick, an edited address, Print Work Order). v32. | QA questions 30 to 33 (QA lead), 2026-12-18. Same rule as the Bill To fix SV-14445. |
| 2026-12-21 | Chris Ward | S9-N2 reworded: a customer whose own tax charges nothing keeps their own tax at a Ship To, so a fee or discount set as taxable is still taxed, as today. v33. | Tech plan question (Dipesh), 2026-12-17. No build change. |
| 2026-12-22 | Chris Ward | Reverse after a deleted Ship To tax falls back quietly (S8-R5). While a Ship To change saves, Create Invoice, Print Work Order and the Ship To field wait for it (S5-E3, S5-E4, S5-E5, S11-R9). No Cancel button named (S1-R7, S1-R11). S9-N2 says "on labor, parts and shop supplies". Public API customer change resets the Ship To (S15-R2). A credit compares its Ship To with Credit To (S11-N2). v34. | QA review (QA lead), 2026-12-22. No build change. |
| 2026-12-22 | Chris Ward | Edit Work Order removed (no screen opens it): S1-R11, scope note, release day. S5-E3 gives the two exact Create Invoice messages (also in User Feedback Summary). S4-R2 pre-fill is Add Address only; Edit Address keeps a saved "Default Tax Settings" and shows the hint. S9-E1: a tax is deletable straight away once no Open document uses it. S5-N2: an old version without the customer's address compares with today's address. v35. | QA questions 34-39 (QA lead), 2026-12-22. Build change: S9-E1, S5-N2. No build change: S1-R11, S5-E3, S4-R2. |
| 2026-12-22 | Chris Ward | S10-R9: documents the user can't edit are listed first; more than 10 shows the first 10 and a blue "Show all" link. S10-N5: Update All changes at most 500 documents in one save; more is refused with the message in User Feedback Summary. v36. | Dev questions (Dipesh), 2026-12-22. Basis: owning PM, 2026-12-22. |
| 2026-12-23 | Chris Ward | S5-E3: both "Invoice not created" messages show from Create Invoice and from Continue in "Discount exceeds subtotal". S13-R2: a refunded credit is a credit memo (with Ship To) plus a check (none). S10-N5: the 500 limit is per address, counts only the Open documents Update All would change, and the message shows as soon as Update All is clicked, on every route. S13-R5: no state's tax agency gets the tax. S8-N2: an Invoiced document has no Change Customer. S7-R10: no Merge on the asset page. S4-R3: the hint also counts the same street and shows once another tax is picked. S3-N3, S5-R10, S6-N1: same address compares Address 2. S13-R4 rewritten. No "Cancel" in the release day close line; Key Decision says "Cancel", where there is one. v37. | QA questions 40-49 and review questions 13, 15, 16 (QA lead), 2026-12-23. Basis: owning PM, 2026-12-23. Build change: S5-E3, S4-R3, S3-N3, S5-R10, S6-N1, and S10-N5 where the message waits for Edit Customer's Save. No build change: S13-R2, S13-R4, S13-R5, S8-N2, S7-R10. |
| 2026-12-23 | Chris Ward | S5-E3: each "Invoice not created" message shows once; the next click creates the invoice with the Ship To the field shows. S4-R3: the hint is hidden only while it names the tax selected now, in Add Address and Edit Address. S7-R10: assets merge only through Edit Asset, also on "Add To Customer"; completing a work order does not merge them. State by action table: Change Customer on an Invoiced document is not available (S8-N2). v38. | QA questions 50, 51 and review questions 18, 19, 20 (QA lead), 2026-12-23. Basis: owning PM, 2026-12-23. Build change: S4-R3; S5-E3 if the build repeats the message. No build change: S7-R10, State by action table. |
| 2026-12-23 | Chris Ward | S7-R10: picking "Add To Customer" while completing a work order merges the two assets, the same as in Edit Asset. Changing the VIN to one of the customer's own other assets while completing a work order still does not merge. | QA question 52 (QA lead), 2026-12-23. Basis: owning PM, 2026-12-23. No build change: the app already works this way. |
| 2026-12-24 | Chris Ward | S3-R15: the delete window's title is "Delete Address". S5-R2: a long Ship To name ends in "…" with the full name on hover or tap, as Bill To does. S5-E3: while a change waits for a connection, the field shows the earlier Ship To in grey with a loading ring. S3-N6, Story 3 Error Handling and section 8: a Name refused at the window's Save because another user saved it first shows the standard error toast; renaming and saving again works. v41. | QA questions 53-59 (QA lead), 2026-12-24. Basis: owning PM, 2026-12-24. Build change: S5-R2. No build change: S3-R15, S5-E3, S3-N6. Unchanged by decision: the Add Address + and error marks (design pictures update), browser Back, double-click in the Ship To list. |
| 2026-12-24 | Chris Ward | S5-E3: "shows once" applies only to "could not be saved". While a Ship To change waits for a connection, every click on Create Invoice or Continue creates no invoice and shows the "waiting for a connection" message, because the invoice needs the connection too. v42. | Build question from Dipesh, 2026-12-24. Basis: owning PM, 2026-12-24. Build change: S5-E3 (Dipesh). |
| 2026-12-28 | Chris Ward | S3-R17, S3-R18: the customer's own address question shows only when adding an address on a document or editing its one-off; the customer and asset windows, and edits of a saved address, keep the address as typed. Closed work orders (No Charge, Internal) added: same Ship To rules as Invoiced, with their own M1 wording (section 5, State by action, S5-N3, S5-E2, S8-N2, S9-E1, S10-R2, S11-R7). Spelled out as built: S3-N3, S4-R2, S4-R3, S5-R4, S6-R1, S11-R5, S11-R9, S12-R1, S12-N1. v43. | QA review questions 21, 22, 23 (QA lead), 2026-12-28. Basis: owning PM, 2026-12-28. Build change: S3-R17, S3-R18 and M1's Closed wording (SV-15114). No build change: the rest. |
