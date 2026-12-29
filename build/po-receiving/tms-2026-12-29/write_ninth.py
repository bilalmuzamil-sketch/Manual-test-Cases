#!/usr/bin/env python3
"""PO and Receiving: ninth list (corrections, lines taken over, new tests, folder moves, removals).
QA lead, 29 Dec 2026: "Yes, do all three for PO and Receiving. But all the test cases should be in their relevant folders". Rules 138, 142, 161.
TMS_API_KEY=dummy python3 write_ninth.py [--apply]"""
import sys,os,json,re,html,subprocess,threading
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; L=P+'/ninth-list-2026-12-29'
S=json.load(open(L+'/NINTH-LIST.json')); B=json.load(open(H+'/results-before.json')); IDF=P+'/TMS-ID-MAP.json'; IDS=json.load(open(IDF))
FOLD=json.load(open(P+'/tms-2026-12-21/state.json'))['folders']; ST=H+'/state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'done':[],'created':{},'removed':[],'moved':[],'pics':{},'hold':None}
save=lambda:json.dump(st,open(ST,'w'),indent=1); e=lambda s:html.escape(s or '',quote=False); F=('title','preconditions','steps','expected','refs'); lock=threading.Lock()
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',L+'/gate','--sample','0'],capture_output=True,text=True); assert r.returncode==0,'gate '+r.stdout[-500:]
loc=threading.local(); t=TMS(log_path=H+'/ops-ninth.jsonl')
def T():
    if not hasattr(loc,'t'): loc.t=TMS(log_path=H+'/ops-ninth.jsonl')
    return loc.t
items={i['case_id']:i for i in t.get_all('/runs/99/items')}
U=[c for c in S['cases'] if c['action']=='update']; N=[c for c in S['cases'] if c['action']=='create']; R=[dict(key=x['key'],tms_id=IDS[x['key']]) for x in S['remove']]
def pre(c): return '<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>'
def rest(c): return {'title':c['title'],'steps':'<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>','refs':c['refs'],
  'expected':''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation'])}
def rd(i): g=T().case(i); return i,g.get('data',g)
HOLD='On hold - waiting for SV-14295'
text=lambda c:bool(c['changed_fields'] or c['tail']=='drop' or c['pictures_add'])
todo=[c['tms_id'] for c in U+R if c['tms_id'] not in st['removed'] and not (c['tms_id'] in st['done'] and c['tms_id'] in st['moved'])]
live=dict(ThreadPoolExecutor(12).map(rd,todo)); body={}; stop=[]
for c in U+R:
    i=c['tms_id']
    if i not in live: continue
    g=live[i]
    if i not in st['done']+st['moved'] and (g['updated_by']!=4 or g['version_no']!=B['case_state'][str(i)]['version_no'])\
       or g['deleted_at'] or g['automation_status']==3: stop.append((i,'edited, automated or deleted'))
    if (items.get(i) or {}).get('latest_result') or any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((i,'has a result'))
    if IDS.get(c['key'])!=i: stop.append((i,'id map'))
    if c.get('action'):
        m=re.match(r'(?s)\s*<ul>.*?</ul>',g['preconditions'] or '')
        if not m: stop.append((i,'preconditions do not start with a list')); continue
        tail='' if c['tail']=='drop' else g['preconditions'][m.end():]
        body[i]=dict(rest(c),preconditions=pre(c)+tail)
        if c['pictures_add']: c['_tail']=tail
for c in N:
    if c['key'] in IDS and c['key'] not in st['created']: stop.append((c['key'],'key in use'))
titles={v['title'] for v in json.load(open(P+'/size-review-2026-12-29/live.json')).values()}; stop+=[(c['key'],'title exists') for c in N if c['title'] in titles and c['key'] not in st['created']]
DEV='Developer or automated checks'; hold=lambda c:c['folder']==DEV
join=[c for c in U+N if not hold(c)]
print('text changes',sum(text(c) for c in U),'moves',sum(c['folder']!=c['from_folder'] for c in U),'pictures to add',sum(len(c['pictures_add']) for c in U+N)); print('all updates',len(U),'new',len(N),'remove',len(R),'| new to run 99:',sum(c.get('tms_id') not in items for c in join),'| held or developer, not added:',sum(hold(c) and c.get('tms_id') not in items for c in U+N),'| run',len(items),'results',sum(1 for x in items.values() if x.get('latest_result')),'| stop:',stop)
if stop: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
f=H+'/before-copy.json'; old=json.load(open(f)) if os.path.exists(f) else {}; old.update({str(k):v for k,v in live.items() if str(k) not in old}); json.dump(old,open(f,'w'),ensure_ascii=False,indent=1)
if not st['hold']:
    code,x=t.create_section(1,HOLD,parent_id=10000234,description='<p>These tests can be run once SV-14295 (Requested or Quoted decided by the sell price and description) is on the test site.</p>'); assert code<300,(code,str(x)[:300]); st['hold']=x.get('data',x)['id']; save(); print('new folder',st['hold'])
FOLD[HOLD]=st['hold']
def pics(c):
    o=''
    for n in c['pictures_add']:
        n=os.path.basename(n)
        if n not in st['pics']:
            p=[os.path.join(r,n) for r,_,fs in os.walk(P+'/design-2026-12-21') if n in fs][0]
            with open(p,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(n,fh,'image/png')},timeout=180)
            assert q.status_code<300,(n,q.status_code); d=q.json(); st['pics'][n]=d.get('data',d)['id']; t.log('upload_image',st['pics'][n],q.status_code,n); save()
        o+='<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(n),st['pics'][n],e(n))
    return o
