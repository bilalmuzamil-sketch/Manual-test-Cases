# PO and Receiving: Ammar Mughamis's answers on the question page, 25 Dec 2026

Read 25 Dec 2026. 87 of 119 answered, 32 open. Below: 43 answers, 41 given on 25 Dec 15:29 UTC and 2 (questions 1 and 9) at 19:20 UTC on 24 Dec. Page: https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7

## Question 1 — How a placed part's line stops being approved

- Asked: How a placed part's line stops being approved
- Answer (2026-12-24T19:20 UTC), choice a: a. On the work order, open the approved line's ⋮ menu and choose Authorization required. The line goes back to needing approval. Staff need Work order lines › Create & Edit and Full View. A part that is only ordered doesn't block this; received or picked parts must be moved to another line or returned first. After release, the ordered part stays on the Receive tab and shows Awaiting with Receive on the work order (S1-R29). That is a change from today: as we read the code (not tried on screen), the part goes back to Quoted today, while its PO stays. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 2 — Kept sort when the sorted column is not on the next tab

- Asked: Kept sort when the sorted column is not on the next tab
- Answer (2026-12-25T15:29 UTC), choice a: a. If the next tab doesn't have the sorted column, it shows oldest first. The kept sort comes back when staff return to a tab that has the column (S1-R10). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 3 — Does a work order edit appear on an open Tasks page without a refresh?

- Asked: Does a work order edit appear on an open Tasks page without a refresh?
- Answer (2026-12-25T15:29 UTC), choice b: b. The change shows the next time Tasks loads or refreshes its list (S1-R12). There are no live updates, so "at once" in S1-R19 doesn't mean an open page changes by itself. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 4 — Five or two decimals for costs on Tasks

- Asked: Five or two decimals for costs on Tasks
- Answer (2026-12-25T15:29 UTC), choice a: a, with one change: a cost typed on Tasks is saved with up to five decimals, not two, so the full cost is kept (page 1, question 71). Tasks shows five decimals when the part has a PO line, and two when it doesn't (S1-R19). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 7 — Does typing back the saved value remove "Unsaved"?

- Asked: Does typing back the saved value remove "Unsaved"?
- Answer (2026-12-25T15:29 UTC), choice a: a. "Unsaved" goes away and Save shows "No changes to save." (S1-R21). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 8 — Tasks Add Part: is Inventory left out of Destination for staff who cannot order stock?

- Asked: A user can add job parts but does not have Vendor and order management › Create & Edit. What does Destination in Tasks Add Part offer?
- Answer (2026-12-25T15:29 UTC), choice a: a. Add Part still works for work orders and part sales. Without Vendor and order management › Create & Edit, Inventory isn't offered in Destination, and the vendor groups' + Add Part links are hidden (S1-R48). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 9 — What a technician's request is, and when a part is Unassigned

- Asked: What a technician's request is, and when a part is Unassigned
- Answer (2026-12-24T19:20 UTC), choice a: a. A technician here is someone whose role has Tech View. On the work order, they open the line's ⋮ menu and choose Request part, which opens New Part Request, or they use + Add Part under the line's parts. Both count as a technician's request, so the part has no assignee until other staff act on it (S1-R22). When staff with Full View add a part, they become its assignee. The assignee is new, so this can be tested only after release. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 10 — Where a new PO or draft is highlighted on Tasks

- Asked: Where a new PO or draft is highlighted on Tasks
- Answer (2026-12-25T15:29 UTC), choice c: c. A saved draft's row is highlighted the next time staff open the Drafts window, because that window is closed when they save. A placed PO's parts are highlighted on the Receive tab, with their group open (S1-R56). On Tasks, the New PO window opens with Open PO in the Drafts window (S3-R20); the Tasks toolbar has no New PO button (S1-R36). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 12 — A $0.00 cost on Auth To Order

- Asked: A $0.00 cost on Auth To Order
- Answer (2026-12-25T15:29 UTC), choice a: a. It shows $0.00. "No cost yet" is only for a part with no cost (S1-R20). If nobody with See Financial Data entered or confirmed the $0.00, the vendor invoice is still held for a missing cost after receipt (S13-R28). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 14 — When Refresh shows and where

