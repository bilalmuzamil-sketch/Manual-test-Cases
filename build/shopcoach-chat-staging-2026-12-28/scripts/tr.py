import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
from PIL import Image
R=(200,30,30); G=(20,130,60); P=[]
for i,t,sub,c,cap in ((0,'Draft 1: still uses the old truck','Made before the asset was changed',R,'+15% is for the 2019 truck. This order now has the 1995 truck.'),(1,'Draft 2: uses the new truck','Same work order, asked after the asset was changed',G,'+30% is right for the 1995 truck.')):
    a=Shot(f'tr{i}.png',marks_json=f'tr{i}.json'); a.box('old',n=1,color=c,badge_side='right'); im=a.render(); a.review(f'rev/tr{i}')
    P.append(caption_band(header(frame(im.crop((1190,150,2880,1500))),t,sub,c,size=32),[('1: '+cap,False,(25,25,25))],size=30))
g=30; I=Image.new('RGB',(sum(p.width for p in P)+g,max(p.height for p in P)),'white'); x=0
for p in P: I.paste(p,(x,0)); x+=p.width+g
I.save('truck-changed.png'); print(I.size)