for c in U:
    if c['pictures_add'] and c['tms_id'] in body: x=pics(c); body[c['tms_id']]['preconditions']+=('' if 'Attached pictures' in c['_tail'] else '<p><strong>Attached pictures</strong></p>')+x
def ver(i,b,code,keep=None):
    y=rd(i)[1]; m=[f for f in F if plain(y[f])!=plain(b[f])]+([f for f in ('automation_status','priority','type') if y[f]!=keep[f]] if keep else []); T().log('verify',i,code,'OK' if not m and code<300 else str(m))
    if m or code>=300: print('BAD',i,code,m); return False
    return True
def one(c):
    i=c['tms_id']
    if i in st['done'] and i in st['moved']: return True
    if c['folder']!=c['from_folder'] and i not in st['moved']:
        code,_=T().move_case(i,FOLD[c['folder']]); y=rd(i)[1]; good=code<300 and y['section_id']==FOLD[c['folder']]; T().log('verify_move',i,code,'OK' if good else str(y['section_id']))
        if not good: print('BAD MOVE',i,code); return False
    with lock:
        if i not in st['moved']: st['moved'].append(i); save()
    if i in st['done']: return True
    if not text(c):
        with lock: st['done'].append(i); save()
        return True
    g=live[i]; code,_=T().update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**body[i])); ok=ver(i,body[i],code,g)
    if ok:
        with lock: st['done'].append(i); save()
    return ok
ok=list(ThreadPoolExecutor(6).map(one,U)); assert all(ok),'STOP after changes'
def new(c):
    if c['key'] in st['created']: return True
    b=dict(rest(c),preconditions=pre(c)+(('<p><strong>Attached pictures</strong></p>'+pics(c)) if c['pictures_add'] else '')); code,x=T().create_case(FOLD[c['folder']],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert code<300,(c['key'],code,str(x)[:300])
    i=x.get('data',x)['id']
    with lock: st['created'][c['key']]=IDS[c['key']]=i; save(); json.dump(IDS,open(IDF,'w'),indent=1)
    return ver(i,b,code)
ok=list(ThreadPoolExecutor(4).map(new,N)); assert all(ok),'STOP after new'
for c in R:
    if c['tms_id'] not in st['removed']: code,_=t.delete_case(c['tms_id']); print('removed',c['tms_id'],code); assert code<300; st['removed'].append(c['tms_id']); save()
idof=lambda c:c.get('tms_id') or st['created'][c['key']]
add=[idof(c) for c in join if idof(c) not in items]; rep=[c['tms_id'] for c in U if c['tms_id'] in items and text(c)]
print('add',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':add}})[0] if add else '-','versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0] if rep else '-')
af={i['case_id']:i for i in t.get_all('/runs/99/items')}
res=dict(changed=len(st['done']),created=len(st['created']),removed=st['removed'],run_before=len(items),run_after=len(af),lost=sorted(set(items)-set(af)-set(st['removed'])),missing=[a for a in add+rep if a not in af],not_latest=[a for a in add+rep if a in af and not af[a].get('is_latest_version')]); print(json.dumps(res)); json.dump(res,open(H+'/result.json','w'),indent=1)
