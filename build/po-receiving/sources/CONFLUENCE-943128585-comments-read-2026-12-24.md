# Comments on the PO and Receiving PRD (Confluence 943128585, page version 146), read in full 24 Dec 2026

Verbatim. The page itself is still version 146: these answers are NOT written into it ("I'm leaving the PRD at Draft v1.3 so nothing moves").

## 1096515587 · 2026-12-20T15:49:12.702Z · Ammar Mughamis (PO)

**🔎 PRD Review · v144 · 2026-12-20 · READY · PRD + codebase**

Reviewed at Draft v0.97 (page version 139), with a second pass on the Draft v0.98 changes (page version 140). Every fix was re-checked on Draft v1.1 (page version 143) and in Jira; page version 144 changed only the header (design approval, prototype z29) and the Story 19 prerequisite (SV-14670), no requirement. Scaled-down single pass focused on money, permissions, release day and conflicts between the PRD, Jira and the design; the prototype (now z29) was not checked in this run. Codebase cross-check started from a November 11, 2026 snapshot of the code; the closed points and the engineering notes below were re-checked against develop on December 19 (core repository only). No blockers.

**Open (Product)**

None.

**Fixed, re-checked on v143 and in Jira**

1. S13-R16 and section 2: changing a vendor invoice's vendor needs See Financial Data as well as Vendor and order management › Create & Edit (SV-13726).
2. S9-R25: vendor invoices saved before release under the same vendor and number stay separate records; the S13-R4 check runs only when a number or vendor is entered or changed (SV-13722).
3. S13-R4, S13-R10: adding a receipt to a saved vendor invoice keeps its invoice date and adds the typed tax, freight and vendor charges; the confirmation shows the new total (SV-13726).
4. S13-R71: deleting a vendor invoice takes off its Quick Receive lines and returns its other lines to Receive (SV-13726).
5. S9-R24: a cost entered later on a line saved without one is its first cost, so a line with no price takes the pricing matrix price (SV-13722).
6. Section 2 and SV-13726 no longer carry the old "blocked" duplicate wording and messages.
7. S15-R19: history pages list newest first, 50 at a time (SV-13728). Rollout: clients are told before release to set a Freight account.
8. S6-R38: the save button is disabled only when S13-R72 blocks the duplicate; a number that can take more parts asks first (SV-13719).
9. S9-R25: a receipt matching several older vendor invoices goes to the most recent one that can still take parts, or is blocked (SV-13722).

**Accepted by Product**

Checked and closed with no PRD change: S8-R2 and S8-R4 (a line completes with parts unreceived today; only the work order, review and invoicing wait), S19-R2 (the Open API purchase-order create, list, view and receive endpoints exist on develop) and SV-13874 (covered by Story 14). Earlier decisions are on the Review Decisions and Open Questions child page and were not re-asked.

**For engineering (does not affect the verdict)**

