# plan 1 ready, 2nd message building, edit line n. lat.py key "m1" "m2" '[[line,{edit}],..]'
import sys,json,uuid; ARGS=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
k,m1,m2,E=ARGS[0],ARGS[1],ARGS[2],json.loads(ARGS[3]); w=W[k]['id']; tid=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]['thread']['id']; out=[k+' '+W[k]['n']]
show=lambda p:[f"   {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:40]}|{l.get('state')}|est {l.get('estimate')} tech {l.get('tech_time_hours')}|"+'; '.join(('' if q.get('selected',True) else '-')+f"{q['quantity']}x{q['part_name'][:28]}" for q in l.get('parts') or []) for l in (p.get('proposal') or {}).get('lines',[])]
P=lambda x:max(x.get('plans') or [],key=lambda p:p['created_at'],default=None)
def wait(n=120):
    T=time.time(); time.sleep(3)
    while time.time()-T<n and busy(th(w)[1]): time.sleep(2)
api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m1}); wait(); out+=show(P(th(w)[1]))
api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m2}); T=time.time(); todo=list(E); tried=0
while time.time()-T<90 and todo:
    x=th(w)[1]; p=P(x)
    if not busy(x) and time.time()-T>5: break
    n,e=todo[0]; l=p['proposal']['lines'][n-1]; tk=l.get('progressive_edits'); g=(p.get('turn') or {}).get('build_generation')
    b=dict(e); 
    if 'part' in b: q=next(q for q in l['parts'] if re.search(b['part'],q['part_name'],re.I)); b['part']=q['key'] if tk else q['part_name']; b['part_key']=q['key']
    if tk: b.pop('part_key',None); b.update(build_generation=g,edit_id=str(uuid.uuid4()),field_token=tk.get({'set_hours':'hours','set_tech_time':'tech_time'}.get(e['action'])) or tk.get('parts',{}).get(b.get('part'),{}).get('quantity'))
    else: b['revision']=p['revision']
    r=api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{n}",b); tried+=1
    if tried in(1,) or r[0]==200: out.append(f"{time.time()-T:.0f}s busy={busy(x)} progressive={bool(tk)} {e} -> {r[0]} {str(r[1])[:200] if r[0]!=200 else ''}")
    if r[0]==200: todo.pop(0)
    time.sleep(2)
wait(); out.append(f'> {m2}  (tries {tried}, not done {todo})'); out+=show(P(th(w)[1])); json.dump(th(w)[1],open(D+f'api/{k}.json','w')); print('\n'.join(out),flush=True)
