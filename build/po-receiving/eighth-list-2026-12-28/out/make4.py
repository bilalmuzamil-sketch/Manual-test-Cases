"""Group 4: tests from Ammar's PRD comment 1105920184 of 28 Dec 2026, 22:05 UTC."""
import json
Q='PRD comment 1105920184 by Ammar Mughamis, 28 Dec 2026, item '
AU='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'
L='Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").'; LR='The Vendor Invoices list opens.'
T='Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").'; TR='Tasks opens on the "Requested" tab.'
W='Work at one location for the whole test.'
def t(key,folder,title,pre,pairs,refs,points,src,why,basis):
    return dict(key=key,action='create',tms_id=None,folder_path='PO and Receiving > '+folder,pictures=[],no_manual=False,_worker='F8-4',title=title,preconditions=pre,steps=[a for a,_ in pairs],
      expected=[{'step':i,'results':(b if isinstance(b,list) else [b])} for i,(_,b) in enumerate(pairs,1)],automation=AU,refs=refs,points=points,source=src,why=why,basis=basis,held=False,hold_reason=None)
k='PR-F8-4-01'
A=t(k,'Keep QuickBooks bills complete and recoverable','While a vendor invoice is being sent it shows Syncing… and no Retry',[
 "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.",
 'Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).',
 f'Have a vendor created for this test, "{k} Vendor", with no default tax, that also exists in the QuickBooks test company.',
 f'Have two unpaid vendor invoices from "{k} Vendor", "{k}-ONE" and "{k}-TWO", each for 1 "{k} Filter" at $80.00 with $15.00 vendor freight (total $95.00), that could not be sent to QuickBooks because the Freight account was not mapped.',
 'Make sure the Freight account is now mapped in Administration › Integrations › QuickBooks.',
 'The sending can take only a few seconds, so watch the status right after each click on "Retry".'],[
 (L,LR),(f'Open vendor invoice "{k}-ONE".','The page shows "QB Unexported" with "Retry" under it.'),
 ('Click "Retry" on the page.',['"Syncing…" shows on the page while the bill is being sent.','"Retry" does not show while "Syncing…" shows.']),
 ('Refresh the page once "Syncing…" is gone.','The page shows "Posted" beside Unpaid.'),
 (L,LR),(f'Type "{k}-TWO" in the search box.','The row shows "QB Unexported" with "Retry" under it.'),
 ('Click "Retry" on the row.',['"Syncing…" shows on the row while the bill is being sent.','"Retry" does not show while "Syncing…" shows.']),
 ('Refresh the page once "Syncing…" is gone.','The list opens again.'),
 (f'Type "{k}-TWO" in the search box.','The row shows "Posted" beside Unpaid.')],
 'SV-13730 (S17-R4) SV-13726 (S13-R62)',['C105'],Q+'105: "The vendor invoice page and the Vendor Invoices list use the same words: "QB Unexported" with the reason and Retry, "Posted" once sent, and "Syncing…" while it is being sent. … Retry doesn\'t show while "Syncing…" shows."','No test checks what shows while a vendor invoice is being sent.',['S17-R4','S13-R62'])
k='PR-F8-4-02'
B=t(k,'Hold estimates and confirm actual placement','A Draft line saved with 3 still gives 5 ordered from the work order',[
 "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.",
 W,"Make sure Settings → Work Orders → 'Require Ordering Parts' is on.","Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.",f'Have a vendor created for this test, "{k} Vendor".',
 f'Have a work order created for this test for customer "{k} Customer" whose PO has "{k} Belt" (quantity 1, cost $5.00) ordered from "{k} Vendor", nothing received (this PO has the number of the work order, note it), plus a Draft line "{k} Hose" (quantity 5, cost $10.00, sell price $20.00, vendor "{k} Vendor") added with "Add Part" on that PO for the same work order and not ordered.'],[
 (T,TR),('Click the "Auth To Order" tab.','The Auth To Order tab opens.'),(f'Type "{k}" in Search.','The work order group is listed.'),
 ('Expand the work order group.',f'"{k} Hose" shows Qty 5.'),(f'Type 3 in the Qty cell of "{k} Hose".','"Unsaved" shows on the row.'),('Click "Save" on the row.','The row saves with Qty 3.'),
 ("Open the work order from the group's number link.",'The work order opens.'),('Click the "Parts" tab.',f'"{k} Hose" still shows quantity 5, with an "Order" button.'),
 (f'Click "Order" in the "{k} Hose" row.',f'"{k} Hose" shows "Awaiting" with quantity 5.'),
 ('Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Purchase Orders list opens.'),("Type the noted number in the list's search.",'One PO is listed.'),('Open it.',['PO detail opens.',f'"{k} Hose" has 5 ordered in total, not 8 (3 + 5).',f'No "{k} Hose" line shows "Draft".']),
 (T,TR),('Click the "Auth To Order" tab.','The Auth To Order tab opens.'),(f'Type "{k}" in Search.','"No parts match your search." shows.')],
 'SV-13717 (S4-R15) SV-13716 (S2-R18)',['C116'],Q+'116: "If the part already has a Draft PO line with 3, the PO must end up with 5 ordered in total, not 3 plus 5, and nothing stays on Auth To Order."','The other tests on this never start from a part that is already a Draft on its PO.',['S4-R15','S2-R18'])
