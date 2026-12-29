import sys; sys.path.insert(0,'/tmp/coach/n'); from draw import *
m=json.load(open('c23_gs_d.json')); m=m.get('marks',m); print(m)
shot('c23_gs_d',(985,int(m['msg'][1])-28,2540,int(m['est2'][3])+120),'The typed hours are not used','Work order S2-82745, truck from 2014, Staging, 29 December 2026',[('msg',1)],[('est',2),('est2',3)],['1. The message gives 3 hours for the starter and 2 hours for the alternator.','2. The starter is 3.75 h.','3. The alternator is 2.5 h.'],'hours-after-jobs.png','rv_hj',RED)
