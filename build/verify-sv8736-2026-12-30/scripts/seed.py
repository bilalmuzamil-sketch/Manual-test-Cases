import sys,time
from api import *
e=sys.argv[1]; a=Api(e); f=f'/tmp/sv8736/{e}.json'; S=json.load(open(f)) if os.path.exists(f) else {'wo':{}}
sv=lambda:json.dump(S,open(f,'w'),indent=1)
W=a.g('/api/staff/my-workplaces')[1]['data']['collection']; W=[x for x in W if x['is_default']][0]; S['W']=W['id']
print(a.p('/api/iam/change-location',{'workplace_id':W['id'],'workplace_timezone':W['timezone']})[0])
tax=a.g('/api/taxes')[1]['data']['collection']; t0=[x for x in tax if x['name']=='Exempt'][0]['id']; t5=[x for x in tax if x['name'] in('GST','5%')][0]['id']
if 'v' not in S:
    S['v']={}
    for k,n,t in(('A','ZZ 8736 Vendor A',t0),('B','ZZ 8736 Vendor B',t5),('C','ZZ 8736 Vendor C',t5)):
        r=a.p('/api/parts-catalogue/add-vendor',{'name':n,'credit_term':'COD','credit_limit':0,'tax_id':t}); print(k,r[0],j(r[1],200)); S['v'][k]=r[1]['data']['vendor_id']
    S['cat']=[x for x in a.g('/api/inventory/categories')[1]['data']['collection'] if 'ncateg' in x['label'] or 'Fasten' in x['label']][0]['value']
    sv()
if 'co' not in S:
    r=a.p('/api/customers/create',{'name':'ZZAUTOTEST SV-8736'}); print(r[0],j(r[1],200)); S['co']=r[1]['data']['company_id']
    r=a.p('/api/contacts/create',{'company_id':S['co'],'first_name':'ZZ','last_name':'Parts'}); print(r[0],j(r[1],200)); S['ct']=r[1]['data']['contact_id']
    r=a.p('/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-8736','maker_name':'Freightliner','model_name':'Cascadia','year':'2022'}); print(r[0],j(r[1],200)); S['ve']=r[1]['data']['id']; sv()
SIX=[124.96545,122.99656,40.99885,0.123456,999.00001,1000.55555]
CASES={'A':('A',[(c,1) for c in SIX]),
'B':('B',[(0.240,40),(0.027,80),(0.089,40)]),
'V':('B',[(c,1) for c in SIX]),
'QTY':('A',[(12.34567,3),(7.77777,7),(0.33333,11)]),
'FRAC':('A',[(12.34567,1.5),(3.33335,2.25),(8.88889,0.75)]),
'TWO':('B',[(19.99,3),(5.25,4),(100.10,2)]),
'UP':('A',[(10.00555,1),(10.00666,1),(10.00777,1)]),
'DOWN':('A',[(10.00444,1),(10.00333,1),(10.00222,1)]),
'ZERO':('A',[(0,2),(45.67894,1),(10.00333,1),(10.00333,1)]),
'HALF':('A',[(1.005,3),(2.00,1)]),
'ONE':('A',[(124.96545,1)]),
'TWENTY':('B',[(10.00444,1)]*20),
}
only=sys.argv[2].split(',') if len(sys.argv)>2 else list(CASES)
for k in only:
    if k in S['wo'] and S['wo'][k].get('done'): continue
    ven,items=CASES[k]
    r=a.p('/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':S['ve'],'workplace_id':S['W'],'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True})
    if r[0]>=300: print(k,'WO',r[0],j(r[1])); break
    o=r[1]['data']['work_order_id']; d=S['wo'][k]={'o':o,'items':items,'ven':ven}
    r=a.p('/api/work-orders/lines/create',{'work_order_id':o,'lineName':f'Case {k}','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','fixed_price':0})
    if r[0]>=300: print(k,'LINE',r[0],j(r[1])); sv(); break
    l=r[1]['data'].get('line_id'); d['l']=l; d['pr']=[]
    for i,(c,q) in enumerate(items,1):
        r=a.p('/api/work-orders/part/make-request',{'work_order':o,'line':l,'description':f'Part {i} at {c}','part_number':f'Z{k}-{i}','quantity':q,'part_source_type':'vendor','is_authorized':True,'part_category_id':S['cat'],'cost':c,'sell_price':round(c*1.5+1,2),'vendor_id':S['v'][ven]})
        if r[0]>=300: print(k,i,'REQ',r[0],j(r[1])); continue
        dd=r[1].get('data') or {}; pid=dd.get('part_request_id') or dd.get('id') or (dd.get('part_requests') or [{}])[0].get('id')
        if not pid: print(k,i,j(r[1])); 
        r=a.p('/api/work-orders/part/perform-request-status-action',{'part_request_id':pid,'action':'order','workOrderId':o})
        if r[0]>=300: print(k,i,'ORDER',r[0],j(r[1]))
        d['pr'].append(pid)
    d['done']=1; sv(); print(k,o,len(d['pr']),flush=True)
