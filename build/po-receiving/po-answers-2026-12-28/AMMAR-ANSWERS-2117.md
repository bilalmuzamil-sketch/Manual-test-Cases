# Ammar Mughamis, answers of 28 Dec 2026, 21:17 UTC (read 21:35 UTC). The texts are data.

## Page "Fast POs PRD Review" https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn (R = card number on the page)

### R96 (q114): A credit for a lower price would take the parts out of stock
Story: Story 7
Today: A new credit made with Create Credit treats the parts as sent back. Example on Production, December 28: 12 filters in stock. The vendor gives $0.50 back on 2 of them and the shop keeps them. We posted a credit for 2 at $0.50, and stock went from 12 to 10.
PRD: S7-E3 says a price-only credit changes the money "without reducing physical quantity", so stock should stay 12. But S7-R8 says the credit starts "on today's Create Credit page". That page has no choice for "price only", and it takes the parts out of stock.
Context: A credit recorded on an existing return, from Returns, doesn't take stock off again (we read this in the code). The problem is only a new credit made with Create Credit.
Question: How do staff record a credit for a lower price when they keep the parts?
Options: ["With Edit Vendor Invoice: they lower the unit cost, and no stock moves. On a paid invoice that saves a linked credit (S13-R16). On an unpaid invoice the cost changes in place, with no separate credit (S13-R61). Create Credit stays for freight, vendor charges and discounts (questions 55 and 147 on your PO and Receiving page), and for parts that went back and have no return yet.", "On Create Credit, each part row gets a choice: \"Parts returned\" or \"Price only\". Price only never moves stock.", "Create Credit opened from a vendor invoice never moves stock. Parts go back only with Create Return. Create Credit opened from Returns works as today."]
Recommendation: A. Nothing new to build, and Avg Cost follows.
References: S7-R8, S7-R12, S7-R13, S7-E3, S13-R16, S18-R9, S13-R61

**ANSWER A:** A. Staff keep the parts, so they lower the unit cost with Edit Vendor Invoice. In your example, the vendor invoice line has 2 filters, and staff lower its unit cost by $0.50. Stock stays at 12, and Avg Cost follows.
- Unpaid vendor invoice in an open period: the cost changes in place, with no separate credit (S13-R61).
- Paid, partly paid or in a closed period: it saves a linked credit for $1.00, plus its tax. Staff can type the vendor's own credit memo number (S13-R16). In a closed period, it first waits for Confirm Correction where S9-R13 applies, and Avg Cost changes then.

If the vendor lowers the price of only some units on a line, staff lower the line's unit cost until the total drops by the vendor's credit.

Create Credit still takes parts out of stock, as today. It is for parts that went back and have no return yet, and for freight, vendor charges and discounts (questions 55 and 147), which move no stock.

### R97 (q115): Correcting a cost on the vendor invoice after the job is invoiced
Story: Story 9
Today: The job keeps its old cost. Example on Production, December 28: work order S1-2317 is invoiced, with a part at cost $80.00 and price $120.00. We corrected the unpaid vendor invoice to $93.00. The part on the job still shows cost $80.00 and margin 33%.
PRD: S9-E3 says to "update the inventory or job cost by $13" while the issued invoice stays the same, so the job's cost would become $93.00. But S9-R30 keeps a filled cost locked on an invoiced job when parts are received, and S13-R59 keeps the cost when a vendor invoice is deleted or credited, until the part is received again. "Changes from today" doesn't list a change here. S9-E3's example is a paid vendor invoice and ours was unpaid. The question covers both.
Context: This is about a part bought for the job. Stock parts already used keep their cost, as you decided in item 45 of your PRD comment. Question 140 on your PO and Receiving page is about typing a cost on Tasks, not about correcting the vendor invoice.
Question: Is this change intended?
Options: ["Yes, it's intended: the part's cost and the profit reports take the corrected cost ($93.00), on work orders and part sales. The sell price and the customer's invoice don't change. List it in \"Changes from today\".", "No, keep it as today: once the job is invoiced, paid or closed, its cost doesn't change. Only the vendor invoice changes, or its linked credit or additional invoice if it is paid. S9-E3 is corrected."]
Recommendation: A. S9-E3 says it directly, and the profit is then right.
References: S9-E3, S9-R12, S9-R18, S9-R30, S13-R59

**ANSWER A:** A. This is intended, and it is a change from today. When staff correct the cost of a part bought for a job on its vendor invoice, the part's cost on the job changes too, even when the job is invoiced, paid or closed. It works the same on work orders and part sales.

In your example, the part's cost becomes $93.00 and its profit goes from $40.00 to $27.00, on the job and in the profit reports. The $120.00 sell price, the customer's invoice and its payments don't change.

