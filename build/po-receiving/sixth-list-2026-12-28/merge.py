"""Joins the three groups' drafts, my corrections and the older tests they touch into SIXTH-LIST.json. Nothing goes to TMS before the QA lead's yes."""
import json,re,os,sys,copy,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A={d['key']:dict(d,action='update') for d in json.load(open('../drafts/ALL-DRAFTS-2026-12-21.json')) if not d.get('remove')}
F=json.load(open('../fifth-list-2026-12-28/FIFTH-LIST.json'))
for c in F['cases']: A[c['key']]=dict(c,action='update')
for r in F['remove']: A.pop(r['key'],None)
M=json.load(open('../TMS-ID-MAP.json')); live=json.load(open('live-cases.json')); bad=[]
C={}
for g in '1234':
    for d in json.load(open(f'out/DRAFTS-{g}.json')):
        if d['key'] in C: bad.append((d['key'],'in two groups'))
        if (d['action']=='create')==(d['key'] in A): bad.append((d['key'],'create/update against the live list'))
        C[d['key']]=dict(d,group=g)
d4=C.pop('PR-F6-4-37'); d=C['PR-F6-3-47'] # one test for the list and the page
d['title']='After Mark as Exported a vendor invoice shows no QB Unexported or Posted'
d['steps'].append('Open vendor invoice "PR-F6-3-47-INV".'); d['expected'].append({'step':6,'results':['The page also shows no "QB Unexported", no reason and no "Retry".','Its status reads Unpaid, with no "Posted" beside it.']})
def old(k): # a live test that joins the list as an update
    if k not in C: C[k]=dict(copy.deepcopy(A[k]),action='update',group='mine')
    return C[k]
def steps(d,rows): d['steps']=[s for s,_ in rows]; d['expected']=[{'step':i+1,'results':r} for i,(_,r) in enumerate(rows)]
def export(name,res): return [('Click "Export Reports" in the left menu.',['The "Export Report" window opens.']),('Choose "%s" in "Report Name".'%name,['"Report Name" shows "%s".'%name]),('Choose "Today" in "Date range".',['"Date range" shows "Today".']),('Click "Export".',['A file downloads.']),('Open the downloaded file.',res)]
R=('Click "Reports" in the top menu.',['The Reports page opens.'])
steps(C['PR-F6-3-63'],[R]+export('Vendor Credit Memo',['"PR-F6-3-63-INV-C1" from "PR-F6-3-63 Vendor" is listed for $10.00, once.'])+export('Vendor Bill',['"PR-F6-3-63-INV-C1" is not listed there.']))
steps(C['PR-F6-3-64'],[R]+export('Vendor Bill',['"PR-F6-3-64-INV-A1" from "PR-F6-3-64 Vendor" is listed for $10.00, once, as its own vendor invoice.']))
MID="Run this test around midday (between 10:00 and 14:00) at the location's local time, with the computer's time zone set to the location's time zone, so today's date is the same day on every screen."
for k in ('PR-F6-2-03','PR-F6-3-63','PR-F6-3-64'): C[k]['preconditions'].insert(2,MID)
# Today a work order has one PO only: even after full receipt the next part reopens the same PO (staging, 28 Dec 2026). So the record for PR-F6-1-31 cannot be made.
d=C['PR-F6-1-31']; d['preconditions'][-1]='Before the feature is deployed to staging, have a work order for customer "PR-F6-1-31 Customer" with one approved line and two POs for "PR-F6-1-31 Vendor": an older PO with "PR-F6-1-31 Belt" (quantity 1, cost $30.00), received in full, and a newer PO with "PR-F6-1-31 Filter" (quantity 1, cost $20.00), ordered after that and not received. Note the work order number and both PO numbers.'
assert 'breadcrumb' in d['steps'][10] and 'older noted PO' in d['steps'][11]
d['steps'][10]='Type the older noted PO number in the global search box at the top of the page.'; d['expected'][10]['results']=['The search results list the older noted PO.']
d['steps'][11]='Click the PO in the search results.'
WHERE='The Vendor Bill Export is the "Vendor Bill" file: Reports, then "Export Reports" in the left menu, then "Vendor Bill" in "Report Name".'
NOW='AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026'
for k in ('PR-S13-59','PR-S13-71','PR-S13-72','PR-S13-73','PR-INV-049-3','PR-INV-057','PR-INV-063','PR-INV-063-2','PR-F5-4-28'):
    d=old(k); d['preconditions']=d['preconditions']+[WHERE]; d['why']='says where the Vendor Bill Export is'
for k,d in A.items(): # Continue Receiving saves with "Save to Saved Invoice (N)" (S6-R38)
    s=' '.join(d['steps'])
    if 'Continue Receiving' in s and re.search(r'Click "Receive Parts \(',s): print('CONTINUE RECEIVING?',k,[x for x in d['steps'] if 'Continue Receiving' in x or 'Receive Parts (' in x])
old('PR-S13-72')['title']='Without Reports access, the Vendor Bill Export cannot be opened'
d=old('PR-TP-D-10'); d['steps']=[s.replace('"Receive Parts (1)"','"Save to Saved Invoice (1)"') for s in d['steps']]; d['why']='button name S6-R38'
for k in ('PR-S1-86','PR-S1-136','PR-A2-18','PR-F5-1-13','PR-D-27'):
    d=old(k); d['automation']="AUTOMATION: HOLD - waiting for SV-14295, not built yet: a part's description decides if it is Requested or Quoted"; d['why']='SV-14295'
for k,d in C.items():
    if d['action']=='update':
        d['tms_id']=int(M[k]); o=A[k]
        if str(d['tms_id']) not in live: bad.append((k,'not a live test'))
        if all(d[f]==o[f] for f in ('title','preconditions','steps','expected','automation','refs')): bad.append((k,'same as live'))
        if d.get('group')=='mine' and 'HOLD' not in d['automation'] and d['automation'].startswith('AUTOMATION: Not available'): d['automation']=NOW
    d['held']='HOLD' in d['automation']
L=list(C.values()); n=collections.Counter(d['action'] for d in L)
# reference titles of everything live, for the duplicate check
W=lambda c:set(re.findall(r'[a-z$0-9.]{4,}',' '.join([c['title']]+c['preconditions'][1:]+c['steps']+[r for x in c['expected'] for r in x['results']]).replace(c['key'],'').lower()))
B={**A,**C}; ws={k:W(d) for k,d in B.items()}; out=[]
for c in L:
    if c['action']=='create':
        for k,w in ws.items():
            if k!=c['key'] and (k<c['key'] or C.get(k,{}).get('action')!='create'):
                j=len(ws[c['key']]&w)/max(1,len(ws[c['key']]|w))
                if j>.62: out.append((round(j,2),c['key'],c['title'],k,B[k]['title']))
out.sort(reverse=True); json.dump(out,open('LOOKALIKES.json','w'),ensure_ascii=False,indent=1)
json.dump({'cases':L,'remove':[]},open('SIXTH-LIST.json','w'),ensure_ascii=False,indent=1)
print(dict(n),'held',sum(d['held'] for d in L),'new held',sum(d['held'] for d in L if d['action']=='create'),'| released',sum('HOLD' in A[d['key']]['automation'] and not d['held'] for d in L if d['action']=='update'),'| look-alikes',len(out)); [print(*x,sep=' | ') for x in out]
print('problems',bad); sys.exit(bool(bad))
