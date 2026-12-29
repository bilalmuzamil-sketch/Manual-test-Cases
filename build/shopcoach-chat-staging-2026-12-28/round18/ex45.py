from draw import *; import json
m=json.load(open('kk3.json')); q=m['qty']
if 'num' not in m: m['num']=[q[0]+30,q[1]+8,m['p1'][2],q[3]-8]; json.dump(m,open('kk3.json','w'))
shot('kk3',(868,int(m['ask'][1])-60,2560,int(q[3])+90),'"Both shops said it\'s bad" plans 2 air compressors (S2-82388)','Staging, 29 December 2026',[('ask',1)],[('num',2,{'badge_side':'right','max_pad':8} if False else {'badge_side':'right'})],['1: one air compressor is asked for. "Both" is about the shops.','2: two air compressors are planned.'],'both-shops.png','rv45')
