"""QA lead, 25 Dec 2026: "Close the test runs of the milestones which yuo have closed". usage: snap <out> | close"""
import sys,json,os,threading,collections
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../testing-tools'); from tms_client import TMS
loc=threading.local()
def T():
    if not hasattr(loc,'t'): loc.t=TMS()
    return loc.t
runs=sorted([r for r in T().get_all('/projects/1/runs') if r.get('milestone_id') in (5,10000000)],key=lambda r:r['id'])
if sys.argv[1]=='snap':
    with ThreadPoolExecutor(4) as ex: I=dict(zip([r['id'] for r in runs],ex.map(lambda r:T().get_all('/runs/%d/items'%r['id']),runs)))
    json.dump({'runs':runs,'items':I},open(sys.argv[2],'w'))
    for r in runs:
        it=I[r['id']]; print(r['id'],r['name'][:60],'closed' if r['is_closed'] else 'open',len(it),dict(collections.Counter(x.get('status') or x.get('status_id') for x in it)),'last touched',max((x.get('updated_at') or '' for x in it),default=''))
    print('item keys',list(it[0]))
else:
    t=TMS(log_path=H+'/ops-runs.jsonl')
    for r in runs:
        if r['is_closed']: print(r['id'],'already closed'); continue
        c,x=t.call('POST','/runs/%d/close'%r['id'],None); print(r['id'],r['name'][:60],c, '' if c<300 else x)
        if c>=300: sys.exit(1)
