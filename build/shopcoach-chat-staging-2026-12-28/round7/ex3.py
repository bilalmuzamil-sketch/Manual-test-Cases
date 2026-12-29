import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); K=(25,25,25)
a=Shot('R1.png',marks_json='R1.json'); m=[int(v) for v in a.marks['msg']]; q=np.asarray(a.src).astype(int); bub=q[m[1]+4,m[0]-14]; print('bubble',bub); y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-bub).max(-1)>4)
a.box('msg',n=1,color=R,badge_side='bottom'); a.render(); a.review('rv/e')
p1=caption_band(header(frame(crop_snap(a,(900,0,2560,980))),'What the advisor wrote (S2-NUM)'.replace('NUM',json.load(open('/tmp/coach/q/st/s.json'))['wo']['t9_p3']['n'].split('-')[-1]),'ShopCoach Line Builder. The plan does not show the description.',R),[('1: "do not tell the customer yet".',False,K)])
b=Shot('R2.png',marks_json='R2.json'); b.box('d',n=2,color=R); b.render(); b.review('rv/f')
p2=caption_band(header(frame(crop_snap(b,(860,700,2440,1500))),"The customer's estimate after Add",'Finance tab.',R),[('2: the customer reads "Our tech broke it".',False,K)])
W=max(p1.width,p2.width)
def pad(i):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
o=vstack([pad(p1),pad(p2)]); o.save('private-remark.png'); print(o.size)
r=[Image.open(x).convert('RGB') for x in ('rv/e/msg.png','rv/f/d.png')]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
for i in r: z.paste(i,(0,yy)); yy+=i.height+10
z.save('rv/all3.png')
