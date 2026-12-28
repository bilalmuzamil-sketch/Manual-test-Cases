# python3 say.py '[[k,"m1","m2"],...]'   each chat in its own thread, output per chat; raw json in api/<k>.json
import sys,json,time,re,os; from concurrent.futures import ThreadPoolExecutor as TP
arg=sys.argv[1]; sys.argv=['x','staging']; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/tmp/sv14735/seed.py').read().split("N={'low'")[0])
import shutil; shutil.copy(J,f'/tmp/sv14735/r{os.getpid()}.jar'); RJ=f'/tmp/sv14735/r{os.getpid()}.jar'
_a=api
def api(m,p,b=None):
    for z in range(3):
        a=['curl','-s','-g','-m','60','-X',m,'-b',RJ,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: https://app.staging.shopview.com','-w','\n%{http_code}',A+p]
        if b is not None: a+=['-d',json.dumps(b)]
        o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n')
        try: t=json.loads(t)
        except Exception: pass
        c=int(c or 0)
        if c in (0,502,503,504) and m=='GET': time.sleep(1); continue
        break
    if c>=300 and c!=404: print('  !',m,p[:70],c,str(t)[:260])
    return c,t
W=json.load(open('/tmp/coach/wo.json'))['wo']; os.makedirs('/tmp/coach/api',exist_ok=True)
def th(w): return api('GET',f'/api/shopcoach/work-orders/{w}/thread')
def fmt(p):
    pr=p.get('proposal') or {}; o=[]
    for q in p.get('questions') or []:
        if q.get('blocking') or q.get('assumed') is None: o.append(f"     Q {q.get('text')} {q.get('options')}")
    if p.get('question'): o.append('     ASK '+json.dumps(p['question'])[:400])
    if p.get('outcome'): o.append('     OUTCOME '+json.dumps(p['outcome'])[:400])
    for l in pr.get('lines',[]):
        ps=[f"{'' if q.get('selected',True) else '[opt] '}{q.get('quantity')} {q.get('unit') or ''} {q.get('part_name')}{' #'+q['part_number'] if q.get('part_number') else ''}{' {'+str(q['marker'])+'}' if q.get('marker') else ''}" for q in (l.get('parts') or [])]
        ex={k:l.get(k) for k in ('waits_for','blocked','blocked_by','tag','marker','change_note','not_built') if l.get(k)}
        o.append(f"     {l.get('number')}. {'[x]' if l.get('selected') else '[ ]'} {l.get('name')} | {l.get('state')} | est {l.get('estimate')} tech {l.get('tech_time_hours')} | {'; '.join(ps)} {ex or ''} | {str(((l.get('labor') or {}).get('recommended') or {}).get('basis'))[:170]}")
    return o
def msgs(tid): return api('GET',f"/api/shopcoach/threads/{tid}/messages?limit=30&direction=before")[1].get('messages',[])
def run(a):
    k,ms=a[0],a[1:]; w=W[k]['id']; R=[f'## #{k} {W[k]["n"]}']
    try:
        c,t=th(w)
        if c==404: c,t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{}); 
        for m in ms:
            tid=t['thread']['id']; before={x['id'] for x in msgs(tid)}
            c,r=api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m}); T=time.time(); time.sleep(3)
            while time.time()-T<150:
                c2,t=th(w)
                if c2==200 and not busy(t): break
                time.sleep(2.5)
            json.dump(t,open(f'/tmp/coach/api/{k}.json','w')); R.append(f'> {m} [{c} {time.time()-T:.0f}s]')
            for x in msgs(tid):
                if x['id'] not in before and x.get('author_type')!='user': R.append('   SC: '+re.sub(r'\s+',' ',str(x.get('text') or x.get('content')))[:600]+(' ACT '+json.dumps(x['actions'])[:200] if x.get('actions') else ''))
            for p in (t.get('plans') or [])[-1:]: R+=[f"   plan {p.get('state') or p.get('status')} rev {p.get('revision')}"]+fmt(p)
    except Exception as e: R.append('ERR '+repr(e)[:300])
    return '\n'.join(R)
def busy(t): return bool(t['thread'].get('turn')) or any(p.get('is_running') for p in t.get('plans') or [])
if __name__=='__main__':
    L=json.loads(arg)
    with TP(8) as x:
        for o in x.map(run,L): print(o,flush=True)
