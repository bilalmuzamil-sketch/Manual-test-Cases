# PO and Receiving — design questions for Ammar Mughamis (W9 draft, 21 Dec 2026)

Feature squad: **PO and Receiving** (Fast, Flexible Purchase Orders and Receiving, epic SV-13714).
Compared: the design (claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 (driven 21 Dec 2026)) with the PRD (Confluence 943128585 v146, Draft v1.3, 20 Dec 2026 (PO Ammar Mughamis)).

Each question says what the design shows, what the PRD says, the choices, and our recommendation (first). Nothing here says either side is wrong; we only need one answer so the test cases can follow it. Until you answer, a "design version" test case for each question is held.

**Status: DRAFT — not sent.** To be added to this feature's claude.ai question page by the coordinator.

## W9-Q1 — Failure messages: words "Try again." or a Try Again button

**The design shows:** About 13 failure messages in the design end with the words "Try again." inside the message text, for example "The receipt could not be saved. Your entries are kept. Try again.", "Couldn't save. Try again or keep editing.", "The PO number could not be reserved. Try again." and "The PO could not be emailed. Try again." (the PO email message on board 9.2 also shows a "Try Again" button).

**The PRD says:** Since v0.81 the PRD's messages stop before those words and offer a Try Again button instead, for example "The receipt could not be saved. Your entries are kept." (receipt), "Couldn't save." (Tasks row), "The purchase order could not be saved. Your entries are kept.", "The PO number could not be reserved.", "The PO could not be emailed.", "The change could not be saved. Your entries are kept.", "The carrier invoice could not be saved. Your entries are kept.", "The correction could not be saved. Your entries are kept.", "The correction could not be confirmed.", "The correction could not be discarded.", "The vendor invoice could not be deleted." and "QuickBooks couldn't be reached. Nothing was changed."

**Choices:**

- A. Follow the PRD: the message text stops before "Try again." and a Try Again button retries. ← recommended
- B. Follow the design: keep "Try again." at the end of the text.
- C. Both: keep the words and add the button.

**Our recommendation: A.** The PRD changed this on purpose in v0.81 and is newer than the design text; a button is also easier to act on than a sentence.

**Test cases waiting on this answer:** PR-D-60

## W9-Q2 — Part number already used: the short message under the part number box

**The design shows:** On Tasks › Add Part with destination Inventory, and on the Inventory Add Part, the design shows "This part number already exists." (no number, no location).

**The PRD says:** The PRD's message for that case is "[part number] already exists at this location." (Tasks Add Part, and the alternate-number check). On the Part Numbers window (board 12.5) the design and PRD already agree on "This part number already exists." with the tooltip "Already used by: [part]."

**Choices:**

- A. Follow the PRD: "[part number] already exists at this location." on Tasks and Inventory Add Part; the Part Numbers window keeps "This part number already exists." ← recommended
- B. Follow the design: "This part number already exists." everywhere.

**Our recommendation: A.** Naming the number and the location tells the user which part clashes and where, and the PRD keeps the two places deliberately different.

**Test cases waiting on this answer:** PR-D-61

## W9-Q3 — Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip

**The design shows:** Board 17.5 and the Vendor Invoices Status tooltip say "Location shares above the printed total".

**The PRD says:** The PRD lists the tooltip reasons word for word, and this one is "Over the printed total".

**Choices:**

- A. Follow the PRD: "Over the printed total". ← recommended
- B. Follow the design: "Location shares above the printed total".

**Our recommendation: A.** The PRD gives the tooltip words as an exact list, and the shorter wording matches the other reasons in that list.

**Test cases waiting on this answer:** PR-D-62

## W9-Q4 — Tasks Group By chip text while Work Order is chosen

**The design shows:** The chip reads only "Group By" while Work Order is chosen; it reads "Group By: Vendor" when Vendor is chosen.

**The PRD says:** The chip reads "Group By: Work Order" or "Group By: Vendor".

**Choices:**

- A. Follow the PRD: "Group By: Work Order" when Work Order is chosen. ← recommended
- B. Follow the design: only "Group By" while Work Order is chosen.

