import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from concurrent.futures import ThreadPoolExecutor
from tms_client import TMS
import threading; L=threading.local()
def g(i):
    if not hasattr(L,'t'): L.t=TMS()
    d=L.t.case(i); return d.get('data',d)
it=TMS().get_all('/runs/70/items')
with ThreadPoolExecutor(8) as ex: c=list(ex.map(g,[i['case_id'] for i in it]))
json.dump({'items':it,'cases':c},open('/home/user/Manual-test-Cases/build/founder-mode/ship-to/answers-50-51-2026-12-23/tms-live.json','w'),ensure_ascii=False); print(len(it),len(c))
