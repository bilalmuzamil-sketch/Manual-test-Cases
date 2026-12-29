exec(open('/tmp/t78/flags.py').read())
chk('start (work order ships to X = 01)',{'01'}); L=s.api('GET',f'/api/customers/{A}/ship-to-addresses')[1]['data']; a=next(x for x in L if x['id']==R['adr']['X'])
b={k:a.get(k) for k in('name','address_1','address_2','city','state_or_province','postal_code','country_code','phone')}
U=f"/api/customers/{A}/ship-to-addresses/{a['id']}/change"
c,r=s.api('POST',U,b|{'tax_id':tid['10'],'update_open_document_ids':[W]},q=True); print('saved address to 10 + Update All',c,round(s.t,2),str(r)[:160]); print('work order tax:',(s.view(W)['tax']or{}).get('name')); chk('after Update All',{'10'})
c,r=s.api('POST',U,b|{'tax_id':tid['01']},q=True); print('saved address back to 01, open work order not updated',c,round(s.t,2),(s.view(W)['tax']or{}).get('name')); chk('after changing only the saved address',{'10'})
ship(W,None); chk('Ship To cleared',set())
q=[]
for i in range(5):
    r=s.mktax(f'ZZ78 QA temp {i}',1); q.append(round(s.t,2))
ids=[x['id'] for x in s.taxes() if x['name'].startswith('ZZ78 QA temp')]; d=[]
for i in ids+[tid['12']]: d.append((s.api('DELETE','/api/taxes/'+i)[0],round(s.t,2)))
print('create tax',q,'delete unused',d); chk('end',set())
