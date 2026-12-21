### Main.dc.html | prototype | PRD-27 master prototype (Design rebuild)


### Flow1-1.dc.html | flow-1 | 1.7 Tasks: tick Auth To Order parts across work orders, part sale
1.7 Tasks: tick Auth To Order parts across work orders, part sale. Each tab has a Select all in its table header: it ticks the parts in the groups that are open and leaves closed groups alone; a group's own checkbox still ticks its parts. Each group row has its own checkbox for the parts in that group and each part row has its own; a minus sign means only some of the parts below are ticked. The black bar takes the place of the toolbar at the top, full width, with no grip and no gap above the table. A part hidden by the search keeps its tick, but the bar counts and acts only on the parts that match the search (S2-R25). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling. z25d: with two or more parts ticked, each row's Order or Receive button stays in place but is disabled, and hovering it shows "Use the bar above for the ticked parts."; a row's Save stays enabled. With none or one ticked, the row buttons work.

### Flow1-2.dc.html | flow-1 | 1.8 After Order: the ordered lines leave Auth To Order (they show in Receive)
1.8 After Order: the ordered lines leave Auth To Order (they show in Receive). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling.

### Flow1-3.dc.html | flow-1 | 1.9 State: a teammate already ordered a ticked part, nothing is ordered
1.9 State: a teammate already ordered a ticked part, nothing is ordered. If a teammate orders a ticked part first, a toast at the bottom right says "[Part] ([destination]) was ordered by [name] at [time]. Untick it to continue." and nothing is ordered (S2-R15). Unticking the part moves it to Receive. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling. z25d: with two or more parts ticked, each row's Order or Receive button stays in place but is disabled, and hovering it shows "Use the bar above for the ticked parts."; a row's Save stays enabled. With none or one ticked, the row buttons work.

### Flow1-5.dc.html | flow-1 | 1.2 Requested, grouped by Work Order: edit a part in place; Cost, then Sell Price, then Margin (S1-R29)
1.2 Requested: grouped by Work Order, which is the default (Group By lists Work Order above Vendor, and the choice is kept for the user). Description, Qty, Vendor, Part Number, Cost and Sell Price are edited in place, and the same part record shows on the work order, so an edit saved on either side shows on the other. On Tasks, edits are held on the row until Save. Sell Price is editable and Margin is read-only: it shows a dash until there is both a sell price and a cost. There is no Send Quote. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-6.dc.html | flow-1 | 1.11 The assignee is set from the signed-in user, never picked by hand
1.11 Nobody types or picks an assignee, on any tab. Every line records the signed-in user who last acted on it (quoted, ordered, received, or a saved cost, vendor or quantity change) and is blank until someone does. There is no Assignee column and no assign menu. The Assignee chip next to Group By filters the list by person: here Dana Wells is ticked, so only the lines she acted on show. Created By stays in the Drafts window, and the Audit Log lists every person and action.

### Flow2-1.dc.html | flow-2 | 2.1 New PO: number assigned at once, vendor chosen later
2.1 Each part line has a Destination box. It starts as Inventory.

### Flow2-2.dc.html | flow-2 | 2.2 Save & Close with no vendor or no parts: confirm Save as Draft
2.2 Parts Missing and Vendor Missing drafts are kept, not lost.

### Flow2-3.dc.html | flow-2 | 2.3 Saved as a Draft, details added later
2.3 Draft saved with Save as Draft on the confirm (board 2.2): Draft, vendor and lines still to add. It shows on Tasks until the vendor is chosen and Order is used. If the stock already arrived, choose Add Part on this PO’s detail to add the parts to this same PO (no second PO) (S2-R29), then Receive it and enter the invoice once. A PO with no vendor shows Receive disabled with “Choose a vendor for this PO first.” (S6-R15, S3-R14). Engineering to confirm Receive is offered on an empty Draft PO.

### Flow3-1.dc.html | flow-3 | 3.1 Receive from Tasks: no Purchase Order Details card, each line shows its work order or part sale
3.1 Qty ordered can be edited here only with Vendor and order management > Create & Edit, on every line. Receive Parts has no Due date field (it stays read-only on the vendor invoice page). Part Number and Description are inputs on each line, like Qty Received and Cost: an edit saves to the PO line and to its work-order or part-sale line, so Tasks and PO detail show it. The part number can’t be edited once any of the line is received, when it is filled and its work order is invoiced or paid, or on an inventory line. A line with Vendor Missing shows a vendor picker: opened from a work order, a part sale or the Purchase Orders list it needs Vendor and order management > Create & Edit; opened from PO detail, the Work Orders list (N Parts Waiting) or Tasks, anyone who can receive the line can pick it. Without the right it shows Vendor Missing read-only, the other lines still save and the line stays in Receive. An inventory line has no Sell, and its cost is read-only unless it is $0.00. A core row shows a read-only OK · returned or Not OK · charged; the choice is made on the work-order line. z25: the modal is wider and every part is one aligned row, with Part Number, Description, Destination and PO in their own columns. There is no Vendor invoice total field: Total is calculated, Subtotal is calculated from the lines and cannot be edited; Tax can be changed by clicking it (a box shows on hover) to absorb a penny of rounding, and Total follows. A small message under Total says to check it against the printed vendor invoice. Vendor Invoice # is required: Receive Parts stays disabled until it is filled.

### Flow3-2.dc.html | flow-3 | 3.2 No See Financial Data: no Cost, Sell or vendor charges; Total is calculated (S6-R19)
3.2 Staff without See Financial Data see Cost, Sell, Subtotal, Tax and Total masked as "—" and no vendor charges or Tax to edit: the receipt saves at the PO's cost and no price changes. z25: the modal is wider and every part is one aligned row, with Part Number, Description, Destination and PO in their own columns. There is no Vendor invoice total field: Total is calculated, and Subtotal, Tax and Total are masked without See Financial Data, so there is nothing to edit.

