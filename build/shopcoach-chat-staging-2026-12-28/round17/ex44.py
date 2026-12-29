from draw import *; import json,sys
m=json.load(open('kk2.json')); print(m)
shot('kk2',(868,250,2560,int(sys.argv[1])),'"Transmission won\'t change gears" plans a new transmission (S2-82330)','Staging, 29 December 2026',[('ask',1)],[('nm',2),('p1',3),('h',4,{'badge_side':'left','ink':False})],['1: the advisor types what is wrong. Nothing has been diagnosed yet.','2: the job is called "Change transmission" instead of "Diagnose transmission".','3 and 4: a new transmission and 15 hours are planned. Nobody asked for that.'],'change-transmission.png','rv44')
