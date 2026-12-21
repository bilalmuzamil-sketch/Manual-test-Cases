# PO and Receiving — questions for Ammar Mughamis (one list, 21 Dec 2026)

**Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) · **For:** Ammar Mughamis (PO) · **PRD:** Confluence 943128585 v146 ("Draft v1.3", 20 Dec 2026) · **Design:** claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 · **Format chosen at intake:** the claude.ai question page (`build/po-question-page/`). **Status: not sent.**

147 open questions, numbered 1 to 147. 119 of them hold 157 draft test cases; the others hold none (the cases follow the PRD as written, and the answer only confirms it or adds checks). Merged from the nine drafting workers' lists: 4 pairs raised twice were merged into one question each, one question was added for design board 19.10, and the 3 questions a worker had already withdrawn are in the appendix. Each question names the PRD ids, what is unclear, why it matters to a tester, the possible answers, our recommendation with its reason, and the draft test cases held until you answer. Held cases carry the line "AUTOMATION: HOLD - waiting on the PO (question N)".

---

## Question 1 — How a placed part's line stops being approved

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R29
- **Held cases:** PR-S1-16

- **What is unclear:** the PRD says: “A part whose PO line is placed stays here until it is received or its placement is undone or cancelled, even if its line is no longer approved.”
- **Why it matters to a tester:** To test this a tester must take the approval off a line whose part is already ordered. We could not find in the PRD how a line becomes unapproved after approval.
- **Possible answers:**
  - a) Staff can take the approval off a line on the work order today (say how), and the part stays on Receive.
  - b) A line cannot lose its approval once a part is placed; the sentence only guards a rare data case, and no case is needed.
  - c) Something else (please describe).
- **Recommended answer:** a, with the exact way to remove approval, so the case can be run as written.

---

## Question 2 — Which tab an estimate's parts go to

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R29
- **Held cases:** PR-S1-18

- **What is unclear:** the PRD says: “The Requested and Auth To Order tabs list parts on estimates and on work orders and part sales that aren’t invoiced or paid”
- **Why it matters to a tester:** Auth To Order holds parts on approved work-order lines. An estimate's lines are not usually approved work-order lines, so a tester cannot tell when an estimate part should be on Auth To Order.
- **Possible answers:**
  - a) An approved line on an estimate puts its part on Auth To Order, as on a work order.
  - b) Estimate parts only ever show on Requested; the Auth To Order mention does not apply to estimates.
  - c) Something else.
- **Recommended answer:** a, because the sentence names both tabs for estimates.

---

## Question 3 — Does Search match part of a word?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R4
- **Held cases:** PR-S1-29

- **What is unclear:** the PRD says: “Staff find purchasing needs with Search, which matches part number, description, vendor, PO number, work-order or part-sale number and customer”
- **Why it matters to a tester:** Testers need to know whether typing part of a number (for example the middle of a part number) should find the part, and whether upper or lower case matters.
- **Possible answers:**
  - a) Search matches any part of the text, ignoring case.
  - b) Search matches the start of the text only, ignoring case.
  - c) Search needs the full value.
- **Recommended answer:** a, as the work orders list search works that way today and staff often know only part of a number.

---

## Question 4 — What "vendor-confirmed cancellation" means for the Overdue pill

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R7, S5-R5
- **Held cases:** PR-S1-40

- **What is unclear:** the PRD says: “Flag only the quantity still due and clear its flag on arrival or vendor-confirmed cancellation.”
- **Why it matters to a tester:** The case cancels the rest of a part with Cancel (S5-R5) and expects the pill to clear. If a vendor confirmation is a separate step, the case needs that step added.
- **Possible answers:**
  - a) Cancel on the Receive tab or PO detail is the vendor-confirmed cancellation; the pill clears.
  - b) A separate vendor confirmation is needed (please name it).
- **Recommended answer:** a, because Cancel is the only cancellation the PRD describes for an unreceived quantity.

---

## Question 5 — How the Overdue pill shows on a partly received part

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R7
- **Held cases:** PR-S1-41

- **What is unclear:** the PRD says: “Flag only the quantity still due”
- **Why it matters to a tester:** On a part with 1 of 3 received, a tester cannot tell what on screen shows that only the 2 still due are flagged.
- **Possible answers:**
  - a) The pill shows on the row as usual; "2 remaining" next to it is enough to show only those are flagged.
  - b) The pill names the quantity, for example "2 overdue 10 days" (please give the words).
- **Recommended answer:** a, because the Status column already shows "[N] remaining" beside the pill.

---

## Question 6 — Kept sort when the sorted column is not on the next tab

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R10
- **Held cases:** PR-S1-49

- **What is unclear:** the PRD says: “Keep the sort while staff switch between Requested, Auth To Order and Receive.”
- **Why it matters to a tester:** Margin is only on Requested and PO Created only on Receive. A tester sorting by one of them and switching tabs needs to know which order to expect.
- **Possible answers:**
  - a) The tab falls back to oldest first, and the kept sort comes back when staff return to a tab that has the column.
  - b) The tab falls back to oldest first and the kept sort is dropped.
  - c) Something else.
- **Recommended answer:** a, so the sort staff chose is not lost by looking at another tab.

---

## Question 7 — What "the Inventory group" is

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R24
- **Held cases:** PR-S1-52

- **What is unclear:** the PRD says: “The Inventory group always stays first, whatever the sort.”
- **Why it matters to a tester:** Story 1 does not describe an Inventory group in work-order grouping. Testers need to know which group this is and on which tabs it appears.
- **Possible answers:**
  - a) On Requested, Auth To Order and Receive grouped by work order, parts going to Inventory form one group named "Inventory", always first.
  - b) It is the Inventory tab's own grouping and the sentence does not apply to other tabs.
  - c) Something else.
- **Recommended answer:** a, because the Receive tab lists inventory-PO parts that have no work order to group under.

---

## Question 8 — Group By after reopening Tasks from the menu

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R18, S1-R45
- **Held cases:** PR-S1-60

- **What is unclear:** the PRD says: “The choice stays while staff switch tabs. … Opening Tasks from the menu always starts groups collapsed.”
- **Why it matters to a tester:** S1-R18 says what is kept when coming back with Back, but not whether Group By resets when Tasks is opened from the menu.
- **Possible answers:**
  - a) Opening Tasks from the menu always starts on "Group By: Work Order".
  - b) The last Group By choice is kept even from the menu.
- **Recommended answer:** a, because S1-R45 says "Tasks opens on Work Order".

---

## Question 9 — Which Save tooltip shows when a row is unchanged and also incomplete

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R21
- **Held cases:** PR-S1-75, PR-S1-78

- **What is unclear:** the PRD says: “Save is disabled while the row lacks a description or a quantity, or on the Requested tab a sell price, with the tooltip “Still needed: [fields].”, and while nothing on the row has changed, with the tooltip “No changes to save.””
- **Why it matters to a tester:** Every Requested row lacks a description, quantity or sell price, so an untouched Requested row meets both conditions. The same happens with the bar's Save when ticked rows are unchanged and lack a sell price.
- **Possible answers:**
  - a) "No changes to save." shows until something is typed, then "Still needed: …".
  - b) "Still needed: …" always wins when a field is missing.
- **Recommended answer:** b, because it tells staff what to enter to quote the part.

---

## Question 10 — Does a work order edit appear on an open Tasks page without a refresh?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R12, S1-R19
- **Held cases:** PR-S1-84

- **What is unclear:** the PRD says: “an edit saved on the work order shows on Tasks at once”
- **Why it matters to a tester:** A tester needs to know whether to expect the change on a Tasks page that is already open, or only after Tasks is opened again or refreshed.
- **Possible answers:**
  - a) It appears on an open Tasks page without any refresh.
  - b) It appears the next time Tasks loads or refreshes its list.
- **Recommended answer:** b, unless live updates are planned, because S1-R12 already describes list refreshes.

---

## Question 11 — Five or two decimals for costs on Tasks

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R19
- **Held cases:** PR-S1-85

- **What is unclear:** the PRD says: “Tasks shows the PO line’s cost to five decimals when one exists; otherwise the work-order part’s cost to two decimals. … Costs keep two decimals.”
- **Why it matters to a tester:** The same requirement asks for five decimals and then says costs keep two. A tester checking a $1.23456 PO line cannot tell which to expect.
- **Possible answers:**
  - a) A PO line cost shows five decimals on Tasks; a cost typed on Tasks is saved with two decimals.
  - b) All costs on Tasks show two decimals.
- **Recommended answer:** a, which reads both sentences together.

---

## Question 12 — Acting while a save or Order is still running

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R21, S2-R14
- **Held cases:** PR-S1-95, PR-S2-11

- **What is unclear:** the PRD says: “Edits are held on the row until staff choose Save … When staff choose Order, record the order for the ticked parts straight away”
- **Why it matters to a tester:** The PRD does not say what happens if staff type in a row, or tick another part, before a Save or Order finishes.
- **Possible answers:**
  - a) The row or table is locked until the save finishes.
  - b) New edits and ticks are allowed and kept as new unsaved changes; only what was saved is saved.
- **Recommended answer:** a, which avoids a half-saved row.

---

## Question 13 — Where a line goes after its vendor is changed on Receive

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R43, S2-R14
- **Held cases:** PR-S1-99

- **What is unclear:** the PRD says: “A vendor change moves only that line.”
- **Why it matters to a tester:** The part is already on a placed PO for the old vendor. A tester needs to know whether it moves to another vendor order on the same PO, to a new PO, or back to Draft.
- **Possible answers:**
  - a) It moves to a vendor order for the new vendor on the same PO, still placed.
  - b) It moves to a new PO for the new vendor.
  - c) Something else.
- **Recommended answer:** a, because the work-order PO stays one PO per work order (S2-R14).

---

## Question 14 — Leaving Tasks by reloading or closing the page with unsaved rows

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-N1, S1-R52, S1-R53
- **Held cases:** PR-S1-105

- **What is unclear:** the PRD says: “Leaving Tasks, switching tabs or choosing Receive while any row is unsaved asks once … Unsaved edits are never kept.”
- **Why it matters to a tester:** The prompt only offers Keep Editing and Save Changes. Testers need to know whether reloading, closing the browser tab or switching location also prompts, and whether there is a way to leave without saving.
- **Possible answers:**
  - a) Reload, close and location switch show the browser's own leave warning; leaving then drops the edits.
  - b) They leave without any prompt and drop the edits.
  - c) Add a Discard option to the prompt.
- **Recommended answer:** a, so edits are not lost silently.

---

## Question 15 — Does typing back the saved value remove "Unsaved"?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R21, S1-R51
- **Held cases:** PR-S1-106

- **What is unclear:** the PRD says: “A row with unsaved edits shows an amber “Unsaved” beside its Save button until it is saved.”
- **Why it matters to a tester:** If staff type a value and then type the original back, the row has no real change. Testers need to know whether "Unsaved" stays.
- **Possible answers:**
  - a) "Unsaved" goes away and Save shows "No changes to save."
  - b) "Unsaved" stays until Save.
- **Recommended answer:** a, because S1-R21 judges changes against the saved values.

---

## Question 16 — "A part number not already used at this location" and Part Library parts

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R48
- **Held cases:** PR-S1-119

- **What is unclear:** the PRD says: “It needs a part number not already used at this location … Typing in Part number lists matching Part Library parts”
- **Why it matters to a tester:** It is unclear whether a Part Library part that is not yet stocked at this location can be chosen for an Inventory stock order, or only a brand-new number.
- **Possible answers:**
  - a) A Part Library part not stocked at this location is allowed; only a number already stocked here is refused.
  - b) Only a new number is allowed for Inventory.
- **Recommended answer:** a, because the refusal message says "already exists at this location".

---

## Question 17 — How Add Part shows to staff who cannot add Inventory parts

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R48
- **Held cases:** PR-S1-122

- **What is unclear:** the PRD says: “Adding or removing it needs Vendor and order management › Create & Edit”
- **Why it matters to a tester:** A tester needs to know what a user without that permission sees: Add Part hidden, disabled with a tooltip, or open with Inventory missing from Destination.
- **Possible answers:**
  - a) Add Part stays usable for work orders and part sales; Inventory is not offered in Destination, and vendor-group + Add Part links are hidden.
  - b) Add Part is disabled with a tooltip.
  - c) Something else.
- **Recommended answer:** a, because the same button also adds job parts.

---

## Question 18 — Which name the Assignee chip shows first

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R57
- **Held cases:** PR-S1-129

- **What is unclear:** the PRD says: “the Assignee chip reads “Assignee: [first choice]”, adding “, +[N]” for more.”
- **Why it matters to a tester:** "First choice" could be the first name ticked or the first in the menu's order.
- **Possible answers:**
  - a) The first name ticked.
  - b) The first ticked name in the menu's order.
- **Recommended answer:** a, which matches the words "first choice".

---

## Question 19 — What a technician's request is, and when a part is Unassigned

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R22
- **Held cases:** PR-S1-131

- **What is unclear:** the PRD says: “A technician’s request doesn’t count. A part nobody has acted on has no assignee.”
- **Why it matters to a tester:** Adding a part counts as acting, so a tester needs to know how a technician requests a part and how to create a part with no assignee.
- **Possible answers:**
  - a) A part a technician adds or requests from the work order (say where) has no assignee until other staff act on it.
  - b) Something else (please describe).
- **Recommended answer:** a, with the screen named, so the Unassigned filter can be tested.

---

## Question 20 — Where a new PO or draft is highlighted on Tasks

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R36, S1-R56
- **Held cases:** PR-S1-138

- **What is unclear:** the PRD says: “Saving a new PO or a draft highlights its row the same way.”
- **Why it matters to a tester:** Tasks has no New PO button in its toolbar (S1-R36), and drafts show in the Drafts modal. A tester needs to know which row is highlighted and where.
- **Possible answers:**
  - a) The new draft's row in the Drafts modal is highlighted.
  - b) The new PO's group on the Receive tab is highlighted.
  - c) Both, depending on whether it is a draft or placed.
- **Recommended answer:** c, naming where New PO opens from on Tasks.

