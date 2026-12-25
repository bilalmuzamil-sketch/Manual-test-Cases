#!/usr/bin/env python3
"""FM - Sales by Technician: write source-check-2026-12-25b/CHANGE-LIST.json to TMS. QA lead, 25 Dec 2026, verbatim:
"Yes, do all of it for Sales by Technician" (22 changed, 21 new, C10006410 removed, run 90 to match).
Rule 138 readiness first; Rule 142: every case must still equal the snapshot version, last edited by us (user 4), and hold no result.
  TMS_API_KEY=dummy python3 write_tp.py [--apply]"""
import sys,os,json,re,html,subprocess,datetime
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); REPO=os.path.abspath(P+'/../..'); T=REPO+'/build/testing-tools'
sys.path[:0]=[T,P+'/authoring']
from tms_client import TMS,case_payload
from tp_lib import render,fig_name
APPLY='--apply' in sys.argv; RUN=90; WHO=6; ST=P+'/tms-2026-12-14/state.json'; SEEN=H+'/write-state.json'
st=json.load(open(ST)); CL=json.load(open(P+'/source-check-2026-12-25b/CHANGE-LIST.json')); snap=json.load(open(H+'/results-before.json'))
done=json.load(open(SEEN)) if os.path.exists(SEEN) else {'updated':[],'created':{},'run_added':[]}
save=lambda:(json.dump(done,open(SEEN,'w'),indent=1),json.dump(st,open(ST,'w'),indent=1))
def plain(h):
    h=re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or ''); return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip()
r=subprocess.run([sys.executable,P+'/source-check-2026-12-25b/gate.py'],capture_output=True,text=True); print(r.stdout[:700])
if 'readiness exit 0' not in r.stdout: sys.exit('REFUSED: readiness (Rule 138)')
t=TMS(log_path=H+'/ops-write.jsonl'); U=CL['update']; N=CL['create']; F=('title','preconditions','steps','expected','refs')
items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
def read(d):
    c=t.case(st['cases'][d['key']]); return d['key'],c.get('data',c)
LIVE=dict(ThreadPoolExecutor(8).map(read,U)); live0=json.load(open(P+'/source-check-2026-12-25b/live-cases.json')); byid={str(v['id']):v for v in live0.values()}
stop=[(d['key'],st['cases'][d['key']],'new key already used') for d in N if d['key'] in st['cases'] and d['key'] not in done['created']]
for k,c in LIVE.items():
    i=str(c['id'])
    if int(i) in done['updated']: continue
    if c.get('updated_by')!=4 or c.get('deleted_at') or c['version_no']!=snap['case_state'][i]['version_no'] or c['version_no']!=byid[i]['version_no'] or c['automation_status']==3: stop.append((k,i,'edited or automated'))
    if any(x['results'] or x['latest'] or x['status']!=3 for x in snap['items'].values() if x['case']==int(i) and x['run']==RUN) or (items.get(int(i)) or {}).get('latest_result'): stop.append((k,i,'has a result'))
    if [x for x in re.findall(r'attachments/(\d+)',c['preconditions'] or '') if int(x) not in set(st['pictures'].values())]: stop.append((k,i,'holds a picture we do not know'))
print('updates',len(U),'new',len(N),'| stop:',stop,'| run',len(items),'results',sum(1 for i in items.values() if i.get('latest_result')))
other=[(x['run'],x['case']) for x in snap['items'].values() if x['run']!=RUN and x['results']]; print('results on these tests in other runs:',len(other))
pics=sorted({p for d in U+N for p in d['pictures']}-set(st['pictures'])); print('pictures to upload',len(pics))
titles={c['title'] for c in t.get_all('/projects/1/cases',{'section_id':st['folders']['ROOT']})}
if stop: sys.exit('STOP')
sec=lambda k:st['folders']['DESIGN' if k.startswith('D-') else k.split('-')[0]]
print('new tests go to:',{d['key']:sec(d['key']) for d in N}); addkeys=[d['key'] for d in N if not d['held']]; freed=[d['key'] for d in U if not d['held'] and st['cases'][d['key']] not in items]; print('join run 90:',addkeys,'off hold, join too:',freed); RM=[st['cases'][k] for k in CL['remove'] if k in st['cases']]; print('remove',RM)
if not APPLY: sys.exit('dry run: nothing written')
for p in pics:
    mime='image/png' if p.endswith('.png') else 'image/jpeg'
    with open(REPO+'/'+p,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(fig_name(p),fh,mime)},timeout=180)
    if q.status_code>=300: sys.exit(f'STOP upload {p} {q.status_code} {q.text[:200]}')
    d=q.json(); d=d.get('data',d); st['pictures'][p]=d.get('id') or int(re.search(r'attachments/(\d+)',json.dumps(d))[1]); t.log('upload_image',st['pictures'][p],q.status_code,p); save()
