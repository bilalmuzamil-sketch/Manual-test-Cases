import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); G=(20,130,60); K=(25,25,25)
a=Shot('live-admin.png',marks_json='live-admin.json'); a.box('l2',n=1,color=G,ink='outline',badge_side='right'); A=a.render(); a.review('rev/la'); print(a.im.size if hasattr(a,'im') else '')
b=Shot('live-tech.png',marks_json='live-tech.json'); b.box('l1',n=2,color=R,ink='outline',badge_side='right'); C=b.render(); b.review('rev/lt')
W=A.width; L=int(sys.argv[1]) if len(sys.argv)>1 else 0
f=lambda im:frame(im.crop((L,100,W,im.height)))
x=hstack([caption_band(header(f(A),"The person who typed",'S2-63315, 45 seconds after sending "Also replace the air filter".',G,size=28),[('1: the new line. "Add 2 Lines".',False,K)],size=26),caption_band(header(f(C),"The second person, same moment",'Same chat, opened before that message was sent.',R,size=28),[('2: only the first line. No new message, "Add 1 Line".',False,K)],size=26)]); x.save('live.png'); print(x.size)
