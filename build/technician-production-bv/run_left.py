"""Run 90, live: what is ready and has no result on its newest text, and what is ready, passed and changed since. Reads only."""
import sys,re,collections; sys.path.insert(0,'build/bill-to-bv/tms'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as P
t=TMS(); I={x['case_id']:x for x in t.get_all('/runs/90/items',{})}
with P(8) as p: C=dict(zip(I,p.map(t.case,I)))
def sh(L):
    L=sorted(L); r=[]; k=0
    while k<len(L):
        j=k
        while j+1<len(L) and L[j+1]==L[j]+1: j+=1
        r.append(f'C{L[k]}' if j==k else f'C{L[k]}, C{L[j]}' if j==k+1 else f'C{L[k]} to C{L[j]}'); k=j+1
    return ', '.join(r)
live=[i for i in C if not C[i]['deleted_at']]; ready=[i for i in live if C[i]['expected'].rstrip().endswith('AUTOMATION: READY</p>')]
print('entries',len(I),'live',len(live),'ready',len(ready),'ready on newest text in run',sum(bool(I[i]['is_latest_version']) for i in ready))
end=collections.defaultdict(list)
for i in live:
    if i not in ready: end[re.sub(r'<[^>]+>|\s+',' ',C[i]['expected'])[-95:].split('AUTOMATION')[-1][:80]].append(i)
for k,v in end.items(): print('NOT READY',len(v),k,sh(v)[:200])
nol=[i for i in ready if 'Last checked against' not in C[i]['expected']]; print('READY WITHOUT CHECK LINE',len(nol),sh(nol))
by=collections.defaultdict(list)
for i in ready: by[I[i]['current_status']].append(i)
for k,v in sorted(by.items(),key=lambda x:str(x[0])): print('STATUS',k,len(v),sh(v) if len(v)<130 else '')
