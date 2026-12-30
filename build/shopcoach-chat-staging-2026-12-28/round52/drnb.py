import sys,json; sys.path.insert(0,'/tmp/coach/n'); from draw import *
d=json.load(open('nbx.json')); A=dict((t,r) for t,r in d['a']); json.dump({'NB':A['Not built']},open('nbA.json','w')); b=d['b']; json.dump({'M':b[2][1],'R':b[3][1]},open('nbB.json','w'))
shot('nbA',(1200,1182,2850,1320),'"Not built": no reason, no button to try again, no X to remove it','Staging, work order S2-83853',[],[('NB',1,{'ink':False})],['1. Draft 6 "Replace left mirror" could not be built. That is all the screen says.'],'nb1.png','rvnA')
shot('nbB',(1200,1026,2850,1372),'Asking for it again changes nothing','The same chat',[('M',2)],[('R',3)],['2. The advisor asks: "Try the left mirror again."','3. ShopCoach answers that it is already in the plan. Draft 6 stays "Not built".'],'nb2.png','rvnB')
a,b=Image.open('nb1.png'),Image.open('nb2.png'); z=Image.new('RGB',(max(a.width,b.width),a.height+b.height+24),'white'); z.paste(a,(0,0)); z.paste(b,(0,a.height+24)); z.save('not-built.png'); print(z.size)
