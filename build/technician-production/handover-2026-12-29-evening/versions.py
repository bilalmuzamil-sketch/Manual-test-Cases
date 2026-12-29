"""Read only: the text of every version from the tested one to the newest."""
import sys,json,threading,os,time; sys.path.insert(0,'../../testing-tools'); from tms_client import TMS; from concurrent.futures import ThreadPoolExecutor as X
S='/tmp/claude-0/s/009377708766/scratchpad/'; O=S+'versions.json'; l=threading.local(); D=json.load(open(O)) if os.path.exists(O) else {}
V=json.load(open(S+'verif.json')); todo=[]
for i,v in V.items():
    R=sorted(v['results'],key=lambda r:r['created_at']); lo=min(r['case_version_no'] or 1 for r in R) if R else 1; lo=lo if R else 10**6
    todo+=[(i,x['version_no']) for x in v['versions'] if x['version_no']>=lo and f"{i}/{x['version_no']}" not in D]
def g(a):
    if not hasattr(l,'t'): l.t=TMS(log_path=S+'ops-r.jsonl')
    c,x=l.t.call('GET','/cases/%s/versions/%s'%a); assert c==200,(a,c); return '%s/%s'%a,x.get('data',x)
t0=time.time()
with X(14) as ex:
    for n in range(0,len(todo),100):
        if time.time()-t0>42: break
        D.update(ex.map(g,todo[n:n+100]))
json.dump(D,open(O,'w')); print('of',len(todo),'have',len(D)); print(list(next(iter(D.values())).keys()))
