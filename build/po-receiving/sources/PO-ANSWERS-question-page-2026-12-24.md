# PO and Receiving: Ammar Mughamis's answers on the question page (read 24 Dec 2026)

Page: https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7 · last read 24 Dec 2026, after the answers saved at 19:20 UTC · 46 of 126 answered. Each note ends with:
> The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 1: How a placed part's line stops being approved

How a placed part's line stops being approved

- a. Staff can take the approval off a line on the work order today (say how), and the part stays on Receive. (chosen)
- b. A line cannot lose its approval once a part is placed; the sentence only guards a rare data case, and no case is needed.
- c. Something else (please describe).

Ammar (2026-12-24 19:20 UTC): "a. On the work order, open the approved line's ⋮ menu and choose Authorization required. The line goes back to needing approval. Staff need Work order lines › Create & Edit and Full View. A part that is only ordered doesn't block this; received or picked parts must be moved to another line or returned first. After release, the ordered part stays on the Receive tab and shows Awaiting with Receive on the work order (S1-R29). That is a change from today: as we read the code (not tried on screen), the part goes back to Quoted today, while its PO stays."

Held cases on the page: PR-S1-16. Effect: second list: change PR-S1-16 (C10006584).

## Question 5: Acting while a save or Order is still running

Acting while a save or Order is still running

- a. The row or table is locked until the save finishes. (chosen)
- b. New edits and ticks are allowed and kept as new unsaved changes; only what was saved is saved.

Ammar (2026-12-24 18:17 UTC): "a. The row or table is locked until the save or order finishes."

Held cases on the page: PR-S1-95, PR-S2-11. Effect: second list: change PR-S1-95 (C10006663), change PR-S2-11 (C10006723).

## Question 6: Leaving Tasks by reloading or closing the page with unsaved rows

Leaving Tasks by reloading or closing the page with unsaved rows

- a. Reload, close and location switch show the browser's own leave warning; leaving then drops the edits. (chosen)
- b. They leave without any prompt and drop the edits.
- c. Add a Discard option to the prompt.

Ammar (2026-12-24 18:17 UTC): "a. The browser's own leave warning shows. If staff leave, the unsaved edits are dropped (S1-R53)."

Held cases on the page: PR-S1-105. Effect: second list: change PR-S1-105 (C10006673).

## Question 9: What a technician's request is, and when a part is Unassigned

What a technician's request is, and when a part is Unassigned

- a. A part a technician adds or requests from the work order (say where) has no assignee until other staff act on it. (chosen)
- b. Something else (please describe).

Ammar (2026-12-24 19:20 UTC): "a. A technician here is someone whose role has Tech View. On the work order, they open the line's ⋮ menu and choose Request part, which opens New Part Request, or they use + Add Part under the line's parts. Both count as a technician's request, so the part has no assignee until other staff act on it (S1-R22). When staff with Full View add a part, they become its assignee. The assignee is new, so this can be tested only after release."

Held cases on the page: PR-S1-131. Effect: second list: change PR-S1-131 (C10006699), new PR-A2-13.

## Question 11: How long the New pill shows

How long the New pill shows

- a. 5 working days (Monday to Friday) from release day, in the location's time zone. (chosen)
- b. 7 calendar days.

Ammar (2026-12-24 16:34 UTC): "a, with one change. The pill shows for 5 working days (Monday to Friday) from release day. It ends at one fixed time for everyone, not by each location's time zone (S1-R41)."

Held cases on the page: PR-S1-139. Effect: confirmed, no change.

## Question 13: Teammate check on the Inventory tab

Teammate check on the Inventory tab

- a. The check also applies on the Inventory tab; the example's filters are a separate order. (chosen)
- b. The check applies only to Auth To Order.

Ammar (2026-12-24 18:17 UTC): "a. The teammate check also applies on the Inventory tab (S2-R15). In S2-E5, the filters are a separate order."