It is the same if the vendor invoice is paid: the $13.00 goes on the linked additional invoice. A correction waiting for Confirm Correction changes the job only once it is confirmed.

S9-R30 is about receiving, and S13-R59 is about deleting or crediting in full. Both stay as they are.

### R98 (q116): A part that isn't on order when its job is invoiced
Story: Stories 1 and 5
Context: There is no Tasks page today. On Production, an invoiced job shows such a part as Auth To Order, with no Order button (S1-2294).
Question: On an invoiced, paid or closed job, which parts that aren't on order show on Auth To Order and can be ordered?
Options: ["All of them, whenever they came off the PO, and also a part that was never ordered. With Require Ordering Parts off, they show on Receive.", "Only a part that came off its PO, or was cancelled, once the job was Complete or later (S5-R24). For any other part, staff reverse the customer's invoice first.", "Only a part that came off its PO, or was cancelled, after the job was invoiced, paid or closed (S1-R29). For any other part, staff reverse the customer's invoice first."]
Recommendation: A. No billed part gets lost. It fits your answer to question 82, and adds to the exception in question 85.
References: S1-R29, S5-R24, S8-R16

**ANSWER B:** B. S5-R24 decides this, as in question 85, and S1-R29 is read the same way. On an invoiced, paid or closed job, a part shows on Auth To Order and can be ordered only if it came off its PO, or was cancelled and is still needed, once the job was Complete or later.

In your example, the hose came off while S2-1057 was Complete. It stays on Auth To Order after the job is invoiced, until someone orders and receives it. With Require Ordering Parts off, it shows on Receive instead, with no Order button.

Any other part that isn't on order leaves Auth To Order once the job is invoiced, and Order is refused, as today. That covers a part that was never ordered, or that came off its PO before the job was Complete. To order it, staff first reverse the payment and the invoice, or reopen the closed job.

### R99 (q117): Another job's part added on a PO placed by phone
Story: Stories 2 and 4
Context: There is no picture because this isn't in ShopView yet. Item 14 of your PRD comment answers this for stock (Ordered), not for another job's part.
Question: How does the other job's part show?
Options: ["As Ordered, with the phone order's vendor and time, the same as stock in item 14. The other job's PO doesn't get Parts Missing.", "As Draft on the other job's PO, until staff order it there."]
Recommendation: A. The vendor already has the order.
References: S2-R29, S4-R13, S4-R14, item 14 of your PRD comment

**ANSWER A:** A. The part shows as Ordered on S2-1060's own PO, because the vendor already has the order. It is saved there as its own order, with the phone order's vendor and phoned-in time, the same as stock in item 14 of our PRD comment. There is no Order step.

S2-1060's PO doesn't get Parts Missing or Order Details Complete because of this part. If S2-1060 has no PO yet, it gets one. The message is "Saved PO S2-1060 as ordered with [vendor]."

PO S2-1057 keeps Parts Missing, and Order Details Complete there still needs a part on that PO (S3-R25).

Once Order Details Complete is done on S2-1057, a part added from it for S2-1060 is Draft until staff order it.

### R100 (q118): A billed part that never arrived before the vendor invoice was paid
Story: Story 13
Context: There is no picture because this isn't in ShopView yet.
Question: What do staff do with the pads?
Options: ["Staff delete the payment, receive the pads with Continue Receiving, then pay again (S13-N3). If the invoice can't be made unpaid, for example because its period is closed, option C applies.", "Edit Vendor Invoice on the paid invoice also lists the parts still to come on its POs, at 0. Staff raise Qty Received, and the amount goes on the linked additional invoice. This changes the last point of your answer to question 41.", "They can't be received in this release. Staff cancel them on the PO. For stock, they add the quantity by hand."]
Recommendation: A. It needs nothing new and fits your answer to question 41.
References: S13-N3, S13-N5, S13-R16, S13-R72, S5-R5

**ANSWER A:** A. Staff delete the payment, so invoice 88210 is unpaid again. They receive the pads on it with Continue Receiving (S13-N3), then pay it again for the new total. The pads' stock or job cost is added then. If that payment also covered other vendor invoices, those open again too, and staff pay them again.

This fits question 41: a different part can't be received while the invoice is paid.

If the payment can't be deleted, or the invoice's period is closed, the pads can't be received on 88210 in this release. Staff cancel them on the PO (S5-R5):
- For stock, they add the quantity by hand in Inventory, as today.
- For a job, they untick "The job still needs this 1" when cancelling, add the quantity by hand in Inventory, then add the pads to the job from stock. On an invoiced, paid or closed job, that box can't be cleared (S5-R6), so staff first reverse the invoice or reopen the job, as today.

Staff don't add -1 or -2 to the number.

