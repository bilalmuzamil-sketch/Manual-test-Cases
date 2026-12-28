# Notes, group 4 (freight on the job, vendor invoices), 28 Dec 2026

Result: 219 tests = 191 confirmed, 28 changed, 0 retired. 49 new drafts (PR-F5-4-01 to PR-F5-4-49). 30 owned points.

## (a) Where the product owner's own statements differ, and which one holds

1. **Core charge after receipt.** PRD v146 S13-R16: "A line's core can't be changed after receipt, as today". Comment item 3, 27 Dec: "A line that already has a core keeps its Core charge field in Edit Vendor Invoice, as today". The comment holds: it is newer, and answer 5 says outright that it replaces the PRD sentence.
2. **Not A Separate Vendor Invoice.** PRD S13-R49 sends every line back to Receive. Comment item 48: "Lines that Quick Receive created come off, also from the job, and other lines go back to Receive." The comment holds. When the action is blocked, the message shows in place of the button (PRD section 8); the comment and answer 77 only say it "is blocked" and "Staff see" the text, so section 8 still stands on that point.
3. **Rights to confirm a $0.00 cost.** First answer 63: "Confirming needs See Financial Data and Vendor and order management › Create & Edit at that location". Now: "Before the receipt is saved, confirming needs only See Financial Data." The later text and comment item 44 hold.
4. **Amber "Cost missing".** PRD S13-R70: "a line with a blank cost". Comment item 44: "Any other $0.00, on any line, holds the vendor invoice and shows the amber "Cost missing" outline [...]". The comment holds.
5. **Changing a saved number to a match.** First answer 65 spoke only of a corrected number on a held invoice. Comment item 47: "Changing a saved vendor invoice's number or vendor to a match, at this location or another one [...] is blocked". The comment holds.
6. **Buttons on a held duplicate.** PRD S13-R63 leaves out Confirm Location Share. Comment item 47 adds it. The comment holds.
7. **Freight credit.** First answer 55: "with a freight amount". Now: "Freight is its own row in the table, called Freight [...] Staff enter quantity 1 and can lower the price." The later text and comment item 43 hold.
8. **The leftover cent.** PRD S10-R6: "the first line in the receiving table's order". Comment item 41: "the part added first to the lowest PO, among the lines being received, not the top line on screen." The comment holds.
9. **Which lines are offered.** PRD S13-R9 names only open jobs. Comment item 22 limits New PO, Add Part on a PO and + Add Part under an empty PO to Approved lines, and Quick Receive to Approved and Complete lines. Tasks and the work order keep every line. The comment holds; it agrees with answers 8 and 19.

I found no page answer that disagrees with the comment on a point of this group.

## (b) Open questions

**NEW-4-1 (small, no test waits for it).** PO and Receiving, carrier invoice: when staff change Subtotal, does Tax change by itself?
- Example: carrier invoice, Subtotal $30.00, Tax $1.50 (5%), total $31.50. Staff type 40.00 in Subtotal.
- a. (our recommendation) Tax recalculates to $2.00 and the total reads $42.00. It fits answer 37, where Subtotal $0.00 "credits the full total with its tax".
- b. Tax stays $1.50 until staff change it, and the total reads $41.50. Then a Subtotal of $0.00 would have to be a special case.
- The draft PR-F5-4-35 types the tax, so it is right with either answer.

**Comment item 62** is a question to engineering (Milan): "We understand SV-14244 keeps an ordered part Awaiting when its line loses approval. Is that right?" Open. No test of this group depends on it.

The five report tests (PR-F5-4-07 to -11) do not wait for item 59: item 42 itself names the reports for freight. Item 59 is about cost columns.

Still held, reasons unchanged: PR-S11-24, PR-S11-25, PR-S13-115.

## (c) Seen in other groups' tests

