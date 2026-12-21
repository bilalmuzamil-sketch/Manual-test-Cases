# PO questions — W5, PO and Receiving, Story 13 "Keep one vendor invoice across POs"

For: Ammar Mughamis (PO). Feature squad: PO and Receiving. PRD v146 (Confluence 943128585, "Draft v1.3", 20 Dec 2026). Each question holds the draft cases named under it until answered.

## W5-Q1 — S13-R51

**What the PRD says:** “The older Accept Delivery screen is retired at release. Its address opens the same receive screen (S6-R25).”

**Why it matters to a tester:** The PRD does not say what that address is or where a tester finds it (an old link, a bookmark, an email). Without it a tester cannot run the check.

**Possible answers:**

- (a) The address is the old Accept Delivery link from a purchase order (please give its form, e.g. the path), and it opens Receive Parts for that PO.
- (b) Only saved bookmarks are affected; a tester needs a bookmark made before release (a staging-only check).
- (c) The address is not reachable by staff, so no manual check is needed.

**Held drafts:** PR-S13-06

**Recommended answer:** (a), with the address form written into the PRD: it is the only answer that lets a tester confirm old links still land on Receive Parts.

## W5-Q2 — S13-R4 and S6-R25

**What the PRD says:** S13-R4: “The saved vendor invoice keeps its invoice date” when a receipt is added to it. S6-R25 (bulk page): “dates must match … POs on invoice [number] have different invoice dates. Make them match.”

**Why it matters to a tester:** On Receive Parts, a receipt typed with a different Invoice Date is added and its date is not kept, with no message; on the bulk page the same difference is refused. A tester cannot tell whether a silent date change on Receive Parts is right.

**Possible answers:**

- (a) Receive Parts keeps the saved date silently (as S13-R4 says).
- (b) Receive Parts shows a message about the different date before adding.
- (c) Receive Parts refuses a different date, as the bulk page does.

**Held drafts:** PR-S13-10

**Recommended answer:** (b): the receipt keeps the saved date but staff are told, so a typo in either date is noticed; it also lines up with the bulk page’s message.

## W5-Q3 — S13-R72 and S13-R61

**What the PRD says:** S13-R72: “Changing a saved invoice’s number or vendor to an existing one is blocked.” S13-R61: “Changing the vendor … and the S13-R4 check runs against the new vendor.” (S13-R4 asks to add the receipt.)

**Why it matters to a tester:** When staff edit a saved vendor invoice’s number or vendor to one already saved at the location, one sentence says the save is blocked and the other says the add-to-invoice question appears. The message the tester should see is not given.

**Possible answers:**

- (a) The edit is blocked, with a message (please give the words).
- (b) The “Add to vendor invoice …?” question appears and the two invoices are merged.
- (c) Blocked for the number, merge question for the vendor.

**Held drafts:** PR-S13-18

**Recommended answer:** (a): merging two saved vendor invoices through an edit would also merge payments and history, which no other requirement covers; a block with a clear message is safer.

## W5-Q4 — S17-R1 and review decision OQ-9

**What the PRD says:** The review decisions ask for a case where one vendor invoice across two POs exports as one QuickBooks bill “with the original number, the full total and both PO numbers”. PRD v146 S17-R1 says only “Keep the original PO links traceable in ShopView”.

**Why it matters to a tester:** The PRD does not say the PO numbers appear on the QuickBooks bill (today the PO number goes in a QuickBooks note).

**Possible answers:**

- (a) The bill shows both PO numbers (where: memo, line description or note?).
- (b) PO numbers stay in ShopView only; the bill has no PO numbers.
- (c) The bill keeps today’s single note with the first PO number.

**Held drafts:** PR-S13-78

**Recommended answer:** (a) in the bill memo: accountants matching a bill to purchasing need both numbers, and the memo is the field QuickBooks shows on the bill list.

## W5-Q5 — S13-R57 and S13-N4

**What the PRD says:** “Total Qty can go below zero, as in S13-N4.” S13-N4: “the stock comes off and Total Qty can go below zero, as today.”

**Why it matters to a tester:** There is no delete today, so “as today” does not tell a tester what to expect after deleting a vendor invoice whose stock was already used: a negative Total Qty, a warning, or a refusal.