- Asked: When Refresh shows and where
- Answer (2026-12-25T15:29 UTC), choice a: a. On Save or Order, if the record changed since the list loaded, a message with Refresh shows beside the action, and staff's entries are kept (S2-R10). If someone already ordered a ticked part, the message in S2-R15 shows on that part. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 15 — What shows when staff type more than the line needs

- Asked: What shows when staff type more than the line needs
- Answer (2026-12-25T15:29 UTC), choice a: a. Order is disabled, with the tooltip "Only [N] still needed." (S2-R18). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 25 — Story 4: a way back after Order Details Complete

- Asked: Story 4: a way back after Order Details Complete
- Answer (2026-12-25T15:29 UTC), choice a: a. There is no way back. A forgotten part is added as a later purchase: it is a Draft line until staff order it (S2-R29). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 28 — Story 5: the second sentence of the "can't go back" tooltip

- Asked: Story 5: the second sentence of the "can't go back" tooltip
- Answer (2026-12-25T15:29 UTC), choice b: b. The second sentence shows to staff who can receive the line, because Cancel needs only that right (S5-R5, S16-R2). Section 8 says staff with Delete; this answer replaces that. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 30 — Title of Receive opened from a Purchase Orders row (Story 6)

- Asked: Title of Receive opened from a Purchase Orders row (Story 6)
- Answer (2026-12-25T15:29 UTC), choice a: a. A Purchase Orders row counts as opened from a PO: the title is "Purchase Order [number]", with the Purchase Order Details card (S6-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 31 — Where saving returns after a PO's final receipt (Story 6)

- Asked: Where saving returns after a PO's final receipt (Story 6)
- Answer (2026-12-25T15:29 UTC), choice a: a. After the final receipt from PO detail, Vendor Invoices opens, searched by the PO number. Staff who can't open Vendor Invoices return to PO detail. If Receive was opened from Tasks, saving returns to Tasks. S6-R10 is the exception to S6-R25. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 33 — Quick Receive: words of the greyed-out Receive Parts tooltip

- Asked: Quick Receive: words of the greyed-out Receive Parts tooltip
- Answer (2026-12-25T15:29 UTC), choice b: b. The tooltip shows only the first thing missing (S6-R46, S6-R38), in this order: "Choose a vendor from the list.", "Enter the vendor invoice number.", "Vendor invoice number can be at most 100 characters.", "Enter the invoice date as MM/DD/YYYY.", "Add at least one part." Then, for each part line: "Part number is required.", "Description is required.", "Quantity must be above 0.", "Choose a destination from the list.", "Sell price is required.", "Cost and sell price must be numbers of 0 or more." On a job's part, the part number, description and sell price messages end with "for a part ordered for a work order." or "for a part ordered for a part sale." The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 36 — Where a vendor credit names its vendor invoice and line (Story 7)

- Asked: Where a vendor credit names its vendor invoice and line (Story 7)
- Answer (2026-12-25T15:29 UTC), choice c: c. Both. The credit in Returns › Credits names the vendor invoice and the part it credits, and the vendor invoice page shows its linked credit (S7-R9). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 42 — What Receive Parts shows for an inventory PO with no lines (Story 6)

- Asked: What Receive Parts shows for an inventory PO with no lines (Story 6)
- Answer (2026-12-25T15:29 UTC), choice a: a. Receive Parts opens with an empty table. The save button is disabled, with the tooltip "Tick the parts you received." (S6-R38). Staff add the parts with Add Part on PO detail (S6-R15). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 43 — Who can change Vendor on Receive Parts (Story 6)

- Asked: Who can change Vendor on Receive Parts (Story 6)
- Answer (2026-12-25T15:29 UTC), choice a: a. The S6-R2 rules apply. From PO detail, the Work Orders list or Tasks, anyone who can receive the line can change the vendor. From a work order, the Complete work order wizard, a part sale or the Purchase Orders list, it needs Vendor and order management › Create & Edit. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 46 — Story 11 — A job whose freight share is $0.00

- Asked: Story 11 — A job whose freight share is $0.00
- Answer (2026-12-25T15:29 UTC), choice a: a. A job whose share is $0.00 gets no Freight line, because a Freight line can't be $0.00 (S11-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 49 — Story 10 — A carrier invoice saved from Receive Parts when the parts receipt is cancelled

- Asked: Story 10 — A carrier invoice saved from Receive Parts when the parts receipt is cancelled
- Answer (2026-12-25T15:29 UTC), choice a: a. The carrier invoice stays. It was already saved, and it is its own vendor invoice, not linked to the receipt (S10-R4). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 50 — Story 11 — Jobs that cannot take freight for a reason other than being invoiced

- Asked: Story 11 — Jobs that cannot take freight for a reason other than being invoiced
- Answer (2026-12-25T15:29 UTC), choice a: a, with one addition. Invoiced and paid jobs are skipped, with the message in S11-R20. Internal and No Charge jobs are skipped too, once Internal Work Orders is released (S9-R21, SV-11665). A Complete job that isn't invoiced gets the Freight line. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 51 — Story 10 / 11 — Charge freight to customers when "Don't split" is chosen

- Asked: Story 10 / 11 — Charge freight to customers when "Don't split" is chosen
- Answer (2026-12-25T15:29 UTC), choice a: a. Hidden. The checkbox shows only when a freight amount above $0.00 is split evenly (S11-R1). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 52 — Story 11 — Tax on a part sale's Freight line

- Asked: Story 11 — Tax on a part sale's Freight line
- Answer (2026-12-25T15:29 UTC), choice a: a. Taxable is ticked by default, and the freight is taxed at the part sale's rate. Staff can untick it in Edit Freight (S11-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 54 — Story 9 — Avg Cost when a missing cost is entered and older stock is on hand

- Asked: Story 9 — Avg Cost when a missing cost is entered and older stock is on hand
- Answer (2026-12-25T15:29 UTC), choice a: a. Avg Cost is worked out again as if the parts had been received at the entered cost, for the units still in stock (S9-R32). In your example, with nothing used, it is $8.80. Units already used keep $0.00. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 55 — Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show

- Asked: Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show
- Answer (2026-12-25T15:29 UTC), choice b: b. Staff use Create Credit on the vendor invoice, with a freight amount. Needs Freight Review and Mark Reviewed show on the credit in Returns › Credits and on the original vendor invoice's page, not on the work order (S11-R17). If the vendor invoice was deleted, they show in the deletion message and the job's Audit Log. Design board 4.6 differs. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 56 — Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking)

