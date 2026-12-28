import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
import json; ra=json.load(open('hA.json')); rb=json.load(open('hB.json'))
a=Shot('hA.png','hA.json'); a.box('h',1,color=BLU,ink=False,pad=4,rect=ra['shopcoach_plan_line_1_hours']); A=a.render(); a.review('rev17a')
b=Shot('hB.png','hB.json'); b.box('h',2,color=RED,ink=False,pad=4,rect=rb['shopcoach_plan_line_1_hours']); B=b.render(); b.review('rev17b')
ra=ra['shopcoach_plan_line_1']; rb=rb['shopcoach_plan_line_1']
f=lambda im,r,u=52:im.crop((1230,int(r[1])-u,2860,int(r[1])+197))
e=vstack([title_band(f(A,ra),'Before: 9 h typed on Draft 1 (S2-72992)'),title_band(f(B,rb,96),'After: the guess is changed to "Other engine"')])
e=caption_band(e,[('1  Hours set by hand: 9.0.',False,None),('2  Changing the guess put ShopCoach\'s own 3.5 back.',True,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)] )
e.save('guess-hours.png'); print(e.size)
