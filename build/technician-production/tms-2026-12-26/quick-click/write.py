"""FM - Sales by Technician: two quick-click tests (QA lead, 25 Dec 2026: "Yes"), created and added to run 90 (Mudassir, user 6)."""
import sys,os,json,re,html
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.abspath(H+'/../..'); sys.path[:0]=[P+'/../testing-tools',P+'/authoring']
from tms_client import TMS,case_payload
from tp_lib import render
N=json.load(open(H+'/NEW.json')); ST=P+'/tms-2026-12-14/state.json'; st=json.load(open(ST)); t=TMS(log_path=H+'/ops.jsonl')
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h or ''))).strip(); ids=[]
for d in N:
    assert d['key'] not in st['cases'],d['key']
    b=render(d); c,x=t.create_case(st['folders'][d['key'].split('-')[0]],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert c<300,(c,x)
    i=x.get('data',x)['id']; st['cases'][d['key']]=i; json.dump(st,open(ST,'w'),indent=1); ids.append(i)
    g=t.case(i); g=g.get('data',g); bad=[f for f in b if plain(g[f])!=plain(b[f])]; t.log('verify',i,200,str(bad) if bad else 'OK'); print(d['key'],i,c,bad or 'OK',d['title']); assert not bad
print('run',t.call('POST','/runs/90/items',{'selection':{'mode':'ids','case_ids':ids}})[0],t.call('POST','/runs/90/items/assign',{'case_ids':ids,'assigned_to':6})[0])
a={i['case_id']:i for i in t.get_all('/runs/90/items')}; print('run 90 now',len(a),[(i,a[i]['assigned_to']) for i in ids])
F=P+'/authoring/FINAL-DRAFTS.json'; D=json.load(open(F)); json.dump(D+N,open(F,'w'),ensure_ascii=False,indent=1)
