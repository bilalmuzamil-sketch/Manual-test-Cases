# Ammar's answers that are new or reworded since we last worked from them (read 28 Dec 2026)

## question page 5: Acting while a save or Order is still running [REWORDED, saved 2026-12-27T00:26]

- Asked: Acting while a save or Order is still running
- Now (a): a. What is being saved is locked until the save or order finishes. A row's own Save locks only that row, and staff can keep working on other rows. Order, and the bar's Save, lock the whole table until they finish.
  - was: "The row or table" -> now: "What is being saved"
  - was: "" -> now: "A row's own Save locks only that row, and staff can keep working on other rows. Order, and the bar's Save, lock the whole table until they finish."

## question page 8: Tasks Add Part: is Inventory left out of Destination for staff who cannot order stock? [REWORDED, saved 2026-12-27T19:07]

- Asked: A user can add job parts but does not have Vendor and order management › Create & Edit. What does Destination in Tasks Add Part offer?
- Now (a): a. Add Part still works for work orders and part sales. On Tasks, a work order needs Work order lines › Create & Edit and a part sale needs Part sales › Create & Edit, as adding a part there does today. Order parts isn't needed, because adding a part here doesn't order it. Only open jobs are offered: a work order before Complete, and a part sale before it is invoiced (S13-R9). Every line of an open work order is offered, approved or not, so question 16's limits don't apply on Tasks. Without Vendor and order management › Create & Edit, Inventory isn't offered in Destination, and the vendor groups' + Add Part links are hidden (S1-R48).
  - was: "" -> now: "On Tasks, a work order needs Work order lines › Create & Edit and a part sale needs Part sales › Create & Edit, as adding a part there does today. Order parts isn't needed, because adding a part here doesn't order it. Only open jobs are offered: a work order before Complete, and a part sale before it is invoiced (S13-R9). Every line of an open work order is offered, approved or not, so question 16's limits don't apply on Tasks."

## question page 11: How long the New pill shows [REWORDED, saved 2026-12-27T00:26]

- Asked: How long the New pill shows
- Now (a): a, with one change. The pill shows for 5 working days (Monday to Friday), and release day is day 1 (S1-R41). For example, with a Wednesday release, it shows through the next Tuesday. It ends at one fixed time for everyone, not by each location's time zone. Engineering sets the exact end time at release and gives it to QA. Test against that time.
  - was: "Friday) from" -> now: "Friday), and"
  - was: "day." -> now: "day is day 1 (S1-R41). For example, with a Wednesday release, it shows through the next Tuesday."
  - was: "zone (S1-R41)." -> now: "zone. Engineering sets the exact end time at release and gives it to QA. Test against that time."

## question page 12: A $0.00 cost on Auth To Order [REWORDED, saved 2026-12-27T00:26]

- Asked: A $0.00 cost on Auth To Order
- Now (a): a. It shows $0.00. "No cost yet" is only for a part with no cost (S1-R20). A $0.00 that nobody with See Financial Data entered or confirmed still holds the vendor invoice after receipt (S13-R28). This applies to every line: job, part sale or stock. Before the receipt is saved, a 0.00 typed by staff with See Financial Data counts as confirmed and doesn't hold. They can type it on Tasks, the work order, Quick Receive, Receive Parts or the bulk receive page. Once a vendor invoice is held, clearing it in Edit Vendor Invoice also needs Vendor and order management › Create & Edit at that location.
  - was: "If" -> now: "A $0.00 that"
  - was: "the $0.00," -> now: "still holds"
  - was: "is still held for a missing cost" -> now: ""
  - was: "" -> now: "This applies to every line: job, part sale or stock. Before the receipt is saved, a 0.00 typed by staff with See Financial Data counts as confirmed and doesn't hold. They can type it on Tasks, the work order, Quick Receive, Receive Parts or the bulk receive page. Once a vendor invoice is held, clearing it in Edit Vendor Invoice also needs Vendor and order management › Create & Edit at that location."

## question page 13: Teammate check on the Inventory tab [REWORDED, saved 2026-12-27T19:07]

- Asked: Teammate check on the Inventory tab
- Now (a): a. The teammate check also applies on the Inventory tab (S2-R15). In S2-E5, the filters are a separate order. A stock part counts as already ordered if someone placed an order for it at this location after this person's list loaded, for any quantity and from any screen. Adding it to a Draft PO doesn't count (S15-R12). Once Tasks has reloaded its list, staff can order the part again if it is still listed.
  - was: "" -> now: "A stock part counts as already ordered if someone placed an order for it at this location after this person's list loaded, for any quantity and from any screen. Adding it to a Draft PO doesn't count (S15-R12). Once Tasks has reloaded its list, staff can order the part again if it is still listed."

## question page 14: When Refresh shows and where [REWORDED, saved 2026-12-27T19:07]

