"""PO and Receiving: tenth list = 11 text corrections + 1 new test (QA lead, 29 Dec 2026: "Yes, do both for PO and Receiving"). Writes TENTH-LIST.json and gates it."""
import json,copy,html,subprocess,sys
B=json.load(open('../eighth-list-2026-12-28/BASE.json')); N={c['key']:c for c in json.load(open('../ninth-list-2026-12-29/NINTH-LIST.json'))['cases']}; L={**B,**N}; I=json.load(open('../TMS-ID-MAP.json')); O={}
A='AUTOMATION: Not available on Build to test Yet - Last checked 12/29/2026'
def S(k): c=L[k]; O[k]={'key':k,'tms_id':I[k],'title':c['title'],'preconditions':list(c['preconditions']),'pairs':[[s,list(e['results'])] for s,e in zip(c['steps'],c['expected'])],'refs':c['refs']}; assert len(c['steps'])==len(c['expected']); return O[k]
def at(c,t): r=[i for i,p in enumerate(c['pairs']) if p[0]==t]; assert len(r)==1,(c['key'],t,r); return r[0]
def put(c,t,step=None,res=None):
    i=at(c,t)
    if step: c['pairs'][i][0]=step
    if res: c['pairs'][i][1]=res
# Order Details Complete
c=S('PR-S4-29'); put(c,'Look for "Order Details Complete" and point the mouse at it if it shows.','Look for "Order Details Complete" at the bottom of the window.',['"Order Details Complete" is not shown yet: the PO has no saved part.'])
put(c,'Click "Order Details Complete".',res=['The Add Part window closes by itself and Tasks shows.','The "Drafts" button shows one less than the noted number, or is gone if this was the only one.','The toolbar shows its other buttons, including "Quick Receive".']); del c['pairs'][at(c,'Close the Add Part window (skip this step if it has closed by itself).')]
c['why']='The PRD and the design settle it: the button is not there until a part is saved, and the window closes by itself after it.'
c=S('PR-S4-20'); put(c,'Click "Order Details Complete".',res=['The Add Part window closes by itself and Tasks shows.']); c['why']='The window closes after Order Details Complete, so the PO no longer shows in it.'
# Reversal
c=S('PR-S11-22'); c['title']='Reversing the invoice opens the job again with its Freight line'
i=at(c,'Click "Reverse".'); c['pairs'][i][1]=['A warning asks if you are sure: "This action will re-open and undo the invoice. Are you sure you want to proceed?"']
put(c,'Click "Reverse" in the confirmation.','Click "Reverse" in the warning.',['The work order is Complete again and "Create Invoice" shows again.'])
c['pairs']+=[['Click the "Lines" tab.',['The Freight row still shows $15.00.','The Freight row now has a ⋮, because the job is no longer invoiced.']],['Click the "Finance" tab.',['The Finance tab opens.']],['Click "Create Invoice".',['The invoice totals $115.00 ($100.00 + $15.00 freight).']]]
c['why']='Reversing an invoice does not make a separate document with lines, so the test now checks what the tester can see: the job is open again, its Freight line is kept, and a new invoice totals $115.00.'
# negative cost
c=S('PR-F5-6-02'); i=at(c,'Type -5.00 in "Cost".'); j=[n for n,p in enumerate(c['pairs']) if p[0]=='Click "Save".'][0]; c['pairs'][j][1]=['The message "Cost cannot be negative." shows and the part is not added.','The Add Part row stays open with the description still in it.']; c['why']='The exact message is known: it is today\'s own message for a negative cost.'
# $0.00 payments
def pay(k,cred,credline,inv,amt,applied,extra=None,lbl=('New payment','Make payment')):
    c=S(k); q=[n for n,p in enumerate(c['pairs']) if p[0].startswith('Apply credit')]; assert len(q)==1; del c['pairs'][q[0]]
    np=at(c,'Click "New payment".'); tick=c['pairs'][np-1]; assert tick[0].startswith('Tick'),tick; lst=c['pairs'][np-2]; assert 'Unpaid Invoices' in lst[0]; lst[1]=lst[1]+[credline]
    c['pairs'][np]=['Click "New Payment".',['The "New Vendor Payment" window opens with %s and with credit %s applied for %s.'%(inv,cred,amt),'The payment amount reads $0.00 (%s − %s).'%(amt,amt),'"Make Payment" is greyed out: no payment method is chosen yet.']]
    c['pairs'].insert(np,['Tick credit %s.'%cred,['%s is ticked.'%cred]])
    m=at(c,'Click "Make payment".'); c['pairs'][m][0]='Click "Make Payment".'; c['pairs'].insert(m,['Choose any payment method in "Payment Method".',['The payment method shows and "Make Payment" can be clicked.']])
    c['why']='The credit is ticked on the "Unpaid Invoices" tab together with the invoice, and a payment method is needed even for $0.00.'; return c
