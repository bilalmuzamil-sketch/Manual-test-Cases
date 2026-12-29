from draw import *; import json
m=json.load(open('ge_b_2.json')); m={k.split(':')[0]:v for k,v in m.items() if v}; json.dump(m,open('ge_b_2.json','w'))
shot('ge_b_2',(1290,620,2836,1660),'Estimated changed, Tech did not (S2-82619)','Staging, 29 December 2026',[],[('w1',3,{'badge_side':'right'}),('hours1',1,{'badge_side':'right'}),('tech_time1',2,{'badge_side':'right'})],['1: Estimated was 2.0 h, the advisor changed it to 7.0 h.','2: Tech stays at 2.0 h. It should be 7.0 h too.','3: the other two drafts are still being made.'],'tech-not-following.png','rv49')
