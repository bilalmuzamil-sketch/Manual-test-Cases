# Code coverage — W1 (Stories 1 and 2), 21 Dec 2026

Squad: PO and Receiving (epic SV-13714, PRD v146). Drafts: `DRAFTS-W1-2026-12-21.json`. (H) = held on a PO question; (NM) = not runnable by hand (no_manual, AUTOMATION HOLD with reason).

Totals: 204 drafts — 140 in "Gather and follow parts needs", 4 in "To be Run On Staging", 60 in "Order work-order parts and inventory"; held 35; not runnable by hand 7.

## 1. Every requirement id (90) → drafts

| Id | Requirement (first 150 characters) | Drafts |
|---|---|---|
| S1-R1 | S1-R1: The Tasks workspace brings together work-order, part-sale and inventory purchasing needs for the active location. The Parts navigation keeps th | PR-S1-01, PR-S1-02, PR-S1-03, PR-S1-04, PR-S1-54 |
| S1-R45 | S1-R45: Group By sets the grouping. It is a filter chip in the Tasks toolbar (S1-R36), like the filters on today’s Work Orders list. It reads “Group B | PR-S1-54, PR-S1-56, PR-S1-57, PR-S1-58, PR-S1-60(H) |
| S1-R46 | S1-R46: On every Tasks tab the Description column sits right after Part Number. | PR-S1-61, PR-S1-62, PR-S1-64 |
| S1-R47 | S1-R47: Every Tasks tab has a PO column right after Vendor. It shows the part’s PO number once it has one, and a dash before that. | PR-S1-61, PR-S1-62, PR-S1-64, PR-S2-31 |
| S1-R41 | S1-R41: A blue New pill shows next to Tasks in the Parts left navigation for one working week from release day. It shows nowhere else on Tasks. | PR-S1-139(H) |
| S1-R42 | S1-R42: The Tasks page has a ⋮ menu with Audit Log at the right end of the toolbar, after Add Part (S1-R36). It opens the Purchase Orders Audit Log (S | PR-S1-121, PR-S1-123 |
| S1-R2 | S1-R2: Show four tabs in the Tasks workspace, in this order: Requested, Auth To Order, Inventory and Receive. Tasks opens on Requested. With Require O | PR-S1-05, PR-S1-06, PR-S1-08, PR-S1-09, PR-S1-65 |
| S1-R29 | S1-R29: Each part shows on one tab, from its status today: > - Inventory: an Under-supplied tracked inventory part (S2-R20). > - Requested: a vendor p | PR-S1-02, PR-S1-06, PR-S1-08, PR-S1-10, PR-S1-11, PR-S1-12, PR-S1-13, PR-S1-14, PR-S1-15, PR-S1-16(H), PR-S1-17, PR-S1-18(H), PR-S1-108 |
| S1-R3 | S1-R3: Every part line identifies its work order, part sale or Inventory destination. Show Vendor Missing where there is no vendor. A separately reser | PR-S1-07, PR-S1-19, PR-S1-20, PR-S1-21, PR-S1-22, PR-S1-55 |
| S1-R4 | S1-R4: Staff find purchasing needs with Search, which matches part number, description, vendor, PO number, work-order or part-sale number and customer | PR-S1-27, PR-S1-28, PR-S1-29(H), PR-S1-30 |
| S1-R5 | S1-R5: A PO flagged Parts Missing (S4-R13) is listed in Drafts on Tasks (S3-R15, S4-R16). After authorized staff use Receive Later, Tasks shows the pa | PR-S1-23, PR-S1-24 |
| S1-R6 | S1-R6: The Receive tab shows the remaining quantities and original POs. A partly received part shows how many are still to come in the Status column,  | PR-S1-25, PR-S1-38 |
| S1-R49 | S1-R49: On the Receive tab, a placed PO with no lines shows as its own group, open, labelled with its PO number and “No Parts Yet”. A + Add Part link  | PR-S1-142, PR-S1-143(H) |
| S1-R7 | S1-R7: A part still waiting to be received more than 10 calendar days after its clock starts, counted in the location’s time zone, is flagged with an  | PR-S1-34, PR-S1-35, PR-S1-36, PR-S1-37, PR-S1-38, PR-S1-39, PR-S1-40(H), PR-S1-41(H), PR-S1-42 |
| S1-R9 | S1-R9: Show 50 rows per page with search and navigation to further results. In Tasks, each work-order group or vendor group counts as one row in its r | PR-S1-43, PR-S1-44, PR-S1-45, PR-S1-46 |
| S1-R10 | S1-R10: Staff sort a tab by clicking a column header; a second click reverses the order. There is no Sort dropdown; grouping uses Group By (S1-R45). T | PR-S1-47, PR-S1-48, PR-S1-49(H), PR-S1-50, PR-S1-53 |
| S1-R24 | S1-R24: Sorting by a column sorts groups by their first value in it, and parts inside a group the same way. Ties break by work order number, then part | PR-S1-47, PR-S1-51, PR-S1-52(H), PR-S1-53 |
| S1-R12 | S1-R12: For each Parts working list, distinguish initial loading, a genuinely empty result and a refresh failure. A failed refresh retains the last kn | PR-S1-31, PR-S1-32(NM), PR-S1-33(NM), PR-S1-141(H) |
| S1-R15 | S1-R15: Follow the client’s existing Require Ordering Parts setting. When a vendor-sourced part awaits a manual Order action, show it on the Auth To O | PR-S1-06, PR-S1-07 |
| S1-R50 | S1-R50: Follow the client’s existing Require Picking Inventory Parts setting, as today. With it off, inventory parts on an approved line need no Pick  | W8 — INV-05 (Require Picking Inventory Parts, as today) |
| S1-R16 | S1-R16: Group by work order is the default view (S1-R45). In Group by vendor, parts without an assigned vendor show in a Vendor Missing group. Each ro | PR-S1-02, PR-S1-19, PR-S1-44, PR-S1-54, PR-S1-55, PR-S1-59, PR-S1-91 |
| S1-R17 | S1-R17: On the Requested tab, automatically show vendor parts on work-order lines awaiting customer approval when their existing part status is Reques | PR-S1-10, PR-S1-11, PR-S1-70, PR-S1-76, PR-S1-140(H) |
| S1-R18 | S1-R18: Every group on every tab starts collapsed when staff open Tasks from the menu and when they switch tabs, except a No Parts Yet group (S1-R49). | PR-S1-45, PR-S1-56, PR-S1-60(H), PR-S1-65, PR-S1-66, PR-S1-67, PR-S1-68, PR-S2-60 |
| S1-R40 | S1-R40: Every tab has one arrow button next to the select-all checkbox. Its tooltip reads Expand All, or Collapse All when every group on the page is  | PR-S1-69 |
| S1-R19 | S1-R19: Tasks shows the PO line’s cost to five decimals when one exists; otherwise the work-order part’s cost to two decimals. Apply S16-R5. Tasks and | PR-S1-70, PR-S1-72, PR-S1-83, PR-S1-84(H), PR-S1-85(H) |
| S1-R20 | S1-R20: A part on an approved work-order line shows on the Auth To Order tab, or on the Receive tab under S1-R15, even if it has no cost yet. Its row  | PR-S1-12, PR-S1-144(H) |
| S1-R21 | S1-R21: On the Requested tab, staff can edit a part’s cost, quantity, part number, description and vendor in place on its row, with no dialog. Clickin | PR-S1-12, PR-S1-70, PR-S1-72, PR-S1-73, PR-S1-74, PR-S1-75(H), PR-S1-77, PR-S1-78(H), PR-S1-79(NM), PR-S1-80(NM), PR-S1-81, PR-S1-87, PR-S1-92, PR-S1-93, PR-S1-94, PR-S1-95(H), PR-S1-107(NM), PR-S1-132 |
| S1-R51 | S1-R51: A row with unsaved edits shows an amber “Unsaved” beside its Save button until it is saved. | PR-S1-12, PR-S1-70, PR-S1-92, PR-S1-100, PR-S1-106(H) |
| S1-R52 | S1-R52: Leaving Tasks, switching tabs or choosing Receive while any row is unsaved asks once: “You have unsaved changes on \[N\] lines.”, with Keep Ed | PR-S1-100, PR-S1-101, PR-S1-102, PR-S1-103, PR-S1-104, PR-S1-105(H), PR-S1-107(NM) |
| S1-R53 | S1-R53: Unsaved edits are never kept. Coming back to Tasks shows the saved values, as on the work order. | PR-S1-105(H) |
| S1-R30 | S1-R30: The Requested tab shows these columns, in order: Work Order, Part Number, Description, Qty, Vendor, PO, Cost, Sell Price and Margin. Staff edi | PR-S1-10, PR-S1-61, PR-S1-71, PR-S1-86 |
| S1-R31 | S1-R31: Typing a cost on a Requested tab row fills in the sell price from the pricing matrix, as on the work order today (S9-R2). Staff can change it. | PR-S1-70, PR-S1-71, PR-S1-72, PR-S1-76 |
| S1-R35 | S1-R35: Editing Cost and Sell Price on the Requested tab needs Work order lines › Create & Edit and See Financial Data (S16-R5). | PR-S1-81, PR-S1-82 |
| S1-R25 | S1-R25: The same in-place edits and row Save (S1-R21) are available on the Auth To Order tab; the quantity edit there follows S2-R18. Order is disable | PR-S1-87, PR-S1-88, PR-S1-89, PR-S1-90, PR-S1-91 |
| S1-R43 | S1-R43: On the Receive tab, staff edit a part’s part number, description, vendor, cost and sell price in place on its row and save them with the row’s | PR-S1-07, PR-S1-97, PR-S1-98, PR-S1-99(H) |
| S1-R54 | S1-R54: The Receive tab has a PO Created column after PO, showing the PO’s creation date. Clicking its header sorts newest first; a second click sorts | PR-S1-62, PR-S1-63 |
| S1-R55 | S1-R55: On the Receive tab, Vendor, Cost and Sell Price show as plain values. Hovering shows a box around the value, and clicking it lets staff type. | PR-S1-96 |
| S1-R44 | S1-R44: On every tab, each work-order and part-sale group on Tasks ends with a + Add Part link under its lines, as on the work order today. It works e | PR-S1-108, PR-S1-109, PR-S1-110 |
| S1-R48 | S1-R48: Tasks also has a page-level Add Part, the blue main button in the toolbar on every tab (S1-R36), with a Destination list: Inventory, or a work | PR-S1-110, PR-S1-111, PR-S1-112, PR-S1-113, PR-S1-114, PR-S1-115, PR-S1-116, PR-S1-117, PR-S1-118, PR-S1-119(H), PR-S1-120, PR-S1-121, PR-S1-122(H) |
| S1-R32 | S1-R32: On the Receive tab, the bar offers Undo Placement for the ticked parts (S5-R16). Staff can’t move a part to another tab by hand. A part’s tab  | PR-S2-47 |
| S1-R28 | S1-R28: On the Auth To Order tab, a saved cost edit changes the PO line’s cost when one exists, otherwise the work-order part’s cost. It never changes | PR-S1-12, PR-S1-88 |
| S1-R22 | S1-R22: Each part records an assignee: the staff member who last acted on the part, from their login. Acting means adding the part, editing and saving | PR-S1-123, PR-S1-125, PR-S1-126, PR-S1-131(H), PR-S1-132, PR-S1-133 |
| S1-R33 | S1-R33: The Assignee filter is a filter chip in the Tasks toolbar, right of Group By, like the Technician filter on today’s Work Orders list. Its menu | PR-S1-59, PR-S1-125, PR-S1-127, PR-S1-128, PR-S1-130, PR-S1-131(H) |
| S1-R57 | S1-R57: Once staff tick a name, the Assignee chip reads “Assignee: \[first choice\]”, adding “, +\[N\]” for more. Hovering it shows an X in place of i | PR-S1-128, PR-S1-129(H) |
| S1-R36 | S1-R36: The Tasks title sits at the top of the page, with the four tabs directly under it. Below the tabs, a toolbar above the table has Search at the | PR-S1-05, PR-S1-08, PR-S1-111, PR-S1-121, PR-S1-124, PR-S2-55 |
| S1-R37 | S1-R37: Expanding or collapsing a group doesn’t move or resize any column. A line separates each group from the next, and an open group has a light ba | PR-S1-134, PR-S1-135, PR-S1-136 |
| S1-R56 | S1-R56: When a part moves to another group or tab on Tasks, for example after a vendor change or a save, Tasks opens the group it lands in, scrolls to | PR-S1-91, PR-S1-99(H), PR-S1-138(H) |
| S1-R38 | S1-R38: Every Tasks table fits the page width and shows all its columns, with no sideways scrolling. The table scrolls inside its own area, so the tit | PR-S1-68, PR-S1-137 |
| S1-R39 | S1-R39: Only the Receive tab has a Status column. It shows the Overdue pill (S1-R7) and, on a partly received part, “\[N\] remaining” on one line with | PR-S1-25, PR-S1-26, PR-S1-34, PR-S1-62, PR-S1-135 |
| S1-N1 | S1-N1: A location switch must not expose another location’s orders or carry its selected parts into a new order. | PR-S1-03, PR-S1-04 |
| S1-N2 | S1-N2: A search with no match shows “No parts match your search.” with Clear Search. An empty worklist is not shown as a loading failure. | PR-S1-31, PR-S1-141(H), PR-S2-44 |
| S1-E1 | S1-E1: After authorized staff use Receive Later on a work-order part, Tasks shows it on the Receive tab with its PO reference and the Awaiting Vendor  | PR-S1-24 |
| S1-E2 | S1-E2: If 51 groups match in either Tasks grouping, the first page shows 50 groups and the next page shows the remaining group. In Group by vendor, Ve | PR-S1-42, PR-S1-43, PR-S1-44, PR-S1-46 |
| S1-E3 | S1-E3: On work order S2-1042, the radiator is Quoted on a line still awaiting approval, and an approved hose on the same job has no cost yet. The radi | PR-S1-12 |
| S1-E4 | S1-E4: An advisor saves an unpriced vendor rotor on a work-order line awaiting approval. Tasks lists the rotor on the Requested tab. The rotor has a p | PR-S1-70 |
| S1-E5 | S1-E5: Work order S2-1057 has 60 part lines, of which 12 match Auth To Order. In that tab, show one collapsed row with the work order number, its vehi | PR-S1-45 |
| S1-R8 | S1-R8: “Parts could not be loaded.” shows with a Try Again button. Keep the active location and filters; Try Again reloads the parts. Leave existing v | PR-S1-32(NM) |
| S2-R1 | S2-R1: Use the existing work-order PO for that job’s requested parts. Staff can select and order the applicable lines directly from the job or the gro | PR-S2-01 |
| S2-R2 | S2-R2: On Tasks, only the parts staff tick are ordered. Other available parts stay unticked. On the work order, each part has its own Order button (S4 | PR-S1-09, PR-S2-02 |
| S2-R3 | S2-R3: A work-order part already associated with its PO does not need Add Part before ordering. Recording the order updates both the work order and Ta | PR-S1-08, PR-S1-09, PR-S2-01 |
| S2-R4 | S2-R4: Staff add parts to an inventory PO with PO detail’s Add Part, as today, or from the PO’s row ⋮ on the Purchase Orders list: on any inventory PO | PR-S2-14, PR-S2-15, PR-S2-16, PR-S2-17, PR-S2-18(NM), PR-S2-19 |
| S2-R29 | S2-R29: PO detail’s Add Part is also on work-order and part-sale POs that aren’t fully received. Destination starts as Inventory (S3-R23); staff choos | PR-S2-20, PR-S2-21, PR-S2-22, PR-S2-23, PR-S2-24(H), PR-S2-25 |
| S2-R9 | S2-R9: On the Inventory tab, each part’s order quantity defaults to the configured Max, or Min if Max is unset or below Min, less Total Qty, On order  | PR-S2-05, PR-S2-15, PR-S2-26, PR-S2-27, PR-S2-28, PR-S2-29 |
| S2-R11 | S2-R11: Keep job parts on their work-order PO and inventory parts on a separate inventory PO, including when staff order both from the same vendor in  | PR-S2-05 |
| S2-R13 | S2-R13: In Tasks, staff tick permitted lines on the current tab across vendors at the active location, in either work-order or vendor grouping. Ticks  | PR-S1-04, PR-S1-96, PR-S2-30, PR-S2-31, PR-S2-37, PR-S2-45 |
| S2-R18 | S2-R18: On the Auth To Order tab, the quantity edit changes only the quantity ordered on the PO line. The work-order or part-sale line keeps its appro | PR-S1-89, PR-S2-13(H) |
| S2-R14 | S2-R14: When staff choose Order, record the order for the ticked parts straight away, with no review screen. Record one order per vendor. After the sa | PR-S1-08, PR-S2-01, PR-S2-02, PR-S2-03, PR-S2-04(H), PR-S2-06, PR-S2-10, PR-S2-11(H), PR-S2-55 |
| S2-R23 | S2-R23: For ticked inventory parts, Order creates and places a new inventory PO for each vendor, with only the ticked parts. It leaves that vendor’s D | PR-S2-05, PR-S2-06, PR-S2-30, PR-S2-33, PR-S2-36, PR-S2-38 |
| S2-R15 | S2-R15: When staff choose Order in Tasks, check whether any ticked part has already been ordered since the list loaded. If so, pause the whole action  | PR-S2-07, PR-S2-08(H) |
| S2-R16 | S2-R16: In Tasks, the bar appears once a part is ticked. It stays in place while the table scrolls (S2-R30), so staff can keep ticking parts. On Inven | PR-S1-77, PR-S1-78(H), PR-S2-07, PR-S2-09(NM), PR-S2-10, PR-S2-31, PR-S2-37, PR-S2-42, PR-S2-46, PR-S2-47 |
| S2-R30 | S2-R30: The bar takes the place of the Tasks toolbar while parts are ticked, full width above the table and in the same place on every tab. No empty s | PR-S2-46 |
| S2-R31 | S2-R31: While two or more parts are ticked, each row’s Order and Receive buttons stay in place but are disabled, with the tooltip “Use the bar above f | PR-S2-48, PR-S2-49 |
| S2-R32 | S2-R32: The PO detail parts table shows these columns, in order: Part Number, Description, Destination, Ordered, Received, Cancelled, Outstanding and  | PR-S2-56 |
| S2-R19 | S2-R19: The Tasks table has checkboxes at three levels: select all in its header, in its own cell left of the first column, one on each group row and  | PR-S2-41, PR-S2-50, PR-S2-51, PR-S2-52 |
| S2-R25 | S2-R25: The bar’s count and actions cover the ticked parts that match the current tab, search and filter. A ticked part stays ticked and counted while | PR-S1-30, PR-S2-51, PR-S2-52, PR-S2-53, PR-S2-54(H) |
| S2-R20 | S2-R20: The Inventory tab lists tracked inventory parts at the active location whose Total Qty (a negative count as zero), On order and On draft PO qu | PR-S1-116, PR-S2-15, PR-S2-26, PR-S2-28, PR-S2-35, PR-S2-44 |
| S2-R27 | S2-R27: The Inventory tab shows these columns, in order: Part Number, Description, Vendor, PO, Bin Location, Total Qty, Min, Max, Cost and Order Qty.  | PR-S1-50, PR-S2-31, PR-S2-32 |
| S2-R21 | S2-R21: On the Inventory tab, Order places a new inventory PO per vendor for the ticked parts straight away (S2-R23). Tasks has no Create Draft PO; st | PR-S2-30, PR-S2-36, PR-S2-37, PR-S2-39, PR-S2-47 |
| S2-R28 | S2-R28: On the Inventory tab, staff can change a part’s vendor or cost on its row for this order only. The change goes on the inventory PO line and do | PR-S2-32, PR-S2-33, PR-S2-34, PR-S2-35 |
| S2-R22 | S2-R22: Inventory reorders show only on the Inventory tab, never on the Requested or Auth To Order tab. | PR-S1-115, PR-S2-40 |
| S2-R24 | S2-R24: On the Inventory tab, Order needs Vendor and order management › Create & Edit at the active location, the right that creates inventory POs tod | PR-S2-41 |
| S2-N1 | S2-N1: Placed or received parts can’t be bought again by adding them to another PO. Recording previously unentered details of the same actual order un | PR-S2-57(H) |
| S2-N2 | S2-N2: Keep a vendorless part visible in its applicable task state. For manually recording an actual vendor order in Tasks, staff identify the vendor. | PR-S1-07, PR-S1-22, PR-S1-90 |
| S2-N3 | S2-N3: Reviewing or confirming a draft does not place the order. | PR-S2-58, PR-S2-59(H) |
| S2-N4 | S2-N4: If a ticked part’s order quantity is blank or 0, Order on the Inventory tab orders nothing and shows “Enter an order quantity for \[part\].” | PR-S2-42, PR-S2-43 |
| S2-E1 | S2-E1: A job with 60 part lines remains grouped by work order. Staff can order its 10 Auth To Order lines while its 5 Requested lines and 3 Vendor Mis | PR-S2-60 |
| S2-E3 | S2-E3: On the Inventory tab, staff tick Napa’s Under-supplied filters and hoses, adjust the quantities in the row and choose Order: one inventory PO f | PR-S2-30 |
| S2-E4 | S2-E4: To meet Napa’s free-shipping threshold, staff tick a radiator for work order S2-1057 and brake pads for part sale P2-1062 on the Auth To Order  | PR-S2-06 |
| S2-E5 | S2-E5: While one employee has a radiator, brake pads and filters ticked, another employee orders the radiator. When the first employee chooses Order,  | PR-S2-07, PR-S2-08(H) |
| S2-R10 | S2-R10: “The purchase order could not be saved. Your entries are kept.” shows as a toast with a Try Again button. Keep selection, quantities and enter | PR-S2-09(NM), PR-S2-12(H) |

Not testable by hand (fully): none. Parts not testable by hand, each with a no_manual draft: a list-load failure and the loading state (S1-R8, S1-R12: PR-S1-32, PR-S1-33), save failures (S1-R21, S1-R52, S2-R10: PR-S1-79, PR-S1-80, PR-S1-107, PR-S2-09) and a placement failure (S2-R4 / S4-R10: PR-S2-18).
Not tested (no observable result): S1-R22 "The assignee sends no notification and doesn’t change what other staff can see or do" — there is nothing to observe beyond the other assignee cases, which show staff keep acting on assigned parts (PR-S1-126).

## 2. §8 messages for Stories 1 and 2 (word for word) → drafts

| Requirement | Message | Drafts |
|---|---|---|
| S1-R8 | Parts could not be loaded. (Try Again) | PR-S1-31, PR-S1-32(NM), PR-S1-141(H), PR-S2-44 |
| S1-N2 | No parts match your search. (Clear Search) | PR-S1-09, PR-S1-11, PR-S1-13, PR-S1-15, PR-S1-24, PR-S1-31, PR-S1-33(NM), PR-S1-40(H) … |
| S1-R21 | Couldn’t save. (Try Again) | PR-S1-79(NM), PR-S1-80(NM), PR-S1-107(NM) |
| S1-R21 | Still needed: [fields]. | PR-S1-73, PR-S1-74, PR-S1-87 |
| S1-R21 | Still needed on [N] parts: [fields]. | PR-S1-78(H) |
| S1-R21 | No changes to save. | PR-S1-78(H), PR-S1-87, PR-S1-92, PR-S1-106(H) |
| S2-R31 | Use the bar above for the ticked parts. | PR-S2-48, PR-S2-49 |
| S1-R25 | Choose a vendor for every ticked part first. | PR-S1-90, PR-S2-35 |
| S1-R48 | [part number] already exists at this location. | PR-S1-117 |
| S1-R48 | Enter a part number for the Inventory part. | PR-S1-118 |
| S1-R48 | Added [part] to Inventory. | PR-S1-115, PR-S1-116, PR-S1-121 |
| S1-R48 | Which line is this part for? | PR-S1-112, PR-S1-113, PR-S1-114 |
| S2-R20 | Choose a vendor for every ticked part first. | PR-S1-90, PR-S2-35 |
| S2-R20 | No inventory parts need ordering. Parts show here when on hand plus on order is at or below Min and an order quantity of at least 1 is suggested. | PR-S2-44 |
| S2-R10 | The purchase order could not be saved. Your entries are kept. (Try Again) | PR-S2-09(NM) |
| S2-R15 | [Part] was ordered by [name] at [time]. Untick it to continue. | PR-S2-07 |
| S2-N4 | Enter an order quantity for [part]. | PR-S2-42, PR-S2-43 |
| S2-R29 | Parts can’t be added to an invoiced or paid work order or part sale. | PR-S2-23 |
| S4-R10 via S2-R4 | Placement could not be confirmed. Check the PO and try again. | PR-S2-18(NM) |

## 3. "As today" sentences

| Id | Sentence | Covered by |
|---|---|---|
| S1-R1 | The Parts navigation keeps the parts catalog label “Part Library”, as today. | PR-S1-01; W8 (INV-01) |
| S1-R50 | Follow the client’s existing Require Picking Inventory Parts setting, as today. | W8 (INV-05) |
| S1-R15 / S2-N2 | Follow the client’s existing Require Ordering Parts setting / existing automatic work-order transition | PR-S1-06, PR-S1-07, PR-S1-37; W8 (INV-04) for statuses |
| S2-R2 / S4-R15 | each part has its own Order button (as today) | PR-S1-09, PR-S2-01; W8 (INV-13) |
| S1-R18 | number is a link that opens the work order, as in today’s app; same arrows as work order lines today; pinned as in reports today | PR-S1-65, PR-S1-68 |
| S1-R30 | Margin worked out as on the work order today | PR-S1-86 |
| S1-R31 | matrix fill as on the work order today | PR-S1-70, PR-S1-71 |
| S1-R44 / S1-R48 | + Add Part works exactly as on a work order today; Part Library suggestions as today | PR-S1-108, PR-S1-109, PR-S1-111 |
| S1-R21 | quantity edit as editing the line on the work order does today | PR-S1-72 |
| S2-R4 / S2-R23 | today’s cost rule; cost as today’s inventory PO; $0.00 as today’s Add Order Item | PR-S2-14, PR-S2-33, PR-S2-38 |
| S1-R45 / S1-R33 | chips like today’s Work Orders list filters | PR-S1-54, PR-S1-127 (look only) |
| S1-R29 / S1-R17 | part status today; Under-supplied (S2-R20) | PR-S1-10, PR-S1-11; W8 (INV-02 Under-supplied, INV-04 statuses) |

## 4. Numbers (Rule 116)

Every money or quantity result shows its arithmetic: matrix fill $120.00 + 50% = $180.00 (PR-S1-70); Inventory suggestions 10 − 0 − 3 − 1 = 6 (PR-S2-26), 5 − 2 = 3 and 6 − 1 = 5 (PR-S2-27), 10 − 4 = 6 and 4 − 4 = 0 (PR-S2-28), 10 − 2 − 0 − 3 = 5 (PR-S2-15), 30 − 2 − 8 = 20 (PR-S2-32), 10 − 2 = 8 (PR-S2-05, PR-S2-39); order fewer 3 − 2 = 1 (PR-S1-89); partial receipt 8 − 5 = 3 remaining and Total Qty 2 + 5 = 7 (PR-S2-39); Overdue boundary 11 days flagged vs 10 days not (PR-S1-34); counts 50 + 1 groups (PR-S1-43), 12 of 60 lines (PR-S1-45), 10 of 60 (PR-S2-60), "4 parts selected, 3 in collapsed groups" (PR-S2-53); cost $0.00 and five-decimal costs (PR-S2-38; PR-S1-85 held); PO detail Ordered 4 / Received 1 / Cancelled 3 / Outstanding 0 (PR-S2-56).

## 5. Rule 147 checks

1. Save with nothing changed: PR-S1-87, PR-S1-92, PR-S1-78 (H); unchanged-and-incomplete held (PR-S1-75, W1-Q question on tooltip precedence).
2. A way back for every one-way change: Remove on an added Inventory part (PR-S1-121); Quoted back to Requested held (PR-S1-140); Undo Placement is offered on the Receive bar (PR-S2-47; the dialog itself is Story 5's); Cancel (PR-S1-40).
3. New status on every surface: Draft line on PO detail, Receive tab and the Inventory suggestion (PR-S2-14, PR-S2-15); Awaiting Vendor Invoice on Tasks (PR-S1-24); Overdue on the Tasks row and PO detail line (PR-S1-34, PR-S1-39); Ordered on Tasks and the work order (PR-S1-08, PR-S1-09).
4. "Unchanged" in new states: sell price unchanged by an Auth To Order cost edit (PR-S1-12, PR-S1-88); work order line keeps its approved quantity (PR-S1-89); draft PO unchanged by Order (PR-S2-36); Inventory part vendor and cost unchanged (PR-S2-32, PR-S2-33, PR-S2-35); filter line unchanged when a Draft line is ordered (PR-S2-14); flag kept and confirmation time unchanged (PR-S2-21).
5. PRD decision vs a requirement: vendorless ordering on Tasks vs the work order (S1-R25 vs S4-R15) is a question on the sheet; cases follow the PRD and are not held.
6. Timing on one page: double-click Save (PR-S1-93), pick a vendor twice (PR-S1-94), double-click Order (PR-S2-10), act before a save or Order finishes (PR-S1-95 (H), PR-S2-11 (H)), teammate ordered first (PR-S2-07, PR-S2-08 (H)).
7. No silent failure: every action with a source message has a failure draft — row Save and bar Save (PR-S1-79, PR-S1-80), Save Changes (PR-S1-107), Order (PR-S2-09), PO detail Order (PR-S2-18), list load (PR-S1-32), Add Part refusals (PR-S1-117, PR-S1-118), blank or 0 quantity (PR-S2-42, PR-S2-43), Vendor Missing (PR-S1-90, PR-S2-35). Refresh on a changed order is held (PR-S2-12). Path map: `PATH-MAP-W1.md`.

## 6. Rule 141 (same conditions on both sides)

Overdue cases count days in the location's time zone and carry a 10-day control record on the same screen (PR-S1-34). Before/after layout check takes both screenshots in one sitting at one width (PR-S1-134). The four release-day cases run on staging only, with the data made before the feature reached staging (PR-S1-42, PR-S1-53, PR-S1-133, PR-S1-139).

## 7. Splits (Rule 136)

Search was split by field group (PR-S1-27 part number/description/vendor, PR-S1-28 PO/work order/customer/part sale). Tab placement rows of S1-R29 were split into one draft per row. Add Part refusals were split per message. Steps that depend on each other (save → reopen, before/after screenshots, two browsers) stay in one draft.

## 8. Reading coverage

- `requirements/RQ-part1.md`: lines 1–86 (context), 87–2313 (every S1 and S2 id), 4370–end (id list and open points) — 100% read.
- `sources/split/PRD-part1-header-to-story5.md`: S1/S2 ids and cross-references (S3-R14/R15/R23/R27, S4-R1/R9/R13/R14/R15/R16, S5-R5/R16/R24/R25) checked against the verbatim text; PRD v146 wins over the RQ notes.
- `requirements/RQ-part2.md` and `RQ-part3.md`: the cross-referenced ids S6-R1, S6-R2, S6-R9, S6-R42, S14-R1, S15-R10, S15-R12, S15-R18, S15-R23, S16-R4, S16-R5, S16-R11, S16-R12, S16-R20, S9-R2; §8 rows lines 4248–4390 for S1/S2/S4-R10.
- `REVIEW-DECISIONS-digest.md` (header and every S1/S2 hit), `v1-baseline/V1-BASELINE.md` (whole), `v1-baseline/INVARIANTS.md` (header and rows for these stories), `design-2026-12-21/FLOWS.md` (Flow 1, 9, 17, 19 lists), `work/captions.md` (Flow 1 captions, 9.2, 9.10, 9.11, 17.9), `DESIGN-VS-PRD.md` (header and every S1/S2 row), `drafts/CODE-COVERAGE-S8-MESSAGES.md` (whole).
