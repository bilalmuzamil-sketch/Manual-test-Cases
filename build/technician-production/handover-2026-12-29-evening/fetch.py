"""Read only: every live test of the suite with its versions and all its results (all runs)."""
import sys,json,threading,os; sys.path.insert(0,'../../testing-tools'); from tms_client import TMS; from concurrent.futures import ThreadPoolExecutor as X
O='/tmp/claude-0/s/009377708766/scratchpad/verif.json'; l=threading.local(); D=json.load(open(O)) if os.path.exists(O) else {}
def T():
    if not hasattr(l,'t'): l.t=TMS(log_path='/tmp/claude-0/s/009377708766/scratchpad/ops-r.jsonl')
    return l.t
secs=[*range(10000216,10000230),10000232,10000263,10000264,10000266,10000267]
with X(8) as ex: I=[c['id'] for r in ex.map(lambda s:T().get_all('/projects/1/cases',{'section_id':s}),secs) for c in r]
def g(i):
    x=T().case(i); return str(i),dict(case=x.get('data',x),versions=T().get_all(f'/cases/{i}/versions'),results=(lambda z:z.get('data',z) if isinstance(z,dict) else z)(T().call('GET',f'/cases/{i}/results')[1]))
todo=[i for i in I if str(i) not in D]
import time; t0=time.time()
with X(12) as ex:
    for n in range(0,len(todo),60):
        if time.time()-t0>40: break
        D.update(ex.map(g,todo[n:n+60]))
json.dump(D,open(O,'w')); print(len(I),len(D)); k=next(iter(D)); print(D[k]['results'][:1])
