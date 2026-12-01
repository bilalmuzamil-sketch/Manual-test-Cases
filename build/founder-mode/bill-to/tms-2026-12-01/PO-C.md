# Bill To: new questions for Chris Ward from batch C (design), 1 Dec 2026 — DRAFT, NOT SENT

Format: the existing sheet https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (Rule 131): new rows at the
bottom, numbered on, a colour not used there before, added to the colour guide with the date. The number below assumes questions 18 and 19
(already drafted in `currency-2026-12-01/PO-QUESTIONS-DRAFT-2026-12-01.md`) go first; renumber if batch A or B adds rows before it.
Sent last (Rule 66), after the QA lead has seen it.

Checked first against every open question (1-7, 9, 10, 12, 13, 16, 17 in the sheet; 18 and 19 drafted) and the tech-plan digest's open
items (rows 2, 9, 38, 39): none covers it. Skill 07 §6.0 checks: (a) the PRD has no sentence that settles it; (b) our suggestion has no
backing sentence in PRD v21; (c) no other source speaks (tech plan L720/L744 is silent on line breaks; the design's own render does the
opposite of the live case); (d) the design library has no line-break rule; (e) a tester can judge it by eye on the PDF; (f) Chris owns
Story 8; (g) it is about behaviour on the page, not wording; (h) not a duplicate, and it decides the verdict of a live case.

## 20 — Bill To: a postal code split across two lines on the invoice

- **Topic:** Bill To: can a postal or ZIP code break across two lines in the address blocks of an invoice?
- **Question:** On an invoice billed to someone else, an address that is too long for its block wraps onto the next line. Can the wrap fall
  inside the postal code, so that its two halves sit on two lines (for example "New Melissa, Manitoba, A9Y" then "5A4")?
  (a) No: the province or state and the postal or ZIP code always stay together on one line, in every block, on modern and legacy.
  (b) Yes: a split postal code is acceptable, as the design's legacy picture shows.
  (c) Something else (please say).
  **Our suggestion: (a)**, because a split postal code is easy to misread by the payer's clerk, and the earlier version of this rule said so.
- **What we know:** The PRD (version 21, Story 8) says the Customer block prints the address "line by line in the same format as the Bill To
  block" but says nothing about where a long line may break. The PRD as we read it on 14 Nov 2026 said "The province or state and the postal code never split
  across two lines" (that sentence belonged to the "Service For" band, which was removed by version 21). The design's legacy invoice picture
  (reshot 25 Nov) prints the Bill To block's last line as "New Melissa, Manitoba, A9Y" and then "5A4" on its own line. One of the current
  test cases expects the postal code never to split, but no current document says so.
- **Where we found it:** PRD Story 8 (SV-12310), S8-R3 (v21) and the removed band sentence S8-R2 (our 14 Nov 2026 copy); design
  https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd, page 4 "Address blocks on invoices and estimates", legacy pictures "Invoice billed to
  someone else, Remit To set" and "… no Remit To set" (INV-S2-19339).
- **Cases that wait on it:** live case 10001762 (https://tms.shopview.com/cases/10001762), its "postal code … not split" result (batch B
  decides whether to hold that line meanwhile). No batch C case asserts either answer.

## Recommendations to the QA lead (no new sheet row)

1. **Withdraw question 16** ("Service For" column when Open only is switched). The tech plan now answers it: "`has_service_customer_rows`
   (ignores search, follows Open only)" (tech plan §5 and Phase 5, rev 4; digest row 58). The PRD is silent on Open only, so under Rule 57
   (ruling of 12 Aug 2026: a technical design that speaks where the PRD is silent is a proper source) the case can follow the tech plan:
   the Customer column goes when Open only hides the only invoice billed for someone else. Held case DC-H16 is written that way and can be
   released when you agree. Note: our sheet suggestion for question 16 was the opposite (a), so withdrawing it also withdraws that suggestion.
2. **Withdraw question 17** (Bill To column on the asset tab after filtering). The tech plan answers it: "`has_bill_to_rows` computed over
   the whole filtered list server-side" (§3 D9) and "`hasBillToRows(criteria)`" (Phase 7). PRD v21 S14-R6 says "any work order in the
   list, not only those loaded so far" and does not contradict it. Held case DC-H17 follows the tech plan (the column goes when the filter
   leaves only self-billed rows); live case 10001742 step 6 expects headings to stay put after Imported is added, which may then fail.
   Our earlier sheet suggestion (a) is withdrawn with it.
3. **Add one line to draft question 18** before it is sent (the digest suggests it too): "The PRD's own section 8 opens with 'Buttons and
   column headers are listed as they render (Title Case).' — so the PRD itself reads both ways." This is not a new question.

Recommended answer order for the QA lead: send 18, 19 and 20 together; withdraw 16 and 17 in the same edit (Rule 131 as amended 13 Nov 2026:
copy the rows into the repo first, then delete them; the other questions keep their numbers).
