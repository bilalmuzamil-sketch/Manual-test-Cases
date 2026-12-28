import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25)
def pad(im,w):
    o=Image.new('RGB',(w,im.height),'white'); o.paste(im,(0,0)); return o
def go(ims,f): w=max(i.width for i in ims); o=vstack([pad(i,w) for i in ims]); o.save(f); print(f,o.size)
a=Shot('ex/p-after.png',marks_json='ex/p-after.json'); [a.box(f'c{i}',color=RED) for i in (1,2,3,4)]; A=a.render(); a.review('ex/rv/a')
b=Shot('ex/s-after.png',marks_json='ex/s-after.json'); b.box('h',color=G); B=b.render(); b.review('ex/rv/b')
h1=header(frame(crop_snap(a,(0,0,2880,1200))),'BEFORE (Production): a deactivated staff member still sees every customer\'s invoices','portal.shopview.com, 28 December 2026. The account was deactivated in ShopView, then this page was refreshed.',RED)
p1=caption_band(h1,[('Red boxes: four different customers. All 25 invoices on the page stayed open.',False,K)])
h2=header(frame(crop_snap(b,(0,0,2880,1200))),'AFTER (Staging): the same steps sign the person out','staging.portal.shopview.com, 28 December 2026. Deactivated in ShopView, then the Invoices page was refreshed.',G)
p2=caption_band(h2,[('Green box: the sign-in page. Deleting the person or taking the permission off their role does the same.',False,K)])
go([p1,p2],'ex/SV-14855-1-before-and-after.png')
c=Shot('ex/a-staff.png',marks_json='ex/a-staff.json'); [c.box(f'c{i}',color=(30,90,200)) for i in (1,2,3,4)]; C=c.render(); c.review('ex/rv/c')
d=Shot('ex/a-former.png',marks_json='ex/a-former.json'); d.box('c1',color=G); D=d.render(); d.review('ex/rv/d')
h3=header(frame(crop_snap(c,(0,0,2880,1262))),'Someone who is staff AND a customer: while they are staff','Staging, 28 December 2026. 14 invoices, all customers, and the staff menu (Deposits, Contacts, Settings, Payouts...).',(30,90,200))
h4=header(frame(crop_snap(d,(0,0,2880,900))),'The same person after the shop deactivated them','Same tab, refreshed. They stay signed in, as a customer.',G)
p4=caption_band(h4,[('Green box: only their own company, A Fleet One, is left. The staff menu is gone.',False,K)])
go([h3,p4],'ex/SV-14855-2-staff-who-is-also-a-customer.png')