Held cases on the page: none. Effect: confirmed, no change (PR-S2-08).

## Question 16: Add Part to an invoiced destination, and the destination's permission

Add Part to an invoiced destination, and the destination's permission

- a. Invoiced or paid jobs, and jobs the user cannot order for, are not offered in Destination. (chosen)
- b. They are offered but saving shows a message (please give the words).

Ammar (2026-12-24 17:26 UTC): "a. Destination doesn't offer invoiced or paid jobs, or jobs the user can't order for (S2-R29, S16-R4)."

Held cases on the page: none. Effect: second list: change PR-S5-63 (C10006916).

## Question 17: How the block on buying a placed part again shows

How the block on buying a placed part again shows

- a. The already placed need is not offered as a destination line; staff can still add a new part line. (chosen)
- b. A message shows (please give the words).

Ammar (2026-12-24 18:17 UTC): "a. A part that is already placed or received isn't offered, so it can't be bought twice (S2-N1). Staff can still add a new part line if the job needs more."

Held cases on the page: PR-S2-57. Effect: second list: new PR-A2-07, change PR-S2-57 (C10006769).

## Question 18: What "confirming a draft" means

What "confirming a draft" means

- a. It means Save & Close or Save as Draft on a draft; neither places it. (chosen)
- b. A separate action (please name it).

Ammar (2026-12-24 16:34 UTC): "a, with a correction. Save as Draft never places the order. Save & Close does place it when the PO has a vendor and at least one part, and every part has a destination (S3-R14, S3-R20). If any of these is missing, it offers Save as Draft instead."

Held cases on the page: PR-S2-59. Effect: second list: change PR-S2-59 (C10006771), new PR-A2-20.

## Question 19: Ordering a part with no vendor: work order vs Tasks

Ordering a part with no vendor: work order vs Tasks

- a. Intended: Tasks needs a vendor, the work order keeps today's behaviour. (chosen)
- b. Tasks should also allow it.
- c. The work order should also block it.

Ammar (2026-12-24 18:48 UTC): "a. Intended. Tasks needs a vendor before Order (S1-R25). The work order stays as today: a part with no vendor can be ordered there, and staff choose the vendor in Receive (S4-R15)."

Held cases on the page: none. Effect: second list: change PR-S6-72 (C10006988), new PR-A2-19.

## Question 20: Story 3 "Obtain and share the PO reference": which PO a work-order part lands on

Story 3 "Obtain and share the PO reference": which PO a work-order part lands on

- a. The new or reserved PO always becomes / joins the work order's one PO; the reserved Draft is removed and no longer listed anywhere except history/Audit Log. (chosen)
- b. The reserved Draft stays as an empty Draft (listed in Drafts as "Parts Missing") until staff discard it.
- c. Something else (please describe).

Ammar (2026-12-24 17:26 UTC): "a. A job's part always goes on that job's one PO, using the existing one if there is one (S3-R2, S3-R17). A reserved Draft left with no parts is removed, and only history or the Audit Log keeps it. If the Draft still has inventory parts, it stays for those. A PO already marked Placed after a phone order keeps its number, as S3-R17 says."

Held cases on the page: PR-S3-45. Effect: second list: change PR-S3-45 (C10006817), new PR-A2-21.

## Question 21: Story 3: when the number is reserved, and is there a next-number preview

Story 3: when the number is reserved, and is there a next-number preview

- a. Reserved when Save & Close opens the confirmation; no preview.
- b. Reserved on Save as Draft; the confirmation shows a preview. (chosen)
- c. Reserved on opening New PO; preview shown in the window.

Ammar (2026-12-24 16:34 UTC): "b. The number is reserved when staff choose Save as Draft. Until then, the number shown is only a preview, so staff quote the number on the saved draft (S3-R4)."

Held cases on the page: PR-S3-20, PR-S3-22. Effect: second list: change PR-S3-20 (C10006792), change PR-S3-22 (C10006794).

