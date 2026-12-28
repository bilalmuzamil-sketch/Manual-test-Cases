import sys,json; sys.path.insert(0,'/tmp/sv12577/prod'); import pl, kit
from kit import *
kit.PORT='https://portal.shopview.com'; AJ='/tmp/coach/acc/prod-admin.jar'; ad=lambda m,p,b=None: pl.curl(m,pl.A+p,b,AJ); co='6c8c88e1-1b08-454c-bb6e-d1f82ad969b3'; ct='8ee9b897-ac3b-4143-83fe-96da2a034b2c'
for f in ('/tmp/sv12577/prod/pw','/tmp/sv12577/pw'):
    p=PO('prodcust'); p.clear(); p.get('/login'); r=p.send('POST','/login',{'email':'<email>','password':open(f).read().strip()}); g=p.get('/service-requests'); print(r[0],r[2],g['url'],g['comp'],(g['props'].get('tenant') or {}).get('name')); 
    if g['comp']=='ServiceRequests/Index': break
else: sys.exit()
v=ad('POST','/api/vehicles/create',{'company_id':co,'customer_id':ct,'unit':'ZZ-LOC1'}); print(v[0],str(v[1])[:120]); vid=v[1]['data']['id']; import time; time.sleep(3)
d=p.get('/service-requests/create')['props']; print([ (w['id'],w['name']) for w in d.get('workplaces',[])][:3]); wp=d['workplaces'][0]['id']
r=p.send('POST','/service-requests',{'customer_id':co,'vehicle_id':vid,'workplace_id':wp,'description':'ZZAUTOTEST location check','service_date':'2027-01-05'},files=[('attachments[]','/tmp/pt/att.png')]); print(r[0],r[2],str(r[1])[:200] if not r[2] else ''); print(r[2]); open('/tmp/pt/prodsr','w').write(r[2])
