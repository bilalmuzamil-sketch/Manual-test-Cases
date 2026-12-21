# PO questions — W4 (Stories 9, 10, 11)

For: **Ammar Mughamis (PO)** · Feature squad: **PO and Receiving** · Feature: Fast, Flexible Purchase Orders and Receiving ·
PRD Confluence 943128585 v146 (Draft v1.3, 20 Dec 2026) · drafted 12/21/2026.
Format chosen by the QA lead for this suite: the claude.ai question page (the coordinator moves these rows there).
Every question below is answerable on its own; each names the draft keys it holds.

---

### W4-Q1 · Story 9 — Price on receipt once Tiered Pricing is out
**What is unclear.** S9-R1 says a new cost keeps the line's own margin "as today", and the §8 notice "Updating the cost also updates
the sell price to keep the margin." is "unchanged until Tiered Pricing is released". S9-R2 says "Until Tiered Pricing is released, a price
typed before the part had a cost keeps its price when its first cost arrives, as today." S9-R20 lists the Manual, Fixed Sell Price,
Fixed Line Total and Fixed Labor rules "as today". The development code we were given to compare with already prices the Tiered Pricing
way: a first cost prices the part by tier even over a typed price, and the notice reads "Updating the cost also updates the sell price."
**Why it matters to a tester.** Whether these checks expect a margin price ($60.00 / $90.00 received at $66.00 → $99.00), a matrix price
at first cost, a kept typed price and the "…to keep the margin." notice depends on whether this feature ships before or after Tiered
Pricing. A tester cannot tell which on the day.
**Answers.** (a) This feature ships first: test the margin, matrix and kept-typed-price rules and the "…to keep the margin." notice as written.
(b) Tiered Pricing ships first or together: these rules follow Tiered Pricing, and the cases are rewritten or removed.
(c) Something else (please say which rules stay).
**Held drafts.** PR-S9-01, PR-S9-02, PR-S9-03, PR-S9-04, PR-S9-05, PR-S9-06, PR-S9-07, PR-S9-08, PR-S9-09, PR-S9-10, PR-S9-11,
PR-S9-12, PR-S9-30, PR-S9-34, PR-S9-60.
**Recommended: (b) or a release date.** The code in development already behaves the Tiered Pricing way, so the safest expectation is the
one that matches the release order; a date lets us release the held cases the same day.

### W4-Q2 · Story 10 — Rounding of freight shares when more than one cent is left
**What is unclear.** S10-R6: "If the split leaves a cent over or short, the first line in the receiving table's order (the order parts
were added) takes it." The PRD does not say how each line's base share is rounded. $20.00 over three lines gives $6.666…: rounding to the
nearest cent gives $6.67 × 3 = $20.01 (one cent over, so $6.66, $6.67, $6.67), while rounding down gives $6.66 × 3 = $19.98 (two cents
short, so $6.68, $6.66, $6.66). $1.00 over six lines leaves two or four cents either way, more than "a cent".
**Why it matters to a tester.** The tester must judge each share to the cent (S10-R7: shares add up to the freight cost).
**Answers.** (a) Round each share to the nearest cent; the first line takes whatever is left over or short, even if more than a cent.
(b) Round each share down; the first line takes the rest. (c) Spread leftover cents one at a time from the first line down.
**Held drafts.** PR-S10-13, PR-S10-15.
**Recommended: (c).** It never moves more than one cent onto one line, keeps every share within a cent of the others, and matches the
"a cent" wording; $20.00 ÷ 3 would read $6.67, $6.67, $6.66.

### W4-Q3 · Story 11 — A job whose freight share is $0.00
**What is unclear.** S11-R20: saving with Charge freight to customers ticked "adds a Freight line to each covered, editable work order or
part sale. The line equals the sum of that job's line shares". S11-R25 refuses a Freight amount of $0.00 or less in Edit Freight.
With $0.01 over three jobs, two jobs have a $0.00 share.
**Why it matters to a tester.** It is unclear whether those jobs get a $0.00 Freight line (which Edit Freight could never save) or none.
**Answers.** (a) No Freight line when the job's share is $0.00. (b) A $0.00 Freight line is added.
**Held drafts.** PR-S11-09.
**Recommended: (a).** A $0.00 line charges nothing and could not be edited back to $0.00 under S11-R25.

