import sys; sys.path.insert(0, '/tmp/claude-0/-home-user-Manual-test-Cases/126e0959-4bca-54ed-8b95-71a191ca38d1/scratchpad')
from mk import build
O='/tmp/claude-0/ev-old/'; R='/tmp/claude-0/ev-relday2/'; M='/tmp/claude-0/ev-remit/'
C1='/tmp/claude-0/out/final3-C1/zz-stg-remit-10000935-·-A--7764d-n-has-no-Remit-To-r10000935/'
PH=[94,516,445,39]; FLD=[1010,334,1148,112]; ETITLE=[1036,150,260,50]
WO=[70,190,230,64]; FIN=[1160,176,130,56]
which = sys.argv[1:]
S = {}
S['296705'] = [
 dict(step='Step 1', shows='the customer page shows its phone number (833) 303 - 1757', src=O+'10000959/Screenshot-1-customer.png', marks=[(PH,'good','Phone (833) 303 - 1757')]),
 dict(step='Step 2', shows='the old invoice INV-S3-14144 (dated Apr 6, 2026) prints (833) 303 - 1757 in its Bill To block', pdf=O+'10000959/pdf-2.pdf', items=O+'10000959/items-2.json', crop=260,
      marks=[('Invoice date: +Apr 6, 2026','good','Invoice date Apr 6, 2026 - from before the Bill To release'), ((48,130,300,208),'good','Bill To block shows the phone (833) 303 - 1757')]),
 dict(step='Step 3', shows='the customer page opens', src=O+'10000959/Screenshot-2-customer-again.png', marks=[([88,186,440,90],'good','Customer page of Apollo Beach Truck & Equipment Repair')]),
 dict(step='Step 4', shows='the Edit Customer window opens', src=O+'10000959/Screenshot-3-edit.png', marks=[(ETITLE,'good','Edit Customer window is open'), (FLD,'good','Phone field')]),
 dict(step='Step 5', shows='the phone field shows the typed number as (555) 014 - 1', src=O+'10000959/Screenshot-4-phone-typed.png', marks=[(FLD,'good','Phone field shows (555) 014 - 1 (typed 5550141)')]),
 dict(step='Step 6', shows='the window has closed and the customer page shows (555) 014 - 1', src=O+'10000959/Screenshot-5-saved.png', marks=[(PH,'good','Phone (555) 014 - 1')]),
 dict(step='Step 7', shows='the same old invoice now prints (555) 014 - 1 in its Bill To block', pdf=O+'10000959/pdf-7.pdf', items=O+'10000959/items-7.json', crop=260,
      marks=[('Invoice date: +Apr 6, 2026','good','Same invoice, dated Apr 6, 2026'), ((48,130,300,208),'good','Bill To block now shows the new phone (555) 014 - 1')]),
 dict(step='Steps 8 and 9', shows='Edit Customer is open again and the phone field shows the number written down, (833) 303 - 1757', src=O+'10000959/Screenshot-6-restore.png', marks=[(ETITLE,'good','Edit Customer window open again'), (FLD,'good','Phone field shows (833) 303 - 1757')]),
 dict(step='Step 10', shows='the customer page shows (833) 303 - 1757 again', src=O+'10000959/Screenshot-7-restored.png', marks=[(PH,'good','Phone back to (833) 303 - 1757')]),
]
S['296642'] = [
 dict(step='Step 1', shows='the asset\'s Maintenance tab: service "ZZ BT Service" is Overdue (due Nov 1, 2026)', src=O+'10005314/Screenshot-1-maintenance-due.png', marks=[([623,908,2515,99],'good','ZZ BT Service - Overdue, last done Oct 1, 2026, due Nov 1, 2026')]),
 dict(step='Step 1', shows='the service row\'s menu offers "Create work order"', src=O+'10005314/Screenshot-2-row-menu.png', marks=[([2684,1081,434,96],'good','Create work order')]),
 dict(step='Step 1', shows='a new work order S3-48003 opens for "BT-S3-21 Branch 6422"', src=O+'10005314/Screenshot-3-new-wo.png', marks=[([76,196,210,60],'good','New work order S3-48003'), ([76,872,374,54],'good','Customer - BT-S3-21 Branch 6422')]),
 dict(step='Step 2', shows='the new work order\'s Customer card: "Bill To" reads "BT-S3-21 Payer 6422"', src=O+'10005314/Screenshot-4-card.png', marks=[([82,1202,449,84],'good','Bill To - BT-S3-21 Payer 6422 (the saved Bill Invoices To)')]),
]
NM=[94,188,361,95]
S['296846'] = [
 dict(step='Step 1', shows='the customer page of "Test-SV-12289 BT-REL-6 Two Lines" opens', src=R+'10005192/Screenshot-1-two-lines-page.png', marks=[(NM,'good','Test-SV-12289 BT-REL-6 Two Lines')]),
 dict(step='Step 2', shows='Edit Customer: Address 2 "BT-REL-6 Suite 200" with an x button; "Bill Invoices To" reads "This Customer"', src=R+'10005192/Screenshot-2-two-lines-edit.png', marks=[([1042,622,1116,80],'good','Address 2 - BT-REL-6 Suite 200'), ([2090,645,34,34],'good','x button beside Address 2'), ([1042,1070,1116,80],'good','Bill Invoices To - This Customer')]),
 dict(step='Step 3', shows='the Edit Customer window has closed', src=R+'10005192/Screenshot-3-closed.png', marks=[(NM,'good','Back on the customer page; no window open')]),
 dict(step='Step 4', shows='the customer page of "Test-SV-12289 BT-REL-6 One Line" opens', src=R+'10005192/Screenshot-4-one-line-page.png', marks=[(NM,'good','Test-SV-12289 BT-REL-6 One Line')]),
 dict(step='Step 5', shows='Edit Customer: Address 2 hidden, a + button beside Address 1; "Bill Invoices To" reads "This Customer"', src=R+'10005192/Screenshot-5-one-line-edit.png', marks=[([1042,478,1116,80],'good','Address 1 with a + button; no Address 2 field'), ([1042,926,1116,80],'good','Bill Invoices To - This Customer')]),
 dict(step='Step 6', shows='hovering the + shows the tooltip "Add Address 2"', src=R+'10005192/Screenshot-6-tooltip.png', marks=[([1999,563,215,63],'good','Tooltip - Add Address 2')]),
 dict(step='Step 7', shows='an empty Address 2 field shows', src=R+'10005192/Screenshot-7-a2-empty.png', marks=[([1042,622,1116,80],'good','Empty Address 2 field')]),
 dict(step='Step 8', shows='the Edit Customer window has closed without saving', src=R+'10005192/Screenshot-8-closed-2.png', marks=[(NM,'good','Back on the customer page; no window open')]),
 dict(step='Step 9', shows='Edit Customer again: Address 2 is hidden behind the + button, so nothing was saved', src=R+'10005192/Screenshot-9-reopened.png', marks=[([1042,478,1116,80],'good','Address 1 with the + button again; no Address 2 field')]),
]
S['296857'] = [
 dict(step='Step 1', shows='the customer page of "Test-SV-12289 BT-AT-5 Import" on the Work Orders tab', src=R+'10000887/Screenshot-1-wo-tab.png', marks=[(NM,'good','Test-SV-12289 BT-AT-5 Import'), ([669,170,163,64],'good','Work Orders tab')]),
 dict(step='Step 2', shows='Status "Imported": invoice ZZBT-AT5-0001, $210.00; the list has no "Customer" column', src=R+'10000887/Screenshot-2-imported-list.png', marks=[([2376,290,352,66],'good','Status - Imported'), ([669,402,2471,96],'good','Columns - Status, Number, Asset, Unit, VIN/Serial #, Progress, Lead Technician, Lines, Total Price, Created On, Invoiced Date, Days Open, Parts, Returns; no Customer column'), ([669,498,2471,96],'good','ZZBT-AT5-0001 - $210.00')]),
 dict(step='Step 3', shows='the imported invoice names only "Test-SV-12289 BT-AT-5 Import", total $210.00', src=R+'10000887/Screenshot-3-imported-open.png', marks=[([1240,526,700,190],'good','One address block, headed Bill To, naming the invoice\'s own customer; no Customer block, no second customer'), ([2240,1130,300,120],'good','Subtotal $200.00, Tax $10.00, Total $210.00')]),
]
S['296730'] = [
 dict(step='Step 1', shows='the customer page of "BT-S8-10 Payer 62896" opens', src=C1+'step-1.png', marks=[([80,180,420,70],'good','BT-S8-10 Payer 62896')]),
 dict(step='Step 2', shows='its Invoices tab lists S3-48005 and S3-48004', src=C1+'step-2.png', marks=[([1556,176,180,50],'good','Invoices (2) tab'), ([680,505,2460,170],'good','S3-48005 and S3-48004 (S3-48004 for BT-S8-10 Customer 62896)')]),
 dict(step='Step 3', shows='S3-48004\'s invoice (for "BT-S8-10 Customer 62896") is ticked', src=C1+'step-3.png', marks=[([680,605,2460,70],'good','S3-48004 ticked')]),
 dict(step='Step 4', shows='S3-48005\'s invoice (the Payer billing itself) is ticked too', src=C1+'step-4.png', marks=[([680,505,2460,170],'good','Both ticked; Totals selected $348.08')]),
 dict(step='Step 5', shows='AccountingHub, Sales > Invoices, Customer "BT-S8-10 Payer 62896", both invoices ticked, "Print 2 selected"', src=M+'10000935/screen-5-ah-ticked.png', marks=[([680,266,460,50],'good','Customer filter - BT-S8-10 Payer 62896'), ([1830,154,380,76],'good','Print 2 selected'), ([524,560,2610,190],'good','S-48005 and S-48004 both ticked')]),
 dict(step='Step 5', shows='printed batch, page 1 (INV-S3-48004): Customer and Bill To blocks, no Remit Payment To', pdf=M+'10000935/pdf-5.pdf', items=M+'10000935/items-5.json', page=1, crop=240,
      marks=[((55,130,215,192),'good','Customer - BT-S8-10 Customer 62896 and address'), ((294,130,425,192),'good','Bill To - BT-S8-10 Payer 62896'), ((445,128,560,200),'good','No Remit Payment To block on this page')]),
 dict(step='Step 5', shows='printed batch, page 3 (INV-S3-48005): one Bill To block, no Customer, no Remit Payment To', pdf=M+'10000935/pdf-5.pdf', items=M+'10000935/items-5.json', page=3, crop=240,
      marks=[((55,146,200,208),'good','Bill To - BT-S8-10 Payer 62896 (only block)'), ((300,142,560,210),'good','No Customer block and no Remit Payment To block')]),
]
S['296739'] = [
 dict(step='Step 1', shows='the Finance tab of work order S3-48006 shows its invoice (legacy layout)', src=M+'10005339/screen-1-finance.png', marks=[(WO,'good','Work order S3-48006'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: Customer left, Bill To centred, Remit Payment To right, filled with the shop', pdf=M+'10005339/pdf-2.pdf', items=M+'10005339/items-2.json', crop=215,
      marks=[((55,130,200,192),'good','Customer - BT-S8-21 Customer 62896, left aligned'), ((229,130,352,192),'good','Bill To - BT-S8-21 Payer 62896, centred'), ((390,130,545,206),'good','Remit Payment To - Staging Lethbridge - 4310, 4310 9 Avenue North, Lethbridge, Alberta, T1H 6N4, (403) 327 - 3405, right aligned')]),
 dict(step='Step 3', shows='the Finance tab of work order S3-48007 shows its invoice (legacy layout)', src=M+'10005339/screen-3-finance.png', marks=[(WO,'good','Work order S3-48007'), (FIN,'good','Finance tab')]),
 dict(step='Step 4', shows='the printed invoice: Bill To on the left, Remit Payment To on the right with the shop, no Customer block', pdf=M+'10005339/pdf-4.pdf', items=M+'10005339/items-4.json', crop=215,
      marks=[((55,130,200,192),'good','Bill To - BT-S8-21 Solo 62896, on the left; no Customer block'), ((390,130,545,206),'good','Remit Payment To - the shop\'s details, on the right')]),
]
S['309184'] = [
 dict(step='Step 1', shows='the Finance tab of work order S-48008 at "BT-S8-22 Coast" shows its invoice (modern layout)', src=M+'10005478/screen-1-finance.png', marks=[(WO,'good','Work order S-48008'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: province and postal (ZIP) code together on one line in all three blocks', pdf=M+'10005478/pdf-2.pdf', items=M+'10005478/items-2.json', crop=230,
      marks=[('Port Peterchester Heights North,+British Columbia P5H 7C4','good','Customer - "British Columbia P5H 7C4" on one line; the break comes before "British Columbia"'), ('Crossing, California 96150-1234','good','Bill To - "California 96150-1234" on one line'), ('British Columbia V8W 1N6','good','Remit Payment To - "British Columbia V8W 1N6" on one line')]),
]
S['309185'] = [
 dict(step='Step 1', shows='the Finance tab of work order S-48009 at "BT-S8-23 Coast" shows its invoice (legacy layout)', src=M+'10005479/screen-1-finance.png', marks=[(WO,'good','Work order S-48009'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: province and postal (ZIP) code together on one line in all three blocks', pdf=M+'10005479/pdf-2.pdf', items=M+'10005479/items-2.json', crop=235,
      marks=[('Victoria, British Columbia, V8W+2B1','bad','Note, outside the test - the shop\'s own address at the top breaks inside its postal code (V8W / 2B1)'), ('Port Peterchester Heights North,+British Columbia, P5H 7C4','good','Customer - "British Columbia, P5H 7C4" on one line'), ('California, 96150-1234','good','Bill To - "California, 96150-1234" on one line ("Crossing," above)'), ('British Columbia, V8W 1N6','good','Remit Payment To - "British Columbia, V8W 1N6" on one line')]),
]
D=M+'design-remit/'
S['296907'] = [
 dict(step='Step 1', shows='the Finance tab of work order S3-48010 shows its invoice (modern layout)', src=D+'screen-modern-two-finance.png', marks=[(WO,'good','Work order S3-48010'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: CUSTOMER and BILL TO boxes side by side, no REMIT PAYMENT TO box', pdf=D+'pdf-modern-two.pdf', items=D+'items-modern-two.json', crop=280,
      marks=[((38,28,200,124),'good','The shop\'s own name and address at the top'), ((45,150,300,228),'good','CUSTOMER box - BT-D-36 Customer 74360'), ((305,150,556,228),'good','BILL TO box - BT-D-36 Payer 74360, beside it in the same row; no third (REMIT PAYMENT TO) box')]),
]
S['296908'] = [
 dict(step='Step 1', shows='the Finance tab of work order S3-48010 shows its invoice (legacy layout)', src=D+'screen-legacy-two-finance.png', marks=[(WO,'good','Work order S3-48010'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: Customer left, Bill To centred, Remit Payment To right with the shop', pdf=D+'pdf-legacy-two.pdf', items=D+'items-legacy-two.json', crop=215,
      marks=[((55,130,200,206),'good','Customer - BT-D-36 Customer 74360, left aligned'), ((229,130,352,192),'good','Bill To - BT-D-36 Payer 74360, centred'), ((390,130,545,206),'good','Remit Payment To - Staging Lethbridge - 4310, 4310 9 Avenue North, Lethbridge, Alberta, T1H 6N4, (403) 327 - 3405, right aligned')]),
]
S['296914'] = [
 dict(step='Step 1', shows='the Finance tab of work order S3-48011 shows its invoice (modern layout)', src=D+'screen-modern-one-finance.png', marks=[(WO,'good','Work order S3-48011'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: a single BILL TO box, no REMIT PAYMENT TO and no CUSTOMER box', pdf=D+'pdf-modern-one.pdf', items=D+'items-modern-one.json', crop=280,
      marks=[((45,150,556,228),'good','The only box - BILL TO with BT-D-42 Customer 74360, its address and phone; no CUSTOMER box, no REMIT PAYMENT TO')]),
]
S['296916'] = [
 dict(step='Step 1', shows='the Finance tab of work order S3-48011 shows its invoice (legacy layout)', src=D+'screen-legacy-one-finance.png', marks=[(WO,'good','Work order S3-48011'), (FIN,'good','Finance tab')]),
 dict(step='Step 2', shows='the printed invoice: Bill To on the left, Remit Payment To on the right with the shop, no Customer block', pdf=D+'pdf-legacy-one.pdf', items=D+'items-legacy-one.json', crop=215,
      marks=[((55,130,200,192),'good','Bill To - BT-D-42 Customer 74360, on the left; no Customer block'), ((390,130,545,206),'good','Remit Payment To - Staging Lethbridge - 4310, 4310 9 Avenue North, Lethbridge, Alberta, T1H 6N4, (403) 327 - 3405, on the right')]),
]
for k in (which or S): build(k, S[k])
