from draw import *; import json
m=json.load(open('kk5.json'))
for a,q,p in(('a','qty','p1'),('b','qtb','p2')): m[a]=[m[q][0]+30,m[q][1]+8,m[p][2],m[q][3]-8]
json.dump(m,open('kk5.json','w'))
shot('kk5',(868,280,2560,1120),'4 steer tires instead of 2 on a truck with a past job (S2-82466)','Staging, 29 December 2026',[('ask',1)],[('a',2,{'badge_side':'right'}),('b',3,{'badge_side':'right'})],['1: the advisor asks for the steer tires. A truck has 2.','2: the 2 tires from the truck\'s last tire job.','3: ShopCoach adds its own 2 steer tires. All 4 are ticked and go on the estimate.'],'tires-twice.png','rv46')
