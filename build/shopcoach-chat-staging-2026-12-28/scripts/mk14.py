import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
import json
m=json.load(open('fluid.json')); s=Shot('fluid.png','fluid.json')
s.box('name',1,color=BLU); s.box('opt',2,color=RED,ink=False,rect=[1332,1050,2367,1174],pad=6)
im=s.render(); s.review('rev14'); c=im.crop((1230,200,2840,1212))
e=vstack([title_band(c,'ShopCoach plan on S2-72765, before Add')])
e=caption_band(e,[('1  The message asked for 28 quarts.',True,None),('2  The fluid sits under Optional parts, off the line, though it says the amount came from the message.',True,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)])
e.save('typed-amount.png'); print(e.size)