### R101 (q119): Which PO a new part goes on when a job has more than one
Story: Stories 3 and 15
Context: There is no picture because this isn't in ShopView yet.
Question: When a job has more than one PO, which one does a new part go on?
Options: ["The job's most recently created PO, whether it got its POs before or after release. A PO that belongs to another job doesn't count: if the job has no PO of its own, it gets one. One exception: Add Part on a PO of that job puts the part on that PO.", "Always the job's most recently created PO, also with Add Part on an older one. This changes your answer to question 76.", "For a job that gets a second PO after release, the PO with the job's own number. Jobs that already had several POs at release still follow S15-R22."]
Recommendation: A. One rule for all jobs, and staff get the part on the PO they are looking at.
References: S3-R2, S3-R11, S3-R17, S7-R18, S15-R22

**ANSWER A:** A. A new part goes on the job's most recently created PO, whether the job got its POs before or after release (S15-R22). It doesn't matter whether that PO has the job's own number. In your example, if I2-1050 was created after PO S2-1057, the hose goes on I2-1050. This is the same from the work order, Tasks and New PO.

A PO made for another job doesn't count, even if a split line left a part of this job on it (S7-R18). If the job has no PO of its own, it gets one.

Two exceptions stay:
- Add Part on one of the job's POs, for that same job: the part goes on that PO (question 76).
- A part entered on a reserved PO already placed by phone goes on that PO (question 39, S3-R17).

### R102 (q120): Add Part and Receive on a PO that shows Fulfilled
Story: Stories 2 and 13
Context: There is no picture because this isn't in ShopView yet. Question 89 says who sees Receive, also on a PO with no lines, but not whether it shows on a Fulfilled one.
Question: Do Add Part and Receive show on the page of a PO that shows Fulfilled?
Options: ["Add Part shows in both cases, under the usual rules (not on an invoiced or paid job). The PO is listed again once a part is added. Receive shows once the PO has a part to receive.", "Neither shows. Staff use a new PO. For question 87, they add the right part first, then remove the wrong one.", "Add Part shows only on the PO with no parts. For question 87, staff add the right part first, then remove the wrong one."]
Recommendation: A. It fits your answers to questions 83, 87 and 93.
References: S2-R4, S2-R29, S5-R12, S5-R25, S6-R15, S15-R28

**ANSWER C:** C. Add Part shows on a PO with no parts, even when it shows Fulfilled (questions 83 and 93). The usual rules apply, so it is disabled on an invoiced or paid job. Once a part is added, the PO is listed again.

When a PO has parts and all of them have arrived or were cancelled, Add Part doesn't show, as today (S2-R4). So for a wrong core on a stock PO whose other parts have all arrived, staff add the right part first, then use Remove Item on the wrong one. If they removed it first, they use a new PO.

Receive doesn't show while a PO shows Fulfilled, as today. It shows again once a part is added. A stock PO with no parts that doesn't show Fulfilled, such as a new Draft, still has Receive (S6-R15).

### R103 (q121): A second order from the same vendor on the same PO
Story: Stories 3, 4 and 5
Context: There is no picture because this isn't in ShopView yet. ShopView has no undo for an order today.
Question: Is each new order from the same vendor its own order?
Options: ["Yes. Only a receipt on that same order turns off its Undo Placement, so the hose can be undone.", "No, there is one order per vendor on a PO. Once anything from Napa has arrived, no Napa part on that PO can be undone."]
Recommendation: A. It fits S3-R11 and S4-R5, and lets staff fix a mistake.
References: Section 5, S3-R11, S4-R5, S5-N1, S5-N5, S13-R60

**ANSWER A:** A. Each time staff place an order with a vendor, it is its own order on the PO, even if that vendor already has one there (S3-R11, S4-R5). Only a receipt on that same order turns off its Undo Placement (S5-N1).

In your example, Napa has two orders on S2-1057: Monday's radiator and Wednesday's hose. The radiator has arrived, so its order can't be undone. The hose can still be undone, with a reason, until any of Wednesday's order is received. Undoing it doesn't change the radiator.

Parts from the same vendor ordered together on this PO are one order. Once any of them has arrived, none of that order can be undone. Staff use Cancel for what is still to come.

### R104 (q122): What Create Return and Create Credit fill in from a vendor invoice
Story: Story 7
Context: We saw this on Create Credit. For Create Return we read in the code that it starts the same way. For freight and vendor charges, you already answered this in questions 55 and 147 on your PO and Receiving page.
Question: What do these pages fill in when they start from a vendor invoice?
Options: ["Each line's billed cost, and the quantity not yet returned or credited, which is also the most staff can enter. If the same part is on two lines, both can be returned; today Create Return refuses the same part twice (we read this in the code).", "Only the vendor and the list of lines. Price, quantity and everything else stay as today, with no limit."]
Recommendation: A. Staff ask the vendor for what was billed.
References: S7-R8, S7-R9, S13-R1