- Asked: When Refresh shows and where
- Now (a): a. On Save or Order, if someone else changed that same part or its PO line since the list loaded, this message shows with Refresh beside the button: "This part changed. Refresh to see the latest details. Your entries will be kept." Refresh loads the latest details and keeps staff's entries (S2-R10). A change to another part doesn't trigger it. On Order, if the part was already ordered, the message in S2-R15 shows on that part instead (a row's Save keeps the message above): "[Part] was ordered by [name] at [time]. Untick it to continue."
  - was: "the record" -> now: "someone else"
  - was: "" -> now: "that same part or its PO line"
  - was: "a" -> now: "this"
  - was: "" -> now: "shows"
  - was: "shows" -> now: ""
  - was: "action," -> now: "button: "This part changed. Refresh to see the latest details. Your entries will be kept." Refresh loads the latest details"
  - was: "" -> now: "keeps"
  - was: "are kept" -> now: ""
  - was: "If someone" -> now: "A change to another part doesn't trigger it. On Order, if the part was"
  - was: "ordered a ticked part," -> now: "ordered,"
  - was: "part." -> now: "part instead (a row's Save keeps the message above): "[Part] was ordered by [name] at [time]. Untick it to continue.""

## question page 15: What shows when staff type more than the line needs [REWORDED, saved 2026-12-27T00:26]

- Asked: What shows when staff type more than the line needs
- Now (a): a. Order is disabled, with the tooltip "Only [N] still needed." (S2-R18). The row's Save is disabled too, with the same tooltip, because the quantity saved there is the quantity to order. On the bar, Order is disabled if any ticked part is over. If several parts are over, [N] is the number for the first one in the list. If a ticked part also has no vendor, "Choose a vendor for every ticked part first." shows first (S1-R25).
  - was: "" -> now: "The row's Save is disabled too, with the same tooltip, because the quantity saved there is the quantity to order. On the bar, Order is disabled if any ticked part is over. If several parts are over, [N] is the number for the first one in the list. If a ticked part also has no vendor, "Choose a vendor for every ticked part first." shows first (S1-R25)."

## question page 16: Add Part to an invoiced destination, and the destination's permission [REWORDED, saved 2026-12-27T19:06]

- Asked: Add Part to an invoiced destination, and the destination's permission
- Now (a): a. Destination doesn't offer invoiced or paid jobs, or jobs the user can't order for (S2-R29, S16-R4). Only open jobs are offered: a work order before Complete, and an authorized part sale before it is invoiced (S13-R9). A work order with no Approved line isn't offered either. On a Complete work order's PO, Add Part still opens, with Inventory and other open jobs, but not that work order. On an invoiced or paid job's PO, Add Part is disabled (S2-R29).
  - was: "" -> now: "Only open jobs are offered: a work order before Complete, and an authorized part sale before it is invoiced (S13-R9). A work order with no Approved line isn't offered either. On a Complete work order's PO, Add Part still opens, with Inventory and other open jobs, but not that work order. On an invoiced or paid job's PO, Add Part is disabled (S2-R29)."

## question page 17: How the block on buying a placed part again shows [REWORDED, saved 2026-12-27T00:26]

- Asked: How the block on buying a placed part again shows
- Now (a): a. A part that is already placed or received isn't offered, so it can't be bought twice (S2-N1). To check it: - The part isn't on the Auth To Order tab. - Its row on the work order has no Order button. - Add Part lists the job's lines, not its existing parts. The job's line is still offered, so staff can add more if the job needs it. Typing the same part number there adds a new, separate part. It doesn't move or reorder the placed one.
  - was: "Staff" -> now: "To check it: - The part isn't on the Auth To Order tab. - Its row on the work order has no Order button. - Add Part lists the job's lines, not its existing parts. The job's line is still offered, so staff"
  - was: "still" -> now: ""
  - was: "a new part line" -> now: "more"
  - was: "more." -> now: "it. Typing the same part number there adds a new, separate part. It doesn't move or reorder the placed one."

## question page 18: What "confirming a draft" means [REWORDED, saved 2026-12-27T19:06]

- Asked: What "confirming a draft" means
- Now (a): a, with a correction. Save as Draft never places the order. Save & Close does place it when the PO has a vendor and at least one part, and every part has a destination (S3-R14, S3-R20). If any of these is missing, it offers Save as Draft instead. S2-N3 and S15-R12 ("Saving ... a draft does not place it") are about Save as Draft, not Save & Close on a complete PO.
  - was: "" -> now: "S2-N3 and S15-R12 ("Saving ... a draft does not place it") are about Save as Draft, not Save & Close on a complete PO."

## question page 20: Story 3 "Obtain and share the PO reference": which PO a work-order part lands on [REWORDED, saved 2026-12-27T19:06]

- Asked: Story 3 "Obtain and share the PO reference": which PO a work-order part lands on
- Now (a): a. A job's part always goes on that job's one PO, using the existing one if there is one (S3-R2, S3-R17). That PO takes the job's number. With alternate numbering on, a work order's PO takes its generated number instead. A part sale's PO always keeps the part sale's number (S3-R12). - Reserved Draft with no stock parts: it becomes the job's PO if the job has none. If the job has a PO, the part goes there, and a Draft left with no parts is removed. Only history or the Audit Log keeps it. - Reserved Draft with stock parts: it stays for those and keeps its reserved number. The job's part goes on the job's own PO. This is an exception to S3-R17, which releases the number. - New PO with stock and job lines: it saves as one inventory PO plus one PO for each job, and the S3-R14 message shows once for each PO. Example: "Saved PO I2-2001 as ordered with Napa." and "Saved PO S2-1057 as ordered with Napa." Saved as Drafts, each shows "Saved PO [PO number] as a Draft." - PO already marked Placed after a phone order: it keeps its number (S3-R17).
  - was: "" -> now: "That PO takes the job's number. With alternate numbering on, a work order's PO takes its generated number instead."
  - was: "reserved" -> now: "part sale's PO always keeps the part sale's number (S3-R12). - Reserved Draft with no stock parts: it becomes the job's PO if the job has none. If the job has a PO, the part goes there, and a"
  - was: "removed, and only" -> now: "removed. Only"
  - was: "If the" -> now: "- Reserved"
  - was: "still has inventory parts," -> now: "with stock parts:"
  - was: "those. A" -> now: "those and keeps its reserved number. The job's part goes on the job's own PO. This is an exception to S3-R17, which releases the number. - New PO with stock and job lines: it saves as one inventory PO plus one PO for each job, and the S3-R14 message shows once for each PO. Example: "Saved PO I2-2001 as ordered with Napa." and "Saved PO S2-1057 as ordered with Napa." Saved as Drafts, each shows "Saved PO [PO number] as a Draft." -"
  - was: "order" -> now: "order: it"
  - was: "number, as S3-R17 says." -> now: "number (S3-R17)."

## question page 21: Story 3: when the number is reserved, and is there a next-number preview [REWORDED, saved 2026-12-27T21:25]

- Asked: Story 3: when the number is reserved, and is there a next-number preview
- Now (b): b. The number is reserved when staff choose Save as Draft. The New PO window shows no number for a new PO, so S3-R3's preview isn't shown there. Only the confirm shows one, and it is a preview, so staff quote the number on the saved draft (S3-R4). For a new PO, it is the next inventory PO number, as in the design, even if job parts then go on their jobs' own POs (question 20 on this page). The saved number can differ from the preview if someone else saved first (S3-E1). With Save & Close on a complete PO, there is no confirm and no preview (S3-R14). The number is assigned when the PO saves. In both cases, the message after saving shows the real number. "The PO number could not be reserved." can show on Save as Draft or on Save & Close with a complete PO. A Draft reopened from Drafts shows its number (S3-R20).
  - was: "Until then," -> now: "The New PO window shows no number for a new PO, so S3-R3's preview isn't shown there. Only"
  - was: "number shown" -> now: "confirm shows one, and it"
  - was: "only" -> now: ""
  - was: "" -> now: "For a new PO, it is the next inventory PO number, as in the design, even if job parts then go on their jobs' own POs (question 20 on this page). The saved number can differ from the preview if someone else saved first (S3-E1). With Save & Close on a complete PO, there is no confirm and no preview (S3-R14). The number is assigned when the PO saves. In both cases, the message after saving shows the real number. "The PO number could not be reserved." can show on Save as Draft or on Save & Close with a complete PO. A Draft reopened from Drafts shows its number (S3-R20)."

## question page 22: Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off
- Now (b): b. After Remove Item or Delete PO with Require Ordering Parts off, the part shows on the Receive tab but is on no PO until it is received. It isn't placed again by itself (S5-R14, S5-R25), and there is no Order button for it on Tasks or the work order (S1-R15). Its row shows a dash in PO and PO Created. Staff can tick and receive it like any other row. Receiving puts it on the job's PO, or on a new PO numbered under S3-R5 if the job has none. Undo Placement is disabled, with the tooltip "Parts that reached the Receive tab on approval can't be undone." Two cases are different: - After Undo Placement, the line stays on the PO as Draft (S5-R16), and receiving it places it (S2-R4). - Parts that move to Receive because the setting is off are on the job's PO right away (S4-R1).
  - was: "PO," -> now: "PO with Require Ordering Parts off,"
  - was: "S5-R25). When" -> now: "S5-R25), and there is no Order button for"
  - was: "arrives, staff" -> now: "on Tasks or the work order (S1-R15). Its row shows a dash in PO and PO Created. Staff can tick and"
  - was: "from" -> now: "like any other row. Receiving puts it on the job's PO, or on a new PO numbered under S3-R5 if the job has none. Undo Placement is disabled, with the tooltip "Parts that reached"
  - was: "" -> now: "on approval can't be undone." Two cases are different: - After Undo Placement, the line stays on the PO as Draft (S5-R16),"
  - was: "" -> now: "receiving"
  - was: "goes" -> now: "places it (S2-R4). - Parts that move to Receive because the setting is off are"
  - was: "PO. This matches our answer to question 16 on the other page." -> now: "PO right away (S4-R1)."

## question page 23: Story 5: how a tester sees that a credited sale cannot be credited again [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 5: how a tester sees that a credited sale cannot be credited again
- Now (a): a. The credit isn't offered for a part the customer was already credited for (S5-N7). To check it, choose Issue Credit on the customer's invoice and tick "Parts are being returned". A part already credited in full isn't in the "Parts to return" list, before or after its replacement is received. A partly credited part shows only the quantity left. If no part is left to credit, it shows "No parts on this invoice are available for credit.", as today.
  - was: "action" -> now: ""
  - was: "" -> now: "To check it, choose Issue Credit on the customer's invoice and tick "Parts are being returned". A part already credited in full isn't in the "Parts to return" list, before or after its replacement is received. A partly credited part shows only the quantity left. If no part is left to credit, it shows "No parts on this invoice are available for credit.", as today."

## question page 27: Stories 3 and 4: saving with nothing changed (confirmation only) [REWORDED, saved 2026-12-27T19:06]

- Asked: Stories 3 and 4: saving with nothing changed (confirmation only)
- Now (a): a, with one exception: Save & Close on a complete Draft places the order. Otherwise there is no error and no change. The Draft keeps its number either way. For a reopened Draft, it depends on whether something is missing (S3-R14, S3-R20): - Something is missing: Save & Close opens "Save now and add the details later?", and Save as Draft saves it with nothing changed and the same number. - Nothing is missing: Save & Close places the order. To leave the Draft as it is, staff close the window.
  - was: "a. Yes:" -> now: "a, with one exception: Save & Close on a complete Draft places the order. Otherwise there is"
  - was: "change, and the" -> now: "change. The"
  - was: "" -> now: "number either way. For a reopened Draft, it depends on whether something is missing (S3-R14, S3-R20): - Something is missing: Save & Close opens "Save now and add the details later?", and Save as Draft saves it with nothing changed and the same"
  - was: "" -> now: "- Nothing is missing: Save & Close places the order. To leave the Draft as it is, staff close the window."

## question page 29: Stories 3, 4 and 5: actions that overlap in time [REWORDED, saved 2026-12-27T00:26]

- Asked: Stories 3, 4 and 5: actions that overlap in time
- Now (a): a. All three: (i) The save completes and its message shows on the page underneath. (ii) Order Details Complete stays disabled until the part has saved (S4-R18). Staff then choose it, and it clears the flag. (iii) The cancel is refused with "The change could not be saved. Your entries are kept." and a Try Again button (S5-N4, S5-R10). The dialog shows the new balance, and Try Again cancels that number. In your example, 4 were asked and 2 have arrived since, so Try Again cancels the 2 left.
  - was: "three as written:" -> now: "three:"
  - was: "the" -> now: "The"
  - was: "underneath;" -> now: "underneath."
  - was: "waits for" -> now: "stays disabled until"
  - was: "save," -> now: "part has saved (S4-R18). Staff"
  - was: "" -> now: "choose it, and it"
  - was: "flag;" -> now: "flag."
  - was: "the" -> now: "The"
  - was: "kept."," -> now: "kept.""
  - was: "the" -> now: "a Try Again button (S5-N4, S5-R10). The"
  - was: "balance (S5-N4, S5-R10)." -> now: "balance, and Try Again cancels that number. In your example, 4 were asked and 2 have arrived since, so Try Again cancels the 2 left."

## question page 30: Title of Receive opened from a Purchase Orders row (Story 6) [REWORDED, saved 2026-12-27T00:26]

- Asked: Title of Receive opened from a Purchase Orders row (Story 6)
- Now (a): a. A Purchase Orders row counts as opened from a PO: the title is "Purchase Order [number]", with the Purchase Order Details card (S6-R25). This is only about the title and the card. After saving, staff return to the Purchase Orders list, after a partial receipt and after the final one, with the same search, filters and position.
  - was: "" -> now: "This is only about the title and the card. After saving, staff return to the Purchase Orders list, after a partial receipt and after the final one, with the same search, filters and position."

## question page 31: Where saving returns after a PO's final receipt (Story 6) [REWORDED, saved 2026-12-27T00:26]

- Asked: Where saving returns after a PO's final receipt (Story 6)
- Now (a): a. After the final receipt from PO detail, Vendor Invoices opens, searched by the PO number. Staff who can't open Vendor Invoices return to PO detail. After a partial receipt from PO detail, staff return to PO detail. This is the exception in S6-R10 to S6-R25. Vendor Invoices opens only after a final receipt started from PO detail: - From a Purchase Orders row, saving returns to the Purchase Orders list, after a partial or a final receipt, with the same search, filters and position. - From Tasks, saving returns to Tasks.
  - was: "If Receive was opened" -> now: "After a partial receipt"
  - was: "" -> now: "PO detail, staff return to PO detail. This is the exception in S6-R10 to S6-R25. Vendor Invoices opens only after a final receipt started from PO detail: - From a Purchase Orders row, saving returns to the Purchase Orders list, after a partial or a final receipt, with the same search, filters and position. - From"
  - was: "S6-R10 is the exception to S6-R25." -> now: ""

## question page 33: Quick Receive: words of the greyed-out Receive Parts tooltip [REWORDED, saved 2026-12-27T00:26]

- Asked: Quick Receive: words of the greyed-out Receive Parts tooltip
- Now (b): b. The tooltip shows only the first thing missing (S6-R46, S6-R38), in this order: 1. "Choose a vendor from the list." 2. "Enter the vendor invoice number." 3. "Vendor invoice number can be at most 100 characters." 4. "Vendor invoice [number] from [vendor] can't take more parts. Correct the number." (S13-R72) 5. "Enter the invoice date as MM/DD/YYYY." 6. "Add at least one part." Then, for each part line: 7. "Part number is required." 8. "Description is required." 9. "Quantity must be above 0." 10. "Choose a destination from the list." 11. Sell price, on a job's part only (words below). 12. "Cost and sell price must be numbers of 0 or more." On a work order part, the messages are "Part number is required for a part ordered for a work order.", "Description is required for a part ordered for a work order." and "Sell price is required for a part ordered for a work order." On a part sale they end with "for a part ordered for a part sale." Inventory lines never need a sell price. A row left as it opened doesn't count as a part and doesn't block saving. If it is the only row, "Add at least one part." shows. Once anything is typed or chosen in a row, it must be complete. "Tick the parts you received." isn't used, because Quick Receive has no tick boxes.
  - was: "" -> now: "1."
  - was: "list."," -> now: "list." 2."
  - was: "number."," -> now: "number." 3."
  - was: "characters."," -> now: "characters." 4. "Vendor invoice [number] from [vendor] can't take more parts. Correct the number." (S13-R72) 5."
  - was: "MM/DD/YYYY."," -> now: "MM/DD/YYYY." 6."
  - was: "" -> now: "7."
  - was: "required."," -> now: "required." 8."
  - was: "required."," -> now: "required." 9."
  - was: "0."," -> now: "0." 10."
  - was: "list.", "Sell price is required."," -> now: "list." 11. Sell price, on a job's part only (words below). 12."
  - was: "job's" -> now: "work order"
  - was: "" -> now: "messages are "Part number is required for a"
  - was: "number, description" -> now: "ordered for a work order.", "Description is required for a part ordered for a work order.""
  - was: "sell" -> now: ""Sell"
  - was: "messages" -> now: "is required for a part ordered for a work order." On a part sale they"
  - was: "work order." or "for" -> now: "part sale." Inventory lines never need a sell price. A row left as it opened doesn't count as"
  - was: "ordered for" -> now: "and doesn't block saving. If it is the only row, "Add at least one part." shows. Once anything is typed or chosen in"
  - was: "part sale."" -> now: "row, it must be complete. "Tick the parts you received." isn't used, because Quick Receive has no tick boxes."

## question page 36: Where a vendor credit names its vendor invoice and line (Story 7) [REWORDED, saved 2026-12-27T00:26]

- Asked: Where a vendor credit names its vendor invoice and line (Story 7)
- Now (c): c. Both, with today's labels. The row in Returns › Credits shows the number in its Vendor Invoice column. Clicking the row opens the credit's own page, where each line shows Vendor Invoice and Part number. The vendor invoice page lists the linked credit by its credit memo number, which is new (S7-R9, S13-R16).
  - was: "Both." -> now: "Both, with today's labels."
  - was: "credit" -> now: "row"
  - was: "names" -> now: "shows"
  - was: "vendor invoice" -> now: "number in its Vendor Invoice column. Clicking the row opens the credit's own page, where each line shows Vendor Invoice"
  - was: "the part it credits, and the" -> now: "Part number. The"
  - was: "shows its" -> now: "lists the"
  - was: "(S7-R9)." -> now: "by its credit memo number, which is new (S7-R9, S13-R16)."

## question page 37: How a receipt stops matching its vendor or location, and how staff resolve it (Story 6) [REWORDED, saved 2026-12-27T00:26]

- Asked: How a receipt stops matching its vendor or location, and how staff resolve it (Story 6)
- Now (a): a. Switching location in another tab, or another user changing the PO's vendor, triggers the message (S6-E2). The message has no button of its own; Cancel and Receive Parts are the window's usual buttons. While the receipt doesn't match, Receive Parts saves nothing and the message stays. Staff choose Cancel and start again from the current location.
  - was: "" -> now: "The message has no button of its own; Cancel and Receive Parts are the window's usual buttons. While the receipt doesn't match, Receive Parts saves nothing and the message stays."
  - was: "close the window" -> now: "choose Cancel"

## question page 43: Who can change Vendor on Receive Parts (Story 6) [REWORDED, saved 2026-12-27T19:06]

- Asked: Who can change Vendor on Receive Parts (Story 6)
- Now (a): a. The S6-R2 rules for a missing vendor also apply to changing a vendor: - From PO detail, the Work Orders list or Tasks, anyone who can receive the line can change it. - From a work order, the Complete work order wizard, a part sale or the Purchase Orders list, it needs Vendor and order management › Create & Edit. For the Vendor field, this applies instead of "the same from every entry point" in S6-R25 and S6-R37. Staff who can't change it see Vendor as read-only, with the tooltip "Needs Vendor and order management › Create & Edit to set the vendor." On a PO with several vendors, they can still switch between those vendors, because that only changes which parts show. If the receipt includes a stock PO, Vendor is locked for everyone, except after a full credit for the wrong vendor (S13-R60).
  - was: "apply." -> now: "for a missing vendor also apply to changing a vendor: -"
  - was: "the vendor." -> now: "it. -"
  - was: "" -> now: "For the Vendor field, this applies instead of "the same from every entry point" in S6-R25 and S6-R37. Staff who can't change it see Vendor as read-only, with the tooltip "Needs Vendor and order management › Create & Edit to set the vendor." On a PO with several vendors, they can still switch between those vendors, because that only changes which parts show. If the receipt includes a stock PO, Vendor is locked for everyone, except after a full credit for the wrong vendor (S13-R60)."

## question page 44: Price and notice when a part is received at a new cost: which rule applies at this feature's release [REWORDED, saved 2026-12-27T19:06]

- Asked: Price and notice when a part is received at a new cost: which rule applies at this feature's release
- Now (b): b. Tiered Pricing is live, so test its pricing rules and the shorter notice, "Updating the cost also updates the sell price." (S9-R1, S9-R2). A part with a $60.00 cost, received at $66.00: - Default tier, $90.00 price: becomes $99.00. - Manual price of $95.00: becomes $104.50. - Fixed Sell Price: stays. - Any other tier: takes that tier's price at the new cost. A price typed before the part had a cost is replaced at its first cost by the price from the work order's tier, Default included. The exception is a first cost typed on Auth To Order: the price stays there (S1-R28) and is replaced when the part is received, even at that same cost and even if the person receiving can't see prices, as today (an exception to S9-R1). A $0.00 cost, confirmed or not, counts as no cost yet here, as today. On an invoiced or paid job, a part that already has a price keeps it (S9-R30, S9-R36). Fixed Line Total: a new cost changes only the cost, and the line total stays the same. The Fixed Line Total sentences in S9-R20 and S9-E2 don't apply. Each part shows its share of the fixed amount, never a blank and never a matrix or tier price, even if nobody saved a price for it. With one part, the share stays the same. With several, the shares follow the parts' costs, so they can move.
  - was: "went live on December 23, before this feature," -> now: "is live,"
  - was: "notice" -> now: "notice, "Updating the cost also updates the sell price.""
  - was: "One exception:" -> now: "A part with a $60.00 cost, received at $66.00: - Default tier, $90.00 price: becomes $99.00. - Manual price of $95.00: becomes $104.50. - Fixed Sell Price: stays. - Any other tier: takes that tier's price at the new cost. A price typed before the part had a cost is replaced at its first cost by the price from the work order's tier, Default included. The exception is a first cost typed"
  - was: "" -> now: "Auth To Order: the price stays there (S1-R28) and is replaced when the part is received, even at that same cost and even if the person receiving can't see prices, as today (an exception to S9-R1). A $0.00 cost, confirmed or not, counts as no cost yet here, as today. On an invoiced or paid job,"
  - was: "" -> now: "part that already has a price keeps it (S9-R30, S9-R36)."
  - was: "Total line," -> now: "Total:"
  - was: "cost. The part price" -> now: "cost,"
  - was: "stay" -> now: "stays"
  - was: "same," -> now: "same. The Fixed Line Total sentences in S9-R20"
  - was: "an unpriced" -> now: "S9-E2 don't apply. Each"
  - was: "takes no" -> now: "shows its share of the fixed amount, never a blank and never a"
  - was: "price. This replaces" -> now: "price, even if nobody saved a price for it. With one part,"
  - was: "Fixed Line Total sentence in S9-R20." -> now: "share stays the same. With several, the shares follow the parts' costs, so they can move."

## question page 45: Story 10 — Rounding of freight shares when more than one cent is left [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 10 — Rounding of freight shares when more than one cent is left
- Now (a): a. Round each share to the nearest cent, and half a cent rounds up (S6-R13). The first line takes whatever is left over or short, even if it is more than a cent (S10-R6). The first line is the part added first to the lowest PO among the lines being received, not the top line on screen (question 47). Lines that aren't being received get no share. For example, $20.00 over three lines is $6.66, $6.67 and $6.67. With a very small amount over many lines, the first share can be below zero: $0.05 over nine lines is -$0.03 and eight times $0.01. That is correct, because the shares must add up to the freight (S10-R7).
  - was: "cent." -> now: "cent, and half a cent rounds up (S6-R13)."
  - was: "in the receiving table" -> now: ""
  - was: "" -> now: "The first line is the part added first to the lowest PO among the lines being received, not the top line on screen (question 47). Lines that aren't being received get no share."
  - was: "" -> now: "With a very small amount over many lines, the first share can be below zero: $0.05 over nine lines is -$0.03 and eight times $0.01. That is correct, because the shares must add up to the freight (S10-R7)."

## question page 46: Story 11 — A job whose freight share is $0.00 [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 11 — A job whose freight share is $0.00
- Now (a): a. A job whose shares add up to $0.00 or less gets no Freight line, because a Freight line must be more than $0.00 (S11-R25). A total below zero can happen when a very small freight amount is split over many lines, because the first line takes the difference (question 45).
  - was: "share is" -> now: "shares add up to"
  - was: "" -> now: "or less"
  - was: "can't" -> now: "must"
  - was: "" -> now: "more than"
  - was: "" -> now: "A total below zero can happen when a very small freight amount is split over many lines, because the first line takes the difference (question 45)."

## question page 50: Story 11 — Jobs that cannot take freight for a reason other than being invoiced [REWORDED, saved 2026-12-26T18:21]

- Asked: Story 11 — Jobs that cannot take freight for a reason other than being invoiced
- Now (a): a, with one addition. Invoiced and paid jobs are skipped, with the message in S11-R20. Internal and No Charge jobs are skipped too, once Internal Work Orders is released (S9-R21, SV-11665). A Complete job that isn't invoiced gets the Freight line. Internal and No Charge jobs get no Freight line and no message.
  - was: "" -> now: "Internal and No Charge jobs get no Freight line and no message."

## question page 54: Story 9 — Avg Cost when a missing cost is entered and older stock is on hand [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 9 — Avg Cost when a missing cost is entered and older stock is on hand
- Now (a): a. Avg Cost is worked out again as if the parts had been received at the entered cost, for the units still in stock (S9-R32). In your example, with nothing used, it is $8.80. Units already used keep the cost they were used at (S9-R12). Used units come off the oldest receipt first, as today. If 5 of the 10 were picked together before the $10.00 was entered, those 5 keep $4.80 each. 1 unit at $8.00 and 4 at $10.00 are left, so Avg Cost is $9.60. Used units keep $0.00 only when all the stock on hand had no cost.
  - was: "$0.00." -> now: "the cost they were used at (S9-R12). Used units come off the oldest receipt first, as today. If 5 of the 10 were picked together before the $10.00 was entered, those 5 keep $4.80 each. 1 unit at $8.00 and 4 at $10.00 are left, so Avg Cost is $9.60. Used units keep $0.00 only when all the stock on hand had no cost."

## question page 55: Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show
- Now (b): b. Staff use Create Credit on the vendor invoice. Freight is its own row in the table, called Freight, with the vendor freight not yet credited filled in as its price. Staff enter quantity 1 and can lower the price. A credit for freight only needs no part row. Needs Freight Review and Mark Reviewed show on the credit in Returns › Credits and on the original vendor invoice's page, not on the work order (S11-R17). Design board 4.6 differs; follow this note. If the vendor invoice was deleted, Mark Reviewed is a button in the deletion message, and on the Needs Freight Review entry in the job's Audit Log for later. Only staff who can edit that job see Mark Reviewed. Clicking it clears the flag, and the Audit Log records who and when.
  - was: "invoice," -> now: "invoice. Freight is its own row in the table, called Freight,"
  - was: "a" -> now: "the vendor"
  - was: "amount." -> now: "not yet credited filled in as its price. Staff enter quantity 1 and can lower the price. A credit for freight only needs no part row."
  - was: "" -> now: "Design board 4.6 differs; follow this note."
  - was: "they show" -> now: "Mark Reviewed is a button"
  - was: "message" -> now: "message,"
  - was: "" -> now: "on the Needs Freight Review entry in"
  - was: "Log. Design board 4.6 differs." -> now: "Log for later. Only staff who can edit that job see Mark Reviewed. Clicking it clears the flag, and the Audit Log records who and when."

## question page 56: Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking) [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking)
- Now (b): b. The one first saved most recently, out of those that can still take parts (S9-R25). Go by the date the vendor invoice was first saved, not its invoice date. Later edits or added parts don't change the order.
  - was: "" -> now: "first"
  - was: "last," -> now: "most recently,"
  - was: "" -> now: "Go by the date the vendor invoice was first saved, not its invoice date. Later edits or added parts don't change the order."

## question page 63: How staff confirm a $0.00 line cost (S13-R28) [REWORDED, saved 2026-12-27T19:07]

- Asked: How staff confirm a $0.00 line cost (S13-R28)
- Now (a): a. A $0.00 cost that nobody has confirmed shows the amber "Cost missing" outline. Typing 0.00 confirms it, and the outline goes. This widens S13-R70, which gives the outline only to a blank cost. It shows on the same screens: Receive Parts, the bulk receive page and Edit Vendor Invoice. Tasks, the work order and Quick Receive don't show it. This applies to every line: job, part sale or stock. A blank cost or an unconfirmed $0.00 holds the vendor invoice (S13-R28). Before the receipt is saved, confirming needs only See Financial Data. A 0.00 typed on Tasks, the work order, Quick Receive, Receive Parts or the bulk receive page counts, and that line doesn't hold the vendor invoice. Once the vendor invoice is held, staff type 0.00 in Edit Vendor Invoice. This needs See Financial Data and Vendor and order management › Create & Edit at that location.
  - was: "Confirming" -> now: "This widens S13-R70, which gives the outline only to a blank cost. It shows on the same screens: Receive Parts, the bulk receive page and Edit Vendor Invoice. Tasks, the work order and Quick Receive don't show it. This applies to every line: job, part sale or stock. A blank cost or an unconfirmed $0.00 holds the vendor invoice (S13-R28). Before the receipt is saved, confirming needs only See Financial Data. A 0.00 typed on Tasks, the work order, Quick Receive, Receive Parts or the bulk receive page counts, and that line doesn't hold the vendor invoice. Once the vendor invoice is held, staff type 0.00 in Edit Vendor Invoice. This"
  - was: "location (S13-R28)." -> now: "location."

## question page 65: A corrected vendor invoice number that matches another location's invoice (S13-R19) [REWORDED, saved 2026-12-27T00:26]

- Asked: A corrected vendor invoice number that matches another location's invoice (S13-R19)
- Now (a): a. The same message shows: "Invoice number [number] is already recorded for [vendor]. Enter a different number." Nothing is saved, and no details of the other location's invoice are shown (S13-R19). This applies to every change of a saved vendor invoice's number or vendor, held or not (S13-R72). The change is blocked when that vendor and number already exist at this location, or at another location on the same company books. Only a new receipt with another location's number saves and is held (S13-R18).
  - was: "" -> now: "This applies to every change of a saved vendor invoice's number or vendor, held or not (S13-R72). The change is blocked when that vendor and number already exist at this location, or at another location on the same company books. Only a new receipt with another location's number saves and is held (S13-R18)."

## question page 66: Which header fields can change on a paid vendor invoice (S13-R16) [REWORDED, saved 2026-12-27T19:07]

- Asked: Which header fields can change on a paid vendor invoice (S13-R16)
- Now (a): a. On a paid vendor invoice, only the line description can be changed this way. The invoice number, date and vendor stay disabled (S13-R16). Money changes (quantity, cost, core charge, tax, freight and vendor charges) and an inventory line's part number are changed as corrections. For a part number change that keeps the same total, see question 67.
  - was: "" -> now: "(quantity, cost, core charge, tax, freight and vendor charges) and an inventory line's part number"
  - was: "still made" -> now: "changed"
  - was: "" -> now: "For a part number change that keeps the same total, see question 67."

## question page 67: A part-number change on a paid vendor invoice's inventory line (S13-R16) [REWORDED, saved 2026-12-27T19:07]

- Asked: A part-number change on a paid vendor invoice's inventory line (S13-R16)
- Now (a): a. If the total stays the same, it is saved in place, with the old and new part numbers in the history (S13-R16). In a closed period, it is held for confirmation first, but only for shops on Accounting Hub with Fiscal Period Closure live. QuickBooks shops get no such hold (S9-R13).
  - was: "first" -> now: "first, but only for shops on Accounting Hub with Fiscal Period Closure live. QuickBooks shops get no such hold"

## question page 68: Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail? [REWORDED, saved 2026-12-27T19:06]

- Asked: Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail?
- Now (a): a. Staff edit in place on the row and save with the row's Save button, as on Tasks (S1-R21). This covers part number edits on PO detail (S14-R1), and quantity edits on stock lines only. If the save fails, "Couldn't save." shows with Try Again, and the typed values stay. A disabled Save shows the same tooltips as on Tasks. If staff leave PO detail with an unsaved row, there is no warning and the edit is dropped. The unsaved changes window is only on Tasks (S1-R52).
  - was: "" -> now: "edits on PO detail (S14-R1),"
  - was: "" -> now: "stock lines only. If the save fails, "Couldn't save." shows with Try Again, and the typed values stay. A disabled Save shows the same tooltips as on Tasks. If staff leave"
  - was: "(S14-R1)." -> now: "with an unsaved row, there is no warning and the edit is dropped. The unsaved changes window is only on Tasks (S1-R52)."

## question page 69: Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see? [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see?
- Now (a): a. "This part number already exists." would still show, with no tooltip naming the part. This is only a safeguard and doesn't need a test, because no such user can be set up in this release. Linking a number needs Part Library and Inventory › Create & Edit (S16-R12), and anyone who can link can see every part in the company's Part Library (S14-R7). For them, the tooltip always names the part: "Already used by: [part]."
  - was: "" -> now: "would"
  - was: "shows," -> now: "show,"
  - was: "" -> now: "This is only a safeguard and doesn't need a test, because no such user can be set up in this release. Linking a number needs Part Library and Inventory › Create & Edit (S16-R12), and anyone who can link can see every part in the company's Part Library (S14-R7). For them, the tooltip always names the part: "Already used by: [part].""

## question page 70: Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number [REWORDED, saved 2026-12-26T18:21]

- Asked: Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number
- Now (a): a. If Save Link fails, the confirmation stays open with a message and a Try Again button. The message is "The change could not be saved. Your entries are kept." (the words S5-R10 already uses). Add Number is disabled while the field is empty. Removing an alternate number is out of this release.
  - was: "PRD doesn't give the" -> now: "message is "The change could not be saved. Your entries are kept." (the"
  - was: "for that message yet." -> now: "S5-R10 already uses)."

## question page 71: Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted? [REWORDED, saved 2026-12-27T19:06]

- Asked: Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?
- Now (b): b. The sign is the part's Part Library page. After the part is received, open that page and expand the location's row in the Parts table. The receipt is listed there with its date, vendor and invoice number. This list must count periods (S14-R12), so the receipt shows only under the part whose number has the same periods. Letter case, spaces, hyphens and asterisks are still ignored (S14-R11). A receipt for 332.34 shows on 332.34, not on 33234. If it shows on both, it's a bug. Receipts from before release follow the same rule. In question 25's example on the PRD Review page, the ZZFP33234 receipt that shows on ZZFP332.34 today then shows only on ZZFP33234, if that part is in the Part Library. It always stays on its vendor invoice and PO. Stock already combined isn't split.
  - was: "" -> now: "open that page and expand"
  - was: "" -> now: "location's row in the Parts table. The"
  - was: "" -> now: "there with its date, vendor and invoice number. This list must count periods (S14-R12), so the receipt shows only"
  - was: "with exactly" -> now: "whose number has"
  - was: "number, periods included (S14-R12). So a" -> now: "periods. Letter case, spaces, hyphens and asterisks are still ignored (S14-R11). A"
  - was: "" -> now: "If it shows on both, it's a bug. Receipts from before release follow the same rule. In question 25's example on the PRD Review page, the ZZFP33234 receipt that shows on ZZFP332.34 today then shows only on ZZFP33234, if that part is in the Part Library. It always stays on its vendor invoice and PO. Stock already combined isn't split."

## question page 72: Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns? [REWORDED, saved 2026-12-27T19:07]

- Asked: Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns?
- Now (a): a. No new column or tooltip: the list keeps today's columns (S15-R2). Staff reach receipts and vendor invoices from the PO: its detail page and its History. For current issues, the list shows today's signs: Order Status, and the amber missing-vendor warning on work-order and part-sale POs. The one addition is Parts Missing on a PO with no lines (S3-R25, S15-R28). It shows in the Vendor column, in amber like the missing-vendor warning. That column has no vendor name then. For other POs, Parts Missing shows on PO detail and in Drafts on Tasks (S4-R13). Overdue shows on the Tasks Receive tab and on the PO detail line (S1-R7), not on this list.
  - was: "Nothing" -> now: "No"
  - was: "on" -> now: "column or tooltip:"
  - was: "list, which" -> now: "list"
  - was: "" -> now: "For current issues, the list shows today's signs: Order Status, and the amber missing-vendor warning on work-order and part-sale POs. The one addition is Parts Missing on a PO with no lines (S3-R25, S15-R28). It shows in the Vendor column, in amber like the missing-vendor warning. That column has no vendor name then. For other POs, Parts Missing shows on PO detail and in Drafts on Tasks (S4-R13). Overdue shows on the Tasks Receive tab and on the PO detail line (S1-R7), not on this list."

## question page 75: Story 15, S15-R9: what does an empty history show? [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 15, S15-R9: what does an empty history show?
- Now (a): a. The page shows the column headers and "No history yet." If loading fails, PO history shows "PO history could not be loaded." with Try Again (S15-R9). The vendor invoice history page works the same way. An empty one shows "No history yet." If loading fails, it shows "Vendor invoice information could not be loaded." with Try Again.
  - was: "it" -> now: "PO history"
  - was: "" -> now: "The vendor invoice history page works the same way. An empty one shows "No history yet." If loading fails, it shows "Vendor invoice information could not be loaded." with Try Again."

## question page 76: Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded? [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded?
- Now (a): a. Names used today: - line authorized: "Line authorized" - quoted: "Part quoted" - "Part ordered" and "Part received" - quantity: "Part quantity changed" - price set at receipt or Sell override: "Part price changed" - part on a placed order deleted: "Part deleted" - part number: "Part number changed" - description: "Part description changed" New names: "Undo Placement", "Added to PO" (the PO number assignment), "Part vendor changed", "Part cost changed", "Vendor invoice deleted", "Not a separate vendor invoice", "Receive Later". Freight added, Freight line edited and Freight line removed are as in S15-R18. PO number assignment is recorded when the part is first put on a PO.
  - was: "Entries use the names S15-R18 gives," -> now: "Names used today: - line authorized: "Line authorized" - quoted: "Part quoted" - "Part ordered""
  - was: "today's names where they exist." -> now: ""Part received" - quantity: "Part quantity changed" - price set at receipt or Sell override: "Part price changed" - part on a placed order deleted: "Part deleted" - part number: "Part number changed" - description: "Part description changed" New names: "Undo Placement", "Added to PO" (the PO number assignment), "Part vendor changed", "Part cost changed", "Vendor invoice deleted", "Not a separate vendor invoice", "Receive Later". Freight added, Freight line edited and Freight line removed are as in S15-R18."
  - was: "If a new event has neither, please list it and we'll give you the name." -> now: ""

## question page 78: Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4) [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)
- Now (c): c. Both are needed: Vendor and order management › Create & Edit, and the destination's ordering permission (S2-R29, S16-R4). For a work order, that is Work orders › Order parts. A user with Create & Edit but without Order parts can still open Add Part, with Destination on Inventory. No work order is offered to them in Destination, not even the PO's own (question 16). A stock part they add goes on a separate inventory PO (question 122).
  - was: "" -> now: "A user with Create & Edit but without Order parts can still open Add Part, with Destination on Inventory. No work order is offered to them in Destination, not even the PO's own (question 16). A stock part they add goes on a separate inventory PO (question 122)."

## question page 79: Story 16 · what a Part Library viewer sees of a PO (S16-E2) [REWORDED, saved 2026-12-26T18:21]

- Asked: Story 16 · what a Part Library viewer sees of a PO (S16-E2)
- Now (a): a. They see the part, the quantity and the PO number. The PO number isn't a link, and PO detail doesn't open for them (S16-E2, S16-R11). The vendor shows. Only money is hidden without See Financial Data (S1-R47, S16-R5).
  - was: "" -> now: "The vendor shows. Only money is hidden without See Financial Data (S1-R47, S16-R5)."

## question page 81: Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1) [REWORDED, saved 2026-12-27T19:07]

- Asked: Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1)
- Now (a): a. ShopView adds a suffix such as "-2" on Retry, in place of the last characters, so the reference stays within 21 characters. Staff never type it. The exact suffix isn't a pass or fail point. Check that no other vendor invoice for that vendor in the same QuickBooks company uses the new reference. The vendor invoice shows it as "QuickBooks reference" (S17-R1).
  - was: "" -> now: "exact suffix isn't a pass or fail point. Check that no other vendor invoice for that vendor in the same QuickBooks company uses the new reference. The"

