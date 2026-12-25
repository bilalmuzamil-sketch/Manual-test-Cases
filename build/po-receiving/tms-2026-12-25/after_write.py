"""After the second-list write (25 Dec 2026): TMS-ID-MAP, held list, folder currency note (Rule 140), run 99 count."""
import json,sys,os,glob,re
P='/home/user/Manual-test-Cases/build/po-receiving'; sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS
S=json.load(open(P+'/tms-2026-12-25/write-all-state-2026-12-25.json'))
M=json.load(open(P+'/TMS-ID-MAP.json')); n0=len(M)
M={k:v for k,v in M.items() if v not in S['deleted']}; M.update(S['created'])
json.dump(M,open(P+'/TMS-ID-MAP.json','w'),indent=0,ensure_ascii=False)
D={d['key']:d for d in json.load(open(P+'/drafts/ALL-DRAFTS-2026-12-21.json'))}
print('map',n0,'->',len(M),'| drafts',len(D),'| drafts not in TMS',[k for k in D if k not in M][:12],'| map not in drafts',[k for k in M if k not in D][:12])
t=TMS(log_path=P+'/tms-2026-12-25/ops-after-write.jsonl')
items=t.get_all('/runs/99/items'); R={i['case_id'] for i in items}; held={k for k in M if k in D and D[k].get('held')}
print('run 99',len(R),'| held',len(held),'| held but in run',[k for k in held if M[k] in R][:5],'| not held, not in run',[k for k in M if k not in held and M[k] not in R][:20], '| in run, not ours',len(R-set(M.values())))
print('results in run',sum(1 for i in items if i.get('latest_result')))
sec=t.ok('GET','/sections/10000234'); sec=sec.get('data',sec); print('note was:',sec.get('description'))
note=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of 12/25/2026',sec['description']); 
if note!=sec['description']: print('note', t.call('PATCH','/sections/10000234',{'description':note})[0]); 
s2=t.ok('GET','/sections/10000234'); print('note now:',s2.get('data',s2).get('description'))
Q={q['n']:q for q in (json.load(open(f)) for f in glob.glob(P+'/questions-2026-12-21/seed/q*.json'))}
hk={}
for n,q in Q.items():
    for k in q['held_cases']: hk.setdefault(k,[]).append(n)
A={a['question'] for a in (lambda x: x if isinstance(x,list) else x.get('answers',x))(json.load(open(P+'/sources/PO-ANSWERS-question-page-2026-12-24.json')))}
print('answered',len(A),'open',len(set(Q)-A)); 
print('held without open question',sorted((k,D[k]['automation'][:140],hk.get(k)) for k in held if not [n for n in hk.get(k,[]) if n not in A]))
print('named by an open question but not held',[(k,n) for k,v in hk.items() for n in v if n not in A and k not in held])
json.dump({'held':sorted(held),'open':sorted(set(Q)-A)},open(P+'/tms-2026-12-25/held-after.json','w'))
