"""Read-only: for every test with a result, does today's text differ from the text of the version it was run on?"""
import sys,json,re,html,threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
loc=threading.local()
def T():
    if not hasattr(loc,'t'): loc.t=TMS()
    return loc.t
P=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s or ''))).strip()
F=('title','preconditions','steps','expected')
its=T().get_all('/runs/90/items')
def ver(c,n):
    import time
    for k in range(6):
        code,v=T().call('GET','/cases/%d/versions/%d'%(c,n))
        if code==200 and v: return v.get('data',v)
        time.sleep(1+k)
    raise SystemExit('no version %s %s %s'%(c,n,code))
def one(i):
    c=T().case(i['case_id']); c=c.get('data',c); r={'id':c['id'],'title':c['title'],'status':i['current_status'],'result_at':(i['latest_result'] or {}).get('created_at'),'marker':(re.search('AUTOMATION:.*',P(c['expected'])) or [''])[0],'pre':P(c['preconditions'])[:600],'deleted':bool(c['deleted_at'])}
    if i['latest_result'] and not c['deleted_at']:
        vs=[v for v in T().versions(c['id']) if v['created_at']<=r['result_at']]
        n=max([v['version_no'] for v in vs] or [i['version_no']]); r['run_on']=n; r['now']=c['version_no']; r['pinned']=i['version_no']
        if n!=c['version_no']:
            v=ver(c['id'],n); r['diff']={f:[P(v[f]),P(c[f])] for f in F if P(v[f])!=P(c[f])}
    return r
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,its))
json.dump(R,open('version-compare.json','w'),ensure_ascii=False)
import collections
print(len(R),collections.Counter(type(r.get('diff')).__name__ for r in R),collections.Counter(tuple(r['diff']) for r in R if isinstance(r.get('diff'),dict)))
