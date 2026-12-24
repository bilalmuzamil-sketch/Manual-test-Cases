# Group C notes — stories 9, 10, 11, 13: prices, freight, vendor invoices, corrections (24 Dec 2026)

284 tests read: 237 CONFIRMED, 47 CHANGE, 0 RETIRE. 75 drafts: 47 changed, 28 new (27 released, 1 on hold). 25 held tests are released; 17 stay on hold.

**To know before writing the drafts to TMS**
- 13 live tests had lost the result that judges them: their "Vendor Invoices" or PO step only said the page opens. They are restored (PR-S9-14, 15, 25, 37, 38, 41, 42, 45, PR-S10-11, 25, 26, 35, 39). Six more on group B's list (PR-S10-29, PR-S13-04, 63, 75, 92, 93) already prove the lost check in another step.
- PR-S13-05 had a wrong value: the last 21 characters of ABCDEFGHIJ-0123456789-KLMNOPQR are J-0123456789-KLMNOPQR, not -0123456789-KLMNOPQR (20 characters).
- Two pairs of live tests contradicted each other: PR-S9-45 with PR-S13-114 (unpaid exported invoice in a month closed in QuickBooks), and PR-S13-102 with PR-S9-38 (job cost after a correction on an invoiced job). Both are corrected; the second also needs the PO (NEW-C-2).
- PR-S9-52, PR-S10-16, PR-S13-19, PR-S13-63 and PR-S13-138 told the tester to click "Receive Parts" after Continue Receiving. The button there is "Save to Saved Invoice (1)" (S6-R38). Corrected.
- If Tiered Pricing reaches production first, look again at PR-TP-C-03, PR-TP-C-04 and PR-TP-C-05.

## a. Open questions 1–118 of my stories

**Settled by Ammar**

| Question | Answer | Tests |
|---|---|---|
| 44, Fixed Line Total part only | Q13: "on a Fixed Line Total line, the part's price and the line total both stay the same at receipt, and only the cost changes. That includes a part with no price yet: it stays unpriced." | PR-S9-06, PR-TP-C-05 |

**The plan states a behaviour (tests released, question stays for Ammar to confirm)**

| Question | Plan line and words | Tests released |
|---|---|---|
| 44, other parts | 1880: "A Manual price keeps its margin (S9-R1), a Fixed Sell Price keeps its price, a Fixed Labor line reprices the part and its total moves with it, $0.00 keeps the price and a blank cost never reprices." The tests keep the customer on the Default tier, so the amounts are the same in either release order. | PR-S9-01, 03, 04, 05, 07, 08, 09, 11, 12, 30, 34, 60 |
| 45 rounding of freight shares | 1953: "Put any rounding difference on the first eligible line." The formula in 1957–1962 rounds each share to the nearest cent. $20.00 over 3 lines: $6.66, $6.67, $6.67. $1.00 over 6: $0.15 and five times $0.17. This is not the spreading we recommended in question 45. | PR-S10-13, PR-S10-15 |
| 47 order of the lines (not blocking) | 1953: "Split evenly by eligible part line in insertion order." This agrees with S10-R6 "the order parts were added"; the order when Receive opens from Tasks is not named. | none held |
| 49 carrier invoice after the parts receipt is cancelled | 1953: "Save a carrier independently with default vendor tax even if the parts form is later cancelled." | PR-S10-39 |
| 52 tax on a part sale's Freight line | 1955: "Include default taxable freight in totals, estimate, PDF, Finance, portal, invoice, IBS, exports and reversal as specified by S11-R21." | PR-S11-30 |
| 54 average cost when a missing cost is entered and older stock is there | 1884: "Apply stock corrections only to units still on hand." (6 × $8.00 + 4 × $10.00) ÷ 10 = $8.80 | PR-S9-21 |
| 57 no-charge line's freight share | 1955: "give no customer share to a no-charge line on a billable job (S9-R21)" | PR-S9-36 |
| 59 receipt with another invoice date | 1810: "Keep the original date and prior receipts." Whether staff are told is not stated. | PR-S13-10 |
| 60 editing a number to one already saved | 1810: "changed vendor/number collision and public duplicate calls have separate refusal rules". Refused; the words are not given. | PR-S13-18 |
| 62 deleting after the stock was used | 2030: "Delete can drive stock negative but requires the S13-R57 grant and clean eligibility." A warning is not mentioned. | PR-S13-131 |
| 64 closed Internal or No Charge work orders | 2030: "Apply S13-R59/65/66 for issued, Complete and closed Internal or No Charge jobs." | PR-S13-130 |
| 66, description only | 2020: "Same-total changes keep the original identity." S13-R16 names the description as a change that saves in place. | PR-S13-94 |
| 67 part-number change on a paid invoice | Same line; a change of $0.00 is saved on the same vendor invoice (2034–2038). | PR-S13-95 |

