import json,subprocess,sys,os,time
E=sys.argv[1]; A={'prod':'https://api.shopview.com','staging':'https://api.staging.shopview.com'}[E]; J=f'/tmp/sv14735/{E}.jar'; out=f'/tmp/sv14735/{E}.json'
def api(m,p,b=None):
    a=['curl','-s','-g','-m','60','-X',m,'-b',J,'-c',J,'-H','Accept: application/json','-H','Content-Type: application/json','-H',f'Origin: {A.replace("api.","app.")}','-w','\n%{http_code}',A+p]
    if b is not None: a+=['-d',json.dumps(b)]
    o=subprocess.run(a,capture_output=True,text=True).stdout; t,_,c=o.rpartition('\n')
    try:t=json.loads(t)
    except Exception:pass
    c=int(c or 0)
    if c>=300: print('  !',m,p[:70],c,str(t)[:220])
    return c,t
os.umask(0o077)
if E=='staging':
    sys.path.insert(0,'/tmp/sv12577s'); import lib; open(J,'w').write(f'# Netscape HTTP Cookie File\n.staging.shopview.com\tTRUE\t/\tTRUE\t0\tsv_sso_session\t{lib.C["sv_sso_session"]}\n'); print('login',api('POST','/api/quick-login',{'key':'admin'})[0])
else:
    open(J,'w').write('# Netscape HTTP Cookie File\n'); u,pw=open('/tmp/prod/creds').read().strip().split('\n')[:2]; print('login',api('POST','/api/login',{'username':u,'password':pw})[0])
W=api('GET','/api/staff/my-workplaces')[1]['data']['collection']; w=next((x for x in W if 'Heavy Duty' in x['name']),W[0]); print(w['name'],[x['name'] for x in W][:6]); print('loc',api('POST','/api/iam/change-location',{'workplace_id':w['id'],'workplace_timezone':w['timezone']})[0])
R=json.load(open(out)) if os.path.exists(out) else {'w':w['id'],'tz':w['timezone'],'co':{},'wo':{}}
N={'low':'zz a1 towing qa14735','mix':'zz eParts supply QA','long':'zz a1 towing and heavy recovery of the northern prairie provinces qa14735','child':'zz qa14735 customer'}
for k,n in N.items():
    if k not in R['co']: r=api('POST','/api/customers/create',{'name':n}); R['co'][k]=r[1]['data']['company_id']
C=R['co']
if 'ct' not in R: R['ct']=api('POST','/api/contacts/create',{'company_id':C['child'],'first_name':'zz pat','last_name':'mcqa'})[1]['data']['contact_id']; R['veh']=api('POST','/api/vehicles/create',{'company_id':C['child'],'customer_id':R['ct'],'unit':'zz-14735'})[1]['data']['id']
print('default',api('POST',f"/api/customers/{C['child']}/default-bill-to",{'default_bill_to_company_id':C['low']})[0]); json.dump(R,open(out,'w'))
def wo(k,bill,inv=False):
    if k in R['wo']: return
    i=api('POST','/api/work-orders/create',{'company_id':C['child'],'customer_id':R['ct'],'vehicle_id':R['veh'],'workplace_id':w['id'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})[1]['data']['work_order_id']
    api('POST','/api/work-orders/change-contact',{'work_order_id':i,'contact_id':R['ct']})
    if bill!='default': api('POST','/api/work-orders/change-bill-to',{'work_order_id':i,'bill_to_company_id':C[bill] if bill else None})
    if inv:
        l=api('POST','/api/work-orders/lines/create',{'work_order_id':i,'line_name':'ZZAUTOTEST SV-14735','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','fixed_line_total':50,'fixed_line_labor_price':50,'fixed_line_parts_price':0,'description':'ZZAUTOTEST'})[1]['data']['line_id']
        api('POST','/api/work-orders/change-mileage',{'work_order_id':i,'mileage':'1000'}); api('POST','/api/work-orders/lines/change-story',{'line_id':l,'tech_story':'Done','work_order_id':i}); api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':'complete','workOrderId':i,'work_order_id':i})
        v=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']
        if v.get('status_value')!='complete': api('POST','/api/work-orders/change-status',{'id':i,'status':'complete'})
        api('POST','/api/invoices/create',{'work_order_id':i})
    fin(k,i)
def ps(k,bill,inv=False):
    if k in R['wo']: return
    i=api('POST','/api/part-sales',{'company_id':C['child']})[1]['data'][0]['id']
    if bill!='default': api('POST','/api/work-orders/change-bill-to',{'work_order_id':i,'bill_to_company_id':C[bill] if bill else None})
    if inv:
        for s in('approved','complete'): api('POST','/api/work-orders/change-status',{'id':i,'status':s})
        api('POST','/api/invoices/create',{'work_order_id':i})
    fin(k,i)
def fin(k,i):
    v=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; R['wo'][k]={'id':i,'n':v.get('display_number'),'st':v.get('status_value') or v.get('status'),'bill':v.get('bill_to_company_name')}; print(k,R['wo'][k]); json.dump(R,open(out,'w'))
wo('wo_low_inv','low',True); wo('wo_dep','low'); ps('ps_long','long'); ps('ps_low_inv','low',True)
i=R['wo']['wo_dep']['id']; print('deposit',api('POST','/api/deposits',{'work_order_id':i,'amount':10,'payment_method':'CASH','deposit_date':time.strftime('%Y-%m-%d')}))
