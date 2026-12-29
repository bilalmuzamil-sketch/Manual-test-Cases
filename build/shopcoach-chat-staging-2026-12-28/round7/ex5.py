import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); K=(25,25,25)
a=Shot('J1.png',marks_json='J1.json'); m=[int(v) for v in a.marks['msg']]; q=np.asarray(a.src).astype(int); bub=q[m[1]+4,m[0]-14]
y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-bub).max(-1)>4)
a.box('msg',n=1,color=R,badge_side='bottom'); a.box('n',n=2,color=R); a.box('h',n=3,color=R); a.box('a',n=4,color=R,badge_side='left'); a.render(); a.review('rv/j')
o=caption_band(header(frame(crop_snap(a,(868,0,2560,2100))),'S2-76694: the clutch is for next week, but it is in the plan','ShopCoach Line Builder.',R),[('1: the advisor says the clutch is for next week.',False,K),('2 and 3: a clutch job of 11.0 h with 5 parts, already ticked.',False,K),('4: Add puts both jobs on the work order.',False,K)])
o.save('future-work.png'); print(o.size)
import glob
r=[Image.open(x).convert('RGB') for x in sorted(glob.glob('rv/j/*.png'))]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
for i in r: z.paste(i,(0,yy)); yy+=i.height+10
z.save('rv/all5.png')
