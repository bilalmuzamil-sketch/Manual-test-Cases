#!/usr/bin/env python3
"""PO and Receiving: write CHANGE-LIST.json and SEED-MANIFEST.json for the 7 staging tests (25 Dec 2026). Reads TMS only."""
import json,sys,html,glob,os
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W=sys.argv[1]; st=json.load(open(W+'/state.json')); sh=json.load(open(W+'/shots.json'))
caps={'PR-S15-S06/01-part-sale-authorized.png':'Part sale P2-3107 authorized, with the PR-S15-S06 Filter not ordered','PR-TP-D-05/01-work-order-parts.png':'Work order S2-49074, Parts tab: PR-TP-D-05-A, quantity 3, not ordered','PR-TP-D-06/01-work-order-parts.png':'Work order S2-49075, Parts tab: one Requested and one Quoted part','PR-TP-D-07/01-work-order-parts.png':'Work order S2-49076, Parts tab: PR-TP-D-07-A with no vendor, not ordered','PR-TP-D-08/01-po-detail.png':'The PO of work order S2-49077 after 1 of 4 hoses was received','PR-A2-27/01-work-order-parts.png':'Work order S2-49078, Parts tab, after 1 of the 2 filters was returned','PR-A2-27/02-returns.png':'Parts, Returns: the returned PR-A2-27 Filter on vendor invoice PR-A2-27-INV','PR-TP-D-11/01-parts-left-navigation.png':'Parts with its left navigation (step 1)','PR-TP-D-11/02-purchase-orders.png':'Purchase Orders list (step 2)','PR-TP-D-11/03-po-detail.png':'PO I2-1726 (step 3)','PR-TP-D-11/04-vendor-invoices.png':'Vendor Invoices list (step 4)'}
assert sorted(caps)==sorted(glob.glob('*/*.png'))
wo=lambda k,n:[(f'a work order was made for customer "{k} Customer"',f'work order {n} was made for customer "{k} Customer"')]
E=[('PR-S15-S06',10007420,[]),*[(f'PR-TP-D-0{i}',10007991+i,wo(f'PR-TP-D-0{i}',f'S2-4907{i-1}')) for i in (5,6,7,8)],
('PR-TP-D-11',10008002,[("Sign in as a user whose role has",'Sign in as "PR-TP-D-11 Tester", whose role has'),('Have an inventory PO for "PR-TP-D-11 Vendor"','Have inventory PO I2-1726 for "PR-TP-D-11 Vendor"')]),
('PR-A2-27',10008040,[('was made for 2 "PR-A2-27 Filter" at $20.00, unpaid, and 1 of the 2 was returned to the vendor.','was made for 2 "PR-A2-27 Filter" at $20.00 on work order S2-49078, unpaid. After that, 1 of the 2 was returned from the work order. It is listed under Parts → Returns, and no credit was received for it.')])]
t=TMS(); out=[]
for k,c,r in E:
    g=t.case(c); g=g.get('data',g); p=html.unescape(g['preconditions']); ok=[p.count(a) for a,_ in r]; assert all(n==1 for n in ok),(k,ok)
    out.append(dict(key=k,case='C%d'%c,title=g['title'],version_no=g['version_no'],replace=[{'old':a,'new':b} for a,b in r],pictures=[{'file':f,'caption':v} for f,v in caps.items() if f.startswith(k+'/')],note='Replaces the 21 Dec picture that showed the part sale as an estimate' if k=='PR-S15-S06' else '')); print(k,g['title'][:60],ok,[b for _,b in r][:1])
json.dump(out,open('CHANGE-LIST.json','w'),ensure_ascii=False,indent=1)
pics={k:[{**x,'what':caps[x['file']]} for x in v if x.get('file') in caps] for k,v in sh.items()}
json.dump(dict(_about='Staging records for 7 PO and Receiving tests in "To be Run On Staging", made 25 Dec 2026 before the feature reached staging (v26.52.3-1bd91f7; /parts/tasks gives the not-found page). Staging Heavy Duty - 9919, America/Edmonton. Require Ordering Parts was on; no setting was changed.',records=st,pictures=pics),open('SEED-MANIFEST.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in pics.items()})
