"""My own patches on top of the groups: run by merge9.py. Works on G (group texts), E (eighth list), B (live) and NEW."""
import copy
def grab(k):
    if k in G: return G[k]
    d=copy.deepcopy(E.get(k) or B[k]); d.update(folder=(d.get('folder_path') or '').split(' > ')[-1] if d.get('action')=='create' else NM[C[d['tms_id']]['sec']],tail='keep',changed='',pictures_add=[]); G[k]=d; return d
def role(k,a,b): 
    d=grab(k); n=[p.replace(a,b) for p in d['preconditions']]; assert n!=d['preconditions'],k; d['preconditions']=n
def why(k,t): G[k]['changed']=(G[k].get('changed') or t)
K={d['tms_id']:k for k,d in B.items()}
# the role page's own name of the right
for k in (K[10008570],'PR-F8-2-02'): role(k,"'See AP / AR Data'","'View and Manage AP/AR Data'"); why(k,'The right has the name the role page shows.')
# reversing a work order's invoice needs Work orders -> Delete (Custom Roles PRD, 28 Jun 2026)
for k in (K[10008443],'PR-F8-2-05','PR-F8-3-30'): role(k,"'Work orders → Create & Edit'","'Work orders → Create & Edit', 'Work orders → Delete'"); why(k,"The sign-in now names 'Work orders → Delete', which reversing a work order's invoice needs.")
role('PR-F8-1-03',"'Part sales → Create & Edit'","'Part sales → Create & Edit', 'Part sales → Delete'")
# the message starts with the quoted words
for i,t in ((10007346,'PR-S14-37-33234 already exists at this location'),(10007629,'PRINV67-33234 already exists at this location')):
    d=grab(K[i]); n=0
    for x in d['expected']:
        for j,r in enumerate(x['results']):
            if 'already exists at this location' in r: x['results'][j]='A message shows that starts with "%s".'%t; n+=1
    assert n==1; why(K[i],'The message may go on after the quoted words, so the test now says how it starts.')
# search tests: only what a user must still find; "finds nothing today" is no requirement
d=G['PR-INV-074-2']; d['title']='The Purchase Orders search still finds a PO by its note and its number'; del d['steps'][3]; del d['expected'][3]
d=G['PR-INV-074-3']; d['title']='The Purchase Orders search still finds a PO by its status'; del d['steps'][2:4]; del d['expected'][2:4]; d['preconditions'][1]='Have an inventory PO made for this test for "PR-INV-74c Vendor", status Ordered, not received.'; d['preconditions'][0]="Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'."
for k in ('PR-INV-074-2','PR-INV-074-3'):
    for n,x in enumerate(G[k]['expected'],1): x['step']=n
# two checks that stand alone
d=G['PR-INV-063']; v=copy.deepcopy(d)
v.update(key='PR-N9-9-01',tms_id=None,title='Inventory Value keeps its filters, columns and Totals row',folder='What must not change',tail='',preconditions=["Sign in as a user whose role has 'Reports → View' and 'See Financial Data'.",'Work at a location with inventory parts in stock.'],steps=d['steps'][:2],expected=copy.deepcopy(d['expected'][:2]),changed='Taken out of the Vendor Bill Export test: it can be run on any site.')
v['steps'][1]='Set "As of" to today, with "All categories" and "All vendors".'; NEW.append(v)
d.update(title='The Vendor Bill export file keeps its columns after release',steps=d['steps'][2:],expected=d['expected'][2:],changed='Now only the Vendor Bill export. Inventory Value has a test of its own that needs no staging.'); d['steps'][0]='Click "Export Reports" in the left menu of Reports (top menu "Reports").'
for n,x in enumerate(d['expected'],1): x['step']=n
# vendor payment: the button names our other tests use
d=G['PR-INV-060']; i=d['steps'].index('Start a vendor payment for PR-INV-60-1.')
d['steps'][i:i+1]=['Tick PR-INV-60-1.','Click "New payment".']; d['expected'][i:i+1]=[{'step':0,'results':['PR-INV-60-1 is ticked.']},{'step':0,'results':['The payment window opens with PR-INV-60-1 at $100.00.']}]
j=d['steps'].index('Save the payment.'); d['steps'][j]='Click "Make payment".'; d['expected'][j]['results']=['The payment is recorded with no error message.']
for n,x in enumerate(d['expected'],1): x['step']=n
c=copy.deepcopy(d); s=json.dumps(c,ensure_ascii=False)
s=s.replace('PR-INV-60','PR-N9-4-01').replace('PR-INV-060','PR-N9-4-01').replace('QuickBooks US','QuickBooks Canada').replace('a US location','a Canadian location').replace('$100.00 invoice − $100.00 credit','$105.00 invoice − $105.00 credit').replace('$100.00','$105.00')
c=json.loads(s); c.update(key='PR-N9-4-01',tms_id=None,tail='',changed='Canada twin of the US test.',covers=[],keep_after_all=[])
c['preconditions']=[p.replace('with no default tax','with 5% tax').replace('for $105.00, unpaid','for $105.00 ($100.00 + $5.00 tax), unpaid').replace('for $105.00, sent to','for $105.00 ($100.00 + $5.00 tax), sent to') for p in c['preconditions']]; NEW.append(c)
# the last quoter: its own staging test on a record made before the deployment
NEW.append({'key':'PR-N9-8-02','tms_id':None,'title':'On staging, a quoted part at release takes the user who quoted it','folder':'To be Run On Staging','refs':'SV-13715 (S1-R22)','automation':B[K[10006701]]['automation'],'changed':'Nobody checked the last quoter yet.','pictures_add':[],
 'preconditions':['Use staging.',"Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.",'Every record below is at your active location.','QUOTED-RECORD','Start on the Parts page (top menu "Parts").'],
 'steps':['Click "Tasks" under "Supply Chain" in the Parts left navigation.','Click the tab that lists the part.','Click the "Assignee" chip.','Tick "PR-S1-133 Quoter".','Type "PR-S1-133" in Search.'],
 'expected':[{'step':1,'results':['Tasks opens on the "Requested" tab.']},{'step':2,'results':['The tab opens.']},{'step':3,'results':['The menu opens.']},{'step':4,'results':['The chip reads "Assignee: PR-S1-133 Quoter".']},{'step':5,'results':['The "PR-S1-133 Quoted" group is listed.']}]})
# Rule 141: dates are judged at midday, in the location's own time zone
MID="Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen."
for k in ('PR-S11-23','PR-S13-17','PR-S13-59','PR-S13-71','PR-S13-101'): grab(k)['preconditions'].insert(1,MID)
for x in G['PR-S1-145']['expected']: x['results']=[r.replace('The hose still shows as two parts','The hose shows as two parts again') for r in x['results']]
