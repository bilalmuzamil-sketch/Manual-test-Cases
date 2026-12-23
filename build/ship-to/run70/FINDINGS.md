# Ship To run 70 — differences found on the test site (nothing filed; every Ship To story is still in Code Review, Rule 112)
Read against PRD v38 (Confluence 1044676610, read live 23 Dec 2026, 18:40 UTC). Staging has no Ship To, so "same on Staging" = the app already does this.

## Real differences (ticket to be prepared; result Blocked, story + status named)
| # | Test | What happens | What the source says |
|---|---|---|---|
| F1 | 10007811 | Edit Asset > Save with an address name another tab just saved: the server refuses ("Name already used") but the window shows NOTHING; it just stays open | PRD S3-N6/§3: "the message shows in the window in red and the window stays open." Reproduced 3 times (17:4x, 18:0x, 18:30 UTC) |
| F2 | 10005804, 10005808 (+ every design test that names the check mark's side) | In every Ship To list the check mark of the chosen address is at the RIGHT, above the pencil; pencils are solid blue | Test + approved pictures: check mark at its left, grey outline pencil. The Country and Taxes lists of the same window do have it at the left |
| F3 | 10005804 | The help line in the Ship To window is black | Test + picture: grey |
| F4 | 10005825 | Delete in Edit Address opens a window titled "Delete Address" | Test + picture: "Confirmation" (PRD S3-R15 gives only the question, no title) |
| F5 | 10005832 | On a WORK ORDER card, opening the Ship To list highlights the FIRST saved address (grey), not the chosen one, which has its check mark but no light-blue background. Pressing Enter then changes the Ship To to that first address (field and saved value), with no warning | Test: the chosen row "has the blue check mark and light-blue background". In Edit Customer and the Ship To window the chosen row is highlighted. Bill To on Staging puts the chosen payer first, so its highlight is always on the chosen one. findings/hl-1.png (list open), hl-3.png (after Enter). Seen 3 times 19:07-19:10 UTC |

## Not Ship To faults (held; the QA lead decides how the tests should read)
- 10007809, 10007810 — the browser's Back closes Edit Customer / New Work Order. Same on Staging today (findings/back-stg-*.png). PRD S1-R11 speaks only of the close X and Escape.
- 10006555 — a double-click on an address: the list closes at the first click and the second click hits the asset link under it, so the asset page opens. The Bill To list on Staging does the same today (findings/dbl-*.png).
- 10005813, 10005818–10005821 — the pictures show a grey plus / red "!" mark; no window of today's app has them, New Customer on Staging included (findings/bang-*.png).
- 10005604 — expects the refusal at Add Address > Save; PRD S1-R6 holds the address until Edit Customer's own Save, so the refusal can only come there (it does come there).
- 10007908, 10007909 — Edit Asset with another customer's VIN → "Add To Customer" → "Are You Sure?": the change is saved, but two red messages show ("Not found", "Failed to load vehicle data. Please try again."). Staging today shows the same two (23 Dec 19:54 UTC, no Ship To there): an app fault of its own, not a Ship To defect; the QA lead decides whether to raise it as a normal bug.
- 10005810 — heading "From other customers" in normal letters (as the requirements S6-R4 write it); the test and the picture want capital letters.
- 10005895 — invoices printed together use the older layout in both designs (design canvas, "Batch invoice": "The batch prints the same in both designs."); the test wants the newer boxes: wording fix.
- 10007811 (F1 above) was MY mistake: the red message does show (it fades after ~5 s; the picture was late). Result corrected to Passed 23 Dec 19:38 UTC.
- F4 "Delete Address" title: not filed; the app uses both "Confirmation" and "Delete …" titles and the requirements give no title.

## 23 Dec ~20:22 UTC — tax "changed by hand" to the tax it already has (10005847)
At South Dallas (own tax GST) choosing GST again in Financial Info and saving is no change for the app: a Ship To picked afterwards still brings its own tax. Changing to HST BC first and then to GST keeps GST, as S9-N1 asks. Not a fault: nothing was changed by hand in the first case.

## 23 Dec ~20:43 UTC — 10007907: "Add To Customer" while completing a work order DOES merge the units (held, no ticket)
- Test site 20:41 UTC (S13430-25944) and Staging 20:42 UTC (S3-48873, no Ship To there): after "Add To Customer" > "Are You Sure?" the customer's Assets tab lists only Unit B; Unit A is gone (its address answers 404). Same on both, so not caused by Ship To (Rules 121, 146).
- PRD v38 S7-R10 says the opposite: "Changing the VIN while completing a work order moves the work order to the other asset but does not merge the two assets." Changelog: "No build change: S7-R10".
- For a unit of the SAME customer ("Yes" in the Warning window, 10007903) both units stay, as the PRD says.
- Decision needed: keep today's behaviour (then the requirement and the test change) or fix it (then a ticket). Pictures: findings/10007907-*.png. Proof script: e2e/tests/19-merge-on-complete.spec.ts.

## 23 Dec ~20:40 UTC — 10007828: "Create invoice" in the menu is not greyed out while a Ship To change saves
Clicking it then does nothing (nothing sent, no window, no invoice), so it "can't be used" as S5-E3 asks. "Print Work Order" beside it is greyed out. Not a fault; noted in the result.
