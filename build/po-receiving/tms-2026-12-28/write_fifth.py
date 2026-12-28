#!/usr/bin/env python3
"""PO and Receiving: fifth list (290 changed, 192 new, 7 removed) from the PRD comment of 27 Dec 2026, the PRD Review page and the question page.
QA lead, 28 Dec 2026: "Yes, source verify and update the test cases based on the PRD changes/answers in the comments and in the PRD review sheet and in the QUestions sheet."
Only the first list of Preconditions is replaced: pictures and "Before files" stay. Folder, priority and type of a live test stay. Rule 138: gate first.
Rule 142 / 161: refuses a test edited by someone else, at another version than the photograph, automated or holding a result.
LATER = PR-F5-1-51: its staging record may be impossible, then the test is skipped (PO); written with --later.   TMS_API_KEY=dummy python3 write_fifth.py [--apply] [--later]"""
import sys,os,json,re,html,subprocess,threading
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; LATER={'PR-F5-1-51'}; L=P+'/fifth-list-2026-12-28'
S=json.load(open(L+'/FIFTH-LIST.json')); B=json.load(open(H+'/results-before.json')); IDF=P+'/TMS-ID-MAP.json'; IDS=json.load(open(IDF))
pick=(lambda k:k in LATER) if '--later' in sys.argv else (lambda k:k not in LATER)
FOLD=json.load(open(P+'/tms-2026-12-21/state.json'))['folders']; ST=H+'/state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'done':[],'created':{},'removed':[]}
save=lambda:json.dump(st,open(ST,'w'),indent=1); e=lambda s:html.escape(s or '',quote=False); F=('title','preconditions','steps','expected','refs'); lock=threading.Lock()
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
r=subprocess.run([sys.executable,L+'/gate.py'],capture_output=True,text=True,cwd=L); assert r.returncode==0 and 'readiness exit 0' in r.stdout and '0 format problems' in r.stdout,'gate'
loc=threading.local(); t=TMS(log_path=H+'/ops-fifth.jsonl')
def T():
    if not hasattr(loc,'t'): loc.t=TMS(log_path=H+'/ops-fifth.jsonl')
    return loc.t
items={i['case_id']:i for i in t.get_all('/runs/99/items')}
U=[c for c in S['cases'] if c['action']=='update' and pick(c['key'])]; N=[c for c in S['cases'] if c['action']=='create' and pick(c['key'])]; R=[] if '--later' in sys.argv else [dict(key=x['key'],tms_id=IDS[x['key']]) for x in S['remove']]
def pre(c): return '<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>'
def rest(c): return {'title':c['title'],'steps':'<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>','refs':c['refs'],
  'expected':''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation'])}
def rd(i): g=T().case(i); return i,g.get('data',g)
todo=[c['tms_id'] for c in U+R if c['tms_id'] not in st['done']+st['removed']]
live=dict(ThreadPoolExecutor(12).map(rd,todo)); body={}; stop=[]
for c in U+R:
    i=c['tms_id']
    if i not in live: continue
    g=live[i]
    if g['updated_by']!=4 or g['version_no']!=B['case_state'][str(i)]['version_no'] or g['deleted_at'] or g['automation_status']==3: stop.append((i,'edited, automated or deleted'))
    if (items.get(i) or {}).get('latest_result') or any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((i,'has a result'))
    if IDS.get(c['key'])!=i: stop.append((i,'id map'))
    if c.get('action'):
        m=re.match(r'(?s)\s*<ul>.*?</ul>',g['preconditions'] or '')
        if not m: stop.append((i,'preconditions do not start with a list')); continue
        body[i]=dict(rest(c),preconditions=pre(c)+g['preconditions'][m.end():])
for c in N:
    if c['key'] in IDS and c['key'] not in st['created']: stop.append((c['key'],'key in use'))
    c['sec']=FOLD['Developer or automated checks' if 'HOLD' in c['automation'] and not c['held'] else c['folder_path'].split(' > ',1)[1]]
titles={v['title'] for v in json.load(open('/tmp/live-now.json')).values()}; stop+=[(c['key'],'title exists') for c in N if c['title'] in titles and c['key'] not in st['created']]
hold=lambda c:'HOLD' in c['automation']
join=[c for c in U+N if not hold(c)]
print('changes',len(U),'new',len(N),'remove',len(R),'| new to run 99:',sum(c.get('tms_id') not in items for c in join),'| held or developer, not added:',sum(hold(c) and c.get('tms_id') not in items for c in U+N),'| run',len(items),'results',sum(1 for x in items.values() if x.get('latest_result')),'| stop:',stop)
if stop: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
f=H+'/before-copy.json'; old=json.load(open(f)) if os.path.exists(f) else {}; old.update({str(k):v for k,v in live.items() if str(k) not in old}); json.dump(old,open(f,'w'),ensure_ascii=False,indent=1)
def ver(i,b,code,keep=None):
    y=rd(i)[1]; m=[f for f in F if plain(y[f])!=plain(b[f])]+([f for f in ('section_id','automation_status','priority','type') if y[f]!=keep[f]] if keep else []); T().log('verify',i,code,'OK' if not m and code<300 else str(m))
    if m or code>=300: print('BAD',i,code,m); return False
    return True
def one(c):
    i=c['tms_id']
    if i in st['done']: return True
    g=live[i]; code,_=T().update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**body[i])); ok=ver(i,body[i],code,g)
    if ok:
        with lock: st['done'].append(i); save()
    return ok
ok=list(ThreadPoolExecutor(6).map(one,U)); assert all(ok),'STOP after changes'
def new(c):
    if c['key'] in st['created']: return True
    b=dict(rest(c),preconditions=pre(c)); code,x=T().create_case(c['sec'],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert code<300,(c['key'],code,str(x)[:300])
    i=x.get('data',x)['id']
    with lock: st['created'][c['key']]=IDS[c['key']]=i; save(); json.dump(IDS,open(IDF,'w'),indent=1)
    return ver(i,b,code)
ok=list(ThreadPoolExecutor(4).map(new,N)); assert all(ok),'STOP after new'
for c in R:
    if c['tms_id'] not in st['removed']: code,_=t.delete_case(c['tms_id']); print('removed',c['tms_id'],code); assert code<300; st['removed'].append(c['tms_id']); save()
idof=lambda c:c.get('tms_id') or st['created'][c['key']]
add=[idof(c) for c in join if idof(c) not in items]; rep=[c['tms_id'] for c in U if c['tms_id'] in items]
print('add',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':add}})[0] if add else '-','versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0] if rep else '-')
af={i['case_id']:i for i in t.get_all('/runs/99/items')}
res=dict(changed=len(st['done']),created=len(st['created']),removed=st['removed'],run_before=len(items),run_after=len(af),lost=sorted(set(items)-set(af)-set(st['removed'])),missing=[a for a in add+rep if a not in af],not_latest=[a for a in add+rep if a in af and not af[a].get('is_latest_version')]); print(json.dumps(res)); json.dump(res,open(H+('/result-later.json' if '--later' in sys.argv else '/result.json'),'w'),indent=1)
