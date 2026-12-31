#!/usr/bin/env python3
"""PO and Receiving: twelfth list (10 new tests, nothing changed) from answers 119 and 120 and PRD comment items 156, 157.
QA lead, 31 Dec 2026: "Yes, add the 10 new PO and Receiving tests". Rules 138, 142, 161. TMS_API_KEY=dummy python3 write_twelfth.py [--apply]"""
import sys,os,json,re,html,subprocess
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; L=P+'/twelfth-list-2026-12-30'; S=json.load(open(L+'/TWELFTH-LIST.json'))['cases']; IDF=P+'/TMS-ID-MAP.json'; IDS=json.load(open(IDF))
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',L+'/gate','--sample','0'],capture_output=True,text=True); assert r.returncode==0,'gate'
t=TMS(log_path=H+'/ops-twelfth.jsonl'); e=lambda s:html.escape(s or '',quote=False); F=('title','preconditions','steps','expected','refs'); un=lambda g:g.get('data',g); plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h or ''))).strip()
def body(c): return dict(title=c['title'],refs=c['refs'],preconditions='<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>',steps='<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>',expected=''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation']))
items={i['case_id']:i for i in t.get_all('/runs/99/items')}; stop=[]; known=set(IDS.values()); seen=set()
for s in sorted({c['section_id'] for c in S}):
    q=un(t.call('GET','/sections/%d'%s)[1]); print(s,q['name'])
    for c in t.get_all('/projects/1/cases',{'section_id':s}):
        seen.add(c['title'])
        if c['id'] not in known and c['id'] not in items: print('  not ours or not in run:',c['id'],c['title'])
stop=[c['title'] for c in S if c['title'] in seen and c['key'] not in IDS]; print('titles read',len(seen),'run',len(items),'stop',stop)
if stop: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
assert os.path.exists(H+'/results-before.json')
add=[]
for c in S:
    if c['key'] not in IDS:
        b=body(c); code,x=t.create_case(c['section_id'],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert code<300,(code,str(x)[:300]); i=un(x)['id']; IDS[c['key']]=i; json.dump(IDS,open(IDF,'w'),indent=1)
        y=un(t.case(i)); m=[f for f in F if plain(y[f])!=plain(b[f])]+(['section'] if y['section_id']!=c['section_id'] else []); t.log('verify',i,code,'OK' if not m else str(m)); print(i,m or 'OK',c['title']); assert not m
    add.append(IDS[c['key']])
new=[i for i in add if i not in items]
if new: print('add to run',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':new}})[0])
af={i['case_id']:i for i in t.get_all('/runs/99/items')}; res=dict(run_before=len(items),run_after=len(af),lost=sorted(set(items)-set(af)),new=add,missing=[a for a in add if a not in af]); print(res); json.dump(res,open(H+'/result.json','w'),indent=1)
o=un(t.call('GET','/runs/99')[1])['description']; open(H+'/run-description-before.html','w').write(o); n=o
for a,b in [('brought up to date on 29 Dec 2026','brought up to date on 31 Dec 2026'),('comments up to 28 Dec 2026','comments up to 30 Dec 2026')]: assert n.count(a)==1,(a,n.count(a)); n=n.replace(a,b)
print('run description',t.call('PATCH','/runs/99',{'description':n})[0],plain(un(t.call('GET','/runs/99')[1])['description'])==plain(n))
d=un(t.call('GET','/sections/10000234')[1])['description']; n=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of 12/31/2026',d); print('note',t.update_section(10000234,description=n)[0],un(t.call('GET','/sections/10000234')[1])['description'][:60])
