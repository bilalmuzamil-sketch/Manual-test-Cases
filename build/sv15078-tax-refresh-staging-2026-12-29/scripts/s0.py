import sys; sys.path.insert(0,'/tmp/t78'); from t import *
s=S(sys.argv[1]); print(s.E,'login',s.login(),[x['name'] for x in s.W][:12]); T=s.taxes(); print(len(T),'taxes, free',sum(x['isDeletable'] for x in T),'ZZ',[x['name'] for x in T if x['name'].startswith('ZZ')][:10]); print('default',[(x['name'],x['isDeletable']) for x in T if x['isDefault']])
R=s.R
if 'A' not in R['co']:
    for k in 'AB': R['co'][k]=s.api('POST','/api/customers/create',{'name':f'ZZAUTOTEST SV-15078 {k}'})[1]['data']['company_id']
    for k in 'AB':
        R['ct'+k]=s.api('POST','/api/contacts/create',{'company_id':R['co'][k],'first_name':'ZZ','last_name':'Tax'+k})[1]['data']['contact_id']; R['veh'+k]=s.api('POST','/api/vehicles/create',{'company_id':R['co'][k],'customer_id':R['ct'+k],'unit':'ZZ-78'+k})[1]['data']['id']
s.save()
for i in range(1,13):
    n=f'ZZ78 QA Tax {i:02d}'
    if n not in R['tax']:
        x=next((x for x in T if x['name']==n),None) or s.mktax(n,i)[1]; R['tax'][n]=x['id'] if 'id' in x else (x['data'].get('id') or x['data'].get('tax_id') or x['data'])
s.save(); print(list(R['tax'].items())[:2])
for k,n in (('X',1),('Y',2),('Z',3)):
    if k not in R['adr']:
        c,r=s.api('POST',f"/api/customers/{R['co']['A']}/ship-to-addresses",{'name':f'ZZ78 Yard {k}','address_1':{'X':'10','Y':'20','Z':'30'}[k]+' Main St','city':'Calgary','state_or_province':'Alberta','postal_code':'T2P 1A1','country_code':'CA','tax_id':R['tax'][f'ZZ78 QA Tax {n:02d}']}); print(c,str(r)[:200]); 
        if c<300: R['adr'][k]=r['data']['id']
s.save()
if 'main' not in R['wo']: R['wo']['main']=s.wo(R['co']['A'],R['ctA'],R['vehA']); s.save()
for a in ('X','Y',None):
    c,r=s.api(*s.shipto(R['wo']['main'],R['adr'].get(a) if a else None)); print('ship',a,c,round(s.t,2))
v=s.view(R['wo']['main']); print({k:v[k] for k in v if 'ship' in k.lower() or 'tax' in k.lower() or 'number' in k})
