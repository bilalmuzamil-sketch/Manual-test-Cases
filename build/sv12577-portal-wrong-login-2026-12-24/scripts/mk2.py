import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
import json
G=(20,130,60); B=(30,90,190); K=(25,25,25); R=(200,30,30)
def S(n): return Shot(f'ex/{n}.png',marks_json=f'ex/{n}.json')
def cut(im,h,x=512): return im.crop((x,0,2880,h))
s=S('f-shop'); s.box('p',n=1,color=B); s.box('q',n=2,color=B); s.box('r',n=3,color=B); I1=s.render(); s.review('ex/rev/shop')
r=S('f-rob'); r.box('r',n=4,color=G); I2=r.render(); r.review('ex/rev/rob')
c=S('f-cards'); c.box('mc',n=5,color=G); c.box('visa',n=6,color=G); I3=c.render(); c.review('ex/rev/cards')
h=S('f-hal'); h.box('none',n=1,color=G); I4=h.render(); h.review('ex/rev/hal')
t=S('f-staff'); t.box('h',n=2,color=B); I5=t.render(); t.review('ex/rev/staff')
a=vstack([caption_band(header(frame(cut(I1,1412)),"BANK PAYMENTS: what the shop sees at ZZ US Texas",'Customer Portal, staging, 24 December 2026. All three bank payments cleared.',B),[('1: paid by customer Pia. 2: paid by staff for a company whose contact has no email. 3: paid by staff for customer Rob.',False,K)]),
 caption_band(header(frame(cut(I2,512)),"BANK PAYMENTS: Rob's login sees only his own",'Same site, same day.',G),[('4: the payment staff made for him. Payments 1 and 2 are not listed.',False,K)]),
 caption_band(header(frame(cut(I3,1060)),"ONE STRIPE ACCOUNT PER LOCATION: Pia's saved cards",'Each location keeps its own card.',G),[('5: saved at Texas, offered only at Texas. 6: saved at California, offered only at California.',False,K)])]); a.save('ex/SV-12577-staging-bank-and-locations.png'); print(a.size)
b=vstack([caption_band(header(frame(cut(I4,620)),"EMAIL CHANGED BEFORE THE FIX: Hal's login after he added a new card",'Customer Portal, staging, 24 December 2026.',G),[('1: his older payment (S2-48929) is no longer listed. His old saved card was already gone.',False,K)]),
 caption_band(header(frame(cut(I5,552)),"THE SHOP STILL SEES IT",'Same site, same day. Login: staff.',B),[("2: Hal's older payment, S2-48929.",False,K)])]); b.save('ex/SV-12577-staging-older-email.png'); print(b.size)
g=S('g-set'); g.box('card',n=1,color=B); J1=g.render(); g.review('ex/rev/set')
e=S('g-err'); e.box('err',n=2,color=R,ink='outline',badge_side='right'); J2=e.render(); e.review('ex/rev/err')
d=vstack([caption_band(header(frame(cut(J1,1634)),"THE SHOP'S SETTINGS: cards are on for this location",'Customer Portal, staging, 24 December 2026. Settings: Payments, signed in as the shop.',B),[('1: cards are switched on for ZZ US Texas (the location is named in the blue note).',False,K)]),
 caption_band(header(frame(cut(J2,1100)),"THE CUSTOMER: Add Payment Method is refused",'Same site, same day. Payment Methods page, signed in as customer Pia.',R),[('2: the message after clicking Add Payment Method under ZZ US Texas.',False,K)])]); d.save('ex/add-payment-method-refused.png'); print(d.size)