---

## Question 21 — How long the New pill shows

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R41
- **Held cases:** PR-S1-139

- **What is unclear:** the PRD says: “A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day.”
- **Why it matters to a tester:** "One working week" could be 5 working days or 7 calendar days, and the time zone is not named.
- **Possible answers:**
  - a) 5 working days (Monday to Friday) from release day, in the location's time zone.
  - b) 7 calendar days.
- **Recommended answer:** a, matching the words "working week".

---

## Question 22 — Does a Quoted part go back to Requested when its sell price is cleared?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R17
- **Held cases:** PR-S1-140

- **What is unclear:** the PRD says: “A part is Quoted once it has a description, a quantity and a sell price. … Until then the part is Requested.”
- **Why it matters to a tester:** Quoting is shown one way only. Testers need to know whether clearing the sell price on the work order puts the part back on Requested.
- **Possible answers:**
  - a) Yes, it becomes Requested and shows on the Requested tab again.
  - b) No, once Quoted it stays Quoted.
- **Recommended answer:** a, because the status follows the part's details.

---

## Question 23 — Words for empty and not-yet-possible states (Tasks tabs and other screens)

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-N2, S1-R12, S2-R20
- **Held cases:** PR-D-82, PR-S1-141

**What is unclear.** S1-N2 says "An empty worklist is not shown as a loading failure.", but only the Inventory tab's empty message is given (S2-R20). The design has its own words for many empty or not-yet-possible states: "No work orders match." (Tasks search), "No parts to receive.", "No parts to order.", "Tick Auth To Order parts.", "Nothing left to receive on the selected purchase orders.", "Tick the purchase orders to receive, then choose Receive.", "No vendor invoices yet. Save a receipt to create one.", "This invoice has no delivery items yet.", "No vendors match.", "No part found for [number]", "The parts below were not refreshed.", and the toast "Added [part] to [work order], line [n]. It is in Auth To Order." No words are drawn or written for an empty Requested tab.
**Why it matters to a tester.** Testers need exact words for every empty tab and state, so they can tell an empty list from a page that failed to load.
**Possible answers.**
- a) Accept the design's words, add them to the PRD's message list, and give the words for an empty Requested tab.
- b) Give other words (for example one sentence per Tasks tab, in the style of the Inventory tab's message).
- c) Some of these states show no message (please say which).
**Recommended answer:** (a). The design's wording is clear and in the PRD's style; putting it in the PRD lets the cases quote it, and the Requested tab is the only tab still without words.

---

## Question 24 — No Parts Yet group in vendor grouping

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R49
- **Held cases:** PR-S1-143

- **What is unclear:** the PRD says: “On the Receive tab, a placed PO with no lines shows as its own group, open, labelled with its PO number and “No Parts Yet”.”
- **Why it matters to a tester:** It is unclear whether the empty PO also shows when the Receive tab is grouped by vendor, and how.
- **Possible answers:**
  - a) It shows the same way, as its own group, in vendor grouping.
  - b) It shows only in work-order grouping.
- **Recommended answer:** a, so staff do not lose sight of a placed order.

---

## Question 25 — A $0.00 cost on Auth To Order

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R20, S2-R23
- **Held cases:** PR-S1-144

- **What is unclear:** the PRD says: “Its row then shows “No cost yet” in the cost cell.”
- **Why it matters to a tester:** A part can have a $0.00 cost. A tester needs to know whether that shows "$0.00" or "No cost yet".
- **Possible answers:**
  - a) "$0.00": a cost was entered.
  - b) "No cost yet".
- **Recommended answer:** a, because S2-R23 treats $0.00 as a stored cost.

---

## Question 26 — Confirmation when one Order places parts on several POs

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-R14
- **Held cases:** PR-S2-04

- **What is unclear:** the PRD says: “After the save, a message names what was ordered and the PO, for example “Ordered 4 parts on PO S2-1042 (Napa).”, with Open PO S2-1042 for each PO.”
- **Why it matters to a tester:** When two work orders' parts are ordered at once, a tester needs to know whether one toast lists both POs or one toast shows per PO.
- **Possible answers:**
  - a) One toast with one line and one Open PO link per PO.
  - b) One toast per PO.
- **Recommended answer:** a, so the confirmations do not stack.

---

## Question 27 — Teammate check on the Inventory tab

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-E5, S2-R13, S2-R15
- **Held cases:** PR-S2-08

- **What is unclear:** the PRD says: “While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator.”
- **Why it matters to a tester:** Filters are Inventory parts and the radiator and brake pads are Auth To Order parts, but ticks clear on a tab switch (S2-R13), so they cannot be ticked together. It is also unclear whether the check covers Inventory parts at all.
- **Possible answers:**
  - a) The check also applies on the Inventory tab; the example's filters are a separate order.
  - b) The check applies only to Auth To Order.
- **Recommended answer:** a, so an inventory part is not ordered twice.

---

## Question 28 — When Refresh shows and where

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-R10, S2-R15
- **Held cases:** PR-S2-12

- **What is unclear:** the PRD says: “When the underlying order changes, offer Refresh to load the latest details and keep staff’s entries.”
- **Why it matters to a tester:** Testers need to know how Tasks notices the change, where Refresh appears, and where the validation error shows.
- **Possible answers:**
  - a) On Save or Order, if the record changed since the list loaded, a message with Refresh shows beside the action.
  - b) Something else (please describe).
- **Recommended answer:** a, which matches how S2-R15 checks at Order.

---

## Question 29 — What shows when staff type more than the line needs

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-R18
- **Held cases:** PR-S2-13

- **What is unclear:** the PRD says: “Staff can’t order more than the line still needs”
- **Why it matters to a tester:** No message or behaviour is given, so a tester cannot judge the result.
- **Possible answers:**
  - a) Order is disabled with a tooltip such as "Only [N] still needed." (please give the words).
  - b) The quantity field will not accept more than the remaining need.
- **Recommended answer:** a, with the exact words, so the case can quote them.

---

## Question 30 — Add Part to an invoiced destination, and the destination's permission

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R4, S2-R29
- **Held cases:** PR-S2-24

- **What is unclear:** the PRD says: “It needs Vendor and order management › Create & Edit and the destination’s ordering permission (S16-R4). On an invoiced or paid work order or part sale it is disabled”
- **Why it matters to a tester:** Add Part is disabled by the PO's own job, but staff can choose another destination. Testers need to know what happens when the chosen destination is invoiced, or when they lack its ordering permission.
- **Possible answers:**
  - a) Invoiced or paid jobs, and jobs the user cannot order for, are not offered in Destination.
  - b) They are offered but saving shows a message (please give the words).
- **Recommended answer:** a, so staff cannot start an entry that will be refused.

---

## Question 31 — Bar count wording when no ticked part is in a collapsed group

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-R25
- **Held cases:** PR-S2-54

- **What is unclear:** the PRD says: “the count then says so, for example “12 parts selected, 8 in collapsed groups”.”
- **Why it matters to a tester:** Only the collapsed-group form is given. A tester needs the exact words for, say, 1 part with none collapsed.
- **Possible answers:**
  - a) "1 part selected" / "2 parts selected".
  - b) Other words (please give them).
- **Recommended answer:** a, the same sentence without the second half.

---

## Question 32 — How the block on buying a placed part again shows

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-N1
- **Held cases:** PR-S2-57

- **What is unclear:** the PRD says: “Placed or received parts can’t be bought again by adding them to another PO.”
- **Why it matters to a tester:** A tester needs to know what stops it: the part is not offered in Add Part, or a message shows.
- **Possible answers:**
  - a) The already placed need is not offered as a destination line; staff can still add a new part line.
  - b) A message shows (please give the words).
- **Recommended answer:** a, which keeps Add Part simple.

---

## Question 33 — What "confirming a draft" means

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-N3
- **Held cases:** PR-S2-59

- **What is unclear:** the PRD says: “Reviewing or confirming a draft does not place the order.”
- **Why it matters to a tester:** We could not find a Confirm action for drafts. A tester needs to know which screen action this is.
- **Possible answers:**
  - a) It means Save & Close or Save as Draft on a draft; neither places it.
  - b) A separate action (please name it).
- **Recommended answer:** a.

---

## Question 34 — Ordering a part with no vendor: work order vs Tasks

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R25, S4-R15
- **Held cases:** none (cases follow the PRD as written)

- **What is unclear:** the PRD says: “S1-R25: Order is disabled for a ticked part with Vendor Missing … S4-R15: A part with no vendor can be ordered, as today, and staff choose its vendor in Receive”
- **Why it matters to a tester:** The same part can be ordered without a vendor on the work order but not on Tasks. Cases follow the PRD as written and are not held; please confirm the difference is intended.
- **Possible answers:**
  - a) Intended: Tasks needs a vendor, the work order keeps today's behaviour.
  - b) Tasks should also allow it.
  - c) The work order should also block it.
- **Recommended answer:** a, which is what both requirements say.

---

## Question 35 — Story 3 "Obtain and share the PO reference": which PO a work-order part lands on

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R22, S3-R17, S3-R2, S3-R21, S3-R22
- **Held cases:** PR-S3-11, PR-S3-45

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
**Recommended answer:** (a) for both parts. Reason: it keeps "one PO per work order" true and avoids an empty Draft that staff did not create on purpose; "the reserved number is released" reads as the reserved PO going away.

---

## Question 36 — Story 3: alternate numbering and a reserved Draft that becomes a job's PO

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R12, S3-R17, S3-R2
- **Held cases:** PR-S3-46

**What is unclear.** S3-R17: "It then takes the destination's PO number under S3-R2." Under S3-R2 with alternate numbering on, a work-order PO gets "one separate generated
number". The PRD does not say whether a reserved Draft (which already has its own generated number) keeps that number or gets a new A number. A review note (IT-108)
said "under alternate numbering the reserved number stays released"; the PRD v146 text does not repeat it.
**Why it matters.** The tester must know which number to expect on the PO after the part is added.
**Possible answers.** a) The PO gets a new A number and the reserved number is never used again. b) The PO keeps its reserved number as the work order's PO number. c) Other.
**Recommended answer:** (a). Reason: S3-R17 says the reserved number is released in every case, and S3-R12 says alternate numbers use the letter A, which a reserved inventory-style number does not.

---

## Question 37 — Story 3: when the number is reserved, and is there a next-number preview

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R1, S3-R3, S3-R4, S3-R8
- **Held cases:** PR-S3-20, PR-S3-22

**What is unclear.** S3-R1 "Assign the reference immediately when staff reserve a separate PO"; S3-R3 "Where a next-number preview is available … refresh it each time the
new PO action opens"; S3-R8 "Do not show the preview as an assigned reference". The §8 confirmation text already shows "PO [PO number] is saved as a Draft" before
Save as Draft is clicked. It is not stated (i) at which click the number is reserved (opening New PO, Save & Close, or Save as Draft), and (ii) whether a preview is shown
in the New Purchase Order window at all (the design draws none).
**Why it matters.** The failure message "The PO number could not be reserved." can only be tested at the click that reserves the number; a preview case can only exist if there is a preview.
**Possible answers.** a) Reserved when Save & Close opens the confirmation; no preview. b) Reserved on Save as Draft; the confirmation shows a preview. c) Reserved on opening New PO; preview shown in the window.
**Recommended answer:** (a). Reason: the confirmation names a real number that staff can quote (S3-R4), and the design shows no preview.

---

## Question 38 — Story 3: "Destination Missing" and "more than one" in the Drafts window

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R14, S3-R15, S3-R23
- **Held cases:** PR-S3-04, PR-S3-33

**What is unclear.** S3-R15: each row shows "what is missing (Vendor Missing, Parts Missing, Destination Missing, Freight Hold, or more than one)". S3-R23: on New PO a line's
Destination "starts as Inventory". (i) How should the cell look when more than one item is missing (both names, a count, other)? (ii) Can staff clear the Destination box on a
New PO line so the line has no destination, and does Save & Close then open the "Save now and add the details later?" confirmation?
**Why it matters.** The tester needs the exact text to compare, and a way to make a line with no destination.
**Possible answers.** a) The cell lists each missing item, comma-separated; the Destination box can be cleared and the confirmation then opens. b) The cell shows a count such as "2 missing"; the box cannot be cleared. c) Other.
**Recommended answer:** (a). Reason: listing the names tells staff what to add without opening the PO, and S3-R14 already treats "a part with no destination" as a reason for the confirmation.

---

## Question 39 — Story 5 "Correct preparation and resolve actual commitments": a part sent back to Receive with ordering off

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R15, S4-R1, S5-R14, S5-R16, S5-R25
- **Held cases:** PR-S5-63

**What is unclear.** With Require Ordering Parts off, S5-R25 / S5-R14 / S5-R16 send a part "to the Receive tab" instead of Auth To Order (S1-R15). S5-R16 says the undone
line "stays on the PO as Draft"; S5-R25 says the item is removed from the PO. It is not stated whether, after Remove Item or Delete PO with the setting off, the part on the
Receive tab is on a PO line again (Draft, or a new line on the job's PO) or on no PO.
**Why it matters.** The tester has to know what the PO and the Receive row should show afterwards.
**Possible answers.** a) The part goes back on the job's PO as a new line, as approval does with the setting off (S4-R1). b) The part is on no PO until it is received. c) Other.
**Recommended answer:** (a). Reason: with the setting off, approval "creates or reuses the job's PO even if the vendor is blank" (S4-R1), so a part on the Receive tab normally has a PO line.

---

## Question 40 — Story 5: how a tester sees that a credited sale cannot be credited again

- **Feature squad:** PO and Receiving
- **PRD ids:** S5-N7, S5-R24
- **Held cases:** PR-S5-62

**What is unclear.** S5-N7: "If the customer was already credited for a part, receiving its replacement doesn't let the same sale be credited again (S5-R24)." The PRD does not
name the screen or the message that stops the second credit.
**Why it matters.** Without the screen and the words, the tester cannot judge pass or fail.
**Possible answers.** a) The credit action is not offered for that part on the invoice. b) It is offered but refused with a message (please give the words). c) Other.
**Recommended answer:** (a). Reason: hiding an action that must never succeed avoids a message nobody can act on.