**Still open**

| Question | Tests on hold | What the plan adds |
|---|---|---|
| 44, release order | PR-S9-02, PR-S9-10 | Nothing: the notice words and a price typed before the first cost differ by release. |
| 46 a job whose share is $0.00 | PR-S11-09 | Nothing. |
| 48 Cancel on the reopened Add freight box | PR-S10-05, PR-S10-07 | Ammar's Q1 settles the shares, not how earlier freight shows on Continue Receiving. |
| 50 jobs that cannot take freight | PR-S11-07 | 1955 skips "stock, Internal, No Charge and locked destinations". A Complete job that is not invoiced is not named. |
| 51 Charge freight with Don't split | PR-S10-09 | Nothing. |
| 53 where Cost Pending shows | PR-S9-55, PR-S9-56 | No screens or reports named. |
| 55 freight credit, flag and Mark Reviewed on the job | PR-S11-08, 41, 42, PR-TP-C-20 | 2028: "Mark Reviewed … clears it for staff who can edit the work order or part sale and records who and when in the job's Audit Log." The place on the job and how a freight-only credit is entered are not stated. |
| 56 "the most recent one" (not blocking) | none | Nothing. |
| 58 old Accept Delivery address | PR-S13-06 | Nothing. |
| 61 PO numbers on the QuickBooks bill | PR-S13-78 | Nothing. |
| 63 confirming a $0.00 cost | PR-S13-58 | Nothing on screen. |
| 65 a corrected number used at another location | PR-S13-50 | Nothing. |
| 116 staff without See Financial Data | PR-S9-58 | Nothing. |

## b. Differences that need the PO

### NEW-C-1 — The date of a correction that waits in a closed period (Medium)
- **PRD S9-R13:** "A correction affecting a closed period is dated in the first open period".
- **PRD S13-R52:** "The held change is dated on the day of the edit, in the vendor invoice location's time zone."
- **Plan line 2020:** "A closed-period correction is held for confirmation in the first open period".
- **Example:** November is closed; December and January are open. On January 8 staff correct a November vendor invoice by $10.00. The first sentence puts the $10.00 in December, the second in January. It also decides which month cannot be closed while the correction waits.
- **Options:** (a) The first open period. **Recommended**: the story's rule and the plan both say it. (b) The day of the edit. (c) The day of the edit while it waits, the first open period once confirmed.
- **Tests:** PR-S9-42, PR-S9-43, PR-S13-108, PR-TP-C-11, PR-TP-C-12. None names the date, or it is the same under both readings, so none is held.

### NEW-C-2 — Job cost after a price correction on an invoiced work order (High)
- **PRD S9-E3:** "If Accounting confirms under S9-R12 that an $80 cost on a paid vendor invoice must be corrected to $93, update the inventory or job cost by $13. The line keeps its selling price".
- **PRD S13-R16, on returning a whole vendor invoice because the vendor was wrong:** "On an invoiced or paid work order or part sale, the part's cost and price don't change (S13-R59)."
- **Example:** a radiator costs $80.00, sells for $120.00, and its work order is invoiced. The vendor's paid invoice is corrected to $93.00. Does the work order show cost $93.00 (profit $27.00) or $80.00 (profit $40.00)?
- **Options:** (a) The cost becomes $93.00; price and customer invoice stay. **Recommended**: S9-E3 gives this example, and the other sentence is about a full credit. (b) The cost stays $80.00 once the work order is invoiced.
- **Tests:** PR-S9-38 (already $93.00) and PR-S13-102 (expected $80.00, now $93.00). Both follow (a), not held.

