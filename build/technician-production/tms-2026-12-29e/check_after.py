import json,collections,re,sys; sys.path[:0]=['../../testing-tools']; from tms_client import TMS
b=json.load(open('snap-before.json')); a=json.load(open('snap-after.json')); d=json.load(open('write-state.json')); B={v['case']:(k,v) for k,v in b['items'].items()}; A={v['case']:(k,v) for k,v in a['items'].items()}
print('gone',sorted(set(B)-set(A)),'added',len(set(A)-set(B)))
for c in set(A)&set(B):
    x,y=B[c][1],A[c][1]
    if x['results']!=y['results'] or x['status']!=y['status'] or x['assigned_to']!=y['assigned_to']: print('ENTRY CHANGED',c,x['status'],y['status'])
    if x['case_version_id']!=y['case_version_id'] and (x['results'] or c not in json.load(open('result.json'))['free']): print('PIN CHANGED',c)
ch=[c for c in set(a['cases'])&set(b['cases']) if a['cases'][c]!=b['cases'][c]]; exp=set(map(str,d['updated']+d['moved']+d['removed'])); print('case changes',len(ch),'unexpected',sorted(set(ch)-exp))
t=TMS(); F={}
for s in list(range(10000216,10000230))+[10000232,10000263,10000264,10000266,10000267]:
    for c in t.get_all('/projects/1/cases',{'section_id':s}): F[c['id']]=(s,c['title'])
from concurrent.futures import ThreadPoolExecutor as X; import threading; l=threading.local()
def g(i):
    if not hasattr(l,'t'): l.t=TMS()
    x=l.t.case(i); return i,x.get('data',x)
with X(8) as ex: G=dict(ex.map(g,F))
json.dump({str(k):v for k,v in G.items()},open('live-after.json','w'),ensure_ascii=False)
F={i:(s,re.sub('<[^>]+>','\n',G[i]['expected'] or ''),t_) for i,(s,t_) in F.items()}
W={10000267:'hold',10000232:'staging',10000266:'day before',10000264:'end',10000263:'retired'}
print(collections.Counter(v[0] for v in F.values()),len(F),'run',len(A),collections.Counter(v[1]['status'] for v in A.values()))
for i,(s,e,ti) in sorted(F.items()):
    m=re.findall(r'AUTOMATION:[^\n]*',e); m=m[-1] if m else 'none'; r=m.startswith('AUTOMATION: READY')
    if (r and s in(10000267,10000232)) or (not r and s not in(10000267,10000232)): print('CHECK',i,W.get(s,s),m[:140],'|',ti, i in A)