## Question 22: Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off

Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off

- a. The part goes back on the job's PO as a new line, as approval does with the setting off (S4-R1).
- b. The part is on no PO until it is received. (chosen)
- c. Other.

Ammar (2026-12-24 16:34 UTC): "b. After Remove Item or Delete PO, the part shows on the Receive tab but is on no PO until it is received. It isn't placed again by itself (S5-R14, S5-R25). When it arrives, staff receive it from the Receive tab and it goes on the job's PO. This matches our answer to question 16 on the other page."

Held cases on the page: PR-S5-63. Effect: second list: change PR-S5-63 (C10006916), new PR-A2-09.

## Question 23: Story 5: how a tester sees that a credited sale cannot be credited again

Story 5: how a tester sees that a credited sale cannot be credited again

- a. The credit action is not offered for that part on the invoice. (chosen)
- b. It is offered but refused with a message (please give the words).
- c. Other.

Ammar (2026-12-24 18:17 UTC): "a. The credit action isn't offered for a part the customer was already credited for (S5-N7)."

Held cases on the page: PR-S5-62. Effect: second list: change PR-S5-62 (C10006915), new PR-A2-22.

## Question 24: Story 4 "Hold estimates and confirm actual placement": receiving a Draft line without the ordering permission

Story 4 "Hold estimates and confirm actual placement": receiving a Draft line without the ordering permission

- a. The Draft line shows read-only and is not saved, like a line the user cannot receive (S16-R20). (chosen)
- b. The Draft line is not listed.
- c. Other.

Ammar (2026-12-24 18:17 UTC): "a. The Draft line shows read-only and isn't saved, like a line the user can't receive (S16-R20). Receiving a Draft line also needs the ordering permission (S4-R9)."

Held cases on the page: PR-S4-11. Effect: second list: change PR-S4-11 (C10006835), change PR-S12-05 (C10007027).

## Question 27: Stories 3 and 4: saving with nothing changed (confirmation only)

Stories 3 and 4: saving with nothing changed (confirmation only)

- a. Yes: no error and no change. (chosen)
- b. Saving with nothing changed is blocked (please give the words).
- c. Other.

Ammar (2026-12-24 18:48 UTC): "a. Yes: no error and no change, and the Draft keeps its number."

Held cases on the page: none. Effect: confirmed, no change (the tests of a Draft reopened without a change).

## Question 29: Stories 3, 4 and 5: actions that overlap in time

Stories 3, 4 and 5: actions that overlap in time

- a. (i) the save completes and its toast shows on the page underneath; (ii) Order Details Complete waits until the save finishes, then clears the flag; (iii) the cancel is refused with "The change could not be saved. Your entries are kept." and the dialog shows the new balance. (chosen)
- b. Other results (please describe).

Ammar (2026-12-24 18:17 UTC): "a. All three as written: (i) the save completes and its message shows on the page underneath; (ii) Order Details Complete waits for the save, then clears the flag; (iii) the cancel is refused with "The change could not be saved. Your entries are kept.", and the dialog shows the new balance (S5-N4, S5-R10)."

Held cases on the page: PR-S3-52, PR-S4-29. Effect: second list: change PR-S3-52 (C10006824), change PR-S4-29 (C10006853), change PR-S5-18 (C10006871).

## Question 34: Where a five-decimal unit cost is reopened, and a sixth decimal (Story 6)

Where a five-decimal unit cost is reopened, and a sixth decimal (Story 6)

- a. the vendor invoice page and Edit Vendor Invoice both show five decimals; a sixth decimal cannot be typed (chosen)
- b. only Continue Receiving shows it
- c. a sixth decimal is rounded.

Ammar (2026-12-24 18:48 UTC): "a. The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22). A sixth decimal can't be typed."

Held cases on the page: PR-S6-49. Effect: second list: change PR-S6-49 (C10006965).

