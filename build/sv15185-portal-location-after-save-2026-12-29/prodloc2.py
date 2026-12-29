import sys,json,time; sys.path.insert(0,'/tmp/sv12577/prod'); import kit
from kit import *
kit.PORT='https://portal.shopview.com'; p=PO('prodcust'); g=p.get('/service-requests'); print(g['comp'],g['url'])
if g['comp']!='ServiceRequests/Index':
    p.clear(); p.get('/login'); p.send('POST','/login',{'email':'<email>','password':open('/tmp/sv12577/prod/pw').read().strip()}) if os.path.exists('/tmp/sv12577/prod/pw') else None
d=p.get('/service-requests/create')['props']; print([(w['name'],w.get('timezone') or w.get('time_zone')) for w in d['workplaces']]); 
A=subprocess.run(['curl','-s','-m','20','-b','/tmp/coach/acc/prod-admin.jar','https://api.shopview.com/api/workplaces'],capture_output=True,text=True).stdout
try:
    j=json.loads(A); j=j.get('data',j); j=j.get('collection',j) if isinstance(j,dict) else j; print([(x.get('name'),x.get('timezone') or x.get('time_zone')) for x in j])
except Exception as e: print('wp',A[:150])
wp=next(w for w in d['workplaces'] if w['name']=='Truck Hill 1')['id']; vid=(d.get('vehicles') or [{}])
import os; co='6c8c88e1-1b08-454c-bb6e-d1f82ad969b3'
v=p.get('/service-requests/create')['props']; ve=[x for x in json.dumps(v).split('"id": "') ][:1]
r=p.send('POST','/service-requests',{'customer_id':co,'vehicle_id':'2a707101-d46e-4ca2-af7f-80acb817f1a4','workplace_id':wp,'description':'ZZAUTOTEST brakes squeak when stopping','service_date':'2027-01-05'},files=[('attachments[]','/tmp/pt/att.png')]); print(r[0],r[2]); open('prodsr2','w').write(r[2])
