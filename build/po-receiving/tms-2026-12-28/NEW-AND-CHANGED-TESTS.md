# PO and Receiving: tests added and changed in TMS on 28 Dec 2026

Test run: https://tms.shopview.com/runs/99

## New tests (191)

### Order work-order parts and inventory

- [Stock added to a phoned order goes on a new PO that is already Ordered](https://tms.shopview.com/cases/10008174)
- [Each stock part added on a work order's PO makes its own new PO](https://tms.shopview.com/cases/10008180)
- [Stock added on a PO with no vendor waits in Drafts as Vendor Missing](https://tms.shopview.com/cases/10008179)
- [A PO line's Cost and Total Cost follow the received cost and a Cancel](https://tms.shopview.com/cases/10008178)
- [PO detail has no Cost or Total Cost without See Financial Data](https://tms.shopview.com/cases/10008181)
- [Raising an ordered quantity on the work order raises it on the PO](https://tms.shopview.com/cases/10008183)
- [Lowering an ordered quantity on the work order does not count as cancelled](https://tms.shopview.com/cases/10008182)
- [After a partial receipt only the quantity still to come can be changed](https://tms.shopview.com/cases/10008184)
- [A fully received part's quantity is locked on the work order](https://tms.shopview.com/cases/10008185)
- [Changing the part still to order leaves the ordered part's PO alone](https://tms.shopview.com/cases/10008186)
- [On Receive, select all waits until one part shows which vendor to receive](https://tms.shopview.com/cases/10008200)
- [On Receive, parts with no vendor count as a separate vendor](https://tms.shopview.com/cases/10008201)
- [Search, Group By, Assignee and + Add Part stay usable while parts are ticked](https://tms.shopview.com/cases/10008202)
- [A teammate changing another part does not stop my Save](https://tms.shopview.com/cases/10008204)
- [A row's Save after a teammate ordered the part asks for a refresh](https://tms.shopview.com/cases/10008205)
- [The bar names the missing vendor first, then the first part over its need](https://tms.shopview.com/cases/10008206)
- [A teammate's stock order from another page blocks mine until a reload](https://tms.shopview.com/cases/10008213)
- [A teammate putting a stock part on a Draft PO does not block my order](https://tms.shopview.com/cases/10008214)
- [Add Part on a Complete work order's PO offers stock and other open jobs](https://tms.shopview.com/cases/10008215)
- [The Inventory page colours Total Qty by the Min and Max of the part](https://tms.shopview.com/cases/10008219)
- [Total Qty adds only the bins that are above zero](https://tms.shopview.com/cases/10008220)
- [Tasks counts stock on order, the Under-supplied filter does not](https://tms.shopview.com/cases/10008224)

### Gather and follow parts needs

- [A part added with a typed $0.00 price on an unapproved line is Quoted](https://tms.shopview.com/cases/10008187)
- [A part added to an unapproved line on an internal work order is Quoted](https://tms.shopview.com/cases/10008188)
- [On a Fixed Line Total line a new cost moves the parts' shares](https://tms.shopview.com/cases/10008189)
- [A cost changed on the Receive tab moves the sell price too](https://tms.shopview.com/cases/10008190)
- [A price typed before the first cost becomes the tier's price at receipt](https://tms.shopview.com/cases/10008191)
- [A stock part given a new vendor on Receive moves to a new PO](https://tms.shopview.com/cases/10008192)
- [Changing the vendor of a partly received stock part moves only the rest](https://tms.shopview.com/cases/10008194)
- [Two stock parts moved to the same vendor get two new POs](https://tms.shopview.com/cases/10008193)
- [A stock part keeps its Overdue days when its vendor changes](https://tms.shopview.com/cases/10008195)
- [An old stock PO with a vendor invoice stays when its only line moves away](https://tms.shopview.com/cases/10008196)
- [A job's vendor part is in the Part Library as soon as it is saved](https://tms.shopview.com/cases/10008198)
- [A job's part with no cost enters the Part Library once the cost is typed](https://tms.shopview.com/cases/10008197)
- [The same new stock number can be added twice and becomes one part](https://tms.shopview.com/cases/10008199)
- [Clear all filters clears Assignee and keeps the search and Group By](https://tms.shopview.com/cases/10008203)
- [Add Part on Tasks names the fields that are still needed](https://tms.shopview.com/cases/10008207)
- [Closing an Add Part row with details typed asks "Discard this part?"](https://tms.shopview.com/cases/10008208)
- [An Add Part row with nothing typed closes without a question](https://tms.shopview.com/cases/10008209)
- [The PO column header on Tasks explains what the dash means](https://tms.shopview.com/cases/10008210)
- [Saving a new vendor says it is now in every vendor list](https://tms.shopview.com/cases/10008211)
- [The bar's Save locks the whole table until it finishes](https://tms.shopview.com/cases/10008212)
- [+ Add Part under a phoned order with no parts adds an Ordered part](https://tms.shopview.com/cases/10008216)
- [A part added to a PO whose only line was removed is a Draft](https://tms.shopview.com/cases/10008217)
- [A group's + Add Part asks which line and offers lines not yet approved](https://tms.shopview.com/cases/10008218)
- [With ordering off, cancelled units the job still needs go back to Receive](https://tms.shopview.com/cases/10008221)
- [Without See Financial Data, Tasks Add Part still adds a part to a work order](https://tms.shopview.com/cases/10008273)
- [Add Part on Tasks offers every line, and a Complete line reopens](https://tms.shopview.com/cases/10008322)
- [Adding a part to a Complete line on the work order reopens the line](https://tms.shopview.com/cases/10008323)
- [No + Add Part under a Complete, invoiced, paid or closed work order](https://tms.shopview.com/cases/10008324)
- [+ Add Part does not show under an invoiced or paid part sale](https://tms.shopview.com/cases/10008325)
- [Add Part on Tasks works for a work order without the Order parts permission](https://tms.shopview.com/cases/10008326)
- [Add Part on Tasks leaves out jobs the user cannot add parts to](https://tms.shopview.com/cases/10008327)
- [+ Add Part under a PO with no parts yet offers approved lines only](https://tms.shopview.com/cases/10008329)
- [Add Part on Tasks drops letters and refuses a negative cost](https://tms.shopview.com/cases/10008366)
- [Add Part on Tasks accepts a negative sell price](https://tms.shopview.com/cases/10008367)
- [A job part added on Tasks with no sell price goes to Requested](https://tms.shopview.com/cases/10008368)

### Receive actual quantities in one flow

- [Quick Receive closes at once when nothing was entered](https://tms.shopview.com/cases/10008223)
- [Vendor is locked on Receive Parts for a stock PO](https://tms.shopview.com/cases/10008250)
- [Vendor is locked when a receipt covers a job's PO and a stock PO](https://tms.shopview.com/cases/10008251)
- [Without Create & Edit, Vendor is read-only from a work order or the PO list](https://tms.shopview.com/cases/10008252)
- [Without Create & Edit, Vendor is read-only on a part sale's Receive Parts](https://tms.shopview.com/cases/10008253)
- [Without Create & Edit, Vendor is read-only in the Complete wizard](https://tms.shopview.com/cases/10008254)
- [Without Create & Edit, staff can still switch between a PO's vendors](https://tms.shopview.com/cases/10008255)
- [From Tasks, PO detail or Work Orders any receiver can change the vendor](https://tms.shopview.com/cases/10008256)
- [A part on two stock POs shows a row for each PO to pick from](https://tms.shopview.com/cases/10008257)
- [A matching part left unticked keeps waiting while other parts are saved](https://tms.shopview.com/cases/10008258)
- [A part ticked on Tasks is already the pick between two matching jobs](https://tms.shopview.com/cases/10008260)
- [Receive Parts has no search and leaves out a part that is only requested](https://tms.shopview.com/cases/10008259)
- [Receiving from a Purchase Orders row returns to the list with its search kept](https://tms.shopview.com/cases/10008261)
- [Quick Receive asks before it closes when only a vendor was chosen](https://tms.shopview.com/cases/10008262)
- [Ticks and switching a PO's vendor do not ask to discard on closing](https://tms.shopview.com/cases/10008263)
- [Quick Receive names a paid vendor invoice that can't take more parts](https://tms.shopview.com/cases/10008264)
- [Quick Receive leaves out jobs with nothing approved to receive on](https://tms.shopview.com/cases/10008265)
- [On PO detail a stock line's quantity is saved with the row's Save](https://tms.shopview.com/cases/10008266)
- [On PO detail a job part's quantity is read-only and its number is not](https://tms.shopview.com/cases/10008267)
- [A failed row save on PO detail keeps the typed quantity and offers Try Again](https://tms.shopview.com/cases/10008268)
- [Leaving PO detail with an unsaved row drops the edit without a warning](https://tms.shopview.com/cases/10008269)
- [Without See Financial Data, Quick Receive offers only Inventory](https://tms.shopview.com/cases/10008270)
- [Without See Financial Data, New PO offers only Inventory as Destination](https://tms.shopview.com/cases/10008271)
- [Without See Financial Data, Add Part on PO detail offers only Inventory](https://tms.shopview.com/cases/10008272)
- [Quick Receive with an empty cost saves and holds the vendor invoice](https://tms.shopview.com/cases/10008369)

### Keep Accounting Hub bills and credits aligned

- [A failed Accounting Hub send shows its message, and Retry sends it](https://tms.shopview.com/cases/10008225)
- [With a second hold open, Retry shows only after that hold clears](https://tms.shopview.com/cases/10008341)
- [A held vendor invoice with no account hold posts by itself when it clears](https://tms.shopview.com/cases/10008342)

### Obtain and share the PO reference

- [The vendor copy prints only what is still to come](https://tms.shopview.com/cases/10008226)
- [A vendor with nothing left to come has no vendor copy buttons](https://tms.shopview.com/cases/10008227)
- [A Draft with nothing missing stays in Drafts as Not Ordered](https://tms.shopview.com/cases/10008228)
- [Save & Close on a complete Draft opened from Drafts places the order](https://tms.shopview.com/cases/10008229)
- [Saving stock and job parts as Drafts shows one message for each PO](https://tms.shopview.com/cases/10008247)
- [New PO does not offer a job with no approved line or an open part sale quote](https://tms.shopview.com/cases/10008320)
- [Add Part on a PO does not offer a job with no approved line](https://tms.shopview.com/cases/10008321)

### Correct preparation and resolve actual commitments

- [A Draft PO offers Discard Draft and no Delete PO](https://tms.shopview.com/cases/10008231)
- [Removing the only line keeps the PO and shows Parts Missing](https://tms.shopview.com/cases/10008230)
- [A part added to a PO left with no lines is a Draft until ordered](https://tms.shopview.com/cases/10008232)
- [Delete PO removes a PO that was left with no lines](https://tms.shopview.com/cases/10008233)
- [The last line stays while a vendor invoice points to the PO](https://tms.shopview.com/cases/10008234)
- [Deleting a part keeps its PO when the PO has a vendor invoice](https://tms.shopview.com/cases/10008235)
- [Delete PO keeps a PO whose only vendor invoice was cancelled](https://tms.shopview.com/cases/10008236)
- [A part on an invoiced, paid or closed job cannot be deleted](https://tms.shopview.com/cases/10008237)
- [A job line with received parts cannot be deleted](https://tms.shopview.com/cases/10008238)
- [A placed PO with a Draft part left stays open and listed](https://tms.shopview.com/cases/10008239)
- [A partly credited part offers only the quantity left to credit](https://tms.shopview.com/cases/10008244)
- [Issue Credit says so when no part is left to credit](https://tms.shopview.com/cases/10008246)

### Open Receive Parts from Waiting On Parts

- [Parts Waiting with two vendors opens on the first vendor by name](https://tms.shopview.com/cases/10008240)
- [Parts Waiting lists a part with no vendor unticked](https://tms.shopview.com/cases/10008241)

### Preserve page permissions and financial visibility

- [Part Library Create & Edit alone still gives read-only Tasks](https://tms.shopview.com/cases/10008243)

### Track delivery problems and corrections

- [A credit reads Unapplied until all of it is used, then Applied](https://tms.shopview.com/cases/10008242)

### Receive when a packing slip comes before the vendor invoice

- [Where review is required, Create Invoice waits for a Complete work order](https://tms.shopview.com/cases/10008245)
- [A waiting part on a declined line does not block completing the job](https://tms.shopview.com/cases/10008248)
- [A fully returned part does not block completing the job](https://tms.shopview.com/cases/10008249)
- [Receive Later is not offered to staff without See Financial Data](https://tms.shopview.com/cases/10008274)

### Enter vendor and carrier freight on Receive

- [The trash icon removes freight that is not saved yet](https://tms.shopview.com/cases/10008275)
- [$0.05 freight over nine parts gives the first part a share below zero](https://tms.shopview.com/cases/10008276)
- [The leftover cent goes to the first part added to the lowest PO](https://tms.shopview.com/cases/10008277)

### Keep confirmed alternate part numbers searchable

- [A receipt list ignores capitals, spaces and hyphens in the part number](https://tms.shopview.com/cases/10008278)

### To be Run On Staging

- [A receipt from before the release leaves the part with other periods](https://tms.shopview.com/cases/10008279)
- [Stock combined before the release under one number is not split](https://tms.shopview.com/cases/10008280)
- [A pre-release receipt left at $0.00 shows Cost Pending in Sales](https://tms.shopview.com/cases/10008356) (waits for an answer)

### Developer or automated checks

- [API: the part number without periods stays as it is for connected apps](https://tms.shopview.com/cases/10008281)
- [Vendor invoice history load failure shows Try Again](https://tms.shopview.com/cases/10008339)
- [API: outstanding parts of an invoiced part sale can be received](https://tms.shopview.com/cases/10008343)

### Show work-order freight and vendor extras

- [Freight shares that add up to less than $0.00 give no Freight line](https://tms.shopview.com/cases/10008282)
- [The Freight line stays on the original job after Split work order](https://tms.shopview.com/cases/10008283)
- [After a split, deleting the vendor invoice takes the freight off the original](https://tms.shopview.com/cases/10008284)
- [After a split, a freight credit comes off the original job's Freight line](https://tms.shopview.com/cases/10008285)
- [Freight on a part received after a split goes to the new work order](https://tms.shopview.com/cases/10008287)
- [After a split, a credit on an invoiced original job flags Needs Freight Review](https://tms.shopview.com/cases/10008288)
- [The Sales report counts the Freight line in Adjustments](https://tms.shopview.com/cases/10008290)
- [Service Advisor Analysis counts the Freight line in Adjustments](https://tms.shopview.com/cases/10008289)
- [Sales By Customer counts the Freight line in Adjustments](https://tms.shopview.com/cases/10008291)
- [Sales By Representative counts the Freight line in Adjustments](https://tms.shopview.com/cases/10008292)
- [Work In Progress counts the Freight line in Adjustments](https://tms.shopview.com/cases/10008293)
- [Sales Tax Collected includes the Freight line in the invoice total](https://tms.shopview.com/cases/10008294)
- [Mark Reviewed in the deletion message clears Needs Freight Review](https://tms.shopview.com/cases/10008295)

### Keep one vendor invoice across POs

- [Lowering a core charge on a paid invoice creates a vendor credit](https://tms.shopview.com/cases/10008296)
- [Raising a core charge on a paid invoice makes an additional vendor invoice](https://tms.shopview.com/cases/10008298)
- [A core charge can still be corrected after its core is marked Ok](https://tms.shopview.com/cases/10008297)
- [A core charge can be corrected after a core return, which stays as it was](https://tms.shopview.com/cases/10008299)
- [A 0.00 cost typed on Tasks does not hold the vendor invoice](https://tms.shopview.com/cases/10008300)
- [A 0.00 cost typed on the work order does not hold the vendor invoice](https://tms.shopview.com/cases/10008301)
- [Quick Receive takes a typed 0.00 cost and never shows Cost missing](https://tms.shopview.com/cases/10008302)
- [The bulk receive page shows Cost missing on $0.00 until 0.00 is typed](https://tms.shopview.com/cases/10008303)
- [Typing 0.00 in Edit Vendor Invoice clears the Line cost missing hold](https://tms.shopview.com/cases/10008306)
- [A part sale line with an unconfirmed cost holds the vendor invoice](https://tms.shopview.com/cases/10008304)
- [Edit Vendor Invoice refuses a number used at another location](https://tms.shopview.com/cases/10008305)
- [Edit Vendor Invoice refuses a vendor who has the number at another location](https://tms.shopview.com/cases/10008307)
- [Not A Separate takes Quick Receive parts off the job and keeps the PO](https://tms.shopview.com/cases/10008308)
- [Not A Separate takes Quick Receive stock off and keeps the empty PO](https://tms.shopview.com/cases/10008309)
- [A cancelled duplicate vendor invoice is not in the Vendor Bill Export](https://tms.shopview.com/cases/10008310)
- [After a cancelled duplicate, the number is held again, not added to it](https://tms.shopview.com/cases/10008311)
- [Not A Separate is blocked once stock from the receipt was used](https://tms.shopview.com/cases/10008312)
- [Delete is refused with an alert when someone else has just made a credit](https://tms.shopview.com/cases/10008313)
- [Delete Vendor Invoice is not offered on a linked additional vendor invoice](https://tms.shopview.com/cases/10008314)
- [Delete Vendor Invoice is not offered in a closed period](https://tms.shopview.com/cases/10008315)
- [An unpaid carrier invoice lets staff change its carrier, number and date](https://tms.shopview.com/cases/10008317)
- [On a paid carrier invoice only Subtotal and Tax can be changed](https://tms.shopview.com/cases/10008316)
- [A wrong carrier on a paid carrier invoice is fixed with a full credit](https://tms.shopview.com/cases/10008318)
- [Total Cost counts parts, tax, freight and vendor charges on both lists](https://tms.shopview.com/cases/10008319)
- [Partly paid or closed-period carrier invoices only let the money change](https://tms.shopview.com/cases/10008328)

### Price parts at receipt and complete missing costs

- [Entering a missing stock cost leaves used units at the cost they were used at](https://tms.shopview.com/cases/10008330)
- [On a Fixed Line Total line with two parts a new cost moves their shares](https://tms.shopview.com/cases/10008331)
- [A receiver who cannot see prices still triggers the first-cost price](https://tms.shopview.com/cases/10008332)
- [A return of 100 parts at $1.23456 totals $123.46](https://tms.shopview.com/cases/10008340)
- [A confirmed $0.00 cost shows $0.00 and its normal margin in the Sales report](https://tms.shopview.com/cases/10008344)
- [A Found part shows no Cost Pending in the Sales report](https://tms.shopview.com/cases/10008345)
- [Report totals count known costs and show Cost Pending beside them](https://tms.shopview.com/cases/10008346) (waits for an answer)
- [Service Advisor Analysis shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008347) (waits for an answer)
- [Sales By Customer shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008348) (waits for an answer)
- [Sales By Representative shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008349) (waits for an answer)
- [Sales By Tier shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008350) (waits for an answer)
- [Sales By Category shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008351) (waits for an answer)
- [Parts Velocity shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008352) (waits for an answer)
- [Inventory Value shows Cost Pending for stock received without a cost](https://tms.shopview.com/cases/10008353) (waits for an answer)
- [Internal Work Orders report shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008354) (waits for an answer)
- [A job part taken from stock with no cost shows Cost Pending in Sales](https://tms.shopview.com/cases/10008355) (waits for an answer)
- [QuickBooks shop: a part number change in a closed month is not held](https://tms.shopview.com/cases/10008365)

### Keep QuickBooks bills complete and recoverable

- [US QuickBooks: the bill leaves out the tax and keeps freight and charges](https://tms.shopview.com/cases/10008333)
- [Canada QuickBooks: a changed tax updates the bill to the same tax and total](https://tms.shopview.com/cases/10008334)
- [US QuickBooks: a changed cost updates the bill and still sends no tax](https://tms.shopview.com/cases/10008335)
- [Canada QuickBooks: a bill carries the parts, freight, charge and tax of ShopView](https://tms.shopview.com/cases/10008357)
- [Canada QuickBooks: a vendor invoice with no tax still makes its bill](https://tms.shopview.com/cases/10008358)
- [Canada QuickBooks: an additional vendor invoice carries its share of the tax](https://tms.shopview.com/cases/10008359)
- [US QuickBooks: an additional vendor invoice is sent without its tax](https://tms.shopview.com/cases/10008360)
- [Canada QuickBooks: a vendor credit carries its share of the tax](https://tms.shopview.com/cases/10008361)
- [US QuickBooks: a vendor credit is sent without its tax](https://tms.shopview.com/cases/10008362)
- [US QuickBooks: a correction of the tax only sends nothing to QuickBooks](https://tms.shopview.com/cases/10008363) (waits for an answer)

### Find POs and trace purchasing history

- [A Draft PO shows the vendors of its lines in the Vendor column](https://tms.shopview.com/cases/10008336)
- [Vendor column shows how many parts on a job's PO have no vendor](https://tms.shopview.com/cases/10008337)
- [A stock PO shows no vendor warning and a PO with no lines Parts Missing](https://tms.shopview.com/cases/10008338)

### Hold estimates and confirm actual placement

- [Switching ordering off moves a job part off a Draft PO, not the stock part](https://tms.shopview.com/cases/10008364)

## Changed tests (290)

### Gather and follow parts needs

- [Add Part on Tasks offers only open jobs](https://tms.shopview.com/cases/10008042)
- [Switching location does not carry ticked parts or show the old location](https://tms.shopview.com/cases/10006572)
- [A part with no sell price on an unapproved line shows on Requested](https://tms.shopview.com/cases/10006578)
- [Completing a work order moves its unordered part from Order to Receive](https://tms.shopview.com/cases/10006583)
- [Parts could not be loaded shows Try Again and keeps the parts on screen](https://tms.shopview.com/cases/10006600)
- [Rotor cost fills the sell price from the matrix and Save quotes it](https://tms.shopview.com/cases/10006638)
- [A typed sell price replaces the matrix price before Save](https://tms.shopview.com/cases/10006639)
- [Requested row edits save to the work order part and its line quantity](https://tms.shopview.com/cases/10006640)
- [A $0.00 sell price is enough to quote a Requested part](https://tms.shopview.com/cases/10006644)
- [The bar's Save saves every ticked Requested row](https://tms.shopview.com/cases/10006645)
- [An Auth To Order cost edit changes the PO line cost, not the sell price](https://tms.shopview.com/cases/10006656)
- [Ordering fewer than needed leaves the rest on Auth To Order](https://tms.shopview.com/cases/10006657)
- [A row's Save locks only that row while it is still running](https://tms.shopview.com/cases/10006663)
- [Switching tabs with an unsaved row asks first and Keep Editing stays](https://tms.shopview.com/cases/10006668)
- [The prompt asks to finish rows that lack a required field](https://tms.shopview.com/cases/10006670)
- [Choosing Receive with an unsaved row asks first](https://tms.shopview.com/cases/10006671)
- [Leaving Tasks with an unsaved row asks first](https://tms.shopview.com/cases/10006672)
- [A part sale group's + Add Part adds a part to that part sale](https://tms.shopview.com/cases/10006677)
- [The page Add Part opens with Destination focused and Inventory first](https://tms.shopview.com/cases/10006679)
- [Adding to a work order with two lines asks which line](https://tms.shopview.com/cases/10006680)
- [Cancel in the which-line dialog adds nothing](https://tms.shopview.com/cases/10006681)
- [Adding to a work order with one line uses that line with no dialog](https://tms.shopview.com/cases/10006682)
- [Remove takes an added stock order off and both are in the Audit Log](https://tms.shopview.com/cases/10006689)
- [The assignee follows whoever last acted on the part](https://tms.shopview.com/cases/10006694)
- [Each Tasks tab with no parts says so in its own words](https://tms.shopview.com/cases/10006709)
- [A work order group's + Add Part adds a part to that work order](https://tms.shopview.com/cases/10006676)
- [Add Part to Inventory makes a stock order on the Inventory tab](https://tms.shopview.com/cases/10006683)
- [An Inventory part added with no vendor shows under Vendor Missing](https://tms.shopview.com/cases/10006684)
- [Choosing a Part Library part not stocked here for Inventory](https://tms.shopview.com/cases/10006687)
- [Without purchasing rights, Add Part works for a job but not for Inventory](https://tms.shopview.com/cases/10006690)
- [Without purchasing rights, Add Part works for a part sale](https://tms.shopview.com/cases/10008124)
- [Add Part to Inventory refuses a number already at this location](https://tms.shopview.com/cases/10006685)
- [Add Part to Inventory needs a part number](https://tms.shopview.com/cases/10006686)
- [Radiator awaiting approval is hidden and the approved hose gets its cost](https://tms.shopview.com/cases/10006580)

### To be Run On Staging

- [On staging, a partly received part takes the receiver as its assignee](https://tms.shopview.com/cases/10007999)
- [On staging, the blue New pill beside Tasks ends at one time for everyone](https://tms.shopview.com/cases/10006707)
- [A matching receipt goes to the newest first-saved invoice that can take parts](https://tms.shopview.com/cases/10008113)
- [Credits tab gains only an Unapplied marker, Create Credit stays as before](https://tms.shopview.com/cases/10007570)
- [A part with no part number cannot be received and adds nothing to Inventory](https://tms.shopview.com/cases/10007655) (waits for an answer)
- [Of two old vendor invoices with one number, the newer takes the new part](https://tms.shopview.com/cases/10007307)
- [A work-order part with a $0.00 sell price can still be received](https://tms.shopview.com/cases/10007585)

### Order work-order parts and inventory

- [Saving a row a teammate changed offers Refresh and keeps the typed cost](https://tms.shopview.com/cases/10006724)
- [Order on a part a teammate changed offers Refresh and keeps the entries](https://tms.shopview.com/cases/10008109)
- [Order and Save are disabled for more than the line still needs](https://tms.shopview.com/cases/10006725)
- [The bar hides four toolbar items, stays while scrolling and X clears ticks](https://tms.shopview.com/cases/10006758)
- [PO detail columns are in order with Items Per Package only when needed](https://tms.shopview.com/cases/10006768)
- [Typing a placed part's number in Add Part adds a new, separate part](https://tms.shopview.com/cases/10006769)
- [A stock part added on a work order's PO goes on its own new inventory PO](https://tms.shopview.com/cases/10007937)
- [Add Part on a placed inventory PO makes a Draft line that Order places](https://tms.shopview.com/cases/10006726)
- [Add Part from an inventory PO's row menu on the Purchase Orders list](https://tms.shopview.com/cases/10006728)
- [Add Part on a work order PO starts on Inventory and can go on the job](https://tms.shopview.com/cases/10006732)
- [Add Part on a Parts Missing PO records the line as Ordered and keeps the flag](https://tms.shopview.com/cases/10006733)
- [After Order Details Complete, an added part is a Draft line](https://tms.shopview.com/cases/10006734)
- [Add Part on a PO does not offer an invoiced work order as destination](https://tms.shopview.com/cases/10006736)
- [Add Part on a part sale PO puts a Draft line on the part sale](https://tms.shopview.com/cases/10006737)
- [Add Part for a different job goes on that job's own existing PO](https://tms.shopview.com/cases/10007935)
- [A cost changed on the Inventory tab goes on the PO line only](https://tms.shopview.com/cases/10006745)
- [An Inventory part with no cost goes on the PO at $0.00](https://tms.shopview.com/cases/10006750)

### Hold estimates and confirm actual placement

- [Switching ordering off later moves approved parts to the Receive tab](https://tms.shopview.com/cases/10007923)
- [A part with no vendor moved by the switch shows Vendor Missing on Receive](https://tms.shopview.com/cases/10007926)
- [Receiving a Draft work-order line confirms the order and receives it](https://tms.shopview.com/cases/10006834)
- [Order Details Complete is disabled while added parts are unsaved](https://tms.shopview.com/cases/10006844)
- [A failed Order shows a message and keeps the lines Draft](https://tms.shopview.com/cases/10006846)
- [A failed Order Details Complete shows a message and keeps the flag](https://tms.shopview.com/cases/10006851)
- [A failed Save & Close that would place a PO offers Try Again](https://tms.shopview.com/cases/10006852)
- [Order Details Complete is greyed out until the part has saved](https://tms.shopview.com/cases/10006853)
- [A Draft with no vendor cannot be ordered but can still be saved](https://tms.shopview.com/cases/10006837)
- [Phoned-in parts can be added in two saves and the flag stays](https://tms.shopview.com/cases/10006838)
- [Order Details Complete clears Parts Missing and later parts are Draft](https://tms.shopview.com/cases/10006839)
- [Order Details Complete in the Tasks window clears the flag](https://tms.shopview.com/cases/10006843)

### Obtain and share the PO reference

- [Save as Draft gives a new PO its number at once, with no vendor or parts](https://tms.shopview.com/cases/10006773)
- [Destination box on a New PO line lists Inventory first, then jobs](https://tms.shopview.com/cases/10006777)
- [New PO asks which line the part is for when a job has two approved lines](https://tms.shopview.com/cases/10006779)
- [Cancel in "Which line is this part for?" adds nothing](https://tms.shopview.com/cases/10006780)
- [A job with one approved line takes a New PO part without asking](https://tms.shopview.com/cases/10006781)
- [A New PO line for a part sale shows on the part sale and on Tasks](https://tms.shopview.com/cases/10006782)
- [Two users saving drafts at the same time get different numbers](https://tms.shopview.com/cases/10006793)
- [The number shown before saving a Draft moves on after another save](https://tms.shopview.com/cases/10006794)
- [A discarded Draft's number is never given to a new PO](https://tms.shopview.com/cases/10006795)
- [Turning alternate numbering on never renumbers an existing PO](https://tms.shopview.com/cases/10006800)
- [Turning alternate numbering off keeps A numbers and the work order's PO](https://tms.shopview.com/cases/10006801)
- [One New PO for stock and two jobs makes three POs, with a message for each](https://tms.shopview.com/cases/10007933)
- [Add Part on a PO offers only the job's approved lines](https://tms.shopview.com/cases/10008044)
- [Add Part on PO detail starts the Destination at Inventory](https://tms.shopview.com/cases/10006813)
- [Add Part for a two-line work order asks which line and uses the job's own PO](https://tms.shopview.com/cases/10006814)
- [A reserved Draft becomes the work order's PO when the job has none](https://tms.shopview.com/cases/10006815)
- [A part put on a reserved Draft goes to the job's existing PO](https://tms.shopview.com/cases/10006816)
- [A reserved Draft left with no parts is removed](https://tms.shopview.com/cases/10006817)
- [With alternate numbering, a reserved Draft that becomes a job's PO](https://tms.shopview.com/cases/10006818)
- [A reserved PO marked ordered by phone keeps its number for a job part](https://tms.shopview.com/cases/10006819)
- [A reserved Draft with stock keeps its number when a job part is added](https://tms.shopview.com/cases/10007936)

### Correct preparation and resolve actual commitments

- [With ordering off, a deleted PO leaves its part on Receive with a dash for PO](https://tms.shopview.com/cases/10008013)
- [Deleting a partly received part keeps what was received](https://tms.shopview.com/cases/10008033)
- [Delete PO keeps a PO whose vendor invoice lines are all 0](https://tms.shopview.com/cases/10008034)
- [Cancel is refused after a teammate receives, and Try Again cancels the rest](https://tms.shopview.com/cases/10006871)
- [Removing a Quoted part whose line awaits approval shows one sentence](https://tms.shopview.com/cases/10006876)
- [Deleting a part on a placed order warns, then removes its PO](https://tms.shopview.com/cases/10006882)
- [Deleting one part keeps the PO and records it in history and Audit Log](https://tms.shopview.com/cases/10006883)
- [Cancel in the delete-part warning keeps the part and its PO line](https://tms.shopview.com/cases/10006884)
- [Deleting a line with ordered parts warns that it cannot be undone](https://tms.shopview.com/cases/10006885)
- [A part already credited to the customer is not offered for credit again](https://tms.shopview.com/cases/10006915)
- [With ordering off, a removed part is on no PO until it is received](https://tms.shopview.com/cases/10006916)
- [Deleting the original job keeps its PO for a line split to a new job](https://tms.shopview.com/cases/10007799)
- [Deleting the new job after a split takes only its part off the PO](https://tms.shopview.com/cases/10007800)
- [Delete PO keeps a part a teammate received while the question was open](https://tms.shopview.com/cases/10007946)
- [Receiving a reorder on a paid work order changes only the part's cost](https://tms.shopview.com/cases/10006868)

### Track delivery problems and corrections

- [A vendor credit and its vendor invoice each show the other](https://tms.shopview.com/cases/10007006)
- [Returning a work order part with a core in full adds its core return](https://tms.shopview.com/cases/10007007)
- [A received part split to a new job keeps its PO and vendor invoice](https://tms.shopview.com/cases/10007008)
- [A credit on a paid vendor invoice stays unapplied on Returns Credits](https://tms.shopview.com/cases/10007010)

### Open Receive Parts from Waiting On Parts

- [Parts Waiting opens every waiting part, whichever PO it is on](https://tms.shopview.com/cases/10007027)
- [From the Work Orders list any receiver can set a missing vendor](https://tms.shopview.com/cases/10008111)

### Preserve page permissions and financial visibility

- [Without Delete permission there is no Delete PO and no Discard Draft](https://tms.shopview.com/cases/10007435)
- [A Part Library viewer sees only the Inventory and Receive tabs, read-only](https://tms.shopview.com/cases/10007454)
- [A Part Library viewer sees stock parts and plain PO numbers on Receive](https://tms.shopview.com/cases/10007455)
- [A Part Library viewer sees the Part Numbers window read-only](https://tms.shopview.com/cases/10007458)
- [Without Order parts, Add Part cannot put a part on the work order](https://tms.shopview.com/cases/10007447)
- [Freight and carrier invoice need Create & Edit as well as financial access](https://tms.shopview.com/cases/10007450)

### Receive actual quantities in one flow

- [A vendor changed by another user stops an open receipt from saving](https://tms.shopview.com/cases/10008027)
- [Quick Receive offers only approved and Complete lines](https://tms.shopview.com/cases/10008032)
- [Receive on a work order part ticks every waiting part from that vendor](https://tms.shopview.com/cases/10006917)
- [Receive Parts shows Destination and PO in their own columns](https://tms.shopview.com/cases/10006938)
- [Changing Vendor on a job's PO moves the parts and the vendor invoice](https://tms.shopview.com/cases/10006943)
- [Receiving puts inventory parts in the default bin once](https://tms.shopview.com/cases/10006955)
- [A part with two bins lets staff choose the bin on Receive Parts](https://tms.shopview.com/cases/10006956)
- [The same part waiting for two jobs must be picked before saving](https://tms.shopview.com/cases/10006958)
- [An inventory PO with no lines can be received after Add Part](https://tms.shopview.com/cases/10006966)
- [A part missing from a placed PO is added and received on one invoice](https://tms.shopview.com/cases/10006974)
- [Switching location in another tab stops the receipt from saving](https://tms.shopview.com/cases/10006975)
- [Freight and a vendor charge do not change the vendor tax on Receive Parts](https://tms.shopview.com/cases/10006981)
- [Core and environmental fee rows on Receive take no freight share](https://tms.shopview.com/cases/10006983)
- [Quick Receive opens with one part row and the cursor in Vendor](https://tms.shopview.com/cases/10006985)
- [Quick Receive Add Part adds a line, moves the cursor and prices from the matrix](https://tms.shopview.com/cases/10006987)
- [Quick Receive destination lists open jobs and asks which line](https://tms.shopview.com/cases/10006988)
- [Quick Receive needs vendor, number, date and complete lines to enable](https://tms.shopview.com/cases/10006989)
- [Quick Receive's greyed-out button names the first thing missing](https://tms.shopview.com/cases/10006990)
- [Quick Receive puts parts on POs as New PO would and records it in History](https://tms.shopview.com/cases/10006991)
- [Quick Receive saves one vendor invoice with totals and the hint](https://tms.shopview.com/cases/10006992)
- [Quick Receive without See Financial Data saves the cost missing](https://tms.shopview.com/cases/10006993)
- [Double-clicking Receive Parts in Quick Receive saves one receipt](https://tms.shopview.com/cases/10006995)
- [A failed Quick Receive save keeps the window filled in](https://tms.shopview.com/cases/10006997)
- [Changing a Quick Receive destination before saving uses the last choice](https://tms.shopview.com/cases/10006996)
- [A part on a job's order and a stock order shows two rows to adjust](https://tms.shopview.com/cases/10006998)
- [Raising the two rows above the total ordered asks before saving](https://tms.shopview.com/cases/10007964)
- [Quick Receive's messages on a job's part name the job type](https://tms.shopview.com/cases/10008110)
- [Quick Receive does not offer work orders without the Order parts permission](https://tms.shopview.com/cases/10007951)
- [Quick Receive does not offer part sales without Part sales Create & Edit](https://tms.shopview.com/cases/10007952)
- [With alternate numbering on, Quick Receive gives the work order PO an A number](https://tms.shopview.com/cases/10007953)

### Enter vendor and carrier freight on Receive

- [Cancel or X on the reopened freight box keeps the freight](https://tms.shopview.com/cases/10007093)
- [Continue Receiving shows saved freight that can't be changed there](https://tms.shopview.com/cases/10007095)
- [With no new freight, parts received later carry no freight share](https://tms.shopview.com/cases/10007104)
- [A failed carrier invoice save keeps the entries and offers Try Again](https://tms.shopview.com/cases/10007119)
- [A failed receipt save keeps the freight and offers Try Again](https://tms.shopview.com/cases/10007124)

### Keep confirmed alternate part numbers searchable

- [Edit a work-order part number on the Tasks Receive tab](https://tms.shopview.com/cases/10007310)
- [Receiving under an old number changes Last received, not Current](https://tms.shopview.com/cases/10007336)
- [A user without Part Library rights cannot link or set Current](https://tms.shopview.com/cases/10007337)
- [Another company's catalog is not shown by a linked number](https://tms.shopview.com/cases/10007344)
- [Tasks Add Part to Inventory counts periods in the duplicate check](https://tms.shopview.com/cases/10007351)
- [A number typed on the Requested tab is received on the part with that number](https://tms.shopview.com/cases/10007353)
- [A failed Save Link keeps the confirmation open with Try Again](https://tms.shopview.com/cases/10008119)

### Show work-order freight and vendor extras

- [A vendor freight credit lowers a job's Freight line](https://tms.shopview.com/cases/10007135)
- [A freight credit below the invoiced freight flags the difference](https://tms.shopview.com/cases/10007169)
- [A job whose freight share is $0.00 gets no Freight line](https://tms.shopview.com/cases/10007136)
- [The Freight row has no ⋮ for someone who cannot edit the job](https://tms.shopview.com/cases/10007142)
- [The invoice, PDF, email and portal show the freight once](https://tms.shopview.com/cases/10007145)
- [The estimate and its PDF show the Freight line as a fee](https://tms.shopview.com/cases/10007146)
- [The customer approval page leaves Freight out of the Price Summary](https://tms.shopview.com/cases/10007147)

### Keep one vendor invoice across POs

- [Two POs from one vendor save as one vendor invoice](https://tms.shopview.com/cases/10007174)
- [The old Accept Delivery address opens the receive screen](https://tms.shopview.com/cases/10007179)
- [Quick Receive asks to add to a saved vendor invoice](https://tms.shopview.com/cases/10007187)
- [Tax and vendor charges show as soon as Receive Parts opens](https://tms.shopview.com/cases/10007199)
- [Same number at another location warns and holds the new invoice](https://tms.shopview.com/cases/10007217)
- [Not A Separate Vendor Invoice takes the stock off and restores Avg Cost](https://tms.shopview.com/cases/10007224)
- [Not A Separate Vendor Invoice takes the job cost off a work order](https://tms.shopview.com/cases/10007225)
- [Not A Separate is blocked once a part on it is invoiced](https://tms.shopview.com/cases/10007226)
- [A deleted vendor invoice drops out of the Vendor Bill Export](https://tms.shopview.com/cases/10007246)
- [Deleting a vendor invoice sends cores back with their parts](https://tms.shopview.com/cases/10007300)
- [Delete on a Complete work order refuses Create Invoice](https://tms.shopview.com/cases/10007301)
- [Second location's share confirms against the printed total](https://tms.shopview.com/cases/10007205)
- [Each location's share works out tax on its own parts](https://tms.shopview.com/cases/10007206)
- [A share above the printed total holds only that share](https://tms.shopview.com/cases/10007208)
- [Shares adding up to less than the printed total do not hold](https://tms.shopview.com/cases/10007210)
- [A third share sees the printed total read-only and can record another](https://tms.shopview.com/cases/10007213)
- [Quick Receive offers only open jobs with an approved or Complete line](https://tms.shopview.com/cases/10007253)
- [A wrong carrier invoice amount is fixed with Edit Vendor Invoice](https://tms.shopview.com/cases/10008022)
- [A cancelled duplicate vendor invoice stays listed and can be filtered](https://tms.shopview.com/cases/10008030)
- [Delete is refused with an alert when someone else has just paid the invoice](https://tms.shopview.com/cases/10007987)
- [Delete is refused with an alert when someone else has just made a return](https://tms.shopview.com/cases/10007988)
- [Lowering a paid invoice's cost creates a vendor credit](https://tms.shopview.com/cases/10007258)
- [Wrong vendor on a paid invoice is fixed with a full credit](https://tms.shopview.com/cases/10007272)
- [Correction save failure keeps the entries](https://tms.shopview.com/cases/10007276)
- [Receiving again after delete on an invoiced job takes the new cost](https://tms.shopview.com/cases/10007297)
- [Typing 0.00 confirms a $0.00 cost](https://tms.shopview.com/cases/10008118)
- [An unconfirmed $0.00 cost holds the vendor invoice](https://tms.shopview.com/cases/10007231)
- [Cancel on Edit Vendor Invoice leaves the invoice unchanged](https://tms.shopview.com/cases/10007255)

### Price parts at receipt and complete missing costs

- [On a Fixed Line Total line a new cost leaves the only part's share as it was](https://tms.shopview.com/cases/10007033)
- [A part never priced on a Fixed Line Total line shows its share, not a blank](https://tms.shopview.com/cases/10007968)
- [A blank price on a line awaiting approval is suggested from the matrix](https://tms.shopview.com/cases/10007038)
- [A received cost keeps up to five decimals on the job's part](https://tms.shopview.com/cases/10007053)
- [Profit and margin show Cost Pending while a part sale has no cost](https://tms.shopview.com/cases/10007082) (waits for an answer)
- [The Sales report leaves vendor freight out and counts customer freight](https://tms.shopview.com/cases/10007083)
- [A missing cost on stock does not block the customer's invoice](https://tms.shopview.com/cases/10007084)
- [Receiving at a new cost puts no price on an internal work order](https://tms.shopview.com/cases/10007061)
- [An internal work order gets no customer Freight line](https://tms.shopview.com/cases/10007060)
- [A No Charge work order gets no customer Freight line](https://tms.shopview.com/cases/10007062)
- [A No Charge line stays at $0.00 while the billable line reprices](https://tms.shopview.com/cases/10007970)
- [Entering a missing cost later re-averages only the stock left](https://tms.shopview.com/cases/10007047)
- [A missing cost entered later re-averages with the older stock](https://tms.shopview.com/cases/10007048)
- [A confirmed $0.00 cost is kept apart from a blank cost](https://tms.shopview.com/cases/10007086)

### Find POs and trace purchasing history

- [Splitting a work order keeps both work orders in the histories](https://tms.shopview.com/cases/10007366)
- [Adding a part to a draft inventory PO records Added to PO only](https://tms.shopview.com/cases/10007367)
- [Phone-order details entered later keep the placement time separate](https://tms.shopview.com/cases/10007372)
- [Work order Audit Log records quoting, approval, order and receipt](https://tms.shopview.com/cases/10007377)
- [Work order Audit Log records an undone placement](https://tms.shopview.com/cases/10007378)
- [Work order Audit Log records vendor, number, text, quantity and cost changes](https://tms.shopview.com/cases/10007379)
- [Work order Audit Log records the price set at receipt and a Sell override](https://tms.shopview.com/cases/10007380)
- [Work order Audit Log records a deleted vendor invoice](https://tms.shopview.com/cases/10007383)
- [Work order Audit Log records Not A Separate Vendor Invoice](https://tms.shopview.com/cases/10007384)
- [Work order Audit Log records a part deleted from a placed order](https://tms.shopview.com/cases/10007385)
- [Work order Audit Log records a part being added to a PO](https://tms.shopview.com/cases/10007386)
- [Work order Audit Log records Receive Later](https://tms.shopview.com/cases/10007387)
- [Part sale Audit Log records a cost change](https://tms.shopview.com/cases/10007388)

### Keep QuickBooks bills complete and recoverable

- [QB Unexported report: no Export buttons without purchasing Create & Edit](https://tms.shopview.com/cases/10008037)
- [A received vendor invoice makes one QuickBooks bill with the same total](https://tms.shopview.com/cases/10007469)
- [QuickBooks bill lines are rounded to the cent and match the received total](https://tms.shopview.com/cases/10007470)
- [A vendor invoice number over 21 characters uses its last 21 in QuickBooks](https://tms.shopview.com/cases/10007471)
- [Saving a receipt that cannot go to QuickBooks says so and keeps the receipt](https://tms.shopview.com/cases/10007474)
- [Same vendor invoice number at two locations makes two QuickBooks bills](https://tms.shopview.com/cases/10007480)
- [The QuickBooks bill note lists every PO on the vendor invoice](https://tms.shopview.com/cases/10007484)
- [Two vendor invoices on one PO make two QuickBooks bills](https://tms.shopview.com/cases/10007485)
- [A shop not connected to QuickBooks never shows a QuickBooks failure](https://tms.shopview.com/cases/10007489)
- [A held vendor invoice is not sent to QuickBooks until the hold clears](https://tms.shopview.com/cases/10007490)

### Keep Accounting Hub bills and credits aligned

- [A vendor invoice with no hold posts to Accounting Hub as one bill](https://tms.shopview.com/cases/10007493)
- [Stock, job, freight and vendor charge lines post to their own accounts](https://tms.shopview.com/cases/10007494)
- [Double-clicking Receive Parts makes one vendor invoice and one bill](https://tms.shopview.com/cases/10007496)
- [Freight with no Freight account saves the receipt and holds the vendor invoice](https://tms.shopview.com/cases/10007497)
- [A vendor charge posts to Other Vendor Charges and leaves costs unchanged](https://tms.shopview.com/cases/10007505)
- [A vendor charge with no Other Vendor Charges account holds the vendor invoice](https://tms.shopview.com/cases/10007506)
- [QuickBooks shop: unmapped vendor charge goes to QB Unexported, Retry once mapped](https://tms.shopview.com/cases/10007508)
- [A receipt whose vendor invoice is held says accounting needs attention](https://tms.shopview.com/cases/10007495)
- [After the Freight account is set, Retry posts the held vendor invoice once](https://tms.shopview.com/cases/10007499)
- [After the charges account is set, Retry posts the held vendor invoice once](https://tms.shopview.com/cases/10007507)
- [A freight credit posts to the Freight account and changes no part cost](https://tms.shopview.com/cases/10007515)
- [A tax-only correction posts to the original tax account](https://tms.shopview.com/cases/10007516)
- [A correction in a closed period waits for Confirm Correction](https://tms.shopview.com/cases/10007520)

### Developer or automated checks

- [API: a part on a split work order reads the new job and keeps its original](https://tms.shopview.com/cases/10007528)
- [API: the correction history lists every split of a line in order](https://tms.shopview.com/cases/10008005)
- [API: a split line brings its vendor invoice into the updates](https://tms.shopview.com/cases/10008009)
- [API: a split line reads each destination and its quantity](https://tms.shopview.com/cases/10007529)
- [Vendor invoice information that cannot load shows Try Again](https://tms.shopview.com/cases/10007533)

### Expose truthful vendor invoice line destinations

- [A held vendor invoice stays visible in ShopView with the same number and PO](https://tms.shopview.com/cases/10007532)

### Design — how it looks

- [Design: Tasks toolbar shows its controls in the right order](https://tms.shopview.com/cases/10007674)
- [Design: Long names keep the Drafts window readable](https://tms.shopview.com/cases/10007689)
- [Design: Drafts button opens a window with Open PO on each row](https://tms.shopview.com/cases/10007702)
- [Design: A draft PO with no lines says No part lines on this PO yet.](https://tms.shopview.com/cases/10007714)
- [Design: Purchase Orders ⋮ sits right of New PO with Audit Log first](https://tms.shopview.com/cases/10007715)
- [Design: The black selection bar counts parts in collapsed groups](https://tms.shopview.com/cases/10007693)
- [Design: Drafts button is hidden when no purchase order is a draft](https://tms.shopview.com/cases/10007703)
- [Design: Quick Receive opens with today's date and its buttons in one row](https://tms.shopview.com/cases/10007711)
- [Design: New PO shows Please add parts to order and no PO number](https://tms.shopview.com/cases/10007712)
- [Design: PO detail shows its parts columns in order](https://tms.shopview.com/cases/10007713)
- [Design: Create Return and Create Credit sit beside Edit Vendor Invoice](https://tms.shopview.com/cases/10007720)
- [Design: Part Numbers window shows Number and Status with Current in green](https://tms.shopview.com/cases/10007721)
- [Design: Esc on a filled Add Part row asks to discard it](https://tms.shopview.com/cases/10007726)
- [Design: The Drafts window shows PO, Missing, Vendor, Created By, Created On](https://tms.shopview.com/cases/10007740)
- [Design: Receive Parts and Total Cost are written with capital letters](https://tms.shopview.com/cases/10007741)
- [Design: Receive Parts has Destination and PO columns](https://tms.shopview.com/cases/10007742)
- [Design: The Receive tab shows Status after PO Created, and Qty in full](https://tms.shopview.com/cases/10007743)
- [Design: Receive Parts shows long descriptions in full](https://tms.shopview.com/cases/10007744)
- [Design: The New PO parts table fits its window with no sideways scrolling](https://tms.shopview.com/cases/10007745)
- [Design: Add Part on Tasks says what is still needed on the Save button](https://tms.shopview.com/cases/10007748)
- [Design: The PO column tooltip on Tasks says a dash until the part is on a PO](https://tms.shopview.com/cases/10007750)
- [Design: The + Vendor charge link has its own tooltip and no info icon](https://tms.shopview.com/cases/10007754)
- [Design: Quick Receive opens with one blank part row ready](https://tms.shopview.com/cases/10007756)
- [Design: A failed Tasks refresh says the parts below were not refreshed](https://tms.shopview.com/cases/10007777)
- [Design: Adding a part to a work order on Tasks says where it went](https://tms.shopview.com/cases/10007776)

### What must not change

- [Deleting a job whose parts were all returned keeps its PO, off the list](https://tms.shopview.com/cases/10007662)
- [Purchase Orders search ignores spaces, hyphens, dots, asterisks and case](https://tms.shopview.com/cases/10007665)
- [With Require Receiving on, the line completes but the work order waits](https://tms.shopview.com/cases/10007589)
- [A vendor credit stays open on Credits until it is applied](https://tms.shopview.com/cases/10007620)
- [A vendor payment that does not apply the credit leaves it open](https://tms.shopview.com/cases/10007621)
- [Order (2) on the work order's bar orders ticked parts on an approved line](https://tms.shopview.com/cases/10007780)
- [Parts ordered by Order (n) or by completion turn Overdue after 10 days](https://tms.shopview.com/cases/10007783)
- [A $0.00 vendor payment settles an unpaid invoice and its credit](https://tms.shopview.com/cases/10007613)
- [Receiving at a new cost keeps the line's margin](https://tms.shopview.com/cases/10007656)
- [A receipt cannot change a cost once the work order is invoiced](https://tms.shopview.com/cases/10007594)
- [The PO line takes the cost the stock was received at](https://tms.shopview.com/cases/10007596)
- [Editing a received stock line's cost on an unpaid invoice re-averages Avg Cost](https://tms.shopview.com/cases/10007658)
- [A cost edit re-averages stock on hand and leaves used units at their cost](https://tms.shopview.com/cases/10007659)

### Receive when a packing slip comes before the vendor invoice

- [With Require Receiving on, Finance waits for the receipt](https://tms.shopview.com/cases/10007592)