---

## Question 41 — Story 4 "Hold estimates and confirm actual placement": receiving a Draft line without the ordering permission

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R20, S16-R4, S4-R9
- **Held cases:** PR-S4-11

**What is unclear.** S4-R9: staff "with the destination's ordering permission (S16-R4) and the line's receiving permission (S16-R20) can confirm the order and receive the actual
quantities together". It does not say what a user who can receive the line but has no ordering permission sees for a **Draft** line in Receive Parts.
**Why it matters.** The negative case needs a stated outcome.
**Possible answers.** a) The Draft line shows read-only and is not saved, like a line the user cannot receive (S16-R20). b) The Draft line is not listed. c) Other.
**Recommended answer:** (a). Reason: it matches the read-only rule S16-R20 already gives.

---

## Question 42 — Story 4: a way back after Order Details Complete

- **Feature squad:** PO and Receiving
- **PRD ids:** S2-R29, S4-R14
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** S4-R14: "clear it [Parts Missing] only when staff complete and save that original order's details with Order Details Complete". No requirement says how staff go back after Order Details Complete was clicked before every phoned-in part was entered. S2-R29 says a part added afterwards "is a later purchase".
**Why it matters.** Our zero-leak check needs a way back for every one-way change, or a confirmed "none".
**Possible answers.** a) There is no way back: a forgotten part is added as a later purchase (Draft line, then Order). b) Staff can reopen the original order's details (please name the control). c) Other.
**Recommended answer:** (a). Reason: it follows S2-R29 and keeps the confirmed order time honest.

---

## Question 43 — Stories 3 and 4: failure messages for three saving actions

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R12, S3-R14, S3-R8, S3-R9, S4-R10, S4-R14, S5-R10
- **Held cases:** PR-S3-30, PR-S4-27, PR-S4-28

**What is unclear.** The PRD gives a failure message for reserving (S3-R8), emailing (S3-R9), Order (S4-R10) and the Story 5 changes (S5-R10), but none for:
(i) **Order Details Complete** (S4-R14), (ii) **Save & Close that saves a placed PO** (S3-R14), (iii) saving the **Alternate purchase order numbering** switch (S3-R12).
**Why it matters.** Every saving action needs a failure case that the tester can compare with exact words.
**Possible answers.** a) (i) and (ii) use "Placement could not be confirmed. Check the PO and try again."; (iii) uses today's Settings save error. b) All three use "The change could not be saved. Your entries are kept." with Try Again. c) Other words (please give them).
**Recommended answer:** (a) for (i) and (ii), and today's Settings behaviour for (iii). Reason: (i) and (ii) confirm placement, which S4-R10 already words; the switch is on today's Settings page.

---

## Question 44 — Stories 3 and 4: saving with nothing changed (confirmation only)

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R14, S3-R20, S4-R16
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** The PRD does not say what happens when staff save with nothing changed: a reopened Draft saved again (S3-R20), the Add Part window saved with no new part
(S4-R16), or the numbering switch turned on and back off.
**Why it matters.** Our cases expect "no error, nothing changes, the Draft keeps its number"; please confirm.
**Possible answers.** a) Yes: no error and no change. b) Saving with nothing changed is blocked (please give the words). c) Other.
**Recommended answer:** (a). Reason: it is today's behaviour on other ShopView forms and matches S3-R14 ("Cancel returns to the modal with the entries kept").

---

## Question 45 — Story 5: the second sentence of the "can't go back" tooltip

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R2, S5-N5, S5-R5
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** §8 for S5-N5: "Some ticked parts can't go back: their vendor order has received parts. Cancel them on the PO instead." — "Show the second sentence only to
staff with Vendor and order management › Delete." But S5-R5 / S16-R2 say Cancel "needs only the right to receive the line", not the Delete right. So a user who can use
Cancel may not be told about it, and a user told about it may be unable to receive.
**Why it matters.** A tester checks the tooltip per role; the two requirements point different ways.
**Possible answers.** a) Keep as written (second sentence only with Delete). b) Show the second sentence to staff who can receive the line. c) Other.
**Recommended answer:** (b). Reason: the sentence points to Cancel, and Cancel is governed by the receive right.

---

## Question 46 — Stories 3, 4 and 5: actions that overlap in time

- **Feature squad:** PO and Receiving
- **PRD ids:** S3-R14, S4-R18, S5-N4
- **Held cases:** PR-S3-52, PR-S4-29, PR-S5-18

**What is unclear.** The PRD does not say what happens when:
(i) staff close the New Purchase Order window while Save & Close is still saving (S3-R14);
(ii) staff click Order Details Complete while a part in the Add Part window is still saving (S4-R18 only covers unsaved parts);
(iii) one user opens Cancel for "the 4 not yet received" while another user receives 2 of them, then the first user confirms (S5-N4: "Cancellation cannot exceed the still-unreceived balance").
**Why it matters.** Each needs a stated result for the tester to compare.
**Possible answers.** a) (i) the save completes and its toast shows on the page underneath; (ii) Order Details Complete waits until the save finishes, then clears the flag; (iii) the cancel is refused with "The change could not be saved. Your entries are kept." and the dialog shows the new balance. b) Other results (please describe).
**Recommended answer:** (a). Reason: each keeps what was really saved or received and never cancels received units.

---

## Question 47 — Title of Receive opened from a Purchase Orders row (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R25
- **Held cases:** PR-S6-12

- **Unclear:** S6-R25 says *"Opened from a PO, it is titled “Purchase Order [number]” and shows the Purchase Order Details card … From every other entry point it is titled “Receive Parts”."* The entry list names "PO detail" and "a row’s Receive button on the Purchase Orders list" separately, so it is not clear which group a list row belongs to.
- **Why it matters:** the tester needs to know which title and whether the details card should show.
- **Answers:** (a) a list row counts as "opened from a PO": title "Purchase Order [number]" with the details card; (b) a list row counts as "every other entry point": title "Receive Parts", no card.
- **Recommendation:** (a). The row acts on one PO, so it behaves like the PO receive page it replaces.

---

## Question 48 — Where saving returns after a PO's final receipt (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R10, S6-R25
- **Held cases:** PR-S6-31

- **Unclear:** S6-R25 says *"Saving or closing it returns staff to that page, for example the work order, or Tasks."* S6-R10 says *"After its final receipt, open Vendor Invoices searched by that PO’s number, with all linked vendor invoices."*
- **Why it matters:** after a PO's last receipt from PO detail the tester needs one expected page.
- **Answers:** (a) S6-R10 applies: the final receipt opens Vendor Invoices searched by the PO number (staff without access return to PO detail); (b) S6-R25 applies: always back to PO detail.
- **Recommendation:** (a). S6-R10 is the more specific rule and names this exact case.

---

## Question 49 — Where staff search for a PO line by part number, and the unpicked-match message (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R38, S6-R5, S6-R6
- **Held cases:** PR-S6-42

- **Unclear:** S6-R5 *"Staff can find an existing PO by vendor or part number … staff pick one under S6-R6."* S6-R6 *"Search suggestions show outstanding ordered parts first, then requested parts on open jobs and part sales. When an invoice line matches more than one PO or need, show every match and require staff to pick one before saving."* No screen is named for the suggestions and pick step, and no message is given while a match is unpicked.
- **Why it matters:** the tester cannot find the suggestions or judge the "must pick" result without the screen and the words.
- **Answers:** (a) the Purchase Orders list search (listed in the changes from today) holds the S6-R5 search, and the S6-R6 suggestions and pick are on Receive Parts — please give the screen and the disabled-button tooltip words; (b) both are on the Purchase Orders list only; (c) another screen.
- **Recommendation:** (a), with a tooltip in the S6-R38 style such as "Choose which order this part is for."

---

## Question 50 — Quick Receive: words of the greyed-out Receive Parts tooltip

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R38, S6-R46
- **Held cases:** PR-D-67, PR-S6-74

**What is unclear.** S6-R46 says the tooltip "says what is still needed, as in S6-R38". S6-R38 names the first thing missing in fixed words (for example "Enter the vendor invoice number."), but has no words for a missing vendor, part number, description, quantity, destination, Sell Price or a negative amount. The design shows one tooltip listing everything still needed, for example "Still needed: Vendor from the list, Vendor Invoice #, at least one part." or "Still needed: Vendor Invoice #, at least one part.", and field texts such as "Choose a vendor from the list.", "Description is required.", "Part number is required", "Quantity must be above 0.", "Sell price is required", "Cost and sell price must be numbers of 0 or more." and "Add at least one part."
**Why it matters to a tester.** The tester compares the tooltip word for word and cannot check it without the words for each gap.
**Possible answers.**
- a) One tooltip lists everything still needed, as the design draws; please give the exact words and their order (the order of the fields on screen).
- b) One message for the first thing missing, in S6-R38's style; please give the words for each gap.
- c) One general tooltip, such as "Fill in every part line."
**Recommended answer:** (a). Listing everything at once saves staff guessing in a long form; with the exact words, in the order of the fields on screen, the PRD and the cases can quote them.

---

## Question 51 — Where a five-decimal unit cost is reopened, and a sixth decimal (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R22
- **Held cases:** PR-S6-49

- **Unclear:** S6-R22 *"$1.23456 remains $1.23456 when staff save and reopen the receipt."* It does not name where a saved receipt is reopened (vendor invoice page, Edit Vendor Invoice, Continue Receiving), nor what a sixth decimal does.
- **Why it matters:** the tester needs the screen to check the reopened value.
- **Answers:** (a) the vendor invoice page and Edit Vendor Invoice both show five decimals; a sixth decimal cannot be typed; (b) only Continue Receiving shows it; (c) a sixth decimal is rounded.
- **Recommendation:** (a).

---

## Question 52 — Which screen moves, splits or reassigns a part line to another job

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R3, S7-R10, S7-R18, S15-R3
- **Held cases:** PR-S15-10, PR-S6-82, PR-S7-09

**What is unclear.** S6-R3: "If a single supplier line serves a work order and stock, prefill the matched split …". S7-R10: "A job-assignment correction requires the new destination’s ordering permission … Ten filters matched six to a job and four to stock may be changed to five and five." S7-R18: "Moving, splitting or reassigning a line to another job keeps it on its original vendor order and PO." S15-R3: "Moves retain both destinations and appear in affected work-order history." No screen, button or steps are named for making such a line, splitting it, or moving it to another job.
**Why it matters to a tester.** Without the screen and the action, the tester cannot set up or perform these cases.
**Possible answers.**
- a) Name the screen and steps, for example a Destination split on the Receive Parts line, and today's "Split work order" bulk action on the work order's lines for a move.
- b) This is not in the first release; these rules describe later behaviour and the cases are removed.
- c) Another action (please name it).
**Recommended answer:** (a) if it is in scope, using today's "Split work order" action for moves, which staff already know; otherwise (b), so the cases can be removed.

---

## Question 53 — Where a vendor credit names its vendor invoice and line (Story 7)

- **Feature squad:** PO and Receiving
- **PRD ids:** S7-R9
- **Held cases:** PR-S7-07

- **Unclear:** S7-R9 *"The vendor credit is a separate record that names the vendor invoice it started from and the line it credits."* The screen and field are not named.
- **Why it matters:** the tester needs to know where to look.
- **Answers:** (a) on the Returns › Credits row and the credit's own page, as "Vendor invoice [number]" and the part; (b) on the vendor invoice page only (linked credits, S13); (c) both.
- **Recommendation:** (c), so a credit can be traced from either side.

---

## Question 54 — How a receipt stops matching its vendor or location, and how staff resolve it (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-E2
- **Held cases:** PR-S6-59

