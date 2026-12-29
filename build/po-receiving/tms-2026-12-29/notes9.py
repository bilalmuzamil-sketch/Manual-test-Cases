"""Currency note on the PO and Receiving folder and the description of run 99, with recounted numbers."""
import json,re,sys,html,collections
sys.path.insert(0,'../../testing-tools')
from tms_client import TMS
t=TMS(log_path='ops-attach.jsonl'); F=json.load(open('folders-after.json')); run={i['case_id'] for i in t.get_all('/runs/99/items')}
S=json.load(open('../tms-2026-12-21/state.json'))['folders']; S['On hold - waiting for SV-14295']=10000268
P=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s or ''))).strip(); m=collections.Counter(); hold=[]
from concurrent.futures import ThreadPoolExecutor
def rd(i): x=t.case(i); return x.get('data',x)
al=list(ThreadPoolExecutor(8).map(rd,[i for v in F.values() for i in v])); json.dump({c['id']:c for c in al},open('/tmp/claude-0/s/009377708766/scratchpad/live9.json','w'))
inv={v:k for k,v in S.items()}
for c in al:
    x=P(c['expected']); a=x[x.rfind('AUTOMATION:'):] if 'AUTOMATION:' in x else 'NONE'; a=re.sub(r'Last checked.*','',a)[:120]; m[(a,inv[c['section_id']] if inv[c['section_id']] in('To be Run On Staging','Developer or automated checks','On hold - waiting for SV-14295') else 'other',c['id'] in run)]+=1
for k,v in sorted(m.items(),key=lambda z:-z[1]): print(v,k)
print('live',len(al),'run',len(run),'live and not in run',sum(c['id'] not in run for c in al)); r=t.call('GET','/runs/99')[1]; r=r.get('data',r); print(r['description'])
imgs=set(re.findall(r'/attachments/(\d+)',' '.join(c['preconditions']+c['steps']+c['expected'] for c in al if c['id'] in (10006621,10008792,10007601,10007618)))); print({i:t.s.get(t.base+'/attachments/'+i).status_code for i in imgs})
