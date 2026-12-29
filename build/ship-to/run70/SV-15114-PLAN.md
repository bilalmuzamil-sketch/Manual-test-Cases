# SV-15114 retest plan and result

## Result, 29 Dec 2026, 12:05 to 12:53 UTC: all 34 checks right on the ticket's site, before and after compared
- Before: Staging v26.52.5-c02580c (read from the code: without the change, the same build the whole time). After: sv15114, shows v26.52.4-3e20dfc, which is only the starting point of the branch; put up 11:04 UTC, after the developer's last own commit (10:17 UTC). A later merge of the main code (11:37 UTC) is not on it.
- 191 claims on each site, none wrong. 23 are the old way before and the new way now, 168 are the same on both. The question was seen 15 times on the ticket's site where it must still show (the control).
- Evidence: `build/ship-to/evidence/sv15114/` (side.txt, side.csv, the 10 pictures and the text of the comment). Comment: `run70/comment_15114.py`, `--post` writes it.
- First run: 10 checks stopped or missed on the ticket's site and 7 on Staging, all because of the script or its set-up, repaired and run again: shop supplies are in the taxed amount; "New Contact" opens over New Customer; the question still fades after "Use This Customer"; a part sale has no details button on a phone; the second tab was closed while the server still worked. Once on Staging the Ship To list kept only the picked address for a minute (known, WORKED-AROUND.md row 10); not seen again.
- The login page of a test site goes to Google now, so `wake_branch.mjs` never sees its Admin button; `signin_alive.py <site>` tells whether the site is up.
- Settings changed on sv15114 and left so: "Internal Work Orders" on, "Require Review Before Completion" off.

## Result on Staging, 29 Dec 2026, 13:44 to 14:07 UTC: all 34 checks passed at the first go
- Staging changed between 13:42:17 and 13:43:20 UTC to v26.52.5-5537b2e, which is the merge of this ticket and nothing else.
- 191 claims, none wrong. Staging before (v26.52.5-c02580c) against Staging after: 23 claims were the old way and are the new way now, 168 are the same. Against the ticket's own site: none wrong on either.
- Control: the question was seen 15 times where it must still show, next to 13 "no question" claims.
- Second comment, prepared and not posted: `python3 build/ship-to/run70/comment_15114.py --staging`. The comment gate refuses it for one reason only: the ticket's status is "TESTING STAGE", and the gate takes a new comment only at Ready for QA or Testing QA.
- Evidence: `build/ship-to/evidence/sv15114/staging/` (10 pictures, draft, side-by-side tables).

Ticket: https://shopview.atlassian.net/browse/SV-15114 · its own test site https://sv15114.qa.shopview.com · the site without the change: Staging, as long as the change is not there.
**Start:** `bash build/ship-to/stg/sv15114.sh` (both sites at once, 2 windows each, then compared). `… after 3` = only the ticket's site with 3 windows · `… both 2 "3 8 21"` = only these checks, added to the last run · `… side` = compare again · `--check` = nothing is opened.
**Files:** `e2e/tests/182-sv15114.spec.ts` (180 and 181 were taken) · `e2e/sv15114.ts` (helpers) · `stg/sv15114.sh` · `stg/sv15114_side.py`.
**Result:** `/tmp/claude-0/shipto/sv15114/side.txt` (every claim, before under after), `side/side.csv`, `side/*.png` (picture pairs, 2x), `before/` and `after/` (all pictures, `claims.jsonl`).

## Expected words
- **Question:** "This is the customer's own address. Use This customer instead?" with "Keep This Address" / "Use This Customer".
- **Closed (new):** "This work order is closed. Reopen it from Finance to change its Ship To."
- **Invoiced / paid (as today; before the change also on closed jobs):** "This document is invoiced, so its Ship To can no longer change."
- **Open documents (as today):** "1 open work order uses <name>. Update it too?" with "Just The Saved Address" / "Update All".
- **Duplicates (as today):** "Already saved as <name>" under Address 1, "Name already used" under Name.