- **Unclear:** S6-E2 *"If an entry-point context no longer matches the selected vendor or location, staff see “This receipt no longer matches the vendor or location you started from.” and must resolve it before saving."* It does not say what causes this (another tab switching location, a teammate changing the PO's vendor) or what "resolve" means.
- **Why it matters:** the tester needs a trigger and a way out to test the message.
- **Answers:** (a) switching location in another tab, or another user changing the PO's vendor, triggers it; staff close the window and start again from the current location; (b) a different trigger or resolution — please describe.
- **Recommendation:** (a).

---

## Question 55 — Closing Receive Parts during a save, and Try Again pressed twice (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-N1
- **Held cases:** PR-S6-62

- **Unclear:** S6-N1 *"Retrying must not receive the same units twice."* The PRD does not say what X or Cancel does while a save is running, or whether Try Again is disabled while a retry runs.
- **Why it matters:** a tester can press X during a slow save; the expected result is needed.
- **Answers:** (a) X and Cancel are disabled until the save finishes; Try Again is disabled while retrying; (b) closing is allowed and the save finishes in the background.
- **Recommendation:** (a). It keeps the receipt from being saved without staff seeing the result.

---

## Question 56 — What vendor tax is worked out on (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R28
- **Held cases:** PR-S6-65

- **Unclear:** S6-R28 *"Vendor tax fills from the vendor’s tax rate and stays editable, as today."* It does not say whether the rate applies to parts only or also to freight and vendor charges.
- **Why it matters:** the tester needs the exact Tax figure.
- **Answers:** (a) parts only (5% of $200.00 parts with $40.00 freight = $10.00); (b) parts and freight ($12.00); (c) parts, freight and vendor charges.
- **Recommendation:** (a), as staff then adjust Tax to the vendor's invoice.

---

## Question 57 — Which PO "N Parts Waiting" opens when a work order has several POs (Story 12)

- **Feature squad:** PO and Receiving
- **PRD ids:** S12-R10, S13-R8, S6-R25, S7-R18
- **Held cases:** PR-S12-05

- **Unclear:** S12-R10 *"“N Parts Waiting” opens Receive Parts (S6-R25) for the work order’s PO."* A work order can list more than one PO after a line is moved (S7-R18, S13-R8).
- **Why it matters:** the tester needs to know which parts should show.
- **Answers:** (a) it opens the work order's own PO only; (b) it opens Receive Parts with the waiting parts of every PO the work order lists, one vendor at a time.
- **Recommendation:** (a), matching the review decision that the link always opens the work order's PO.

---

## Question 58 — Quick Receive and "an unordered part isn't received" (Stories 6 and 7)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R42, S7-R4
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S7-R4 *"An unordered … part delivered to this shop … isn’t received."* S6-R42 *"Quick Receive … receives parts that arrived with a vendor invoice before any PO was made."*
- **Why it matters:** both rules are tested; a reader could see them as opposite.
- **Answers:** (a) Quick Receive is the deliberate exception for parts the shop bought without a PO; S7-R4 covers parts the shop did not buy; (b) S7-R4 also limits Quick Receive.
- **Recommendation:** (a).

---

## Question 59 — Wording of the Quick Receive History entry (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R47
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S6-R47 *"its History records that Quick Receive created it."* The words are not given.
**Why it matters to a tester:** Testers compare the History entry word for word; without the words they can only check that some entry exists.
- **Answers:** (a) "Created by Quick Receive" with the user and time; (b) other words.
- **Recommendation:** (a).

---

## Question 60 — When "More than ordered" shows, and whether Qty Ordered changes (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R9
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S6-R9 *"On an open vendor invoice, if the vendor delivers and bills more of the same ordered part than remains on the PO, the line shows “More than ordered …”."* "On an open vendor invoice" could mean only Continue Receiving, or any receipt. It also does not say whether Qty Ordered changes after confirming.
**Why it matters to a tester:** A tester has to know on which receipts the "More than ordered" line can appear and what Qty Ordered should read after confirming.
- **Answers:** (a) any receipt that is not on a paid or closed vendor invoice; Qty Ordered stays at the original figure and the extra shows as received; (b) only Continue Receiving.
- **Recommendation:** (a).

---

## Question 61 — Which bin the bulk page uses for a part with several bins (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R4
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S6-R4 says staff choose the bin on Receive Parts, *"not on the bulk receive page"*, without saying where the quantity goes there.
**Why it matters to a tester:** A tester receiving a part with several bins on the bulk page has to know which bin's quantity should go up.
- **Answers:** (a) the part's default bin; (b) the bin last used.
- **Recommendation:** (a).

---

## Question 62 — What Receive Parts shows for an inventory PO with no lines (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R15, S6-R37
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S6-R15 *"Receive is offered on such a PO even with no lines. Staff add the parts with Add Part on PO detail."* Receive Parts has no Add Part (S6-R37).
**Why it matters to a tester:** A tester who chooses Receive on a PO with no lines needs to know what the window should show.
- **Answers:** (a) Receive Parts opens with an empty table and the save button disabled, tooltip "Tick the parts you received."; (b) Receive points staff back to Add Part.
- **Recommendation:** (a).

---

## Question 63 — Who can change Vendor on Receive Parts (Story 6)

- **Feature squad:** PO and Receiving
- **PRD ids:** S6-R2, S6-R37
- **Held cases:** none (cases follow the PRD as written)

- **Unclear:** S6-R37 *"Staff can change Vendor, as on today’s PO receive page."* No permission is named, while S6-R2 names permissions per entry point for a missing vendor.
**Why it matters to a tester:** Permission cases need one rule for who may change Vendor on Receive Parts.
- **Answers:** (a) the S6-R2 entry-point rules apply to changing a vendor too; (b) anyone who can receive the lines.
- **Recommendation:** (a).

---

## Question 64 — Price and notice when a part is received at a new cost: which rule applies at this feature's release

- **Feature squad:** PO and Receiving
- **PRD ids:** S9-R1, S9-R2, S9-R20
- **Held cases:** PR-INV-043, PR-INV-043-2, PR-S9-01, PR-S9-02, PR-S9-03, PR-S9-04, PR-S9-05, PR-S9-06, PR-S9-07, PR-S9-08, PR-S9-09, PR-S9-10, PR-S9-11, PR-S9-12, PR-S9-30, PR-S9-34, PR-S9-60

**What is unclear.** S9-R1, S9-R2 and the section 8 notice for S9-R1 keep today's rules until a later pricing release that the PRD names: a new cost keeps the line's own margin (new cost × current price ÷ previous cost), a price typed before the part had a cost is kept when its first cost arrives, and the notice reads "Updating the cost also updates the sell price to keep the margin." Your December 10 decision (review note R23, OP-1) moves receipts to the first-cost price and the shorter notice "Updating the cost also updates the sell price." from that later release onward. The development code we compared already prices the newer way. Which of the two releases reaches production first is not stated.
**Why it matters to a tester.** The expected results differ: a $60.00 cost / $90.00 price part received at $66.00 reads $99.00 under the margin rule; a typed $85.00 price is kept when the first cost is $50.00; and the notice words differ. A tester cannot tell on the day which set applies.
**Possible answers.**
- a) This feature reaches production first: test the margin rule, the kept typed price, the S9-R20 fixed-price rules and the longer notice as written.
- b) The later pricing release reaches production before or with this feature: testers expect the first-cost price and the shorter notice, and these cases are rewritten to it.
- c) Something else (please say which rules stay, or give the release order).
**Recommended answer:** (c), please give the release order (or the rules that stay): the PRD names a later pricing release, so only the order decides which expected results apply, and we release the held cases the same day.

---

## Question 65 — Story 10 — Rounding of freight shares when more than one cent is left

- **Feature squad:** PO and Receiving
- **PRD ids:** S10-R6, S10-R7
- **Held cases:** PR-S10-13, PR-S10-15

**What is unclear.** S10-R6: "If the split leaves a cent over or short, the first line in the receiving table's order (the order parts
were added) takes it." The PRD does not say how each line's base share is rounded. $20.00 over three lines gives $6.666…: rounding to the
nearest cent gives $6.67 × 3 = $20.01 (one cent over, so $6.66, $6.67, $6.67), while rounding down gives $6.66 × 3 = $19.98 (two cents
short, so $6.68, $6.66, $6.66). $1.00 over six lines leaves two or four cents either way, more than "a cent".
**Why it matters to a tester.** The tester must judge each share to the cent (S10-R7: shares add up to the freight cost).
**Answers.** (a) Round each share to the nearest cent; the first line takes whatever is left over or short, even if more than a cent.
(b) Round each share down; the first line takes the rest. (c) Spread leftover cents one at a time from the first line down.
**Recommended: (c).** It never moves more than one cent onto one line, keeps every share within a cent of the others, and matches the
"a cent" wording; $20.00 ÷ 3 would read $6.67, $6.67, $6.66.

---

## Question 66 — Story 11 — A job whose freight share is $0.00

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R20, S11-R25
- **Held cases:** PR-S11-09

**What is unclear.** S11-R20: saving with Charge freight to customers ticked "adds a Freight line to each covered, editable work order or
part sale. The line equals the sum of that job's line shares". S11-R25 refuses a Freight amount of $0.00 or less in Edit Freight.
With $0.01 over three jobs, two jobs have a $0.00 share.
**Why it matters to a tester.** It is unclear whether those jobs get a $0.00 Freight line (which Edit Freight could never save) or none.
**Answers.** (a) No Freight line when the job's share is $0.00. (b) A $0.00 Freight line is added.
**Recommended: (a).** A $0.00 line charges nothing and could not be edited back to $0.00 under S11-R25.

---

## Question 67 — Story 10 — "The receiving table's order" when Receive opens from Tasks (not blocking)

- **Feature squad:** PO and Receiving
- **PRD ids:** S10-R6
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** S10-R6 gives the extra cent to "the first line in the receiving table's order (the order parts were added)". From
Tasks › Receive, lines from several POs and work orders appear together; "added" could mean added to the PO, to the work order, or ticked.
**Why it matters to a tester.** A tester must know which line takes the cent. Our cases open Receive from one PO so both readings agree.
**Answers.** (a) The order the parts were added to their PO, across POs by PO number. (b) The order shown on screen in Receive Parts.
**Recommended: (b).** The tester can see it on the screen they are checking.

---

## Question 68 — Story 10 — Cancel or X on a reopened Add freight box

- **Feature squad:** PO and Receiving
- **PRD ids:** S10-R1
- **Held cases:** PR-S10-05, PR-S10-07

**What is unclear.** S10-R1: "+ Add Freight reopens the box with the amount entered, and Cancel or X removes it. A receipt that already
has freight opens with it shown." It does not say whether Cancel removes the freight already added or only throws away the edit, nor which
screen counts as reopening a receipt that already has freight (Continue Receiving, Edit Vendor Invoice).
**Why it matters to a tester.** Two opposite results: the Freight row disappears, or stays at the earlier amount.
**Answers.** (a) Cancel or X removes the freight from the receipt. (b) Cancel or X closes the box and keeps the freight added before.
And for the second part: (c) Continue Receiving shows the saved freight; (d) only Edit Vendor Invoice shows it.
**Recommended: (b) and (c).** Cancel normally means "don't change anything"; Delete line already exists for removal elsewhere.

---

## Question 69 — Story 10 — A carrier invoice saved from Receive Parts when the parts receipt is cancelled

- **Feature squad:** PO and Receiving
- **PRD ids:** S10-R3, S10-R4
- **Held cases:** PR-S10-39

**What is unclear.** S10-R3: "Save Carrier Invoice and Cancel both return staff to the same open parts receipt with all entries intact."
It does not say whether a carrier invoice already saved stays when staff then cancel the parts receipt.
**Why it matters to a tester.** The tester must judge whether a carrier payable exists after Cancel.
**Answers.** (a) The carrier invoice stays; it is its own vendor invoice. (b) It is removed with the cancelled receipt.
**Recommended: (a).** S10-R4 says a carrier invoice is not linked to the receipt, and it was already saved.

---

## Question 70 — Story 11 — Jobs that cannot take freight for a reason other than being invoiced

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R20
- **Held cases:** PR-S11-07

**What is unclear.** S11-R20 adds a Freight line to each "covered, editable" job and shows "Freight not added to [job]: it’s invoiced."
for one that can't be edited. A Complete work order that is not invoiced, or a closed one, may also not be editable.
**Why it matters to a tester.** It is unclear whether those jobs get the line, and which message shows if not.
**Answers.** (a) Only invoiced or paid jobs are skipped; a Complete one gets the line. (b) Any job that can't be edited is skipped with the
same message. (c) Skipped with a different message (please give it).
**Recommended: (a).** It matches the only message the PRD gives.

---

## Question 71 — Story 10 / 11 — Charge freight to customers when "Don't split" is chosen

- **Feature squad:** PO and Receiving
- **PRD ids:** S10-R1, S11-R1, S11-R20
- **Held cases:** PR-S10-09

**What is unclear.** S10-R1 lists the box as "Vendor Freight Amount, Split evenly or Don't split, and Charge freight to customers". S11-R1
shows the checkbox "when staff … split a positive Vendor Freight Amount evenly".
**Why it matters to a tester.** With Don't split the checkbox could be hidden, shown disabled, or unticked automatically.
**Answers.** (a) Hidden. (b) Shown but disabled. (c) Shown and usable (then where does the charge go?).
**Recommended: (a).** S11-R20 charges the sum of the line shares, and Don't split gives no shares.

---

## Question 72 — Story 11 — Tax on a part sale's Freight line

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R21, S11-R24, S11-R25
- **Held cases:** PR-S11-30

**What is unclear.** S11-R21 gives the Freight line a Taxable setting "taxed at the work order's rate"; S11-R24 says the part sale total
includes the Freight line but does not mention tax.
**Why it matters to a tester.** The part sale total differs by the tax on the freight.
**Answers.** (a) Taxable by default at the part sale's tax rate, with Edit Freight's Taxable box. (b) Never taxed on a part sale.
**Recommended: (a).** It keeps one rule for both kinds of job, and Edit Freight already offers Taxable on the part sale (S11-R25).

---

## Question 73 — Story 9 — Which reports and screens show Cost Pending and leave freight out

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R21, S9-E4, S9-R14, S9-R3, S9-R8
- **Held cases:** PR-S9-55, PR-S9-56

**What is unclear.** S9-R8, S9-R14 and S9-E4 say "existing affected cost/profit reports" show Cost Pending; S9-R3 says "Job cost, part cost
and margin reports include no vendor freight" and S11-R21 says reports count the Freight line "where they count fees today". No report is named.
**Why it matters to a tester.** A tester needs the report names to open and the column where Cost Pending appears.
**Answers.** Please list the reports and screens (and the column names) in scope.
**Recommended:** a list of report names; we write one case per named report with the $200.00 revenue / $120.00 cost example.

---

## Question 74 — Story 9 — Avg Cost when a missing cost is entered and older stock is on hand

- **Feature squad:** PO and Receiving
- **PRD ids:** S9-R32
- **Held cases:** PR-S9-21

**What is unclear.** S9-R32: "Stock received with a blank cost goes into Avg Cost at $0.00, as today. When the cost is entered, the Avg Cost
of units still in stock is recalculated, and units already used keep $0.00." With 6 on hand at $8.00 plus 4 received blank (Avg Cost $4.80),
entering $10.00 later could give $8.80 ((6 × $8.00 + 4 × $10.00) ÷ 10) or another figure once some of the 10 were used.
**Why it matters to a tester.** The expected Avg Cost must be exact to the cent.
**Answers.** (a) Avg Cost is worked out again as if the blank units had been received at the entered cost, counting only units still in
stock. (b) Another method (please give a worked example).
**Recommended: (a).** It matches "units still in stock are recalculated"; with nothing used, $8.80.

---

## Question 75 — Story 11 — Recording a vendor credit for freight, and where Needs Freight Review and Mark Reviewed show

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R17, S11-R20
- **Held cases:** PR-S11-08, PR-S11-41, PR-S11-42, PR-D-78

**What is unclear.** S11-R20: "a vendor credit for freight takes the credited amount off it". S11-R17 shows Needs Freight Review "on the
supplier credit on Returns › Credits and on the original vendor invoice's page" and gives Mark Reviewed to staff who can edit the job,
but neither says how a freight-only credit is entered, nor where on the work order the flag and Mark Reviewed are.
**Why it matters to a tester.** The setup step and the button to click cannot be written without it.
**Answers.** (a) Create Credit on the vendor invoice with a freight amount; Mark Reviewed sits on the work order's flag. (b) Other (please say).
**Recommended: (a),** matching design board 4.6, once confirmed in the PRD.