## question page 82: Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7) [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7)
- Now (a): a. For a shop using Accounting Hub, it shows after every receipt whose vendor invoice is held (S13-R23) or can't be sent to Accounting Hub. It shows in place of the plain "Receipt saved", with the same link to the vendor invoice for staff who can open it (S6-R10). Other shops don't see this message: - A shop using QuickBooks, or with no accounting connected, sees "Receipt saved". Any hold shows on the vendor invoice. - If a send to QuickBooks fails, it shows "Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported." (S17-R7).
  - was: "It" -> now: "For a shop using Accounting Hub, it"
  - was: "" -> now: "It shows in place of the plain "Receipt saved", with the same link to the vendor invoice for staff who can open it (S6-R10). Other shops don't see this message: - A shop using QuickBooks, or with no accounting connected, sees "Receipt saved". Any hold shows on the vendor invoice. - If a send to QuickBooks fails, it shows "Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported." (S17-R7)."

## question page 83: Story 18 · how a vendor invoice held for an Accounting Hub account posts once the account is set (S18-R5, S18-R14) [REWORDED, saved 2026-12-27T21:25]

- Asked: A vendor invoice is held because an Accounting Hub account is not set. Once the account is set, does it post by itself, or do staff send it again?
- Now (b): b. This is for shops using Accounting Hub. Once the account is set, Retry shows on the vendor invoice. Only staff with See Financial Data and Vendor and order management › Create & Edit at that location can use it, and the vendor invoice posts once (S18-R5). Choose Vendor Charges Account opens Accounting settings and returns to the same vendor invoice, as Open Accounting Hub settings does. This applies only to the two account holds: Freight account needed and Vendor charges account needed. Until staff press Retry, the vendor invoice keeps its Needs Export Review badge and reason. One that hasn't posted yet shows Pending/Held. One that already posted keeps Unpaid, Partial or Paid (S13-R53). If that Retry fails, the badge and reason go, and the failure message shows with Retry, as in question 87. If another hold is also open, Retry shows once that one clears. A vendor invoice with only other holds posts by itself when the last one clears (S18-R1). For shops using QuickBooks, a missing account shows on QB Unexported, with Retry there (S18-R12, S18-R15, question 84).
  - was: "" -> now: "This is for shops using Accounting Hub."
  - was: "a" -> now: ""
  - was: "" -> now: "This applies only to the two account holds: Freight account needed and Vendor charges account needed. Until staff press Retry, the vendor invoice keeps its Needs Export Review badge and reason. One that hasn't posted yet shows Pending/Held. One that already posted keeps Unpaid, Partial or Paid (S13-R53). If that Retry fails, the badge and reason go, and the failure message shows with Retry, as in question 87. If another hold is also open, Retry shows once that one clears. A vendor invoice with only other holds posts by itself when the last one clears (S18-R1). For shops using QuickBooks, a missing account shows on QB Unexported, with Retry there (S18-R12, S18-R15, question 84)."

## question page 86: Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held) [REWORDED, saved 2026-12-27T00:26]

