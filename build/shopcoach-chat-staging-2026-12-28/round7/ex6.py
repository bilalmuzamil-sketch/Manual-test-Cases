import sys,json,glob; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); K=(25,25,25)
a=Shot('K1.png',marks_json='K1.json'); m=[int(v) for v in a.marks['msg']]; q=np.asarray(a.src).astype(int); bub=q[m[1]+4,m[0]-14]
y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-bub).max(-1)>4)
a.box('c',n=1,color=R,badge_side='bottom'); a.box('g',n=2,color=R); a.box('msg',n=3,color=R,badge_side='bottom'); a.box('r',n=4,color=R); a.render(); a.review('rv/k')
o=caption_band(header(frame(crop_snap(a,(868,600,2560,2000))),'S2-76652: "gasket removed", but the gasket is still there','ShopCoach Line Builder, after "Use RTV instead of the gasket".',R),[('1 and 4: ShopCoach says the gasket was removed.',False,K),('2: the gasket is still in the parts list.',False,K),('3: what the advisor asked for.',False,K)])
o.save('swap-part.png'); print(o.size)
r=[Image.open(x).convert('RGB') for x in sorted(glob.glob('rv/k/*.png'))]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
for i in r: z.paste(i,(0,yy)); yy+=i.height+10
z.save('rv/all6.png')
