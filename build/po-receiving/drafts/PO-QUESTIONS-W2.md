# PO questions — W2 (Stories 3, 4 and 5)

**Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) · **For:** Ammar Mughamis (PO) ·
**PRD:** Confluence 943128585, v146 "Draft v1.3" · **Drafted:** 21 Dec 2026 by worker W2 · Each row names the feature and the story.
Every case named "held" below waits for the answer; cases not named follow the PRD as written.

---

### W2-Q1 — PO and Receiving · Story 3 "Obtain and share the PO reference": which PO a work-order part lands on
**What is unclear.** S3-R2: "Use one PO per work order … except as S3-R17 and S15-R22 allow." S3-R17 covers a part put on a *reserved PO that is still Draft*:
"the reserved PO becomes that destination's PO only if the destination has no PO … Otherwise the part goes on the destination's existing PO. Either way the
reserved number is released and never reused." Two points are not stated:
(a) a **new PO saved with Save & Close** whose part line has a work order as its Destination (S3-R21/S3-R22) — does that PO take the work order's number (as S3-R17 does
for a reserved Draft), or does the line go on the work order's existing PO?
(b) when the part goes on the job's **existing** PO, what happens to the reserved Draft PO itself (now without that part)?
**Why it matters to a tester.** The tester has to know which PO number to look for after saving, and whether the reserved Draft should still be listed in Drafts.
**Possible answers.**
- a) The new or reserved PO always becomes / joins the work order's one PO; the reserved Draft is removed and no longer listed anywhere except history/Audit Log.
- b) The reserved Draft stays as an empty Draft (listed in Drafts as "Parts Missing") until staff discard it.
- c) Something else (please describe).
**Held drafts:** PR-S3-11, PR-S3-45.
**Recommended answer:** (a) for both parts. Reason: it keeps "one PO per work order" true and avoids an empty Draft that staff did not create on purpose; "the reserved number is released" reads as the reserved PO going away.

### W2-Q2 — PO and Receiving · Story 3: alternate numbering and a reserved Draft that becomes a job's PO
**What is unclear.** S3-R17: "It then takes the destination's PO number under S3-R2." Under S3-R2 with alternate numbering on, a work-order PO gets "one separate generated
number". The PRD does not say whether a reserved Draft (which already has its own generated number) keeps that number or gets a new A number. A review note (IT-108)
said "under alternate numbering the reserved number stays released"; the PRD v146 text does not repeat it.
**Why it matters.** The tester must know which number to expect on the PO after the part is added.
**Possible answers.** a) The PO gets a new A number and the reserved number is never used again. b) The PO keeps its reserved number as the work order's PO number. c) Other.
**Held drafts:** PR-S3-46.
**Recommended answer:** (a). Reason: S3-R17 says the reserved number is released in every case, and S3-R12 says alternate numbers use the letter A, which a reserved inventory-style number does not.

### W2-Q3 — PO and Receiving · Story 3: when the number is reserved, and is there a next-number preview
**What is unclear.** S3-R1 "Assign the reference immediately when staff reserve a separate PO"; S3-R3 "Where a next-number preview is available … refresh it each time the
new PO action opens"; S3-R8 "Do not show the preview as an assigned reference". The §8 confirmation text already shows "PO [PO number] is saved as a Draft" before
Save as Draft is clicked. It is not stated (i) at which click the number is reserved (opening New PO, Save & Close, or Save as Draft), and (ii) whether a preview is shown
in the New Purchase Order window at all (the design draws none).
**Why it matters.** The failure message "The PO number could not be reserved." can only be tested at the click that reserves the number; a preview case can only exist if there is a preview.
**Possible answers.** a) Reserved when Save & Close opens the confirmation; no preview. b) Reserved on Save as Draft; the confirmation shows a preview. c) Reserved on opening New PO; preview shown in the window.
**Held drafts:** PR-S3-20, PR-S3-22.
**Recommended answer:** (a). Reason: the confirmation names a real number that staff can quote (S3-R4), and the design shows no preview.

