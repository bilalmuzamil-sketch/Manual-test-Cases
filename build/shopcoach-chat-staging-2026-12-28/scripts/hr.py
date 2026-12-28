import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
from PIL import Image
R=(200,30,30); P=[]
for i,t,h,cap in ((0,'S2-69840: 2 hours approved, plan is 4.75 h',1330,['1: "Customer approved 2 hours, no more."','2: 4.75 h, with no word about the limit.']),(1,'S2-69841: 1 hour approved, plan is 1.25 h',1330,['1: "Customer approved 1 hour, no more."','2: 1.25 h. Details: 1.0 h of steps, then +15% for an older truck.'])):
    a=Shot(f'hr{i}.png',marks_json=f'hr{i}.json'); a.box('msg',n=1,color=R,ink=False,badge_side='left'); a.box('est',n=2,color=R,ink='outline',badge_side='left'); im=a.render(); a.review(f'rev/hr{i}')
    P.append(caption_band(header(frame(im.crop((1190,130,2880,h))),t,'The plan ShopCoach made',R,size=32),[(x,False,(25,25,25)) for x in cap],size=30))
g=30; I=Image.new('RGB',(sum(p.width for p in P)+g,max(p.height for p in P)),'white'); x=0
for p in P: I.paste(p,(x,0)); x+=p.width+g
I.save('hour-limit.png'); print(I.size)
