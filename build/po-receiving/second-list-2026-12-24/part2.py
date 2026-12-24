# The 49 answers read on 24 Dec after the first 17 + 11. Run by build.py (exec), uses its helpers.
def R(k,*pairs):
    """replace several texts in one existing test, each must be found"""
    c=copy.deepcopy(D[k]); x=[c['preconditions'],c['steps'],c['expected']]
    for a,b in pairs:
        s=json.dumps(x,ensure_ascii=False); a_,b_=json.dumps(a,ensure_ascii=False)[1:-1],json.dumps(b,ensure_ascii=False)[1:-1]
        assert a_ in s,(k,a); x=json.loads(s.replace(a_,b_))
    return x
def U(k,why,pairs=(),pre=None,steps=None,exp=None,tail=(),cut=None,**ch):
    """update: replace texts, then cut to the first n steps, then add (step, result) pairs"""
    p,s,e=R(k,*pairs)
    if cut is not None: s,e=s[:cut],e[:cut]
    for a,b in tail: s.append(a); e.append({'step':len(s),'results':b if isinstance(b,list) else [b]})
    if steps: s=steps
    if exp: e=exp
    upd(k,why,preconditions=pre or p,steps=s,expected=e,**ch)
def N(k,like,why,title,folder,refs,pre,st,held=False,pictures=(),**ch):
    """new test; st = list of (step, result or [results])"""
    new(k,like,why,folder=folder,title=title,refs=refs,pictures=list(pictures),preconditions=pre,steps=[a for a,_ in st],expected=E(*[b for _,b in st]),held=held,**ch)
def role(*r): return "Sign in as a user whose role has "+', '.join("'%s'"%x for x in r[:-1])+(" and " if len(r)>1 else '')+"'%s'."%r[-1]
VV,VC,VD='Vendor and order management → View','Vendor and order management → Create & Edit','Vendor and order management → Delete'
WV,WC,WO_,WL,SFD='Work orders → View','Work orders → Create & Edit','Work orders → Order parts','Work order lines → Create & Edit','See Financial Data'
ONE='Work at one location for the whole test.'
RO="Make sure Settings → Work Orders → 'Require Ordering Parts' is on."
OPT=('Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").','Tasks opens on the "Requested" tab.')
OPV=('Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Vendor Invoices list opens.')
OPP=('Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Purchase Orders list opens.')
F=dict(s1='Gather and follow parts needs',s2='Order work-order parts and inventory',s3='Obtain and share the PO reference',s4='Hold estimates and confirm actual placement',s5='Correct preparation and resolve actual commitments',s6='Receive actual quantities in one flow',s8='Receive when a packing slip comes before the vendor invoice',s11='Show work-order freight and vendor extras',s13='Keep one vendor invoice across POs',s15='Find POs and trace purchasing history',s17='Keep QuickBooks bills complete and recoverable',st='To be Run On Staging')

# --- question 1
U('PR-S1-16','Question 1: the line menu\'s "Authorization required" takes the approval back; the ordered part stays on Receive and shows Awaiting with Receive on the work order.',
  [("'Work order lines → Create & Edit' and 'See Financial Data'.","'Work order lines → Create & Edit', 'Full View' (under Work order lines) and 'See Financial Data'.")],
  steps=['Click the "⋮" on the approved line.','Click "Authorization required".','Click the "Parts" tab.','Click "Parts" in the top menu.','Click "Tasks" under "Supply Chain" in the Parts left navigation.','Click the "Receive" tab.','Type "PR-S1-16" in Search.','Expand the work order group.'],
  exp=E('The line\'s menu opens and lists "Authorization required".','The line shows that it needs approval again. No message blocks the change, because nothing has been received.','"PR-S1-16-HOSE" still shows "Awaiting" with "Receive".','The Parts page opens.','Tasks opens on the "Requested" tab.','The Receive tab opens.','The work order group for "PR-S1-16 Customer" is listed.','"PR-S1-16-HOSE" is listed with quantity 2.'),
  title='An ordered part stays on Receive when its line needs approval again')
# --- question 5
U('PR-S1-95','Question 5: the row is locked until the save finishes.',title='A Tasks row is locked while its save is still running',cut=6,
  tail=[('Before the save finishes, click in the Qty cell of "PR-S1-95-HOSE" and type 3.','The row is locked: nothing can be typed and Qty stays 2.'),
        ('Wait until the save finishes.','The row shows the saved cost $26.00 and Qty 2, and "Unsaved" is gone.'),
        ('Type 3 in the Qty cell of "PR-S1-95-HOSE".','Qty shows 3 and "Unsaved" shows: the row can be edited again.')])
U('PR-S2-11','Question 5: the table is locked until the order finishes.',title='The Tasks table is locked while Order is still saving',cut=6,
  tail=[('Before the order finishes, tick "PR-S2-11-BELT".','The table is locked: "PR-S2-11-BELT" does not get ticked.'),
        ('Wait until the order finishes.','"PR-S2-11-HOSE" is no longer on the Auth To Order tab. "PR-S2-11-BELT" is still listed: only the hose was ordered.'),
        ('Tick "PR-S2-11-BELT".','"PR-S2-11-BELT" is ticked: the table works again.')])
# --- question 6
U('PR-S1-105','Question 6: the browser\'s own leave warning shows; leaving drops the unsaved edit.',title='Reloading warns first, and leaving drops the unsaved edit',cut=5,
  tail=[('Reload the browser page.',"The browser's own warning asks whether to leave or reload the page."),
        ('Choose to stay on the page (the button that cancels the reload).','The page stays open with $26.00 and "Unsaved" still showing.'),
        ('Reload the browser page again.',"The browser's own warning shows again."),
        ('Choose to leave or reload.','The page reloads.'),
        ('Click the "Auth To Order" tab.','The tab opens.'),('Type "PR-S1-105" in Search.','The group is listed.'),
        ('Expand the work order group.','The hose shows the saved $25.00. The unsaved $26.00 is gone.')])
# --- question 9
U('PR-S1-131','Question 9: a technician is someone whose role has Tech View; both ways of asking for a part on the work order count as a technician\'s request.',
  [('where a technician user "PR-S1-131 Tech" requested part "PR-S1-131-LAMP" (vendor "PR-S1-131 Vendor", quantity 1, no sell price) and nobody else acted on it.','that a technician can open.'),
   ('Start on the Parts page (top menu "Parts").','Have a technician user, "PR-S1-131 Tech", whose role has \'Tech View\' (under Work order lines), signed in through a private browser window. As this technician, open the work order, click the line\'s "⋮", click "Request part" and send a New Part Request for part "PR-S1-131-LAMP", quantity 1. Then use "+ Add Part" under the line\'s parts to add part "PR-S1-131-BULB", quantity 1. Nobody else has changed these two parts.')],
  steps=[OPT[0],'Click the "Assignee" chip.','Tick "Unassigned".','Type "PR-S1-131" in Search.','Expand the work order group.'],
  exp=E(OPT[1],'The menu opens and lists "Unassigned".','The chip reads "Assignee: Unassigned".','The work order group for "PR-S1-131 Customer" is listed.','Both "PR-S1-131-LAMP" and "PR-S1-131-BULB" are listed: a technician\'s request does not make an assignee.'))