## Question 37: How a receipt stops matching its vendor or location, and how staff resolve it (Story 6)

How a receipt stops matching its vendor or location, and how staff resolve it (Story 6)

- a. switching location in another tab, or another user changing the PO's vendor, triggers it; staff close the window and start again from the current location (chosen)
- b. a different trigger or resolution — please describe.

Ammar (2026-12-24 18:17 UTC): "a. Switching location in another tab, or another user changing the PO's vendor, triggers the message (S6-E2). Staff close the window and start again from the current location."

Held cases on the page: PR-S6-59. Effect: second list: new PR-A2-08, change PR-S6-59 (C10006975), new PR-A2-14.

## Question 38: Closing Receive Parts during a save, and Try Again pressed twice (Story 6)

Closing Receive Parts during a save, and Try Again pressed twice (Story 6)

- a. X and Cancel are disabled until the save finishes; Try Again is disabled while retrying (chosen)
- b. closing is allowed and the save finishes in the background.

Ammar (2026-12-24 18:17 UTC): "a. X and Cancel are off until the save finishes, and Try Again is off while a retry runs. The same units can't be received twice (S6-N1)."

Held cases on the page: PR-S6-62. Effect: second list: change PR-S6-62 (C10006978), new PR-A2-15, new PR-A2-26, new PR-A2-27.

## Question 40: When "More than ordered" shows, and whether Qty Ordered changes (Story 6)

When "More than ordered" shows, and whether Qty Ordered changes (Story 6)

- a. any receipt that is not on a paid or closed vendor invoice; Qty Ordered stays at the original figure and the extra shows as received (chosen)
- b. only Continue Receiving.

Ammar (2026-12-24 17:26 UTC): "a. It shows on any receipt that isn't on a paid or closed vendor invoice, including on the bulk receive page (S6-R9). Qty Ordered stays at the original figure, and the extra shows as received."

Held cases on the page: none. Effect: second list: change PR-INV-087 (C10007651).

## Question 41: Which bin the bulk page uses for a part with several bins (Story 6)

Which bin the bulk page uses for a part with several bins (Story 6)

- a. the part's default bin (chosen)
- b. the bin last used.

Ammar (2026-12-24 18:48 UTC): "a. The part's default bin (S6-R4)."

Held cases on the page: none. Effect: confirmed, no change (PR-TP-B-07, PR-S6-40).

## Question 44: Price and notice when a part is received at a new cost: which rule applies at this feature's release

Price and notice when a part is received at a new cost: which rule applies at this feature's release

- a. This feature reaches production first: test the margin rule, the kept typed price, the S9-R20 fixed-price rules and the longer notice as written.
- b. The later pricing release reaches production before or with this feature: testers expect the first-cost price and the shorter notice, and these cases are rewritten to it. (chosen)
- c. Something else (please say which rules stay, or give the release order).

Ammar (2026-12-24 16:34 UTC): "b. Tiered Pricing went live on December 23, before this feature, so test its pricing rules and the shorter notice (S9-R1, S9-R2). One exception: on a Fixed Line Total line, a new cost changes only the cost. The part price and the line total stay the same, and an unpriced part takes no matrix or tier price. This replaces the Fixed Line Total sentence in S9-R20."

Held cases on the page: PR-INV-043, PR-INV-043-2, PR-S9-01, PR-S9-02, PR-S9-03, PR-S9-04, PR-S9-05, PR-S9-06, PR-S9-07, PR-S9-08, PR-S9-09, PR-S9-10, PR-S9-11, PR-S9-12, PR-S9-30, PR-S9-34, PR-S9-60. Effect: second list: change PR-S9-02 (C10007029), change PR-INV-043 (C10007656), change PR-S9-10 (C10007037), change PR-INV-043-2 (C10007657), new PR-TP-C-04, new PR-A2-01, new PR-A2-02, new PR-A2-03.

