from draw import *; import json
m=json.load(open('kk7.json')); q=m['qty']; m['a']=[q[0]+30,q[1]+8,m['p1'][2],q[3]-8]; json.dump(m,open('kk7.json','w'))
shot('kk7',(868,int(m['l2'][1])-130,2560,int(m['ask'][3])+60),'A number of parts becomes a job (S2-82583)','Staging, 29 December 2026',[('ask',3)],[('l2',1,{'badge_side':'right'}),('a',2,{'badge_side':'right'})],['1: a new job is made, with 1.5 h of labor.','2: the 3 air lines are on the new job. Draft 1 above still has 1 air line, so 4 are quoted.','3: the advisor only asked for 3 air lines instead of 1.'],'make-it-3.png','rv48')