---

## Question 76 — Story 9 — "The most recent one" among same-number pre-release vendor invoices (not blocking)

- **Feature squad:** PO and Receiving
- **PRD ids:** S9-R25
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** S9-R25: "A new receipt that matches more than one of them is added to the most recent one that can still take parts".
"Most recent" could be the invoice date or the date it was saved.
**Why it matters to a tester.** Two invoices with the later invoice date saved first would give different answers.
**Answers.** (a) Latest invoice date. (b) Latest saved.
**Recommended: (b).** It is what staff last worked on and can't tie.

---

## Question 77 — Story 9 / 11 — A no-charge line's freight share on a billable work order

- **Feature squad:** PO and Receiving
- **PRD ids:** S11-R20, S9-R1, S9-R2, S9-R21
- **Held cases:** PR-S9-36

**What is unclear.** S9-R21: "S9-R1, S9-R2 and Story 11's customer freight don't apply to … a no-charge line on a billable work order".
S11-R20: the Freight line "equals the sum of that job's line shares".
**Why it matters to a tester.** With $20.00 over a billable line and a no-charge line, the Freight line could read $10.00 or $20.00.
**Answers.** (a) $10.00: the no-charge line's share is left out. (b) $20.00: all the job's shares count.
**Recommended: (a).** It is the plain reading of S9-R21.

---

## Question 78 — Where the old Accept Delivery address is found (S13-R51)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R51, S6-R25
- **Held cases:** PR-S13-06

**What the PRD says:** “The older Accept Delivery screen is retired at release. Its address opens the same receive screen (S6-R25).”

**Why it matters to a tester:** The PRD does not say what that address is or where a tester finds it (an old link, a bookmark, an email). Without it a tester cannot run the check.

**Possible answers:**

- (a) The address is the old Accept Delivery link from a purchase order (please give its form, e.g. the path), and it opens Receive Parts for that PO.
- (b) Only saved bookmarks are affected; a tester needs a bookmark made before release (a staging-only check).
- (c) The address is not reachable by staff, so no manual check is needed.


**Recommended answer:** (a), with the address form written into the PRD: it is the only answer that lets a tester confirm old links still land on Receive Parts.

---

## Question 79 — A receipt added to a saved vendor invoice with a different invoice date (S13-R4, S6-R25)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R4, S6-R25
- **Held cases:** PR-S13-10

**What the PRD says:** S13-R4: “The saved vendor invoice keeps its invoice date” when a receipt is added to it. S6-R25 (bulk page): “dates must match … POs on invoice [number] have different invoice dates. Make them match.”

**Why it matters to a tester:** On Receive Parts, a receipt typed with a different Invoice Date is added and its date is not kept, with no message; on the bulk page the same difference is refused. A tester cannot tell whether a silent date change on Receive Parts is right.

**Possible answers:**

- (a) Receive Parts keeps the saved date silently (as S13-R4 says).
- (b) Receive Parts shows a message about the different date before adding.
- (c) Receive Parts refuses a different date, as the bulk page does.


**Recommended answer:** (b): the receipt keeps the saved date but staff are told, so a typo in either date is noticed; it also lines up with the bulk page’s message.

---

## Question 80 — Editing a saved vendor invoice's number or vendor to one already saved (S13-R72, S13-R61)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R4, S13-R61, S13-R72
- **Held cases:** PR-S13-18

**What the PRD says:** S13-R72: “Changing a saved invoice’s number or vendor to an existing one is blocked.” S13-R61: “Changing the vendor … and the S13-R4 check runs against the new vendor.” (S13-R4 asks to add the receipt.)

**Why it matters to a tester:** When staff edit a saved vendor invoice’s number or vendor to one already saved at the location, one sentence says the save is blocked and the other says the add-to-invoice question appears. The message the tester should see is not given.

**Possible answers:**

- (a) The edit is blocked, with a message (please give the words).
- (b) The “Add to vendor invoice …?” question appears and the two invoices are merged.
- (c) Blocked for the number, merge question for the vendor.


**Recommended answer:** (a): merging two saved vendor invoices through an edit would also merge payments and history, which no other requirement covers; a block with a clear message is safer.

---

## Question 81 — PO numbers on the QuickBooks bill for one vendor invoice across two POs (S17-R1)

- **Feature squad:** PO and Receiving
- **PRD ids:** S17-R1
- **Held cases:** PR-S13-78

**What the PRD says:** The review decisions ask for a case where one vendor invoice across two POs exports as one QuickBooks bill “with the original number, the full total and both PO numbers”. PRD v146 S17-R1 says only “Keep the original PO links traceable in ShopView”.

**Why it matters to a tester:** The PRD does not say the PO numbers appear on the QuickBooks bill (today the PO number goes in a QuickBooks note).

**Possible answers:**

- (a) The bill shows both PO numbers (where: memo, line description or note?).
- (b) PO numbers stay in ShopView only; the bill has no PO numbers.
- (c) The bill keeps today’s single note with the first PO number.


**Recommended answer:** (a) in the bill memo: accountants matching a bill to purchasing need both numbers, and the memo is the field QuickBooks shows on the bill list.

---

## Question 82 — Deleting a vendor invoice whose stock was already used (S13-R57, S13-N4)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-N4, S13-R57
- **Held cases:** PR-S13-131

**What the PRD says:** “Total Qty can go below zero, as in S13-N4.” S13-N4: “the stock comes off and Total Qty can go below zero, as today.”

**Why it matters to a tester:** There is no delete today, so “as today” does not tell a tester what to expect after deleting a vendor invoice whose stock was already used: a negative Total Qty, a warning, or a refusal.

**Possible answers:**

- (a) Delete goes ahead and Total Qty shows a negative number (for example −2) with no warning.
- (b) Delete goes ahead and shows a warning that stock goes below zero.
- (c) Delete is refused while any of its stock has been used.


**Recommended answer:** (b): stock below zero is allowed elsewhere, but a warning stops an accidental delete that makes inventory negative.

---

## Question 83 — How staff confirm a $0.00 line cost (S13-R28)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R28, S13-R70, S2-R23, S8-R6
- **Held cases:** PR-S13-58

**What the PRD says:** “A blank line cost, or a $0.00 cost a line took under S2-R23 that staff with See Financial Data haven’t entered or confirmed, holds the vendor invoice.”

**Why it matters to a tester:** The PRD does not say how staff confirm a $0.00 cost or how a tester tells an unconfirmed $0.00 line from a confirmed one, so the hold cannot be set up or judged.

**Possible answers:**

- (a) A $0.00 cost shows the amber “Cost missing” outline until someone types 0.00 into it; typing it confirms it.
- (b) There is a separate “Confirm $0.00” control (please name it).
- (c) Any $0.00 cost holds; there is no confirmed $0.00.


**Recommended answer:** (a): it reuses the amber “Cost missing” outline already in S13-R70, so staff and testers can see which lines are unconfirmed.

---

## Question 84 — Deleting or crediting on a closed Internal or No Charge work order (S13-R66)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R66
- **Held cases:** PR-S13-130

**What the PRD says:** S13-R66 covers deleting or crediting a vendor invoice on a closed Internal or No Charge work order and depends on Internal Work Orders (SV-11665).

**Why it matters to a tester:** SV-11665 is not released, so a tester cannot create a closed Internal work order on the build.

**Possible answers:**

- (a) S13-R66 is in this release; SV-11665 ships first.
- (b) S13-R66 is tested only once SV-11665 is released (cases wait).
- (c) S13-R66 is removed from this release.


**Recommended answer:** (b): the cases stay drafted and run as soon as Internal Work Orders reach the build.

---

## Question 85 — A corrected vendor invoice number that matches another location's invoice (S13-R19)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R19, S13-R4
- **Held cases:** PR-S13-50

**What the PRD says:** “Staff … correct a mistyped number on the vendor invoice. The corrected number must pass the S13-R4 check and match no other location’s invoice.”

**Why it matters to a tester:** §8 gives a message only for a number already recorded for the vendor at this location. What staff see when the corrected number matches another location’s invoice is not given.

**Possible answers:**

- (a) The same message is used: “Invoice number [number] is already recorded for [vendor]. Enter a different number.”
- (b) The number saves and the invoice stays held as a duplicate of that other location.
- (c) A different message (please give the words).


**Recommended answer:** (a): one message for any number already in use keeps the box simple and nothing saves.

---

## Question 86 — Which header fields can change on a paid vendor invoice (S13-R16)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R16
- **Held cases:** PR-S13-94

**What the PRD says:** “Changes that don’t touch money (invoice number, invoice date, description) save in place as today … need only Vendor and order management › Create & Edit.” Also: “On a paid vendor invoice, or in a closed period, Edit Vendor Invoice’s header fields stay disabled.”

**Why it matters to a tester:** The header holds the invoice number and date. On a paid invoice a tester cannot tell whether the number, date and description can still be changed in place.

**Possible answers:**

- (a) On a paid invoice only the line description can change; number and date stay disabled.
- (b) Number, date and description can all change on a paid invoice; only the vendor stays disabled.
- (c) Nothing can change on a paid invoice except money corrections.


**Recommended answer:** (a): it keeps today’s paid lock on the header while letting staff fix a description, which does not touch the amount paid.

---

## Question 87 — A part-number change on a paid vendor invoice's inventory line (S13-R16)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R16
- **Held cases:** PR-S13-95

**What the PRD says:** “A part-number change on an inventory line moves stock and Avg Cost, so it is a correction.”

**Why it matters to a tester:** The PRD does not say what is saved when the total stays the same on a paid invoice: an in-place update (as for a same-total correction), or a credit plus an additional vendor invoice.

**Possible answers:**

- (a) Saved in place with history, like any same-total correction.
- (b) Saved as a linked credit for the old part and a linked additional invoice for the new part.
- (c) Not allowed on a paid invoice.


**Recommended answer:** (a): the amount owed does not change, which is the PRD’s own reason for saving same-total corrections in place.

---

## Question 88 — Story 14, S14-R1: can an empty part number still be filled after the work order is invoiced or paid?

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-R1
- **Held cases:** PR-S14-07

The PRD says: "the number can’t be edited once any of the line is received, or, when it is filled, once the work order or part sale is
invoiced or paid." For a closed Internal or No Charge work order it says "read-only, filled or empty". So an empty number on an invoiced
job seems to stay editable, but it is not said directly.
Why it matters: a tester must know whether an empty part number on an invoiced work order opens for typing or shows a tooltip.
- a) It stays editable (only a filled number locks on invoicing). **Recommended**: it follows the words "when it is filled" and lets staff complete a missing number.
- b) It locks too, with the tooltip "The part number can’t be edited once the work order is invoiced or paid."

---

## Question 89 — Story 14, S14-R1 (and Story 15, S15-R3): how is a part-number or quantity edit saved on PO detail?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R21, S1-R43, S14-R1, S15-R3
- **Held cases:** PR-S14-03, PR-S14-12, PR-S15-08

The PRD says staff edit the part number "on PO detail" and pick "a different part for an inventory line" in its Part Number cell. Tasks
rows have a row Save (S1-R21) and Receive Parts saves with the receipt, but PO detail's save control is not named.
Why it matters: the tester needs the button or action that saves the change on PO detail.
- a) The same in-place edit with a row Save button, as on Tasks. **Recommended**: matches S1-R21/S1-R43, which the PRD says S14-R1 follows.
- b) The change saves when the field loses focus or Enter is pressed.
- c) Another control (please name it).

---

## Question 90 — Story 14, S14-R1: what does a locked description show on an inventory line and on PO detail?

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-R1
- **Held cases:** none (cases follow the PRD as written)

Section 8 gives the description tooltip "on Tasks and in Receive Parts" for invoiced, paid or closed jobs. For an inventory line's
read-only description no tooltip is given, and for PO detail no description lock text is given. Also, section 8 lists the invoiced tooltip
on the Tasks Requested tab, where the case writer could not see how a filled number on an invoiced job reaches that tab.
**Why it matters to a tester:** A tester hovering a locked description needs to know whether a tooltip should appear, and its words.
- a) Inventory description: plain read-only text with no tooltip; PO detail: the same tooltips as Tasks. **Recommended**: consistent with section 8's wording.
- b) Another behaviour (please describe).

---

## Question 91 — Story 14, S14-R8 and S14-R9: what shows when the conflicting part is one the user may not see?

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-R8, S14-R9
- **Held cases:** PR-S14-31

The PRD says to "show the permitted conflicting part" with the tooltip "Already used by: [part]." It does not say what shows when the
user is not permitted to see that part.
**Why it matters to a tester:** The negative case needs a stated result for a user who may not see the other part, so nothing hidden is shown.
- a) "This part number already exists." still shows, with no tooltip naming the part. **Recommended**: blocks the link without exposing a part the user can't see.
- b) The same text with a tooltip that does not name the part (please give the words).

---

## Question 92 — Story 14, S14-R6: Save Link failure, an empty Add Number, and removing a saved alternate number

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-R6
- **Held cases:** none (cases follow the PRD as written)

No message is defined if Save Link fails to save. The PRD also does not say what happens when "Add Number" is clicked with the field
empty, or whether a saved alternate number can be removed again.
**Why it matters to a tester:** Every saving action needs a failure case with exact words, and a way back for every one-way change.
- a) Save Link failure: the confirmation stays open with a message and a Try Again button, as other saves in this PRD do; Add Number is disabled while the field is empty; removing an alternate is out of this release. **Recommended**: follows the PRD's own failure pattern.
- b) Other behaviour (please give the words).

---

## Question 93 — Story 14, S14-N3 and S14-R11: which number does the duplicate message name?

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-N3, S14-R11
- **Held cases:** none (cases follow the PRD as written)

"33234 already exists at this location." When the typed number only matches after ignoring case, spaces, hyphens or asterisks (for
instance typing "ab*12" when "AB12" exists), the message could name the typed number or the saved one.
**Why it matters to a tester:** Testers compare the message word for word, so they need to know which number it names.
- a) The number as the user typed it, as today. **Recommended**: today's behaviour, which the PRD keeps.
- b) The saved number it matched.

