"""PO and Receiving - second list, 24 Dec 2026: tests affected by Ammar's answers of 23 and 24 December: 46 on the question page and the ones on the PRD Validation page that change a test.
Nothing here is written to TMS until the QA lead says yes. Output SECOND-LIST.json, SECOND-LIST.md."""
import json, copy, re, os
P='/home/user/Manual-test-Cases/build/po-receiving/'
D={d['key']:d for d in json.load(open(P+'drafts/ALL-DRAFTS-2026-12-21.json'))}
IDS=json.load(open(P+'TMS-ID-MAP.json'))
for k_,d_ in D.items():
    if not d_.get('tms_id'): d_['tms_id']=IDS.get(k_)
M={m['key']:m for m in json.load(open(P+'techplan-2026-12-24/MERGED.json'))}
NB='AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026'
MX='Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.'
DEF='The customer created below stays on the Default tier (a new customer starts there).'
NOTE='Updating the cost also updates the sell price.'
OLDN='Updating the cost also updates the sell price to keep the margin.'
out=[]
def upd(k, why, **ch):
    c=copy.deepcopy(D[k]); c.update(ch); c['action']='update'; c['held']=False; c['hold_reason']=None; c['automation']=NB; c['why']=why; out.append(c)
def new(k, like, why, folder=None, held=False, **ch):
    c=copy.deepcopy(D.get(like) or M[like]); c.update(key=k,tms_id=None,action='create',held=held,hold_reason=None,automation=NB,basis=[],why=why); c.update(ch)
    if folder: c['folder_path']='PO and Receiving > '+folder
    out.append(c)
def E(*r): return [{'step':i+1,'results':x if isinstance(x,list) else [x]} for i,x in enumerate(r)]
def rep(k,frm,to):
    c=copy.deepcopy(D[k]); s=json.dumps([c['preconditions'],c['steps'],c['expected']],ensure_ascii=False); a,b=json.dumps(frm,ensure_ascii=False)[1:-1],json.dumps(to,ensure_ascii=False)[1:-1]
    assert a in s,(k,frm); p,st,ex=json.loads(s.replace(a,b)); return dict(preconditions=p,steps=st,expected=ex)

# --- question 18
upd('PR-S2-59','Question 18: Save as Draft never places the order; Save & Close places it when the PO has a vendor, a part and a destination for every part.',
 title='Saving a draft PO again as a Draft does not place it', refs='SV-13716, SV-6941 (S2-N3 S3-R14 S3-R20)',
 preconditions=["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Part Library and Inventory → View'.","Work at one location for the whole test.",
  'Have an inventory part created for this test, "PR-S2-59 Filter" (part number PR-S2-59-FILTER).','Have a PO created for this test with "New PO" and "Save as Draft": no vendor, one part line, 4 of "PR-S2-59 Filter". Write down its PO number.','Start on the "Tasks" page.'],
 steps=['Click the "Drafts" button.','Click "Open PO" on the row of the PO number you wrote down.','Click "Save & Close".','Click "Save as Draft".','Click the "Drafts" button.'],
 expected=E('The Drafts window lists the PO number you wrote down.','The New Purchase Order window opens with the same PO number and 4 of "PR-S2-59 Filter".','The confirmation "Save now and add the details later?" opens, because the PO has no vendor.','The confirmation closes and a message says the PO is saved as a Draft.',['The PO is still listed as a Draft, so no order was placed.']))
# --- question 21
c=copy.deepcopy(D['PR-S3-20'])
upd('PR-S3-20','Question 21: the number is reserved when staff choose Save as Draft; before that it is only a preview.',
 steps=['Open "Tasks".','Write down the number on the "Drafts" button (0 if there is no button).','Open "Purchase Orders".','Click "New PO".','Click "Save & Close".',"Turn off the computer's network connection.",'Click "Save as Draft".','Turn the network connection back on.','Click "Try Again".','Open "Tasks".'],
 expected=E('The Tasks page opens.','You have the number of drafts before the test.','The Purchase Orders list opens.','The "New Purchase Order" window opens.','The confirmation "Save now and add the details later?" opens.','The computer shows it is offline.',['The message "The PO number could not be reserved." shows with a "Try Again" button.','No PO number is shown as assigned.'],'The computer is back online.','The message "Saved PO [number] as a Draft." shows with a real PO number.','The "Drafts" button shows a number exactly one higher than the number you wrote down, so only one Draft was made.'))