- Asked: Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)
- Now (a): a. Show the named reason where the PRD has one. For any other failure, show QuickBooks' own message as the reason (S17-R4, S17-R7). Three cases have fixed words: - QuickBooks doesn't answer in time: "QuickBooks took too long to answer. Retry it." - QuickBooks gives no usable message: "An error occurred while syncing to QuickBooks. Please try again or contact support if the issue persists." - QuickBooks refuses to delete a bill: "QuickBooks couldn't delete this bill." (question 124 in the PO and Receiving questions) The first two are today's words.
  - was: "" -> now: "Three cases have fixed words: - QuickBooks doesn't answer in time: "QuickBooks took too long to answer. Retry it." - QuickBooks gives no usable message: "An error occurred while syncing to QuickBooks. Please try again or contact support if the issue persists." - QuickBooks refuses to delete a bill: "QuickBooks couldn't delete this bill." (question 124 in the PO and Receiving questions) The first two are today's words."

## question page 87: What staff see when sending a vendor invoice to Accounting Hub fails (high risk) [REWORDED, saved 2026-12-27T00:26]

- Asked: What staff see when sending a vendor invoice to Accounting Hub fails (high risk)
- Now (a): a. The receipt stays saved, and the failure shows. Right after saving, staff see "Receipt saved. Accounting completion still needs attention." (S18-R7). The Status column on Vendor Invoices and the vendor invoice page then show "The vendor invoice could not be sent to Accounting Hub." with Retry under it, and no badge. After Retry works: "Vendor invoice [number] was sent to Accounting Hub.", and the failure message goes. If it fails again, the message and Retry stay. Retry needs See Financial Data and Vendor and order management › Create & Edit at that location, as in S17-R4.
  - was: "" -> now: "failure shows. Right after saving, staff see "Receipt saved. Accounting completion still needs attention." (S18-R7). The Status column on Vendor Invoices and the"
  - was: "shows that" -> now: "page then show "The vendor invoice could not be sent to Accounting Hub." with Retry under it, and no badge. After Retry works: "Vendor invoice [number] was sent to Accounting Hub.", and"
  - was: "send failed. Staff with" -> now: "failure message goes. If it fails again, the message and Retry stay. Retry needs"
  - was: "location can send it again from that vendor invoice" -> now: "location, as"
  - was: "Vendor Invoices." -> now: "S17-R4."

## question page 88: Deleting a work order after its received parts were returned (high risk) [REWORDED, saved 2026-12-27T19:07]

- Asked: Deleting a work order after its received parts were returned (high risk)
- Now (b): b, with one change: the PO is kept and can be opened, but it isn't on the Purchase Orders list. If a work order's received parts were all returned and the work order is then deleted, its PO opens from search, its vendor invoice or its return. This is an exception to S5-R7. The job's units still on order come off the PO, so nothing is left to receive and it shows Fulfilled. If another job's parts on it are still to come, it stays on the list and doesn't show Fulfilled. If any received part wasn't returned, the work order can't be deleted, as today.
  - was: "b." -> now: "b, with one change: the PO is kept and can be opened, but it isn't on the Purchase Orders list."
  - was: "PO's" -> now: "work order's"
  - was: "its" -> now: "the"
  - was: "the" -> now: "its"
  - was: "stays listed and can be opened." -> now: "opens from search, its vendor invoice or its return."
  - was: "S5-R7," -> now: "S5-R7. The job's units still on order come off the PO,"
  - was: "its vendor invoices" -> now: "nothing is left to receive"
  - was: "returns" -> now: "it shows Fulfilled. If another job's parts on it are"
  - was: "have a PO" -> now: ""
  - was: "point to." -> now: "come, it stays on the list and doesn't show Fulfilled. If any received part wasn't returned, the work order can't be deleted, as today."

## question page 94: Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation [REWORDED, saved 2026-12-27T00:26]

- Asked: Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation
- Now (a): a. Follow S1-R52. Add the "need finishing" state, show the window when staff choose Receive too, and leave out the subtitle. The title keeps its full stop. With more than one line: - "You have unsaved changes on [N] lines." - "[N] lines need finishing before they can be saved. Finish them or keep editing." With one line: - "You have unsaved changes on 1 line." - "1 line needs finishing before it can be saved. Finish it or keep editing."
  - was: ""[N] lines need" -> now: ""need"
  - was: "stop:" -> now: "stop. With more than one line: -"
  - was: "" -> now: "- "[N] lines need finishing before they can be saved. Finish them or keep editing." With one line: - "You have unsaved changes on 1 line." - "1 line needs finishing before it can be saved. Finish it or keep editing.""

## question page 103: Settings › Work Orders: saving the parts switches [REWORDED, saved 2026-12-27T19:07]

- Asked: Settings › Work Orders: saving the parts switches
- Now (a): a. Keep today's way of saving the Settings page, including today's question "Turn off Require Ordering Parts?" with Turn off and Cancel. Two of its lines are new in this release: - "Parts already on a work order keep the state they are in." becomes "Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today." - The count line drops "No record is changed by this switch." and counts only the parts that will move: "[N] parts at this location are affected by this requirement today." Turning the setting on keeps today's text. Test the clock too: for the parts that move, it starts on the day the setting is turned off, not on the approval date. Parts approved after that start on their approval day (S1-R7). An approved job part on a Draft PO hasn't been ordered, so it moves too and stays on its PO. It shows Awaiting, and its PO line is no longer Draft. When no Draft lines are left, the PO leaves Drafts and shows as placed, even with no vendor (S4-R1). No staff order is recorded. Stock lines don't change.
  - was: "the" -> now: "today's"
  - was: "before" -> now: ""Turn off"
  - was: "Parts is turned off. Its text changes to:" -> now: "Parts?" with Turn off and Cancel. Two of its lines are new in this release: - "Parts already on a work order keep the state they are in." becomes"
  - was: "" -> now: "- The count line drops "No record is changed by this switch." and counts only the parts that will move: "[N] parts at this location are affected by this requirement today." Turning the setting on keeps today's text. Test the clock too: for the parts that move, it starts on the day the setting is turned off, not on the approval date. Parts approved after that start on their approval day (S1-R7). An approved job part on a Draft PO hasn't been ordered, so it moves too and stays on its PO. It shows Awaiting, and its PO line is no longer Draft. When no Draft lines are left, the PO leaves Drafts and shows as placed, even with no vendor (S4-R1). No staff order is recorded. Stock lines don't change."

## question page 112: With Require Receiving on, is Create Invoice blocked while a part is not received? [REWORDED, saved 2026-12-27T00:26]

- Asked: With Require Receiving Parts Before Completion on, is "Create Invoice" blocked while an ordered part is not received?
- Now (a): a. Blocked, as S8-R4 says and as today. With Require Receiving Parts Before Completion on, staff can't create the invoice until the part is received or someone with Work orders › Receive later uses the exception. The missing part doesn't disable Create Invoice on Finance; what happens next depends on the work order: - Not Complete: clicking opens the completion window. Its "Receive parts" step says "Need to "Receive Parts" first in order to complete the work order". The window's own Create Invoice is disabled, with no tooltip. - Complete: clicking is refused with "Cannot create invoice. All vendor parts must be received before completing the work order." - Shop requires review: the Finance button is disabled until the work order is Complete, with "Complete every line and review this work order before invoicing." Part sales aren't blocked (S8-E4).
  - was: "says." -> now: "says and as today."
  - was: "If ShopView allows it today," -> now: "The missing part doesn't disable Create Invoice on Finance; what happens next depends on the work order: - Not Complete: clicking opens the completion window. Its "Receive parts" step says "Need to "Receive Parts" first in order to complete the work order". The window's own Create Invoice is disabled, with no tooltip. - Complete: clicking is refused with "Cannot create invoice. All vendor parts must be received before completing the work order." - Shop requires review: the Finance button is disabled until the work order is Complete, with "Complete every line and review"
  - was: "is a change from today." -> now: "work order before invoicing." Part sales aren't blocked (S8-E4)."

## question page 116: Staff without See Financial Data: how can they order, receive or invoice when the role editor turns it on? [REWORDED, saved 2026-12-27T19:07]

- Asked: The PRD has rules for staff who receive, order or invoice without See Financial Data. Today the role editor turns See Financial Data on whenever "Order parts" is ticked, and "Invoicing & payments" can't be on without it. Which is intended?
- Now (a): a. The role editor stays as today. The rules for staff without See Financial Data cover those who receive with Vendor and order management › Create & Edit and don't have Order parts. They receive from Tasks, PO detail or the Purchase Orders list, not from the work order. Invoicing without See Financial Data isn't possible, as today. In Quick Receive, New PO and Add Part on PO detail, these staff can choose only Inventory. A work order needs Order parts, a part sale needs Part sales › Create & Edit, and both need See Financial Data. So for them, S6-R46 and S6-R50 apply only to Inventory lines. Please remove the job-line tests. On Tasks, Add Part still lets them add a part to a work order without a price, as today, if they have Work order lines › Create & Edit. Receive Later isn't offered to them anywhere, even if their role has that permission. This is as today, not a change to S8-R4 or S16-R14: Receive Later sits with Receive on the work order, which needs Order parts, and Tasks doesn't have it (question 80). That is the expected result for the held test.
  - was: "list." -> now: "list, not from the work order."
  - was: "" -> now: "In Quick Receive, New PO and Add Part on PO detail, these staff can choose only Inventory. A work order needs Order parts, a part sale needs Part sales › Create & Edit, and both need See Financial Data. So for them, S6-R46 and S6-R50 apply only to Inventory lines. Please remove the job-line tests. On Tasks, Add Part still lets them add a part to a work order without a price, as today, if they have Work order lines › Create & Edit. Receive Later isn't offered to them anywhere, even if their role has that permission. This is as today, not a change to S8-R4 or S16-R14: Receive Later sits with Receive on the work order, which needs Order parts, and Tasks doesn't have it (question 80). That is the expected result for the held test."

## question page 118: Can a PO with a work order be closed as "Receive As Order Fulfilled" after the release? [REWORDED, saved 2026-12-27T19:07]

- Asked: Today only an inventory PO can be closed short with "Receive As Order Fulfilled": Receive Parts asks for the Delivery status only when the PO has no work order. After the release, can a PO with a work order be closed as fulfilled at all? And if it can, does its job part that is still not received show "Awaiting" and appear on the Tasks Receive tab?
- Now (a): a, with one correction: after release, staff can't close an inventory PO short either. Receive doesn't ask for the Delivery status on any PO, so "Receive As Order Fulfilled" is gone (S5-R5). Please remove the test that closes a PO with a work order as fulfilled. What hasn't arrived stays on the PO until it arrives or staff cancel it. A PO closed as Fulfilled before release stays closed. Some older POs with a work order, for example S1-819, can be Fulfilled with a part still Awaiting. If you find one like that before release, test it: the part shows on Receive without Overdue, and the PO stays Fulfilled. If you find none, skip that test.
  - was: "correction. A" -> now: "correction: after release, staff can't close an inventory PO short either. Receive doesn't ask for the Delivery status on any PO, so "Receive As Order Fulfilled" is gone (S5-R5). Please remove the test that closes a"
  - was: "can't be closed" -> now: ""
  - was: "fulfilled, so please remove that test. After release, an inventory PO can't be closed short either, because Receive no longer asks for the Delivery status (S5-R5)." -> now: "fulfilled."
  - was: "" -> now: "Some older POs with a work order, for example S1-819, can be Fulfilled with a part still Awaiting. If you find one like that before release, test it: the part shows on Receive without Overdue, and the PO stays Fulfilled. If you find none, skip that test."

## question page 26: Stories 3 and 4: failure messages for two saving actions [NEW, saved 2026-12-27T19:06]

- Asked: Which message shows when Order Details Complete fails, and when Save & Close fails while placing a PO?
- Now (a): a. Order Details Complete shows "Placement could not be confirmed. Check the PO and try again." (S4-R10). This message has no Try Again button: staff check the PO first, then choose Order Details Complete again. Save & Close on a New PO shows "The purchase order could not be saved. Your entries are kept." with a Try Again button (S2-R10). If the save fails because no PO number could be assigned, "The PO number could not be reserved." shows instead (S3-R8, question 21 on this page).

## question page 32: Where staff search for a PO line by part number, and the unpicked-match message (Story 6) [NEW, saved 2026-12-27T21:25]

- Asked: Where staff search for a PO line by part number, and the unpicked-match message (Story 6)
- Now (a): a. Staff search by part number on the Purchase Orders list (S6-R5) and choose Receive on a PO. Receive Parts has no search or suggestion list, so the first sentence of S6-R6 doesn't apply. A part that is only requested isn't listed; staff order it first, then receive it (S6-E7). If the same part from the same vendor is also waiting for another job, or on more than one stock PO, Receive Parts shows a row for each match, with its Destination and PO (S6-R6). These rows start unticked. Staff tick what arrived, one or more. If staff leave them all unticked, the part counts as not arrived: it stays waiting, and staff can still save the other ticked parts. If nothing at all is ticked, the save button is off with the tooltip "Choose which order this part is for." in place of "Tick the parts you received." (S6-R38). The chosen vendor's other parts still start ticked. Parts with no vendor start unticked (question 24 on the PRD Review page). No pick is needed when: - the part was ticked on Tasks, because that is already the pick; - the part is waiting for one job's order and one stock order. Both show as rows, each with its quantity filled in.

## question page 35: Moving a part to a job that already exists, and splitting one supplier line between a job and stock [NEW, saved 2026-12-27T00:26]

- Asked: Which action moves a part to a job that already exists, and how is one supplier line made for both a job and stock?
- Now (a): a. A part moves to another job only with today's "Split work order", which makes a new work order. There is no move to a job that already exists. For S19-E2, use it on a work order that isn't invoiced or paid: S2-1057 is the new work order. The received part moves with its line and keeps its original PO and vendor invoice (S7-R18, S19-R5). One supplier line covers both a job and stock when the same part from the same vendor is on a job's order and a stock order. Receive Parts shows two rows, each with its quantity filled in, for example 6 and 4. Staff change Qty Received on each row, for example to 5 and 5 (S6-R3, S7-R10). These rows are the destination step; no other window opens. The "more than ordered" question shows only if the total is above what is still to come on both rows.

## question page 47: Splitting freight: which line is first when parts of several POs are received together? [NEW, saved 2026-12-27T00:26]

- Asked: When Receive opens from Tasks with parts of several POs, which line is "the first line in the receiving table" for the leftover freight cent?
- Now (b): b. The part added first to its PO takes the leftover cents (S10-R6). When Receive Parts has lines from several POs, the lowest PO comes first. The lowest PO is worked out by the number after the dash (S19-R2), so S2-1050 comes before I2-3001. Only lines being received count; the others get no share and are skipped. The order on screen doesn't matter, even when lines ticked in Tasks show first (S6-R1).

## question page 48: Story 10 — Cancel or X on a reopened Add freight box [NEW, saved 2026-12-27T19:07]

- Asked: Story 10 — Cancel or X on a reopened Add freight box
- Now (b): b, and c for the second part. Cancel or X closes the box and keeps the freight added before. This differs from S10-R1, which says Cancel or X removes it. A trash icon on the Freight row removes freight that isn't saved yet. Continue Receiving shows the saved freight, but staff can't change or remove it there (S13-R5). Its shares and the jobs' Freight lines don't change. Freight typed during Continue Receiving is added to the saved freight (S13-R4) and is split only over the lines received now. This changes S10-R6, which says lines added later by Continue Receiving carry no freight share. That stays true only when no new freight is typed. Staff correct saved freight with Edit Vendor Invoice.

## question page 53: Story 9 — Which reports and screens show Cost Pending and leave freight out [NEW, saved 2026-12-27T19:07]

- Asked: Story 9 — Which reports and screens show Cost Pending and leave freight out
- Now (a): a. Cost Pending shows in these columns. Engineering still has to confirm this list. - Sales: Parts Cost, Parts Margin, Profit, Margin - Service Advisor Analysis: Parts Cost, Parts Profit, Parts Margin, Total Profit, Total Margin - Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin % - Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin % - Parts Velocity: Avg Cost, Margin, Margin % - Inventory Value: Unit Cost, Margin, Margin %, Total Cost - Internal Work Orders: Parts cost, Redo parts cost Revenue and labor columns keep their numbers. Totals keep their number with Cost Pending beside it (S9-R14). Cost, profit and margin totals count only items with a known cost. Revenue totals count everything. Example: a $300 sale with $200 cost plus a $200 sale with no cost shows revenue $500 and profit "$100, Cost Pending". Job cost, part cost and margin reports include no vendor freight (S9-R3), so adding vendor freight doesn't change the cost columns above. The customer Freight line counts where whole-job fees count today (S11-R21): in the Adjustments column, and in the totals that include it, on Sales, Service Advisor Analysis, Sales By Customer, Sales By Representative and Work In Progress. Reports that show whole invoice totals include it there too, for example Invoice Subtotal and Invoice Total on Sales Tax Collected.

