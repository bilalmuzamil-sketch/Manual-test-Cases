# PO questions — PO and Receiving, Stories 1 and 2 (W1), 21 Dec 2026

For: Ammar Mughamis (PO). Feature squad: PO and Receiving (epic SV-13714). Source: PRD Confluence 943128585 v146 ("Draft v1.3", 20 Dec 2026). Format: claude.ai question page (QA lead's choice). Numbers are W1-Q1 … and will be renumbered when merged.

34 questions; 33 hold drafts; 1 hold nothing (cases follow the PRD as written).

## W1-Q1. How a placed part's line stops being approved

- **Feature:** PO and Receiving — S1-R29
- **What is unclear:** the PRD says: “A part whose PO line is placed stays here until it is received or its placement is undone or cancelled, even if its line is no longer approved.”
- **Why it matters to a tester:** To test this a tester must take the approval off a line whose part is already ordered. We could not find in the PRD how a line becomes unapproved after approval.
- **Possible answers:**
  - a) Staff can take the approval off a line on the work order today (say how), and the part stays on Receive.
  - b) A line cannot lose its approval once a part is placed; the sentence only guards a rare data case, and no case is needed.
  - c) Something else (please describe).
- **Drafts waiting on this answer:** PR-S1-16
- **Recommended answer:** a, with the exact way to remove approval, so the case can be run as written.

## W1-Q2. Which tab an estimate's parts go to

- **Feature:** PO and Receiving — S1-R29
- **What is unclear:** the PRD says: “The Requested and Auth To Order tabs list parts on estimates and on work orders and part sales that aren’t invoiced or paid”
- **Why it matters to a tester:** Auth To Order holds parts on approved work-order lines. An estimate's lines are not usually approved work-order lines, so a tester cannot tell when an estimate part should be on Auth To Order.
- **Possible answers:**
  - a) An approved line on an estimate puts its part on Auth To Order, as on a work order.
  - b) Estimate parts only ever show on Requested; the Auth To Order mention does not apply to estimates.
  - c) Something else.
- **Drafts waiting on this answer:** PR-S1-18
- **Recommended answer:** a, because the sentence names both tabs for estimates.

## W1-Q3. Does Search match part of a word?

- **Feature:** PO and Receiving — S1-R4
- **What is unclear:** the PRD says: “Staff find purchasing needs with Search, which matches part number, description, vendor, PO number, work-order or part-sale number and customer”
- **Why it matters to a tester:** Testers need to know whether typing part of a number (for example the middle of a part number) should find the part, and whether upper or lower case matters.
- **Possible answers:**
  - a) Search matches any part of the text, ignoring case.
  - b) Search matches the start of the text only, ignoring case.
  - c) Search needs the full value.
- **Drafts waiting on this answer:** PR-S1-29
- **Recommended answer:** a, as the work orders list search works that way today and staff often know only part of a number.

## W1-Q4. What "vendor-confirmed cancellation" means for the Overdue pill

- **Feature:** PO and Receiving — S1-R7
- **What is unclear:** the PRD says: “Flag only the quantity still due and clear its flag on arrival or vendor-confirmed cancellation.”
- **Why it matters to a tester:** The case cancels the rest of a part with Cancel (S5-R5) and expects the pill to clear. If a vendor confirmation is a separate step, the case would be wrong.
- **Possible answers:**
  - a) Cancel on the Receive tab or PO detail is the vendor-confirmed cancellation; the pill clears.
  - b) A separate vendor confirmation is needed (please name it).
- **Drafts waiting on this answer:** PR-S1-40
- **Recommended answer:** a, because Cancel is the only cancellation the PRD describes for an unreceived quantity.

## W1-Q5. How the Overdue pill shows on a partly received part

- **Feature:** PO and Receiving — S1-R7
- **What is unclear:** the PRD says: “Flag only the quantity still due”
- **Why it matters to a tester:** On a part with 1 of 3 received, a tester cannot tell what on screen shows that only the 2 still due are flagged.
- **Possible answers:**
  - a) The pill shows on the row as usual; "2 remaining" next to it is enough to show only those are flagged.
  - b) The pill names the quantity, for example "2 overdue 10 days" (please give the words).
