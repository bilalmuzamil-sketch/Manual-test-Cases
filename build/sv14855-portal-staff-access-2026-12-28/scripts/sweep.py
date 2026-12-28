import sys; from kit import *; from concurrent.futures import ThreadPoolExecutor
S=json.load(open('ids.json')); w=json.load(open('wos.json')); R=json.load(open('srs.json')); A='2ef32cb7-62f3-409e-8e80-7f3147cf094d'; TX='cf5a19fb-9d9a-4313-88f3-dcd23b88d0ca'
try: inv=[(i['id'],i['customer']['name']) for i in PO('st1').get('/invoices')['props']['invoices']]; 
except Exception: inv=[]
if inv: oth=next(i for i,n in inv if n.endswith('US P')); own=next(i for i,n in inv if n.endswith('Fleet One'))
if inv: open('oth','w').write(oth+' '+own)
oth,own=open('oth').read().split()
U=['/admin/contacts','/admin/payments','/admin/payments/can-disconnect','/admin/service-requests','/admin/service-requests/'+R['RA1'],'/admin/service-requests/'+R['RA1']+'/work-orders','/admin/settings','/deposits','/deposits/work-orders/search?search=S3001','/invoices/'+oth+'/payments','/invoices/'+oth+'/preview','/invoices/'+own+'/preview','/payment-methods','/payments/719/receipt','/payment-status/'+oth,'/shop-pay/balance','/shop-pay/disputes','/terminal/branding','/terminal/hardware','/terminal/locations','/terminal/pos','/terminal/quick-charge','/terminal/readers','/service-requests/'+R['RA1'],'/service-requests/'+R['RA1']+'/notes','/vehicles?customer_id='+S['coA1'],'/vehicles?customer_id=f4f562de','/payouts','/payments/export']
def one(n):
    p=PO(n); o={}
    for u in U: r=p.get(u); o[u]=f"{r['code']} {r['comp'] or ''} {(r['url'] if r['url']!=u else '')[:40]}".strip()
    return o
N=sys.argv[1:]; X=dict(zip(N,ThreadPoolExecutor(4).map(one,N)))
for u in U: print(u[:60].ljust(61),' | '.join(X[n][u].ljust(44) for n in N))
