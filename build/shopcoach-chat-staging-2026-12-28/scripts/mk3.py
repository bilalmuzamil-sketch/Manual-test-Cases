import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
R=(200,30,30); K=(25,25,25)
a=Shot('q.png',marks_json='q.json'); a.box('one',n=1,color=R,ink='outline',badge_side='right'); a.box('two',n=2,color=R,ink='outline',badge_side='right'); A=a.render(); a.review('rev/q')
x=caption_band(header(frame(A.crop((1200,200,2880,2320))),"No question asked: S2-62660",'The message leaves "diagnose or replace" open.',R,size=30),[('1 and 2: the diagnosis and the 8-hour repair, both ticked. "Add 2 Lines".',False,K)],size=28); x.save('no-question.png'); print(x.size)
