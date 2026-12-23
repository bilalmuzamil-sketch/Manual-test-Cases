import sys,json,threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
loc=threading.local()
def T():
    if not hasattr(loc,'t'): loc.t=TMS()
    return loc.t
items=T().get_all('/runs/70/items'); ids=sorted({i['case_id'] for i in items})
def g(i):
    d=T().case(i); return d.get('data',d)
with ThreadPoolExecutor(8) as ex: cs=list(ex.map(g,ids))
json.dump({'items':items,'cases':cs},open(sys.argv[1],'w'))
from collections import Counter
print(len(items),'items',len(cs),'cases',Counter(i['current_status'] for i in items), 'max updated',max(c['updated_at'] for c in cs))
