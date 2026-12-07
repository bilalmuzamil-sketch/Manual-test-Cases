# Ship To: design questions for Chris Ward (draft B, 7 Dec 2026)

Draft by worker B for the coordinator, who merges it with `PO-QUESTIONS-DRAFT-A.md` on the suite's claude.ai question page
(`build/po-question-page/`) and runs skill 07 §6.0 on every question before anything is sent. Nothing here has been sent. Each question
compares the PRD (Confluence 1044676610, v21, 4 Dec 2026) with the design canvas (version 1796614122-dde8, read 7 Dec 2026). Check run
before keeping each one: not answered by the PRD, the tickets, the design's own notes or an earlier answer for Ship To; testable; one owner.

## Q-B1. Ship To: printed Ship To block, city line with the postal code

**Where:** the Ship To block on printed invoices, estimates and part sale invoices (modern and legacy), and the estimate on the work
order's Finance tab. Design pictures: page 8 "Printed documents" (Modern invoice, Legacy invoice, Modern estimate, Legacy estimate, Modern
part sale invoice) and page 5 "A tax changed by hand stays".

**What we see.** The PRD (S11-R2) says the block prints "City, State/Province ZIP/Postal" as one of its lines. In the design pictures the
city line is longer than the block, and it breaks inside the postal code: "Kelowna, British Columbia V1X" on one line and "7K5" on the
next (also "Vancouver, British Columbia V6B" / "1A1"). Where the block is wider (credit memos, batch invoice) the line stays whole.

**Why it matters.** A tester comparing a printout with the design cannot tell whether a split postal code is correct or a fault.

**Question.** When the city line does not fit the block's width, what should print?
- (a) The postal code always stays whole and together with the province (the line wraps before the province or the postal code instead).
- (b) The line may wrap anywhere, including inside the postal code, as drawn.

**What each answer means for the tests.** (a): the PRD-following cases stay as written and the held design-version case is removed.
(b): the held case is released and the PRD-following cases change their expected line.

Held cases: ST-D-76 (design version). PRD-following cases: ST-D-58, ST-D-60, ST-D-61, ST-D-66.

## Q-B2. Ship To: the default Ship To line on the customer page

**Where:** the customer page's left card, when the customer has a default Ship To. Design picture: page 2 "Customer page" (After) and
page 11 "Add Address and the customer card" (dark mode).

**What we see.** The PRD (S2-R1) says the card shows "Ship To" "with the address on one line: name · street [Address 2] · city,
State/Province ZIP/Postal". In the design the address is one run of text joined by " · ", but the card is narrow, so it runs over three
lines ("Penticton job site · 2150 Dartmouth" / "Drive · Penticton, British Columbia" / "V2A 7W6 Change").

**Why it matters.** A tester reading "on one line" would fail the drawn layout.

**Question.** What does "on one line" mean here?
- (a) One joined run of text in that order, which wraps inside the card when it is long (as drawn).
- (b) A single line: a long address is shortened with "…" (with the full address shown some other way).

**What each answer means for the tests.** (a): the held design-version case is released and the PRD-following case is confirmed (it
already checks only the order and the joining). (b): the held case is removed and a case for the shortened line is written.

Held cases: ST-D-77 (design version). PRD-following case: ST-D-01.
