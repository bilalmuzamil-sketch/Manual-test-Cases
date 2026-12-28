# PO and Receiving: changes from Ammar's 28 December answers

Nothing here is in TMS yet. Existing tests link to their TMS page and show the title they would have after the change. In total: 99 existing tests to update, 168 new, none removed.

## Tests that no longer need to wait (14)
Ammar answered the question each one was waiting for.

- [A part with no part number cannot be received and adds nothing to Inventory](https://tms.shopview.com/cases/10007655)
- [US QuickBooks: a correction of the tax only sends nothing to QuickBooks](https://tms.shopview.com/cases/10008363)
- [Profit and margin show Cost Pending while a part sale has no cost](https://tms.shopview.com/cases/10007082)
- [Report totals count known costs and show Cost Pending beside them](https://tms.shopview.com/cases/10008346)
- [Service Advisor Analysis shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008347)
- [Sales By Customer shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008348)
- [Sales By Representative shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008349)
- [Sales By Tier shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008350)
- [Sales By Category shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008351)
- [Parts Velocity shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008352)
- [Inventory Value shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008353)
- [Internal Work Orders report shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008354)
- [A job part taken from stock with no cost shows Cost Pending in Sales](https://tms.shopview.com/cases/10008355)
- [A pre-release receipt left at $0.00 shows Cost Pending in Sales](https://tms.shopview.com/cases/10008356)

## Tests that have to wait for SV-14295 (31)
That ticket changes when a part is Requested or Quoted, and it is not built yet. The first 26 depend on the sell price, the last 5 on a missing description.

- [A part with no sell price on an unapproved line shows on Requested](https://tms.shopview.com/cases/10006578)
- [Rotor cost fills the sell price from the matrix and Save quotes it](https://tms.shopview.com/cases/10006638)
- [A typed sell price replaces the matrix price before Save](https://tms.shopview.com/cases/10006639)
- [Requested row edits save to the work order part and its line quantity](https://tms.shopview.com/cases/10006640)
- [Requested row Save says Still needed: Sell Price when the price is missing](https://tms.shopview.com/cases/10006641)
- [Requested row Save says Still needed: Description when it is missing](https://tms.shopview.com/cases/10006642)
- [Tooltip on an unchanged Requested row that lacks a sell price](https://tms.shopview.com/cases/10006643)
- [A $0.00 sell price is enough to quote a Requested part](https://tms.shopview.com/cases/10006644)
- [The bar's Save saves every ticked Requested row](https://tms.shopview.com/cases/10006645)
- [The bar's Save names the fields still needed on ticked rows](https://tms.shopview.com/cases/10006646)
- [A failed row save shows Couldn’t save and keeps the typed price](https://tms.shopview.com/cases/10006647)
- [When one of three ticked rows cannot be saved, the bar Save saves none](https://tms.shopview.com/cases/10006648)
- [Without See Financial Data, Tasks hides cost, sell price and margin](https://tms.shopview.com/cases/10006649)
- [Without line edit rights, Requested Cost and Sell Price cannot be typed](https://tms.shopview.com/cases/10006650)
- [Clearing a Quoted part's sell price returns it to Requested](https://tms.shopview.com/cases/10006708)
- [Without See Financial Data, a Requested row saves with no sell price](https://tms.shopview.com/cases/10008019)
- [Without See Financial Data, the bar's Save works with no sell price](https://tms.shopview.com/cases/10008020)
- [On a Fixed Line Total line, a Requested part needs no typed sell price](https://tms.shopview.com/cases/10008024)
- [A part added with a typed $0.00 price on an unapproved line is Quoted](https://tms.shopview.com/cases/10008187)
- [A part added to an unapproved line on an internal work order is Quoted](https://tms.shopview.com/cases/10008188)
- [The bar's Save locks the whole table until it finishes](https://tms.shopview.com/cases/10008212)
- [A job part added on Tasks with no sell price goes to Requested](https://tms.shopview.com/cases/10008368)
- [A number typed on the Requested tab is received on the part with that number](https://tms.shopview.com/cases/10007353)
- [Design: A row's Save is greyed out with a tooltip saying what is missing](https://tms.shopview.com/cases/10007696)
- [On staging, open parts at release take the last quoter, orderer or receiver](https://tms.shopview.com/cases/10006701)
- [With ordering off, requested and quoted parts do not move at release](https://tms.shopview.com/cases/10007997)
- [Margin stays blank until there is a cost and sell price, as on the work order](https://tms.shopview.com/cases/10006654)
- [Headers show in full and Sell Price amounts are centred](https://tms.shopview.com/cases/10006704)
- [Margin on Requested is blank without See Labor Details](https://tms.shopview.com/cases/10008031)
- [On a Fixed Line Total line a new cost moves the parts' shares](https://tms.shopview.com/cases/10008189)
- [Design: Sell Price amounts are centred in their column on Tasks](https://tms.shopview.com/cases/10007697)

## Tests with corrected steps, set-up or wording (39)

- [A Quoted part on an unapproved line is not on Tasks](https://tms.shopview.com/cases/10006579)
- [An estimate's part shows its estimate number with no marker](https://tms.shopview.com/cases/10006585)
- [An edit saved on the work order shows on Tasks](https://tms.shopview.com/cases/10006651)
- [A work order edit shows on an open Tasks page after a refresh](https://tms.shopview.com/cases/10006652)
- [Each tab's bar offers its own actions and no Create Draft PO](https://tms.shopview.com/cases/10006759)
- [A 60-line job orders its 10 ready parts and leaves the others as they are](https://tms.shopview.com/cases/10006772)
- [The switch-off confirmation counts only the parts that will move](https://tms.shopview.com/cases/10007921)
- [Switching ordering off leaves Requested and Quoted parts where they are](https://tms.shopview.com/cases/10007924)
- [Receive Parts has no search and leaves out a part that is only requested](https://tms.shopview.com/cases/10008259)
- [Order (2) on the work order's bar orders ticked parts on an approved line](https://tms.shopview.com/cases/10007780)
- [Design: Requested tab shows its columns in order](https://tms.shopview.com/cases/10007675)
- [Design: Every Tasks tab fits 1440 and 1536 px with no sideways scroll](https://tms.shopview.com/cases/10007687)
- [Design: A failed Tasks refresh says the parts below were not refreshed](https://tms.shopview.com/cases/10007777)
- [Removing a part whose line awaits approval sends it to Requested](https://tms.shopview.com/cases/10006875)
- [An undone part on a line awaiting approval without a price is Requested](https://tms.shopview.com/cases/10006899)
- [Removing a Quoted part whose line awaits approval shows one sentence](https://tms.shopview.com/cases/10006876)
- [An undone part on a line awaiting approval with a sell price leaves Tasks](https://tms.shopview.com/cases/10006898)
- [Remove Item is greyed out on the last line of a PO with a vendor invoice](https://tms.shopview.com/cases/10008234)
- [Order on a reserved Draft records the phone order with Parts Missing](https://tms.shopview.com/cases/10006836)
- [A reserved Draft gets its vendor later and keeps its number](https://tms.shopview.com/cases/10006822)
- [Not A Separate empties a stock Quick Receive PO and it leaves the lists](https://tms.shopview.com/cases/10008309)
- [Not A Separate empties a job's Quick Receive PO and it leaves the lists](https://tms.shopview.com/cases/10008308)
- [Waiting On Parts shows a blue parts waiting link or a dash](https://tms.shopview.com/cases/10007023)
- [Waiting On Parts keeps its name and shows N Parts Waiting or a dash](https://tms.shopview.com/cases/10007605)
- [Switching ordering off later moves approved parts to the Receive tab](https://tms.shopview.com/cases/10007923)
- [Quick Receive Add Part adds a row, moves the cursor and prices a job's part](https://tms.shopview.com/cases/10006987)
- [Receiving at a new cost puts no price on a No Charge work order](https://tms.shopview.com/cases/10007969)
- [Quick Receive without See Financial Data saves the cost missing](https://tms.shopview.com/cases/10006993)
- [Duplicate invoice buttons are hidden with rights at one location only](https://tms.shopview.com/cases/10007219)
- [A held unposted vendor invoice stays out of balances and A/P reports](https://tms.shopview.com/cases/10007232)
- [Vendor Bill Export lists lines, freight and vendor charges](https://tms.shopview.com/cases/10007244)
- [Without Reports access, the Vendor Bill Export cannot be opened](https://tms.shopview.com/cases/10007245)
- [A deleted vendor invoice drops out of the Vendor Bill Export](https://tms.shopview.com/cases/10007246)
- [Older vendor invoices with -1 and -2 numbers keep their numbers and export rows](https://tms.shopview.com/cases/10007601)
- [Vendor Bill Export has one row per vendor invoice line with its PO](https://tms.shopview.com/cases/10007610)
- [Inventory Value and Vendor Bill Export keep their layouts](https://tms.shopview.com/cases/10007618)
- [A vendor invoice held for export review still shows in Vendor Bill Export](https://tms.shopview.com/cases/10007619)
- [A cancelled duplicate vendor invoice is not in the Vendor Bill Export](https://tms.shopview.com/cases/10008310)
- [A payment run skips a vendor invoice held after the run was scheduled](https://tms.shopview.com/cases/10008001)

## New tests: Ordering, POs and Tasks (37)

- Saving a part that a teammate deleted shows Couldn’t save and Try Again
- An invoiced, paid or closed work order cannot be split
- Split work order makes a new job and offers no move to an existing one
- An ordered part on a declined line stays on its PO and can be received
- A Receive Later part stays that way when its line needs approval again
- Delete PO on a line awaiting approval sends parts back by their status
- Delete PO on a part-received line cancels only the units still to come
- After Delete PO, a PO with nothing left to come is Fulfilled and off the list
- With ordering off, Delete PO sends the units still to come to Receive
- Delete PO keeps units off Auth To Order when the line lost its approval
- Delete PO on a part-received stock line cancels the rest and lists it nowhere
- Units that Delete PO sent back can be deleted from the job
- Once a work order is invoiced or paid, Receive locks its cost and sell price
- On an invoiced work order, the Receive tab takes a missing or $0.00 cost
- On an invoiced part sale, the Receive tab takes a new cost but no sell price
- After invoicing, a filled vendor is locked on the Receive tab
- After invoicing, a filled vendor is locked in Receive Parts
- After invoicing, a part with no vendor can still get one with Assign Vendor
- After invoicing, two kinds of part keep an editable cost on the Receive tab
- On an invoiced job, a full credit still lets staff choose the right vendor
- A phone order from an earlier day shows both dates
- Phoned in at cannot be saved with a date or time in the future
- Phoned in at starts on the current time of the location, not of the computer
- The Overdue clock of a phone order starts when it is recorded, not at the call
- With ordering off, a part on no PO counts as 1 Part Waiting
- Parts Waiting lists a part on no PO and with no vendor unticked
- Parts Waiting counts parts on a PO and parts on no PO together
- Tech View counts a part on no PO, as plain text for staff who cannot receive
- New PO saved as a Draft for a job with a PO goes on that PO
- A phone-ordered PO used for a job that has a PO gives the job two POs
- New PO for a job with several POs adds the part to its newest PO
- Without the job's ordering right, Add Part on a job's PO offers only Inventory
- Reversing the payment and invoice lets staff delete a part the job doesn't need
- Reopening a closed job lets staff delete a part it doesn't need
- A PO emptied by Not A Separate is listed again once a part is added
- An emptied phone-order PO stays listed until its details are complete
- Order works on a Complete work order and does not reopen it

## New tests: Receiving (30)

- Receive Parts waits for a part number on every ticked stock part
- A part-sale part with no part number is received only once one is typed
- The bulk receive page waits for a part number on every ticked part
- A ticked part with quantity 0 or empty keeps Receive Parts disabled
- Quantity 0 keeps Save to Saved Invoice disabled
- Receive Parts closes with no question after the carrier box is cancelled
- A Cancel confirmed in Receive Parts stays when the window is closed
- Cancel in Receive Parts with the box cleared lowers the job's quantity to 6
- A failed receipt save does not undo a Cancel made in Receive Parts
- A Cancel that cannot be saved in Receive Parts cancels nothing
- Changing the vendor on a part receipt moves the whole line to the new vendor
- Unticked parts and earlier receipts stay with the old vendor
- The rest of a part moved at receipt can be given back to its first vendor
- Receiving 5 of a job's 4 ordered parts charges the customer for all 5
- Returning the extra part from the job charges the customer for 4 again
- Receiving more than ordered leaves a Fixed Line Total as it was
- Receiving more than ordered on a paid job leaves its invoice alone
- Quick Receive's Sell Price opens for a job and empties for Inventory
- Stock saved with Quick Receive takes the matrix price or keeps a fixed one
- Quick Receive puts a two-bin part into its default bin with no bin choice
- A new part saved with Quick Receive goes to the default storage bin
- Stock received by Quick Receive can be moved to another bin on Inventory
- Sell Price is read-only on Receive for a part on a Fixed Line Total line
- Sell Price can be changed on Receive for a part on a Fixed Labor line
- A part added by Quick Receive takes its share of a Fixed Line Total
- Quick Receive with no cost still asks a Sell Price on a Fixed Line Total job
- A job and part sale receipt is held when another location used the number
- Two locations on one Accounting Hub workspace share vendor invoice numbers
- The same number in another organization is not a duplicate
- More of a job's part on a paid vendor invoice adds its cost to the job once

## New tests: Freight, vendor invoices, credits, QuickBooks and reports (65)

- US QuickBooks: a lowered tax alone saves a credit and sends nothing
- US QuickBooks: paying a tax-only additional invoice sends nothing, no error
- Canada QuickBooks: a correction of the tax only is sent with its tax
- Internal Work Orders shows Cost Pending in a technician's Redo parts cost
- A vendor invoice number of exactly 21 characters keeps its full number
- A freight credit is divided over two jobs in proportion to their shares
- Rounding a freight credit leaves the odd cent on the first line
- A stock line's part of a freight credit changes no job
- Internal and No Charge parts of a freight credit change no job
- A credit on freight that was not charged leaves the job's Freight line
- A freight credit comes off a Freight line that staff changed by hand
- A freight credit does not bring back a deleted Freight line
- A freight credit over an invoiced and an open job flags only the invoiced one
- No Needs Freight Review while the vendor's freight still covers the charge
- A credit on freight saved with Don't split changes no job
- Lowering freight in Edit Vendor Invoice lowers the shares and the job
- Raising freight in Edit Vendor Invoice raises each job by its own share
- Rounding a freight change leaves the odd cent on the first line
- Changing a cost or setting a line to 0 leaves the freight shares
- Lowering freight on a paid invoice saves a credit and lowers the job
- Raising freight on a paid invoice saves an additional one and raises the job
- In a closed period the job's freight changes only at Confirm Correction
- A freight change is added to or taken off a Freight line changed by hand
- A freight change does not bring back a deleted Freight line
- A change to freight that was not charged leaves the job alone
- Lowering freight below an invoiced job's charge flags the vendor invoice
- Lowering freight on a paid invoice of an invoiced job flags its credit too
- Freight added in Edit Vendor Invoice is not split and not charged
- Changing freight saved with Don't split does not split or charge it
- Create Credit has a row for a vendor charge under its own name
- The rest of a vendor discount is credited on its own row
- US QuickBooks: a credit for a vendor charge goes to Other Vendor Charges
- Canada QuickBooks: a credit for a vendor charge goes to Other Vendor Charges
- Accounting Hub: a charge credit posts to Other Vendor Charges, not the job
- Accounting Hub: the rest of a discount posts to Other Vendor Charges
- A mistyped vendor charge is corrected in Edit Vendor Invoice
- A mistyped vendor charge on a paid invoice is corrected with a credit
- A vendor credit that cannot be sent shows QB Unexported on Credits
- Retry on a vendor credit sends it and clears QB Unexported
- Retry on a vendor credit that fails again keeps QB Unexported
- QB Unexported report lists vendor credits with Export and Mark as Exported
- Without See Financial Data a failed credit has no Retry or Export
- Without purchasing Create & Edit a failed credit has no Retry or Export
- A credit from a return that cannot be sent also shows QB Unexported
- An additional vendor invoice that cannot be sent has its own badge
- A vendor credit that was not sent can still be applied in ShopView
- After Mark as Exported a vendor invoice shows no QB Unexported or Posted
- Editing a vendor invoice marked as exported changes only ShopView
- Continue Receiving on an invoice marked as exported makes no second bill
- Deleting a vendor invoice marked as exported leaves the QuickBooks bill
- A correction of a paid invoice marked as exported is sent on its own
- A payment for an invoice marked as exported waits in QB Unexported
- An invoice sent before Mark as Exported stays Posted and keeps sending
- Not A Separate is blocked by a return until Cancel Return
- Not A Separate is blocked by a work order return until Delete Return
- Not A Separate and Delete stay blocked once a credit is recorded
- Not A Separate is blocked by a credit made without a return
- Correct Number clears the hold on an invoice with a return
- With a return and an invoiced job, the return or credit message shows
- A part added to an emptied phoned PO with complete details is a Draft
- Tax in Quick Receive can be changed to match the vendor invoice
- A paid vendor invoice held for its charges account still reads Paid
- Vendor Credit Memo export lists a linked credit
- Vendor Bill Export lists a linked additional vendor invoice
- The first cost typed in Edit Vendor Invoice replaces a typed price

## Changed because of cards 86 to 95 (15)
Answers saved on "Fast POs PRD Review" on 28 December 2026, 16:55 UTC.

- [On a closed Internal work order only a filled part number is locked](https://tms.shopview.com/cases/10007326): On a closed job only a filled number is locked now; an empty one can be typed
- [On a closed Internal work order a filled part number is read-only](https://tms.shopview.com/cases/10007625): The title says it is about a filled number
- [From PO detail, staff with Create & Edit can set a missing vendor](https://tms.shopview.com/cases/10006951): Receive on PO detail needs Create & Edit, so the test uses that right
- [From the Purchase Orders list, staff with Create & Edit set a missing vendor](https://tms.shopview.com/cases/10006953): Receive on the list needs Create & Edit; staff without it have no button there
- [From Tasks or Work Orders any receiver can change the vendor](https://tms.shopview.com/cases/10008256): Staff without Create & Edit have no Receive button on PO detail
- [Without Create & Edit, Vendor is read-only when receiving from a work order](https://tms.shopview.com/cases/10008252): Staff without Create & Edit have no Receive button on the Purchase Orders list
- [Without Create & Edit, staff can still switch between a PO's vendors](https://tms.shopview.com/cases/10008255): Starts from the work order, where staff without Create & Edit can receive
- [With Order parts only, Receive is not on Purchase Orders or PO detail](https://tms.shopview.com/cases/10007663): Receive on the list and on PO detail needs Create & Edit, as today
- [Staff who only order for jobs can receive but not add a part on the job's PO](https://tms.shopview.com/cases/10007940): No Receive button on PO detail without Create & Edit; they receive from the work order
- [Staff who can't open Vendor Invoices return to the work order after receiving](https://tms.shopview.com/cases/10008112): Staff with this role cannot receive from PO detail, so the test receives from the work order
- [Receive Later lets the work order complete with the receipt still due](https://tms.shopview.com/cases/10007590): This role sees no Receive button on the list
- [The Open API still creates a placed PO](https://tms.shopview.com/cases/10007647): Says which right is needed to see Receive
- [Deleting the last part keeps an invoiced PO but takes it off the list](https://tms.shopview.com/cases/10008235): With no lines and nothing left on the vendor invoice, the PO leaves the list
- [Delete PO keeps a PO whose vendor invoice lines are all 0](https://tms.shopview.com/cases/10008034): The PO is kept but leaves the list, because nothing is left to come and nothing is left on its vendor invoice
- [A stock PO emptied by a vendor change leaves the lists but can be found](https://tms.shopview.com/cases/10008196): Also checks that the emptied PO leaves the lists and shows Fulfilled

## New tests from cards 86 to 95 (36)

### Card 86: part number on a closed Internal or No Charge job (4)
- On a closed No Charge job an empty part number can be typed on Tasks
- On a closed No Charge job a number typed in Receive Parts lets it be received
- On a closed No Charge job an empty part number can be typed on PO detail
- On a closed No Charge job an empty number can be typed on Auth To Order

### Card 87: editing a placed stock PO (3)
- On a placed stock PO only the part number and quantity can be edited
- A wrong core charge on a stock PO is fixed by removing and adding the part
- Without See Financial Data, Add Part on a stock PO has no Core field

### Card 88: Avg Cost at or below zero stock (5)
- A missing cost entered while stock is below zero becomes the Avg Cost
- A wrong cost corrected while stock is below zero becomes the Avg Cost
- A missing cost entered while stock is exactly 0 becomes the Avg Cost
- A later delivery's cost stays the Avg Cost when an older cost comes in
- A Fixed Sell Price stays when a cost comes in while stock is below zero

### Card 89: who sees Receive on Purchase Orders (2)
- Part sale staff receive from the part sale, not from Purchase Orders
- Without Create & Edit a stock PO with no lines has no Receive button

### Card 90: part descriptions (4)
- In Receive Parts a partly received part's description can be changed
- A fully received part's description can still be changed on the work order
- On an invoiced job an empty description cannot be filled in
- The description of a core row cannot be changed in Receive Parts

### Card 91: receiving on a phone (1)
- Staff on a phone can receive a part with the Receive Parts window

### Card 92: deleting an ordered part from a part sale (4)
- Without Part sales Delete an ordered part has no delete icon on a part sale
- With Part sales Delete, an ordered part can be deleted from a part sale
- Deleting a partly received part of a part sale keeps what was received
- Part sale staff without Delete can still cancel what has not arrived

### Card 93: a PO left empty after a full credit (4)
- After a full credit, a stock PO emptied by the right vendor leaves the lists
- A stock PO emptied after a full credit is listed again once a part is added
- A phone-ordered PO emptied after a full credit stays listed
- Deleting a fully credited part from its job takes the empty PO off the lists

### Card 94: an extra carrier invoice (4)
- An extra unpaid carrier invoice is cleared by setting it to $0.00
- Canada QuickBooks: clearing an extra carrier invoice sets its bill to $0.00
- US QuickBooks: clearing an extra carrier invoice sets its bill to $0.00
- Accounting Hub: clearing an extra carrier invoice reverses its entry

### Card 95: QuickBooks words on the vendor invoice page (5)
- The vendor invoice page shows QB Unexported with its reason and Retry
- Retry on the vendor invoice page sends the bill and shows Posted
- Without See Financial Data the vendor invoice page has no Retry
- Without purchasing Create & Edit the vendor invoice page has no Retry
- A sent vendor invoice whose update fails shows Posted and QB Unexported