upd('PR-S3-22','Question 21: until Save as Draft, the number shown is only a preview.', title='The next-number preview refreshes each time New PO opens',
 steps=['In the first browser, open "Purchase Orders".','In the first browser, click "New PO".','In the first browser, write down the number shown as a preview.','In the first browser, close the window without saving.','In the second browser, open "Purchase Orders".','In the second browser, click "New PO".','In the second browser, click "Save & Close".','In the second browser, click "Save as Draft".','In the first browser, click "New PO" again.'],
 expected=E('The Purchase Orders list opens.','The "New Purchase Order" window shows a next-number preview.','You have the first preview number.','The window closes.','The Purchase Orders list opens.','The "New Purchase Order" window opens.','The confirmation "Save now and add the details later?" opens.','The message "Saved PO [number] as a Draft." shows.','The preview shows a number different from the one the second browser just saved.'))
# --- question 22 / validation 16
c=D['PR-S5-63']
upd('PR-S5-63','Question 22 (and PRD Validation question 16): the part shows on the Receive tab but is on no PO until it is received; then it goes on the job\'s PO.',
 title='With ordering off, a removed part is on no PO until it is received',
 preconditions=[p.replace("'Vendor and order management → Delete'","'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete'") for p in c['preconditions']],
 steps=['Click "Remove Item" on the "PR-S5-63 Hose" line.','Click "Remove Item" in the confirmation.','Click "Parts" in the top menu.','Click "Tasks" under "Supply Chain" in the Parts left navigation.','Click the "Receive" tab.','Type "PR-S5-63" in Search.','Expand the group for "PR-S5-63 Customer".','Tick "PR-S5-63 Hose".','Click "Receive".','Type "PR-S5-63-INV" in "Vendor Invoice #".','Click "Receive Parts (1)".',"Open the work order for \"PR-S5-63 Customer\".",'Open the work order\'s PO.'],
 expected=E('The confirmation "Remove this item from the PO?" opens.','The message "Removed PR-S5-63 Hose from this PO. It is back in Receive." shows.','The Parts page opens.','Tasks opens.','The Receive tab opens.','The group for "PR-S5-63 Customer" is listed.','"PR-S5-63 Hose" is listed with no PO number: it is on no PO.','"PR-S5-63 Hose" is ticked.','Receive Parts opens with "PR-S5-63 Hose".','"Vendor Invoice #" shows PR-S5-63-INV.','Receive Parts closes with no error message.','"PR-S5-63 Hose" shows as received.','The PO lists "PR-S5-63 Hose" as received.'))
k='PR-A2-09'
new(k,'PR-S5-63','Question 22, for Delete PO: no test covered a deleted PO while ordering is off.',title='With ordering off, a deleted PO leaves its part on Receive and on no PO',refs='SV-13718 (S5-R14)',pictures=[],
 preconditions=[p.replace('PR-S5-63',k) for p in out[-1]['preconditions']],
 steps=['Open the PO\'s "⋮" menu.','Click "Delete PO".','Click "Delete PO" in the confirmation.','Click "Parts" in the top menu.','Click "Tasks" under "Supply Chain" in the Parts left navigation.','Click the "Receive" tab.',f'Type "{k}" in Search.',f'Expand the group for "{k} Customer".'],
 expected=E('The menu lists "Delete PO".','The confirmation opens.','The PO is deleted.','The Parts page opens.','Tasks opens, with no "Auth To Order" tab.','The Receive tab opens.',f'The group for "{k} Customer" is listed.',f'"{k} Hose" is listed with no PO number: it was not ordered again by itself.'))
