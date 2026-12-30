import sys; sys.path.insert(0,'/home/user/Manual-test-Cases/build/skills/shopcoach-llm-testing/tools')
from draw import *
import os; os.makedirs('rv3',exist_ok=True)
shot('tank',(880,190,2560,1290),'4.3 h of steps, but the line gets 0.5 h','Staging, work order S2-84087, "Add an auxiliary DEF tank.", Details page, 30 Dec 2026',[],[('name',1),('h0',2),('h1',3),('h2',None),('h3',None),('h4',None),('h5',None)],['1. The job: a new DEF tank, mounted and connected.','2. The hours on the line: 0.5 h, "Estimated by AI from the steps below".','3. The steps below add up to 4.3 h (0.3 + 0.5 + 1.5 + 1.5 + 0.5).'],'add-tank.png','rv3')
