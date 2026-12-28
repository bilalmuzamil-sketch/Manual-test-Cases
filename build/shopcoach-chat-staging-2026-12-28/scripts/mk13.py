import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
import json
m=json.load(open('skip.json')); s=Shot('skip.png','skip.json')
s.box('a1',1,color=BLU,ink=False,rect=[2104,820,2842,976]); s.box('c1',2,color=RED); s.box('c2',3,color=GRN)
im=s.render(); s.review('rev13'); c=im.crop((1200,800,2860,1610))
e=vstack([title_band(c,'ShopCoach chat on S2-72777')])
e=caption_band(e,[('1  Two requests in one message: remove the shims, and tech hours 1.5.',True,None),('2  Only the hours are changed. Nothing is said about the shims.',True,None),('3  The same request sent alone gets an answer.',False,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)])
e.save('skipped-request.png'); print(e.size)
