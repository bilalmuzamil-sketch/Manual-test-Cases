exec(open('/tmp/t78/flags.py').read())
tax=lambda w,t:ok(s.api('POST',f'/api/work-orders/{w}/tax',{'tax':{'id':tid[t]}} if t else {}),'wotax')
tax(W,None); chk('start',set()); tax(W,'08'); chk('work order tax 08 by hand',{'08'}); delete_refused('08'); ship(W,'Y'); chk('same work order also ships to address with 02',{'08','02'}|set()) 
tax(W,None); print('tax now',(s.view(W)['tax'] or {}).get('name')); chk('hand tax cleared, Ship To stays',{'02'}); ship(W,None); chk('Ship To cleared',set())
# two documents on one tax
e=s.wo(A,R['ctA'],R['vehA']); ship(W,'X'); ship(e,'X'); chk('two work orders ship to 01',{'01'}); ok(s.api('POST','/api/work-orders/delete',{'work_order_id':e}),'del'); chk('one deleted, the other still uses 01',{'01'}); ship(W,None); chk('the other let go',set())
# part sale
p=ok(s.api('POST','/api/part-sales',{'company_id':A}),'ps')[1]['data'][0]['id']; ship(p,'Y'); chk('part sale ships to 02',{'02'})
for x in('approved','complete'): ok(s.api('POST','/api/work-orders/change-status',{'id':p,'status':x}),'st')
ok(s.api('POST','/api/invoices/create',{'work_order_id':p}),'inv'); print('part sale status',s.view(p).get('status_value')); chk('part sale invoiced and paid',set()); R['wo']['ps']=p; s.save()