- **Drafts waiting on this answer:** PR-S1-41
- **Recommended answer:** a, because the Status column already shows "[N] remaining" beside the pill.

## W1-Q6. Kept sort when the sorted column is not on the next tab

- **Feature:** PO and Receiving — S1-R10
- **What is unclear:** the PRD says: “Keep the sort while staff switch between Requested, Auth To Order and Receive.”
- **Why it matters to a tester:** Margin is only on Requested and PO Created only on Receive. A tester sorting by one of them and switching tabs needs to know which order to expect.
- **Possible answers:**
  - a) The tab falls back to oldest first, and the kept sort comes back when staff return to a tab that has the column.
  - b) The tab falls back to oldest first and the kept sort is dropped.
  - c) Something else.
- **Drafts waiting on this answer:** PR-S1-49
- **Recommended answer:** a, so the sort staff chose is not lost by looking at another tab.

## W1-Q7. What "the Inventory group" is

- **Feature:** PO and Receiving — S1-R24
- **What is unclear:** the PRD says: “The Inventory group always stays first, whatever the sort.”
- **Why it matters to a tester:** Story 1 does not describe an Inventory group in work-order grouping. Testers need to know which group this is and on which tabs it appears.
- **Possible answers:**
  - a) On Requested, Auth To Order and Receive grouped by work order, parts going to Inventory form one group named "Inventory", always first.
  - b) It is the Inventory tab's own grouping and the sentence does not apply to other tabs.
  - c) Something else.
- **Drafts waiting on this answer:** PR-S1-52
- **Recommended answer:** a, because the Receive tab lists inventory-PO parts that have no work order to group under.

## W1-Q8. Group By after reopening Tasks from the menu

- **Feature:** PO and Receiving — S1-R45, S1-R18
- **What is unclear:** the PRD says: “The choice stays while staff switch tabs. … Opening Tasks from the menu always starts groups collapsed.”
- **Why it matters to a tester:** S1-R18 says what is kept when coming back with Back, but not whether Group By resets when Tasks is opened from the menu.
- **Possible answers:**
  - a) Opening Tasks from the menu always starts on "Group By: Work Order".
  - b) The last Group By choice is kept even from the menu.
- **Drafts waiting on this answer:** PR-S1-60
- **Recommended answer:** a, because S1-R45 says "Tasks opens on Work Order".

## W1-Q9. Which Save tooltip shows when a row is unchanged and also incomplete

- **Feature:** PO and Receiving — S1-R21
- **What is unclear:** the PRD says: “Save is disabled while the row lacks a description or a quantity, or on the Requested tab a sell price, with the tooltip “Still needed: [fields].”, and while nothing on the row has changed, with the tooltip “No changes to save.””
- **Why it matters to a tester:** Every Requested row lacks a description, quantity or sell price, so an untouched Requested row meets both conditions. The same happens with the bar's Save when ticked rows are unchanged and lack a sell price.
- **Possible answers:**
  - a) "No changes to save." shows until something is typed, then "Still needed: …".
  - b) "Still needed: …" always wins when a field is missing.
- **Drafts waiting on this answer:** PR-S1-75, PR-S1-78
- **Recommended answer:** b, because it tells staff what to enter to quote the part.

## W1-Q10. Does a work order edit appear on an open Tasks page without a refresh?

- **Feature:** PO and Receiving — S1-R19
- **What is unclear:** the PRD says: “an edit saved on the work order shows on Tasks at once”
- **Why it matters to a tester:** A tester needs to know whether to expect the change on a Tasks page that is already open, or only after Tasks is opened again or refreshed.
- **Possible answers:**
  - a) It appears on an open Tasks page without any refresh.
  - b) It appears the next time Tasks loads or refreshes its list.
- **Drafts waiting on this answer:** PR-S1-84
- **Recommended answer:** b, unless live updates are planned, because S1-R12 already describes list refreshes.