# --- question 44
x=rep('PR-S9-02',OLDN,NOTE); x['preconditions'].insert(3,MX)
upd('PR-S9-02','Question 44: Tiered Pricing is live, so its shorter notice shows.',**x)
x=rep('PR-INV-043',OLDN,NOTE)
upd('PR-INV-043','Question 44: a line priced by Default still keeps its margin ($99.00); the notice is the shorter one.',**x)
MM='Make sure the default pricing matrix (Settings → PARTS → Pricing → "Pricing Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50.'
x=rep('PR-S9-10',MM,MX); s=json.dumps(x,ensure_ascii=False).replace('Its price still reads $85.00, not the matrix price of $75.00.','Its price reads $75.00 ($50.00 + 50%), not the $85.00 typed before.').replace('(quantity 1, cost no cost, price $85.00 typed by hand)','(quantity 1, no cost, price $85.00 typed by hand)'); assert '$50.00 + 50%' in s
upd('PR-S9-10','Question 44: from Tiered Pricing, the first cost prices the part, also over a price typed before.',title='A price typed before the part had a cost is replaced at its first cost',refs='SV-13722 (S9-R2 S9-R1)',**json.loads(s))
c=D['PR-INV-043-2']; s=json.dumps([c['preconditions'],c['steps'],c['expected']],ensure_ascii=False)
s=s.replace('Sell stays $85.00.','Sell changes to $75.00 ($50.00 + 50%).').replace('shows cost $50.00 and sell price $85.00.','shows cost $50.00 and sell price $75.00, not the $85.00 typed before.'); p,st,ex=json.loads(s); p.insert(1,MX); assert '$50.00 + 50%' in s
upd('PR-INV-043-2','Question 44: the first cost replaces a sell price typed before it. The test moves out of "What must not change" because this did change on 23 December.',title='Typing the first cost on Receive Parts replaces a sell price typed before',folder_path='PO and Receiving > Price parts at receipt and complete missing costs',preconditions=p,steps=st,expected=ex)
# TP-C-04 corrected
m=copy.deepcopy(M['PR-TP-C-04']); s=json.dumps([m['preconditions'],m['steps'],m['expected']],ensure_ascii=False).replace('Its price still reads $30.00, not the matrix price of $60.00 ($40.00 + 50%).','Its price reads $60.00 ($40.00 + 50%), not the $30.00 it had before.').replace(json.dumps(MM,ensure_ascii=False)[1:-1],json.dumps(MX,ensure_ascii=False)[1:-1]).replace('If the customer page shows pricing tiers, keep the customer on the Default tier.',DEF); p,st,ex=json.loads(s); assert '$30.00 it had before' in s and 'General Matrix' in s
new('PR-TP-C-04','PR-TP-C-03','Question 44: left out of today\'s write because it expected the $30.00 to stay.',title='A $0.00-cost part that has a price is priced again when a cost is entered',preconditions=p,steps=st,expected=ex,refs='SV-13722 (S9-R1 S9-R2)')
TIER=['Sign in as a user whose role has \'Vendor and order management → View\', \'Vendor and order management → Create & Edit\', \'See Financial Data\', \'Work orders → Create & Edit\', \'Work order lines → Create & Edit\' and \'Work orders → Order parts\'.','Work at one location where your role has these permissions.']
def tier_pre(k,part,extra): return TIER+[f'Have a pricing tier created for this test, "{k} Fleet". In the "General Matrix" (Settings → PARTS → Pricing → "Matrices"), the Default column marks up every cost from $0.00 to $1,000.00 by Markup % 50, and the "{k} Fleet" column by Markup % 20.',f'Have a vendor created for this test, "{k} Vendor", with no default tax.']+extra
k='PR-A2-01'
new(k,'PR-S9-02','Question 44: a line priced by another tier than Default takes that tier\'s price at a new cost.',title='A part on a tier customer\'s work order is priced by its tier at a new cost',refs='SV-13722 (S9-R1)',
 preconditions=tier_pre(k,'',[f'Have a customer created for this test, "{k} Customer", with its work order tier set to "{k} Fleet".',f'Have a work order created for this test for "{k} Customer" with part "{k} Pad" (quantity 1, cost $60.00, price $72.00, which the tier gave it).',f'Order "{k} Pad" from "{k} Vendor", nothing received.',f'Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "{k} Pad".']),
 steps=['In "Vendor Invoice #", type 240001.',f'In the Cost box of "{k} Pad", replace $60.00 with 50.00.','Click "Receive Parts (1)".',f'Open the work order for "{k} Customer".'],
 expected=E('"Vendor Invoice #" shows 240001.',['The Cost box shows $50.00.',f'The notice "{NOTE}" appears.'],'Receive Parts closes with no error message.',f'"{k} Pad" shows cost $50.00 and price $60.00 ($50.00 + 20%), not $75.00 from the Default column.'))
k='PR-A2-02'
sp=tier_pre(k,'',[f'Have a customer created for this test, "{k} Customer", with its Part Sales tier set to "{k} Fleet" and its work order tier left on Default.',f'Have a part sale created for this test for "{k} Customer" with part "{k} Pad" (quantity 1, cost $60.00, price $72.00, which the tier gave it), authorized.',f'Order "{k} Pad" from "{k} Vendor", nothing received.',f'Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "{k} Pad".'])
sp[0]="Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Part sales → Create & Edit'."
new(k,'PR-S9-02','Question 44: the same rule on a part sale, which has its own tier.',title='A part on a tier customer\'s part sale is priced by its tier at a new cost',refs='SV-13722 (S9-R1)',preconditions=sp,
 steps=['In "Vendor Invoice #", type 240002.',f'In the Cost box of "{k} Pad", replace $60.00 with 50.00.','Click "Receive Parts (1)".',f'Open the part sale for "{k} Customer".'],
 expected=E('"Vendor Invoice #" shows 240002.','The Cost box shows $50.00.','Receive Parts closes with no error message.',f'"{k} Pad" shows cost $50.00 and price $60.00 ($50.00 + 20%), not $75.00 from the Default column.'))
