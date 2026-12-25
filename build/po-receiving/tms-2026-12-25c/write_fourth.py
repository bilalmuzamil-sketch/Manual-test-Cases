#!/usr/bin/env python3
"""PO and Receiving: fourth list (47 changed, 22 new, 3 removed) from Ammar Mughamis's answers of 25 Dec 2026. QA lead, 25 Dec 2026: "Yes" to
"write this PO and Receiving list to TMS and update run 99, create the staging records for its new test on vendor invoices that share a number".
Only the first list of Preconditions is replaced: pictures and "Before files" stay (the 4-4-6 design picture goes, answer 55). Rule 138: gate first.
Rule 142: refuses a test edited by someone else, at another version, automated or holding a result.  TMS_API_KEY=dummy python3 write_fourth.py [--apply]"""
import sys,os,json,re,html,subprocess,glob
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; L=P+'/fourth-list-2026-12-25'; S=json.load(open(L+'/FOURTH-LIST.json')); B=json.load(open(H+'/results-before.json')); IDF=P+'/TMS-ID-MAP.json'; IDS=json.load(open(IDF))
FOLD=json.load(open(P+'/tms-2026-12-21/state.json'))['folders']; ST=H+'/state.json'; st=json.load(open(ST)) if os.path.exists(ST) else {'done':[],'created':{},'removed':[],'pic':None}
save=lambda:json.dump(st,open(ST,'w'),indent=1); e=lambda s:html.escape(s or '',quote=False); F=('title','preconditions','steps','expected','refs')
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
r=subprocess.run([sys.executable,L+'/gate.py'],capture_output=True,text=True); assert r.returncode==0,'gate'
t=TMS(log_path=H+'/ops-fourth.jsonl'); items={i['case_id']:i for i in t.get_all('/runs/99/items')}; U=[c for c in S['cases'] if c['action']=='update']; N=[c for c in S['cases'] if c['action']=='create']
def pre(c): return '<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>'
def rest(c): return {'title':c['title'],'steps':'<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>','refs':c['refs'],
  'expected':''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation'])}
def rd(i): g=t.case(i); return i,g.get('data',g)
live=dict(ThreadPoolExecutor(8).map(rd,[c['tms_id'] for c in U+S['remove']])); body={}; stop=[]
for c in U+S['remove']:
    i=c['tms_id']; g=live[i]
    if i in st['done']+st['removed']: continue
    if g['updated_by']!=4 or g['version_no']!=B['case_state'][str(i)]['version_no'] or g['deleted_at'] or g['automation_status']==3: stop.append((i,'edited, automated or deleted'))
    if (items.get(i) or {}).get('latest_result') or any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((i,'has a result'))
    if IDS.get(c['key'])!=i: stop.append((i,'id map'))
    if c.get('action'):
        m=re.match(r'(?s)\s*<ul>.*?</ul>',g['preconditions'] or '')
        if not m: stop.append((i,'preconditions do not start with a list')); continue
        tail=g['preconditions'][m.end():]
        if c['key'] in ('PR-S11-41','PR-S11-42','PR-TP-C-20'):
            tail,n=re.subn(r'<p>flow4-4-6[^<]*</p>\s*<p><img[^>]*alt="flow4-4-6[^"]*"[^>]*></p>','',tail)
            if n!=1: stop.append((i,'picture 4-4-6 not found'))
            tail=re.sub(r'<p><strong>Attached pictures</strong></p>\s*(?=$|<p><strong>)','',tail)
        want=sorted(os.path.basename(p) for p in c['pictures']); have=sorted(x for x in re.findall(r'alt="([^"]+)"',tail) if x.startswith('flow') or 'before' not in tail.lower())
        if want!=have: stop.append((i,'pictures',want,have))
        body[i]=dict(rest(c),preconditions=pre(c)+tail)
for c in N:
    if c['key'] in IDS and c['key'] not in st['created']: stop.append((c['key'],'key in use'))
    c['sec']=FOLD[c['folder_path'].split(' > ',1)[1]]
titles={x['title'] for x in t.get_all('/projects/1/cases',{'section_id':10000234})}; stop+=[(c['key'],'title exists') for c in N if c['title'] in titles and c['key'] not in st['created']]
print('changes',len(U),'new',len(N),'remove',len(S['remove']),'| join run 99:',sum(c['tms_id'] not in items for c in U)+len(N),'| run',len(items),'results',sum(1 for x in items.values() if x.get('latest_result')),'| stop:',stop)
print('kept after the list:',{i:len(re.findall('<img',b['preconditions'])) for i,b in body.items() if '<img' in b['preconditions']})
if stop: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
if not os.path.exists(H+'/before-copy.json'): json.dump({str(k):v for k,v in live.items()},open(H+'/before-copy.json','w'),ensure_ascii=False,indent=1)
if not st['pic']:
    f=P+'/staging-seed-2026-12-25/PR-S9-62/01-vendor-invoices-96201.png'
    with open(f,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':('PR-S9-62-before-01-vendor-invoices.png',fh,'image/png')},timeout=180)
    assert q.status_code<300,q.status_code; d=q.json(); st['pic']=d.get('data',d)['id']; t.log('upload_image',st['pic'],q.status_code,f); save()
def ver(i,b,code,keep=None):
    y=rd(i)[1]; m=[f for f in F if plain(y[f])!=plain(b[f])]+([f for f in ('section_id','automation_status','priority','type') if y[f]!=keep[f]] if keep else []); t.log('verify',i,code,'OK' if not m and code<300 else str(m))
    if m or code>=300: print('BAD',i,code,m); return False
    return True
def one(c):
    i=c['tms_id']
    if i in st['done']: return True
    g=live[i]; code,_=t.update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**body[i])); ok=ver(i,body[i],code,g)
    if ok: st['done'].append(i)
    return ok
