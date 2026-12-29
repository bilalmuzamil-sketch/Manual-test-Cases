#!/usr/bin/env python3
"""PO and Receiving: tenth list (11 corrections, 1 new test) and the QuickBooks "before" pictures of 29 Dec 2026 on three staging tests.
QA lead, 29 Dec 2026: "Yes, do both for PO and Receiving" + QuickBooks sign-in for the bill pictures. Rules 138, 142, 161. TMS_API_KEY=dummy python3 write_tenth.py [--apply]"""
import sys,os,json,re,html,subprocess
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P+'/../testing-tools')
from tms_client import TMS,case_payload
APPLY='--apply' in sys.argv; L=P+'/tenth-list-2026-12-29'; S=json.load(open(L+'/TENTH-LIST.json'))['cases']; B=json.load(open(H+'/results-before.json')); IDF=P+'/TMS-ID-MAP.json'; IDS=json.load(open(IDF))
OLD={**json.load(open(P+'/eighth-list-2026-12-28/BASE.json')),**{c['key']:c for c in json.load(open(P+'/ninth-list-2026-12-29/NINTH-LIST.json'))['cases']}}
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',L+'/gate','--sample','0'],capture_output=True,text=True); assert r.returncode==0,'gate'
t=TMS(log_path=H+'/ops-tenth.jsonl'); e=lambda s:html.escape(s or '',quote=False); F=('title','preconditions','steps','expected','refs'); plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
rd=lambda i:(lambda g:g.get('data',g))(t.case(i)); items={i['case_id']:i for i in t.get_all('/runs/99/items')}
pre=lambda c:'<ul>'+''.join('<li>%s</li>'%e(p) for p in c['preconditions'])+'</ul>'
def rest(c): return {'title':c['title'],'steps':'<ol>'+''.join('<li>%s</li>'%e(s) for s in c['steps'])+'</ol>','refs':c['refs'],'expected':''.join('<p><strong>Step %s:</strong></p><ul>'%b['step']+''.join('<li>%s</li>'%e(x) for x in b['results'])+'</ul>' for b in c['expected'])+'<p></p><p>%s</p>'%e(c['automation'])}
QB={10007422:[('PR-S15-S08-INV-0-supplier.png','QuickBooks "STAGING Canada": both bills of "PR-S15-S08 Vendor"'),('PR-S15-S08-INV-1-bill.png','QuickBooks bill PR-S15-S08-INV ($50.00)'),('PR-S15-S08-INV-1-1-bill.png','QuickBooks bill PR-S15-S08-INV-1 ($25.00)')],
 10007486:[('PRS17-18-LEGACY-0-supplier.png','QuickBooks "STAGING Canada": the bill of "PR-S17-18 Vendor"'),('PRS17-18-LEGACY-1-bill.png','QuickBooks bill PRS17-18-LEGACY ($33.00)')],
 10007487:[('PRS17-19-LEGACY-0-supplier.png','QuickBooks "STAGING Canada": the bill of "PR-S17-19 Vendor"'),('PRS17-19-LEGACY-1-bill.png','QuickBooks bill PRS17-19-LEGACY ($66.00)')]}
HEAD='<p><strong>QuickBooks before pictures</strong> (taken in the QuickBooks company "STAGING Canada" on 12/29/2026, before the PO and Receiving release reached staging; browser time zone America/Edmonton (Mountain Time); QuickBooks shows dates as day/month/year):</p>'
U=[c for c in S if c['tms_id']]; N=[c for c in S if not c['tms_id']]; W=[c['tms_id'] for c in U]+list(QB); live=dict(ThreadPoolExecutor(6).map(lambda i:(i,rd(i)),W)); stop=[]; body={}
for i,g in live.items():
    if g['updated_by']!=4 or g['version_no']!=B['case_state'][str(i)]['version_no'] or g['deleted_at'] or g['automation_status']==3: stop.append((i,'edited, automated or deleted'))
    if (items.get(i) or {}).get('latest_result') or any(x['results'] or x['status']!=3 for x in B['items'].values() if x['case']==i): stop.append((i,'has a result'))
for c in U:
    g=live[c['tms_id']]; o=OLD[c['key']]; m=re.match(r'(?s)\s*<ul>.*?</ul>',g['preconditions']); nx=lambda s:re.sub(r'\d\d/\d\d/\d{4}$','',s)
    for f in ('title','steps','expected'):
        if nx(plain(g[f]))!=nx(plain(rest(o)[f])): stop.append((c['tms_id'],f+' is not the text I corrected'))
    if plain(m.group(0))!=plain(pre(o)): stop.append((c['tms_id'],'preconditions are not the text I corrected'))
    body[c['tms_id']]=dict(rest(c),preconditions=pre(c)+g['preconditions'][m.end():])
for i in QB:
    if 'QuickBooks before pictures' in live[i]['preconditions']: stop.append((i,'pictures already there'))
print('corrections',len(U),'new',len(N),'picture tests',len(QB),'run 99:',len(items),'| in the run:',sum(i in items for i in W),'| tests keeping attached pictures:',[i for i in body if '<img' in body[i]['preconditions']],'| stop:',stop)
if stop: sys.exit('STOP')
if not APPLY: sys.exit('dry run: nothing written')
json.dump(live,open(H+'/before-copy.json','w'),ensure_ascii=False,indent=1)
for i,ps in QB.items():
    x=HEAD
    for n,cap in ps:
        with open(P+'/staging-qb-2026-12-29/pictures/'+n,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':('quickbooks-'+n,fh,'image/png')},timeout=180)
        assert q.status_code<300,(n,q.status_code); d=q.json(); a=d.get('data',d)['id']; t.log('upload_image',a,q.status_code,n); x+='<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>'%(e(cap),a,'quickbooks-'+n)
    body[i]={f:live[i][f] for f in F}; body[i]['preconditions']+=x
def ver(i,b,code,keep=None):
    y=rd(i); m=[f for f in F if plain(y[f])!=plain(b[f])]+([f for f in ('automation_status','priority','type','section_id') if y[f]!=keep[f]] if keep else []); t.log('verify',i,code,'OK' if not m and code<300 else str(m)); print(i,code,'OK' if not m else m,'v',y['version_no']); assert not m and code<300
for i,b in body.items(): g=live[i]; code,_=t.update_case(i,case_payload(template=g['template'],priority=g['priority'],type=g['type'],test_layer=g['test_layer'],**b)); ver(i,b,code,g)
FO=json.load(open(P+'/tms-2026-12-21/state.json'))['folders']; add=[]
for c in N:
    if c['key'] in IDS: continue
    b=dict(rest(c),preconditions=pre(c)); code,x=t.create_case(FO[c['folder']],case_payload(template=1,priority=2,type=7,test_layer=1,**b)); assert code<300,(code,str(x)[:300]); i=x.get('data',x)['id']; IDS[c['key']]=i; json.dump(IDS,open(IDF,'w'),indent=1); ver(i,b,code); add.append(i); print('new test',i)
rep=[i for i in body if i in items]; print('add to run',t.call('POST','/runs/99/items',{'selection':{'mode':'ids','case_ids':add}})[0] if add else '-','run versions',t.call('POST','/runs/99/items/update-version',{'case_ids':rep})[0])
af={i['case_id']:i for i in t.get_all('/runs/99/items')}; res=dict(run_before=len(items),run_after=len(af),lost=sorted(set(items)-set(af)),new=add,not_latest=[a for a in add+rep if not af.get(a,{}).get('is_latest_version')]); print(res); json.dump(res,open(H+'/result.json','w'),indent=1)
