import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
G=(20,130,60); K=(25,25,25); RD=(190,30,30)
im=Image.open('shots/imp-st1off.png').convert('RGB'); d=ImageDraw.Draw(im); d.rectangle((1140,500,2700,550),fill=(255,255,255)); im.save('ex5/off.png')
a=Shot('shots/st1on.png',marks={'c':[755,596,1080,1600]}); a.box('c',n=1,color=G); a.render(); a.review('ex5/rv/on')
p1=caption_band(header(frame(crop_snap(a,(0,0,2880,1790))),'1. Active staff member: opens, with all customers','Staff ST1, active in ShopView. The orange bar shows the person and the shop.',G),[('1: invoices of all customers of the shop.',False,K)])
b=Shot('ex5/off.png',marks_json='shots/imp-st1off.json'); import numpy as np; q=np.asarray(b.src).astype(int); bg=q[1500,2000]; b.loose=(abs(q-bg).max(-1)>3); print('page colour',bg); b.box('msg',n=2,color=G,ink='outline'); b.render(); b.review('ex5/rv/off')
p2=caption_band(header(frame(crop_snap(b,(420,120,2880,1740))),'2. The same person after being deactivated: refused','Staff ST1, no longer active, and not a customer. No portal tab opens. (The email address is blanked out.)',G),[('2: the message says there is no portal access and where to turn it on.',False,K)])
c=Shot('shots/imp-st2.png',marks={'c':[800,590,1080,700]}); c.box('c',n=3,color=G); c.render(); c.review('ex5/rv/st2')
p3=caption_band(header(frame(crop_snap(c,(0,0,2880,860))),'3. Deactivated staff member who is also a customer: only their own company','Staff ST2.',G),[('3: one invoice, of their own company. The staff menu is gone.',False,K)])
W=max(x.width for x in (p1,p2,p3))
def pad(i):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
o=vstack([pad(x) for x in (p1,p2,p3)]); o.save('ex5/SV-14855-3-impersonate-on-staging.png'); print(o.size)
r=[Image.open(f'ex5/rv/{k}').convert('RGB') for k in ('on/c.png','off/msg.png','st2/c.png')]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); y=0
for i in r: z.paste(i,(0,y)); y+=i.height+10
z.save('ex5/rv/all.png'); print(z.size)