### W2-Q4 — PO and Receiving · Story 3: "Destination Missing" and "more than one" in the Drafts window
**What is unclear.** S3-R15: each row shows "what is missing (Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one)". S3-R23: on New PO a line's
Destination "starts as Inventory". (i) How should the cell look when more than one item is missing (both names, a count, other)? (ii) Can staff clear the Destination box on a
New PO line so the line has no destination, and does Save & Close then open the "Save now and add the details later?" confirmation?
**Why it matters.** The tester needs the exact text to compare, and a way to make a line with no destination.
**Possible answers.** a) The cell lists each missing item, comma-separated; the Destination box can be cleared and the confirmation then opens. b) The cell shows a count such as "2 missing"; the box cannot be cleared. c) Other.
**Held drafts:** PR-S3-33, PR-S3-04.
**Recommended answer:** (a). Reason: listing the names tells staff what to add without opening the PO, and S3-R14 already treats "a part with no destination" as a reason for the confirmation.

### W2-Q5 — PO and Receiving · Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off
**What is unclear.** With Require Ordering Parts off, S5-R25 / S5-R14 / S5-R16 send a part "to the Receive tab" instead of Auth To Order (S1-R15). S5-R16 says the undone
line "stays on the PO as Draft"; S5-R25 says the item is removed from the PO. It is not stated whether, after Remove Item or Delete PO with the setting off, the part on the
Receive tab is on a PO line again (Draft, or a new line on the job's PO) or on no PO.
**Why it matters.** The tester has to know what the PO and the Receive row should show afterwards.
**Possible answers.** a) The part goes back on the job's PO as a new line, as approval does with the setting off (S4-R1). b) The part is on no PO until it is received. c) Other.
**Held drafts:** PR-S5-63.
**Recommended answer:** (a). Reason: with the setting off, approval "creates or reuses the job's PO even if the vendor is blank" (S4-R1), so a part on the Receive tab normally has a PO line.

### W2-Q6 — PO and Receiving · Story 5: how a tester sees that a credited sale cannot be credited again
**What is unclear.** S5-N7: "If the customer was already credited for a part, receiving its replacement doesn't let the same sale be credited again (S5-R24)." The PRD does not
name the screen or the message that stops the second credit.
**Why it matters.** Without the screen and the words, the tester cannot judge pass or fail.
**Possible answers.** a) The credit action is not offered for that part on the invoice. b) It is offered but refused with a message (please give the words). c) Other.
**Held drafts:** PR-S5-62.
**Recommended answer:** (a). Reason: hiding an action that must never succeed avoids a message nobody can act on.

### W2-Q7 — PO and Receiving · Story 4 "Hold estimates and confirm actual placement": receiving a Draft line without the ordering permission
**What is unclear.** S4-R9: staff "with the destination's ordering permission (S16-R4) and the line's receiving permission (S16-R20) can confirm the order and receive the actual
quantities together". It does not say what a user who can receive the line but has no ordering permission sees for a **Draft** line in Receive Parts.
**Why it matters.** The negative case needs a stated outcome.
**Possible answers.** a) The Draft line shows read-only and is not saved, like a line the user cannot receive (S16-R20). b) The Draft line is not listed. c) Other.
**Held drafts:** PR-S4-11.
**Recommended answer:** (a). Reason: it matches the read-only rule S16-R20 already gives.

### W2-Q8 — PO and Receiving · Story 4: a way back after Order Details Complete
**What is unclear.** S4-R14: "clear it [Parts Missing] only when staff complete and save that original order's details with Order Details Complete". No requirement says how staff go back after Order Details Complete was clicked before every phoned-in part was entered. S2-R29 says a part added afterwards "is a later purchase".
**Why it matters.** Our zero-leak check needs a way back for every one-way change, or a confirmed "none".
**Possible answers.** a) There is no way back: a forgotten part is added as a later purchase (Draft line, then Order). b) Staff can reopen the original order's details (please name the control). c) Other.
**Held drafts:** none (no case is written until the answer comes).
**Recommended answer:** (a). Reason: it follows S2-R29 and keeps the confirmed order time honest.