k='PR-A2-03'
new(k,'PR-S9-02','Question 44: a first cost on a tier customer\'s part.',title='A part\'s first cost is priced by the customer\'s tier, not Default',refs='SV-13722 (S9-R2)',
 preconditions=tier_pre(k,'',[f'Have a customer created for this test, "{k} Customer", with its work order tier set to "{k} Fleet".',f'Have a work order created for this test for "{k} Customer" with part "{k} Hose" (quantity 1, no cost, no price).',f'Order "{k} Hose" from "{k} Vendor", nothing received.',f'Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "{k} Hose".']),
 steps=['In "Vendor Invoice #", type 240003.',f'In the Cost box of "{k} Hose", type 40.00.','Click "Receive Parts (1)".',f'Open the work order for "{k} Customer".'],
 expected=E('"Vendor Invoice #" shows 240003.','The Cost box shows $40.00.','Receive Parts closes with no error message.',f'"{k} Hose" shows cost $40.00 and price $48.00 ($40.00 + 20%), not $60.00 from the Default column.'))
# --- question 71
c=D['PR-S14-44']; pre=[p.replace("'Vendor and order management → Create & Edit', 'Work orders → Create & Edit' and 'See Financial Data'","'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'") for p in c['preconditions']]
pre=[p.replace('with a line awaiting approval and a vendor part on it with description "PR-S14-44 Seal", quantity 1, and no part number','for customer "PR-S14-44 Customer" with one line awaiting approval. The line holds a vendor part "PR-S14-44 Seal" (quantity 1, cost $10.00, no sell price, no part number, vendor "PR-S14-44 Vendor")') for p in pre]
pre.insert(2,'Have a vendor created for this test, "PR-S14-44 Vendor".'); pre.append("Make sure Settings → Work Orders → 'Require Ordering Parts' is on.")
upd('PR-S14-44','Question 71: the sign is the Part Library page. The receipt is listed under the part with exactly the same number, periods included.',title='A number typed on the Requested tab is received on the part with that number',preconditions=pre,
 steps=['Open "Tasks".','Expand the group for "PR-S14-44 Customer".','Type "PR-S14-44-332.34" in the row\'s part number.','Type 25.00 in the row\'s Sell Price.','Click the row\'s "Save".','Open the work order for "PR-S14-44 Customer".','Approve the line.','Order "PR-S14-44 Seal" from the work order.','Click "Receive" for "PR-S14-44 Seal".','Type "PR-S14-44-INV" in "Vendor Invoice #".','Click "Receive Parts (1)".','Open the Part Library page of "PR-S14-44-332.34".','Open the Part Library page of "PR-S14-44-33234".'],
 expected=E('Tasks opens on the "Requested" tab.','The row "PR-S14-44 Seal" is listed with an empty part number.','The field shows "PR-S14-44-332.34".','Sell Price shows $25.00.','The row saves and leaves the Requested tab.','The work order opens.','The line shows as approved.','The part shows as ordered.','Receive Parts opens with "PR-S14-44 Seal".','"Vendor Invoice #" shows PR-S14-44-INV.','Receive Parts closes with no error message.','The receipt on vendor invoice PR-S14-44-INV is listed.','The receipt on vendor invoice PR-S14-44-INV is not listed.'))
# --- question 86
new('PR-A2-04','PR-S17-07','Question 86: a failure without its own reason in the PRD shows QuickBooks\' own message.',title='QB Unexported shows QuickBooks\' own message when there is no named reason',refs='SV-13730 (S17-R4 S17-R7)',folder='Keep QuickBooks bills complete and recoverable',
 preconditions=["Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location.",'Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected). You can also sign in to that QuickBooks company.','Have a vendor created for this test, "PR-A2-04 Vendor", already in QuickBooks from an earlier vendor invoice. In QuickBooks, make that vendor inactive.','Have a placed inventory PO for "PR-A2-04 Vendor" with 1 of "PR-A2-04 Filter" at cost $20.00, nothing received.'],
 steps=['Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-A2-04 Filter".','Type "PR-A2-04-INV" in "Vendor Invoice #".','Click "Receive Parts (1)".','Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.','Type "PR-A2-04-INV" in the search box.'],
 expected=E('Receive Parts opens with "PR-A2-04 Filter".','"Vendor Invoice #" shows PR-A2-04-INV.','"Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported." shows.','The Vendor Invoices list opens.',['The row shows the "QB Unexported" badge with a "Retry" button.','The reason under the badge is the message QuickBooks itself gave, about the inactive vendor. It is not empty and not a general text such as "Something went wrong".']))
