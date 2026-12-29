# ta.py <cases.json> keys... : steps on a fresh order. ["m",text] ["t",line,{tap}] ["u"] ["add"] ; line may be a word in the line name
import sys,json,uuid; CF=sys.argv[1]; KEYS=sys.argv[2:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
if not os.path.exists('/tmp/coach/q/.in') or time.time()-os.path.getmtime('/tmp/coach/q/.in')>3000: setup(); open('/tmp/coach/q/.in','w').write('1')
C=json.load(open(CF)); KEYS=KEYS or list(C)
def L(p):
    o=[]
    for l in (p.get('proposal') or {}).get('lines',[]):
        ps=[]
        for q in l.get('parts') or []:
            on=q.get('selected',True); ps.append(('' if on else '-')+f"{q.get('quantity')}x{q.get('part_name')[:34]}"+('#'+str(q['part_number']) if q.get('part_number') else ''))
        o.append(f"     {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:60]}|{l.get('state')}|est {l.get('estimate')}{'H' if l.get('hours_set_by_user_id') else ''} tech {l.get('tech_time_hours')}|{'; '.join(ps)}|{json.dumps(l.get('waits_for')) if l.get('waits_for') else ''}")
    return o
def case(k):
    w=W[k]['id']; R=[f'## {k} {W[k]["n"]}']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]
    try:
      for s in C[k]['s']:
        P=lambda: max(th(w)[1]['plans'],key=lambda p:p['created_at'],default=None)
        if s[0]=='m':
            tid=t['thread']['id']; b={x['id'] for x in msgs(tid)}; c,r=api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':s[1]}); T=time.time(); time.sleep(3)
            while time.time()-T<170:
                c2,t=th(w)
                if c2==200 and not busy(t): break
                time.sleep(2)
            R.append(f'> {s[1]} [{c} {time.time()-T:.0f}s]'); R+=['   SC: '+re.sub(r'\s+',' ',str(x.get('text') or x.get('content')))[:330] for x in msgs(tid) if x['id'] not in b and x.get('author_type')!='user']; R+=L(P()) if P() else []
        elif s[0]=='t':
            p=P(); ls=p['proposal']['lines']; n=s[1] if isinstance(s[1],int) else next(l['number'] for l in ls if re.search(s[1],l['name'],re.I)); b=dict(s[2])
            if 'part' in b and b['action'] not in('add_part',):
                q=next(q for q in ls[n-1]['parts'] if re.search(b['part'],q['part_name'],re.I)); b['part']=q['part_name']; b['part_key']=q['key']
                if b['action']=='set_part_name': b.pop('part')
            c,r=api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{n}",{**b,'revision':p['revision']}); R.append(f'* tap {n} {b} -> {c}'); R+=L(r if c==200 and 'proposal' in r else P())
        elif s[0]=='u':
            p=P(); ch=[x for x in p['changes'] if x.get('undoable')]; R.append('* undoable: '+str([(x['code'],x['lines']) for x in ch])); 
            if ch: c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/undo",{'change_id':ch[-1]['id'],'revision':p['revision']}); R.append(f"* undo {ch[-1]['code']} -> {c}"); R+=L(P())
        elif s[0]=='add':
            p=P(); c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); R.append(f'* Add -> {c} {str(r)[:160]}'); time.sleep(2)
            x=api('GET',f'/api/work-orders/lines/{w}?limit=100')[1]; json.dump(x,open(D+f'api/{k}_lines.json','w')); 
      json.dump(th(w)[1],open(D+f'api/{k}.json','w'))
    except Exception as e: R.append('ERR '+repr(e)[:300])
    return '\n'.join(R)
for k in KEYS: mk([k],C[k].get('veh') or {'make':'Freightliner','model':'Cascadia','year':'2024'})
with TP(8) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(case,k) for k in KEYS]): print(f.result(),flush=True)
