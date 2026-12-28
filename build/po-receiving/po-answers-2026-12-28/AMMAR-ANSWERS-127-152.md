# PO and Receiving: Ammar's answers to questions 127 to 152 ("PO and Receiving questions"), as saved

## 127 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:08Z
Agreed. Nothing is sent and there is no QB Unexported badge. US bills go to QuickBooks without tax, as today, so there would be nothing on the bill. The same applies when the tax goes down and ShopView saves a linked credit. When staff later pay an additional vendor invoice that is only tax, that payment isn't sent to QuickBooks either and shows no error.

## 128 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:08Z
Agreed, as today: a part with no part number can't be received until staff type one. This covers work order, part sale and inventory lines, on Receive Parts and on the bulk receive page. Only ticked parts count. The save button is disabled with the tooltip "Enter a part number for every ticked part." It comes last in S6-R38's order, after the invoice date.

## 129 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:08Z
Agreed. Save shows "Couldn't save." with Try Again (S1-R21), with no new message. The part is gone from the list after the page is refreshed. "This part changed. Refresh to see the latest details. Your entries will be kept." isn't used here, because the entries can't be kept for a deleted part.

## 130 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:08Z
Agreed. Remove Item is greyed out on the last line of a PO that has a vendor invoice, with the tooltip "This PO has a vendor invoice, so its last line can't be removed." This is a small change from today, where the confirmation opens first and the error shows after staff confirm.

## 131 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:08Z
Agreed. Cancelling the carrier invoice box drops what was typed in it, so Receive Parts closes at once if nothing else was changed. If another field was changed, it still asks "Discard entered details?".

## 132 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Yes, the whole list stands. Every report and column under point 59 shows "Cost Pending" when a part has no known cost (S9-R14), so you can start the 12 tests from it. Revenue and labor columns keep their numbers. A total keeps its number with Cost Pending beside it. The Internal Work Orders columns apply where that report is available. Found parts stay as today, without Cost Pending. The tech plan names only three of these reports, so engineering still has to confirm that the build covers the rest. If anything changes, we will tell you here.

## 133 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a, for vendor invoice numbers longer than 21 characters. QuickBooks gets the last 21 characters. If another vendor invoice for the same vendor in the same QuickBooks company already uses that reference, Retry sends a new one with an ending such as "-2" in place of the last characters, still within 21 (S17-R1, question 81). The exact ending isn't a pass or fail point. The number in ShopView doesn't change. Your example, NAPA-2026-12-00088421, is exactly 21 characters, so it is sent in full and gets no ending. If staff confirmed two separate vendor invoices with that number, both bills keep it (S17-R3, S17-E1). For this test, use a longer number, such as NAPA-CALGARY-2026-12-00088421, and a second one with the same last 21 characters.

## 134 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Yes. A part can't be moved to a job that already exists. Only today's "Split work order" moves it, with its line, to a new work order. A received part keeps its original PO and vendor invoice (S7-R18, question 35). A work order that is invoiced, paid or closed can't be split, as today. Splitting one supplier line between a job and stock stays: staff change Qty Received on the two rows in Receive Parts (S7-R10). This is Product's decision, so your tests can follow it. Engineering only needs to check that the plan's word "reassign" doesn't add another move.

## 135 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a, in three parts. 1) SV-14244 and SV-14135 are live since version 26.52.4 on December 28. SV-14244 does what we said: an ordered part stays Awaiting (or Receive Later), can still be received, and stays on its PO when its line loses approval or is declined. 2) SV-14295 isn't built yet. It must ship before or with this feature, and engineering still has to give its release. Until it is in, hold the tests where a part is Requested or Quoted because of its sell price. 3) Rule P8 has no ticket of its own. This feature already covers it in Story 5 (SV-13718): after Delete PO or Remove Item, a part on a line that isn't approved goes back to Requested or Quoted, not Auth To Order (S5-R14, S5-R25, S1-R29). Test it there.

## 136 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Cancel takes effect as soon as staff confirm it, the same as on PO detail and the Receive tab (S5-R5, S6-R40). It doesn't wait for Receive Parts, so closing the window or a failed save doesn't undo it.

In your example, the PO shows Ordered 10, Received 0, Cancelled 4 and Outstanding 6. The PO's History records the Cancel with who and when. The 6 typed are not received until Receive Parts is saved, so they are still to come.

This is a job's PO, so the confirmation has the tick box "The job still needs these 4" (S5-R6):
- Ticked: the 4 go to Auth To Order as their own row, and the 6 stay on Receive.
- Unticked: the job's quantity goes from 10 to 6, and its price follows. The part stays on the job, because 6 are still to come. It is removed only when nothing is received and nothing is still to come.