## question page 58: Where the old Accept Delivery address is found (S13-R51) [NEW, saved 2026-12-26T18:21]

- Asked: Where the old Accept Delivery address is found (S13-R51)
- Now (a): a. The address is /accept-delivery/ followed by the PO's internal ID, and it opens Receive Parts for that PO (S13-R51). We found no link to it in the app, so type it in the browser. To find the ID, open the PO and copy it from the address, after /order/.

## question page 85: Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7) [NEW, saved 2026-12-26T01:50]

- Asked: Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7)
- Now (a): a. It shows on the vendor invoice page in ShopView when its information can't load, with a Try Again button (S19-R7).

## question page 90: Failure messages: words "Try again." or a Try Again button [NEW, saved 2026-12-27T19:07]

- Asked: Failure messages: words "Try again." or a Try Again button
- Now (a): a. The message stops before "Try again.", and a Try Again button retries. Exception: "Placement could not be confirmed. Check the PO and try again." (S4-R10) keeps its full words and has no Try Again button. It shows for Order on PO detail and for Order Details Complete. Staff check the PO first, then choose the same button again. A failed Order on Tasks shows "The purchase order could not be saved. Your entries are kept." with Try Again (S2-R10).

## question page 91: Part number already used: the short message under the part number box [NEW, saved 2026-12-26T01:50]

- Asked: Part number already used: the short message under the part number box
- Now (a): a. Add Part on Tasks and on Inventory shows "[part number] already exists at this location." (S1-R48, S14-N3). The Part Numbers window keeps "This part number already exists." (S14-R9).

## question page 92: Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip [NEW, saved 2026-12-26T01:50]

- Asked: Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip
- Now (a): a. "Over the printed total" (S13-R53).

## question page 93: Tasks Group By chip text while Work Order is chosen [NEW, saved 2026-12-26T01:50]

- Asked: Tasks Group By chip text while Work Order is chosen
- Now (a): a. The chip reads "Group By: Work Order" when Work Order is chosen (S1-R45).

## question page 95: PRD messages and labels that no board shows [NEW, saved 2026-12-26T01:50]

- Asked: PRD messages and labels that no board shows
- Now (a): a. All of these texts stay as the PRD has them.

## question page 97: Tasks Drafts window: columns [NEW, saved 2026-12-26T01:50]

- Asked: Tasks Drafts window: columns
- Now (a): a. The columns are PO, Missing, Vendor, Created By and Created On (S3-R15). There is no Status column.

## question page 98: Letter case: section heading "Receive parts" and the label "Total cost" [NEW, saved 2026-12-26T01:50]

- Asked: Letter case: section heading "Receive parts" and the label "Total cost"
- Now (a): a. The heading reads "Receive Parts", and the label reads "Total Cost".

## question page 99: Receive Parts: Destination and PO columns [NEW, saved 2026-12-26T01:50]

- Asked: Receive Parts: Destination and PO columns
- Now (b): b. Receive Parts has its own Destination and PO columns, as in the design. This differs from S6-R26, which puts both on a line under the description.

## question page 100: Tasks Receive tab: where Status sits, and the narrow Qty column [NEW, saved 2026-12-26T01:50]

- Asked: Tasks Receive tab: where Status sits, and the narrow Qty column
- Now (a): a. PO comes right after Vendor (S1-R47), then PO Created (S1-R54), then Status. The Qty column must show 3-digit quantities in full; the design widens it if needed.

## question page 101: Receive Parts: long descriptions and the freight column [NEW, saved 2026-12-26T01:50]

- Asked: Receive Parts: long descriptions and the freight column
- Now (a): a. The full description shows, with or without the Freight column.

## question page 102: New PO window: parts table wider than the window [NEW, saved 2026-12-26T01:50]

- Asked: New PO window: parts table wider than the window
- Now (a): a. The parts table fits the New PO window, with no sideways scrolling.

## question page 104: Field messages the PRD does not have [NEW, saved 2026-12-27T19:07]

- Asked: Field messages the PRD does not have
- Now (a): a. The design's extra field messages aren't used. Save is disabled, with the tooltip "Still needed: [fields]." Add Part needs a Destination, a Description and a Qty above 0. For example: "Still needed: Destination, Qty." Inventory also needs a part number, with these messages: "Enter a part number for the Inventory part." and "[part number] already exists at this location." (S1-R48). Cost and Sell Price are optional. Sell Price starts empty (SV-14295). A job part saved without one, on a line awaiting approval, goes to Requested. To save a row already on the Requested tab, staff with See Financial Data still need a sell price (S1-R21). Staff without it aren't asked for one. Letters typed in Cost or Sell Price aren't kept, so they don't stop Save. A negative cost isn't accepted and shows today's own message. A negative sell price is accepted (SV-14295). Quick Receive is different on purpose: its Sell Price must be 0 or more (S6-R46).

## question page 105: Stock pills: what decides green, amber or red [NEW, saved 2026-12-27T00:26]

- Asked: Stock pills: what decides green, amber or red
- Now (b): b. The same rule as today's Inventory list: red below Min, amber above Max, green in between. A blank Min or Max counts as 0, as today. So: - 0 Available with Min 0 or blank is green, not red. - A part with stock and a blank Max is amber, unless it is below its Min, which is red. - A negative count is red.

## question page 106: Tasks PO column: header tooltip says "Blank", the PRD says a dash [NEW, saved 2026-12-27T19:07]

- Asked: Tasks PO column: header tooltip says "Blank", the PRD says a dash
- Now (a): a, with different words. The full tooltip is: "The purchase order the part is on. A dash until the part is on a PO." A part on a Draft PO has a PO number before it is ordered (S1-R47).

## question page 107: Button label "Add to This Vendor Invoice" [NEW, saved 2026-12-26T01:50]

- Asked: Button label "Add to This Vendor Invoice"
- Now (a): a. The button reads "Add to Vendor Invoice" everywhere.

## question page 109: Receive Parts: link name "+ Vendor charge" or "+ Add Vendor Charge", and where the discount hint shows [NEW, saved 2026-12-26T01:50]

- Asked: Receive Parts: link name "+ Vendor charge" or "+ Add Vendor Charge", and where the discount hint shows
- Now (a): a. The link reads "+ Vendor charge". Its own tooltip reads "To enter a discount, type a negative amount." There is no info icon (S13-R6).

## question page 110: Vendor invoice page: colour of Create Return and Create Credit, and whether they also show on the history page [NEW, saved 2026-12-26T01:50]

- Asked: Vendor invoice page: colour of Create Return and Create Credit, and whether they also show on the history page
- Now (a): a. They are standard white secondary buttons, on the vendor invoice page only (S7-R19). They don't show on the history page.

## question page 111: Quick Receive: does it open with one blank part row, or with no part row until "+ Add Part"? [NEW, saved 2026-12-27T00:26]

- Asked: Quick Receive: does it open with one blank part row, or with no part row until "+ Add Part"?
- Now (b): b. Quick Receive opens with one blank part row, with Destination Inventory and Qty 1. Cost and Sell Price start blank; the $0.00 in the design is only a placeholder. The cursor starts in Vendor (S6-R43). The untouched blank row doesn't count as a part. With only that row, and the vendor, invoice number and date filled in, the Receive Parts tooltip says "Add at least one part." Once staff type or choose something in the row, the messages for that row apply, starting with "Part number is required." Cost can be left blank, but a blank cost holds the vendor invoice (S13-R28). A 0.00 typed by staff with See Financial Data counts as a cost and doesn't hold it.

## question page 114: When Tasks fails to refresh, how are the parts already on screen shown as not refreshed? [NEW, saved 2026-12-26T01:50]

- Asked: When a Tasks refresh fails, is the sentence "The parts below were not refreshed." in the error box enough, or must the parts themselves also be marked?
- Now (a): a. The red box is enough: "Parts could not be loaded.", "The parts below were not refreshed." and Try Again. The rows look as before (S1-R8).

## question page 115: What does a Tasks tab with no parts at all say? [NEW, saved 2026-12-27T00:26]

- Asked: When a Tasks tab has no parts at all (not because of a search), what does it show?
- Now (a): a. A tab with no parts at all shows: - Requested: "No parts to quote." - Auth To Order: "No parts to order." - Receive: "No parts to receive." - Inventory: "No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested." (S2-R20) If the Assignee filter leaves the tab empty, it shows "No parts match these filters" with "Try removing a filter to widen your results." and Clear all filters. This also shows when a filter and a search are both on. Clear all filters clears Assignee, not the search or Group By. With only a search, it shows "No parts match your search." with Clear Search (S1-N2).

## question page 117: On New PO, does "Which line is this part for?" open on "Add" or on "Save & Close"? [NEW, saved 2026-12-27T00:26]

- Asked: On New PO, when the chosen work order has more than one approved line, does "Which line is this part for?" open when staff click "Add" for the part, or when they click "Save & Close"?
- Now (a): a. On New PO, the question opens when staff choose Add for the part, so the table shows the line before the PO is saved (S3-R27). Only Approved lines count. With one Approved line, the part goes on it and no question opens. With two or more, "Which line is this part for?" opens and lists only those lines. The number in "[work order] has [N] lines. Choose the line this part goes on." counts only those too (S1-R48).

## question page 122: Stock added with "Add Part" on a work order's PO: same PO or an inventory PO? [NEW, saved 2026-12-27T19:07]

- Asked: On a work order's PO, staff click Add Part and leave Destination on Inventory. Where does the new line go?
- Now (a): a. When staff use Add Part on a job's PO, a stock line goes on a separate inventory PO (S2-R11). Each save creates a new inventory PO with the vendor of the order staff added the part to. It never joins an existing one. - If the job's PO was placed by a phone order and Order Details Complete isn't done yet, the stock line is part of that order. It shows as Ordered and keeps that order's phoned-in time. Message: "Saved PO [PO number] as ordered with [vendor]." The new PO has no Parts Missing or Order Details Complete. The job's PO keeps Parts Missing, and Order Details Complete still needs a part on it (S3-R25). If the order was only for stock, staff use Delete PO on the empty job PO. - Otherwise it is a Draft until staff order it, even if the job's PO shows Parts Missing because it has no lines. Message: "Saved PO [PO number] as a Draft." With no vendor, it shows in Drafts as Vendor Missing (S3-R15). For stock lines, this replaces the part of S2-R29 that puts the new line on the open PO. On an inventory PO, Add Part puts the stock line on that same PO (S2-R4).

## question page 124: A deleted vendor invoice that QuickBooks refused to delete: where do staff retry? [NEW, saved 2026-12-27T00:26]

- Asked: The vendor invoice is gone from ShopView's list, so its row and its Retry button are gone too. Where do staff see the refused delete and retry it?
- Now (a): a. Staff see it on Reports › QB Unexported, with the reason "QuickBooks couldn't delete this bill." and a Retry button. This reason shows instead of QuickBooks' own message. It is only for a delete QuickBooks refuses after the check in S13-R64 has passed. When Retry works, the row leaves the report with no message. If QuickBooks refuses again, the row, reason and Retry stay, and the report's usual error message shows, as today. The row has Retry in place of Export. Mark as Exported stays, for when someone deletes the bill in QuickBooks by hand. Both need See Financial Data and Vendor and order management › Create & Edit at that location (S17-R4). Retry doesn't need Vendor and order management › Delete.

## question page 126: Deleting a vendor invoice that someone else has just paid: which message shows? [NEW, saved 2026-12-27T00:26]

- Asked: The vendor invoice must not be deleted. Which message do staff see?
- Now (a): a. The confirmation closes, and staff see the yellow alert "This invoice changed. Refresh to see the latest details. Your entries will be kept." with Refresh, under the Vendor Invoices page title (S13-R11). Nothing is deleted. After the refresh, Delete Vendor Invoice is no longer offered (S13-R57). A return or credit made in the meantime gives the same result.

## PRD Review page 1: Tasks depends on status rules that aren't live yet [REWORDED, saved 2026-12-26T18:21]

- Asked: How should Tasks handle the rules that aren't live yet?
- Now (A): A. Tasks reads the work order's own part status (S1-R17), so the PRD stays as is. The Status Flow fixes the PRD relies on (SV-14244, SV-14295, SV-14135, and P8, which needs a ticket) must ship before or with this feature. P19 is already part of it. Engineering confirms the order at kickoff. P3 ships with SV-14295, so it's covered.
  - was: "" -> now: "P3 ships with SV-14295, so it's covered."

## PRD Review page 10: Vendor invoice total in the Open API [REWORDED, saved 2026-12-27T19:06]

- Asked: What should the Open API report as the vendor invoice total?
- Now (A): A. Total stays the amount owed, as it is today. Freight and each vendor charge are returned too, matching S13-R7 and the QuickBooks bill. For US QuickBooks companies, the bill total is lower than the Open API total by the tax (question 9 on this page).
  - was: "" -> now: "For US QuickBooks companies, the bill total is lower than the Open API total by the tax (question 9 on this page)."

## PRD Review page 11: Other ways parts get ordered from the work order [REWORDED, saved 2026-12-27T00:25]

- Asked: What happens to these three ordering paths?
- Now (A): A. All three stay as today. S4-R3 is about the part's own Order button. Each path counts as a real order: the Overdue clock starts (S1-R7) and the person acting becomes the assignee (S1-R22). As today, all three order parts only on Approved or Complete lines, never on a line awaiting approval or declined. A Requested part on an approved line is rare, because approving a line makes its vendor parts Authorized to Order, even if details are missing.
  - was: "today, which matches the v0.82 decision to keep the work order as it is." -> now: "today."
  - was: "" -> now: "own"
  - was: "an" -> now: "a real"
  - was: "" -> now: "Overdue"
  - was: "" -> now: "As today, all three order parts only on Approved or Complete lines, never on a line awaiting approval or declined. A Requested part on an approved line is rare, because approving a line makes its vendor parts Authorized to Order, even if details are missing."

## PRD Review page 12: Parts left at Auth To Order when Require Ordering Parts is off [REWORDED, saved 2026-12-27T00:25]

- Asked: Where should these parts show?
- Now (B): B. With Require Ordering Parts off, these parts show on the Receive tab, not Auth To Order (S1-R15, S1-R29, S15-R32). This happens at release, and again each time a shop turns the setting off later. It covers approved work-order parts and authorized part-sale parts that weren't ordered yet. Each part keeps its quantity and goes on the job's PO right away. ShopView creates the PO if there is none, even with no vendor (S4-R1). The PO column shows the PO number, and the PO is on the Purchase Orders list. The part shows Awaiting with Receive, and has no Order button on Tasks or the work order. Its Overdue clock starts that day: release day (S15-R10), or the day the setting is turned off.
  - was: "The PRD already puts them on the Receive tab: with" -> now: "With"
  - was: "approved" -> now: "these"
  - was: "are" -> now: "show"
  - was: "" -> now: "the"
  - was: "instead of" -> now: "tab, not"
  - was: "(S1-R29, S1-R15), as for" -> now: "(S1-R15, S1-R29, S15-R32). This happens at release, and again each time a shop turns the setting off later. It covers approved work-order parts and authorized part-sale parts that weren't ordered yet. Each"
  - was: "sales at release (S15-R32). Their" -> now: "keeps its quantity and goes on the job's PO right away. ShopView creates the PO if there is none, even with no vendor (S4-R1). The PO column shows the PO number, and the PO is on the Purchase Orders list. The part shows Awaiting with Receive, and has no Order button on Tasks or the work order. Its"
  - was: "on" -> now: "that day:"
  - was: "(S15-R10)." -> now: "(S15-R10), or the day the setting is turned off."

## PRD Review page 13: Two meanings of "Under-supplied" [REWORDED, saved 2026-12-27T00:25]

- Asked: How should the two lists relate? And should Total Qty be the on-hand figure the Inventory page shows today?
- Now (A): A, without a rename. The Inventory page's Under-supplied filter stays as today (section 2). The Tasks Inventory tab follows S2-R20 and also counts On order and On draft PO, so the two lists can differ. Tasks doesn't show the name "Under-supplied"; the tab is called Inventory. Total Qty is the figure the Inventory page shows today: - If any bin is above zero, only the bins above zero are added. Bins of +5 and -3 show 5. - If no bin is above zero, the column shows the negative total, for example -3. A negative Total Qty counts as zero only when working out what is under-supplied and the order quantity (S2-R9, S2-R20).
  - was: "" -> now: "page's Under-supplied"
  - was: "" -> now: "also"
  - was: "on" -> now: "On"
  - was: "on" -> now: "On"
  - was: "on purpose," -> now: "PO,"
  - was: ""Under-supplied" isn't shown anywhere on Tasks;" -> now: "Tasks doesn't show the name "Under-supplied";"
  - was: "Inventory, so no new name is needed." -> now: "Inventory."
  - was: "today, with a" -> now: "today: - If any bin is above zero, only the bins above zero are added. Bins of +5 and -3 show 5. - If no bin is above zero, the column shows the"
  - was: "count" -> now: "total, for example -3. A negative Total Qty counts"
  - was: "zero." -> now: "zero only when working out what is under-supplied and the order quantity (S2-R9, S2-R20)."

