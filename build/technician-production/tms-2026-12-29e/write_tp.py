#!/usr/bin/env python3
"""Technician Production: the list for requirements version 45 (LIST.json here): 32 changed, 43 new, 10 removed, 7 moved. QA lead, 29 Dec 2026: "Yes, do both for Technician Production / All those tests which are not runnable for now ... should have a separate folder". Rules 138, 142, 161.
TMS_API_KEY=dummy python3 write_tp.py [--apply]   without --apply only reads and compares"""
import sys,os,json,re,html,subprocess,time
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); S=P+'/source-check-2026-12-29-v45'; sys.path[:0]=[os.path.abspath(P+'/../testing-tools'),S,P+'/authoring']
from tms_client import TMS,case_payload
from tp_lib import fig_name
from fx import LIVE,dump
from concurrent.futures import ThreadPoolExecutor
APPLY='--apply' in sys.argv; RUN=90; WHO=6; ST=P+'/tms-2026-12-14/state.json'; SEEN=H+'/write-state.json'; F=('title','preconditions','steps','expected','refs')
st=json.load(open(ST)); A=H; M=json.load(open(A+'/LIST.json')); st['folders'].setdefault('HOLD',10000267); MV={int(k):v for k,v in M['move'].items()}; RM=[int(k) for k in M['remove']]; done=json.load(open(SEEN)) if os.path.exists(SEEN) else {'updated':[],'created':{},'moved':[],'removed':[]}
save=lambda:(json.dump(done,open(SEEN,'w'),indent=1),json.dump(st,open(ST,'w'),indent=1)); R=os.path.abspath(P+'/../..')
plain=lambda h:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',r'[img \1]',h or '')))).strip()
t=TMS(log_path=H+'/ops-write.jsonl'); items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
def get(c): x=t.case(c); return x.get('data',x)
todo=[int(i) for i in M['edits'] if int(i) not in done['updated']]
with ThreadPoolExecutor(8) as ex: ids=sorted(set(todo)|set(MV)|set(RM)-set(done['removed'])); now=dict(zip(ids,ex.map(get,ids)))
stop=[]
for i in ids:
    c=now[i]; o=LIVE[i]
    if i in done['updated'] or (i in MV and str(i) not in M['edits']): continue
    if c['deleted_at'] or c['automation_status']==3 or c['version_no']!=o['version_no'] or any(plain(c[f])!=plain(o[f]) for f in F): stop.append((i,'changed since the check',c['updated_by'],o['version_no'],c['version_no']))
    if c['updated_by'] not in (None,4) and i not in done['updated']: stop.append((i,'last edited by someone else',c['updated_by']))
stop+=[(d['key'],'key in use') for d in M['new'] if d['key'] in st['cases'] and d['key'] not in done['created']]
stop+=[(p,'picture missing') for d in M['new'] for p in d.get('pics',[]) if not os.path.exists(R+'/'+p)]
print('update',len(todo),'| new',len(M['new'])-len(done['created']),'| move',len(MV),'| remove',len(RM)-len(done['removed']),'| run',len(items),'| with a result',sum(bool(items.get(i,{}).get('latest_result')) for i in todo),'| stop',stop)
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
for i,f in MV.items():
    if i in done['moved']: continue
    code,x=t.move_case(i,st['folders'][f])
    if code>=300 or get(i)['section_id']!=st['folders'][f]: sys.exit(f'STOP move {i} {code} {x}')
    done['moved'].append(i); save()
os.makedirs(H+'/removed',exist_ok=True)
for i in RM:
    if i in done['removed']: continue
    it=items.get(i); rs=t.get_all('/run-items/%d/results'%it['id']) if it else []
    json.dump(dict(case=now[i],run_item=it,results=rs),open(H+f'/removed/C{i}.json','w'),ensure_ascii=False,indent=1)
    if it and not it.get('latest_result') and not rs: q,x=t.call('DELETE',f'/runs/{RUN}/items',{'case_ids':[i]}); t.log('remove_run_item',RUN,q,str(i)); assert q<300,(q,x)
    code,x=t.delete_case(i)
    if code>=300 or not get(i)['deleted_at']: sys.exit(f'STOP delete {i} {code} {x}')
    done['removed'].append(i); kk=next((k for k,v in st['cases'].items() if v==i),str(i)); st['deleted'][kk]=i; st['cases'].pop(kk,None); save()
items={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}; add=[c for c in done['created'].values() if c not in items]
if add: print('add',t.call('POST',f'/runs/{RUN}/items',{'selection':{'mode':'ids','case_ids':add}})[0],'assign',t.call('POST',f'/runs/{RUN}/items/assign',{'case_ids':add,'assigned_to':WHO})[0])
# Rule 142: only entries without a result move to the newest version
free=[i for i in done['updated']+[10008651] if i in items and not items[i].get('latest_result')]
if free: print('versions',t.call('POST',f'/runs/{RUN}/items/update-version',{'case_ids':free})[0])
root=t.call('GET','/sections/%d'%st['folders']['ROOT'])[1]; old=root.get('data',root)['description']; new=re.sub(r'current as of \d\d/\d\d/\d{4}','current as of '+time.strftime('%m/%d/%Y'),old)
print('note',t.update_section(st['folders']['ROOT'],description=new)[0] if new!=old else 'same')
after={i['case_id']:i for i in t.get_all(f'/runs/{RUN}/items')}
res=dict(updated=len(done['updated']),created=done['created'],moved=done['moved'],removed=done['removed'],run_after=len(after),lost=sorted(set(items)-set(after)),missing=[c for c in done['created'].values() if c not in after],result_lost=[i for i in items if items[i].get('latest_result')!=after.get(i,{}).get('latest_result')],free=free)
json.dump(res,open(H+'/result.json','w'),indent=1); print(json.dumps(res))
