import sys
from api import *
e=sys.argv[1]; a=Api(e); f=f'/tmp/sv8736/{e}.json'; S=json.load(open(f))
rows=[]
for p in (1,):
    rows+=a.g(f'/api/inventory/orders?pagination[page]={p}&pagination[rowsPerPage]=60')[1]['data']['collection']
for k,d in S['wo'].items():
    x=[r for r in rows if r.get('workOrderId')==d['o']]
    d['po']=[(r['id'],r['order_number'],r['total_price_decimal'],r['total_price'],r['status']) for r in x]
    ex=sum(c*q for c,q in d['items']); print(k,d['po'],'unrounded %.5f'%ex)
json.dump(S,open(f'/tmp/sv8736/{e}-po.json','w'),indent=1)
