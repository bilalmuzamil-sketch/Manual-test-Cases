# PO and Receiving: Ammar's newer answers on "Fast POs PRD Review" (saved after 27 Dec 2026 21:26 UTC)

## q27 | choice A | saved 2026-12-28T16:23Z v1
A. "The same company books" means locations in the same organization that share one Accounting Hub workspace or one QuickBooks company. Where there is no connection, compare all locations in the same organization. Locations in different organizations are never compared.

At another location on the same books, the receipt and stock save and the new vendor invoice is held (S13-R18). At the same location, S13-R4 applies instead. The same rule covers stock, work-order and part-sale POs, so the difference you saw between stock and work-order POs goes away.

## q36 | choice B | saved 2026-12-28T16:23Z v1
B. On a Fixed Line Total line, a new cost never reprices a part from a matrix or tier, and the line total stays the same. Only the cost changes. Each part shows its share of the fixed amount, never a blank. With one part, the share stays the same. With several, the shares follow the parts' costs, so they can move between parts.

In your example, the part on the $300.00 line does not go to $360.00, and the line stays at $300.00. The Fixed Line Total sentences in S9-R20 and S9-E2 don't apply. This also replaces our December 22 reply to engineering (question 13) that a part with no price stays unpriced.

## q44 | choice A | saved 2026-12-28T16:23Z v1
A. The part goes on the job's existing PO, as a new vendor order on it (S3-R11), whether staff choose Save & Close or Save as Draft. It keeps that PO's number. Stock on the same New PO goes on one inventory PO. After saving, the message shows once for each PO, with its number.

Two exceptions stay as written:
- A work order that already had several POs at release: the part goes on its most recently created PO (S15-R22).
- A reserved PO already marked Placed after a phone order: it keeps its number and the part goes on it, so the job can list two POs (S3-R17).

## q45 | choice A | saved 2026-12-28T16:23Z v1
A.
- More of a part already on the paid or closed invoice: staff raise Qty Received with Edit Vendor Invoice. Stock and job cost move once, and the difference goes on a linked additional invoice, suggested as 88200-A1. The quantity comes off what is left to receive on the PO. This needs See Financial Data and Vendor and order management › Create & Edit.
- A part that comes with its own vendor invoice: receive it under that invoice's number.
- A different part printed on the paid or closed invoice: not possible in this release. Staff don't add -1 or -2 to the number to get around it.

In a closed period, the correction waits for Confirm Correction, and stock and job cost don't change until then. It is dated in the first open period. This wait is only for shops using Accounting Hub with period closing; QuickBooks shops don't have it (S9-R13).

## q78 | choice B | saved 2026-12-28T16:23Z v1
B. Keep today's question "Turn off Require Ordering Parts?" with Turn off and Cancel. Nothing changes until staff choose Turn off. Two lines are new:
- "Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today." replaces "Parts already on a work order keep the state they are in."
- "[N] parts at this location are affected by this requirement today." counts only the parts that will move. "No record is changed by this switch." is dropped.

The design's one-line "is now off" message isn't used. Turning the setting on keeps today's text.

## q94 | choice A | saved 2026-12-28T16:23Z v1
A. On a job's PO, Destination starts as Inventory, and staff can choose this job or another one.
- This job: the part goes on this PO.
- Another job: the part goes on that job's own PO, using the existing one if there is one.
- Inventory: each save puts the stock on a new inventory PO with that order's vendor, never on the job's PO.

A work order is offered only if it has an Approved line, and a part sale only if it is authorized. Staff also need that job's ordering permission. Without it, they can choose only Inventory. On an inventory PO, stock goes on that same PO.

## q100 | choice B | saved 2026-12-28T16:23Z v1
B. No new way is added. The part stays on Auth To Order (or on Receive with Require Ordering Parts off) until someone orders and receives it, because it is still on the customer's invoice. If the job really doesn't need it, the invoice is wrong. Staff correct it as today: reverse the payment and the invoice, or reopen a closed job, then delete the part from the job, and it leaves Tasks. Before the job is invoiced, staff untick "The job still needs these" or delete the part, so it never reaches the tab. When we said in question 16 that staff delete a part the job no longer needs, that is for jobs that aren't invoiced, paid or closed (item 12 of our PRD comment).

## q101 | choice A | saved 2026-12-28T16:23Z v1
A. Once a PO has no lines and all its vendor invoices are "Cancelled: Not A Separate Vendor Invoice", it leaves Purchase Orders, Drafts and the Receive tab. It isn't deleted. It shows Fulfilled, not Parts Missing, and still opens from search and from its vendor invoice, like the PO in item 7 of our PRD comment.

If a part is added to it later, the PO is listed again like any PO with that part on it.

One exception: a PO placed by a phone order stays listed with Parts Missing until Order Details Complete, because a real order is still open (S4-R13).

This replaces the part of questions 20, 56 and 77, and of items 9 and 48 of our PRD comment, that kept this PO listed. The rest of those answers stays the same.

## q102 | choice A | saved 2026-12-28T16:23Z v1
A. All ten are right, and we'll put them in the PRD comments. More exact wording for four:
- 2: an empty PO whose phone order is already marked Order Details Complete also counts here, so a part added later is Draft. Only a phone order still missing its details shows the part as Ordered.
- 4: the Freight line needs Charge freight to customers ticked and a share above $0.00. The Internal and No Charge part starts once Internal Work Orders is released.
- 6: this covers all 15 points now listed in question 40. Our note there said 14.
- 8: adding the part to a Draft PO doesn't count as ordered. Once Tasks has reloaded its list, staff can order the part again.

## q103 | choice A | saved 2026-12-28T16:23Z v1
A. The change wasn't meant to be undone. Order works as released in 26.52.4:
- It works on an Approved or a Complete line, also when the whole work order is Complete.
- Ordering doesn't reopen the line or the work order.
- It stops once the work order is invoiced, paid or closed. The only exception is the parts S5-R24 names: a quantity Cancel sends back, and a part that comes off its PO by Delete PO, Remove Item or Undo Placement. Order still places those.

This is the same for the part's own Order button, the bulk bar's Order and Order on Tasks. The Complete wizard and completing a work order still order parts on Approved or Complete lines, as in question 11.

For testing, read these PRD sentences this way:
- S5-R24 and section 2: Order is refused on an invoiced, paid or closed work order, not on a Complete one.
- S4-R19: Order staying on a completed line is how it works today, not a change.
- S1-R20, S1-R29, S5-R14 and S5-R25: "approved line" means an Approved or Complete line, also on a Complete work order.

With Require Ordering Parts off, these parts go to Receive instead and have no Order button (S1-R15).

New parts are different: Destination still doesn't offer a Complete work order (S13-R9).

The PRD text stays as it is. This answer is the one to follow, also where the tech plan keeps the old block.