**Our recommendation: A.** Showing the current choice in both states tells the user how Tasks is grouped without opening the menu.

**Test cases waiting on this answer:** PR-D-63

## W9-Q5 — Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

**The design shows:** Board 1.36 shows the title "You have unsaved changes on 2 lines" (no full stop) with the subtitle "Save them to update the work orders, or keep editing." The caption says it shows when the user leaves Tasks or switches tabs. No board draws the case where some lines are not finished.

**The PRD says:** The PRD also covers choosing Receive with unsaved lines, and has a second state: "[N] lines need finishing before they can be saved. Finish them or keep editing." It does not have the subtitle.

**Choices:**

- C. PRD states and triggers, plus the design's subtitle. ← recommended
- A. Follow the PRD: add the "lines need finishing" state, show the window also on Receive, and drop the subtitle.
- B. Follow the design as drawn.

**Our recommendation: C.** The PRD's extra state and trigger stop users losing edits; the subtitle is harmless help text if you want it. Please also confirm the title's full stop.

**Test cases waiting on this answer:** PR-D-64

## W9-Q6 — PRD messages and labels that no board shows

**The design shows:** No board or code in the design shows these PRD texts: "Vendor invoice information could not be loaded."; the tooltip "Parts can't be added to an invoiced or paid work order or part sale."; the button "Save to Saved Invoice (N)" (continuing a saved vendor invoice); the line "$340 of $500 already recorded" (location shares of a printed total); and, in the order details window opened from Tasks, the line "Phoned in at 09:00, recorded 12:14 by Dana Wells" (the PO history shows "Ordered with Napa: phoned in at 12:30, recorded 12:40 (Dana Wells)" instead).

**The PRD says:** The PRD has each of these texts.

**Choices:**

- A. Keep them as the PRD says; the design adds where they show. ← recommended
- B. Drop some from the PRD; please say which.

**Our recommendation: A.** Each covers a real state (a load failure, a blocked action, a continued receipt, a split invoice, a phoned-in order); the cases follow the PRD and only the drawing is missing.

**Test cases waiting on this answer:** none held (cases follow the PRD; the answer only adds or removes checks)

## W9-Q7 — Bulk receive page: a vendor invoice number that was already saved

**The design shows:** Board 9.4 and caption 9.5 show the bulk receive page blocking a vendor invoice number that is already saved ("blocked").

**The PRD says:** The PRD says the bulk receive page, like Receive Parts and Quick Receive, asks "Add to vendor invoice [number]?" and lets the user add the parts to the saved vendor invoice (when it can still take parts).

**Choices:**

- A. Follow the PRD: ask "Add to vendor invoice [number]?" on the bulk receive page too. ← recommended
- B. Follow the design: block the number on the bulk receive page.

**Our recommendation: A.** It keeps all receive screens consistent, so the same supplier document is handled the same way everywhere.

**Test cases waiting on this answer:** PR-D-65

## W9-Q8 — Receive Parts: choosing another vendor after typing

**The design shows:** Board 5.8 shows the Vendor being changed while the typed entries stay, with no confirmation (the master prototype does show a confirmation).

**The PRD says:** The PRD asks first: "Change vendor? What you entered for [vendor] will be cleared." with Cancel.

**Choices:**

- A. Follow the PRD: confirm, then clear the entries. ← recommended
- B. Follow board 5.8: switch with no confirmation and keep the entries.

**Our recommendation: A.** Entries typed for one vendor's invoice do not belong to another vendor; the master prototype already agrees with the PRD.

**Test cases waiting on this answer:** PR-D-66

## W9-Q9 — Quick Receive: the greyed-out Receive Parts tooltip wording

**The design shows:** The tooltip reads "Still needed: Vendor from the list, Vendor Invoice #, at least one part." or "Still needed: Vendor Invoice #, at least one part."; other design texts are "Choose a vendor from the list.", "Description is required.", "Part number is required", "Quantity must be above 0.", "Sell price is required", "Cost and sell price must be numbers of 0 or more.", "Add at least one part."

**The PRD says:** The PRD says the tooltip says what is still needed "as in" Receive Parts, which names the first thing missing in fixed words, for example "Enter the vendor invoice number."

