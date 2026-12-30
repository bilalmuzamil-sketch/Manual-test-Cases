import sys; sys.path.insert(0,'/tmp/coach'); from qa import *
from concurrent.futures import ThreadPoolExecutor as TP
c=C('sv12410'); print(c('POST','/api/iam/change-location',{'workplace_id':'b3c8c820-f815-4cf1-8938-10956c5ee71a','workplace_timezone':'America/Edmonton'})[0])
for p in('/api/tags','/api/inventory/tags','/api/parts-catalogue/tags','/api/inventory/parts/tags'): r=c('GET',p); print(p,r[0],str(r[1])[:160])
b=c('GET','/api/inventory/bin-locations')[1]['data']; b=b.get('binLocations') or b.get('collection') or b; print(str(b)[:200]); bin=b[0]['id']; cat=c('GET','/api/inventory/categories')[1]['data']['collection'][0]['value']
def one(n,name,pn,tags,stock=True):
    r=c('POST','/api/inventory/parts/create',{'part_number':pn,'description':name,'sell_price':3,'category_id':cat,'quantity':2,'cost':1,'tags':tags,'bins':[{'id':bin,'quantity':2,'isDefault':True}]}); return None if r[0]<300 else f'{n} inv {r[0]} {str(r[1])[:150]}'
if len(sys.argv)>1:
    a=sys.argv[1]
    T=lambda i:['ZZtagA','ZZtagB','ZZtagC','ZZtagD'] if i%7==0 else []
    J=[(i,f'ZZ12410 Seal Ring {i:03d}',f'ZZ12410-{i:03d}',T(i),True) for i in range(1,211)] if a=='stock' else [(i,f'ZZLIBO Clip {i:03d}',f'ZZLIBO-{i:03d}',[],False) for i in range(1,216)] if a=='lib' else [(7,'ZZprobe Tag Part','ZZPRB-1',['ZZtagA','ZZtagB'],True)]
    s=int(sys.argv[2]) if len(sys.argv)>2 else 0; t=time.time()
    with TP(6) as x: R=list(x.map(lambda j:one(*j),J[s:])); 
    bad=[r for r in R if r]; print('done',len(R)-len(bad),'bad',len(bad),bad[:3],round(time.time()-t))
