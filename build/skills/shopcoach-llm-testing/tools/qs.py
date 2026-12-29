# qs.py <qa|st> '[[key,"m1","m2"],...]'  each chat in its own thread on the QA site or Staging
import sys,json,time,re,os,subprocess; from concurrent.futures import ThreadPoolExecutor as TP
E=sys.argv[1]; arg=sys.argv[2] if len(sys.argv)>2 else '[]'
A={'qa':'https://sv15156api.qa.shopview.com','st':'https://api.staging.shopview.com'}[E]; O={'qa':'https://sv15156.qa.shopview.com','st':'https://app.staging.shopview.com'}[E]; DOM={'qa':'.qa.shopview.com','st':'.staging.shopview.com'}[E]
D='/tmp/coach/q/'+E+'/'; os.makedirs(D+'api',exist_ok=True); RJ=D+'admin.jar'
def api(m,p,b=None):
    for z in range(3):
        a=['curl','-s','-g','-m','60','-X',m,'-b',RJ,'-H','Accept: application/json','-H','Content-Type: application/json','-H','Origin: '+O,'-w','\n%{http_code}',A+p]
        if b is not None: a+=['-d',json.dumps(b)]
        o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n')
        try: t=json.loads(t)
        except Exception: pass
        c=int(c or 0)
        if c in (0,502,503,504) and m=='GET': time.sleep(1); continue
        break
    if c>=300 and c!=404: print('  !',m,p[:70],c,str(t)[:260])
    return c,t
def login(key='admin',jar=None):
    j=jar or RJ; C=json.load(open('/tmp/cln/cookies-2026-12-29.json'))['sv_sso_session']; open(j,'w').write(f'# Netscape HTTP Cookie File\n{DOM}\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{C}\n')
    r=subprocess.run(['curl','-s','-m','40','-b',j,'-c',j,'-H','Content-Type: application/json','-H','Origin: '+O,'-d',json.dumps({'key':key}),'-w','\n%{http_code}',A+'/api/quick-login'],capture_output=True,text=True).stdout; return r[-3:]
S=json.load(open(D+'s.json')) if os.path.exists(D+'s.json') else {'wo':{}}
def save(): json.dump(S,open(D+'s.json','w'))
W=S['wo']
def setup():
    print('login',login()); L=api('GET','/api/staff/my-workplaces')[1]['data']['collection']; w=next((x for x in L if 'Heavy Duty' in x['name']),L[0]); print(w['name'],w['timezone']); print('loc',api('POST','/api/iam/change-location',{'workplace_id':w['id'],'workplace_timezone':w['timezone']})[0]); S['w']=w['id']; S['tz']=w['timezone']
    if 'co' not in S:
        S['co']=api('POST','/api/customers/create',{'name':'ZZAUTOTEST ShopCoach re-check'})[1]['data']['company_id']; S['ct']=api('POST','/api/contacts/create',{'company_id':S['co'],'first_name':'ZZ','last_name':'Recheck'})[1]['data']['contact_id']
    save()
def mk(keys,veh={'make':'Freightliner','model':'Cascadia','year':'2019'}):
    def one(k):
        v=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-'+k,**{{'make':'maker_name','model':'model_name'}.get(a,a):b for a,b in veh.items()}})[1]['data']['id']
        i=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v,'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; W[k]={'id':i,'n':x.get('number') or x.get('work_order_number'),'veh':v}
    with TP(6) as x: list(x.map(one,[k for k in keys if k not in W]))
    save()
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
    k,ms=a[0],a[1:]; w=W[k]['id']; R=[f'## {k} {W[k]["n"]}']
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
            json.dump(t,open(D+f'api/{k}.json','w')); R.append(f'> {m} [{c} {time.time()-T:.0f}s]')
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