**Choices:**

- B. Follow the design: list everything still needed in one tooltip. ← recommended
- A. Follow the PRD: one message for the first thing missing, in the Receive Parts wording.

**Our recommendation: B.** Listing everything at once saves the user guessing in a long form; if you choose B, please give the exact words so the PRD and the cases can quote them.

**Test cases waiting on this answer:** PR-D-67

## W9-Q10 — Settings › Work Orders: name of the numbering switch

**The design shows:** The master and boards 19.1 to 19.10 and 19.12 label it "Use alternate PO numbering"; boards 2.4 and 19.11 say "Alternate purchase order numbering".

**The PRD says:** The PRD names it "Alternate purchase order numbering".

**Choices:**

- A. "Alternate purchase order numbering" (PRD and boards 2.4, 19.11). ← recommended
- B. "Use alternate PO numbering" (master).

**Our recommendation: A.** It matches the PRD and the board drawn for this setting, and today's switches above it are noun phrases too.

**Test cases waiting on this answer:** PR-D-68

## W9-Q11 — Tasks Drafts window: columns

**The design shows:** Columns: PO, Missing, Vendor, Created, Created By. Caption 1.1a still mentions a status column.

**The PRD says:** Each row shows the PO number, what is missing, the vendor, Created By and the Created On date (in that order).

**Choices:**

- A. Follow the PRD order and words: PO, Missing, Vendor, Created By, Created On. ← recommended
- B. Follow the design: PO, Missing, Vendor, Created, Created By.

**Our recommendation: A.** "Created On" matches the Purchase Orders list; please also confirm there is no Status column (the caption is out of date).

**Test cases waiting on this answer:** PR-D-69

## W9-Q12 — Letter case: section heading "Receive parts" and the label "Total cost"

**The design shows:** Receive Parts, Quick Receive and the work-order receive window head the parts table with "Receive parts" (small p); the master's code also has a label "Total cost" (small c).

**The PRD says:** The PRD does not mention a section heading; every other label in this feature is in Title Case ("Receive Parts").

**Choices:**

- A. Keep a heading, written "Receive Parts". ← recommended
- B. Keep it as drawn, "Receive parts".
- C. No heading.

**Our recommendation: A.** Title Case matches the window title and the rest of ShopView's labels.

**Test cases waiting on this answer:** PR-D-70

## W9-Q13 — Receive Parts: Destination and PO columns

**The design shows:** The parts table has its own Destination and PO columns (caption z25: "Part Number, Description, Destination and PO in their own columns").

**The PRD says:** The PRD lists the columns Part Number, Description, Cost, Sell, Qty Ordered, Qty Received and Total, and says "under each part's description, a line shows its destination and po" and "there is no destination column".

**Choices:**

- B. Follow the design: Destination and PO columns. ← recommended
- A. Follow the PRD: a line under the description, no Destination or PO column.

**Our recommendation: B.** The design change is newer and gives the description more room; if you choose B, please update the PRD so the cases can follow it.

**Test cases waiting on this answer:** PR-D-71

## W9-Q14 — Tasks Receive tab: where Status sits, and the narrow Qty column

**The design shows:** The Receive tab shows Vendor, Status, PO, PO Created. The Qty column is about 40 pixels wide at 1440 and 1536.

**The PRD says:** The PRD says every Tasks tab has a PO column right after Vendor, and that every Tasks table shows all its columns.

**Choices:**

- A. Follow the PRD: PO right after Vendor; Status after PO Created. ← recommended
- B. Follow the design: Status between Vendor and PO.

**Our recommendation: A.** It keeps PO in the same place on every tab; please also confirm the Qty width is acceptable for 3-digit quantities.

**Test cases waiting on this answer:** PR-D-72

## W9-Q15 — Receive Parts: long descriptions and the freight column

**The design shows:** From a PO, the Description box cuts "Cab mount bushing" to "Cab mount bush". With the Freight column, the boxes show only "Hc", "Alt", "Ca" and the headers run together.

