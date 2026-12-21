|  |  |
| --- | --- |
| **Epic** | [SV-12289](https://shopview.atlassian.net/browse/SV-12289) |
| **Owner** | @Chris Ward |
| **Status** | Ready for development 2026-11-27 |
| **Design** | <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> |
| **Design authority** |  |

## 1. Business Case

Today a work order, a part sale and its invoice name one customer, who both owns the truck and owes the bill. When someone else pays (a warranty company or dealer, a parent company, a lessor, a carrier), the only way to bill them is to make them the work order's customer, which moves the truck's history, pricing and authorizer to the wrong customer and splits receivables. Customers ask for this repeatedly: about 55 PowerTools insights (14 from 8 companies in theme #183), plus SV-5196 (warranty billed to the dealer) and SV-5610 (parent pays, child keeps the history). This PRD adds a Bill To to every work order, part sale and invoice: the customer who owes the invoice, while the customer the work is for keeps the truck, the history, the pricing and the revenue. Shops that never pick a different Bill To keep working exactly as today.

### Workarounds

- **Duplicate customer records.** Service writers create a second customer for the payer and invoice it. The shop's receivables split across two records and the truck's history no longer sits in one place (PowerTools #59694, #175072).
- **Changing the work order's customer to the payer.** Service writers swap the customer before invoicing. The truck links to the payer, its history moves with it and the authorizer is cleared.
- **Reversing and re-invoicing a paid invoice to fix the name.** Office staff reverse a paid invoice just to put the right customer on it (PowerTools #79559). It costs a payment reversal, a re-invoice and a second QuickBooks sync for one name change.

## 2. Feature Overview

### Core Bill To

- Every work order, part sale and invoice has two customers: the **customer** (the work is for them) and the **Bill To** (they owe the invoice). The Bill To starts as the customer itself.
- The customer keeps the truck, the service history, pricing, tax, discounts, fees, shop supplies and the revenue.
- The Bill To owns the receivable: payment terms and due date, credit limit, Credit Hold, Customer PO and "PO is required", deposits, payments, credits, the QuickBooks invoice customer, IBS, the portal Pay button and the invoice email.
- A customer can have a saved default Bill To. New work orders and part sales for that customer start billed to it.
- Staff pick or change the Bill To on the work order or part sale Customer card, until it is invoiced.
- Once invoiced, the Bill To is locked. The only correction is to reverse the invoice, change the Bill To and invoice again.
- When the Bill To differs from the customer, printed invoices and estimates show a "Customer" block at the top left of the address row, naming the customer and its address, with the Bill To beside it.
- The Bill To shows only where it differs from the customer. A customer that pays for itself sees nothing new on its documents.

### Integrations

- **QuickBooks Online:** the invoice is sent under the Bill To.
- **AccountingHub:** the invoice is sent under the Bill To, as it is to QuickBooks. What AccountingHub receives keeps its format; on an invoice billed to someone else, the customer it names is the Bill To (Story 18).
- **IBS:** the Bill To's IBS account applies; its number is saved on the invoice at creation.
- **Customer portal:** the Bill To's contacts see and pay the invoice; the customer's contacts see it read-only.
- **Public API:** Bill To is added alongside existing fields. On an invoice billed to someone else, the invoice's existing "bill\_to" block names the Bill To, as the printed invoice does. Creating an invoice through the Public API stays switched off, as today (Story 19).

### Release day

Nothing is migrated. Every existing work order, part sale and invoice already has one customer in both roles, so every total, balance, report and document matches the day before. Credits on invoices created before release keep today's revenue attribution. Bill To has no feature flag; it is on for every shop at release. These are the only changes a shop can see on release day:

- The asset page's Work Orders tab lists the asset's whole history at the current location (every customer and payer), not only the current owner's work orders, and gains a Customer filter (Story 14).
- Users who can change a work order's customer see a "Bill To" field reading "This customer" on every work order and part sale Customer card (Story 3).
- Users with 'Customers → Create & Edit' and 'View and Manage AP/AR Data' see a "Bill Invoices To" field in New Customer and Edit Customer (Story 2).
- In New Customer and Edit Customer, an empty Address 2 is hidden behind a + button beside Address 1. A customer with an Address 2 opens with it showing (Story 2).
- The invoice CSV export gains a last column, "Service Customer", blank on every invoice billed to its own customer (Story 19).
- Every invoice created from release day saves its Bill To phone, so a later phone change no longer changes it. Invoices created before release keep printing the current phone (S7-R1a).
- On every legacy document and batch invoice, the heading "Remit payment to" reads "Remit Payment To" (S8-R7).
- Reversing a paid invoice shows an "Open Payments" button beside "Close" (S11-R6).
- A payment on an invoice its own customer owes now settles it on that customer's account even after Change Customer moved the work order to someone else; before, it went to the new customer's account (S10-R4).
- Change Customer is no longer grayed out on a work order that holds a deposit. It is refused only when the change would change the Bill To or move the work order to an internal customer, so changing only the contact works (S6-R3).

### State by action

| Action | Open | Invoiced | Internal or No Charge |
| --- | --- | --- | --- |
| Pick or change the Bill To | Allowed. Refused while deposits are held (M1). | Read-only (M4) | No Bill To |
| Change Customer | Allowed. A default Bill To follows, a picked one stays. Deposits block only if the Bill To would change or the new customer is internal. | As today: an invoiced document has no Change Customer; staff reverse the invoice first. | As the Internal Work Orders PRD |
| Take a deposit | Allowed; lands on the Bill To's account | As today | n/a |
| Create the invoice | Allowed, unless the Bill To is on Credit Hold (M2) or requires a PO and Customer PO is empty | n/a | No invoice |
| Take a payment | n/a | From the Bill To's account only (M3) | n/a |
| Reverse the invoice | n/a | As today: refused while any payment, deposit or credit is applied; reopens the work order to Complete | n/a |
| Invoice again after Reverse | Bill To unlocked; new invoice to the current Bill To, same invoice number | n/a | n/a |

### Out of Scope

- **Ship To.** Ships after Bill To as its own release. The address row leaves room for a Ship To block; when a document needs all four blocks, Ship To prints as a full-width banner under the row (S8-R9).
- **A separate payer on each payment, split billing, parent and child accounts, tax by service location.** Not in this release.
- **Credit Terms (SV-11638) and Split Representatives (SV-10890).** Their own PRDs own their fields and behavior. This PRD only notes where a Bill To screen depends on them.
- **Bill To in New Work Order and New Part Sale.** Neither window changes. A saved default applies on create and the Bill To is changed on the Customer card afterwards.
- **A saved default Bill To in the Public API.** Set in ShopView only.
- **Setting a Bill To through the Public API.** Read and filter only.
- **Standalone credits** (goodwill, overpayment, with no invoice). Unchanged: one customer, as today.
- **Historical imports and AccountingHub manual invoices.** No Bill To; unchanged.
- **Work Orders list, Board View and Tech View.** No Bill To on these screens.
- **Report columns for Bill To** (Bill To on sales, margin and technician reports; service customer on A/R Aging, statements, Customer Transactions): follow-up with Report Modernization. Until then, sales reports name the customer the work was for.
- **A "Paid by" pointer on the service customer's side** (work order Finance tab, the customer's Invoices tab): follow-up. Reverse on a paid invoice already points to the payer (S11-R5, S11-R6).
- **Estimate emails and approval links:** unchanged; they go to the customer's contacts, as today.
- **A history of changes to a customer's saved default Bill To:** not in this release.
- **Changing how Reverse works:** unchanged; Bill To uses it as the correction path.

## 3. Jobs to be Done / Goals

> **When** a warranty company or dealer pays for work on a customer's truck, **I want to** invoice the payer while the work stays on the truck owner's record, **so I can** get paid without corrupting the truck's history.

> **When** a parent company pays for every job on its branches' trucks, **I want to** set that once on the branch customer, **so I can** stop picking the payer by hand on every work order.

> **When** I collect payment, **I want** the balance, terms, credit limit and Credit Hold to be the payer's, **so I can** chase the right customer for the right amount.

> **When** I bill the wrong payer by mistake, **I want** one clear correction path, **so I can** fix it without support.

### Goals

- A shop can invoice a customer other than the one the work is for, without changing the work order's customer.
- The truck's history, pricing and revenue stay with the customer the work was for on every invoice billed to someone else.
- A saved default bills every new work order and part sale for that customer to the payer, with no step per job.
- A shop that never picks a different Bill To sees every total, balance, report and document unchanged.

## 4. Key Decisions

- **Two customers, split by job.** The customer owns pricing, tax, discounts, fees, shop supplies, history and revenue; the Bill To owns the receivable, terms, credit limit, Credit Hold, PO, deposits, payments, QuickBooks customer and IBS. **Rationale:** a Bill To change never changes the invoice total, and the payer's account carries what it owes. **Rejected:** billing by changing the work order's customer, which moves the truck. *Basis:* product owner rules of 2026-10-02 (QB-01); W1, W2, W4, W5, W7, A7.
- **Bill To shows only where it differs from the customer.** **Rationale:** about 99% of customers pay for themselves, so an always-on Bill To is noise. **Rejected:** always showing "Bill To: This customer". *Basis:* Bill To review, 2026-11-04.
- **Invoiced means locked; Reverse and invoice again is the only correction, and Reverse works as today.** The invoice is removed, AccountingHub keeps the reversal record, QuickBooks deletes its copy and receives the re-issued invoice, which keeps the same number. **Rationale:** an issued invoice is never edited, and the customer's PO still matches the number. **Rejected:** editing the Bill To on an issued invoice; a guided change wizard. *Basis:* A2 (2026-10-28); owning PM, 2026-11-04; `d-credit-separate-document` (decided 2026-01-15).
- **Deposits lock the Bill To.** A deposit belongs to the Bill To it was taken under and never moves between customers. The refusal names the amount and payer and opens the payer's Deposits tab. A payment may use only deposits and credits held by the paying customer. **Rejected:** moving a deposit to the new Bill To. *Basis:* A4; owning PM, 2026-11-04; tech review 2026-11-06.
- **A saved default Bill To, one hop, applied at creation only.** Set in New Customer and Edit Customer; applied silently when a work order or part sale is created and shown on its Customer card. **Rationale:** the parent-pays case needs no per-job step. **Rejected:** a Bill To field in New Work Order and New Part Sale. *Basis:* A8, N1 (2026-10-29), A1 approved 2026-11-05, owning PM 2026-11-05.
- **The authorizer list adds the Bill To's contacts when the Bill To differs.** **Rationale:** the payer can approve the work it pays for. *Basis:* owning PM, 2026-11-06.
- **"Customer" block in the address row, only when the Bill To differs.** The address row reads Customer, Bill To, then Remit Payment To on the right; the Customer block names the customer and its address, satisfying the California and Florida customer-naming rules (Bus. & Prof. Code 9880.1(f); Fla. Stat. 559.903(1)). Labelled "Customer", the word ShopView already uses for this person on every work order and part sale. A document whose customer pays for itself is unchanged, and legacy documents are add-only. Remit Payment To never moves; when Ship To arrives and all four blocks are needed, Ship To is the banner. **Rejected:** a full-width Customer band under the address row (the design review wanted the customer as a proper block, top left); moving Remit Payment To to a banner (waits until shops can edit their own document templates). *Basis:* A6, D9; owning PM 2026-11-17 and 2026-11-19, from the design review; `d-reversal-invoice-header-addresses` (decided 2026-08-14), distinguished: the Customer block renders only when the roles differ.
- **Counter Sale is never the Bill To for another customer, and always bills itself by default.** *Basis:* D3.
- **The Bill To's Credit Hold blocks invoicing, checked on the server; its credit limit warns but never blocks.** *Basis:* D4, W2.
- **A payment settles only invoices its own customer owes.** Enforced for new payments only; existing applications are left as they are. *Basis:* E2 and its product-owner caveat.
- **A credit issued from an invoice reduces the revenue of that invoice's customer, not the Bill To's.** Applies to invoices created after release; older credits keep today's attribution so no existing figure moves. *Basis:* product owner rules of 2026-10-02 (revenue); tech review 2026-11-06.
- **The asset's Work Orders tab shows its whole history at the current location by default, with a Customer filter matching the customer or the Bill To.** **Rationale:** a customer wants an asset's history filtered to "work done by company x, y, and/or z". *Basis:* owning PM, 2026-11-06.
- **The Public API is additive.** Creating an invoice through it stays switched off, as today; its Credit Hold and Customer PO checks read the Bill To, as the app does. *Basis:* D4, D5, D10.
- **Change Customer never makes a self-billed document bill the old customer.** An invoiced document has no Change Customer, as today; after Reverse and Change Customer, invoicing again bills the new customer's Bill To (S6-R1). **Rationale:** shops that never use Bill To keep today's correction path. *Basis:* tech review 2026-11-06.
- **AccountingHub receives the invoice under the Bill To, as QuickBooks does.** The invoice, its payments, deposits and credits sit on one customer. The event keeps its format; on an invoice billed to someone else, the customer it names is the Bill To. The tech plan confirms AccountingHub creates or finds the Bill To from that customer. **Rejected:** sending both customers so AccountingHub splits the receivable from revenue, which needs AccountingHub work and a timed release. ShopView's own reports still credit the work to the customer. *Basis:* owning PM, 2026-11-06.
- **Address 2 on demand ships with Bill To.** An empty Address 2 hides behind a + in New Customer and Edit Customer. **Rationale:** both changes touch the same customer windows, so they ship in one release. *Basis:* owning PM, 2026-11-05.
- **Known limitation: tax follows the customer.** A tax-exempt Bill To is still charged tax on a taxable customer's job. Tax-exempt settings are unused today, so nothing regresses. *Basis:* W4 caveat.
- **Permissions.** No new permission. Setting or removing a saved default Bill To needs 'Customers → Create & Edit' and 'View and Manage AP/AR Data' (the Credit Terms pattern). Changing a work order's Bill To needs 'Work orders → Create & Edit'; a part sale's needs 'Part sales → Create & Edit' or 'Work orders → Create & Edit' (the Change Customer permission). Anyone who can view the customer or work order sees the Bill To. *Basis:* `d-inherit-nearest-permission` (decided 2026-08-17); `d-permissions-page-scoped-simplicity` (decided 2026-09-01).

## 5. Terminology

- **Customer** → the customer the work is for: owns the truck, history, pricing and revenue. Called the "service customer" where both roles are named.
- **Bill To** → the customer who owes the invoice. Equals the customer unless someone else is picked.
- **Saved default Bill To** → a customer-level setting ("Bill Invoices To") that sets the Bill To of new work orders and part sales for that customer. Never changes existing ones.
- **Counter Sale** → the system customer walk-ins are invoiced to. A normal customer in this PRD, never a Bill To for others.
- **Open / Invoiced** → Open means Estimate, Approved, In Progress, Ready for Review, Complete or Declined. Invoiced means Invoiced or Paid.
- **Reverse** → ShopView's existing action that removes an invoice and puts the work order back to Complete.
- **Vocabulary.** This PRD uses the frontend vocabulary, *customer* and *location*, which map to *company* and *workplace* in the backend.

## 6. Assumptions

- About 1% of customers have someone else pay; every surface is sized so the other 99% see nothing new on their documents.
- Staff pick a Bill To at a desk, before invoicing, with the work order or part sale already open.

## 7. Requirements

### Story 1: Saved default Bill To on the customer page

As an office manager, I want to see and set who a customer's invoices go to by default, so that every new job for that customer bills the payer.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 1: Set a customer's default Bill To)

**Jira:** SV-12303 <https://shopview.atlassian.net/browse/SV-12303>

**Form factor:** Desktop only by rule: this is a customer settings surface.

**Prerequisites:**

- The user can view the customer.
- To set or change the default: 'Customers → Create & Edit' and 'View and Manage AP/AR Data'.

**Requirements:**

- **S1-R1:** When a default other than the customer itself is saved, the customer page left card shows "Bill Invoices To" with the payer's name.
- **S1-R2:** Users who may set the default see "Change" on its own line under the name, on a computer and on a phone; it opens the "Bill Invoices To" window.
- **S1-R3:** The window shows the help line "New work orders and part sales for \[customer\] will be billed to this customer. Existing ones don't change."
- **S1-R4:** The window has a searchable "Bill Invoices To" field and "Cancel" and "Save" buttons.
- **S1-R5:** The field's first option is "\[customer\] (this customer)"; picking it and saving clears the default.
- **S1-R6:** Saving applies only to work orders and part sales created afterwards.
- **S1-R7:** When at least one customer has this customer as its default, the card shows a "Pays for" counter beside Contacts and Assets, with the count.
- **S1-R8:** The counter's tooltip reads "Customers billed to this customer by default".
- **S1-R9:** Clicking the counter opens a window titled "\[customer\] pays for", listing each customer A to Z as a link to its page; a long list scrolls inside the window.
- **S1-R10:** The window shows the line "These customers bill new work orders and part sales to \[customer\] by default." and a "Close" button.

**Negative Cases:**

- **S1-N1:** A customer that bills itself shows no "Bill Invoices To" line and no way to set one on the card; the default is set in New Customer or Edit Customer (Story 2).
- **S1-N2:** Without 'Customers → Create & Edit' or 'View and Manage AP/AR Data', "Change" is hidden; the line still shows.
- **S1-N3:** On Counter Sale, "Change" is hidden.
- **S1-N4:** The "Pays for" counter is hidden when the count is 0.
- **S1-N5:** Counter Sale never appears in the field's options.

**Edge Cases:**

- **S1-E1:** One hop only: if the payer has its own default, new work orders still bill the payer, not the payer's default.

**Error Handling:**

- If saving fails, the app's standard error toast shows and the window stays open.
- If the "Pays for" list cannot load, the app's standard error toast shows and the window closes.
- Saving a default on Counter Sale is refused with "Counter Sale always bills itself."
- Picking Counter Sale as a default is refused with "Counter Sale can't be the Bill To for another customer."

### Story 2: Bill Invoices To in New Customer and Edit Customer

As an office manager, I want to set the default Bill To where I set every other customer setting, so that I have one place to look.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 1: Set a customer's default Bill To)

**Jira:** SV-12304 <https://shopview.atlassian.net/browse/SV-12304>

**Form factor:** Desktop only by rule: this is a customer settings window.

**Prerequisites:**

- 'Customers → Create & Edit' and 'View and Manage AP/AR Data'.

**Requirements:**

- **S2-R1:** New Customer and Edit Customer show a searchable "Bill Invoices To" field, reading "This customer" until another customer is picked.
- **S2-R2:** The field sits after Credit Limit and before Sales Representative, when those fields are present (context: SV-11638 and SV-10890 ship separately from Bill To).
- **S2-R3:** Edit Customer shows the help line "New work orders and part sales bill to this customer. Existing ones don't change." under the field.
- **S2-R4:** In New Customer, the first option reads "\[name typed so far\] (this customer)", or "New customer (this customer)" before a name is typed.
- **S2-R5:** The pick saves together with the window's Save; if any part fails, nothing is saved and no customer is created.
- **S2-R6:** An empty Address 2 is hidden; a + button beside Address 1 (tooltip "Add Address 2") shows it.
- **S2-R7:** A shown Address 2 has an x button (tooltip "Remove Address 2") that clears and hides it; nothing is saved until Save.
- **S2-R8:** A customer whose Address 2 holds a value opens with Address 2 showing, even when Address 1 is empty.

**Negative Cases:**

- **S2-N1:** Without 'View and Manage AP/AR Data', the field is hidden and the window closes up around it.
- **S2-N2:** New Customer shows no help line under the field.
- **S2-N3:** On Counter Sale, Edit Customer shows no "Bill Invoices To" field.

**Error Handling:**

- Same refusals and messages as Story 1.

### Story 3: Bill To on the work order and part sale Customer card

As a service writer, I want to pick who pays for this job on the Customer card, so that the invoice goes to the payer while the work stays with the truck's owner.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 2: Bill a work order or part sale to someone else)

**Jira:** SV-12305 <https://shopview.atlassian.net/browse/SV-12305>

**Form factor:** Mobile-optimized: the same Customer card on phones; the field is a standard searchable select with no hover-only control.

**Prerequisites:**

- The work order or part sale is Open.
- Work order: 'Work orders → Create & Edit'. Part sale: 'Part sales → Create & Edit' or 'Work orders → Create & Edit'.

**Requirements:**

- **S3-R1:** The card's expanded section shows a "Bill To" field under Authorizer.
- **S3-R2:** The field reads "This customer" when the customer pays for itself, otherwise the Bill To's name.
- **S3-R3:** Typing searches every customer in the organization except Counter Sale, A to Z, showing the first 50 matches; the first option is always "\[customer\] (this customer)". The current Bill To sits in its A to Z place; when it is not among the first 50 matches, it is listed second so the field can show its name.
- **S3-R4:** With no match, the list shows only the "(this customer)" option.
- **S3-R5:** Picking a customer saves the Bill To immediately; picking "(this customer)" makes the customer pay for itself.
- **S3-R6:** A new work order or part sale starts billed to the customer's saved default, if any, else the customer itself.
- **S3-R7:** Splitting a work order or part sale, or reopening a paid work order onto a new one, copies its Bill To to the new one.
- **S3-R8:** New Work Order and New Part Sale show no Bill To.
- **S3-R9:** On a Counter Sale work order or part sale, any customer except Counter Sale can be picked as Bill To.
- **S3-R10:** A Bill To name too long for the field ends in "...", and the full name shows on hover or tap.

**Negative Cases:**

- **S3-N1:** Users without the permission see the field only when someone else pays, read-only.
- **S3-N2:** In history mode the field is read-only, shown only when someone else pays, with no lock message.
- **S3-N3:** Invoiced or holding deposits: see Story 5.

**Error Handling:**

- Picking Counter Sale through any path is refused with "Counter Sale can't be the Bill To for another customer."
- If the save fails, the app's standard error toast shows and the field keeps its previous value.
- If a search fails, the app's standard error toast shows and the list keeps its previous options.

### Story 4: Authorizer list when someone else pays

As a service writer, I want the payer's contacts in the Authorizer list, so that the payer can approve the work it pays for.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 2: Bill a work order or part sale to someone else)

**Jira:** SV-12306 <https://shopview.atlassian.net/browse/SV-12306>

**Form factor:** Mobile-optimized: the same Customer card on phones.

**Prerequisites:**

- The Bill To differs from the customer.
- The user can change the authorizer, as today.

**Requirements:**

- **S4-R1:** The Authorizer list shows "No authorizer", then the customer's authorizer contacts, then the Bill To's.
- **S4-R2:** Each contact shows its customer's name on a second line.
- **S4-R3:** A contact of the current Bill To can be saved as Authorizer and prints as the authorizer on documents.
- **S4-R4:** Changing the Bill To clears an Authorizer who is a contact of the previous Bill To, with no message.
- **S4-R5:** Change Customer clears the Authorizer, as today, including a contact of a Bill To that stays.

**Negative Cases:**

- **S4-N1:** When the customer pays for itself, the list is exactly today's, with no second line.
- **S4-N2:** An Authorizer from the customer stays when the Bill To changes.
- **S4-N3:** A contact of any other customer is refused, as today.

### Story 5: Locked Bill To: invoiced and deposits

As a service writer, I want to know why I can't change the Bill To and where to fix it, so that I can correct it without support.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 3: When the Bill To is blocked)

**Jira:** SV-12307 <https://shopview.atlassian.net/browse/SV-12307>

**Form factor:** Mobile-optimized: tap does what click does; no hover-only message.

**Prerequisites:**

- The work order or part sale is Invoiced, or holds deposits not reversed.

**Requirements:**

- **S5-R1:** When Invoiced, the Bill To field is read-only with M4 as its tooltip. When the Bill To name ends in "..." (S3-R10), the tooltip shows the full name first, then M4 on the next line.

  **S5-R1a:** While Invoiced, the field shows the invoice's Bill To. An invoice that bills the work order's former customer shows that customer's name, never "This customer". After Reverse, it shows the work order's Bill To.
- **S5-R2:** Clicking or tapping the Invoiced field shows M4 as an error toast with a "Go To Invoice" button.
- **S5-R3:** "Go To Invoice" opens the work order's or part sale's Finance tab; it never reverses anything.
- **S5-R4:** While deposits are held on an Open document, the field is read-only with M1 as its tooltip.
- **S5-R5:** Clicking or tapping that field shows M1 as an error toast with an "Open Deposits" button. The whole message stays inside the toast; a long word wraps onto the next line.
- **S5-R6:** "Open Deposits" opens the Deposits tab of the customer holding the largest share of the deposits. On a tie, it opens the first of those customers A to Z.
- **S5-R7:** M1 names the total not reversed and the customer it was taken from, or "\[N\] customers" when there are several.
- **S5-R8:** After the invoice is reversed, or all deposits are reversed, the field unlocks.

**Negative Cases:**

- **S5-N1:** Unless the user has both 'Invoicing & payments → View' and 'See Financial Data', the M4 toast shows with no button.
- **S5-N2:** Unless the user has both 'View and Manage AP/AR Data' and 'Customers → View', the M1 toast shows with no button.
- **S5-N3:** Users who cannot change the Bill To get M1 or M4 as an error toast on click or tap, with no button.

**Edge Cases:**

- **S5-E1:** If the document is invoiced while the page is open, a change is refused with M4 and the field refreshes to its locked state.
- **S5-E2:** If a deposit is taken while the page is open, a change is refused with M1 and its button, and the field refreshes.
- **S5-E3:** When the document is both Invoiced and holds deposits, M4 shows.

### Story 6: Change Customer with a Bill To

As a service writer, I want Change Customer to do the obvious thing with the Bill To, so that I don't have to re-pick the payer.

**Design:** No screen change.

**Jira:** SV-12308 <https://shopview.atlassian.net/browse/SV-12308>

**Form factor:** Mobile-optimized: no new controls.

**Prerequisites:**

- Change Customer is available, as today.

**Requirements:**

- **S6-R1:** If the Bill To was the old customer or the old customer's saved default, it follows to the new customer's saved default, else the new customer.
- **S6-R2:** A Bill To picked on purpose stays after Change Customer.
- **S6-R3:** The existing deposit block on Change Customer applies only when the change would change the Bill To. While a deposit is held, Change Customer is also refused when the new customer is internal, even if the Bill To stays the same, because the work order would stop being billable.

**Negative Cases:**

- **S6-N1:** An invoiced document has no Change Customer, as today; staff reverse the invoice first. An issued invoice never changes: it keeps its Bill To. Invoicing again after Reverse bills the work order's Bill To. After Reverse, Change Customer follows S6-R1 as on any open document.

**Edge Cases:**

- **S6-E1:** If the picked Bill To is the new customer, the document becomes self-billed.

### Story 7: Invoicing to the Bill To

As an office manager, I want the invoice to use the payer's terms, credit and PO rules, so that what I collect matches what the payer agreed.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 3: When the Bill To is blocked)

**Jira:** SV-12309 <https://shopview.atlassian.net/browse/SV-12309>

**Form factor:** Mobile-optimized: the banner and the Create Invoice action keep today's phone layout.

**Prerequisites:**

- The work order or part sale is Open and the user can create invoices, as today.

**Requirements:**

- **S7-R1:** The invoice's Bill To block prints the Bill To's name, address and phone, saved on the invoice when it is created. The legacy design's Bill To block prints the same lines as today, with no phone.
- **S7-R1a:** Every invoice created after release saves its Bill To phone, including an invoice a customer pays for itself. Invoices created before release keep printing the customer's current phone.
- **S7-R2:** The Bill To's credit term, saved on the invoice, sets the due date.
- **S7-R3:** Pricing, tax, discounts, fees and shop supplies are the customer's; changing the Bill To never changes the total.
- **S7-R4:** The Bill To's "PO is required" applies to Customer PO: with it set and Customer PO empty, the invoice is refused with "Customer PO is required.", as today for the customer.
- **S7-R5:** The work order's "Over limit" badge (S7-R11) measures the Bill To's limit against everything the Bill To owes; it never blocks. No new warning appears at invoice creation.
- **S7-R5a:** New Work Order's over-limit and Credit Hold prompts check the customer's saved default Bill To when one is set, else the customer. When they check the saved default Bill To, they name it (N1, N2); otherwise they read as today.
- **S7-R6:** If the Bill To is on Credit Hold, the Credit Hold banner reads M2 with a "Change Bill To" button (work orders: where today's Credit Hold banner shows, under the tab bar, above the lines or the document; part sales: Finance tab).
- **S7-R7:** "Change Bill To" opens and focuses the Customer card's Bill To field; on a phone it first opens the work order details.
- **S7-R8:** The Create Invoice action is disabled with M2 as its tooltip.
- **S7-R9:** If Create Invoice is reached anyway or the server refuses it, M2 shows as an error toast with a "Change Bill To" button, and no invoice is created.
- **S7-R10:** The server refuses an invoice for a Bill To on Credit Hold with M2, however the Credit Hold term is capitalized.
- **S7-R11:** The Credit Hold and Over Limit badges of a work order or part sale describe the Bill To.

**Negative Cases:**

- **S7-N1:** The customer's own Credit Hold does not block when someone else is billed.
- **S7-N2:** When the customer pays for itself, Credit Hold reads and blocks exactly as today ("This customer is on Credit Hold!", "Cannot invoice this customer. Customer is on Credit Hold").
- **S7-N3:** Without permission to change the Bill To, M2 shows with no button.
- **S7-N4:** Once invoiced, no Credit Hold banner shows, as today.

**Edge Cases:**

- **S7-E1:** Later changes to the Bill To's name, address or terms never change an existing invoice.

### Story 8: Customer, Bill To and Remit Payment To on invoices and estimates

As a payer's accounts clerk, I want the document to say whose truck the work was for, so that I can match it to my records.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 4: Address blocks on invoices and estimates)

**Jira:** SV-12310 <https://shopview.atlassian.net/browse/SV-12310>

**Form factor:** Desktop only by rule: printed and PDF documents.

**Prerequisites:**

- The Customer block: the document's Bill To differs from its customer.
- The "Remit Payment To" heading (S8-R7): every legacy document and batch invoice.

**Requirements:**

- **S8-R1:** The address row prints at most three blocks, in this order: Customer, Bill To, Ship To, Remit Payment To. Remit Payment To is always the rightmost block and never moves.
- **S8-R2:** When the Bill To differs from the customer, the first block is headed "Customer" and prints the customer's name and own address. The next block is headed "Bill To" and prints the Bill To (S7-R1).
- **S8-R3:** The Customer block prints the address line by line in the same format as the Bill To block: street, Address 2 when filled, then city, province or state and the postal or ZIP code. Missing parts drop out. With no address on file, it prints the name alone.
- **S8-R3a:** In every address-row block (S8-R1), on both designs, the province or state and the postal or ZIP code stay together on one line; a long address wraps before them, never inside them. The shop's own address at the top of the document is unchanged.
- **S8-R4:** The Customer block prints no phone and never repeats the unit, year, make or model; the asset table below prints them.
- **S8-R5:** Modern design: each block is its own white box with rounded corners and a thin gray border, side by side in one row. Remit Payment To prints only when the location’s Remit To is another location or a custom address, or when the Bill To is billed through IBS, as today. A location set to "To this address" prints no box.
- **S8-R6:** Legacy design: the Customer block prints top left, the Bill To in the middle and Remit Payment To on the right. Remit Payment To always prints, filled with the shop's own details when no Remit To is set, as today. On legacy documents and the batch invoice, when the row has three blocks, the middle block's text is centered; the left block stays left aligned and Remit Payment To stays right aligned.
- **S8-R7:** On every legacy document and batch invoice, the heading "Remit payment to" reads "Remit Payment To", whether or not a Bill To is used.
- **S8-R8:** The layout applies to the modern and legacy invoice and estimate, the part sale invoice and the batch invoice. The batch invoice shows Remit Payment To only when a Remit To is set.
- **S8-R9:** Ship To (a later release): when a document would need all four blocks, Ship To prints as a full-width banner under the row, on both designs, and Remit Payment To stays in the row. A Ship To whose address is the same as the Customer's or the Bill To's prints no block. In this release no document prints a Ship To.
- **S8-R10:** An invoice prints the customer name and address it was created with. A later change to that customer's name or address, or to the work order's customer, never changes an existing invoice (S7-E1). An estimate prints them as they are now.

**Negative Cases:**

- **S8-N1:** When the customer pays for itself, the address row is unchanged: a single "Bill To" block, and on the modern design the Bill To and Remit Payment To stay joined in one box with a divider, exactly as today.
- **S8-N2:** Invoices created before this release never print a Customer block.
- **S8-N3:** On the legacy design no existing block is moved, hidden or relabeled, apart from the heading in S8-R7.

### Story 9: Invoice email to the Bill To

As an office manager, I want the invoice email to go to the payer's billing contact, so that the right person gets the bill.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 5: Getting paid)

**Jira:** SV-12311 <https://shopview.atlassian.net/browse/SV-12311>

**Form factor:** Desktop only by rule: the send window is an office action.

**Prerequisites:**

- The invoice's Bill To differs from its customer.

**Requirements:**

- **S9-R1:** The send window lists the Bill To's contacts.
- **S9-R2:** It pre-ticks the Bill To's contact whose Department is Billing that has an email address, else its first contact A to Z by name that has one. If no contact has an email address, nothing is pre-ticked.
- **S9-R3:** Staff can tick other contacts and type addresses, as today.
- **S9-R4:** "For Customer" attachments behave as today: sent only when staff tick the box, which starts unticked.
- **S9-R5:** While the Bill To's contacts load, the window shows a loading state, never the customer's contacts.

**Negative Cases:**

- **S9-N1:** When the customer pays for itself, the list and the pre-ticked contact are exactly today's.
- **S9-N2:** This release adds no control for setting a contact's Department; only contacts that already carry Billing are found by the first rule.

### Story 10: Receivables follow the Bill To

As an office manager, I want what is owed, paid and deposited to sit on the payer's account, so that statements and collections are right.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 5: Getting paid)

**Jira:** SV-12312 <https://shopview.atlassian.net/browse/SV-12312>

**Form factor:** Desktop only by rule: customer finance tabs.

**Prerequisites:**

- An invoice or deposit exists on a document billed to someone else.

**Requirements:**

- **S10-R1:** The invoice's receivable posts to the Bill To's account, on its Invoices tab, AR Aging and statements.
- **S10-R2:** A deposit is taken on the account of whoever is the Bill To when it is recorded.
- **S10-R3:** A credit for returned parts on a part sale goes to the Bill To.
- **S10-R4:** A payment settles only invoices owed by the paying customer; one payment can cover several of its invoices across customers.
- **S10-R5:** The server refuses a payment applied to another customer's invoice with M3.
- **S10-R6:** The Bill To's Invoices tab shows a "Customer" column naming the customer the work was for, as saved on the invoice when it was created.
- **S10-R7:** The column is blank on rows billed to this customer for its own work.
- **S10-R8:** A credit issued from an invoice created after release sits on that invoice's Bill To account (S10-R3, S18-R5). Any report that counts credits counts it against the customer the work was for, as it counts the invoice. Invoices with no Bill To count as today.
- **S10-R9:** A payment can use only deposits and credits held by the paying customer; otherwise it is refused with M5. Payments recorded in AccountingHub and sent to ShopView are checked the same way, as today; a refused one goes back to AccountingHub as unavailable.

**Negative Cases:**

- **S10-N1:** The "Customer" column is hidden when no row on the tab, before any search, is billed for someone else.
- **S10-N2:** The customer's own Invoices tab does not list invoices billed to someone else, so they cannot be paid from its side.
- **S10-N3:** Payments and credits applied before this release are not re-checked.

**Error Handling:**

- M3 and M5 show as an error toast and no payment is recorded.

### Story 11: Reverse and invoice again

As an office manager, I want to fix a wrong Bill To by reversing and re-invoicing, so that the invoice and the books match.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 5: Getting paid, row "Reversing a paid invoice")

**Jira:** SV-12313 <https://shopview.atlassian.net/browse/SV-12313>

**Form factor:** Desktop only by rule: Reverse is a Finance tab action.

**Prerequisites:**

- The invoice has no payment, deposit or credit applied, as today.

**Requirements:**

- **S11-R1:** Reverse works exactly as today: the invoice is removed and the work order goes back to Complete.
- **S11-R2:** After Reverse, the Bill To field unlocks and can be changed.
- **S11-R3:** Invoicing again bills the current Bill To with its current terms and PO rules.
- **S11-R4:** The re-issued invoice keeps the same invoice number.
- **S11-R5:** Reverse on a paid or partly paid invoice opens the "Warning" window. When the invoice is billed to someone else it reads M6; otherwise it reads, as today, "This invoice has been paid, please delete payment before reversing."
- **S11-R5b:** On an Organization with AccountingHub live, AccountingHub’s message "This action is blocked because this transaction is linked to other accounting activity." shows instead of M6 or M7, as it does for every paid invoice today.
- **S11-R5a:** When the invoice is billed to someone else and only deposits are applied to it (no payment), the window reads M7 with "Open Payments" beside "Close"; "Open Payments" opens the Payments tab of the invoice's Bill To. Reversing that payment leaves the deposit on the Bill To's account. With a payment applied, it reads M6 (S11-R6). S11-R7 applies to both buttons.
- **S11-R6:** The window has an "Open Payments" button beside "Close". It opens the Payments tab of the invoice's Bill To, which is the customer itself when it pays for itself. The window shows its buttons in capitals, as it does today.
- **S11-R7:** Users without View and Manage AP/AR Data, or without Customers view, see the message and "Close" only.

**Negative Cases:**

- **S11-N1:** With anything applied, Reverse is refused as today; staff reverse payments or deposits first.

**Edge Cases:**

- **S11-E1:** A deposit taken under the wrong Bill To must be reversed and taken again under the new Bill To (M1 says so).

### Story 12: Deleting a customer that pays for others

As an office manager, I want to know which customers depend on a payer before deleting it, so that I don't break their billing.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 6: Deleting a customer that pays for others)

**Jira:** SV-12314 <https://shopview.atlassian.net/browse/SV-12314>

**Form factor:** Desktop only by rule: Edit Customer is a settings window.

**Prerequisites:**

- The user can delete customers, as today.

**Requirements:**

- **S12-R1:** Deleting a customer that is another customer's saved default is refused, opening a "Delete Customer" window.
- **S12-R2:** The window shows the refusal message and each dependent customer as a link to its page.
- **S12-R3:** The window has "Cancel" and "Remove As Default Bill To" buttons.
- **S12-R4:** "Remove As Default Bill To" asks to confirm, in a window titled "Remove as default Bill To" with "Cancel" and "Remove".
- **S12-R5:** Confirming clears the saved default on every dependent customer; open work orders keep their Bill To.
- **S12-R6:** The user then deletes the customer again.
- **S12-R7:** A customer that is the Bill To on any work order or part sale cannot be deleted, with today's message "Company with a work order cannot be deleted."
- **S12-R8:** Today's delete refusals come first; the "Delete Customer" window shows only when being another customer's default is the only reason.

**Negative Cases:**

- **S12-N1:** Without 'Customers → Create & Edit' and 'View and Manage AP/AR Data', "Remove As Default Bill To" is hidden.

**Error Handling:**

- If removing the defaults fails, the app's standard error toast shows and the confirmation stays open.

### Story 13: Work Order Log

As a manager, I want every Bill To change logged, so that I can see who changed who pays.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 2: Bill a work order or part sale to someone else)

**Jira:** SV-12315 <https://shopview.atlassian.net/browse/SV-12315>

**Form factor:** Desktop only by rule: the log is a detailed history view.

**Prerequisites:**

- 'View History Logs', as today.

**Requirements:**

- **S13-R1:** Each Bill To change adds a "Bill To changed" entry on the work order or part sale log.
- **S13-R2:** The entry shows "Bill To" with the old and new customer, each as a link.
- **S13-R3:** A Change Customer that moves the Bill To other than simply with the customer adds the same entry.

**Negative Cases:**

- **S13-N1:** A plain Change Customer on a self-billed document adds only today's customer change entry.
- **S13-N2:** Without 'Customers → View', the names show without links.

### Story 14: Asset Work Orders tab: whole history and Customer filter

As a fleet manager, I want an asset's work orders across every owner and payer, filterable by customer, so that I can see work done for company x, y and z.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 7: Asset Work Orders tab)

**Jira:** SV-12316 <https://shopview.atlassian.net/browse/SV-12316>

**Form factor:** Desktop only by rule: a detailed list view.

**Prerequisites:**

- The user can view the asset's work orders, as today.

**Requirements:**

- **S14-R1:** The tab lists every service work order on the asset at the current location, for every customer, in today's sort.
- **S14-R2:** A "Customer" filter chip sits beside Status, defaulting to "All customers".
- **S14-R3:** Its options are every customer on the asset's work orders, as customer or Bill To, A to Z.
- **S14-R4:** The filter is multi-select; a work order matches when a picked customer is its customer or its Bill To.
- **S14-R5:** With more than 8 options, the chip offers search ("Search customers").
- **S14-R6:** A "Bill To" column shows when any work order in the list, not only those loaded so far, bills someone else; it is blank on self-billed rows.
- **S14-R7:** The Customer filter resets when another asset is opened.

**Negative Cases:**

- **S14-N1:** When the Status filter includes Imported, the Customer filter is disabled and cleared.

**Error Handling:**

- If the Customer filter's options cannot load, the app's standard error toast shows and the chip offers only "All customers".

### Story 15: Internal and No Charge work orders

As a service writer, I want internal and no-charge work orders to have no Bill To, so that nothing is owed by anyone.

**Design:** No screen change.

**Jira:** SV-12317 <https://shopview.atlassian.net/browse/SV-12317>

**Form factor:** Mobile-optimized: no new controls.

**Dependency:** applies when Internal Work Orders (SV-11665) ships; rules from its PRD (Confluence 942243841). If Internal Work Orders is in when Bill To is built, this story ships with Bill To. If not, it is deferred to ship with Internal Work Orders or right after it, and Bill To ships without it.

**Requirements:**

- **S15-R1:** Internal and No Charge work orders have no Bill To; the field is hidden.
- **S15-R2:** Converting to No Charge, or changing to an internal customer, resets the Bill To to the customer.
- **S15-R3:** Converting back to billable starts from the customer's saved default, else the customer.
- **S15-R4:** An internal customer is never offered or accepted as a Bill To.
- **S15-R5:** The customer alone decides whether a work order is internal; the Bill To never does.
- **S15-R6:** Making a customer internal is refused with I1 while it is another customer's saved default Bill To, or the Bill To on an open work order or open part sale. Being the Bill To only on invoiced work orders does not block it; each invoice keeps its Bill To.

**Negative Cases:**

- **S15-N1:** Until SV-11665 ships, every work order is billable and these rules have nothing to act on.

### Story 16: Customer portal

As a payer's contact, I want to see and pay the invoices billed to me, so that I can settle them online.

**Design:** <https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd> (Bill To design file, page 5: Getting paid; the portal is not shot)

**Jira:** SV-12318 <https://shopview.atlassian.net/browse/SV-12318>

**Form factor:** Mobile-optimized: the portal's existing responsive pages; no new controls.

**Trigger:** When an invoice billed to someone else is created in Story 7: Invoicing to the Bill To (S7-R1).

**Release dependency:** the customer portal app ships S16-R1 to S16-R6, and runs ShopView's deposit check before it charges a card for a deposit link, showing the G3 message verbatim. ShopView also refuses to record such a deposit with G3.

**Prerequisites:**

- The shop uses the customer portal.

**Requirements:**

- **S16-R1:** The Bill To's portal contacts see the invoice and can pay it.
- **S16-R2:** The customer's portal contacts see the invoice read-only, with "Billed to \[Bill To\]" where Pay would be.
- **S16-R2a:** On a deposit, the customer's portal contacts see the amount, date, method and status. On the portal invoice no one sees a deposit's reference number or memo; portal admins see both on the deposit's own page.
- **S16-R3:** The "invoice created" email goes to the Bill To's portal contacts only. A Bill To with no portal contacts gets no invoice email, as for any customer today.
- **S16-R4:** Paying several invoices at once includes only invoices the viewer's customer owes, including invoices for different customers billed to it.
- **S16-R5:** The Bill To's contacts see only invoices that name their customer, not the customer's other jobs or assets.
- **S16-R6:** A deposit link remembers the Bill To the work order had when staff created it.
- **S16-R7:** If who owes the work order has changed since (while Invoiced, the invoice's Bill To; otherwise the work order's Bill To), paying the link is refused with G3 before any card is charged; no deposit is recorded.

**Negative Cases:**

- **S16-N1:** When the customer pays for itself, the portal is unchanged.

**Edge Cases:**

- **S16-E1:** If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, so the customer gets no deposit emails, as today. No "payment received" email is sent. The platform fee is kept, as on every refund. A card that can only be refunded in person (such as a Canadian Interac card on the reader) leaves the deposit shown as refundable in the shop's Payments list.
- **S16-E2:** A deposit taken on a card reader is charged first and refunded as in S16-E1 if the Bill To changed. A check before the charge is captured is a follow-up.
- **S16-E3:** If the portal cannot reach ShopView for the check in S16-R7, the deposit is refused with G4 and no card is charged.

### Story 17: QuickBooks sync

As an owner, I want QuickBooks to show the invoice under the payer, so that QuickBooks receivables match ShopView.

**Design:** No screen change.

**Jira:** SV-12319 <https://shopview.atlassian.net/browse/SV-12319>

**Form factor:** Desktop only by rule: no screen.

**Trigger:** When an invoice is created in Story 7: Invoicing to the Bill To (S7-R1), or reversed and re-issued in Story 11: Reverse and invoice again (S11-R1, S11-R4).

**Release dependency:** tested in an Intuit sandbox company before release.

**Prerequisites:**

- The QuickBooks Online integration is connected.

**Requirements:**

- **S17-R1:** The invoice is sent to QuickBooks with the Bill To as its customer.
- **S17-R2:** A customer already linked to a QuickBooks customer always syncs to that one, whatever either is named.
- **S17-R3:** A customer with no link is matched to the QuickBooks customer with exactly the same name, and linked to it.
- **S17-R4:** If that QuickBooks customer is already linked to another ShopView customer, an invoice billed to someone else is not sent and appears on the Unexported report with Q1.
- **S17-R4a:** Every other document sent to QuickBooks for that customer (an invoice billed to its own customer, payments other than S17-R4b, deposits, credits, refunds) syncs exactly as today. Changing that for every document is a separate change (SV-13226).

  **S17-R4b:** A payment on an invoice held by S17-R4 is not sent either. It waits on the Unexported report with that invoice, its reason reading Q2, and is sent once the invoice is. A payment that also pays other invoices waits as a whole. If the invoice is marked as exported instead of being sent, the payment is not sent on its own; it stays on the Unexported report for staff to export or mark as exported, its reason reading Q3.
- **S17-R5:** Reverse deletes the QuickBooks invoice, and the re-issued invoice is sent as new, as today.

**Negative Cases:**

- **S17-N1:** If QuickBooks is not connected, nothing is sent and invoicing works as without the integration.
- **S17-N2:** Invoices created before this release are not re-sent.

**Error Handling:**

- A failed sync follows today's failure path (the Unexported report).

### Story 18: AccountingHub

As an owner, I want AccountingHub to show the invoice on the customer who owes it, so that it matches QuickBooks and the payments against it.

**Design:** No screen change.

**Jira:** SV-12320 <https://shopview.atlassian.net/browse/SV-12320>

**Form factor:** Desktop only by rule: no screen in ShopView.

**Trigger:** When an invoice is created in Story 7: Invoicing to the Bill To (S7-R1), or reversed in Story 11: Reverse and invoice again (S11-R1).

**Requirements:**

- **S18-R1:** The invoice reaches AccountingHub with the Bill To as its customer.
- **S18-R2:** What AccountingHub receives keeps its current format; on an invoice billed to someone else, the customer it names is the Bill To. The tech plan confirms AccountingHub creates or finds the Bill To from that customer.
- **S18-R3:** AccountingHub AR, aging and balances therefore group by the Bill To.
- **S18-R4:** Reverse keeps the reversal record in AccountingHub and the re-issued invoice arrives as a new event, as today.
- **S18-R5:** Payments, deposits and credits arrive under the Bill To's account.

**Negative Cases:**

- **S18-N1:** When the customer pays for itself, AccountingHub receives what it receives today.

### Story 19: IBS, invoice export and Public API

As an owner, I want IBS, the invoice export and our API users to see the payer correctly, so that downstream systems stay right.

**Design:** No screen change.

**Jira:** SV-12321 <https://shopview.atlassian.net/browse/SV-12321>

**Form factor:** Desktop only by rule: exports and integrations.

**Trigger:** When an invoice is created in Story 7: Invoicing to the Bill To (S7-R1).

**Requirements:**

- **S19-R1:** IBS uses the Bill To's IBS account: its remit-to, approval and batch.
- **S19-R1a:** An estimate prints the current Bill To's IBS remit-to, matching the invoice it will become.
- **S19-R2:** The Bill To's IBS number is saved on the invoice when it is created, blank when the Bill To has none.
- **S19-R3:** The remit-to, the "(IBS#: \[number\])" after the Bill To's name and the IBS batch read the saved number.
- **S19-R4:** If the Bill To has no IBS account, the invoice does not go through IBS, even if the customer has one.
- **S19-R5:** In the invoice CSV export, "Customer" is the Bill To's current name and "Terms" is the term saved on the invoice.
- **S19-R6:** The export's last column, "Service Customer", names the customer the work was for when someone else is billed, using the name saved on the invoice, as the Invoices tab does (S10-R6).
- **S19-R7:** The Public API adds the Bill To to work orders and invoices. The customer fields keep identifying the customer the work was for; the invoice's existing "bill\_to" block names the Bill To, as the printed invoice does. The per-customer invoice list stays by the customer the work was for; a payer's invoices are listed with the Bill To filter (S19-R8).
- **S19-R8:** The Public API work order and invoice lists accept an optional Bill To filter; a malformed id returns an error.
- **S19-R9:** The Public API changelog announces the addition.
- **S19-R10:** Creating an invoice through the Public API stays switched off, as today. When it is switched on, it refuses a Bill To on Credit Hold, as the app does.

**Negative Cases:**

- **S19-N1:** "Service Customer" is blank when the invoice bills its own customer.
- **S19-N2:** Invoices created before this release export exactly as before.
- **S19-N3:** The Public API cannot set a Bill To or read a saved default.
- **S19-N4:** A later change to the Bill To's IBS account never changes an existing invoice; invoices created before this release read the current account.

## 8. User Feedback Summary

Error toasts with a button fade after 10 seconds. Server refusals without a button show as the app's standard error toast, captioned "Please try to resolve this.", and fade after 3 seconds. The locked Bill To field's toasts (M1, M4) show their action button and "Close"; a user without the button's permissions sees "Close" only. Both fade after 10 seconds. Buttons and column headers are listed as they render (Title Case).

| Id | Trigger | Message | Behavior |
| --- | --- | --- | --- |
| M1 | Change the Bill To while one deposit is held | "This work order has a \[$amount\] deposit from \[customer\]. Reverse it, change the Bill To, then take the deposit again under the new Bill To." | Field tooltip; on click, error toast with "Open Deposits" |
| M1 | Same, several deposits | "This work order has \[$total\] in deposits from \[customer\]. Reverse them, change the Bill To, then take the deposits again under the new Bill To." | Same as above |
| M1 | Deposits from more than one customer | \[customer\] reads "\[N\] customers" | Same as above |
| M1 | On a part sale | "work order" reads "part sale" | Same as above |
| M2 | Create Invoice when the Bill To is on Credit Hold | "Cannot invoice. The Bill To customer, \[Bill To\], is on Credit Hold" | Banner with "Change Bill To"; Create Invoice tooltip; error toast with "Change Bill To" |
| M3 | Payment applied to another customer's invoice | "This payment can only be applied to invoices billed to \[customer\]." | Standard error toast |
| M5 | Payment uses a deposit or credit held by another customer | "This payment can only use deposits and credits held by \[customer\]." | Standard error toast |
| M4 | Change the Bill To on an Invoiced document | "Invoiced. Reverse the invoice to change who's billed." | Field tooltip; on click, error toast with "Go To Invoice" |
| M6 | Reverse a paid or partly paid invoice billed to someone else | "This invoice has been paid by \[Bill To\]. Delete the payment before reversing." | "Warning" window with "Open Payments" and "Close" |
| M7 | Reverse an invoice billed to someone else that has only deposits applied | "This invoice has a deposit from \[Bill To\] applied. Reverse the payment that applied it before reversing." | "Warning" window with "Open Payments" and "Close" |
| I1 | Make a customer internal while it is a Bill To (S15-R6) | "\[Name\] is the Bill To for other customers or for open work orders or part sales. Remove it as their Bill To before making it internal." | Standard error toast; the customer is not saved |
| D3 | Counter Sale picked as a Bill To or default | "Counter Sale can't be the Bill To for another customer." | Standard error toast |
| D3 | A default saved on Counter Sale | "Counter Sale always bills itself." | Standard error toast |
| D8 | Delete a customer that is someone's default | Three or fewer: "This customer is the default Bill To for \[names, comma separated\]. Remove it from \[that customer / those customers\] first." The names are A to Z by customer name, the same order as the window's links.More than three: "This customer is the default Bill To for \[first three names, comma separated\] and \[N\] more. Remove it from those customers first." The three named are the first three A to Z by customer name, the same order as the window's links. \[N\] is the number not named. Example: "This customer is the default Bill To for A, B, C and 77 more. Remove it from those customers first." | "Delete Customer" window with links, "Cancel", "Remove As Default Bill To" |
| D8 | Confirm removal | "Remove \[customer\] as the default Bill To for \[N\] \[customer / customers\]? Open work orders keep their Bill To." | Confirmation with "Cancel", "Remove" |
| S12-R7 | Delete a customer that is a Bill To on any work order | "Company with a work order cannot be deleted." | Standard error toast (today's message) |
| Help | "Bill Invoices To" window | "New work orders and part sales for \[customer\] will be billed to this customer. Existing ones don't change." | Static line |
| Help | Edit Customer field | "New work orders and part sales bill to this customer. Existing ones don't change." | Static line |
| Pays for | Counter tooltip / window | "Customers billed to this customer by default" / "\[customer\] pays for" / "These customers bill new work orders and part sales to \[customer\] by default." | Tooltip; window with "Close" |
| Portal | Customer's contact views an invoice billed to someone else | "Billed to \[Bill To\]" | In place of Pay |
| Q1 | QuickBooks: same-name customer linked to another ShopView customer | "QuickBooks customer \[name\] is already linked to another ShopView customer." | Unexported report reason; invoice not sent |
| Q2 | QuickBooks: a payment waiting for an invoice held by Q1 | "Waiting for invoice \[number\] to be sent to QuickBooks. It is sent once that invoice is." | Unexported report reason; payment not sent |
| Q3 | QuickBooks: a payment waiting for an invoice that was then marked as exported | "Invoice \[number\] was marked as exported, so this payment is not sent automatically. Export it or mark it as exported." | Unexported report reason; payment not sent |
| N1 | New Work Order for a customer whose saved default Bill To is on Credit Hold | "Are you sure you want to open a new work order? The Bill To customer, \[Bill To\], is on Credit Hold and the work order will not be able to be invoiced." | Confirmation window, as today |
| N2 | New Work Order for a customer whose saved default Bill To is over its credit limit | "Are you sure you want to open a new work order? The Bill To customer, \[Bill To\], is over their credit limit." | Confirmation window, as today |
| G3 | Customer portal: a deposit link is paid after the work order's Bill To changed | "This work order is now billed to another customer. Contact the shop." | Portal payment error; no card is charged |
| G4 | Customer portal: ShopView cannot be reached for the deposit check | "Something went wrong, try again" | Portal payment error; no card is charged |

## 9. Change Log

| Date | Reporter | Change | Notes |
| --- | --- | --- | --- |
| 2026-11-24 | Chris Ward | S17-R4, new S17-R4a: the same-name refusal applies only to invoices billed to someone else; everything else syncs as today (SV-13226 for the rest). S7-R5, new S7-R5a: the existing "Over limit" badge measures the Bill To, no new warning; New Work Order prompts check the saved default Bill To. New S7-R1a: every invoice after release saves its Bill To phone. S9-R2, new S9-N2: Billing means Department = Billing, no new control. New S19-R1a: estimates print the current Bill To's IBS remit-to. S19-R5, S19-R6: export names. Story 15: deferral rule. S6-N1: Story 6 rules in every status. Release day: phone. v16. | Engineering tech plan questions on v15, 2026-11-24. Chris ruling. |
| 2026-11-24 | Chris Ward | New S16-E1: a Bill To change in the seconds between the portal's deposit check and the charge is charged, refused with G3 and refunded automatically; accepted for this release. Story 16 release dependency adds S16-R6. v17. | Engineering follow-up 8 on v16, 2026-11-24. Chris ruling. |
| 2026-11-25 | Chris Ward | S8-R6: on legacy documents and the batch invoice, the middle of three address blocks is centered. v18. | Chris ruling, 2026-11-25. Design file page 4 updated. |
| 2026-11-27 | Chris Ward | New S17-R4b: a payment on an invoice held by S17-R4 waits on the Unexported report with that invoice; a payment that also pays other invoices waits as a whole. S17-R4a now points to it. | Milan's tech plan sign-off follow-up 9. Chris ruling. |
| 2026-11-27 | Chris Ward | New S5-R1a: while Invoiced, the locked field shows the invoice's Bill To; after Reverse, the work order's. | Milan's tech plan sign-off follow-up 10. Chris ruling. |
| 2026-11-27 | Chris Ward | Story 16 release dependency: the portal app ships S16-R1 to S16-R6 (was S16-R2 to S16-R4 and S16-R6). | Milan's tech plan sign-off FYI. |
| 2026-11-27 | Chris Ward | S5-R6: a tie opens the first customer A to Z. S6-R1: on an Invoiced document a self-billed Bill To stays self-billed (S6-N1). S7-R1: the legacy Bill To block prints no phone, as today. Release day: added the "Remit Payment To" heading (S8-R7) and the "Open Payments" button (S11-R6). v19. | QA open questions (Bill To test rework), 2026-11-27. Chris ruling. |
| 2026-11-30 | Chris Ward | S17-R4b: the waiting payment's Unexported reason is new message Q2; a held invoice marked as exported leaves its payment for staff to handle. S7-R5a: when New Work Order checks the saved default Bill To, its prompts name it (new N1, N2). v21. | Gaps found building S17-R4b and S7-R5a, 2026-11-30. Chris ruling. |
| 2026-12-02 | Chris Ward | S1-R4 lists Cancel. S3-R3: the current Bill To's place in the list. New S3-R10: long Bill To names end in "...". S5-R1a: a former customer's invoice shows its name. S5-N1, S5-N2: the button needs both permissions. New S7-R5b and message N3: Edit Work Order's Credit Hold prompt names the Bill To. S7-R6: banner placement. S7-R11: part sales too. S7-N4: an invoiced banner follows the invoice's Bill To. New S8-R3a: postal codes never split. New S11-R5a and message M7: Reverse with only deposits applied. S12-R4 and D8: Cancel before Remove. S16-R7: an invoiced work order compares the invoice's Bill To. S17-R4b and message Q3. Release day: payments after Change Customer. Section 8: locked-field toasts. v22. | QA questions (Bill To test cases on v21), 2026-12-02. Chris ruling. |
| 2026-12-02 | Chris Ward | Section 8: the locked Bill To field's toasts show "Close" beside the action button, as built. v23. | Checked against the build after v22. Chris ruling (as built). |
| 2026-12-02 | Chris Ward | S7-R5b and message N3 removed: no screen opens Edit Work Order, so the prompt cannot be reached. v24. | Checked against the build after v23. Chris ruling. |
| 2026-12-07 | Chris Ward | D8: with more than three dependent customers, the message names the first three A to Z by customer name (the window's link order), then "and \[N\] more"; the window still links every one. S11-R5a and message M7: the message says to reverse the payment that applied the deposit, and "Open Payments" replaces "Open Deposits". v25, v26. | Developer questions on the build, 2026-12-07. Chris ruling. |
| 2026-12-08 | Chris Ward | D8: with three or fewer customers the names are A to Z, as with more than three. New S15-R6 and message I1: making a customer internal is refused while it is a saved default Bill To or the Bill To on an open work order or open part sale; invoiced work orders alone do not block it. v27. | QA questions 29 and 30 (Bilal), 2026-12-08. Chris ruling. |
| 2026-12-09 | Chris Ward | Release day: Change Customer is no longer grayed out while a deposit is held (S6-R3), now ten changes. S19-R10, section 2 Public API line and Key Decision "The Public API is additive": creating an invoice through the Public API stays switched off, as today. S8-R3a: covers the address-row blocks only; the shop's own address is unchanged. v28. | QA questions 31 to 35 (Bilal), 2026-12-09. Chris ruling. Questions 32 and 34 needed no PRD change. |
| 2026-12-10 | Chris Ward | Change Customer on an invoiced document: not available, as today; staff reverse first (summary table, Key Decision, S5-R1a, S6-N1). S5-R1: a long Bill To name on an invoiced document shows the full name, then M4, on hover. S5-R5: M1 wraps inside its toast. S10-R8: a credit belongs to the invoice's customer, never the payer; no report changes how it counts credits. v29. | QA questions 36 to 41 (Bilal), 2026-12-10. Chris ruling. Questions 37 and 40 needed no PRD change. |
| 2026-12-10 | Chris Ward | S7-N4: once invoiced, no Credit Hold banner shows, as today. v30. | QA questions 42 and 43 (Bilal), 2026-12-10. Chris ruling. Question 42 needed no PRD change (S3-R7 stays). |
| 2026-12-11 | Chris Ward | S6-R1, S6-N1, summary table, Key Decision "Change Customer never makes a self-billed document bill the old customer": after Reverse, Change Customer follows S6-R1 like any open document, so a self-billed Bill To follows to the new customer's saved default; removed the leftover "stays self-billed" wording for invoiced documents, which have no Change Customer since v29. v31. | QA question 44 (Bilal), 2026-12-11. Chris ruling. |
| 2026-12-11 | Chris Ward | S10-R8: a credit sits on the Bill To's account; reports count it against the customer the work was for, as they count the invoice. S6-R3, summary table and changes list: Change Customer is also refused while a deposit is held when the new customer is internal. New S16-R2a: on a deposit, the customer's portal contacts never see the reference number or memo. v32. | Nikola's handover questions 1 to 3, 2026-12-11. Chris ruling. |
| 2026-12-14 | Chris Ward | S16-R4: one payment can cover invoices for different customers billed to the same Bill To. S16-R3: no portal contacts, no invoice email. S16-R2a: reference number and memo hidden on the portal invoice for everyone; admins see them on the deposit page. v33. | Portal build questions 1, 3 and 9 (Dipesh), 2026-12-14. Chris ruling. Question 2 needed no PRD change. |
| 2026-12-14 | Chris Ward | S16-E1: refund emails, platform fee kept, in-person-only refunds left refundable. New S16-E2 (card reader: charge then refund) and S16-E3 + G4 (deposit check cannot reach ShopView: refused, no charge). v33. | Portal build questions 4 to 8 (Dipesh), 2026-12-14. Chris ruling. |
| 2026-12-15 | Chris Ward | S16-E1: refund emails follow the payment: online deposits email the customer and the shop; card-reader deposits email only the shop, as every card-reader refund does today. v34. | Bilal question 45 (QA retest of SV-14105), 2026-12-15. Chris ruling. No build change. |
| 2026-12-15 | Chris Ward | S16-E1 corrected: an automatic deposit refund emails only the shop, online or card reader, because a deposit collected in the portal has no customer contact today. The Bill To can also change while a bank payment clears, which takes days, not seconds. v35. | Portal build question (Dipesh), 2026-12-15. Chris ruling. No build change. Customer deposit receipts and refund emails would be a separate follow-up for every shop. |
| 2026-12-17 | Chris Ward | S8-R5 clarified: on the modern design, a location set to "To this address" prints no Remit Payment To box. v36. | Bilal question 46 (testing on Staging), 2026-12-17. Chris ruling. No build change. |
| 2026-12-17 | Chris Ward | S1-R2: "Change" sits on its own line under the payer’s name, on a computer and on a phone. v37. | Bilal question 47 (testing on Staging), 2026-12-17. Chris ruling. No build change. |
| 2026-12-20 | Chris Ward | S11-R5b added: on an Organization with AccountingHub live, AccountingHub’s blocked message shows instead of M6 or M7. v38. | Mudassir question (QA on qb1 and staging, SV-12289), 2026-12-20. Records existing AccountingHub behavior. No build change. |
