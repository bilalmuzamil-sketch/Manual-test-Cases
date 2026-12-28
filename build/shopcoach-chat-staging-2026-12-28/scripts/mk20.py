import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
g=json.load(open('fin.json')); json.dump({'a':g[0],'b':g[1]},open('fin2.json','w')); s=Shot('fin.png','fin2.json'); s.box('a',1,color=RED); s.box('b',2,color=RED); im=s.render(); s.review('rev20')
c=im.crop((960,985,2496,1300)); e=vstack([title_band(c,'S2-73042: Finance tab, the estimate the customer gets')])
e=caption_band(e,[("1 and 2  ShopCoach's own assumption is printed for the customer.",True,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)]); e.save('assume-estimate.png'); print(e.size)
