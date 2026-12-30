import sys,json; sys.path.insert(0,'../../testing-tools'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as X
t=TMS(log_path='ops-write.jsonl'); un=lambda r:r.get('data',r)
M={int(k):v for k,v in json.load(open('MOVE-PLAN.json')).items()}
for s in (10000216,10000217,10000218,10000232,10000267): d=un(t.call('GET','/sections/%d'%s)[1]); print({k:d.get(k) for k in('id','name','position','parent_id','description')})
print(un(t.call('GET','/runs/90')[1])['description']); print({k:v for k,v in un(t.call('GET','/runs/90')[1]).items() if k!='description'})
L=t.get_all('/projects/1/cases',{'section_id':10000267}); print('in hold',len(L),'not in plan',[c['id'] for c in L if c['id'] not in M],'plan not there',set(M)-{c['id'] for c in L})
I={i['case_id']:i for i in t.get_all('/runs/90/items')}; print('run',len(I),'plan in run',sum(k in I for k in M))
with X(8) as e: C=list(e.map(lambda i:un(t.case(i)),M))
import collections; print(collections.Counter((c['section_id'],c['updated_by'],c['updated_at'][:16],bool(c['deleted_at'])) for c in C))
