import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); K=(25,25,25)
a=Shot('M1.png',marks={'msg':[1616.97,256,2480,296]}); q=np.asarray(a.src).astype(int); print(q[360,1700]); a.loose[232:372,1600:2500]=(abs(q[232:372,1600:2500]-q[360,1700]).max(-1)>4)
a.box('msg',n=1,color=R,badge_side='bottom'); a.render(); a.review('rv/c')
p1=caption_band(header(frame(crop_snap(a,(900,0,2560,680))),'The request (S2-76569)','ShopCoach Line Builder.',R),[('1: "Replace" goes for all three.',False,K)])
b=Shot('M3.png',marks={'b':[996.22,1122.31,1173.59,1164.31],'c':[996.22,1593.84,1152.56,1635.84]}); b.box('b',n=2,color=R); b.box('c',n=3,color=R); b.render(); b.review('rv/d')
p2=caption_band(header(frame(crop_snap(b,(860,550,2440,1790))),"The customer's estimate after Add",'Finance tab. Line 01 says what is done. Lines 02 and 03 don\'t.',R),[('2 and 3: only the part is named. There is no description either.',False,K)])
W=max(p1.width,p2.width)
def pad(i):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
o=vstack([pad(p1),pad(p2)]); o.save('line-names.png'); print(o.size)
r=[Image.open(x).convert('RGB') for x in ('rv/c/msg.png','rv/d/b.png','rv/d/c.png')]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); y=0
for i in r: z.paste(i,(0,y)); y+=i.height+10
z.save('rv/all2.png')