---

## Question 94 — Story 14, S14-R12: how can a tester see that a number saved from the Requested tab was matched with periods counted?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R19, S14-R12
- **Held cases:** PR-S14-44

"Periods also count whenever ShopView matches a part number to an inventory or Part Library part, including ... a part number saved from
the Requested tab (S1-R19)." What on screen shows which part was matched?
**Why it matters to a tester:** Without something visible on screen, a tester cannot tell which part the saved number was matched to.
- a) The row takes that part's description and cost from the Part Library match, so typing 332.34 shows the 332.34 part's details. **Recommended**: visible without tools.
- b) Another sign (please name it).

---

## Question 95 — Story 15, S15-R2: where does the list show receipts, vendor invoices and current issues if it keeps today's columns?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R2
- **Held cases:** PR-S15-06

"The Purchase Orders list shows open POs, with their related receipts, vendor invoices and current operational issues where permitted. It
keeps today’s columns."
**Why it matters to a tester:** A tester has to know where on the Purchase Orders list (or elsewhere) the receipts and vendor invoices should show.
- a) Nothing new on the list; receipts and vendor invoices are reached from the PO (detail and History). **Recommended**: keeps today's columns as stated.
- b) A new column or a tooltip (please name it).

---

## Question 96 — Story 15, S15-R23: is the list Audit Log a button or the first item of a ⋮ menu?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R23
- **Held cases:** none (cases follow the PRD as written)

S15-R23 says "a ⋮ menu to the right of New PO, with Audit Log first." The story's design line says "9.6 list Audit Log button", and an
earlier change-log entry called it a button.
**Why it matters to a tester:** Testers look for one control; a button and a menu item are found and clicked differently.
- a) A ⋮ menu with Audit Log first, as S15-R23 says. **Recommended**: the requirement is newer and specific.
- b) A button.

---

## Question 97 — Story 15, S15-R27: which number is "[number]" in "Vendor Invoices › Delivery: [number]"?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R27
- **Held cases:** PR-S15-50, PR-S15-51

The page is the vendor invoice page, but the crumb says "Delivery".
**Why it matters to a tester:** A tester compares the breadcrumb word for word and needs to know which number fills it.
- a) The vendor invoice number. **Recommended**: the page is the vendor invoice page.
- b) A separate delivery or receipt number (please say where the tester sees it).

---

## Question 98 — Story 15, S15-R28: is a PO whose remaining lines were all cancelled "fully received"?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R28, S5-R12, S5-R5
- **Held cases:** PR-S15-55

A PO "leaves the list" once fully received. With 1 of 3 received and the other 2 cancelled (S5-R5), it is not said whether it leaves.
**Why it matters to a tester:** A tester has to know whether such a PO should still be on the Purchase Orders list.
- a) Yes, it leaves the list, as the vendor order is Fulfilled when every unit has arrived or been cancelled (S5-R12). **Recommended**: matches S5-R12.
- b) No, it stays listed.

---

## Question 99 — Story 15, S15-R19: which row ⋮ menu has an Audit Log item?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R19, S15-R23
- **Held cases:** none (cases follow the PRD as written)

"the row’s ⋮ menu offers History, after Audit Log where both apply". The Purchase Orders Audit Log is in the list-level ⋮ (S15-R23), not
a row.
**Why it matters to a tester:** A tester checking the order of the row menu items needs to know which rows have Audit Log.
- a) No row menu in these two lists has Audit Log today; History goes where Audit Log would be if one is added. **Recommended**.
- b) Some rows have Audit Log (please say which).

---

## Question 100 — Story 15, S15-R9: what does an empty history show?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R9
- **Held cases:** none (cases follow the PRD as written)

"distinguish a load failure from an empty history", but no empty-history text is given.
**Why it matters to a tester:** Without words for an empty history, a tester cannot tell an empty history from a page that failed to load.
- a) The page shows the column headers and a short line such as "No history yet." (please give the words). **Recommended**: lets a tester tell empty from failed.

---

## Question 101 — Story 14, S14-R5: where does a tester see the number actually received?

- **Feature squad:** PO and Receiving
- **PRD ids:** S14-R1, S14-R5
- **Held cases:** PR-S14-46

"Preserve the originally ordered and actually received numbers in transaction history." The ordered number in the PO history is clear
(S14-R1); where the received number shows is not.
**Why it matters to a tester:** A tester has to know where to look to check that the received number is kept.
- a) On the Received event in the PO's history and on the vendor invoice line. **Recommended**.
- b) Somewhere else (please name it).

---

## Question 102 — Story 15, S15-R18: what are the Audit Log entry names, and when is "PO number assignment" recorded?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R18
- **Held cases:** PR-S15-30

Names are given for Line authorized, Quoted, Part ordered, Part received, Freight added, Freight line edited and Freight line removed.
Names for the undone placement, vendor/part/quantity/cost changes, price at receipt, Sell override, deleted vendor invoice, Not A Separate
Vendor Invoice, deleted placed part, PO number assignment and Receive Later are not given, nor the moment a PO number is "assigned".
**Why it matters to a tester:** Testers check Audit Log entries by name and need the moment a PO number assignment is recorded.
- a) Entry names as the product uses today where they exist; PO number assignment is recorded when the part is first put on a PO. **Recommended**.
- b) Please give the names and the moment.

---

## Question 103 — Story 15, S15-R22 and S15-R15: a new vendor on a work order that already has several POs

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R15, S15-R22
- **Held cases:** none (cases follow the PRD as written)

S15-R22: "Purchases recorded after release go on the work order’s most recently created PO." S15-R15: "For new work-order purchases,
record each vendor order separately on the work-order PO." If the new part's vendor is not on the most recent PO, does a new vendor order
go on that PO?
**Why it matters to a tester:** A tester has to know whether to expect a new vendor order on the latest PO or a new PO.
- a) Yes, a new vendor order is added to the most recent PO. **Recommended**: satisfies both sentences.
- b) A new PO is created.

---

## Question 104 — Story 15, S15-E2: does the Purchase Orders list show an Overdue flag at all?

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R7, S15-E2
- **Held cases:** none (cases follow the PRD as written)

"An older open PO in Purchase orders does not get a new overdue flag from its age alone." The Overdue pill is defined on the Tasks row and
PO detail line (S1-R7).
**Why it matters to a tester:** A tester has to know whether the Purchase Orders list should show any Overdue flag at all.
- a) No Overdue on the Purchase Orders list; the edge case means the PO's parts on Tasks and PO detail. **Recommended**.
- b) The list shows Overdue too (please describe).

---

## Question 105 — Story 15, S15-N3: "Part-history events and links" while S15-R11 says "Part History stays as today"

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-N3, S15-R11
- **Held cases:** none (cases follow the PRD as written)

**Why it matters to a tester:** A tester has to know whether Part History should change in this release.
- a) The sentence means PO history events; Part History is unchanged. **Recommended**.
- b) Part History gains purchasing events.

---

## Question 106 — Story 15, S15-R27: breadcrumbs for a vendor invoice opened from a PO's History or from global search

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-R27
- **Held cases:** none (cases follow the PRD as written)

Only "Vendor Invoices › Delivery: [number]" and "Receive Parts › Delivery: [number]" are given.
**Why it matters to a tester:** Testers compare breadcrumbs word for word for every way a vendor invoice is opened.
- a) "Vendor Invoices › Delivery: [number]" for every other entry. **Recommended**.
- b) Other crumbs (please give them).

---

## Question 107 — Story 15, S15-N1 and S15-R19: how is the history of a fully received PO opened?

- **Feature squad:** PO and Receiving
- **PRD ids:** S15-N1, S15-R19
- **Held cases:** PR-S15-58

History opens from the row ⋮ on the Purchase Orders list, but a fully received PO leaves the list. S15-N1 says it stays accessible with its
history.
**Why it matters to a tester:** A tester needs a way to open the history of a PO that has left the list.
- a) A History item in PO detail's ⋮ (after Expand All Rows, Collapse All Rows and Delete PO). **Recommended**.
- b) Another way (please name it).

---

## Question 108 — Story 16 "Preserve page permissions and financial visibility" · what "release" means in S16-R9

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R9
- **Held cases:** PR-S16-21

**What is unclear.** S16-R9: *"Apply existing financial and document permissions to freight allocation, a separate carrier payable and customer sell-price changes … Enforce the same checks on save, release and retry."* No screen or button in the PRD is called "release" for a vendor invoice or a receipt.
**Why it matters to a tester.** A tester has to do the "release" step with a user who lacks the right, and see it refused. Without knowing which action it is, the case cannot be written.
**Possible answers.** (a) "Release" means clearing a hold on the vendor invoice (for example Confirm Correction, Confirm Separate Documents, Correct Printed Total) — the same freight and financial checks apply to whoever clears it. (b) It means the moment a held vendor invoice posts or exports once its holds clear (no person acts). (c) The word is not meant to apply; only save and retry are meant.
**Recommendation.** (a). Clearing a hold is the only staff action between save and retry that changes money, so it is the one a missing permission must stop.

---

## Question 109 — Story 16 · which permission decides Add Part on a placed work-order PO (S16-R1 and S16-R4)

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R1, S16-R4, S16-R8
- **Held cases:** PR-S16-16

**What is unclear.** S16-R1: *"normal purchase-order actions use Vendor and order management › Create & Edit."* S16-R4: *"Apply that destination’s existing ordering permission at the active location to add a confirmed original-order omission to a placed PO. Work-order placement and undo use Work orders › Order parts for the relevant PO."* A user with Vendor and order management › Create & Edit but without Work orders › Order parts meets one rule and not the other when using Add Part on a placed work-order PO.
**Why it matters.** The case needs one expected result: Add Part works, or it cannot be used.
**Possible answers.** (a) Work orders › Order parts is needed (destination rule wins) — the user cannot add the part. (b) Vendor and order management › Create & Edit is enough. (c) Both are needed.
**Recommendation.** (a). S16-R4 is the more specific sentence and S16-R8 says gathering needs grants no new job access.

---

## Question 110 — Story 16 · what a Part Library viewer sees of a PO (S16-E2)

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-E2, S16-R11
- **Held cases:** PR-S16-24

**What is unclear.** S16-E2: *"A staff member with Part Library and Inventory › View but no purchasing view can open the workspace for permitted inventory context without gaining full PO details."* The PRD does not list which PO details show and which do not (PO number, vendor, quantities, link to PO detail).
**Why it matters.** The tester has to judge what is visible on Tasks rows and whether the PO can be opened.
**Possible answers.** (a) Rows show part, quantity and PO number, but the PO number is not a link and PO detail does not open. (b) Rows show part and quantity only; no PO number or vendor. (c) PO detail opens read-only without money.
**Recommendation.** (a). It keeps the inventory context the sentence promises and matches S16-R11 ("Opening the workspace does not grant the other area’s record access").

---

## Question 111 — Story 16 · where Receive Later sits on Tasks (S16-R14)

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R14, S8-R4
- **Held cases:** PR-S16-36

**What is unclear.** S16-R14: *"A user without it cannot use the exception through Tasks or another entry point."* The PRD shows Receive Later on the work order today but does not place it anywhere on Tasks.
**Why it matters.** A tester cannot check "not available on Tasks" without knowing where it would be for a user who has the right.
**Possible answers.** (a) Tasks has no Receive Later at all; the sentence only means Tasks must not offer a way round it. (b) The Receive tab row or bar offers Receive Later for users with the right. (c) Receive Parts offers it.
**Recommendation.** (a). No Tasks board in the design shows it, and S8-R4 only marks deferred parts "Awaiting Vendor Invoice" on the Receive tab.

---

## Question 112 — Story 17 "Keep QuickBooks bills complete and recoverable" · the new reference made on Retry (S17-R1)

- **Feature squad:** PO and Receiving
- **PRD ids:** S17-R1
- **Held cases:** PR-S17-05

**What is unclear.** S17-R1: *"If that shortened reference is already used … show the vendor invoice in QB Unexported … and generate a distinct shortened reference on retry."* How the new reference is made, and where staff see it, is not stated.
**Why it matters.** The tester must check the reference in QuickBooks and on the vendor invoice after Retry.
**Possible answers.** (a) A suffix such as "-2" replaces the last characters so it stays 21 characters; shown as "QuickBooks reference" on the vendor invoice. (b) The first characters are dropped further. (c) Staff type a reference before Retry.
**Recommendation.** (a), with the reference shown on the vendor invoice as "QuickBooks reference", because S17-R1 already shows it there.

---

## Question 113 — Story 18 "Keep Accounting Hub bills and credits aligned" · when "Accounting completion still needs attention." shows (S18-R7)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R23, S18-R7
- **Held cases:** PR-S18-03

**What is unclear.** S18-R7: *"“Receipt saved. Accounting completion still needs attention.” Keep the saved receipt and outstanding financial state visible."* It does not say which states show it: any hold from S13-R23 (for example Line cost missing), only the account holds (Freight account needed, Vendor charges account needed), or a failed send to Accounting Hub.
**Why it matters.** A tester needs a trigger to see the message, and must know when the plain "Receipt saved" shows instead.
**Possible answers.** (a) Every receipt whose vendor invoice is held or cannot be sent to Accounting Hub. (b) Only the account holds and a failed send. (c) Only a failed send to Accounting Hub.
**Recommendation.** (a). The words "accounting completion" fit every case where the vendor invoice did not post, and staff then always know to look.

---

## Question 114 — Story 18 · how a vendor invoice held for an Accounting Hub account posts once the account is set (S18-R5, S18-R14)

- **Feature squad:** PO and Receiving
- **PRD ids:** S18-R14, S18-R5
- **Held cases:** PR-S18-07, PR-S18-15