### Flow3-3.dc.html | flow-3 | 3.3 Vendor charge and discount: + Vendor charge, a negative amount is a discount, Tax editable
3.3 Vendor charges: + Add Vendor Charge (styled like + Add Freight) adds a line with a name, an amount and a trash icon to remove it. A discount is a negative amount; the info icon beside the link says so, and there is no separate Vendor Discount row. Tax was edited here by clicking it, and Total follows; Subtotal is calculated and read-only. On an invoiced or paid service work order a filled cost is read-only (today's behaviour); a blank or $0.00 cost takes the typed cost. If the work order is invoiced while Receive is open and a cost was changed, saving shows: "The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again." Nothing saves and the screen stays as entered. The info icon beside + Add Vendor Charge shows its tooltip inside the modal.

### Flow3-4.dc.html | flow-3 | 3.4 State: a vendor invoice number already saved at this location asks to add to it
3.4 State: a vendor invoice number already saved for this vendor at this location opens a confirmation, Add to vendor invoice 88421?, with Cancel and Add to Vendor Invoice (S13-R4, S13-R10, S13-R72). It is allowed only when the saved vendor invoice is an original parts vendor invoice that is unpaid and in an open period. Adding saves the receipt onto the saved vendor invoice, as Continue Receiving does. Cancel keeps the entries. The confirmation says the saved vendor invoice keeps its invoice date and, for staff with See Financial Data, what the vendor invoice total will be; the tax, freight and vendor charges typed on the receipt are added to the saved ones (S13-R4, S13-R10).

### Flow3-5.dc.html | flow-3 | 3.5 Vendor Invoices: one vendor invoice, every PO linked; Continue Receiving
3.5 Vendor Invoices: one vendor invoice, every PO linked; Continue Receiving. A vendor invoice covering PO S2-1042 and PO P2-1062 is found once by either number in the search. For a vendor invoice covering several POs the Order Number cell says Multiple orders (the Work Order cell says Multiple work orders), and a dark tooltip on hover lists every number (S13-R15). One number shows as it is. The vendor invoice's page shows its work orders and part sales. State: Continue Receiving on a vendor invoice that changed while the screen was open (S13-R11): a yellow alert full width under the title says so, with Refresh; the entries are kept and nothing is saved twice.

### Flow3-6.dc.html | flow-3 | 3.6 Receive from a PO: the Purchase Order Details card stays
3.6 Receive from a PO: the Purchase Order Details card stays. Receive opened from a part on a work order (10.2) ticks that part and every other part still waiting from the same vendor on that work order, on any line (S6-R1). Receiving the same line twice keeps each receipt's own cost (no average): 2 at $10.00, then 2 at $12.00, shows two parts on the work order. On an open work order the later price applies to every part already received (on an invoiced or paid work order or part sale it does not move the price of parts already received): a $10.00 cost / $15.00 sell line becomes $10.00 / $18.00 and $12.00 / $18.00. After a PO's final receipt, Vendor Invoices opens filtered to that PO; a partial receipt returns to the PO detail. The PO list search finds a PO by part number, so "of-51" finds the PO with OF51. z25: the modal is wider and every part is one aligned row, with Part Number, Description, Destination and PO in their own columns. There is no Vendor invoice total field: Total is calculated, Subtotal is calculated from the lines and cannot be edited; Tax can be changed by clicking it (a box shows on hover) to absorb a penny of rounding, and Total follows. A small message under Total says to check it against the printed vendor invoice. Vendor Invoice # is required: Receive Parts stays disabled until it is filled.

### Flow4-1.dc.html | flow-4 | 4.1 + Add freight: vendor freight, Split evenly (default) or Don't split
4.1 + Add freight: vendor freight, Split evenly (default) or Don't split. The Split evenly and Don't split choices are hollow circles until picked (z25).

### Flow4-2.dc.html | flow-4 | 4.2 Freight added with Split evenly: the Freight column and Freight line
4.2 Freight added with Split evenly: the Freight column shows each part's share and the Freight line in the totals shows $18.00. Price updates automatically, as today. Each receipt adds its own part at its own cost. On a Fixed Line Total line the part reprices and the line still totals the fixed amount; on a Fixed Labor line the line total moves with the part. On an invoiced or paid service work order an unpriced part takes the matrix price at its first cost and the issued invoice does not change; a part that already has a price keeps it. The Freight column and the Freight line in the totals show the split.

### Flow4-3.dc.html | flow-4 | 4.3 Work order S2-1042 after the receipt: the parts are Received and a Freight line is char
4.3 Work order S2-1042 after the receipt: the parts are Received and a Freight line is charged to the customer. Part prices follow today's behaviour: the line margin is kept at the new cost and no price choice is offered. The Freight amount is in the Work Orders list Total Price, the Finance tab and invoice (Freight row, taxed with the rest) and the Work Order Log (Freight added) A line marked Fixed Line Total keeps its total ($250.00 on S2-1057 line 3) and its labor absorbs the part change; a Fixed Labor line (S2-1070 line 1, $200.00) totals labor plus the part. Two receipts at different costs show as two parts. Auth To Order parts keep the Order button of 10.2. The Door handle has no vendor and orders as today.

### Flow5-1.dc.html | flow-5 | 5.1 Receive Parts: the separate + Record Carrier Invoice link opens the carrier form; carrier is a vendor, entries kept
5.1 Record Carrier Invoice from + Record Carrier Invoice on Receive Parts. The Carrier box starts empty and searches every vendor. Cancel returns to the receipt with every entry kept (S10-R3). The form has Invoice number, Invoice date and Subtotal (the freight amount). There is no Tracking number.

### Flow5-2.dc.html | flow-5 | 5.2 Carrier invoice saved as its own vendor invoice, not linked to jobs or POs
5.2 Carrier invoice saved as its own vendor invoice for the carrier, not linked to jobs or POs.

### Flow6-1.dc.html | flow-6 | 6.1 Receive Later on the Receive arrow (as today, with the Receive Later permission): the
6.1 Receive Later on the Receive arrow (as today, with the Receive Later permission): the part shows Awaiting Vendor Invoice and the line can be completed. Auth To Order parts keep the Order button of 10.2. The Door handle has no vendor and orders as today.

### Flow6-2.dc.html | flow-6 | 6.2 Part sale: Create Invoice still works while a vendor receipt is outstanding
6.2 Part sale: Create Invoice still works while a vendor receipt is outstanding

### Flow7-1.dc.html | flow-7 | 7.1 A damaged part is returned from its vendor invoice: Create Return lists the invoice's inventory parts (S7-R8)
7.1 A damaged part is received like any part and returned from its vendor invoice: Create Return lists the invoice's inventory parts

### Flow8-1.dc.html | flow-8 | 8.1 Undo Placement: reason required, only before receipt
8.1 Undo Placement on PO detail: reason required, only before any part is received. When only some lines of a vendor order are undone (from Tasks, board 1.25), the order stays Placed and each undone line stays on the PO detail as Draft (S5-R17). Undo the last placed line and the order shows Draft.

### Flow8-2.dc.html | flow-8 | 8.2 Discard a Draft
8.2 Discard a Draft

### Flow8-3.dc.html | flow-8 | 8.3 Cancel: plain confirmation, the job still needs these
8.3 Cancel on PO detail: a plain confirmation, “Cancel the [N] [part] not yet received?”, with Keep on Order and Cancel (S5-R5). On a work-order or part-sale line it carries the tick box “The job still needs these [N]”, ticked by default (S5-R6). It needs only the right to receive the line, not Vendor and order management › Delete (S5-R5, S16-R2). It also works on a part whose work order is invoiced, paid or closed, including a closed Internal or No Charge work order, and a part sale that is invoiced, paid or closed: the part goes to Auth To Order and can be ordered again with Order, and receiving it changes only the part’s cost, never its sell price or the invoice (S1-R29, S5-R24). It is recorded in the PO History. Cancel fails to save: the change could not be saved, entries are kept (S5-R10).

### Flow9-1.dc.html | flow-9 | 9.1 Purchase Orders: open POs only; a fully received PO leaves the list (S15-R28)
9.1 The column icon next to Search is today's: it turns Work Order, Created on, Ordered by, Total cost and Note on or off. Every row has a checkbox and the header checkbox ticks all of them. The ⋮ after New PO opens Audit Log first (S15-R23). A row with no actions shows no ⋮ (the S13-R56 rule, also used on this list). Only staff with Vendor and order management › Create & Edit see the PO checkboxes (S15-R26); other roles see the list without them. A PO that was open on release day is an ordinary PO here: its unreceived parts are on Tasks, Receive tab, from the start, and its age is not Overdue; Overdue counts from release day. This page has no Drafts button; Drafts is on Tasks (2.7).

### Flow9-2.dc.html | flow-9 | 9.2 PO detail: part lines. History is a panel under the lines (9.3). The ⋮ has Audit Log (9.6)
9.2 PO detail: part lines. History is a panel under the lines (9.3). The ⋮ has Audit Log (9.6) Reached by: (1) S2-1070 Thermostat line: Parts > Purchase Orders > S2-1070 > Add Part > type Thermostat in Description, Quantity 1, Cost 10 > Add > Save & Close. (2) I2-1052 Parts Missing: Parts > Purchase Orders > I2-1052 > Vendor Napa > Order.

### Flow10-1.dc.html | flow-10 | 10.1 Work Orders list: the Waiting On Parts column when staff turn it on (hidden by default, as today)
10.1 Work Orders list as today (toolbar, tabs, 20 columns), with the seven work orders the master carries. Status carries count bubbles (red: lines in Auth Req'd; blue: parts). Waiting On Parts is the number of parts waiting; the column is hidden by default, as today; staff turn it on in the Columns menu. It shows — when the work order has no PO. It counts every part on the work order's purchase order that is not yet received, including parts on a PO that was open on release day. It reads "1 Part Waiting" for a single part. It is a link only for staff who can receive the work order's lines; others see the same text. It always opens Receive Parts for the work order's purchase order. A work order has one purchase order, so it always opens that one. A work order with no purchase order shows —. Total Price adds the priced parts and labor. Numbers open the record: S2-1093, S2-1066 and S2-1051 open boards 16.1 to 16.3.

### Flow10-2.dc.html | flow-10 | 10.2 Work order S2-1057 record, as today: Lines tab with job lines (Story, Labor, Parts), Act
10.2 Work order S2-1057 record, as today: Lines tab with job lines (Story, Labor, Parts), Action column, three cards, ⋮ menu, ShopCoach, New Line. Parts show their status and action. Each Auth To Order part has a blue Order button in the Action column, as in ShopView today. Pressing it orders that part; a part with no vendor orders as today and the vendor is picked on Receive. There are no checkboxes or selection bar on parts. Receive on a part that is Awaiting opens Receive Parts with that part ticked and every other part still waiting from the same vendor on this work order, on any line; a part with no vendor ticks only itself (S6-R1). Receive from Tasks is unchanged. Tasks is unchanged: nothing starts ticked there either.

### Flow10-3.dc.html | flow-10 | 10.3 Tech View: the Waiting On Parts column, shown by default as today
10.3 Tech View: Waiting On Parts column, shown by default

### Flow3-7.dc.html | flow-3 | 3.7 Held duplicate: Napa invoice 88 is already recorded at Calgary South; choose what it is
3.7 Held duplicate: Napa invoice 88 is already used at another location; choose what it is

### Flow3-8.dc.html | flow-3 | 3.8 Not A Separate Vendor Invoice: receipt reversed, or blocked
3.8 Not A Separate Vendor Invoice: receipt reversed, or blocked

### Flow2-4.dc.html | flow-2 | 2.4 Settings: Purchase Order Numbering (alternate numbering, off by default)
2.4 Settings > Work Orders, PARTS section: today has three toggles and no Parts tab; Alternate purchase order numbering is added as a fourth (off by default)

### Flow12-1.dc.html | flow-12 | 12.1 Inventory: search finds a part by its old number, the row shows Also: OF-50
12.1 Inventory: search finds a part by its old number, the row shows Also: OF-50

### Flow12-2.dc.html | flow-12 | 12.2 Part Numbers dialog: Current and Last received, alternates, add a number
12.2 Part Numbers dialog: Current and Last received, alternates, add a number

### Flow12-3.dc.html | flow-12 | 12.3 Add Number: confirm the numbers identify the same part before saving
12.3 Add Number: confirm the numbers identify the same part before saving

### Flow12-4.dc.html | flow-12 | 12.4 Saved: both numbers find the part, Current is unchanged until you set it
12.4 Saved: both numbers find the part, Current is unchanged until you set it

### Flow12-5.dc.html | flow-12 | 12.5 Conflict: the number already identifies another part, nothing is saved
12.5 Conflict: the number already identifies another part, nothing is saved

### Flow8-4.dc.html | flow-8 | 8.4 Delete Work Order: a plain confirmation, as today
8.4 Delete Work Order: a plain confirmation, as today. Deleting removes the work order, its parts and its purchase order lines. No check for incoming parts. Reached by: Work Orders > S2-1042 > ⋮ > Delete Work Order.

### Flow12-6.dc.html | flow-12 | 12.6 Look up at another location: found by either number, stock stays per location (S14-E2)
12.6 Look up at another location: found by either number, stock stays per location (S14-E2)

### Flow1-7.dc.html | flow-1 | 1.13 Tasks for a Part Library and Inventory > Create & Edit only: the Inventory part is not edited (Vendor and Cost change that order only), ordering and receiving disabled (S16-R11, S16-E2)
1.13 Tasks for a Part Library and Inventory > Create & Edit only: the Inventory part is not edited (Vendor and Cost change that order only), ordering and receiving disabled (S16-R11, S16-E2). Select-all is disabled: no part here can be ticked (S2-R19). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; on Requested and Auth To Order each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved, and Inventory rows have an Order button only; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-8.dc.html | flow-1 | 1.14 Part Numbers for a Part Library and Inventory > Create & Edit only: linking works, ordering and receiving stay disabled (S16-R12)
1.14 Part Numbers for a Part Library and Inventory > Create & Edit only: linking works, ordering and receiving stay disabled (S16-R12). Part Library and Inventory > Create & Edit lets you link numbers and change the Current number. It does not cover ordering or receiving: Order, Receive and Add Part need Vendor and order management > Create & Edit. Every confirmed number is still searchable.

### Flow1-9.dc.html | flow-1 | 1.3 Requested: a part stays here until it has a description, a quantity and a sell price
1.3 Requested: Wiper blade on S2-1057 was added with a description, a quantity and a cost, but no sell price, so it stays in Requested. A part is Quoted, and leaves Requested, once it has a description, a quantity and a sell price ($0.00 counts). Vendor, part number and cost are not needed. There is no Send Quote: on Tasks the part moves when staff click the row’s Save (or the bar’s Save) once it has a description, a quantity and a sell price. On the work order it becomes Quoted when the line is saved, as today. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-10.dc.html | flow-1 | 1.5 After the sell price is entered and saved: the part moves to Auth To Order, with no Send Quote
1.5 After a sell price of $24.00 is typed on Wiper blade and its row is saved: Requested goes back to 3 (it read 4 once Wiper blade was added), Auth To Order goes from 9 to 10 and the part shows under S2-1057. A part on a job line that is still waiting for approval is Quoted and priced on the work order, and joins Auth To Order once the line is approved. z25b: the part stays in Requested while the sell price is typed; pressing Save on its row is what moves it to Auth To Order. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow9-3.dc.html | flow-9 | 9.3 PO detail History: PO I2-2001 ordered with Napa, then received on vendor invoice 88421
9.3 PO detail for I2-2001 (Napa): the History panel lists who ordered and received, newest first (S15-R24). Vendor invoice 88421 ($97.00) is linked in the received event. The ⋮ menu has Audit Log (9.6).

### Flow13-1.dc.html | flow-13 | 13.1 Settings > Roles & Permissions, as today; the pencil on Parts Technician or Parts Manager opens Edit Role
13.1 Settings > Roles & Permissions, as today (Role Name, Description, Template, Role Type, Users, Action). The pencil on Parts Technician or Parts Manager opens Edit Role

### Flow13-2.dc.html | flow-13 | 13.2 Edit Role: Parts Manager, as today; no Reassign parts tasks permission
13.2 Edit Role: Parts Manager, as today. There is no Reassign parts tasks permission: The assignee in Tasks is set automatically from the signed-in user who acts on the line; nobody picks it by hand. Work orders, Schedule, Customers, Invoicing & payments, Timesheets, Page Access, Accounting and the cross-cutting toggles are unchanged from today and not redrawn here.

### Flow14-1.dc.html | flow-14 | 14.1 Returns, as today (Returns and Credits tabs, Search, Show cores only, Vendor, Total row)
14.1 Returns, as staging shows today (capture 18): no title, Returns and Credits tabs, Search, Show cores only, Vendor, Create Return, Total row. Manual returns carry a grey Manual pill

### Flow14-2.dc.html | flow-14 | 14.2 Part Sales, as today (Number to Returns columns)
14.2 Part Sales, as today: Number, Status, Customer, Asset, VIN/Serial #, Created By, Total Price, Created On, Parts, Returns

### Flow15-1.dc.html | flow-15 | 15.1 Top-right profile and location menu, as today
15.1 Top-right menu, as today (checked against the staging capture): profile, Edit Profile, Change Location, My Timesheets, Customer Portal, Billing, What's New, Settings, Clock Out & Logout, Logout, Light / Dark

### Flow1-11.dc.html | flow-1 | 1.1 Tasks as it opens: the Requested tab opens first, every work order collapsed
1.1 Tasks as it opens: the Requested tab is first and is the one that opens, listing the parts that still need a description, a quantity and a sell price, grouped by work order. The tabs run in the order the work goes: Requested, Auth To Order, Inventory, Receive (Auth To Order is hidden when Require Ordering Parts is off, 1.12). Work orders are collapsed until opened. Reset prototype returns here. The tabs, then on the right Search and a Group By chip (not on the Inventory tab, which is always grouped by vendor), the Drafts button, Add Part and the More actions menu share one row under the title. Draft POs with no vendor or no lines are no longer listed on the page: the Drafts button on the toolbar opens a modal with a table of those POs (columns PO, What is missing, Vendor, Status, Created, Open PO) and a Close button (S3-R15). The black bar that appears when lines are ticked takes the place of the toolbar, at the top, full width and in the same place on every tab; there is no gap above the table and the bar has no grip. A placed PO with Parts Missing is listed in the same modal, and Open PO opens it (9.8). The modal lists only the Vendor Missing and Parts Missing cases, newest first. Staff without Vendor and order management › View see no PO numbers (S3-R15, S16-R11). On Receive rows the quantity, vendor and cost are read-only text, while part number and description are edited in place (S2-R13). A placed part stays on Receive if its line later loses approval (S1-R29); on the work order it shows Awaiting with Receive while its PO line is placed (a caption: the prototype cannot un-approve a line). Every group starts collapsed when Tasks opens from the menu and when staff switch tabs; coming back from another page or with Back keeps the groups as left (S1-R18). Cell text longer than its column is cut off with "…" and hovering shows the full text (S1-R37). z25: the Inventory tab now has separate Min and Max columns, Order Qty (a part is topped up to Max: 4 on hand with Min 4 and Max 10 suggests 6), the default Bin Location, a + Add Part link under each vendor group and a Created By column in the items-need-attention window. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow13-3.dc.html | flow-13 | 13.3 Settings > Staff as today: filters, tabs and 11 columns
13.3 Settings > Staff as today: Search, Permissions, Locations and Departments filters, New Staff Member, Active and Deactivated tabs, 11 columns. The pencil on a row opens Edit Staff Member.

### Flow13-4.dc.html | flow-13 | 13.4 Edit Staff Member as today: fields, three switches, Technician Hours, billing notice
13.4 Edit Staff Member as today (opened from the pencil, never saved here): name, email, salary, job title, role, location, billable, three switches, Technician Hours, billing notice. Today also shows an eye icon beside Role; the design system has none yet.

### Flow14-3.dc.html | flow-14 | 14.3 Credits tab, as today (Credit Memo Number to Notes, Date: 60 days, Create Credit)
14.3 Credits tab, as staging shows today (capture 24): Credit Memo Number, Vendor, Work Order, Vendor Invoice, Date, Processed By, Total Cost, Notes; Date: 60 days; Create Credit

### Flow14-4.dc.html | flow-14 | 14.4 Vendor invoice 88310: Create Return and Create Credit buttons (S7-R8)
14.4 Vendor invoice 88310, Vendor Invoice History: the new Create Return and Create Credit buttons start a return or credit from this invoice. The invoice itself is unchanged by a return or credit (S7-R9)

### Flow14-5.dc.html | flow-14 | 14.5 Create Return opened from vendor invoice 88310: vendor locked, inventory parts listed, Qty To Return blank (S7-R8, S7-R9)
14.5 Create Return, as staging shows today (capture 34): a page with a left card (Vendor, Packaging Slip), Vendor and Packaging Slip on top, part grid, Total restocking fee, Total, Save Return. Opened from a vendor invoice it is the same page with the Vendor locked and the grid listing only that invoice's inventory parts (no + Add Part).

### Flow10-4.dc.html | flow-10 | 10.4 Work order S2-1057, Parts tab as today: parts grouped by line with Cost, Sell Price, Mar
10.4 Work order S2-1057, Parts tab as today: parts grouped by line with Cost, Sell Price, Margin, Vendor, Status and Actions; the costed rotor and hose show their prices and the totals. Auth To Order parts have the same blue Order button as on 10.2, and there are no part checkboxes.

### Flow10-5.dc.html | flow-10 | 10.5 Work order S2-1042: a line waiting for authorization shows Approve and Decline with it
10.5 Work order S2-1042: a line waiting for authorization shows Approve and Decline with its parts Requested. Approve is immediate (no confirm, as in ShopView 12/05/2026 capture 33): its parts become Auth To Order and appear on Tasks in Auth To Order, priced or not. Requested holds only parts on lines not yet approved. Approved lines show Order and Receive. The work order has no Send Quote button: a part with no sell price shows Requested until a description, a quantity and a sell price are in, and then it moves on once saved, here or with Save on Tasks (S1-R30). Undo Placement on a part whose line is not approved makes it Quoted when it has a description, a quantity and a sell price, and it leaves Tasks; otherwise it is Requested and shows on the Requested tab (S5-R16). The prototype cannot un-approve a line, so this is described here only. Here all five Auth To Order parts show their own Order button. The Door handle has no vendor and orders as today; the vendor is picked on Receive (10.2).

### Flow10-6.dc.html | flow-10 | 10.6 Work order S2-1088: a part that is in stock shows In Stock and Pick; after Pick the line
10.6 Work order S2-1088: a part that is in stock shows In Stock and Pick; after Pick the line can be completed; Awaiting parts show Receive. The Auth To Order part has its own blue Order button, as on 10.2.

### Flow10-7.dc.html | flow-10 | 10.7 Require Receiving Parts Before Completion: a line can be completed, the work order cannot while a receipt is outstanding
10.7 Require Receiving Parts Before Completion: a line can be completed, the work order cannot while a receipt is outstanding. Line 2 is Completed and its Wheel seal keeps its Order button and can be ordered (S4-R19): completing a line does not remove Order from its Auth To Order parts, and they stay on the Tasks Auth To Order tab. Each Auth To Order part keeps its own Order button.

### Flow16-1.dc.html | flow-16 | 16.1 Work order S2-1093 (Estimate): job line needs approval; its parts are Requested and held out of Tasks until Approve
16.1 Work order S2-1093 (Estimate): job line needs approval; its parts are Requested and held out of Tasks until Approve. Approve moves them to Auth To Order; Decline removes the line

### Flow16-2.dc.html | flow-16 | 16.2 Work order S2-1066 (Complete): three completed lines; oil filters and wheel seals Received, wiper blades Picked from stock; Reopen on each line
16.2 Work order S2-1066 (Complete): three completed lines; oil filters and wheel seals Received, wiper blades Picked from stock; Reopen on each line

### Flow16-3.dc.html | flow-16 | 16.3 Work order S2-1051 (Invoiced): air filters Received, oil filters and cabin air filters still Awaiting (Receive, PO S2-1044), grease cartridges Picked from stock; line totals follow the price table
16.3 Work order S2-1051 (Invoiced): air filters Received, oil filters and cabin air filters still Awaiting (Receive, PO S2-1044), grease cartridges Picked from stock; line totals follow the price table

### Flow16-4.dc.html | flow-16 | 16.4 Part sale record P2-1059 as today (Parts, Notes, Stats, Finance): parts from shared data, total $398.45; opens from Part Sales, Returns and Customers
16.4 Part sale record P2-1059 as today (Parts, Notes, Stats, Finance): parts from shared data, total $398.45; opens from Part Sales, Returns and Customers

### Flow16-5.dc.html | flow-16 | 16.5 Customers list and customer record: work orders and part sales for the customer; every number opens its record
16.5 Customers list and customer record: work orders and part sales for the customer; every number opens its record

### Flow16-6.dc.html | flow-16 | 16.6 Vendors list and vendor record (Napa): Contacts, Purchase Orders (open the PO) and Unpaid Invoices from the shared vendor invoices
16.6 Vendors list and vendor record (Napa): Contacts, Purchase Orders (read from the shared data, so a PO with Napa on any line is listed) and Unpaid Invoices from the shared vendor bills

### Flow16-7.dc.html | flow-16 | 16.7 Dashboard: not part of this prototype (the master shows an outside-this-feature note)
16.7 Dashboard: not part of this prototype (the master shows an outside-this-feature note)

### Flow16-8.dc.html | flow-16 | 16.8 Part Library, as today: list of Part Library parts (read-only here; PRD-27 does not change it)
16.8 Part Library, as today: list of Part Library parts (read-only here; PRD-27 does not change it)

### Flow16-9.dc.html | flow-16 | 16.9 Delivery page (vendor invoice 88301), opened from the vendor invoice number on Vendor Invoices or Returns: Create Return and Create Credit at the top; job parts are returned from their work order
16.9 Delivery page, as today (Vendor Invoice and Delivery Details cards, Delivery items), opened from the vendor invoice number on Vendor Invoices or Returns; Create Return and Create Credit list only inventory parts

### Flow16-10.dc.html | flow-16 | 16.10 Inventory: the history icon opens the history of the part (event, purchase order, quantity, when), with Close
16.10 Inventory: the history icon opens the history of the part (event, purchase order, quantity, when), with Close

### Flow16-11.dc.html | flow-16 | 16.11 Vendor Invoices with the seeded vendor invoices: each invoice number opens its vendor invoice page; Receive adds a new vendor invoice to this list
16.11 Vendor Invoices with the seeded vendor invoices: each invoice number opens its vendor invoice page; Receive adds a new vendor invoice to this list.

### Flow1-12.dc.html | flow-1 | 1.15 Inventory tab: parts at or below Min, grouped by vendor, two ticked, Order
1.15 Inventory tab: tracked parts at or below Min (on hand + on order + on draft PO). Order qty starts at Max minus on hand minus on order, and a blank or 0 Order qty blocks Order with "Enter an order quantity for [part]." (S2-N4); Order makes one PO per vendor; there is no Create Draft PO. A part with Min blank or 0 is not listed, and neither is a part whose suggested quantity is 0, such as one at Min with no Max or one fully covered by open orders (S2-R20). The vendor and the cost start from the Inventory part. Vendor and Cost can be changed on the row for this order only; the Inventory part is not edited (S2-R23). A below-Min part with no vendor shows under Vendor Missing, with Order and its Ordered button disabled; tooltip “Choose a vendor for every ticked part first.” Select all ticks the parts in the groups that are open and leaves closed groups alone. Groups are shown expanded here only because parts are ticked; every tab opens with its groups collapsed (1.1). z25: the Inventory tab now has separate Min and Max columns, Order Qty (a part is topped up to Max: 4 on hand with Min 4 and Max 10 suggests 6), the default Bin Location, a + Add Part link under each vendor group and a Created By column in the items-need-attention window. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; on Requested and Auth To Order each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved, and Inventory rows have an Order button only; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%. z25d: with two or more parts ticked, each row's Order or Receive button stays in place but is disabled, and hovering it shows "Use the bar above for the ticked parts."; a row's Save stays enabled. With none or one ticked, the row buttons work.

### Flow1-13.dc.html | flow-1 | 1.16 After Order on the Inventory tab: PO I2-1101 with Valley Diesel, parts move to Receive
1.16 After Order on the Inventory tab: the two Valley Diesel parts leave the list and show in Receive; Receive raises On hand on Inventory. Groups are shown expanded here only to show the ordered parts; every tab opens with its groups collapsed (1.1). Two vendors ticked together create two POs, one per vendor. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; on Requested and Auth To Order each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved, and Inventory rows have an Order button only; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow3-9.dc.html | flow-3 | 3.9 One PO per work order, several vendors: PO S2-1057 holds a Napa order and a Northline order, each with its own state and Receive
3.9 One PO per work order, several vendors: S2-1057 orders a gasket from Napa and a hydraulic hose from Northline (the radiator is still Auth To Order, not on the PO yet). Both vendors get PO S2-1057 as their reference: one work order PO, two vendor orders. Each vendor sees only its own parts.

### Flow3-10.dc.html | flow-3 | 3.10 Vendor Invoices: PO S2-1057 received from two vendors gives two vendor invoices, each with order number S2-1057
3.10 Vendor Invoices after PO S2-1057 is received from both vendors: each vendor's invoice is its own vendor invoice, and both show order number S2-1057. The Napa invoice N-9001 is the Gasket at the $40.00 cost typed at receipt plus 5% tax.

### Flow5-3.dc.html | flow-5 | 5.3 Vendor Invoices › Record Carrier Invoice: carrier, invoice number, date and subtotal, saved as an ordinary vendor invoice
5.3 Vendor Invoices › Record Carrier Invoice: the carrier is any vendor and the invoice is an ordinary vendor invoice. The same form opens from Receive Parts.

### Flow4-4.dc.html | flow-4 | 4.4 QuickBooks: Freight account in Accounts, Freight income in Advanced mapping
4.4 QuickBooks: the Freight account row sits in the always-shown Accounts section beside Cost of Parts (not behind Advanced mapping); Advanced mapping keeps Freight income for the Freight row on a work order, which uses the fee income account until set.

### Flow1-4.dc.html | flow-1 | 1.25 Receive: the Undo Placement dialog (reason required, ticked parts only); the Overdue flag is tested in Main on Receive
1.25 Receive: the Undo Placement dialog (reason required, ticked parts only); the Overdue flag is tested in Main on Receive. The dialog shown opens when staff tick parts on Receive and choose Undo Placement in the black bar (S5-R16). It covers the ticked parts only, listed by PO and vendor order. Work-order and part-sale parts go back to Auth To Order; inventory parts stay Draft on their inventory PO. The vendor order's other lines stay placed. Undo Placement is disabled when a ticked part reached Receive by approval alone, its vendor order has received parts, or the role lacks permission for any ticked part (S5-R19). Dark tooltips: “Parts that reached Receive on approval can’t be undone.” (S5-N6, shown first if both apply) and “You don’t have permission to undo some ticked parts.” (S5-R19); the received-parts reason stays as the S5-N5 message. On the row the quantity, vendor and cost are read-only text, while part number and description are edited in place (S2-R13). A placed part stays on Receive if its line later loses approval, for as long as its PO line is placed (S1-R29). On the work order it shows Awaiting with Receive while its PO line is placed. The prototype still cannot un-approve a line, so this is a caption, not a playable state. Undo Placement and Delete PO return work-order and part-sale parts to the tab their status gives them: Auth To Order if the line is approved, also after the work order or part sale is invoiced, paid or closed (S5-R14, S5-R24). On a line that is not approved, a part goes back to Quoted when it has a description, a quantity and a sell price, otherwise to Requested (S5-R16). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling. z25d: with two or more parts ticked, each row's Order or Receive button stays in place but is disabled, and hovering it shows "Use the bar above for the ticked parts."; a row's Save stays enabled. With none or one ticked, the row buttons work.

### Flow8-8.dc.html | flow-8 | 8.8 Delete PO: ⋮ › Delete PO, a plain confirmation
8.8 Delete PO: PO detail ⋮ › Delete PO, after Expand All Rows and Collapse All Rows. A plain confirmation says how many unreceived lines will be removed and that received lines and their vendor invoices stay, with Cancel and Delete PO (S5-R13). It needs Vendor and order management › Delete, the right that removes a PO line today (S16-R19), and is not shown on a fully received PO. A draft PO shows the same confirmation with 0 unreceived lines. A work-order or part-sale part removed this way after the work order or part sale is invoiced, paid or closed goes to Auth To Order and can be ordered again with Order; receiving it changes only its cost, never its sell price or the invoice (S5-R14).

### Flow9-4.dc.html | flow-9 | 9.4 Purchase Orders: tick POs, "2 selected" and Receive Selected open the bulk receive page, as today
9.4 Purchase Orders, as today: tick Receive POs (here I2-1049 and I2-1048); the bar shows "2 selected" and Receive Selected opens the bulk receive page (production capture 38). Every other entry (Receive on a row, Tasks, a work order) still opens Receive Parts. Any PO in the list can be ticked, and the header checkbox shows a dash when only some are ticked. Receive Selected shows once a PO is ticked and is disabled when none of the ticked POs has parts to receive (S15-R26). Vendor invoices follow Story 13: two Napa POs with the same invoice number 88123 save as one Napa vendor invoice linked to both POs, and a Northline PO saves as its own vendor invoice (S6-R25, S13-R1). An invoice number that already exists for the same vendor is blocked (S13-R4).

### Flow9-5.dc.html | flow-9 | 9.5 Bulk receive page, as updated this year (SV-14242): vendor cards, PO rows, parts ticked, footer COST TOTAL, PARTS SELECTED, POS SELECTED, Receive Selected
9.5 Bulk receive page, as updated this year (SV-14242): one card per vendor, one row per PO, parts table with separate Part Number and Description columns, Qty, Cost and Sell, a Subtotal, Tax and Total on each vendor invoice, and the footer with COST TOTAL, PARTS SELECTED, POS SELECTED and Receive Selected (disabled until something is ticked). Each PO needs its own Vendor Invoice #. Vendor invoices follow Story 13: POs from one vendor with the same invoice number save as one vendor invoice, and their Invoice Dates must match. Each PO keeps its own Tax (its subtotal times the vendor rate, editable) and the one vendor invoice’s tax is the sum: for example, if the Napa POs S2-1070 and S2-1057 both carried invoice number 88123, they would save as one vendor invoice, with the tax the sum of the two. If the dates differ, nothing saves for that invoice and the page says “POs on invoice [number] have different invoice dates. Make them match.”; other invoices still save. There is no Vendor invoice total field on any PO. Each PO shows a calculated Subtotal, Tax and Total, as the Receive Parts modal does; Subtotal is calculated from the lines and read-only; click Tax to edit it (a box shows on hover) to absorb a penny of rounding, and Total follows. Receive this PO saves every PO with that number (S6-R25); a reused vendor invoice number is blocked (S13-R4).

### Flow9-6.dc.html | flow-9 | 9.6 Purchase Orders: the ⋮ after New PO opens Audit Log
9.6 Purchase Orders: the ⋮ after New PO opens a menu with Audit Log first (S15-R23). Audit Log opens the Purchase Order Log (9.7). The column icon next to Search is today's. Only staff with Vendor and order management › Create & Edit see the PO checkboxes (S15-R26).

### Flow9-7.dc.html | flow-9 | 9.7 Purchase Order Log: Search, Event, User, PO, Details, Date, Time, newest first; a deleted PO stays as a row; 50 events at a time
9.7 Purchase Order Log, copied from the Work Order Audit Log (capture 40): Search, then Event, User, PO, Details, Date, Time, newest first. Deleting a PO adds a "PO deleted" row that stays in the log. It loads 50 events at a time and more as staff scroll, as the work order Audit Log does (S15-R23).

### Flow17-1.dc.html | flow-17 | 17.1 Vendor Invoices row ⋮: only the actions that apply (S13-R56)


### Flow17-2.dc.html | flow-17 | 17.2 Edit Vendor Invoice: Save Vendor Invoice and Save Correction on a posted vendor invoice (S13-R16)


### Flow17-3.dc.html | flow-17 | 17.3 Edit Vendor Invoice on Napa 88290: what each change does


### Flow17-4.dc.html | flow-17 | 17.4 Linked credits and additional vendor invoices: credits on Returns › Credits, additional vendor invoices on Vendor Invoices


### Flow17-5.dc.html | flow-17 | 17.5 Closed-period correction waits for confirmation (S9-R13)
17.5 Vendor Invoices, closed-period correction held on 88150: the Needs Export Review badge shows every reason that applies, and the row ⋮ offers History, Edit Vendor Invoice, Confirm Correction and Discard Correction

### Flow17-6.dc.html | flow-17 | 17.6 Discard this correction? dialog


### Flow17-9.dc.html | flow-17 | 17.9 Mark Placed: on the vendor order header of PO detail (S2-R4)


### Flow17-10.dc.html | flow-17 | 17.10 Receive cost notices, and the PO line takes the received cost (S9-R1, S9-R32)


### Flow17-11.dc.html | flow-17 | 17.11 PO detail ⋮: Expand All Rows, Collapse All Rows, Delete PO (S5-R13)


### Flow17-12.dc.html | flow-17 | 17.12 Receive is disabled only on an inventory PO with no vendor


### Flow17-13.dc.html | flow-17 | 17.13 Qty Ordered on Receive for an invoiced or paid work order or part sale (S6-R31)
17.13 Qty Ordered on the Tasks Receive tab for a part on an invoiced work order (S6-R31): OF-51 on invoiced work order S2-1051: Qty Ordered is plain text (it is not edited on an invoiced work order); the row shows 4 remaining of the 10 ordered, as 6 were received earlier, and the last 4 are received with Receive.

### Flow17-14.dc.html | flow-17 | 17.14 Vendor Invoices search also matches work-order and part-sale numbers (S13-R15)


### Flow17-15.dc.html | flow-17 | 17.15 Delete Vendor Invoice: the row ⋮, the dialog and the result


### Flow3-11.dc.html | flow-3 | 3.11 Receive Parts: the save-fails toast with Try Again (S6-R11); the vendor-or-location, invoice-number-too-long and no-vendor-total states are described in the caption (S6-E2, S13-R3, S6-R25)
3.11 Receive Parts states (S6-R11, S6-E2, S13-R3). Shown: save fails (S6-R11). A toast at the bottom right says the receipt could not be saved and your entries are kept, with a Try Again button that saves again with what was typed. The other states show as a full-width alert at the top of this modal: the entry point no longer matches the vendor or location (S6-E2, "This receipt no longer matches the vendor or location you started from.", with Cancel and Receive Parts) and a pasted vendor invoice number over 100 characters (S13-R3, "Vendor invoice number can be at most 100 characters."). The earlier no-vendor-total state is gone: there is no Vendor invoice total field in z25. Total is calculated. Each of these can be switched on in the Main prototype's Simulation panel.

### Flow8-9.dc.html | flow-8 | 8.9 Delete a part or line on a placed vendor order (S5-R20)
8.9 Delete a part or line on a placed vendor order (S5-R20)

### Flow16-12.dc.html | flow-16 | 16.12 Vendor Invoices, Export filter QB Unexported: vendor invoice 88301 shows QB Unexported, the reason line and a Retry button
16.12 Vendor Invoices, Export filter QB Unexported: vendor invoice 88301 shows QB Unexported, the reason line and a Retry button. QuickBooks could not send it, so the row shows the reason and Retry. The Export filter is set to QB Unexported (QuickBooks clients only; prototype simulation, as in Main).

### Flow5-4.dc.html | flow-5 | 5.4 Vendor invoice 88433 held for Freight account needed (Accounting Hub client): the row ⋮ offers Open Accounting Hub settings
5.4 Vendor invoice 88433 is held for Freight account needed (Accounting Hub client): it shows Needs Export Review and the reason. Reached by: clear the Freight account in Accounting settings, then Vendor Invoices > Record Carrier Invoice with no Freight account set: Purolator, number PU-9001, subtotal 105; the carrier invoice PU-9001 is held like 88433. For a staff member with Accounting › Accounting settings, the row ⋮ has Open Accounting Hub settings (S18-R5).

### Flow5-5.dc.html | flow-5 | 5.5 Accounting settings (Accounting Hub, prototype simulation): six rows, the Freight account starts as Not set; breadcrumbs lead back to Vendor Invoice 88433
5.5 Accounting settings (Accounting Hub, prototype simulation): six rows, the Freight account starts as Not set; breadcrumbs lead back to Vendor Invoice 88433. It opens from the Open Accounting Hub settings button (prototype simulation of the Accounting Hub backend, labelled as in Main). Choose the Freight account; the held vendor invoice exports once it is set (S18-R5). Fee Item and Discount Item are unchanged from today.

### Flow9-8.dc.html | flow-9 | 9.8 Tasks: a placed PO with Parts Missing opens Add Part over Tasks, with Order Details Complete beside Save & Close
9.8 A placed PO with no lines is flagged Parts Missing and listed in the Drafts window on Tasks, with the other incomplete POs. Open PO on its row opens Add Part over Tasks, as a Draft PO opens New Purchase Order (J18), and Tasks stays as the staffer left it. The summary shows the PO number, vendor, Ordered, Parts Missing and who phoned it in and who recorded it; Open PO goes to PO detail for Receive, Undo Placement and History. Save & Close saves the lines and keeps Parts Missing. Order Details Complete clears it once the PO has at least one part, as on PO detail (S4-R13, S4-R14); a PO with no lines stays Parts Missing and is offered no Order Details Complete. Late entry: lines show as Ordered, the phoned-in time is not changed.

### Flow1-14.dc.html | flow-1 | 1.26 No Parts Yet group on Receive
1.26 Reached by: Reset prototype, Purchase Orders, draft PO I2-1050, choose Napa as the Vendor, Order, then Tasks › Receive. A placed PO with no part lines shows on the Receive tab as its own group, labelled with its PO number and No Parts Yet, with no rows to open (S1-R49). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling.

### Flow1-15.dc.html | flow-1 | 1.17 Inventory tab: a part added with Add Part has a row ⋮ Remove that asks to confirm (S1-R48)
1.17 Reached by: Reset prototype, Tasks, Add Part (the blue button on the toolbar), the destination Inventory, a part number, a description and a quantity, then Add Part, then expand its group, then the row ⋮ › Remove (the board shows the confirm). A part added this way appears on the Inventory tab with its Min, Max and bin. (z25: the Add Part row is the shared component, see 1.18 to 1.22. The row ⋮ Remove and its confirm, Remove this part from the Inventory tab? with Remove Part and Keep, are as before, S1-R48.). z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow4-5.dc.html | flow-4 | 4.5 Edit Freight dialog on the work order Freight line
Reached by: Reset prototype, Purchase Orders, S2-1070, Receive, Vendor Invoice # F-4410, + Add Freight 60.00 with Charge freight to customers ticked, Receive Parts, Work Orders, S2-1070, then the Freight row ⋮ › Edit Freight (the Hose cost was typed as 12.00 so the receipt could be saved). Edit Freight has the amount and a Taxable box, with Cancel and Save (S11-R25).

### Flow4-6.dc.html | flow-4 | 4.6 Needs Freight Review on work order S2-1051 after a freight credit: Mark Reviewed (S11-R17)
Reached by: Reset prototype; in the state, work order S2-1051 (invoiced) has a Freight of $60.00 and vendor invoices 41290 and 41301 carry $40.00 and $20.00 of freight; Vendor Invoices, 41301, Create Credit, a Freight row of $10.00 with a credit memo number, Post Credit, then the work order S2-1051. The invoiced job keeps its Freight line, so it is flagged for review instead of being changed (S11-R17).

### Flow8-10.dc.html | flow-8 | 8.10 Remove this item from the PO? confirmation
Reached by: Reset prototype, Purchase Orders, PO I2-1048, Remove Item on its one placed line. A placed line with nothing received has Remove Item, for staff with Vendor and order management › Delete. It asks in the row Remove this item from the PO? with Remove Item and Keep. A work-order or part-sale part goes back to Auth To Order, also when the work order or part sale is invoiced, paid or closed, where it can be ordered again with Order and receiving it changes only its cost, never its sell price or the invoice (S5-R25). On a part whose line is not approved it goes back to Quoted when it has a description, a quantity and a sell price, otherwise to Requested (S5-R16). The removal is recorded in the PO History (S5-R25).

### Flow17-16.dc.html | flow-17 | 17.16 Delete Vendor Invoice on an invoiced job: Needs Freight Review
Reached by: Reset prototype; in the state, work order S2-1051 (invoiced) gets a Freight of $60.00 and the freight on vendor invoices 41290 and 41301 is set to $40.00 and $20.00; Vendor Invoices, 41290 ⋮ › Delete Vendor Invoice, Delete Vendor Invoice. Total Cost in the list is the parts, tax and charges, and does not include freight. Deleting takes off only that vendor invoice's share of the job's one Freight line, and the line goes only if it reaches $0.00.

### Flow17-17.dc.html | flow-17 | 17.17 Open Vendor Invoice To Correct
Reached by: Reset prototype, then Vendor Invoices. The seed has 88290 (Napa) as Paid and Posted, so this board draws it as held: its row shows Pending/Held and Needs Export Review, and the ⋮ menu offers History, Open Vendor Invoice To Correct and Edit Vendor Invoice, in that order. Open Vendor Invoice To Correct is the step that clears the hold (S13-R63).

### Flow17-18.dc.html | flow-17 | 17.18 Work order Audit Log after Mark Reviewed: Freight reviewed with who and when (S11-R17)
Reached by: the state of 4.6, then Mark Reviewed on the work order S2-1051 and ⋮ › Audit Log. Mark Reviewed clears Needs Freight Review on the work order and on vendor invoice 41301, and writes Freight reviewed to the work order Audit Log with who and when (S11-R17). Lines tab, Action column, left cards and menus are as today. A part with no sell price shows Requested here; once a description, quantity and sell price are in, it moves on, here or on Tasks. Delete Work Order is as today (staging, ⋮ menu). A part's Order and Receive actions follow the same rules and shared data as Tasks.

### Flow1-11a.dc.html | flow-1 | 1.1a The Drafts window over Tasks: the draft POs missing a vendor or parts, with Open PO and Close
1.1a The Drafts (10) button on Tasks (board 1.1) opens this window over the page. It lists each purchase order that is missing a vendor or parts, newest first: the PO number, what is missing, the vendor, its status and the date it was created, with Open PO on each row. Close returns to Tasks as staff left it. With none missing, the button is hidden. z25: Created By shows who started each purchase order. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-11b.dc.html | flow-1 | 1.10 Group row stays pinned while scrolling
1.10 Group row stays pinned while scrolling: on every Tasks tab and Group By view, the open group row stays just under the table header while its parts scroll, until the next group row replaces it. The selection bar and the table header stay above it. The selection bar counts all 4 ticked parts, including ones in groups scrolled out of view; only part of each group is drawn here. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; + Add Part is a link under each open group; the table fits 1440 wide with no sideways scrolling. z25d: with two or more parts ticked, each row's Order or Receive button stays in place but is disabled, and hovering it shows "Use the bar above for the ticked parts."; a row's Save stays enabled. With none or one ticked, the row buttons work.

### Flow1-16.dc.html | flow-1 | 1.18 Add Part: one row, Destination first, Inventory pinned at the top
1.18 Add Part (blue button on the toolbar) opens one row, the same row used on Inventory, Requested and the work order. The cursor is in Destination, which lists Inventory first and then the work orders and part sales: type to filter by number or customer. The row is today's work-order row (Part number, Description, Qty, Category, Cost, Sell price) plus Vendor, which is optional. Hint: Enter saves and opens the next row, Tab moves to the next field, Esc cancels, Shift+Enter opens more options. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-17.dc.html | flow-1 | 1.19 Add Part: typing a part number suggests Part Library matches
1.19 Typing in Part number suggests Part Library matches. Each match shows the description, the part number on the right, Inventory Qty and one badge per bin with its quantity. A new number can still be typed and is added to the Part Library. Description is a plain text field with no suggestions, as today. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-18.dc.html | flow-1 | 1.20 Add Part: More options opens New Part Request
1.20 Shift+Enter, or More options, opens New Part Request with Part Number, Description, Quantity, Source, Category, Vendor, Cost, Core Charge, Sell Price and Margin (read-only). Save Part adds the part. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-19.dc.html | flow-1 | 1.21 Add Part: Esc with details asks to discard
1.21 Esc on a row that has details asks: Discard this part? The details you entered will be lost. Keep Editing returns to the row; Discard Part removes it. With nothing typed, Esc closes the row at once. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-20.dc.html | flow-1 | 1.22 Add Part: a work order with several lines asks which line
1.22 Adding a part to a work order that has several lines opens Which line is this part for? It lists that work order's lines with their full descriptions. The part lands on the chosen line, never silently on line 1. A work order with one line needs no question. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-21.dc.html | flow-1 | 1.6 Requested: Add Part on a work-order group expands the group
1.6 The + Add Part link under a work order group on Requested expands the group and opens the same row for that work order, so the destination is already set. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-22.dc.html | flow-1 | 1.12 Require Ordering Parts is off: no Auth To Order tab
1.12 When Require Ordering Parts is off the Auth To Order tab is hidden: a part that is Quoted goes straight to Receive. The tabs are Requested, Inventory and Receive, and Tasks opens on Requested. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-23.dc.html | flow-1 | 1.23 Inventory tab: + Add Part under a vendor group
1.23 + Add Part under a vendor group opens the same row for Inventory. There is no Destination field here because the part is for Inventory. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-24.dc.html | flow-1 | 1.24 Work order S2-1042, Lines: Add Part on a line uses the same row
1.24 On the work order record, Add Part on a job line opens the same row, with the work order and line already set. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow1-9a.dc.html | flow-1 | 1.4 Requested: Save several ticked parts together from the black bar
1.4 Requested, several parts at once: tick the parts and use Save on the black bar. Save saves every ticked row together, exactly as each row's own Save does: the part record is updated, each change goes to the Audit Log, and a part that now has a description, a quantity and a sell price moves to Auth To Order. Save is enabled only when every ticked row has a description, a quantity and a sell price and at least one ticked row has a change; otherwise it is disabled and its dark tooltip says what is missing, for example “Still needed on 2 parts: Sell Price.”, or “No changes to save.” when nothing has changed. It is all or none: if one ticked row cannot be saved, nothing saves. The board shows two ticked parts with their sell prices typed and Save enabled. z25b: Assignee is not a column: it is set automatically to the signed-in user who acts on the line, and the Assignee chip beside Group By filters by it; each editable row has a Save button that stays disabled, with a tooltip saying what is missing, until the row can be saved; + Add Part is a link under each group on every tab; the table fits 1440 wide with no sideways scrolling and is drawn at 100%.

### Flow2-5.dc.html | flow-2 | 2.5 New PO: click the Destination box for the work-order list, type to search
2.5 Type any part of the work order number to narrow the list. Inventory is always first.

### Flow2-6.dc.html | flow-2 | 2.6 Save & Close with a work order Destination: Which line is this part for?
2.6 The window lists that work order’s lines. The part goes on the line chosen, never on a random line.

### Flow2-7.dc.html | flow-2 | 2.7 Tasks: Drafts (n) is on Tasks only
2.7 The Purchase Orders page has no Drafts button and no Open Before Release. Drafts (n) sits on the Tasks toolbar and opens the Drafts window (2.8).

### Flow2-8.dc.html | flow-2 | 2.8 Drafts: each PO that is still missing something
2.8 PO, what is missing, created, who. There is no Status column. A PO leaves Drafts once its vendor, parts, destinations and any freight hold are all resolved.

### Flow2-9.dc.html | flow-2 | 2.9 Reopened Draft: add what is missing, then Save & Close
2.9 Vendor, parts and destinations are filled in here.

### Flow2-10.dc.html | flow-2 | 2.10 After Save & Close: the part is on the line chosen, on Receive, and flashes
2.10 The group opens, the list scrolls to the part and the line flashes amber for about two seconds, then fades.

### Flow3-12.dc.html | flow-3 | 3.12 Tasks, Waiting On Parts: Receive on a part that has no cost yet
3.12 Receive opens for a part that arrived with no cost on the PO line. The empty Cost box says No cost yet. This is the same Receive page as board 3.1.

### Flow3-13.dc.html | flow-3 | 3.13 Receive: the empty Cost box is outlined in amber with Cost missing
3.13 A part with no cost on its PO line shows its Cost box with the amber warning border and fill and the hint Cost missing. It does not block Receive. The same highlight shows on bulk receive (9.9) and on Edit Vendor Invoice (17.20).

### Flow3-14.dc.html | flow-3 | 3.14 Receive: the highlight goes away once a cost is typed
3.14 Typing a cost clears the amber box and the hint. The cost is saved on the vendor invoice line and the PO line takes it (S9-R1).

### Flow9-9.dc.html | flow-9 | 9.9 Bulk receive: a part with no cost shows the same amber Cost box and Cost missing
9.9 On the bulk receive page a part with no cost keeps the amber Cost box and the hint Cost missing inside its PO. Receive Selected is still available.

### Flow17-19.dc.html | flow-17 | 17.19 Vendor invoice that needs export review: the Edit Vendor Invoice button
17.19 A vendor invoice held with the reason Line cost missing. Edit Vendor Invoice opens the lines for editing.

### Flow17-20.dc.html | flow-17 | 17.20 Edit Vendor Invoice: the line with no cost shows the amber Cost box and Cost missing
17.20 The line with no cost is outlined in amber with Cost missing, the same as Receive (3.13). Enter the cost and Save to clear the hold reason.

### Flow18-1.dc.html | flow-18 | 18.1 The Parts left nav: Vendors
18.1 The nav item is just Vendors. Carriers are vendors too, so they are in the same list.

### Flow18-2.dc.html | flow-18 | 18.2 Vendors: the vendor list and New Vendor
18.2 One list holds every vendor, carriers included.

### Flow18-3.dc.html | flow-18 | 18.3 New Vendor: the same fields as today, one Save & Close
18.3 A carrier is added here, like any other vendor.

### Flow18-4.dc.html | flow-18 | 18.4 New Vendor filled in: Save & Close
18.4 Prairie Freight Lines is a carrier, added with New Vendor.

### Flow18-5.dc.html | flow-18 | 18.5 The new vendor is in the list
18.5 The carrier shows with the other vendors.

### Flow18-6.dc.html | flow-18 | 18.6 Vendor Invoices › Record Carrier Invoice: the Carrier box starts empty
18.6 Carrier, invoice number, invoice date and subtotal. No tracking number, and nothing is prefilled.

### Flow18-7.dc.html | flow-18 | 18.7 The Carrier box searches the whole vendor list
18.7 Typing narrows every vendor, not a short list of carriers.

### Flow18-8.dc.html | flow-18 | 18.8 Record Carrier Invoice filled in
18.8 Carrier chosen from the vendor list, with invoice number, date and subtotal.

### Flow18-9.dc.html | flow-18 | 18.9 After Save Carrier Invoice: an ordinary vendor invoice for that vendor
18.9 The carrier invoice is on Vendor Invoices, not linked to jobs or POs.

### Flow19-1.dc.html | flow-19 | 19.1 Settings › Work Orders: Require Ordering Parts is on
19.1 The four settings sit on Settings › Work Orders. There is no Save Settings button: each switch takes effect when it is flipped and a line under the list says what changed. Require Ordering Parts is on, so parts go Requested, Auth To Order, Receive.

### Flow19-2.dc.html | flow-19 | 19.2 Require Ordering Parts turned off: the confirmation line
19.2 The line says Require Ordering Parts is now off. Parts that were Auth To Order go straight to Receive in Tasks.

### Flow19-3.dc.html | flow-19 | 19.3 Work order Parts tab with ordering off: no Order button, parts are Awaiting
19.3 The work order shows its approved parts as Awaiting with Receive. The Order button is gone.

### Flow19-4.dc.html | flow-19 | 19.4 Tasks with ordering off: Requested, Inventory and Receive; no Auth To Order tab
19.4 The Auth To Order tab is gone. The part count on Receive includes the parts that would have been Auth To Order.

### Flow19-5.dc.html | flow-19 | 19.5 Receive with ordering off: a part with no vendor shows Assign Vendor
19.5 With ordering off nobody picks the vendor on an order, so a part with no vendor gets an Assign Vendor box on its Receive row.

### Flow19-6.dc.html | flow-19 | 19.6 Settings: Require Receiving Parts Before Completion is on
19.6 When it is on, a work order cannot be completed while parts are still waiting, unless Receive Later is used.

### Flow19-7.dc.html | flow-19 | 19.7 Work order Lines tab: Complete on the last line
19.7 The last Complete on a work order whose parts have not been received.

### Flow19-8.dc.html | flow-19 | 19.8 Complete is blocked: the line completes but the work order cannot
19.8 The message reads: The work order can’t be completed until the parts are received or Receive Later is used. With the setting off the work order completes.

### Flow19-9.dc.html | flow-19 | 19.9 Settings: Require Picking Inventory Parts
19.9 When picking is on, a part from Inventory shows a Pick button on the work order and must be picked.

### Flow19-10.dc.html | flow-19 | 19.10 Picking turned off: the inventory part shows Picked with no Pick button
19.10 With picking off there is no Pick step. The part counts as picked on the work order and in Tasks.

### Flow19-11.dc.html | flow-19 | 19.11 Settings: Alternate purchase order numbering
19.11 When it is on, a new PO is numbered A2-1, A2-2 and so on instead of taking the work order number. POs already numbered keep their numbers.

### Flow19-12.dc.html | flow-19 | 19.12 Alternate numbering turned on: the confirmation line
19.12 The line says Alternate purchase order numbering is now on. Existing POs keep their numbers.

### Flow1-27.dc.html | flow-1 | 1.27 No Parts Yet group on Receive has a + Add Part link under it
1.27 A placed PO with no part lines (here I2-1101, ordered with Napa) shows as its own group on the Receive tab, labelled with its PO number and No Parts Yet. The group is open and has a + Add Part link under it, like the work order groups (S1-R44, S1-R49). It also shows in the Drafts window as Parts Missing (S3-R15).

### Flow1-28.dc.html | flow-1 | 1.28 + Add Part under No Parts Yet: the row opens with the PO and vendor filled in
1.28 The row says For PO I2-1101, Napa. Destination starts as Inventory; staff can change it to a work order or a part sale.

### Flow1-29.dc.html | flow-1 | 1.29 Destination starts as Inventory: Save adds a stock part with no extra choice
1.29 Description, quantity and cost are entered and Destination is still Inventory, so Save adds the part to the PO as an Inventory part. Typing a work order number in Destination lists the open work orders; picking one adds the part to that work order instead.

### Flow1-30.dc.html | flow-1 | 1.30 The part is added: it shows on Receive under the PO and No Parts Yet is gone
1.30 The line is on the PO with the destination staff chose, shown Awaiting with a Receive button. The PO stays flagged Parts Missing until Order Details Complete is chosen (S4-R13).

### Flow9-10.dc.html | flow-9 | 9.10 Add Part on an empty placed PO: Destination is chosen first, no Order Details Complete
9.10 On a PO with no lines the Add Part dialog asks for a Destination, and Order Details Complete is not offered until the PO has at least one part. A PO with no lines is always Parts Missing.

### Flow20-1.dc.html | flow-20 | 20.1 Tasks: a secondary Quick Receive button, left of Add Part
20.1 Quick Receive receives parts that were never ordered through ShopView, for example parts bought at a counter.

### Flow20-2.dc.html | flow-20 | 20.2 Quick Receive opens empty: vendor, invoice number and date, then the parts
20.2 The window looks like Receive Parts. Add Part, Add Freight and Record Carrier Invoice sit in one row. Receive Parts is off until the form is complete, as on every receive screen (S6-R38). Its tooltip says what is missing: Vendor from the list, Vendor Invoice #, at least one part. Missing fields never show a red banner.

### Flow20-3.dc.html | flow-20 | 20.3 Vendor is searchable
20.3 Type to narrow the whole vendor list.

### Flow20-4.dc.html | flow-20 | 20.4 Destination is searchable; it starts as Inventory
20.4 Each part line has cost, sell price and quantity like the work order Add Part line, plus its Destination. It starts as Inventory, and the search lists work orders and part sales, the same as Destination on New PO. Tab moves through every field.

### Flow20-5.dc.html | flow-20 | 20.5 Quick Receive filled in: one Inventory part and parts for two work orders
20.5 Heater hose keeps its starting Destination, Inventory. Brake pads go on S2-1057 and Wheel sensor on S2-1042. The subtotal and total are shown with the reminder to check them against the vendor invoice.

### Flow20-6.dc.html | flow-20 | 20.6 Receive Parts on a work-order part: Which line is this part for?
20.6 S2-1057 has three lines, so staff choose the line. The part never goes on a random line.

### Flow20-7.dc.html | flow-20 | 20.7 A work-order part goes on that work order’s PO
20.7 One receipt, three POs. The Inventory part is on a new inventory PO (I2-1101, board 20.8). Brake pads are on S2-1057, that work order’s existing PO. Wheel sensor is on S2-1042, shown here: a new PO numbered like its work order (A2-n when alternate numbering is on), created and received by Quick Receive. A fully received PO is not on the Purchase Orders list (S15-R28).

### Flow20-8.dc.html | flow-20 | 20.8 The PO page: History shows the receipt
20.8 Created by Quick Receive, ordered with Northline, received on vendor invoice NL-20931.

### Flow20-9.dc.html | flow-20 | 20.9 Vendor Invoices: the vendor bill was recorded
20.9 The same vendor invoice a normal receipt creates.

### Flow20-10.dc.html | flow-20 | 20.10 Inventory: a Quick Receive button next to Search
20.10 Same button, same window.

### Flow1-31.dc.html | flow-1 | 1.31 A line moves on Tasks: its group opens, scrolls into view and flashes
1.31 Here the vendor changed from Napa to Kenworth, so the line moved to the Kenworth group. The highlight is the amber warning fill and fades out over about two seconds. It also runs after saving a draft or a new PO.

### Flow1-32.dc.html | flow-1 | 1.32 Receive tab: a PO Created column after PO
1.32 PO Created shows the date the PO was created, as Mon D, YYYY. Click the header to sort newest first, click again for oldest first. Status is the only column that stacks (Overdue, Cancel and the remaining count). Every other column stays on one line.

### Flow1-33.dc.html | flow-1 | 1.33 Receive tab: vendor, cost and sell price edit in place
1.33 No box at rest. A border shows on hover, a click starts editing with the field focused, and Save writes it to the work order. Nothing reaches the work order before Save.

### Flow1-34.dc.html | flow-1 | 1.34 Receive tab: ticking a part locks the other vendors
1.34 Receive one vendor at a time. The other vendors’ checkboxes are disabled, so there is no mixed-vendor message.

### Flow5-6.dc.html | flow-5 | 5.6 Receive Parts: totals right-aligned, the delete icon left of each charge
5.6 Subtotal, tax, total and every vendor charge share one right-aligned amount column. The tax box shows only on hover.

### Flow5-7.dc.html | flow-5 | 5.7 Receive Parts: vendor, cost and sell price are editable, cost has a $ sign
5.7 Sell price is editable here and on the Receive tab.

### Flow1-35.dc.html | flow-1 | 1.35 A line with unsaved edits shows Unsaved beside its Save button
1.35 The amber Unsaved text appears as soon as a value on the line is changed and goes away on Save. There is no pop-up. Nothing reaches the work order until Save.

### Flow1-36.dc.html | flow-1 | 1.36 Leaving Tasks with unsaved lines: You have unsaved changes on 2 lines
1.36 Shown once, when the user leaves Tasks or switches tabs while any line is unsaved. The number is the real count. Save Changes saves every unsaved line, updates the work orders and continues where the user was going. Keep Editing closes this window and stays on the page. There is no timer.

### Flow1-37.dc.html | flow-1 | 1.37 Receive tab: PO Created sorted newest first
1.37 The header shows the sort arrow. A second click sorts oldest first. Leaving the Receive tab puts the sort back to Age, oldest first.

### Flow5-8.dc.html | flow-5 | 5.8 Receive Parts: Vendor is editable
5.8 Vendor is the first box, then Vendor Invoice # and Invoice Date, as on today’s Receive Parts. Changing it sets the vendor on the parts being received, and the vendor invoice is saved under the new vendor. Cost and Sell Price stay as entered.

### Flow20-11.dc.html | flow-20 | 20.11 Quick Receive: invoice number still empty, so Receive Parts stays off
20.11 Vendor is chosen but nothing else is. Receive Parts is disabled and its tooltip says: Still needed: Vendor Invoice #, at least one part. There is no red error banner. A banner shows only when the save itself fails.

### Flow1-38.dc.html | flow-1 | 1.38 Tasks: the Assignee filter is a multi-select chip
1.38 Click Assignee to open the list. Unassigned is first, then the parts staff. The menu stays open while people are ticked and closes on a click outside. The chip reads Assignee: first name, +N. Assignee is no longer a column; the filter works on every tab and keeps its setting when the tab changes.

### Flow1-39.dc.html | flow-1 | 1.39 Tasks: the x on an active chip clears it
1.39 With a setting chosen, the chip is blue. Pointing at it swaps the arrow for an x. Clicking the x removes that setting at once; clicking the chip itself reopens the list to change the pick. Group By works the same way: it is Work Order until Vendor is picked, and the x puts it back to Work Order.

### Flow3-4a.dc.html | flow-3 | 3.4a State: a paid or closed-period vendor invoice number is blocked
3.4a State: when the saved vendor invoice is paid, or its invoice date is in a closed period, the number is blocked (S13-R10). The Vendor invoice already exists message says it can't take more parts, and Receive Parts stays disabled with the same sentence in its tooltip until the number is corrected.

### Flow9-11.dc.html | flow-9 | 9.11 Add Part on a PO that already has lines: Destination is chosen first and starts as Inventory (S2-R29, S3-R23)
9.11 Add Part on PO detail shows Destination on every PO, not only an empty one. It starts as Inventory; choosing a work order or part sale puts the new line on the PO and on that job, and a work order with several lines asks which line the part is for.

### Flow20-12.dc.html | flow-20 | 20.12 Quick Receive: Destination lists every open work order and part sale, including one created in this session (S13-R9)
20.12 The Destination search lists Inventory, then every work order that is not Complete and every part sale that is not Invoiced. A part sale created in the session (P2-2601) is listed; an invoiced, paid, closed or Complete work order is not.

### Flow20-13.dc.html | flow-20 | 20.13 Quick Receive: typing a Cost fills Sell Price from the pricing matrix; staff can change it (S6-R44)
20.13 Cost 100 filled Sell Price with the pricing matrix price. Staff can type a different Sell Price; it is kept when the Cost changes later.

### Flow20-14.dc.html | flow-20 | 20.14 Quick Receive without See Financial Data: no Cost, Sell Price or Total (S6-R42)
20.14 Without See Financial Data the Cost, Sell Price and Total columns, Add Freight and the totals are hidden. A line saved without a cost holds the vendor invoice as Line cost missing.

### Flow20-15.dc.html | flow-20 | 20.15 Quick Receive: a vendor invoice number already saved asks to add to it (S13-R72)
20.15 Add to vendor invoice 41301? appears before anything is saved. It says the vendor invoice keeps its invoice date and, with See Financial Data, what its total will be. Cancel keeps the entries; Add to Vendor Invoice puts the receipt on the saved vendor invoice and adds the tax, freight and vendor charges to its own. A paid or closed-period invoice is blocked instead (board 3.4a).

### Flow17-21.dc.html | flow-17 | 17.21 Edit Vendor Invoice without See Financial Data: no costs or totals, only invoice number, date and description are editable (S13-R16, S16-R5)
17.21 Without See Financial Data the Cost, Total Cost and totals are hidden, Vendor, Part Number and Qty Received are plain text, and only Invoice number, Invoice date and Description can be changed.

### Flow17-22.dc.html | flow-17 | 17.22 Delete Vendor Invoice saved by Quick Receive: its parts and the stock they added come off (S13-R71)
17.22 The dialog says its parts and the stock they added come off, instead of going back to Receive. A PO left with no lines is deleted, and a part Quick Receive added to an invoiced, paid or closed job stays on that job.

### Flow17-23.dc.html | flow-17 | 17.23 Remove Item on a PO line: the message says where the part went back to
17.23 The toast names the status the part is back in, and says nothing extra when the part was already priced.

### Flow20-16.dc.html | flow-20 | 20.16 Quick Receive: Part Number searches the parts catalog
20.16 Typing in Part Number lists matching parts from the catalog with their Inventory Qty. Picking one fills the part number and description (S6-R46). Staff without See Financial Data get the part with no cost; its Sell Price is the part’s, or $0.00 (S6-R50).

