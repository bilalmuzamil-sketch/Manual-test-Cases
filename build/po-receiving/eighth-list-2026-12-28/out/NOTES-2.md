# Notes, group 2 (R100, R109, R113, R114, R115, R116, t12, t14, Q153, Q154)

## Totals
7 live tests change (PR-S13-15, PR-S13-16, PR-S13-17, PR-S6-29, PR-F5-3-15, PR-S9-54, PR-F6-2-03), 41 new tests (PR-F8-2-01 to -41), 0 retired. R100, R109, R113 to R116, t12, Q153, Q154 all needed work. t14 was already fully covered.

## Retire proposals
None. No live test became a repeat of another.

## Check before writing to TMS
- PR-F8-2-13, -22 and -23 are Open API tests. Their folder_path is copied from their sibling PR-S19-04 as the brief asks ("Expose truthful vendor invoice line destinations"), but the live siblings sit in section 10000257, "Developer or automated checks". Put them there.
- PR-S9-54 sits in "To be Run On Staging". Only its message words and the automation date change; its "before" files stay valid.

## Where the new answers replace or narrow older words
1. t12 against S13-R72, S13-R10, S6-R38, section 8 of the PRD and message 4 of question 33. Old: "Vendor invoice [number] from [vendor] can't take more parts. Correct the number." New: "Vendor invoice [number] from [vendor] can't take more parts. Correct the number, or use Edit Vendor Invoice if more of a part already on it arrived." The new one holds. All 6 live tests with the old words are in the drafts, and a script found no other.
   The carrier message ("... is already saved. Correct the number.", PR-S10-30) is a different message and is not named, so it stays.
2. R114 against S13-R72 and S19-R2, which say the Open API rejects a duplicate. R114: "A repeated number is refused only when the same vendor and number are already saved at the same location." PR-S19-04 (same location) stays right. No live test said the API refuses another location's number.
3. R109 against S14-N3. S14-N3 is about "exactly the same number". R109 now also refuses an alternate number in Add Part for Inventory and on the Inventory page, with the message naming the current number.
4. R113 adds a way for the hold to clear to the list in S13-R19. No live test said the hold stays when the other invoice goes away.
5. R116 against S13-R61 ("Lowering a work-order or part-sale line's quantity keeps the job part's quantity") and S13-R57 (deleting returns the invoice's lines to Receive). R116 narrows both for units above the ordered quantity only. PR-TP-C-18 (4 to 3) stays right.
No contradiction is left without a newer answer that settles it.

## Open questions (none holds a test)
1. PO and Receiving, R113: what if the other location cancels its invoice with "Not A Separate Vendor Invoice"? R113 names only "deletes its invoice, or corrects its number or vendor". Recommendation: the hold clears too, because the reason given is that "no other location on the same company books has Napa 123". No test claims it.
2. PO and Receiving, R109: what quantity does an inventory import row with an alternate number set? The answer says only "AB-456 means AB-123, and neither creates a second part". Recommendation: the same as a row with AB-123, as the import does today. PR-F8-2-12 checks only that no second part appears.

## Not possible by hand
- R100 "Staff don't add -1 or -2 to the number" is guidance. ShopView blocks nothing here, so there is nothing to see.
- R109 and R114 through the Open API need an API tool: PR-F8-2-13, -22, -23 are on HOLD like their siblings.
- R100 "If the payment can't be deleted": the invoice stays paid, and PR-S13-20 shows Continue Receiving is then not offered. The way round is the same as in PR-F8-2-03 and -04, so no extra test.

## QuickBooks countries
- R113 "goes to accounting as usual": US (PR-F8-2-19), Canada (PR-F8-2-20) and Accounting Hub (PR-F8-2-21).
- R115 and PR-F8-2-23, -24, -26, -27, -29: only the vendor, the number and the connection are compared. No tax or amount is involved, so the country can't change the result.

## Staging "before" needs
None new.

## Labels taken from the product repository (labels only, never an expected result)
Vendor page tabs "Unpaid Invoices" and "Payments", "New payment", "Payment method", "Make payment", and "Reverse" in the confirmation of deleting a payment.

## Read
- BRIEF.md, WORKER-BRIEF.md, AMMAR-ANSWERS-2117.md, AMMAR-ANSWERS-127-152.md, AMMAR-PRD-REVIEW-NEWER.md, -q104-q113.md and -t9-t11.md, COMMENT-1105199142-2026-12-27.md: in full. Seeds q153.json and q154.json: in full. RULES-61-96.md lines 2947 to 3060.
- PRD v146, by requirement: S1-R48, S2-R4, S5-R5, S5-R6, S6-R2, R4, R9, R19, R20, R25, R38, R40, S13-R4, R10, R18, R19, R23, R41, R53, R57, R61, R72, S13-N3, N5, S14-R1, R2, R3, R5, R8, R12, N1, N2, N3, E1, S16-R20, S19-R2, R9.
- Rules 134 to 137 (RULES-61-96.md lines 3585 to 3666) and seeds q155.json and q156.json (first 900 characters each, points of other groups).
- Read by headings and word search only, not in full: the older po-answers-2026-12-25 and -26 files.
- Searches over all 1,714 live tests: "take more parts", "Correct the number", "already used at another location", "Duplicate invoice number waiting", "neither QuickBooks nor", "Accounting Hub workspace", "alternate number", "already exists at this location", "Last received", "More than ordered", "Receive more than is on", "Qty Received", "Continue Receiving", "vendor payment", "Unpaid Invoices", "The job still needs this", "Edit Inventory Part", "Receive Selected", "Enter a part number for every ticked part", "Quantity must be above 0", "bin", "Tax", "part sale", "Open API", "Fiscal Period Closure".
