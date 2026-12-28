# Notes, group 5 (stories 9, 15, 17, 18, 19), 28 Dec 2026

240 tests read: 185 confirmed, 54 to change, 1 to retire. 40 new tests (PR-F5-5-01 to -41; number 20 is not used). Held tests released: PR-S9-56, PR-S15-10, PR-S19-11. Still held: PR-S9-55 and 11 new report tests on item 59 (Milan), and PR-F5-5-40 on question NEW-5-1. All 45 owned points have an entry in POINTS-5.json.

## (a) Where his own statements differ

1. **Decimals of a job part's cost.** PRD S9-R34: "it is rounded to two decimals, half away from zero. For example, $1.23456 becomes $1.23." Comment item 2: "A job part's cost keeps up to five decimals, as today. S9-R34 and the plan round it to two." The comment holds and says so itself (PR-S9-26, PR-F5-5-16).
2. **A part on a Fixed Line Total line.** His reply Q13 of 20-23 Dec: "the part's price and the line total both stay the same at receipt ... That includes a part with no price yet: it stays unpriced." Question page 44 (27 Dec 19:06): "Each part shows its share of the fixed amount, never a blank". Comment item 6 agrees with 44. The later two hold (PR-S9-06, PR-TP-C-05, PR-F5-5-02).
3. **A price typed before the first cost.** His reply Q8 of 20-23 Dec kept it. Comment item 6: "A price typed before the part had a cost is replaced at its first cost by the price from the work order's tier". The comment holds (PR-F5-5-03, -04).
4. **Used stock when a missing cost is entered.** PRD S9-R32: "units already used keep $0.00". Question page 54: "Used units keep $0.00 only when all the stock on hand had no cost." Comment item 45 gives the $4.80 and $9.60 example. The later two hold (PR-F5-5-01).
5. **Tax on a US QuickBooks bill.** PRD S17-R2: "The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts". Comment item 5: "Bills go without tax, as today, so S17-R2's matching tax doesn't apply to them". The comment holds, for US companies only.
6. **POs open on release day.** PRD S15-R31: "None return to a Tasks tab". Comment item 1: "There is no release-day exception". The comment holds. The live tests already follow it.
7. **Closed POs.** PRD S15-R28: the list "shows a PO until it is fully received". Comment item 10: they "stay closed and off the Purchase Orders list". The comment holds.
8. **Vendor column.** PRD S15-R20: "with every vendor in a tooltip". Comment item 20: the column, its +N and its tooltip "list only vendors with parts still to receive". The comment holds.
9. **"Most recent" vendor invoice.** The PRD (S9-R25) only says the most recent. Comment item 51: "the one first saved most recently ... Later edits don't count." Our live test read it as last saved, which is wrong (PR-S9-62).
10. **Date of a held correction.** PRD S13-R52: "dated on the day of the edit". Comment item 52: "A held correction is dated in the first open period. S13-R52's day of the edit stays for other holds." The comment holds (PR-S18-24, PR-S18-28).
11. **A part moving to another job.** PRD S19-E2: "is reassigned to S2-1057 by an authorized user". Question page 35: "There is no move to a job that already exists." 35 holds.

## (b) Questions still open

**NEW-5-1. PO and Receiving, QuickBooks: what does a US company get when staff correct only the tax of a paid vendor invoice?** (holds PR-F5-5-40)
- Example: a US shop paid a vendor invoice of $105.00 ($100.00 for the part, $5.00 tax). QuickBooks has the bill at $100.00, because US bills go without tax. Staff change Tax to $7.00. ShopView makes an additional vendor invoice of $2.00, all of it tax (PRD S13-R16: "A tax change always changes the total, so it is a correction."). None of it may go to QuickBooks (answer 9: "no tax is sent").
- a. **(recommended)** Nothing is sent, and the vendor invoice does not show QB Unexported. A $0.00 bill would only confuse the books, and a badge nobody can clear would look like an error.
- b. A bill of $0.00 is sent, so both systems hold the same number.
- c. It shows in QB Unexported, and staff use Mark as Exported.
- The draft is written for a.

**Item 59 (question to Milan): the reports and columns that show "Cost Pending".** 12 tests wait: PR-S9-55 and PR-F5-5-23 to -33. They are complete and only need his yes. "Redo parts cost" on the Internal Work Orders report is not drafted until then.