**ANSWER A:** A. When staff choose a line, these fill in, on Create Return and on Create Credit:
- Price: the cost billed on that line, not Avg Cost. Staff can change it, as today.
- Quantity: what isn't returned or credited yet on that line. This is also the most they can enter, and they can lower it.

If the line was corrected, both use the corrected figures. A line with nothing left can't be chosen.

In your example, 2 filters billed at $10.00 fill in as 2 at $10.00, so $20.00. Above the limit, nothing saves and Quantity shows "Only [N] left to return or credit on this line."

A line staff don't choose isn't returned or credited. If the same part is on two lines, both can be chosen, each with its own cost and limit. A core row works the same way, with its billed core charge.

Create Return and Create Credit started from Returns stay as today.

### R105 (q123): Tax on a credit for freight or a vendor charge
Story: Stories 7 and 10
Question: Does the tax filled in on Create Credit include the freight, vendor charge and discount rows?
Options: ["No. It is filled in from the part rows only. Staff can still type the tax.", "Yes, the rate applies to every row. Staff correct the tax if needed."]
Recommendation: A. It matches how the vendor invoice was taxed.
References: S6-R19, S7-R8, S18-R9

**ANSWER A:** A. No. When Create Credit starts from a vendor invoice, Tax is filled in from the part rows only, including their cores. Freight, vendor charge and discount rows don't change it. This matches how Receive Parts fills in the tax (question 52).

In your example, with a vendor rate of 10%:
- A $10.00 freight credit alone fills in $0.00 of tax, so the total is $10.00.
- $5.00 of parts plus $10.00 of freight fills in $0.50 of tax, so the total is $15.50.

Staff can still type the tax, as today, if the vendor's credit shows a different amount.

### R106 (q124): Clicking Order while a row has a change that isn't saved
Story: Stories 1 and 2
Context: There is no picture because this isn't in ShopView yet. Question 94 on your PO and Receiving page is about Receive. Question 5 there is about typing while a save is running.
Question: What happens when staff click Order with an unsaved row ticked?
Options: ["The same question shows as for Receive: \"You have unsaved changes on [N] lines.\" Save Changes saves, then orders.", "Order saves the ticked rows and orders what was typed, with no question.", "Order is off until the ticked rows are saved. Please give the tooltip text."]
Recommendation: A. It works like Receive, and staff can't order the wrong quantity without noticing.
References: S1-R21, S1-R25, S1-R52, S2-R14

**ANSWER A:** A. Order asks the same question as Receive (S1-R52): "You have unsaved changes on [N] lines.", with Keep Editing and Save Changes. With one line, it says "You have unsaved changes on 1 line." As for Receive, it counts every unsaved row, ticked or not. It is the same for the Order button on a row and in the bar.

In your example, Save Changes saves the 3 and then orders 3. The other 2 stay on Auth To Order. A different vendor is saved first too, so the order goes to that vendor. Keep Editing orders nothing. If a row can't be saved, nothing is ordered.

This doesn't apply to the Inventory tab. Its rows have no Save, so Order uses the quantity, vendor and cost shown on the row.

### R107 (q125): Deleting a vendor invoice that has a linked additional invoice
Story: Story 13
Context: There is no picture because this isn't in ShopView yet. Your answers to questions 38 and 44 are about returns, credits and duplicates.
Question: Can 88421 be deleted while 88421-A1 exists?
Options: ["No. A linked additional invoice blocks the delete, as a credit does. Staff correct 88421 with Edit Vendor Invoice instead.", "Yes, and 88421-A1 is deleted with it. If 88421-A1 is paid or partly paid, the delete is blocked.", "Yes, and 88421-A1 stays."]
Recommendation: A. It is the simplest and leaves nothing behind.
References: S13-R16, S13-R56, S13-R57

**ANSWER A:** A. No. A linked additional vendor invoice blocks Delete Vendor Invoice, as a linked credit does. While 88421-A1 exists, Delete Vendor Invoice isn't in the ⋮ menu of 88421, even when 88421 is unpaid again. It isn't offered on 88421-A1 either (S13-R56).

Staff correct 88421 with Edit Vendor Invoice instead. If nothing should be owed at all, they set every line's Qty Received to 0, and any freight and vendor charges to $0.00. The stock comes off and the parts go back to Receive. 88421 becomes $0.00, and the $20.00 on 88421-A1 is saved as a linked credit, suggested as 88421-C1.

If 88421-A1 is unpaid, staff settle it and 88421-C1 with a $0.00 vendor payment, as today. If it is paid, the credit stays open on Returns › Credits.