- Asked: Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking)
- Answer (2026-12-25T15:29 UTC), choice b: b. The one saved last, out of those that can still take parts (S9-R25). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 57 — Story 9 / 11 — A no-charge line's freight share on a billable work order

- Asked: Story 9 / 11 — A no-charge line's freight share on a billable work order
- Answer (2026-12-25T15:29 UTC), choice a: a. $10.00. The no-charge line's share is left out of the customer's Freight line (S9-R21). This can be tested once Internal Work Orders is released (SV-11665). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 61 — PO numbers on the QuickBooks bill for one vendor invoice across two POs (S17-R1)

- Asked: PO numbers on the QuickBooks bill for one vendor invoice across two POs (S17-R1)
- Answer (2026-12-25T15:29 UTC), choice a: a. The bill shows every PO number, in the bill's note (S17-R11). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 63 — How staff confirm a $0.00 line cost (S13-R28)

- Asked: How staff confirm a $0.00 line cost (S13-R28)
- Answer (2026-12-25T15:29 UTC), choice a: a. A $0.00 cost that nobody has confirmed shows the amber "Cost missing" outline. Typing 0.00 confirms it, and the outline goes. Confirming needs See Financial Data and Vendor and order management › Create & Edit at that location (S13-R28). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 64 — Deleting or crediting on a closed Internal or No Charge work order (S13-R66)

- Asked: Deleting or crediting on a closed Internal or No Charge work order (S13-R66)
- Answer (2026-12-25T15:29 UTC), choice b: b. It is tested once Internal Work Orders (SV-11665) is released. The cases wait until then. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 65 — A corrected vendor invoice number that matches another location's invoice (S13-R19)

- Asked: A corrected vendor invoice number that matches another location's invoice (S13-R19)
- Answer (2026-12-25T15:29 UTC), choice a: a. The same message shows: "Invoice number [number] is already recorded for [vendor]. Enter a different number." Nothing is saved, and no details of the other location's invoice are shown (S13-R19). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 66 — Which header fields can change on a paid vendor invoice (S13-R16)