## Checks (34, plus a set-up test)
| Check | Ticket step | What | Before | After |
|---|---|---|---|---|
| 1, 2 | 1 | Edit Asset / New Asset: add the own address with a 12% tax; a new work order for the asset | asks | no question; saved; the work order has that address and 12% of that tax; the customer's default stays |
| 3, 4, 5 | 2 | Edit Customer add (other capitals, saved as typed) / Edit Customer change a saved, non-default address / New Customer add | asks | no question, saved, default stays |
| 6, 7 | 2 | Customer page's "Ship To" window: change / add | asks | no question, default stays |
| 8, 9, 10 (**R2**) | 3 | Work order / estimate / part sale: change another saved address to the own address, one-off Ship To with a tax on the document; then the same with a saved Ship To on the document | asks | no question; Ship To, tax, amounts and default stay |
| 11, 29 (**R3**) | - | Work order that ships to the address being changed to the own address: "Update All" / "Just The Saved Address" | own-address question first, then "Update it too?" | only "Update it too?"; both answers work |
| 30 (**R3**) | - | The same with an ordinary street, both answers | same | same |
| 31 (**R3**) | - | From Edit Customer, address used by a work order, an estimate and a part sale | both questions | only "Update them too?"; all three follow after Save |
| 32, 33, 34 (**R3**) | - | Work order / Edit Customer / Edit Asset: second address with a saved street (own address too) or a saved name, adding and changing | refused | refused, same words |
| 12, 13, 14 (**R1**) | 4 | Add the own address on a work order / estimate / part sale: "Use This Customer"; "Keep" as a one-off (box unticked); "Keep" saved to the customer | asks | asks, both buttons work: **the control for every "no question"** |
| 15, 16, 17 (**R1**) | 4 | Change the one-off address of a work order / estimate / part sale to the own address: both buttons | asks | asks |
| 18, 19 (with **R4**) | 5 | Closed No Charge / Internal: hover, click, the server's answer; Reopen Work Order, another Ship To picked, page opened again | invoiced words | closed words; the change is kept |
| 20 | 5 | Both, tap at phone width (390) | invoiced words | closed words |
| 21, 22 | 5 | No Charge / Internal closed in another tab, then a Ship To picked in the first tab | invoiced words | closed words |
| 23 to 26 | 6 | Invoiced work order / invoiced part sale / paid work order / paid part sale: hover, click, server | invoiced words | same |
| 27 | 6 | Work order invoiced in another tab | invoiced words | same |
| 28 | 6 | Invoiced work order and part sale, tap at phone width | invoiced words | same |

R1 to R4 = the developer's four regression cases (Slack, 29 Dec 2026). R1 = 12 to 17, R2 = 8 to 10, R3 = 11 and 29 to 34, R4 = end of 18 and 19.

## Records
Each check makes its own customer "ZZAUTOTEST ST-15114 c<check> Shop <six digits>", addresses "ST-15114 Own / Home / Depot / Yard / Site <digits>", assets, taxes. The own address is "<six digits> Test Street, Calgary, Alberta T2P 1J9" instead of the ticket's 1 Test Street, because the app fills in the tax of the last document at a street and earlier tests used 1 Test Street. Locations: Heavy Duty (Staging), South Dallas (test site). Nothing is cleaned up. The set-up test turns "Internal Work Orders" on and "Require Review" off on the test site when needed and leaves them so; on Staging it only reads.

## Limits
- New jobs in 1 and 2 are made by the app's own call, then looked at on the screen. New Customer and New Asset are opened from their own pages, not from New Work Order or New Part Sale (same windows).
- SV-15020's test site was too slow with four windows, hence 2 as the default.

## Tests of run 70 to run again on Staging once it has the change
The only difference between the old Staging version (c02580c) and the merged code is this ticket (6 screen files, 2 server files; compared on 29 Dec, 13:40 UTC). Changed are: the Save of the Add / Edit Address window (when it asks about the own address), New / Edit Customer, New / Edit Asset, the customer page's "Ship To" window, and the locked Ship To's message on the card and at the server. Printouts, lists, taxes, suggestions, reports and QuickBooks do not go through it.