k='PR-F8-4-03'; n='F8403-88'
H=[(T,TR),('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),("Open the group that holds this test's part, with the group's arrow.",f'"{k} Filter" is listed with 3 to receive.'),(f'Tick "{k} Filter".',f'"{k} Filter" is ticked.'),('Click "Receive".','Receive Parts opens with "Qty Received" 3.'),(f'Type "{n}" in "Vendor Invoice #".',f'"Vendor Invoice #" reads "{n}".'),
 ('Click "Receive Parts (1)".','"This vendor invoice number is already used at another location." shows and the receipt saves.'),(L,LR),(f'Type "{n}" in the search box.',['The row reads Pending/Held, $60.00 (3 × $20.00).','"Duplicate invoice number waiting for confirmation" shows.'])]
D=t(k,'Keep one vendor invoice across POs','An unconnected location is checked against two different company books',[
 "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at all three locations.",
 'Use three locations of one organization, called the first, the second and the third location below: the first is connected to QuickBooks, the second is connected to Accounting Hub, the third is connected to neither.',
 f'Have a vendor created for this test, "{k} Napa", with no default tax, used at all three locations.',
 f'At the first location, have unpaid vendor invoice "{n}" from "{k} Napa" saved for any part.',f'After that, at the second location, have unpaid vendor invoice "{n}" from "{k} Napa" saved for any part. Neither of the two is held.',
 f'At the third location, have a placed inventory PO for "{k} Napa" with "{k} Filter" (quantity 3, cost $20.00), nothing received. Work at the third location.'],H+[
 ('Switch to the first location.',"The first location's records show."),(L,LR),(f'Open vendor invoice "{n}".','The vendor invoice opens.'),('Click "Edit Vendor Invoice".','The page turns into the form.'),(f'Change the number to "{n}-A".',f'The number reads "{n}-A".'),('Click "Save Vendor Invoice".',f'"Vendor Invoice {n}-A saved." shows.'),
 ('Switch to the third location.',"The third location's records show."),(L,LR),(f'Open vendor invoice "{n}".','"Duplicate invoice number waiting for confirmation" still shows, because the second location still uses the number.')],
 'SV-13726 (S13-R18 S13-R19)',['C118'],Q+'118: "One group per location isn\'t enough: a location with no connection must match two connected locations that aren\'t compared with each other." and item 117: "If a third location still has that number, the hold stays."','The other tests use two locations at a time or three with no connection, so a mix of company books was not covered.',['S13-R18','S13-R19'])
k='PR-F8-4-04'
E_=t(k,'Gather and follow parts needs','Switching location with an unsaved edit shows the browser\'s own warning',[
 "Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work order lines → Create & Edit' and 'See Financial Data' at two locations.",
 "Make sure Settings → Work Orders → 'Require Ordering Parts' is on at the first location.",f'Have a vendor created for this test, "{k} Vendor".',
 f'At the first location, have a work order for customer "{k} Customer" with one approved line holding part "{k} Hose" (quantity 2, vendor "{k} Vendor", cost $25.00, sell price $40.00), not ordered. Work at the first location.'],[
 (T,TR),('Click the "Auth To Order" tab.','The Auth To Order tab opens.'),(f'Type "{k}" in Search.','The work order group is listed.'),('Expand the work order group.','The hose shows $25.00.'),(f'Type 26.00 in the Cost cell of "{k} Hose".','"Unsaved" shows on the row.'),
 ('Switch to the second location.',["The browser's own warning asks whether to leave the page.",'The question "You have unsaved changes on 1 line." does not show.']),
 ('Choose to leave.',"The second location's records show."),('Switch back to the first location.',"The first location's records show."),
 (T,TR),('Click the "Auth To Order" tab.','The Auth To Order tab opens.'),(f'Type "{k}" in Search.','The work order group is listed.'),('Expand the work order group.','The hose shows the saved $25.00. The unsaved $26.00 is gone.')],
 'SV-13715 (S1-R52 S1-R53)',['C144'],Q+'144: "Leaving Tasks by reload, close or location switch (S1-R52, S1-R53). With unsaved rows, the browser\'s own leave warning shows, not the ShopView question. If staff leave, the unsaved edits are dropped."','Only a reload is tested today, not a switch of location.',['S1-R52','S1-R53'])
json.dump([A,B,D,E_],open('DRAFTS-4.json','w'),ensure_ascii=False,indent=1); json.dump({'retire':[]},open('POINTS-4.json','w'))
