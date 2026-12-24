# PO and Receiving: Ammar Mughamis's answers on the question page (read 24 Dec 2026)

Page: https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7 · saved 24 Dec 2026, 16:34 UTC · 12 of 118 answered. Each note ends with:
> The PRD stays locked at v146: this answer is recorded for QA, and we'll share it as a PRD comment, with QA directly, or both.

## Question 11: How long the New pill shows

How long the New pill shows

- a. 5 working days (Monday to Friday) from release day, in the location's time zone. (chosen)
- b. 7 calendar days.

**Answer (verbatim):** a, with one change. The pill shows for 5 working days (Monday to Friday) from release day. It ends at one fixed time for everyone, not by each location's time zone (S1-R41).

## Question 18: What "confirming a draft" means

What "confirming a draft" means

- a. It means Save & Close or Save as Draft on a draft; neither places it. (chosen)
- b. A separate action (please name it).

**Answer (verbatim):** a, with a correction. Save as Draft never places the order. Save & Close does place it when the PO has a vendor and at least one part, and every part has a destination (S3-R14, S3-R20). If any of these is missing, it offers Save as Draft instead.

## Question 21: Story 3: when the number is reserved, and is there a next-number preview

Story 3: when the number is reserved, and is there a next-number preview

- a. Reserved when Save & Close opens the confirmation; no preview.
- b. Reserved on Save as Draft; the confirmation shows a preview. (chosen)
- c. Reserved on opening New PO; preview shown in the window.

**Answer (verbatim):** b. The number is reserved when staff choose Save as Draft. Until then, the number shown is only a preview, so staff quote the number on the saved draft (S3-R4).

## Question 22: Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off

Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off

- a. The part goes back on the job's PO as a new line, as approval does with the setting off (S4-R1).
- b. The part is on no PO until it is received. (chosen)
- c. Other.

**Answer (verbatim):** b. After Remove Item or Delete PO, the part shows on the Receive tab but is on no PO until it is received. It isn't placed again by itself (S5-R14, S5-R25). When it arrives, staff receive it from the Receive tab and it goes on the job's PO. This matches our answer to question 16 on the other page.

## Question 44: Price and notice when a part is received at a new cost: which rule applies at this feature's release

Price and notice when a part is received at a new cost: which rule applies at this feature's release

- a. This feature reaches production first: test the margin rule, the kept typed price, the S9-R20 fixed-price rules and the longer notice as written.
- b. The later pricing release reaches production before or with this feature: testers expect the first-cost price and the shorter notice, and these cases are rewritten to it. (chosen)
- c. Something else (please say which rules stay, or give the release order).

**Answer (verbatim):** b. Tiered Pricing went live on December 23, before this feature, so test its pricing rules and the shorter notice (S9-R1, S9-R2). One exception: on a Fixed Line Total line, a new cost changes only the cost. The part price and the line total stay the same, and an unpriced part takes no matrix or tier price. This replaces the Fixed Line Total sentence in S9-R20.

## Question 45: Story 10 — Rounding of freight shares when more than one cent is left

Story 10 — Rounding of freight shares when more than one cent is left

- a. Round each share to the nearest cent; the first line takes whatever is left over or short, even if more than a cent. (chosen)
- b. Round each share down; the first line takes the rest.
- c. Spread leftover cents one at a time from the first line down.

**Answer (verbatim):** a. Round each share to the nearest cent. The first line in the receiving table takes whatever is left over or short, even if it is more than a cent (S10-R6). For example, $20.00 over three lines is $6.66, $6.67 and $6.67.

## Question 59: A receipt added to a saved vendor invoice with a different invoice date (S13-R4, S6-R25)

A receipt added to a saved vendor invoice with a different invoice date (S13-R4, S6-R25)

- a. Receive Parts keeps the saved date silently (as S13-R4 says). (chosen)
- b. Receive Parts shows a message about the different date before adding.
- c. Receive Parts refuses a different date, as the bulk page does.

**Answer (verbatim):** a. The saved vendor invoice keeps its invoice date, with no extra message (S13-R4).

## Question 62: Deleting a vendor invoice whose stock was already used (S13-R57, S13-N4)

Deleting a vendor invoice whose stock was already used (S13-R57, S13-N4)

- a. Delete goes ahead and Total Qty shows a negative number (for example −2) with no warning. (chosen)
- b. Delete goes ahead and shows a warning that stock goes below zero.
- c. Delete is refused while any of its stock has been used.

**Answer (verbatim):** a. Delete goes ahead and Total Qty can go below zero, with no extra warning (S13-R57, S13-N4). The delete confirmation already says the stock comes off.

## Question 71: Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?

Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?

- a. The row takes that part's description and cost from the Part Library match, so typing 332.34 shows the 332.34 part's details.
- b. Another sign (please name it). (chosen)

**Answer (verbatim):** b. The sign is the part's Part Library page. After the part is received, the receipt is listed under the part with exactly the same number, periods included (S14-R12). So a receipt for 332.34 shows on 332.34, not on 33234.

## Question 78: Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)

Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)

- a. Work orders › Order parts is needed (destination rule wins) — the user cannot add the part.
- b. Vendor and order management › Create & Edit is enough.
- c. Both are needed. (chosen)

**Answer (verbatim):** c. Both are needed: Vendor and order management › Create & Edit, and the destination's ordering permission (S2-R29, S16-R4). For a work order, that is Work orders › Order parts.

## Question 86: Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)

Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)

- a. Only the named reasons exist; other failures show QuickBooks' own message as the reason. (chosen)
- b. There is a list of reasons to add to §8.
- c. Other failures show a general reason.

**Answer (verbatim):** a. Show the named reason where the PRD has one. For any other failure, show QuickBooks' own message as the reason (S17-R4, S17-R7).

## Question 94: Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

- c. PRD states and triggers, plus the design's subtitle.
- a. Follow the PRD: add the "lines need finishing" state, show the window also on Receive, and drop the subtitle. (chosen)
- b. Follow the design as drawn.

**Answer (verbatim):** a. Follow S1-R52. Add the "[N] lines need finishing" state, show the window when staff choose Receive too, and leave out the subtitle. The title keeps its full stop: "You have unsaved changes on [N] lines."
