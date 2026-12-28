# PO and Receiving: Ammar's answers q104 to q113 on "Fast POs PRD Review" (cards 86 to 95), saved 28 Dec 2026 16:55 UTC

## q104 | choice A | saved 2026-12-28T16:55Z v1
A. Keep it as today. On a closed Internal or No Charge work order, staff can fill in an empty part number without reopening the job. This is the same as on an invoiced or paid job.

- Empty number: can be typed wherever the number is edited in this feature: on Tasks (Requested, Auth To Order and Receive tabs), in Receive Parts and on PO detail. The usual permissions apply. The part needs a number before it can be received (question 128 on the PO and Receiving page).
- Filled number: read-only, with the tooltip "The part number can't be edited once the work order is closed." To change it, staff reopen the work order from the Finance tab, as S14-R1 says. Once any of the line is received, it can't be changed.

The closed tooltip shows only on a filled number. Where S14-R1 and section 8 say "filled or empty", follow this answer.

## q105 | choice A | saved 2026-12-28T16:55Z v1
A. On a placed stock PO, only the part number and quantity can be edited on PO detail, until any of the line is received. The Edit Order Item window goes away. This is a change from today.

Where staff change the other fields:
- Cost: on the Tasks Receive tab, or in Receive Parts when the part arrives. It needs See Financial Data.
- Description, category and manufacturer: on the part itself, from the Inventory page. For a new part number, that is after it is received.
- Core charge: it can't be edited on the PO line. Before anything is received, staff use Remove Item, then Add Part with the right core. After receipt, a line that already has a core keeps its Core charge field in Edit Vendor Invoice (question 5).

Remove Item and Add Part is also the way to fix a new part's description, category or manufacturer before it arrives. The new line is Draft until staff choose Order on PO detail or receive it (S2-R4). Remove Item needs Vendor and order management › Delete, and the Core field needs See Financial Data, as today.

In S14-R1, "Inventory PO lines work as today" is about the part number only.

## q106 | choice A | saved 2026-12-28T16:55Z v1
A. When staff enter or correct the cost after receiving, and the part is at or below zero, Avg Cost becomes the cost they entered: $20.00 in your example. It is the same result as having the right cost there when the parts were received, and the same idea as question 54 on the PO and Receiving page.

- A missing cost entered later works the same way. If the 2 parts came in with no cost and staff then enter $10.00, Avg Cost is $10.00, not $0.00.
- The stock part's sell price follows the new Avg Cost through the pricing matrix, as today. A Fixed Sell Price stays.
- S9-R24, which keeps the price after a correction, is for parts on a job, not for the stock part's own price.
- Units already used keep the cost they were used at (S9-R12, and item 45 of our PRD comment).
- If a later delivery with a cost has already set Avg Cost, and the part is still at or below zero, Avg Cost stays at that later cost.
- If the part is above zero when the cost is entered or corrected, question 54 applies.

For this feature, Avg Cost staying at $10.00 in your example, or at $0.00 for parts received with no cost, is a fail.

## q107 | choice A | saved 2026-12-28T16:55Z v1
A. As today: Receive on the Purchase Orders list and on PO detail shows only to staff with Vendor and order management › Create & Edit (S15-R29). This includes a PO with no lines. Ticking POs for Receive Selected needs the same right (S15-R26).

Staff who have only Work orders › Order parts receive from the work order, the Work Orders list or Tasks. Staff who have only Part sales › Create & Edit receive from the part sale or Tasks.

S16-R20 is about the lines once Receive Parts is open, not about who sees the button. In its example, that person opens Receive Parts from Tasks or the work order, can receive S2-1057's radiator, and sees any inventory line there as read-only.

Question 43 on the PO and Receiving questions page stays right for the Work Orders list and Tasks. Its PO detail part has no separate effect: everyone who sees Receive there already has Create & Edit, so they can change the vendor. There is no case to test there for staff without that right.

Cancel on PO detail doesn't change: it needs only the right to receive the line (S5-R5).

## q108 | choice A | saved 2026-12-28T16:55Z v1
A. The PRD's rule is right, and it matches the work order's Edit Part window today.

For a vendor part on a work order or part sale:
- The description can be changed before and after receipt, also when only some of the part has arrived.
- Once the job is invoiced, paid or closed, it is read-only, also when it is empty.

The description of an inventory part and of a core stays read-only.