# --- validation 14
c=D['PR-S1-127']; p=list(c['preconditions']); p.insert(3,'Have a work order created for this test for customer "PR-S1-127 Customer" with one line that is not approved, holding part "PR-S1-127 Hose" (quantity 1, no sell price), added by a user "PR-S1-127 Former". Then change that user\'s role to \'Vendor and order management → View\' only.')
p=[x.replace('Have a user "PR-S1-127 Viewer" at this location whose role has \'Vendor and order management → View\' only.','Have a user "PR-S1-127 Viewer" at this location whose role has \'Vendor and order management → View\' only and who has never worked on a part here.') for x in p]
upd('PR-S1-127','PRD Validation question 14: the filter also lists anyone who is currently the assignee of a part on Tasks at that location.',title='Assignee menu lists Unassigned, staff who can order and current assignees',preconditions=p,
 steps=c['steps'][:2]+['Tick "PR-S1-127 Former".','Untick "PR-S1-127 Former".','Tick "Unassigned".','Tick "PR-S1-127 Buyer".'],
 expected=E(c['expected'][0]['results'],['"Unassigned" is first.','"PR-S1-127 Buyer" is listed, because that role can order.','"PR-S1-127 Former" is listed, because that user is the assignee of "PR-S1-127 Hose".','"PR-S1-127 Viewer" is not listed.'],'The group for "PR-S1-127 Customer" is listed.','The filter clears.','"Unassigned" is ticked and the menu stays open.','Both are ticked and the menu stays open.'))
# --- validation 15
b=[x for x in D['PR-S1-81']['preconditions']]; k='PR-A2-05'; b=[x.replace('PR-S1-81',k) for x in b]
new(k,'PR-S1-81','PRD Validation question 15: staff without See Financial Data can save a Requested row with no sell price; the part stays Requested.',title='Without See Financial Data, a Requested row saves with no sell price',refs='SV-13715 (S1-R21 S1-R17)',preconditions=b,
 steps=['Click "Tasks" under "Supply Chain" in the Parts left navigation.',f'Type "{k}" in Search.','Expand the work order group.',f'Type 2 in the Qty of "{k}-ROTOR".','Click the row\'s "Save".','Reload the page.',f'Type "{k}" in Search.','Expand the work order group.'],
 expected=E('Tasks opens on the "Requested" tab.','The group is listed.','The rotor shows with no sell price amount.',['The cell shows 2 and "Unsaved" shows.','"Save" can be clicked; it does not ask for a Sell Price.'],'The row saves and "Unsaved" goes away.','Tasks opens again on the "Requested" tab.','The group is still listed: the part stays Requested until someone enters a sell price.','The rotor shows quantity 2.'))
k='PR-A2-06'; b=[x.replace('PR-S1-81',k) for x in D['PR-S1-81']['preconditions']]
b=[x.replace('quantity 1, vendor',f'quantity 1, vendor').replace(f'holding part "{k}-ROTOR" (description "{k} Rotor", quantity 1, vendor "{k} Vendor", cost $50.00, no sell price)',f'holding two parts from "{k} Vendor": "{k}-ROTOR" and "{k}-PAD" (each quantity 1, cost $50.00, no sell price)') for x in b]
assert any(f'{k}-PAD' in x for x in b)
new(k,'PR-S1-81','PRD Validation question 15, for the bar\'s Save.',title='Without See Financial Data, the bar\'s Save works with no sell price',refs='SV-13715 (S1-R21 S1-R17)',preconditions=b,
 steps=['Click "Tasks" under "Supply Chain" in the Parts left navigation.',f'Type "{k}" in Search.','Expand the work order group.',f'Type 2 in the Qty of "{k}-ROTOR".',f'Type 3 in the Qty of "{k}-PAD".',f'Tick "{k}-ROTOR".',f'Tick "{k}-PAD".','Click "Save" in the bar.'],
 expected=E('Tasks opens on the "Requested" tab.','The group is listed.','Both parts show with no sell price amount.','The cell shows 2 and "Unsaved" shows.','The cell shows 3 and "Unsaved" shows.','The row is ticked.','Both rows are ticked, and "Save" in the bar can be clicked.',['Both rows save: quantities 2 and 3 show and "Unsaved" goes away.','Both parts stay on the "Requested" tab.']))
