"""Read-only: every live PO and Receiving case into live.json (resumable)."""
import sys,json,os,threading
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); L=threading.local()
def T():
    if not hasattr(L,'t'): L.t=TMS()
    return L.t
if not os.path.exists(D+'/ids.json'):
    secs=range(10000235,10000258)
    with ThreadPoolExecutor(8) as p: r=list(p.map(lambda s:T().cases(1,section_id=s),secs))
    json.dump({c['id']:c['section_id'] for cs in r for c in cs if c['section_id'] in secs},open(D+'/ids.json','w'))
ids=json.load(open(D+'/ids.json')); F=D+'/live.json'
have=json.load(open(F)) if os.path.exists(F) else {}
todo=[i for i in ids if i not in have][:int(sys.argv[1])]
def g(i):
    d=T().case(int(i)); return i,d.get('data',d)
with ThreadPoolExecutor(8) as p: have.update(p.map(g,todo))
json.dump(have,open(F,'w')); print(len(ids),len(have))