**The PRD says:** The PRD says nothing about long text on Receive Parts (on Tasks it says a long read-only description wraps and other text ends with "...").

**Choices:**

- A. Wrap or widen so the full description shows, also with Freight. ← recommended
- B. Accept cut-off text, with the full text on hover.
- C. Keep as drawn.

**Our recommendation: A.** Receiving needs the user to recognise each part; three letters are not enough.

**Test cases waiting on this answer:** PR-D-73

## W9-Q16 — New PO window: parts table wider than the window

**The design shows:** The parts table (about 791 pixels) is wider than its area (about 670 pixels): Total Cost and Action are cut off, the Add button is half hidden and the table scrolls sideways, at 1440 and 1536.

**The PRD says:** The PRD does not describe this window's width.

**Choices:**

- A. Fit the table in the window with no sideways scroll. ← recommended
- B. Keep the sideways scroll.

**Our recommendation: A.** A half-hidden Add button is easy to miss, and Tasks already promises no sideways scrolling.

**Test cases waiting on this answer:** PR-D-74

## W9-Q17 — Settings › Work Orders: saving the parts switches

**The design shows:** Each parts switch saves at once and shows a line such as "Require Ordering Parts is now off." / "Require Ordering Parts is now on."

**The PRD says:** The PRD does not describe how these switches save or confirm.

**Choices:**

- A. Keep today's way of saving the Settings page. ← recommended
- B. Follow the design: save at once with the confirmation line.

**Our recommendation: A.** Settings pages are kept as today in this feature; if you choose B, please give the exact words for each switch.

**Test cases waiting on this answer:** PR-D-75

## W9-Q18 — The blue "New" pill beside new window titles

**The design shows:** A blue "New" pill shows beside new things, for example "Receive Parts". The design's notes say it marks changes, although the design system says no release badges.

**The PRD says:** The PRD does not mention a "New" pill.

**Choices:**

- A. It is a design marker only: not built. ← recommended
- B. Build it in ShopView.

**Our recommendation: A.** The design's own note says it marks changes for reviewers, and the design system forbids release badges.

**Test cases waiting on this answer:** PR-D-76

## W9-Q19 — Field messages the PRD does not have

**The design shows:** The design's code holds the messages "Choose a destination.", "Enter a description.", "Enter a quantity of 1 or more.", "Enter the sell price as a number.", "Enter the cost as a number." (the Tasks Add Part row's fields) and "Choose a vendor first."

**The PRD says:** On Tasks the PRD keeps Save greyed out with the tooltip "Still needed: [fields]."; it has none of these messages.

**Choices:**

- A. Follow the PRD: greyed-out Save with the "Still needed" tooltip only. ← recommended
- B. Also show these messages; please say where.

**Our recommendation: A.** One way of telling the user what is missing is easier to learn, and the PRD's tooltip already does it.

**Test cases waiting on this answer:** PR-D-77

## W9-Q20 — Texts in the design's code that no board shows

**The design shows:** The master prototype's code still holds texts of retired or undescribed parts: the vendor invoice total ("Vendor invoice total typed:", "Enter the vendor invoice total as a number.", "Vendor total not entered.", "Totals match", "Vendor discount", "Enter the total and freight as numbers."), follow-ups ("Vendor collected", "Vendor has not yet confirmed.", "No active follow-ups."), sort and group options ("No grouping", "Most parts", "Fewest parts", "Recently modified"), "Receive into bin", "Status changed by hand", "Tick parts first."

**The PRD says:** The PRD says there is no vendor invoice total to type, has no follow-up field, groups Tasks only by Work Order or Vendor and sorts by clicking a column header.

**Choices:**

- A. They are leftovers: not built. ← recommended
- B. Some are wanted; please list which.

**Our recommendation: A.** None of them is on a board and the PRD and the design's own notes retire the vendor invoice total.

**Test cases waiting on this answer:** none held (cases follow the PRD; the answer only adds or removes checks)

## W9-Q21 — Stock pills: what decides green, amber or red

**The design shows:** Stock pills such as "11 Available" show green in some places and amber in others; "0 Available" is red.

**The PRD says:** The PRD does not describe these pills.

