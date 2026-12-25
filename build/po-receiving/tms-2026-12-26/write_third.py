#!/usr/bin/env python3
"""PO and Receiving: third list (6 changes, C10006994 removed). QA lead, 25 Dec 2026: "Yes, do all three for PO and Receiving and Sales by
Technician". Before photo (Rule 142): tms-2026-12-25/results-snapshot-after-2026-12-25.json.   write_third.py [--apply]"""
import sys,os,json,re,html,subprocess,glob
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; S=json.load(open(P+'/third-list-2026-12-25/THIRD-LIST.json')); B=json.load(open(P+'/tms-2026-12-25/results-snapshot-after-2026-12-25.json'))
PIC=json.load(open(P+'/tms-2026-12-21/write-result-2026-12-21.json'))['pictures']; e=lambda s:html.escape(s or '',quote=False)
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
r=subprocess.run([sys.executable,P+'/third-list-2026-12-25/gate.py'],capture_output=True,text=True); print(r.stdout[:300]); assert r.returncode==0,'gate'
t=TMS(log_path=H+'/ops-third.jsonl'); items={i['case_id']:i for i in t.get_all('/runs/99/items')}
def body(c):
    pre='<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>'
    if c['pictures']: pre+='<p><strong>Attached pictures</strong></p>'+''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(os.path.basename(p)),PIC[p],e(os.path.basename(p))) for p in c['pictures'])
    exp=''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation'])
    return {'title':c['title'],'preconditions':pre,'steps':'<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>','expected':exp,'refs':c['refs']}
live={}
for c in S['cases']+S['remove']:
    i=c['tms_id']; g=t.case(i); g=live[i]=g.get('data',g); s=B['case_state'][str(i)]
    assert g['updated_by']==4 and g['version_no']==s['version_no'] and not g['deleted_at'] and g['automation_status']!=3,(i,'changed')
    assert not (items.get(i) or {}).get('latest_result'),(i,'has a result')
    assert not any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i),(i,'result in a run')
    if c.get('pictures'): assert sorted(re.findall(r'attachments/(\d+)',g['preconditions']))==sorted(str(PIC[p]) for p in c['pictures']),(i,'pictures')
print('checks pass; add to run 99:',[c['tms_id'] for c in S['cases'] if c['tms_id'] not in items])
if not APPLY: sys.exit('dry run')
bad=[]
for c in S['cases']:
    b=body(c); g=live[c['tms_id']]; code,_=t.update_case(c['tms_id'],case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**b))
    x=t.case(c['tms_id']); x=x.get('data',x); m=[f for f in b if plain(x[f])!=plain(b[f])]; t.log('verify',c['tms_id'],code,'OK' if not m else str(m)); print(c['tms_id'],code,m or 'OK'); bad+=m
assert not bad and code<300
for c in S['remove']: print('removed',c['tms_id'],t.delete_case(c['tms_id'])[0])
add=[c['tms_id'] for c in S['cases'] if c['tms_id'] not in items]; rep=[c['tms_id'] for c in S['cases'] if c['tms_id'] in items]
who={i.get('assigned_to') for i in items.values()}; print('assignees in run 99',who)
print('add',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':add}})[0],'versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0])
if len(who)==1 and None not in who: print('assign',t.call('POST','/runs/99/items/assign',{'case_ids':add,'assigned_to':who.pop()})[0])
af={i['case_id']:i for i in t.get_all('/runs/99/items')}
res=dict(before=len(items),after=len(af),lost=sorted(set(items)-set(af)),missing=[a for a in add if a not in af],not_latest=[a for a in add+rep if not af[a].get('is_latest_version')]); print(res); json.dump(res,open(H+'/result.json','w'))
# drafts follow TMS
new={c['key']:c for c in S['cases']}; gone={c['key'] for c in S['remove']}
for f in glob.glob(P+'/drafts/DRAFTS-W*-2026-12-21.json'):
    raw=open(f).read(); d=json.loads(raw); cs=d if isinstance(d,list) else d.get('drafts',d.get('cases')); n=0
    for c in cs:
        if c['key'] in new:
            for k in ('title','preconditions','steps','expected','automation','refs','pictures','held','hold_reason','basis'): c[k]=new[c['key']][k]
            n+=1
        if c['key'] in gone: c['remove']=True; n+=1
    if n: open(f,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(subprocess.run([sys.executable,P+'/drafts/merge_drafts.py'],capture_output=True,text=True).stdout[-300:])