### R108 (q126): A second correction on a paid vendor invoice
Story: Story 13
Context: There is no picture because this isn't in ShopView yet.
Question: When staff open Edit Vendor Invoice again, what do they start from?
Options: ["The corrected figures: the page shows quantity 1, and the second correction covers only the new difference, $200.00.", "The original figures: the page shows quantity 2 with the earlier correction listed. The second correction still covers only the new difference, $200.00."]
Recommendation: A. Staff see what is true now.
References: S13-R16

**ANSWER A:** A. Edit Vendor Invoice opens with the corrected figures, and each new correction covers only the new difference.

In your example, the page shows quantity 1. When staff set it to 0, a second credit saves for $200.00, suggested as 88421-C2. The two credits add up to $400.00, the full amount of 88421, and never more. One radiator comes off stock or the job this time, not two.

So "the full vendor invoice total" in S13-R16 means what is left after earlier corrections. If the first correction was an additional vendor invoice, the page starts from the higher figures.

The saved vendor invoice itself doesn't change. Its page lists 88421-C1 and 88421-C2.

### R109 (q127): Staff type an alternate number as if it were a new part
Story: Story 14
Context: There is no picture because this isn't in ShopView yet. S14-R8 covers the opposite case: linking a number that is already another part.
Question: What happens when staff receive 4 under AB-456?
Options: ["They count as AB-123, so stock becomes 9. The PO and the vendor invoice keep AB-456 as the number received. The import and the Open API work the same way.", "It is blocked, with a message that names AB-123.", "AB-456 becomes a second part with 4 in stock. This would be an exception to S14-N2."]
Recommendation: A. That is what linking the two numbers is for.
References: S14-R2, S14-R5, S14-R8, S14-R12, S14-N2, S14-N3, S14-E1

**ANSWER A:** A. Once AB-456 is saved as an alternate number of AB-123, ShopView treats both as the same part (S14-R2). Received for stock with New PO, Add Part on a PO or Quick Receive, the 4 count as AB-123, so stock becomes 9. No second part is created (S14-N2). The PO and the vendor invoice keep AB-456, and Last received number shows AB-456 (S14-R3, S14-R5).

One difference: Add Part for Inventory, on Tasks or on the Inventory page, is refused when AB-123 is already in Inventory at this location (S1-R48). The message names the existing part: "AB-123 already exists at this location." Staff use New PO, Add Part on a PO or Quick Receive instead.

The import and the Open API follow the same rule: AB-456 means AB-123, and neither creates a second part.

### R110 (q128): Lowering Qty Received below what was already sent back
Story: Stories 7 and 13
Context: There is no picture because this isn't in ShopView yet. In question 151 on your PO and Receiving page, a linked return or credit blocks Not A Separate Vendor Invoice. That answer isn't about editing the quantity.
Question: Can staff lower Qty Received below the quantity already sent back?
Options: ["No. The lowest quantity is what was already sent back, 1 in this example. Please give the message. If the return's credit isn't posted yet, staff can cancel the return first, as in question 151. If it is posted, a paid invoice with the wrong vendor can't be set to 0 (S13-R16), so please say what staff do then.", "Yes. All 4 come off, and stock can go below zero."]
Recommendation: A. Otherwise an edit does what the blocked delete was meant to stop.
References: S7-R9, S13-R16, S13-R57, S13-R61

**ANSWER A:** A. No. Qty Received can't go below the quantity already sent back on that line, with Create Return, Create Credit or a return from the work order. In your example, the lowest is 1. If staff type 0, nothing saves and this shows under Qty Received:

"[N] already sent back. Qty Received can't be lower than that."

A linked credit from an earlier correction, such as 88421-C1 in question 108, doesn't count as sent back. A credit for only freight or a vendor charge doesn't count either.

If the return's credit isn't posted yet, staff can cancel the return first (question 151 on the PO and Receiving page), then enter 0.

If the credit is posted and the paid invoice has the wrong vendor, staff set this line to 1, and any other line to 0 or its own lowest quantity. They also take off any freight and vendor charges not credited yet. The linked credit covers the other 3, and the fourth is already credited. The 3 go back to Receive, to be received under the right vendor (S13-R60).

### R111 (q129): The shares on a Fixed Line Total line once the job is invoiced
Story: Story 9
Context: S9-R24 says a corrected cost keeps the selling price. We read your answer to question 150 as the exception for Fixed Line Total lines.
Question: Do the shares still move once the job is invoiced, paid or closed?
Options: ["No. They stay as they were when the job was invoiced, even if a part's cost is typed or corrected later.", "Yes, they keep following the costs. The line total and the issued invoice don't change."]
Recommendation: A. What the customer was billed for each part stays the same on every screen.
References: S9-R24, S9-R30, S9-E3, items 6 and 27 of your PRD comment

**ANSWER A:** A. This works as today. Once the job is invoiced, paid or closed, the shares stay as they were on the customer's invoice. Typing a missing cost or correcting a cost later doesn't move them.

