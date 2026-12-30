import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools')
from draw import *
import os; os.makedirs('rv4',exist_ok=True)
shot('ask',(930,1160,2560,1500),'"Draft 1: do the #3 axle too." is refused','Staging, work order S2-84126, 30 Dec 2026',[('msg',1)],[('ans',2)],['1. One draft is named. "#3" is the axle of the truck.','2. Shop Coach reads "#3" as line 3 of the work order and changes nothing.'],'number-sign.png','rv4')
