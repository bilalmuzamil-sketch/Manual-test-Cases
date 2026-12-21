# PO and Receiving — new design questions for Ammar Mughamis (full PRD re-read, 21 Dec 2026)

**Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) · **For:** Ammar Mughamis (PO) · **PRD:** Confluence 943128585 v146 ("Draft v1.3", 20 Dec 2026) · **Design:** claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 · **Status: not sent.** The coordinator adds them at the bottom of the claude.ai question page, numbered on from 147 (Rule 131).

The QA lead ordered a full PRD re-read for the design cases on 21 Dec 2026. Reading all of PRD v146 against the 84 design cases found three places where the design and the PRD differ that had no question yet. They are numbered 148 to 150. Each one gives what the design shows, what the PRD says, why it matters to a tester, the choices, and our recommendation (first). For each, the case that follows the PRD runs now, and a held "design version" case waits for your answer (Rule 130).

**One change to an existing question (for the coordinator):** design case PR-D-78 is now the held design version of **question 75** (how a freight credit is entered and where Needs Freight Review and Mark Reviewed show on the work order). Add PR-D-78 to question 75's "Held cases" line. The wording of question 75 does not change.

**Another worker's case affected by question 150:** PR-S6-69 (Story 6, "What Quick Receive opens with") expects "there are no part lines" when Quick Receive opens. The coordinator should hold it on question 150 too, or leave it running if the PO's earlier answer settles it.

---

## Question 148 — Receive Parts: link name "+ Vendor charge" or "+ Add Vendor Charge", and where the discount hint shows

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R6 (also S6-R19, S6-R37)
- **Held cases:** PR-D-85

**The design shows:** Board 3.3 and the master Receive Parts show a link "+ Add Vendor Charge", styled like "+ Add Freight", with an info icon beside it that says a discount is a negative amount.

**The PRD says:** S13-R6: "staff with financial access see Tax and + Vendor charge as soon as Receive Parts opens. + Vendor charge adds a row with a name and an amount … the tooltip on + Vendor charge reads "To enter a discount, type a negative amount."". So the PRD's link is "+ Vendor charge" and the hint is the link's own tooltip.

**Why it matters to a tester:** A tester checks the link's words and points at it for the hint. "+ Vendor charge" with a tooltip on the link and "+ Add Vendor Charge" with an info icon cannot both pass. Until you choose, the design version case is held. The case that follows the PRD (PR-D-37) runs meanwhile.

**Choices:**

- a) Follow the PRD: the link reads "+ Vendor charge" and its own tooltip reads "To enter a discount, type a negative amount."
- b) Follow the design: "+ Add Vendor Charge" with an info icon beside it. Please give the icon's exact words, and update S13-R6.
- c) The design's label with the PRD's tooltip on the link (no info icon).

**Our recommendation: (a).** S13-R6 gives the exact label and tooltip words. A design that does not match it needs a PRD change, and the PRD is newer (v1.3, 20 Dec). Note: "+ Add Freight" and "+ Add Part" use "Add", so if you prefer the same pattern for all three links, choose (c) and change S13-R6's label.

---

## Question 149 — Vendor invoice page: colour of Create Return and Create Credit, and whether they also show on the history page

- **Feature squad:** PO and Receiving
- **PRD ids:** S7-R19 (also S7-R8, S15-R19)
- **Held cases:** PR-D-86

**The design shows:** On board 16.9 (the vendor invoice page), "Create Return" and "Create Credit" are white buttons with a grey border and dark grey text, at the top right, left of the blue "Edit Vendor Invoice". This is the design's standard secondary button, the same as "Cancel". On board 14.4 the same two white buttons also show on the vendor invoice's **history** page, beside "Search".

**The PRD says:** S7-R19: "Create Return and Create Credit are buttons on the page of an original vendor invoice with part lines, except a carrier invoice. They are grey and sit at the top right, beside the blue Edit Vendor Invoice (S13-R16)." S15-R19 describes the history page as "Who, Event, Date and Time columns, in that order, and Search", with no buttons.

**Why it matters to a tester:** A tester checks the button colour. A white button with a grey border can be read as "grey" or as "not grey", so the tester may pass or fail the same screen. The tester also needs to know whether the buttons on the history page are a defect. Until you choose, the design version case is held. The case that follows the PRD (PR-D-50) runs meanwhile.

**Choices:**

- a) "Grey" means the standard secondary button as drawn: white, with a grey border and dark grey text. The buttons show on the vendor invoice page only, not on the history page.
- b) Solid grey buttons (grey fill), on the vendor invoice page only.
- c) As the design draws: white secondary buttons on the vendor invoice page **and** on the history page.

**Our recommendation: (a).** It matches the design's standard secondary button and S7-R19's placement. Keeping the buttons off the history page also matches S15-R19, which lists only the columns and Search. If you choose (a), please change "grey" in S7-R19 to "secondary (white)" so testers read it one way.

---

## Question 150 — Quick Receive: does it open with one blank part row, or with no part row until "+ Add Part"?

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R43, S6-R44
- **Held cases:** PR-D-87 (also affects PR-S6-69, see the note at the top)

**The design shows:** Boards 20.2 and 20.11 show Quick Receive opening with one blank part row already in place: empty Part Number and Description, Destination "Inventory", Cost and Sell Price $0.00, Qty 1, Total $0.00. The row is there before "+ Add Part" is clicked.

**The PRD says:** S6-R43: "Quick Receive opens an empty receive window like Receive Parts, with Vendor …, Vendor Invoice # and Invoice Date, which defaults to today. Quick Receive opens with the cursor in Vendor." S6-R44: "+ Add Part puts the cursor in the new line's Part Number". The PRD does not say whether "empty" includes one blank row.

**Why it matters to a tester:** A tester counts the part rows when the window opens and after "+ Add Part" is clicked. With a blank starting row, the first "+ Add Part" makes two rows. Without one, it makes the first row. One story case already expects no rows. Until you choose, the design version case is held. The design case that follows the PRD (PR-D-41) checks only what both readings share.

**Choices:**

- a) No part row until "+ Add Part" is clicked ("empty" means no lines).
- b) One blank part row is ready when the window opens, as the design draws (Destination "Inventory", Qty 1).

**Our recommendation: (b).** A blank row saves a click on every Quick Receive, and the cursor still starts in Vendor as S6-R43 asks. Please add one sentence to S6-R43 either way, so the story case and the design case can follow the same words.