**List 1, run these (81 tests):**
| Why | Tests |
|---|---|
| The question, still there on documents: must stay | 10005585 10008380 10008381 10008382 |
| The invoiced message: its text is now chosen in the changed code (card and server) | 10005625 10005626 10005629 10006556 10008383 10005843 10005844 |
| Closed No Charge / Internal jobs: the locked Ship To is clicked, or the job is reopened | 10008370 10008371 10008374 10008378 |
| The customer page's "Ship To" window: this window was changed itself | 10005554 10005555 10005556 10005557 10005558 10005559 10005560 10006532 10005804 10005805 |
| New / Edit Asset: address added and saved, or refused; this window was changed itself | 10005665 10005666 10005667 10005668 10005673 10005932 10005933 10005928 10007811 10007917 10007918 10005855 |
| New / Edit Customer: address held until Save, dropped when closed; this window was changed itself | 10005532 10005533 10005534 10005536 10005537 10005538 10005539 10005543 10005649 10005650 |
| Duplicate name or street: the same Save goes through the changed line | 10005582 10005618 10005883 10005919 10005920 10005921 10005925 10005926 10005927 10005929 10005930 10005931 10007889 10007890 10007891 10007893 10008390 10005821 |
| Add or edit on a document, saved or one-off | 10005613 10005614 10005615 10005616 10005627 10005628 10006557 10008393 |
| "Update it too?" from Edit Customer and from a document, both answers | 10005714 10005717 10005718 10005726 10007816 10008140 10008372 10005827 |

**List 2, the rest that press Save in the address window (50 tests):** the changed line is passed, but none of them types the customer's own address, so nothing should differ. Only when time allows: 10005573 10005575 10005576 10005577 10005580 10005581 10008132 10008133 10008139 10008134 10008135 10005604 10005606 10005881 10008136 10008137 10008385 10005647 10005648 10005702 10005935 10007883 10007884 10005715 10005716 10005719 10005720 10005721 10005722 10005723 10005724 10005725 10006562 10007847 10007848 10007849 10007899 10007901 10008379 10007850 10007851 10007900 10005754 10007814 10005812 10005818 10005819 10005820 10005828 10005594

**Leave out until reworded (4 tests):** 10005583 10005584 10005884 10005822. They ask for the question where it is gone now (lines below).

## Tests of run 70 that no longer fit once the change is on Staging
Searched: all 553 tests of the run (`e2e/cases`) for the question, its buttons, "own address", the invoiced words and closed jobs. Nothing was changed in any test.
| Test | Line that no longer fits | Why |
|---|---|---|
| 10005583 Saving the customer's own address asks to use This customer instead | Expected 10: The window asks "This is the customer's own address. Use This customer instead?" with "Keep This Address" and "Use This Customer". (Title too.) | Edit Customer no longer asks |
| 10005584 Keep This Address saves the customer's own address as typed | Expected 10: The question "This is the customer's own address. Use This customer instead?" shows. Step 11: Click "Keep This Address". (Title too; Expected 11 holds right after step 10.) | Edit Customer no longer asks |
| 10005884 In New Customer an address equal to the one typed above asks about This customer | Expected 16: "This is the customer's own address. Use This customer instead?" shows, with "Keep This Address" and "Use This Customer". (Title too.) | New Customer no longer asks |
| 10005822 Design: The customer's own address offers Keep This Address or Use This Customer | Expected 11, both lines: The window keeps its title "Add Address" and now shows only the text "This is the customer's own address. Use This customer instead?" / At the bottom right are a grey "Keep This Address" button and a blue "Use This Customer" button. | Steps 1 to 3 go through Edit Customer; the same picture still shows from a work order |

**Still fit:** 10005585, 10008380, 10008381, 10008382 (the question on a work order or part sale) · 10005622, 10005744, 10006540, 10007803, 10007823 (only their set-up uses "Keep This Address", on a document) · 10005625, 10005626, 10005629, 10006556, 10008383, 10005843, 10005844 (invoiced or paid) · 10008370 to 10008379: none names the message. 10008370 and 10008371 say in Expected 2 "(If a message shows on that click, its wording is not part of this test.)", so they pass either way; no test of the run asks for the new closed words.