## PRD Review page 15: Saving a Requested row without a sell price [REWORDED, saved 2026-12-27T00:25]

- Asked: Should Requested-tab Save need a sell price?
- Now (A): A, for staff without See Financial Data. They can't see the sell price, so Save doesn't ask them for it, on the row or in the bar. The row still needs a description and a quantity. The part stays Requested, on the Requested tab, until someone with See Financial Data enters a sell price (S1-R17). Staff who can see prices need a sell price to save there (S1-R21). On a line still awaiting approval, an empty price leaves the part Requested however it is added in ShopView. On an approved line, the part goes to Auth To Order, or to Receive with Require Ordering Parts off, even with no price (S1-R29). Sell Price starts empty and is optional on Add Part (SV-14295, which ships before or with this feature). A $0.00 that staff type counts as a price. Two exceptions are Quoted once they have a description and a quantity: - A part on a Fixed Line Total line: its share of the fixed amount is its price. - A part on internal or no-charge work: its price counts as $0.00.
  - was: "bar's Save." -> now: "bar."
  - was: "and stays" -> now: ""
  - was: "still" -> now: ""
  - was: "save," -> now: "save there (S1-R21). On a line still awaiting approval, an empty price leaves the part Requested however it is added in ShopView. On an approved line, the part goes to Auth To Order, or to Receive with Require Ordering Parts off, even with no price (S1-R29). Sell Price starts empty and is optional on Add Part (SV-14295, which ships before or with this feature). A $0.00 that staff type counts"
  - was: "S1-R21 says." -> now: "a price. Two exceptions are Quoted once they have a description and a quantity: - A part on a Fixed Line Total line: its share of the fixed amount is its price. - A part on internal or no-charge work: its price counts as $0.00."

## PRD Review page 16: With Require Ordering Parts off, a part taken off its PO goes straight back on order [NEW, saved 2026-12-23T17:34]

- Asked: Please check before you answer question 22 there
- Now (B): B, with one difference: the part shows on the Receive tab, not Auth To Order. With Require Ordering Parts off there is no Auth To Order tab (S1-R15). It stays off the PO and isn't placed again by itself (S5-R14, S5-R25). S4-R1 puts parts on the job's PO at approval, not after a removal. If the part arrives, staff receive it from the Receive tab and it goes on the job's PO. If the job no longer needs it, staff delete it from the job.

## PRD Review page 17: Cancelled units would show as still to come in the Open API [REWORDED, saved 2026-12-27T00:25]

- Asked: Is this change intended?
- Now (B): B. After a Cancel, the Open API shows 0 still to come for the cancelled units, the same as PO detail. On the PO line, quantity_remaining shows 0 once all the units still due are cancelled. quantity_ordered keeps the original number (S2-R32). Example: 5 ordered, 3 received, 2 cancelled gives quantity_ordered 5 and quantity_remaining 0. Story 19 is tested for this release. The API work (SV-14670) comes last, after the other stories are built, and ships before or with the release. Engineering tells QA if it adds or renames a field.
  - was: "Ordered" -> now: "On the PO line, quantity_remaining shows 0 once all the units still due are cancelled. quantity_ordered"
  - was: "quantity" -> now: "number"
  - was: "How" -> now: "Example: 5 ordered, 3 received, 2 cancelled gives quantity_ordered 5 and quantity_remaining 0. Story 19 is tested for this release. The API work (SV-14670) comes last, after"
  - was: "API returns this is decided" -> now: "other stories are built, and ships before or"
  - was: "API owner when that work starts, after the feature is built and signed off (SV-14670), so test" -> now: "release. Engineering tells QA if"
  - was: "in that phase." -> now: "adds or renames a field."

## PRD Review page 18: Deleting a partly received part from the job [REWORDED, saved 2026-12-27T00:25]

- Asked: How should this delete work?
- Now (A): A. Deleting a partly received part from the job works like Cancel with "The job still needs these" unticked (S5-R6). The confirmation is Cancel's, without the tick box: "Cancel the [N] [part] not yet received?" (S5-R5). The part stays on the job at the received quantity and shows Received and Cancelled. The PO's History keeps the ordered, received and cancelled quantities (S5-R11). It needs only the right to edit the work order or part sale (S5-R21). As today, a job line with received parts can't be deleted, and a part on an invoiced, paid or closed job can't be deleted.
  - was: "the" -> now: "a partly received"
  - was: "" -> now: "confirmation is Cancel's, without the tick box: "Cancel the [N] [part] not yet received?" (S5-R5). The part stays on the job at the"
  - was: "units stay," -> now: "quantity"
  - was: "the" -> now: "shows Received and Cancelled. The"
  - was: "" -> now: "It needs only the right to edit the work order or part sale (S5-R21). As today, a job line with received parts can't be deleted, and a part on an invoiced, paid or closed job can't be deleted."

## PRD Review page 19: Quick Receive onto a work-order line [REWORDED, saved 2026-12-27T19:06]

- Asked: Which lines should Quick Receive offer?
- Now (A): A. Quick Receive offers only Approved and Complete lines on an open work order (S13-R9). A Complete line stays Complete after the part is received. A work order with no Approved or Complete line isn't offered in Destination, and neither is a part sale that isn't authorized.
  - was: "Complete." -> now: "Complete after the part is received. A work order with no Approved or Complete line isn't offered in Destination, and neither is a part sale that isn't authorized."

## PRD Review page 2: A part that is only partly ordered or partly cancelled [REWORDED, saved 2026-12-27T19:06]

- Asked: What happens to such a part?
- Now (A): A. If the vendor ships an order in parts, it stays one row on Receive with "[N] remaining" (S1-R39, S5-R5). Only a smaller order (S2-R18) or a Cancel the job still needs (S5-R6) puts the rest on Auth To Order as its own row with its own Order. That row counts as not received for completion. Example: 4 ordered, 2 received, 2 cancelled. - The job still needs the 2: the work order shows two rows. One is quantity 2, Received. The other is quantity 2, Auth to order, and its Order button orders only those 2. - The job doesn't need them: one row, quantity 2, Received and Cancelled. With Require Ordering Parts off, the second row goes to Receive and has no Order button (S1-R15). After a Cancel, it's on no PO until it's received, so PO and PO Created show a dash (question 22 in the PO and Receiving questions). Engineering chooses how it's stored.
  - was: "'[N] remaining'" -> now: ""[N] remaining""
  - was: "'Received" -> now: "Example: 4 ordered, 2 received, 2 cancelled. - The job still needs the 2: the work order shows two rows. One is quantity 2, Received. The other is quantity 2, Auth to order,"
  - was: "Cancelled' (S5-R5) is" -> now: "its Order button orders"
  - was: "for units" -> now: "those 2. - The job doesn't need them: one row, quantity 2, Received and Cancelled. With Require Ordering Parts off,"
  - was: "job" -> now: "second row goes to Receive and has"
  - was: "longer needs." -> now: "Order button (S1-R15). After a Cancel, it's on no PO until it's received, so PO and PO Created show a dash (question 22 in the PO and Receiving questions)."

## PRD Review page 20: Delete PO could remove a PO that has a vendor invoice [REWORDED, saved 2026-12-27T00:25]

- Asked: Is this change intended?
- Now (B): B. As today, a PO with any vendor invoice is never removed, even if every line on that invoice is 0 or the invoice is cancelled. For Delete PO (S5-R14), it counts as a PO with receipts. Its last line can't be removed while a vendor invoice points to the PO. If Not A Separate Vendor Invoice leaves the PO with no lines, the PO stays, because the cancelled vendor invoice still points to it. It shows Parts Missing and stays on the Purchase Orders list and in Drafts, like any PO with no lines (S3-R25, S15-R28), until someone adds a part.
  - was: "0." -> now: "0 or the invoice is cancelled."
  - was: "" -> now: "Its last line can't be removed while a vendor invoice points to the PO. If Not A Separate Vendor Invoice leaves the PO with no lines, the PO stays, because the cancelled vendor invoice still points to it. It shows Parts Missing and stays on the Purchase Orders list and in Drafts, like any PO with no lines (S3-R25, S15-R28), until someone adds a part."

## PRD Review page 22: Reports would show Cost Pending instead of profit and margin [NEW, saved 2026-12-27T00:25]

- Asked: Is this change intended?
- Now (A): A. Intended, and a change from today. Where a part has no reliable cost, reports show Cost Pending for its profit and margin, and summaries show that a cost is missing (S9-R14). These show Cost Pending: - a receipt from before release with its cost left at $0.00, like S1-2079 - stock received without a cost - a job part taken from that stock at $0.00 A confirmed $0.00 shows $0.00 and its normal margin (S8-R6). A $0.00 is confirmed when staff with See Financial Data type 0.00 for it (question 63 in the PO and Receiving questions). Found parts have no cost by design, so they stay as today in reports, without Cost Pending.

## PRD Review page 24: The "N Parts Waiting" link after a part is moved to another job [REWORDED, saved 2026-12-27T21:25]

- Asked: Is this change intended?
- Now (B): B. The link covers every part this work order is waiting for, whichever PO each one is on. That includes a part that stayed on its original PO after a move (S7-R18). S12-R10 names only the work order's own PO, so this is an exception to it. Receive Parts shows one vendor at a time (S6-R25). It opens on the first vendor by name with parts waiting for this work order, and all of that vendor's parts for this work order are listed and ticked. Staff pick another vendor in the Vendor field to see that vendor's parts. Parts for other work orders aren't listed, with one exception: the same part from the same vendor is also waiting for another job. Then Receive Parts shows a row for each match, with its Destination and PO. Those rows start unticked, and staff tick what arrived. If staff leave them all unticked, the part counts as not arrived and the other ticked parts can still be saved (question 32 in the PO and Receiving questions). Waiting parts with no vendor are listed whichever vendor is shown. They start unticked and show Vendor Missing with Assign Vendor (S6-R2). If no waiting part has a vendor, Receive Parts opens on those, also unticked. The design ticks them when there is one vendor or none; follow this note.
  - was: "As today, the" -> now: "The"
  - was: "opens Receive Parts with" -> now: "covers"
  - was: "mentions" -> now: "names"
  - was: "" -> now: "PO, so this is an exception to it. Receive Parts shows one vendor at a time (S6-R25). It opens on the first vendor by name with parts waiting for this work order, and all of that vendor's parts for this work order are listed and ticked. Staff pick another vendor in the Vendor field to see that vendor's parts. Parts for other work orders aren't listed, with one exception: the same part from the same vendor is also waiting for another job. Then Receive Parts shows a row for each match, with its Destination and"
  - was: "" -> now: "Those rows start unticked, and staff tick what arrived. If staff leave them all unticked, the part counts as not arrived and the other ticked parts can still be saved (question 32 in the PO and Receiving questions). Waiting parts with no vendor are listed whichever vendor is shown. They start unticked and show Vendor Missing with Assign Vendor (S6-R2). If no waiting part has a vendor, Receive Parts opens on those, also unticked. The design ticks them when there is one vendor or none; follow this note."

## PRD Review page 25: The Open API's part number without periods [NEW, saved 2026-12-27T19:06]

- Asked: What should the Open API's period-free part number do once periods count?
- Now (A): A. The Open API's period-free number stays as it is, so connected apps don't change how they read it. The API documentation will say that two different parts can now share it, and that part_number tells them apart. Periods still count in the duplicate check, in the Open API too (S14-R12). For the part's receipt list, see question 71 in the PO and Receiving questions.

## PRD Review page 27: Open API receiving rules [NEW, saved 2026-12-27T00:25]

- Asked: What should the Open API do in these three cases?
- Now (A): A. The Open API follows the app where it can: - It accepts an invoice number another vendor has used. - It can receive parts on an invoiced part sale (S9-R36). - It still accepts an over-receipt, as today, because it can't ask for confirmation. Story 19 is tested for this release. The API work (SV-14670) comes last, after the other stories are built, and ships before or with the release. Engineering tells QA if it adds or renames a field.

## PRD Review page 29: Adding parts to a work order from New PO [REWORDED, saved 2026-12-27T00:25]

- Asked: Is this change intended for New PO too?
- Now (A): A. New PO follows the same rule as Quick Receive. To choose a job, staff need that job's ordering permission as well as Vendor and order management › Create & Edit (S16-R4). For a work order, that is Work orders › Order parts. So a Parts Technician with both can add parts to a work order, which they can't do today. Jobs the user can't order for aren't in the Destination list.
  - was: "" -> now: "Jobs the user can't order for aren't in the Destination list."

## PRD Review page 30: Export and Mark as Exported on Reports › QB Unexported [REWORDED, saved 2026-12-27T00:25]

- Asked: For vendor invoices on that report, who can use Export and Mark as Exported?
- Now (A): A. Only staff with See Financial Data and Vendor and order management › Create & Edit at that location (S17-R4) can use Export or Mark as Exported on a vendor invoice. This is a change from today. Other staff who can open the report still see the vendor invoice row, but without Export and Mark as Exported. A direct attempt is refused with "You do not have permission to perform this action." and changes nothing (S16-R7, S16-R10).
  - was: "" -> now: "Other staff who can open the report still see the vendor invoice row, but without Export and Mark as Exported. A direct attempt is refused with "You do not have permission to perform this action." and changes nothing (S16-R7, S16-R10)."

## PRD Review page 31: A cost edit and the sell price on Tasks [NEW, saved 2026-12-27T19:06]

- Asked: On the Tasks Receive tab, does a cost edit change the sell price?
- Now (A): A. A cost edit on the Tasks Receive tab changes the sell price the same way as Receive Parts does (S9-R1). On Auth To Order, a cost edit never changes the sell price, even when it is the part's first cost (S1-R28). A price typed before that first cost is replaced when the part is received (PO and Receiving question 44).

## PRD Review page 34: Freight when lines are split or moved [NEW, saved 2026-12-27T00:25]

- Asked: Where does the Freight line go?
- Now (A): A. The Freight line stays on the original job when its lines are split or moved. Staff can edit or delete it there until that job is invoiced (S11-R25). If the vendor invoice is deleted or its freight is credited later, the share comes off the original job, even if the part is now on the split work order (S13-R57, S11-R20). If the original job is already invoiced, its Freight line stays as it is, and Needs Freight Review shows (S11-R17). The flag isn't on the work order's Freight line: - After a freight credit, it shows on the credit in Returns › Credits and on the original vendor invoice's page. - After the vendor invoice is deleted, it shows in the deletion message and in the job's Audit Log. Freight on a later receipt goes to the job the part is on when it is received.

## PRD Review page 35: The Vendor column on the Purchase Orders list [REWORDED, saved 2026-12-27T19:06]

- Asked: Is this change intended?
- Now (B): B. As today, the Vendor column lists only vendors with parts still to receive, and "+N" counts only those. A vendor whose parts have all arrived no longer shows there. This is what "as today" means in S15-R20. The tooltip lists the same vendors as the cell. Draft lines count, so a Draft PO shows the vendors of its lines. On a work-order or part-sale PO, parts with no vendor show today's amber warning: "Vendor missing on [N] parts", or just the number when a vendor name is beside it. A stock PO doesn't show this warning. A PO with no lines shows Parts Missing there, and no vendor.
  - was: "" -> now: "The tooltip lists the same vendors as the cell. Draft lines count, so a Draft PO shows the vendors of its lines. On a work-order or part-sale PO, parts with no vendor show today's amber warning: "Vendor missing on [N] parts", or just the number when a vendor name is beside it. A stock PO doesn't show this warning. A PO with no lines shows Parts Missing there, and no vendor."

## PRD Review page 4: Deleting a work order after a part was moved to another job [REWORDED, saved 2026-12-27T00:25]

- Asked: What should deleting such a work order do?
- Now (A): A. Only the deleted job's own parts come off. A PO that still holds another job's moved parts (S7-R18) stays, and its History records the change. This adds no new block to deleting a work order: parts that are only on order don't stop it (S5-R7). As today, a work order with received parts that weren't returned can't be deleted.
  - was: "it. Delete Work Order keeps" -> now: "the change. This adds"
  - was: "" -> now: "new"
  - was: "(v0.94)." -> now: "to deleting a work order: parts that are only on order don't stop it (S5-R7). As today, a work order with received parts that weren't returned can't be deleted."

