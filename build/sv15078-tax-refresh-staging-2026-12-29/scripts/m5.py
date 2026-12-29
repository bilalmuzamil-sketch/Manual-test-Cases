exec(open('/tmp/t78/flags.py').read())
if '12' not in tid or tid['12'] not in {x['id'] for x in s.taxes()}:
    r=s.mktax('ZZ78 QA Tax 12',12); x=next(x for x in s.taxes() if x['name']=='ZZ78 QA Tax 12'); R['tax']['ZZ78 QA Tax 12']=tid['12']=x['id']; mine.add(x['id']); s.save(); print('new tax made in',round(s.t,2),'free:',x['isDeletable'])
chk('start',set()); ship(W,'X')
def put(n,name): x=next(x for x in s.taxes() if x['id']==tid[n]); return ok(s.api('POST','/api/taxes/'+tid[n],{'name':name,'isEnabledLabor':True,'isEnabledParts':True,'isEnabledShopSupplies':True,'isDefault':False,'rates':x['rates']}),'ren')
put('12','ZZ78 QA Tax 12 Renamed'); print('rename took',round(s.t,2)); chk('unused tax 12 renamed',{'01'}); put('01','ZZ78 QA Tax 01 b'); chk('used tax 01 renamed: stays in use, date moves for 01 (it was edited)',{'01'}); put('01','ZZ78 QA Tax 01')
adr=[x for x in s.api('GET',f'/api/customers/{A}/ship-to-addresses')[1]['data'].get('collection',[]) if x['id']==R['adr']['X']]; print(str(adr)[:300]); a=adr[0]
body=lambda t:{k:a.get(k) for k in('name','address_1','address_2','city','state_or_province','postal_code','country_code','phone')}|{'tax_id':tid[t]}
c,r=s.api('POST',f"/api/customers/{A}/ship-to-addresses/{a['id']}",body('10')|{'update_open_documents':True},q=True); print('address change',c,round(s.t,2),str(r)[:250]); chk('saved address X now has 10 (open work order?)',{'10'})
c,r=s.api('DELETE','/api/taxes/'+tid['12'],q=True); print('delete unused 12 Renamed',c)
