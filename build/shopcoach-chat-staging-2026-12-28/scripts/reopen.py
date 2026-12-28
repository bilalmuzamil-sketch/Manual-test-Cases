import sys; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
from concurrent.futures import ThreadPoolExecutor
W=json.load(open('/tmp/coach/wo.json'))['wo']
def one(k):
    i=W[k]['id']
    try:
        c,j=api('GET','/api/work-orders/lines/'+i); L=[]
        def w(z):
            if isinstance(z,list): [w(y) for y in z]
            elif isinstance(z,dict):
                if 'line_name' in z and 'line_id' in z: L.append(z)
                [w(y) for y in z.values()]
        w(j); c2,t=api('GET',f'/api/shopcoach/work-orders/{i}/thread'); return k,L,t if c2==200 else None
    except Exception as e: return k,None,str(e)[:100]
R=[]
with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,range(len(W))))
import pickle; pickle.dump(R,open('/tmp/coach/reopen.pkl','wb')); print(len(R),sum(1 for r in R if r[1] is None),sum(len(r[1] or []) for r in R),'threads',sum(1 for r in R if r[2]))
