import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25)
a=Shot('dlg.png',marks_json='dlg.json'); a.box('txt',n=1,color=G); a.box('btn',n=2,color=G); A=a.render(); a.review('rv/a')
b=Shot('m-deact.png',marks_json='m-deact.json'); 
for i in range(3): b.box(f'i{i}',color=RED)
B=b.render(); b.review('rv/b')
h1=header(frame(A.crop((560,1090,2320,1400))),'STEP 1: the account is deactivated in ShopView','Production, app.shopview.com, 24 December 2026. Settings > Staff > Edit Staff Member.',G)
p1=caption_band(h1,[('1: ShopView says this signs the person out of every hub.   2: Deactivate Account was clicked.',False,K)])
h2=header(frame(B.crop((0,0,2880,1000))),'STEP 2: the same person still sees the shop\'s invoices in the Customer Portal','Production, portal.shopview.com/invoices, opened again after the deactivation.',RED)
p2=caption_band(h2,[('The red boxes are invoices of ZZ PRDVAL FastPO cards 29357, a customer this person has nothing to do with.',False,K)])
from PIL import Image
w=p2.width
def pad(im):
    o=Image.new('RGB',(w,im.height),'white'); o.paste(im,(0,0)); return o
o=vstack([pad(p1),p2]); o.save('deactivated-staff-still-in-portal.png'); print(o.size)