## Question 45: Story 10 — Rounding of freight shares when more than one cent is left

Story 10 — Rounding of freight shares when more than one cent is left

- a. Round each share to the nearest cent; the first line takes whatever is left over or short, even if more than a cent. (chosen)
- b. Round each share down; the first line takes the rest.
- c. Spread leftover cents one at a time from the first line down.

Ammar (2026-12-24 16:34 UTC): "a. Round each share to the nearest cent. The first line in the receiving table takes whatever is left over or short, even if it is more than a cent (S10-R6). For example, $20.00 over three lines is $6.66, $6.67 and $6.67."

Held cases on the page: PR-S10-13, PR-S10-15. Effect: confirmed, no change.

## Question 59: A receipt added to a saved vendor invoice with a different invoice date (S13-R4, S6-R25)

A receipt added to a saved vendor invoice with a different invoice date (S13-R4, S6-R25)

- a. Receive Parts keeps the saved date silently (as S13-R4 says). (chosen)
- b. Receive Parts shows a message about the different date before adding.
- c. Receive Parts refuses a different date, as the bulk page does.

Ammar (2026-12-24 16:34 UTC): "a. The saved vendor invoice keeps its invoice date, with no extra message (S13-R4)."

Held cases on the page: PR-S13-10. Effect: confirmed, no change.

## Question 60: Editing a saved vendor invoice's number or vendor to one already saved (S13-R72, S13-R61)

Editing a saved vendor invoice's number or vendor to one already saved (S13-R72, S13-R61)

- a. The edit is blocked, with a message (please give the words). (chosen)
- b. The “Add to vendor invoice …?” question appears and the two invoices are merged.
- c. Blocked for the number, merge question for the vendor.

Ammar (2026-12-24 18:17 UTC): "a. The edit is blocked, as S13-R72 says, for both the number and the vendor. The message is "Invoice number [number] is already recorded for [vendor]. Enter a different number." The two vendor invoices are never merged."

Held cases on the page: none. Effect: second list: change PR-S13-18 (C10007191), new PR-A2-16, new PR-A2-31.

## Question 62: Deleting a vendor invoice whose stock was already used (S13-R57, S13-N4)

Deleting a vendor invoice whose stock was already used (S13-R57, S13-N4)

- a. Delete goes ahead and Total Qty shows a negative number (for example −2) with no warning. (chosen)
- b. Delete goes ahead and shows a warning that stock goes below zero.
- c. Delete is refused while any of its stock has been used.

Ammar (2026-12-24 16:34 UTC): "a. Delete goes ahead and Total Qty can go below zero, with no extra warning (S13-R57, S13-N4). The delete confirmation already says the stock comes off."

Held cases on the page: PR-S13-131. Effect: confirmed, no change.

## Question 68: Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail?

Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail?

- a. The same in-place edit with a row Save button, as on Tasks. (chosen)
- b. The change saves when the field loses focus or Enter is pressed.
- c. Another control (please name it).

Ammar (2026-12-24 18:48 UTC): "a. Staff edit in place on the row and save with the row's Save button, as on Tasks (S1-R21). This covers part number and quantity edits on PO detail (S14-R1)."

Held cases on the page: PR-S14-03, PR-S14-12, PR-S15-08. Effect: second list: change PR-S14-03 (C10007312), change PR-S14-12 (C10007321), change PR-S15-08 (C10007364), new PR-A2-33.

## Question 69: Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see?

Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see?

- a. "This part number already exists." still shows, with no tooltip naming the part. (chosen)
- b. The same text with a tooltip that does not name the part (please give the words).

Ammar (2026-12-24 18:17 UTC): "a. "This part number already exists." still shows, with no tooltip naming the part."

Held cases on the page: PR-S14-31. Effect: second list: change PR-S14-31 (C10007340), new PR-A2-34.

## Question 71: Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?

Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?