In your example, if S1-2316 was invoiced with the parts at $100.00 each, they still show $100.00 each after one cost is corrected to $30.00. The line stays at $300.00, with $100.00 for labor. Only that part's cost and profit change.

Before the job is invoiced, the shares follow the costs, as in question 150 on the PO and Receiving page. If staff reverse the invoice, they follow the costs again.

### R112 (q130): A smaller quantity saved on Tasks, then Order from the work order
Story: Stories 2 and 4
Context: There is no picture because this isn't in ShopView yet. Question 15 on your PO and Receiving page says the saved quantity is the one to order, but not whether that includes the button on the work order.
Question: How many are ordered from the work order (the part's Order button, the bulk bar or the Complete wizard)?
Options: ["5, the quantity the work order shows. The saved 3 is used only by Order on Tasks. This adds an exception to your answer to question 15 on your PO and Receiving page.", "3, the saved quantity. The other 2 stay on Auth To Order."]
Recommendation: A. Staff get what they see on the screen they are on.
References: S1-R21, S1-R25, S2-R18, S4-R15

**ANSWER A:** A. An order from the work order orders the quantity the work order shows, as today. In your example, Ben orders 5, and nothing stays on Auth To Order. This is the same for the part's Order button, the bulk bar, the Complete wizard, and completing the job with Require Receiving Parts Before Completion off.

The 3 that Ana saved is for Order on Tasks. It doesn't limit an order from the work order. If Ana orders the 3 on Tasks first, the other 2 become their own row, and Order on the work order then orders those 2.

This is an exception to question 15 on the PO and Receiving page, where the saved quantity is the one to order.

### R113 (q131): A duplicate hold when the other location's invoice is gone
Story: Story 13
Context: There is no picture because this isn't in ShopView yet.
Question: Does Edmonton's hold clear?
Options: ["Yes, by itself, and the history says why.", "No, staff still confirm it."]
Recommendation: A. There is nothing left to confirm.
References: S13-R18, S13-R19, S13-R41, S13-R57

**ANSWER A:** A. Edmonton's duplicate hold clears by itself once no other location on the same company books has Napa 123. That happens when Calgary deletes its invoice, or corrects its number or vendor. This adds to the list in S13-R19.

Edmonton's vendor invoice history records: "Duplicate invoice number hold cleared. No other location uses this number now." It doesn't show details of Calgary's invoice (S13-R18).

If a third location still has Napa 123, the hold stays. If Edmonton's invoice is also held for another reason, such as a missing line cost, only the duplicate reason goes and the badge stays (S13-R23, S13-R53). Otherwise the invoice goes to accounting as usual.

### R114 (q132): The Open API and a number used at another location
Story: Stories 13 and 19
Context: There is no picture because this isn't in ShopView yet. Question 26 says another location's match is saved and held, and question 27 says the Open API follows the app where it can. Neither names this case.
Question: What happens to the Open API receipt?
Options: ["It is refused only when the number is already used at the same location. For another location, it is saved and held, as on screen.", "It is refused in both cases, without naming the other location's invoice. This is an exception to your answer to question 27."]
Recommendation: A. The API then follows the same rule as the screens.
References: S13-R18, S13-R72, S19-R2

**ANSWER A:** A. The Open API follows the same rule as the screens. In your example, Calgary has Napa 123 and the Edmonton receipt uses the same number. The receipt and its stock save, and Edmonton's new vendor invoice is held as a possible duplicate (S13-R18). The call succeeds, and the vendor invoice API shows the invoice with its hold status (S19-R9). Staff clear the hold in ShopView.

A repeated number is refused only when the same vendor and number are already saved at the same location. The message then names that vendor invoice and Continue Receiving in ShopView (S19-R2).

"Another location" means one on the same company books, as in question 26. If the two locations are on different books, the receipt saves with no duplicate hold.

### R115 (q133): The same company books when only some locations are connected
Story: Story 13
Context: There is no picture because this isn't in ShopView yet.
Question: Are a connected and an unconnected location in the same organization compared?
Options: ["Yes, both ways. A location with no connection is compared with every location in the organization.", "No. Unconnected locations are compared only with each other. This changes your answer to question 26."]
Recommendation: A. The result doesn't depend on who receives first. It also fits your answer to question 26.
References: S13-R18

**ANSWER A:** A. Yes, both ways. A location with no connection is compared with every location in the same organization, connected or not. So in your example, Napa 123 is held at whichever location receives it second, Calgary or Edmonton (S13-R18).

Two connected locations are compared only when they share the same Accounting Hub workspace or QuickBooks company. If each is connected to a different one, they aren't compared. Locations in different organizations are never compared.

The same locations are compared when staff change a saved vendor invoice's number or vendor, but then a match is blocked, not held (question 65 on the PO and Receiving page). This makes our answer to question 26 more exact and doesn't change it.

### R116 (q134): A quantity received too high by mistake, then corrected
Story: Stories 6 and 13
Context: There is no picture because this isn't in ShopView yet. On an invoiced, paid or closed job, the part's quantity can't change (S5-R6), so neither option works there. Please say in the note what happens to the extra filter then.
Question: What happens to the extra filter?
Options: ["It comes off the job. The job goes back to 4, $32.00, and nothing waits on Receive. If the vendor invoice is deleted, only the 4 ordered go back to Receive.", "The job keeps 5, and 1 shows on Receive. Staff use Cancel there and untick \"The job still needs this 1\". If the vendor invoice is deleted, all 5 go back to Receive. Staff receive the 4 first, then cancel the 1."]
Recommendation: A. The extra filter was never ordered, so correcting the mistake puts the job right.
References: S5-R6, S6-R9, S13-R16, S13-R57, S13-R61

**ANSWER A:** A. The extra filter comes off the job. When the vendor invoice is corrected from 5 to 4, the job goes back to 4 filters at $8.00, $32.00. The PO shows Ordered 4 and Received 4, and nothing waits on Receive. It is the same if the vendor invoice is paid and the correction saves as a linked credit.

S13-R61 still protects what was ordered. If staff correct 5 to 3, the job keeps 4 and 1 goes back to Receive. If the vendor invoice is deleted, the job also goes back to 4, and only those 4 go back to Receive.

On an invoiced, paid or closed job, the quantity and price on the job don't change, and the extra still doesn't go to Receive.

This is for a typing mistake. If the fifth filter really arrived and the job doesn't need it, staff return it, as in question 138 on the PO and Receiving page.

### R117 (q135): Changing the vendor of a job's part after some have arrived
Story: Stories 1 and 6
Context: There is no picture because this isn't in ShopView yet. In question 137 you chose that the whole line moves when the vendor is changed in Receive Parts. This question is only about changing it on the Receive tab after some have arrived. Both vendors stay on the job's PO.
Question: What does the PO show after staff change the vendor back to Napa?
Options: ["Only the 4 still to come move. Kenworth shows Ordered 6, Received 6. Napa shows Ordered 4, Outstanding 4.", "The whole line moves. Napa shows Ordered 10, Received 6, Outstanding 4. The Kenworth vendor invoice doesn't change."]
Recommendation: A. It works like item 30, and each vendor shows what it delivered.
References: S1-R43, S6-R37, item 30 of your PRD comment

**ANSWER B:** B. The whole line moves, as in question 137 on the PO and Receiving page. After staff change the vendor back and save the row, the hoses show under Napa: Ordered 10, Received 6 and Outstanding 4. The 4 show under Napa on the Receive tab and on Napa's vendor copy.

The Kenworth vendor invoice doesn't change. It still shows the 6 hoses Kenworth delivered and billed, so that is where staff see who supplied them. Kenworth no longer shows on that PO if none of its other parts are there.

Item 30 is different because a stock PO has only one vendor, so the units still to come need a new PO. A job's PO can have several vendors, so the line stays on it, and a vendor change doesn't split the line.

### R118 (q136): A vendor credit that can't be sent to Accounting Hub
Story: Stories 13 and 18
Context: There is no picture because this isn't in ShopView yet.
Question: Where do staff see the problem and try again?
Options: ["On the credit's row on Returns › Credits, beside its Unapplied or Applied marker: \"The vendor credit could not be sent to Accounting Hub.\" with Retry under it. There is no other badge. After Retry works: \"Vendor credit [number] was sent to Accounting Hub.\" Retry needs the same rights as in question 148.", "On the original vendor invoice's row and page."]
Recommendation: A. It is the same place as for QuickBooks.
References: S13-R16, S17-R4, S18-R7, items 43, 56 and 58 of your PRD comment

**ANSWER A:** A. The credit's row on Returns › Credits shows it, the same place as for QuickBooks (question 148). Beside its Unapplied or Applied marker, staff see "The vendor credit could not be sent to Accounting Hub." with Retry under it and no badge.

After Retry works, staff see "Vendor credit [number] was sent to Accounting Hub.", for example with 88421-C1, and the failure message and Retry go. If it fails again, both stay.

Retry needs See Financial Data and Vendor and order management › Create & Edit at that location. Other staff see the message but not the button.

This is the same for every vendor credit, including one from a return. The original vendor invoice doesn't show the credit's problem. An additional vendor invoice has its own row on Vendor Invoices, so its problem shows there.

The message after saving stays "Correction 88421-C1 saved."

### t12 (t12): PRD wording point

**ANSWER A:** OK, with shorter words. The message is: "Vendor invoice [number] from [vendor] can't take more parts. Correct the number, or use Edit Vendor Invoice if more of a part already on it arrived."

It is the same everywhere the old one shows: under Vendor Invoice #, in the tooltip on the disabled Receive Parts button, on the bulk receive page and in Quick Receive. It replaces message 4 in our answer to question 33 on the PO and Receiving page.

Everyone sees the same message. Raising Qty Received needs See Financial Data and Vendor and order management › Create & Edit, so staff without those rights ask someone who has them.

The message doesn't cover a different part billed on that invoice. For that, staff follow question 100. They don't add -1 or -2 to the number.

### t13 (t13): PRD wording point

**ANSWER A:** OK. The window, its title, its buttons and its number stay (item 16 of our PRD comment). Only when every part on the New PO is for a job that already has a placed PO, the text is:

"PO [PO number] is saved as a Draft. Each part goes on its job's own PO and stays Draft there until it has a vendor and is ordered."

In that case only the vendor can be missing, because every part already has a destination.

In every other case the text stays as in S3-R14, for example when the New PO also has stock, or when one of the jobs has no PO yet or only a Draft PO. The message after saving doesn't change (question 39).

### t14 (t14): PRD wording point

**ANSWER A:** OK. All three are intended changes from today:
- Tax: changing it on a receipt needs See Financial Data and Vendor and order management › Create & Edit (S6-R19). Staff with See Financial Data only see it locked, and staff without it don't see it (S6-R20).
- Bin: on Receive Parts, staff choose the bin when a stock part has more than one. It starts on the default bin (S6-R4). The bulk receive page and Quick Receive use the default bin, with no choice.
- One vendor at a time: Receive Parts handles one vendor, also from a work order (S6-R2).

These match our answers to your earlier wording fixes on the same points. The PRD stays locked at v146, so this answer is the record for QA.

### t15 (t15): PRD wording point

**ANSWER A:** OK. At a US QuickBooks company, when only the tax of a paid vendor invoice changes, the blue message leaves out the QuickBooks part:
- Tax goes up: "Saving creates additional vendor invoice [number]." For example, 88150-A1.
- Tax goes down: "Saving creates vendor credit [number]." For example, 88150-C1.

This matches our answer to question 127 on the PO and Receiving page: nothing is sent in that case. If a cost, quantity, freight or vendor charge changes too, the full message with "and sends it to QuickBooks" shows. Accounting Hub shops and QuickBooks companies outside the US keep today's PRD messages.

## Page "PO and Receiving questions" https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7

### Q153

**ANSWER a:** a. Yes, as today. On the bulk receive page, a part with no part number has a box in its row, and staff type the number there. The design doesn't show this box, but it stays.

This covers work order, part sale and stock lines. In your example, staff type the gasket's number in its row, and the number is saved on the PO line. For a job's part, it is saved on the job too.

While a ticked part has no number, the save button is disabled with the tooltip "Enter a part number for every ticked part." (question 128). An unticked part doesn't block saving.

### Q154

**ANSWER a:** a. Yes, the same rule as question 144. On the bulk receive page, a ticked part with quantity 0 or an empty quantity can't be saved. The save button is disabled with the tooltip "Quantity must be above 0." It shows after the other messages, so only once those are fixed.

In your example, staff type a quantity for the filter, or untick it if it didn't arrive. An unticked part stays on order and doesn't block saving.

This applies to Receive this PO on that PO and to Receive selected. It doesn't block Receive this PO on the other Napa PO, unless both have the same invoice number, because those save together (S6-R25).

### Q155

**ANSWER a:** a. The row shows the known amount with "Cost Pending" beside it, the same as the report's total (question 53). Cost, profit and margin leave out only the parts with no known cost. Revenue counts everything.

In your example, the customer's row shows revenue of $500.00 and a profit of $100.00 with "Cost Pending" beside it. In Sales By Customer, that profit is in the Parts Margin and Margin columns. Margin % is worked out from the starter only: $100.00 of $300.00, so 33.3%, with "Cost Pending" beside it.

This applies to every report row that adds up several parts. If none of its parts has a known cost, the columns for parts only, such as Parts Margin, show just "Cost Pending". A column that also includes labor, such as Margin, keeps the labor amount with "Cost Pending" beside it.

### Q156

**ANSWER b:** b. Yes, it can happen, so S15-R22 and the tests stay. Staging doesn't show what every shop has, and older work orders with several POs can still be open.

The rule is the same for a job that gets a second PO after release (question 101 on the page "Fast POs PRD Review"). So you can test it in the new build without old data:
1. Take a job that has a PO.
2. Save a New PO with no parts as a Draft, and record a phone order on it with Order.
3. Add a part for that job to it, then choose Order Details Complete.

Then run the three tests. Each part should go on the newer PO.

For the release day case itself, engineering prepares one open work order with two POs on staging.