### NEW-C-3 — What staff see when they delete a vendor invoice someone else just paid (Low)
- **PRD S13-R57:** "The vendor invoice could not be deleted." with a Try Again button, when the delete fails.
- **PRD S13-R11:** "This invoice changed. Refresh to see the latest details. Your entries will be kept.", when a record changed under the user.
- **Plan line 2044:** "Race payment, return and delete." It names no message.
- **Example:** one person has the delete question open. A second person pays the vendor invoice. The first clicks "Delete Vendor Invoice". It must not be deleted, but with which message? Try Again could never work here.
- **Options:** (a) The "This invoice changed" alert. **Recommended**: it says what happened, and the refreshed list no longer offers the delete. (b) "The vendor invoice could not be deleted." with Try Again.
- **Tests:** PR-TP-C-24 and PR-TP-C-25. They check that nothing is deleted, so they are not held. Question 60's missing words can go in the same row.

### NEW-C-4 — The tax on Freight inside the Processing Fee (Medium)
- **Ammar, Q14:** "Yes, the Processing Fee includes Freight."
- **Plan line 1955:** "add the customer Freight line and the tax on it to `$processingFeeBaseCents`, keeping the same amount-plus-its-tax shape".
- **Example:** parts $200.00, Freight $15.00, 8% tax, Processing Fee 10%. With the tax on Freight the fee is $23.22 (10% × $232.20). Without it, $23.10 (10% × $231.00).
- **Options:** (a) Include the tax on Freight. **Recommended**: the fee already counts the tax on the parts. (b) Freight without its tax.
- **Tests:** PR-TP-C-16. It follows (a), not held.

### NEW-C-5 — A word beside a total that is not complete (Low)
- **Ammar, Q8:** "Yes to the provisional total, shown only to staff with See Financial Data."
- **Plan line 1884:** "Display only known contributions as a provisional total to financial viewers until cost is complete (Q8)."
- **Example:** a $100.00 radiator and 2 hoses with no cost. The Total reads $100.00. Does a word such as "provisional" show beside it?
- **Options:** (a) No extra word; the "Cost missing" note on the line is enough. **Recommended**: the design shows none. (b) A label, with its exact words.
- **Tests:** PR-TP-C-28. It checks the amount only, not held.