- a. The row takes that part's description and cost from the Part Library match, so typing 332.34 shows the 332.34 part's details.
- b. Another sign (please name it). (chosen)

Ammar (2026-12-24 16:34 UTC): "b. The sign is the part's Part Library page. After the part is received, the receipt is listed under the part with exactly the same number, periods included (S14-R12). So a receipt for 332.34 shows on 332.34, not on 33234."

Held cases on the page: PR-S14-44. Effect: second list: change PR-S14-44 (C10007353).

## Question 72: Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns?

Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns?

- a. Nothing new on the list; receipts and vendor invoices are reached from the PO (detail and History). (chosen)
- b. A new column or a tooltip (please name it).

Ammar (2026-12-24 18:48 UTC): "a. Nothing new on the list, which keeps today's columns (S15-R2). Staff reach receipts and vendor invoices from the PO: its detail page and its History."

Held cases on the page: PR-S15-06. Effect: second list: change PR-S15-06 (C10007362).

## Question 74: Story 15, S15-R19: which row ⋮ menu has an Audit Log item?

Story 15, S15-R19: which row ⋮ menu has an Audit Log item?

- a. No row menu in these two lists has Audit Log today; History goes where Audit Log would be if one is added. (chosen)
- b. Some rows have Audit Log (please say which).

Ammar (2026-12-24 18:48 UTC): "a. No row menu in these two lists has Audit Log today, so the row's menu shows History without it (S15-R19). The Purchase Orders Audit Log is in the list's own menu (S15-R23)."

Held cases on the page: none. Effect: second list: new PR-A2-37, new PR-A2-38.

## Question 76: Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded?

Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded?

- a. Entry names as the product uses today where they exist; PO number assignment is recorded when the part is first put on a PO. (chosen)
- b. Please give the names and the moment.

Ammar (2026-12-24 18:48 UTC): "a. Entries use the names S15-R18 gives, and today's names where they exist. PO number assignment is recorded when the part is first put on a PO. If a new event has neither, please list it and we'll give you the name."

Held cases on the page: PR-S15-30. Effect: second list: change PR-S15-30 (C10007386).

## Question 78: Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)

Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)

- a. Work orders › Order parts is needed (destination rule wins) — the user cannot add the part.
- b. Vendor and order management › Create & Edit is enough.
- c. Both are needed. (chosen)

Ammar (2026-12-24 16:34 UTC): "c. Both are needed: Vendor and order management › Create & Edit, and the destination's ordering permission (S2-R29, S16-R4). For a work order, that is Work orders › Order parts."

Held cases on the page: PR-S16-16. Effect: confirmed, no change.

## Question 82: Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7)

Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7)

- a. Every receipt whose vendor invoice is held or cannot be sent to Accounting Hub. (chosen)
- b. Only the account holds and a failed send.
- c. Only a failed send to Accounting Hub.

Ammar (2026-12-24 18:17 UTC): "a. It shows after every receipt whose vendor invoice is held (S13-R23) or can't be sent to Accounting Hub."

Held cases on the page: PR-S18-03. Effect: second list: change PR-S18-03 (C10007495), change PR-INV-080 (C10007660).

## Question 86: Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)

Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)

- a. Only the named reasons exist; other failures show QuickBooks' own message as the reason. (chosen)
- b. There is a list of reasons to add to §8.
- c. Other failures show a general reason.

Ammar (2026-12-24 16:34 UTC): "a. Show the named reason where the PRD has one. For any other failure, show QuickBooks' own message as the reason (S17-R4, S17-R7)."

Held cases on the page: none. Effect: second list: new PR-A2-04.

## Question 87: What staff see when sending a vendor invoice to Accounting Hub fails (high risk)

What staff see when sending a vendor invoice to Accounting Hub fails (high risk)

- a. Same as QuickBooks: the receipt stays saved, the vendor invoice shows it failed, and staff with the right permission can send it again (please name the place). (chosen)
- b. The receipt stays saved and Accounting Hub retries by itself; staff see nothing.
- c. Something else.

