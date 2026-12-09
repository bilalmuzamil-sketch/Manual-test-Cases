import sys,json
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-write-2026-12-09.jsonl'); RUN=62
items=t.get_all(f'/runs/{RUN}/items'); mis=[]
for i in items:
    c=t.case(i['case_id']); c=c.get('data',c)
    if i.get('section_id')!=c['section_id']: mis.append((i['case_id'],i.get('section_id'),i.get('section_name'),c['section_id']))
print('run',RUN,len(items),'items; folder mismatches:',len(mis)); [print(' ',m) for m in mis[:20]]
json.dump(mis,open(f'run{RUN}-folder-mismatch.json','w'),indent=1)