## W1-Q11. Five or two decimals for costs on Tasks

- **Feature:** PO and Receiving — S1-R19
- **What is unclear:** the PRD says: “Tasks shows the PO line’s cost to five decimals when one exists; otherwise the work-order part’s cost to two decimals. … Costs keep two decimals.”
- **Why it matters to a tester:** The same requirement asks for five decimals and then says costs keep two. A tester checking a $1.23456 PO line cannot tell which to expect.
- **Possible answers:**
  - a) A PO line cost shows five decimals on Tasks; a cost typed on Tasks is saved with two decimals.
  - b) All costs on Tasks show two decimals.
- **Drafts waiting on this answer:** PR-S1-85
- **Recommended answer:** a, which reads both sentences together.

## W1-Q12. Acting while a save or Order is still running

- **Feature:** PO and Receiving — S1-R21, S2-R14 (Rule 147 timing check)
- **What is unclear:** the PRD says: “Edits are held on the row until staff choose Save … When staff choose Order, record the order for the ticked parts straight away”
- **Why it matters to a tester:** The PRD does not say what happens if staff type in a row, or tick another part, before a Save or Order finishes.
- **Possible answers:**
  - a) The row or table is locked until the save finishes.
  - b) New edits and ticks are allowed and kept as new unsaved changes; only what was saved is saved.
- **Drafts waiting on this answer:** PR-S1-95, PR-S2-11
- **Recommended answer:** a, which avoids a half-saved row.

## W1-Q13. Where a line goes after its vendor is changed on Receive

- **Feature:** PO and Receiving — S1-R43
- **What is unclear:** the PRD says: “A vendor change moves only that line.”
- **Why it matters to a tester:** The part is already on a placed PO for the old vendor. A tester needs to know whether it moves to another vendor order on the same PO, to a new PO, or back to Draft.
- **Possible answers:**
  - a) It moves to a vendor order for the new vendor on the same PO, still placed.
  - b) It moves to a new PO for the new vendor.
  - c) Something else.
- **Drafts waiting on this answer:** PR-S1-99
- **Recommended answer:** a, because the work-order PO stays one PO per work order (S2-R14).

## W1-Q14. Leaving Tasks by reloading or closing the page with unsaved rows

- **Feature:** PO and Receiving — S1-R52, S1-R53, S1-N1
- **What is unclear:** the PRD says: “Leaving Tasks, switching tabs or choosing Receive while any row is unsaved asks once … Unsaved edits are never kept.”
- **Why it matters to a tester:** The prompt only offers Keep Editing and Save Changes. Testers need to know whether reloading, closing the browser tab or switching location also prompts, and whether there is a way to leave without saving.
- **Possible answers:**
  - a) Reload, close and location switch show the browser's own leave warning; leaving then drops the edits.
  - b) They leave without any prompt and drop the edits.
  - c) Add a Discard option to the prompt.
- **Drafts waiting on this answer:** PR-S1-105
- **Recommended answer:** a, so edits are not lost silently.

## W1-Q15. Does typing back the saved value remove "Unsaved"?

- **Feature:** PO and Receiving — S1-R51
- **What is unclear:** the PRD says: “A row with unsaved edits shows an amber “Unsaved” beside its Save button until it is saved.”
- **Why it matters to a tester:** If staff type a value and then type the original back, the row has no real change. Testers need to know whether "Unsaved" stays.
- **Possible answers:**
  - a) "Unsaved" goes away and Save shows "No changes to save."
  - b) "Unsaved" stays until Save.
- **Drafts waiting on this answer:** PR-S1-106
- **Recommended answer:** a, because S1-R21 judges changes against the saved values.

## W1-Q16. "A part number not already used at this location" and Part Library parts

- **Feature:** PO and Receiving — S1-R48
- **What is unclear:** the PRD says: “It needs a part number not already used at this location … Typing in Part number lists matching Part Library parts”
- **Why it matters to a tester:** It is unclear whether a Part Library part that is not yet stocked at this location can be chosen for an Inventory stock order, or only a brand-new number.
- **Possible answers:**
  - a) A Part Library part not stocked at this location is allowed; only a number already stocked here is refused.
  - b) Only a new number is allowed for Inventory.
