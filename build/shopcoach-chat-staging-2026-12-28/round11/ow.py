# order changes behind the chat: line declined / status changed / line renamed on the order, then ask again
import sys; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/ta.py').read().split("for k in KEYS: mk")[0].replace("CF=sys.argv[1]; KEYS=sys.argv[2:]","CF='/tmp/coach/q/ta6.json'; KEYS=['x']"))
C={}; say=lambda *a: print(*a,flush=True)
def cs(k,s): C[k]={'s':s}; return case(k)
def lines(k): return api('GET',f"/api/work-orders/lines/{W[k]['id']}?limit=100")[1]['data']['collection']
def Aa():
    k='dm_o1'; o=cs(k,[['m','Replace the horn and replace the wiper blades.'],['add']]); l=next(x for x in lines(k) if 'orn' in x['line_name']); c,r=api('POST','/api/work-orders/lines/change-status',{'line_id':l['line_id'],'work_order_id':W[k]['id'],'status':'declined'}); o+=f'\nDECLINE {c} {str(r)[:150]}'; return o+'\n'+cs(k,[['m','The customer wants the horn done after all.'],['m','Replace the horn.']])
def Bb():
    k='dm_o2'; o=cs(k,[['m','Replace the starter.']]); c,r=api('POST','/api/work-orders/change-status',{'work_order_id':W[k]['id'],'status':'declined'}); o+=f'\nWO DECLINE {c} {str(r)[:150]}'; o+='\n'+cs(k,[['add'],['m','Also replace the horn.']]); return o
def Gg():
    k='dm_o3'; w=W[k]['id']; t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]; tid=t['thread']['id']; o=f'## {k} {W[k]["n"]}'
    api('POST',f'/api/shopcoach/threads/{tid}/messages',{'content':'Replace the clutch, the turbo and the radiator.'}); time.sleep(9); p=th(w)[1]['plans']; p=p[-1] if p else None; o+=f"\nbefore stop {p and [(l['name'],l['state']) for l in p['proposal']['lines']] if p and p.get('proposal') else p and p['status']}"
    if p: c,r=api('POST',f"/api/shopcoach/plans/{p['id']}/stop",{'revision':p['revision']}); o+=f'\nSTOP {c} {str(r)[:120] if c!=200 else ""}'
    time.sleep(6); t=th(w)[1]; o+='\nafter stop busy='+str(busy(t))+' '+str([(l['name'],l['state'],l.get('estimate')) for l in ((t['plans'][-1].get('proposal') or {}).get('lines') or [])]); o+='\n'+cs(k,[['m','Replace the horn.'],['add']]); return o
if not os.path.exists('/tmp/coach/q/.in'): setup()
mk(['dm_o1','dm_o2','dm_o3'])
with TP(3) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(g) for g in (Aa,Bb,Gg)]): say(f.result() if not f.exception() else 'ERR '+repr(f.exception()))
