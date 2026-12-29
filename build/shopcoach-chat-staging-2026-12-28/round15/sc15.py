# plan is open, then the work order changes, then Add
import sys,json,uuid; KEYS=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
can=api('GET','/api/work-orders/canned-lines?page=1&limit=20')[1]; J=json.dumps(can); cl=(can.get('data') or {}).get('collection') or can.get('collection') or []; CID=cl[0].get('id') or cl[0].get('canned_line_id'); print('canned',cl[0].get('canned_line_name') or list(cl[0])[:8],CID)
def lines(w): return [x.get('name') or x.get('line_name') or x.get('title') for x in (lambda d:(d.get('data') or d).get('collection') or [])(api('GET',f'/api/work-orders/lines/{w}?limit=100')[1])]
def canned(w): return api('POST',f'/api/work-orders/{w}/lines/create-from-canned-line',{'canned_line_id':CID,'status':'authorized'})[0]
def say(w,t,m):
    api('POST',f"/api/shopcoach/threads/{t['thread']['id']}/messages",{'content':m}); time.sleep(3); T=time.time()
    while time.time()-T<120:
        c,t=th(w)
        if c==200 and not busy(t): return t
        time.sleep(2)
def add(w,R):
    p=max(th(w)[1]['plans'],key=lambda p:p['created_at']); c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4()),**({'noticeMessageId':p['add_check']['notice_message_id']} if (p.get('add_check') or {}).get('anyway') else {})}); R.append(f'  Add -> {c} {json.dumps({k:v for k,v in r.items() if k!='plan'})[:420] if c!=200 else "ok "+json.dumps({k:v for k,v in (r.get("data") or r).items() if k!="plan"})[:200]}'); time.sleep(2); R.append('  lines '+str(lines(w)))
ST=lambda w,s: api('POST','/api/work-orders/change-status',{"id":w,"status":s})
def case(k):
    w=W[k]['id']; R=[f'## {k} {W[k]["n"]}']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; a=k.split('_')[1]
    try:
        t=say(w,t,'Replace the alternator. Replace the horn.')
        if a=='a': R.append(f'  canned line added {canned(w)}'); add(w,R); add(w,R)
        if a=='b': R.append(f'  canned line added {canned(w)}'); say(w,t,'Make the horn 2 hours.'); add(w,R); add(w,R)
        if a=='c': R.append(f'  canned {canned(w)}'); add(w,R); R.append(f'  canned again {canned(w)}'); add(w,R); add(w,R)
        if a=='d': R.append('  complete '+str(ST(w,'complete'))[:200]); add(w,R)
        if a=='h': R.append(f'  canned {canned(w)}'); add(w,R); R.append(f'  canned again {canned(w)}'); add(w,R); R.append(str(max(th(w)[1]['plans'],key=lambda p:p['created_at']).get('add_check'))[:300]); add(w,R)
        if a=='e': R.append('  declined '+str(ST(w,'declined'))[:200]); add(w,R)
        if a=='f': R.append('  on hold '+str(ST(w,'on_hold'))[:200]); add(w,R)
        if a=='g': R.append(f'  canned {canned(w)}'); t=say(w,t,'Replace the starter.'); add(w,R)
    except Exception as e: R.append('ERR '+repr(e)[:200])
    return '\n'.join(R)
mk(KEYS,{'make':'Freightliner','model':'Cascadia','year':'2024'})
with TP(7) as x:
    for r in x.map(case,KEYS): print(r,flush=True)