**Choices:**

- A. Green above Min, amber at or below Min, red at 0. ← recommended
- B. Another rule; please give it.

**Our recommendation: A.** It matches how the Inventory tab decides a part is under-supplied; with a rule we can write a look check.

**Test cases waiting on this answer:** none held (cases follow the PRD; the answer only adds or removes checks)

## W9-Q22 — Receive Parts cost notice: "Average Cost" or "Avg Cost"

**The design shows:** The note under an inventory line reads "Updating the cost updates the part's Average Cost and its sell price from the pricing matrix." and, for a fixed sell price, "Updating the cost updates the part's Average Cost."

**The PRD says:** The PRD's notices read "Updating the cost updates the part's Avg Cost and its sell price from the pricing matrix." and "Updating the cost updates the part's Avg Cost."

**Choices:**

- A. Follow the PRD: "Avg Cost" (today's Inventory column name). ← recommended
- B. Follow the design: "Average Cost".

**Our recommendation: A.** "Avg Cost" is the name the user sees on the Inventory list today, so the notice points at a column they can find.

**Test cases waiting on this answer:** PR-D-80

## W9-Q23 — Tasks PO column: header tooltip says "Blank", the PRD says a dash

**The design shows:** The PO column header's tooltip reads "The purchase order the part is on. Blank until the part is ordered." while the cells show a dash.

**The PRD says:** The PRD says the PO column shows the part's PO number once it has one, and a dash before that. It has no header tooltip.

**Choices:**

- A. Keep the tooltip, worded to match the dash ("A dash until the part is ordered."). ← recommended
- B. Keep the tooltip as drawn.
- C. No header tooltip.

**Our recommendation: A.** The help text should describe what the user actually sees in the cell.

**Test cases waiting on this answer:** PR-D-81

## W9-Q24 — Empty and guard messages the PRD does not word

**The design shows:** The design has its own words for empty or not-yet-possible states: "No work orders match." (Tasks search), "No parts to receive.", "No parts to order.", "Tick Auth To Order parts.", "Nothing left to receive on the selected purchase orders.", "Tick the purchase orders to receive, then choose Receive.", "No vendor invoices yet. Save a receipt to create one.", "This invoice has no delivery items yet.", "No vendors match.", "No part found for [number]", "The parts below were not refreshed.", and the toast "Added [part] to [work order], line [n]. It is in Auth To Order."

**The PRD says:** The PRD does not give words for these states (it does for others, for example "Added [part] to inventory.").

**Choices:**

- A. Accept the design's words and add them to the PRD's message list. ← recommended
- B. Give other words.
- C. Some of these states should not show a message; please say which.

**Our recommendation: A.** The wording is clear and consistent with the PRD's style; putting it in the PRD lets the cases quote it.

**Test cases waiting on this answer:** PR-D-82

## W9-Q25 — "Which line is this part for?" window: second sentence

**The design shows:** Boards 2.6 and 20.6 read "S2-1057 has 3 lines. Choose the line for Hose."

**The PRD says:** The PRD reads "[work order] has [N] lines. Choose the line this part goes on."

**Choices:**

- B. Follow the design: "Choose the line for [part]." ← recommended
- A. Follow the PRD: "Choose the line this part goes on."

**Our recommendation: B.** Naming the part helps when several parts are added in a row; if you choose B, please update the PRD sentence.

**Test cases waiting on this answer:** PR-D-83

## W9-Q26 — Button label "Add to This Vendor Invoice"

**The design shows:** The master prototype's code has a button "Add to This Vendor Invoice" beside the part-name box ("e.g. Oil filter") and "Cancel add part"; the confirmation on boards 3.4 and 20.15 uses "Add to Vendor Invoice".

**The PRD says:** The PRD's button is "Add to Vendor Invoice".

**Choices:**

- A. "Add to Vendor Invoice" everywhere. ← recommended
- B. Keep "Add to This Vendor Invoice" where the design's code uses it; please say where that is.

**Our recommendation: A.** One label for one action is easier to learn.

**Test cases waiting on this answer:** none held (cases follow the PRD; the answer only adds or removes checks)
