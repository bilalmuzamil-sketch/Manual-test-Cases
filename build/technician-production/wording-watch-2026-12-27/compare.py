import sys,re,html,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor as X
t=TMS(); H='/home/user/Manual-test-Cases/build/technician-production/wording-watch-2026-12-27/'
p=lambda h:[x.strip() for x in html.unescape(re.sub(r'<[^>]+>','\n',h or '')).split('\n') if x.strip()]
O=json.load(open(H+'live-start.json')); its={i['case_id']:i for i in t.get_all('/runs/90/items')}
def g(c): x=t.case(c); return x.get('data',x)
ids=sorted(set(its)|set(map(int,O)))
with X(12) as e: C={c['id']:c for c in e.map(g,ids)}
json.dump(C,open(H+'live-now.json','w'),ensure_ascii=False)
print(len(its),'in run; new:',[i for i in ids if str(i) not in O]); import difflib
for i in ids:
    c=C[i]; o=O.get(str(i))
    if o and o['version_no']==c['version_no'] and o['updated_at']==c['updated_at']: continue
    print('\n###',i,c['title'],'| v',(o or {}).get('version_no'),'->',c['version_no'],c['updated_at'],'sec',c['section_id'],c['refs'],'| result',(its.get(i) or {}).get('latest_result'))
    for f in('title','preconditions','steps','expected'):
        if o:
            d=[l for l in difflib.unified_diff(p(o[f]),p(c[f]),n=0,lineterm='') if l[0] in '+-' and l[:3] not in('+++','---')]
            if d: print(f,*d,sep='\n   ')
        else: print(f,p(c[f]))
print('results',[(k,v['latest_result'].get('status')) for k,v in its.items() if v.get('latest_result')])
