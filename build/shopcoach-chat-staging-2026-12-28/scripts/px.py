import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
a=Shot('px.png',marks_json='px.json')
a.box('bub',color=(200,30,30),ink=False)
i=a.render(); a.review('rev/px')
x=caption_band(header(frame(i.crop((1190,415,2880,960))),'S2-66787, seen by a Technician without price access','The Admin typed this message.',(200,30,30),size=32),[('200, 1200, 900, 85.50 and 350 still show. Only "450 bucks" is hidden.',False,(25,25,25))],size=28); x.save('tech-prices.png'); print(x.size)
