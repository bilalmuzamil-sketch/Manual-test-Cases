# edit drafts while the others are still being built. prog.py key "message" '[[line,action,part_regex|null,value],...]' [stop_after_first]
import sys,json,uuid; ARGS=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
k,m,E=ARGS[0],ARGS[1],json.loads(ARGS[2]); mk([k],{'make':'Freightliner','model':'Cascadia','year':'2024'}); w=W[k]['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; tid=t['thread']['id']; print(k,W[k]['n'])
show=lambda p:[f"{l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:40]}|{l.get('state')}|est {l.get('estimate')} tech {l.get('tech_time_hours')}|"+'; '.join(('' if q.get('selected',True) else '-')+f"{q['quantity']}x{q['part_name'][:28]}" for q in l.get('parts') or []) for l in (p.get('proposal') or {}).get('lines',[])]
api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m}); T=time.time(); todo=list(E); first=True
while time.time()-T<150:
    c,x=th(w); ps=x.get('plans') or [] if c==200 else []; p=max(ps,key=lambda p:p['created_at'],default=None)
    if p:
        ls=(p.get('proposal') or {}).get('lines',[])
        if first and any(l.get('state')=='done' for l in ls) and busy(x):
            first=False; json.dump(p,open(f'/tmp/coach/q/st/api/{k}_building.json','w')); print(round(time.time()-T),'s turn',p.get('turn'),(ls[0].get('progressive_edits') or 'no offers'))
        for e in list(todo):
            n,a,pt,v=e
            if n<=len(ls) and ls[n-1].get('state')=='done' and busy(x):
                l=ls[n-1]; tok=l.get('progressive_edits') or {}; b={'action':a,'build_generation':(p.get('turn') or {}).get('build_generation'),'edit_id':str(uuid.uuid4())}
                f={'set_hours':'hours','set_tech_time':'tech_time','set_part_quantity':'quantity','select_part':'quantity' if v is False else 'include'}[a]
                if pt:
                    q=next((q for q in l['parts'] if re.search(pt,q['part_name'],re.I)),None)
                    if not q: print('no part',pt); todo.remove(e); continue
                    b['part']=q['key']; b['quantity' if a=='set_part_quantity' else 'selected']=v; b['field_token']=(tok.get('parts',{}).get(q['key'],{}) or q.get('field_tokens') or {}).get(f)
                else: b['value']=v; b['field_token']=tok.get(f)
                r=api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{n}",{z:y for z,y in b.items() if y is not None}); print(round(time.time()-T),'s',e,r[0],str(r[1])[:220] if r[0]!=200 else ''); todo.remove(e)
        if not busy(x) and time.time()-T>4: break
    time.sleep(.7)
print(round(time.time()-T),'s end, not done:',todo); c,x=th(w); p=max(x['plans'],key=lambda p:p['created_at']); print('\n'.join(show(p))); json.dump(x,open(f'/tmp/coach/q/st/api/{k}.json','w'))
