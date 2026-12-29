import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
N={'S-77541':'Customer declined the slack adjusters.','S-77430':'Customer declined the drag link.','S-78212':'Customer declined the serpentine belt.','S-77945':'Customer declined the spark plugs and wires.','S-76561':'Customer declined the fan belt.','S-81345':'Customer declined the belt.'}
I={v['n']:v['id'] for v in W.values()}
def sh(p): return [(l['name'][:40],l['state'],l['selected'],[('' if q.get('selected',True) else '-')+f"{q['quantity']}x{q['part_name'][:28]}" for q in l.get('parts') or []]) for l in p['proposal']['lines'] if l['state']!='removed']
def go(n):
    w=I[n]; t=th(w)[1]; p=max(t['plans'],key=lambda p:p['created_at']); o=[f"## {n} {p['status']} {w}",'  before '+str(sh(p))]
    if p['status']!='ready' or p.get('added'): return '\n'.join(o+['  not open'])
    b={x['id'] for x in msgs(t['thread']['id'])}; c,r=api('POST',f"/api/shopcoach/threads/{t['thread']['id']}/messages",{'content':N[n]}); T=time.time(); time.sleep(3)
    while time.time()-T<45:
        c2,t=th(w)
        if c2==200 and not busy(t): break
        time.sleep(2)
    p=max(t['plans'],key=lambda p:p['created_at']); return '\n'.join(o+[f'  > {N[n]} {c}']+['  SC '+re.sub(r'\s+',' ',str(x.get('text') or x.get('content')))[:200] for x in msgs(t['thread']['id']) if x['id'] not in b and x.get('author_type')!='user']+['  after '+str(sh(p))])
with TP(6) as x:
    for r in x.map(go,N): print(r,flush=True)
