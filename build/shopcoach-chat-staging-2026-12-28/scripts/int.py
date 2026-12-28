import sys; sys.argv=['x','[]']; exec(open('/tmp/coach/say.py').read().split("if __name__")[0])
D=json.load(open('/tmp/coach/wo.json')); wp='b3c8c820-f815-4cf1-8938-10956c5ee71a'
d=api('GET','/api/customers?limit=5&search=Internal')[1]['data']['collection'][0]; co=d['id']; print(d['name'],{k:v for k,v in d.items() if 'intern' in k})
ct=api('POST','/api/contacts/create',{'company_id':co,'first_name':'ZZAUTOTEST','last_name':'Internal'})[1]; print(str(ct)[:200]); cid=re.search(r"contact_id. *: *.([0-9a-f-]{36})",json.dumps(ct))
def mk(co,cid,extra,tag):
    v=api('POST','/api/vehicles/create',{'company_id':co,'unit':'SCI-'+tag,'make':'Freightliner','model':'Cascadia','year':'2019',**({'customer_id':cid} if cid else {})})
    r=api('POST','/api/work-orders/create',{'company_id':co,'vehicle_id':v[1]['data']['id'],'workplace_id':wp,'start_date':time.strftime('%Y-%m-%d'),'is_vehicle_here':True,**({'customer_id':cid} if cid else {}),**extra}); print(tag,r[0],str(r[1])[:200])
    if r[0]<300:
        i=r[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; D['wo'].append({'id':i,'n':x['display_number'],'veh':v[1]['data']['id']}); print(len(D['wo'])-1,x['display_number'],x.get('classification'))
mk(co,cid.group(1) if cid else None,{},'int')
c=api('GET','/api/internal-work-orders/categories/options?kind=no_charge&type=no_charge&category_type=no_charge&classification=no_charge'); print(c[0],str(c[1])[:300])
mk(D['co'],D['ct'],{'no_charge':True},'nc'); json.dump(D,open('/tmp/coach/wo.json','w'))
