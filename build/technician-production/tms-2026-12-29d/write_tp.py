#!/usr/bin/env python3
"""Technician Production: approved wording corrections + six tests made ready for the test site (LIST.json here). QA lead, 29 Dec 2026: "Yes, do both for Technician Production ... I need you to complete your work". Rules 138, 142, 161.
TMS_API_KEY=dummy python3 write_tp.py [--apply]   without --apply only reads and compares"""
import sys,os,json,re,html,subprocess,time
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); S=P+'/source-check-2026-12-28d'; sys.path[:0]=[os.path.abspath(P+'/../testing-tools'),S,P+'/authoring']
from tms_client import TMS,case_payload
from tp_lib import fig_name
from fx import LIVE,dump
from concurrent.futures import ThreadPoolExecutor
APPLY='--apply' in sys.argv; RUN=90; WHO=6; ST=P+'/tms-2026-12-14/state.json'; SEEN=H+'/write-state.json'; F=('title','preconditions','steps','expected','refs')
st=json.load(open(ST)); A=H; M=json.load(open(A+'/LIST.json')); LIVE.update({int(k):v for k,v in json.load(open(A+'/live-before.json')).items()}); done=json.load(open(SEEN)) if os.path.exists(SEEN) else {'updated':[],'created':{},'moved':[]}
save=lambda:(json.dump(done,open(SEEN,'w'),indent=1),json.dump(st,open(ST,'w'),indent=1)); R=os.path.abspath(P+'/../..')
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
t=TMS(log_path=H+'/ops-write.jsonl'); items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
def get(c): x=t.case(c); return x.get('data',x)
todo=[int(i) for i in M['edits'] if int(i) not in done['updated']]
with ThreadPoolExecutor(8) as ex: now=dict(zip(todo+M['move'],ex.map(get,todo+M['move'])))
stop=[]
for i in todo+M['move']:
    c=now[i]; o=LIVE[i]
    if c['deleted_at'] or c['automation_status']==3 or c['version_no']!=o['version_no'] or any(plain(c[f])!=plain(o[f]) for f in F): stop.append((i,'changed since the check',c['updated_by'],o['version_no'],c['version_no']))
    if c['updated_by'] not in (None,4) and i not in done['updated']: stop.append((i,'last edited by someone else',c['updated_by']))
stop+=[(d['key'],'key in use') for d in M['new'] if d['key'] in st['cases'] and d['key'] not in done['created']]
stop+=[(p,'picture missing') for d in M['new'] for p in d.get('pics',[]) if not os.path.exists(R+'/'+p)]
print('update',len(todo),'| new',len(M['new'])-len(done['created']),'| move',M['move'],'| run',len(items),'| with a result',sum(bool(items.get(i,{}).get('latest_result')) for i in todo),'| stop',stop)
r=subprocess.run([sys.executable,P+'/../testing-tools/tester_readiness_check.py',A+'/gate','--sample','0'],capture_output=True,text=True)
if r.returncode: stop.append('readiness')
if stop: sys.exit('STOP %s'%stop)
if not APPLY: sys.exit('dry run: nothing written')
if not os.path.exists(H+'/snap-before.json'): sys.exit('STOP: no photograph before (Rule 142)')
sb=json.load(open(H+'/snap-before.json'))
if any(sb['cases'][str(i)]['version_no']!=now[i]['version_no'] for i in todo): sys.exit('STOP: changed since the photograph')
def img(p):
    if p not in st['pictures']:
        with open(R+'/'+p,'rb') as fh: q=t.s.post(t.base+'/projects/1/case-images',files={'file':(fig_name(p),fh,'image/png')},timeout=60)
        if q.status_code>=300: sys.exit(f'STOP upload {p} {q.status_code} {q.text[:200]}')
        x=q.json(); x=x.get('data',x); st['pictures'][p]=x.get('id') or int(re.search(r'attachments/(\d+)',json.dumps(x))[1]); t.log('upload_image',st['pictures'][p],q.status_code,p); save()
    return f'<p>{fig_name(p)}</p><p><img src="/api/v1/attachments/{st["pictures"][p]}" alt="{fig_name(p)}" /></p>'