## PRD Review page 37: Fixing a carrier invoice entered wrongly [REWORDED, saved 2026-12-27T19:06]

- Asked: How do staff fix a carrier invoice entered with the wrong details?
- Now (A): A only. Staff fix it with Edit Vendor Invoice, under the same rules as other vendor invoices (S13-R16). Delete Vendor Invoice isn't offered on a carrier invoice (S13-R57). Unpaid and in an open period: Carrier, invoice number, invoice date, Subtotal and Tax can be edited, and the change saves in place. Paid, partly paid or in a closed period: only Subtotal and Tax can change, and the change saves as a linked credit or additional vendor invoice. To fix a wrong carrier then, staff set Subtotal to $0.00, which credits the full total with its tax, and record the invoice again under the right carrier. In a closed period, the credit first waits for Confirm Correction, only for shops on Accounting Hub with Fiscal Period Closure live (S9-R13).
  - was: "invoice," -> now: "invoice (S13-R57). Unpaid and in an open period: Carrier, invoice number, invoice date, Subtotal and Tax can be edited, and the change saves in place. Paid, partly paid or in a closed period: only Subtotal and Tax can change, and the change saves"
  - was: "S13-R57 says." -> now: "a linked credit or additional vendor invoice. To fix a wrong carrier then, staff set Subtotal to $0.00, which credits the full total with its tax, and record the invoice again under the right carrier. In a closed period, the credit first waits for Confirm Correction, only for shops on Accounting Hub with Fiscal Period Closure live (S9-R13)."

## PRD Review page 42: What changing Vendor on Receive Parts does [NEW, saved 2026-12-27T00:25]

- Asked: On a PO with parts from several vendors, what does picking another Vendor do?
- Now (A): A. On a PO with parts from several vendors, picking another vendor switches to that vendor's parts (S6-R25). Moving the parts to another vendor applies only on a job's PO with one vendor (S6-R37). In Receive Parts, a stock PO keeps its vendor, as today. The Vendor field covers the whole receipt. If a receipt covers a job's PO and a stock PO, Vendor is locked. To change the vendor on the job's parts, staff receive them on their own. The exception: after a full credit for the wrong vendor, the credited lines move to the right vendor (S13-R60). On the Tasks Receive tab, staff change the vendor of one part, and only that part moves (S1-R43). A stock part moves to a new stock PO (question 80 on this page). A job's part stays on the job's PO, under the new vendor.

## PRD Review page 5: Changing a core charge after receipt [REWORDED, saved 2026-12-27T00:25]

- Asked: Should Edit Vendor Invoice keep the core charge?
- Now (A): A. As today, a line that already has a core keeps its Core charge field on Edit Vendor Invoice, with the same correction rules as cost. The field can still be edited after a core return or after the core is marked Ok. A return or credit already recorded doesn't change. Adding a core to a line without one is out of this release (SV-13423). This note replaces S13-R16 where it says a core can't be changed after receipt, and section 2 where it leaves out editing a core charge after receipt.
  - was: "Matches today:" -> now: "As today,"
  - was: "" -> now: "The field can still be edited after a core return or after the core is marked Ok. A return or credit already recorded doesn't change."
  - was: "stays" -> now: "is"
  - was: "scope" -> now: "this release"
  - was: "" -> now: "This note replaces S13-R16 where it says a core can't be changed after receipt, and section 2 where it leaves out editing a core charge after receipt."

## PRD Review page 43: Confirm Location Share on a held duplicate [NEW, saved 2026-12-25T15:30]

- Asked: Is Confirm Location Share one of the buttons on that held invoice?
- Now (A): A. Confirm Location Share is one of the buttons on a vendor invoice held for a duplicate number, beside Confirm Separate Documents and Correct Number. It needs See Financial Data and Vendor and order management › Create & Edit at this location only (S13-R42).

## PRD Review page 44: Which vendor invoices offer Delete Vendor Invoice [NEW, saved 2026-12-25T15:30]

- Asked: Where is Delete Vendor Invoice offered?
- Now (A): A. It is offered on any unpaid vendor invoice in an open period with no payment, credit or return recorded against it, including a held duplicate at all times (S13-R57). It isn't offered on a linked additional invoice (S13-R56) or a carrier invoice (S13-R57). Staff need Vendor and order management › Delete.

## PRD Review page 45: + Add Part under a phoned order with no parts yet [NEW, saved 2026-12-27T19:06]

- Asked: Does + Add Part on Tasks work the same as Add Part on that PO?
- Now (A): A. It works the same as Add Part on that PO. - PO placed by a phone order, with its details not complete: the part shows as Ordered with no Order step. Parts Missing stays, and Order Details Complete is offered once the PO has a part (S2-R29, S3-R25, S4-R14). - Any other PO with no lines, for example after Remove Item took off its only line: the new part is Draft until staff order it (S2-R29, S2-R4). Stock added to a job's PO goes on a new inventory PO instead, and the job's PO keeps Parts Missing (question 122 in the PO and Receiving questions).

## PRD Review page 46: Total Cost on the Vendor Invoices list [NEW, saved 2026-12-25T15:30]

- Asked: What does Total Cost show on Vendor Invoices and on a vendor's Unpaid Invoices?
- Now (A): A. On both lists, Total Cost is the full amount owed: received parts, tax, freight and vendor charges (S13-R7).

## PRD Review page 47: Remove Item on a job's PO line [REWORDED, saved 2026-12-27T00:25]

- Asked: After Remove Item, does the job's line stay on the PO?
- Now (A): A. The line leaves the PO, and only the PO's History records it (S5-R25). It doesn't show as Cancelled. If it was the PO's only line, the PO stays. It shows Parts Missing on the Purchase Orders list and in Drafts, and No Parts Yet on the Receive tab, so staff can add a part (S3-R25, S15-R28, S1-R49). This is a change: today the PO is deleted. To remove the PO itself, staff use Delete PO, if it has no receipts. If a vendor invoice points to the PO, its last line can't be removed, as today. Deleting the part from the job is different: a PO left with nothing on it is deleted too, as today (S5-R20), unless it has a vendor invoice.
  - was: "" -> now: "If it was the PO's only line, the PO stays. It shows Parts Missing on the Purchase Orders list and in Drafts, and No Parts Yet on the Receive tab, so staff can add a part (S3-R25, S15-R28, S1-R49). This is a change: today the PO is deleted. To remove the PO itself, staff use Delete PO, if it has no receipts. If a vendor invoice points to the PO, its last line can't be removed, as today. Deleting the part from the job is different: a PO left with nothing on it is deleted too, as today (S5-R20), unless it has a vendor invoice."

## PRD Review page 6: Old POs that were closed short as "Fulfilled" [REWORDED, saved 2026-12-27T00:25]

- Asked: On release day, how are these POs treated? And if a job part on one still shows Awaiting on the work order, where does it show?
- Now (A): A. A PO closed as Fulfilled stays closed on release day. Open means not Fulfilled. The PO stays off the Purchase Orders list and the Receive tab, and never turns Overdue. A job part on it that still shows Awaiting does show on the Receive tab, as any Awaiting part does (S1-R29). Its row never shows Overdue. Receive and Cancel work on it as on any Awaiting part. The PO stays Fulfilled and off the Purchase Orders list, even if only some of the missing units arrive.
  - was: "Matches today: a" -> now: "A"
  - was: "closed. It" -> now: "closed on release day. Open means not Fulfilled. The PO"
  - was: "" -> now: "Purchase Orders list and the"
  - was: "tab" -> now: "tab,"
  - was: "" -> now: "on it"
  - was: "shows" -> now: "does show"
  - was: "tab under S1-R29," -> now: "tab,"
  - was: "does. Open means not Fulfilled." -> now: "does (S1-R29). Its row never shows Overdue. Receive and Cancel work on it as on any Awaiting part. The PO stays Fulfilled and off the Purchase Orders list, even if only some of the missing units arrive."

## PRD Review page 49: Delete PO on a Draft [NEW, saved 2026-12-25T15:30]

- Asked: Is Delete PO offered on a Draft PO?
- Now (A): A. A Draft PO offers only Discard Draft, with its tick box (S5-R4). Delete PO (S5-R13) isn't shown on a Draft.

## PRD Review page 50: Cancelling several parts at once on PO detail [NEW, saved 2026-12-25T15:30]

- Asked: Is Cancel per line only?
- Now (A): A. Cancel is per line only, as S5-R5 says. Each job line has its own tick box, and a stock line has none (S5-R6).

## PRD Review page 51: A vendor invoice cancelled as Not A Separate Vendor Invoice [REWORDED, saved 2026-12-27T00:25]

- Asked: Does it stay visible on Vendor Invoices?
- Now (A): A. It stays on Vendor Invoices with the status "Cancelled: Not A Separate Vendor Invoice", and the Status filter gets that status. The Open API leaves it out (S19-R9). Its Total Cost shows $0.00, because nothing is owed. It isn't in Unpaid or in any export. Its row menu offers only History. Its number no longer counts for the duplicate check at this location, but the other location's invoice still does (S13-R18).
  - was: "still" -> now: ""
  - was: "" -> now: "Its Total Cost shows $0.00, because nothing is owed. It isn't in Unpaid or in any export. Its row menu offers only History. Its number no longer counts for the duplicate check at this location, but the other location's invoice still does (S13-R18)."

## PRD Review page 52: A core charge would no longer be taxed on Receive [REWORDED, saved 2026-12-27T19:06]

- Asked: Is this change intended?
- Now (B): B. As today, the default Tax includes the core charge: the vendor's rate applies to parts and cores (S6-R19, S6-R28), not to freight or vendor charges typed on the receipt. In your example, the tax is $12.00 and the total is $132.00. The bulk receive page works the same way.
  - was: "S6-R28)." -> now: "S6-R28), not to freight or vendor charges typed on the receipt."

## PRD Review page 55: A new part number would go into the Part Library before anything is received [REWORDED, saved 2026-12-27T19:06]

- Asked: Is this change intended?
- Now (B): B, as today. Option B's words fit stock only: a vendor part on a job can enter the Part Library before it is received. When a new number enters depends on what it is for: - For stock: when the part is received, not when it is typed or ordered. - For a job, from a vendor: as soon as the part is saved with a part number, description, vendor and a cost above $0.00. If any of these is missing, it enters once they are filled in, or at receipt. Stock is only added at receipt. Until a stock part is received, the same new number can be added for Inventory again, each on its own row. "[part number] already exists at this location." doesn't show, because S1-R48's "not already used at this location" checks only parts already in Inventory at that location. The first receipt creates the part, and a later receipt adds its quantity to that same part. The design refuses the second entry; please test against this note.
  - was: "B. As today," -> now: "B, as today. Option B's words fit stock only:"
  - was: "new" -> now: "vendor"
  - was: "number goes into" -> now: "on a job can enter"
  - was: "and Inventory" -> now: "before it is received. When a new number enters depends on what it is for: - For stock:"
  - was: "" -> now: "or ordered. - For a job, from a vendor: as soon as the part is saved with a part number, description, vendor and a cost above $0.00. If any of these is missing, it enters once they are filled in, or at receipt. Stock is only added at receipt. Until a stock part is received, the same new number can be added for Inventory again, each on its own row. "[part number] already exists at this location." doesn't show, because S1-R48's "not already used at this location" checks only parts already"
  - was: "Add Part or ordered (S1-R48)." -> now: "Inventory at that location. The first receipt creates the part, and a later receipt adds its quantity to that same part. The design refuses the second entry; please test against this note."

## PRD Review page 56: Telling a phoned order apart from an empty Draft in the Drafts window [REWORDED, saved 2026-12-27T19:06]

- Asked: Should the two cases have different labels?
- Now (B): B. A PO with no lines shows Parts Missing, whether it is a Draft or placed (S3-R25). It shows this on the Purchase Orders list and in Drafts, and stays on both while it has no lines (S15-R28). A placed PO with no lines also shows as No Parts Yet on the Receive tab (S1-R49). The same label shows when Remove Item takes off the only line, or when Not A Separate Vendor Invoice leaves the PO with no lines. When staff add a part: - PO placed by a phone order: the part shows as Ordered, and Parts Missing stays until Order Details Complete (S4-R14). - Any other PO: Parts Missing goes, and the part is Draft until staff order it (S2-R29, S2-R4). Stock added to a job's PO goes on a new inventory PO instead, and the job's PO keeps Parts Missing (question 122 in the PO and Receiving questions).
  - was: "" -> now: "It shows this on the Purchase Orders list and in Drafts, and stays on both while it has no lines (S15-R28). A placed PO with no lines also shows as No Parts Yet on the Receive tab (S1-R49). The same label shows when Remove Item takes off the only line, or when Not A Separate Vendor Invoice leaves the PO with no lines. When staff add a part: - PO placed by a phone order: the part shows as Ordered, and Parts Missing stays until Order Details Complete (S4-R14). - Any other PO: Parts Missing goes, and the part is Draft until staff order it (S2-R29, S2-R4). Stock added to a job's PO goes on a new inventory PO instead, and the job's PO keeps Parts Missing (question 122 in the PO and Receiving questions)."

## PRD Review page 57: Which Tasks tabs staff with only Part Library and Inventory rights see [NEW, saved 2026-12-27T00:25]

- Asked: Which tabs do these staff see?
- Now (A): A. They see the Inventory and Receive tabs, both read-only. This is the same with View or Create & Edit on Part Library and Inventory, when they have no Vendor and order management right. Tasks opens on the Inventory tab, because they don't have Requested. Receive shows only inventory (stock) parts on order. Work-order and part-sale parts don't show. They see only the records their permissions allow (S16-R11), and no costs or prices without See Financial Data (S16-E2).

## PRD Review page 58: A complete Draft that nobody ordered [NEW, saved 2026-12-27T00:25]

- Asked: Does it stay in Drafts until it is ordered?
- Now (A): A. A Draft PO with nothing missing stays in Drafts until it is ordered. The Missing column shows "Not Ordered", and only when nothing else is missing. This is an exception to S3-R15, which keeps a Draft there only until its details are added.

## PRD Review page 59: Which line a part goes on from a group's + Add Part [NEW, saved 2026-12-27T19:06]

- Asked: When a work order has several lines, which line does a part added with the group's link go on?
- Now (A): A. When the work order has more than one line, + Add Part under its group always asks "Which line is this part for?", as the page's Add Part does (S1-R48). With one line, the part goes on that line. Both offer every line of an open work order, approved or not, as today. The link doesn't show under a work order that is Complete, invoiced, paid or closed, or a part sale that is invoiced or paid. On a work order this matches today. On an invoiced or paid part sale today, Add Part shows but is disabled. This is an exception to S1-R44. Adding a part to a Complete line puts that line back to Approved, as today.

## PRD Review page 60: Ordering onto a line the customer hasn't approved [REWORDED, saved 2026-12-27T19:06]

- Asked: What happens when New PO or Add Part picks an unapproved line?
- Now (A): A. New PO, Add Part on PO detail, and + Add Part under a PO with no parts yet (S1-R49) offer only Approved lines, so nobody orders parts for work the customer hasn't approved (S4-R3). Complete lines aren't offered. A part sale is offered there only once it is authorized. A work order with no Approved line isn't offered in Destination there. Add Part on Tasks and on the work order is different: it offers every line of an open work order, as today, because it doesn't order the part.
  - was: "On a work order," -> now: ""
  - was: "PO and" -> now: "PO,"
  - was: "" -> now: "on PO detail, and + Add Part under a PO with no parts yet (S1-R49)"
  - was: "approved" -> now: "Approved"
  - was: "" -> now: "Complete lines aren't offered. A part sale is offered there only once it is authorized. A work order with no Approved line isn't offered in Destination there. Add Part on Tasks and on the work order is different: it offers every line of an open work order, as today, because it doesn't order the part."

## PRD Review page 61: Where alternate part numbers are linked [NEW, saved 2026-12-25T15:30]

- Asked: Where is linking done?
- Now (A): A. Staff link numbers in the Part Numbers window, opened from the part's row on the Inventory page. This needs Part Library and Inventory › Create & Edit (S16-R12). Others see the numbers read-only. S14-R1 says "in the Part Library"; the Inventory page is the right place.

## PRD Review page 40: When the design differs from a clear PRD rule [NEW, saved 2026-12-27T19:06]