- **Drafts waiting on this answer:** PR-S1-119
- **Recommended answer:** a, because the refusal message says "already exists at this location".

## W1-Q17. How Add Part shows to staff who cannot add Inventory parts

- **Feature:** PO and Receiving — S1-R48
- **What is unclear:** the PRD says: “Adding or removing it needs Vendor and order management › Create & Edit”
- **Why it matters to a tester:** A tester needs to know what a user without that permission sees: Add Part hidden, disabled with a tooltip, or open with Inventory missing from Destination.
- **Possible answers:**
  - a) Add Part stays usable for work orders and part sales; Inventory is not offered in Destination, and vendor-group + Add Part links are hidden.
  - b) Add Part is disabled with a tooltip.
  - c) Something else.
- **Drafts waiting on this answer:** PR-S1-122
- **Recommended answer:** a, because the same button also adds job parts.

## W1-Q18. Which name the Assignee chip shows first

- **Feature:** PO and Receiving — S1-R57
- **What is unclear:** the PRD says: “the Assignee chip reads “Assignee: [first choice]”, adding “, +[N]” for more.”
- **Why it matters to a tester:** "First choice" could be the first name ticked or the first in the menu's order.
- **Possible answers:**
  - a) The first name ticked.
  - b) The first ticked name in the menu's order.
- **Drafts waiting on this answer:** PR-S1-129
- **Recommended answer:** a, which matches the words "first choice".

## W1-Q19. What a technician's request is, and when a part is Unassigned

- **Feature:** PO and Receiving — S1-R22
- **What is unclear:** the PRD says: “A technician’s request doesn’t count. A part nobody has acted on has no assignee.”
- **Why it matters to a tester:** Adding a part counts as acting, so a tester needs to know how a technician requests a part and how to create a part with no assignee.
- **Possible answers:**
  - a) A part a technician adds or requests from the work order (say where) has no assignee until other staff act on it.
  - b) Something else (please describe).
- **Drafts waiting on this answer:** PR-S1-131
- **Recommended answer:** a, with the screen named, so the Unassigned filter can be tested.

## W1-Q20. Where a new PO or draft is highlighted on Tasks

- **Feature:** PO and Receiving — S1-R56
- **What is unclear:** the PRD says: “Saving a new PO or a draft highlights its row the same way.”
- **Why it matters to a tester:** Tasks has no New PO button in its toolbar (S1-R36), and drafts show in the Drafts modal. A tester needs to know which row is highlighted and where.
- **Possible answers:**
  - a) The new draft's row in the Drafts modal is highlighted.
  - b) The new PO's group on the Receive tab is highlighted.
  - c) Both, depending on whether it is a draft or placed.
- **Drafts waiting on this answer:** PR-S1-138
- **Recommended answer:** c, naming where New PO opens from on Tasks.

## W1-Q21. How long the New pill shows

- **Feature:** PO and Receiving — S1-R41
- **What is unclear:** the PRD says: “A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day.”
- **Why it matters to a tester:** "One working week" could be 5 working days or 7 calendar days, and the time zone is not named.
- **Possible answers:**
  - a) 5 working days (Monday to Friday) from release day, in the location's time zone.
  - b) 7 calendar days.
- **Drafts waiting on this answer:** PR-S1-139
- **Recommended answer:** a, matching the words "working week".

## W1-Q22. Does a Quoted part go back to Requested when its sell price is cleared?

- **Feature:** PO and Receiving — S1-R17 (Rule 147 way-back check)
- **What is unclear:** the PRD says: “A part is Quoted once it has a description, a quantity and a sell price. … Until then the part is Requested.”
- **Why it matters to a tester:** Quoting is shown one way only. Testers need to know whether clearing the sell price on the work order puts the part back on Requested.
- **Possible answers:**
  - a) Yes, it becomes Requested and shows on the Requested tab again.
  - b) No, once Quoted it stays Quoted.
