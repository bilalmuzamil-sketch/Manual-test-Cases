# Ship To — PO question drafts from the PRD and the tickets (worker A, 7 Dec 2026)

For: Chris Ward (PO). Project: Ship To (epic SV-13430). Feature squad: Founder Mode. Format chosen by the QA lead: the claude.ai question page
(`build/po-question-page/`). These are drafts for the coordinator, who merges them with worker B's design questions and runs the skill 07 §6.0
checks before anything is sent.

Sources read in full on 7 Dec 2026: PRD "Ship To" (Confluence 1044676610, v21, 4 Dec 2026), the epic, its 15 stories, its 8 developer
verification tasks (SV-13851 to SV-13858, which quote the technical plan; the plan itself is not shared yet) and the linked tickets.
The 15 stories match the PRD word for word (179 requirement lines and every error line compared by script); the differences below come from
the epic description, the verification tasks and the stories' engineering notes.

Each question: what it is about, why it matters to the tests, the options with our suggestion first, and the draft cases that wait on it.
Where the PRD is clear, the tests follow the PRD and are not held; the question is still asked (Rule 144).

---

## 1. Ship To, the epic: is the tax on a saved address a checkbox?

**What we know today.** The epic SV-13430 says: "Each saved address can carry its own tax by default (checkbox); picking a Ship To by hand
takes its tax." The PRD v21 (Key Decisions and Story 4) has no checkbox: an address has a "Taxes" field, and "A Ship To always applies its
tax, whether it is a default or picked by hand."

**Why it matters.** With a checkbox, a default address could come without its tax; our cases expect a default to always bring its tax.

**Options.**
- (a) **Our suggestion:** the PRD is current; there is no checkbox and a Ship To always applies its tax. The epic's line can be updated when
  convenient.
- (b) There is a checkbox, and the PRD needs a requirement saying where it is and what it does.

**Our tests follow the PRD.** Not held. Affects ST-S8-05, ST-S8-06, ST-S8-07, ST-S4-01.

## 2. Ship To, the document's tax: what happens when the new Ship To has no tax?

**What we know today.** PRD S9-R3: the document's tax is, in order, a manual change, the customer's Exempt tax, the Ship To's tax, the
customer's tax, the location's tax. S9-N3: "A Ship To with no tax ("Default Tax Settings") never changes the tax." S9-R6: "This customer"
removes the Ship To's tax and the tax falls back.

**Example.** A work order's Ship To is "Penticton job site" (HST 12%). The user picks "Calgary Yard", which has "Default Tax Settings".

**Options.**
- (a) **Our suggestion:** the tax falls back as with "This customer" (the customer's tax, else the location's), with the toast
  "Tax changed to [tax] ([rate]%)." because the new Ship To carries no tax of its own.
- (b) The tax stays at HST 12% (S9-N3 read literally: an address with no tax never changes the tax), with no toast.

**Why it matters.** The two readings give a different tax and total on the same work order ($12.00 or $5.00 on $100.00).

**Held:** ST-S9-13.

## 3. Ship To, printed documents: the no-charge document, and a package of several invoices

**What we know today.** PRD S11-R7 lists where the Ship To prints: "the modern and legacy invoice and estimate, the part sale invoice, the
batch invoice, the credit memo and the part sale credit." Verification task SV-13854 also lists "the no-charge document", and says "in a
package of several invoices each one is styled".

**Options.**
- (a) **Our suggestion:** the no-charge document prints the Ship To like the invoice, and a package of several invoices is the batch invoice
  (S11-R6), so each invoice in it shows its own Ship To.
- (b) The no-charge document does not print a Ship To; the PRD list is complete.

**Why it matters.** Without an answer we cannot say what a tester should see on a no-charge document that has a Ship To.

**Held:** ST-S11-23. (ST-S11-11 tests the batch invoice from the PRD and is not held.)

## 4. Ship To, Sales Tax report: do credit rows show a Ship To?

**What we know today.** PRD S12-R4: "The Sales Tax report's invoice list and its export gain a "Ship To" column ... of the invoice's Ship To".
Verification task SV-13854: "a Ship To value ("City, State/Province") on invoice and credit rows".

**Options.**
- (a) **Our suggestion:** a credit row shows its original invoice's Ship To (as a credit prints it, S11-R8).
- (b) Credit rows stay blank; only invoices show a Ship To.

**Held:** ST-S12-11.

## 5. Ship To, Work Order Log: can the log's search find a "Ship To changed" entry?

**What we know today.** PRD S12-R1 defines the entry. Verification task SV-13852 adds: "the log's search finds the entry". The PRD does not
mention searching the log.

**Options.**
- (a) **Our suggestion:** yes, searching the Work Order Log for "Ship To" (or an address word) finds the entry, like other entries.
- (b) Search is not part of this release; no test.

**Held:** ST-S12-10.

## 6. Ship To, asset: what happens to an asset's Ship To on a VIN change, and which are the "two merge paths"?

**What we know today.** PRD S7-R10 covers merging two assets of one customer (the destination keeps its Ship To; it takes the merged one's
only when it has none). Verification task SV-13853 says: "a VIN change and both merge paths keep the right Ship To". The PRD says nothing about
a VIN change and names one merge rule.

**Options.**
- (a) **Our suggestion:** a VIN change keeps the asset's Ship To; both merge paths (please name them, for example merging from the asset page
  and merging by matching VIN) follow S7-R10.
- (b) Something else happens on a VIN change (please say what).