Please test Receive Parts and the Tasks Receive tab in this feature against this rule. SV-14827 is about today's Receive Parts window and isn't built yet. It should follow the same rule, so that staff don't get one rule now and another when this feature ships.

## q109 | choice C | saved 2026-12-28T16:55Z v1
C. Staff on a phone get the same Receive Parts window as on a computer. This feature has no phone design for it, and today's receive page doesn't stay for phones (S6-R25).

They can still receive: the window opens, they can scroll to every field, and they can save. Please check only that on a phone. How it looks or how easy it is to use there isn't a pass or fail point. If the build keeps today's layout with one block per part on a small screen, that's fine, but it isn't required.

A proper phone design comes later. "Phone/tablet receiving remains out of scope" in Story 6 means no phone design, not that receiving is blocked on a phone.

This is a change from today, because today's receive page fits a phone screen.

## q110 | choice A | saved 2026-12-28T16:55Z v1
A. Keep it as today. Deleting an ordered part from a part sale needs Part sales › Delete. Staff without it don't see the delete icon.

This also applies to a partly received part on a part sale, so it changes our answer to question 18 for part sales. The rest of that answer stays.

A work order doesn't change: it needs only the right to edit the work order, as S5-R21 says.

Cancel is separate. It needs only the right to receive the line (S5-R5), on part sales too.

## q111 | choice A | saved 2026-12-28T16:55Z v1
A, the same as question 83. Once a PO has no lines and nothing is left on any of its vendor invoices, it leaves Purchase Orders, Drafts and the Receive tab. Nothing is left on a vendor invoice when it is credited in full, when all its lines are 0, or when it is "Cancelled: Not A Separate Vendor Invoice".

The PO isn't deleted. It shows Fulfilled, not Parts Missing, and still opens from search and from its vendor invoice. The original vendor invoice and its credit don't change.

It is the same if staff move the returned lines by changing the vendor on the Receive tab instead of in Receive Parts.

If a part is added to the PO later, it is listed again like any PO with that part on it. The exception from question 83 also applies: a PO placed by a phone order stays listed with Parts Missing until Order Details Complete.

On a job's PO, choosing the right vendor doesn't empty the PO, because the lines stay on it (S13-R60). If staff instead delete the returned part from the job and that leaves the PO with no lines, the same rule applies.

This replaces the part of questions 20 and 56 that kept such a PO listed.

## q112 | choice A | saved 2026-12-28T16:55Z v1
A, with one correction about Unpaid. Staff open Edit Vendor Invoice on the extra carrier invoice, set Subtotal to $0.00, check that Tax is $0.00 too, and save. It saves in place, with no linked credit. This needs See Financial Data and Vendor and order management › Create & Edit.

Nothing is owed on it, so it leaves the vendor's Unpaid Invoices list and can't be picked for a payment, as today for a $0.00 vendor invoice.

The correction: on Vendor Invoices it stays listed with Total Cost $0.00 and the status Unpaid, also as today. That keeps it open to edit if the wrong one was cleared.

If its bill was already sent to QuickBooks, the bill is updated to $0.00, after the usual check in QuickBooks (S13-R64). In Accounting Hub, its entry is reversed (S13-R61).

The subtotal above $0.00 in S10-R3 is only for saving a new carrier invoice. If the extra invoice is already paid, partly paid or in a closed period, item 50 of our PRD comment applies.

## q113 | choice A | saved 2026-12-28T16:55Z v1
A. The Vendor Invoices list and the vendor invoice's page use the same words:
- Not sent because of a problem: "QB Unexported", with the reason and Retry under it, instead of "Failed". Retry needs the same rights in both places (S17-R4).
- Sent: "Posted", beside Unpaid, Partial or Paid (S13-R62).
- Being sent: "Syncing…", with no Retry while it shows.

The release also has a "Blocked" label, for a document waiting for an earlier one that failed. A vendor invoice shows "QB Unexported" with the reason instead of that too.

If a vendor invoice was already sent and a later update fails, it shows both "Posted" and "QB Unexported", as in question 149. After Mark as Exported, "QB Unexported" goes.

"QB Unexported" and "Posted" don't depend on the new labels being switched on. "Syncing…" is not needed to pass a test while they are off.

This is only for vendor invoices. Vendor credits follow question 148. Customer invoices, payments and deposits keep the labels from SV-12369.
