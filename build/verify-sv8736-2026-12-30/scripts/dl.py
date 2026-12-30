import sys
from api import *
e=sys.argv[1]; a=Api(e); S=json.load(open(f'/tmp/sv8736/{e}.json'))
rows=a.g('/api/inventory/deliveries?pagination[page]=1&pagination[rowsPerPage]=40')[1]['data']['collection']
for r in rows:
    inv=str(r.get('invoice_number') or r.get('invoiceNumber'))
    if inv.startswith('Z'):
        d=a.g('/api/inventory/deliveries/'+r['id'])[1]; d=d.get('data',d); dd=d.get('delivery',d) if isinstance(d,dict) else d
        its=dd.get('items') or []
        print(inv,r['id'][:8],'LIST',{k:v for k,v in r.items() if any(t in k.lower() for t in('total','price','tax','cost'))},'| DETAIL',{k:v for k,v in dd.items() if any(t in k.lower() for t in('total','price','tax','cost')) and not isinstance(v,(list,dict))})
        print('    items',[{k:i.get(k) for k in i if any(t in k.lower() for t in('total','price','quantity','cost')) and i.get(k) is not None} for i in its][:4] if len(sys.argv)>2 else '')
for v,i in S['v'].items():
    x=a.g('/api/parts-catalogue/vendor/'+i)[1]['data']; x=x.get('vendor',x); ac=x.get('vendor_account_id'); print('VENDOR',v,'balance',x.get('balance'))
    u=a.g('/api/parts-catalogue/vendor/transactions/list-unpaid-by-vendor-account?accountId='+str(ac))[1]['data']; u=u.get('collection') or u.get('transactions') or u
    for t in u if isinstance(u,list) else []: print('   unpaid',{k:t[k] for k in t if any(z in k.lower() for z in('number','amount','balance','total','reference'))})
