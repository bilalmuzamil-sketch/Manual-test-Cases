"""Group 4 of the sixth list: Ammar's answers q104 to q113 (cards 86 to 95) on "Fast POs PRD Review", saved 28 Dec 2026 16:55 UTC. Writes out/DRAFTS-4.json."""
import json,os,copy
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A={d['key']:d for d in json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json')) if not d.get('remove')}
for c in json.load(open('../fifth-list-2026-12-28/FIFTH-LIST.json'))['cases']: A[c['key']]=c
NOW='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'; OUT=[]; ROOT='PO and Receiving > '
F={'s14':'Keep confirmed alternate part numbers searchable','s2':'Order work-order parts and inventory','s9':'Price parts at receipt and complete missing costs','s6':'Receive actual quantities in one flow','s16':'Preserve page permissions and financial visibility','s5':'Correct preparation and resolve actual commitments','s13':'Keep one vendor invoice across POs','s17':'Keep QuickBooks bills complete and recoverable','s18':'Keep Accounting Hub bills and credits aligned'}
def rows(d,R): d['steps']=[a for a,_ in R]; d['expected']=[{'step':i+1,'results':[r] if isinstance(r,str) else r} for i,(_,r) in enumerate(R)]
def new(key,q,folder,title,refs,pre,R,why=''):
    k=key; d={'key':k,'action':'create','folder_path':ROOT+F[folder],'title':title,'preconditions':[p.replace('@',k) for p in pre],'automation':NOW,'refs':refs,'pictures':[],'points':[q],'source':'"Fast POs PRD Review", card %d (%s), Ammar Mughamis, 28 Dec 2026'%(int(q[1:])-18,q),'why':why}
    rows(d,[(a.replace('@',k),[x.replace('@',k) for x in ([r] if isinstance(r,str) else r)]) for a,r in R]); OUT.append(d)
def upd(key,q,why,**f):
    d=copy.deepcopy(A[key]); d.update(action='update',automation=NOW,points=[q],why=why,source='"Fast POs PRD Review", card %d (%s), Ammar Mughamis, 28 Dec 2026'%(int(q[1:])-18,q))
    R=f.pop('R',None); d.update(f); 
    if R: rows(d,R)
    OUT.append(d); return d
def role(*p,no=()): return "Sign in as a user whose role has "+(', '.join("'%s'"%x for x in p[:-1])+" and '%s'"%p[-1] if len(p)>1 else "'%s'"%p[0])+((", and does not have "+' or '.join("'%s'"%x for x in no)) if no else '')+'.'
VV,VC,VD='Vendor and order management → View','Vendor and order management → Create & Edit','Vendor and order management → Delete'
SF,WV,OP,WC,LC='See Financial Data','Work orders → View','Work orders → Order parts','Work orders → Create & Edit','Work order lines → Create & Edit'
PC,PD,IV,AP='Part sales → Create & Edit','Part sales → Delete','Part Library and Inventory → View','See AP / AR Data'
ONE='Work at one location for the whole test.'; NOBOOKS='Make sure the location is connected to neither QuickBooks nor Accounting Hub.'
ORD="Make sure Settings → Work Orders → 'Require Ordering Parts' is on."; ORDOFF="Make sure Settings → Work Orders → 'Require Ordering Parts' is off."
RBC="Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off."; INT="Make sure Settings → Work Orders → 'Internal Work Orders' is on."
nav=lambda x:'Click "%s" under "Supply Chain" in the Parts left navigation (top menu "Parts").'%x
TASKS=(nav('Tasks'),'Tasks opens on the "Requested" tab.'); PO=(nav('Purchase Orders'),'The Purchase Orders list opens.'); VI=(nav('Vendor Invoices'),'The Vendor Invoices list opens.')
REC=('Click the "Receive" tab.','The Receive tab opens.'); GS='Type %s in the global search box at the top of the page.'
Q=lambda s:'"%s"'%s

# ---- q104: an empty part number on a closed Internal or No Charge work order can be typed; a filled one is locked
CL=lambda k,extra='':['Have a vendor created for this test, "@ Vendor".','Have a No Charge work order created for this test for customer "@ Customer" with one approved line holding a vendor part with no part number, description "@ Gasket" (quantity 1, cost $15.00, vendor "@ Vendor"), ordered and not received. Have the work order closed.'+extra]
d=upd('PR-S14-17','q104','On a closed job only a filled number is locked now; an empty one can be typed',title='On a closed Internal work order only a filled part number is locked')
d['expected'][3]['results']=['The part number is read-only text.','A tooltip reads "The part number can’t be edited once the work order is closed."']
d['steps'][4]='Click the empty part number on the "PR-S14-17 Gasket" row.'; d['expected'][4]['results']=['A field opens for typing the part number, with no tooltip about the closed work order.']
upd('PR-INV-066-2','q104','The title says it is about a filled number',title='On a closed Internal work order a filled part number is read-only',automation=NOW)
new('PR-F6-4-01','q104','s14','On a closed No Charge job an empty part number can be typed on Tasks','SV-13727 (S14-R1) SV-13715 (S1-R43)',[role(VV,VC,WV,OP,SF),ONE,ORD,RBC,INT]+CL(1),[TASKS,REC,
 ('Type "@" in Search.','The work order group is listed.'),('Expand the group.','The "@ Gasket" row shows an empty part number.'),('Click the empty part number on the row.','A field opens for typing the part number.'),
 ('Type "@-GSK" as the part number.','The field shows "@-GSK".'),('Click "Save" on the row.','The row shows part number "@-GSK".'),
 ('Hover over the part number on the row.',['The part number is read-only text now that it is filled.','A tooltip reads "The part number can’t be edited once the work order is closed."']),
 ('Click the work order number on the row.',['The work order opens and is still closed: nobody had to reopen it.','Its part shows part number "@-GSK".'])])
new('PR-F6-4-02','q104','s14','On a closed No Charge job a number typed in Receive Parts lets it be received','SV-13727 (S14-R1) SV-13719 (S6-R37 S6-R38)',[role(VV,VC,WV,OP,SF),ONE,ORD,RBC,INT]+CL(1),[TASKS,REC,
 ('Type "@" in Search.','The work order group is listed.'),('Expand the group.','The "@ Gasket" row shows an empty part number.'),('Click "Receive" on the "@ Gasket" row.','Receive Parts opens with "@ Gasket" and an empty part number box.'),
 ('Type "@-INV" in "Vendor Invoice #".','"Vendor Invoice #" shows "@-INV".'),('Hover over "Receive Parts (1)".',['The button is disabled.','A tooltip says that a part number is needed.']),
 ('Type "@-GSK" as the part number.','The part number box shows "@-GSK" and "Receive Parts (1)" can be clicked.'),('Click "Receive Parts (1)".','The receipt saves and Tasks shows again.'),
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.',['The work order is still closed.','Its part shows part number "@-GSK" and is received.'])])
new('PR-F6-4-03','q104','s14','On a closed No Charge job an empty part number can be typed on PO detail','SV-13727 (S14-R1)',[role(VV,VC,WV,OP,SF),ONE,ORD,RBC,INT]+CL(1,' Note the PO number.'),[PO,
 ('Type the noted PO number in the list\'s search.','The PO is listed.'),('Open the PO.','PO detail shows the "@ Gasket" line with an empty part number.'),('Click the empty part number on the line.','A field opens for typing the part number.'),
 ('Type "@-GSK" as the part number.','The field shows "@-GSK".'),('Click "Save" on the line\'s row.','The line shows part number "@-GSK".'),
 ('Hover over the part number on the line.',['The part number is read-only text now that it is filled.','A tooltip reads "The part number can’t be edited once the work order is closed."'])])
new('PR-F6-4-04','q104','s14','On a closed No Charge job an empty number can be typed on Auth To Order','SV-13727 (S14-R1) SV-13718 (S5-R25) SV-13715 (S1-R25)',[role(VV,VC,WV,OP,SF),ONE,ORD,RBC,INT]+CL(1,' After that, have the gasket taken off its PO with "Remove Item", so it is back on the Tasks "Auth To Order" tab.'),[TASKS,
 ('Click the "Auth To Order" tab.','The Auth To Order tab opens.'),('Type "@" in Search.','The work order group is listed.'),('Expand the group.','The "@ Gasket" row shows an empty part number.'),('Click the empty part number on the row.','A field opens for typing the part number.'),
 ('Type "@-GSK" as the part number.','The field shows "@-GSK".'),('Click "Save" on the row.','The row shows part number "@-GSK".'),
 ('Hover over the part number on the row.',['The part number is read-only text now that it is filled.','A tooltip reads "The part number can’t be edited once the work order is closed."'])])

# ---- q105: on a placed stock PO only the part number and the quantity can be edited on PO detail
CORE='Have a placed inventory PO for "@ Vendor" with one line, "@ Alternator" (part number @-ALT, quantity 2, cost $120.00, core charge $50.00), nothing received. Note the PO number.'
new('PR-F6-4-05','q105','s2','On a placed stock PO only the part number and quantity can be edited','SV-13727 (S14-R1) SV-13719 (S6-R29)',[role(VV,VC,IV,SF),ONE,'Have a vendor created for this test, "@ Vendor".',CORE],[PO,
 ('Open the noted PO.',['PO detail shows the "@ Alternator" line with quantity 2 and cost $120.00.','No pencil or menu on the line opens a window named "Edit Order Item".']),
 ('Click the cost on the line.','Nothing opens for typing: the cost stays $120.00.'),('Click the core charge on the line\'s core row.','Nothing opens for typing: the core charge stays $50.00.'),
 ('Click the description on the line.','Nothing opens for typing: the description stays "@ Alternator".'),('Click the quantity on the line.','The quantity opens for typing and reads 2.'),
 ('Type 3 as the quantity.','The quantity reads 3.'),('Click "Save" on the line\'s row.','The line shows 3 ordered. Cost and core charge have not changed.'),
 ('Click the part number on the line.','A way to pick another part opens.')])
new('PR-F6-4-06','q105','s2','A wrong core charge on a stock PO is fixed by removing and adding the part','SV-13727 (S14-R1) SV-13716 (S2-R4) SV-13718 (S5-R25)',[role(VV,VC,VD,IV,SF),ONE,'Have a vendor created for this test, "@ Vendor".','Have an inventory part created for this test, "@ Alternator" (part number @-ALT), with vendor "@ Vendor".',CORE],[PO,
 ('Open the noted PO.','PO detail shows the "@ Alternator" line with core charge $50.00.'),('Click "Remove Item" on the "@ Alternator" line.','A confirmation asks "Remove this item from the PO?"'),
 ('Click "Remove Item" in the confirmation.','The line leaves the PO and the PO page stays open.'),('Click "Add Part".','The Add Part window opens with "Destination" reading "Inventory".'),
 ('Choose "@ Alternator" as the part.','The part fills in.'),('Type 2 in "Quantity".','"Quantity" reads 2.'),('Type 120.00 in "Cost".','"Cost" reads $120.00.'),('Type 60.00 in "Core".','"Core" reads $60.00.'),
 ('Click "Add".','The part moves into the parts list of the window.'),('Click "Save & Close".',['The "@ Alternator" line shows "Draft" and core charge $60.00.','"Order" shows beside the vendor order\'s name.']),
 ('Click "Order" beside the vendor order\'s name.','The "@ Alternator" line is Ordered, quantity 2, with core charge $60.00.')])
new('PR-F6-4-07','q105','s16','Without See Financial Data, Add Part on a stock PO has no Core field','SV-13729 (S16-R9) SV-13716 (S2-R4)',[role(VV,VC,IV,no=(SF,)),ONE,'Have a vendor created for this test, "@ Vendor".','Have a placed inventory PO for "@ Vendor" with one line, "@ Filter" (quantity 2), nothing received. Note the PO number.'],[PO,
 ('Open the noted PO.','PO detail shows the "@ Filter" line.'),('Click "Add Part".',['The Add Part window opens, and a part and a quantity can be entered.','It has no "Core" field and no "Cost" field.'])])

# ---- q106: Avg Cost when stock is at or below zero and the cost is entered or corrected later
MX='Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.'
def neg(n,rest): return ['Have a vendor created for this test, "@ Vendor", with no default tax.','Have an inventory part created for this test, "@ Filter", with no category, Fixed Sell Price off and none in stock at this location. Then have %d of them added from stock to a work order for "@ Customer", so Total Qty reads -%d. Note the cost they show on the work order.'%(n,n),rest]
OPENVI=lambda c,l:[VI,('Open vendor invoice "@-INV".','The vendor invoice opens with 2 "@ Filter" %s.'%l),('Click "Edit Vendor Invoice".','The page turns into the form.')]
INVPART=[('Click "Inventory" in the Parts left navigation (top menu "Parts").','The Inventory page opens.')]
R9=[role(VV,VC,IV,WV,SF),ONE,NOBOOKS]
new('PR-F6-4-08','q106','s9','A missing cost entered while stock is below zero becomes the Avg Cost','SV-13722 (S9-R32 S9-R12)',R9+[MX]+neg(3,'After that, have 2 "@ Filter" received with a blank cost on vendor invoice "@-INV" from "@ Vendor", unpaid, so Total Qty reads -1 (-3 + 2).'),
 OPENVI(0,'and an empty cost')+[('Type 10.00 in the Cost box of "@ Filter".','The line Total reads $20.00 (2 × $10.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.')]+INVPART+[
 ('Click "@ Filter" in the Inventory list.',['Total Qty still reads -1.','Avg Cost reads $10.00, not $0.00.','Sell Price reads $15.00 ($10.00 + 50%).']),
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.','The work order opens.'),('Click the "Parts" tab.','The 3 "@ Filter" still show the noted cost.')])
new('PR-F6-4-09','q106','s9','A wrong cost corrected while stock is below zero becomes the Avg Cost','SV-13722 (S9-R32 S9-R12 S9-R18)',R9+[MX]+neg(3,'After that, have 2 "@ Filter" received at a wrong cost of $2.00 on vendor invoice "@-INV" from "@ Vendor", unpaid, so Total Qty reads -1 (-3 + 2).'),
 OPENVI(0,'at $2.00')+[('Change the cost of "@ Filter" to 20.00.','The line Total reads $40.00 (2 × $20.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.')]+INVPART+[
 ('Click "@ Filter" in the Inventory list.',['Total Qty still reads -1.','Avg Cost reads $20.00, not $2.00.','Sell Price reads $30.00 ($20.00 + 50%).'])])
new('PR-F6-4-10','q106','s9','A missing cost entered while stock is exactly 0 becomes the Avg Cost','SV-13722 (S9-R32)',R9+[MX]+neg(2,'After that, have 2 "@ Filter" received with a blank cost on vendor invoice "@-INV" from "@ Vendor", unpaid, so Total Qty reads 0 (-2 + 2).'),
 OPENVI(0,'and an empty cost')+[('Type 10.00 in the Cost box of "@ Filter".','The line Total reads $20.00 (2 × $10.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.')]+INVPART+[
 ('Click "@ Filter" in the Inventory list.',['Total Qty reads 0.','Avg Cost reads $10.00, not $0.00.','Sell Price reads $15.00 ($10.00 + 50%).'])])
new('PR-F6-4-11','q106','s9','A later delivery\'s cost stays the Avg Cost when an older cost comes in','SV-13722 (S9-R32)',R9+[MX]+neg(5,'After that, have 2 "@ Filter" received with a blank cost on vendor invoice "@-INV" from "@ Vendor", unpaid, and then 1 more received at $12.00 on vendor invoice "@-INV2". Total Qty reads -2 (-5 + 2 + 1), Avg Cost $12.00 and Sell Price $18.00.'),
 OPENVI(0,'and an empty cost')+[('Type 10.00 in the Cost box of "@ Filter".','The line Total reads $20.00 (2 × $10.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.')]+INVPART+[
 ('Click "@ Filter" in the Inventory list.',['Total Qty still reads -2.','Avg Cost still reads $12.00, the cost of the later delivery.','Sell Price still reads $18.00 ($12.00 + 50%).'])])
p=neg(3,'After that, have 2 "@ Filter" received with a blank cost on vendor invoice "@-INV" from "@ Vendor", unpaid, so Total Qty reads -1 (-3 + 2).'); p[1]=p[1].replace('Fixed Sell Price off','a Fixed Sell Price of $25.00').replace(' Note the cost they show on the work order.','')
new('PR-F6-4-12','q106','s9','A Fixed Sell Price stays when a cost comes in while stock is below zero','SV-13722 (S9-R32)',R9+p,
 OPENVI(0,'and an empty cost')+[('Type 10.00 in the Cost box of "@ Filter".','The line Total reads $20.00 (2 × $10.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.')]+INVPART+[
 ('Click "@ Filter" in the Inventory list.',['Avg Cost reads $10.00.','Sell Price still reads $25.00.'])])

# ---- q107: Receive on the Purchase Orders list and on PO detail needs Create & Edit
FULL=lambda k:role(VV,VC,WV,OP,IV,SF)
def cut(key,a,b): # keep steps outside a..b (1-based, inclusive)
    x=A[key]; return [(s,x['expected'][i]['results']) for i,s in enumerate(x['steps']) if not a<=i+1<=b]
upd('PR-S6-35','q107','Receive on PO detail needs Create & Edit, so the test uses that right',title='From PO detail, staff with Create & Edit can set a missing vendor',preconditions=[FULL(0)]+A['PR-S6-35']['preconditions'][1:],refs='SV-13719 (S6-R2) SV-13728 (S15-R29)')
upd('PR-S6-37','q107','Receive on the list needs Create & Edit; staff without it have no button there',title='From the Purchase Orders list, staff with Create & Edit set a missing vendor',preconditions=[FULL(0)]+A['PR-S6-37']['preconditions'][1:],refs='SV-13719 (S6-R2) SV-13728 (S15-R29)',R=[(s,A['PR-S6-37']['expected'][i]['results']) for i,s in enumerate(A['PR-S6-37']['steps'][:3])]+[
 ('Tick "PR-S6-37 Hose".','The "PR-S6-37 Hose" line shows "Vendor Missing" with an "Assign Vendor" button.'),('Click "Assign Vendor".','A vendor choice opens.'),('Choose "PR-S6-37 Napa".','The line shows "PR-S6-37 Napa".'),
 ('Tick "PR-S6-37 Belt" if it is not ticked.','Both lines are ticked.'),('Type "PR-S6-37-86" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-37-86".'),('Click the save button.','The receipt is saved.'),
 ('Type "PR-S6-37 Hose" in the search box at the top of the page.','The search results list a purchase order holding "PR-S6-37 Hose".'),('Click the purchase order in the search results.','PO detail shows both parts received from "PR-S6-37 Napa".')])
upd('PR-F5-3-07','q107','Staff without Create & Edit have no Receive button on PO detail',title='From Tasks or Work Orders any receiver can change the vendor',R=cut('PR-F5-3-07',8,12))
upd('PR-F5-3-03','q107','Staff without Create & Edit have no Receive button on the Purchase Orders list',title='Without Create & Edit, Vendor is read-only when receiving from a work order',R=cut('PR-F5-3-03',6,10))
upd('PR-F5-3-06','q107','Starts from the work order, where staff without Create & Edit can receive',R=[('Open the work order for "PR-F5-3-06 Customer" from "Work Orders" in the top menu.','The work order opens with both parts waiting to be received.'),
 ('Click "Receive" on "PR-F5-3-06 Filter".','Receive Parts opens with "Vendor" reading "PR-F5-3-06 Napa". "PR-F5-3-06 Filter" is listed and "PR-F5-3-06 Belt" is not.')]+cut('PR-F5-3-06',1,3))
x=A['PR-INV-073']; upd('PR-INV-073','q107','Receive on the list and on PO detail needs Create & Edit, as today',title='With Order parts only, Receive is not on Purchase Orders or PO detail',refs='SV-13728 (S15-R29), SV-13729 (S16-R20), INV-73',R=[(x['steps'][0],x['expected'][0]['results']),(x['steps'][1],x['expected'][1]['results']),
 (x['steps'][2],['The work order\'s PO is listed.','Its row has no "Receive" button and no tick box.']),(x['steps'][3],['PO detail opens with "PR-INV-73 Pump".','There is no "Receive" button.']),
 ('Open the work order for "PR-INV-73 Customer" from "Work Orders" in the top menu.','The work order opens.'),('Click "Receive" on "PR-INV-73 Pump".','Receive Parts opens with "PR-INV-73 Pump", and "Qty Received" can be typed in.')])
x=A['PR-TP-A-21']; upd('PR-TP-A-21','q107','No Receive button on PO detail without Create & Edit; they receive from the work order',R=[(x['steps'][0],x['expected'][0]['results']+['There is no "Receive" button on PO detail.']),
 ('Open the work order for "PR-TP-A-21 Customer" from "Work Orders" in the top menu.','The work order opens.'),('Click "Receive" on "PR-TP-A-21 Hose".','"Receive Parts" opens and "PR-TP-A-21 Hose" can be edited: a number can be typed in its "Qty Received".')])
upd('PR-S6-86','q107','Staff with this role cannot receive from PO detail, so the test receives from the work order',title="Staff who can't open Vendor Invoices return to the work order after receiving",R=[('Open the work order for "PR-S6-86 Customer".','"PR-S6-86 Hose" shows "Awaiting".'),
 ('Click "Receive" on "PR-S6-86 Hose".','Receive Parts opens with "PR-S6-86 Hose" ticked.'),('Type "PR-S6-86-INV" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-86-INV".'),
 ('Click "Receive Parts (1)".',['The work order shows again, with "PR-S6-86 Hose" received.','The Vendor Invoices list does not open and no "no access" page shows.'])])
d=upd('PR-INV-041-2','q107','This role sees no Receive button on the list'); d['expected'][7]['results']=['The work order\'s PO is still listed: the vendor receipt is still outstanding.']
d=upd('PR-INV-084','q107','Says which right is needed to see Receive',automation=A['PR-INV-084']['automation']); d['preconditions']=[role(VV,VC,SF)]+d['preconditions']
new('PR-F6-4-13','q107','s16','Part sale staff receive from the part sale, not from Purchase Orders','SV-13728 (S15-R29) SV-13729 (S16-R20)',[role(PC,VV,SF,no=(VC,)),ONE,ORD,'Have a vendor created for this test, "@ Vendor".','Have an authorized part sale for customer "@ Customer" with "@ Mirror" (quantity 1, cost $20.00, vendor "@ Vendor"), ordered and not received. Note the PO number.'],[PO,
 ('Type the noted PO number in the list\'s search.',['The PO is listed.','Its row has no "Receive" button and no tick box.']),('Open the PO.',['PO detail shows "@ Mirror".','There is no "Receive" button.']),
 ('Open the part sale for "@ Customer".','The part sale opens.'),('Click "Receive" on "@ Mirror".','Receive Parts opens with "@ Mirror".'),('Type "@-INV" in "Vendor Invoice #".','"Vendor Invoice #" shows "@-INV".'),
 ('Click "Receive Parts (1)".','The part sale shows again, with "@ Mirror" received.')])
new('PR-F6-4-14','q107','s16','Without Create & Edit a stock PO with no lines has no Receive button','SV-13728 (S15-R29) SV-13719 (S6-R15)',[role(VV,WV,OP,SF,no=(VC,)),ONE,'Have a vendor created for this test, "@ Vendor".','Have a Draft inventory PO for "@ Vendor" with no lines. Note the PO number.'],[PO,
 ('Type the noted PO number in the list\'s search.',['The PO is listed.','Its row has no "Receive" button.']),('Open the PO.',['PO detail opens with no lines.','There is no "Receive" button.'])])

# ---- q108: descriptions
J=['Have a vendor created for this test, "@ Vendor", with no default tax.']
new('PR-F6-4-15','q108','s14','In Receive Parts a partly received part\'s description can be changed','SV-13727 (S14-R1) SV-13719 (S6-R37)',[role(VV,VC,WV,OP,SF),ONE,ORD]+J+['Have a work order for customer "@ Customer" with one approved line holding "@ Hose" (part number @-HS, quantity 2, cost $20.00, vendor "@ Vendor"), ordered, with 1 of the 2 received.'],[
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.','The work order opens with "@ Hose" partly received.'),('Click "Receive" on "@ Hose".',['Receive Parts opens with "@ Hose".','The part number is read-only, because 1 is already received.']),
 ('Click the description on the line.','The description opens for typing.'),('Type "@ Hose Upper" as the description.','The description reads "@ Hose Upper".'),('Type "@-INV2" in "Vendor Invoice #".','"Vendor Invoice #" shows "@-INV2".'),
 ('Click "Receive Parts (1)".',['The work order shows again.','Its part shows description "@ Hose Upper", received in full.'])])
new('PR-F6-4-16','q108','s14','A fully received part\'s description can still be changed on the work order','SV-13727 (S14-R1)',[role(VV,VC,WV,WC,LC,OP,SF),ONE,ORD]+J+['Have a work order for customer "@ Customer" with one approved line holding "@ Hose" (part number @-HS, quantity 1, cost $20.00, vendor "@ Vendor"), ordered and received in full. The work order is open and not invoiced.'],[
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.','The work order opens on its "Lines" tab with "@ Hose" received.'),('Click the pencil on the "@ Hose" row.','The part opens for editing.'),
 ('Change "Description" to "@ Hose Upper".','"Description" reads "@ Hose Upper".'),('Save the part.','The row shows "@ Hose Upper" and the part is still received.')])
new('PR-F6-4-17','q108','s14','On an invoiced job an empty description cannot be filled in','SV-13727 (S14-R1) SV-13719 (S6-R37)',[role(VV,VC,WV,OP,SF),ONE,ORDOFF,RBC]+J+['Have a work order for customer "@ Customer" with one approved line holding a vendor part with part number "@-HS" and no description (quantity 1, cost $20.00, vendor "@ Vendor"), not received. Have the work order invoiced.'],[TASKS,REC,
 ('Type "@-HS" in Search.','The work order group is listed.'),('Expand the group.','The "@-HS" row shows with an empty description.'),
 ('Hover over the empty description on the row.','A tooltip reads "The description can’t be edited once the work order is invoiced or paid."'),('Click the empty description on the row.','Nothing opens for typing.'),
 ('Click "Receive" on the "@-HS" row.','Receive Parts opens with "@-HS".'),('Click the empty description on the line.','Nothing opens for typing: the description stays empty.')])
new('PR-F6-4-18','q108','s14','The description of a core row cannot be changed in Receive Parts','SV-13727 (S14-R1) SV-13719 (S6-R32)',[role(VV,VC,WV,OP,SF),ONE,ORD]+J+['Have a work order for customer "@ Customer" with one approved line holding "@ Alternator" (part number @-ALT, quantity 1, cost $120.00, core charge $50.00, vendor "@ Vendor"), ordered and not received.'],[
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.','The work order opens.'),('Click "Receive" on "@ Alternator".','Receive Parts opens with "@ Alternator" and its core row under it.'),
 ('Click the description of the core row.','Nothing opens for typing: the text of the core row is read-only.'),('Click the description of "@ Alternator".','The description opens for typing.')])

# ---- q109: phone
new('PR-F6-4-19','q109','s6','Staff on a phone can receive a part with the Receive Parts window','SV-13719 (S6-R25)',[role(VV,VC,SF),ONE,'Use ShopView in the web browser of a phone. How the window looks there, and how easy it is to use, does not decide this test.','Have a vendor created for this test, "@ Vendor", with no default tax.','Have a placed inventory PO for "@ Vendor" with "@ Filter" (part number @-FLT, quantity 2, cost $10.00), nothing received. Note the PO number.'],[
 ('Open the Purchase Orders list on the phone.','The Purchase Orders list opens.'),('Open the noted PO.','PO detail opens.'),('Tap "Receive".','The receive window opens with "@ Filter".'),
 ('Scroll through the window from top to bottom.','Every field can be reached: "Vendor Invoice #", "Invoice Date", the part\'s "Qty Received" and "Cost", and the save button.'),
 ('Type "@-INV" in "Vendor Invoice #".','"Vendor Invoice #" shows "@-INV".'),('Tap the save button.','The receipt saves with no error message.'),('Open the noted PO again.','"@ Filter" shows 2 received.')])

# ---- q110: deleting an ordered part from a part sale
PS='Have a part sale for customer "@ Customer", authorized and not invoiced, with '
new('PR-F6-4-20','q110','s5','Without Part sales Delete an ordered part has no delete icon on a part sale','SV-13718 (S5-R20 S5-R21)',[role(PC,VV,SF,no=(PD,)),ONE,ORD]+J+[PS+'two parts from "@ Vendor": "@ Belt" (quantity 1, cost $10.00), ordered and not received, and "@ Hose" (quantity 5, cost $20.00), ordered with 3 of the 5 received.'],[
 ('Open the part sale for "@ Customer".',['The part sale lists "@ Belt" and "@ Hose".','The "@ Belt" row has no delete icon.','The "@ Hose" row has no delete icon.'])])
new('PR-F6-4-21','q110','s5','With Part sales Delete, an ordered part can be deleted from a part sale','SV-13718 (S5-R20 S5-R21)',[role(PC,PD,VV,SF),ONE,ORD]+J+[PS+'two parts from "@ Vendor", "@ Belt" and "@ Seal" (quantity 1 and cost $10.00 each), both ordered and not received. Note the PO number.'],[
 ('Open the part sale for "@ Customer".','The "@ Belt" row has a delete icon.'),('Click the delete icon on the "@ Belt" row.','A confirmation says that "@ Belt" is on the noted PO, ordered from "@ Vendor", and that deleting it removes its PO line.'),
 ('Click "Delete" in the confirmation.','"@ Belt" is no longer on the part sale. "@ Seal" is still there.'),PO,('Open the noted PO.','It lists "@ Seal" and not "@ Belt".')])
new('PR-F6-4-22','q110','s5','Deleting a partly received part of a part sale keeps what was received','SV-13718 (S5-R20 S5-R6 S5-R11)',[role(PC,PD,VV,SF),ONE,ORD]+J+[PS+'"@ Hose" (quantity 5, cost $20.00, vendor "@ Vendor"), ordered with 3 of the 5 received on vendor invoice "@-INV". Note the PO number.'],[
 ('Open the part sale for "@ Customer".','The "@ Hose" row has a delete icon.'),('Click the delete icon on the "@ Hose" row.',['A confirmation titled "Cancel the 2 @ Hose not yet received?" opens (5 − 3 = 2).','It has no "The job still needs these" tick box.']),
 ('Click "Cancel" in the confirmation.','"@ Hose" stays on the part sale with quantity 3 and shows "Received and Cancelled".'),(GS%'the noted PO number','The search results list the noted PO.'),
 ('Click the PO in the search results.','"@ Hose" shows 5 ordered, 3 received and 2 cancelled.')])
new('PR-F6-4-23','q110','s5','Part sale staff without Delete can still cancel what has not arrived','SV-13718 (S5-R5) SV-13729 (S16-R2)',[role(PC,VV,SF,no=(PD,)),ONE,ORD]+J+[PS+'"@ Hose" (quantity 5, cost $20.00, vendor "@ Vendor"), ordered with 3 of the 5 received.'],[TASKS,REC,
 ('Type "@" in Search.','The part sale group is listed.'),('Expand the group.','The "@ Hose" row shows "2 remaining" with "Cancel" under it.'),('Click "Cancel" under "2 remaining".','A confirmation titled "Cancel the 2 @ Hose not yet received?" opens.'),
 ('Click "Cancel" in the confirmation.','The "@ Hose" row leaves the Receive tab.'),('Open the part sale for "@ Customer".','"@ Hose" shows "Received and Cancelled".')])

# ---- q111: a PO left with no lines and nothing on its vendor invoices leaves the lists
FUL=['The PO opens. It has no part lines.','Its status reads "Fulfilled", and "Parts Missing" does not show.']
x=A['PR-F5-2-10']; r=[(s,x['expected'][i]['results']) for i,s in enumerate(x['steps'])]
upd('PR-F5-2-10','q111','With no lines and nothing left on the vendor invoice, the PO leaves the list',title='Deleting the last part keeps an invoiced PO but takes it off the list',refs=x['refs']+' SV-13728 (S15-R28)',R=r[:3]+[('Search for the noted PO number.','The PO is not listed.'),(GS%'the noted PO number','The search results list the noted PO: it was not deleted.'),('Click the PO in the search results.',FUL)]+r[4:])
x=A['PR-A2-21']; r=[(s,x['expected'][i]['results']) for i,s in enumerate(x['steps'])]
upd('PR-A2-21','q111','The PO is kept but leaves the list, because nothing is left to come and nothing is left on its vendor invoice',R=r[:4]+[(r[4][0],'The PO is not listed.'),(GS%'the PO number','The search results list the PO: it was not removed.'),('Click the PO in the search results.','PO detail opens with the status "Fulfilled".')]+r[6:])
x=A['PR-F5-1-52']; r=[(s,x['expected'][i]['results']) for i,s in enumerate(x['steps'])]
upd('PR-F5-1-52','q111','Also checks that the emptied PO leaves the lists and shows Fulfilled',title='A stock PO emptied by a vendor change leaves the lists but can be found',refs='SV-13715, SV-6941 (S1-R43 S3-R25), SV-13728 (S15-R28)',R=r[:6]+[PO,('Type the first noted PO number in the list\'s search.','The old PO is not listed.')]+r[6:7]+[(r[7][0],['The old PO opens and "PR-F5-1-52-FILTER" is not on it.','Its status reads "Fulfilled", and "Parts Missing" does not show.'])])
CR=lambda extra='':['Have two vendors created for this test, "@ Napa" (the wrong one) and "@ Fleet" (the right one), each with no default tax.','Have an inventory PO for "@ Napa" with one line, "@ Filter" (part number @-FLT, quantity 2, cost $20.00), received on vendor invoice "@-INV", paid in full and then fully credited, so the 2 filters are back on the Receive tab.'+extra+' Note the PO number.']
new('PR-F6-4-24','q111','s13','After a full credit, a stock PO emptied by the right vendor leaves the lists','SV-13726 (S13-R60 S13-R16) SV-6941 (S3-R25) SV-13728 (S15-R28)',[role(VV,VC,WV,OP,SF),ONE,NOBOOKS]+CR()+['Have a separate Draft PO saved for this test with vendor "@ Fleet" and no parts, so the "Drafts" button shows on Tasks.'],[TASKS,REC,
 ('Type "@-FLT" in Search.','The Inventory group is listed.'),('Expand the group.','"@-FLT" shows, quantity 2, still to be received.'),('Click "Receive" on the "@-FLT" row.','Receive Parts opens with "@ Filter".'),('Choose "@ Fleet" in "Vendor".','"Vendor" shows "@ Fleet".'),
 ('Type "@-F1" in "Vendor Invoice #".','"Vendor Invoice #" shows "@-F1".'),('Click "Receive Parts (1)".','The receipt saves and Tasks shows again on the Receive tab.'),
 ('Type the noted PO number in Search.','"No parts match your search." shows: the empty PO is not listed.'),('Click the "Drafts" button.','The Drafts window lists the other Draft PO for "@ Fleet" and not the noted PO.'),('Click "Close".','The Drafts window closes.'),
 PO,('Type the noted PO number in the list\'s search.','The noted PO is not listed.'),(GS%'the noted PO number','The search results list the noted PO.'),('Click the PO in the search results.',FUL),
 VI,('Type "@-INV" in the search box.','"@-INV" from "@ Napa" still reads Paid, $40.00 (2 × $20.00).'),('Open vendor invoice "@-INV".','It opens with the noted PO number, and its linked credit is still there.')])
new('PR-F6-4-25','q111','s13','A stock PO emptied after a full credit is listed again once a part is added','SV-13726 (S13-R60) SV-6941 (S3-R25) SV-13728 (S15-R28)',[role(VV,VC,IV,SF),ONE,NOBOOKS]+CR(' Then have the filters received from "@ Fleet" on another vendor invoice, so this PO has no lines.')+['Have an inventory part created for this test, "@ Belt", with vendor "@ Napa" and cost $15.00.'],[PO,
 ('Type the noted PO number in the list\'s search.','The noted PO is not listed.'),(GS%'the noted PO number','The search results list the noted PO.'),('Click the PO in the search results.','The PO opens with no part lines and the status "Fulfilled".'),
 ('Click "Add Part".','The Add Part window opens with "Destination" reading "Inventory".'),('Choose "@ Belt" as the part.','The part fills in.'),('Type 1 in "Quantity".','"Quantity" reads 1.'),('Click "Add".','The part moves into the parts list of the window.'),
 ('Click "Save & Close".','The PO shows the "@ Belt" line.'),PO,('Type the noted PO number in the list\'s search.','The PO is listed again. It does not read "Fulfilled" or "Parts Missing".')])
new('PR-F6-4-26','q111','s13','A phone-ordered PO emptied after a full credit stays listed','SV-13726 (S13-R60) SV-13717 (S4-R13 S4-R14)',[role(VV,VC,WV,OP,SF),ONE,NOBOOKS,'Have two vendors created for this test, "@ Napa" (the wrong one) and "@ Fleet" (the right one), each with no default tax.',
 'Have a stock PO for "@ Napa" marked ordered with "Order" after a phone order. Have "@ Filter" (part number @-FLT, quantity 2, cost $20.00) added to it without clicking "Order Details Complete". Have it received on vendor invoice "@-INV", paid in full and fully credited, and then received from "@ Fleet" on another vendor invoice, so this PO has no lines. Note the PO number.'],[PO,
 ('Type the noted PO number in the list\'s search.','The PO is listed, with "Parts Missing" in its Vendor column.'),('Open the PO.','It has no part lines and shows "Parts Missing". Its status does not read "Fulfilled".'),TASKS,
 ('Click the "Drafts" button.','The Drafts window lists the noted PO with "Parts Missing".'),('Click "Close".','The Drafts window closes.'),REC,('Type the noted PO number in Search.','A group with the noted PO number and "No Parts Yet" is listed.')])
new('PR-F6-4-27','q111','s13','Deleting a fully credited part from its job takes the empty PO off the lists','SV-13726 (S13-R60) SV-13718 (S5-R20) SV-13728 (S15-R28)',[role(VV,VC,WV,WC,LC,OP,SF),ONE,ORD,NOBOOKS]+J+['Have an open work order for customer "@ Customer" whose PO holds only "@ Hose" (quantity 1, cost $20.00, vendor "@ Vendor"), received on vendor invoice "@-INV", paid in full and then fully credited, so the hose is back on the Receive tab. Note the PO number.'],[
 ('Open the work order for "@ Customer" from "Work Orders" in the top menu.','The work order opens on its "Lines" tab with "@ Hose".'),('Click the delete icon on the "@ Hose" row.','A confirmation opens.'),('Click "Delete" in the confirmation.','"@ Hose" is no longer on the work order.'),
 PO,('Type the noted PO number in the list\'s search.','The PO is not listed.'),TASKS,REC,('Type the noted PO number in Search.','"No parts match your search." shows.'),
 (GS%'the noted PO number','The search results list the noted PO: it was not deleted.'),('Click the PO in the search results.',FUL),VI,('Type "@-INV" in the search box.','"@-INV" still reads Paid, $20.00.')])

# ---- q112: an extra, unpaid carrier invoice is cleared by setting it to $0.00
CI=lambda tax,x='':'Have a vendor created for this test as the carrier, "@ Carrier"'+x+'. Have carrier invoice "@-FRT" from it recorded with "Record Carrier Invoice", dated 12/01/2026, Subtotal $30.00, Tax %s, total %s, unpaid, in an open period. It stands for a carrier invoice saved a second time by mistake.'%tax
ED=[VI,('Open vendor invoice "@-FRT".','The carrier invoice reads Unpaid, %s.'),('Click "Edit Vendor Invoice".','The page turns into the form.'),('Change "Subtotal" to 0.00.','"Subtotal" shows $0.00.'),('Change "Tax" to 0.00 if it is not $0.00 already.','"Tax" and Total read $0.00.'),
 ('Click "Save Vendor Invoice".',['"Vendor Invoice @-FRT saved." shows.','No "Credit memo number" was asked for.'])]
def ed(t): return [(a,r%t if isinstance(r,str) and '%s' in r else r) for a,r in ED]
new('PR-F6-4-28','q112','s13','An extra unpaid carrier invoice is cleared by setting it to $0.00','SV-13726 (S13-R16 S13-R61 S13-R57) SV-13723 (S10-R3)',[role(VV,VC,SF,AP),ONE,NOBOOKS,CI(('$1.50','$31.50'))],ed('$31.50')+[VI,
 ('Type "@-FRT" in the search box.',['One row shows: "@-FRT", Total Cost $0.00, status Unpaid.','No linked credit is listed.']),('Click "Vendors" in the Parts left navigation (top menu "Parts").','The Vendors page opens.'),('Open "@ Carrier".','The vendor opens.'),
 ('Click the "Unpaid Invoices" tab.','"@-FRT" is not listed, so it cannot be picked for a payment.'),VI,('Open vendor invoice "@-FRT".','It opens, total $0.00.'),('Click "Edit Vendor Invoice".','The page turns into the form: "Subtotal" can still be changed if the wrong one was cleared.')])
QB='Have the QuickBooks test company open in a second browser tab.'
for n,c,t,s in ((29,'Canada',('$1.50','$31.50'),'It totals $31.50 ($30.00 + $1.50 tax) before the change.'),(30,'US',('$0.00','$30.00'),'It totals $30.00 before the change.')):
    new('PR-F6-4-%d'%n,'q112','s17',c+' QuickBooks: clearing an extra carrier invoice sets its bill to $0.00','SV-13730 (S17-R1 S17-R2) SV-13726 (S13-R61 S13-R64)',[role(VV,VC,SF),'Work at a %s location whose books are in a %s QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).'%(('Canadian','Canadian') if c=='Canada' else ('US','US')),
     CI(t,', that also exists in the QuickBooks test company'),'Have its bill sent to QuickBooks, so the carrier invoice shows "Posted". The bill has no payment in QuickBooks.',QB],
     [('In QuickBooks, open the bill "@-FRT".',s)]+ed(t[1])+[('In QuickBooks, open the bill "@-FRT" again.',['The same bill is still there and its total is $0.00.','There is no second bill and no vendor credit for "@-FRT".'])])
new('PR-F6-4-31','q112','s18','Accounting Hub: clearing an extra carrier invoice reverses its entry','SV-13731 (S18-R11) SV-13726 (S13-R61)',[role(VV,VC,SF),'Work at a location whose books are in Accounting Hub (not QuickBooks).',CI(('$0.00','$30.00')),'Make sure the carrier invoice shows "Posted".'],ed('$30.00')+[
 ('In Accounting Hub, open the entries for bill "@-FRT".',['The $30.00 entry of the carrier invoice is reversed by an entry of the same amount.','Nothing is owed to "@ Carrier" for "@-FRT".'])])

# ---- q113: the same QuickBooks words on the vendor invoice's page as on the list
QL='Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).'
BAD='Have vendor invoice "@-INV" from "@ Vendor" for 1 "@ Filter" at $80.00 with $15.00 vendor freight (total $95.00), unpaid, that could not be sent to QuickBooks because the Freight account was not mapped.'
VQ='Have a vendor created for this test, "@ Vendor", with no default tax, that also exists in the QuickBooks test company.'
OPEN=[VI,('Open vendor invoice "@-INV".',None)]
def op(r): return [VI,('Open vendor invoice "@-INV".',r)]
new('PR-F6-4-32','q113','s17','The vendor invoice page shows QB Unexported with its reason and Retry','SV-13730 (S17-R4) SV-13726 (S13-R62)',[role(VV,VC,SF),QL,VQ,BAD],[VI,('Type "@-INV" in the search box.','The row shows the "QB Unexported" badge, with "Freight Account Needed" and "Retry" under it.'),
 ('Open vendor invoice "@-INV".',['The page shows the same "QB Unexported" badge, with "Freight Account Needed" and "Retry" under it.','The page does not say "Failed" or "Blocked".','Its status reads Unpaid, with no "Posted" beside it.'])])
new('PR-F6-4-33','q113','s17','Retry on the vendor invoice page sends the bill and shows Posted','SV-13730 (S17-R4 S17-R5) SV-13726 (S13-R62)',[role(VV,VC,SF),QL,VQ,BAD,'Make sure the Freight account is now mapped in Administration › Integrations › QuickBooks.',QB],op('The page shows "QB Unexported" with "Retry" under it.')+[
 ('Click "Retry" on the page.','The message "Vendor invoice @-INV was sent to QuickBooks." shows.'),('Refresh the page.',['"QB Unexported", its reason and "Retry" are gone.','The page shows "Posted" beside Unpaid.']),
 VI,('Type "@-INV" in the search box.','The row also shows "Posted" beside Unpaid.'),('In QuickBooks, search for "@-INV".','One bill "@-INV" is found, total $95.00.')])
new('PR-F6-4-34','q113','s17','Without See Financial Data the vendor invoice page has no Retry','SV-13730 (S17-R4) SV-13729 (S16-R9)',[role(VV,VC,no=(SF,)),QL,VQ,BAD],op(['The page shows the "QB Unexported" badge.','No "Retry" button can be used on it.']))
new('PR-F6-4-35','q113','s17','Without purchasing Create & Edit the vendor invoice page has no Retry','SV-13730 (S17-R4) SV-13729 (S16-R9)',[role(VV,SF,no=(VC,)),QL,VQ,BAD],op(['The page shows the "QB Unexported" badge and "Freight Account Needed".','No "Retry" button can be used on it.']))
new('PR-F6-4-36','q113','s17','A sent vendor invoice whose update fails shows Posted and QB Unexported','SV-13730 (S17-R4) SV-13726 (S13-R61 S13-R62)',[role(VV,VC,SF),QL,VQ,'Have vendor invoice "@-INV" from "@ Vendor" for 1 "@ Filter" at $80.00 with $15.00 vendor freight (total $95.00), unpaid and sent to QuickBooks, so it shows "Posted".','After that, make sure the Freight account in Administration › Integrations › QuickBooks is not mapped any more.'],op('The page shows Unpaid with "Posted" beside it.')+[
 ('Click "Edit Vendor Invoice".','The page turns into the form.'),('Change Freight to 20.00.','Total reads $100.00 ($80.00 + $20.00).'),('Click "Save Vendor Invoice".','"Vendor Invoice @-INV saved." shows.'),
 ('Refresh the page.','The page shows both "Posted" and "QB Unexported", with "Freight Account Needed" and "Retry".'),VI,('Type "@-INV" in the search box.','The row shows the same: "Posted" beside Unpaid, and "QB Unexported" with "Freight Account Needed" and "Retry".')])
new('PR-F6-4-37','q113','s17','After Mark as Exported the vendor invoice page has no QB Unexported','SV-13730 (S17-R4) SV-13726 (S13-R62)',[role('Reports → View',VV,VC,SF),QL,VQ,BAD],op('The page shows "QB Unexported".')+[('Click "Reports" in the top menu.','The Reports page opens.'),('Open the "QB Unexported" report.','The report lists "@-INV".'),
 ('Click "Mark as Exported" on the "@-INV" row.','"@-INV" leaves the report.')]+op(['The page shows no "QB Unexported", no reason and no "Retry".','Its status reads Unpaid, with no "Posted" beside it.']))
json.dump(OUT,open('out/DRAFTS-4.json','w'),ensure_ascii=False,indent=1)
print(len(OUT),'drafts',sum(d['action']=='create' for d in OUT),'new'); bad=[(d['key'],len(d['title'])) for d in OUT if len(d['title'])>80]; print('long titles',bad); assert '@' not in json.dumps(OUT)