**Held:** ST-S7-19. (ST-S7-14 and ST-S7-15 test S7-R10 and are not held.)

## 7. Ship To, tax on an address: without the permission, is a tax still pre-selected or hinted?

**What we know today.** PRD S4-N1: "Without 'Work orders → Create & Edit', Taxes is disabled." S4-R2 pre-selects a tax used before at the
same address; S4-R3 shows a gray "Used before in [ZIP/Postal]: [tax]" hint. Verification task SV-13856 says the field is "disabled, with no
suggestion" for such a user.

**Options.**
- (a) **Our suggestion:** without the permission no tax is pre-selected and no hint shows; Taxes stays on "Default Tax Settings".
- (b) The tax is still pre-selected (and saved) even though the user cannot change it.

**Why it matters.** With (b), a user who may not set a tax would still save one.

**Held:** ST-S4-10.

## 8. Ship To, Add Address: Contact Phone format outside Canada and the United States

**What we know today.** PRD S3-R11: "Contact Phone is optional and uses the app's phone format for the country." Verification task SV-13856:
"phone format for Canada and the United States (plain for other countries)".

**Options.**
- (a) **Our suggestion:** both say the same thing: Canada and the United States use the app's phone format; other countries keep the digits as
  typed.
- (b) Other countries get a format too (please say which).

**Our tests follow the PRD** (ST-S3-16 uses a Canadian number). Not held.

## 9. Ship To, copying another customer's address: customers of another organization

**What we know today.** Verification task SV-13851: "another organization's customers never appear" in the "From other customers"
suggestions. The PRD (Story 6) does not say this, though it is what we would expect.

**Options.**
- (a) **Our suggestion:** confirm that only customers of the same organization are ever suggested.
- (b) Something else.

**Held:** ST-S6-24.

## 10. Ship To, copying another customer's address: "addresses at this customer's own locations"

**What we know today.** PRD S6-N1: "An address this customer already has (same street, city and ZIP/Postal ...) is never suggested."
Verification task SV-13851: "addresses at this customer's own locations and incomplete addresses are left out before counting to 5".

**Options.**
- (a) **Our suggestion:** "this customer's own locations" means the addresses this customer already has (its own address and its saved Ship
  To addresses), as S6-N1 says.
- (b) It means something more (please say what).

**Our tests follow the PRD** (ST-S6-19). Not held.

## 11. Ship To, deleting a customer: what happens to its saved Ship To addresses?

**What we know today.** Story SV-13636's engineering note: "deleting a customer leaves its saved Ship To addresses behind (no foreign key);
they never show anywhere. Clean them up on customer delete." The PRD does not say what happens to saved addresses when a customer is deleted.

**Options.**
- (a) **Our suggestion:** a deleted customer's saved addresses are removed with it and are never suggested under "From other customers";
  documents that used them keep their copies.
- (b) Something else (please say what a user should see).

**Held:** ST-S6-26.

## 12. Ship To, New and Edit Customer: the field for a user without 'Customers → Create & Edit'

**What we know today.** PRD S1-N1: "Without 'Customers → Create & Edit', the window does not open, as today." Verification task SV-13857 says
"the field is hidden without Customers edit".

**Options.**
- (a) **Our suggestion:** the PRD stands: such a user cannot open New or Edit Customer at all, so the field is never seen.
- (b) There is a way such a user opens the window (please say where), and then the field is hidden.

**Our tests follow the PRD** (ST-S1-23). Not held.

## 13. Ship To, the list: what does a saved address with no tax show under its name?

**What we know today.** PRD S6-R2: each saved address shows "[City], [State/Province] · [tax]", e.g. "Kelowna, BC · HST BC (12%)". S5-R6
uses the same line for the one-off row. The PRD does not say what shows when the address has "Default Tax Settings".

**Options.**
- (a) **Our suggestion:** "Kelowna, BC" with nothing after it (no " · ").
- (b) "Kelowna, BC · Default Tax Settings".

**Held:** ST-S6-25.

---

## Notes for the later tech-plan sheet (skill 23); no question needed, the engineering text agrees with the PRD

- SV-13632: other-customer search must filter before capping to 5 (agrees with S6-R7 and S6-N2).
- SV-13635: an unused tax override on the change-Ship-To request; S9-R1 says a pick applies the address's own tax (agrees).
- SV-13636: the open-documents question (M2) needs an index and a batched load (no behaviour change).
- SV-13637: the printout's same-address check must compare field by field like the card (agrees with S11-N2; ST-S11-18, ST-S11-19).
- SV-13638: the Sales Tax report must convert State/Province to the full name server-side (agrees with S12-R4; ST-S12-07).
- SV-13639: QA retests QuickBooks Automated Sales Tax in the QA company before release (ST-S13-07, ST-S13-08).
- SV-13851: a State/Province sent as a short code is stored as the full name (the log text ST-S12-01 and the report ST-S12-06 show it).
- SV-13855: the Escape exception is recorded in the dialogs pattern document (internal; no case).
- The technical plan itself (section 6, Phases 1-8, held by Dipesh Changawala) is not shared yet; its contradictions, if any, will be added
  here when it arrives (Rule 144).

## Waiting on the PO (draft numbers)

Held cases: 2 → ST-S9-13 · 3 → ST-S11-23 · 4 → ST-S12-11 · 5 → ST-S12-10 · 6 → ST-S7-19 · 7 → ST-S4-10 · 9 → ST-S6-24 · 11 → ST-S6-26 ·
13 → ST-S6-25. Not held (cases follow the PRD): 1, 8, 10, 12.