- Asked: In each of these, is the PRD right, so the design is updated?
- Now (A): A. The PRD is right in all 14 points. The design follows the PRD.

## PRD Review page 63: An unapplied credit on Returns › Credits [NEW, saved 2026-12-27T00:25]

- Asked: How is it shown?
- Now (A): A. Every credit on Returns › Credits shows a marker: Unapplied or Applied (S7-R14). A credit stays Unapplied while any of it is left, even when part of it is used. It changes to Applied when all of it is used.

## PRD Review page 65: Is the Group By choice remembered? [NEW, saved 2026-12-25T15:30]

- Asked: Next day, does Tasks open on the user's last choice?
- Now (A): A. Opening Tasks from the menu always starts on Work Order (S1-R45); the choice isn't saved for the next visit. Coming back to Tasks from another page, or with the browser's Back button, keeps Group By as staff left it (S1-R18).

## PRD Review page 66: Wording and layout where the design and the PRD differ [NEW, saved 2026-12-27T00:25]

- Asked: In each of these, do the PRD and §8 wording stand, so the design is updated?
- Now (A): A. The PRD and section 8 wording stands in all of them. Four messages that only the design has are kept as well: - "Discard this part?" with "The details you entered will be lost.", Keep Editing and Discard Part. As today, it shows when details were typed on an Add Part row and staff press Esc, click its X, click outside it or open another row. With nothing typed, the row just closes. - "Remove this part from the Inventory tab?" with Remove Part and Keep. It shows when staff choose Remove on a part added by hand there. - "Added [part] to [work order], line [N]. It is in [tab]." A part sale leaves out ", line [N]". A part that shows on no tab (S1-R29) leaves out "It is in [tab]." - "Vendor [name] saved. It is now in every vendor list." The missing-account buttons are Open Accounting Hub settings for Freight (S18-R5) and Choose Vendor Charges Account for vendor charges (S18-R14).

## PRD Review page 67: The PO page no longer shows costs [NEW, saved 2026-12-27T00:25]

- Asked: Is this change intended?
- Now (B): B. PO detail keeps Cost and Total Cost for staff with See Financial Data, on stock and job POs. This replaces the last sentence of S2-R32. The two columns come after State, before the line's actions. - Cost is the line's current cost. If a different cost is typed when receiving, it replaces the line's cost. - Total Cost is Cost times Ordered less Cancelled. Example: 10 ordered at $5.00, 6 received at $6.00 and 4 cancelled shows Cost $6.00 and Total Cost $36.00.

## PRD Review page 68: Changing the quantity on a stock PO [REWORDED, saved 2026-12-27T19:06]

- Asked: Can staff still change the quantity of a placed stock PO line on the PO page?
- Now (A): A. Staff can change the quantity of a placed stock PO line on PO detail (S6-R29) until any of it is received, the same limit as for the part number (S14-R1). This needs Vendor and order management › Create & Edit. The limit is a change from today, when a partly received line can still be edited. On PO detail, only a stock line's quantity can be edited, as today. A job part's quantity is read-only there; staff change it on the work order (question 69).
  - was: "That" -> now: "This needs Vendor and order management › Create & Edit. The"
  - was: "" -> now: "On PO detail, only a stock line's quantity can be edited, as today. A job part's quantity is read-only there; staff change it on the work order (question 69)."

## PRD Review page 69: Changing an ordered part's quantity on the work order [REWORDED, saved 2026-12-27T00:25]

- Asked: Can staff still change an ordered part's quantity on the work order?
- Now (A): A. Still allowed, as today. The same PO line changes too, and the PO's History records the old and the new quantity (S15-R3). Examples with nothing received or cancelled: - 4 to 6: the PO shows Ordered 6 and Outstanding 6; the work order shows 6 Awaiting. The 2 extra units are on order too. - 4 to 2: the PO shows Ordered 2 and Outstanding 2; the work order shows 2 Awaiting. Cancelled doesn't change. If the rest of the part is on its own Auth To Order row, changing one row doesn't change the other. After a partial receipt, staff can still change the quantity still to come. It must be more than 0. To stop waiting for the rest, they use Cancel (S5-R5). Once all of it is received, the quantity on a work order is locked.
  - was: "PO's quantity" -> now: "same PO line"
  - was: "its" -> now: "the PO's"
  - was: "" -> now: "Examples with nothing received or cancelled: - 4 to 6: the PO shows Ordered 6 and Outstanding 6; the work order shows 6 Awaiting. The 2 extra units are on order too. - 4 to 2: the PO shows Ordered 2 and Outstanding 2; the work order shows 2 Awaiting. Cancelled doesn't change. If the rest of the part is on its own Auth To Order row, changing one row doesn't change the other. After a partial receipt, staff can still change the quantity still to come. It must be more than 0. To stop waiting for the rest, they use"
  - was: "" -> now: "(S5-R5). Once all of it"
  - was: "still there for units" -> now: "received,"
  - was: "vendor won't send (S5-R5)." -> now: "quantity on a work order is locked."

## PRD Review page 70: Closing Receive Parts after typing details [REWORDED, saved 2026-12-27T19:06]

- Asked: Should Receive Parts ask before it closes with details typed in?
- Now (A): A. If any field was changed, Cancel and X ask "Discard entered details?", with today's wording, wherever Receive Parts was opened. If nothing was changed, it closes at once. Every field counts, for example invoice number, invoice date, note, quantity, cost, sell price, part number, description, bin, tax, freight and its choices, a vendor charge, or a vendor the parts will move to. Carrier invoice details typed but not saved count too. These don't count: ticking or unticking parts, and only switching between the vendors of a PO. Quick Receive asks in the same way, and choosing its vendor counts.
  - was: "anything" -> now: "any field"
  - was: "typed," -> now: "changed,"
  - was: "typed," -> now: "changed,"
  - was: "" -> now: "Every field counts, for example invoice number, invoice date, note, quantity, cost, sell price, part number, description, bin, tax, freight and its choices, a vendor charge, or a vendor the parts will move to. Carrier invoice details typed but not saved count too. These don't count: ticking or unticking parts, and only switching between the vendors of a PO. Quick Receive asks in the same way, and choosing its vendor counts."

## PRD Review page 71: A received cost loses its last three decimals [NEW, saved 2026-12-26T01:50]

- Asked: Is this change intended?
- Now (B): B. Match today. A unit cost keeps up to five decimals on the PO, the receipt, the job part, the vendor invoice and the return. Totals round to the cent. In your example, the return stays $123.46. This changes S9-R34.

## PRD Review page 9: Tax on QuickBooks bills [REWORDED, saved 2026-12-27T00:25]

- Asked: Whose tax goes on the QuickBooks bill?
- Now (A): A outside the US: ShopView sends its own tax on new and updated bills, so the QuickBooks bill has the same total and tax (S17-R2). For US QuickBooks companies, no tax is sent, as today. This is an exception to S17-R2, so no QuickBooks account is needed for US tax. The QuickBooks bill total is lower than ShopView's total by the tax. For example, with $10.00 tax, the QuickBooks bill is $10.00 lower. Parts, freight and vendor charges still match.
  - was: "as S17-R2 says (updates already do today)." -> now: "so the QuickBooks bill has the same total and tax (S17-R2)."
  - was: "companies we keep today's behaviour:" -> now: "companies,"
  - was: "since" -> now: "as today. This is an exception to S17-R2, so no QuickBooks account is needed for"
  - was: "bills have no" -> now: ""
  - was: "" -> now: "The QuickBooks bill total is lower than ShopView's total by the tax. For example, with $10.00 tax, the QuickBooks bill is $10.00 lower. Parts, freight and vendor charges still match."

## PRD Review page 74: Cancelled parts on a line the customer hasn't approved [REWORDED, saved 2026-12-27T00:25]

- Asked: Where do they go?
- Now (A): A. They go where S1-R29 puts them, the same after Cancel and after Undo Placement. They aren't on Auth To Order until the line is approved. If the line is awaiting approval, the part shows on the Requested tab only when its status is Requested (S1-R17). S5-R16's Requested tab applies only to these lines. If the line is declined, the part is on no Tasks tab. The work order can still show it as Requested or Quoted.
  - was: "as" -> now: "the same after Cancel and"
  - was: "approved, and they are on no tab if" -> now: "approved. If"
  - was: "declined." -> now: "awaiting approval, the part shows on the Requested tab only when its status is Requested (S1-R17). S5-R16's Requested tab applies only to these lines. If the line is declined, the part is on no Tasks tab. The work order can still show it as Requested or Quoted."

## PRD Review page 75: Searching while parts are ticked [NEW, saved 2026-12-27T00:25]

- Asked: Can staff use Search, Group By and Assignee while parts are ticked?
- Now (A): A. Search, Group By and Assignee stay usable next to the bar while parts are ticked, and the ticks stay (S2-R25, S1-R4). The bar takes the place of the rest of the toolbar only (S2-R30): Drafts, Quick Receive, Add Part and the ⋮ menu are hidden until the ticks are cleared. The + Add Part links under the groups stay. The design needs this change.

## PRD Review page 77: Cancelling a duplicate invoice made with Quick Receive [NEW, saved 2026-12-27T00:25]

- Asked: When staff choose Not A Separate Vendor Invoice, what happens to the lines Quick Receive created?
- Now (A): A. The lines Quick Receive created come off the PO, and a part it added to a job comes off the job, as with Delete Vendor Invoice (S13-R71). Any other lines go back to the Receive tab (S13-R49). The PO isn't deleted, because the cancelled vendor invoice still points to it. If no lines are left, it shows Parts Missing and stays on the Purchase Orders list and in Drafts (S3-R25, S15-R28). If any job on the receipt is invoiced, or stock it added was used or sold, Not A Separate Vendor Invoice is blocked for the whole receipt (S13-N4). Staff see "Some parts on this receipt are invoiced or used. Correct the invoice number, or delete the duplicate vendor invoice." If it is a real duplicate, they use Delete Vendor Invoice.

## PRD Review page 79: Select all on the Receive tab with several vendors [NEW, saved 2026-12-27T21:25]

- Asked: With nothing ticked, what does a select all or group checkbox do when it covers parts from several vendors?
- Now (A): A. If the checkbox covers parts from several vendors, it is off until staff tick one part. While it is off, its tooltip is "Receive one vendor at a time." After one part is ticked, a click ticks the rest of that vendor's parts, even if the box shows a minus. Once all of that vendor's parts are ticked, the next click clears them, as S2-R19 says. With one vendor, it works as usual. Parts with no vendor count as a separate vendor, as in the design: they can't be ticked together with a vendor's parts until staff choose their vendor on the row (S1-R43). This exception to S2-R19 is only on the Receive tab, so that staff receive one vendor at a time (S6-R2).

## PRD Review page 80: Changing the vendor of one part on a stock PO [NEW, saved 2026-12-27T19:06]

- Asked: When staff change the vendor of one stock part on the Tasks Receive tab, where does the line go?
- Now (A): A. When staff save the row, the line moves to a new stock PO for the new vendor, which shows Ordered. The other lines stay where they are (S1-R43), so each stock PO keeps one vendor. - Each saved line gets its own new PO, even for the same vendor. - The line stays on the Receive tab, and its Overdue clock keeps running from the original order date. PO Created shows the new PO's date. - On a partly received line, only the units still to come move. They come off Ordered on the old PO and don't count as Cancelled. Example: 10 ordered and 6 received leaves Ordered 6, Received 6 and Outstanding 0 there, and Ordered 4 on the new PO. The old PO shows Fulfilled if nothing else on it is still to come. - If the old PO is left empty, it is deleted, unless it has a vendor invoice. This is an exception to S3-R25. In Receive Parts, the Vendor field covers the whole receipt, so a stock PO keeps its vendor there, as today (question 42 on this page).

## PRD Review page 81: A placed PO with one part still in Draft [NEW, saved 2026-12-27T00:25]

- Asked: Does the PO stay open and on the Purchase Orders list?
- Now (A): A. The PO stays open and on the Purchase Orders list until the Draft part is ordered, received or removed. It doesn't show Fulfilled before then. When its ordered parts have arrived and only the Draft part is left, the PO shows Partial Delivery. If nothing has arrived yet, it shows Ordered. The Vendor column shows the Draft part's vendor, because that part is still to receive.

## PRD Review page T1: Section 2, "Changes from today" (Story 17) [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 17)","now":"Different vendors can use the same invoice number, and once staff confirm, the same vendor's invoices at two locations go to QuickBooks as two bills with the same number (S17-R3, S17-E1).","fix":"Add to \"Changes from today\": today ShopView refuses to send a bill to QuickBooks when any bill there already has the same number, whatever the vendor.","why":"This change is intended, but it isn't in the list."}
- Now (A): OK. The change is intended.

## PRD Review page T2: Section 2, "Changes from today" (Story 3) [NEW, saved 2026-12-27T19:06]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 3)","now":"The vendor copy shows Draft lines, the job, part sale or inventory each part is for, and Draft or Ordered state (S3-R7, S3-R10).","fix":"Add these new lines on the vendor copy to \"Changes from today\". Also say which quantity prints after a partial receipt or a Cancel. Today it prints the quantity still to come.","why":"Vendors receive this document. Today's copy shows neither the destination nor the state."}
- Now (A): OK. The vendor copy prints the quantity still to come, as today. A line with 0 still to come, received or cancelled, isn't printed. Each printed line's total is the quantity still to come times its cost. The order total adds up only the printed lines. A vendor order with nothing left to come has no vendor copy: Download, Send Email and Print don't show for it, as today.

## PRD Review page T3: Section 2, inventory PO lines [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, inventory PO lines","now":"\"an inventory PO line can be removed even when received\"","fix":"Reword as: today, deleting a partly received inventory PO line keeps the received units and writes off the rest.","why":"That is what today's screen does."}
- Now (A): OK. One exception stays, as today: a PO's last line can't be removed while a vendor invoice points to it.

## PRD Review page T4: S8-R4 [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"S8-R4","now":"\"unless staff receive the part or an employee with Work orders › Receive later uses the existing exception\"","fix":"Point to rule W9 on the Status Flow page instead of restating it.","why":"W9 also counts fully returned parts and leaves out parts on declined lines."}
- Now (A): OK. Rule W9 on the Status Flow page applies.

## PRD Review page T5: Section 2, "Changes from today" (Story 6): typing the sell price [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 6): typing the sell price","now":"Staff can type the sell price in Receive Parts and on the bulk receive page (S6-R29, S6-R37, S6-R39). S6-R39 says it \"stays editable\".","fix":"Add to \"Changes from today\": today, staff can see the sell price on a PO's receive page but can't type it (PO S1-2159), and the work order's Receive parts window doesn't show it (S1-2161). In S6-R39, change \"stays editable\" to \"can be typed\".","why":"You chose this change, but it isn't in the list. For the bulk page, we read today's behavior in the code."}
- Now (A): OK. Staff can type the sell price on both pages. This is a change from today.

## PRD Review page T6: Section 2, "Changes from today" (Story 6): choosing the bin [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 6): choosing the bin","now":"When a stock part has more than one bin, staff choose the bin on Receive Parts (S6-R4).","fix":"Add to \"Changes from today\": today, receiving doesn't ask for a bin. The stock goes to the part's default bin.","why":"This change is intended, but it isn't in the list. We read today's behavior in the code."}
- Now (A): OK. Choosing the bin on Receive Parts is a change from today.

## PRD Review page T7: Section 2, "Changes from today" (Story 6): who can change Tax [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 6): who can change Tax","now":"Staff who can receive but don't have the S6-R19 rights see the money fields locked, or not at all (S6-R20).","fix":"Add to \"Changes from today\": today, anyone who can receive and sees money can change Tax on a receipt.","why":"This change is intended, but it isn't in the list. We read today's behavior in the code."}
- Now (A): OK. Changing Tax needs the S6-R19 rights. This is a change from today.

## PRD Review page T8: Section 2, "Changes from today" (Story 6): one vendor at a time [NEW, saved 2026-12-26T01:50]

- Asked: {"w":"Section 2, \"Changes from today\" (Story 6): one vendor at a time","now":"Receive Parts handles one vendor at a time (S6-R2). Saving it returns staff to the page they came from (S6-R25).","fix":"Add to \"Changes from today\": today, when the work order's Receive parts window is opened for several vendors, it shows a section for each one and stays open until all are received.","why":"This change is intended, but it isn't in the list. We read today's behavior in the code."}
- Now (A): OK. Receive Parts handles one vendor at a time. This is a change from today.