- Asked: Which header fields can change on a paid vendor invoice (S13-R16)
- Answer (2026-12-25T15:29 UTC), choice a: a. On a paid vendor invoice, only the line description can be changed this way. The invoice number, date and vendor stay disabled (S13-R16). Money changes are still made as corrections. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 67 — A part-number change on a paid vendor invoice's inventory line (S13-R16)

- Asked: A part-number change on a paid vendor invoice's inventory line (S13-R16)
- Answer (2026-12-25T15:29 UTC), choice a: a. If the total stays the same, it is saved in place, with the old and new part numbers in the history (S13-R16). In a closed period, it is held for confirmation first (S9-R13). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 70 — Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number

- Asked: Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number
- Answer (2026-12-25T15:29 UTC), choice a: a. If Save Link fails, the confirmation stays open with a message and a Try Again button. The PRD doesn't give the words for that message yet. Add Number is disabled while the field is empty. Removing an alternate number is out of this release. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 73 — Story 15, S15-R27: which number is "[number]" in "Vendor Invoices › Delivery: [number]"?

- Asked: Story 15, S15-R27: which number is "[number]" in "Vendor Invoices › Delivery: [number]"?
- Answer (2026-12-25T15:29 UTC), choice a: a. It is the vendor invoice number (S15-R27). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 75 — Story 15, S15-R9: what does an empty history show?

- Asked: Story 15, S15-R9: what does an empty history show?
- Answer (2026-12-25T15:29 UTC), choice a: a. The page shows the column headers and "No history yet." If loading fails, it shows "PO history could not be loaded." with Try Again (S15-R9). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 77 — Story 16 "Preserve page permissions and financial visibility" · what "release" means in S16-R9

- Asked: Story 16 "Preserve page permissions and financial visibility" · what "release" means in S16-R9
- Answer (2026-12-25T15:29 UTC), choice a: a. "Release" means clearing a hold on a vendor invoice, for example with Confirm Correction. The same permission checks apply to whoever clears it (S16-R9). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 79 — Story 16 · what a Part Library viewer sees of a PO (S16-E2)

- Asked: Story 16 · what a Part Library viewer sees of a PO (S16-E2)
- Answer (2026-12-25T15:29 UTC), choice a: a. They see the part, the quantity and the PO number. The PO number isn't a link, and PO detail doesn't open for them (S16-E2, S16-R11). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 80 — Story 16 · where Receive Later sits on Tasks (S16-R14)

- Asked: Story 16 · where Receive Later sits on Tasks (S16-R14)
- Answer (2026-12-25T15:29 UTC), choice a: a. Tasks has no Receive Later. It stays on the work order, as today. Tasks only marks those parts Awaiting Vendor Invoice on the Receive tab (S8-R4). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 81 — Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1)

- Asked: Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1)
- Answer (2026-12-25T15:29 UTC), choice a: a. ShopView adds a suffix such as "-2" on Retry, in place of the last characters, so the reference stays within 21 characters. Staff never type it. The vendor invoice shows it as "QuickBooks reference" (S17-R1). The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 83 — Story 18 · how a vendor invoice held for an Accounting Hub account posts once the account is set (S18-R5, S18-R14)

- Asked: A vendor invoice is held because an Accounting Hub account is not set. Once the account is set, does it post by itself, or do staff send it again?
- Answer (2026-12-25T15:29 UTC), choice b: b. Once the account is set, a Retry shows on the vendor invoice. Only staff with See Financial Data and Vendor and order management › Create & Edit at that location can use it, and the vendor invoice posts once (S18-R5). Choose Vendor Charges Account opens Accounting settings and returns to the same vendor invoice, as Open Accounting Hub settings does. The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 84 — Story 18 · Retry before Other Vendor Charges is mapped in QuickBooks (S18-R15)

- Asked: Story 18 · Retry before Other Vendor Charges is mapped in QuickBooks (S18-R15)
- Answer (2026-12-25T15:29 UTC), choice a: a. "Vendor Charges Account Needed. Set the Other Vendor Charges account in Administration › Integrations › QuickBooks, then Retry." The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.
