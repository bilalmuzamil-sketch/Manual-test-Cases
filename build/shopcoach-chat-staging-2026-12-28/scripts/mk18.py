import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
r=json.load(open('opt.json')); s=Shot('opt.png','opt.json'); s.box('shopcoach_plan_line_1_parts_toggle',1,color=RED); s.box('shopcoach_part_optional_1_toggle',2,color=BLU)
im=s.render(); s.review('rev18'); l=r['shopcoach_plan_line_1']; y0,y1=int(l[1]),int(l[3]); c=im.crop((1280,y0-2,2850,y1+22))
e=vstack([title_band(c,'S2-73033: "Replace the heater hose, use 3 feet of 5/8 heater hose"')])
e=caption_band(e,[('1  The job is to replace the hose, but the line has no parts.',True,None),('2  The 3 feet of hose is under Optional parts, not ticked.',False,None),('Staging Heavy Duty, 28 December 2026, v26.52.4-8ce4030',False,None)]); e.save('hose-optional.png'); print(e.size)