**Item 60 (question to Milan): the "-2" suffix on a reused reference.** No test waits. PR-S17-05 calls it an example.

For information: I found no formula of his for a part's share on a Fixed Line Total line. PR-F5-5-02 therefore checks which way each share moves and that the sum stays the same. Group 1's PR-F5-1-13 works the amounts out in proportion to cost.

## (c) Seen in other groups' tests

- **Five doubles with group 1, to settle at the merge.** Both sides check the same thing. I recommend keeping group 1's (they also read the PO's History or the Parts tab) and leaving mine out. Do it once, after group 1 is final: it renumbered twice while I worked, and at one moment both sides had dropped theirs. Group 1's NOTES-1 may still say the opposite.
  - PR-F5-5-13 = PR-F5-1-06, "Raising an ordered quantity on the work order raises it on the PO"
  - PR-F5-5-14 = PR-F5-1-08, "After a partial receipt only the quantity still to come can be changed"
  - PR-F5-5-15 = PR-F5-1-09, "A fully received part's quantity is locked on the work order"
  - PR-F5-5-05 = PR-F5-1-14, "A cost changed on the Receive tab moves the sell price too"
  - PR-F5-5-03 = PR-F5-1-15, "A price typed before the first cost becomes the tier's price at receipt"
- PR-F5-5-02 and PR-F5-1-13 (group 1) are not doubles: mine is at receipt, theirs on the Requested tab. Keep both.
- **My coverage counts on** PR-F5-1-50 and PR-F5-1-51 (group 1), PR-F5-3-32 (group 3), PR-F5-4-28, PR-F5-4-29 and the updated PR-A2-17 (group 4). I drafted no copy of these.
- PR-S13-134 (group 4) uses vendor invoices that were first saved in one receipt, the same flaw as PR-S9-53 and PR-S9-62. They cannot show which was "first saved most recently".
- PR-INV-080 (group 6) has the same flow as PR-F5-1-50 but lacks the words "The vendor invoice could not be sent to Accounting Hub.", "Retry" and the success message.
- PR-S9-56 (mine) and PR-F5-4-07 (group 4) both read the customer Freight line in Adjustments on the Sales report. PR-S9-56 is still needed: it checks that vendor freight stays out of Parts Cost.

**Group 4's points on my tests, judged:**
- PR-S9-33 and PR-S9-35: right. Question page 50 says "no Freight line and no message". Both now check it.
- PR-S9-36: stays as it is. It is a no-charge line on a billable work order. Answer 50 speaks of Internal and No Charge jobs, not lines, and that job does get a Freight line.
- PR-S9-45: right. PR-F5-5-41 now covers a part number change at a QuickBooks shop.
- PR-S9-55 stays held on item 59. PR-S9-56 does not depend on it: answer 53 settles the freight columns by itself, so it is released.
- PR-S15-10: released by answer 35.
- US and Canada: see (h).

**Group 3's points, judged:**
- PR-S15-56: no change. Answer 33 is about Quick Receive, which "has no tick boxes". This test opens Receive Parts on a PO with no lines, and answer 42 (26 Dec 01:50) gives exactly its words: "Receive Parts opens with an empty table. The save button is disabled, with the tooltip "Tick the parts you received.""
- Add Part on PO detail: right. PR-S15-11 and PR-S15-16 saved the line with an "Add Part" button. They now use the window's "Add" and "Save & Close". No other test of mine adds a part there.

## (d) Not possible by hand

- **Answer 86, the fixed messages** for a QuickBooks time-out, a failure with no usable message, and a refused delete: a tester cannot make QuickBooks do this. QuickBooks' own message (PR-A2-04) and the named reasons are covered.
- **A Retry to Accounting Hub that fails:** only with a developer, as in PR-F5-1-50.
- **Review answer 30, the refused direct attempt to export:** the buttons are not on the screen, so there is nothing to click.
- **Empty vendor invoice history ("No history yet."):** every vendor invoice has at least the entry of its own creation. The PO side is PR-S15-60.
- **Load failures** (PR-S19-11, PR-F5-5-12): written out, but a developer has to cause the failure.

## (e) Pictures

I opened only board 9.11 (Add Part on PO detail) again in this pass. From group 6's list, flow3-3-3 ("+ Add Vendor Charge" with an info icon) is out of date. It is attached to PR-S18-02 and PR-S18-13.