- **Drafts waiting on this answer:** PR-S1-140
- **Recommended answer:** a, because the status follows the part's details.

## W1-Q23. Empty message on Requested, Auth To Order and Receive

- **Feature:** PO and Receiving — S1-N2, S1-R12
- **What is unclear:** the PRD says: “An empty worklist is not shown as a loading failure.”
- **Why it matters to a tester:** Only the Inventory tab's empty message is given (S2-R20). Testers need the words for the other tabs.
- **Possible answers:**
  - a) Each tab gets its own sentence (please give them).
  - b) One shared sentence, such as "No parts here." (please give it).
- **Drafts waiting on this answer:** PR-S1-141
- **Recommended answer:** a, mirroring the Inventory tab's explaining sentence.

## W1-Q24. No Parts Yet group in vendor grouping

- **Feature:** PO and Receiving — S1-R49
- **What is unclear:** the PRD says: “On the Receive tab, a placed PO with no lines shows as its own group, open, labelled with its PO number and “No Parts Yet”.”
- **Why it matters to a tester:** It is unclear whether the empty PO also shows when the Receive tab is grouped by vendor, and how.
- **Possible answers:**
  - a) It shows the same way, as its own group, in vendor grouping.
  - b) It shows only in work-order grouping.
- **Drafts waiting on this answer:** PR-S1-143
- **Recommended answer:** a, so staff do not lose sight of a placed order.

## W1-Q25. A $0.00 cost on Auth To Order

- **Feature:** PO and Receiving — S1-R20
- **What is unclear:** the PRD says: “Its row then shows “No cost yet” in the cost cell.”
- **Why it matters to a tester:** A part can have a $0.00 cost. A tester needs to know whether that shows "$0.00" or "No cost yet".
- **Possible answers:**
  - a) "$0.00": a cost was entered.
  - b) "No cost yet".
- **Drafts waiting on this answer:** PR-S1-144
- **Recommended answer:** a, because S2-R23 treats $0.00 as a stored cost.

## W1-Q26. Confirmation when one Order places parts on several POs

- **Feature:** PO and Receiving — S2-R14
- **What is unclear:** the PRD says: “After the save, a message names what was ordered and the PO, for example “Ordered 4 parts on PO S2-1042 (Napa).”, with Open PO S2-1042 for each PO.”
- **Why it matters to a tester:** When two work orders' parts are ordered at once, a tester needs to know whether one toast lists both POs or one toast shows per PO.
- **Possible answers:**
  - a) One toast with one line and one Open PO link per PO.
  - b) One toast per PO.
- **Drafts waiting on this answer:** PR-S2-04
- **Recommended answer:** a, so the confirmations do not stack.

## W1-Q27. Teammate check on the Inventory tab

- **Feature:** PO and Receiving — S2-R15, S2-E5
- **What is unclear:** the PRD says: “While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator.”
- **Why it matters to a tester:** Filters are Inventory parts and the radiator and brake pads are Auth To Order parts, but ticks clear on a tab switch (S2-R13), so they cannot be ticked together. It is also unclear whether the check covers Inventory parts at all.
- **Possible answers:**
  - a) The check also applies on the Inventory tab; the example's filters are a separate order.
  - b) The check applies only to Auth To Order.
- **Drafts waiting on this answer:** PR-S2-08
- **Recommended answer:** a, so an inventory part is not ordered twice.

## W1-Q28. When Refresh shows and where

- **Feature:** PO and Receiving — S2-R10
- **What is unclear:** the PRD says: “When the underlying order changes, offer Refresh to load the latest details and keep staff’s entries.”
- **Why it matters to a tester:** Testers need to know how Tasks notices the change, where Refresh appears, and where the validation error shows.
- **Possible answers:**
  - a) On Save or Order, if the record changed since the list loaded, a message with Refresh shows beside the action.
  - b) Something else (please describe).
