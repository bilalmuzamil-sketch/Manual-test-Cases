import sys; sys.path.insert(0,'/tmp/coach/n'); from draw import *
m=json.load(open('c24_gw_a.json')); m=m.get('marks',m)
a=shot('c24_gw_a',(985,560,2540,1000),'The plan is there and the starter is waiting','Work order S2-82788, Staging, 29 December 2026',[],[('badge',1,{'ink':'outline'})],['1. Draft 2 is in the plan and still waits, although the diagnosis was removed.'],'np_a.png','rv_np_a',RED)
b=shot('c24_gw_a',(985,1300,2540,1640),'The answer says there is no plan','The same chat, further down',[('msg',2)],[('reply',3)],['2. The advisor writes "Go ahead with the starter."','3. ShopCoach answers "There\'s no plan to add yet".'],'np_b.png','rv_np_b',RED)
z=Image.new('RGB',(max(a.width,b.width),a.height+b.height+24),'white'); z.paste(a,(0,0)); z.paste(b,(0,a.height+24)); z.save('no-plan-to-add.png'); print(z.size)
