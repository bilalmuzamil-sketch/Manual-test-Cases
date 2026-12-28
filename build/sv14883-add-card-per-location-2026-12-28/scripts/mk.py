import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); B=(30,90,190); K=(25,25,25); R=(200,30,30)
S=lambda n:Shot(f'{n}.png',marks_json=f'{n}.json')
cut=lambda im,h,x=512,y=0,x1=2880: im.crop((x,y,x1,h))
b=S('g-err'); b.box('err',n=1,color=R,ink='outline',badge_side='right'); I1=b.render(); b.review('rev/b')
a=S('a-both'); a.box('visa',n=2,color=G); a.box('mc',n=3,color=G); I2=a.render(); a.review('rev/a')
x=vstack([caption_band(header(frame(cut(I1,1100)),"BEFORE: the customer can't add a card",'Customer Portal, staging, 24 December 2026, without the fix. Customer Pia UsOne.',R),[('1: the message after clicking Add Payment Method under ZZ US Texas. ZZ US California gave the same one.',False,K)]),
 caption_band(header(frame(cut(I2,1080)),"AFTER: a card is saved at each location",'Same shop, same customer, staging, 28 December 2026, with the fix.',G),[('2: the Visa added at ZZ US Texas. 3: the Mastercard added at ZZ US California. Each shows only under its own location.',False,K)])]); x.save('SV-14883-1-before-and-after.png'); print(x.size)
s=S('t2-set'); s.box('card',n=1,color=B); J1=s.render(); s.review('rev/s')
e=S('t2-0'); e.box('err',n=2,color=G,ink='outline',badge_side='right'); J2=e.render(); e.review('rev/e')
y=vstack([caption_band(header(frame(cut(J1,2000,y=1330)),"THE SHOP turns cards off at ZZ US Texas only",'Customer Portal, staging, 28 December 2026. Settings: Payments, signed in as the shop.',B),[('1: Accept Credit/Debit Cards is not ticked for this location.',False,K)]),
 caption_band(header(frame(cut(J2,1100)),"THE CUSTOMER is refused at ZZ US Texas",'Same day, customer Pia. This is the right answer while cards are off.',G),[('2: the message after clicking Add Payment Method under ZZ US Texas. At ZZ US California the card form still opened.',False,K)])]); y.save('SV-14883-2-cards-off-at-one-location.png'); print(y.size)