Ammar (2026-12-24 18:17 UTC): "a. The receipt stays saved, and the vendor invoice shows that the send failed. Staff with See Financial Data and Vendor and order management › Create & Edit at that location can send it again from that vendor invoice in Vendor Invoices."

Held cases on the page: PR-INV-080. Effect: second list: change PR-INV-080 (C10007660).

## Question 88: Deleting a work order after its received parts were returned (high risk)

Deleting a work order after its received parts were returned (high risk)

- a. The PO is deleted with the work order (its vendor invoices and returns stay on their own lists).
- b. The PO stays listed and can be opened. (chosen)
- c. It stays exactly as it is now (listed, cannot be opened).

Ammar (2026-12-24 18:17 UTC): "b. If a PO's received parts were all returned and its work order is then deleted, the PO stays listed and can be opened. This is an exception to S5-R7, so its vendor invoices and returns still have a PO to point to."

Held cases on the page: PR-INV-018. Effect: second list: change PR-INV-018 (C10007662).

## Question 94: Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

- c. PRD states and triggers, plus the design's subtitle.
- a. Follow the PRD: add the "lines need finishing" state, show the window also on Receive, and drop the subtitle. (chosen)
- b. Follow the design as drawn.

Ammar (2026-12-24 16:34 UTC): "a. Follow S1-R52. Add the "[N] lines need finishing" state, show the window when staff choose Receive too, and leave out the subtitle. The title keeps its full stop: "You have unsaved changes on [N] lines.""

Held cases on the page: PR-D-64. Effect: second list: remove PR-D-64 (C10007735).

## Question 96: Settings › Work Orders: name of the numbering switch

Settings › Work Orders: name of the numbering switch

- a. "Alternate purchase order numbering" (PRD and boards 2.4, 19.11). (chosen)
- b. "Use alternate PO numbering" (master).

Ammar (2026-12-24 18:48 UTC): "a. "Alternate purchase order numbering", as in S3-R12."

Held cases on the page: PR-D-68. Effect: second list: remove PR-D-68 (C10007739).

## Question 103: Settings › Work Orders: saving the parts switches

Settings › Work Orders: saving the parts switches

- a. Keep today's way of saving the Settings page. (chosen)
- b. Follow the design: save at once with the confirmation line.

Ammar (2026-12-24 17:26 UTC): "a. Keep today's way of saving the Settings page, including the question before Require Ordering Parts is turned off. Its text changes to: "Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today.""

Held cases on the page: PR-D-75. Effect: second list: remove PR-D-75 (C10007746).

## Question 108: Work order part status after Pick: "Picked" on design board 19.10, "Received" in review decision OQ-41

Work order part status after Pick: "Picked" on design board 19.10, "Received" in review decision OQ-41

- a. Keep today's word: a picked stock part shows "Received", as review decision OQ-41 says; the boards are only drawings. (chosen)
- b. Show "Picked" for a picked stock part, as board 19.10 draws (a change from today, to add to the PRD).
- c. Something else (please give the word).

Ammar (2026-12-24 17:26 UTC): "a. A picked stock part shows Received, as today (OQ-41)."

Held cases on the page: PR-D-84. Effect: second list: change PR-INV-005 (C10007541), remove PR-D-84 (C10007753).

## Question 112: With Require Receiving on, is Create Invoice blocked while a part is not received?

With Require Receiving Parts Before Completion on, is "Create Invoice" blocked while an ordered part is not received?

- a. Blocked, as S8-R4 says: "Create Invoice" can't be used (or is refused with a message) until the part is received or someone with Work orders › Receive later uses the exception. If today's app allows invoicing, this is listed in "Changes from today". (chosen)
- b. Invoicing stays as today: only completion and review wait for the receipt, and S8-R4 is reworded to drop "customer invoicing".

