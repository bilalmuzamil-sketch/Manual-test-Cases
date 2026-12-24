# PO and Receiving: tests to change, add and remove (24 December 2026)

Nothing here is in TMS yet. 268 tests to change, 91 to add, 1 to remove.

## 1. Tests that can run now (47)

They were on hold, most of them waiting for Ammar. His answers, the requirements or the tech plan now give the result, or a way to do the step by hand was found.

| Test | Title | What changes |
|---|---|---|
| [C10006707](https://tms.shopview.com/cases/10006707) | On staging, the blue New pill beside Tasks ends for everyone at one time | Released: Ammar answered when the pill ends, so the test now has two visits with a firm result each, chosen so that the exact end hour does not matter. |
| [C10006600](https://tms.shopview.com/cases/10006600) | Parts could not be loaded shows Try Again and keeps the parts on screen | Released: the loading failure is made by switching the network off and changing the search, and the test now has its own parts to look at. |
| [C10006647](https://tms.shopview.com/cases/10006647) | A failed row save shows Couldn’t save and keeps the typed price | Released: the failure is made by switching the network off, as the other failure tests of this suite already do. |
| [C10006648](https://tms.shopview.com/cases/10006648) | When one of three ticked rows cannot be saved, the bar Save saves none | Released: a teammate deletes one of the three ticked parts, so exactly one row cannot be saved and the all-or-none rule can be seen by hand. |
| [C10006675](https://tms.shopview.com/cases/10006675) | Save Changes with one row failing saves the others and stays on Tasks | Released and corrected: the good rows are saved, only the failed row stays unsaved, and staff stay on Tasks; the second user makes one row fail. |
| [C10006721](https://tms.shopview.com/cases/10006721) | A failed Order saves nothing and keeps the ticks and entries | Released: the failure is made by switching the network off; a check that Try Again made one order only is added. |
| [C10006690](https://tms.shopview.com/cases/10006690) | Add Part does not offer Inventory to staff who cannot add stock orders | Released for the Destination list, which the plan describes; the "+ Add Part" link under a vendor group stays with Ammar in question 8 and is no longer in this test. |
| [C10006720](https://tms.shopview.com/cases/10006720) | An Inventory part a teammate just ordered is not ordered again | Released: the PRD says any ticked part and the plan checks every selected part, so Inventory parts are covered; question 13 stays for Ammar to confirm. |
| [C10006724](https://tms.shopview.com/cases/10006724) | Saving a row a teammate changed offers Refresh and keeps the typed cost | Released: the plan checks for a change when staff save, so Refresh is expected at Save; question 14 stays for Ammar to confirm the place. |
| [C10006736](https://tms.shopview.com/cases/10006736) | Add Part on a PO does not offer an invoiced work order as destination | Released: the PRD and the plan both offer only open jobs in Destination, so an invoiced one is not in the list. |
| [C10006783](https://tms.shopview.com/cases/10006783) | New PO saved with a work-order line takes the work order's PO number | Released: Ammar confirmed that a job's part on New PO goes on that job's own PO; a check that no second PO was made is added. |
| [C10006871](https://tms.shopview.com/cases/10006871) | Cancelling more than is still to come is refused after a teammate receives | Released: the plan refuses a cancel that is larger than what is still to come; question 29 part (iii) stays for Ammar to confirm. |
| [C10006928](https://tms.shopview.com/cases/10006928) | Receive on a Purchase Orders row opens the receive window | Released: the plan treats the list row like PO detail. Question 30 stays on the page for Ammar to confirm. |
| [C10006969](https://tms.shopview.com/cases/10006969) | Receivers without See Financial Data save quantities with no amounts shown | Released by taking Order parts out of the role: Vendor and order management › Create & Edit alone can receive a job line, so the role can be made whatever question 116 answers. The second user also gets Work orders › View to open the work order. |
| [C10007028](https://tms.shopview.com/cases/10007028) | Receiving a part at a higher cost keeps the line's margin | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007030](https://tms.shopview.com/cases/10007030) | New sell price is rounded to the cent with half a cent rounding up | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007031](https://tms.shopview.com/cases/10007031) | A manually overridden price reprices when the cost changes | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007032](https://tms.shopview.com/cases/10007032) | A part with a Fixed Sell Price keeps its price on a work order | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007033](https://tms.shopview.com/cases/10007033) | On a Fixed Line Total line only the cost changes at receipt | The part price no longer changes on a Fixed Line Total line: only the cost does. The test is released. |
| [C10007034](https://tms.shopview.com/cases/10007034) | On a Fixed Labor line the line total changes with the part price | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007035](https://tms.shopview.com/cases/10007035) | A line received twice at two costs takes the latest price for all | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007036](https://tms.shopview.com/cases/10007036) | A part with no price gets the matrix price without its freight share | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007038](https://tms.shopview.com/cases/10007038) | A blank price on an estimate draft is suggested from the matrix | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007039](https://tms.shopview.com/cases/10007039) | A mistyped cost reprices and the price fix is in the history | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007048](https://tms.shopview.com/cases/10007048) | A missing cost entered later re-averages with the older stock | The expected average is now a number: $8.80. The test is released. |
| [C10007057](https://tms.shopview.com/cases/10007057) | On an invoiced work order a part with no price gets the matrix price | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007061](https://tms.shopview.com/cases/10007061) | An internal work order keeps its price when a part is received | Released from hold. The title named No Charge work orders too, which this test never checked: a new test covers them. |
| [C10007063](https://tms.shopview.com/cases/10007063) | A no-charge line's freight share is not charged to the customer | Released from hold: the plan states that a no-charge line gets no customer freight share. |
| [C10007087](https://tms.shopview.com/cases/10007087) | A Quick Receive line saved with no cost is priced by its first cost | Released from hold: the plan states the same rule as the PRD, and the customer stays on the Default tier so the amounts are the same whichever release comes first. |
| [C10007101](https://tms.shopview.com/cases/10007101) | $20.00 split across three lines leaves the first line a cent lower | The three shares are now numbers: $6.66, $6.67 and $6.67. The test is released. |
| [C10007103](https://tms.shopview.com/cases/10007103) | $1.00 split across six lines puts the whole difference on the first | The six shares are now numbers: $0.15 on the first line and $0.17 on the other five. The test is released. |
| [C10007127](https://tms.shopview.com/cases/10007127) | A saved carrier invoice stays when the parts receipt is cancelled | The last step now says what stays: the carrier invoice at $31.50, and no parts invoice. The test is released. |
| [C10007157](https://tms.shopview.com/cases/10007157) | A part sale's total includes the Freight line and its tax | The total is now a number, $64.80, with the Freight line taxed as it is by default. The test is released. |
| [C10007183](https://tms.shopview.com/cases/10007183) | Adding to a vendor invoice keeps its saved invoice date | Released from hold: the plan keeps the saved invoice date, as this test expects. Whether staff are also told is still question 59. A step now opens the group. |
| [C10007191](https://tms.shopview.com/cases/10007191) | Changing a saved vendor invoice number to an existing one is refused | Released from hold: both sources refuse the change. The words of the message are still question 60, so the test does not name them. It now ends on the list, where both invoices show unchanged. |
| [C10007267](https://tms.shopview.com/cases/10007267) | Description change on a paid invoice saves in place | Released from hold: the description is saved in place. Whether the number and date can change on a paid invoice is still question 66. |
| [C10007268](https://tms.shopview.com/cases/10007268) | A part-number change on a paid invoice saves in place and moves stock | Released from hold. The test now says how it saves (in place, no linked document) and checks the stock of both parts. |
| [C10007303](https://tms.shopview.com/cases/10007303) | Delete on a closed internal work order sends the part back to Receive | Released from hold: the plan builds this case. The setting is now a precondition, and the test also checks that the part is back on Receive. A step now opens the group. |
| [C10007304](https://tms.shopview.com/cases/10007304) | Deleting after the stock was used takes Total Qty below zero | Released from hold: the plan allows the delete and the negative quantity. Whether a warning shows first is still question 62. |
| [C10007406](https://tms.shopview.com/cases/10007406) | Vendor invoice page opened from the list shows its breadcrumbs | Released: the design shows the vendor invoice number in the breadcrumb; question 73 stays with Ammar as a confirmation. |
| [C10007407](https://tms.shopview.com/cases/10007407) | Vendor invoice page opened from Receive Parts shows its breadcrumbs | Released: the design shows the vendor invoice number in the breadcrumb; question 73 stays with Ammar as a confirmation. |
| [C10007788](https://tms.shopview.com/cases/10007788) | A vendor invoice opened from global search shows its breadcrumbs | Released: the design shows the vendor invoice number in the breadcrumb; question 73 stays with Ammar as a confirmation. |
| [C10007447](https://tms.shopview.com/cases/10007447) | Without Order parts, Add Part cannot put a part on the work order | Released: both rights are needed, so the work order is not offered to this user. |
| [C10007448](https://tms.shopview.com/cases/10007448) | Tasks hides every money amount without See Financial Data | Released by taking Order parts out of the role, which the steps do not need. |
| [C10007449](https://tms.shopview.com/cases/10007449) | Receive Parts without See Financial Data records quantities only | Released by taking Order parts out of the role; the save button now has its real name. |
| [C10007473](https://tms.shopview.com/cases/10007473) | Retry on a reused reference sends the bill with a new shortened reference | Released: the result that can be judged (a different reference of at most 21 characters, one new bill) is stated by the PRD and the plan; only the exact form of the new reference stays with Ammar as question 81. |
| [C10007663](https://tms.shopview.com/cases/10007663) | Order parts right alone shows Receive on the Purchase Orders list | Released: the plan and its check list say a job buyer receives on the job's PO, which settles the open point; the test now also opens Receive Parts to prove the line can be received. |

## 2. Other tests with a changed result, step or setup (98)

| Test | Title | What changes |
|---|---|---|
| [C10007079](https://tms.shopview.com/cases/10007079) | Continue Receiving adds only to the chosen pre-release vendor invoice | The save button is now called by its own name on this page, Save to Saved Invoice (1). |
| [C10007420](https://tms.shopview.com/cases/10007420) | An authorized part sale's unordered part moves to Receive at release | The part sale must be authorized before the deployment, because only an authorized part sale's parts move to Receive; the staging part sale P2-3107 is still an estimate and has to be authorized. |
| [C10007523](https://tms.shopview.com/cases/10007523) | API: each vendor invoice line returns its own destination | The published field names and a full setup replace "field names not yet published". |
| [C10007524](https://tms.shopview.com/cases/10007524) | API: PO fields return the lowest PO and a new field lists every PO | The published field names and a full setup replace "field names not yet published"; a single-PO invoice is added. |
| [C10007525](https://tms.shopview.com/cases/10007525) | API: a created PO is placed, and receiving a Draft line places it | A full setup replaces the placeholder; the hold now says why it waits: the placed state was moved out of SV-14670 to its own ticket. |
| [C10007526](https://tms.shopview.com/cases/10007526) | API: a second receive call with the same invoice number is refused | The exact refusal and a full setup replace the placeholder. |
| [C10007527](https://tms.shopview.com/cases/10007527) | API: an original source that is not recorded is reported as unavailable | The exact way an unavailable source reads and a full setup replace the placeholder. |
| [C10007528](https://tms.shopview.com/cases/10007528) | API: a reassigned part reads its current job and keeps its original | The published field names and a full setup replace the placeholder. |
| [C10007529](https://tms.shopview.com/cases/10007529) | API: a split line reads each destination and its quantity | The published field names, a full setup and the amounts replace the placeholder. |
| [C10007530](https://tms.shopview.com/cases/10007530) | API: a held vendor invoice is returned with its hold status | The test keeps only the hold status, which waits for its own ticket; "updates report it deleted" is gone because PRD comment Q20 dropped it, and deleted and cancelled invoices have their own new tests. |
| [C10007531](https://tms.shopview.com/cases/10007531) | API: vendor invoice data follows the connected app’s access | A full setup and the exact answer for an invoice outside the app's access replace the placeholder. |
| [C10006627](https://tms.shopview.com/cases/10006627) | Applying a filter keeps the vendor grouping | The old test ticked "Unassigned" for a part the tester had just added; adding a part makes the tester its assignee, so the test now ticks the tester's name. |
| [C10006704](https://tms.shopview.com/cases/10006704) | Headers show in full and Sell Price amounts are centred | The precondition gave the part a description and also said it has none; only the missing description keeps a priced part on the Requested tab, so the contradiction is removed. |
| [C10006814](https://tms.shopview.com/cases/10006814) | Add Part for a two-line work order asks which line and uses the job's own PO | The hose no longer goes on the open inventory PO: it goes on the work order's own PO, which the test now opens and checks. |
| [C10006835](https://tms.shopview.com/cases/10006835) | A user who can receive but not order and a Draft work-order line | Still held on question 24. The user it described could not receive at all; the only role that can receive this line but not order it has Vendor and order management › Create & Edit without Work orders › Order parts. |
| [C10006942](https://tms.shopview.com/cases/10006942) | Receive Parts lets staff fill in a missing inventory part number | The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10006943](https://tms.shopview.com/cases/10006943) | Changing Vendor on Receive moves the parts and the vendor invoice | The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10006946](https://tms.shopview.com/cases/10006946) | Continue Receiving saves to the saved vendor invoice | The hose now sits on the same PO as the first two parts, because Continue Receiving only reaches POs already on the vendor invoice. |
| [C10006951](https://tms.shopview.com/cases/10006951) | From PO detail a receiver with View can set a missing vendor | The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10006959](https://tms.shopview.com/cases/10006959) | A retired part on an order line can still be received | The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10006961](https://tms.shopview.com/cases/10006961) | Receiving more than is on the order asks first and keeps the original quantity | The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10006971](https://tms.shopview.com/cases/10006971) | Money on Receive Parts shows a dollar sign, commas and two decimals | Puts back a check that was lost on 22 December. |
| [C10006988](https://tms.shopview.com/cases/10006988) | Quick Receive destination lists open jobs and asks which line | The role now also has Part sales › Create & Edit, so the part sale is offered. |
| [C10006995](https://tms.shopview.com/cases/10006995) | Double-clicking Receive Parts in Quick Receive saves one receipt | Puts back the "only one purchase order was made" check lost on 22 December, using the top search because a received PO leaves the list. |
| [C10007004](https://tms.shopview.com/cases/10007004) | Without access to Create Return the vendor invoice has no return buttons | Puts back a check that was lost on 22 December. |
| [C10007005](https://tms.shopview.com/cases/10007005) | A return from a vendor invoice leaves that vendor invoice unchanged | Puts back a check that was lost on 22 December. |
| [C10007010](https://tms.shopview.com/cases/10007010) | A credit on a paid vendor invoice stays unapplied on Returns Credits | Puts back a check that was lost on 22 December. |
| [C10007012](https://tms.shopview.com/cases/10007012) | A failed return save shows the Returns page's usual message | Puts back a check that was lost on 22 December. |
| [C10007013](https://tms.shopview.com/cases/10007013) | With only a packing slip the job line completes but the work order waits | Puts back a check that was lost on 22 December. A step now opens the group. |
| [C10007014](https://tms.shopview.com/cases/10007014) | Receive Later shows Awaiting Vendor Invoice and lets the work order go on | Puts back a check that was lost on 22 December. A step now opens the group. |
| [C10007018](https://tms.shopview.com/cases/10007018) | A Complete part sale is invoiced while a vendor part is still on order | Puts back a check that was lost on 22 December. A step now opens the group. |
| [C10007041](https://tms.shopview.com/cases/10007041) | A cost typed on a $0.00 inventory line sets Avg Cost and sell price | The check that the PO reads Partial Delivery is put back. |
| [C10007042](https://tms.shopview.com/cases/10007042) | A filled-in inventory cost can be changed on Receive | The check that the PO reads Partial Delivery is put back. |
| [C10007052](https://tms.shopview.com/cases/10007052) | Double-clicking Receive Parts saves the receipt once | The check that the vendor invoice is saved once is put back. |
| [C10007064](https://tms.shopview.com/cases/10007064) | A paid vendor invoice cost correction re-averages stock left only | The check of the linked invoice and the unchanged original is put back. |
| [C10007065](https://tms.shopview.com/cases/10007065) | A job cost correction keeps the selling price and the invoice | The check of the linked invoice and the unchanged original is put back. |
| [C10007068](https://tms.shopview.com/cases/10007068) | A partly paid vendor invoice is corrected like a paid one | The test ended without checking its own title. The linked invoice and the unchanged original are put back. |
| [C10007069](https://tms.shopview.com/cases/10007069) | A closed-period cost change waits and leaves Avg Cost as it was | The check of the hold reason is put back. The date of a held correction is checked in its own test and is a new question (section 6). |
| [C10007072](https://tms.shopview.com/cases/10007072) | A paid invoice's correction in a month closed in QuickBooks is not held | The vendor invoice is now a paid one, so the change becomes a linked additional invoice, which QuickBooks clients save with no hold. On an unpaid exported invoice the same change is refused. The lost check on the list is put back. |
| [C10007099](https://tms.shopview.com/cases/10007099) | Record Carrier Invoice is hidden on Vendor Invoices without permission | The check that the button is absent is put back, with a vendor invoice on the list to compare with. |
| [C10007104](https://tms.shopview.com/cases/10007104) | Lines added later with Continue Receiving carry no freight share | The save button is now called by its own name on this page, Save to Saved Invoice (1). |
| [C10007113](https://tms.shopview.com/cases/10007113) | Saving a carrier invoice returns to the open receipt intact | The check of both saved invoices is put back. |
| [C10007114](https://tms.shopview.com/cases/10007114) | Cancel in the carrier box keeps the receipt and saves nothing | The check that nothing was saved is put back, with another vendor invoice on the list to compare with. |
| [C10007123](https://tms.shopview.com/cases/10007123) | Double-clicking Receive Parts with freight saves freight once | The check that the vendor invoice is saved once is put back. |
| [C10007154](https://tms.shopview.com/cases/10007154) | The Processing Fee is worked out with the Freight line included | The result is turned round: the only fee set as a percentage of the grand total is the Processing Fee, and it includes Freight. |
| [C10007155](https://tms.shopview.com/cases/10007155) | The portal's card convenience fee is charged on the total with Freight | The test now names the fee it checks, the card convenience fee in the customer portal, and pays there. The amounts stay. |
| [C10007178](https://tms.shopview.com/cases/10007178) | QuickBooks bill number keeps the last 21 characters | The bill number was one character short. The last 21 characters start with J. A step now opens the group. |
| [C10007192](https://tms.shopview.com/cases/10007192) | Continue Receiving brings the second radiator onto the same invoice | The save button is now called by its own name on this page, Save to Saved Invoice (1). |
| [C10007206](https://tms.shopview.com/cases/10007206) | Each location's share works out tax on its own parts | Step 7 was only a full stop. It now says where to look. |
| [C10007236](https://tms.shopview.com/cases/10007236) | A posted vendor invoice that is later held keeps its status | The save button is now called by its own name on this page, Save to Saved Invoice (1). |
| [C10007275](https://tms.shopview.com/cases/10007275) | A cost correction on an invoiced job updates its cost, not its price | The job's cost now follows the correction ($93.00), as the PRD's own example says. Price and customer invoice stay. |
| [C10007786](https://tms.shopview.com/cases/10007786) | Continue Receiving is refused when QuickBooks has closed the invoice date | The save button is now called by its own name on this page, Save to Saved Invoice (1). |
| [C10007433](https://tms.shopview.com/cases/10007433) | Create & Edit user receives a placed inventory PO line | The save button now has its real name. The PO is now opened again with the search, because the PO's last receipt leaves PO detail. |
| [C10007442](https://tms.shopview.com/cases/10007442) | Order parts user receives the radiator but sees inventory filters read-only | The save button now has its real name. |
| [C10007443](https://tms.shopview.com/cases/10007443) | Part sales user receives a part-sale line but not an inventory line | The save button now has its real name. |
| [C10007453](https://tms.shopview.com/cases/10007453) | Opening the Edit Vendor Invoice address without permission shows it read-only | Puts back the check that the vendor invoice did not change, lost on 22 December, with the step that opens it. |
| [C10007460](https://tms.shopview.com/cases/10007460) | Permission removed while Receive is open: nothing is saved | The save button now has its real name. |
| [C10007472](https://tms.shopview.com/cases/10007472) | A shortened reference already used shows in QB Unexported with its reason | The last result now checks the reason and the Retry button that the title promises. |
| [C10007672](https://tms.shopview.com/cases/10007672) | Design: Tasks shows four tabs in order and opens on Requested | Puts back a check that was lost on 22 December. |
| [C10007673](https://tms.shopview.com/cases/10007673) | Design: Auth To Order tab is hidden when ordering is not required | Puts back a check that was lost on 22 December. |
| [C10007674](https://tms.shopview.com/cases/10007674) | Design: Tasks toolbar shows its controls in the right order | Puts back a check that was lost on 22 December. |
| [C10007679](https://tms.shopview.com/cases/10007679) | Design: Tasks column headers are grey, bold and not in capitals | Puts back a check that was lost on 22 December. |
| [C10007680](https://tms.shopview.com/cases/10007680) | Design: A work order group row shows its number, vehicle and count | The sign-in line now names every permission the steps need. |
| [C10007687](https://tms.shopview.com/cases/10007687) | Design: Every Tasks tab fits 1440 and 1536 px with no sideways scroll | Puts back a check that was lost on 22 December. |
| [C10007689](https://tms.shopview.com/cases/10007689) | Design: Long names keep the Drafts window readable | Puts back a check that was lost on 22 December. |
| [C10007690](https://tms.shopview.com/cases/10007690) | Design: Long vendor names keep the Purchase Orders list readable | Puts back a check that was lost on 22 December. |
| [C10007691](https://tms.shopview.com/cases/10007691) | Design: Assignee chip lists Unassigned first and shows the first choice | Puts back a check that was lost on 22 December. |
| [C10007692](https://tms.shopview.com/cases/10007692) | Design: Group By chip turns blue for Vendor and shows an x on hover | Puts back a check that was lost on 22 December. |
| [C10007693](https://tms.shopview.com/cases/10007693) | Design: The black selection bar counts parts in collapsed groups | The sign-in line now names every permission the steps need. |
| [C10007695](https://tms.shopview.com/cases/10007695) | Design: An edited row shows an amber Unsaved label beside Save | The sign-in line now names every permission the steps need. |
| [C10007696](https://tms.shopview.com/cases/10007696) | Design: A row's Save is greyed out with a tooltip saying what is missing | The sign-in line now names every permission the steps need. |
| [C10007699](https://tms.shopview.com/cases/10007699) | Design: Messages after an action on Tasks show at the bottom right | The sign-in line now names every permission the steps need. |
| [C10007700](https://tms.shopview.com/cases/10007700) | Design: + Add Part link sits under work order groups but not vendor groups | The sign-in line now names every permission the steps need. |
| [C10007701](https://tms.shopview.com/cases/10007701) | Design: The Tasks Add Part row asks for the destination first | The sign-in line now names every permission the steps need. |
| [C10007702](https://tms.shopview.com/cases/10007702) | Design: Drafts button opens a window with Open PO on each row | Puts back a check that was lost on 22 December. |
| [C10007703](https://tms.shopview.com/cases/10007703) | Design: Drafts button is hidden when no purchase order is a draft | Puts back a check that was lost on 22 December. |
| [C10007710](https://tms.shopview.com/cases/10007710) | Design: Quick Receive sits left of Add Part and beside Inventory Search | Puts back a check that was lost on 22 December. The sign-in line now names every permission the steps need. |
| [C10007712](https://tms.shopview.com/cases/10007712) | Design: New PO shows Please add parts to order before a part is added | Puts back a check that was lost on 22 December. |
| [C10007715](https://tms.shopview.com/cases/10007715) | Design: Purchase Orders ⋮ sits right of New PO with Audit Log first | Puts back a check that was lost on 22 December. |
| [C10007717](https://tms.shopview.com/cases/10007717) | Design: Vendor Invoices shows Status pills and its two filters | Puts back a check that was lost on 22 December. |
| [C10007718](https://tms.shopview.com/cases/10007718) | Design: Vendor Invoices shows Note on hover and ⋮ right after the last column | Puts back a check that was lost on 22 December. |
| [C10007719](https://tms.shopview.com/cases/10007719) | Design: A vendor invoice with no line cost shows Needs Export Review | Puts back a check that was lost on 22 December. |
| [C10007721](https://tms.shopview.com/cases/10007721) | Design: Part Numbers window shows Number and Status with Current in green | The permission is now written with the app's own name. |
| [C10007722](https://tms.shopview.com/cases/10007722) | Design: Look up a part at another location shows four columns | The permission is now written with the app's own name. |
| [C10007724](https://tms.shopview.com/cases/10007724) | Design: Undo Placement stays pale until a reason is typed | The sign-in line now names every permission the steps need. |
| [C10007727](https://tms.shopview.com/cases/10007727) | Design: Waiting On Parts shows a blue N Parts Waiting link | The sign-in line now names every permission the steps need. |
| [C10007728](https://tms.shopview.com/cases/10007728) | Design: Parts lists and Quick Receive fit 1440 and 1536 px wide | Puts back a check that was lost on 22 December. The sign-in line now names every permission the steps need. |
| [C10007729](https://tms.shopview.com/cases/10007729) | Design: Page and window titles use the design's sizes and weights | Puts back a check that was lost on 22 December. |
| [C10007733](https://tms.shopview.com/cases/10007733) | Design: Status tooltip names Location shares above the printed total | Puts back a check that was lost on 22 December. |
| [C10007734](https://tms.shopview.com/cases/10007734) | Design: The Group By chip reads only Group By while Work Order is chosen | Puts back a check that was lost on 22 December. |
| [C10007735](https://tms.shopview.com/cases/10007735) | Design: Leaving Tasks with unsaved lines shows the designed warning | The sign-in line now names every permission the steps need. |
| [C10007746](https://tms.shopview.com/cases/10007746) | Design: Turning a parts switch shows a confirmation line | Adds the confirmation dialog the PO approved. The test still waits on question 103 for the line after the change. |
| [C10007776](https://tms.shopview.com/cases/10007776) | Design: Adding a part to a work order on Tasks says where it went | The sign-in line now names every permission the steps need. |
| [C10007475](https://tms.shopview.com/cases/10007475) | QB Unexported vendor invoice is not a hold and shows on every list view | Puts back a check lost on 22 December. |
| [C10007489](https://tms.shopview.com/cases/10007489) | A shop not connected to QuickBooks never shows a QuickBooks failure | Puts back a check lost on 22 December. |
| [C10007497](https://tms.shopview.com/cases/10007497) | Freight with no Freight account saves the receipt and holds the vendor invoice | Puts back a check lost on 22 December. A step now opens the group. |
| [C10007508](https://tms.shopview.com/cases/10007508) | QuickBooks shop: unmapped vendor charge goes to QB Unexported, Retry once mapped | Puts back a check lost on 22 December. |
| [C10007521](https://tms.shopview.com/cases/10007521) | An Accounting Hub problem never shows as QB Unexported or a new receipt | Puts back a check lost on 22 December. |

## 3. Tests that only get a step to open the group on Tasks (123)

On Tasks the groups start closed, so the part a test needs is hidden until its group is opened. The expected results stay the same.

| Test | Title |
|---|---|
| [C10006895](https://tms.shopview.com/cases/10006895) | Release-day PO: Delete PO keeps the received part, rest goes to Auth To Order |
| [C10007307](https://tms.shopview.com/cases/10007307) | Pre-release vendor invoice takes a new receipt on the latest one |
| [C10007425](https://tms.shopview.com/cases/10007425) | Deleting a release-day PO sends its work-order part back to Auth To Order |
| [C10007426](https://tms.shopview.com/cases/10007426) | Deleting a release-day PO sends its part-sale part back to Auth To Order |
| [C10007427](https://tms.shopview.com/cases/10007427) | Deleting a release-day PO with an inventory line puts nothing on Tasks |
| [C10006779](https://tms.shopview.com/cases/10006779) | A work order with two lines asks which line the part is for |
| [C10006782](https://tms.shopview.com/cases/10006782) | A New PO line for a part sale shows on the part sale and on Tasks |
| [C10006785](https://tms.shopview.com/cases/10006785) | A part sale's PO number is the part sale's number |
| [C10006820](https://tms.shopview.com/cases/10006820) | A later purchase on a part sale goes on its existing PO |
| [C10006825](https://tms.shopview.com/cases/10006825) | With ordering required, approving a line puts its part on Auth To Order |
| [C10006826](https://tms.shopview.com/cases/10006826) | With ordering off, approving a part with no vendor sends it to Receive |
| [C10006827](https://tms.shopview.com/cases/10006827) | With ordering off, authorizing a part sale sends its part to Receive |
| [C10006829](https://tms.shopview.com/cases/10006829) | Order on the work order orders only that part |
| [C10006830](https://tms.shopview.com/cases/10006830) | A part with no vendor can be ordered and gets its vendor in Receive |
| [C10006831](https://tms.shopview.com/cases/10006831) | Completing a line keeps its parts' Order button |
| [C10006833](https://tms.shopview.com/cases/10006833) | Order on Tasks orders only the ticked part and sends it to Receive |
| [C10006858](https://tms.shopview.com/cases/10006858) | Removing an unplaced part from a Draft keeps the job's need |
| [C10006864](https://tms.shopview.com/cases/10006864) | Cancel with the job still needing them makes the rest its own Auth To Order part |
| [C10006865](https://tms.shopview.com/cases/10006865) | Cancel with the tick box cleared lowers the job's quantity |
| [C10006866](https://tms.shopview.com/cases/10006866) | Cancelling the only unit with the box cleared takes the part off the job |
| [C10006867](https://tms.shopview.com/cases/10006867) | On a paid work order the tick box is locked and Order places the rest |
| [C10006869](https://tms.shopview.com/cases/10006869) | Cancel from the Receive tab Status column |
| [C10006870](https://tms.shopview.com/cases/10006870) | A short receipt on an inventory PO asks no delivery status question |
| [C10006873](https://tms.shopview.com/cases/10006873) | Remove Item sends a work-order part back to Auth To Order |
| [C10006874](https://tms.shopview.com/cases/10006874) | With ordering off, a removed part goes back to Receive |
| [C10006875](https://tms.shopview.com/cases/10006875) | Removing a part whose line awaits approval sends it to Requested |
| [C10006880](https://tms.shopview.com/cases/10006880) | On a Complete work order a removed part can be ordered again |
| [C10006889](https://tms.shopview.com/cases/10006889) | Delete PO keeps received lines and returns unreceived job parts |
| [C10006896](https://tms.shopview.com/cases/10006896) | Undo Placement on Tasks returns only the ticked part |
| [C10006897](https://tms.shopview.com/cases/10006897) | Undoing the last placed line puts the vendor order back to Draft |
| [C10006898](https://tms.shopview.com/cases/10006898) | An undone part on a line awaiting approval with a sell price leaves Tasks |
| [C10006899](https://tms.shopview.com/cases/10006899) | An undone part on a line awaiting approval without a price is Requested |
| [C10006900](https://tms.shopview.com/cases/10006900) | With ordering off, an undone part stays on the Receive tab as Draft |
| [C10006901](https://tms.shopview.com/cases/10006901) | An undone inventory part stays Draft and off the Inventory tab when covered |
| [C10006902](https://tms.shopview.com/cases/10006902) | An undone inventory part below Min shows On draft PO on the Inventory tab |
| [C10006903](https://tms.shopview.com/cases/10006903) | Undo Placement is disabled when the user cannot undo every ticked part |
| [C10006904](https://tms.shopview.com/cases/10006904) | Undo Placement is blocked once the vendor order has received parts |
| [C10006905](https://tms.shopview.com/cases/10006905) | Without Delete permission the blocked tooltip shows its first sentence only |
| [C10006906](https://tms.shopview.com/cases/10006906) | Parts sent to Receive on approval show the approval tooltip on Undo |
| [C10006907](https://tms.shopview.com/cases/10006907) | When several reasons apply, Undo shows only the first tooltip |
| [C10006908](https://tms.shopview.com/cases/10006908) | A failed Undo Placement on Tasks keeps the part placed |
| [C10006912](https://tms.shopview.com/cases/10006912) | Double-clicking Cancel in the confirmation cancels once |
| [C10006913](https://tms.shopview.com/cases/10006913) | A PO with one vendor order still waiting is not Fulfilled |
| [C10006918](https://tms.shopview.com/cases/10006918) | A part with no vendor is received under the vendor chosen on Receive |
| [C10006919](https://tms.shopview.com/cases/10006919) | Receive on Tasks opens with only the ticked parts ticked and listed first |
| [C10006920](https://tms.shopview.com/cases/10006920) | Receive Parts saves only the ticked parts, once, when double-clicked |
| [C10006921](https://tms.shopview.com/cases/10006921) | One invoice date, defaulting to today, is saved for two POs |
| [C10006922](https://tms.shopview.com/cases/10006922) | An invoice date in a closed accounting period saves nothing |
| [C10006924](https://tms.shopview.com/cases/10006924) | Saving a receipt from Tasks returns to the same tab, search and grouping |
| [C10006925](https://tms.shopview.com/cases/10006925) | Receipt saved shows no vendor invoice link without vendor invoice access |
| [C10006926](https://tms.shopview.com/cases/10006926) | Receiving fewer than ordered offers Cancel and leaves 1 remaining |
| [C10006927](https://tms.shopview.com/cases/10006927) | Receive Parts keeps the same Tab order from Tasks and from PO detail |
| [C10006938](https://tms.shopview.com/cases/10006938) | Receive Parts shows the standard columns and a destination line |
| [C10006941](https://tms.shopview.com/cases/10006941) | Editing part number and description on Receive updates the PO and job |
| [C10006944](https://tms.shopview.com/cases/10006944) | Receive Parts button counts ticked parts and its tooltip names the first gap |
| [C10006945](https://tms.shopview.com/cases/10006945) | A paid vendor invoice number disables Receive Parts with its tooltip |
| [C10006948](https://tms.shopview.com/cases/10006948) | Ticking a part on Tasks locks other vendors' parts with a tooltip |
| [C10006949](https://tms.shopview.com/cases/10006949) | Without Create & Edit a work order receive cannot set a missing vendor |
| [C10006950](https://tms.shopview.com/cases/10006950) | From Tasks any receiver can set a missing vendor |
| [C10006955](https://tms.shopview.com/cases/10006955) | Receiving puts inventory parts in the default bin once |
| [C10006960](https://tms.shopview.com/cases/10006960) | When the vendor bills fewer than arrived the rest stays to receive |
| [C10006970](https://tms.shopview.com/cases/10006970) | See Financial Data without Create & Edit shows amounts locked |
| [C10006972](https://tms.shopview.com/cases/10006972) | An inventory PO and a work order PO are received on one vendor invoice |
| [C10006973](https://tms.shopview.com/cases/10006973) | A part sale part ordered first is received with a work order part |
| [C10006975](https://tms.shopview.com/cases/10006975) | A receipt that no longer matches its vendor or location asks to resolve |
| [C10006976](https://tms.shopview.com/cases/10006976) | A failed receipt save keeps the entries and Try Again saves once |
| [C10006977](https://tms.shopview.com/cases/10006977) | A change by another user offers Refresh, which keeps entries and saves nothing |
| [C10006978](https://tms.shopview.com/cases/10006978) | Closing Receive Parts while it saves does not lose or double the receipt |
| [C10006982](https://tms.shopview.com/cases/10006982) | Sell shows only on job lines and a changed Sell becomes the part's price |
| [C10006998](https://tms.shopview.com/cases/10006998) | One supplier line for a work order and stock opens with the split prefilled |
| [C10007015](https://tms.shopview.com/cases/10007015) | After Receive Later the vendor invoice is received once on the same PO |
| [C10007016](https://tms.shopview.com/cases/10007016) | Receive Later is not offered without the Receive later right |
| [C10007017](https://tms.shopview.com/cases/10007017) | With receiving not required a waiting part does not stop completion |
| [C10007019](https://tms.shopview.com/cases/10007019) | With ordering off a part sale's vendor part skips Order |
| [C10007174](https://tms.shopview.com/cases/10007174) | Two POs from one vendor save as one vendor invoice |
| [C10007175](https://tms.shopview.com/cases/10007175) | Work order, part sale and inventory POs on one vendor invoice |
| [C10007176](https://tms.shopview.com/cases/10007176) | Vendor invoice number takes 100 characters and refuses the 101st |
| [C10007177](https://tms.shopview.com/cases/10007177) | Same invoice number from two vendors saves as two vendor invoices |
| [C10007180](https://tms.shopview.com/cases/10007180) | Same vendor and number at this location asks to add to it |
| [C10007181](https://tms.shopview.com/cases/10007181) | Cancel on Add to vendor invoice adds nothing |
| [C10007182](https://tms.shopview.com/cases/10007182) | Adding to a vendor invoice adds the typed tax and freight |
| [C10007184](https://tms.shopview.com/cases/10007184) | Duplicate check ignores letter case and surrounding spaces |
| [C10007185](https://tms.shopview.com/cases/10007185) | Add to vendor invoice shows no total without See Financial Data |
| [C10007188](https://tms.shopview.com/cases/10007188) | A paid vendor invoice number cannot take more parts |
| [C10007189](https://tms.shopview.com/cases/10007189) | A closed-period vendor invoice number cannot take more parts |
| [C10007190](https://tms.shopview.com/cases/10007190) | Bulk receive page refuses a number that cannot take more parts |
| [C10007197](https://tms.shopview.com/cases/10007197) | Two users receiving onto one vendor invoice record each quantity once |
| [C10007198](https://tms.shopview.com/cases/10007198) | Double-clicking Add to Vendor Invoice adds the parts once |
| [C10007199](https://tms.shopview.com/cases/10007199) | Tax and vendor charges show as soon as Receive Parts opens |
| [C10007200](https://tms.shopview.com/cases/10007200) | A negative vendor charge works as a discount |
| [C10007201](https://tms.shopview.com/cases/10007201) | A vendor charge saves with no tax |
| [C10007202](https://tms.shopview.com/cases/10007202) | The trash icon removes a vendor charge |
| [C10007203](https://tms.shopview.com/cases/10007203) | Without See Financial Data there is no tax or vendor charge |
| [C10007207](https://tms.shopview.com/cases/10007207) | Freight on one share splits only over that share's lines |
| [C10007224](https://tms.shopview.com/cases/10007224) | Not A Separate Vendor Invoice takes the stock off and restores Avg Cost |
| [C10007227](https://tms.shopview.com/cases/10007227) | A blank cost shows Cost missing and holds the vendor invoice |
| [C10007228](https://tms.shopview.com/cases/10007228) | Typing a cost removes the Cost missing highlight |
| [C10007231](https://tms.shopview.com/cases/10007231) | An unconfirmed $0.00 cost holds the vendor invoice |
| [C10007248](https://tms.shopview.com/cases/10007248) | Different vendors on one work-order PO give separate invoices |
| [C10007249](https://tms.shopview.com/cases/10007249) | Two deliveries on one PO export as two QuickBooks bills |
| [C10007250](https://tms.shopview.com/cases/10007250) | One vendor invoice across two POs is one QuickBooks bill |
| [C10007252](https://tms.shopview.com/cases/10007252) | Paying a vendor invoice does not receive any parts |
| [C10007262](https://tms.shopview.com/cases/10007262) | Lowering a work-order line's quantity sends the rest to Receive |
| [C10007272](https://tms.shopview.com/cases/10007272) | Wrong vendor on a paid invoice is fixed with a full credit |
| [C10007273](https://tms.shopview.com/cases/10007273) | Lines returned by a full credit join the right vendor's order |
| [C10007284](https://tms.shopview.com/cases/10007284) | A date in a closed period cannot be saved |
| [C10007290](https://tms.shopview.com/cases/10007290) | Deleting a vendor invoice returns stock and Avg Cost |
| [C10007296](https://tms.shopview.com/cases/10007296) | Delete on an invoiced job keeps cost and flags Needs Freight Review |
| [C10007297](https://tms.shopview.com/cases/10007297) | Receiving again after delete on an invoiced job takes the new cost |
| [C10007298](https://tms.shopview.com/cases/10007298) | Deleting a Quick Receive invoice takes its parts off |
| [C10007317](https://tms.shopview.com/cases/10007317) | Part number locks on a cancelled line on PO detail |
| [C10007376](https://tms.shopview.com/cases/10007376) | Inventory orders for two vendors go on separate POs |
| [C10007440](https://tms.shopview.com/cases/10007440) | Order parts user cancels the unreceived rest of a work-order part |
| [C10007441](https://tms.shopview.com/cases/10007441) | No Cancel on an inventory line the user cannot receive |
| [C10007445](https://tms.shopview.com/cases/10007445) | Order parts user orders a work-order part and undoes the placement |
| [C10007446](https://tms.shopview.com/cases/10007446) | Without Order parts a work-order part cannot be ordered on Tasks |
| [C10007450](https://tms.shopview.com/cases/10007450) | Freight and carrier invoice need Create & Edit as well as financial access |
| [C10007465](https://tms.shopview.com/cases/10007465) | Receive Later on a work order works with the Receive later permission only |
| [C10007474](https://tms.shopview.com/cases/10007474) | Saving a receipt that cannot go to QuickBooks says so and keeps the receipt |
| [C10007484](https://tms.shopview.com/cases/10007484) | The QuickBooks bill note lists every PO on the vendor invoice |
| [C10007494](https://tms.shopview.com/cases/10007494) | Stock, job, freight and vendor charge lines post to their own accounts |
| [C10007780](https://tms.shopview.com/cases/10007780) | Order (n) on the work order still orders a Requested part |
| [C10007782](https://tms.shopview.com/cases/10007782) | Completing with receiving not required still orders every unordered vendor part |

## 4. Test to remove (1)

[C10006730](https://tms.shopview.com/cases/10006730) A failed Order on PO detail shows the placement message: it repeats [C10006846](https://tms.shopview.com/cases/10006846) A failed Order shows a message and keeps the lines Draft, which checks the same and can be run.

## 5. New tests (91)

TMS numbers come when they are written.

### Hold estimates and confirm actual placement

**Switching Require Ordering Parts off says which parts move to Receive**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Run this when nobody else is testing at the location, because the switch moves their parts too.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - A confirmation titled "Turn off Require Ordering Parts?" opens.
   - It says "Approved work-order parts and authorized part-sale parts that haven't been ordered move to the Receive tab, keeping their quantities. Their Overdue clock starts today."
   - It does not say "Parts already on a work order keep the state they are in."
4. Click "Cancel".
   - The confirmation closes and "Require Ordering Parts" is still on.

**The switch-off confirmation counts only the parts that will move**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings'.
- Use a location where, apart from the records below, no vendor part on a work order or part sale is waiting to be ordered, requested or quoted.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-02 Vendor".
- Have a work order for customer "PR-TP-A-02 Customer" with one approved line holding parts "PR-TP-A-02-HOSE" and "PR-TP-A-02-BELT" (quantity 1, vendor "PR-TP-A-02 Vendor", cost $10.00, sell price $20.00), not ordered.
- Have an authorized part sale for customer "PR-TP-A-02 Buyer" with part "PR-TP-A-02-PADS" (quantity 1, vendor "PR-TP-A-02 Vendor", cost $30.00, sell price $50.00), not ordered.
- Have a second work order for customer "PR-TP-A-02 Waiting" with one line that is not approved, holding "PR-TP-A-02-ROTOR" (description, no sell price, so it is Requested) and "PR-TP-A-02-LAMP" (description, quantity 1, sell price $40.00, so it is Quoted), both from "PR-TP-A-02 Vendor".

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - The confirmation says "3 parts at this location are affected by this requirement today.": "PR-TP-A-02-HOSE", "PR-TP-A-02-BELT" and "PR-TP-A-02-PADS" (2 + 1). The Requested rotor and the Quoted lamp are not counted.
   - It does not say "No record is changed by this switch."
4. Click "Cancel".
   - The confirmation closes and "Require Ordering Parts" is still on.

**Switching Require Ordering Parts on asks with its own confirmation text**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is off.
- Run this when nobody else is testing at the location, because the switch moves their parts too.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn on "Require Ordering Parts".
   - A confirmation titled "Turn on Require Ordering Parts?" opens.
   - It says "Parts already on a work order keep the state they are in."
   - Its count line reads "[number] parts at this location are affected by this requirement today. No record is changed by this switch."
   - It does not mention the Receive tab or the Overdue clock.
4. Click "Cancel".
   - The confirmation closes and "Require Ordering Parts" is still off.

**Switching ordering off later moves approved parts to the Receive tab**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings', 'Vendor and order management → View', 'Work orders → View' and 'Part sales → Create & Edit'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Run this when nobody else is testing at the location, because the switch moves their parts too.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-04 Vendor".
- Have a work order for customer "PR-TP-A-04 Customer" with one approved line holding part "PR-TP-A-04-HOSE" (quantity 3, vendor "PR-TP-A-04 Vendor", cost $10.00, sell price $20.00), not ordered.
- Have an authorized part sale for customer "PR-TP-A-04 Buyer" with part "PR-TP-A-04-PADS" (quantity 2, vendor "PR-TP-A-04 Vendor", cost $30.00, sell price $50.00), not ordered.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - A confirmation titled "Turn off Require Ordering Parts?" opens.
4. Click "Turn off".
   - The confirmation closes and "Require Ordering Parts" is off.
5. Open the Parts page (top menu "Parts").
   - The Parts page opens.
6. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
   - The tabs are "Requested", "Inventory" and "Receive"; there is no "Auth To Order" tab.
7. Click the "Receive" tab.
   - The Receive tab opens.
8. Type "PR-TP-A-04" in Search.
   - The work order group and the part sale group are listed.
9. Click "Expand All".
   - "PR-TP-A-04-HOSE" shows with quantity 3, the quantity it had when it was added.
   - "PR-TP-A-04-PADS" shows with quantity 2, the quantity it had when it was added.

**Switching ordering off leaves Requested and Quoted parts where they are**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings', 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Run this when nobody else is testing at the location, because the switch moves their parts too.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-05 Vendor".
- Have a work order for customer "PR-TP-A-05 Customer" with one approved line holding part "PR-TP-A-05-HOSE" (quantity 1, vendor "PR-TP-A-05 Vendor", cost $10.00, sell price $20.00), not ordered.
- Have a second work order for customer "PR-TP-A-05 Waiting" with one line that is not approved, holding "PR-TP-A-05-ROTOR" (description, quantity 1, no sell price, so it is Requested) and "PR-TP-A-05-LAMP" (description, quantity 1, sell price $40.00, so it is Quoted), both from "PR-TP-A-05 Vendor".

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - A confirmation titled "Turn off Require Ordering Parts?" opens.
4. Click "Turn off".
   - The confirmation closes and "Require Ordering Parts" is off.
5. Open the Parts page (top menu "Parts").
   - The Parts page opens.
6. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
7. Type "PR-TP-A-05" in Search.
   - The "PR-TP-A-05 Waiting" group is listed.
8. Click "Expand All".
   - "PR-TP-A-05-ROTOR" is still on the Requested tab.
9. Click the "Receive" tab.
   - The Receive tab opens.
10. Type "PR-TP-A-05" in Search.
   - The "PR-TP-A-05 Customer" group is listed.
11. Click "Expand All".
   - "PR-TP-A-05-HOSE" is listed; "PR-TP-A-05-ROTOR" and "PR-TP-A-05-LAMP" are not.
12. Open the work order for "PR-TP-A-05 Waiting".
   - The work order opens.
13. Click the "Parts" tab.
   - "PR-TP-A-05-ROTOR" shows Requested and "PR-TP-A-05-LAMP" shows Quoted.

**A part with no vendor moved by the switch shows Vendor Missing on Receive**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings', 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Run this when nobody else is testing at the location, because the switch moves their parts too.
- Every record below is at your active location.
- Have a work order for customer "PR-TP-A-07 Customer" with one approved line holding part "PR-TP-A-07-HOSE" (quantity 2, cost $10.00, sell price $20.00, no vendor), not ordered.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - A confirmation titled "Turn off Require Ordering Parts?" opens.
4. Click "Turn off".
   - The confirmation closes and "Require Ordering Parts" is off.
5. Open the Parts page (top menu "Parts").
   - The Parts page opens.
6. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
7. Click the "Receive" tab.
   - The Receive tab opens.
8. Type "PR-TP-A-07" in Search.
   - The "PR-TP-A-07 Customer" group is listed.
9. Click "Expand All".
   - "PR-TP-A-07-HOSE" is listed with quantity 2 and shows "Vendor Missing".

**Switching ordering off does not record the moved part as ordered by staff**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings', 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Run this when nobody else is testing at the location, because the switch moves their parts too.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-08 Vendor".
- Have a work order for customer "PR-TP-A-08 Customer" with one approved line holding part "PR-TP-A-08-RAD" (quantity 1, vendor "PR-TP-A-08 Vendor"), ordered with its "Order" button, and part "PR-TP-A-08-HOSE" (quantity 1, vendor "PR-TP-A-08 Vendor"), not ordered. Neither is received. Note the work order number.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn off "Require Ordering Parts".
   - A confirmation titled "Turn off Require Ordering Parts?" opens.
4. Click "Turn off".
   - The confirmation closes and "Require Ordering Parts" is off.
5. Open "Purchase Orders".
   - The Purchase Orders list opens.
6. Search for the noted work order number.
   - The work order's PO is listed.
7. Open the PO.
   - It lists "PR-TP-A-08-RAD" and "PR-TP-A-08-HOSE".
8. Open the PO's History.
   - An "Ordered" event is listed for "PR-TP-A-08-RAD"; no "Ordered" event is listed for "PR-TP-A-08-HOSE".

**Switching ordering back on leaves the moved parts on the Receive tab**

Preconditions:

- Sign in as a user whose role has 'Settings → App Settings', 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is off.
- Run this when nobody else is testing at the location, because the switch moves their parts too.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-09 Vendor".
- Have a work order for customer "PR-TP-A-09 Customer" with one approved line holding part "PR-TP-A-09-HOSE" (quantity 3, vendor "PR-TP-A-09 Vendor", cost $10.00, sell price $20.00), which is on the Tasks "Receive" tab and not received.

1. Open "Settings".
   - The Settings page opens.
2. Click "Work Orders".
   - The Work Orders settings page opens.
3. Turn on "Require Ordering Parts".
   - A confirmation titled "Turn on Require Ordering Parts?" opens.
4. Click "Turn on".
   - The confirmation closes and "Require Ordering Parts" is on.
5. Open the Parts page (top menu "Parts").
   - The Parts page opens.
6. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
7. Click the "Receive" tab.
   - The Receive tab opens.
8. Type "PR-TP-A-09" in Search.
   - The "PR-TP-A-09 Customer" group is listed.
9. Click "Expand All".
   - "PR-TP-A-09-HOSE" is still listed with quantity 3.
10. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
11. Type "PR-TP-A-09" in Search.
   - No "PR-TP-A-09 Customer" group is listed, while the Auth To Order tab itself shows.

**Order on an old work order page does not order the part a second time**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-A-23 Vendor".
- Have a work order created for this test for customer "PR-TP-A-23 Customer" with one approved line holding "PR-TP-A-23 Radiator" (quantity 1, vendor "PR-TP-A-23 Vendor") on Auth To Order, and no PO yet.
- Have a second user "PR-TP-A-23 Teammate" with the same permissions, signed in in a second browser. Both browsers show the work order's "Parts" tab.

1. In the second browser, click "Order" in the "PR-TP-A-23 Radiator" row.
   - The row shows "Awaiting".
2. In the first browser, without reloading the page, click "Order" in the "PR-TP-A-23 Radiator" row.
   - No second order is made; the next steps show it.
3. In the first browser, reload the page.
   - The row shows "Awaiting".
4. Open the work order's PO from "Purchase Orders".
   - The PO holds one "PR-TP-A-23 Radiator" line with quantity 1.
5. Open the PO's History.
   - One "Ordered" event is listed for "PR-TP-A-23 Radiator", by "PR-TP-A-23 Teammate".

### Gather and follow parts needs

**Parts moved by switching ordering off are Overdue 10 days after 11 days**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' was on until 11 calendar days before today, was turned off that day and has stayed off. Do this ahead of the test day.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-06 Vendor".
- Have a work order for customer "PR-TP-A-06 Customer" with one line holding part "PR-TP-A-06-HOSE" (quantity 1, vendor "PR-TP-A-06 Vendor", cost $10.00, sell price $20.00), approved 20 calendar days before today, not ordered before the switch and not received.
- Have an authorized part sale for customer "PR-TP-A-06 Buyer" with part "PR-TP-A-06-PADS" (quantity 1, vendor "PR-TP-A-06 Vendor", cost $30.00, sell price $50.00), authorized 20 calendar days before today, not ordered before the switch and not received.
- Count the days in the location's time zone (Settings).
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-A-06" in Search.
   - The work order group and the part sale group are listed.
4. Click "Expand All".
   - "PR-TP-A-06-HOSE" shows "Overdue 10 days", counted from the switch 11 days ago and not from its approval 20 days ago.
   - "PR-TP-A-06-PADS" shows "Overdue 10 days", counted from the same day.

**A work order with 105 matching parts shows all 105 when opened**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-13 Vendor".
- Have a work order for customer "PR-TP-A-13 Customer" with one approved line holding 105 parts, "PR-TP-A-13-A001" to "PR-TP-A-13-A105" (quantity 1, vendor "PR-TP-A-13 Vendor", cost $5.00, sell price $10.00), not ordered.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-TP-A-13" in Search.
   - One group is listed with a count of 105 parts.
4. Expand the work order group.
   - The first parts of the work order show.
5. Scroll down to the last row of the group.
   - Every part from "PR-TP-A-13-A001" to "PR-TP-A-13-A105" is listed, 105 rows, each once, on the same page.

**Typing a new search at once shows only the last search's parts**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-24 Vendor".
- Have a work order for customer "PR-TP-A-24 Alpha" with one approved line holding part "PR-TP-A-24-ALPHA" (quantity 1, vendor "PR-TP-A-24 Vendor", cost $10.00, sell price $20.00), not ordered.
- Have a work order for customer "PR-TP-A-24 Bravo" with one approved line holding part "PR-TP-A-24-BRAVO" (quantity 1, vendor "PR-TP-A-24 Vendor", cost $10.00, sell price $20.00), not ordered.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-TP-A-24-ALPHA" in Search.
   - The list starts to load.
4. Straight away, replace the search with "PR-TP-A-24-BRAVO".
   - Search shows "PR-TP-A-24-BRAVO".
5. Wait 10 seconds.
   - Only the "PR-TP-A-24 Bravo" group is listed; the "PR-TP-A-24 Alpha" group is not.

**Switching location while a tab is loading never shows the old location's parts**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View' and 'Work orders → View'. The user can work at two locations.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- At the first location, have a work order for customer "PR-TP-A-25 North" with one approved line holding part "PR-TP-A-25-NORTH" (quantity 1, cost $10.00, sell price $20.00), not ordered.
- At the second location, have a work order for customer "PR-TP-A-25 South" with one approved line holding part "PR-TP-A-25-SOUTH" (quantity 1, cost $10.00, sell price $20.00), not ordered.
- Make the first location the active location.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The tab starts to load.
3. Straight away, before the list shows, switch the active location to the second location.
   - The second location becomes active.
4. Wait 10 seconds.
   - No part of "PR-TP-A-25 North" is listed on the page.
5. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
6. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
7. Type "PR-TP-A-25" in Search.
   - Only the "PR-TP-A-25 South" group is listed.

### Obtain and share the PO reference

**The Drafts window shows 50 POs on a page and the 51st on the next**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.
- Use a location with no draft POs other than the ones below.
- Every record below is at your active location.
- Have 51 draft POs saved one after another with "New PO", "Save & Close" and "Save as Draft", with no vendor and no parts. Note the number of the first one saved.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
   - The toolbar button reads "Drafts (51)".
2. Click "Drafts (51)".
   - The Drafts window opens, newest PO first, with 50 POs on the page. The noted PO is not among them.
3. Go to the next page of the window.
   - The page lists 1 PO (51 − 50), the noted one.
4. Click "Open PO" on it.
   - The window closes and the noted PO opens over Tasks.

**One New PO for stock and two jobs makes three POs and shows all numbers**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Part sales → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-TP-A-14 Vendor".
- Have a work order created for this test for customer "PR-TP-A-14 Customer", with one approved line and no PO yet. Note its number.
- Have an authorized part sale created for this test for customer "PR-TP-A-14 Buyer", with no PO yet. Note its number.

1. Open "Purchase Orders".
   - The Purchase Orders list opens.
2. Click "New PO".
   - The "New Purchase Order" window opens.
3. Choose "PR-TP-A-14 Vendor" in the Vendor box.
   - The Vendor box shows "PR-TP-A-14 Vendor".
4. In the part line, type "PR-TP-A-14 Filter" in the part number box.
   - The part line shows "PR-TP-A-14 Filter".
5. Type 4 in "Quantity".
   - The part line shows Quantity 4.
6. In the Destination box, choose "Inventory".
   - The Destination box shows "Inventory".
7. Click "Add".
   - "PR-TP-A-14 Filter", quantity 4, moves into the parts table with "Inventory" as its Destination.
8. In the part line, type "PR-TP-A-14 Hose" in the part number box.
   - The part line shows "PR-TP-A-14 Hose".
9. Type 1 in "Quantity".
   - The part line shows Quantity 1.
10. In the Destination box, choose the noted work order.
   - The Destination box shows the work order.
11. Click "Add".
   - "PR-TP-A-14 Hose", quantity 1, moves into the parts table with the work order as its Destination.
12. In the part line, type "PR-TP-A-14 Pads" in the part number box.
   - The part line shows "PR-TP-A-14 Pads".
13. Type 2 in "Quantity".
   - The part line shows Quantity 2.
14. In the Destination box, choose the noted part sale.
   - The Destination box shows the part sale.
15. Click "Add".
   - "PR-TP-A-14 Pads", quantity 2, moves into the parts table with the part sale as its Destination.
16. Click "Save & Close".
   - The message shows three PO numbers: one inventory number starting with "I", the work order's number and the part sale's number.
17. Search "Purchase Orders" for "PR-TP-A-14 Vendor".
   - Three POs are listed, with the three numbers from the message (1 for stock + 2 for the jobs).
18. Open the PO whose number starts with "I".
   - It lists only "PR-TP-A-14 Filter", quantity 4.

**New PO for a work order that already has a PO adds to that PO**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-TP-A-15 Vendor".
- Have a work order created for this test for customer "PR-TP-A-15 Customer" with one approved line holding "PR-TP-A-15 Radiator" (quantity 1, vendor "PR-TP-A-15 Vendor"), ordered and not received, so it already has a PO with its own number. Note the number.

1. Open "Purchase Orders".
   - The Purchase Orders list opens.
2. Click "New PO".
   - The "New Purchase Order" window opens.
3. Choose "PR-TP-A-15 Vendor" in the Vendor box.
   - The Vendor box shows "PR-TP-A-15 Vendor".
4. In the part line, type "PR-TP-A-15 Hose" in the part number box.
   - The part line shows "PR-TP-A-15 Hose".
5. Type 2 in "Quantity".
   - The part line shows Quantity 2.
6. In the Destination box, choose the noted work order.
   - The Destination box shows the work order.
7. Click "Add".
   - "PR-TP-A-15 Hose", quantity 2, moves into the parts table with the work order as its Destination.
8. Click "Save & Close".
   - The message shows the noted number as the PO number.
9. Search "Purchase Orders" for the noted number.
   - One PO is listed.
10. Open the PO.
   - It lists "PR-TP-A-15 Radiator", quantity 1, and "PR-TP-A-15 Hose", quantity 2.

**A reserved Draft with stock keeps its number when a job part is added**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a work order created for this test for customer "PR-TP-A-17 Customer", with one approved line and no PO yet. Note its number.
- Have a Draft PO saved for this test with no vendor and one part, "PR-TP-A-17 Filter" (quantity 4, Destination Inventory). Note its number, which starts with "I".

1. Open the Draft PO from "Purchase Orders".
   - The Draft PO opens with the noted number and "PR-TP-A-17 Filter".
2. Click "Add Part".
   - The add-part row opens.
3. In the Destination box, choose the noted work order.
   - The Destination box shows the work order.
4. Type "PR-TP-A-17 Hose" in the part number box.
   - The row shows "PR-TP-A-17 Hose".
5. Type 1 in "Quantity".
   - The row shows quantity 1.
6. Save the new part.
   - The PO still has its noted number and lists only "PR-TP-A-17 Filter", quantity 4.
7. Open "Purchase Orders".
   - The Purchase Orders list opens.
8. Search for the work order's number.
   - One PO is listed, numbered with the work order's number.
9. Open that PO.
   - It lists "PR-TP-A-17 Hose", quantity 1, and does not list "PR-TP-A-17 Filter".

**New PO does not offer work orders to staff who cannot order for them**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Work orders → View', and does not have 'Work orders → Order parts'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-TP-A-19 Vendor".
- Have an open work order created for this test for customer "PR-TP-A-19 Customer" with one approved line. Note its number.

1. Open "Purchase Orders".
   - The Purchase Orders list opens.
2. Click "New PO".
   - The "New Purchase Order" window opens.
3. Choose "PR-TP-A-19 Vendor" in the Vendor box.
   - The Vendor box shows "PR-TP-A-19 Vendor".
4. Type the noted work order number in the Destination box.
   - "Inventory" shows at the top of the list; the noted work order is not listed.

**New PO does not offer part sales to staff who cannot edit part sales**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'Work orders → Order parts', and does not have 'Part sales → Create & Edit'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-TP-A-20 Vendor".
- Have an open work order created for this test for customer "PR-TP-A-20 Customer" with one approved line. Note its number.
- Have a part sale created for this test for customer "PR-TP-A-20 Buyer", authorized and not invoiced. Note its number.

1. Open "Purchase Orders".
   - The Purchase Orders list opens.
2. Click "New PO".
   - The "New Purchase Order" window opens.
3. Choose "PR-TP-A-20 Vendor" in the Vendor box.
   - The Vendor box shows "PR-TP-A-20 Vendor".
4. Type the noted work order number in the Destination box.
   - The noted work order is listed.
5. Replace it with the noted part sale number.
   - "Inventory" shows at the top of the list; the noted part sale is not listed.

### Order work-order parts and inventory

**Ticks stay when moving between pages of the same Tasks tab**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'Work orders → Order parts'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-11 Vendor".
- Have 51 work orders for customer "PR-TP-A-11 Customer", approved one after another, each with one approved line holding one part, "PR-TP-A-11-P01" to "PR-TP-A-11-P51" in that order (quantity 1, vendor "PR-TP-A-11 Vendor", cost $5.00, sell price $10.00), not ordered.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-TP-A-11" in Search.
   - 50 groups show on the first page, oldest first.
4. Click "Expand All".
   - The parts "PR-TP-A-11-P01" to "PR-TP-A-11-P50" show.
5. Tick "PR-TP-A-11-P01".
   - The bar shows with 1 part selected.
6. Go to the next page.
   - The page shows the last group; the bar still counts 1 part.
7. Click "Expand All".
   - "PR-TP-A-11-P51" shows.
8. Tick "PR-TP-A-11-P51".
   - The bar counts 2 parts.
9. Go back to the first page.
   - The bar still counts 2 parts.
10. Look at the group that holds "PR-TP-A-11-P01".
   - Its checkbox is still ticked.
11. Click the "Receive" tab.
   - The Receive tab opens.
12. Click the "Auth To Order" tab.
   - Nothing is ticked and no bar shows: ticks clear on a tab change.

**Order covers ticked parts on both pages of the tab**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-12 Vendor".
- Have 51 work orders for customer "PR-TP-A-12 Customer", approved one after another, each with one approved line holding one part, "PR-TP-A-12-P01" to "PR-TP-A-12-P51" in that order (quantity 1, vendor "PR-TP-A-12 Vendor", cost $5.00, sell price $10.00), not ordered. Note the work order numbers of "PR-TP-A-12-P01" and "PR-TP-A-12-P51".
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-TP-A-12" in Search.
   - 50 groups show on the first page, oldest first.
4. Click "Expand All".
   - The parts "PR-TP-A-12-P01" to "PR-TP-A-12-P50" show.
5. Tick "PR-TP-A-12-P01".
   - The bar shows with 1 part selected.
6. Go to the next page.
   - The page shows the last group; the bar still counts 1 part.
7. Click "Expand All".
   - "PR-TP-A-12-P51" shows.
8. Tick "PR-TP-A-12-P51".
   - The bar counts 2 parts.
9. Click "Order" on the bar.
   - A message says what was ordered and names two POs, the ones numbered with the two noted work order numbers.
10. Click the "Receive" tab.
   - The Receive tab opens.
11. Type "PR-TP-A-12" in Search.
   - Two work order groups are listed.
12. Click "Expand All".
   - "PR-TP-A-12-P01" and "PR-TP-A-12-P51" show: both were ordered.

**Add Part for a different job goes on that job's own existing PO**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-TP-A-16 Vendor".
- Have a work order created for this test for customer "PR-TP-A-16 First" with one approved line holding "PR-TP-A-16 Radiator" (quantity 1, vendor "PR-TP-A-16 Vendor"), ordered and not received. Note its number.
- Have a second work order created for this test for customer "PR-TP-A-16 Second" with one approved line holding "PR-TP-A-16 Belt" (quantity 1, vendor "PR-TP-A-16 Vendor"), ordered and not received. Note its number.
- Start on the detail page of the PO of the work order for "PR-TP-A-16 First".

1. Click "Add Part".
   - The add-part row opens with Destination "Inventory".
2. In the Destination box, choose the work order for "PR-TP-A-16 Second".
   - The Destination box shows that work order.
3. Type "PR-TP-A-16 Hose" in the part number box.
   - The row shows "PR-TP-A-16 Hose".
4. Type 2 in "Quantity".
   - The row shows quantity 2.
5. Save the new part.
   - The open PO still lists only "PR-TP-A-16 Radiator".
6. Open "Purchase Orders".
   - The Purchase Orders list opens.
7. Search for the number of the work order for "PR-TP-A-16 Second".
   - One PO is listed, numbered with that work order's number.
8. Open that PO.
   - It lists "PR-TP-A-16 Belt", quantity 1, and "PR-TP-A-16 Hose", quantity 2.

**Add Part left on Inventory from a work order's PO** (waits for Ammar)

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-TP-A-18 Vendor".
- Have a work order created for this test for customer "PR-TP-A-18 Customer" with one approved line holding "PR-TP-A-18 Radiator" (quantity 1, vendor "PR-TP-A-18 Vendor"), ordered and not received.
- Start on the work order's PO detail page.

1. Click "Add Part".
   - The add-part row opens with Destination "Inventory".
2. Type "PR-TP-A-18 Filter" in the part number box.
   - The row shows "PR-TP-A-18 Filter".
3. Type 4 in "Quantity".
   - The row shows quantity 4 and Destination "Inventory".
4. Save the new part.
   - "PR-TP-A-18 Filter" goes where the PO decides: on a separate inventory PO, or on this work order PO.

**Staff who only order for jobs can receive but not add a part on the job's PO**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'Work orders → Order parts', and does not have 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-A-21 Vendor".
- Have a work order created for this test for customer "PR-TP-A-21 Customer" with one approved line holding "PR-TP-A-21 Hose" (quantity 2, vendor "PR-TP-A-21 Vendor"), ordered and not received.

1. Open the work order's PO from "Purchase Orders".
   - The PO lists "PR-TP-A-21 Hose".
   - "Add Part" cannot be used: it is not shown, or it is greyed out and does nothing when clicked.
2. Click "Receive".
   - "Receive Parts" opens and "PR-TP-A-21 Hose" can be edited: a number can be typed in its "Qty Received".

**Order names every ticked part that teammates already ordered**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-TP-A-22 Vendor".
- Have a work order for customer "PR-TP-A-22 Customer" with one approved line holding parts "PR-TP-A-22-RAD", "PR-TP-A-22-HOSE" and "PR-TP-A-22-BELT" (quantity 1, vendor "PR-TP-A-22 Vendor", cost $10.00, sell price $20.00), not ordered.
- Have a second user "PR-TP-A-22 Teammate" with the same permissions, signed in in a second browser, on the Tasks "Auth To Order" tab with only "PR-TP-A-22-RAD" and "PR-TP-A-22-HOSE" ticked.
- In the first browser, start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-TP-A-22" in Search.
   - The work order group is listed.
4. Tick the group's checkbox.
   - The bar counts 3 parts.
5. Expand the work order group.
   - All three parts are ticked.
6. In the second browser, click "Order" on the bar.
   - A message says 2 parts were ordered.
7. In the first browser, without reloading the page, click "Order" on the bar.
   - Nothing is ordered.
   - "PR-TP-A-22-RAD" and "PR-TP-A-22-HOSE" are both highlighted, each with its own "was ordered by PR-TP-A-22 Teammate at" message, the time and "Untick it to continue."
   - "PR-TP-A-22-BELT" stays ticked and is not highlighted.

### Correct preparation and resolve actual commitments

**Undo Placement is refused when a teammate received the part meanwhile**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-A-26 Vendor".
- Have a work order created for this test for customer "PR-TP-A-26 Customer" with one approved line holding "PR-TP-A-26 Hose" (quantity 2, vendor "PR-TP-A-26 Vendor"), ordered and not received.
- Have a second user "PR-TP-A-26 Teammate" whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', signed in in a second browser, with "Receive Parts" open on this PO, only "PR-TP-A-26 Hose" ticked, "PR-TP-A-26 INV" typed as the vendor invoice number and 1 in "Qty Received", not saved yet.
- In the first browser, start on "Tasks" on the "Receive" tab.

1. In the first browser, tick "PR-TP-A-26 Hose".
   - The bar shows with "Undo Placement".
2. Click "Undo Placement" in the bar.
   - The dialog lists "PR-TP-A-26 Hose".
3. Type "PR-TP-A-26 Mistake" in "Reason".
   - "Reason" shows the text.
4. Tick "No order was given to the vendor for these parts."
   - The box is ticked.
5. In the second browser, click "Receive Parts (1)".
   - The receipt saves: 1 of 2 received.
6. In the first browser, click "Undo Placement" in the dialog.
   - "The change could not be saved. Your entries are kept." shows with a "Try Again" button.
   - "Reason" still shows "PR-TP-A-26 Mistake".
7. In the first browser, reload the page.
   - Tasks opens again.
8. Click the "Receive" tab.
   - The Receive tab opens.
9. Type "PR-TP-A-26" in Search.
   - The "PR-TP-A-26 Customer" group is listed.
10. Expand the work order group.
   - "PR-TP-A-26 Hose" is still listed, with "1 remaining" (2 − 1) in its Status column.

**Delete PO keeps a part a teammate received while the question was open**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Vendor and order management → Delete'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-TP-A-27 Vendor".
- Have an inventory PO created for this test with vendor "PR-TP-A-27 Vendor" and two lines, "PR-TP-A-27 Filter" (quantity 4, cost $5.00) and "PR-TP-A-27 Wiper" (quantity 2, cost $3.00), ordered and not received. Note its number.
- Have a second user "PR-TP-A-27 Teammate" whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', signed in in a second browser, with "Receive Parts" open on this PO, only "PR-TP-A-27 Filter" ticked, "PR-TP-A-27 INV" typed as the vendor invoice number and 4 in "Qty Received", not saved yet.
- In the first browser, start on the PO's detail page.

1. In the first browser, open the PO's ⋮ menu.
   - The menu shows "Delete PO".
2. Click "Delete PO".
   - The confirmation says 2 unreceived lines will be removed and has "Cancel" and "Delete PO".
3. In the second browser, click "Receive Parts (1)".
   - The receipt saves: 4 of 4 "PR-TP-A-27 Filter" received.
4. In the first browser, click "Delete PO" in the confirmation.
   - No message says the received "PR-TP-A-27 Filter" was removed.
5. Search "Purchase Orders" for the noted number.
   - The PO is still listed.
6. Open the PO.
   - "PR-TP-A-27 Filter" is on it with 4 received.
7. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
8. Search for "PR-TP-A-27 INV".
   - The vendor invoice "PR-TP-A-27 INV" is listed.

**A Draft PO a teammate just ordered cannot be discarded**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Vendor and order management → Delete'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-TP-A-28 Vendor".
- Have a Draft inventory PO created for this test with vendor "PR-TP-A-28 Vendor" and one line "PR-TP-A-28 Filter" (quantity 4, cost $5.00), not ordered.
- Have a second user "PR-TP-A-28 Teammate" whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', signed in in a second browser. Both browsers show the PO's detail page.

1. In the first browser, click "Discard Draft".
   - The dialog opens.
2. Tick "I confirm nothing was actually ordered or received".
   - The box is ticked.
3. In the second browser, click "Order" beside the vendor order's name.
   - "PR-TP-A-28 Filter" shows "Ordered".
4. In the first browser, click "Discard Draft" in the dialog.
   - "The change could not be saved. Your entries are kept." shows with a "Try Again" button.
5. In the first browser, reload the page.
   - The PO still shows, with "PR-TP-A-28 Filter" as "Ordered".

### Receive actual quantities in one flow

**Cancel on the bulk page's more-than-ordered question keeps the entries**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-01 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-01 Napa" holding part "PR-TP-B-01 Filter" (quantity 4, cost $10.00), placed and not received.
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-01 Filter".
   - The bar reads "1 selected".
3. Click "Receive Selected".
   - The bulk receive page opens with "PR-TP-B-01 Filter".
4. Change the quantity of "PR-TP-B-01 Filter" from 4 to 5.
   - The line shows "More than ordered: 4 ordered originally, 0 already received."
5. Type "PR-TP-B-01-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-01-INV".
6. Type today's date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows today's date.
7. Click "Receive This PO (1)".
   - A question asks "Receive more than is on the order?"
8. Click "Cancel".
   - The question closes and the bulk receive page still shows quantity 5 and "PR-TP-B-01-INV".
   - Nothing is saved: the PO is still on the page to receive.
9. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
10. Open the PO that holds "PR-TP-B-01 Filter".
   - PO detail shows "PR-TP-B-01 Filter" with 0 received and 4 remaining.

**Confirming more than ordered on the bulk receive page saves the higher count**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-02 Napa", with tax rate 0%.
- Have an inventory part created for this test, "PR-TP-B-02 Filter", with 0 in stock.
- Have an inventory PO for "PR-TP-B-02 Napa" holding part "PR-TP-B-02 Filter" (quantity 4, cost $10.00), placed and not received.
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-02 Filter".
   - The bar reads "1 selected".
3. Click "Receive Selected".
   - The bulk receive page opens with "PR-TP-B-02 Filter".
4. Change the quantity of "PR-TP-B-02 Filter" from 4 to 5.
   - The line shows "More than ordered: 4 ordered originally, 0 already received."
5. Type "PR-TP-B-02-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-02-INV".
6. Type today's date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows today's date.
7. Click "Receive This PO (1)".
   - A question asks "Receive more than is on the order?"
8. Confirm the quantity in the question.
   - The PO is saved as received.
9. Type "PR-TP-B-02 Filter" in the search box at the top of the page.
   - The search results list a purchase order holding "PR-TP-B-02 Filter".
10. Click the purchase order in the search results.
   - PO detail shows "PR-TP-B-02 Filter" with 5 received and 0 remaining.
11. Click "Parts" in the top menu.
   - The Parts page opens.
12. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
13. Type "PR-TP-B-02-INV" in the search box.
   - One vendor invoice is listed, total $50.00 (5 × $10.00).
14. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
15. Type "PR-TP-B-02 Filter" in "Search".
   - "PR-TP-B-02 Filter" shows 5 in stock (0 + 5).

**Cancel on the more-than-ordered question keeps Receive Parts open**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-03 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-03 Napa" holding part "PR-TP-B-03 Filter" (quantity 3, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-03 Filter".
   - PO detail shows "PR-TP-B-03 Filter" with 3 remaining and 0 received.
3. Click "Receive".
   - The receive window opens with "Qty Received" 3.
4. Change "Qty Received" to 4.
   - The line shows "More than ordered: 3 ordered originally, 0 already received."
5. Type "PR-TP-B-03-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-03-INV".
6. Click "Receive Parts (1)".
   - A question asks "Receive more than is on the order?"
7. Click "Cancel" in the question.
   - The question closes and the receive window still shows "Qty Received" 4 and "PR-TP-B-03-INV".
8. Close the receive window with its "Cancel".
   - PO detail shows "PR-TP-B-03 Filter" with 0 received and 3 remaining: nothing was saved.

**Quick Receive does not offer work orders without the Order parts permission**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Part sales → Create & Edit' and 'See Financial Data', and does not have 'Work orders → Order parts'.
- Have a vendor created for this test, "PR-TP-B-04 Napa".
- Have an open work order with one line and an open part sale created for this test, both for the customer "PR-TP-B-04 Customer".
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Click "+ Add Part".
   - A part line shows with "Destination" reading "Inventory".
4. Type "PR-TP-B-04 Customer" in "Destination".
   - The part sale for "PR-TP-B-04 Customer" is offered.
   - The work order for "PR-TP-B-04 Customer" is not offered.
5. Choose the part sale for "PR-TP-B-04 Customer".
   - "Destination" shows the part sale.

**Quick Receive does not offer part sales without Part sales Create & Edit**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data', and does not have 'Part sales → Create & Edit'.
- Have a vendor created for this test, "PR-TP-B-05 Napa".
- Have an open work order with one line and an open part sale created for this test, both for the customer "PR-TP-B-05 Customer".
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Click "+ Add Part".
   - A part line shows with "Destination" reading "Inventory".
4. Type "PR-TP-B-05 Customer" in "Destination".
   - The work order for "PR-TP-B-05 Customer" is offered.
   - The part sale for "PR-TP-B-05 Customer" is not offered.
5. Choose the work order for "PR-TP-B-05 Customer".
   - "Destination" shows the work order.

**With alternate numbering on, Quick Receive gives the work order PO an A number**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is on.
- Have a vendor created for this test, "PR-TP-B-06 Napa", with tax rate 0%.
- Have an open work order created for this test for customer "PR-TP-B-06 Customer" with one line and no PO. Note its number.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Choose "PR-TP-B-06 Napa" in "Vendor".
   - "Vendor" reads "PR-TP-B-06 Napa".
4. Type "PR-TP-B-06-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-06-INV".
5. Click "+ Add Part".
   - A part line shows with "Destination" reading "Inventory".
6. Type "PR-TP-B-06-PAD" in "Part Number".
   - "Part Number" reads "PR-TP-B-06-PAD".
7. Type "PR-TP-B-06 Brake pad" in "Description".
   - "Description" reads "PR-TP-B-06 Brake pad".
8. Choose the work order for "PR-TP-B-06 Customer" in "Destination".
   - "Destination" shows the noted work order.
9. Type 30.00 in "Cost".
   - "Cost" reads 30.00.
10. Type 45.00 in "Sell Price".
   - "Sell Price" reads 45.00.
11. Type 1 in "Qty".
   - "Total" reads $30.00 (1 × $30.00).
12. Click "Receive Parts".
   - The receipt is saved.
13. Type "PR-TP-B-06-PAD" in the search box at the top of the page.
   - The search results list a purchase order holding "PR-TP-B-06-PAD".
14. Click the purchase order in the search results.
   - The PO page opens with "PR-TP-B-06-PAD" received.
   - The PO number starts with the letter "A", then the location's number as other PO numbers show it, a dash and a sequence number.
   - The PO number is not the work order's number.

**The bulk receive page puts a two-bin part into its default bin**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-07 Napa", with tax rate 0%.
- Have an inventory part created for this test, "PR-TP-B-07 Filter", at this location with default bin "PR-TP-B-07 Bin A" holding 2 units and a second bin "PR-TP-B-07 Bin B" holding 0 units.
- Have an inventory PO for "PR-TP-B-07 Napa" holding "PR-TP-B-07 Filter" (quantity 4, cost $10.00), placed and not received.
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-07 Filter".
   - The bar reads "1 selected".
3. Click "Receive Selected".
   - The bulk receive page opens with "PR-TP-B-07 Filter".
4. Type "PR-TP-B-07-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-07-INV".
5. Type today's date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows today's date.
6. Click "Receive This PO (1)".
   - The PO is saved as received.
7. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
8. Type "PR-TP-B-07 Filter" in "Search".
   - "PR-TP-B-07 Filter" shows 6 units (2 + 4).
   - "PR-TP-B-07 Bin A" holds 6 and "PR-TP-B-07 Bin B" still holds 0.

**The bulk receive page takes a 100-character invoice number, not 101**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-10 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-10 Napa" holding part "PR-TP-B-10 Filter" (quantity 1, cost $10.00), placed and not received.
- Have a 101-character text ready that starts with "PR-TP-B-10", is filled up to 100 characters with the letter A, and ends with the letter B.
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-10 Filter".
   - The bar reads "1 selected".
3. Click "Receive Selected".
   - The bulk receive page opens with "PR-TP-B-10 Filter".
4. Type today's date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows today's date.
5. Paste the 101-character text into "Vendor Invoice #".
   - "Vendor invoice number can be at most 100 characters." shows.
   - The quantity still reads 1.
6. Delete the last character (B) from "Vendor Invoice #".
   - The message goes away.
7. Click "Receive This PO (1)".
   - The PO is saved as received.
8. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
9. Type "PR-TP-B-10" in the search box.
   - One vendor invoice is listed, with the full 100-character number and total $10.00.

**The bulk page groups invoice numbers that differ only in capitals or spaces**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-11 Napa", with tax rate 10%.
- Have two inventory POs for "PR-TP-B-11 Napa", placed and not received: one holding "PR-TP-B-11 Radiator" (quantity 1, cost $100.00) and one holding "PR-TP-B-11 Filter" (quantity 5, cost $10.00).
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-11 Radiator".
   - The bar reads "1 selected".
3. Tick the PO that holds "PR-TP-B-11 Filter".
   - The bar reads "2 selected".
4. Click "Receive Selected".
   - The bulk receive page opens with both POs.
5. Type "PR-TP-B-11-INV" as the invoice number of the PO holding "PR-TP-B-11 Radiator".
   - The invoice number reads "PR-TP-B-11-INV".
6. Type the same number in small letters with a space before and after it, " pr-tp-b-11-inv ", as the invoice number of the PO holding "PR-TP-B-11 Filter".
   - The invoice number shows in small letters.
7. Set the invoice date of the PO holding "PR-TP-B-11 Radiator" to today.
   - It shows today's date and its Tax reads $10.00 (10% of $100.00).
8. Set the invoice date of the PO holding "PR-TP-B-11 Filter" to today.
   - It shows today's date and its Tax reads $5.00 (10% of 5 × $10.00).
9. Click "Receive This PO (1)" on the PO holding "PR-TP-B-11 Radiator".
   - Both POs are saved as received.
10. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
11. Type "PR-TP-B-11-INV" in the search box.
   - Exactly one vendor invoice is listed and it links both POs.
   - Its total is $165.00 ($100.00 + $50.00 + tax $10.00 + $5.00).

**One failed PO on the bulk page does not undo or repeat the saved one**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a second user, "PR-TP-B-12 Second User", with the same role, signed in on another computer or in a private browser window.
- Have two vendors created for this test, "PR-TP-B-12 Napa" and "PR-TP-B-12 Valley", each with tax rate 0%.
- Have two placed inventory POs, not received: one for "PR-TP-B-12 Napa" holding "PR-TP-B-12 Filter" (quantity 1, cost $10.00) and one for "PR-TP-B-12 Valley" holding "PR-TP-B-12 Hose" (quantity 1, cost $15.00).
- Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Tick the PO that holds "PR-TP-B-12 Filter".
   - The bar reads "1 selected".
3. Tick the PO that holds "PR-TP-B-12 Hose".
   - The bar reads "2 selected".
4. Click "Receive Selected".
   - The bulk receive page opens with both POs.
5. Type "PR-TP-B-12-1" as the invoice number of the "PR-TP-B-12 Napa" PO.
   - It reads "PR-TP-B-12-1".
6. Type "PR-TP-B-12-2" as the invoice number of the "PR-TP-B-12 Valley" PO.
   - It reads "PR-TP-B-12-2".
7. Set the invoice date of the "PR-TP-B-12 Napa" PO to today.
   - It shows today's date.
8. Set the invoice date of the "PR-TP-B-12 Valley" PO to today.
   - It shows today's date.
9. As "PR-TP-B-12 Second User", receive "PR-TP-B-12 Hose" on its PO with vendor invoice number "PR-TP-B-12-3".
   - The second user's receipt is saved.
10. In your window, click "Receive Selected" at the bottom of the page.
   - The "PR-TP-B-12 Napa" PO is saved as received.
   - The "PR-TP-B-12 Valley" PO is not saved: its "PR-TP-B-12-2" is still entered and "The receipt could not be saved. Your entries are kept." shows.
11. Click "Receive Selected" at the bottom of the page again, if it can still be clicked.
   - No second receipt is made for the "PR-TP-B-12 Napa" PO.
12. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
13. Type "PR-TP-B-12" in the search box.
   - Exactly two vendor invoices are listed: "PR-TP-B-12-1" with total $10.00 and "PR-TP-B-12-3" with total $15.00. "PR-TP-B-12-2" is not listed.

**Two people receiving the same part at once receive it only once**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'.
- Have a second user, "PR-TP-B-13 Second User", with the same role, signed in on another computer or in a private browser window.
- Have a vendor created for this test, "PR-TP-B-13 Napa", with tax rate 0%.
- Have an inventory part created for this test, "PR-TP-B-13 Filter", with 0 in stock.
- Have an inventory PO for "PR-TP-B-13 Napa" holding "PR-TP-B-13 Filter" (quantity 3, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-13 Filter".
   - PO detail shows "PR-TP-B-13 Filter" with 3 remaining.
3. Click "Receive".
   - The receive window opens with "Qty Received" 3.
4. Type "PR-TP-B-13-1" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-13-1".
5. As "PR-TP-B-13 Second User", open the same PO.
   - The second window shows "PR-TP-B-13 Filter" with 3 remaining.
6. As "PR-TP-B-13 Second User", click "Receive".
   - The receive window opens with "Qty Received" 3.
7. As "PR-TP-B-13 Second User", type "PR-TP-B-13-2" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-13-2".
8. Click "Receive Parts (1)" in both windows as close together as you can.
   - One window saves its receipt.
   - The other window shows "The receipt could not be saved. Your entries are kept.", offers "Refresh" and keeps its invoice number.
9. Click "Refresh" in the window that did not save.
   - It shows that no "PR-TP-B-13 Filter" is left to receive.
10. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
11. Type "PR-TP-B-13" in the search box.
   - Exactly one vendor invoice is listed, "PR-TP-B-13-1" or "PR-TP-B-13-2", total $30.00 (3 × $10.00).
12. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
13. Type "PR-TP-B-13 Filter" in "Search".
   - "PR-TP-B-13 Filter" shows 3 in stock (not 6).

**With one cost missing, Receive Parts totals the costs that are known**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-17 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-17 Napa", placed and not received, holding "PR-TP-B-17 Radiator" (quantity 1, cost $100.00) and "PR-TP-B-17 Hose" (quantity 2, no cost).
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-17 Radiator".
   - PO detail opens.
3. Click "Receive".
   - The empty Cost box of "PR-TP-B-17 Hose" shows "Cost missing" under it.
   - "Total" reads $100.00, the one cost that is known.
4. Type 20.00 in the Cost box of "PR-TP-B-17 Hose".
   - "Cost missing" goes away.
   - "Total" reads $140.00 ($100.00 + 2 × $20.00).

**Raising a split supplier line above its total asks before saving** (waits for Ammar)

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-18 Napa", with tax rate 0%.
- Have one supplier line of 10 "PR-TP-B-18 Filter" from "PR-TP-B-18 Napa" matched 6 to a work order and 4 to Inventory, set up the way the product owner describes.
- Start on the Parts page (top menu "Parts").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-B-18" in Search.
   - The group that holds "PR-TP-B-18 Filter" is listed.
4. Open the group with its arrow.
   - "PR-TP-B-18 Filter" shows.
5. Tick "PR-TP-B-18 Filter".
   - "PR-TP-B-18 Filter" is ticked.
6. Click "Receive".
   - The split is prefilled: 6 to the work order and 4 to Inventory.
7. Change the work order's 6 to 5.
   - The split reads 5 and 4.
8. Change Inventory's 4 to 6.
   - The split reads 5 and 6 (11 in total) and the line shows "More than ordered: 10 ordered originally, 0 already received."
9. Type "PR-TP-B-18-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-18-INV".
10. Click the "Receive Parts" button.
   - A question asks "Receive more than is on the order?"

### Keep one vendor invoice across POs

**Receive Parts refuses a discount that takes the vendor invoice below $0.00**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-08 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-08 Napa" holding part "PR-TP-B-08 Filter" (quantity 1, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-08 Filter".
   - PO detail opens.
3. Click "Receive".
   - The receive window opens with "Subtotal" $10.00.
4. Type "PR-TP-B-08-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-08-INV".
5. Click "+ Vendor charge".
   - A charge row appears.
6. Type "PR-TP-B-08 Discount" as the charge's name.
   - The name reads "PR-TP-B-08 Discount".
7. Type -10.01 as the charge's amount.
   - The amount reads -$10.01.
8. Click "Receive Parts (1)".
   - "A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved." shows under the discount.
   - The receive window stays open with "PR-TP-B-08-INV" and the discount still entered.
9. Click "Cancel" in the receive window.
   - PO detail shows "PR-TP-B-08 Filter" with 0 received and 1 remaining: nothing was saved.

**A discount that brings the vendor invoice to exactly $0.00 saves**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-09 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-09 Napa" holding part "PR-TP-B-09 Filter" (quantity 1, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-09 Filter".
   - PO detail opens.
3. Click "Receive".
   - The receive window opens with "Subtotal" $10.00.
4. Type "PR-TP-B-09-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-09-INV".
5. Click "+ Vendor charge".
   - A charge row appears.
6. Type "PR-TP-B-09 Discount" as the charge's name.
   - The name reads "PR-TP-B-09 Discount".
7. Type -10.00 as the charge's amount.
   - The amount reads -$10.00.
   - "Total" reads $0.00 ($10.00 − $10.00).
8. Click "Receive Parts (1)".
   - The receipt is saved.
9. Click "Parts" in the top menu.
   - The Parts page opens.
10. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
11. Open vendor invoice "PR-TP-B-09-INV".
   - It shows Subtotal $10.00, "PR-TP-B-09 Discount" -$10.00 and Total $0.00.

**Edit Vendor Invoice refuses a discount that goes below $0.00**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-08 Vendor", with no default tax.
- Have vendor invoice "PR-TP-C-08-INV" from "PR-TP-C-08 Vendor" for 1 part "PR-TP-C-08 Filter" at $10.00, unpaid.

1. Open vendor invoice "PR-TP-C-08-INV" from "Vendor Invoices".
   - The vendor invoice page opens with Total $10.00.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Click "+ Vendor charge".
   - A charge row appears.
4. Type "PR-TP-C-08 Discount" as the charge's name.
   - The name shows "PR-TP-C-08 Discount".
5. Type -10.01 as the charge's amount.
   - The amount shows -$10.01.
6. Click "Save Vendor Invoice".
   - "A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved." shows under the discount.
   - The page stays in the form with the discount still entered.
7. Click "Cancel".
   - The form closes. Total still reads $10.00 and no discount is listed.

**Edit Vendor Invoice saves a discount that brings the total to $0.00**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-09 Vendor", with no default tax.
- Have vendor invoice "PR-TP-C-09-INV" from "PR-TP-C-09 Vendor" for 1 part "PR-TP-C-09 Filter" at $10.00, unpaid.

1. Open vendor invoice "PR-TP-C-09-INV" from "Vendor Invoices".
   - The vendor invoice page opens with Total $10.00.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Click "+ Vendor charge".
   - A charge row appears.
4. Type "PR-TP-C-09 Discount" as the charge's name.
   - The name shows "PR-TP-C-09 Discount".
5. Type -10.00 as the charge's amount.
   - The amount shows -$10.00.
6. Click "Save Vendor Invoice".
   - "Vendor Invoice PR-TP-C-09-INV saved." shows.
7. Open vendor invoice "PR-TP-C-09-INV" again from "Vendor Invoices".
   - Subtotal reads $10.00, "PR-TP-C-09 Discount" reads -$10.00 and Total reads $0.00 ($10.00 − $10.00).

**Raising Qty Received on a paid invoice adds the stock and an -A1 invoice**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-10 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-10 Filter", with In Stock 0.
- Have a placed inventory purchase order to "PR-TP-C-10 Vendor" for 10 "PR-TP-C-10 Filter" at $20.00, with 6 received on vendor invoice "PR-TP-C-10-INV" ($120.00), paid in full (In Stock now 6).

1. Open vendor invoice "PR-TP-C-10-INV" from "Vendor Invoices".
   - The vendor invoice reads Paid, $120.00 (6 × $20.00).
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change "Qty Received" to 8.
   - Total reads $160.00 (8 × $20.00).
   - "Additional Invoice Number" shows "PR-TP-C-10-INV-A1".
4. Click "Save Correction".
   - "Correction PR-TP-C-10-INV-A1 saved." shows.
5. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
6. Search "PR-TP-C-10-INV".
   - "PR-TP-C-10-INV" still reads Paid, $120.00.
   - "PR-TP-C-10-INV-A1" is its own row, Unpaid, $40.00 (2 × $20.00).
7. Open the "PR-TP-C-10 Filter" part.
   - In Stock reads 8 (6 + 2).
8. Open "Tasks".
   - Tasks opens.
9. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
10. Open the group that holds this test's part, with the group's arrow.
   - The "PR-TP-C-10 Filter" row shows "2 remaining" (10 ordered − 8 received).

**A raised quantity in a closed period moves nothing before it is confirmed**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-TP-C-11 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-11 Filter", with In Stock 0.
- Have a placed inventory purchase order to "PR-TP-C-11 Vendor" for 10 "PR-TP-C-11 Filter" at $20.00, with 6 received on vendor invoice "PR-TP-C-11-INV" ($120.00), unpaid and dated in a month closed in Accounting Hub (In Stock now 6).

1. Open vendor invoice "PR-TP-C-11-INV" from "Vendor Invoices".
   - The vendor invoice totals $120.00 (6 × $20.00).
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change "Qty Received" to 8.
   - "Additional Invoice Number" shows "PR-TP-C-11-INV-A1".
4. Click "Save Correction".
   - "Correction PR-TP-C-11-INV-A1 saved." shows.
5. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
6. Search "PR-TP-C-11-INV".
   - The "PR-TP-C-11-INV-A1" row shows "Closed period correction waiting for confirmation". "PR-TP-C-11-INV" still reads $120.00.
7. Open the "PR-TP-C-11 Filter" part.
   - In Stock still reads 6, not 8.
8. Open "Tasks".
   - Tasks opens.
9. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
10. Open the group that holds this test's part, with the group's arrow.
   - The "PR-TP-C-11 Filter" row still shows "4 remaining" (10 ordered − 6 received).

**Confirming a raised quantity in a closed period moves the stock once**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-TP-C-12 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-12 Filter", with In Stock 0.
- Have a placed inventory purchase order to "PR-TP-C-12 Vendor" for 10 "PR-TP-C-12 Filter" at $20.00, with 6 received on vendor invoice "PR-TP-C-12-INV" ($120.00), unpaid and dated in a month closed in Accounting Hub (In Stock now 6).
- Have a correction of "PR-TP-C-12-INV" from 6 to 8 received saved as "PR-TP-C-12-INV-A1" and waiting with "Closed period correction waiting for confirmation".

1. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. Click the "⋮" on the "PR-TP-C-12-INV-A1" row.
   - "Confirm Correction" and "Discard Correction" are offered.
3. Click "Confirm Correction".
   - "Closed period correction waiting for confirmation" goes away.
   - "PR-TP-C-12-INV-A1" is listed at $40.00 (2 × $20.00). "PR-TP-C-12-INV" still reads $120.00.
4. Open the "PR-TP-C-12 Filter" part.
   - In Stock reads 8 (6 + 2).
5. Open "Tasks".
   - Tasks opens.
6. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
7. Open the group that holds this test's part, with the group's arrow.
   - The "PR-TP-C-12 Filter" row shows "2 remaining" (10 ordered − 8 received).

**Discarding a raised quantity in a closed period leaves the stock alone**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-TP-C-13 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-13 Filter", with In Stock 0.
- Have a placed inventory purchase order to "PR-TP-C-13 Vendor" for 10 "PR-TP-C-13 Filter" at $20.00, with 6 received on vendor invoice "PR-TP-C-13-INV" ($120.00), unpaid and dated in a month closed in Accounting Hub (In Stock now 6).
- Have a correction of "PR-TP-C-13-INV" from 6 to 8 received saved as "PR-TP-C-13-INV-A1" and waiting with "Closed period correction waiting for confirmation".

1. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. Click the "⋮" on the "PR-TP-C-13-INV-A1" row.
   - "Confirm Correction" and "Discard Correction" are offered.
3. Click "Discard Correction".
   - A confirmation reads "Discard this correction? The vendor invoice goes back to how it was before the correction."
4. Click "Discard Correction" in the confirmation.
   - "PR-TP-C-13-INV-A1" is no longer listed. "PR-TP-C-13-INV" still reads $120.00.
5. Open the "PR-TP-C-13 Filter" part.
   - In Stock still reads 6.
6. Open "Tasks".
   - Tasks opens.
7. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
8. Open the group that holds this test's part, with the group's arrow.
   - The "PR-TP-C-13 Filter" row still shows "4 remaining" (10 ordered − 6 received).

**Confirm Separate Documents needs rights at all three matching locations**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at the first and second locations only.
- Use three locations of one organization, called the first, second and third location below, connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-14 Vendor".
- At the first and at the third location, have vendor invoice "PR-TP-C-14-88" from "PR-TP-C-14 Vendor" saved for any part and confirmed as a separate document.
- At the second location, have vendor invoice "PR-TP-C-14-88" from "PR-TP-C-14 Vendor" for $60.00, held as "Duplicate invoice number waiting for confirmation".

1. Open vendor invoice "PR-TP-C-14-88" at the second location.
   - "Duplicate invoice number waiting for confirmation" shows under the badge.
   - "Confirm Location Share" shows as a button.
   - "Confirm Separate Documents" does not show, because the role has no rights at the third location.

**The same number at a location with other company books is not held**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at both locations.
- Use two locations of one organization, called the first and the second location below, each connected to its own QuickBooks company.
- Have a vendor created for this test, "PR-TP-C-15 Vendor", with no default tax, used at both locations.
- At the first location, have vendor invoice "PR-TP-C-15-88" from "PR-TP-C-15 Vendor" saved for any part.
- At the second location, have an inventory part "PR-TP-C-15 Filter" on a placed inventory purchase order to "PR-TP-C-15 Vendor" for quantity 3 at $20.00.

1. At the second location, open "Tasks".
   - Tasks opens.
2. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
3. Open the group that holds this test's part, with the group's arrow.
   - The Receive tab lists "PR-TP-C-15 Filter".
4. Tick the "PR-TP-C-15 Filter" row.
   - The row is ticked.
5. Click "Receive".
   - Receive Parts opens with 3 to receive.
6. Type "PR-TP-C-15-88" in "Vendor Invoice #".
   - The field shows "PR-TP-C-15-88".
7. Click "Receive Parts".
   - The receipt saves with no warning about another location.
8. Go to "Vendor Invoices" at the second location.
   - The Vendor Invoices list opens.
9. Search "PR-TP-C-15-88".
   - The row reads Unpaid, $60.00 (3 × $20.00), with no "Needs Export Review" badge.

**Lowering a job line from 4 to 3 keeps 4 on the job and 1 on Receive**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-TP-C-18 Vendor", with no default tax.
- Have a work order for "PR-TP-C-18 Customer" with part "PR-TP-C-18 Hose", quantity 4, all received at $10.00 on vendor invoice "PR-TP-C-18-INV" from "PR-TP-C-18 Vendor", unpaid.

1. Open vendor invoice "PR-TP-C-18-INV" from "Vendor Invoices".
   - The vendor invoice totals $40.00 (4 × $10.00).
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change "Qty Received" to 3.
   - Total reads $30.00 (3 × $10.00).
4. Click "Save Vendor Invoice".
   - "Vendor Invoice PR-TP-C-18-INV saved." shows.
5. Open the work order.
   - The hose line still shows quantity 4.
6. Open "Tasks".
   - Tasks opens.
7. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
8. Open the group that holds this test's part, with the group's arrow.
   - The hose shows with 1 to receive (4 − 3).

**A held credit is not on Returns Credits until it is confirmed**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-TP-C-19 Vendor", with no default tax.
- Have an open vendor credit "PR-TP-C-19-OPEN" of $5.00 for "PR-TP-C-19 Vendor" on Returns, Credits.
- Have vendor invoice "PR-TP-C-19-INV" from "PR-TP-C-19 Vendor" for 1 part at $100.00, paid in full and dated in a month closed in Accounting Hub.
- Have a correction of "PR-TP-C-19-INV" from $100.00 to $90.00 saved as credit "PR-TP-C-19-INV-C1" and waiting with "Closed period correction waiting for confirmation".

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Returns" in the Parts left navigation.
   - The Returns page opens.
3. Open "Credits".
   - "PR-TP-C-19-OPEN" is listed at $5.00. "PR-TP-C-19-INV-C1" is not listed.
4. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
5. Click the "⋮" on the "PR-TP-C-19-INV" row.
   - "Confirm Correction" and "Discard Correction" are offered.
6. Click "Confirm Correction".
   - "Closed period correction waiting for confirmation" goes away.
7. Click "Returns" in the Parts left navigation.
   - The Returns page opens.
8. Open "Credits".
   - "PR-TP-C-19-INV-C1" is now listed, open, at $10.00 ($100.00 − $90.00).

**Edit Vendor Invoice takes a 100-character number and refuses the 101st**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-22 Vendor", with no default tax.
- Have vendor invoice "PR-TP-C-22-INV" from "PR-TP-C-22 Vendor" for 1 part at $50.00, unpaid.
- Have a 101-character text ready that starts with "PR-TP-C-22", is filled up to 100 characters with the letter A, and ends with the letter B.

1. Open vendor invoice "PR-TP-C-22-INV" from "Vendor Invoices".
   - The vendor invoice page opens.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Clear the invoice number field.
   - The field is empty.
4. Paste the 101-character text into the invoice number field.
   - "Vendor invoice number can be at most 100 characters." shows.
5. Delete the last character (B).
   - The message goes away. The field holds 100 characters.
6. Click "Save Vendor Invoice".
   - The saved message shows. The page shows the full 100-character number and Total $50.00.

**Continue Receiving is refused when the invoice was paid in the meantime**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-23 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-23 Radiator", on a placed inventory purchase order to "PR-TP-C-23 Vendor" for quantity 2 at $200.00, with 1 received on vendor invoice "PR-TP-C-23-INV" ($200.00), unpaid.
- Have a second browser (or a private window) signed in as a second user who can record vendor payments.

1. In browser 1, go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. In browser 1, click the "⋮" on the "PR-TP-C-23-INV" row.
   - "Continue Receiving" is offered.
3. In browser 1, click "Continue Receiving".
   - Receive Parts opens with the radiator, 1 still to receive.
4. In browser 1, type 1 in "Qty Received".
   - "Qty Received" shows 1.
5. In browser 2, record a vendor payment of $200.00 for "PR-TP-C-23-INV".
   - "PR-TP-C-23-INV" reads Paid.
6. In browser 1, click "Save to Saved Invoice (1)".
   - A yellow alert reads "This invoice changed. Refresh to see the latest details. Your entries will be kept."
   - The receipt is not saved. "Qty Received" still shows 1.
7. In browser 2, open vendor invoice "PR-TP-C-23-INV".
   - It still reads Paid, $200.00, with 1 radiator.
8. In browser 2, open "Tasks".
   - Tasks opens.
9. In browser 2, click the "Receive" tab.
   - The Receive tab opens with its groups closed.
10. In browser 2, open the group that holds this test's part, with the group's arrow.
   - The "PR-TP-C-23 Radiator" row still shows "1 remaining" (2 ordered − 1 received).

**Delete Vendor Invoice is refused when it was paid in the meantime**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-24 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-24 Filter", with In Stock 2 after 2 were received at $20.00 on vendor invoice "PR-TP-C-24-INV" from "PR-TP-C-24 Vendor" ($40.00), unpaid.
- Have a second browser (or a private window) signed in as a second user who can record vendor payments.

1. In browser 1, go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. In browser 1, click the "⋮" on the "PR-TP-C-24-INV" row.
   - "Delete Vendor Invoice" is offered.
3. In browser 1, click "Delete Vendor Invoice".
   - The "Delete vendor invoice PR-TP-C-24-INV?" question opens.
4. In browser 2, record a vendor payment of $40.00 for "PR-TP-C-24-INV".
   - "PR-TP-C-24-INV" reads Paid.
5. In browser 1, click "Delete Vendor Invoice" in the question.
   - The vendor invoice is not deleted.
6. In browser 2, open vendor invoice "PR-TP-C-24-INV".
   - It still reads Paid, $40.00.
7. In browser 2, open the "PR-TP-C-24 Filter" part.
   - In Stock still reads 2.

**Delete Vendor Invoice is refused when a return was made in the meantime**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-25 Vendor", with no default tax.
- Have an inventory part created for this test, "PR-TP-C-25 Filter", with In Stock 2 after 2 were received at $20.00 on vendor invoice "PR-TP-C-25-INV" from "PR-TP-C-25 Vendor" ($40.00), unpaid.
- Have a second browser (or a private window) signed in as a second user who can create returns.

1. In browser 1, go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. In browser 1, click the "⋮" on the "PR-TP-C-25-INV" row.
   - "Delete Vendor Invoice" is offered.
3. In browser 1, click "Delete Vendor Invoice".
   - The "Delete vendor invoice PR-TP-C-25-INV?" question opens.
4. In browser 2, open vendor invoice "PR-TP-C-25-INV".
   - "Create Return" shows at the top right.
5. In browser 2, click "Create Return".
   - The Create Return page opens with "PR-TP-C-25 Vendor".
6. In browser 2, save a return of 1 "PR-TP-C-25 Filter".
   - The return is saved.
7. In browser 1, click "Delete Vendor Invoice" in the question.
   - The vendor invoice is not deleted.
8. In browser 2, open vendor invoice "PR-TP-C-25-INV".
   - It is still there, $40.00, with 2 filters received.

**Two location shares confirmed at the same time cannot both pass the total**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at all three locations.
- Use three locations of one organization, called the first, second and third location below, connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-26 Vendor", with no default tax.
- At the first location, have vendor invoice "PR-TP-C-26-123" from "PR-TP-C-26 Vendor" totalling $340.00.
- At the second and at the third location, have vendor invoice "PR-TP-C-26-123" from "PR-TP-C-26 Vendor" for $100.00 each, both held as "Duplicate invoice number waiting for confirmation".
- Have a second browser (or a private window) signed in as another user with the same permissions.

1. In browser 1, open "PR-TP-C-26-123" at the second location.
   - The duplicate reason shows.
2. In browser 1, click "Confirm Location Share".
   - The confirmation opens.
3. In browser 1, type 500.00 in "Printed invoice total".
   - The box shows 500.00.
4. In browser 2, open "PR-TP-C-26-123" at the third location.
   - The duplicate reason shows.
5. In browser 2, click "Confirm Location Share".
   - The confirmation opens.
6. In browser 2, type 500.00 in "Printed invoice total".
   - The box shows 500.00.
7. In browser 1, click the confirm button in the confirmation.
   - The badge goes away ($340.00 + $100.00 = $440.00, below $500.00).
8. In browser 2, click the confirm button in the confirmation.
   - The third location's invoice still shows the "Needs Export Review" badge, now with "Over the printed total" ($340.00 + $100.00 + $100.00 = $540.00, above $500.00).
9. In browser 1, open "PR-TP-C-26-123" at the second location again.
   - It still reads Unpaid with no badge.

**With two hold reasons, clearing one leaves the invoice held for the other**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at both locations.
- Use two locations of one organization, called the first and the second location below, connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-27 Vendor", with no default tax.
- At the first location, have vendor invoice "PR-TP-C-27-88" from "PR-TP-C-27 Vendor" saved for any part.
- At the second location, have vendor invoice "PR-TP-C-27-88" from "PR-TP-C-27 Vendor" for 2 "PR-TP-C-27 Filter" received with a blank cost.

1. Open vendor invoice "PR-TP-C-27-88" at the second location.
   - The "Needs Export Review" badge shows with two reasons: "Duplicate invoice number waiting for confirmation" and "Line cost missing".
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Type 15.00 in the filter's Cost box.
   - Total reads $30.00 (2 × $15.00).
4. Click "Save Vendor Invoice".
   - "Line cost missing" is gone. The badge still shows, with "Duplicate invoice number waiting for confirmation" only.
5. Click "Confirm Separate Documents".
   - The badge and the last reason are gone.
6. Go to "Vendor Invoices" at the second location.
   - The Vendor Invoices list opens.
7. Search "PR-TP-C-27-88".
   - The row reads Unpaid, $30.00.

**A vendor invoice with one cost missing totals the costs that are known**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location where your role has these permissions.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-C-28 Vendor", with no default tax.
- Have vendor invoice "PR-TP-C-28-INV" from "PR-TP-C-28 Vendor", unpaid, with 1 "PR-TP-C-28 Radiator" at $100.00 and 2 "PR-TP-C-28 Hose" with a blank cost.

1. Open vendor invoice "PR-TP-C-28-INV" from "Vendor Invoices".
   - The badge shows "Line cost missing".
   - Total reads $100.00, the one cost that is known.
2. Click "Edit Vendor Invoice".
   - The hose's empty Cost box shows "Cost missing" under it.
3. Type 20.00 in the hose's Cost box.
   - "Cost missing" goes away. Total reads $140.00 ($100.00 + 2 × $20.00).

### Keep confirmed alternate part numbers searchable

**Two people linking one number to two parts: only the first link saves**

Preconditions:

- Sign in as a user whose role has 'Part Library and Inventory → View' and 'Part Library and Inventory → Create & Edit'.
- Have a second user, "PR-TP-B-14 Second User", with the same role, signed in on another computer or in a private browser window.
- Have two inventory parts created for this test: part number "PR-TP-B-14-OF51", description "PR-TP-B-14 Oil Filter", quantity 5, and part number "PR-TP-B-14-BP300", description "PR-TP-B-14 Brake Pads", quantity 3.
- Start on the Parts page (top menu "Parts").

1. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
2. Search "PR-TP-B-14-OF51".
   - "PR-TP-B-14-OF51" is listed.
3. Click the blue part number on the row.
   - The "Part Numbers" dialog opens for "PR-TP-B-14-OF51".
4. Type "PR-TP-B-14-X9" in "Alternate or superseded part number".
   - The field shows "PR-TP-B-14-X9".
5. Click "Add Number".
   - The confirmation "Confirm that these numbers identify the same part before saving the reference." opens.
6. As "PR-TP-B-14 Second User", open the "Part Numbers" dialog of "PR-TP-B-14-BP300" from the Inventory list.
   - The dialog opens for "PR-TP-B-14-BP300".
7. As "PR-TP-B-14 Second User", type "PR-TP-B-14-X9" in "Alternate or superseded part number".
   - The field shows "PR-TP-B-14-X9".
8. As "PR-TP-B-14 Second User", click "Add Number".
   - The same confirmation opens, because "PR-TP-B-14-X9" is not saved on any part yet.
9. In your window, click "Save Link".
   - "PR-TP-B-14-X9" is listed as "Alternate" for "PR-TP-B-14-OF51".
10. As "PR-TP-B-14 Second User", click "Save Link".
   - "This part number already exists." shows under the part number field.
   - "PR-TP-B-14-X9" is not listed on "PR-TP-B-14-BP300".
11. In your window, click "Close".
   - The dialog closes.
12. Search "PR-TP-B-14-X9".
   - Only "PR-TP-B-14-OF51", "PR-TP-B-14 Oil Filter", quantity 5, is listed.

### Preserve page permissions and financial visibility

**The Purchase Orders list shows no totals without See Financial Data**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', and does not have 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-16 Vendor".
- Have two inventory POs for "PR-TP-B-16 Vendor", placed and not received: one with 1 "PR-TP-B-16 Pump" at $77.77 and one with 1 "PR-TP-B-16 Seal" at $11.11.
- Start on the Parts page (top menu "Parts").

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Type "PR-TP-B-16 Vendor" in the search box.
   - Both POs are listed.
   - No dollar amount shows on the rows: $77.77 and $11.11 appear nowhere.
   - No "Total Cost" column header can be clicked to sort the list.

### Enter vendor and carrier freight on Receive

**New freight on a later receipt goes only to the parts of that receipt**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-TP-C-01 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-01 Customer", with part lines "PR-TP-C-01 Bolt", "PR-TP-C-01 Nut" and "PR-TP-C-01 Washer" (each quantity 1, cost $20.00, price $30.00).
- Order those parts from "PR-TP-C-01 Vendor" so they sit on one placed PO that is not yet received.
- Have "PR-TP-C-01 Bolt" and "PR-TP-C-01 Nut" received on vendor invoice 990001 with $10.00 freight split evenly ($5.00 each), still unpaid, so "PR-TP-C-01 Washer" is still waiting.

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
3. Open the ⋮ menu on the row of vendor invoice 990001.
   - "Continue Receiving" is offered.
4. Click "Continue Receiving".
   - Receive Parts opens with "PR-TP-C-01 Washer".
5. Click "+ Add Freight".
   - The "Add freight" box opens.
6. In "Vendor Freight Amount", type 6.00.
   - The amount shows $6.00.
7. Click "Add Freight".
   - The Freight column of "PR-TP-C-01 Washer" shows $6.00.
8. Click "Save to Saved Invoice (1)".
   - Receive Parts closes with no error message.
9. Open vendor invoice 990001.
   - "PR-TP-C-01 Bolt" and "PR-TP-C-01 Nut" still show $5.00 each in the Freight column. "PR-TP-C-01 Washer" shows $6.00.
   - Freight reads $16.00 ($10.00 + $6.00). The total reads $76.00 (3 × $20.00 + $16.00).

### Show work-order freight and vendor extras

**Later freight left unticked does not change the job's Freight line**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-TP-C-02 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-02 Customer", with part lines "PR-TP-C-02 Bolt" and "PR-TP-C-02 Nut" (each quantity 1, cost $20.00, price $30.00).
- Order those parts from "PR-TP-C-02 Vendor" so they sit on one placed PO that is not yet received.
- Have "PR-TP-C-02 Bolt" received on vendor invoice 990002 with $10.00 freight split evenly and "Charge freight to customers" ticked, still unpaid, so the work order has a $10.00 Freight line and "PR-TP-C-02 Nut" is still waiting.

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
3. Open the ⋮ menu on the row of vendor invoice 990002.
   - "Continue Receiving" is offered.
4. Click "Continue Receiving".
   - Receive Parts opens with "PR-TP-C-02 Nut".
5. Click "+ Add Freight".
   - The "Add freight" box opens.
6. In "Vendor Freight Amount", type 6.00.
   - "Charge freight to customers" shows, unticked.
7. Click "Add Freight".
   - The Freight column of "PR-TP-C-02 Nut" shows $6.00.
8. Click "Save to Saved Invoice (1)".
   - Receive Parts closes with no error message.
9. Open vendor invoice 990002.
   - Freight reads $16.00 ($10.00 + $6.00).
10. Open the work order for "PR-TP-C-02 Customer".
   - The Freight line still reads $10.00, not $16.00.

**The Processing Fee also counts the tax on the Freight line**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'See Financial Data', 'Work order lines → Create & Edit' and 'Settings → App Settings'.
- Work at one location where your role has these permissions.
- Make sure this location's sales tax rate is 8% and parts are taxable.
- Have a fee template "PR-TP-C-16 Fee" on the Fees & Discounts page in settings: Type "Processing Fee", Calculation Type "% of Grand Total", 10%, not taxable.
- Have a vendor created for this test, "PR-TP-C-16 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-16 Customer", with "PR-TP-C-16 Fee" as its only fee and no shop supplies, and with a part line "PR-TP-C-16 Bolt" (quantity 1, cost $100.00, price $200.00).
- Order "PR-TP-C-16 Bolt" from "PR-TP-C-16 Vendor" so it sits on a placed PO that is not yet received.
- Have its parts received from "PR-TP-C-16 Vendor" on vendor invoice 990016 with $15.00 vendor freight split evenly and "Charge freight to customers" ticked, so the work order has a $15.00 Freight line, left "Taxable".

1. Open the work order for "PR-TP-C-16 Customer".
   - The Freight row reads $15.00.
2. Click the "Finance" tab.
   - Tax reads $17.20 (8% × ($200.00 + $15.00)).
   - The Processing Fee reads $23.22 (10% × ($215.00 + $17.20)), not $23.10 (10% × ($215.00 + $16.00)).
   - The total reads $255.42 ($215.00 + $17.20 + $23.22).

**A fee set as a percentage of the subtotal leaves the Freight line out**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'See Financial Data', 'Work order lines → Create & Edit' and 'Settings → App Settings'.
- Work at one location where your role has these permissions.
- Make sure this location's sales tax rate is 0%.
- Have a fee template "PR-TP-C-17 Fee" on the Fees & Discounts page in settings: Type "Fee", Calculation Type "% of Subtotal", 5%, not taxable.
- Have a vendor created for this test, "PR-TP-C-17 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-17 Customer", with "PR-TP-C-17 Fee" as its only fee and no shop supplies, and with a part line "PR-TP-C-17 Bolt" (quantity 1, cost $100.00, price $200.00).
- Order "PR-TP-C-17 Bolt" from "PR-TP-C-17 Vendor" so it sits on a placed PO that is not yet received.
- Have its parts received from "PR-TP-C-17 Vendor" on vendor invoice 990017 with $15.00 vendor freight split evenly and "Charge freight to customers" ticked, so the work order has a $15.00 Freight line.

1. Open the work order for "PR-TP-C-17 Customer".
   - The Freight row reads $15.00.
2. Click the "Finance" tab.
   - "PR-TP-C-17 Fee" reads $10.00 (5% × $200.00), not $10.75 (5% × $215.00).
   - The total reads $225.00 ($200.00 + $15.00 + $10.00).

**Mark Reviewed is not offered to staff who cannot edit the work order** (waits for Ammar)

Preconditions:

- Sign in as a user whose role has 'Work orders → View' and 'See Financial Data'. Their role does not have 'Work orders → Create & Edit' or 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a work order created for this test for customer "PR-TP-C-20 Customer", invoiced with a $30.00 Freight line, showing Needs Freight Review after its vendor invoice was deleted ($0.00 vendor freight left).

1. Open the work order for "PR-TP-C-20 Customer".
   - Needs Freight Review shows on the work order. "Mark Reviewed" does not show.

**The estimate on the customer approval page shows Freight once**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-TP-C-21 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-21 Customer", with a part line "PR-TP-C-21 Bolt" (quantity 1, cost $60.00, price $90.00), plus a second job line waiting for customer approval.
- Order "PR-TP-C-21 Bolt" from "PR-TP-C-21 Vendor" so it sits on a placed PO that is not yet received.
- Have its parts received from "PR-TP-C-21 Vendor" on vendor invoice 990021 with $15.00 vendor freight split evenly and "Charge freight to customers" ticked, so the work order has a $15.00 Freight line.

1. Open the work order for "PR-TP-C-21 Customer".
   - The Freight row reads $15.00.
2. Send the waiting job line to the customer for approval.
   - The approval request is sent.
3. Open the customer approval page from the request.
   - The approval page opens.
4. Open the estimate on the approval page.
   - The estimate shows one Freight line of $15.00.

### Price parts at receipt and complete missing costs

**A $0.00-cost part with no price takes the matrix price at its new cost**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure the default pricing matrix (Settings → PARTS → Pricing → "Pricing Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50.
- Have a vendor created for this test, "PR-TP-C-03 Vendor", with no default tax.
- If the customer page shows pricing tiers, keep the customer on the Default tier.
- Have a work order created for this test for customer "PR-TP-C-03 Customer", with part lines "PR-TP-C-03 Cap" (quantity 1, cost $0.00, no price) and "PR-TP-C-03 Clip" (quantity 1, cost $0.00, price $0.00).
- Order those parts from "PR-TP-C-03 Vendor" so they sit on one placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-03 Cap".

1. In "Vendor Invoice #", type 990003.
   - "Vendor Invoice #" shows 990003.
2. In the Cost box of "PR-TP-C-03 Cap", replace $0.00 with 40.00.
   - The Cost box shows $40.00.
3. In the Cost box of "PR-TP-C-03 Clip", replace $0.00 with 20.00.
   - The Cost box shows $20.00.
4. Click "Receive Parts (2)".
   - Receive Parts closes with no error message.
5. Open the work order for "PR-TP-C-03 Customer".
   - "PR-TP-C-03 Cap" shows cost $40.00 and price $60.00 ($40.00 + 50%).
   - "PR-TP-C-03 Clip" shows cost $20.00 and price $30.00 ($20.00 + 50%).

**A $0.00-cost part that has a price keeps it when a cost is entered**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure the default pricing matrix (Settings → PARTS → Pricing → "Pricing Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50.
- Have a vendor created for this test, "PR-TP-C-04 Vendor", with no default tax.
- If the customer page shows pricing tiers, keep the customer on the Default tier.
- Have a work order created for this test, not invoiced, for customer "PR-TP-C-04 Customer", with a part line "PR-TP-C-04 Cap" (quantity 1, cost $0.00, price $30.00).
- Order "PR-TP-C-04 Cap" from "PR-TP-C-04 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-04 Cap".

1. In "Vendor Invoice #", type 990004.
   - "Vendor Invoice #" shows 990004.
2. In the Cost box of "PR-TP-C-04 Cap", replace $0.00 with 40.00.
   - The Cost box shows $40.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-TP-C-04 Customer".
   - "PR-TP-C-04 Cap" shows cost $40.00.
   - Its price still reads $30.00, not the matrix price of $60.00 ($40.00 + 50%).

**A part with no price on a Fixed Line Total line stays without a price**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure the default pricing matrix (Settings → PARTS → Pricing → "Pricing Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50.
- Have a vendor created for this test, "PR-TP-C-05 Vendor", with no default tax.
- If the customer page shows pricing tiers, keep the customer on the Default tier.
- Have a work order created for this test for customer "PR-TP-C-05 Customer", with a job line set to Fixed Line Total $250.00 that holds the part "PR-TP-C-05 Sensor" (quantity 1, no cost, no price).
- Order "PR-TP-C-05 Sensor" from "PR-TP-C-05 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-05 Sensor".

1. In "Vendor Invoice #", type 990005.
   - "Vendor Invoice #" shows 990005.
2. In the Cost box of "PR-TP-C-05 Sensor", type 40.00.
   - The Cost box shows $40.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-TP-C-05 Customer".
   - "PR-TP-C-05 Sensor" shows cost $40.00.
   - It still has no price; the matrix price of $60.00 ($40.00 + 50%) is not filled in.
   - The job line total still reads $250.00.

**A No Charge work order keeps its price when a part is received**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure Settings → Work Orders → "Internal Work Orders" is on.
- Have a vendor created for this test, "PR-TP-C-06 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-TP-C-06 Customer", with a part line "PR-TP-C-06 Lamp" (quantity 1, cost $40.00, price $60.00), marked "No Charge" with a category chosen.
- Order "PR-TP-C-06 Lamp" from "PR-TP-C-06 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-06 Lamp".

1. In "Vendor Invoice #", type 990006.
   - "Vendor Invoice #" shows 990006.
2. In the Cost box of "PR-TP-C-06 Lamp", replace $40.00 with 44.00.
   - The Cost box shows $44.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-TP-C-06 Customer".
   - "PR-TP-C-06 Lamp" shows cost $44.00.
   - Its price still reads $60.00, not $66.00 ($44.00 × $60.00 ÷ $40.00).

**A no-charge line keeps its price while the billable line reprices**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-TP-C-07 Vendor", with no default tax.
- If the customer page shows pricing tiers, keep the customer on the Default tier.
- Have a work order created for this test for customer "PR-TP-C-07 Customer", with part lines "PR-TP-C-07 Lamp" (quantity 1, cost $40.00, price $60.00) and "PR-TP-C-07 Bulb" (quantity 1, cost $10.00, price $20.00), where the line holding "PR-TP-C-07 Bulb" is marked "Mark as No Charge".
- Order those parts from "PR-TP-C-07 Vendor" so they sit on one placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-07 Lamp".

1. In "Vendor Invoice #", type 990007.
   - "Vendor Invoice #" shows 990007.
2. In the Cost box of "PR-TP-C-07 Lamp", replace $40.00 with 44.00.
   - The Cost box shows $44.00.
3. In the Cost box of "PR-TP-C-07 Bulb", replace $10.00 with 12.00.
   - The Cost box shows $12.00.
4. Click "Receive Parts (2)".
   - Receive Parts closes with no error message.
5. Open the work order for "PR-TP-C-07 Customer".
   - "PR-TP-C-07 Lamp" shows cost $44.00 and price $66.00 ($44.00 × $60.00 ÷ $40.00).
   - "PR-TP-C-07 Bulb" shows cost $12.00. Its price still reads $20.00, not $24.00 ($12.00 × $20.00 ÷ $10.00).

### Find POs and trace purchasing history

**Reloading PO detail opened from Tasks keeps its breadcrumbs**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-D-01 Vendor".
- Have a work order created for this test for "PR-TP-D-01 Customer" with one approved line holding vendor part "PR-TP-D-01-BP" (quantity 1, cost $40.00), ordered from "PR-TP-D-01 Vendor", nothing received.

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-01" in Search.
   - The group for "PR-TP-D-01 Customer" is listed.
4. Expand the group.
   - The row "PR-TP-D-01-BP" shows its PO number.
5. Click the PO number on the row.
   - PO detail shows "Tasks › Purchase Orders › [the PO number]" at the top.
6. Reload the page in the browser.
   - PO detail opens again and still shows "Tasks › Purchase Orders › [the PO number]".
7. Click "Tasks" in the breadcrumbs.
   - Tasks opens.

**Reloading a work order opened from Tasks keeps its breadcrumbs**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-D-02 Vendor".
- Have a work order created for this test for "PR-TP-D-02 Customer" with one approved line holding vendor part "PR-TP-D-02-BP" (quantity 1, cost $40.00), ordered from "PR-TP-D-02 Vendor", nothing received.

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-02" in Search.
   - The group for "PR-TP-D-02 Customer" is listed.
4. Click the work order number on the group.
   - The work order shows "Tasks › Work Order [its number]" at the top.
5. Reload the page in the browser.
   - The work order opens again and still shows "Tasks › Work Order [its number]".

**Reloading a vendor invoice opened from Receive Parts keeps its breadcrumbs**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-D-03 Vendor".
- Have a placed inventory PO for "PR-TP-D-03 Vendor" with 1 "PR-TP-D-03 Belt" at $15.00, nothing received.

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
2. Click "Receive" on the row of the PO for "PR-TP-D-03 Vendor".
   - Receive Parts opens with "PR-TP-D-03 Belt".
3. Type "PR-TP-D-03-INV" in "Vendor Invoice #".
   - The number shows.
4. Type 1 in "Qty Received".
   - "Qty Received" shows 1.
5. Click "Receive Parts (1)".
   - "Receipt saved" shows with a link to the vendor invoice.
6. Click the vendor invoice link.
   - The vendor invoice page shows "Receive Parts › Delivery: PR-TP-D-03-INV" at the top left.
7. Reload the page in the browser.
   - The page opens again and still shows "Receive Parts › Delivery: PR-TP-D-03-INV", not "Vendor Invoices › Delivery: PR-TP-D-03-INV".

**A refused Delete PO keeps the breadcrumbs back to Tasks**

Preconditions:

- Have a role created for this test, "PR-TP-D-04 Role", with 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Work orders → View' and 'See Financial Data'.
- Sign in as a user who has only the role "PR-TP-D-04 Role".
- In a second browser, sign in as an admin who can edit roles, with Settings → Roles & Permissions open.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-TP-D-04 Vendor".
- Have a work order created for this test for "PR-TP-D-04 Customer" with one approved line holding vendor part "PR-TP-D-04-BP" (quantity 1, cost $40.00), ordered from "PR-TP-D-04 Vendor", nothing received.

1. As the test user, click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-04" in Search.
   - The group for "PR-TP-D-04 Customer" is listed.
4. Expand the group.
   - The row "PR-TP-D-04-BP" shows its PO number.
5. Click the PO number on the row.
   - PO detail shows "Tasks › Purchase Orders › [the PO number]".
6. Click "⋮" on PO detail.
   - The menu shows "Delete PO".
7. Click "Delete PO".
   - The confirmation opens.
8. In the admin browser, click the pencil on "PR-TP-D-04 Role".
   - Edit Role opens.
9. Untick "Delete" under "Vendor and order management".
   - "Delete" is unticked.
10. Save the role.
   - The role saves.
11. As the test user, click "Delete PO" in the open confirmation.
   - "You do not have permission to perform this action." shows.
   - PO detail still shows "Tasks › Purchase Orders › [the PO number]".
12. Click "Tasks" in the breadcrumbs.
   - Tasks opens.
   - "PR-TP-D-04-BP" is still on the Receive tab: the PO was not deleted.

### To be Run On Staging

**With ordering off, release keeps the part's quantity and records no order**

Preconditions:

- Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.
- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- Make sure 'Require Ordering Parts' (Settings → Work Orders) was turned off just before the feature was deployed to staging and has stayed off since. It is one setting for the whole staging company, not per location.
- Have a vendor created for this test, "PR-TP-D-05 Vendor".
- On staging, before the feature was deployed there and with 'Require Ordering Parts' on, a work order was made for customer "PR-TP-D-05 Customer" with one approved line holding vendor part "PR-TP-D-05-A" (quantity 3, cost $25.00, vendor "PR-TP-D-05 Vendor"), not ordered.

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-05" in Search.
   - The work order's group is listed.
4. Expand the group.
   - "PR-TP-D-05-A" is listed with quantity 3.
5. Click the work order number on the group.
   - The work order opens.
6. Click "⋮" on the work order.
   - The menu shows "Audit Log".
7. Click "Audit Log".
   - The Audit Log opens with the entries from before the deployment.
   - There is no "Part ordered" entry for "PR-TP-D-05-A".

**With ordering off, requested and quoted parts do not move at release**

Preconditions:

- Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.
- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- Make sure 'Require Ordering Parts' (Settings → Work Orders) was turned off just before the feature was deployed to staging and has stayed off since. It is one setting for the whole staging company, not per location.
- Have a vendor created for this test, "PR-TP-D-06 Vendor".
- On staging, before the feature was deployed there, a work order was made for customer "PR-TP-D-06 Customer" with one line still awaiting approval. The line holds vendor part "PR-TP-D-06-REQ" with no sell price (status "Requested") and vendor part "PR-TP-D-06-QUO" with cost $25.00 and sell price $40.00 (status "Quoted").

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Type "PR-TP-D-06" in Search.
   - The group for "PR-TP-D-06 Customer" is listed.
3. Expand the group.
   - "PR-TP-D-06-REQ" is listed.
   - "PR-TP-D-06-QUO" is not listed: a quoted part is not on Tasks until its line is approved.
4. Click the "Receive" tab.
   - The Receive tab opens with "PR-TP-D-06" still in Search.
   - Neither "PR-TP-D-06-REQ" nor "PR-TP-D-06-QUO" is listed.
5. Open the work order for "PR-TP-D-06 Customer".
   - "PR-TP-D-06-REQ" still shows "Requested" and "PR-TP-D-06-QUO" still shows "Quoted".

**With ordering off, a part with no vendor shows Vendor Missing after release**

Preconditions:

- Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.
- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- Make sure 'Require Ordering Parts' (Settings → Work Orders) was turned off just before the feature was deployed to staging and has stayed off since. It is one setting for the whole staging company, not per location.
- On staging, before the feature was deployed there and with 'Require Ordering Parts' on, a work order was made for customer "PR-TP-D-07 Customer" with one approved line holding vendor part "PR-TP-D-07-A" (quantity 1, cost $15.00, no vendor), not ordered.

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-07" in Search.
   - The work order's group is listed.
4. Expand the group.
   - "PR-TP-D-07-A" is listed with quantity 1 and "Vendor Missing".

**On staging, a partly received part takes the receiver as its assignee**

Preconditions:

- Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.
- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- Have a vendor created for this test, "PR-TP-D-08 Vendor".
- Have two users, "PR-TP-D-08 Buyer" and "PR-TP-D-08 Receiver", whose roles have 'Vendor and order management → Create & Edit' at this location.
- On staging, before the feature was deployed there, a work order was made for customer "PR-TP-D-08 Customer" with one approved line holding vendor part "PR-TP-D-08-HOSE" (quantity 4, cost $25.00, vendor "PR-TP-D-08 Vendor"). "PR-TP-D-08 Buyer" ordered all 4. After that, "PR-TP-D-08 Receiver" received 1 on vendor invoice "PR-TP-D-08-INV". Nothing else was done to the part.

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-TP-D-08" in Search.
   - The group for "PR-TP-D-08 Customer" is listed, with "3 remaining" on the hose (4 − 1).
4. Click the "Assignee" chip.
   - The menu opens.
5. Tick "PR-TP-D-08 Receiver".
   - The group for "PR-TP-D-08 Customer" is still listed: the receiver is the assignee.
6. Untick "PR-TP-D-08 Receiver".
   - The filter clears.
7. Tick "PR-TP-D-08 Buyer".
   - "No parts match your search." shows: the buyer is not the assignee.

**The preparation release changes nothing staff see on the Parts pages**

Preconditions:

- Use the staging environment after the preparation version (Release A) is deployed and before the feature itself (Release B) is deployed.
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- Have an inventory PO for "PR-TP-D-11 Vendor" with 2 "PR-TP-D-11 Belt" at $15.00, 1 of them received on vendor invoice "PR-TP-D-11-INV" ($15.00).
- Have the "before" pictures of the four screens in the steps (attached to this test). They were taken on staging before the preparation version was deployed there.
- Compare under the same conditions as the pictures: same location, same user, and the same app time zone and browser time zone (America/Edmonton).
- Open each "before" picture side by side with the live screen, in the same sitting, and take a screenshot of both sides.

1. Click "Parts" in the top menu.
   - The Parts left navigation shows the same items as in the "before" picture.
   - There is no "Tasks" and no "New" pill.
2. Click "Purchase Orders" in the left navigation.
   - The list shows the same columns and the same row for "PR-TP-D-11 Vendor" as in the "before" picture.
3. Open the PO for "PR-TP-D-11 Vendor".
   - PO detail shows the same buttons, lines and amounts as in the "before" picture, still with today's back arrow.
4. Click "Vendor Invoices" in the left navigation.
   - The list shows the same columns as in the "before" picture, and "PR-TP-D-11-INV" with $15.00.

### Keep QuickBooks bills complete and recoverable

**With no accounting connected, a new vendor invoice never shows QB Unexported**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-TP-D-09 Vendor".
- Have a placed inventory PO for "PR-TP-D-09 Vendor" with 1 "PR-TP-D-09 Belt" at $15.00, nothing received.

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
2. Click "Receive" on the row of the PO for "PR-TP-D-09 Vendor".
   - Receive Parts opens with "PR-TP-D-09 Belt".
3. Type "PR-TP-D-09-INV" in "Vendor Invoice #".
   - The number shows.
4. Type 1 in "Qty Received".
   - Total reads $15.00 (1 × $15.00).
5. Click "Receive Parts (1)".
   - The receipt saves.
   - No message about QuickBooks shows.
6. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
7. Type "PR-TP-D-09-INV" in the search box.
   - "PR-TP-D-09-INV" shows as Unpaid, $15.00.
   - The row has no "QB Unexported" badge and no "Retry".

### Keep Accounting Hub bills and credits aligned

**A payment run skips a vendor invoice held after the run was scheduled**

Preconditions:

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data', and who can also create Accounting Hub payment runs.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-TP-D-10 Vendor".
- Have a placed inventory PO for "PR-TP-D-10 Vendor" with 2 "PR-TP-D-10 Filter" at $50.00, and 1 "PR-TP-D-10 Hose" added to it with no cost.
- Have vendor invoice "PR-TP-D-10-A" with the 2 filters received, $100.00 (2 × $50.00), unpaid and posted.
- Have vendor invoice "PR-TP-D-10-B" from the same vendor, $30.00, unpaid and posted.
- In Accounting Hub, have a vendor payment run with both vendor invoices, scheduled for the next day and not yet carried out.

1. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
2. Type "PR-TP-D-10-A" in the search box.
   - "PR-TP-D-10-A" shows as Unpaid with "Posted".
3. Click the row's "⋮".
   - The menu shows "Continue Receiving".
4. Click "Continue Receiving".
   - Receive Parts opens for "PR-TP-D-10-A".
5. Type 1 in "Qty Received" for the hose, leaving its Cost box blank.
   - The Cost box shows "Cost missing".
6. Click "Receive Parts (1)".
   - The receipt saves, and "PR-TP-D-10-A" shows "Needs Export Review" on Vendor Invoices.
7. The next day, after the run was carried out, open the run in Accounting Hub.
   - "PR-TP-D-10-B" is paid, $30.00.
   - "PR-TP-D-10-A" is not paid.
8. In ShopView, search "PR-TP-D-10" in "Vendor Invoices".
   - "PR-TP-D-10-B" shows as Paid.
   - "PR-TP-D-10-A" shows as Unpaid.

### Expose truthful vendor invoice line destinations

**API: a deleted vendor invoice leaves list, detail and updates**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have vendor invoices "PR-TP-D-12-A" and "PR-TP-D-12-B" from "PR-TP-D-12 Vendor", $20.00 each, unpaid. Note the time.
- After that time, have "PR-TP-D-12-A" deleted in ShopView with "Delete Vendor Invoice", and the invoice date of "PR-TP-D-12-B" changed and saved.

1. Read the vendor invoice list with GET /api/v1/vendor-invoices.
   - "PR-TP-D-12-B" is listed and "PR-TP-D-12-A" is not.
2. Read "PR-TP-D-12-A" by its id with GET /api/v1/vendor-invoices/[id].
   - The call answers 404, not found.
3. Read the updates since the noted time with GET /api/v1/vendor-invoices?updated_since=….
   - "PR-TP-D-12-B" is returned.
   - "PR-TP-D-12-A" is not returned in any form: updates do not report deletions.

**API: a vendor invoice cancelled as not separate leaves list and updates**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Use two locations that share the same company books.
- Have vendor invoice "PR-TP-D-13-88" from "PR-TP-D-13 Vendor" at the first location, and the same number at the second location held as "Duplicate invoice number waiting for confirmation". Note the time and the id of the held one.
- After that time, have the held one cancelled in ShopView with "Not A Separate Vendor Invoice".

1. Read the vendor invoice list with GET /api/v1/vendor-invoices.
   - The first location's vendor invoice is listed and the cancelled one is not.
2. Read the cancelled one by its id with GET /api/v1/vendor-invoices/[id].
   - The call answers 404, not found.
3. Read the updates since the noted time with GET /api/v1/vendor-invoices?updated_since=….
   - The cancelled vendor invoice is not returned in any form.

**API: the correction history lists every move of a line in order**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have 1 "PR-TP-D-14 Radiator" at $200.00 received for work order A ("PR-TP-D-14 Customer A") on vendor invoice "PR-TP-D-14-INV".
- Have it moved in ShopView to work order B ("PR-TP-D-14 Customer B"), and after that to Inventory. Note who moved it and when.

1. Read the corrections of "PR-TP-D-14-INV" with GET /api/v1/vendor-invoices/[id]/corrections.
   - Two corrections are returned, in the order they happened.
   - The first goes from work order A to work order B, quantity 1; the second goes from work order B to Inventory, quantity 1.
   - Each names the vendor invoice line, who made the change and when, in UTC.
2. Read "PR-TP-D-14-INV" with GET /api/v1/vendor-invoices/[id].
   - "destinations" shows Inventory, quantity 1.
   - "original_source" still shows work order A.
   - The total is $200.00.
   - The corrections are not part of this answer.

**API: a 100-character invoice number is accepted, 101 is refused**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have two placed inventory POs for "PR-TP-D-15 Vendor", each with 1 "PR-TP-D-15 Belt" at $15.00, nothing received.
- Have a number of exactly 100 characters (number 1) and another of exactly 101 characters (number 2) ready to paste.

1. Receive the first PO with POST /api/v1/purchase-orders/[id]/receive and number 1.
   - The receipt is accepted, and the vendor invoice is returned with all 100 characters.
2. Receive the second PO with POST /api/v1/purchase-orders/[id]/receive and number 2.
   - The call is refused with status 422 and a message about the vendor invoice number's length.
3. In ShopView, open the second PO.
   - Nothing is received on it.

**API: receiving more than ordered is accepted without a question**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have a placed inventory PO for "PR-TP-D-16 Vendor" with 4 "PR-TP-D-16 Filter" at $5.00, nothing received. Note its In Stock.

1. Receive 5 filters with POST /api/v1/purchase-orders/[id]/receive, vendor invoice number "PR-TP-D-16-INV".
   - The receipt is accepted; no confirmation is asked for.
2. In ShopView, open vendor invoice "PR-TP-D-16-INV".
   - It shows 5 filters, $25.00 (5 × $5.00).
3. In ShopView, open the inventory part "PR-TP-D-16 Filter".
   - In Stock is 5 more than noted.

**API: two vendors can use the same vendor invoice number**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have a placed inventory PO for "PR-TP-D-17 Vendor A" and one for "PR-TP-D-17 Vendor B", each with 1 "PR-TP-D-17 Belt" at $15.00, nothing received.

1. Receive Vendor A's PO with POST /api/v1/purchase-orders/[id]/receive, vendor invoice number "PR-TP-D-17-INV".
   - The receipt is accepted.
2. Receive Vendor B's PO with POST /api/v1/purchase-orders/[id]/receive and the same number.
   - The receipt is accepted: the same number from another vendor is not a duplicate.
3. In ShopView, search "PR-TP-D-17-INV" in "Vendor Invoices".
   - Two vendor invoices are listed, one per vendor, $15.00 each.

**API: a moved line brings its vendor invoice into the updates**

Preconditions:

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have 1 "PR-TP-D-18 Radiator" at $200.00 received for work order A ("PR-TP-D-18 Customer A") on vendor invoice "PR-TP-D-18-INV". Note the time.
- After that time, have the part moved in ShopView to work order B ("PR-TP-D-18 Customer B").

1. Read the updates since the noted time with GET /api/v1/vendor-invoices?updated_since=….
   - "PR-TP-D-18-INV" is returned.
   - The radiator line comes with its line id, its original source (work order A) and its destination (work order B), and no other line details.

## 6. New questions for Ammar (9)

### 1. Deleting a PO that was already open on release day: do its parts go back to Tasks?

Your answer of 21 December and the tech plan say different things. Which one do engineers build?

- a) My answer of 21 December stands: the job part goes back to the Tasks tab it belongs on (for example Auth To Order), as with any other PO. Engineering drops the release-day exception. **Recommended:** It is the newer answer, and the part does not disappear from Tasks while it still has to be bought.
- b) The exception stays as written in S15-R31: the parts return to no Tasks tab. The 21 December answer is withdrawn.

Your answer to PRD Validation question 3 (21 Dec 2026): "S15-R31 predates the Dec 18 decision that release-day POs show on the Receive tab (S15-R5). Deleting one follows S5-R14 like any PO: job parts go to the tab S1-R29 gives them, and inventory lines leave the PO." The PRD, S15-R31, and the tech plan still say: "None return to a Tasks tab, for work-order, part-sale and inventory lines alike." Example: PO S2-48295 was open on release day. Its radiator is received, its hose is not. Staff delete the PO. By your answer the hose is on Auth To Order again. By the plan it is on no Tasks tab, so nobody sees it still has to be bought. Our four tests follow your answer.

Tests: [C10006895](https://tms.shopview.com/cases/10006895) Release-day PO: Delete PO keeps the received part, rest goes to Auth To Order; [C10007425](https://tms.shopview.com/cases/10007425) Deleting a release-day PO sends its work-order part back to Auth To Order; [C10007426](https://tms.shopview.com/cases/10007426) Deleting a release-day PO sends its part-sale part back to Auth To Order; [C10007427](https://tms.shopview.com/cases/10007427) Deleting a release-day PO with an inventory line puts nothing on Tasks

### 2. US QuickBooks companies: the bill is sent with no tax, as today. Is that in the plan?

You answered on 21 December that US QuickBooks companies keep today's behaviour, with no tax on the bill. The tech plan describes one bill with tax for everyone. Does your answer stand?

- a) Yes. For a US QuickBooks company no tax is sent, as today. Outside the US ShopView sends its own tax. Engineering adds the US exception. **Recommended:** It keeps US bills working as they do today.
- b) No. US bills carry the vendor invoice tax too.

Your answer to PRD Validation question 9 (21 Dec 2026): "outside the US: ShopView sends its own tax on new and updated bills, as S17-R2 says… For US QuickBooks companies we keep today's behaviour: no tax is sent, since US bills have no tax." The tech plan says: "The QuickBooks bill has the same total, part lines, tax, freight and vendor charge amounts as the ShopView vendor invoice, each on its mapped account." No exception for US companies is written. Example: 3 brake pads at $40.00 and $6.00 tax. Canada: the bill is $126.00. US: the bill is $120.00 with no tax. We test both countries, following your answer.

Tests: [C10007469](https://tms.shopview.com/cases/10007469) A received vendor invoice makes one QuickBooks bill with the same total; [C10007779](https://tms.shopview.com/cases/10007779) A US QuickBooks company still gets its bill with no tax, as before

### 3. Can a part with no vendor still be ordered from the work order?

The PRD says yes, as today. The tech plan says an order without a vendor is refused. Which is right on the work order's Order button?

- a) It can be ordered. It then shows on the Receive tab with "Vendor Missing", and staff choose the vendor when they receive it. Only Tasks asks for the vendor first. **Recommended:** It is what S4-R15 says and how the app works today.
- b) The work order's Order button also refuses it until a vendor is chosen (please give the message).

S4-R15: "A part with no vendor can be ordered, as today, and staff choose its vendor in Receive (S6-R2)." The tech plan, in the part about placing orders, says: "Reject missing vendor for placement". It may be meant for Tasks only, where S1-R25 already greys out Order for such a part, but it does not say so. Example: work order S2-1057 has an approved hose with no vendor, and staff click its blue Order button. Our test follows the PRD.

Tests: [C10006830](https://tms.shopview.com/cases/10006830) A part with no vendor can be ordered and gets its vendor in Receive

### 4. Stock added with "Add Part" on a work order's PO: same PO or an inventory PO?

On a work order's PO, staff click Add Part and leave Destination on Inventory. Where does the new line go?

- a) On a separate inventory PO, and its number is shown. **Recommended:** S2-R11 keeps stock and job parts on different POs, and it matches your answer for a part that belongs to a different job.
- b) On the work order's PO that is open.

S2-R29: "Destination starts as Inventory (S3-R23); staff choose the PO's work order or part sale, or another, and the new line goes on the PO and on the job chosen." S2-R11: "Keep job parts on their work-order PO and inventory parts on a separate inventory PO". Your comment of 22 Dec 2026 (question 3) says a part for a different job goes on that job's own PO; it does not mention stock. Example: on PO S2-1057, which holds a radiator for work order S2-1057, staff add 4 filters for stock.

Tests: new test "Add Part left on Inventory from a work order's PO"

### 5. Open API: are freight and vendor charges part of this release?

You answered on 21 December that freight and each vendor charge are returned with the vendor invoice. The ticket for it (SV-14670) does not list them. Are they still in this release?

- a) Yes. Add them to SV-14670 or to the separate ticket for hold status and placed state. **Recommended:** It is your 21 December answer. Without them another system reads a total it cannot explain.
- b) No, later. The test waits until then.

Your answer to PRD Validation question 10 (21 Dec 2026): "Total stays the amount owed, as it is today. Freight and each vendor charge are returned too…" SV-14670 as rewritten on 23 Dec 2026 lists POs, destinations, corrections, receiving and errors, with no freight or vendor charge. Example: a filter $100.00, freight $15.00 and a fuel surcharge of $5.00. Another system reads the total $120.00, but only $100.00 of lines.

Tests: [C10007796](https://tms.shopview.com/cases/10007796) API: vendor invoice total is the amount owed, with freight and each charge

### 6. A deleted vendor invoice that QuickBooks refused to delete: where do staff retry?

The vendor invoice is gone from ShopView's list, so its row and its Retry button are gone too. Where do staff see the refused delete and retry it?

- a) On Reports › QB Unexported, with the reason and a Retry button (please give the words of the reason). **Recommended:** That page exists today and does not need the vendor invoice's row.
- b) The row stays on Vendor Invoices, with the badge and Retry, until QuickBooks accepts the delete.

Your comment of 22 Dec 2026 (question 6): "If QuickBooks refuses a delete after the check passed, keep a retryable delete in QB Unexported without restoring stock." S17-R4: "On Vendor Invoices, its Status cell shows a QB Unexported badge, with the reason and a Retry button under it." Example: vendor invoice 88524 is deleted in ShopView and QuickBooks then refuses. Staff look for it on Vendor Invoices and it is not there.

No test waits on this.

### 7. Quick Receive for a job, for staff without See Financial Data: can it happen at all?

S6-R46 says what the Sell Price of a job line is for these staff. Since your comment of 22 December, adding a part to a job also needs the job's ordering permission. As we read the app's code (not seen on screen), that permission always switches See Financial Data on. So nobody could be in this situation. Is that right?

- a) Yes. The role editor stays as it is today, and S6-R46 and S6-R50 apply only to Inventory lines for these staff. The test for a job line is removed. **Recommended:** It protects amounts as today and needs no new work.
- b) No. The role editor will allow Order parts without See Financial Data, and the test stays.
- c) No. For these staff Quick Receive does not ask for the ordering permission.

S6-R46: "For staff without See Financial Data, the Sell Price takes the part's sell price, or $0.00, as Add Part does today, and the first cost entered prices it". Your comment (question 2): "Adding a part to a job this way needs that job's ordering permission as well as Vendor and order management › Create & Edit (for a part sale, Part sales › Create & Edit)." This goes with the question on staff without See Financial Data. Example: a pad arrives for work order S2-1057. In Quick Receive, a user without See Financial Data is offered only Inventory, so the sell price rule for a job line never applies.

Tests: [C10006994](https://tms.shopview.com/cases/10006994) A Quick Receive job line without See Financial Data is priced at its first cost

### 8. A correction waiting because its month is closed: which date does it get?

Two sentences in the PRD give different dates. Which one is right?

- a) The first open period. **Recommended:** The rule for corrections (S9-R13) and the tech plan both say it.
- b) The day staff made the edit.
- c) The day of the edit while it waits, and the first open period once it is confirmed.

S9-R13: "A correction affecting a closed period is dated in the first open period". S13-R52: "The held change is dated on the day of the edit, in the vendor invoice location's time zone." The tech plan says: "A closed-period correction is held for confirmation in the first open period". Example: November is closed, December and January are open. On January 8 staff correct a November vendor invoice by $10.00. The first sentence puts the $10.00 in December, the second in January. The date also decides which month cannot be closed while the correction waits.

Tests: [C10007069](https://tms.shopview.com/cases/10007069) A closed-period cost change waits and leaves Avg Cost as it was; [C10007070](https://tms.shopview.com/cases/10007070) Confirm Correction posts a held closed-period correction; [C10007281](https://tms.shopview.com/cases/10007281) A correction in a closed period waits for confirmation; new test "A raised quantity in a closed period moves nothing before it is confirmed"; new test "Confirming a raised quantity in a closed period moves the stock once"

### 9. Deleting a vendor invoice that someone else has just paid: which message shows?

The vendor invoice must not be deleted. Which message do staff see?

- a) The yellow alert "This invoice changed. Refresh to see the latest details. Your entries will be kept." **Recommended:** It says what happened. After the refresh, Delete Vendor Invoice is no longer offered.
- b) "The vendor invoice could not be deleted." with Try Again.
- c) Another message (please give the words).

S13-R57 gives the message for a delete that fails, with a Try Again button. S13-R11 gives the message for an invoice that changed while someone had it open. The tech plan asks engineers to test a payment and a delete at the same moment, but names no message. Example: Dana has the "Delete vendor invoice 88524?" question open. Sam pays the vendor invoice. Dana clicks "Delete Vendor Invoice". Try Again could never work here. The same goes for a return made in the meantime.

Tests: new test "Delete Vendor Invoice is refused when it was paid in the meantime"; new test "Delete Vendor Invoice is refused when a return was made in the meantime"
