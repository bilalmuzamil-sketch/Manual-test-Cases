exec(open('/tmp/t78/flags.py').read())
nt=len(s.taxes()); 
def rec(k,v):
    q=[b for _,b in v]; l=f"{time.strftime('%FT%TZ',time.gmtime())}|st|{nt}|{k}|median {st.median(q):.2f}|max {max(q):.2f}|n {len(q)}|codes {sorted({a for a,_ in v})}|{' '.join(f'{x:.2f}' for x in q)}"; print(l,flush=True); open('/tmp/t78/times.txt','a').write(l+'\n')
if sys.argv[1]=='a':
    c,r=s.api('POST',f'/api/customers/{A}/default-ship-to',{'default_ship_to_address_id':R['adr']['X']}); print('default ship to',c)
    n=[];d=[];ids=[]
    for i in range(6):
        c,r=s.api('POST','/api/work-orders/create',{'company_id':A,'customer_id':R['ctA'],'vehicle_id':R['vehA'],'workplace_id':R['w'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); n.append((c,s.t)); ids.append(r['data']['work_order_id'])
    print('ship to on the new one:',(s.view(ids[0])['ship_to'] or {}).get('name')); chk('six new work orders with the default Ship To',{'01'})
    for i in ids: c,_=s.api('POST','/api/work-orders/delete',{'work_order_id':i}); d.append((c,s.t))
    chk('all six deleted',set()); s.api('POST',f'/api/customers/{A}/default-ship-to',{'default_ship_to_address_id':None}); rec('newwo',n); rec('delwo',d)
if sys.argv[1]=='b':
    w=R['wo']['inv']; iv=R['inv']; c_=[];v_=[]
    for i in range(6): 
        c,_=s.api('POST','/api/invoices/reverse-invoice',{'id':iv}); v_.append((c,s.t)); c,r=s.api('POST','/api/invoices/create',{'work_order_id':w}); c_.append((c,s.t)); iv=r['data'].get('invoice_id') or iv
    R['inv']=iv; s.save(); rec('reverse',v_); rec('invoice',c_)
if sys.argv[1]=='c':
    L=next(x for x in s.api('GET','/api/workplaces')[1]['data']['collection'] if x['name']=='ZZAUTOTEST Spare Location'); q=[]
    try:
        for i in range(6): t={'id':tid['09'],'name':'ZZ78 QA Tax 09'} if i%2==0 else L['tax']; c,_=s.api('POST','/api/workplaces/change',{**L,'workplace_id':L['id'],'tax':t,'another':False}); q.append((c,s.t))
    finally: s.api('POST','/api/workplaces/change',{**L,'workplace_id':L['id'],'another':False})
    rec('location',q)