k='PR-A2-13'
N(k,'PR-S1-126','Question 9: when staff with Full View add a part, they become its assignee. No test covered this.','Staff who add a part on the work order become its assignee',F['s1'],'SV-13715 (S1-R22)',
  [role(VV,VC,WV,WL,'Full View')+' Full View sits under Work order lines. Note your own name.',RO,ONE,f'Have a work order created for this test for customer "{k} Customer" with one line that is not approved and no parts. Open it.'],
  [('Click "+ Add Part" under the line.','A new part row opens.'),(f'Type "{k}-LAMP" as the part number.','The part number shows.'),('Type 1 as the quantity.','The quantity shows 1.'),('Save the part.',f'"{k}-LAMP" is listed on the line.'),
   OPT,('Click the "Assignee" chip.','The menu opens.'),('Tick your own name.','The chip shows your name.'),(f'Type "{k}" in Search.','The work order group is listed: you are the assignee.')])
# --- question 17
U('PR-S2-57','Question 17: a part already placed or received isn\'t offered; staff can still add a new part line if the job needs more.',title='A part already ordered is not offered again in Add Part on a PO',
  pre=[role(VV,VC,WV,WO_,SFD),RO,ONE,'Have a vendor named "PR-S2-57 Vendor".','Have a work order for customer "PR-S2-57 Customer" with one approved line, "PR-S2-57 Line", holding two parts from "PR-S2-57 Vendor": "PR-S2-57-HOSE" (quantity 1), ordered on its placed PO and not received, and "PR-S2-57-CAP" (quantity 1), ordered and already received.','Start on the detail page of the work order\'s PO.'],
  steps=['Click "Add Part".','In "Destination", choose the work order of "PR-S2-57 Customer".','Click in the part number box and look through the parts it offers.','Type "PR-S2-57-CLAMP" as a new part number.','Type 1 in "Quantity".','Save the new part.'],
  exp=E('The add-part row opens.','"Destination" shows the work order.','The job\'s "PR-S2-57-HOSE" and "PR-S2-57-CAP" are not offered as parts still to order, so they can\'t be bought twice.','The row shows "PR-S2-57-CLAMP".','Quantity shows 1.',['"PR-S2-57-CLAMP" is added to the PO.','"PR-S2-57-HOSE" is still on the PO once, quantity 1.']))
# --- question 23
U('PR-S5-62','Question 23: the credit isn\'t offered for a part the customer was already credited for.',title='A part already credited to the customer is not offered for credit again',
  pre=[role(WV,WO_,VC,'Invoicing & payments → View','Invoicing & payments → Create & Edit',SFD),ONE,'Have a vendor created for this test, "PR-S5-62 Vendor".','Have a paid work order created for this test for customer "PR-S5-62 Customer" with two received parts from "PR-S5-62 Vendor": "PR-S5-62 Filter" (quantity 1) and "PR-S5-62 Belt" (quantity 1). The filter was credited to the customer with "Issue Credit", then ordered again and received. The belt was never credited.','Open the work order.'],
  steps=['Click the "Finance" tab.','Click the "⋮" on the invoice.','Click "Issue Credit".'],
  exp=E('The Finance tab opens with the paid invoice.','The menu opens and lists "Issue Credit".',['The list of parts to return opens.','"PR-S5-62 Belt" is offered.','"PR-S5-62 Filter" is not offered, although it was received again.']))
# --- question 24
U('PR-S4-11','Question 24: a Draft line is read-only and isn\'t saved for a user who can receive but not order.',title='A user who cannot order sees a Draft line read-only in Receive Parts',
  pre=["Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', and does not have 'Work orders → Order parts'.",ONE,RO,'Have a vendor created for this test, "PR-S4-11 Vendor".','Have a work order created for this test for customer "PR-S4-11 Customer" whose PO has two lines from "PR-S4-11 Vendor": "PR-S4-11 Belt" (quantity 1), ordered and not received, and "PR-S4-11 Hose" (quantity 2), a Draft line that is not ordered yet.',"Start on the work order's PO detail page."],
  steps=['Click "Receive".','Try to change "Qty Received" on the "PR-S4-11 Hose" line.','Type "PR-S4-11-INV" in "Vendor Invoice #".','Type 1 in "Qty Received" of "PR-S4-11 Belt".','Click "Receive Parts (1)".'],
  exp=E('Receive Parts opens with "PR-S4-11 Belt" and "PR-S4-11 Hose".','The "PR-S4-11 Hose" line is read-only: nothing can be typed.','"Vendor Invoice #" shows "PR-S4-11-INV".','"Qty Received" shows 1.',['The receipt saves and PO detail shows "PR-S4-11 Belt" as received.','"PR-S4-11 Hose" is still a Draft line with nothing received.']))
# --- question 29
U('PR-S3-52','Question 29 (i): the save completes and its message shows on the page underneath.',title='Closing New PO during the save still saves the PO',cut=8,
  pairs=[('The window closes','The window closes. The message "Saved PO [number] as ordered with PR-S3-52 Vendor." then shows on the Purchase Orders page.')],
  tail=[('Search the Purchase Orders list for "PR-S3-52 Vendor".','Exactly one PO is listed for "PR-S3-52 Vendor".'),('Open that PO.','It holds "PR-S3-52 Hose", quantity 1, and shows as ordered.')])
U('PR-S4-29','Question 29 (ii): the action waits for the save, then clears the flag.',title='Order Details Complete waits for the part to save, then clears the flag',cut=5,
  tail=[('While it is still saving, click "Order Details Complete".',['The action waits until the part is saved. No error shows.','Then the "Parts Missing" flag is gone.']),
        ('Open the PO from "Purchase Orders".',['The PO holds "PR-S4-29 Radiator", quantity 1.','"Parts Missing" does not show on it.'])])
U('PR-S5-18','Question 29 (iii): the refused cancel also shows the new balance in the dialog.',
  [('Nothing says the parts were cancelled.','The dialog now shows the new balance: 2 still to come. Nothing says the parts were cancelled.')])