* A mixed vendor invoice (stock and job lines) needs a per-line destination. QuickBooks already resolves an account per line by part category, and the Accounting Hub event carries a part category per line, but the stock-or-job split is still one bill-level is_purchase_order flag.
* A vendor invoice holds one PO today. One vendor invoice across several POs is a schema change; the vendor invoice page, the Accounting Hub bill source link and the Open API fields assume one PO.
* The QuickBooks duplicate-bill check ignores the vendor; S13-R3 and S17-R3 need it per vendor. The export still cuts numbers to 21 characters, though the backend now refuses longer ones on entry.
* The QuickBooks bill handler has no delete, payment read or closing-date read (S13-R57, S13-R64).
* Core already refuses a vendor invoice edit in a closed period (fiscal period guard). The linked credit or additional vendor invoice path is the new part (S13-R16, S9-R13, S13-R32 to S13-R34).
* Core never emits a bill void today, and the contract dates a void on the void date; S18-R11 dates the reversal on the vendor invoice's date.
* See Financial Data is enforced server-side only on work-order receiving. PO receive, Edit Vendor Invoice and Edit Item accept cost, quantity and tax from anyone who can receive (S16-R5 to S16-R7).
* Line removal and PO delete check different rights in the UI and the API, and an unused PO delete endpoint has no guard for received parts or vendor invoices (S5-R13, S16-R19).
* Changing a vendor invoice's vendor today also rewrites the PO's vendor (S13-R61 moves only that invoice's lines).
* A QuickBooks cost-of-freight mapping field exists but is unused; Accounting Hub has no freight or vendor-charge account (S10-R6, S18-R13).
* The per-part Order action refuses an invoiced or paid work order but not a Complete one; only bulk Order refuses Complete (S5-R24).
* With Require Ordering Parts off, core already places a vendor part automatically on approval and is deliberately not retroactive; S15-R32 is a release-day data change of that kind, and auto-ordering may already cover part sales (S8-R17). Needs a flow check.
* S13-R4 puts a second receipt, possibly from another PO, on a saved vendor invoice in the ordinary receive flow, so the one-PO model above is hit on the main path. S13-R72 needs the paid and closed-period checks on all three receive paths; core has them on the edit handlers only.
* S13-R4 adds freight typed on the receipt to the saved vendor invoice, while S10-R6 sets the freight split at first save and gives later lines no share. Confirm which lines carry the added freight.
* components/ts/tasks is already used by the time clock.
* Data questions: how many same-vendor, same-number vendor invoice groups exist per location; how many open work orders hold several POs; how many vendor invoices store an internal id in place of the PO number; whether today's log can backfill the assignee (S1-R22).



## 1099563029 · 2026-12-22T13:29:06.163Z · Milan (engineering)

**PRD-27 engineering review · Draft v1.3**

Could you confirm the following cases? The proposals below keep the existing defaults wherever possible.

1. **Freight on a later receipt (S10-R6, S13-R4, S11-R20).** An invoice already has two lines with $10 freight split $5 each. Staff add a third line and $6 freight. We suggest keeping both $5 shares, splitting only the new $6 across the new receipt’s eligible lines, and charging that share to an editable job only if ticked. A continuation with no new freight gets no share. Does that match the intended rule?
2. **Quick Receive on jobs (S6-R42, R45–R47, S4-R9, S16-R4).** Can someone with Vendor and order management › Create & Edit alone add parts to a job? We suggest requiring the job’s ordering permission too, offering only permitted destinations, and applying alternate numbering when enabled, as for New PO.
3. **One New PO form, several destinations (S2-R11, R29, S3-R14, R17).** If staff choose stock and two jobs, we suggest one inventory PO plus each job’s own PO, showing all resulting numbers. On Add Part, route a different destination to its own PO too. Keep the placed phone-order exception. For a mixed draft, keep the reserved number for stock and move job lines to their own POs when destinations are confirmed. OK?
4. **Continue Receiving (S6-E8, S13-R4, R72, N3, N5).** If the original PO is fully received and the next part is on a different PO, we suggest allowing Add to Vendor Invoice on that new receipt while the original invoice is unpaid and open. Keep Continue Receiving on the saved invoice limited to outstanding linked POs. If the original is paid or closed before the remaining goods arrive, what should staff do? We suggest the linked additional invoice route for the extra amount, recording the stock once.
5. **Cross-location duplicate warning (S13-R18, R41–R42).** Does “same company books” mean the same Accounting Hub workspace or QuickBooks company within one organization? For shops without a connection, we suggest comparing locations in the same organization. With three matching locations, require access to all affected locations for Confirm Separate Documents, but only the current one for Confirm Location Share.
6. **QuickBooks checks (S13-R4, R64, S17-R4).** Adding a receipt can raise an exported bill’s total. We suggest running the same payment and closing-date check before committing that addition. If QuickBooks accepts the check but then refuses a delete after the local save, where should staff retry it once the invoice is gone? We suggest retaining a retryable delete in QB Unexported without restoring stock.
7. **Tasks and Drafts (S1-R9, R41, R52, S2-R25, S3-R15).** We suggest 50 POs per Drafts page, the New pill for five weekdays in the location’s time zone, and keeping eligible selections across pages. If Save Changes fails on one row, stay on Tasks with the failed edits intact and mark successful rows saved. OK?
8. **Missing cost and discounts (S9-R1, R24, S13-R6, R70).** For a previously confirmed $0 cost changing to a positive cost at receipt, the margin formula divides by zero. We suggest using the first-cost rule. When cost is missing, show a provisional total based on known amounts with the existing Cost missing hint. Should a discount that takes a known invoice total below $0 be refused and directed to Create Credit?
9. **Existing service jobs (S1-R15, S15-R32).** Today switching Require Ordering Parts off leaves older authorized parts waiting for a manual Order. The new view hides Auth To Order, and the release rule names only part sales. Should unplaced authorized service parts also go to Receive on release and on later switches off? We suggest yes, keeping their quantities and starting their overdue clock on that date without recording a manual order.



## 1100185612 · 2026-12-22T16:37:19.336Z · Ammar Mughamis (PO)

Thanks Milan, these are great. Answers below, in your order.

**1. Later freight:** Yes, as you suggest. Earlier shares stay as they are, only the new freight is split across the new receipt's eligible lines, and an editable job is charged only if the box is ticked. No new freight means no share. The S10-R6 line about later lines carrying no share refers to the earlier freight.

**2. Quick Receive on jobs:** Yes. Adding a part to a job this way needs that job's ordering permission as well as Vendor and order management › Create & Edit (for a part sale, Part sales › Create & Edit). Only show destinations the user is permitted to use. Alternate numbering applies as on New PO. Receiving a part already on a job's PO doesn't change (S16-R20).

**3. Several destinations:** Yes to all of it: one inventory PO plus each job's own PO, with all the numbers shown. On Add Part, a part for a different job goes on that job's own PO, using the existing one if there is one. This replaces that part of S2-R29. Keep the placed phone-order exception, and handle mixed drafts as you describe.

**4. Continue Receiving:** Yes to Add to Vendor Invoice from a different PO while the original is unpaid and in an open period, and yes to limiting Continue Receiving to outstanding linked POs. If the original is already paid or closed:

* **More of a part already on it:** use the existing correction route in S13-R16. Staff raise Qty Received with Edit Vendor Invoice, stock moves once, and the difference goes on the linked additional invoice (-A1). S13-R16 also says an additional invoice doesn't create another receipt, so please confirm the Qty Received correction covers this and takes the quantity off what's left to receive on the PO.
* **A part that comes with its own vendor invoice:** receive it under that invoice's number.
* **A different part printed on the paid invoice:** rare, so a known limit for this release. Please don't build a new route for it, and we don't want staff adding -1 or -2 to get around it.

**5. Cross-location duplicates:** Yes to your definition of same company books, and to comparing locations in the same organization when there's no connection. Confirm Separate Documents needs access to all affected locations. Confirm Location Share needs only the current one.

**6. QuickBooks checks:** Yes to both. Run the payment and closing-date check before adding to an exported bill. If QuickBooks refuses a delete after the check passed, keep a retryable delete in QB Unexported without restoring stock. This is an exception to S17-R4.

**7. Tasks and Drafts:** Yes to 50 POs per Drafts page, keeping ticks across pages of the same tab, and staying on Tasks with the failed edits when a row doesn't save. Ticks still clear when switching tabs (S2-R13). One change: end the New pill at one fixed time for everyone, as today's pills do, not by location time zone.

**8. Missing cost and discounts:** Yes to the first-cost rule when the old cost is $0, but a line that already has a selling price keeps it. Only a blank or $0 price takes the pricing matrix price. The exceptions are Quick Receive lines saved without a cost (S9-R24) and Tiered Pricing once it's released. Yes to the provisional total, shown only to staff with See Financial Data. A vendor discount can take the invoice down to $0 but not below. Below $0, refuse it and point staff to Create Credit, which they open from the saved invoice.

**9. Require Ordering Parts off:** Yes, on release and on later switches off. Keep the quantities, start the overdue clock that day, and don't record a manual order.

I'm leaving the PRD at Draft v1.3 so nothing moves while you work on the tech plan. If you'd rather have these in the PRD itself, let me know and I'll add them.

## 1100414981 · 2026-12-22T17:52:10.309Z · Milan (engineering)

Two follow-ups from the engineering audit of Draft v1.3 (page version 146). Each has our suggested answer, so a one-line reply is enough.

**Q13 · Fixed Line Total at receipt (S9-R20, S9-E2).** S9-R20 says that on a Fixed Line Total line "the part price reprices and the line total doesn't change, as today", and S9-E2 says the part price changes on a $250.00 Fixed Line Total line. Today ShopView doesn't do that: a part received at a new cost on a Fixed Line Total line keeps its price, and only its cost changes. That's the rule Tiered Pricing shipped ("a fixed line total doesn't change"). Which do you want?

* (a) Keep today's behavior: the part's price and the line total both stay the same. S9-R20 and S9-E2 would be reworded to match.
* (b) Change it: the part reprices and the line total stays at $250.00.

We suggest (a), because S9-R20 is meant to keep today's behavior.

**Q14 · Does the Processing Fee include Freight? (S11-R23)** The Processing Fee is the only fee in ShopView that can be set as a percentage of the grand total. S11-R23 leaves Freight out of "a fee set as a percentage of the grand total" but puts it in "a card processing fee", so for the Processing Fee the two sentences disagree. We suggest the Processing Fee includes Freight, since the client pays the Freight by card as well. All other percentage fees and shop supplies would still leave Freight out, as in the $10.00 example. The Customer Portal's card convenience fee is charged on the amount the client pays, so it includes Freight either way. Is that right?

## 1100578819 · 2026-12-22T18:18:14.094Z · Ammar Mughamis (PO)

Thanks Milan, yes to both.

**Q13:** (a). S9-R20 originally followed how the ShopView app works today, where the part reprices. Tiered Pricing changes that, so we'll follow its behavior: on a Fixed Line Total line, the part's price and the line total both stay the same at receipt, and only the cost changes. That includes a part with no price yet: it stays unpriced. Please read S9-R20 and S9-E2 that way.

**Q14:** Yes, the Processing Fee includes Freight. All other percentage fees and shop supplies leave it out, as in the $10.00 example.

## 1100218417 · 2026-12-23T13:40:53.570Z · Milan (engineering)

Four more follow-ups from a second engineering check of Draft v1.3 (page version 146). Each has a suggested answer, so a one-line reply is enough.

**Q15 · Require Ordering Parts confirmation (Q9).** When staff switch Require Ordering Parts off, the confirmation dialog says today: "Parts already on a work order keep the state they are in." After your Q9 answer that's no longer true, because approved parts that haven't been ordered move to Receive. We suggest: "Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today." Switching the setting on keeps today's text. If your answer to Q18 is no, we'd drop "and authorized part-sale parts". OK?

**Q16 · Message when a discount takes a vendor invoice below $0.00 (Q8).** Q8 says to refuse it and point staff to Create Credit, but the PRD's message table has no text for it. We suggest showing this under the discount, with nothing saved: "A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved." OK?

**Q17 · "More than ordered" on the bulk receive page (S6-R9, S6-R25).** S6-R9 doesn't say which screens show the "More than ordered" warning and the "Receive more than is on the order?" question. Receive Parts will show both. Should the bulk receive page (Purchase Orders list › selected POs › Receive) do the same? We suggest yes, so a quantity above the PO is confirmed the same way everywhere. If not, the bulk page keeps today's behavior and accepts any quantity without asking.

**Q18 · Part sales when Require Ordering Parts is switched off later (Q9, S15-R32).** Your Q9 answer covers service parts on release and on later switches off, and S15-R32 covers part sales on release. If a shop switches the setting off later, should authorized part-sale parts that haven't been ordered also move to Receive, keeping their quantities and starting their Overdue clock that day? We suggest yes, the same as service parts.

## 1100808284 · 2026-12-23T14:18:21.245Z · Ammar Mughamis (PO)

Thanks Milan, yes to all four.

**Q15:** Yes, use your text. Keep "and authorized part-sale parts", since Q18 is a yes.

**Q16:** Yes, use that message under the discount, with nothing saved.

**Q17:** Yes, the bulk receive page shows "More than ordered" and asks "Receive more than is on the order?", the same as Receive Parts.

**Q18:** Yes, the same as service parts: they move to Receive, keep their quantities, and their Overdue clock starts that day.

## 1102151681 · 2026-12-23T16:47:45.051Z · Dusan Bulovan (engineering) · on: "Return every vendor invoice under review through the vendor invoice API list, detail and updates, with its hold status."

We’ll defer the hold status portion of S19-R9 until Story 13 implements vendor invoice holds and the supporting database changes. We can then expose the status in the Public API’s vendor invoice list, detail and incremental sync responses.

## 1102118914 · 2026-12-23T16:51:48.288Z · Dusan Bulovan (engineering) · on: "updates report it as deleted (S13-R57)"

We’re leaving deletion reporting out of vendor invoice incremental sync for now. We want to avoid a one-off soft-delete implementation for a single table. We’ll revisit this if we introduce a consistent soft-delete mechanism across all database tables.

## 1100972080 · 2026-12-23T16:56:55.068Z · Milan (engineering)

One more, from checking your Q15–Q18 answers against the code (page version 146).

**Q19 · Require Ordering Parts confirmation, count line (Q15).** The same confirmation also shows a count line in both directions: "\[N\] parts at this location are affected by this requirement today. No record is changed by this switch." After Q15, switching off does change records, so "No record is changed by this switch." contradicts the text you approved. \[N\] also counts parts that won't move (requested and quoted ones) and leaves out part sales. We suggest that when switching off, \[N\] counts only the parts that will move (approved work-order parts and authorized part-sale parts that haven't been ordered), and the line reads "\[N\] parts at this location are affected by this requirement today." without the second sentence. Switching on keeps today's line. OK?

