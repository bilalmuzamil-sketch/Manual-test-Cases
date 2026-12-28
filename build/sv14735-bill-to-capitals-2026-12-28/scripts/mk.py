import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25); R=(200,30,30)
def one(E,n,num,y0,y1,t,sub,l):
    c=R if E=='prod' else G; s=Shot(f'{E}-x-{n}.png',marks_json=f'{E}-x-{n}.json'); s.box('v',n=num,color=c,badge_side='right'); im=s.render(); s.review(f'rev/{E}-{n}'); return caption_band(header(frame(im.crop((44,y0,560,y1))),t,sub,c,size=22),[(l,False,K)],size=19)
P='Production, 28 Dec 2026'; S='Staging, 28 Dec 2026'
def row(n,a,y0,y1,w,p,q): return hstack([one('prod',n,a,y0,y1,'BEFORE: '+w,P,f'{a}: "{p}"'),one('staging',n,a+1,y0,y1,'AFTER: '+w,S,f'{a+1}: "{q}"')])
x=hstack([row('wo',1,836,1476,'work order','Zz A1 Towing Qa14735','zz a1 towing qa14735'),row('self',3,836,1476,'no other payer','This Customer','This customer')]); x.save('SV-14735-1-work-order.png'); print(x.size)
y=hstack([row('cust',1,136,620,'customer page','Zz A1 Towing Qa14735','zz a1 towing qa14735'),row('ps',3,500,970,'invoiced part sale','Zz EParts Supply QA','zz eParts supply QA')]); y.save('SV-14735-2-customer-page-and-part-sale.png'); print(y.size)
