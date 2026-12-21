# W6 questions for Ammar Mughamis: PO and Receiving, Stories 14 and 15

Feature squad: **PO and Receiving** ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714, PRD v146, 20 Dec 2026).
Every question names the story and the PRD id. "Held" lists the draft test cases waiting on the answer; "none held" means the cases follow
the PRD as written and the answer only confirms it. Recommended answer first.

---

**W6-Q1. Story 14, S14-R1: can an empty part number still be filled after the work order is invoiced or paid?**
The PRD says: "the number can’t be edited once any of the line is received, or, when it is filled, once the work order or part sale is
invoiced or paid." For a closed Internal or No Charge work order it says "read-only, filled or empty". So an empty number on an invoiced
job seems to stay editable, but it is not said directly.
Why it matters: a tester must know whether an empty part number on an invoiced work order opens for typing or shows a tooltip.
- a) It stays editable (only a filled number locks on invoicing). **Recommended**: it follows the words "when it is filled" and lets staff complete a missing number.
- b) It locks too, with the tooltip "The part number can’t be edited once the work order is invoiced or paid."
Held: PR-S14-07.

**W6-Q2. Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail?**
The PRD says staff edit the part number "on PO detail" and pick "a different part for an inventory line" in its Part Number cell. Tasks
rows have a row Save (S1-R21) and Receive Parts saves with the receipt, but PO detail's save control is not named.
Why it matters: the tester needs the button or action that saves the change on PO detail.
- a) The same in-place edit with a row Save button, as on Tasks. **Recommended**: matches S1-R21/S1-R43, which the PRD says S14-R1 follows.
- b) The change saves when the field loses focus or Enter is pressed.
- c) Another control (please name it).
Held: PR-S14-03, PR-S14-12, PR-S15-08.

**W6-Q3. Story 14, S14-R1: what does a locked description show on an inventory line and on PO detail?**
Section 8 gives the description tooltip "on Tasks and in Receive Parts" for invoiced, paid or closed jobs. For an inventory line's
read-only description no tooltip is given, and for PO detail no description lock text is given. Also, section 8 lists the invoiced tooltip
on the Tasks Requested tab, where the case writer could not see how a filled number on an invoiced job reaches that tab.
- a) Inventory description: plain read-only text with no tooltip; PO detail: the same tooltips as Tasks. **Recommended**: consistent with section 8's wording.
- b) Another behaviour (please describe).
None held (the cases check only that the description is read-only).

**W6-Q4. Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see?**
The PRD says to "show the permitted conflicting part" with the tooltip "Already used by: [part]." It does not say what shows when the
user is not permitted to see that part.
- a) "This part number already exists." still shows, with no tooltip naming the part. **Recommended**: blocks the link without exposing a part the user can't see.
- b) The same text with a tooltip that does not name the part (please give the words).
Held: PR-S14-31.

**W6-Q5. Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number.**
No message is defined if Save Link fails to save. The PRD also does not say what happens when "Add Number" is clicked with the field
empty, or whether a saved alternate number can be removed again.
- a) Save Link failure: the confirmation stays open with a message and a Try Again button, as other saves in this PRD do; Add Number is disabled while the field is empty; removing an alternate is out of this release. **Recommended**: follows the PRD's own failure pattern.
- b) Other behaviour (please give the words).
None held.

**W6-Q6. Story 14, S14-N3 and S14-R11: which number does the duplicate message name?**
"33234 already exists at this location." When the typed number only matches after ignoring case, spaces, hyphens or asterisks (for
instance typing "ab*12" when "AB12" exists), the message could name the typed number or the saved one.
- a) The number as the user typed it, as today. **Recommended**: today's behaviour, which the PRD keeps.
- b) The saved number it matched.
None held (the case checks the message ends "already exists at this location.").

**W6-Q7. Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?**
"Periods also count whenever ShopView matches a part number to an inventory or Part Library part, including ... a part number saved from
the Requested tab (S1-R19)." What on screen shows which part was matched?
- a) The row takes that part's description and cost from the Part Library match, so typing 332.34 shows the 332.34 part's details. **Recommended**: visible without tools.
- b) Another sign (please name it).
Held: PR-S14-44.

**W6-Q8. Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns?**
"The Purchase Orders list shows open POs, with their related receipts, vendor invoices and current operational issues where permitted. It
keeps today’s columns."
- a) Nothing new on the list; receipts and vendor invoices are reached from the PO (detail and History). **Recommended**: keeps today's columns as stated.
- b) A new column or a tooltip (please name it).
Held: PR-S15-06.

**W6-Q9. Story 15, S15-R23: is the list Audit Log a button or the first item of a ⋮ menu?**
S15-R23 says "a ⋮ menu to the right of New PO, with Audit Log first." The story's design line says "9.6 list Audit Log button", and an
earlier change-log entry called it a button.
- a) A ⋮ menu with Audit Log first, as S15-R23 says. **Recommended**: the requirement is newer and specific.
- b) A button.
None held (cases follow S15-R23).