### W4-Q4 · Story 10 — "The receiving table's order" when Receive opens from Tasks (not blocking)
**What is unclear.** S10-R6 gives the extra cent to "the first line in the receiving table's order (the order parts were added)". From
Tasks › Receive, lines from several POs and work orders appear together; "added" could mean added to the PO, to the work order, or ticked.
**Why it matters to a tester.** A tester must know which line takes the cent. Our cases open Receive from one PO so both readings agree.
**Answers.** (a) The order the parts were added to their PO, across POs by PO number. (b) The order shown on screen in Receive Parts.
**Held drafts.** None (cases written so both readings agree).
**Recommended: (b).** The tester can see it on the screen they are checking.

### W4-Q5 · Story 10 — Cancel or X on a reopened Add freight box
**What is unclear.** S10-R1: "+ Add Freight reopens the box with the amount entered, and Cancel or X removes it. A receipt that already
has freight opens with it shown." It does not say whether Cancel removes the freight already added or only throws away the edit, nor which
screen counts as reopening a receipt that already has freight (Continue Receiving, Edit Vendor Invoice).
**Why it matters to a tester.** Two opposite results: the Freight row disappears, or stays at the earlier amount.
**Answers.** (a) Cancel or X removes the freight from the receipt. (b) Cancel or X closes the box and keeps the freight added before.
And for the second part: (c) Continue Receiving shows the saved freight; (d) only Edit Vendor Invoice shows it.
**Held drafts.** PR-S10-05, PR-S10-07.
**Recommended: (b) and (c).** Cancel normally means "don't change anything"; Delete line already exists for removal elsewhere.

### W4-Q6 · Story 10 — A carrier invoice saved from Receive Parts when the parts receipt is cancelled
**What is unclear.** S10-R3: "Save Carrier Invoice and Cancel both return staff to the same open parts receipt with all entries intact."
It does not say whether a carrier invoice already saved stays when staff then cancel the parts receipt.
**Why it matters to a tester.** The tester must judge whether a carrier payable exists after Cancel.
**Answers.** (a) The carrier invoice stays; it is its own vendor invoice. (b) It is removed with the cancelled receipt.
**Held drafts.** PR-S10-39.
**Recommended: (a).** S10-R4 says a carrier invoice is not linked to the receipt, and it was already saved.

### W4-Q7 · Story 11 — Jobs that cannot take freight for a reason other than being invoiced
**What is unclear.** S11-R20 adds a Freight line to each "covered, editable" job and shows "Freight not added to [job]: it’s invoiced."
for one that can't be edited. A Complete work order that is not invoiced, or a closed one, may also not be editable.
**Why it matters to a tester.** It is unclear whether those jobs get the line, and which message shows if not.
**Answers.** (a) Only invoiced or paid jobs are skipped; a Complete one gets the line. (b) Any job that can't be edited is skipped with the
same message. (c) Skipped with a different message (please give it).
**Held drafts.** PR-S11-07.
**Recommended: (a).** It matches the only message the PRD gives.

### W4-Q8 · Story 10 / 11 — Charge freight to customers when "Don't split" is chosen
**What is unclear.** S10-R1 lists the box as "Vendor Freight Amount, Split evenly or Don't split, and Charge freight to customers". S11-R1
shows the checkbox "when staff … split a positive Vendor Freight Amount evenly".
**Why it matters to a tester.** With Don't split the checkbox could be hidden, shown disabled, or unticked automatically.
**Answers.** (a) Hidden. (b) Shown but disabled. (c) Shown and usable (then where does the charge go?).
**Held drafts.** PR-S10-09.
**Recommended: (a).** S11-R20 charges the sum of the line shares, and Don't split gives no shares.