# --- validation 17
new('PR-A2-07','PR-S19-07','PRD Validation question 17: after a Cancel, the Open API shows 0 still to come for the cancelled units.',title='API: cancelled units show 0 still to come and keep the ordered quantity',refs='SV-13732 (S2-R32)',held=False,
 automation='AUTOMATION: HOLD - waiting for the Open API work (SV-14670), which comes after the feature is built',no_manual=True,hold_reason='API-only behaviour: a manual tester has no API tool.',
 preconditions=['Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".','Have a placed inventory PO for "PR-A2-07 Vendor" with 4 of "PR-A2-07 Filter": 1 received, and the other 3 cancelled with "Cancel" on PO detail.'],
 steps=['Read the PO with the Open API.'],expected=E(['The filter line shows ordered 4 and received 1.','It shows 0 still to come, the same as PO detail.']))
# --- validation 37
new('PR-A2-08','PR-S13-22','PRD Validation question 37: a carrier invoice entered wrongly is fixed with Edit Vendor Invoice.',title='A wrong carrier invoice amount is fixed with Edit Vendor Invoice',refs='SV-13726 (S13-R16 S13-R57)',
 preconditions=[x.replace('PR-S13-22','PR-A2-08') for x in D['PR-S13-22']['preconditions']]+['The carrier invoice is unpaid and its month is open.'],pictures=[],
 steps=['Open "Vendor Invoices".','Type "PR-A2-08-FRT" in the search box.','Click the "PR-A2-08-FRT" row\'s "⋮".','Click "Edit Vendor Invoice".','Change the freight amount from $30.00 to 35.00.','Click "Save Vendor Invoice".'],
 expected=E('The Vendor Invoices list opens.','The carrier invoice "PR-A2-08-FRT" is listed for $30.00.','The menu lists "Edit Vendor Invoice" and does not list "Delete Vendor Invoice".','The carrier invoice opens as a form.','The amount shows $35.00.',['"Vendor Invoice PR-A2-08-FRT saved." shows.','The carrier invoice totals $35.00.']))

# ===== answers of 24 Dec 17:26 UTC (question page 16, 20, 40, 103, 108; PRD Validation cards 29, 47, 72, 78)
# --- question 20
c=D['PR-S3-45']
upd('PR-S3-45',"Question 20: a reserved Draft left with no parts is removed; only the history or the Audit Log keeps it.",title="A reserved Draft left with no parts is removed",pictures=[],
 preconditions=[p.replace("'Vendor and order management → Create & Edit'","'Vendor and order management → View', 'Vendor and order management → Create & Edit'") for p in c['preconditions']],
 steps=c['steps'][:6]+['Open "Purchase Orders".','Search for the Draft PO number you wrote down.',"Replace it with the work order's number.",'Open that PO.','Open "Tasks".','Click the "Drafts" button, if it shows.'],
 expected=[dict(e) for e in c['expected'][:6]]+[{'step':i,'results':r} for i,r in ((7,['The Purchase Orders list opens.']),(8,['No PO with that number is listed.']),(9,["The work order's one PO is listed."]),(10,['It lists "PR-S3-45 Filter" and "PR-S3-45 Radiator".']),(11,['The Tasks page opens.']),(12,['The Drafts window does not list the Draft PO number you wrote down. If there is no "Drafts" button, there are no drafts left, which is also right.']))])
# --- question 40
upd('PR-INV-087',"Question 40: the ordered quantity stays at the original figure and the extra shows as received. The test said the opposite (the PO quantity goes up, as it does today), so it is no longer a before-and-after comparison.",
 title='Receiving more than ordered keeps the ordered quantity on the PO',folder_path='PO and Receiving > Receive actual quantities in one flow',refs='SV-13719 (S6-R9) SV-13716 (S2-R32)',pictures=[],
 preconditions=['Sign in as a user whose role has \'Vendor and order management → View\', \'Vendor and order management → Create & Edit\' and \'See Financial Data\'.','Have a vendor created for this test, "PR-INV-87 Vendor".','Have an inventory PO created for this test for "PR-INV-87 Vendor", with one placed line: "PR-INV-87 Filter" (part number PRINV87-FLT, quantity 2, cost $5.00), nothing received. Write down its PO number.'],
 steps=D['PR-INV-087']['steps'][:9]+['Type the PO number in the search box at the top of the page.','Click the PO in the search results.'],
 expected=E('The Parts page opens.','The Purchase Orders list opens.','Receive Parts opens.','"PR-INV-87 Filter" is ticked.','"Vendor Invoice #" shows PR-INV-87-1.','"Invoice Date" shows the date.','The line shows "More than ordered: 2 ordered originally, 0 already received."','A question asks "Receive more than is on the order?"','The receipt saves.','The PO shows in the results.','PO detail shows "PR-INV-87 Filter" with Ordered 2, Received 3 and Outstanding 0.'))
