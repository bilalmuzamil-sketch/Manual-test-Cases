# SV-15114 retest plan (prepared 29 Dec 2026, NOT run: waits for the QA lead's green signal)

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
| 1, 2 | 1 | Edit Asset / New Asset: add the own address with a 12% tax; a new work order for the asset | asks | no question; saved; the work order has that address and $12.00 of that tax; the customer's default stays |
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

## What is not proved yet
- Nothing ran on a site. Proved offline: 35 tests listed, types right, and the reading of question / no question / hover / click tried on a made-up page in both directions.
- The ids and steps come from the app's code of 28 Dec (without this change). If the change renames something, a check stops with "stopped" and a picture, it does not pass.
- Checks 21, 22, 27: if the first tab reads the document again by itself and locks its field, the refusal cannot be seen there. The check then says so and fails; the server's own answer is in 18, 19 and 23.
- New jobs in 1 and 2 are made by the app's own call, then looked at on the screen. New Customer and New Asset are opened from their own pages, not from New Work Order or New Part Sale (same windows).
- SV-15020's test site was too slow with four windows, hence 2 as the default.

## Tests of run 70 that no longer fit once the change is on Staging
Searched: all 553 tests of the run (`e2e/cases`) for the question, its buttons, "own address", the invoiced words and closed jobs. Nothing was changed in any test.
| Test | Line that no longer fits | Why |
|---|---|---|
| 10005583 Saving the customer's own address asks to use This customer instead | Expected 10: The window asks "This is the customer's own address. Use This customer instead?" with "Keep This Address" and "Use This Customer". (Title too.) | Edit Customer no longer asks |
| 10005584 Keep This Address saves the customer's own address as typed | Expected 10: The question "This is the customer's own address. Use This customer instead?" shows. Step 11: Click "Keep This Address". (Title too; Expected 11 holds right after step 10.) | Edit Customer no longer asks |
| 10005884 In New Customer an address equal to the one typed above asks about This customer | Expected 16: "This is the customer's own address. Use This customer instead?" shows, with "Keep This Address" and "Use This Customer". (Title too.) | New Customer no longer asks |
| 10005822 Design: The customer's own address offers Keep This Address or Use This Customer | Expected 11, both lines: The window keeps its title "Add Address" and now shows only the text "This is the customer's own address. Use This customer instead?" / At the bottom right are a grey "Keep This Address" button and a blue "Use This Customer" button. | Steps 1 to 3 go through Edit Customer; the same picture still shows from a work order |

**Still fit:** 10005585, 10008380, 10008381, 10008382 (the question on a work order or part sale) · 10005622, 10005744, 10006540, 10007803, 10007823 (only their set-up uses "Keep This Address", on a document) · 10005625, 10005626, 10005629, 10006556, 10008383, 10005843, 10005844 (invoiced or paid) · 10008370 to 10008379: none names the message. 10008370 and 10008371 say in Expected 2 "(If a message shows on that click, its wording is not part of this test.)", so they pass either way; no test of the run asks for the new closed words.