def body(d):
    pc=d.get('pics') or ''; add=d.get('pics_add') or []
    if isinstance(pc,list): add=pc; pc=''
    if add: pc=(pc or '<p><strong>Attached pictures</strong></p>')+''.join(img(p) for p in add)
    return dump(dict(d,pics=pc))
def ver(cid,b): g=get(cid); bad=[f for f in F if plain(g[f])!=plain(b[f])]; t.log('verify',cid,200,str(bad)); return bad
os.makedirs(H+'/before',exist_ok=True)
import threading; lock=threading.Lock(); loc=threading.local(); bad=[]
def one(i):
    if bad: return
    if not hasattr(loc,'t'): loc.t=TMS(log_path=H+'/ops-write-%d.jsonl'%(threading.get_ident()%1000000))
    b=bodies[i]; code,x=loc.t.update_case(i,case_payload(template=1,priority=2,type=7,test_layer=1,**b)); g=loc.t.case(i); g=g.get('data',g); m=[f for f in F if plain(g[f])!=plain(b[f])]; loc.t.log('verify',i,200,str(m))
    with lock:
        if code>=300 or m: bad.append((i,code,m,str(x)[:300]))
        else: done['updated'].append(i); save()
for i in todo: json.dump(now[i],open(H+f'/before/C{i}.json','w'),ensure_ascii=False)
bodies={i:body(M['edits'][str(i)]) for i in todo}   # pictures go up here, one by one
with ThreadPoolExecutor(5) as ex: list(ex.map(one,todo))
if bad: sys.exit('STOP '+str(bad))
print('updated',len(done['updated']),flush=True)
for d in M['new']:
    if d['key'] in done['created']: continue
    b=body(d); code,x=t.create_case(st['folders'][{'D':'DESIGN'}.get(d['folder'],d['folder'])],case_payload(template=1,priority=2,type=7,test_layer=1,**b))
    if code>=300: sys.exit(f"STOP {d['key']} {code} {x}")
    cid=x.get('data',x)['id']; done['created'][d['key']]=st['cases'][d['key']]=cid; save(); m=ver(cid,b)
    if m: sys.exit(f"STOP {d['key']} {cid} {m}")
KEY={v:k for k,v in st['cases'].items()}
for i in M['move']:
    if i in done['moved']: continue
    code,x=t.move_case(i,st['folders'][KEY[i].split('-')[0]])
    if code>=300: sys.exit(f'STOP move {i} {code} {x}')
    done['moved'].append(i); save()
items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}; add=[c for c in done['created'].values() if c not in items]
if add: print('add',t.call('POST',f'/runs/{RUN}/items',{'selection':{'mode':'ids','case_ids':add}})[0],'assign',t.call('POST',f'/runs/{RUN}/items/assign',{'case_ids':add,'assigned_to':WHO})[0])
# Rule 142: only entries without a result move to the newest version
free=[i for i in done['updated'] if i in items and not items[i].get('latest_result')]
if free: print('versions',t.call('POST',f'/runs/{RUN}/items/update-version',{'case_ids':free})[0])
root=t.call('GET','/sections/%d'%st['folders']['ROOT'])[1]; old=root.get('data',root)['description']; new=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of '+time.strftime('%m/%d/%Y'),old)
print('note',t.update_section(st['folders']['ROOT'],description=new)[0] if new!=old else 'same')
after={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
res=dict(updated=len(done['updated']),created=done['created'],moved=done['moved'],run_after=len(after),lost=sorted(set(items)-set(after)),missing=[c for c in done['created'].values() if c not in after],result_lost=[i for i in items if items[i].get('latest_result')!=after.get(i,{}).get('latest_result')],free=free)
json.dump(res,open(H+'/result.json','w'),indent=1); print(json.dumps(res))
