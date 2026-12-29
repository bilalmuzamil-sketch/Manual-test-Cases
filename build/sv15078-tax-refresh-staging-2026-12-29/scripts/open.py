# saves through the public API: customer tax
exec(open('/tmp/t78/flags.py').read())
def pub(m,p,b): 
    o=subprocess.run(['curl','-s','-m','40','-X',m,'-H','Authorization: Bearer '+KEY,'-H','Content-Type: application/json','-d',json.dumps(b),'-w','\n%{http_code} %{time_total}','https://api.staging.shopview.com'+p],capture_output=True,text=True).stdout; print(m,p[:60],o[-160:].replace('\n',' ')); return o
chk('start',set())
for b in ({'tax_id':tid['06']},):
    for m in ('PATCH','PUT'): 
        o=pub(m,f'/api/v1/customers/{B}',b)
        if o.strip().split()[-2]=='200': break
chk('customer tax 06 set through the public API',{'06'}); pub(m,f'/api/v1/customers/{B}',{'tax_id':None}); chk('taken off through the public API',set())