Ammar (2026-12-24 18:17 UTC): "a. Blocked, as S8-R4 says. With Require Receiving Parts Before Completion on, staff can't create the invoice until the part is received or someone with Work orders › Receive later uses the exception. If ShopView allows it today, this is a change from today."

Held cases on the page: none. Effect: second list: change PR-INV-041-4 (C10007592).

## Question 113: Does clicking Pick change the work order's totals?

With Require Picking Inventory Parts on, does an In Stock part count in the line total and Total Price before it is picked, or only after Pick?

- a. Today's screen is the rule: clicking Pick doesn't change the line total or the Total Price. The review-decisions note on open question OQ-40 is corrected. (chosen)
- b. The OQ-40 note is the rule: an unpicked In Stock part isn't in the line total or the Total Price until Pick. Then that is listed in "Changes from today".

Ammar (2026-12-24 18:48 UTC): "a. Today's screen is the rule: clicking Pick doesn't change the line total or Total Price (S1-R50). The OQ-40 review note was wrong on this, so please don't test against it."

Held cases on the page: none. Effect: second list: change PR-INV-094 (C10007668).

## Question 116: Staff without See Financial Data: how can they order, receive or invoice when the role editor turns it on?

The PRD has rules for staff who receive, order or invoice without See Financial Data. Today the role editor turns See Financial Data on whenever "Order parts" is ticked, and "Invoicing & payments" can't be on without it. Which is intended?

- a. The PRD rules are for staff who receive through Vendor and order management › Create & Edit without "Order parts" (and invoice without See Financial Data is not possible). The role editor stays as today, and the tests use roles without "Order parts" (receiving from Tasks, PO detail or the Purchase Orders list, not from the work order's Receive button). (chosen)
- b. The role editor changes so "Order parts" (and invoicing) can be on without See Financial Data, and the PRD lists this in "Changes from today".
- c. Something else: please say in the note.

Ammar (2026-12-24 18:48 UTC): "a. The role editor stays as today. The rules for staff without See Financial Data cover those who receive with Vendor and order management › Create & Edit and don't have Order parts. They receive from Tasks, PO detail or the Purchase Orders list. Invoicing without See Financial Data isn't possible, as today."

Held cases on the page: PR-INV-051, PR-INV-051-2, PR-S16-34, PR-S6-78, PR-S9-58. Effect: second list: change PR-INV-051 (C10007602), change PR-INV-051-2 (C10007603), change PR-S16-34 (C10007465), change PR-S6-78 (C10006994), remove PR-S9-58 (C10007085).

## Question 118: Can a PO with a work order be closed as "Receive As Order Fulfilled" after the release?

Today only an inventory PO can be closed short with "Receive As Order Fulfilled": Receive Parts asks for the Delivery status only when the PO has no work order. After the release, can a PO with a work order be closed as fulfilled at all? And if it can, does its job part that is still not received show "Awaiting" and appear on the Tasks Receive tab?

- a. No. Only an inventory PO can be closed as fulfilled, as today, so a job part is never left "Awaiting" on a PO closed as fulfilled. A job part stays on the Receive tab until it is received or cancelled. (chosen)
- b. Yes. Staff can close a PO with a work order as fulfilled (please name the screen); its job part keeps "Awaiting" and shows on the Receive tab, as your answer to PRD Validation question 6 says.
- c. Yes, but closing it as fulfilled marks the job part Received, so it does not show on the Receive tab.

Ammar (2026-12-24 18:48 UTC): "a, with one correction. A PO with a work order can't be closed as fulfilled, so please remove that test. After release, an inventory PO can't be closed short either, because Receive no longer asks for the Delivery status (S5-R5). What hasn't arrived stays on the PO until it arrives or staff cancel it. A PO closed as Fulfilled before release stays closed."

Held cases on the page: PR-S15-S20. Effect: second list: remove PR-S15-S20 (C10007791).