pay('PR-F5-2-18','"PR-F5-2-18-C1"','Credit "PR-F5-2-18-C1" is listed with $40.00 left.','"PR-F5-2-18-40"','$40.00',1)
pay('PR-S13-110','"PR-S13-110-INV-C1"','Credit "PR-S13-110-INV-C1" is listed for $100.00.','"PR-S13-110-INV"','$100.00',1)
pay('PR-INV-060','PR-INV-60-C1','Credit PR-INV-60-C1 is listed for $100.00.','PR-INV-60-1','$100.00',1)
pay('PR-F8-3-19','"PR-F8-3-19-INV-C1"','Credit "PR-F8-3-19-INV-C1" is listed for $20.00.','"PR-F8-3-19-INV-A1"','$20.00',1)
pay('PR-F8-3-37','"PR-F8-3-37-INV-C1"','Credit "PR-F8-3-37-INV-C1" is listed for $10.00.','"PR-F8-3-37-NEXT"','$10.00',1)
pay('PR-N9-4-01','PR-N9-4-01-C1','Credit PR-N9-4-01-C1 is listed for $105.00.','PR-N9-4-01-1','$105.00',1)
# Freight Item
c=S('PR-N9-8-01'); c['title']='QuickBooks settings: Freight Item can be chosen, saved and cleared'
put(c,'Set "Freight Item" back to not set.','Choose "Not set (uses the Fee Item)" in "Freight Item".',['"Freight Item" shows "Not set (uses the Fee Item)".','If a message shows now, it reads "Freight Item cleared. The customer Freight line exports as the Fee Item."'])
i=[n for n,p in enumerate(c['pairs']) if p[0].startswith('Open the Fees')][0]; c['pairs'][i][1]=['"Freight Item" shows after "Discount Item" and reads "Not set (uses the Fee Item)".']
c['pairs']+=[['Refresh the page.',['The QuickBooks settings page opens again.']],['Open the Fees & Discounts Items panel.',['"Freight Item" still reads "Not set (uses the Fee Item)".']]]; c['why']='The design shows how Freight Item is cleared, so the test uses its words and checks that the cleared choice is kept.'
# new
R="Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Work orders → View'."; k='PR-N10-1-01'
O[k]={'key':k,'tms_id':None,'folder':'Gather and follow parts needs','title':'The search text on Tasks stays when you switch tabs','refs':'SV-13715 (S1-R4)','preconditions':[R,"Make sure Settings → Work Orders → 'Require Ordering Parts' is on.",'Every record below is at your active location.','Have a vendor named "PR-N10-1 Vendor".',
 'Have a work order for customer "PR-N10-1 Find" with two approved lines: one holds part "PR-N10-1-FIND-A" (not ordered), the other holds part "PR-N10-1-FIND-B" (ordered, not received). Add a third line that is not approved, holding part "PR-N10-1-FIND-C" with no cost and no sell price.',
 'Have a work order for customer "PR-N10-1 Other" with two approved lines: one holds part "PR-N10-1-OTHER-A" (not ordered), the other holds part "PR-N10-1-OTHER-B" (ordered, not received).',
 'Give the four parts on approved lines quantity 1, vendor "PR-N10-1 Vendor", cost $5.00 and sell price $10.00. Note both work order numbers.','Start on the Parts page (top menu "Parts").'],
 'pairs':[['Click "Tasks" under "Supply Chain" in the Parts left navigation.',['Tasks opens on the "Requested" tab.']],['Type "PR-N10-1-FIND" in Search.',['The "PR-N10-1 Find" work order\'s group is listed.']],
 ['Click the "Auth To Order" tab.',['Search still shows "PR-N10-1-FIND".','The "PR-N10-1 Find" work order\'s group is listed. The "PR-N10-1 Other" work order\'s group is not listed.']],
 ['Click the "Receive" tab.',['Search still shows "PR-N10-1-FIND".','The "PR-N10-1 Find" work order\'s group is listed. The "PR-N10-1 Other" work order\'s group is not listed.']],
 ['Replace the text in Search with "PR-N10-1".',['Both work orders\' groups are listed.']],['Click the "Auth To Order" tab.',['Search shows "PR-N10-1".','Both work orders\' groups are listed.']]],'why':'New: no test checked that the search text stays when the tab changes. The design keeps it.'}
X=[]
for k,c in O.items():
    c['steps']=[p[0] for p in c['pairs']]; c['expected']=[{'step':n+1,'results':p[1]} for n,p in enumerate(c['pairs'])]; del c['pairs']; c['automation']=A; c['action']='update' if c['tms_id'] else 'create'; X.append(c); assert len(c['title'])<=80,c['title']
json.dump({'cases':X},open('TENTH-LIST.json','w'),ensure_ascii=False,indent=1); e=lambda s:html.escape(s,quote=False)
live={c['title'] for k,c in L.items() if k not in O}; assert not [c['key'] for c in X if c['title'] in live],'same title'
json.dump({c['key']:{'fields':{'title':c['title'],'custom_preconds':'<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>','custom_steps':'<ol>'+''.join('<li>%s</li>'%e(p) for p in c['steps'])+'</ol>','custom_expected':''.join('<p>Step %d:</p><ul>%s</ul>'%(x['step'],''.join('<li>%s</li>'%e(r) for r in x['results'])) for x in c['expected'])+'<p>&nbsp;</p><p>%s</p>'%c['automation'],'refs':c['refs']}} for c in X},open('gate/authoring/proposals.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run([sys.executable,'../../testing-tools/tester_readiness_check.py','gate','--sample','0'],capture_output=True,text=True); print(len(X),'tests',r.stdout[-1500:],r.stderr[-500:],'exit',r.returncode)
