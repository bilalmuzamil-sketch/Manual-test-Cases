import sys,os,json,time; os.chdir('/tmp/sv12577s'); sys.path.insert(0,'/tmp/sv12577s'); import lib; from lib import *
lib.J='/tmp/sv12577s/jar_c4.txt'; open(lib.J,'w').write('# Netscape HTTP Cookie File\n'+f'.staging.shopview.com\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{C["sv_sso_session"]}\n'); os.chmod(lib.J,0o600)
r=lib.api('POST','/api/login',{'username':'<qa-lead alias>','password':open('pw').read().strip()},save=True); print('login',r[0]); T='cf5a19fb-9d9a-4313-88f3-dcd23b88d0ca'; print(lib.api('POST','/api/iam/change-location',{'workplace_id':T,'workplace_timezone':'America/Chicago'},save=True)[0])
A=lib.api; c=A('POST','/api/customers/create',{'name':'ZZAUTOTEST Old Coach'}); c=c[1]['data']['company_id']; ct=A('POST','/api/contacts/create',{'company_id':c,'first_name':'Old','last_name':'Coach'})[1]['data']['contact_id']; O=[]
for u in ('OC-1','OC-2'):
    v=A('POST','/api/vehicles/create',{'company_id':c,'customer_id':ct,'unit':u,'make':'Freightliner','model':'Cascadia','year':'2019'})[1]['data']['id']; w=A('POST','/api/work-orders/create',{'company_id':c,'customer_id':ct,'vehicle_id':v,'workplace_id':T,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True}); O.append(w[1]['data']['work_order_id']); print(w[0])
json.dump(O,open('/tmp/coach/us_wo.json','w'))
