exec(open('/tmp/t78/flags.py').read())
w=s.wo(A,R['ctA'],R['vehA']); R['wo']['inv']=w; s.save(); chk('start',set()); ship(w,'Z'); chk('new work order ships to 03',{'03'})
l=ok(s.api('POST','/api/work-orders/lines/create',{'work_order_id':w,'line_name':'ZZAUTOTEST SV-15078','is_diagnosis':False,'is_authorized_to_repair':True,'is_parts_required_are_authorized':True,'status':'authorized','fixed_line_total':50,'fixed_line_labor_price':50,'fixed_line_parts_price':0,'description':'ZZAUTOTEST'}),'line')[1]['data']['line_id']
v=s.view(w); print('tax',(v['tax']or{}).get('name'),'total',v.get('total_price'),v.get('total_tax_cost'))
s.api('POST','/api/work-orders/change-mileage',{'work_order_id':w,'mileage':'1000'}); s.api('POST','/api/work-orders/lines/change-story',{'line_id':l,'tech_story':'Done','work_order_id':w}); ok(s.api('POST','/api/work-orders/lines/change-status',{'line_id':l,'status':'complete','workOrderId':w,'work_order_id':w}),'lc')
if s.view(w).get('status_value')!='complete': ok(s.api('POST','/api/work-orders/change-status',{'id':w,'status':'complete'}),'wc')
chk('work order complete, not invoiced',{'03'}); r=ok(s.api('POST','/api/invoices/create',{'work_order_id':w}),'inv'); ti=s.t; iv=r[1]['data'].get('invoice_id') or r[1]['data'].get('id'); print('create invoice',ti,'s; status',s.view(w).get('status_value')); chk('invoiced',set())
ok(s.api('POST','/api/invoices/reverse-invoice',{'id':iv}),'rev'); print('reverse',s.t,'s; status',s.view(w).get('status_value')); chk('invoice reversed',{'03'})
r=ok(s.api('POST','/api/invoices/create',{'work_order_id':w}),'inv2'); iv=r[1]['data'].get('invoice_id') or r[1]['data'].get('id'); chk('invoiced again',set()); print('RESP',json.dumps(r[1])[:600]); R['inv']=iv; s.save()
