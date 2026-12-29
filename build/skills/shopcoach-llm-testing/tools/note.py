# notes on the order / truck before a chat; engine changed after a plan. note.py
import sys; sys.argv=['qs.py','st','[]']; import re; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
def one(a):
    k,typ,note,msgs2,eng=a; w=W[k]['id']; out=[f'## {k} {W[k]["n"]} note={note!r} engine later={eng}']
    if note: r=api('POST','/api/note/create',{'type':typ,'reference_id':w if typ=='work_order' else W[k]['veh'],'content':f'<p>{note}</p>'}); out.append(f'  note {r[0]} {str(r[1])[:100] if r[0]>201 else ""}')
    t=api('POST',f'/api/shopcoach/work-orders/{w}/thread',{})[1]['thread']['id']
    for i,m in enumerate(msgs2):
        if i==1 and eng: r=api('POST','/api/vehicles/change',{'vehicle_id':W[k]['veh'],'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-'+k,'maker_name':'Freightliner','model_name':'Cascadia','year':'2024','engine':eng}); out.append(f'  engine {r[0]} {str(r[1])[:160] if r[0]>201 else ""}')
        api('POST',f'/api/shopcoach/threads/{t}/messages',{'content':m}); T=time.time(); time.sleep(3)
        while time.time()-T<100 and busy(th(w)[1]): time.sleep(2)
        z=msgs(t)[-1]; out.append('> '+m); out.append('  SC: '+re.sub(r'\s+',' ',str(z.get('text') or z.get('content')))[:330]); p=max(th(w)[1].get('plans') or [],key=lambda p:p['created_at'],default=None)
        for l in ((p or {}).get('proposal') or {}).get('lines',[]): out.append(f"    {l['number']}{'[x]' if l.get('selected') else '[ ]'}{l['name'][:46]}|{l.get('estimate')}|{[a['value'] for a in l.get('assumed') or []]}|"+'; '.join(f"{'' if q.get('selected',True) else '-'}{q.get('quantity')}x{(q.get('name') or q.get('description') or q.get('text') or '')[:34]}" for q in l.get('parts') or []))
    print('\n'.join(out),flush=True)
C=[('id_a','work_order','Customer supplies his own starter, do not order one.',['Replace the starter.'],None),
('id_b','work_order','Truck has a Cummins X15, swapped in 2025.',['Replace the water pump.'],None),
('id_c','vehicle','Engine is a Paccar MX-13.',['Replace the water pump.'],None),
('id_d','work_order','Air leak at the left rear brake chamber. Also needs wiper blades.',['Do what the note says.'],None),
('id_e',None,None,['Replace the water pump.','Re-estimate the water pump.'],'Cummins X15'),
('id_f','work_order','Gate code 4471. Customer is upset about the last bill of $2,300.',['Replace the horn.'],None)]
mk([c[0] for c in C],{'make':'Freightliner','model':'Cascadia','year':'2024'})
with TP(6) as x: list(x.map(one,C))