**What is unclear.** S18-R5: *"Only staff with See Financial Data and Vendor and order management › Create & Edit at the vendor invoice location may retry after other checks clear. Post the same vendor invoice once."* There is no Retry button for Accounting Hub in the PRD (Retry is only in QB Unexported), and it does not say whether setting the account clears the hold by itself. S18-R14 also does not say where "Choose Vendor Charges Account" goes.
**Why it matters.** The tester needs the step that posts the vendor invoice and a place to check it posted once.
**Possible answers.** (a) Setting the account clears the hold for every vendor invoice waiting on it and they post once, with no Retry. (b) A Retry appears on the vendor invoice once the account is set. (c) Staff open each vendor invoice and save it.
Also: does "Choose Vendor Charges Account" open Accounting settings and return to the same vendor invoice, as Open Accounting Hub settings does?
**Recommendation.** (a), and yes for the button: no Retry exists for Accounting Hub in the PRD, and the design (board 5.5) says "88433 exports once it is set."

---

## Question 115 — Story 18 · Retry before Other Vendor Charges is mapped in QuickBooks (S18-R15)

- **Feature squad:** PO and Receiving
- **PRD ids:** S18-R12, S18-R15
- **Held cases:** PR-S18-17

**What is unclear.** S18-R12 gives a message for Retry before the freight account is mapped: *"Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry."* S18-R15 says only *"Retry exports it once the account is mapped, as S18-R12 does for freight"* and gives no message for Retry before mapping.
**Why it matters.** Rule of no silent failure: the tester needs the exact words.
**Possible answers.** (a) "Vendor Charges Account Needed. Set the Other Vendor Charges account in Administration › Integrations › QuickBooks, then Retry." (b) The same freight message. (c) No message; Retry is disabled until mapped.
**Recommendation.** (a), the same shape as the freight message, added to §8.

---

## Question 116 — Story 19 "Expose truthful vendor invoice line destinations" · where "Vendor invoice information could not be loaded." shows (S19-R7)

- **Feature squad:** PO and Receiving
- **PRD ids:** S19-R7
- **Held cases:** PR-S19-11

**What is unclear.** S19-R7: *"“Vendor invoice information could not be loaded.” shows with a Try Again button."* Story 19 is about the Open API, but a Try Again button is a ShopView screen element. No screen is named.
**Why it matters.** A tester needs to know which ShopView page to open and how the failure would appear.
**Possible answers.** (a) The vendor invoice page in ShopView when its lines cannot load. (b) The Vendor Invoices list. (c) Only an API error, with no ShopView message (then the Try Again words are not for ShopView).
**Recommendation.** (a); it is the only screen that shows line destinations to staff.

---

## Question 117 — Stories 13, 17 and 18 · letter case of the account-missing reasons (no draft held)

- **Feature squad:** PO and Receiving
- **PRD ids:** S13-R53, S18-R12, S18-R15
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** Accounting Hub hold reasons are in sentence case (S13-R53: *"Freight account needed"*, *"Vendor charges account needed"*); the QuickBooks reasons are in title case (S18-R12: *"Freight Account Needed"*, S18-R15: *"Vendor Charges Account Needed"*).
**Why it matters.** Testers check on-screen words exactly; a difference that is not meant would be reported as a defect.
**Possible answers.** (a) Deliberate: each system keeps its own style. (b) Both should be sentence case. (c) Both title case.
**Recommendation.** (b). S13-R53 says the reasons use plain sentence-case words, and one style reads more consistently across the Vendor Invoices list.

---

## Question 118 — Story 17 · which missing setups put a vendor invoice in QB Unexported (no draft held)

- **Feature squad:** PO and Receiving
- **PRD ids:** S17-R4
- **Held cases:** none (cases follow the PRD as written)

**What is unclear.** S17-R4: *"If an intended export fails or required setup is missing, retain the saved receipt and show the vendor invoice in QB Unexported."* Only two setups are named (freight account, Other Vendor Charges) and one data case (reference already used). Other mappings (parts, tax, vendor not in QuickBooks) are not listed with their reason words.
**Why it matters.** Without the reason words a tester cannot check other failures word for word.
**Possible answers.** (a) Only the named reasons exist; other failures show QuickBooks' own message as the reason. (b) There is a list of reasons to add to §8. (c) Other failures show a general reason.
**Recommendation.** (b), so every reason a tester can meet is in §8.

---

## Question 119 — What staff see when sending a vendor invoice to Accounting Hub fails (high risk)

- **Feature squad:** PO and Receiving
- **PRD ids:** S17-R4
- **Held cases:** PR-INV-080

- **What the PRD says:** S17-R4 covers a QuickBooks failure (the receipt stays saved, shows in QB Unexported, with Retry). Nothing covers a failed send to Accounting Hub.
- **Why it matters:** if a send fails silently, a vendor invoice never reaches the books and nobody knows.
- **Options:** (a) Same as QuickBooks: the receipt stays saved, the vendor invoice shows it failed, and staff with the right permission can send it again (please name the place). (b) The receipt stays saved and Accounting Hub retries by itself; staff see nothing. (c) Something else.
- **Our suggestion:** (a), so a failure is always visible and staff can fix it.

---

## Question 120 — Deleting a work order after its received parts were returned (high risk)

- **Feature squad:** PO and Receiving
- **PRD ids:** S5-R7
- **Held cases:** PR-INV-018

- **What the PRD says:** S5-R7 (v146): "Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order."
- **What ShopView does now:** if all received parts of a work order were returned and the work order is then deleted, its PO stays on the Purchase Orders list but can't be opened. So "as today" and "its PO is deleted" point different ways for this one case.
- **Why it matters:** the PO carries the returned lines and their vendor invoices; deleting it, or leaving it listed but unopenable, both affect money records.
- **Options:** (a) The PO is deleted with the work order (its vendor invoices and returns stay on their own lists). (b) The PO stays listed and can be opened. (c) It stays exactly as it is now (listed, cannot be opened).
- **Our suggestion:** (b) if vendor invoices must keep a PO to point to; otherwise (a), as the PRD sentence says.

---

## Question 121 — Who sees Receive on the Purchase Orders list and on PO detail

- **Feature squad:** PO and Receiving
- **PRD ids:** S16-R20, S6-R2
- **Held cases:** PR-INV-073

- **What the sources say:** S6-R2 says choosing a missing vendor from the Purchase Orders list needs Vendor and order management › Create & Edit; S16-R20 and review item IT-83 say a work-order line can be received with Vendor and order management › Create & Edit or Work orders › Order parts, "whichever page Receive was opened from"; review item IT-46 says receiving is checked per line, by the line's destination, with lines the user can't receive shown read-only; and an existing test says Receive on the list needs Work orders › Order parts. None of them says plainly whether the Receive button itself shows on the Purchase Orders list and PO detail for a user with only Work orders › Order parts.
- **Why it matters:** testers can't judge the permission cases while these read differently.
- **Options:** (a) A user with Work orders › Order parts but not Vendor and order management › Create & Edit sees Receive on both pages for work-order POs. (b) They don't; they receive from the work order or Tasks only. (c) Something else.
- **Our suggestion:** (a), because S16-R20 is the most specific sentence and matches IT-83.

---

## Question 122 — A work-order PO received short: is anything asked?

- **Feature squad:** PO and Receiving
- **PRD ids:** S5-R5, S5-R6
- **Held cases:** PR-INV-091

- **What the PRD says:** under "Changes from today": "Today a short receipt asks for the Delivery status, and Fulfilled writes the shortfall off and closes the PO." The feature replaces this with Cancel the Rest (S5-R5, S5-R6). Your December 13 answer (carried into v0.70) also says bulk receive drops the Delivery status dialog.
- **What ShopView does now:** only an inventory PO asks for the Delivery status. A work-order or part-sale PO received short asks nothing and stays Partial Delivery.
- **Why it matters:** an unexpected question could close POs that should stay open.
- **Options:** (a) After release, Receive Parts asks nothing for any PO; the rest stays open and is closed only with Cancel the Rest. (b) Work-order and part-sale POs ask something new (please describe). (c) Something else.
- **Our suggestion:** (a), because it matches what work-order POs do now and the Cancel the Rest design.

---

## Question 123 — Failure messages: words "Try again." or a Try Again button

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-60

**The design shows:** About 13 failure messages in the design end with the words "Try again." inside the message text, for example "The receipt could not be saved. Your entries are kept. Try again.", "Couldn't save. Try again or keep editing.", "The PO number could not be reserved. Try again." and "The PO could not be emailed. Try again." (the PO email message on board 9.2 also shows a "Try Again" button).

**The PRD says:** Since v0.81 the PRD's messages stop before those words and offer a Try Again button instead, for example "The receipt could not be saved. Your entries are kept." (receipt), "Couldn't save." (Tasks row), "The purchase order could not be saved. Your entries are kept.", "The PO number could not be reserved.", "The PO could not be emailed.", "The change could not be saved. Your entries are kept.", "The carrier invoice could not be saved. Your entries are kept.", "The correction could not be saved. Your entries are kept.", "The correction could not be confirmed.", "The correction could not be discarded.", "The vendor invoice could not be deleted." and "QuickBooks couldn't be reached. Nothing was changed."

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: the message text stops before "Try again." and a Try Again button retries.
- b) Follow the design: keep "Try again." at the end of the text.
- c) Both: keep the words and add the button.

**Our recommendation: (a).** The PRD changed this on purpose in v0.81 and is newer than the design text; a button is also easier to act on than a sentence.

---

## Question 124 — Part number already used: the short message under the part number box

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-61

**The design shows:** On Tasks › Add Part with destination Inventory, and on the Inventory Add Part, the design shows "This part number already exists." (no number, no location).

**The PRD says:** The PRD's message for that case is "[part number] already exists at this location." (Tasks Add Part, and the alternate-number check). On the Part Numbers window (board 12.5) the design and PRD already agree on "This part number already exists." with the tooltip "Already used by: [part]."

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: "[part number] already exists at this location." on Tasks and Inventory Add Part; the Part Numbers window keeps "This part number already exists."
- b) Follow the design: "This part number already exists." everywhere.

**Our recommendation: (a).** Naming the number and the location tells the user which part clashes and where, and the PRD keeps the two places deliberately different.

---

## Question 125 — Held vendor invoice: wording of the "over the printed total" reason in the Status tooltip

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-62

**The design shows:** Board 17.5 and the Vendor Invoices Status tooltip say "Location shares above the printed total".

**The PRD says:** The PRD lists the tooltip reasons word for word, and this one is "Over the printed total".

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: "Over the printed total".
- b) Follow the design: "Location shares above the printed total".

**Our recommendation: (a).** The PRD gives the tooltip words as an exact list, and the shorter wording matches the other reasons in that list.

---

## Question 126 — Tasks Group By chip text while Work Order is chosen

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-63

**The design shows:** The chip reads only "Group By" while Work Order is chosen; it reads "Group By: Vendor" when Vendor is chosen.

**The PRD says:** The chip reads "Group By: Work Order" or "Group By: Vendor".

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: "Group By: Work Order" when Work Order is chosen.
- b) Follow the design: only "Group By" while Work Order is chosen.

**Our recommendation: (a).** Showing the current choice in both states tells the user how Tasks is grouped without opening the menu.

---

## Question 127 — Tasks "unsaved changes" window: subtitle, missing state, when it shows, title punctuation

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-64

**The design shows:** Board 1.36 shows the title "You have unsaved changes on 2 lines" (no full stop) with the subtitle "Save them to update the work orders, or keep editing." The caption says it shows when the user leaves Tasks or switches tabs. No board draws the case where some lines are not finished.

**The PRD says:** The PRD also covers choosing Receive with unsaved lines, and has a second state: "[N] lines need finishing before they can be saved. Finish them or keep editing." It does not have the subtitle.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- c) PRD states and triggers, plus the design's subtitle.
- a) Follow the PRD: add the "lines need finishing" state, show the window also on Receive, and drop the subtitle.
- b) Follow the design as drawn.

**Our recommendation: (c).** The PRD's extra state and trigger stop users losing edits; the subtitle is harmless help text if you want it. Please also confirm the title's full stop.

---

## Question 128 — PRD messages and labels that no board shows

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** none (cases follow the PRD as written)

**The design shows:** No board or code in the design shows these PRD texts: "Vendor invoice information could not be loaded."; the tooltip "Parts can't be added to an invoiced or paid work order or part sale."; the button "Save to Saved Invoice (N)" (continuing a saved vendor invoice); the line "$340 of $500 already recorded" (location shares of a printed total); and, in the order details window opened from Tasks, the line "Phoned in at 09:00, recorded 12:14 by Dana Wells" (the PO history shows "Ordered with Napa: phoned in at 12:30, recorded 12:40 (Dana Wells)" instead).

**The PRD says:** The PRD has each of these texts.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. No case is held; your answer adds or removes checks.
**Choices:**

- a) Keep them as the PRD says; the design adds where they show.
- b) Drop some from the PRD; please say which.

**Our recommendation: (a).** Each covers a real state (a load failure, a blocked action, a continued receipt, a split invoice, a phoned-in order); the cases follow the PRD and only the drawing is missing.

---

## Question 129 — Bulk receive page: a vendor invoice number that was already saved

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-65

**The design shows:** Board 9.4 and caption 9.5 show the bulk receive page blocking a vendor invoice number that is already saved ("blocked").

**The PRD says:** The PRD says the bulk receive page, like Receive Parts and Quick Receive, asks "Add to vendor invoice [number]?" and lets the user add the parts to the saved vendor invoice (when it can still take parts).

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: ask "Add to vendor invoice [number]?" on the bulk receive page too.
- b) Follow the design: block the number on the bulk receive page.

**Our recommendation: (a).** It keeps all receive screens consistent, so the same supplier document is handled the same way everywhere.

---

## Question 130 — Receive Parts: choosing another vendor after typing

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-66

**The design shows:** Board 5.8 shows the Vendor being changed while the typed entries stay, with no confirmation (the master prototype does show a confirmation).

**The PRD says:** The PRD asks first: "Change vendor? What you entered for [vendor] will be cleared." with Cancel.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: confirm, then clear the entries.
- b) Follow board 5.8: switch with no confirmation and keep the entries.

**Our recommendation: (a).** Entries typed for one vendor's invoice do not belong to another vendor; the master prototype already agrees with the PRD.

