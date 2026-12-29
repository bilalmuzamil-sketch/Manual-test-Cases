# plan, Add, wait until the Add is finished, then a new message. after.py key "first" "second"
import sys; k,a,b=sys.argv[1:4]; sys.argv=['qs.py','st','[]']; import re,uuid; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
w=W[k]['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]['thread']['id']; out=[f'## {k} {W[k]["n"]}']
def wait():
    T=time.time(); time.sleep(3)
    while time.time()-T<100 and busy(th(w)[1]): time.sleep(2)
def lines(): return [l['line_name'] for l in api('GET',f'/api/work-orders/lines/{w}?limit=50')[1]['data']['collection']]
def show():
    z=msgs(t)[-1]; out.append('  SC: '+re.sub(r'\s+',' ',str(z.get('text') or z.get('content')))[:260]); ps=sorted(th(w)[1]['plans'],key=lambda p:p['created_at']); out.append(f'  plans {len(ps)} '+' / '.join(f"{p.get('state') or p.get('status')}:"+','.join(l['name'] for l in p['proposal']['lines']) for p in ps)); return ps[-1]
api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':a}); wait(); p=show(); r=api('POST',f"/api/shopcoach/plans/{p['id']}/commit",{'revision':p['revision'],'addAttemptId':str(uuid.uuid4())}); out.append(f'  Add {r[0]}')
T=time.time()
while time.time()-T<30 and not lines(): time.sleep(1)
out.append(f'  on order after {time.time()-T:.0f}s {lines()}'); time.sleep(12); out.append('> '+b); r=api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':b}); wait(); show(); print('\n'.join(out),flush=True)