**W6-Q10. Story 15, S15-R27: which number is "[number]" in "Vendor Invoices › Delivery: [number]"?**
The page is the vendor invoice page, but the crumb says "Delivery".
- a) The vendor invoice number. **Recommended**: the page is the vendor invoice page.
- b) A separate delivery or receipt number (please say where the tester sees it).
Held: PR-S15-50, PR-S15-51.

**W6-Q11. Story 15, S15-R28: is a PO whose remaining lines were all cancelled "fully received"?**
A PO "leaves the list" once fully received. With 1 of 3 received and the other 2 cancelled (S5-R5), it is not said whether it leaves.
- a) Yes, it leaves the list, as the vendor order is Fulfilled when every unit has arrived or been cancelled (S5-R12). **Recommended**: matches S5-R12.
- b) No, it stays listed.
Held: PR-S15-55.

**W6-Q12. Story 15, S15-R19: which row ⋮ menu has an Audit Log item?**
"the row’s ⋮ menu offers History, after Audit Log where both apply". The Purchase Orders Audit Log is in the list-level ⋮ (S15-R23), not
a row.
- a) No row menu in these two lists has Audit Log today; History goes where Audit Log would be if one is added. **Recommended**.
- b) Some rows have Audit Log (please say which).
None held.

**W6-Q13. Story 15, S15-R9: what does an empty history show?**
"distinguish a load failure from an empty history", but no empty-history text is given.
- a) The page shows the column headers and a short line such as "No history yet." (please give the words). **Recommended**: lets a tester tell empty from failed.
None held.

**W6-Q14. Story 14, S14-R5: where does a tester see the number actually received?**
"Preserve the originally ordered and actually received numbers in transaction history." The ordered number in the PO history is clear
(S14-R1); where the received number shows is not.
- a) On the Received event in the PO's history and on the vendor invoice line. **Recommended**.
- b) Somewhere else (please name it).
Held: PR-S14-46.

**W6-Q15. Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded?**
Names are given for Line authorized, Quoted, Part ordered, Part received, Freight added, Freight line edited and Freight line removed.
Names for the undone placement, vendor/part/quantity/cost changes, price at receipt, Sell override, deleted vendor invoice, Not A Separate
Vendor Invoice, deleted placed part, PO number assignment and Receive Later are not given, nor the moment a PO number is "assigned".
- a) Entry names as the product uses today where they exist; PO number assignment is recorded when the part is first put on a PO. **Recommended**.
- b) Please give the names and the moment.
Held: PR-S15-30 (the other entries are checked by content: who, when, before and after).

**W6-Q16. Story 15, S15-R22 and S15-R15: a new vendor on a work order that already has several POs.**
S15-R22: "Purchases recorded after release go on the work order’s most recently created PO." S15-R15: "For new work-order purchases,
record each vendor order separately on the work-order PO." If the new part's vendor is not on the most recent PO, does a new vendor order
go on that PO?
- a) Yes, a new vendor order is added to the most recent PO. **Recommended**: satisfies both sentences.
- b) A new PO is created.
None held (the staging case uses the same vendor).

**W6-Q17. Story 15, S15-E2: does the Purchase Orders list show an Overdue flag at all?**
"An older open PO in Purchase orders does not get a new overdue flag from its age alone." The Overdue pill is defined on the Tasks row and
PO detail line (S1-R7).
- a) No Overdue on the Purchase Orders list; the edge case means the PO's parts on Tasks and PO detail. **Recommended**.
- b) The list shows Overdue too (please describe).
None held.

**W6-Q18. Story 15, S15-N3: "Part-history events and links" while S15-R11 says "Part History stays as today".**
- a) The sentence means PO history events; Part History is unchanged. **Recommended**.
- b) Part History gains purchasing events.
None held.

**W6-Q19. Story 15, S15-R27: breadcrumbs for a vendor invoice opened from a PO's History or from global search.**
Only "Vendor Invoices › Delivery: [number]" and "Receive Parts › Delivery: [number]" are given.
- a) "Vendor Invoices › Delivery: [number]" for every other entry. **Recommended**.
- b) Other crumbs (please give them).
None held.

**W6-Q20. Story 15, S15-N1 and S15-R19: how is the history of a fully received PO opened?**
History opens from the row ⋮ on the Purchase Orders list, but a fully received PO leaves the list. S15-N1 says it stays accessible with its
history.
- a) A History item in PO detail's ⋮ (after Expand All Rows, Collapse All Rows and Delete PO). **Recommended**.
- b) Another way (please name it).
Held: PR-S15-58.

**W6-Q21. Story 15, S15-R3 (with S7-R10/S7-R18): which action moves a part line to another work order?**
"Moves retain both destinations and appear in affected work-order history." The move action itself is not named in these stories.
- a) Today's "Split work order" bulk action on the work order's lines. **Recommended**: today's way to move lines.
- b) A different action (please name it).
Held: PR-S15-10.