## 1100284049 · 2026-12-23T16:58:07.562Z · Milan (engineering)

**Q20 · Deleted vendor invoices in the Open API's incremental sync (S19-R9).** S19-R9 says a deleted vendor invoice, or one cancelled with Not A Separate Vendor Invoice, no longer appears in list or detail, and updates report it as deleted. Dusan's inline comment on that sentence proposes leaving deletion reporting out of vendor invoice incremental sync for now. Which should the tech plan follow?

* (a) Keep S19-R9 as written: updates report deleted and cancelled vendor invoices as deleted.
* (b) Leave it out for this release: they drop out of list and detail, but updates don't report them.

The plan follows S19-R9 until you decide. Answering here or on Dusan's comment both work.

## 1100808287 · 2026-12-23T17:16:40.262Z · Ammar Mughamis (PO)

Thanks Milan.

**Q19:** Yes. When switching off, count only the parts that will move, and drop "No record is changed by this switch." Switching on keeps today's line.

**Q20:** (b), leave it out for this release. Deleted and cancelled vendor invoices still drop out of list and detail. Please have the API docs say that updates don't report deletions, so integrations need to recheck the full list.

One related point: SV-14670 now also defers hold status (S19-R9) and the PO line's placed state (S19-R2) until those features are built. That order is fine, but both are still needed for the PRD-27 release. Can you make sure a ticket covers them?