## (f) Staging "before" records needed, before the feature reaches staging

- **PR-S9-62:** three vendor invoices numbered 96202 from "PR-S9-62b Vendor", first saved on three different days (F, G, H as in the test). The old records 96201 were all saved in one receipt and prove nothing. Idea, not tried: save them under different numbers, then edit the numbers to 96202.
- **PR-F5-5-33** (held on item 59): a work order part received with its cost left at $0.00, then invoiced.
- **PR-F5-1-51** (group 1, my point C10): our own attempt on 22 Dec to receive such a job part on staging failed with an error. If it fails again, look for an old PO like S1-819. He says to skip the test if none is found.
- PR-S13-134 needs new records too, for the reason in (c).

## (g) Reading coverage

| File | Read | 100% |
|---|---|---|
| WORKER-BRIEF.md | 1-62 | yes |
| cases-5.txt (240 tests) | 1-7594 | yes |
| COMMENT-1105199142-2026-12-27.md | 1-180 | yes |
| ANSWERS-CHANGED.md | 1-1074 | yes |
| ANSWERS-NOW.json | my 45 points in full, others by search | **no** |
| PRD v146 | requirement lines of stories 9, 15, 17, 18, 19, and the lines of other stories my tests name | **no** |
| Internal Work Orders PRD v1.4 | S2-R4, S2-R19, S12-R1 to R6 | **no** |
| Ammar's replies of 20-23 Dec | the replies on my points | **no** |
| Other groups' live tests and new drafts | by word search, then the matching ones in full | **no** |
| Rule 117 (amendments 14-17), Rules 134-137 | headings and index text | **no** |

## (h) QuickBooks US and Canada

Tax is the only thing his sources treat differently by country, so every document that can carry tax has a test in each country.

| Behaviour | Canada | US |
|---|---|---|
| New bill, part and tax | PR-S17-01 (says "outside the US, for example a Canadian company") | PR-INV-097 (staging, before and after) |
| New bill with freight, vendor charge and tax | PR-F5-5-34 (new) | PR-F5-5-06 (new) |
| New bill, no tax | PR-F5-5-35 (new) | no own test: a US bill never carries tax, so it is the same bill |
| Changed unpaid vendor invoice updates its bill | PR-F5-5-07 (new) | PR-F5-5-08 (new) |
| Additional vendor invoice with tax | PR-F5-5-36 (new) | PR-F5-5-37 (new) |
| Vendor credit with tax | PR-F5-5-38 (new) | PR-F5-5-39 (new) |
| Correction of the tax only | no own test: PR-F5-5-36 shows the tax difference is sent | PR-F5-5-40 (new, held on NEW-5-1) |

**No second country needed.** The sources name no difference, and these tests carry no tax:

| Behaviour | Tests |
|---|---|
| Line totals rounded to the cent | PR-S17-02 |
| 21-character reference, reused reference, suffix | PR-S17-03, PR-S17-04, PR-S17-05 |
| QB Unexported, its reasons, Retry, double click, lost reply | PR-S17-06 to PR-S17-09, PR-S17-13, PR-S17-23, PR-A2-04 |
| Who may retry or export | PR-S17-10, PR-S17-11, PR-A2-23, PR-A2-24 |
| Same number at two locations, two invoices on one PO, PO numbers in the note | PR-S17-12, PR-S17-16, PR-S17-17 |
| Original number in the memo | PR-S17-14, PR-S17-15 |
| Records from before release | PR-S17-18, PR-S17-19, PR-S15-S08 |
| Bill date and customer invoice after a correction | PR-S17-20 |
| Not connected, or held | PR-S17-21, PR-S17-22, PR-TP-D-09 |
| Delete refused when paid in QuickBooks | PR-S17-24 |
| Freight or vendor charge account not mapped | PR-S18-09, PR-S18-10, PR-S18-12, PR-S18-16, PR-S18-17 |
| Closed month in QuickBooks, no hold | PR-S9-45, PR-F5-5-41 |

These tests do not name a country, so they run on whichever QuickBooks company is connected. If Rule 158 is read strictly, each would also need its country in the title. I did not change that, because the brief asks for no style changes.

Answer 9 also says a US company needs no QuickBooks account for tax. PR-F5-5-06 shows a taxed US invoice going through without "QB Unexported". I could not confirm that the mapping page has a tax row to leave empty, so there is no test of that step.