**Possible answers:**

- (a) Delete goes ahead and Total Qty shows a negative number (for example −2) with no warning.
- (b) Delete goes ahead and shows a warning that stock goes below zero.
- (c) Delete is refused while any of its stock has been used.

**Held drafts:** PR-S13-131

**Recommended answer:** (b): stock below zero is allowed elsewhere, but a warning stops an accidental delete that makes inventory negative.

## W5-Q6 — S13-R28 (open point 44, S8-R6)

**What the PRD says:** “A blank line cost, or a $0.00 cost a line took under S2-R23 that staff with See Financial Data haven’t entered or confirmed, holds the vendor invoice.”

**Why it matters to a tester:** The PRD does not say how staff confirm a $0.00 cost or how a tester tells an unconfirmed $0.00 line from a confirmed one, so the hold cannot be set up or judged.

**Possible answers:**

- (a) A $0.00 cost shows the amber “Cost missing” outline until someone types 0.00 into it; typing it confirms it.
- (b) There is a separate “Confirm $0.00” control (please name it).
- (c) Any $0.00 cost holds; there is no confirmed $0.00.

**Held drafts:** PR-S13-58

**Recommended answer:** (a): it reuses the amber “Cost missing” outline already in S13-R70, so staff and testers can see which lines are unconfirmed.

## W5-Q7 — S13-R66

**What the PRD says:** S13-R66 covers deleting or crediting a vendor invoice on a closed Internal or No Charge work order and depends on Internal Work Orders (SV-11665).

**Why it matters to a tester:** SV-11665 is not released, so a tester cannot create a closed Internal work order on the build.

**Possible answers:**

- (a) S13-R66 is in this release; SV-11665 ships first.
- (b) S13-R66 is tested only once SV-11665 is released (cases wait).
- (c) S13-R66 is removed from this release.

**Held drafts:** PR-S13-130

**Recommended answer:** (b): the cases stay drafted and run as soon as Internal Work Orders reach the build.

## W5-Q8 — S13-R19

**What the PRD says:** “Staff … correct a mistyped number on the vendor invoice. The corrected number must pass the S13-R4 check and match no other location’s invoice.”

**Why it matters to a tester:** §8 gives a message only for a number already recorded for the vendor at this location. What staff see when the corrected number matches another location’s invoice is not given.

**Possible answers:**

- (a) The same message is used: “Invoice number [number] is already recorded for [vendor]. Enter a different number.”
- (b) The number saves and the invoice stays held as a duplicate of that other location.
- (c) A different message (please give the words).

**Held drafts:** PR-S13-50

**Recommended answer:** (a): one message for any number already in use keeps the box simple and nothing saves.

## W5-Q9 — S13-R16

**What the PRD says:** “Changes that don’t touch money (invoice number, invoice date, description) save in place as today … need only Vendor and order management › Create & Edit.” Also: “On a paid vendor invoice, or in a closed period, Edit Vendor Invoice’s header fields stay disabled.”

**Why it matters to a tester:** The header holds the invoice number and date. On a paid invoice a tester cannot tell whether the number, date and description can still be changed in place.

**Possible answers:**

- (a) On a paid invoice only the line description can change; number and date stay disabled.
- (b) Number, date and description can all change on a paid invoice; only the vendor stays disabled.
- (c) Nothing can change on a paid invoice except money corrections.

**Held drafts:** PR-S13-94

**Recommended answer:** (a): it keeps today’s paid lock on the header while letting staff fix a description, which does not touch the amount paid.

## W5-Q10 — S13-R16

**What the PRD says:** “A part-number change on an inventory line moves stock and Avg Cost, so it is a correction.”

**Why it matters to a tester:** The PRD does not say what is saved when the total stays the same on a paid invoice: an in-place update (as for a same-total correction), or a credit plus an additional vendor invoice.

**Possible answers:**

- (a) Saved in place with history, like any same-total correction.
- (b) Saved as a linked credit for the old part and a linked additional invoice for the new part.
- (c) Not allowed on a paid invoice.

**Held drafts:** PR-S13-95

**Recommended answer:** (a): the amount owed does not change, which is the PRD’s own reason for saving same-total corrections in place.