# --- question 108
x=rep('PR-INV-005','"PR-INV-5 Wiper" has no "Pick" button and does not show "In Stock".','"PR-INV-5 Wiper" shows "Received", has no "Pick" button and does not show "In Stock".')
upd('PR-INV-005','Question 108: with picking off, an approved stock part shows "Received", as today.',title='With picking off an approved inventory part shows Received without Pick',**x)
# --- validation card 29
k='PR-A2-12'; b=[p.replace('PR-S3-9',k) for p in D['PR-S3-09']['preconditions']]
b[0]="Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'Work orders → Order parts'. The role does not have 'Work order lines → Create & Edit'."
new(k,'PR-S3-09',"PRD Validation page, New PO question (card 29): Work orders › Order parts and Vendor and order management › Create & Edit are enough to put a part on a work order from New PO; editing work order lines is not needed.",title='New PO adds a part to a job for staff who cannot edit work order lines',refs='SV-6941, SV-13729 (S3-R23 S16-R4)',pictures=[],preconditions=b,
 steps=[t.replace('PR-S3-9',k) for t in D['PR-S3-09']['steps']],expected=json.loads(json.dumps(D['PR-S3-09']['expected'],ensure_ascii=False).replace('PR-S3-9',k)))
# --- validation card 72
k='PR-A2-10'
new(k,'PR-S1-74',"PRD Validation page, Fixed Line Total question (card 72): the part's share of the fixed amount is its sell price, the box is read-only, and the part is Quoted once it has a description and a quantity.",title='On a Fixed Line Total line, a Requested part needs no typed sell price',refs='SV-13715 (S1-R17 S1-R21 S1-R31)',pictures=[],
 preconditions=[p.replace('PR-S1-74',k) for p in D['PR-S1-74']['preconditions'][:4]]+[f'Have a work order for customer "{k} Customer" with one line that is not approved, set to Fixed Line Total $150.00, with no labor and one part, "{k}-ROTOR" (no description, quantity 1, vendor "{k} Vendor", cost $50.00).',f'Open the work order and note the sell price it shows for "{k}-ROTOR".']+D['PR-S1-74']['preconditions'][5:],
 steps=['Click "Tasks" under "Supply Chain" in the Parts left navigation.',f'Type "{k}" in Search.','Expand the work order group.',f'Click the Sell Price of "{k}-ROTOR".','Click the Description cell.',f'Type "{k} Rotor".','Click the row\'s "Save".','Open the work order.'],
 expected=E('Tasks opens on the "Requested" tab.','The group is listed.',f'"{k}-ROTOR" shows the sell price you noted on the work order.','Nothing opens to type in: the sell price is read-only.','The cell opens for typing.','The Description shows the text.',"The row saves without asking for a sell price and leaves the Requested tab.",f'"{k}-ROTOR" shows "Quoted", and the line still totals $150.00.'))
# --- validation card 78
c=D['PR-S13-109']; pre=[p for p in c['preconditions']]
pre[-1]='Have vendor invoice "PR-S13-109-INV" from "PR-S13-109 Vendor" for 1 part at $100.00, posted, paid in full and dated two months ago.'
pre.append('Make sure that in Accounting Hub the month two months ago is closed, and last month and this month are open (for example, on December 3: October closed, November and December open).')
upd('PR-S13-109',"PRD Validation page, closed-month question (card 78): a held correction to a vendor invoice in a closed month is dated in the first open month, not on the day of the edit.",title='A held closed-month correction is dated in the first open month',refs='SV-13722 (S9-R13) SV-13726 (S13-R52 S13-R56)',preconditions=pre,
 expected=[dict(e) if e['step']!=5 else {'step':5,'results':["The credit's date is in last month, the first open month. It is not today's date and not in the invoice's own month."]} for e in c['expected']])
