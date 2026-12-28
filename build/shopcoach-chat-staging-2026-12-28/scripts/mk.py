import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); K=(25,25,25)
a=Shot('plan.png',marks_json='plan.json'); a.box('one',n=1,color=R,ink='outline',badge_side='right'); a.box('three',n=2,color=R,ink='outline',badge_side='right'); A=a.render(); a.review('rev/p')
b=Shot('lines.png',marks_json='lines.json'); b.box('one',n=1,color=R,ink='outline',badge_side='right'); b.box('two',n=2,color=R,ink='outline',badge_side='right'); C=b.render(); b.review('rev/l')
x=hstack([caption_band(header(frame(A.crop((1200,690,2880,2880))),"1. In the chat: S2-62659",'After answering "Diagnose first".',R,size=30),[('1 and 2: the same diagnosis twice, both ticked. "Add 2 Lines".',False,K)],size=28),
 caption_band(header(frame(C.crop((560,150,2880,1160))),"2. After Add: S2-62661",'Same message, same answer.',R,size=30),[('1 and 2: the customer is charged twice, $337.39 and $262.41.',False,K)],size=28)]); x.save('double-diagnosis.png'); print(x.size)