On a stock PO there is no tick box.

The confirmation's words don't change, also when nothing has been received yet. If the Cancel itself can't be saved, nothing is cancelled.

## 137 | choice b | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
b. The whole line moves to Kenworth when the receipt is saved, as today. "The parts being received" in S6-R37 means the ticked part lines, not single units.

In your example, the PO shows the hoses under Kenworth: Ordered 10, Received 6 and Outstanding 4. The Kenworth vendor invoice has the 6. The 4 show under Kenworth on the Receive tab and on Kenworth's vendor copy. Napa no longer shows on that PO if none of its other parts are there.

Ticked lines move. Lines that aren't ticked stay with Napa. If some units of the line were received earlier from Napa, their Napa vendor invoice doesn't change.

If the 4 are still coming from Napa, staff change the vendor back on the part's row on the Receive tab (S1-R43). If they aren't coming at all, staff use Cancel.

This is only for a job's PO with one vendor. A stock PO keeps its vendor in Receive Parts.

## 138 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a, with one correction. The job takes all 5, as today. In your example, once the receipt is saved, the work order shows 5 filters Received at $8.00, so the customer's price is $40.00, and the job's cost is $25.00. The PO still shows Ordered 4 and Received 5. Nothing goes into stock.

The correction: staff can't lower the quantity on the work order afterwards, because it is locked once all of the part is received, as today. If the job doesn't need the fifth filter, staff return it from the work order, and the customer is then charged for 4. To avoid this, staff receive only what the client accepts (S6-R9).

The usual price rules still apply:
- If the cost changes at receipt, the sell price follows S9-R1.
- On a Fixed Line Total line, the line total doesn't change.
- On internal or no-charge work, the customer price stays $0.00.
- On an invoiced or paid job, the issued invoice and payments don't change.

## 139 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Delete PO works like Cancel on a partly received line (S5-R23, S5-R14).

Example: 10 ordered, 6 received, 4 still to come.
- The line counts as 1 in the message: "1 unreceived line will be removed. Received lines and their vendor invoices stay." It counts lines, not units.
- The line and its vendor invoice stay on the PO. PO detail shows Ordered 10, Received 6, Cancelled 4 and Outstanding 0.
- On a job, the 4 go to Auth To Order as their own row, and the 6 stay Received. This is the same as Cancel with "The job still needs these 4" ticked. Delete PO shows no tick box. If the job doesn't need the 4, staff delete that row from the job.
- With Require Ordering Parts off, the 4 go to Receive on no PO, with no Order button.
- If the job line isn't approved, S1-R29 decides the tab, as for any part that comes off a PO.
- On a stock PO, the 4 are cancelled and go to no tab.

With nothing left to come, the PO shows Fulfilled and leaves the Purchase Orders list. Search still finds it. The PO's History records the deletion and the 4 cancelled, with who and when.

## 140 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a, except for Vendor. The Receive tab follows the same locks as Receive Parts once the job is invoiced or paid.

Work order:
- Cost: read-only when it is filled in, with the note "Read-only: its work order is invoiced or paid." A missing or $0.00 cost can still be typed (S9-R30).
- Sell Price: read-only. A part that has a price keeps it. If it has no price, its first cost fills it in, as in Receive Parts.

Part sale:
- Cost: can be edited (S9-R36).
- Sell Price: read-only. It never changes.

Vendor, on both: a vendor that is already filled in is read-only, as on today's receive page, with today's tooltip "Locked: this part is already invoiced or paid". A part with Vendor Missing can still get its vendor with Assign Vendor. This is also the rule in Receive Parts. The one exception is after a full credit for the wrong vendor: staff choose the right vendor in Receive Parts (S13-R60).

Two kinds of part keep an editable cost on an invoiced or paid work order, because they take the cost they are received at: a part ordered again under S5-R24, and a part that came back after its vendor invoice was deleted or fully credited (S13-R59). Their sell price stays read-only.

The issued invoice and its payments never change.

## 141 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. The credit is divided in the same proportion as the freight shares saved on that vendor invoice. In your example, $7.50 comes off S2-1057 and $2.50 comes off S2-1060 (S11-R20). Each part rounds to the nearest cent, and the first line takes whatever is left, as when the freight was split (S10-R6).

A share that was never charged to a customer changes no job. That covers a stock line, an Internal or No Charge job, and freight saved without Charge freight to customers.

If staff already changed a job's Freight line by hand, the credited part comes off the amount that is there now, and the line is removed when nothing is left. If they deleted the line, nothing changes on that job.