**Checked, no question needed:** S9-R13 "QuickBooks clients get no closed-period hold" and S13-R64 (refused when QuickBooks' closing date covers the invoice) agree once read together. A paid invoice gets a linked document with no hold (PR-S9-45). An unpaid exported invoice is refused (PR-S13-114).

## c. Rows for the differences sheet

"PRD only" and "plan only" say what a suite built from that one source would have expected.

| Finding | Topic and example | PRD v146 | Plan or answer | Settled by | PRD only | Plan only | Tests changed | Risk |
|---|---|---|---|---|---|---|---|---|
| F01 | Freight on a later receipt. $5 + $5 saved, $6 new. | S10-R6: later lines carry no share | "only the new freight is split across the new receipt's eligible lines" | Ammar Q1 | The new line at $0.00 and $6.00 with no home | $5, $5, $6 | PR-TP-C-01, C-02 | High |
| F04 | More goods after the invoice was paid. 6 of 10 received, then 8. | S13-R72 blocks a new receipt and gives no way on | "Staff raise Qty Received with Edit Vendor Invoice, stock moves once, and the difference goes on the linked additional invoice (-A1)" | Ammar Q4 | Only the refusal | Stock +2, 2 left, $40.00 on -A1 | PR-TP-C-10 to C-13; PR-S13-07 and PR-S13-21 agree | High |
| F05 | Which locations are compared, and who may confirm. Three locations, rights at two. | "same company books" not defined | Same Accounting Hub workspace or QuickBooks company; with no connection, the whole organization. All affected locations for Confirm Separate Documents. | Ammar Q5 | Two locations only | Same as the answer | PR-TP-C-14, C-15 | Medium |
| F06 | Adding to a vendor invoice already in QuickBooks. | S13-R64 lists delete and changes to the total | "Run the payment and closing-date check before adding to an exported bill." | Ammar Q6 | The check on delete and edit only | The check on adding too | none; PR-S13-137, PR-S13-138 already check it | High |
| F08 | A $0.00 cost becomes $40.00. | S9-R1 divides by the old cost, which $0.00 does not allow | "a line that already has a selling price keeps it. Only a blank or $0 price takes the pricing matrix price." | Ammar Q8 | No expected price | $30.00 kept, blank becomes $60.00 | PR-TP-C-03, C-04, C-28 | High |
| F13 | Fixed Line Total $250.00, part cost $60 to $66. | S9-R20: the part reprices, the total stays | "the part's price and the line total both stay the same at receipt, and only the cost changes" | Ammar Q13 | Price $99.00 | Price $90.00 | PR-S9-06, PR-TP-C-05 | High |
| F14 | Fees with Freight. Parts $200, Freight $15. | S11-R23: percentage fees leave Freight out | "Yes, the Processing Fee includes Freight. All other percentage fees and shop supplies leave it out" | Ammar Q14 | $20.00 | $21.50 | PR-S11-27, PR-S11-28, PR-TP-C-16, C-17 | High |
| F16 | Discount above the invoice. $10.00, discount $10.01. | S13-R6 allows a negative charge with no floor | The message under the discount, nothing saved; $0.00 saves | Ammar Q16 | A negative total could save | Refused | PR-TP-C-08, C-09 (Receive Parts: group B) | High |
| P03 | Lowering a job line from 4 to 3. | S13-R61: same rule, no numbers | "keeping the job part at 4 with 1 back on Receive" | Both agree | Lowering to 0 only | 4 to 3 | PR-TP-C-18 | Medium |
| P05 | A held credit on Returns › Credits. | S13-R56: not listed until confirmed | Same | Both agree | Same | Same | PR-TP-C-19 | Medium |
| P06 | Mark Reviewed for staff who cannot edit the job. | S11-R17: staff with the right to edit the job | Same, plus who and when in the Audit Log | Both agree; the place is question 55 | Same | Same | PR-TP-C-20 (on hold) | Medium |
| P07 | No-charge line on a billable job. | S9-R21: customer freight does not apply | "give no customer share to a no-charge line" and no price change | Both agree | Read two ways (question 57) | $10.00, not $20.00 | PR-S9-34, PR-S9-36, PR-TP-C-06, C-07 | Medium |
| P08 | Freight in the customer portal. | S11-R21 names the portal | Once on the invoice, once on the approval page's estimate, not in the approval prices | Plan adds detail | Invoice only | Also the estimate on the approval page | PR-TP-C-21 | Medium |
| P09 | Cents left over. $1.00 over 6 lines. | S10-R6: the first line takes the cent | The first line takes the whole difference | Plan, question 45 stays | No number when two cents are left | $0.15 and five times $0.17 | PR-S10-13, PR-S10-15 | Medium |
| P12 | 101 characters in Edit Vendor Invoice. | S13-R3: 100 at most, also when editing | Same | Both agree | Same | Same | PR-TP-C-22; PR-S13-05 value corrected | Low |
| P15 | Two people at once. | S13-R11, two receivers | Payment against continue, delete and return; two shares confirmed together | Plan adds cases | Two receivers only | All of them | PR-TP-C-23 to C-26 | High |
| P17 | Two hold reasons on one invoice. | S13-R53: a reason leaves when it clears | "Clear holds in different orders" | Both agree | One reason per test | Two | PR-TP-C-27 | Medium |
| NEW-C-1 | Date of a held correction | S9-R13 and S13-R52 differ | First open period | PO | Either | December | none | Medium |
| NEW-C-2 | Job cost on an invoiced job, $80 to $93 | S9-E3 and S13-R16 can be read apart | 2024: "adjust … job cost … once" | PO; tests follow S9-E3 | Either | $93.00 | PR-S13-102 | High |
| NEW-C-3 | Message when deleting an invoice someone else just paid or returned from | Two messages could fit (S13-R57, S13-R11) | No words | PO | Either | none | PR-TP-C-24, 25 | Low |
| NEW-C-4 | Tax on Freight in the Processing Fee | Silent | Included | PO; test follows the plan | none | $23.22 | PR-TP-C-16 | Medium |
| NEW-C-5 | Word beside an incomplete total | Silent | "provisional total", no label | PO | none | $100.00 | PR-TP-C-28 | Low |

The other F and P findings (F02, F03, F07, F09, F15, F17, F20, P01, P02, P04, P10, P11, P13, P14, P16, P18) change none of my 284 tests.

## d. Not reachable by hand

| Behaviour | Why |
|---|---|
| QuickBooks refuses a delete after the check passed, and the retry (F06, plan 2338) | It needs QuickBooks to fail between two calls. |
| A save whose answer was lost, sent again (plan 1827, 1266) | It needs a cut connection at an exact moment. Double clicks are covered: PR-S9-25, PR-S10-35, PR-S13-104, PR-S13-133. |
| Forced save failures | The existing tests PR-S9-46, PR-S9-47, PR-S10-31, PR-S10-36, PR-S13-103, PR-S13-115 and PR-S13-132 stay as they are and need help to force the failure. |
| Five decimal places kept in stored costs (plan 1878) | Not shown on screen. The rounded amounts are checked. |
| 100 and 101 characters in the Open API | Not on screen; group D has it. |

## e. Reading coverage

| Source | Lines | Read 100% |
|---|---|---|
| techplan-2026-12-24/cases-C.txt | 1–1703, all 284 tests | yes |
| techplan-2026-12-24/WORKER-BRIEF.md, FINDINGS.json | all | yes |
| sources/CONFLUENCE-943128585-comments-read-2026-12-24.md | all | yes |
| sources/TECH-PLAN-PO-and-Receiving-2026-12-24.md | 100–200, 625–750, 771–864, 1062, 1141–1316, 1735–2052, 2321–2503 | my ranges yes; the whole file no (other groups' phases) |
| sources/CONFLUENCE-943128585-v146-read-2026-12-21.md | stories 9, 10, 11, 13 (669–942) and section 8 (from 1251) | my stories yes; the whole file no |
| PO-QUESTIONS-ALL-2026-12-21.md | all | yes |

The plan's register was compared by script with the PRD: 131 requirements of stories 9, 10, 11 and 13 are the same, except S9-R20, S9-E2 and S11-R23, the three Ammar answered.

## f. Risk lines

| Plan line | Covering tests |
|---|---|
| 160 | PR-S13-137, PR-S13-138; the refused delete is not reachable by hand |
| 854 | PR-S13-23 |
| 1062 | group D (missing account setup); no test in my stories |
| 1234 | PR-S13-43, PR-S13-46, PR-TP-C-14 |
| 1266 | PR-TP-C-10; the pending delete's retry is not reachable by hand |
| 1827 | PR-S13-24, PR-S13-35, PR-S13-36, PR-TP-C-23, PR-TP-C-26, PR-TP-C-27 |
| 1828 | PR-S13-07, 23, 46, 54, 62, 64, 65, PR-TP-C-27 |
| 1897 | PR-S9-12, 13, 23, 26, 28, PR-S13-54, 55, 56 |
| 1967 | PR-S10-25, 26, 31, PR-S11-04, PR-S11-35, PR-TP-B-08, PR-TP-B-09 |
| 2024 | PR-TP-C-10, PR-TP-C-12, PR-S13-88, PR-S13-89 |
| 2025 | PR-TP-C-10, PR-S13-84, PR-S13-86 |
| 2044 | PR-TP-C-18, 19, 20, 24, 25, PR-S13-110, 124, 125 |
| 2045 | PR-S13-23, 53, 90, 92, 93, 103, PR-TP-C-08, PR-TP-C-09 |
| 2336 | PR-S13-07, PR-S13-21, PR-TP-C-10 to PR-TP-C-13 |
| 2338 | PR-S13-137, PR-S13-138; the simulated refusal is not reachable by hand |
| 2357 | PR-TP-C-27, PR-S13-63 |
| 2390 | PR-S13-103 |
| 2396 | PR-S13-132 |
| 2401 | PR-S13-115 |
| 2404 | PR-S9-46 |
| 2405 | PR-S9-47 |
| 2440 | PR-S10-31 |
| 2456 | PR-S13-23 |