- **Quick Receive opens with one blank row (item 37, answer 111):** PR-S6-72, PR-S6-73 and PR-A2-19 click "+ Add Part" first, which now adds a second row. Group 6 names PR-S6-71, PR-S6-74 and PR-S6-77 as well.
- **PR-S3-07 and PR-S3-08** (held on question 117) can be released: the line question opens on "Add", not on "Save & Close". Compare them with my PR-F5-4-38 and -39 before writing both.
- **PR-S5-65, PR-S5-66, PR-S7-09, PR-S15-10** look releasable by answer 35 (no move to an existing job).
- **PR-S9-55, PR-S9-56** depend on item 59 (Milan).
- **PR-S9-33, PR-S9-35, PR-S9-36** (group 5): answer 50 now adds "no message" for Internal and No Charge jobs; check that they say so.
- **PR-S17-01** (group 5) covers a QuickBooks company outside the US. My word search found no test that names a US company, where answer 10 says the bill is lower by the tax.
- **PR-S9-45** proves "no hold" at a QuickBooks shop with a money correction. A part number change there (answer 67) has no test of its own.
- **Button on the Tasks add-part row:** group 6 is right that answer 104 calls it "Save". My drafts PR-F5-4-41, -42, -46 and -49 use "Save" on the row, and "Add Part" only in the "Which line is this part for?" box, as S1-R48 says. PR-S1-122 and PR-S1-151 (group 1) still click "Add Part" on the row.

Two points group 6 raised on this group's tests, both already in the drafts:
- PR-S13-26: the tooltip is now checked on the "+ Vendor charge" link (answer 109).
- PR-S13-128 step 5: now carries the exact message of answer 112. "Create Invoice is refused" was not wrong, but it did not say what the tester sees. Group 2's new test for the same message should be compared with it.

Three tests group 3 raised, judged again against comment items 22 and 37; the drafts already had all of it, so their words did not change:
- PR-S13-80: has approved, Complete-line and waiting work orders, an authorized and an unauthorized part sale, and no "+ Add Part" step.
- PR-S13-14: Quick Receive opens with one part row; no "+ Add Part" step.
- PR-S13-01: "Destination" and "PO" are two separate columns.

I searched all 219 tests (the draft where there is one, else the live text) and the 49 new drafts for "+ Add Part", "empty" near Quick Receive and "under the description": none is left on Quick Receive or Receive Parts. "+ Add Part" stays only where it is the link on a work order or on Tasks.

## (d) Not possible by hand

- **A delete QuickBooks refuses after the check passed** ("QuickBooks couldn't delete this bill." with Retry; item 55, answer 124). QuickBooks must refuse between the check and the delete, and a tester cannot cause that. It is the same for a US and a Canadian company.
- **The Open API total** (answer 10): PR-S19-12 stays held.

## (e) Pictures to check or replace (kept on the tests; I compared the words, I did not open the pictures again)

- PR-S13-01, PR-S13-06: Receive Parts should show "Destination" and "PO" as two columns.
- PR-S13-14: answer 111 says the $0.00 in the Quick Receive design is only a placeholder.
- PR-S13-26: the discount hint belongs to the "+ Vendor charge" link, with no info icon.
- PR-S13-44: the held duplicate should show "Confirm Location Share".
- PR-S13-51, PR-S13-52, PR-S13-53: board 3.8 is older than item 48.
- Design board 4.6 (Needs Freight Review on the work order) "differs; follow this note" (answer 55).

## (f) Staging "before" records

None needed for the changed and new tests of this group.

Data that takes preparation: a location on Accounting Hub with a closed month for PR-F5-4-33 and PR-F5-4-48, and two locations on the same company books for PR-F5-4-24 to -30.
"Split work order" is written as a precondition in PR-F5-4-02 to -06, because no source I read gives its exact menu place on the new screens.

## (g) Reading coverage

| File | Lines | Read in full |
|---|---|---|
| fifth-list-2026-12-28/WORKER-BRIEF.md | 1-62 | yes |
| fifth-list-2026-12-28/cases-4.txt (219 tests) | 1-7221 | yes |
| prd-comments-2026-12-28/COMMENT-1105199142-2026-12-27.md | 1-180 | yes |
| prd-comments-2026-12-28/ANSWERS-CHANGED.md | 1-1074 | every "Now" text yes; the word-by-word "was / now" lines only where needed |
| sources/CONFLUENCE-943128585-v146-read-2026-12-21.md | 773-821, 841-943, 1251-1376 | these parts yes; the rest searched by requirement number, NOT read in full |
| cases-1, -2, -3, -5, -6.txt | searched by words for existing cover | NOT read in full |
| fifth-list-2026-12-28/out/NOTES-6.md | part (c) | part (c) only |
