"""Ship To run 70 (QA lead 9 Dec: "Yes"): add every Ship To library case missing from the run (union only), then report run items
whose folder differs from the case's library folder."""
import sys,json
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
from tms_results_snapshot import tms_folder_cases
t=TMS(log_path='ops-write-2026-12-09.jsonl'); RUN=70
lib=tms_folder_cases(t,10000170); items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
add=sorted(lib-set(items)); extra=sorted(set(items)-lib); print('library',len(lib),'run',len(items),'to add',len(add),'run-only',extra)
res={'add':add}
if add:
    code,_=t.call('POST',f'/runs/{RUN}/items',{'selection':{'mode':'ids','case_ids':add}}); t.log('add_run_items',RUN,code,json.dumps(add)); res['status']=code
items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}; res['run_total']=len(items)
mis=[]
for cid,i in items.items():
    c=t.case(cid); c=c.get('data',c)
    if i.get('section_id')!=c['section_id']: mis.append((cid,i.get('section_id'),c['section_id']))
res['folder_mismatch']=mis; print('run total',len(items),'folder mismatches',len(mis),mis[:10])
json.dump(res,open('fix-result.json','w'),indent=1)
