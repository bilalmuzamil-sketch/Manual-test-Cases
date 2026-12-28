# PO and Receiving: changes from Ammar's 31 answers (28 December, 21:17 UTC) and his PRD comment (22:05 UTC)

Nothing here is in TMS yet. In total: **29 tests to change, 123 new, none removed**. Links open the test as it is today, and the title shown is the one it would have after the change.

## Tests to change (29)

**A part that was never ordered no longer shows on Auth To Order after the invoice, so the part this test needs there must have come off its PO.**

- [Part number locks once the work order is invoiced](https://tms.shopview.com/cases/10007315)

**The second PO can now be made in the new build, so nothing has to be prepared on staging before the feature is deployed.**

- [A part ordered on the work order goes on the job's most recent PO](https://tms.shopview.com/cases/10007431)
- [A second vendor's part goes on the job's most recent PO](https://tms.shopview.com/cases/10007789)

**The test never checked "Receive" on this page, which must be missing while the PO reads "Fulfilled" and come back with the new part.**

- [A stock PO emptied after a full credit is listed again once a part is added](https://tms.shopview.com/cases/10008567)

**The test never checked which buttons an open job's empty PO shows while it reads "Fulfilled".**

- [Deleting a fully credited part from its job takes the empty PO off the lists](https://tms.shopview.com/cases/10008569)

**Clicking "Order" with a typed quantity that is not saved now asks a question first, so the old steps no longer fit.**

- [Ordering fewer than needed asks to save, then leaves the rest to order](https://tms.shopview.com/cases/10006657)

**With an unsaved quantity, "Order" now asks a question before it tries to order, so the quantity is saved first.**

- [A failed Order saves nothing and keeps the ticks and entries](https://tms.shopview.com/cases/10006721)

**With an unsaved quantity, "Order" now asks a question first, so the quantity is saved before the teammate's change.**

- [Order on a part a teammate changed offers Refresh and keeps the entries](https://tms.shopview.com/cases/10008109)

**The setup orders 2 of 3 hoses, and "Order" now asks a question while the typed quantity is not saved.**

- [The rest left on Auth To Order after a smaller order still blocks completion](https://tms.shopview.com/cases/10007784)
- [Changing the part still to order leaves the ordered part's PO alone](https://tms.shopview.com/cases/10008186)

**The test never looked at the PO or the vendor copy, where the whole line must now stand under the first vendor.**

- [Giving the rest back to the first vendor on Receive moves the whole line](https://tms.shopview.com/cases/10008459)

**The question before saving has its own text when every part is for a job that already has a placed PO.**

- [New PO saved as a Draft for a job with a PO goes on that PO](https://tms.shopview.com/cases/10008439)

**The message now also tells staff what to do when more of a part already on that invoice arrived.**

- [A paid vendor invoice number cannot take more parts](https://tms.shopview.com/cases/10007188)
- [A closed-period vendor invoice number cannot take more parts](https://tms.shopview.com/cases/10007189)
- [Bulk receive page refuses a number that cannot take more parts](https://tms.shopview.com/cases/10007190)
- [A paid vendor invoice number disables Receive Parts with its tooltip](https://tms.shopview.com/cases/10006945)
- [Quick Receive names a paid vendor invoice that can't take more parts](https://tms.shopview.com/cases/10008264)
- [A matching receipt is blocked when no pre-release invoice can take it](https://tms.shopview.com/cases/10007081)

**The page has a box to type a missing part number, and no test typed one there.**

- [The bulk receive page waits for a part number on every ticked part](https://tms.shopview.com/cases/10008449)

**The page now opens with the cost from the first correction, so the second additional invoice is only the new difference.**

- [A second correction suggests the next number](https://tms.shopview.com/cases/10007259)

**The row also has labor, and that part of the profit is known, so it must stay visible.**

- [Sales By Customer shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008348)
- [Sales By Representative shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008349)
- [Service Advisor Analysis shows Cost Pending for a missing part cost](https://tms.shopview.com/cases/10008347)

**Choosing the filter now fills in 2 at $10.00, so a credit of $5.00 no longer comes out by typing one amount.**

- [A vendor credit and its vendor invoice each show the other](https://tms.shopview.com/cases/10007006)

**Choosing the filter now fills in 2 at $10.00 ($20.00), so staff lower the quantity to 1 for a $10.00 credit.**

- [A credit on a paid vendor invoice stays unapplied on Returns Credits](https://tms.shopview.com/cases/10007010)

**Parts that already have a return can no longer be credited from the vendor invoice, so the test now receives the credit on the Returns page and checks that stock drops only once.**

- [The credit received for a return does not take the parts off stock again](https://tms.shopview.com/cases/10007009)

**A credit made with Create Credit takes the credited part off stock, so 1 filter is left, not 2.**

- [Delete is refused with an alert when someone else has just made a credit](https://tms.shopview.com/cases/10008313)

**A part credited with Create Credit counts as sent back at its billed cost, so the setup must say that and not describe a $5.00 price credit.**

- [Not A Separate is blocked by a credit made without a return](https://tms.shopview.com/cases/10008533)

**Staff also take the freight and the charge off themselves, so the steps now do that before the credit is checked at $230.00.**

- [Wrong vendor on a paid invoice is fixed with a full credit](https://tms.shopview.com/cases/10007272)

## New tests (123)

### Which PO a new part goes on when a job has several (5)

- New PO for a job with two POs puts the part on its newest PO
- A part ordered on Tasks goes on the job's most recent PO
- Add Part on a job's older PO keeps the part on that PO
- After a split, a new part goes on the new job's own PO
- An open job with two POs keeps both after the release *(needs a work order prepared by engineering on staging before the release there)*

### Ordering a part after its job is invoiced (3)

- Parts off their PO on a Complete job stay to order after the invoice
- With ordering off, a part off its PO on a Complete job stays on Receive
- After the invoice, a never-ordered part leaves Auth To Order

### Adding another job's part from a PO placed by phone (3)

- Another job's part added on a phoned order is Ordered on that job's PO
- A job with no PO gets one from another job's phoned order
- After Order Details Complete, another job's part is a Draft on its PO

### Add Part and Receive on a PO that reads Fulfilled (4)

- A PO with all parts received or cancelled has no Add Part or Receive
- A wrong core is fixed by adding the right part before removing the wrong
- Removing the last open part of a stock PO first leaves no way to add one
- Add Part is greyed out on an invoiced job's empty Fulfilled PO

### Undoing one of two orders from the same vendor (2)

- A later order from the same vendor can be undone after the first arrived
- A receipt on one order leaves the same vendor's other order undoable

### Clicking Order with a change that is not saved (4)

- Order on the bar asks about every unsaved row, ticked or not
- Ordering with an unsaved new vendor sends the order to that vendor
- Order places nothing while another unsaved row lacks its quantity
- Order places nothing when one unsaved row fails to save

### A smaller quantity saved on Tasks, then Order from the work order (4)

- Order on the work order orders its full quantity, not the one saved on Tasks
- The Complete wizard orders the full quantity, not the one saved on Tasks
- Completing a job orders the full quantity, not the one saved on Tasks
- After 3 of 5 are ordered on Tasks, the work order orders the other 2

### Changing the vendor of a part that has partly arrived (1)

- A part-received part moves to its new vendor with its received units

### The question when a New PO is saved without a vendor (3)

- Adding stock to a New PO brings back the usual save-later text
- A job with no PO on the New PO brings back the usual save-later text
- A job with only a Draft PO gets the usual save-later text

### A late part for a paid or closed vendor invoice (6)

- Deleting the payment lets a part that came later join its vendor invoice
- Deleting a payment opens every vendor invoice it covered again
- A stock part late for a closed-month invoice is cancelled and added by hand
- A job's part late for a closed-month invoice goes on the job from stock
- After the invoice is reversed, a late part can be taken off the job
- After a closed job is reopened, a late part can be taken off it

### Typing an alternate part number (7)

- Stock ordered on a new PO under an alternate number joins the same part
- A part added to a PO under an alternate number joins the same part
- Quick Receive keeps the alternate number on the PO and vendor invoice
- Tasks Add Part to Inventory refuses an alternate number of a stocked part
- New Inventory Part refuses an alternate number of a stocked part
- The inventory import makes no second part from an alternate number
- API: an alternate number on a receipt adds stock to the same part *(needs an API tool, not part of the test run)*

### A duplicate-number hold that clears by itself (8)

- A duplicate hold clears when the other location deletes its invoice
- A duplicate hold clears when the other location corrects its number
- A duplicate hold clears when the other location corrects its vendor
- A duplicate hold stays while a third location still has the number
- When a duplicate hold clears, a missing line cost still holds the invoice
- US QuickBooks: a bill is sent when its duplicate hold clears by itself
- Canada QuickBooks: a bill is sent when its duplicate hold clears by itself
- Accounting Hub: a bill is made when its duplicate hold clears by itself

### Open API: another location's vendor invoice number (2)

- API: a receipt with another location's invoice number is saved and held *(needs an API tool, not part of the test run)*
- API: the same invoice number on different company books is not held *(needs an API tool, not part of the test run)*

### The same number at locations with different book connections (6)

- An unconnected location holds a number used at a QuickBooks location
- An Accounting Hub location holds a number used at an unconnected location
- QuickBooks and Accounting Hub locations do not share invoice numbers
- A QuickBooks location cannot change a number to an unconnected one's
- An unconnected location cannot pick a vendor with the number elsewhere
- A number can be changed to one used on different company books

### A quantity received too high, then corrected (6)

- Correcting 5 received to the 4 ordered takes the extra off the job
- Correcting a paid invoice from 5 to 4 takes the extra off the job
- Correcting 5 received to 3 keeps the 4 ordered on the job
- Deleting an invoice with one too many puts only the ordered 4 on Receive
- On an invoiced job, correcting 5 to 4 leaves the job as invoiced
- On an invoiced job, deleting the invoice puts only the 4 ordered on Receive

### The message for a vendor invoice that can't take more parts (1)

- Staff without See Financial Data get the same message on a paid number

### Typing a missing part number on the bulk receive page (2)

- A job part's number typed on the bulk receive page is saved on the job
- A part sale number typed on the bulk receive page is saved on the sale

### A ticked part with quantity 0 on the bulk receive page (3)

- The bulk receive page refuses a ticked part with quantity 0 or empty
- A quantity of 0 on one PO blocks Receive Selected, not the other PO
- A quantity of 0 blocks both POs that share one invoice number

### A lower price on a vendor invoice (2)

- A lower price on a paid invoice saves a credit and moves no stock
- Create Credit takes a part that went back without a return off stock

### A cost corrected after the job is invoiced (4)

- A cost corrected after invoicing changes the job's profit in the reports
- A cost corrected on a paid part sale changes its cost and profit
- In a closed period the invoiced job's cost waits for Confirm Correction
- A cost corrected on a closed Internal work order changes its cost

### What Create Return and Create Credit fill in (7)

- Create Return fills in the billed cost and what is left on the line
- Create Credit fills in the billed cost and what is left on the line
- Parts already returned or credited can't be returned or credited again
- After a correction, returns and credits use the corrected figures
- The same part on two lines can be returned from both lines at once
- A core row fills in its billed core charge, quantity and tax on a credit
- Create Credit from Returns still starts with quantity 1 and the Avg Cost

### Tax on a credit (3)

- A freight credit alone fills in no tax and moves no stock
- Only parts add tax on a credit that also has freight and a charge
- A credit for the rest of a vendor discount fills in no tax

### A vendor invoice with an additional invoice (4)

- Delete is not offered on a vendor invoice with an additional invoice
- An invoice with an additional invoice is cleared with Edit Vendor Invoice
- A $0.00 payment settles an unpaid additional invoice and its credit
- The credit stays open when the additional invoice was already paid

### A second correction on a paid vendor invoice (2)

- A second correction starts from the corrected figures
- A second correction takes only one more part off the job

### Lowering Qty Received below what was sent back (6)

- Qty Received can't go below what Create Return already sent back
- Qty Received can't go below what Create Credit already sent back
- Qty Received can't go below what was returned from the work order
- A credit for freight or a charge does not limit Qty Received
- After Cancel Return, Qty Received can be set to 0
- A wrong vendor is fixed when 1 part on the paid invoice is already credited

### Fixed Line Total shares after invoicing (3)

- After invoicing, a corrected cost leaves the Fixed Line Total shares
- After invoicing, a missing cost leaves the Fixed Line Total shares
- After the invoice is reversed, Fixed Line Total shares follow the costs

### A credit that cannot be sent to Accounting Hub (7)

- A vendor credit Accounting Hub did not get shows it on Returns Credits *(needs a developer to break the Accounting Hub connection)*
- Retry on a vendor credit sends it to Accounting Hub once *(needs a developer to break the Accounting Hub connection)*
- Without See Financial Data a credit that was not sent has no Retry *(needs a developer to break the Accounting Hub connection)*
- Without purchasing Create & Edit a credit not sent has no Retry *(needs a developer to break the Accounting Hub connection)*
- A credit from a return that Accounting Hub did not get shows Retry *(needs a developer to break the Accounting Hub connection)*
- An additional invoice Accounting Hub did not get shows it on its own row *(needs a developer to break the Accounting Hub connection)*
- An applied credit still shows that Accounting Hub did not get it *(needs a developer to break the Accounting Hub connection)*

### The blue message for a tax-only change (4)

- US QuickBooks: the blue message for a tax-only change names no QuickBooks
- US QuickBooks: any other change brings back the full blue message
- Canada QuickBooks: a tax-only change keeps the full blue message
- Accounting Hub: a tax-only change keeps the full blue message

### Report rows with a known and a missing cost (7)

- Sales By Customer shows the known margin beside Cost Pending
- Sales By Representative shows the known margin beside Cost Pending
- Sales By Tier shows the known margin beside Cost Pending
- Sales By Category shows the known margin beside Cost Pending
- Service Advisor Analysis shows the known margin beside Cost Pending
- Sales shows the known margin beside Cost Pending
- Internal Work Orders shows the known parts cost beside Cost Pending

### What shows while a vendor invoice is being sent (1)

- While a vendor invoice is being sent it shows Syncing… and no Retry

### A Draft line saved with a smaller quantity, then Order from the work order (1)

- A Draft line saved with 3 still gives 5 ordered from the work order

### A location with no connection and two different company books (1)

- An unconnected location is checked against two different company books

### Switching location with an unsaved edit on Tasks (1)

- Switching location with an unsaved edit shows the browser's own warning