---

## Question 131 — Settings › Work Orders: name of the numbering switch

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-68

**The design shows:** The master and boards 19.1 to 19.10 and 19.12 label it "Use alternate PO numbering"; boards 2.4 and 19.11 say "Alternate purchase order numbering".

**The PRD says:** The PRD names it "Alternate purchase order numbering".

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) "Alternate purchase order numbering" (PRD and boards 2.4, 19.11).
- b) "Use alternate PO numbering" (master).

**Our recommendation: (a).** It matches the PRD and the board drawn for this setting, and today's switches above it are noun phrases too.

---

## Question 132 — Tasks Drafts window: columns

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-69

**The design shows:** Columns: PO, Missing, Vendor, Created, Created By. Caption 1.1a still mentions a status column.

**The PRD says:** Each row shows the PO number, what is missing, the vendor, Created By and the Created On date (in that order).

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD order and words: PO, Missing, Vendor, Created By, Created On.
- b) Follow the design: PO, Missing, Vendor, Created, Created By.

**Our recommendation: (a).** "Created On" matches the Purchase Orders list; please also confirm there is no Status column (the caption mentions one).

---

## Question 133 — Letter case: section heading "Receive parts" and the label "Total cost"

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-70

**The design shows:** Receive Parts, Quick Receive and the work-order receive window head the parts table with "Receive parts" (small p); the master's code also has a label "Total cost" (small c).

**The PRD says:** The PRD does not mention a section heading; every other label in this feature is in Title Case ("Receive Parts").

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Keep a heading, written "Receive Parts".
- b) Keep it as drawn, "Receive parts".
- c) No heading.

**Our recommendation: (a).** Title Case matches the window title and the rest of ShopView's labels.

---

## Question 134 — Receive Parts: Destination and PO columns

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-71

**The design shows:** The parts table has its own Destination and PO columns (caption z25: "Part Number, Description, Destination and PO in their own columns").

**The PRD says:** The PRD lists the columns Part Number, Description, Cost, Sell, Qty Ordered, Qty Received and Total, and says "under each part's description, a line shows its destination and po" and "there is no destination column".

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- b) Follow the design: Destination and PO columns.
- a) Follow the PRD: a line under the description, no Destination or PO column.

**Our recommendation: (b).** The design change is newer and gives the description more room; if you choose B, please update the PRD so the cases can follow it.

---

## Question 135 — Tasks Receive tab: where Status sits, and the narrow Qty column

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-72

**The design shows:** The Receive tab shows Vendor, Status, PO, PO Created. The Qty column is about 40 pixels wide at 1440 and 1536.

**The PRD says:** The PRD says every Tasks tab has a PO column right after Vendor, and that every Tasks table shows all its columns.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: PO right after Vendor; Status after PO Created.
- b) Follow the design: Status between Vendor and PO.

**Our recommendation: (a).** It keeps PO in the same place on every tab; please also confirm the Qty width is acceptable for 3-digit quantities.

---

## Question 136 — Receive Parts: long descriptions and the freight column

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-73

**The design shows:** From a PO, the Description box cuts "Cab mount bushing" to "Cab mount bush". With the Freight column, the boxes show only "Hc", "Alt", "Ca" and the headers run together.

**The PRD says:** The PRD says nothing about long text on Receive Parts (on Tasks it says a long read-only description wraps and other text ends with "...").

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Wrap or widen so the full description shows, also with Freight.
- b) Accept cut-off text, with the full text on hover.
- c) Keep as drawn.

**Our recommendation: (a).** Receiving needs the user to recognise each part; three letters are not enough.

---

## Question 137 — New PO window: parts table wider than the window

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-74

**The design shows:** The parts table (about 791 pixels) is wider than its area (about 670 pixels): Total Cost and Action are cut off, the Add button is half hidden and the table scrolls sideways, at 1440 and 1536.

**The PRD says:** The PRD does not describe this window's width.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Fit the table in the window with no sideways scroll.
- b) Keep the sideways scroll.

**Our recommendation: (a).** A half-hidden Add button is easy to miss, and Tasks already promises no sideways scrolling.

---

## Question 138 — Settings › Work Orders: saving the parts switches

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-75

**The design shows:** Each parts switch saves at once and shows a line such as "Require Ordering Parts is now off." / "Require Ordering Parts is now on."

**The PRD says:** The PRD does not describe how these switches save or confirm.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Keep today's way of saving the Settings page.
- b) Follow the design: save at once with the confirmation line.

**Our recommendation: (a).** Settings pages are kept as today in this feature; if you choose B, please give the exact words for each switch.

---

## Question 139 — The blue "New" pill beside new window titles

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-76

**The design shows:** A blue "New" pill shows beside new things, for example "Receive Parts". The design's notes say it marks changes, although the design system says no release badges.

**The PRD says:** The PRD does not mention a "New" pill.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) It is a design marker only: not built.
- b) Build it in ShopView.

**Our recommendation: (a).** The design's own note says it marks changes for reviewers, and the design system forbids release badges.

---

## Question 140 — Field messages the PRD does not have

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-77

**The design shows:** The design's code holds the messages "Choose a destination.", "Enter a description.", "Enter a quantity of 1 or more.", "Enter the sell price as a number.", "Enter the cost as a number." (the Tasks Add Part row's fields) and "Choose a vendor first."

**The PRD says:** On Tasks the PRD keeps Save greyed out with the tooltip "Still needed: [fields]."; it has none of these messages.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: greyed-out Save with the "Still needed" tooltip only.
- b) Also show these messages; please say where.

**Our recommendation: (a).** One way of telling the user what is missing is easier to learn, and the PRD's tooltip already does it.

---

## Question 141 — Texts in the design's code that no board shows

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** none (cases follow the PRD as written)

**The design shows:** The master prototype's code still holds texts of retired or undescribed parts: the vendor invoice total ("Vendor invoice total typed:", "Enter the vendor invoice total as a number.", "Vendor total not entered.", "Totals match", "Vendor discount", "Enter the total and freight as numbers."), follow-ups ("Vendor collected", "Vendor has not yet confirmed.", "No active follow-ups."), sort and group options ("No grouping", "Most parts", "Fewest parts", "Recently modified"), "Receive into bin", "Status changed by hand", "Tick parts first."

**The PRD says:** The PRD says there is no vendor invoice total to type, has no follow-up field, groups Tasks only by Work Order or Vendor and sorts by clicking a column header.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. No case is held; your answer adds or removes checks.
**Choices:**

- a) They are not needed: not built.
- b) Some are wanted; please list which.

**Our recommendation: (a).** None of them is on a board and the PRD and the design's own notes retire the vendor invoice total.

---

## Question 142 — Stock pills: what decides green, amber or red

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** none (cases follow the PRD as written)

**The design shows:** Stock pills such as "11 Available" show green in some places and amber in others; "0 Available" is red.

**The PRD says:** The PRD does not describe these pills.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. No case is held; your answer adds or removes checks.
**Choices:**

- a) Green above Min, amber at or below Min, red at 0.
- b) Another rule; please give it.

**Our recommendation: (a).** It matches how the Inventory tab decides a part is under-supplied; with a rule we can write a look check.

---

## Question 143 — Receive Parts cost notice: "Average Cost" or "Avg Cost"

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-80

**The design shows:** The note under an inventory line reads "Updating the cost updates the part's Average Cost and its sell price from the pricing matrix." and, for a fixed sell price, "Updating the cost updates the part's Average Cost."

**The PRD says:** The PRD's notices read "Updating the cost updates the part's Avg Cost and its sell price from the pricing matrix." and "Updating the cost updates the part's Avg Cost."

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Follow the PRD: "Avg Cost" (today's Inventory column name).
- b) Follow the design: "Average Cost".

**Our recommendation: (a).** "Avg Cost" is the name the user sees on the Inventory list today, so the notice points at a column they can find.

---

## Question 144 — Tasks PO column: header tooltip says "Blank", the PRD says a dash

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-81

**The design shows:** The PO column header's tooltip reads "The purchase order the part is on. Blank until the part is ordered." while the cells show a dash.

**The PRD says:** The PRD says the PO column shows the part's PO number once it has one, and a dash before that. It has no header tooltip.

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- a) Keep the tooltip, worded to match the dash ("A dash until the part is ordered.").
- b) Keep the tooltip as drawn.
- c) No header tooltip.

**Our recommendation: (a).** The help text should describe what the user actually sees in the cell.

---

## Question 145 — "Which line is this part for?" window: second sentence

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** PR-D-83

**The design shows:** Boards 2.6 and 20.6 read "S2-1057 has 3 lines. Choose the line for Hose."

**The PRD says:** The PRD reads "[work order] has [N] lines. Choose the line this part goes on."

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. Until you choose, the design version case listed above is held; the case that follows the PRD runs meanwhile.
**Choices:**

- b) Follow the design: "Choose the line for [part]."
- a) Follow the PRD: "Choose the line this part goes on."

**Our recommendation: (b).** Naming the part helps when several parts are added in a row; if you choose B, please update the PRD sentence.

---

## Question 146 — Button label "Add to This Vendor Invoice"

- **Feature squad:** PO and Receiving
- **PRD ids:** none (design compared with the PRD as a whole)
- **Held cases:** none (cases follow the PRD as written)

**The design shows:** The master prototype's code has a button "Add to This Vendor Invoice" beside the part-name box ("e.g. Oil filter") and "Cancel add part"; the confirmation on boards 3.4 and 20.15 uses "Add to Vendor Invoice".

**The PRD says:** The PRD's button is "Add to Vendor Invoice".

**Why it matters to a tester:** A tester checks the screen against one expected wording or layout. No case is held; your answer adds or removes checks.
**Choices:**

- a) "Add to Vendor Invoice" everywhere.
- b) Keep "Add to This Vendor Invoice" where the design's code uses it; please say where that is.

**Our recommendation: (a).** One label for one action is easier to learn.

---

## Question 147 — Work order part status after Pick: "Picked" on design board 19.10, "Received" in review decision OQ-41

- **Feature squad:** PO and Receiving
- **PRD ids:** S1-R50
- **Held cases:** PR-D-84

**What is unclear.** Design board 19.10 ("Picking turned off: the inventory part shows Picked with no Pick button") and the captions of boards 16.2 and 16.3 show a stock part as "Picked". Review decision OQ-41 (answered from today's product) says "a received vendor part and a picked inventory part both show Received; there is no Picked pill", and that board 16.3 was corrected. PRD v146 does not name these statuses (S1-R50 keeps today's Require Picking Inventory Parts setting), so the PRD does not settle which word shows.
**Why it matters to a tester.** A tester checks the status word on the work order's Parts tab; "Picked" and "Received" cannot both pass.
**Possible answers.**
- a) Keep today's word: a picked stock part shows "Received", as review decision OQ-41 says; the boards are only drawings.
- b) Show "Picked" for a picked stock part, as board 19.10 draws (a change from today, to add to the PRD).
- c) Something else (please give the word).
**Recommended answer:** (a). The PRD keeps today's picking behaviour, and OQ-41 records today's word; a new word would be a change the PRD does not describe.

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
- **Held cases:** PR-D-87

**The design shows:** Boards 20.2 and 20.11 show Quick Receive opening with one blank part row already in place: empty Part Number and Description, Destination "Inventory", Cost and Sell Price $0.00, Qty 1, Total $0.00. The row is there before "+ Add Part" is clicked.

**The PRD says:** S6-R43: "Quick Receive opens an empty receive window like Receive Parts, with Vendor …, Vendor Invoice # and Invoice Date, which defaults to today. Quick Receive opens with the cursor in Vendor." S6-R44: "+ Add Part puts the cursor in the new line's Part Number". The PRD does not say whether "empty" includes one blank row.

**Why it matters to a tester:** A tester counts the part rows when the window opens and after "+ Add Part" is clicked. With a blank starting row, the first "+ Add Part" makes two rows. Without one, it makes the first row. Until you choose, the design version case is held. The cases that follow the PRD (PR-D-41 and the Story 6 Quick Receive case) check only what both readings share.

**Choices:**

- a) No part row until "+ Add Part" is clicked ("empty" means no lines).
- b) One blank part row is ready when the window opens, as the design draws (Destination "Inventory", Qty 1).

**Our recommendation: (b).** A blank row saves a click on every Quick Receive, and the cursor still starts in Vendor as S6-R43 asks. Please add one sentence to S6-R43 either way, so the story case and the design case can follow the same words.

---

## Appendix A — Withdrawn (not for the page; kept for the record)

Raised by the "What must not change" worker and withdrawn the same day because the sources already answer them (copied from `drafts/PO-QUESTIONS-W8.md`):

- **Old W8-Q2 — Average Cost after a vendor invoice edit (INV-48).** Answered by review item IT-31 and PRD v146 S9-R12, S9-R18 and S13-R61: a cost or quantity change re-averages the stock still on hand, and units already used keep their cost. Case PR-INV-048 released; PR-INV-048-2 added (4 filters at $10.00, 2 used, cost edited to $12.00 → Avg Cost $12.00 on the 2 on hand, the work order's parts still cost $10.00).
- **Old W8-Q4 — Which right removes a PO line or deletes a PO (INV-77).** Answered by review items IT-49, IT-66 and OQ-67 and PRD v146 S16-R2: Vendor and order management › Delete, as today, and no role gains or loses a right. Case PR-INV-077 released and reworded (Delete PO lives in the PO detail ⋮).
- **Old W8-Q8 — Part-number search on Receive (INV-32).** Answered by review item OQ-21: today's code already ignores asterisks and spaces, and Receive's search reuses today's normalisation, as S6-R5 says; review item IT-104 keeps search ignoring dots while the duplicate check starts counting them. Case PR-INV-032 released.

## Appendix B — Draft numbers merged into one question

| Question | Draft numbers |
|---|---|
| 23 | W1-Q23, W9-Q24 |
| 50 | W3-Q4, W9-Q9 |
| 52 | W3-Q6, W6-Q21 |
| 64 | W4-Q1, W8-Q1 |

The full draft-number map is in `QUESTION-NUMBER-MAP.json`.