ok=list(ThreadPoolExecutor(4).map(one,U)); save(); assert all(ok),'STOP after changes'
for c in N:
    if c['key'] in st['created']: continue
    b=dict(rest(c),preconditions=pre(c))
    if c['key']=='PR-S9-62': b['preconditions']+='<p><strong>Before files</strong> (taken on staging on 12/25/2026, before the PO and Receiving release reached staging; staging version v26.52.3-1bd91f7; location Staging Heavy Duty - 9919; app time zone setting and browser time zone America/Edmonton (Mountain Time); signed in as Admin Shopview):</p><p>Vendor Invoices searched for 96201: the three vendor invoices 96201 (96201-RETIRED is not used by this test)</p><p><img src="/api/v1/attachments/%s" alt="PR-S9-62-before-01-vendor-invoices.png" /></p>'%st['pic']
    code,x=t.create_case(c['sec'],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert code<300,(c['key'],code,str(x)[:300])
    i=x.get('data',x)['id']; st['created'][c['key']]=IDS[c['key']]=i; save(); json.dump(IDS,open(IDF,'w'),indent=1); assert ver(i,b,code),'STOP'
for c in S['remove']:
    if c['tms_id'] not in st['removed']: code,_=t.delete_case(c['tms_id']); print('removed',c['tms_id'],code); assert code<300; st['removed'].append(c['tms_id']); save()
upd=[c['tms_id'] for c in U]; add=[i for i in upd+list(st['created'].values()) if i not in items]; rep=[i for i in upd if i in items]; who={i.get('assigned_to') for i in items.values()}; print('assignees in run 99',who)
print('add',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':add}})[0] if add else '-','versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0])
if len(who)==1 and None not in who and add: print('assign',t.call('POST','/runs/99/items/assign',{'case_ids':add,'assigned_to':[*who][0]})[0])
af={i['case_id']:i for i in t.get_all('/runs/99/items')}
res=dict(changed=len(st['done']),created=st['created'],removed=st['removed'],run_before=len(items),run_after=len(af),lost=sorted(set(items)-set(af)-set(st['removed'])),missing=[a for a in upd+list(st['created'].values()) if a not in af],not_latest=[a for a in add+rep if a in af and not af[a].get('is_latest_version')],unassigned=[a for a in add if a in af and af[a].get('assigned_to') not in who]); print(json.dumps(res)); json.dump(res,open(H+'/result.json','w'),indent=1)
