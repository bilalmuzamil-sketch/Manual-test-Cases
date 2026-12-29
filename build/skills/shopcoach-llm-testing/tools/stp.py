# edit a ready draft while others build, press Stop at once, then the follow-up messages. stp.py key "msg" '{"action":"set_hours","value":6}' "after1" ...
import sys,json,uuid; ARGS=sys.argv[1:]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
k,m,e=ARGS[0],ARGS[1],json.loads(ARGS[2]); w=W[k]['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; tid=t['thread']['id']; out=[k+' '+W[k]['n']]
show=lambda p:[f"   {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:40]}|{l.get('state')}|est {l.get('estimate')} tech {l.get('tech_time_hours')}|"+'; '.join(('' if q.get('selected',True) else '-')+f"{q['quantity']}x{q['part_name'][:28]}" for q in l.get('parts') or []) for l in (p.get('proposal') or {}).get('lines',[])]
P=lambda x:max(x.get('plans') or [],key=lambda p:p['created_at'],default=None)
api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':m}); T=time.time(); done=False
while time.time()-T<100 and not done:
    x=th(w)[1]; p=P(x); ls=((p or {}).get('proposal') or {}).get('lines',[])
    for l in ls:
        if l.get('state')=='done' and busy(x):
            tk=l.get('progressive_edits') or {}; b={'action':e['action'],'build_generation':p['turn']['build_generation'],'edit_id':str(uuid.uuid4())}
            if 'part' in e:
                q=next((q for q in l['parts'] if re.search(e['part'],q['part_name'],re.I)),None)
                if not q: continue
                f='include' if e['action']=='select_part' else 'quantity'; b.update(part=q['key'],field_token=tk.get('parts',{}).get(q['key'],{}).get(f)); b['selected' if f=='include' else 'quantity']=e['value']
            else: b.update(value=e['value'],field_token=tk.get({'set_hours':'hours','set_tech_time':'tech_time'}[e['action']]))
            r=api('PATCH',f"/api/shopcoach/plans/{p['id']}/lines/{l['number']}",b); s=api('POST',f"/api/shopcoach/plans/{p['id']}/stop",{'build_generation':b['build_generation'],'turn_id':p['turn'].get('message_id')}) if e.get('stop',True) else ('no stop',''); out.append(f"{time.time()-T:.0f}s edit line {l['number']} {l['name'][:30]} -> {r[0]}, stop -> {s[0]} {str(s[1])[:120] if s[0]!=200 else ''}"); done=True; break
    time.sleep(.5)
def wait():
    T=time.time(); time.sleep(3)
    while time.time()-T<120 and busy(th(w)[1]): time.sleep(2)
wait(); x=th(w)[1]; out+=show(P(x)); out.append('   SC: '+str((msgs(tid) or [{}])[-1].get('text') or (msgs(tid) or [{}])[-1].get('content'))[:260])
for a in ARGS[3:]:
    b4={z['id'] for z in msgs(tid)}; c,_=api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':a}); wait(); out.append(f'> {a} [{c}]'); out+=['   SC: '+re.sub(r'\s+',' ',str(z.get('text') or z.get('content')))[:260] for z in msgs(tid) if z['id'] not in b4 and z.get('author_type')!='user']+show(P(th(w)[1]))
json.dump(th(w)[1],open(D+f'api/{k}.json','w')); print('\n'.join(out),flush=True)
