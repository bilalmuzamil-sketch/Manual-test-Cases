import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
s=Shot('saved.png','saved.json'); s.box('name',1,color=RED); s.box('part',2,color=RED,badge_side='left'); s.box('qty',3,color=RED)
im=s.render(); s.review('rev15'); c=im.crop((570,740,2840,1034))
e=caption_band(vstack([title_band(c,'S2-72772, line 2, after Add')]),[('1  The line name says 3 pounds.',True,None),('2 and 3  The part is 2 pounds, the amount asked for last.',True,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)]); e.save('stale-name.png'); print(e.size)
s=Shot('split.png','split.json'); s.box('t',1,color=RED); s.box('chg',2,color=RED)
im=s.render(); s.review('rev16'); a=im.crop((1230,190,2400,384)); b=im.crop((1230,1070,2850,1590))
e=caption_band(vstack([title_band(a,'ShopCoach chat on S2-72779, after "Split them into two lines"'),b]),[('1  "is now the replace rear shock absorbers and the replace rear air springs"',True,None),('2  The note on Draft 4 has the same mistake.',True,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)]); e.save('split-words.png'); print(e.size)
