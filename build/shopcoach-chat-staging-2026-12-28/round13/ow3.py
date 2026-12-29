exec(open('/tmp/coach/q/ow.py').read().split("def Aa():")[0])
def ln(k,w): return next(x for x in lines(k) if w in x['line_name'].lower())
def A1():
    k='do_s'; o=cs(k,[['m','Replace the horn and replace the wiper blades.'],['add']]); l=ln(k,'horn'); c,r=api('POST','/api/work-orders/lines/delete',{'line_id':l['line_id'],'work_order_id':W[k]['id']}); o+=f'\nDELETE LINE {c} {str(r)[:120]} left {[x["line_name"] for x in lines(k)]}'; return o+'\n'+cs(k,[['m','Replace the horn.'],['add']])+f'\nNOW {[x["line_name"] for x in lines(k)]}'
def A2():
    k='do_t'; o=cs(k,[['m','Replace the horn and replace the wiper blades.'],['add']]); l=ln(k,'horn'); c,r=api('POST','/api/work-orders/split',{'ids':[l['line_id']],'work_order_id':W[k]['id'],'id':W[k]['id']}); o+=f'\nSPLIT {c} {str(r)[:200]}'; n=((r or {}).get('data') or r or {}).get('id') if isinstance(r,dict) else None
    o+=f' left {[x["line_name"] for x in lines(k)]}'; o+='\n'+cs(k,[['m','Replace the horn.']])
    if n: W['do_t2']={'id':n,'n':'split of '+W[k]['n'],'veh':W[k].get('veh')}; o+=f"\nNEW ORDER {[x['line_name'] for x in lines('do_t2')]}\n"+cs('do_t2',[['m','Replace the horn.'],['m','Replace the wiper blades.'],['m','What did we already add?']]); 
    for q in (k,'do_t2'):
        if q in W: c,r=api('GET',f"/api/shopcoach/work-orders/{W[q]['id']}/line-records"); o+=f'\nRECORDS {q} {c} {str(r)[:300]}'
    return o
def A3():
    k='do_m'; o=cs(k,[['m','Replace the starter.'],['add']]); l=lines(k)[0]; c,r=api('POST','/api/work-orders/delete',{'work_order_id':W[k]['id']}); o+=f'\nDELETE ORDER {c} {str(r)[:120]}'; c,t=th(W[k]['id']); o+=f'\nTHREAD {c} {str(t)[:200]}'; return o
def A4():
    k='do_u'; o=cs(k,[['m','Replace the alternator and replace the starter.'],['t','alternator',{'action':'select_line','selected':False}],['add'],['m','Now add the alternator.'],['m','Replace the alternator.'],['add']]); return o+f'\nNOW {[(x["line_name"],x.get("time_estimate")) for x in lines(k)]}'
mk(['do_s','do_t','do_u'])
with TP(4) as x:
    from concurrent.futures import as_completed
    for f in as_completed([x.submit(g) for g in (A1,A2,A4)]): say(f.result() if not f.exception() else 'ERR '+repr(f.exception()))
