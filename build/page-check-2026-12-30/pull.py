import sys,json,re,html; sys.path.insert(0,'build/testing-tools'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as X
t=TMS(log_path='/tmp/pull.jsonl'); un=lambda r:r.get('data',r)
I=t.get_all('/runs/90/items'); 
with X(12) as e: C=list(e.map(lambda i:un(t.case(i['case_id'])),I))
json.dump(I,open('/tmp/tp-items.json','w')); json.dump(C,open('/tmp/tp-cases.json','w'))
print(len(I),len(C)); print(json.dumps(C[0])[:1500]); print(I[0])
