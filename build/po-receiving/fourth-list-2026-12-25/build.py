"""PO and Receiving - fourth list, 25 Dec 2026: tests that follow from the 43 answers Ammar Mughamis gave on the question page (24 and 25 Dec).
Nothing goes to TMS before the QA lead's yes."""
import json,copy,re
P='/home/user/Manual-test-Cases/build/po-receiving/'
D={d['key']:d for d in json.load(open(P+'drafts/ALL-DRAFTS-2026-12-21.json'))}; IDS=json.load(open(P+'TMS-ID-MAP.json'))
NB='AUTOMATION: Not available on Build to test Yet - Last checked 12/25/2026'; out=[]
A='"Tasks" under "Supply Chain" in the Parts left navigation'
def split(rows): return [r[0] for r in rows],[{'step':i+1,'results':[r[1]] if isinstance(r[1],str) else r[1]} for i,r in enumerate(rows)]
def rows(k): return [(s,list(e['results'])) for s,e in zip(D[k]['steps'],D[k]['expected'])]
def upd(k,q,why,r=None,**ch):
    c=copy.deepcopy(D[k]); was=bool(c.get('held'))
    if r: c['steps'],c['expected']=split(r)
    c.update(ch); c.update(action='update',tms_id=c.get('tms_id') or IDS[k],held=False,hold_reason=None,automation=NB,why=why,questions=q,released=was); out.append(c)
def new(k,like,q,title,refs,pre,r,why,folder=None):
    c=copy.deepcopy(D[like]); s,e=split(r); assert k not in D,k
    c.update(key=k,action='create',tms_id=None,title=title,preconditions=pre,steps=s,expected=e,refs=refs,held=False,hold_reason=None,automation=NB,pictures=[],basis=re.findall(r'S\d+-[RNE]\d+',refs),why=why,questions=q,released=False)
    if folder: c['folder_path']=folder
    out.append(c)
TASKS=('Click %s.'%A,'Tasks opens on the "Requested" tab.')
def tab(t): return ('Click the "%s" tab.'%t,'The %s tab opens.'%t)
def pre(k,*sub):
    p=list(D[k]['preconditions'])
    for a,b in sub:
        n=[x.replace(a,b) for x in p]; assert n!=p,(k,a); p=n
    return p
def role(k,*add):
    p=list(D[k]['preconditions']); assert p[0].startswith('Sign in'); p[0]=re.sub(r" and ('[^']+'|\"[^\"]+\")(?=( at this location| at the location)?\.$|\. Their)",lambda m:", "+m[1]+''.join(", '%s'"%x for x in add[:-1])+" and '%s'"%add[-1],p[0],count=1); assert all(x in p[0] for x in add),p[0]; return p

# ---- Story 1 ----
upd('PR-S1-49',[2],'Released: a tab without the sorted column shows oldest first, and the kept sort comes back on a tab that has it.',[
 TASKS,('Click the "Margin" column header.','The Requested tab sorts by Margin.'),tab('Auth To Order'),
 ('Type "PR-S1-49" in Search.','The "PR-S1-49 Alpha" group is above the "PR-S1-49 Beta" group: this tab has no Margin column, so it shows oldest first.'),
 ('Click the "Requested" tab.','The Requested tab is sorted by Margin again.')],
 preconditions=pre('PR-S1-49',('not ordered.','not ordered; the Alpha part went to Auth To Order first.')),title='A tab without the sorted column shows oldest first')
r=rows('PR-S1-84'); r[4]=('Switch to the Tasks tab without refreshing it.','The rotor still shows Qty 1: an open list does not change by itself.')
r+=[('Refresh the browser page.','Tasks loads again.'),('Type "PR-S1-84" in Search.','The group is listed.'),('Expand the work order group.','The rotor shows Qty 4.')]
upd('PR-S1-84',[3],'Released: there are no live updates; the change shows the next time Tasks loads or refreshes its list.',r,title='A work order edit shows on an open Tasks page after a refresh')
r=rows('PR-S1-85'); r[3]=(r[3][0],'The Cost cell of "PR-S1-85-BOLT" shows $1.23456, the cost on its PO line with all five decimals.')
upd('PR-S1-85',[4],'Released: five decimals when the part has a PO line.',r)
upd('PR-S1-106',[7],'Released: "Unsaved" goes away and Save shows "No changes to save."')
upd('PR-S1-138',[10],"Released: a saved draft's row is highlighted the next time the Drafts window opens; the New PO window opens with Open PO in the Drafts window.",[
 TASKS,('Click the "Drafts" button.','The Drafts window lists the Draft PO.'),('Click "Open PO" on the row of that Draft PO.','The Drafts window closes and the "New Purchase Order" window opens over Tasks.'),
 ('Choose "PR-S1-138 Vendor" in the Vendor box.','The Vendor box shows "PR-S1-138 Vendor".'),('Click "Save & Close".','A confirmation asks to save the PO as a Draft, because it has no parts.'),
 ('Click "Save as Draft".','The window closes and Tasks shows.'),('Click the "Drafts" button.',"The Drafts window opens. The row of that Draft PO is highlighted in amber, fading out over about two seconds.")],
 preconditions=D['PR-S1-138']['preconditions'][:-1]+['Have a Draft PO saved for this test with no vendor and no parts. Note its number.',D['PR-S1-138']['preconditions'][-1]],title='A draft saved from Tasks is highlighted when Drafts is opened again',refs='SV-13715 (S1-R56 S1-R36), SV-6941 (S3-R20)')
r=rows('PR-S1-144'); r[3]=(r[3][0],'The Cost cell shows $0.00, not "No cost yet".')
upd('PR-S1-144',[12],'Released: it shows $0.00; "No cost yet" is only for a part with no cost.',r,title='A part with a $0.00 cost shows $0.00 on Auth To Order')
r=rows('PR-S1-122')+[('Choose the noted work order.','The Destination shows the work order.'),('Type "PR-S1-122-CLAMP" as the part number.','The number shows.'),('Type "PR-S1-122 Clamp" as the description.','The description shows.'),('Type 1 as the quantity.','The quantity shows.'),
 ('Click "Add Part" on the row.','The part is added with no error message.'),tab('Auth To Order'),('Type "PR-S1-122" in Search.','The work order group is listed.'),('Expand the work order group.','"PR-S1-122-CLAMP" is listed.')]
