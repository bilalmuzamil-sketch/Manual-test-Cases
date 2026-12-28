"""EIGHTH-LIST.json -> CHANGE-LIST.md for the QA lead."""
import json,collections,re
S=json.load(open('EIGHTH-LIST.json'))['cases']; U=[c for c in S if c['action']=='update']; N=[c for c in S if c['action']=='create']
T={'R98':'Ordering a part after its job is invoiced','R99':"Adding another job's part from a PO placed by phone",'R101':'Which PO a new part goes on when a job has several','R102':'Add Part and Receive on a PO that reads Fulfilled','R103':'Undoing one of two orders from the same vendor','R106':'Clicking Order with a change that is not saved','R112':'A smaller quantity saved on Tasks, then Order from the work order','R117':'Changing the vendor of a part that has partly arrived','t13':'The question when a New PO is saved without a vendor','Q156':'Jobs with two POs',
'R100':'A late part for a paid or closed vendor invoice','R109':'Typing an alternate part number','R113':'A duplicate-number hold that clears by itself','R114':"Another location's vendor invoice numbers",'R115':'','R116':'','t12':'','t14':'','Q153':'','Q154':'',
'R96':'A lower price on a vendor invoice','R97':"A cost corrected after the job is invoiced",'R104':'What Create Return and Create Credit fill in','R105':'Tax on a credit','R107':'A vendor invoice with an additional invoice','R108':'A second correction on a paid vendor invoice','R110':'Lowering Qty Received below what was sent back','R111':'Fixed Line Total shares after invoicing','R118':'A credit that cannot be sent to Accounting Hub','t15':'The blue message for a tax-only change','Q155':'Report rows with a known and a missing cost'}
def pt(c):
    p=c['points']; p=p if isinstance(p,list) else [p]; return re.match(r'(R\d+|t\d+|Q\d+|C\d+)',str(p[0]))[1]
g=collections.OrderedDict()
for c in N: g.setdefault(pt(c),[]).append(c)
import sys
if '--points' in sys.argv:
    for k,v in g.items(): print(k,len(v),T.get(k),'|',v[0]['title'],'|',v[-1]['title'])
    sys.exit()
T.update(json.load(open('topics.json')))
o=['# PO and Receiving: changes from Ammar\'s 31 answers (28 December, 21:17 UTC) and his PRD comment (22:05 UTC)','',f'Nothing here is in TMS yet. In total: **{len(U)} tests to change, {len(N)} new, none removed**. Links open the test as it is today, and the title shown is the one it would have after the change.','',f'## Tests to change ({len(U)})','']
w=collections.OrderedDict()
for c in U: w.setdefault(c['why'].strip(),[]).append(c)
for k,v in w.items():
    o+=[f'**{k}**','']+[f"- [{c['title']}](https://tms.shopview.com/cases/{c['tms_id']})" for c in v]+['']
o+=[f'## New tests ({len(N)})','']
for k,v in g.items():
    o+=[f'### {T[k]} ({len(v)})','']+['- '+c['title']+(' *(needs an API tool, not part of the test run)*' if c['held'] else '')+(' *(needs a developer to break the Accounting Hub connection)*' if k=='R118' else '')+(' *(needs a work order prepared by engineering on staging before the release there)*' if c['key']=='PR-F8-1-10' else '') for c in v]+['']
open('CHANGE-LIST.md','w').write('\n'.join(o)); print(len(U),len(N),len(w),len(g))
