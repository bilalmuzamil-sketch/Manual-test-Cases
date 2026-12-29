import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *; import numpy as np
R=(200,30,30); G=(20,120,60); K=(25,25,25)
def panel(f,title,sub,col,n1,n2,c1,c2,rv):
    a=Shot(f+'.png',marks_json=f+'.json'); m=[int(v) for v in a.marks['msg']]; q=np.asarray(a.src).astype(int); bub=q[m[1]+4,m[0]-14]
    y,x=slice(m[1]-20,m[3]+58),slice(m[0]-22,m[2]+22); a.loose[y,x]=(abs(q[y,x]-bub).max(-1)>4)
    a.box('msg',n=n1,color=col,badge_side='bottom'); a.box('h',n=n2,color=col); a.render(); a.review(rv)
    h=[int(v) for v in a.marks['h']]
    return caption_band(header(frame(crop_snap(a,(900,0,2560,h[3]+150))),title,sub,col),[(c1,False,K),(c2,False,K)])
p1=panel('H1','Wrong: S2-76667','The message also gives the engine hours.',R,1,2,'1: the advisor typed 5 hours for the starter.','2: the plan has 3.5 h.','rv/g')
p2=panel('H2','Right: S2-76658','Same job, no engine hours in the message.',G,3,4,'3: the advisor typed 5 hours.','4: the plan has 5.0 h.','rv/h')
W=max(p1.width,p2.width)
def pad(i):
    o=Image.new('RGB',(W,i.height),'white'); o.paste(i,(0,0)); return o
o=vstack([pad(p1),pad(p2)]); o.save('typed-hours.png'); print(o.size)
r=[Image.open(x).convert('RGB') for x in ('rv/g/msg.png','rv/g/h.png','rv/h/msg.png','rv/h/h.png')]; z=Image.new('RGB',(max(i.width for i in r),sum(i.height+10 for i in r)),'white'); yy=0
for i in r: z.paste(i,(0,yy)); yy+=i.height+10
z.save('rv/all4.png')