An invoiced job keeps its Freight line. Needs Freight Review shows if that job's vendor freight is now below what the customer was charged, with that job's amounts (S11-R17).

If the freight was saved with Don't split, no job was charged, so the credit changes no job.

## 142 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Both follow the change. The difference is divided over the same parts in the same proportion as their saved shares, so each share becomes $10.00 and the Freight line on S2-1057 goes down to $20.00. An increase works the same way. Rounding is as in question 141. The Audit Log shows the old and new amounts.

"An edit doesn't re-split" (S10-R6) still means that an edit never makes a new even split. Changing a quantity or a cost, or setting a line to 0, leaves the shares as they are. Only a change to the freight amount changes them, so that they still add up to the freight (S10-R7).

It works the same on a paid vendor invoice, where the change saves as a linked credit or an additional vendor invoice. If that correction waits for Confirm Correction, the shares and the job change when it is confirmed.

On the job:
- If staff already changed the Freight line by hand, the difference is added to or taken off the amount that is there now. The line is removed when nothing is left.
- If staff deleted the line, or the freight was never charged to customers, the job doesn't change.
- An invoiced job keeps its Freight line. If the vendor's freight is now below what the customer was charged, Needs Freight Review shows on the vendor invoice's page, and on the linked credit if there is one (S11-R17).

Freight added in Edit Vendor Invoice to an invoice that had none, or changed on one saved with Don't split, is not split and not charged to customers.

## 143 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. Sell Price is only for a job's part. While Destination is Inventory, the Sell Price box is empty and read-only, even after a cost is typed.

The stock part's price follows its category's pricing matrix, or the default matrix if it has no category. A part with a Fixed Sell Price keeps its price (S9-R32). In the example, the new filter gets $15.00.

When staff change Destination:
- To a work order or part sale: the box opens, and the cost already typed fills in the Sell Price, as in S6-R44. Staff can change it.
- Back to Inventory: the box empties and is read-only again.

Staff without See Financial Data don't see Cost or Sell Price at all.

This limits S6-R44, which says staff can change the Sell Price, to job parts. The design lets staff type a price on an Inventory row; follow this note.

## 144 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. A ticked part needs a quantity above 0, as today. If it is 0 or empty, the save button is disabled with the tooltip "Quantity must be above 0." It shows after the other messages in S6-R38, so only once those are fixed. The part still counts in the button's number, for example "Receive Parts (2)".

Staff type a quantity, or untick the part if it didn't arrive. An unticked part stays on order and doesn't block saving.

The same applies to Save to Saved Invoice in Continue Receiving. Edit Vendor Invoice is different: a line there can be 0 (S13-R61).

## 145 | choice b | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
b. The stock goes into the part's default bin, as today and as on the bulk receive page. Quick Receive has no bin choice: its fields are the ones in S6-R44. Choosing the bin is only on Receive Parts, when receiving against a PO (S6-R4).

In your example, the 4 oil filters go into Bin A. If staff put them in Bin B, they change the bin quantities on the part from the Inventory page afterwards, as today.

A new part number goes into the location's default storage bin.

If staff want to choose the bin while receiving, they use a stock PO and Receive Parts instead.

## 146 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. "Phoned in at" takes a date and a time, in the location's time zone. It starts on now, and staff can change it to an earlier day. A date or time in the future can't be saved. When the call was on the same day as the recording, the text stays as in the PRD: "Phoned in at 09:00, recorded 12:14 by Dana Wells". When it was on another day, both dates show too, on the PO, in its history and in the Parts Missing window. The exact date format isn't a pass or fail point. The Overdue clock still starts when staff record the order, not at the time of the call (S1-R7).

## 147 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a, with one change for discounts.

Create Credit on the vendor invoice has a row for each vendor charge, under the charge's own name, for example Handling. It works like the Freight row: the amount not yet credited is filled in as its price, staff enter quantity 1 and can lower the price. A credit for a charge only needs no part row. The original vendor invoice doesn't change (S7-R9), and the credit goes to the Other Vendor Charges account, like the charge (S18-R2, S18-R13). It doesn't change part cost, stock or any job.

The change: a discount has its own row too, under its own name, with the price empty. Staff type the rest of the discount there as a positive amount, with quantity 1. They don't put it on a part, freight or charge row, because that would post it to the wrong account. For example, with $200.00 of parts and a $250.00 discount, staff enter -200.00 on the vendor invoice, then credit $50.00 on the discount's row.

If the vendor sent no credit and the charge was just typed wrong, staff correct it with Edit Vendor Invoice (S13-R16, S13-R61).

