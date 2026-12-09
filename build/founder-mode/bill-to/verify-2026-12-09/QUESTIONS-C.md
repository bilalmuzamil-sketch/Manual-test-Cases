# Bill To: PO questions from worker C (design, 9 Dec 2026)

Two real questions. Each was checked first against PRD v27, the Jira stories, the tech plan rev 4, Chris Ward's sheet answers of 2 Dec
and 8 Dec, the Slack answers of 8 Dec, the withdrawn-question records of 1 Dec and the design library. None of those settles it.
Format: the Bill To sheet's own (topic, options with our suggestion first, what we know today, where we found it). Neither question holds
a case: the cases keep what they test today until Chris answers.

Checked and NOT raised (a source settles them, so no question is needed):
- The payer's Invoices tab heading: the current design pictures read "Service For", but PRD v27 S10-R6 ("a "Customer" column naming
  the customer the work was for") and the board's own caption ("header "Customer" ... Renamed from "Service For" in Fabian's review")
  agree on "Customer". Cases follow them (10005401, 10005431 get a note). FYI for Chris only: the page 5 pictures need retaking.
- "Open Payments" / "Close" in title case in the pictures: PRD v27 S11-R6 says capitals; question 18 was withdrawn on 1 Dec 2026 as
  answered by the PRD. Cases keep capitals (10005405, 10005406, 10005408 get a note).
- The M7 window picture (old words, "Open Deposits"): replaced by PRD v26/v27 M7 after Chris's Slack answer of 8 Dec.
- The old "SERVICE FOR" strip still visible on the page 3 Finance picture: design page 4 says that layout was replaced; PRD v27 S8.

---

## Question A. Bill To: where the Bill To tooltips appear

**Topic:** the tooltip that shows when you hover a locked Bill To (the lock reason), and the new tooltip that shows a long Bill To name in
full (PRD v22, S3-R10).

**Options (our suggestion first):**
- (a) The app's standard tooltip: right next to the Bill To field, with a small arrow pointing at it, as the design library describes.
- (b) As the design's pictures show: a box directly under the customer card that starts at the left edge of the browser window, with no
  arrow.
- (c) Something else (please say).

**What we know today:**
- The design library the boards are built from (Shopview Design System, components.css, "TOOLTIP"): "a tooltip above the trigger carries
  an arrow on its bottom edge", and its tooltips are placed above, below, left or right of the thing they explain. On 12 Nov 2026 we took
  this rule as the answer for the lock tooltip and withdrew our earlier question about it; our test expects (a).
- The design's newest picture of a Bill To tooltip, "Long name, hover" (page 2, added 2 Dec 2026), draws the full-name tooltip starting at
  the very left edge of the window with no arrow, as the older lock-tooltip pictures on page 3 do ("Hover", invoiced and deposit). The
  deposit one is a single long line at the bottom left of the window.
- PRD v27 says what the tooltips say (S3-R10, S5-R1, S5-R4), not where they appear.

**Where we found it:** design "Bill To design" (https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd), page 2 "Long Bill To names" -
"Long name, hover"; page 3 "Invoiced" and "Deposit held" - "Hover"; design library components.css (TOOLTIP section). Cases: 10005419
(expects (a)); 10005522, 10005380, 10005382 (check the words only).

**Our recommendation: (a).** It is the app's standard tooltip, it is what our case already checks, and a box anchored to the window's
edge can sit over other cards on wider screens. If Chris picks (b), 10005419 is changed to the drawn place and released the same day.

---

## Question B. Bill To: does the "province and postal code on one line" rule also cover the shop's own address at the top?

**Topic:** the shop's own address printed at the top left of every modern invoice and estimate.

**Options (our suggestion first):**
- (a) No. The rule covers the address-row blocks only (Customer, Bill To, Remit Payment To); the shop's own address at the top stays
  exactly as today.
- (b) Yes. The shop's own address also keeps the province and the postal code together on one line (for example "Calgary, Alberta
  T2C 4M5" instead of "Calgary, Alberta" with "T2C 4M5" on the next line), on every document.
- (c) Something else (please say).

**What we know today:**
- PRD v27 S8-R3a: "In every address block, on both designs, the province or state and the postal or ZIP code stay together on one line;
  a long address wraps before them, never inside them." S8-R1 names the blocks of the address row: "Customer, Bill To, Ship To, Remit
  Payment To". S8-N1: a self-billed document's address row stays "exactly as today", and the release-day list does not mention the shop's
  address.
- The design's note under "Province and postal code never split" (page 4, 2 Dec 2026): "The same rule covers Remit Payment To, the shop
  address, estimates, part sales and batch."
- Every modern picture on page 4, including the 2 Dec "Province and postal code never split" one, prints the shop's address as
  "Calgary, Alberta" and then "T2C 4M5" on the next line, as production does today.

**Where we found it:** design page 4, row "Province and postal code never split", picture "This build Modern"
(after-p4-modern-postal-together.png) and its caption; PRD v27 Story 8 (SV-12310). Cases: 10005478, 10005479, 10005524, 10005525 and the
new drafts NEW-D-88, NEW-D-89, NEW-D-90 (none checks the shop's own address today).

**Our recommendation: (a).** It matches the PRD's list of address-row blocks and its promise that a self-billed document looks exactly as
today, and it matches every design picture. If Chris picks (b), we add one case for the shop's address on the modern design.
