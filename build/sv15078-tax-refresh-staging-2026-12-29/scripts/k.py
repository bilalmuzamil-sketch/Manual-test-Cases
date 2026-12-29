exec(open('/tmp/t78/flags.py').read())
for k in ('tax','tax_id','taxId'):
    for b in (tid['08'],{'id':tid['08']}):
        c,r=s.api('POST',f'/api/work-orders/{W}/tax',{k:b},q=True); n=(s.view(W)['tax'] or {}).get('name'); print(k,type(b).__name__,c,n)
        if n=='ZZ78 QA Tax 08': raise SystemExit