def body(d): return render(d,[(fig_name(p),st['pictures'][p]) for p in d['pictures']])
def verify(cid,b):
    g=t.case(cid); g=g.get('data',g); bad=[f for f in F if plain(g.get(f))!=plain(b[f])]; t.log('verify',cid,200,'OK' if not bad else 'MISMATCH '+','.join(bad)); return bad
bad=[]
for d in U:
    cid=st['cases'][d['key']]
    if cid in done['updated']: continue
    b=body(d); code,x=t.update_case(cid,case_payload(template=1,priority=2,type=7,test_layer=1,**b)); m=verify(cid,b)
    if code>=300 or m: bad.append((d['key'],cid,code,m)); print('BAD',bad[-1],str(x)[:300])
    else: done['updated'].append(cid); save()
    if len(bad)>3: sys.exit('STOP: too many failures')
for d in N:
    if d['key'] in done['created']: continue
    b=body(d); code,x=t.create_case(sec(d['key']),case_payload(template=1,priority=2,type=7,test_layer=1,**b))
    if code>=300: bad.append((d['key'],code,str(x)[:300])); print('BAD',bad[-1]); continue
    cid=(x.get('data',x))['id']; done['created'][d['key']]=st['cases'][d['key']]=cid; save(); m=verify(cid,b)
    if m: bad.append((d['key'],cid,m))
if bad: sys.exit(f'STOP before the run: {bad}')
add=[c for c in [done['created'][k] for k in addkeys]+[st['cases'][k] for k in freed] if c not in items]
if add:
    c1,_=t.call('POST',f'/runs/{RUN}/items',{'selection':{'mode':'ids','case_ids':add}}); t.log('add_run_items',RUN,c1,json.dumps(add))
    c2,_=t.call('POST',f'/runs/{RUN}/items/assign',{'case_ids':add,'assigned_to':WHO}); t.log('assign',RUN,c2,json.dumps(add)); print('add',c1,'assign',c2)
for cid in RM:
    c=t.case(cid); c=c.get('data',c); it=items.get(cid) or {}
    if c['title']!='A user with no staff record here sees every figure as 0.00': sys.exit('STOP title of the test to remove: '+c['title'])
    if c.get('updated_by')!=4 or it.get('latest_result'): sys.exit('STOP: removed test was edited by someone or has a result')
    json.dump(c,open(H+f'/removed-C{cid}.json','w'),ensure_ascii=False,indent=1)
    if it: q,x=t.call('DELETE',f'/runs/{RUN}/items',{'case_ids':[cid]}); t.log('remove_run_item',RUN,q,str(cid)); print('run item removed',q,str(x)[:200])
    print('deleted',cid,t.delete_case(cid)[0]); 
rep=[c for c in done['updated'] if c in items]
c3,_=t.call('POST',f'/runs/{RUN}/items/update-version',{'case_ids':rep}); t.log('update_run_versions',RUN,c3,json.dumps(rep)); print('versions',c3,len(rep))
tree=t.tree(1)
def find(ns):
    for n in ns:
        if n['id']==st['folders']['ROOT']: return n
        x=find(n.get('children') or [])
        if x: return x
root=t.call("GET","/sections/%d"%st["folders"]["ROOT"])[1]; root=root.get("data",root); old=root.get("description") or ""; print('note before:',old[:300]); new=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of 12/25/2026',old)
if new==old: print('NOTE NOT CHANGED, check')
else: print('note',t.update_section(st['folders']['ROOT'],description=new)[0])
after={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
res=dict(updated=len(done['updated']),created=done['created'],run_before=len(items),run_after=len(after),removed=RM,lost=sorted(set(items)-set(after)-set(RM)),missing=[c for c in add if c not in after],
  not_latest=[c for c in rep+add if c in after and not after[c].get('is_latest_version')],unassigned=[c for c in add if c in after and after[c].get('assigned_to')!=WHO])
json.dump(res,open(H+'/result.json','w'),indent=1); print(json.dumps(res))
