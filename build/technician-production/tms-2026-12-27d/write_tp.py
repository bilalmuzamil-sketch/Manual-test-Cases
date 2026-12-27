#!/usr/bin/env python3
"""Sales by Technician: 5 tests updated, 3 new (source-check-2026-12-27e).
QA lead, 27 Dec 2026, verbatim: "Yes, do all of it for Sales by Technician". Rules 138 and 142 checked before the write.
  TMS_API_KEY=dummy python3 write_tp.py [--apply]"""
import sys,os,json,re,html,subprocess
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); T=os.path.abspath(P+'/../testing-tools'); sys.path[:0]=[T,P+'/authoring']
from tms_client import TMS,case_payload
from tp_lib import render,fig_name
APPLY='--apply' in sys.argv; RUN=90; WHO=6; ST=P+'/tms-2026-12-14/state.json'; SEEN=H+'/write-state.json'; F=('title','preconditions','steps','expected','refs')
st=json.load(open(ST)); CL=json.load(open(P+'/source-check-2026-12-27e/CHANGE-LIST.json')); snap=json.load(open(H+'/results-before.json'))
done=json.load(open(SEEN)) if os.path.exists(SEEN) else {'updated':[],'created':{}}
save=lambda:(json.dump(done,open(SEEN,'w'),indent=1),json.dump(st,open(ST,'w'),indent=1))
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
r=subprocess.run([sys.executable,P+'/source-check-2026-12-27e/gate.py'],capture_output=True,text=True)
if 'readiness exit 0' not in r.stdout: sys.exit('REFUSED: readiness (Rule 138)')
t=TMS(log_path=H+'/ops-write.jsonl'); items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
def get(c): x=t.case(c); return x.get('data',x)
stop=[]; UP={}
for k,e in CL['edit'].items():
    cid=e['id']
    if cid in done['updated']: continue
    c=get(cid); x=snap['case_state'][str(cid)]
    if c['updated_by']!=4 or c['deleted_at'] or c['version_no']!=x['version_no'] or c['automation_status']==3: stop.append((cid,'edited since the photo or automated'))
    if any(v['case']==cid and (v['results'] or v['latest']) for v in snap['items'].values()) or (items.get(cid) or {}).get('latest_result'): stop.append((cid,'has a result'))
    n={f:c[f] for f in F}
    for f,old,new in e['rep']:
        if n[f].count(old)!=1: stop.append((cid,f,n[f].count(old),re.findall(r'<li>[^<]*(?:Retry|second)[^<]*</li>',n[f]))); continue
        n[f]=n[f].replace(old,new)
    n['title']=e.get('title',c['title']); n['refs']=e['refs']
    json.dump(c,open(H+f'/before-C{cid}.json','w'),ensure_ascii=False,indent=1); UP[cid]=(n,c)
pics=lambda d:[(fig_name(p),st['pictures'][p]) for p in d['pictures']]
OLD={d['key']:d for d in json.load(open(P+'/authoring/FINAL-DRAFTS.json'))}; strip=lambda h:plain(re.sub(r'<p>(?:Last checked against|AUTOMATION:)[^<]*</p>','',h))
for d in CL['update']:
    cid=st['cases'][d['key']]
    if cid in done['updated']: continue
    c=get(cid); x=snap['case_state'][str(cid)]; o=render(OLD[d['key']],pics(OLD[d['key']])); n=render(d,pics(d))
    if c['updated_by']!=4 or c['deleted_at'] or c['version_no']!=x['version_no'] or c['automation_status']==3: stop.append((cid,'edited since the photo or automated'))
    if any(v['case']==cid and (v['results'] or v['latest']) for v in snap['items'].values()) or (items.get(cid) or {}).get('latest_result'): stop.append((cid,'has a result'))
    diff=[f for f in F if strip(c[f])!=strip(o[f])]
    if diff: stop.append((cid,'live text differs from our draft',diff))
    json.dump(c,open(H+f'/before-C{cid}.json','w'),ensure_ascii=False,indent=1); UP[cid]=({f:n[f] for f in F},c)
stop+=[(d['key'],'key in use') for d in CL['create'] if d['key'] in st['cases'] and d['key'] not in done['created']]
sec=lambda k:st['folders']['STAGING' if k in CL['staging_folder'] else k.split('-')[0]]
print('update',list(UP),'| new',{d['key']:sec(d['key']) for d in CL['create']},'| stop',stop,'| run',len(items))
if stop: sys.exit('STOP')
if not APPLY: [print(k,f,'\n  -',plain(c[f]),'\n  +',plain(n[f])) for k,(n,c) in UP.items() for f in F if n[f]!=c[f]]; sys.exit('dry run: nothing written')
def ver(cid,b): g=get(cid); bad=[f for f in F if plain(g[f])!=plain(b[f])]; t.log('verify',cid,200,str(bad)); return bad
for cid,(b,c) in UP.items():
    code,x=t.update_case(cid,case_payload(template=1,priority=2,type=7,test_layer=1,**b)); m=ver(cid,b)
    if code>=300 or m: sys.exit(f'STOP {cid} {code} {m} {x}')
    done['updated'].append(cid); save()
R=os.path.abspath(P+'/../..')
for p in [p for d in CL['create'] for p in d['pictures'] if p not in st['pictures']]:
    with open(R+'/'+p,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(fig_name(p),fh,'image/png')},timeout=60)
    if q.status_code>=300: sys.exit(f'STOP upload {p} {q.status_code} {q.text[:200]}')
    x=q.json(); x=x.get('data',x); st['pictures'][p]=x.get('id') or int(re.search(r'attachments/(\d+)',json.dumps(x))[1]); t.log('upload_image',st['pictures'][p],q.status_code,p); save()
for d in CL['create']:
    if d['key'] in done['created']: continue
    b=render(d,[(fig_name(p),st['pictures'][p]) for p in d['pictures']]); code,x=t.create_case(sec(d['key']),case_payload(template=1,priority=2,type=7,test_layer=1,**b))
    if code>=300: sys.exit(f"STOP {d['key']} {code} {x}")
    cid=x.get('data',x)['id']; done['created'][d['key']]=st['cases'][d['key']]=cid; save(); m=ver(cid,b)
    if m: sys.exit(f"STOP {d['key']} {cid} {m}")
add=[c for c in done['created'].values() if c not in items]
if add: print('add',t.call('POST',f'/runs/{RUN}/items',{'selection':{'mode':'ids','case_ids':add}})[0],'assign',t.call('POST',f'/runs/{RUN}/items/assign',{'case_ids':add,'assigned_to':WHO})[0])
if done['updated']: print('versions',t.call('POST',f'/runs/{RUN}/items/update-version',{'case_ids':done['updated']})[0])
root=t.call('GET','/sections/%d'%st['folders']['ROOT'])[1]; old=root.get('data',root)['description']
new=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of 12/27/2026',old); print('note',t.update_section(st['folders']['ROOT'],description=new)[0] if new!=old else 'same')
after={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
res=dict(updated=done['updated'],created=done['created'],run_before=len(items),run_after=len(after),lost=sorted(set(items)-set(after)),missing=[c for c in done['created'].values() if c not in after],
 not_latest=[c for c in done['updated']+add if not after[c].get('is_latest_version')],unassigned=[c for c in add if after[c].get('assigned_to')!=WHO])
json.dump(res,open(H+'/result.json','w'),indent=1); print(json.dumps(res))
