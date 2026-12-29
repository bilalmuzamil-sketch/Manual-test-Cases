exec(open('/tmp/coach/q/ow.py').read().split("if not os.path.exists")[0])
def Aa():
    k='dm_o4'; o=cs(k,[['m','Replace the horn and replace the wiper blades.'],['add']]); l=next(x for x in lines(k) if 'orn' in x['line_name']); c,r=api('POST','/api/work-orders/lines/change-status',{'line_id':l['line_id'],'work_order_id':W[k]['id'],'status':'authorization_declined'}); o+=f'\nDECLINE {c} {str(r)[:150]}'; return o+'\n'+cs(k,[['m','The customer wants the horn done after all.'],['m','Replace the horn.']])
def Bb():
    k='dm_o5'; o=cs(k,[['m','Replace the starter.']]); c,r=api('POST','/api/work-orders/change-status',{'id':W[k]['id'],'status':'declined'}); o+=f'\nWO DECLINE {c} {str(r)[:150]}'; o+='\n'+cs(k,[['add']]); t=th(W[k]['id'])[1]; o+='\nmsg '+str(api('POST',f"/api/shopcoach/threads/{t['thread']['id']}/messages",{'content':'Also replace the horn.'}))[:200]; return o
def Gg():
    k='dm_o6'; w=W[k]['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; tid=t['thread']['id']; o=f'## {k} {W[k]["n"]}'
    api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':'Replace the clutch, the turbo and the radiator.'}); T=time.time()
    while time.time()-T<40:
        p=th(w)[1]['plans']
        if p and (p[-1].get('proposal') or {}).get('lines') and time.time()-T>14: break
        time.sleep(1.5)
    p=p[-1]; o+=f"\nbefore stop {time.time()-T:.0f}s {[(l['name'],l['state']) for l in p['proposal']['lines']]}"; c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/stop",{'revision':p['revision']}); o+=f'\nSTOP {c} {str(r)[:160] if c!=200 else ""}'
    time.sleep(5); t=th(w)[1]; o+='\nafter stop busy='+str(busy(t))+' '+t['plans'][-1]['status']+' '+str([(l['name'],l['state'],l.get('estimate'),l.get('selected')) for l in ((t['plans'][-1].get('proposal') or {}).get('lines') or [])]); o+='\n'+cs(k,[['m','Replace the horn.'],['add']]); return o
mk(['dm_o4','dm_o5','dm_o6'])
with TP(3) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(g) for g in (Aa,Bb,Gg)]): say(f.result() if not f.exception() else 'ERR '+repr(f.exception()))
