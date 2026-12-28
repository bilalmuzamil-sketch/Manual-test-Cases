# PO and Receiving: coverage proof for the tests taken out (28 Dec 2026)

Seven live tests are proposed for removal and nine new drafts were dropped as doubles. For every check in them this file names the test that still makes it, or the product owner's sentence that ended it and the test for what he chose instead.
Test texts are the ones in this list (after fixes.json). Nothing was opened in the app. Question page and PRD Review page answers are Ammar Mughamis's; times are UTC.

**Result: 7 removals hold, 9 drops hold, 0 gaps.**

## 1. The seven live tests

### PR-S14-31 (TMS 10007340): a part number used by a part the user may not see

Ended by question page answer 69 (27 Dec 00:26): "This is only a safeguard and doesn't need a test, because no such user can be set up in this release."

| What the old test checked | Where it is now |
|---|---|
| "This part number already exists." shows after "Add Number" | PR-S14-29 step 6 |
| The link is not saved | PR-S14-29 step 6 (no confirmation opens) and step 10 (the number is not in the part's window) |
| No tooltip, and the other part is not named | Ended by the sentence above. Same answer: "For them, the tooltip always names the part: "Already used by: [part]."" Tested by PR-S14-29 step 7 |

### PR-S9-53 (TMS 10007080): a new receipt goes to the newer of two old vendor invoices

Its two staging records were first saved in one single receipt, so neither is "the one first saved most recently" (PRD comment item 51).

| What the old test checked | Where it is now |
|---|---|
| The number can be typed in Receive Parts | PR-S9-62 step 1 |
| "Add to vendor invoice …?" opens, with its sentence, the right PO number, "Cancel" and "Add to Vendor Invoice" | PR-S9-62 step 2 |
| The receipt saves without an error | PR-S9-62 step 3 |
| The part is on the newer invoice at $15.00 | PR-S9-62 step 6 |
| The older invoice keeps only its own part | PR-S9-62 step 8 |

PR-S13-134 checks the same rule from the Tasks page. Both need new staging records (FINISH-NOTES.md, section 5).

### PR-D-60 (TMS 10007757): the design's "Try again." at the end of a failed receipt message

Ended by question page answer 90 (27 Dec 19:07): "The message stops before "Try again.", and a Try Again button retries."

| What the old test checked | Where it is now |
|---|---|
| "Receive Parts (1)" turns strong blue once the number is typed | PR-D-36 step 7 |
| "Try again." as the last words of the message | Ended by answer 90. The message he chose, with the "Try Again" button: PR-S6-60 step 9 |
| The window stays open with the entries | PR-S6-60 step 9 |
| His one exception, "Placement could not be confirmed. Check the PO and try again." with no button | PR-S4-22 step 2 |

### PR-D-61 (TMS 10007732): the design's short message for a used part number on Tasks

Ended by question page answer 91 (26 Dec 01:50): "Add Part on Tasks and on Inventory shows "[part number] already exists at this location.""

| What the old test checked | Where it is now |
|---|---|
| The short message on the Tasks Add Part row | Ended by answer 91. The message he chose: PR-S1-117 step 7 on Tasks, PR-S14-37 step 6 and PR-INV-067 step 5 on Inventory |
| The words "This part number already exists." | Kept for the Part Numbers window only (answer 91): PR-S14-29 step 6 |

### PR-D-62 (TMS 10007733): the design's words for shares above the printed total

Ended by question page answer 92 (26 Dec 01:50): "Over the printed total".

| What the old test checked | Where it is now |
|---|---|
| The held invoice shows its status and the "Needs Export Review" badge | PR-S13-35 step 14 (status) and step 11 (badge) |
| "Location shares above the printed total" in the Status tooltip | Ended by answer 92. The words he chose: PR-S13-35 step 14 |

### PR-D-63 (TMS 10007734): the design's Group By chip without "Work Order"

Ended by question page answer 93 (26 Dec 01:50): "The chip reads "Group By: Work Order" when Work Order is chosen".

| What the old test checked | Where it is now |
|---|---|
| Parts are grouped by work order | PR-S1-57 step 5, PR-D-22 step 7 |
| The chip reads only "Group By" | Ended by answer 93. The words he chose: PR-S1-54 step 1 |
| Grey text on white | PR-D-22 steps 2 and 7 |

### PR-D-86 (TMS 10007755): Create Return and Create Credit, white, also on the history page

Ended in part by question page answer 110 (26 Dec 01:50): "They are standard white secondary buttons, on the vendor invoice page only (S7-R19). They don't show on the history page."

| What the old test checked | Where it is now |
|---|---|
| White buttons with a grey border, left of the blue "Edit Vendor Invoice" | PR-D-50 step 3 |
| The row's menu opens the history page | PR-D-50 steps 5 and 6 |
| The two buttons on the history page | Ended by answer 110. PR-D-50 step 6 checks that they are not there |

## 2. The nine new drafts dropped as doubles

| Dropped | Kept | What had to be added to the kept test first |
|---|---|---|
| PR-F5-5-13, raising the quantity on order | PR-F5-1-06 | nothing |
| PR-F5-5-14, the quantity still to come after a part receipt | PR-F5-1-08 | nothing |
| PR-F5-5-15, the quantity locks once all is received | PR-F5-1-09 | nothing |
| PR-F5-5-05, a cost changed on the Receive tab moves the sell price | PR-F5-1-14 | nothing |
| PR-F5-5-03, a price typed before the first cost | PR-F5-1-15 | step 10: cost $40.00 and sell price still $100.00 after ordering |
| PR-F5-1-46, a PO with only a Draft part left | PR-F5-2-14 | step 9: Received 1 on the first part, "Draft" on the second |
| PR-F5-1-47, a placed PO with a Draft part, nothing received | PR-F5-2-14 | step 2: "Ordered", not "Draft" or "Partial Delivery" |
| PR-F5-4-38, which lines New PO offers | PR-S3-07 | nothing |
| PR-F5-4-41, "Which line is this part for?" from + Add Part under a group | PR-F5-1-41 | step 12: the part is on the chosen line and not on the other |
