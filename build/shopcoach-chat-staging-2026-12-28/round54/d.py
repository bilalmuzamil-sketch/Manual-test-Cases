import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools')
from draw import *
import os
for r in ('rv1','rv2'): os.makedirs(r,exist_ok=True)
shot('draft',(930,640,2560,1040),'"Draft PM service." is not understood','Staging, work order S2-84053, 30 Dec 2026',[('msg',1)],[('ans',2)],['1. The advisor asks Shop Coach to draft a PM service.','2. Shop Coach looks for a draft called "Draft PM" and plans nothing.'],'draft-pm.png','rv1')
shot('instead',(880,340,2560,1540),'The headlight switch check is missing from the plan','Staging, work order S2-84055, 30 Dec 2026',[('msg',1)],[('line',2),('foot',3,{'ink':'outline','max_pad':14})],['1. Two jobs asked for: replace the left headlight, and check the headlight switch.','2. The plan has only the headlight. The reply and the plan do not mention the switch check.','3. Add puts 1 line on the work order.'],'instead-of.png','rv2')