upd('PR-S1-122',[8],'Added: Add Part still works for a work order for these staff, only Inventory is left out.',r,title='Without purchasing rights, Add Part works for a job but not for Inventory')
new('PR-S1-146','PR-S3-34',[10],"A placed PO's parts are highlighted on the Receive tab",'SV-13715 (S1-R56), SV-6941 (S3-R20 S3-R14)',
 [D['PR-S1-138']['preconditions'][0].replace(" and 'Vendor and order management → Create & Edit'.",", 'Vendor and order management → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'."),'Have a vendor created for this test, "PR-S1-146 Vendor".','Have a Draft PO saved for this test with no vendor and one line, part "PR-S1-146 Belt" (quantity 2, cost $15.00, destination Inventory).','Start on the Parts page (top menu "Parts").'],
 [TASKS,('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),('Click the "Drafts" button.','The Drafts window lists the Draft PO.'),('Click "Open PO" on the row of that Draft PO.','The "New Purchase Order" window opens over Tasks with the "PR-S1-146 Belt" line.'),
 ('Choose "PR-S1-146 Vendor" in the Vendor box.','The Vendor box shows "PR-S1-146 Vendor".'),('Click "Save & Close".',['The window closes and the Receive tab shows.','The group that holds "PR-S1-146 Belt" is open, and its row is highlighted in amber, fading out over about two seconds.'])],
 'New: no test covered where the parts of a PO placed from Tasks are highlighted.')
new('PR-S1-147','PR-S1-85',[4],'A cost typed on Tasks keeps all five decimals','SV-13715 (S1-R19)',
 [D['PR-S2-13']['preconditions'][0],"Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",'Every record below is at your active location.','Have a vendor named "PR-S1-147 Vendor".','Have a work order for customer "PR-S1-147 Customer" with one approved line holding part "PR-S1-147-BOLT" (description "PR-S1-147 Bolt", quantity 10, vendor "PR-S1-147 Vendor", cost $1.00, sell price $3.00), not ordered and on no PO.','Start on the Parts page (top menu "Parts").'],
 [TASKS,tab('Auth To Order'),('Type "PR-S1-147" in Search.','The work order group is listed.'),('Expand the work order group.','The Cost cell of "PR-S1-147-BOLT" shows $1.00.'),('Type 1.23456 in the Cost cell.','The cell shows 1.23456 and "Unsaved" shows.'),
 ('Click "Save" on the row.','"Unsaved" goes away. The Cost cell shows $1.23, two decimals, because the part has no PO line yet.'),('Click "Order" on the row.','A message says the part was ordered and names the PO.'),tab('Receive'),('Type "PR-S1-147" in Search.','The work order group is listed.'),
 ('Expand the work order group.','The cost of "PR-S1-147-BOLT" shows $1.23456: the full typed cost was kept, and it shows now that the part has a PO line.')],
 'New: Ammar\'s answer replaces the PRD\'s "Costs keep two decimals" for a cost typed on Tasks.')
new('PR-S1-148','PR-S1-110',[8],'+ Add Part is hidden in vendor groups without purchasing rights','SV-13715, SV-13729 (S1-R48 S16-R8)',
 [D['PR-S1-122']['preconditions'][0],'Every record below is at your active location.','Have a vendor named "PR-S1-148 Vendor".','Have an inventory part "PR-S1-148-FILTER" (description "PR-S1-148 Filter") tracked at this location, vendor "PR-S1-148 Vendor", Min 4, Max 10, Total Qty 2, with no open POs.','Start on the Parts page (top menu "Parts").'],
 [TASKS,tab('Inventory'),('Type "PR-S1-148" in Search.','The "PR-S1-148 Vendor" group is listed.'),('Expand the "PR-S1-148 Vendor" group.','"PR-S1-148-FILTER" shows. There is no "+ Add Part" link under it.')],
 'New: only the link being shown was tested, not that it is hidden for these staff.')
new('PR-S1-149','PR-S1-16',[1],"A line with a received part can't go back to needing approval",'SV-13715 (S1-R29)',
 pre('PR-S1-16',('PR-S1-16','PR-S1-149'),('ordered with its "Order" button and not received.','ordered with its "Order" button and received in full on vendor invoice "PR-S1-149-INV".')),
 [('Click the "⋮" on the approved line.','The line\'s menu opens and lists "Authorization required".'),('Click "Authorization required".',['A message says to move the part to another line or return it.','The line stays approved.']),
 ('Click the "Parts" tab.','"PR-S1-149-HOSE" is still on the line, received.')],'New: the second half of the answer (a received part must be moved or returned first) had no test.')
# ---- Story 2 ----
r=rows('PR-S2-13')[:5]+[('Point at "Order" on the row.','"Order" is greyed out. The tooltip reads "Only 2 still needed."'),('Type 2 in the Qty cell of "PR-S2-13-HOSE".','The cell shows 2.'),('Point at "Order" on the row.','"Order" can be clicked and the "Only 2 still needed." tooltip no longer shows.')]
upd('PR-S2-13',[15],'Released: Order is disabled with the tooltip "Only [N] still needed."',r,title='Order is greyed out for more than the line still needs')
r=rows('PR-S2-12'); r[6]=(r[6][0],['The row is not saved: 26.00 and "Unsaved" still show.','A message with "Refresh" shows beside "Save".'])
upd('PR-S2-12',[14],'Clearer: the answer says where Refresh shows (in a message beside Save).',r)
new('PR-S2-61','PR-S2-12',[14],'Order on a part a teammate changed offers Refresh and keeps the entries','SV-13716 (S2-R10 S2-R18)',
 [re.sub(r" and 'See Financial Data'\.$",", 'Work orders → Order parts' and 'See Financial Data'.",D['PR-S2-12']['preconditions'][0]) if 'Order parts' not in D['PR-S2-12']['preconditions'][0] else D['PR-S2-12']['preconditions'][0]]+[p.replace('PR-S2-12','PR-S2-61') for p in D['PR-S2-12']['preconditions'][1:]],
 [TASKS,tab('Auth To Order'),('Type "PR-S2-61" in Search.','The group is listed.'),('Expand the work order group.','"PR-S2-61-HOSE" shows with quantity 2.'),('Type 1 in the Qty cell of "PR-S2-61-HOSE".','The cell shows 1.'),('Tick "PR-S2-61-HOSE".','The bar with "Order" shows.'),
 ("In the second browser, save the hose's quantity of 3.",'The work order shows the hose with quantity 3.'),('In the first browser, without reloading the page, click "Order" on the bar.',['Nothing is ordered. A message with "Refresh" shows beside "Order".','"PR-S2-61-HOSE" is still ticked, with 1 in its Qty cell.']),
 ('Click "Refresh".','"PR-S2-61-HOSE" is still ticked, with 1 in its Qty cell.'),('Click "Order" on the bar.','A message says 1 part was ordered and names the PO.'),('Expand the work order group.','"PR-S2-61-HOSE" is still listed with quantity 2 (3 needed − 1 ordered).')],
 'New: only Save was tested for this; the answer covers Order too.')
# ---- Story 5 ----
r=[('Tick "PR-S5-52 Hose".','"PR-S5-52 Hose" is ticked'),('Hover over "Undo Placement".',['"Undo Placement" is greyed out','The tooltip reads "Some ticked parts can’t go back: their vendor order has received parts. Cancel them on the PO instead."'])]
upd('PR-S5-52',[28],'Corrected: the second sentence shows to staff who can receive the line; the test said it is hidden without the Delete right.',r,title='Without Delete permission the blocked Undo tooltip still says to cancel',refs='SV-13718 (S5-N5 S5-R5), SV-13729 (S16-R2)',basis=['S5-N5','S5-R5','S16-R2'])
# ---- Story 6 ----
upd('PR-S6-31',[31],'Released: after the final receipt from PO detail, Vendor Invoices opens searched by the PO number.')
r=rows('PR-S6-50'); i=[n for n,x in enumerate(r) if x[0]=='Click the save button.'][0]
r[i]=(r[i][0],'The Vendor Invoices list opens, searched by the PO\'s number, and lists "PR-S6-50-15" at $60.00.')
r[i+1:i+1]=[('Type "PR-S6-50 Filter" in the search box at the top of the page.','The search results list a purchase order holding "PR-S6-50 Filter".'),('Click the purchase order in the search results.','PO detail shows "PR-S6-50 Filter" with 6 received.')]
upd('PR-S6-50',[31],'Corrected: the full receipt from PO detail opens Vendor Invoices; the test stayed on PO detail.',r)
r=rows('PR-S6-58'); i=[n for n,x in enumerate(r) if x[0]=='Click the save button.'][0]
r[i]=(r[i][0],'The Vendor Invoices list opens, searched by the PO\'s number, and lists one vendor invoice, "PR-S6-58-450", at $450.00.')
r[i+1:i+1]=[('Type "PR-S6-58 Radiator" in the search box at the top of the page.','The search results list a purchase order holding "PR-S6-58 Radiator".'),('Click the purchase order in the search results.','PO detail shows "PR-S6-58 Radiator" and "PR-S6-58 Hose" as received.')]
upd('PR-S6-58',[31],'Corrected: the full receipt from PO detail opens Vendor Invoices; the test stayed on PO detail.',r)
R='Point at "Receive Parts".'
upd('PR-S6-74',[33],'Released with the words Ammar gave: the tooltip shows only the first thing missing.',[
 ('Open "Tasks".','Tasks opens.'),('Click "Quick Receive".','"Receive Parts" is greyed out.'),(R,'The tooltip reads "Choose a vendor from the list."'),('Choose "PR-S6-74 Napa" in "Vendor".','"Vendor" reads "PR-S6-74 Napa".'),(R,'The tooltip reads "Enter the vendor invoice number."'),
 ('Type "PR-S6-74-46" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-74-46".'),(R,'The tooltip reads "Add at least one part."'),('Click "+ Add Part".','A part line shows with "Destination" reading "Inventory".'),(R,'The tooltip reads "Part number is required."'),
 ('Type "PR-S6-74 Filter" in "Part Number".','The part number shows.'),(R,'The tooltip reads "Description is required."'),('Type "Oil filter" in "Description".','The description shows.'),(R,'The tooltip reads "Quantity must be above 0."'),
 ('Type 1 in "Qty".','"Receive Parts" can be clicked.'),('Clear "Destination".','"Destination" is empty.'),(R,'The tooltip reads "Choose a destination from the list."'),('Choose "Inventory" in "Destination".','"Receive Parts" can be clicked.'),('Type -1 in "Cost".','"Receive Parts" is greyed out.'),(R,'The tooltip reads "Cost and sell price must be numbers of 0 or more."')],
 title="Quick Receive's greyed-out button names the first thing missing",refs='SV-13719 (S6-R46 S6-R38)')
for kind,sfx,nm,dest in (('work order','S6-84','work order','Have an open work order created for this test for customer "PR-S6-84 Customer" with one line. Note its number.'),):
    new('PR-S6-84','PR-S6-74',[33],"Quick Receive's messages on a job's part name the job type",'SV-13719 (S6-R46 S6-R38)',
     [D['PR-S6-74']['preconditions'][0].replace("'Work orders → Create & Edit'","'Work orders → Create & Edit', 'Part sales → Create & Edit'"),'Have a vendor created for this test, "PR-S6-84 Napa".',dest,'Have an open part sale created for this test for customer "PR-S6-84 Buyer". Note its number.'],
     [('Open "Tasks".','Tasks opens.'),('Click "Quick Receive".','The Quick Receive window opens.'),('Choose "PR-S6-84 Napa" in "Vendor".','"Vendor" reads "PR-S6-84 Napa".'),('Type "PR-S6-84-46" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-84-46".'),('Click "+ Add Part".','A part line shows.'),
     ('Choose the noted work order in "Destination".','"Destination" shows the work order.'),(R,'The tooltip reads "Part number is required for a part ordered for a work order."'),('Type "PR-S6-84 Filter" in "Part Number".','The part number shows.'),(R,'The tooltip reads "Description is required for a part ordered for a work order."'),
     ('Type "Oil filter" in "Description".','The description shows.'),('Type 1 in "Qty".','The quantity shows.'),(R,'The tooltip reads "Sell price is required for a part ordered for a work order."'),('Choose the noted part sale in "Destination".','"Destination" shows the part sale.'),(R,'The tooltip reads "Sell price is required for a part ordered for a part sale."'),
     ('Type 15.00 in "Sell Price".','"Receive Parts" can be clicked.')],'New: the answer gives different endings for a work order part and a part sale part.')
new('PR-S6-85','PR-S12-03',[43],'From the Work Orders list any receiver can set a missing vendor','SV-13719 (S6-R2), SV-13725 (S12-R10)',
 [D['PR-S12-03']['preconditions'][0].rstrip('.')+", and no 'Vendor and order management → Create & Edit'.","Make sure Settings → Work Orders → 'Require Ordering Parts' is off.",'Have a vendor created for this test, "PR-S6-85 Napa".','Have a work order created for this test for customer "PR-S6-85 Customer", by a user with full rights, with part "PR-S6-85 Hose" (quantity 1, cost $15.00, no vendor), approved by the customer, so its PO holds "PR-S6-85 Hose".'],
 [('Open "Work Orders".','The Work Orders list opens.'),('Turn on the "Waiting On Parts" column in the list\'s column settings.','The work order for "PR-S6-85 Customer" shows "1 Part Waiting".'),('Click "1 Part Waiting".','Receive Parts opens. The "PR-S6-85 Hose" line shows "Vendor Missing" with an "Assign Vendor" button.'),
 ('Click "Assign Vendor".','A vendor choice opens.'),('Choose "PR-S6-85 Napa".','The line shows "PR-S6-85 Napa".'),('Type "PR-S6-85-90" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-85-90".'),('Click "Receive Parts (1)".',['The Work Orders list shows again.','The work order for "PR-S6-85 Customer" shows "—" in "Waiting On Parts".'])],
 'New: Tasks and PO detail were tested, the Work Orders list was not.')
new('PR-S6-86','PR-S6-31',[31],"Staff who can't open Vendor Invoices return to the PO after receiving",'SV-13719 (S6-R10 S6-R25)',
 ["Sign in as a user whose role has 'Work orders → View' and 'Work orders → Order parts', and no 'Vendor and order management → View'.","Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",'Have a vendor created for this test, "PR-S6-86 Napa".','Have a work order created for this test for customer "PR-S6-86 Customer", by a user with full rights, with part "PR-S6-86 Hose" (quantity 1, vendor "PR-S6-86 Napa"), ordered and not received.'],
 [('Open the work order for "PR-S6-86 Customer".','"PR-S6-86 Hose" shows "Awaiting".'),("Open the part's PO from the work order.",'PO detail opens with "PR-S6-86 Hose".'),('Click "Receive".','The receive window opens with "PR-S6-86 Hose" ticked.'),('Type "PR-S6-86-INV" in "Vendor Invoice #".','"Vendor Invoice #" reads "PR-S6-86-INV".'),
 ('Click the save button.',['PO detail shows again, with "PR-S6-86 Hose" received.','The Vendor Invoices list does not open and no "no access" page shows.'])],'New: the answer names these staff as the exception.')
r=rows('PR-S15-56'); assert r[-1][0]=='Click "Cancel".'
r[-1:-1]=[('Point at the greyed-out "Receive Parts" button.','The tooltip reads "Tick the parts you received."')]
upd('PR-S15-56',[42],'Added: what the greyed-out save button says when there are no lines.',r,refs='SV-13728 (S15-R29) SV-13719 (S6-R15 S6-R38)',basis=['S15-R29','S6-R15','S6-R38'])
# ---- Story 7 ----
r=rows('PR-S7-07')[:7]+[('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Returns" in the Parts left navigation.','The Returns page opens.'),('Click "Credits".','The credit for "PR-S7-7 Napa" is listed. It names vendor invoice "PR-S7-7-321" and the part "PR-S7-7 Filter".'),
 ('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),('Open vendor invoice "PR-S7-7-321".',['The page shows its linked credit of $5.00.','The vendor invoice still totals $20.00 (2 × $10.00).'])]
upd('PR-S7-07',[36],'Released: both the credit and the vendor invoice show the link.',r,title='A vendor credit and its vendor invoice each show the other')
# ---- Story 9 ----
upd('PR-S9-36',[57],'Setup added: a no-charge line exists only once Internal Work Orders is released.',preconditions=[D['PR-S9-36']['preconditions'][0],'Make sure Settings → Work Orders → "Internal Work Orders" is on.']+D['PR-S9-36']['preconditions'][1:])
new('PR-S9-62','PR-S9-53',[56],'A matching receipt goes to the last saved invoice that can take parts','SV-13722 (S9-R25), SV-13726 (S13-R72 S13-R10)',
 [D['PR-S9-53']['preconditions'][0],D['PR-S9-53']['preconditions'][1],'Have a vendor created for this test, "PR-S9-62 Vendor", with no default tax.','Before the feature was deployed to staging, have three work orders for customers "PR-S9-62 Customer A", "PR-S9-62 Customer B" and "PR-S9-62 Customer C", each with a part ordered from "PR-S9-62 Vendor" on its own PO, received in that order (A first, C last) under the same vendor invoice number 96201, so there are three vendor invoices 96201. The invoice date of A is the latest, and B is a day earlier. C is paid in full; A and B are unpaid.',
 'After the deployment, have a work order for "PR-S9-62 Customer D" with "PR-S9-62 Hose" (quantity 1, cost $15.00) ordered from "PR-S9-62 Vendor", on a placed PO.','Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-62 Hose".'],
 [('In "Vendor Invoice #", type 96201.','"Vendor Invoice #" shows 96201.'),('Click "Receive Parts (1)".',['The confirmation "Add to vendor invoice 96201?" opens.','It names the PO of "PR-S9-62 Customer B": saved last of the two that can still take parts. It does not name the PO of A (later invoice date) or of C (paid).']),
 ('Click "Add to Vendor Invoice".','Receive Parts closes with no error message.'),('Open the vendor invoice 96201 that shows the PO of "PR-S9-62 Customer B".','It now includes "PR-S9-62 Hose" at $15.00.')],
 'New: the test we have cannot tell "saved last" from "latest invoice date", and no test has the last one paid.','PO and Receiving > To be Run On Staging')
FPC=D['PR-S9-42']['preconditions']
new('PR-S9-63','PR-S9-42',[67],'A closed-period part number change waits for Confirm Correction','SV-13722 (S9-R13 S9-R12), SV-13726 (S13-R16)',
 [FPC[0],FPC[1],'Have a vendor created for this test, "PR-S9-63 Vendor", with no default tax.','Have two inventory parts with In Stock 0, "PR-S9-63 Filter" and "PR-S9-63 Filter B".','Have 2 × "PR-S9-63 Filter" received at $20.00 on vendor invoice 96301 from "PR-S9-63 Vendor", dated November 10, 2026, total $40.00, paid in full, so In Stock of "PR-S9-63 Filter" reads 2.'],
 [('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),('Open vendor invoice 96301.','The vendor invoice shows as paid, total $40.00.'),('Click "Edit Vendor Invoice".','The page turns into the form.'),
 ('Change the line part number to "PR-S9-63 Filter B".','The line shows "PR-S9-63 Filter B" and the total still reads $40.00.'),('Click the save button.','The change saves with "Closed period correction waiting for confirmation" and "Confirm Correction".'),
 ('Open the "PR-S9-63 Filter" part from Inventory.','In Stock still reads 2.'),('Open vendor invoice 96301 again.','"Confirm Correction" shows.'),('Click "Confirm Correction".','The "Closed period correction waiting for confirmation" reason goes away.'),
 ('Click "History".','The history shows the old part number "PR-S9-63 Filter" and the new one "PR-S9-63 Filter B".'),('Open the "PR-S9-63 Filter B" part from Inventory.','In Stock reads 2 (0 + 2).')],
 'New: the closed-period half of the answer had no test for a part number change.')
# ---- Stories 10 and 11 ----
upd('PR-S10-09',[51],"Released: the box shows only for freight above $0.00 that is split evenly.",rows('PR-S10-09')[:2]+[('Choose "Don\'t split".','"Charge freight to customers" is not shown.'),('Choose "Split evenly".','"Charge freight to customers" shows again.'),('Replace the amount with 0.00.','"Charge freight to customers" is not shown.')],title='Charge freight to customers shows only for freight that is split evenly')
r=rows('PR-S11-07'); r[-1]=(r[-1][0],'The work order has a Freight line of $10.00.')
upd('PR-S11-07',[50],'Released: a Complete job that is not invoiced gets the Freight line.',r,title='A Complete work order that is not invoiced gets the Freight line')
def credit(vi,amt): return [('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.'),('Open vendor invoice %s.'%vi,'The vendor invoice page opens.'),('Click "Create Credit".','The Create Credit page opens.'),('Enter a freight amount of %s.'%amt,'The freight amount reads $%s.'%amt),('Save the credit.','The credit is recorded.')]
r=rows('PR-S11-08'); upd('PR-S11-08',[55],'Released: the freight credit is made with Create Credit on the vendor invoice.',credit('110801','15.00')+r[1:])
r=rows('PR-S11-09'); r[-1]=(r[-1][0],'There is no Freight line on this work order: its share is $0.00.'); r+=[('Open the work order for "PR-S11-9 Customer A".','It has a Freight line of $0.01.')]
upd('PR-S11-09',[46],'Released: a job whose share is $0.00 gets no Freight line.',r,title='A job whose freight share is $0.00 gets no Freight line')
P42=D['PR-S11-42']['preconditions']
def flagged(k,n):  # setup of an invoiced job with a $10.00 freight credit, for test k and invoice n
    return [p.replace('PR-S11-42',k).replace('114201',n) for p in P42]+['Have a freight credit of $10.00 recorded on vendor invoice %s with "Create Credit", so the credit shows "Needs Freight Review".'%n]
NOON=D['PR-S11-41']['preconditions'][1]; assert NOON.startswith('Run this test around midday')
CR=[('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Returns" in the Parts left navigation.','The Returns page opens.')]
VI=[('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Vendor Invoices" in the Parts left navigation.','The Vendor Invoices list opens.')]
k='PR-S11-41'; f=flagged(k,'114101')
upd(k,[55],'Released and rewritten: Mark Reviewed is on the credit in Returns › Credits, not on the work order.',CR+[('Click "Credits".','The credit shows "Needs Freight Review" with "Mark Reviewed".'),('Click "Mark Reviewed" on the credit.',['"Needs Freight Review" and "Mark Reviewed" go away from the credit.','A message reads "Freight reviewed."'])]+VI+[('Open vendor invoice 114101.','"Needs Freight Review" no longer shows on the page.'),('Open the work order for "PR-S11-41 Customer".','The work order opens.'),("Open the work order's Audit Log.","An entry \"Freight reviewed\" shows your name and today's date and time.")],
 preconditions=[f[0],NOON]+f[1:],title='Mark Reviewed on the credit clears Needs Freight Review')
r=rows('PR-S11-42'); r=credit('114201','10.00')+r[1:]; r[-1]=(r[-1][0],r[-1][1]+['"Needs Freight Review" does not show on the work order.'])
upd('PR-S11-42',[55],'Released: the flag shows on the credit and on the vendor invoice page, not on the work order.',r)
new('PR-S11-47','PR-S11-31',[52],"Freight on a part sale can be made not taxable",'SV-13724 (S11-R25 S11-R24)',[p.replace('PR-S11-30','PR-S11-47').replace('113001','114701') for p in D['PR-S11-30']['preconditions']],
 [('Open the part sale for "PR-S11-47 Customer".','The part sale total reads $64.80: parts $50.00 (2 × $25.00) + Freight $10.00 + 8% tax $4.80.'),('Open the ⋮ on the Freight row.','"Edit Freight" is offered.'),('Click "Edit Freight".','"Taxable" is ticked.'),('Untick "Taxable".','"Taxable" is unticked.'),
 ('Click "Save".',['The Freight row still reads $10.00.','The total reads $64.00: $50.00 + $10.00 + tax $4.00 (8% of the parts only).'])],'New: taxable by default was tested on a part sale, taking the tax off was not.')
f=flagged('PR-S11-48','114801')
new('PR-S11-48','PR-S11-42',[55],"Mark Reviewed on the vendor invoice page clears Needs Freight Review",'SV-13724 (S11-R17)',f,
 VI+[('Open vendor invoice 114801.','"Needs Freight Review" shows with "Mark Reviewed".'),('Click "Mark Reviewed".','"Needs Freight Review" goes away from the page.')]+CR+[('Click "Credits".','The credit no longer shows "Needs Freight Review".')],'New: the answer puts Mark Reviewed in two places; this is the second.')
new('PR-S11-49','PR-S11-39',[55],'After a deleted vendor invoice, Mark Reviewed is in the Audit Log','SV-13724 (S11-R17), SV-13726 (S13-R57)',[p.replace('PR-S11-39','PR-S11-49').replace('113901','114901') for p in D['PR-S11-39']['preconditions'][:1]]+[NOON]+[p.replace('PR-S11-39','PR-S11-49').replace('113901','114901') for p in D['PR-S11-39']['preconditions'][1:]],
 VI+[('Open the ⋮ menu on the row of vendor invoice 114901.','"Delete Vendor Invoice" is offered.'),('Click "Delete Vendor Invoice".','A confirmation opens.'),('Click "Delete Vendor Invoice" in the confirmation.','The message shows "Needs Freight Review" with a difference of $30.00, and "Mark Reviewed".'),
 ('Open the work order for "PR-S11-49 Customer".','"Needs Freight Review" does not show on the work order page.'),("Open the work order's Audit Log.",'An entry shows "Needs Freight Review" with $30.00, $0.00 and $30.00, and "Mark Reviewed".'),
 ('Click "Mark Reviewed" on that entry.',['"Needs Freight Review" goes away.',"The Audit Log records the freight review with your name and today's date and time."])],'New: with the vendor invoice gone, the answer puts the review in the message and the Audit Log.')
f=flagged('PR-TP-C-20','112001')
upd('PR-TP-C-20',[55],'Released: the check moves from the work order to the credit and the vendor invoice page.',CR+[('Click "Credits".','The credit shows "Needs Freight Review" and no "Mark Reviewed".')]+VI+[('Open vendor invoice 112001.','The page shows "Needs Freight Review" and no "Mark Reviewed".')],
 preconditions=["Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'. Their role does not have 'Work orders → Create & Edit' or 'Work order lines → Create & Edit'.",f[1],'Do the setup below as another user with full rights.']+f[2:])
r=rows('PR-S13-123'); i=[n for n,x in enumerate(r) if x[0]=='Open the work order.'][0]
r[i]=(r[i][0],['The radiator shows Awaiting with cost $300.00 and sell $420.00 unchanged.','The Freight line of $40.00 stays. "Needs Freight Review" does not show on the work order page.']); r[i+1:i+1]=[("Open the work order's Audit Log.",'An entry shows "Needs Freight Review" with $40.00, $0.00 and $40.00.')]
upd('PR-S13-123',[55],'Corrected: the flag shows in the deletion message and the Audit Log, not on the work order.',r)
# ---- Story 13 ----
r=rows('PR-S13-50'); r[-1]=(r[-1][0],['"Invoice number PR-S13-50-90 is already recorded for PR-S13-50 Vendor. Enter a different number." shows. It says nothing else about the other invoice, such as its location or total.','Nothing saves: the invoice still reads "PR-S13-50-88" and stays held.'])
upd('PR-S13-50',[65],'Released with the message Ammar gave.',r,title="Correct Number refuses a number used at the other location")
upd('PR-S13-58',[63,12],'Released: an unconfirmed $0.00 shows the amber "Cost missing" outline and holds the vendor invoice.',[('Open "Tasks".','Tasks opens.'),('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),("Open the group that holds this test's part, with the group's arrow.",'"PR-S13-58 Filter" shows.'),
 ('Tick "PR-S13-58 Filter".','"PR-S13-58 Filter" is ticked.'),('Click "Receive".','Receive Parts opens. The Cost box of "PR-S13-58 Filter" reads $0.00 with an amber outline and "Cost missing".'),('Type "PR-S13-58-INV" in "Vendor Invoice #".','The field shows "PR-S13-58-INV".'),('Click "Receive Parts (1)".','The receipt saves.'),
 ('Open vendor invoice "PR-S13-58-INV" from "Vendor Invoices".','The badge shows "Needs Export Review" with "Line cost missing".')],preconditions=D['PR-S13-58']['preconditions'][:-1]+['Have an inventory part with no cost created for this test, "PR-S13-58 Filter", from "PR-S13-58 Vendor". Order 2 with "Order" on the Tasks "Inventory" tab without typing a cost, so its PO line reads $0.00.'],refs='SV-13726 (S13-R28 S13-R70), SV-13716 (S2-R23)')
new('PR-S13-139','PR-S13-58',[63],'Typing 0.00 confirms a $0.00 cost','SV-13726 (S13-R28 S13-R70), SV-13716 (S2-R23)',[p.replace('PR-S13-58','PR-S13-139') for p in out[-1]['preconditions']],
 [(s.replace('PR-S13-58','PR-S13-139'),[x.replace('PR-S13-58','PR-S13-139') for x in e['results']]) for s,e in zip(out[-1]['steps'][:5],out[-1]['expected'][:5])]+[('Type 0.00 in the Cost box.','The amber outline and "Cost missing" go away.'),('Type "PR-S13-139-INV" in "Vendor Invoice #".','The field shows "PR-S13-139-INV".'),('Click "Receive Parts (1)".','The receipt saves.'),
 ('Open vendor invoice "PR-S13-139-INV" from "Vendor Invoices".','"Line cost missing" does not show. The line cost reads $0.00.')],'New: typing 0.00 was tested only on an empty cost, not on an unconfirmed $0.00.')
r=rows('PR-S13-95'); i=[n for n,x in enumerate(r) if x[0]=='Click "Save Vendor Invoice".'][0]; r[i+1:i+1]=[('Click "History".','The history shows the old part number "PR-S13-95 Filter" and the new one "PR-S13-95 Filter B".')]
upd('PR-S13-95',[67],'Added: both part numbers are in the history.',r)
# ---- Stories 14 and 15 ----
r=rows('PR-S14-21'); i=[n for n,x in enumerate(r) if x[0].startswith('Click the blue part number')][0]; r[i]=(r[i][0],r[i][1]+['"Add Number" is greyed out while "Alternate or superseded part number" is empty.']); r[i+1]=(r[i+1][0],r[i+1][1]+['"Add Number" can be clicked.'])
upd('PR-S14-21',[70],'Added: Add Number is greyed out while the box is empty.',r)
new('PR-S14-49','PR-S14-22',[70],'A failed Save Link keeps the confirmation open with Try Again','SV-13727 (S14-R6)',[p.replace('PR-S14-22','PR-S14-49') for p in D['PR-S14-22']['preconditions']]+['Use a computer where you can turn the network connection off and on (Wi-Fi switch or network cable).'],
 [(s.replace('PR-S14-22','PR-S14-49'),[x.replace('PR-S14-22','PR-S14-49') for x in e]) for s,e in rows('PR-S14-22')[:6]]+[("Turn off the computer's network connection.",'The computer shows it is offline.'),('Click "Save Link".','The confirmation stays open with an error message and "Try Again".'),('Turn the network connection back on.','The computer is back online.'),
 ('Click "Try Again".',['The confirmation closes.','"PR-S14-49-OF50" is listed once, as "Alternate".'])],'New: the failure of Save Link had no test.')
new('PR-S15-60','PR-S15-42',[75],'A PO with nothing recorded shows No history yet','SV-13728 (S15-R9 S15-R19)',["Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.",'Work at a location you can access.','Have a new PO saved as a Draft for this test with no vendor and no parts. Note its number.'],
 [('Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Purchase Orders list opens.'),("Click \"⋮\" on the noted PO's row.",'The row menu opens with "History".'),('Click "History".',['The columns "Who", "Event", "Date" and "Time" show, with "No history yet." under them.','"PO history could not be loaded." and "Try Again" do not show.'])],'New: only the load failure was tested, not an empty history.')
# ---- Story 16 ----
upd('PR-S16-21',[77],'Released: "release" means clearing a hold, for example with Confirm Correction.',[('Click "Parts" in the top menu.','The Parts page opens.'),('Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.','The Vendor Invoices list opens.'),
 ('Open the ⋮ menu on the row of the waiting correction of "PR-S16-21-INV".','"Confirm Correction" and "Discard Correction" are not offered.'),('Open the waiting correction.',['"Confirm Correction" and "Discard Correction" are not offered on the page.','No freight, cost or total amount shows.'])],
 preconditions=[D['PR-S16-21']['preconditions'][0],FPC[1],'Have vendor invoice "PR-S16-21-INV", created for this test, with one part at $50.00 and freight of $20.00, dated November 10, 2026. Another user, whose role has \'Vendor and order management → Create & Edit\' and \'See Financial Data\', corrected its freight to $30.00, and that correction shows "Closed period correction waiting for confirmation".'],
 title='Without See Financial Data a held freight correction cannot be confirmed',refs='SV-13729 (S16-R9), SV-13722 (S9-R12 S9-R13)')
upd('PR-S16-24',[79],'Released: they see the part, the quantity and the PO number, which is not a link.',[('Open Tasks under Supply Chain.','Tasks opens on the "Requested" tab.'),('Open the "Receive" tab.','The Receive tab opens with its groups closed.'),("Open the group that holds this test's part, with the group's arrow.",['The row shows "PR-S16-24 Hose Clamp", quantity 2 and its PO number.','No cost or total shows.']),
 ('Click the PO number on the row.','Nothing opens: the PO number is plain text, not a link.')],title='Part Library viewer sees the PO number on Tasks but cannot open the PO')
upd('PR-S16-36',[80],'Released: Tasks has no Receive Later for anyone; it stays on the work order.',[('Open Tasks under Supply Chain.','Tasks opens.'),('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),("Open the group that holds this test's part, with the group's arrow.",'"PR-S16-36 Fan Belt" is listed. Its row has "Receive" and no "Receive Later".'),('Tick "PR-S16-36 Fan Belt".','The bar shows "Receive" and no "Receive Later".'),
 ('Open the work order for "PR-S16-36 Customer".','"PR-S16-36 Fan Belt" shows waiting to be received.'),('Click the arrow beside "Receive" on "PR-S16-36 Fan Belt".','The menu shows "Receive Later".')],
 preconditions=["Sign in as a user whose role has 'Work orders → View', 'Work orders → Order parts', 'Work orders → Receive later', 'Vendor and order management → View' and 'See Financial Data'."]+D['PR-S16-36']['preconditions'][1:2]+["Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on."]+D['PR-S16-36']['preconditions'][2:],title='Receive Later is on the work order, not on Tasks',refs='SV-13729 (S16-R14), SV-13721 (S8-R4)')
# ---- Stories 17 and 18 ----
r=rows('PR-S17-05'); i=[n for n,x in enumerate(r) if x[0].startswith('Open vendor invoice "BBBB')][0]; r[i]=(r[i][0],[r[i][1][0],'"QuickBooks reference" shows a reference of no more than 21 characters that ends in a suffix such as "-2", in place of the last characters of "PRS17-5-REF-000000001".'])
upd('PR-S17-05',[81],'Clearer: the answer says what the new reference looks like.',r)
AH=D['PR-S18-07']['preconditions']; SET=" and 'See Financial Data' at this location."
def acct(p): return p[0].replace(" and 'See Financial Data' at this location.",", 'See Financial Data' and 'Accounting › Accounting settings' at this location.")
def after(num,tot,reason): return [('Choose "Vendor Invoice %s" in the breadcrumbs.'%num,'Vendor invoice "%s" opens again, with "Retry".'%num),('Click "Retry".',['"%s" and "Needs Export Review" go away.'%reason,'"Retry" no longer shows.']),('In Accounting Hub, search for "%s".'%num,'There is one bill "%s", total $%s.'%(num,tot))]
FROM=[('Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").','The Vendor Invoices list opens.')]
upd('PR-S18-07',[83],'Released: once the account is set, staff use Retry on the vendor invoice, and it posts once.',FROM+[('Open vendor invoice "PRS18-7-88607".','The page shows "Freight account needed" with "Open Accounting Hub settings".'),('Click "Open Accounting Hub settings".','Accounting settings opens with the Freight account not set.'),('Choose an account in "Freight account".','"Freight account" shows the chosen account.'),('Save the Accounting settings.','The settings save with no error message.')]+after('PRS18-7-88607','95.00','Freight account needed'),
 preconditions=[acct(AH)]+[p for p in AH[1:]]+['Make sure Accounting settings has no Freight account set.'],title='After the Freight account is set, Retry posts the held vendor invoice once')
B15=D['PR-S18-15']['preconditions']
upd('PR-S18-15',[83],'Released: the button opens Accounting settings and comes back; Retry then posts the vendor invoice once.',FROM+[('Open vendor invoice "PRS18-15-88615".','The page shows "Vendor charges account needed" with "Choose Vendor Charges Account".'),('Click "Choose Vendor Charges Account".','Accounting settings opens with the Other Vendor Charges account not set.'),('Choose an account in "Other Vendor Charges".','The setting shows the chosen account.'),('Save the Accounting settings.','The settings save with no error message.')]+after('PRS18-15-88615','12.00','Vendor charges account needed'),
 preconditions=[acct(B15)]+B15[1:]+['Make sure Accounting settings has the Freight account set and no Other Vendor Charges account set.'],title='After the charges account is set, Retry posts the held vendor invoice once')
r=rows('PR-S18-17'); upd('PR-S18-17',[84],'Released with the message Ammar gave.',FROM+[(r[0][0],['"Vendor Charges Account Needed. Set the Other Vendor Charges account in Administration › Integrations › QuickBooks, then Retry." shows.','The row still shows "QB Unexported" with "Vendor Charges Account Needed" and "Retry".']),('In QuickBooks, search for "PRS18-17-88617".','No bill "PRS18-17-88617" exists.')],
 preconditions=D['PR-S18-17']['preconditions']+['Make sure the Other Vendor Charges row in Administration › Integrations › QuickBooks is not mapped.','Have the QuickBooks test company open in a second browser tab.'],title='QuickBooks shop: Retry before Other Vendor Charges is mapped sends nothing')
for k,n,has,no,t in (('PR-S18-31','31',"'Vendor and order management → View' and 'Vendor and order management → Create & Edit'","'See Financial Data'",'Accounting Hub shop: no Retry without See Financial Data'),('PR-S18-32','32',"'Vendor and order management → View' and 'See Financial Data'","'Vendor and order management → Create & Edit'",'Accounting Hub shop: no Retry without Vendor and order management Create & Edit')):
    new(k,'PR-S18-07',[83],t,'SV-13731 (S18-R5), SV-13729 (S16-R9)',['Sign in as a user whose role has %s and does not have %s.'%(has,no),AH[1],'Have vendor invoice "PRS18-%s-886%s" for vendor "PR-S18-%s Vendor", with freight $15.00, held with "Freight account needed". The Freight account was then set in Accounting settings, and nobody has used "Retry" on it.'%(n,n,n)],
     FROM+[('Open vendor invoice "PRS18-%s-886%s".'%(n,n),'"Freight account needed" shows. "Retry" is not offered.')],'New: the answer limits Retry to staff with both rights; only the QuickBooks shop was tested.')
# ---- corrections after the independent check of 25 Dec 2026 ----
C={c['key']:c for c in out}
def fix(k,**ch): C[k].update(ch)
def setr(k,r): C[k]['steps'],C[k]['expected']=split(r)
def got(k): return [(s,list(e['results'])) for s,e in zip(C[k]['steps'],C[k]['expected'])]
def at(r,s): n=[i for i,x in enumerate(r) if x[0]==s]; assert len(n)==1,(s,n); return n[0]
def sub0(k,a,b): x=C[k]['preconditions']; assert a in x[0],(k,x[0]); x[0]=x[0].replace(a,b,1)
sub0('PR-S6-86',"and 'Work orders → Order parts', and no",", 'Work orders → Order parts' and 'See Financial Data', and no"); C['PR-S6-86']['preconditions'][0]=C['PR-S6-86']['preconditions'][0].replace(" , ",", ")
r=got('PR-S6-58'); i=at(r,'Click "Add Part".'); r[i+1:i+1]=[('Choose the work order in "Destination".','"Destination" shows the work order.')]
i=at(r,'Click "Save" on the row.'); r[i]=(r[i][0],'PO detail lists "PR-S6-58 Radiator" and "PR-S6-58 Hose". The hose shows "Draft".')
i=at(r,'Click "Receive".'); r[i]=(r[i][0],'"PR-S6-58 Radiator" is ticked and "PR-S6-58 Hose" is not.'); r[i+1:i+1]=[('Tick "PR-S6-58 Hose".','"Subtotal" reads $450.00 ($400.00 + $50.00).')]; setr('PR-S6-58',r)
r=got('PR-S6-50'); i=at(r,'Click "Receive".'); r[i]=(r[i][0],'The receive window shows "PR-S6-50 Filter", not ticked.'); r[i+1:i+1]=[('Tick "PR-S6-50 Filter".','It is ticked, and the total reads $60.00 (6 × $10.00).')]
i=at(r,'Type "PR-S6-50 Filter" in the search box at the top of the page.'); r[i]=(r[i][0],'The search results list one purchase order holding "PR-S6-50 Filter": no other PO was created.')
assert len(r[-1][1])==2; r[-1]=(r[-1][0],r[-1][1][:1]); setr('PR-S6-50',r)
for k in ('PR-S13-58','PR-S13-139'):
    x=C[k]['preconditions']; x[0]=x[0].replace('"See Financial Data" at','"Part Library and Inventory → View" and "See Financial Data" at').replace('Create & Edit" and "Part','Create & Edit", "Part')
    x[-1]='Have an inventory part with no cost created for this test, "%s Filter", tracked at this location, vendor "%s Vendor", Min 1, Max 2, Total Qty 0. Order it (quantity 2) with "Order" on the Tasks "Inventory" tab without typing a cost, so its PO line reads $0.00.'%(k,k)
sub0('PR-S11-47',"'Work order lines → Create & Edit'","'Part sales → Create & Edit'")
r=got('PR-S1-106'); r[-1]=(r[-1][0],'"Unsaved" goes away.'); r+=[('Point at "Save" on the row.','"Save" is greyed out with the tooltip "No changes to save."')]; setr('PR-S1-106',r)
for k in ('PR-S1-122','PR-S1-148'): sub0(k," and 'Part Library and Inventory → View'",", 'Part Library and Inventory → View' and 'See Financial Data'")
r=got('PR-S2-61'); r[-1]=('Look at the work order group (open it again if it closed).',r[-1][1]); setr('PR-S2-61',r)
x=C['PR-S11-09']['preconditions']; i=[n for n,p in enumerate(x) if p.startswith('Order the three parts')][0]; x[i]='Order "PR-S11-9 Part 1" first, then "PR-S11-9 Part 2", then "PR-S11-9 Part 3" from "PR-S11-9 Vendor", so each work order has a placed PO that is not yet received.'
for k in ('PR-S11-41','PR-S11-48','PR-S11-49'): sub0(k,"'Work order lines → Create & Edit'","'Work orders → Create & Edit', 'Work order lines → Create & Edit'")
r=got('PR-S6-84'); i=at(r,'Choose the noted work order in "Destination".')
PSD=('Choose the noted part sale in "Destination".','"Destination" shows the part sale.'); WOD=('Choose the noted work order in "Destination".','"Destination" shows the work order.'); T=lambda w,j:(R,'The tooltip reads "%s is required for a part ordered for a %s."'%(w,j))
r[i:]=[WOD,T('Part number','work order'),PSD,T('Part number','part sale'),('Type "PR-S6-84 Filter" in "Part Number".','The part number shows.'),T('Description','part sale'),WOD,T('Description','work order'),('Type "Oil filter" in "Description".','The description shows.'),('Type 1 in "Qty".','The quantity shows.'),
 T('Sell price','work order'),PSD,T('Sell price','part sale'),('Type 15.00 in "Sell Price".','"Receive Parts" can be clicked.')]; setr('PR-S6-84',r)
IWO='Make sure Settings → Work Orders → "Internal Work Orders" is on.'
def early(k): x=D[k]['preconditions']; return [x[0],IWO]+x[1:]
for k in ('PR-TP-C-07','PR-S14-17','PR-S14-18','PR-INV-066-2'): upd(k,[57,64] if k=='PR-TP-C-07' else [64],'Setup added: these records exist only once Internal Work Orders is released, so the setting must be on.',preconditions=early(k))
x=list(D['PR-S11-31']['preconditions']); assert "'Work order lines → Create & Edit'" in x[0]; x[0]=x[0].replace("'Work order lines → Create & Edit'","'Part sales → Create & Edit'"); upd('PR-S11-31',[52],'Setup corrected: Edit Freight on a part sale needs the right to edit part sales.',preconditions=x)
x=[p.replace('saved on staging before the new receiving release was deployed there, on two purchase orders, both unpaid.','saved on staging one after the other before the new receiving release was deployed there, on two purchase orders, both unpaid. Note the PO number of the one saved last.') for p in D['PR-S13-134']['preconditions']]; assert x!=D['PR-S13-134']['preconditions']
r=rows('PR-S13-134'); r[6]=(r[6][0],[r[6][1][0].replace('names the most recent purchase order','names the noted PO, the one of the vendor invoice saved last')]); r[9]=(r[9][0],[r[9][1][0].replace('the most recent one only','the one saved last only')])
upd('PR-S13-134',[56],'Clearer: "the most recent one" means the one saved last.',r,preconditions=x,title='Pre-release vendor invoice takes a new receipt on the one saved last')
r=rows('PR-S1-124'); r[0]=(r[0][0],r[0][1]+['There is no "New PO" button in the toolbar.']); upd('PR-S1-124',[10],'Added: the toolbar has no New PO button.',r)
new('PR-S1-150','PR-S1-16',[1],'A picked part must be moved before its line can need approval again','SV-13715 (S1-R29)',
 ["Sign in as a user whose role has 'Work orders → View', 'Work orders → Create & Edit', 'Work orders → Pick parts', 'Work order lines → Create & Edit' and 'Full View' (under Work order lines).","Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on.",'Every record below is at your active location.','Have an inventory part "PR-S1-150-WIPER" (description "PR-S1-150 Wiper") with Total Qty 5.','Have a work order for customer "PR-S1-150 Customer" with two approved lines, "PR-S1-150 Line A" and "PR-S1-150 Line B". Line A holds 1 "PR-S1-150-WIPER" from inventory, already picked with "Pick".','Open that work order.'],
 [('Click the "⋮" on "PR-S1-150 Line A".','The line\'s menu opens and lists "Authorization required".'),('Click "Authorization required".',['A message says to move the part to another line or return it.','"PR-S1-150 Line A" stays approved.']),('Click the "Parts" tab.','"PR-S1-150 Wiper" is listed.'),('Click the "⋮" on the "PR-S1-150 Wiper" row.','The menu lists "Move".'),
 ('Click "Move".','The "Move part to line:" window opens.'),('Choose "PR-S1-150 Line B" in "Target Line".','"PR-S1-150 Line B" shows.'),('Click "Move to line".','The button changes to "Please confirm".'),('Click "Please confirm".','The part moves to "PR-S1-150 Line B".'),
 ('Click the "Lines" tab.','Both lines show.'),('Click the "⋮" on "PR-S1-150 Line A".','The menu lists "Authorization required".'),('Click "Authorization required".','"PR-S1-150 Line A" shows that it needs approval again. No message blocks the change.')],
 'New: the answer names picked parts too, and moving the part as the way through.')
new('PR-S1-151','PR-S1-122',[8],'Without purchasing rights, Add Part works for a part sale','SV-13715, SV-13729 (S1-R48 S16-R8)',
 ["Sign in as a user whose role has 'Vendor and order management → View', 'Part sales → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data', and does not have 'Vendor and order management → Create & Edit'.","Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",'Every record below is at your active location.','Have an open part sale for customer "PR-S1-151 Customer". Note its number.','Start on the Parts page (top menu "Parts").'],
 [TASKS,('Click the blue "Add Part" button in the toolbar.','The add-part row opens with Destination first.'),('Type the noted part sale number in Destination.',['The noted part sale is listed.','"Inventory" is not in the list.']),('Choose the noted part sale.','The Destination shows the part sale.'),('Type "PR-S1-151-CLAMP" as the part number.','The number shows.'),('Type "PR-S1-151 Clamp" as the description.','The description shows.'),
 ('Type 1 as the quantity.','The quantity shows.'),('Click "Add Part" on the row.','The part is added with no error message.'),('Open the noted part sale.','"PR-S1-151-CLAMP" is on it, quantity 1.')],'New: the answer covers part sales as well as work orders.')
new('PR-S11-50','PR-S11-06',[50],'No Freight line is added to a paid job and a message says so','SV-13724 (S11-R20 S10-N3)',
 [p.replace('PR-S11-6 ','PR-S11-50 ').replace('invoiced for $90.00 with no tax.','invoiced for $90.00 with no tax and paid in full.') for p in D['PR-S11-06']['preconditions']],
 [(s.replace('PR-S11-6 ','PR-S11-50 ').replace('110601','115001'),[x.replace('PR-S11-6 ','PR-S11-50 ').replace('110601','115001').replace('The invoice still totals $90.00.','The invoice still totals $90.00 and is still paid.') for x in e]) for s,e in rows('PR-S11-06')[:8]],'New: only an invoiced job was tested, not a paid one.')
new('PR-S13-140','PR-S13-130',[64],'A full credit on a closed No Charge work order keeps its cost','SV-13726 (S13-R66 S13-R59 S13-R16)',
 ['Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.','Work at one location for the whole test.',IWO,'Make sure the location is connected to neither QuickBooks nor Accounting Hub.','Have a vendor created for this test, "PR-S13-140 Vendor", with no tax rate.','Have a closed No Charge work order for customer "PR-S13-140 Customer" with part "PR-S13-140 Radiator" (quantity 1) received at $300.00 on vendor invoice "PR-S13-140-INV" from "PR-S13-140 Vendor", paid in full.'],
 [('Open vendor invoice "PR-S13-140-INV".','The vendor invoice page opens and reads Paid, $300.00.'),('Click "Edit Vendor Invoice".','The page turns into the form.'),('Change "Qty Received" to 0.','A "Credit memo number" field shows "PR-S13-140-INV-C1".'),('Click "Save Correction".','"Correction PR-S13-140-INV-C1 saved." shows.'),
 ('Open the work order.',['The work order is still closed.','The radiator\'s cost still reads $300.00.']),('Open "Tasks".','Tasks opens.'),('Click the "Receive" tab.','The Receive tab opens with its groups closed.'),("Open the group that holds this test's part, with the group's arrow.",'"PR-S13-140 Radiator" is listed as waiting to be received.')],'New: only Delete on an Internal work order was tested; the answer covers crediting and No Charge too. It can be run once Internal Work Orders is released.')
OP="'Work orders → Order parts'"
for k in ('PR-TP-A-11','PR-TP-A-20','PR-TP-A-21','PR-A2-12'):
    x=list(D[k]['preconditions']); assert OP in x[0] and 'See Financial Data' not in x[0]
    a=x[0].index(OP); assert x[0][a-4:a]=='and ' and x[0][a-5]==' '
    x[0]=x[0][:a-5]+', '+OP+" and 'See Financial Data'"+x[0][a+len(OP):]; upd(k,[116],"Setup corrected: the role editor turns See Financial Data on with Order parts.",preconditions=x)
# ---- staging records made 25 Dec 2026 (staging-seed-2026-12-25/, records PR-S9-62) ----
C={c['key']:c for c in out}
STG=' at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).'
x=C['PR-S9-62']; role=x['preconditions'][0]
x['preconditions']=['Use the staging environment. Do the steps after the feature is deployed to staging.',role,'Work'+STG,
 'On staging, before the feature was deployed there, three vendor invoices numbered 96201 from "PR-S9-62 Vendor" were saved. Each one is for one purchase order (PO): S2-49080 for "PR-S9-62 Customer B", S2-49081 for "PR-S9-62 Customer C" and S2-49082 for "PR-S9-62 Customer D". They were last saved in that order, S2-49082 last.',
 'Vendor invoice 96201 of PO S2-49080 has the latest invoice date (December 24, 2026) and is unpaid. The one of PO S2-49081 is dated December 23, 2026 and is unpaid. The one of PO S2-49082 is dated December 22, 2026 and is paid in full.',
 'Do not change or receive on these three records before the test: vendor invoices like these cannot be made again after the deployment.',
 'After the deployment, have a work order created for "PR-S9-62 Customer E" with "PR-S9-62 Hose" (quantity 1, cost $15.00) ordered from "PR-S9-62 Vendor", on a placed PO.',
 'Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-62 Hose".']
r=got('PR-S9-62'); r[1]=(r[1][0],['The confirmation "Add to vendor invoice 96201?" opens.','It names PO S2-49081: of the two vendor invoices that can still take parts, it was saved last. It does not name S2-49080 (later invoice date) or S2-49082 (paid).'])
r[3]=('Open the vendor invoice 96201 that shows PO S2-49081.',r[3][1]); setr('PR-S9-62',r)
x=C['PR-S13-134']['preconditions']; i=[n for n,p in enumerate(x) if 'PR-S13-134-OLD' in p][0]
x[i]='Have the two vendor invoices numbered "PR-S13-134-OLD" from "PR-S13-134 Vendor" that were saved on staging before the new receiving release was deployed there: one for PO S2-48325 and one for PO S2-48326, both unpaid. The one for PO S2-48326 was saved last.'
r=got('PR-S13-134'); r[6]=(r[6][0],[r[6][1][0].replace('names the noted PO, the one of the vendor invoice saved last','names PO S2-48326, the one of the vendor invoice saved last')]); r[9]=(r[9][0],['Two rows for "PR-S13-134-OLD" still show; the pads are only on the one for PO S2-48326, saved last.']); setr('PR-S13-134',r)
# the design board 4.6 shows Needs Freight Review on the work order; answer 55 says it is on the credit and the vendor invoice
for k in ('PR-S11-41','PR-S11-42','PR-TP-C-20'): C[k]['pictures']=[p for p in C[k]['pictures'] if '4-4-6' not in p]
rem=[('PR-D-67',[33],'The design version of question 33. Ammar chose the PRD way (only the first missing thing). Its checks are in PR-S6-74 (released here) and PR-S6-28.'),
 ('PR-D-78',[55],'The design version of question 55. Ammar put the review on the credit and the vendor invoice, not the work order. Its checks are in PR-S11-41, PR-S11-42 and the new PR-S11-48.'),
 ('PR-S13-78',[61],'Same check as PR-S17-16, which is live: one vendor invoice over a work order PO and an inventory PO, and the bill note lists both PO numbers.')]
rem=[{'key':k,'tms_id':IDS[k],'title':D[k]['title'],'questions':q,'why':w} for k,q,w in rem]
json.dump({'cases':out,'remove':rem},open(P+'fourth-list-2026-12-25/FOURTH-LIST.json','w'),ensure_ascii=False,indent=1)
print('released',sum(c['released'] for c in out),'changed',sum(c['action']=='update' and not c['released'] for c in out),'new',sum(c['action']=='create' for c in out),'remove',len(rem))
print('long titles',[(c['key'],len(c['title'])) for c in out if len(c['title'])>80])
