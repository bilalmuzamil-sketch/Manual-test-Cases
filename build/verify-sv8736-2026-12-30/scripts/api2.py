import sys
from api import *
# extra seeds: stock PO, part sale PO, core part, 8041 tax case, bulk, half2
e=sys.argv[1]; a=Api(e); f=f'/tmp/sv8736/{e}.json'; S=json.load(open(f)); X=S.setdefault('x',{})
sv=lambda:json.dump(S,open(f,'w'),indent=1)
SIX=[124.96545,122.99656,40.99885,0.12346,999.00001,1000.55555]
if 'stock' not in X:
    r=a.g('/api/inventory/parts?pagination[page]=1&pagination[rowsPerPage]=6'); c=r[1]['data'].get('collection') or r[1]['data'].get('parts'); print(j(c[0],200))
    items=[{'id':c[i]['id'],'part_id':c[i]['id'],'is_core':False,'part_number':c[i].get('part_number') or c[i].get('partNumber'),'quantity':1,'price':SIX[i],'description':f'Stock part {i+1}'} for i in range(6)]
    r=a.p('/api/inventory/orders/create',{'vendor_id':S['v']['C'],'items':items}); print('stock',r[0],j(r[1],300)); 
    if r[0]<300: X['stock']=r[1]['data'].get('order_id'); sv()
if 'ps' not in X:
    r=a.p('/api/part-sales',{'company_id':S['co']}); print('ps',r[0],j(r[1],300)); X['ps']=r[1]['data'][0]['id'] if isinstance(r[1]['data'],list) else r[1]['data'].get('id'); sv()
    r=a.g(f"/api/work-orders/lines/{X['ps']}?limit=10"); print(j(r,600))