### W4-Q9 · Story 11 — Tax on a part sale's Freight line
**What is unclear.** S11-R21 gives the Freight line a Taxable setting "taxed at the work order's rate"; S11-R24 says the part sale total
includes the Freight line but does not mention tax.
**Why it matters to a tester.** The part sale total differs by the tax on the freight.
**Answers.** (a) Taxable by default at the part sale's tax rate, with Edit Freight's Taxable box. (b) Never taxed on a part sale.
**Held drafts.** PR-S11-30.
**Recommended: (a).** It keeps one rule for both kinds of job, and Edit Freight already offers Taxable on the part sale (S11-R25).

### W4-Q10 · Story 9 — Which reports and screens show Cost Pending and leave freight out
**What is unclear.** S9-R8, S9-R14 and S9-E4 say "existing affected cost/profit reports" show Cost Pending; S9-R3 says "Job cost, part cost
and margin reports include no vendor freight" and S11-R21 says reports count the Freight line "where they count fees today". No report is named.
**Why it matters to a tester.** A tester needs the report names to open and the column where Cost Pending appears.
**Answers.** Please list the reports and screens (and the column names) in scope.
**Held drafts.** PR-S9-55, PR-S9-56.
**Recommended:** a list of report names; we write one case per named report with the $200.00 revenue / $120.00 cost example.

### W4-Q11 · Story 9 — Avg Cost when a missing cost is entered and older stock is on hand
**What is unclear.** S9-R32: "Stock received with a blank cost goes into Avg Cost at $0.00, as today. When the cost is entered, the Avg Cost
of units still in stock is recalculated, and units already used keep $0.00." With 6 on hand at $8.00 plus 4 received blank (Avg Cost $4.80),
entering $10.00 later could give $8.80 ((6 × $8.00 + 4 × $10.00) ÷ 10) or another figure once some of the 10 were used.
**Why it matters to a tester.** The expected Avg Cost must be exact to the cent.
**Answers.** (a) Avg Cost is worked out again as if the blank units had been received at the entered cost, counting only units still in
stock. (b) Another method (please give a worked example).
**Held drafts.** PR-S9-21.
**Recommended: (a).** It matches "units still in stock are recalculated"; with nothing used, $8.80.

### W4-Q12 · Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show
**What is unclear.** S11-R20: "a vendor credit for freight takes the credited amount off it". S11-R17 shows Needs Freight Review "on the
supplier credit on Returns › Credits and on the original vendor invoice's page" and gives Mark Reviewed to staff who can edit the job,
but neither says how a freight-only credit is entered, nor where on the work order the flag and Mark Reviewed are.
**Why it matters to a tester.** The setup step and the button to click cannot be written without it.
**Answers.** (a) Create Credit on the vendor invoice with a freight amount; Mark Reviewed sits on the work order's flag. (b) Other (please say).
**Held drafts.** PR-S11-08, PR-S11-41, PR-S11-42.
**Recommended: (a),** matching design board 4.6, once confirmed in the PRD.

### W4-Q13 · Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking)
**What is unclear.** S9-R25: "A new receipt that matches more than one of them is added to the most recent one that can still take parts".
"Most recent" could be the invoice date or the date it was saved.
**Why it matters to a tester.** Two invoices with the later invoice date saved first would give different answers.
**Answers.** (a) Latest invoice date. (b) Latest saved.
**Held drafts.** None (PR-S9-53 is written so both readings agree).
**Recommended: (b).** It is what staff last worked on and can't tie.

### W4-Q14 · Story 9 / 11 — A no-charge line's freight share on a billable work order
**What is unclear.** S9-R21: "S9-R1, S9-R2 and Story 11's customer freight don't apply to … a no-charge line on a billable work order".
S11-R20: the Freight line "equals the sum of that job's line shares".
**Why it matters to a tester.** With $20.00 over a billable line and a no-charge line, the Freight line could read $10.00 or $20.00.
**Answers.** (a) $10.00: the no-charge line's share is left out. (b) $20.00: all the job's shares count.
**Held drafts.** PR-S9-36.
**Recommended: (a).** It is the plain reading of S9-R21.
