import sys,json,glob; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); K=(25,25,25)
def shot(f,crop,title,sub,bub_marks,others,caps,out,rv):
    a=Shot(f+'.png',marks_json=f+'.json'); q=np.asarray(a.src).astype(int)
    for nme,n in bub_marks:
        m=[int(v) for v in a.marks[nme]]; bub=q[m[1]+4,m[0]-14]; y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-bub).max(-1)>4); a.box(nme,n=n,color=R,badge_side='bottom')
    for nme,n in others: a.box(nme,n=n,color=R)
    a.render(); a.review(rv); o=caption_band(header(frame(crop_snap(a,crop)),title,sub,R),[(c,False,K) for c in caps]); o.save(out); print(out,o.size)
shot('L1',(868,1580,2560,2180),'The hours are hidden as if they were a price (S2-76666)','ShopCoach Line Builder, Admin.',[('m',1)],[('r',2)],['1: a simple question about time.','2: the answer hides the hours: "[amount removed]". The total is 6.5 h.'],'hidden-hours.png','rv/l')
shot('M1',(868,1000,2560,1960),'The radiator is not on the line (S2-76780)','ShopCoach Line Builder.',[('m',1)],[('c',2)],['1: "it" is the radiator the customer was going to bring.','2: only coolant is on the line. There is no radiator.'],'lost-radiator.png','rv/m')
r=[Image.open(x).convert('RGB') for x in sorted(glob.glob('rv/l/*.png')+glob.glob('rv/m/*.png'))]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
for i in r: z.paste(i,(0,yy)); yy+=i.height+10
z.save('rv/all7.png')