k='PR-A2-11'; c=D['PR-S13-39']; b=[p.replace('PR-S13-39',k) for p in c['preconditions']]
b.insert(1,"Run this test around midday in the first location's time zone, so no date rolls over during the test.")
b=[p.replace('paid in full with a vendor payment of $340.00.','dated 5 days ago, paid in full with a vendor payment of $340.00.') for p in b]; assert any('5 days ago' in p for p in b)
st=[t.replace('PR-S13-39',k) for t in c['steps']]+[f'Open "{k}-123-A1".']; ex=json.loads(json.dumps(c['expected'],ensure_ascii=False).replace('PR-S13-39',k))+[{'step':len(st),'results':["Its invoice date is today's date in the first location's time zone, not the original's date of 5 days ago."]}]
new(k,'PR-S13-39',"PRD Validation page, closed-month question (card 78): the day of the edit stays for every other hold. This keeps the check the changed test above used to make.",title='A correction held for another reason is dated on the day of the edit',refs='SV-13726 (S13-R52 S13-R45)',pictures=[],preconditions=b,steps=st,expected=ex)
exec(open(P+'second-list-2026-12-24/part2.py').read())
# --- question 94: the two window checks the design test held; is there a test already?
rm=[{'key':'PR-D-64','tms_id':D['PR-D-64']['tms_id'],'title':D['PR-D-64']['title'],'why':'Question 94: the window follows the PRD (title with a full stop, no subtitle), so the design version is no longer needed. The PRD version is already tested by PR-S1-100 to PR-S1-104.'}]
rm+=[{'key':'PR-D-75','tms_id':D['PR-D-75']['tms_id'],'title':D['PR-D-75']['title'],'why':"Question 103: the Settings page keeps saving as today, so the design's extra line is not built. The question before the switch is already tested by PR-TP-A-01 to PR-TP-A-04 (C%s, C%s, C%s, C%s)."%tuple(IDS['PR-TP-A-0%d'%i] for i in (1,2,3,4))},
 {'key':'PR-D-84','tms_id':D['PR-D-84']['tms_id'],'title':D['PR-D-84']['title'],'why':'Question 108: the part shows "Received", not the design\'s "Picked". Tested by PR-INV-005 (C%s), changed above.'%IDS['PR-INV-005']}]
rm+=rm2
# --- wording only: Tiered Pricing's labels in the preconditions (live since 23 Dec)
done={c['key'] for c in out}; word=[]
OLDD='If the customer page shows pricing tiers, keep the customer on the Default tier.'
for d in D.values():
    if d.get('remove') or d['key'] in done or d['key'] in {r['key'] for r in rm}: continue
    pre=[MX if p_==MM else DEF if p_==OLDD else p_.replace('Make sure the location\'s pricing matrix gives a sell price','Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") gives, in its Default column, a sell price').replace('Make sure Settings → PARTS → Pricing has a pricing matrix row that covers a $120.00 cost with a 50% markup, so a $120.00 cost gives a $180.00 sell price.','Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up a $120.00 cost by 50% in its Default column, so a $120.00 cost gives a $180.00 sell price.') for p_ in d['preconditions']]
    ex=json.loads(json.dumps(d['expected'],ensure_ascii=False).replace('from the default matrix','from the General Matrix'))
    if pre!=d['preconditions'] or ex!=d['expected']:
        w=copy.deepcopy(d); w.update(preconditions=pre,expected=ex,action='update',why='Wording only: Tiered Pricing renamed the default matrix to "General Matrix" and gives every customer a tier.'); word.append(w)
json.dump({'date':'2026-12-24','status':'waiting for the QA lead\'s yes; nothing written','cases':out,'wording_only':word,'remove':rm},open(P+'second-list-2026-12-24/SECOND-LIST.json','w'),indent=1,ensure_ascii=False)
for c in out:
    assert len(c['title'])<=80,(c['key'],len(c['title'])); assert len(c['steps'])==len(c['expected']),(c['key'],len(c['steps']),len(c['expected'])); assert ';' not in c['title']
md=['# PO and Receiving: second list (24 Dec 2026)','','Tests affected by Ammar\'s answers of 23 and 24 December. Nothing here is in TMS yet.','']
for c in out:
    md+=['## %s · %s'%('Change C%s'%c['tms_id'] if c['tms_id'] else 'New',c['title']),'','Why: '+c['why'],'','**Preconditions**','']+['- '+p for p in c['preconditions']]+['','**Steps and expected results**','']
    for i,s in enumerate(c['steps']): md+=['%d. %s'%(i+1,s)]+['   - '+r for r in c['expected'][i]['results']]
    md+=['',c['automation'],'']
md+=['## Wording only (%d tests)'%len(word),'','The preconditions name the General Matrix (Settings → PARTS → Pricing → Matrices) and the Default tier, because Tiered Pricing renamed them on 23 December. Steps and results do not change.','']+['- C%s %s'%(w['tms_id'],w['title']) for w in word]+['']
md+=['## Remove','']+['- C%s "%s". %s'%(r['tms_id'],r['title'],r['why']) for r in rm]
open(P+'second-list-2026-12-24/PO and Receiving - second list (24 Dec 2026).md','w').write('\n'.join(md)+'\n'); print(len(out),sum(c['action']=='update' for c in out),sum(c['action']=='create' for c in out))
print('wording',len(word),[w['key'] for w in word])
