"""Prove what changed between the two photographs (Rule 142), then take the removed tests' empty entries out of run 99 (--apply)."""
import json,sys,collections
sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-attach.jsonl'); b=json.load(open('results-before.json')); a=json.load(open('results-after.json')); R=set(json.load(open('result.json'))['removed'])
cid=lambda i:i.get('case_id') or i.get('case')
gone=[k for k in b['items'] if k not in a['items']]; new=[k for k in a['items'] if k not in b['items']]
print('gone',len(gone),'not a removed test',[k for k in gone if cid(b['items'][k]) not in R],'with a result',[k for k in gone if b['items'][k].get('result_ids') or b['items'][k].get('results')])
print('new',collections.Counter(a['items'][k]['run'] for k in new)); d=collections.Counter()
for k in b['items']:
    if k in a['items']:
        for f in b['items'][k]:
            if b['items'][k][f]!=a['items'][k].get(f): d[(b['items'][k]['run'],f)]+=1
print('changed on the rest',dict(d)); print({f:v for f,v in list(b['items'].values())[0].items()})
it=t.get_all('/runs/99/items'); x=[i for i in it if i['case_id'] in R]; bad=[i['case_id'] for i in x if i.get('latest_result') or i.get('assigned_to') or i.get('comment')]
print('run 99',len(it),'removed tests still in it',len(x),'with result or assignee',bad); print(x[0])
if '--apply' in sys.argv and not bad:
    ids=[i['case_id'] for i in x]; assert set(ids)<=R; print(t.call('DELETE','/runs/99/items',{'case_ids':ids})[0]); it=t.get_all('/runs/99/items'); print('run 99 now',len(it),'left over',[i['case_id'] for i in it if i['case_id'] in R])
