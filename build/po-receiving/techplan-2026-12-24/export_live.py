"""Read-only: every live PO and Receiving case from TMS into live-cases.json"""
import sys,json,html,re
sys.path.insert(0,'../testing-tools')
from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
t=TMS()
secs={s for s in range(10000234,10000258)}
import inspect
cs=[c for s in secs for c in t.cases(1,section_id=s)]
cs={c['id']:c for c in cs if c.get('section_id') in secs}
print(len(cs), list(next(iter(cs.values())).keys()))
def g(i):
    d=TMS().case(i); return i,d.get('data',d)
with ThreadPoolExecutor(12) as p: full=dict(p.map(g,cs))
json.dump(full,open('techplan-2026-12-24/live-cases.json','w'))
x=next(iter(full.values())); print(json.dumps(x)[:3000])
