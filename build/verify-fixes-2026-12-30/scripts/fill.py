import sys; sys.argv=['x']; exec(open('/tmp/coach/v/seed10.py').read().split("if len(sys.argv)>1:")[0])
def have(px): 
    s=set(); 
    for p in range(1,5):
        L=c('GET',f'/api/inventory/parts?search={px}&pagination%5BrowsPerPage%5D=100&pagination%5Bpage%5D={p}')[1]['data']['collection']; s|={x['part_number'] for x in L}
        if len(L)<100: break
    return s
T=lambda i:['ZZtagA','ZZtagB','ZZtagC','ZZtagD'] if i%7==0 else []
for _ in range(3):
    h=have('ZZ12410'); m=[i for i in range(1,211) if f'ZZ12410-{i:03d}' not in h]; print('have',len(h),'missing',m)
    if not m: break
    [print(one(i,f'ZZ12410 Seal Ring {i:03d}',f'ZZ12410-{i:03d}',T(i))) for i in m]
print(c('POST','/api/iam/change-location',{'workplace_id':'f8a8b802-7780-4b16-bf10-343caeb616b2','workplace_timezone':'America/Edmonton'})[0]); b=c('GET','/api/inventory/bin-locations')[1]['data']; b=b.get('binLocations') or b.get('collection') or b; bin=b[0]['id']
for _ in range(3):
    h=have('ZZLIBO'); m=[i for i in range(1,216) if f'ZZLIBO-{i:03d}' not in h]; print('lib have',len(h),'missing',len(m))
    if not m: break
    with TP(5) as x: R=[r for r in x.map(lambda i:one(i,f'ZZLIBO Clip {i:03d}',f'ZZLIBO-{i:03d}',[]),m) if r]; print(R[:2])
print(c('POST','/api/iam/change-location',{'workplace_id':'b3c8c820-f815-4cf1-8938-10956c5ee71a','workplace_timezone':'America/Edmonton'})[0]); print('stock here',len(have('ZZLIBO')))
r=c('GET','/api/work-orders?limit=5'); print(str(r)[:200])