- **Drafts waiting on this answer:** PR-S2-12
- **Recommended answer:** a, which matches how S2-R15 checks at Order.

## W1-Q29. What shows when staff type more than the line needs

- **Feature:** PO and Receiving — S2-R18
- **What is unclear:** the PRD says: “Staff can’t order more than the line still needs”
- **Why it matters to a tester:** No message or behaviour is given, so a tester cannot judge the result.
- **Possible answers:**
  - a) Order is disabled with a tooltip such as "Only [N] still needed." (please give the words).
  - b) The quantity field will not accept more than the remaining need.
- **Drafts waiting on this answer:** PR-S2-13
- **Recommended answer:** a, with the exact words, so the case can quote them.

## W1-Q30. Add Part to an invoiced destination, and the destination's permission

- **Feature:** PO and Receiving — S2-R29
- **What is unclear:** the PRD says: “It needs Vendor and order management › Create & Edit and the destination’s ordering permission (S16-R4). On an invoiced or paid work order or part sale it is disabled”
- **Why it matters to a tester:** Add Part is disabled by the PO's own job, but staff can choose another destination. Testers need to know what happens when the chosen destination is invoiced, or when they lack its ordering permission.
- **Possible answers:**
  - a) Invoiced or paid jobs, and jobs the user cannot order for, are not offered in Destination.
  - b) They are offered but saving shows a message (please give the words).
- **Drafts waiting on this answer:** PR-S2-24
- **Recommended answer:** a, so staff cannot start an entry that will be refused.

## W1-Q31. Bar count wording when no ticked part is in a collapsed group

- **Feature:** PO and Receiving — S2-R25
- **What is unclear:** the PRD says: “the count then says so, for example “12 parts selected, 8 in collapsed groups”.”
- **Why it matters to a tester:** Only the collapsed-group form is given. A tester needs the exact words for, say, 1 part with none collapsed.
- **Possible answers:**
  - a) "1 part selected" / "2 parts selected".
  - b) Other words (please give them).
- **Drafts waiting on this answer:** PR-S2-54
- **Recommended answer:** a, the same sentence without the second half.

## W1-Q32. How the block on buying a placed part again shows

- **Feature:** PO and Receiving — S2-N1
- **What is unclear:** the PRD says: “Placed or received parts can’t be bought again by adding them to another PO.”
- **Why it matters to a tester:** A tester needs to know what stops it: the part is not offered in Add Part, or a message shows.
- **Possible answers:**
  - a) The already placed need is not offered as a destination line; staff can still add a new part line.
  - b) A message shows (please give the words).
- **Drafts waiting on this answer:** PR-S2-57
- **Recommended answer:** a, which keeps Add Part simple.

## W1-Q33. What "confirming a draft" means

- **Feature:** PO and Receiving — S2-N3
- **What is unclear:** the PRD says: “Reviewing or confirming a draft does not place the order.”
- **Why it matters to a tester:** We could not find a Confirm action for drafts. A tester needs to know which screen action this is.
- **Possible answers:**
  - a) It means Save & Close or Save as Draft on a draft; neither places it.
  - b) A separate action (please name it).
- **Drafts waiting on this answer:** PR-S2-59
- **Recommended answer:** a.

## W1-Q34. Ordering a part with no vendor: work order vs Tasks

- **Feature:** PO and Receiving — S1-R25, S4-R15 (Rule 147 check 5)
- **What is unclear:** the PRD says: “S1-R25: Order is disabled for a ticked part with Vendor Missing … S4-R15: A part with no vendor can be ordered, as today, and staff choose its vendor in Receive”
- **Why it matters to a tester:** The same part can be ordered without a vendor on the work order but not on Tasks. Cases follow the PRD as written and are not held; please confirm the difference is intended.
- **Possible answers:**
  - a) Intended: Tasks needs a vendor, the work order keeps today's behaviour.
  - b) Tasks should also allow it.
  - c) The work order should also block it.
- **Drafts waiting on this answer:** none (cases follow the PRD as written)
- **Recommended answer:** a, which is what both requirements say.

