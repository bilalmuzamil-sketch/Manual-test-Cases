# hq.py : trucks with past orders. H[key]=[ [order status, [ (name, est min, tech min, [(part,qty[,action])]) ... ]] ... ]; the new order gets the key, so ta.py can chat on it
import sys,json; CF=sys.argv[1]; sys.argv=['qs.py','st','[]']; exec(open('/tmp/coach/q/qs.py').read().replace("if __name__=='__main__':","if False:"))
if not os.path.exists('/tmp/coach/q/.in') or time.time()-os.path.getmtime('/tmp/coach/q/.in')>3000: setup(); open('/tmp/coach/q/.in','w').write('1')
H=json.load(open(CF)); LT='a2296198-4fdd-4e99-8829-a3bef455939a'
cat=api('GET','/api/inventory/categories')[1]; cat=(cat.get('data') or cat); cat=(cat.get('collection') if isinstance(cat,dict) else cat)[0]; cat=cat.get('value') or cat.get('id')
def order(v,d=0):
    i=api('POST','/api/work-orders/create',{'company_id':S['co'],'customer_id':S['ct'],'vehicle_id':v,'workplace_id':S['w'],'start_date':time.strftime('%Y-%m-%d',time.gmtime(time.time()-86400*d)),'is_vehicle_here':True})[1]['data']['work_order_id']; x=api('GET','/api/work-orders/view/'+i)[1]['data']['work_order']; return i,x.get('number')
def go(k):
    o=[k]; v=api('POST','/api/vehicles/create',{'company_id':S['co'],'customer_id':S['ct'],'unit':'ZZ-'+k,'maker_name':'Freightliner','model_name':'Cascadia','year':'2024'})[1]['data']['id']
    for z,(st,LL) in enumerate(H[k]['past']):
        i,n=order(v,H[k].get('days',[30]*9)[z]); o.append(f' past {n}')
        for nm,e,t,ps,*le in LL:
            r=api('POST','/api/work-orders/lines/create',{'assigned_techs':[],'description':None,'line_name':nm,'tech_assigned_id':None,'is_diagnosis':False,'is_authorized_to_repair':False,'is_parts_required_are_authorized':False,'logged_techs':[],'deletable':False,'time_estimate':str(e),'tech_time':str(t),'work_order_id':i,'another':False,'labour_type_id':LT,'status':'authorization_required'})
            L=api('GET',f'/api/work-orders/lines/{i}?limit=100')[1]['data']['collection']; l=[x for x in L if x['line_name']==nm][-1]['line_id']
            for p in ps:
                c,a=api('POST','/api/work-orders/part/make-request',{'line':l,'work_order':i,'description':p[0],'quantity':p[1],'part_source_type':'vendor','part_number':'ZZ-'+p[0][:8].replace(' ',''),'sell_price':'10','cost':'5','part_category_id':cat,'is_authorized':True}); o.append(f'  part {p[0]} {c}')
                if len(p)>2:
                    rid=json.dumps(a); m=re.search(r'"(?:id|part_request_id|request_id)": "([0-9a-f-]{36})"',rid); o.append('   '+rid[:300]); 
            for s in (le[0] if le else ['authorized','in_progress','complete']): o.append(f"  {nm} {s} {api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':s})[0]}")
        for s in st: o.append(f"  order {s} {api('POST','/api/work-orders/change-status',{'id':i,'status':s})[0]}")
        W[k+f'_p{z}']={'id':i,'n':n,'veh':v}
    i,n=order(v); W[k]={'id':i,'n':n,'veh':v}; o.append(f' new {n}'); return '\n'.join(o)
with TP(4) as x:
    for r in x.map(go,[k for k in H if k not in W]): print(r)
save()
