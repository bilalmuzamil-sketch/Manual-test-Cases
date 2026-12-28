import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
B=(30,90,190); K=(25,25,25); R=(200,30,30)
a=Shot('oos-1.png',marks_json='oos-1.json'); a.box('btn',n=1,color=B,ink='outline',badge_side='right'); A=a.render(); a.review('rev/o1')
M=Image.open('oos-a-after.png').convert('RGB')
b=Shot('oos-top.png',marks_json='oos-top.json'); b.box('err',n=2,color=B,ink='outline',badge_side='right'); C=b.render(); b.review('rev/o2')
cr=lambda im: frame(im.crop((512,0,1900,im.height)))
x=hstack([caption_band(header(cr(A),"1. Click the lower button",'Cards are off at ZZ US California.',B,size=26),[('1: the button to click.',False,K)],size=22),
 caption_band(header(cr(M),"2. No message in view",'Right after the click. The list only moves down a little.',R,size=26),[('Nothing tells the customer what went wrong.',False,K)],size=22),
 caption_band(header(cr(C),"3. Scroll up: it was there",'Same page, same moment.',R,size=26),[('2: the red message at the top of the page.',False,K)],size=22)]); x.save('message-out-of-sight.png'); print(x.size)
