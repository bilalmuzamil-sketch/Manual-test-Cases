# draw.py: shot(file, crop, title, subtitle, [(mark,n) in grey bubbles], [(mark,n)], captions, out, reviewdir)
import sys,json,glob; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
RED=(200,30,30); K=(25,25,25); GREEN=(20,120,60)
def shot(f,crop,title,sub,bub,others,caps,out,rv,col=RED):
    a=Shot(f+'.png',marks_json=f+'.json'); q=np.asarray(a.src).astype(int)
    for nme,n in bub:
        m=[int(v) for v in a.marks[nme]]; b=q[m[1]+4,m[0]-14]; y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-b).max(-1)>4); a.box(nme,n=n,color=col,badge_side='bottom')
    for nme,n,*k in others: a.box(nme,n=n,color=col,**(k[0] if k else {}))
    a.render(); a.review(rv); o=caption_band(header(frame(crop_snap(a,crop)),title,sub,col),[(c,False,K) for c in caps]); o.save(out); print(out,o.size)
    r=[Image.open(x).convert('RGB') for x in sorted(glob.glob(rv+'/*.png'))]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
    for i in r: z.paste(i,(0,yy)); yy+=i.height+10
    z.save(rv+'_all.png'); return o
