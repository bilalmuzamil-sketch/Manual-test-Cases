import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); K=(25,25,25)
a=Shot('P1.png',marks_json='P1.json'); import numpy as np; q=np.asarray(a.src).astype(int); y,x=slice(130,240),slice(1440,2500); a.loose[y,x]=(abs(q[y,x]-q[225,1500]).max(-1)>4); a.box('msg',n=1,color=R); a.box('reply',n=2,color=R); a.render(); a.review('rv/a')
p1=caption_band(header(frame(crop_snap(a,(880,0,2560,1080))),'The request and the reply (S2-76533)','ShopCoach Line Builder, after Add.',R),[('1: the advisor asks for no charge.',False,K),('2: the reply only mentions a guess, nothing about the charge.',False,K)])
b=Shot('P2.png',marks_json='P2.json'); b.box('desc',n=3,color=R); b.box('amt',n=4,color=R); b.render(); b.review('rv/b')
p2=caption_band(header(frame(crop_snap(b,(900,1500,2500,2000))),"The customer's estimate for the same work order",'Finance tab, EST-S2-76533.',R),[('3: the customer reads "no charge to the customer".',False,K),('4: the same line is charged $787.24.',False,K)])
W=max(p1.width,p2.width)
def pad(i):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
o=vstack([pad(p1),pad(p2)]); o.save('no-charge.png'); print(o.size)
