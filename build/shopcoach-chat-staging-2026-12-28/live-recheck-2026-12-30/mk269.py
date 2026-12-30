import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
s=Shot('/tmp/coach/rr/269.png','/tmp/coach/rr/269.json'); s.box('fail',1,color=RED,ink=False); im=s.render(); s.review('/tmp/coach/rr/rev269')
c=im.crop((1200,540,2860,1240)); e=vstack([title_band(c,'S2-84031: two wiper blades, sold without labor')])
e=caption_band(e,[('1  The draft is Not built: no part and no hours, so it can\'t be added.',True,None),('Staging Heavy Duty, 30 December 2026, v26.52.5-16c3ca9',False,None)]); e.save('/tmp/coach/rr/sale-not-built.png'); print(e.size)
