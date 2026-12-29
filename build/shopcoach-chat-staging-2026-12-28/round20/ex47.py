from draw import *; import json
m=json.load(open('kk6.json')); m['a']=[m['qty'][0]+30,m['qty'][1]+8,m['p1'][2],m['qty'][3]-8]; json.dump(m,open('kk6.json','w')); print(m)
shot('kk6',(868,int(m['ask'][1])-50,2560,int(m['qty'][3])+190),'A starter job without a starter (S2-82540)','Staging, 29 December 2026',[('ask',1)],[('a',2,{'badge_side':'right'})],['1: the advisor asks to replace the starter.','2: the only part is the 3 mounting bolts from the past job. The starter is missing.'],'starter-missing.png','rv47')