## 148 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. The credit's row on Returns › Credits shows the QB Unexported badge, with the reason and Retry under it, beside its Unapplied or Applied marker (S17-R1, S17-R4). When Retry works, the badge, reason and Retry go. If it fails again, they stay.

It is also listed on Reports › QB Unexported, on the Vendors tab with the type Credit, as today, with Export and Mark as Exported.

Retry, Export and Mark as Exported need See Financial Data and Vendor and order management › Create & Edit at that location, as for a vendor invoice. Other staff see the badge, the reason and the report row, but not the buttons.

This is the same for every vendor credit, including one from a return. The original vendor invoice's row doesn't show the credit's problem. An additional vendor invoice has its own row on Vendor Invoices, so its badge shows there.

The message after saving stays "Correction 88421-C1 saved." The problem doesn't stop staff from applying the credit in ShopView (S17-R4).

## 149 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. It shows no Posted, only Unpaid, Partial or Paid, because ShopView never sent it (S13-R62). The QB Unexported badge goes.

ShopView doesn't check QuickBooks for it (S13-R64). A later edit, Continue Receiving or delete changes only ShopView, and no second bill is made. The blue message in Edit Vendor Invoice doesn't show (S13-R67), and the delete confirmation leaves out "This vendor invoice is posted. It is deleted in QuickBooks or reversed in Accounting Hub." Staff make the same change in QuickBooks themselves, because they typed the bill there.

Two things to know when testing:
- Once it is paid, a change to its total saves as a linked credit or an additional vendor invoice. That is its own document, so it still goes to QuickBooks (S17-R1).
- As today, a payment for only this vendor invoice can't be sent, because ShopView has no linked bill. The payment shows on Reports › QB Unexported, and staff enter it in QuickBooks and choose Mark as Exported there too.

This is only for a vendor invoice ShopView never sent. If ShopView had already sent it and staff choose Mark as Exported on a later failed update, it stays Posted and later changes are sent as usual.

## 150 | choice c | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
c. On the Receive tab and in Receive Parts, Sell Price is read-only for a part on a Fixed Line Total line, as on the Requested tab and the work order. It shows the part's share of the fixed amount.

Quick Receive works the same for every job part: it needs a Sell Price (S6-R46). On a work order with more than one line, staff choose the line only when they save, so ShopView can't tell earlier that the line has a Fixed Line Total. Staff rarely have to type it, because the cost fills it in. If Cost is blank, they type a price.

After saving, the part shows its share, not the price from Quick Receive, and the line total stays the same. Example: a $250.00 Fixed Line Total line, and staff save a sensor with a Sell Price of $90.00. The line still totals $250.00, and the sensor shows its share.

With several parts on the line, the shares follow the parts' costs, so they can move when a part is added or its cost changes.

A Fixed Labor line is different: its part prices can be edited as usual.

## 151 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. It is blocked by any return or credit linked to the vendor invoice, as Delete Vendor Invoice is (S13-R57). That includes a part returned from the work order. In place of the button, staff see:

"This vendor invoice has a return or credit. Correct the invoice number, or cancel the return if its credit isn't posted yet."

If the number was mistyped, staff use Correct Number, which clears the hold (S13-R19).

If it is a real duplicate and the return's credit isn't posted yet, staff cancel the return in its ⋮ menu on Returns, as today. The menu says Cancel Return for a return made with Create Return, and Delete Return for a part returned from the work order. In your example, Cancel Return puts the filter back into stock. With no other return or credit on it, Not A Separate Vendor Invoice and Delete Vendor Invoice are then both available again, under their usual rules.

Once the credit is posted, both stay blocked and the vendor invoice stays.

If a job on the receipt is also invoiced, or its stock was also used or sold, this message shows instead of "Some parts on this receipt are invoiced or used..." (S13-N4), because Delete Vendor Invoice isn't available either.

## 152 | choice a | by u_CzFQ4fY7nMOtw5c5DI31HA | saved 2026-12-28T16:23Z
a. The column shows "1 Part Waiting". The link opens Receive Parts with the hose listed, and its PO shows a dash. The hose is ticked if it has a vendor. If its vendor is missing, it is listed unticked with Assign Vendor.

The column counts every part of that work order still waiting to be received, on any PO or on none. Example: one part on a PO and one on no PO shows "2 Parts Waiting".

The dash shows only when nothing is waiting. So "or the work order has no PO" in S12-R9 doesn't apply to a part waiting on no PO.

Parts still on Requested or Auth To Order don't count, as today. The same applies in Tech View. Staff who can't receive the work order's parts see the same text, not a link.
