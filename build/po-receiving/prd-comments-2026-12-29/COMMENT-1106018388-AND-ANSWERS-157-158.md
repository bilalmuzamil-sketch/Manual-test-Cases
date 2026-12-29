# PRD comment 1106018388 (29 Dec 2026 14:42 UTC, Ammar) and answers 157, 158 with their notes

PRD 943128585 "PO and Receiving". Word for word; the text in force for items 154 and 155.

## The comment

PRD-27 decisions from QA, part 3 · December 29 · reference for dev and QA · PRD Draft v1.3
QA sent two more questions after our comment of December 28. The PRD itself stays at Draft v1.3, and the numbers continue from that comment. Please build and test from these together with the PRD, the tech plan and the earlier comments. Where this comment differs from any of them, follow this one.
154. A duplicate hold also clears after Not A Separate Vendor Invoice (S13-R19, S13-R44; adds to item 117). When the other location cancels its vendor invoice with Not A Separate Vendor Invoice, its number no longer counts as a duplicate. The hold clears by itself, the same as when that vendor invoice is deleted, and the history records the message in item 117. The hold stays if a third location it is compared with still has that number. If the vendor invoice is held for another reason too, that reason stays. So the build must also recheck the duplicate holds at the other locations after this action. Example: Calgary and Edmonton both have Napa invoice 123, and both are held. Calgary cancels its own, and Edmonton's hold clears.
155. Cost Pending when only some units of a stock part have a cost (S9-R14, S9-R32; adds to items 59 and 134). Example: 2 pumps are received at $100.00 each, then 2 more with no cost. Avg Cost is $50.00.
- Inventory Value reads the units in stock. Total Cost shows $200.00 with "Cost Pending" beside it. Unit Cost, Margin and Margin % show only "Cost Pending" until every unit in stock has a cost.

- Parts Velocity reads the units sold. Units sold at $50.00 show normal numbers, without "Cost Pending", because used units keep the cost they were used at (item 45). Units sold at a $0.00 cost that nobody confirmed show "Cost Pending" (item 46). If other units in the same row have a cost, the row shows the known amount with "Cost Pending" beside it (item 134). If none were sold, Avg Cost stays empty, as today.

## The answers on "PO and Receiving questions"

### a20261229q157, choice a, saved 2026-12-29T14:29

Agreed. Edmonton's hold clears by itself, the same as when Calgary deletes its invoice, and the history records "Duplicate invoice number hold cleared. No other location uses this number now." The hold stays if a third location it is compared with still has that number. If Edmonton's invoice is held for another reason too, that reason stays.

### a20261229q158, choice a, saved 2026-12-29T14:29

Agreed for Inventory Value. In your example, Total Cost shows $200.00 with "Cost Pending" beside it. Unit Cost, Margin and Margin % show only "Cost Pending" until every unit in stock has a cost.

Parts Velocity is different, because its Avg Cost, Margin and Margin % come from the units sold, not the units in stock:
- Units sold at $50.00 in your example show normal numbers, without "Cost Pending". Units already used keep the cost they were used at, so that cost doesn't change when the missing cost is entered later.
- Units sold at a $0.00 cost that nobody confirmed show "Cost Pending". If other units in the same row have a cost, the row shows the known amount with "Cost Pending" beside it, as in question 155.
- If none were sold, Avg Cost stays empty, as today.