### W2-Q9 — PO and Receiving · Stories 3 and 4: failure messages for three saving actions
**What is unclear.** The PRD gives a failure message for reserving (S3-R8), emailing (S3-R9), Order (S4-R10) and the Story 5 changes (S5-R10), but none for:
(i) **Order Details Complete** (S4-R14), (ii) **Save & Close that saves a placed PO** (S3-R14), (iii) saving the **Alternate purchase order numbering** switch (S3-R12).
**Why it matters.** Every saving action needs a failure case that the tester can compare with exact words.
**Possible answers.** a) (i) and (ii) use "Placement could not be confirmed. Check the PO and try again."; (iii) uses today's Settings save error. b) All three use "The change could not be saved. Your entries are kept." with Try Again. c) Other words (please give them).
**Held drafts:** PR-S4-27, PR-S4-28, PR-S3-30.
**Recommended answer:** (a) for (i) and (ii), and today's Settings behaviour for (iii). Reason: (i) and (ii) confirm placement, which S4-R10 already words; the switch is on today's Settings page.

### W2-Q10 — PO and Receiving · Stories 3 and 4: saving with nothing changed (confirmation only)
**What is unclear.** The PRD does not say what happens when staff save with nothing changed: a reopened Draft saved again (S3-R20), the Add Part window saved with no new part
(S4-R16), or the numbering switch turned on and back off.
**Why it matters.** Our cases expect "no error, nothing changes, the Draft keeps its number"; please confirm.
**Possible answers.** a) Yes: no error and no change. b) Saving with nothing changed is blocked (please give the words). c) Other.
**Held drafts:** none — PR-S3-36 follows answer (a) until told otherwise.
**Recommended answer:** (a). Reason: it is today's behaviour on other ShopView forms and matches S3-R14 ("Cancel returns to the modal with the entries kept").

### W2-Q11 — PO and Receiving · Story 5: the second sentence of the "can't go back" tooltip
**What is unclear.** §8 for S5-N5: "Some ticked parts can't go back: their vendor order has received parts. Cancel them on the PO instead." — "Show the second sentence only to
staff with Vendor and order management › Delete." But S5-R5 / S16-R2 say Cancel "needs only the right to receive the line", not the Delete right. So a user who can use
Cancel may not be told about it, and a user told about it may be unable to receive.
**Why it matters.** A tester checks the tooltip per role; the two requirements point different ways.
**Possible answers.** a) Keep as written (second sentence only with Delete). b) Show the second sentence to staff who can receive the line. c) Other.
**Held drafts:** none — PR-S5-51 and PR-S5-52 follow the PRD as written (a).
**Recommended answer:** (b). Reason: the sentence points to Cancel, and Cancel is governed by the receive right.

### W2-Q12 — PO and Receiving · Stories 3, 4 and 5: actions that overlap in time
**What is unclear.** The PRD does not say what happens when:
(i) staff close the New Purchase Order window while Save & Close is still saving (S3-R14);
(ii) staff click Order Details Complete while a part in the Add Part window is still saving (S4-R18 only covers unsaved parts);
(iii) one user opens Cancel for "the 4 not yet received" while another user receives 2 of them, then the first user confirms (S5-N4: "Cancellation cannot exceed the still-unreceived balance").
**Why it matters.** Each needs a stated result for the tester to compare.
**Possible answers.** a) (i) the save completes and its toast shows on the page underneath; (ii) Order Details Complete waits until the save finishes, then clears the flag; (iii) the cancel is refused with "The change could not be saved. Your entries are kept." and the dialog shows the new balance. b) Other results (please describe).
**Held drafts:** PR-S3-52, PR-S4-29, PR-S5-18.
**Recommended answer:** (a). Reason: each keeps what was really saved or received and never cancels received units.
