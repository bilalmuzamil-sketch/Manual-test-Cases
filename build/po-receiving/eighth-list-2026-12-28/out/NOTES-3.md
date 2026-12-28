# Group 3 notes: credits, corrections, books, reports (28 Dec 2026)

Points: R96, R97, R104, R105, R107, R108, R110, R111, R118, t15, Q155.
"Fast POs PRD Review" = the page for the R and t points. "PO and Receiving questions" = the page for Q155.

## Retire proposals

None.

## Held tests

- 10008189 (PR-F5-1-13, a new cost moves the shares on a Fixed Line Total line, seen on Tasks) stays on hold. R111 confirms what it expects, but its hold is SV-14295 (a part's description decides if it is Requested or Quoted), which is not built. The same behaviour before invoicing is tested by PR-F5-5-02, which is not held.
- 10007431, 10007789 and draft PR-F6-1-31 (Q156) belong to group 1.

## Open questions (none of them holds a test)

1. **Does setting every quantity to 0 take the freight and the vendor charges off by itself?**
   - PRD S13-R16: staff "set every line's Qty Received to 0", which saves a linked credit "for the full vendor invoice total, including its tax, freight and vendor charges".
   - R107: "they set every line's Qty Received to 0, and any freight and vendor charges to $0.00."
   - R110: "They also take off any freight and vendor charges not credited yet."
   - Our recommendation: staff take them off themselves, as his two newest answers say. That also lets them keep freight the vendor really charged.
   - Tests: PR-S13-99 now has a step for the freight and a step for the charge, worded so the test is right either way ("leave it if it already reads 0.00"). The new tests do the same. What shows between "Qty Received 0" and those steps is not tested until he answers.
2. **Margin % when only the labor is known.** Q155 says a column that includes labor "keeps the labor amount with "Cost Pending" beside it". It gives no figure for the percentage. We applied his other sentence, "Cost, profit and margin leave out only the parts with no known cost", so the percentage is the labor profit ÷ the labor revenue. This is in PR-F5-5-24, PR-F5-5-25 and PR-F5-5-26 (one line each). Recommendation: have him confirm it. If he says otherwise, only that line changes.
3. **What Create Return starts with when it is opened from Returns.** R104 says it stays "as today". The question itself says "For Create Return we read in the code that it starts the same way", so nobody has seen it on screen. PR-F8-3-13 therefore checks the quantity only for Create Credit, and the price ($8.00, the Avg Cost) for both. The Create Return price is worth a look on staging before the feature arrives there.
4. **Parts Velocity and Inventory Value for Q155.** His answer "applies to every report row that adds up several parts". A row in these two reports is one part, so a row with a known and a missing cost needs one part received twice, once without a cost. He doesn't say what such a row shows. Recommendation: the known amount with "Cost Pending" beside it, the same as the others. No test was drafted for it. PR-F5-5-29 and PR-F5-5-30 (no known cost at all) stay right.

## Contradictions, settled by the newest answer

- PRD S7-E3 says a price-only credit changes the money "without reducing physical quantity". R96: "Create Credit still takes parts out of stock, as today." A lower price is now entered with Edit Vendor Invoice. Changed: PR-S7-10, PR-F5-4-31, PR-F6-3-57.
- PRD S13-R16 "the full vendor invoice total". R108: it "means what is left after earlier corrections".
- PRD S9-R24 (a corrected cost keeps the selling price) and question 150 (Fixed Line Total shares follow the costs). R111: the shares follow the costs until the job is invoiced, and again after the invoice is reversed.

## Not possible by hand

- Making Accounting Hub unreachable needs a developer on staging. The seven R118 tests (PR-F8-3-31 to PR-F8-3-37) say so in their preconditions, the same way as PR-F5-1-50, which is not held.
- PR-F8-3-32 also needs the connection brought back halfway.

## Staging "before" pictures

None. The new tests don't compare a screen before and after release.

## United States and Canada

- t15 has a US test (tax only), a US test (anything else changes too), a Canada test and an Accounting Hub test.
- R97, R104, R105, R107, R108, R110, R111 and Q155 are ShopView's own stock, cost, tax fill and reports. The country can't change them. What is sent to QuickBooks for a correction is already tested for both countries: PR-F5-5-36 to PR-F5-5-39, PR-F5-5-40, PR-F6-3-02 and PR-F6-3-03.
- R118 is Accounting Hub only.

## Labels to confirm on the build

- "Receive Credit" (after ticking a return on Returns) and "Post Credit" come from our own record of the app (`build/OBSERVED-UI-LABELS-sv9315.md`, lines 465 to 480). Older live tests write "Save the credit."
- PR-F8-3-26 allows for a question after "Cancel Return", because no source says if one opens.

## What was read

- `BRIEF.md`, all of it.
- `po-answers-2026-12-28/AMMAR-ANSWERS-2117.md`: R96 and R97 (lines 5 to 40), R104 and R105 (133 to 167), R107 and R108 (182 to 211), R110 and R111 (226 to 257), R118 (344 to 361), t15 (391 to 398), Q155 (417 to 424).
- The matching questions in `PRD-REVIEW-q114-q136.json`, and question 155.
- PRD v146: S7-R8, R9, R14, R17, S13-R16, R57, R61, R62, R67, N3 and S18-R7. Not the whole PRD.
- The earlier list for stories 6, 7, 9, 13, 15, 17 and 18.
- `report-suite/build-verify-2026-08-18/FORMULAS-SV-8582.md` and the Sales By Customer and Sales By Representative findings, for the column names and the margin formula.
- Live tests: all 1,714 in `BASE.json` were searched by script. The hits that touch these points were read in full, including every test named in `POINTS-3.json`. The other hits were judged from their title and the matching lines. Main searches: Create Credit (43), Create Return (20), "-A1" (46), Save Correction (39), Cost Pending (15), "Saving creates" (5), Accounting Hub sent (26), Cancel Return (1), Fixed Line Total with invoiced (0), "already sent back" and "left to return" (0), Qty Received set to 0, a tax-only change, and every held test (67).