# --- question 34
U('PR-S6-49','Question 34: the vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals; a sixth can\'t be typed.',title='A five decimal cost shows in full on the saved vendor invoice',cut=5,
  tail=[('Type a 7 after the 6 in the cost box.','The cost still reads $1.23456: a sixth decimal can\'t be typed.'),
        ('Type "PR-S6-49-22" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-49-22".'),('Click "Receive Parts (1)".','The receipt is saved.'),
        ('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),
        ('Open vendor invoice "PR-S6-49-22".','The line shows unit cost $1.23456 and line total $8.64 (7 × $1.23456, rounded to the cent).'),
        ('Click "Edit Vendor Invoice".','The cost box of "PR-S6-49 Washer" shows 1.23456.'),
        ('Type a 7 after the 6 in the cost box.','The cost box still shows 1.23456.')])
# --- question 37
U('PR-S6-59','Question 37: switching location in another tab triggers the message; staff close the window and start again.',title='Switching location in another tab stops the receipt from saving',cut=7,
  pairs=[('"PR-S6-59 Napa"), ordered and not received.','"PR-S6-59 Napa"), ordered and not received.')],
  tail=[('Click "Receive Parts (1)".',['The window reads "This receipt no longer matches the vendor or location you started from."','Nothing is saved.']),
        ('Click "Cancel".','A question asks "Discard entered details?".'),('Confirm that you want to discard.','The window closes.'),
        ('Switch the location back to "PR-S6-59 Location A".','The app works at "PR-S6-59 Location A".'),('Open "Tasks".','Tasks opens.'),('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),
        ("Open the group that holds this test's part, with the group's arrow.",'"PR-S6-59 Filter" is still listed with 1 to receive.'),
        ('Click "Receive" on the "PR-S6-59 Filter" row.','Receive Parts opens with "Vendor Invoice #" empty.'),('Type "PR-S6-59-02" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-59-02".'),
        ('Click "Receive Parts (1)".','The receipt saves at "PR-S6-59 Location A" and the filter leaves the "Receive" tab.')])
k='PR-A2-14'
N(k,'PR-S6-59','Question 37: the second thing that triggers this message. No test covered it.','A vendor changed by another user stops an open receipt from saving',F['s6'],'SV-13719 (S6-E2)',
  [role(VV,VC,WV,WO_,SFD),RO,ONE,f'Have two vendors created for this test, "{k} Napa" and "{k} Valley".',f'Have a work order for customer "{k} Customer" with part "{k} Filter" (quantity 1, cost $10.00, vendor "{k} Napa"), ordered and not received.','Have a second user with the same role signed in through a private browser window, on the detail page of that work order\'s PO.',f'As the first user, open Receive Parts from Parts → Purchase Orders → "Receive" on the row of that PO.'],
  [(f'As the second user, change the vendor of "{k} Filter" to "{k} Valley" on PO detail and save the row.',f'PO detail shows "{k} Filter" under "{k} Valley".'),
   (f'As the first user, type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" shows "{k}-INV".'),
   ('As the first user, click "Receive Parts (1)".',['The window reads "This receipt no longer matches the vendor or location you started from."','Nothing is saved.']),
   ('Click "Cancel".','A question asks "Discard entered details?".'),('Confirm that you want to discard.','The window closes.'),
   ('Click "Receive" on the PO again.',f'Receive Parts opens with Vendor "{k} Valley" and "{k} Filter" still to receive.')])
# --- question 38
U('PR-S6-62','Question 38: X and Cancel are off until the save finishes.',title='X and Cancel are off while Receive Parts is saving',cut=7,
  tail=[('Before the save finishes, click "X".','"X" and "Cancel" are off, so nothing happens and the window stays until the save finishes.'),
        ('Wait until the window closes by itself.','The receipt is saved and "PR-S6-62 Filter" leaves the "Receive" tab.'),
        ('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),
        ('Type "PR-S6-62-16" in the search box.','Exactly one vendor invoice is listed, holding 1 "PR-S6-62 Filter".')])
k='PR-A2-15'
N(k,'PR-S6-60','Question 38: Try Again is off while a retry runs, so the same units can\'t be received twice. No test clicked it twice.','Try Again is off while a retry is running',F['s6'],'SV-13719 (S6-R11 S6-N1)',
  [role(VV,VC,SFD),ONE,f'Have a vendor created for this test, "{k} Napa", with tax rate 0%.',f'Have an inventory PO for "{k} Napa" holding "{k} Filter" (quantity 3, cost $10.00), placed and not received.',f'Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of that PO.'],
  [(f'Type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" shows "{k}-INV".'),('Change "Qty Received" to 2.','"Qty Received" shows 2.'),
   ("Turn off the computer's Wi-Fi or unplug its network cable.",'The computer has no network connection.'),
   ('Click "Receive Parts (1)".','"The receipt could not be saved. Your entries are kept." shows with a "Try Again" button.'),
   ('Turn the Wi-Fi back on or plug the network cable back in.','The computer is connected again.'),
   ('Double-click "Try Again".','The first click starts the retry and "Try Again" is off while it runs. The receipt is saved.'),
   ('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),
   (f'Type "{k}-INV" in the search box.',f'Exactly one vendor invoice is listed, holding 2 "{k} Filter", total $20.00 (2 × $10.00).')])
# --- question 60
MSG='"Invoice number {n} is already recorded for {v}. Enter a different number." shows'
U('PR-S13-18','Question 60: the words of the message.',[('The save is refused.','The message "Invoice number PR-S13-18-A is already recorded for PR-S13-18 Vendor. Enter a different number." shows and nothing is saved.'),('"PR-S13-18-A" at $100.00 and "PR-S13-18-B" at $50.00.','"PR-S13-18-A" at $100.00 and "PR-S13-18-B" at $50.00. They were not merged.')])
k='PR-A2-16'
N(k,'PR-S13-18','Question 60: changing the vendor is blocked in the same way. No test covered the vendor.','Changing the vendor to one that already has the number is refused',F['s13'],'SV-13726 (S13-R72)',
  ['Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.',ONE,f'Have two vendors created for this test, "{k} Napa" and "{k} Valley", with no tax rate.',f'Have two unpaid vendor invoices with the same number "{k}-INV": one from "{k} Napa" for $100.00 and one from "{k} Valley" for $50.00.'],
  [OPV,(f'Type "{k}-INV" in the search box.','Two rows show, one for each vendor.'),(f'Open the vendor invoice from "{k} Valley".','The vendor invoice page opens.'),('Click "Edit Vendor Invoice".','The page turns into the form.'),
   (f'Change the vendor to "{k} Napa".',f'The vendor shows "{k} Napa".'),('Click "Save Vendor Invoice".',f'The message "Invoice number {k}-INV is already recorded for {k} Napa. Enter a different number." shows and nothing is saved.'),
   ('Go to "Vendor Invoices".','The Vendor Invoices list opens.'),(f'Type "{k}-INV" in the search box.',f'Two rows still show: "{k} Napa" at $100.00 and "{k} Valley" at $50.00. They were not merged.')])
# --- question 68
for k in ('PR-S14-03','PR-S14-12','PR-S15-08'):
    U(k,'Question 68: staff edit in place on the row and save with the row\'s Save button.',[('Save the line the way PO detail offers.','Click "Save" on the line\'s row.')])
# --- question 69
U('PR-S14-31','Question 69: the message still shows, with no tooltip naming the part.',title='A number used by a part you cannot see is refused without naming the part',
  pre=["Sign in as a user whose role has 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' and 'See Financial Data', and who has access to one location only.",'Have an inventory part created for this test at that location, part number "PR-S14-31-OF51", description "PR-S14-31 Oil Filter", quantity on hand 5.','Have another user create an inventory part at a second location that you have no access to: part number "PR-S14-31-BP300", description "PR-S14-31 Brake Pads". Check that searching "PR-S14-31-BP300" in your own Inventory and Part Library lists nothing.'],
  cut=5,tail=[('Click "Add Number".','"This part number already exists." shows. The link is not saved.'),('Hover over the message.','No tooltip shows, and nothing names "PR-S14-31 Brake Pads" or its location.')])
# --- question 72
U('PR-S15-06','Question 72: the list keeps today\'s columns; the receipt and vendor invoice are reached from the PO.',title='Receipts and vendor invoices are reached from the PO, not from the list',
  steps=[OPP[0],'Open the PO of "PR-S15-06 Vendor".','Go back to the Purchase Orders list.','Click "⋮" on that PO\'s row.','Click "History".'],
  exp=E('The PO\'s row is listed. The list has no column for receipts or vendor invoices.','PO detail opens and shows 1 of 3 "PR-S15-06-A" received, with vendor invoice "PR-S15-06-INV".','The Purchase Orders list opens.','The menu opens with "History".','The history page opens and lists the receipt of 1 "PR-S15-06-A" with vendor invoice "PR-S15-06-INV".'))
# --- question 76
U('PR-S15-30','Question 76: PO number assignment is recorded when the part is first put on a PO.',[('An entry records the PO number assignment, with who, when, and the value before and after.','An entry for the PO number assignment shows for "PR-S15-30-BP", with your name, the date and time, no PO number before and the PO number after.')])
# --- question 82
U('PR-S18-03','Question 82: the message shows after every receipt whose vendor invoice is held.',title='A receipt whose vendor invoice is held says accounting needs attention',
  pairs=[('1 "PR-S18-3 Hose" at $10.00, nothing received.','1 "PR-S18-3 Hose" with no cost, nothing received.')],
  steps=['Choose "Receive" on the PO for "PR-S18-3 Vendor".','Type "PRS18-3-88603" in "Vendor Invoice #".','Type 1 in "Qty Received".','Leave the cost blank and click "Receive Parts (1)".','Click "Vendor Invoices" in the Parts left navigation.','Type "PRS18-3-88603" in the search box.'],
  exp=E('The receive screen opens.','"Vendor Invoice #" shows "PRS18-3-88603".','"Qty Received" reads 1.','"Receipt saved. Accounting completion still needs attention." shows.','The Vendor Invoices list opens.','The vendor invoice is listed as held, with the reason "Line cost missing".'))
# --- question 87 (and 82 for a failed send)
U('PR-INV-080','Question 87: the receipt stays saved, the vendor invoice shows that the send failed, and it can be sent again from there. Question 82 adds the message after the receipt.',title='A failed send to Accounting Hub keeps the receipt and can be sent again',refs='SV-13714, SV-13731 (S18-R7), INV-80',cut=6,
  tail=[('Click "Receive Parts (1)".','"Receipt saved. Accounting completion still needs attention." shows.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),
        ('Type "PR-INV-80-1" in the list\'s search.','PR-INV-80-1 is listed: the receipt stayed saved. The vendor invoice shows that sending it to Accounting Hub failed.'),
        ('Have the connection to Accounting Hub restored.','Accounting Hub can be reached again.'),
        ('Send PR-INV-80-1 again from that vendor invoice.','The vendor invoice no longer shows that sending failed.'),
        ('Open the vendor\'s bills in Accounting Hub.','Exactly one bill PR-INV-80-1 is there, total $8.00.')])
# --- question 88
U('PR-INV-018','Question 88: the PO stays, so its vendor invoice and return still have a PO to point to.',title='Deleting a job whose received parts were returned keeps its PO',cut=5,
  tail=[("Type the work order's number in the list's search.",'The PO is still listed.'),('Open the PO.','PO detail opens and shows vendor invoice PR-INV-18-1.'),
        ('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),('Type "PR-INV-18-1" in the list\'s search.','PR-INV-18-1 is still listed.')])
# --- question 112
U('PR-INV-041-4','Question 112: blocked, as the PRD says, also if ShopView allows it today. So this is no longer a before-and-after comparison and moves out of the staging folder.',title='With Require Receiving on, Finance waits for the receipt',folder_path='PO and Receiving > '+F['s8'],pictures=[],refs='SV-13721 (S8-R4)',
  pre=["Sign in as a user whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data', but not 'Work orders → Receive later'.","Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.",ONE,'Have a work order created for this test for the customer "PR-INV-41d Customer" (the customer and its contact set on the work order, and the unit has a VIN), with one approved line, its work done, holding the vendor part "PR-INV-41d Pump" (part number PRINV41D-PMP, vendor "PR-INV-41d Vendor", quantity 1, cost $10.00, sell price $20.00) ordered on its PO and not received.'],
  steps=['Open the work order.','Click the "Finance" tab.','Try to create the invoice with "Create Invoice".','Click the "Parts" tab.','Click "Receive" on the "PR-INV-41d Pump" row.','Type "PR-INV-41d-1" in "Vendor Invoice #".','Click "Receive Parts (1)".','Complete the work order.','Click the "Finance" tab.','Click "Create Invoice".'],
  exp=E('The work order opens with "PR-INV-41d Pump" not received.','The Finance tab opens.','No invoice is created: the part must be received first.','"PR-INV-41d Pump" shows "Awaiting" with "Receive".','Receive Parts opens with "PR-INV-41d Pump".','"Vendor Invoice #" shows "PR-INV-41d-1".','The receipt saves and "PR-INV-41d Pump" shows "Received".','The work order completes.','The Finance tab opens.','The invoice is created and shows "PR-INV-41d Pump" at $20.00.'))
# --- question 113
U('PR-INV-094','Question 113: Pick changes neither the line total nor Total Price, as on the "before" pictures (staging, 21 Dec: Total $432.34 before and after Pick).',title='Pick does not change the line total or Total Price, as before',cut=2,
  tail=[('Write down the line\'s total and the work order\'s Total Price.','You have both amounts.'),('On the "PR-INV-94 Wiper" row, click "Pick".','"PR-INV-94 Wiper" is picked.'),
        ("Look at the line's total and the work order's Total Price again.",['Both amounts are the same as the ones you wrote down.','They match the second "before" screenshot.'])])
# --- question 116
RCV="'Vendor and order management → View' and 'Vendor and order management → Create & Edit', but not 'Work orders → Order parts' or 'See Financial Data'"
TASKREC=lambda k,p:[OPT[0],'Click the "Receive" tab.',f'Type "{p}" in Search.','Expand the work order group.',f'Click "Receive" on the "{p}" row.']
U('PR-INV-051','Question 116: these staff have no Order parts and receive from Tasks, PO detail or the Purchase Orders list, not from the work order.',
  pre=[f"Sign in as a user whose role has {RCV}.",ONE,D['PR-INV-051']['preconditions'][1]],
  steps=TASKREC('PR-INV-051','PR-INV-51 Pad')+['Type "PR-INV-51-1" in "Vendor Invoice #".','Type the current date in "Invoice Date" as MM/DD/YYYY.','Click "Receive Parts (1)".'],
  exp=E(OPT[1],'The Receive tab opens.','The work order group is listed.','"PR-INV-51 Pad" is listed with no money amount.',['Receive Parts opens with "PR-INV-51 Pad" ticked.','No cost, sell price, tax, subtotal or total shows anywhere in it.','Qty Ordered 2 and Qty Received show for "PR-INV-51 Pad".'],'"Vendor Invoice #" shows PR-INV-51-1.','"Invoice Date" shows the date.','The receipt saves and "PR-INV-51 Pad" leaves the Receive tab.'))
U('PR-INV-051-2','Question 116: the receiver has no Order parts and receives from Tasks.',
  pre=[f"Have two users for this test: \"PR-INV-51b Receiver\", whose role has {RCV}; and \"PR-INV-51b Checker\", whose role has 'Work orders → View', 'Vendor and order management → View' and 'See Financial Data'.",ONE,D['PR-INV-051-2']['preconditions'][1]],
  steps=['Sign in as "PR-INV-51b Receiver".']+TASKREC('PR-INV-051-2','PR-INV-51b Pad')+D['PR-INV-051-2']['steps'][4:],
  exp=E('ShopView opens.',OPT[1],'The Receive tab opens.','The work order group is listed.','"PR-INV-51b Pad" is listed with no money amount.','Receive Parts opens with "PR-INV-51b Pad" ticked and no money amounts.',*[x['results'] for x in D['PR-INV-051-2']['expected'][4:]]))
p,s_,e_=R('PR-S16-34',('The part is marked to be received later; no cost or price can be seen or typed ($18.00 is not shown).','The part is marked to be received later.'),(' row shows "Awaiting Vendor Invoice" and no dollar amount.',' row shows "Awaiting Vendor Invoice".'))
p[0]="Sign in as a user whose role has 'Work orders → View', 'Work orders → Order parts', 'Work orders → Receive later', 'Vendor and order management → View' and 'See Financial Data', and does not have 'Vendor and order management → Create & Edit'."
upd('PR-S16-34','Question 116: a role with Order parts always has See Financial Data, so this test no longer looks for hidden amounts.',title='Receive Later works without purchasing Create & Edit',refs='SV-13729 (S16-R14)',preconditions=p,steps=s_,expected=e_)
upd('PR-S6-78','Question 116 is answered. The test now waits only on question 125 (whether staff without See Financial Data can use Quick Receive for a job at all; if not, the test is removed).')
out[-1]['preconditions']=[x.replace("Make sure the location's pricing matrix gives",'Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") gives, in its Default column,') for x in out[-1]['preconditions']]
out[-1].update(held=True,hold_reason='Waiting on the PO, question 125: whether staff without See Financial Data can use Quick Receive for a job at all',automation='AUTOMATION: HOLD - waiting on the PO (question 125)')
# --- the "Discard entered details?" question (PRD Validation 70) in tests that typed something before closing
for k,frm,n in (('PR-S9-28','Receive Parts closes.',6),('PR-S9-54','Receive Parts closes.',3),('PR-S10-26','Receive Parts closes.',7),('PR-S10-39','Receive Parts closes.',7),('PR-TP-B-03',None,8),('PR-TP-B-08',None,9)):
    c=D[k]; s_=list(c['steps']); r_=[copy.deepcopy(x['results']) for x in c['expected']]
    if frm: assert r_[n-1]==[frm],(k,r_[n-1])
    old=r_[n-1]; r_[n-1]=['A question asks "Discard entered details?".']; s_.insert(n,'Confirm that you want to discard.'); r_.insert(n,old)
    upd(k,'PRD Validation question 70: Cancel and X ask first when something was typed.',steps=s_,expected=E(*r_))
# --- validation 24
U('PR-S12-05','PRD Validation question 24: the link opens every part this work order is waiting for, whichever PO each one is on.',[('Receive Parts opens for the work order\'s own PO with "PR-S12-5 Filter".','Receive Parts opens with both parts: "PR-S12-5 Filter" from the work order\'s own PO and "PR-S12-5 Belt" from the other PO.'),('"PR-S12-5 Belt" is not listed.','The window lists no other parts.')],title='Parts Waiting opens every waiting part, whichever PO it is on')
# --- validation 48
U('PR-S13-108','PRD Validation question 48: Edit Vendor Invoice isn\'t offered while a correction waits.',cut=7,
  tail=[('Click the row\'s "⋮".','The menu lists "Confirm Correction" and "Discard Correction". "Edit Vendor Invoice" is not listed.'),('Close the menu.','The menu closes.'),('Open vendor invoice "PR-S13-108-INV".','The vendor invoice page opens. "Edit Vendor Invoice" is not offered on it.')])
# --- validation 51
CAN='Cancelled: Not A Separate Vendor Invoice'
U('PR-S13-51','PRD Validation question 51: the invoice stays with its own status.',[('The vendor invoice shows as cancelled.',f'The vendor invoice shows the status "{CAN}".')])
U('PR-S13-62','PRD Validation question 51: the Status filter gets the new status.',[('offers All, Pending/Held, Unpaid, Partial and Paid.',f'offers All, Pending/Held, Unpaid, Partial, Paid and "{CAN}".')])
U('PR-D-47','PRD Validation question 51: the Status filter gets the new status.',[('lists "All", "Pending/Held", "Unpaid", "Partial" and "Paid".',f'lists "All", "Pending/Held", "Unpaid", "Partial", "Paid" and "{CAN}". The last one is not on the design picture: the PO added it on 24 December.')])
k='PR-A2-17'
N(k,'PR-S13-51','PRD Validation question 51: no test checked that the cancelled invoice stays on the list and can be filtered.','A cancelled duplicate vendor invoice stays listed and can be filtered',F['s13'],'SV-13726 (S13-R44 S13-R53), PRD Validation Q51',
  ['Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at both locations.','Use two locations that share the same company books, called the first location and the second location below.','Make sure the location is connected to neither QuickBooks nor Accounting Hub.',f'Have a vendor created for this test, "{k} Vendor".',f'At the first location, have vendor invoice "{k}-88" from "{k} Vendor" saved for any part.',f'At the second location, have vendor invoice "{k}-88" from "{k} Vendor" received for 1 "{k} Filter" at $30.00, held as "Duplicate invoice number waiting for confirmation".','Work at the second location.'],
  [OPV,(f'Open vendor invoice "{k}-88".','The vendor invoice page opens with the duplicate reason.'),('Click "Not A Separate Vendor Invoice".',f'The status reads "{CAN}".'),('Go to "Vendor Invoices".','The Vendor Invoices list opens.'),
   (f'Type "{k}-88" in the search box.',f'The vendor invoice is still listed, with the status "{CAN}".'),(f'Choose "{CAN}" in the "Status" filter.',f'"{k}-88" is listed.'),('Choose "Unpaid" in the "Status" filter.',f'"{k}-88" is not listed.')])
# --- validation 73
U('PR-S1-86','PRD Validation question 73: Margin also needs See Labor Details.',[("'Work orders → View' and 'See Financial Data'.","'Work orders → View', 'See Financial Data' and 'See Labor Details'.")])
k='PR-A2-18'
N(k,'PR-S1-86','PRD Validation question 73: no test covered a user without See Labor Details.','Margin on Requested is blank without See Labor Details',F['s1'],'SV-13715 (S1-R30), PRD Validation Q73',
  ["Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data', and does not have 'See Labor Details'.",RO,ONE,f'Have a work order for customer "{k} Customer" with one line that is not approved, holding part "{k}-ROTOR" (no description, quantity 1, vendor "{k} Vendor", cost $60.00, sell price $100.00).'],
  [OPT,(f'Type "{k}" in Search.','The group is listed.'),('Expand the work order group.',[f'"{k}-ROTOR" shows Cost $60.00 and Sell Price $100.00.','Its Margin is blank.'])])
# --- validation 19
U('PR-S6-72','PRD Validation question 19: the lines offered are the approved ones, so the setup says they are approved.',[('with two lines, "PR-S6-72 Line 1 Brakes" and "PR-S6-72 Line 2 Oil".','with two approved lines, "PR-S6-72 Line 1 Brakes" and "PR-S6-72 Line 2 Oil".')])
k='PR-A2-19'
QR=role(VV,VC,WV,WO_,SFD)
N(k,'PR-S6-72','PRD Validation question 19: no test covered lines that aren\'t approved, or a Complete line.','Quick Receive offers only approved and Complete lines',F['s6'],'SV-13719 (S6-R45), SV-13726 (S13-R9), PRD Validation Q19',
  [QR,ONE,f'Have a vendor created for this test, "{k} Napa", with tax rate 0%.',f'Have an open work order for customer "{k} Customer" with four lines: "{k} Line A" approved, "{k} Line B" Complete, "{k} Line C" waiting for approval and "{k} Line D" declined.'],
  [OPT,('Click "Quick Receive".','The Quick Receive window opens.'),(f'Choose "{k} Napa" in "Vendor".',f'"Vendor" reads "{k} Napa".'),(f'Type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" reads "{k}-INV".'),('Click "+ Add Part".','A part line shows.'),
   ('Choose the work order in "Destination".','"Destination" shows the work order.'),(f'Type "{k} Pad" in "Part Number".',f'"Part Number" reads "{k} Pad".'),('Type "Brake pad" in "Description".','"Description" reads "Brake pad".'),('Type 30.00 in "Cost".','"Cost" reads 30.00.'),('Type 50.00 in "Sell Price".','"Sell Price" reads 50.00.'),('Type 1 in "Qty".','"Total" reads $30.00 (1 × $30.00).'),
   ('Click "Receive Parts".',['"Which line is this part for?" opens.',f'It offers "{k} Line A" and "{k} Line B".',f'It does not offer "{k} Line C" or "{k} Line D".']),(f'Choose "{k} Line B".',f'"{k} Line B" is chosen.'),('Click "Add Part".','The receipt is saved.'),
   ('Open the work order.',[f'"{k} Pad" shows received on "{k} Line B".',f'"{k} Line B" is still Complete.'])])
# --- validation 18
k='PR-A2-20'
N(k,'PR-S5-30','PRD Validation question 18: no test covered deleting a part that was partly received.','Deleting a partly received part keeps what was received',F['s5'],'SV-13718 (S5-R20 S5-R6 S5-R11), PRD Validation Q18',
  [role(VV,VC,WV,WO_,WL,SFD),RO,ONE,f'Have a work order for customer "{k} Customer" with one approved line holding "{k} Hose" (quantity 5, cost $20.00, vendor "{k} Vendor"), ordered, with 3 of the 5 received on vendor invoice "{k}-INV".',"Start on the work order's Parts tab."],
  [(f'Delete the "{k} Hose" part.','A warning shows first.'),('Confirm the deletion.',f'"{k} Hose" stays on the work order with quantity 3, received.'),
   ('Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Purchase Orders list opens.'),("Type the work order's number in the list's search.",'The PO is listed.'),('Click "⋮" on that PO\'s row.','The menu opens with "History".'),('Click "History".',f'The history shows for "{k} Hose": 5 ordered, 3 received and 2 cancelled, with your name, date and time.'),
   OPT,('Click the "Auth To Order" tab.','The tab opens.'),(f'Type "{k}" in Search.','"No parts match your search." shows: nothing of this part is waiting to be ordered.')])
# --- validation 20
k='PR-A2-21'
N(k,'PR-S5-36','PRD Validation question 20: no test covered a vendor invoice whose lines are all 0.','Delete PO keeps a PO whose vendor invoice lines are all 0',F['s5'],'SV-13718 (S5-R14), PRD Validation Q20',
  [role(VV,VC,VD,WV,WO_,SFD),RO,ONE,f'Have a vendor created for this test, "{k} Vendor", with no tax rate.',f'Have a work order for customer "{k} Customer" whose PO holds one part, "{k} Hose" (quantity 1, cost $20.00, vendor "{k} Vendor"). It was received on vendor invoice "{k}-INV", and then its "Qty Received" was changed to 0 with "Edit Vendor Invoice" and saved. Note the PO number.',"Start on that PO's detail page."],
  [('Open the PO\'s "⋮" menu.','The menu shows "Delete PO".'),('Click "Delete PO".','The confirmation says that received lines and their vendor invoices stay.'),('Click "Delete PO" in the confirmation.',f'"{k} Hose" leaves the PO. The PO itself is not removed.'),
   OPP,('Type the PO number in the list\'s search.','The PO is still listed.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),(f'Type "{k}-INV" in the search box.',f'"{k}-INV" is still listed with total $0.00.')])
# --- validation 23
k='PR-A2-22'
fp=lambda k:[role(VV,VC,'Invoicing & payments → View',SFD,WL,'Settings → App Settings'),'Work at one location where your role has these permissions.',"Make sure this location's sales tax rate is 0%."]
N(k,'PR-TP-C-17','PRD Validation question 23: Freight counts in Subtotal, and a percentage discount does not reduce it. No test covered either on the work order.','Freight counts in Subtotal and a percentage discount leaves it alone',F['s11'],'SV-13724 (S11-R21 S11-R23), PRD Validation Q23',
  fp(k)+[f'Have a discount template "{k} Discount" on the Fees & Discounts page in settings: Type "Discount", Calculation Type "% of Subtotal", 10%, not taxable.',f'Have a vendor created for this test, "{k} Vendor", with no default tax.',f'Have a work order for customer "{k} Customer" with one approved line holding only the part "{k} Bolt" (quantity 1, cost $60.00, price $100.00), no other fee and no shop supplies.',f'Have "{k} Bolt" received from "{k} Vendor" on vendor invoice "{k}-INV" with $15.00 vendor freight and "Charge freight to customers" ticked, so the work order has a $15.00 Freight line.',f'Have "{k} Discount" added to the work order.'],
  [('Open the work order.','The Freight row reads $15.00.'),('Click the "Finance" tab.',['Subtotal reads $115.00 ($100.00 + $15.00 freight).',f'"{k} Discount" reads -$10.00 (10% × $100.00), not -$11.50.','The total reads $105.00 ($115.00 − $10.00).'])])
# --- validation 30
for k,yes in (('PR-A2-23',True),('PR-A2-24',False)):
    r_="Sign in as a user whose role has 'Reports → View', 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location." if yes else "Sign in as a user whose role has 'Reports → View', 'Vendor and order management → View' and 'See Financial Data' at this location, and does not have 'Vendor and order management → Create & Edit'."
    N(k,'PR-S17-10','PRD Validation question 30: this is a change from today and no test covered the report.','QB Unexported report: purchasing editors can export a vendor invoice' if yes else 'QB Unexported report: Export needs purchasing Create & Edit',F['s17'],'SV-13730 (S17-R4), PRD Validation Q30',
      [r_,'Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).',f'Have two vendor invoices for vendor "{k} Vendor", "{k}-1" and "{k}-2", that failed to reach QuickBooks because no freight account was set.'+(' Set the freight account in the QuickBooks settings afterwards, without sending them again.' if yes else '')],
      [('Click "Reports" in the top menu.','The Reports page opens.'),('Open the "QB Unexported" report.',f'"{k}-1" and "{k}-2" are listed.')]+
      ([(f'Use "Export" on "{k}-1".',f'"{k}-1" is sent and leaves the report.'),(f'Use "Mark as Exported" on "{k}-2".',f'"{k}-2" leaves the report.'),('Open the bills of the QuickBooks test company.',f'One bill "{k}-1" is there. No bill "{k}-2" was made.')] if yes else
       [(f'Try to use "Export" on "{k}-1".','"Export" can\'t be used on it.'),(f'Try to use "Mark as Exported" on "{k}-2".','"Mark as Exported" can\'t be used on it. Both vendor invoices are still on the report.')]))
# --- validation 35
k='PR-A2-25'
N(k,'PR-S15-36','PRD Validation question 35: no test covered a vendor whose parts have all arrived.','A vendor whose parts all arrived leaves the PO\'s Vendor column',F['s15'],'SV-13728 (S15-R20), PRD Validation Q35',
  [role(VV,VC,WV,WO_,SFD),ONE,RO,f'Have two vendors created for this test, "{k} Napa" and "{k} Parts Co".',f'Have a work order with two approved lines: "{k}-A" (quantity 1, cost $30.00) ordered first from "{k} Napa", and "{k}-B" (quantity 1, cost $20.00) ordered after it from "{k} Parts Co". Nothing is received yet. Note the work order\'s number.'],
  [OPP,("Type the work order's number in the list's search.",f'One PO is listed. Its Vendor reads "{k} Napa +1".'),('Open the PO.','PO detail opens.'),(f'Receive all of "{k}-A" on vendor invoice "{k}-INV".','The receipt saves.'),OPP,("Type the work order's number in the list's search.",f'Vendor reads "{k} Parts Co", with no "+1".')])
# --- validation 38
k='PR-A2-26'
N(k,'PR-S13-121','PRD Validation question 38: a part returned from the work order also blocks the delete. No test covered that return.','Delete is not offered after a part was returned from the work order',F['s13'],'SV-13726 (S13-R57), PRD Validation Q38',
  ['Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit", "Vendor and order management → Delete" and "See Financial Data" at the location.',ONE,f'Have a work order for customer "{k} Customer" with part "{k} Hose" (quantity 2, cost $20.00), received on vendor invoice "{k}-INV" from "{k} Vendor", unpaid. 1 of the 2 was then returned from the work order, with the part\'s own Return action.',f'Have a second unpaid vendor invoice "{k}-OK" from "{k} Vendor" for 1 inventory part, with no return.'],
  [OPV,(f'Type "{k}" in the search box.',f'"{k}-INV" and "{k}-OK" are listed.'),(f'Click the "⋮" on the "{k}-INV" row.','The menu opens. "Delete Vendor Invoice" is not listed.'),(f'Close the menu and click the "⋮" on the "{k}-OK" row.','The menu lists "Delete Vendor Invoice".')])
k='PR-A2-27'
N(k,'PR-TP-D-05','PRD Validation question 38: returns made before release block the delete too. The record must be made on staging before the feature is deployed there.','Delete is not offered for an invoice with a return made before release',F['st'],'SV-13726 (S13-R57), PRD Validation Q38',
  ['Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.','Sign in as a user whose role has \'Vendor and order management → View\', \'Vendor and order management → Create & Edit\', \'Vendor and order management → Delete\' and \'See Financial Data\'.','Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).',f'On staging, before the feature was deployed there, vendor invoice "{k}-INV" from "{k} Vendor" was made for 2 "{k} Filter" at $20.00, unpaid, and 1 of the 2 was returned to the vendor.'],
  [OPV,(f'Type "{k}-INV" in the search box.',f'"{k}-INV" is listed.'),('Click the row\'s "⋮".','The menu opens. "Delete Vendor Invoice" is not listed.')])
# --- validation 52
k='PR-A2-28'
N(k,'PR-S6-19','PRD Validation question 52: the default Tax includes the core charge. No test had a vendor tax and a core together.','The default Tax on a receipt includes the core charge',F['s6'],'SV-13719 (S6-R19 S6-R28), PRD Validation Q52',
  [role(VV,VC,SFD),ONE,f'Have a vendor created for this test, "{k} Vendor", with a tax rate of 10%.',f'Have an inventory PO for "{k} Vendor" with 1 "{k} Alternator" at cost $100.00 with a refundable core of $20.00, placed and not received.'],
  [OPP,(f'Click "Receive" on the row of the PO for "{k} Vendor".',['Receive Parts opens with the part and its core.','Subtotal reads $120.00 ($100.00 + $20.00).','Tax reads $12.00 (10% × $120.00).','Total reads $132.00.']),
   ('Click "Cancel".','The window closes.'),('Tick the PO.','The bar reads "1 selected".'),('Click "Receive Selected".','The bulk receive page opens and shows the same Subtotal $120.00, Tax $12.00 and Total $132.00.')])
# --- validation 54
k='PR-A2-29'
N(k,'PR-S1-111','PRD Validation question 54: no test covered closed jobs in this list.','Add Part on Tasks offers only open jobs',F['s1'],'SV-13715 (S1-R48), SV-13726 (S13-R9), PRD Validation Q54',
  [role(VV,VC,WV,WO_,'Part sales → View','Part sales → Create & Edit',SFD),ONE,f'For customer "{k} Customer", have an open work order, a work order that is Complete, a part sale that is not invoiced and a part sale that is invoiced. Note the four numbers.'],
  [OPT,('Click the blue "Add Part" button in the toolbar.','The add-part row opens with the cursor in Destination and "Inventory" at the top of the list.'),
   ('Type the open work order\'s number in Destination.','The open work order is offered, and "Inventory" is still at the top.'),('Replace it with the Complete work order\'s number.','That work order is not offered. "Inventory" is still offered.'),
   ('Replace it with the number of the part sale that is not invoiced.','That part sale is offered.'),('Replace it with the invoiced part sale\'s number.','That part sale is not offered.')])
# --- validation 55
k='PR-A2-30'
N(k,'PR-S1-115','PRD Validation question 55: no test checked when a new part number reaches the Part Library.','A new part number reaches the Part Library only when it is received',F['s1'],'SV-13715 (S1-R48), PRD Validation Q55',
  [role(VV,VC,'Part Library and Inventory → View','Part Library and Inventory → Create & Edit',SFD),ONE,f'Have a vendor named "{k} Vendor".',f'Have a new part number "{k}-GASKET" (description "{k} Gasket", quantity 2) added on Tasks with "Add Part", Destination "Inventory" and vendor "{k} Vendor", then ordered and not received. The number was in neither the Part Library nor Inventory before.'],
  [('Click "Part Library" in the Parts left navigation (top menu "Parts").','The Part Library opens.'),(f'Search "{k}-GASKET".','The part is not found.'),('Click "Inventory" in the Parts left navigation.','The Inventory page opens.'),(f'Search "{k}-GASKET".','The part is not found.'),
   OPP,(f'Click "Receive" on the row of the PO for "{k} Vendor".','Receive Parts opens.'),(f'Type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" shows "{k}-INV".'),('Click "Receive Parts (1)".','The receipt saves.'),
   ('Click "Part Library" in the Parts left navigation.','The Part Library opens.'),(f'Search "{k}-GASKET".',f'"{k}-GASKET" is listed.'),('Click "Inventory" in the Parts left navigation.','The Inventory page opens.'),(f'Search "{k}-GASKET".',f'"{k}-GASKET" is listed with Total Qty 2.')])
# --- validation 60
k='PR-A2-31'
N(k,'PR-S3-42','PRD Validation question 60: no test covered a line that isn\'t approved in this window.','Add Part on a PO offers only the job\'s approved lines',F['s3'],'SV-6941 (S3-R27), SV-13717 (S4-R3), PRD Validation Q60',
  [role(VV,VC,WV,WO_,SFD),ONE,RO,f'Have a vendor created for this test, "{k} Vendor".',f'Have a work order for customer "{k} Customer" with four lines: "{k} Line A" and "{k} Line B" approved, "{k} Line C" waiting for approval and "{k} Line D" declined.',f'Have a placed inventory PO for "{k} Vendor" with one line, "{k} Filter", nothing received. Start on its detail page.'],
  [('Click "Add Part".','The add-part row opens.'),('In "Destination", choose the work order.','"Destination" shows the work order.'),(f'Type "{k} Hose" in the part number box.',f'The row shows "{k} Hose".'),('Type 1 in "Quantity".','Quantity shows 1.'),
   ('Save the new part.',['"Which line is this part for?" opens.',f'It lists "{k} Line A" and "{k} Line B".',f'It does not list "{k} Line C" or "{k} Line D".'])])
# --- validation 64
k='PR-A2-32'
N(k,'PR-S3-13','PRD Validation question 64: the existing test has alternate numbering off; no test had it on.','A part sale\'s PO keeps the sale\'s number with alternate numbering on',F['s3'],'SV-6941 (S3-R2 S3-R5 S3-R12), PRD Validation Q64',
  [p_.replace('PR-S3-13',k).replace("'Alternate purchase order numbering' is off.","'Alternate purchase order numbering' is on.") for p_ in D['PR-S3-13']['preconditions']],
  [(a.replace('PR-S3-13',k),[r.replace('PR-S3-13',k) for r in b['results']]) for a,b in zip(D['PR-S3-13']['steps'],D['PR-S3-13']['expected'])])
# --- validation 68
k='PR-A2-33'
N(k,'PR-S5-24','PRD Validation question 68: the limit once part of the line is received is a change from today. No test covered it.','A stock PO line\'s quantity locks once any of it is received',F['s6'],'SV-13719 (S6-R29), SV-13727 (S14-R1), PRD Validation Q68',
  [role(VV,VC,SFD),ONE,f'Have a vendor created for this test, "{k} Vendor".',f'Have a placed inventory PO for "{k} Vendor" with one line, "{k} Filter" (quantity 6, cost $10.00), nothing received. Start on its detail page.'],
  [(f'Change the quantity of "{k} Filter" to 4.','The quantity shows 4.'),('Click "Save" on the line\'s row.','The line shows quantity 4 and total $40.00 (4 × $10.00).'),('Click "Receive".','The receive window opens.'),('Change "Qty Received" to 1.','"Qty Received" shows 1.'),(f'Type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" shows "{k}-INV".'),('Click "Receive Parts (1)".','The receipt saves and the line shows 1 received and 3 remaining.'),
   (f'Try to change the quantity of "{k} Filter" on PO detail.','The quantity is read-only: it still shows 4.')])
# --- validation 69
k='PR-A2-34'
N(k,'PR-S1-83','PRD Validation question 69: no test changed an ordered part\'s quantity on the work order.','Changing an ordered part\'s quantity on the job changes the PO too',F['s5'],'SV-13728 (S15-R3), SV-13718, PRD Validation Q69',
  [role(VV,VC,WV,WO_,WL,SFD),RO,ONE,f'Have a work order for customer "{k} Customer" with one approved line holding "{k} Hose" (quantity 4, cost $10.00, vendor "{k} Vendor"), ordered, nothing received. Open that work order and note its number.'],
  [(f'Change the quantity of "{k} Hose" to 2 and save the part.',f'The work order shows "{k} Hose" with quantity 2.'),OPP,("Type the work order's number in the list's search.",'The PO is listed.'),('Open the PO.',f'"{k} Hose" shows quantity 2.'),('Go back to the Purchase Orders list.','The list opens.'),('Click "⋮" on that PO\'s row.','The menu opens with "History".'),('Click "History".','An entry names you with date and time, old quantity 4 and new quantity 2.')])
# --- validation 70
k='PR-A2-35'
N(k,'PR-S6-03','PRD Validation question 70: no test covered this question in Receive Parts.','Receive Parts asks before it closes when something was typed',F['s6'],'SV-13719 (S6-R25), PRD Validation Q70',
  [role(VV,VC,WV,WO_,SFD),RO,ONE,f'Have a work order for customer "{k} Customer" with "{k} Filter" (quantity 1, cost $10.00, vendor "{k} Vendor"), ordered and not received. Open that work order.'],
  [(f'Click "Receive" on "{k} Filter".','Receive Parts opens.'),(f'Type "{k}-INV" in "Vendor Invoice #".',f'"Vendor Invoice #" shows "{k}-INV".'),('Click "X".','A question asks "Discard entered details?".'),('Choose not to discard.',f'Receive Parts is still open with "{k}-INV".'),
   ('Click "Cancel".','The same question asks "Discard entered details?".'),('Confirm that you want to discard.','Receive Parts closes and the work order shows.'),(f'Click "Receive" on "{k} Filter" again.','Receive Parts opens with "Vendor Invoice #" empty.')])
k='PR-A2-36'
N(k,'PR-S6-03','PRD Validation question 70: the other half of the answer.','Receive Parts closes at once when nothing was typed',F['s6'],'SV-13719 (S6-R25), PRD Validation Q70',
  [role(VV,VC,SFD),ONE,f'Have a placed inventory PO for vendor "{k} Vendor" with 1 "{k} Filter" at $10.00, nothing received. Start on its detail page.'],
  [('Click "Receive".','Receive Parts opens.'),('Click "X" without typing anything.','Receive Parts closes at once, with no question.'),('Click "Receive" again.','Receive Parts opens.'),('Click "Cancel" without typing anything.','Receive Parts closes at once, with no question. PO detail still shows 1 to receive.')])
# --- validation 74
k='PR-A2-37'
N(k,'PR-S5-22','PRD Validation question 74: no test cancelled units on a line that lost its approval.','Cancelled units wait for approval before they can be ordered again',F['s5'],'SV-13718 (S5-R6), SV-13715 (S1-R29), PRD Validation Q74',
  [role(VV,VC,WV,WO_,WL,'Full View',SFD)+' Full View sits under Work order lines.',RO,ONE,f'Have a work order for customer "{k} Customer" with one line holding "{k} Filter" (description "{k} Filter", quantity 4, cost $10.00, sell price $20.00, vendor "{k} Vendor"). The line was approved, the filter was ordered, and the line was then set back to "Authorization required". Nothing is received.',"Start on the work order's PO detail page."],
  [(f'Click "Cancel" on the "{k} Filter" line.','The confirmation opens with "The job still needs these 4" ticked.'),('Confirm the cancellation.','The 4 are cancelled on the PO.'),OPT,('Click the "Auth To Order" tab.','The tab opens.'),(f'Type "{k}" in Search.','"No parts match your search." shows: the line is not approved.'),
   ('Open the work order.','The work order opens.'),('Click "Approve" on the line.','The line shows as approved.'),OPT,('Click the "Auth To Order" tab.','The tab opens.'),(f'Type "{k}" in Search.','The work order group is listed.'),('Expand the work order group.',f'"{k} Filter" is listed with quantity 4 and "Order".')])
k='PR-A2-38'
N(k,'PR-S5-22','PRD Validation question 74: the declined half of the answer.','Cancelled units on a declined line are on no Tasks tab',F['s5'],'SV-13718 (S5-R6), SV-13715 (S1-R29), PRD Validation Q74',
  [role(VV,VC,WV,WO_,WL,SFD),RO,ONE,f'Have a work order for customer "{k} Customer" with one line holding "{k} Filter" (description "{k} Filter", quantity 4, cost $10.00, sell price $20.00, vendor "{k} Vendor"). The line was approved, the filter was ordered, and the line was then declined. Nothing is received.',"Start on the work order's PO detail page."],
  [(f'Click "Cancel" on the "{k} Filter" line.','The confirmation opens with "The job still needs these 4" ticked.'),('Confirm the cancellation.','The 4 are cancelled on the PO.'),OPT,(f'Type "{k}" in Search.','"No parts match your search." shows on the Requested tab.'),
   ('Click the "Auth To Order" tab.','The tab opens.'),(f'Type "{k}" in Search.','"No parts match your search." shows.'),('Click the "Receive" tab.','The tab opens.'),(f'Type "{k}" in Search.','"No parts match your search." shows.')])
rm2=[{'key':'PR-D-68','why':'Question 96: the setting is called "Alternate purchase order numbering", as the PRD says, so the design\'s other name is not built. Tested by PR-S3-25 (C%s).'%IDS['PR-S3-25']},
 {'key':'PR-S9-58','why':'Question 116: invoicing without See Financial Data isn\'t possible, so nobody can reach this screen.'},
 {'key':'PR-S15-S20','why':'Question 118: a PO with a work order can\'t be closed as fulfilled, so Ammar asked us to remove this test. PR-S15-S19 (C%s) still covers a PO closed before release.'%IDS['PR-S15-S19']}]
rm2=[dict(r,tms_id=D[r['key']]['tms_id'],title=D[r['key']]['title']) for r in rm2]
